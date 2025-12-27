from django.db import models
from django.conf import settings
from django.templatetags.static import static
# from app.models import User
# Create your models here.
import requests

class Category(models.Model):
    name = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
            verbose_name_plural = 'Categories'
    
    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=50)
    price = models.IntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    image_id = models.ImageField(upload_to='images/products/', blank=True, null=True)

    class Meta:
        verbose_name_plural = 'Products'
    
    def __str__(self):
        return f'{self.name} - {self.price} | {self.category}'
    
    @property
    def image_url(self):
        """
        Provides a reliable image URL for Product model.
        Handles both ImageField files (local uploads) and URL strings (remote uploads).
        """
        if not self.image_id or not str(self.image_id).strip():
            return static('img/empty_cart.png')
        
        # Use the helper method for consistent handling
        url = self._get_image_url_from_source(self.image_id)
        if url and url.strip() and url != static('img/empty_cart.png'):
            return url
        
        return static('img/empty_cart.png')
    
    def _get_image_url_from_source(self, source):
        """
        Helper method to extract image URL from various source types.
        Handles: ImageField objects (local file uploads), URL strings (remote uploads), file paths.
        Priority: ImageField objects first, then strings.
        """
        if not source:
            return None
        
        # Case 1: ImageField object (from Django admin upload - local file)
        # Check this FIRST because ImageField objects can sometimes be stringified
        # but we want to use their .url property for proper MEDIA_URL handling
        if hasattr(source, 'url') and not isinstance(source, str):
            try:
                # Django's ImageField.url property handles MEDIA_URL automatically
                # This is the most reliable method for local file uploads
                url = source.url
                if url:
                    return url
            except (ValueError, AttributeError, OSError):
                # File might not exist on disk, fall through to manual construction
                pass
        
        # Case 2: ImageField with name attribute (fallback for ImageField)
        if hasattr(source, 'name') and not isinstance(source, str):
            image_name = source.name
            if image_name and image_name.strip():
                image_name = image_name.strip()
                
                # If somehow a URL got stored in the name field
                if image_name.startswith(('http://', 'https://')):
                    return image_name
                
                # Construct URL manually from file path
                # Remove any leading slashes to ensure proper joining
                image_name = image_name.lstrip('/')
                media_prefix = settings.MEDIA_URL.rstrip("/")
                return f"{media_prefix}/{image_name}"
        
        # Case 3: String URL (from custom admin upload - remote server)
        if isinstance(source, str):
            image_str = source.strip()
            if not image_str:
                return None
            
            # Full URL already (http:// or https://)
            if image_str.startswith(('http://', 'https://')):
                return image_str
            
            # CDN path (images/prathmeshsoni.works)
            if image_str.startswith('images/'):
                return f'https://images.prathmeshsoni.works/{image_str}'
            
            # Absolute path already
            if image_str.startswith('/'):
                return image_str
            
            # Relative path - construct media URL
            # This handles cases where a file path string is stored
            media_prefix = settings.MEDIA_URL.rstrip("/")
            return f"{media_prefix}/{image_str.lstrip('/')}"
        
        # Case 4: Unknown type, try string conversion as last resort
        try:
            source_str = str(source).strip()
            if source_str and source_str != 'None' and source_str != '':
                # Full URL
                if source_str.startswith(('http://', 'https://')):
                    return source_str
                # CDN path
                if source_str.startswith('images/'):
                    return f'https://images.prathmeshsoni.works/{source_str}'
                # Construct media URL
                media_prefix = settings.MEDIA_URL.rstrip("/")
                return f"{media_prefix}/{source_str.lstrip('/')}"
        except Exception:
            pass
        
        return None
            
class Size(models.Model):
    name = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
            verbose_name_plural = 'Sizes'
    def __str__(self):
        return self.name

    
class Color(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
            verbose_name_plural = 'Colors'
    def __str__(self):
        return self.name


class ProductSizeNColor(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    size = models.ForeignKey(Size, on_delete=models.CASCADE)
    color = models.ForeignKey(Color, on_delete=models.CASCADE)
    stock_quantity = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
            verbose_name_plural = 'ProductSizeNColors'
    
    def __str__(self):
        return f'{self.product} - {self.size} | {self.color} | {self.stock_quantity}'


    
class SubProduct(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    description = models.TextField()
    image = models.ImageField(upload_to='images/products/', blank=True, null=True)
    product_size_color = models.ManyToManyField(ProductSizeNColor)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    # sizes = models.ManyToManyField(Size, through='SizeSubProduct')

    def get_stock_quantity(self):
        return sum([psc.stock_quantity for psc in self.product_size_color.all()])
    
    class Meta:
            verbose_name_plural = 'SubProducts'
    def __str__(self):
        return f'{self.product}'
    
    @property
    def image_url(self):
        """
        Provides a reliable image URL for SubProduct model.
        Handles both ImageField files (from Django admin) and URL strings (from custom admin).
        Falls back to Product's image if SubProduct doesn't have one.
        """
        # Priority 1: Check SubProduct's own image
        # Check both for existence and non-empty string
        if self.image and str(self.image).strip():
            url = self._get_image_url_from_source(self.image)
            if url and url.strip() and url != static('img/empty_cart.png'):
                return url
        
        # Priority 2: Fall back to Product's image
        if self.product and self.product.image_id and str(self.product.image_id).strip():
            url = self._get_image_url_from_source(self.product.image_id)
            if url and url.strip() and url != static('img/empty_cart.png'):
                return url
        
        # Priority 3: Return placeholder
        return static('img/empty_cart.png')
    
    def _get_image_url_from_source(self, source):
        """
        Helper method to extract image URL from various source types.
        Handles: ImageField objects (local file uploads), URL strings (remote uploads), file paths.
        Priority: ImageField objects first, then strings.
        """
        if not source:
            return None
        
        # Case 1: ImageField object (from Django admin upload - local file)
        # Check this FIRST because ImageField objects can sometimes be stringified
        # but we want to use their .url property for proper MEDIA_URL handling
        if hasattr(source, 'url') and not isinstance(source, str):
            try:
                # Django's ImageField.url property handles MEDIA_URL automatically
                # This is the most reliable method for local file uploads
                url = source.url
                if url:
                    return url
            except (ValueError, AttributeError, OSError):
                # File might not exist on disk, fall through to manual construction
                pass
        
        # Case 2: ImageField with name attribute (fallback for ImageField)
        if hasattr(source, 'name') and not isinstance(source, str):
            image_name = source.name
            if image_name and image_name.strip():
                image_name = image_name.strip()
                
                # If somehow a URL got stored in the name field
                if image_name.startswith(('http://', 'https://')):
                    return image_name
                
                # Construct URL manually from file path
                # Remove any leading slashes to ensure proper joining
                image_name = image_name.lstrip('/')
                media_prefix = settings.MEDIA_URL.rstrip("/")
                return f"{media_prefix}/{image_name}"
        
        # Case 3: String URL (from custom admin upload - remote server)
        if isinstance(source, str):
            image_str = source.strip()
            if not image_str:
                return None
            
            # Full URL already (http:// or https://)
            if image_str.startswith(('http://', 'https://')):
                return image_str
            
            # CDN path (images/prathmeshsoni.works)
            if image_str.startswith('images/'):
                return f'https://images.prathmeshsoni.works/{image_str}'
            
            # Absolute path already
            if image_str.startswith('/'):
                return image_str
            
            # Relative path - construct media URL
            # This handles cases where a file path string is stored
            media_prefix = settings.MEDIA_URL.rstrip("/")
            return f"{media_prefix}/{image_str.lstrip('/')}"
        
        # Case 4: Unknown type, try string conversion as last resort
        try:
            source_str = str(source).strip()
            if source_str and source_str != 'None' and source_str != '':
                # Full URL
                if source_str.startswith(('http://', 'https://')):
                    return source_str
                # CDN path
                if source_str.startswith('images/'):
                    return f'https://images.prathmeshsoni.works/{source_str}'
                # Construct media URL
                media_prefix = settings.MEDIA_URL.rstrip("/")
                return f"{media_prefix}/{source_str.lstrip('/')}"
        except Exception:
            pass
        
        return None
    
