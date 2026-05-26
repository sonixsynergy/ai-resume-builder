from django.db import models
from resumes.models import UserResume


class Payment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    resume = models.OneToOneField(UserResume, on_delete=models.CASCADE, related_name='payment')
    payment_screenshot = models.ImageField(upload_to='payments/')
    payment_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=50)
    upi_transaction_id = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    admin_notes = models.TextField(blank=True)

    def __str__(self):
        return f"Payment for {self.resume.name} - {self.payment_status}"

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Payment'
        verbose_name_plural = 'Payments'
