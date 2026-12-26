from django.contrib.auth.decorators import login_required
from core.views import render_module_overview


@login_required
def home(request):
    """Customer Portal overview page."""
    return render_module_overview(
        request,
        module_name='Customer Portal',
        module_badge='customers app',
        module_description='Central hub for customers to manage profiles, submit transport requests, review quotations, and track active shipments.',
        module_role='Customer (Authenticated)',
        module_status='Active Portal Module',
        module_access_note='Requires authentication. Customers only see their own requests, quotations, bookings, and shipments.',
        planned_features=[
            'Customer summary dashboard with active request and shipment counts',
            'Saved pickup and delivery address book',
            'Historical consignment archive and contact profile management',
        ],
    )
