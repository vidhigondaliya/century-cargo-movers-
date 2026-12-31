from django.db import models
from django.utils import timezone


class ContactInquiry(models.Model):
    """Stores public contact form inquiries submitted by website visitors."""

    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=25, blank=True)
    subject = models.CharField(max_length=160)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Contact Inquiry'
        verbose_name_plural = 'Contact Inquiries'

    def __str__(self):
        return f'{self.full_name} - {self.subject}'


class QuoteInquiry(models.Model):
    """Stores public quote request submissions before customer portal onboarding."""

    SERVICE_CHOICES = [
        ('ftl', 'Full Truckload (FTL)'),
        ('ltl', 'Part-Load / LTL Consolidation'),
        ('express', 'Express Point-to-Point Cargo'),
        ('fragile', 'Fragile & High-Value Equipment'),
        ('industrial', 'Industrial & Palletized Freight'),
    ]

    reference_code = models.CharField(max_length=24, unique=True, editable=False)
    contact_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=25)
    pickup_city = models.CharField(max_length=120)
    delivery_city = models.CharField(max_length=120)
    service_type = models.CharField(max_length=24, choices=SERVICE_CHOICES, default='ftl')
    estimated_weight_kg = models.DecimalField(max_digits=10, decimal_places=2)
    preferred_pickup_date = models.DateField()
    cargo_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Quote Inquiry'
        verbose_name_plural = 'Quote Inquiries'

    def save(self, *args, **kwargs):
        if not self.reference_code:
            date_part = timezone.localdate().strftime('%Y%m%d')
            prefix = f'QT-{date_part}-'
            latest = (
                QuoteInquiry.objects.filter(reference_code__startswith=prefix)
                .order_by('-reference_code')
                .values_list('reference_code', flat=True)
                .first()
            )
            next_seq = int(latest.rsplit('-', 1)[-1]) + 1 if latest else 1
            self.reference_code = f'{prefix}{next_seq:04d}'
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.reference_code} ({self.pickup_city} -> {self.delivery_city})'
