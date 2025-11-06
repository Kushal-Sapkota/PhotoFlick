# realtime_app.py

import os
import sys
import time
import glob
import json
from collections import deque

import cv2
import mediapipe as mp
import numpy as np
import joblib

edit_start_time = time.time()


# ── Configuration ─────────────────────────────────────────
# Use absolute paths relative to this script's location
SCRIPT_DIR   = os.path.dirname(os.path.abspath(__file__))
# Changed to use Django media folder for user-uploaded gallery images
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)  # Go up to Django-1 folder
IMG_FOLDER   = os.path.join(PROJECT_ROOT, "media", "images")
MODEL_PATH   = os.path.join(SCRIPT_DIR, "models", "gesture_rf.pkl")
LABELS_PATH  = os.path.join(SCRIPT_DIR, "models", "labels_inv.json")
SAVE_DIR     = os.path.join(PROJECT_ROOT, "media", "images")  # Save to media/images for Django
CAM_W, CAM_H = 640, 480
DEBOUNCE     = 5   # frames to smooth each gesture

os.makedirs(SAVE_DIR, exist_ok=True)

# ── Get username from command line argument ──────────────
username = sys.argv[1] if len(sys.argv) > 1 else None

# ── Setup Django environment to access database ──────────
sys.path.insert(0, PROJECT_ROOT)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
import django
django.setup()
from image_gallery.models import UserImage

# ── Load images for specific user ─────────────────────────
if username:
    # Get images only for the logged-in user
    user_images = UserImage.objects.filter(user__username=username).order_by('-uploaded_at')
    image_paths = [os.path.join(PROJECT_ROOT, img.image.url.lstrip('/')) for img in user_images]
    print(f"Loading images for user: {username}")
else:
    # Fallback: load all images
    image_paths = sorted(glob.glob(os.path.join(IMG_FOLDER, "*.*")))

if not image_paths:
    raise SystemExit(f"No images found for user '{username}'. Please upload images first!")

print(f"Found {len(image_paths)} image(s)")
for i, p in enumerate(image_paths, 1):
    print(f"  {i}. {p}")

orig_images = []
for p in image_paths:
    img = cv2.imread(p)
    if img is None:
        print(f"⚠️  ERROR: Could not load image: {p}")
    else:
        orig_images.append(img)
        print(f"✓ Loaded: {os.path.basename(p)} ({img.shape[1]}x{img.shape[0]})")

if not orig_images:
    raise SystemExit("ERROR: No images could be loaded successfully!")



# ── Load model if available ──────────────────────────────
model, labels_inv = None, {}
if os.path.exists(MODEL_PATH) and os.path.exists(LABELS_PATH):
    model      = joblib.load(MODEL_PATH)
    labels_inv = json.load(open(LABELS_PATH))
    print(f"[DEBUG] Loaded model + labels: {labels_inv}")
else:
    print("[DEBUG] No ML model found; using geometry fallback")



# ── Helpers ───────────────────────────────────────────────
def normalize_lm(lm):
    pts = np.array([[p.x, p.y, p.z] for p in lm], np.float32)
    pts -= pts[0]  # translate so wrist is origin
    ref = np.linalg.norm(pts[9] - pts[0]) or 1.0
    pts /= ref
    return pts.flatten().reshape(1, -1)

def fallback(lm):
    # simple pinch vs open‐palm
    d = np.hypot(lm[4].x - lm[8].x, lm[4].y - lm[8].y)
    return "PINCH" if d < 0.05 else "OPEN_PALM"

def save_image(img, idx):
    from django.contrib.auth.models import User
    from django.core.files.base import ContentFile
    import io
    from PIL import Image as PILImage
    
    ts = int(time.time() * 1000)
    fn = f"edited_{ts}.png"
    
    # Save to file system
    path = os.path.join(SAVE_DIR, fn)
    cv2.imwrite(path, img)
    print(f"✓ [SAVED] File: {path}")
    
    # Also save to Django database if username is available
    if username:
        try:
            user = User.objects.get(username=username)
            
            # Convert OpenCV image to PIL Image
            img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            pil_img = PILImage.fromarray(img_rgb)
            
            # Save to bytes buffer
            buffer = io.BytesIO()
            pil_img.save(buffer, format='PNG')
            buffer.seek(0)
            
            # Create Django model instance
            user_image = UserImage(
                user=user,
                caption=f"Gesture-edited image",
                is_edited=True  # Mark as edited
            )
            user_image.image.save(fn, ContentFile(buffer.read()), save=True)
            
            print(f"✓ [SAVED] Added to gallery for user '{username}'")
        except Exception as e:
            print(f"⚠️  Could not save to database: {e}")
            print(f"   (File saved locally at {path})")

def draw_brightness_bar(img, brightness, x_offset, y_offset):
    """
    Draws a horizontal 5-block indicator from left to right.
    brightness: -100 … +100
    x_offset, y_offset: coordinates of the LEFT-MOST block
    """
    levels   = 5
    block_w  = 20
    block_h  = 12
    spacing  = 5
    on_blocks = int(round(np.interp(brightness, [-100, 100], [0, levels])))
    on_blocks = np.clip(on_blocks, 0, levels)

    for i in range(levels):
        x1 = x_offset + i * (block_w + spacing)
        y1 = y_offset
        x2 = x1 + block_w
        y2 = y1 + block_h

        color = (0, 255, 0) if i < on_blocks else (50, 50, 50)
        cv2.rectangle(img, (x1, y1), (x2, y2), color, -1)
        cv2.rectangle(img, (x1, y1), (x2, y2), (80, 80, 80), 1)




# ── ImageState: transforms + letterbox ────────────────────
class ImageState:
    def __init__(self, img):
        self.orig   = img.copy()
        self.angle  = 0.0
        self.scale  = 1.0
        self.bright = 0.0

    def render(self, tw, th):
        # brightness
        im = np.clip(self.orig.astype(np.int16) + self.bright, 0, 255).astype(np.uint8)
        h, w = im.shape[:2]
        
        # rotate around center - calculate new size to avoid cropping
        if self.angle != 0:
            M = cv2.getRotationMatrix2D((w/2, h/2), self.angle, 1.0)
            # Calculate new bounding box size
            cos = abs(M[0, 0])
            sin = abs(M[0, 1])
            new_w = int((h * sin) + (w * cos))
            new_h = int((h * cos) + (w * sin))
            # Adjust rotation matrix for new size
            M[0, 2] += (new_w / 2) - (w / 2)
            M[1, 2] += (new_h / 2) - (h / 2)
            im = cv2.warpAffine(im, M, (new_w, new_h), borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0))
            h, w = im.shape[:2]
        
        # scale
        sf = min(tw / w, th / h) * self.scale
        nw, nh = int(w * sf), int(h * sf)
        
        # Ensure dimensions are valid
        if nw <= 0 or nh <= 0:
            nw, nh = tw, th
            im = np.zeros((th, tw, 3), dtype=np.uint8)
        else:
            im = cv2.resize(im, (nw, nh))
        
        # crop if zoomed
        if nw > tw or nh > th:
            x0 = max(0, (nw - tw) // 2)
            y0 = max(0, (nh - th) // 2)
            # Ensure we don't exceed array bounds
            x1 = min(nw, x0 + tw)
            y1 = min(nh, y0 + th)
            result = im[y0:y1, x0:x1]
            
            # If result is smaller than expected (edge case), pad it
            if result.shape[0] < th or result.shape[1] < tw:
                pad_h = th - result.shape[0]
                pad_w = tw - result.shape[1]
                result = cv2.copyMakeBorder(
                    result, 0, pad_h, 0, pad_w,
                    cv2.BORDER_CONSTANT, value=(0,0,0)
                )
        else:
            # letterbox pad
            top    = (th - nh) // 2
            bottom = th - nh - top
            left   = (tw - nw) // 2
            right  = tw - nw - left
            result = cv2.copyMakeBorder(
                im, top, bottom, left, right,
                cv2.BORDER_CONSTANT, value=(0,0,0)
            )
        
        # Final safety check - ensure exact dimensions
        if result.shape[0] != th or result.shape[1] != tw:
            result = cv2.resize(result, (tw, th))
        
        return result

# ── Guide Panel ───────────────────────────────────────────
def make_guide(mode):
    lines = {
        "select": [
            "MODE: SELECT",
            "FIST    → Next image",
            "V_SIGN  → Previous",
            "PINCH   → Enter EDIT",
            "",
            "[ESC] Quit"
        ],
        "edit": [
            "MODE: EDIT",
            "V_SIGN    → Rotate +15°",
            "PINCH     → Zoom",
            "OPEN_PALM → Brightness",
            "",
            "[s] Save  [d] Discard",
            "[b] Back to SELECT",
            "[ESC] Quit"
        ]
    }[mode]
    panel = np.full((200, 300, 3), 30, np.uint8)
    y = 25
    for L in lines:
        cv2.putText(panel, L, (10, y),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200,200,200), 1)
        y += 25
    return panel

# ── Main Loop ─────────────────────────────────────────────
def main():
    states = [ImageState(img) for img in orig_images]
    idx, mode  = 0, "select"
    last_g     = None
    last_pin   = None
    rotation_triggered = False  # Track if rotation was already applied
    hist       = deque(maxlen=DEBOUNCE)
    key_feedback = ""  # For showing keyboard action feedback
    key_feedback_time = 0

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise SystemExit("❌ ERROR: Could not open webcam! Please check if camera is available.")
    
    cap.set(cv2.CAP_PROP_FRAME_WIDTH,  CAM_W)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAM_H)
    print("✓ Webcam opened successfully")

    hands = mp.solutions.hands.Hands(
        static_image_mode=False,
        max_num_hands=1,
        min_detection_confidence=0.7,
        min_tracking_confidence=0.7
    )
    mp_draw = mp.solutions.drawing_utils

    print("=" * 60)
    print("REALTIME GESTURE EDITOR - CONTROLS:")
    print("=" * 60)
    print("SELECT MODE:")
    print("  FIST gesture    = Next image")
    print("  V_SIGN gesture  = Previous image")
    print("  PINCH gesture   = Enter EDIT mode")
    print("")
    print("EDIT MODE:")
    print("  V_SIGN gesture    = Rotate +15°")
    print("  PINCH gesture     = Zoom (pinch and move)")
    print("  OPEN_PALM gesture = Adjust brightness (move hand up/down)")
    print("")
    print("KEYBOARD SHORTCUTS (Click on APP window first!):")
    print("  [s] = Save edited image")
    print("  [d] = Discard edits")
    print("  [b] = Back to SELECT mode")
    print("  [ESC] = Quit")
    print("=" * 60)
    print("Starting main loop... Windows should appear now!")
    print("=" * 60)
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ ERROR: Failed to read frame from webcam")
            break

        frame = cv2.flip(frame, 1)
        rgb   = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        res   = hands.process(rgb)

        gesture = None
        lm = None

        if res.multi_hand_landmarks:
            lm = res.multi_hand_landmarks[0].landmark
            mp_draw.draw_landmarks(frame,
                                   res.multi_hand_landmarks[0],
                                   mp.solutions.hands.HAND_CONNECTIONS)

            # classify
            if model:
                feat = normalize_lm(lm)
                pred = model.predict(feat)[0]
                g = labels_inv.get(str(pred), "UNKNOWN")
            else:
                g = fallback(lm)

            hist.append(g)
            gesture = max(set(hist), key=hist.count)

            # SELECT mode
            if mode == "select" and gesture != last_g:
                if gesture == "FIST":
                    idx = (idx + 1) % len(states)
                elif gesture == "V_SIGN":
                    idx = (idx - 1) % len(states)
                elif gesture == "PINCH":
                    mode = "edit"
                last_pin = None

            # EDIT mode
            elif mode == "edit":

                # rotate - V_SIGN only (clockwise)
                if gesture == "V_SIGN":
                    if not rotation_triggered:
                        states[idx].angle = (states[idx].angle + 15) % 360
                        rotation_triggered = True
                else:
                    rotation_triggered = False

                # pinch zoom - only if hand is detected
                if gesture == "PINCH" and lm is not None:
                    # Pinch distance for zoom; compute every frame to avoid undefined variable
                    d = np.hypot(lm[4].x - lm[8].x, lm[4].y - lm[8].y)
                    if last_pin is not None:
                        ds = (d - last_pin) * 10.0  # Increased sensitivity from 5.0 to 10.0
                        states[idx].scale = np.clip(states[idx].scale + ds, 0.5, 3.0)  # Min scale 0.5 instead of 0.3
                    last_pin = d
                else:
                    last_pin = None

                # brightness - only if hand is detected
                if gesture == "OPEN_PALM" and lm is not None:
                    wy = lm[0].y
                    states[idx].bright = np.clip((0.5 - wy) * 300, -100, 100)

            last_g = gesture

        # render panels
        img_panel = states[idx].render(CAM_W, CAM_H)
        canvas    = np.hstack((frame, img_panel))

        # gesture label and instructions
        if gesture:
            cv2.putText(canvas, f"Gesture: {gesture}", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
        
        # Add control instructions at bottom based on mode
        if mode == "select":
            cv2.putText(canvas, "FIST=Next | V_SIGN=Prev | PINCH=Edit Mode", 
                       (10, canvas.shape[0]-15), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 1)
        else:  # edit mode
            cv2.putText(canvas, "V_SIGN=Rotate | PINCH=Zoom | PALM=Brightness | [s]Save [d]Discard [b]Back", 
                       (10, canvas.shape[0]-15), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255,255,255), 1)
        
        # Show keyboard action feedback
        if key_feedback and (time.time() - key_feedback_time < 2.0):
            cv2.putText(canvas, key_feedback, (10, 70), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,255), 2)
        
        if mode == "edit" and gesture == "OPEN_PALM":
            x_off = frame.shape[1] + 10
            y_off = 50
            draw_brightness_bar(
                canvas,
                states[idx].bright,
                x_offset=x_off,
                y_offset=y_off
            )

        # show windows
        cv2.imshow("APP",   canvas)
        cv2.imshow("GUIDE", make_guide(mode))
        
        # Focus on APP window for keyboard input
        cv2.setWindowProperty("APP", cv2.WND_PROP_TOPMOST, 1)

        # keyboard actions
        key = cv2.waitKey(1) & 0xFF
        if key == ord('s'):        # save current edited panel
            save_image(states[idx].render(CAM_W, CAM_H), idx)
            key_feedback = "✓ SAVED!"
            key_feedback_time = time.time()
            print("✓ Image saved!")
        elif key == ord('d'):      # discard edits
            states[idx] = ImageState(orig_images[idx])
            key_feedback = "✓ DISCARDED - Reverted to original"
            key_feedback_time = time.time()
            print("✓ [DISCARD] Reverted edits.")
        elif key == ord('b'):   # BACK to SELECT (works in any mode)
            if mode == "edit":
                mode = "select"
                key_feedback = "✓ Back to SELECT mode"
                key_feedback_time = time.time()
                print("✓ [MODE] → SELECT")
        elif key == 27:            # ESC to quit
            print("Exiting...")
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("=" * 60)
        print("❌ ERROR OCCURRED:")
        print("=" * 60)
        import traceback
        traceback.print_exc()
        print("=" * 60)
        print("\nPress Enter to close...")
        input()
