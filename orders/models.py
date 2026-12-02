from django.db import models

    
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

    address = models.TextField(blank=True)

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
    