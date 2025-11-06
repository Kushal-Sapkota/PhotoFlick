"""
Tests for the image gallery app.
"""
from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse
from .models import UserImage
import os


class UserImageModelTest(TestCase):
    """Test cases for the UserImage model."""
    
    def setUp(self):
        """Set up test user and image."""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        # Create a simple test image
        self.test_image = SimpleUploadedFile(
            name='test_image.jpg',
            content=b'',
            content_type='image/jpeg'
        )
    
    def test_user_image_creation(self):
        """Test creating a UserImage instance."""
        image = UserImage.objects.create(
            user=self.user,
            image=self.test_image,
            caption='Test Caption'
        )
        self.assertEqual(image.user, self.user)
        self.assertEqual(image.caption, 'Test Caption')
        self.assertIsNotNone(image.uploaded_at)
    
    def test_user_image_str(self):
        """Test the string representation of UserImage."""
        image = UserImage.objects.create(
            user=self.user,
            image=self.test_image,
            caption='Test'
        )
        self.assertIn(self.user.username, str(image))
    
    def test_get_display_caption(self):
        """Test the get_display_caption method."""
        # With caption
        image = UserImage.objects.create(
            user=self.user,
            image=self.test_image,
            caption='My Caption'
        )
        self.assertEqual(image.get_display_caption(), 'My Caption')
        
        # Without caption
        image_no_caption = UserImage.objects.create(
            user=self.user,
            image=self.test_image
        )
        self.assertEqual(image_no_caption.get_display_caption(), 'No caption provided')


class ImageUploadViewTest(TestCase):
    """Test cases for the upload_image view."""
    
    def setUp(self):
        """Set up test client and user."""
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.upload_url = reverse('upload_image')
    
    def test_upload_view_requires_login(self):
        """Test that upload view requires authentication."""
        response = self.client.get(self.upload_url)
        self.assertEqual(response.status_code, 302)  # Redirect to login
    
    def test_upload_view_get(self):
        """Test GET request to upload view."""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(self.upload_url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Upload')
    
    def test_upload_view_post_valid(self):
        """Test POST request with valid data."""
        self.client.login(username='testuser', password='testpass123')
        
        test_image = SimpleUploadedFile(
            name='test_upload.jpg',
            content=b'\x47\x49\x46\x38\x39\x61',  # GIF header
            content_type='image/gif'
        )
        
        response = self.client.post(self.upload_url, {
            'image': test_image,
            'caption': 'Test Upload'
        })
        
        # Should redirect to gallery after successful upload
        self.assertEqual(response.status_code, 302)
        self.assertEqual(UserImage.objects.count(), 1)
        
        uploaded_image = UserImage.objects.first()
        self.assertEqual(uploaded_image.user, self.user)
        self.assertEqual(uploaded_image.caption, 'Test Upload')


class GalleryViewTest(TestCase):
    """Test cases for the gallery view."""
    
    def setUp(self):
        """Set up test client, user, and images."""
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.gallery_url = reverse('gallery')
        
        # Create test images
        for i in range(5):
            UserImage.objects.create(
                user=self.user,
                image=SimpleUploadedFile(
                    name=f'test{i}.jpg',
                    content=b'',
                    content_type='image/jpeg'
                ),
                caption=f'Caption {i}'
            )
    
    def test_gallery_view_requires_login(self):
        """Test that gallery view requires authentication."""
        response = self.client.get(self.gallery_url)
        self.assertEqual(response.status_code, 302)  # Redirect to login
    
    def test_gallery_view_get(self):
        """Test GET request to gallery view."""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(self.gallery_url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Gallery')
    
    def test_gallery_shows_only_user_images(self):
        """Test that gallery shows only current user's images."""
        # Create another user with images
        other_user = User.objects.create_user(
            username='otheruser',
            password='testpass123'
        )
        UserImage.objects.create(
            user=other_user,
            image=SimpleUploadedFile(
                name='other.jpg',
                content=b'',
                content_type='image/jpeg'
            )
        )
        
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(self.gallery_url)
        
        # Should only show testuser's images (5)
        self.assertEqual(len(response.context['page_obj'].object_list), 5)
    
    def test_gallery_pagination(self):
        """Test that gallery pagination works."""
        # Create more images to test pagination (need > 12)
        for i in range(10):
            UserImage.objects.create(
                user=self.user,
                image=SimpleUploadedFile(
                    name=f'extra{i}.jpg',
                    content=b'',
                    content_type='image/jpeg'
                )
            )
        
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(self.gallery_url)
        
        # First page should have 12 images
        self.assertEqual(len(response.context['page_obj'].object_list), 12)
        self.assertTrue(response.context['page_obj'].has_next())


class DeleteImageViewTest(TestCase):
    """Test cases for the delete_image view."""
    
    def setUp(self):
        """Set up test client, user, and image."""
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.image = UserImage.objects.create(
            user=self.user,
            image=SimpleUploadedFile(
                name='delete_test.jpg',
                content=b'',
                content_type='image/jpeg'
            ),
            caption='To be deleted'
        )
        self.delete_url = reverse('delete_image', args=[self.image.id])
    
    def test_delete_view_requires_login(self):
        """Test that delete view requires authentication."""
        response = self.client.post(self.delete_url)
        self.assertEqual(response.status_code, 302)  # Redirect to login
    
    def test_delete_own_image(self):
        """Test that user can delete their own image."""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.post(self.delete_url)
        
        # Should redirect to gallery
        self.assertEqual(response.status_code, 302)
        # Image should be deleted
        self.assertEqual(UserImage.objects.count(), 0)
    
    def test_cannot_delete_other_user_image(self):
        """Test that user cannot delete another user's image."""
        other_user = User.objects.create_user(
            username='otheruser',
            password='testpass123'
        )
        
        self.client.login(username='otheruser', password='testpass123')
        response = self.client.post(self.delete_url)
        
        # Image should still exist
        self.assertEqual(UserImage.objects.count(), 1)


class ImageUploadFormTest(TestCase):
    """Test cases for the ImageUploadForm."""
    
    def test_form_has_fields(self):
        """Test that form has required fields."""
        from .forms import ImageUploadForm
        form = ImageUploadForm()
        self.assertIn('image', form.fields)
        self.assertIn('caption', form.fields)
    
    def test_caption_is_optional(self):
        """Test that caption field is optional."""
        from .forms import ImageUploadForm
        form = ImageUploadForm()
        self.assertFalse(form.fields['caption'].required)
