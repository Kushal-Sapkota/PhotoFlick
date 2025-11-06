import pandas as pd, joblib, json, os
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
import numpy as np

# Use absolute paths relative to this script's location
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(SCRIPT_DIR, "models"), exist_ok=True)
df = pd.read_csv(os.path.join(SCRIPT_DIR, "dataset", "hand_gesture_landmarks.csv"))

print(f"Total samples: {len(df)}")
print(f"Classes: {df['label'].unique()}")
print(f"Class distribution:\n{df['label'].value_counts()}")
print("-" * 50)

X, y = df.drop("label",axis=1), df["label"]
le = LabelEncoder(); y_enc = le.fit_transform(y)
X_train,X_test,y_train,y_test = train_test_split(
    X,y_enc,test_size=0.2,stratify=y_enc,random_state=42,shuffle=True)

print(f"Training samples: {len(X_train)}")
print(f"Test samples: {len(X_test)}")

# Reduce overfitting with more regularization
pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("rf", RandomForestClassifier(
        n_estimators=100,      # Reduced from 300
        max_depth=15,          # Limit tree depth
        min_samples_split=5,   # Require more samples to split
        min_samples_leaf=2,    # Require more samples in leaf
        max_features='sqrt',   # Use fewer features per tree
        random_state=42
    ))
])
pipe.fit(X_train,y_train)

# Cross-validation for better accuracy estimate
cv_scores = cross_val_score(pipe, X, y_enc, cv=5)
print(f"Cross-validation scores: {cv_scores}")
print(f"CV Mean Accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")

train_acc = pipe.score(X_train, y_train)
test_acc = pipe.score(X_test,y_test)
print(f"Train Accuracy: {train_acc:.4f}")
print(f"Test Accuracy:  {test_acc:.4f}")

if abs(train_acc - test_acc) > 0.1:
    print("⚠️  WARNING: Large gap between train and test accuracy - model may be overfitting!")
else:
    print("✓ Model generalization looks good!")

joblib.dump(pipe, os.path.join(SCRIPT_DIR, "models", "gesture_rf.pkl"))
inv = {i:lbl for i,lbl in enumerate(le.inverse_transform(range(len(le.classes_))))}
with open(os.path.join(SCRIPT_DIR, "models", "labels_inv.json"), "w") as f:
    json.dump(inv,f)
