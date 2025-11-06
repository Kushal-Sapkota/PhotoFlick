"""
Django forms for the image gallery app.
"""
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import UserImage


class ImageUploadForm(forms.ModelForm):
    """
    Form for uploading images with optional captions.
    Uses Bootstrap classes for styling.
    """
    
    class Meta:
        model = UserImage
        fields = ['image', 'caption']
        widgets = {
            'image': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*',
                'id': 'imageInput'
            }),
            'caption': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter an optional caption for your image',
                'maxlength': '255'
            })
        }
        labels = {
            'image': 'Select Image',
            'caption': 'Image Caption (Optional)'
        }
        help_texts = {
            'image': 'Supported formats: JPG, PNG, GIF. Max size: 5MB',
            'caption': 'Add a description or title for your image'
        }
    
    def clean_image(self):
        """
        Validate the uploaded image file.
        Checks file size and type.
        """
        image = self.cleaned_data.get('image')
        
        if image:
            # Check file size (5MB limit)
            if image.size > 5 * 1024 * 1024:
                raise forms.ValidationError('Image file too large. Maximum size is 5MB.')
            
            # Check file type
            valid_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.webp']
            file_name = image.name.lower()
            
            if not any(file_name.endswith(ext) for ext in valid_extensions):
                raise forms.ValidationError(
                    'Unsupported file type. Please upload a JPG, PNG, GIF, or WebP image.'
                )
        
        return image
    
    def clean_caption(self):
        """Clean and validate the caption field."""
        caption = self.cleaned_data.get('caption', '')
        if caption:
            caption = caption.strip()
            return caption if caption else None
        return None


class UserRegisterForm(UserCreationForm):
    """Form for user registration."""
    email = forms.EmailField(required=False, widget=forms.EmailInput(attrs={'class': 'form-control'}))
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Bootstrap classes
        self.fields['username'].widget.attrs['class'] = 'form-control'
        self.fields['password1'].widget.attrs['class'] = 'form-control'
        self.fields['password2'].widget.attrs['class'] = 'form-control'
        
        # Update help texts
        self.fields['username'].help_text = 'Required. 150 characters or fewer.'
        self.fields['password1'].help_text = 'Your password must contain at least 8 characters.'
        self.fields['password2'].help_text = 'Enter the same password as before.'

