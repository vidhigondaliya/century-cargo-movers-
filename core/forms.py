import re
from django import forms


TRACKING_CODE_PATTERN = re.compile(r'^[A-Za-z0-9-]{6,32}$')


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
