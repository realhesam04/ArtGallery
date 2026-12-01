from django.db import models

class Category(models.Mode):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
        ordering = ['name']

    def __str__(self):
        return self.name
    

class Artwork(models.Model):
    
    class Status(models.TextChoices):
        AVAILABLE = 'available', 'Available'
        SOLD = 'sold', 'Sold'
        UNAVAILABLE = 'unavailable', 'Unavailable'
    
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='artworks'
    )

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()

    price = models.PositiveIntegerField(
        null=True,
        blank=True,
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.AVAILABLE
    )

    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Artwork'
        verbose_name_plural = 'Artworks'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
class ArtworkImage(models.Model):

    artwork = models.ForeignKey(
        Artwork,
        on_delete=models.CASCADE,
        related_name='images'
    )
    image = models.ImageField(
        upload_to='artworks/%Y/%m/'
    )

    alt_txt = models.CharField(
        max_length=200,
        null=True
        )
    
    order = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = 'Artwork Image'
        verbose_name_plural = 'Artwork Images'
        ordering = ['order']

    def __str__(self):
        return f'{self.artwork.title} - image'
    
class CommissionRequest(models.Model):

    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        APPROVED = 'approved', 'Approved'
        IN_PROGRESS = 'in_progress', 'In Progress'
        COMPLETED = 'completed', 'Completed'
        REJECTED = 'rejected', 'Rejected'

    customer_name = models.CharField(max_length=150)

    phone = models.CharField(max_length=20)

    email = models.EmailField(blank=True)

    description = models.TextField()

    reference_image = models.ImageField(
        upload_to='commission_request/%Y/%m/',
        blank=True,
        null=True,
    )

    budget = models.PositiveIntegerField(
        blank=True,
        null=True,
    )
    
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    created_at = models.DateTimeField(auto_now_add=True)

    
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Commission Request'
        verbose_name_plural = 'Commission Requests'
        ordering = ['-created_at']
    
    def __str__(self):
        return f'{self.customer_name} - {self.phone}'
    