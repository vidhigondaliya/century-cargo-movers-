import re
from django import forms
from django.utils import timezone

from .models import ContactInquiry, QuoteInquiry


TRACKING_CODE_PATTERN = re.compile(r'^[A-Za-z0-9-]{6,32}$')


def _validate_phone_digits(raw_phone: str, required: bool = False) -> str:
    """Validate that a phone string contains at least 7 digits when provided."""
    phone = raw_phone.strip()
    if not phone:
        if required:
            raise forms.ValidationError('Please provide a valid contact phone number.')
        return ''
    digits = re.sub(r'\D', '', phone)
    if len(digits) < 7 or len(digits) > 15:
        raise forms.ValidationError('Enter a valid phone number containing 7 to 15 digits.')
    return phone


class QuickTrackForm(forms.Form):
    """Form for validating public shipment tracking lookups."""

    tracking_code = forms.CharField(
        label='Shipment Tracking ID',
        max_length=32,
        strip=True,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'e.g. TRK-20261224-1001',
                'autocomplete': 'off',
            }
        ),
        help_text='Enter 6 to 32 alphanumeric characters or hyphens (e.g., TRK-20261224-1001).',
    )

    def clean_tracking_code(self):
        code = self.cleaned_data['tracking_code'].upper()
        if not TRACKING_CODE_PATTERN.match(code):
            raise forms.ValidationError(
                'Enter a valid tracking ID (6-32 letters, numbers, or hyphens only).'
            )
        return code


class ContactInquiryForm(forms.ModelForm):
    """Public contact inquiry form backed by ContactInquiry."""

    class Meta:
        model = ContactInquiry
        fields = ('full_name', 'email', 'phone', 'subject', 'message')
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your full name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'you@company.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+91 98765 43210 (optional)'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'How can our dispatch team help?'}),
            'message': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Share shipment route, timing, or service questions...'}
            ),
        }

    def clean_phone(self):
        return _validate_phone_digits(self.cleaned_data.get('phone', ''), required=False)


class QuoteRequestForm(forms.ModelForm):
    """Public quote-request form backed by QuoteInquiry."""

    class Meta:
        model = QuoteInquiry
        fields = (
            'contact_name',
            'email',
            'phone',
            'pickup_city',
            'delivery_city',
            'service_type',
            'estimated_weight_kg',
            'preferred_pickup_date',
            'cargo_notes',
        )
        labels = {
            'estimated_weight_kg': 'Estimated Weight (kg)',
            'preferred_pickup_date': 'Preferred Pickup Date',
            'cargo_notes': 'Cargo Description & Handling Notes',
        }
        widgets = {
            'contact_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Contact person or company'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'you@company.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+91 98765 43210'}),
            'pickup_city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Surat, Gujarat'}),
            'delivery_city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Mumbai, Maharashtra'}),
            'service_type': forms.Select(attrs={'class': 'form-control'}),
            'estimated_weight_kg': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0.1', 'placeholder': 'e.g. 250'}),
            'preferred_pickup_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'cargo_notes': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Dimensions, fragile handling, loading dock access, etc.'}
            ),
        }

    def clean_phone(self):
        return _validate_phone_digits(self.cleaned_data.get('phone', ''), required=True)

    def clean_estimated_weight_kg(self):
        weight = self.cleaned_data.get('estimated_weight_kg')
        if weight is None or weight <= 0:
            raise forms.ValidationError('Estimated cargo weight must be greater than zero.')
        return weight

    def clean_preferred_pickup_date(self):
        pickup_date = self.cleaned_data.get('preferred_pickup_date')
        if pickup_date and pickup_date < timezone.localdate():
            raise forms.ValidationError('Preferred pickup date cannot be in the past.')
        return pickup_date
