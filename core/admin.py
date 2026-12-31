from django.contrib import admin

from .models import ContactInquiry, QuoteInquiry


@admin.register(ContactInquiry)
class ContactInquiryAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone', 'subject', 'created_at')
    search_fields = ('full_name', 'email', 'subject', 'message')
    list_filter = ('created_at',)
    readonly_fields = ('created_at',)


@admin.register(QuoteInquiry)
class QuoteInquiryAdmin(admin.ModelAdmin):
    list_display = (
        'reference_code',
        'contact_name',
        'pickup_city',
        'delivery_city',
        'service_type',
        'estimated_weight_kg',
        'preferred_pickup_date',
        'created_at',
    )
    search_fields = ('reference_code', 'contact_name', 'email', 'pickup_city', 'delivery_city')
    list_filter = ('service_type', 'preferred_pickup_date', 'created_at')
    readonly_fields = ('reference_code', 'created_at')
