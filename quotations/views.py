from django.contrib.auth.decorators import login_required
from core.views import render_module_overview


@login_required
def home(request):
    """Quotations module overview page."""
    return render_module_overview(
        request,
        module_name='Quotations',
        module_badge='quotations app',
        module_description='Freight quotation preparation by Transport Staff and transparent quote review, acceptance, or revision requests by Customers.',
        module_role='Transport Staff (Create / Issue) & Customer (Accept / Decline / Revise)',
        module_status='Active Portal Module',
        module_access_note='Requires authentication. Only Transport Staff/Admin can issue quotes; Customers respond to their own quotes.',
        planned_features=[
            'Itemized freight pricing, transit estimate, and quote validity window',
            'Customer Accept, Request Revision, and Decline workflow actions',
            'Quote conversion directly into Confirmed Bookings',
        ],
    )
