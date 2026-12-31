from django.shortcuts import render

from core.models import ContactInquiry, QuoteInquiry
from core.permissions import staff_or_admin_required
from core.views import render_module_overview


@staff_or_admin_required
def home(request):
    """Administration portal overview (restricted to Staff and Administrators)."""
    return render_module_overview(
        request,
        module_name='Administration Dashboard',
        module_badge='administration app',
        module_description='Executive oversight for managing customer records, Transport Staff accounts/permissions, request pipelines, and shipment SLAs.',
        module_role='Administrator / Authorized Staff Only',
        module_status='Active Portal Module',
        module_access_note='Strictly restricted to Staff and Administrator accounts. Standard Customer accounts receive HTTP 403.',
        planned_features=[
            'Customer account directory, history review, and status controls',
            'Transport Staff account provisioning and permission management',
            'Global request, quotation, booking, and shipment SLA monitoring',
        ],
    )


@staff_or_admin_required
def inquiries(request):
    """Display public Contact and Quote inquiries to authorized Staff/Administrators."""
    return render(
        request,
        'administration/inquiries.html',
        {
            'quote_inquiries': QuoteInquiry.objects.all()[:25],
            'contact_inquiries': ContactInquiry.objects.all()[:25],
        },
    )
