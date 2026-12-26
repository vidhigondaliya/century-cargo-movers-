from django.contrib.auth.decorators import login_required
from core.views import render_module_overview


@login_required
def home(request):
    """Bookings module overview page."""
    return render_module_overview(
        request,
        module_name='Bookings & Dispatch',
        module_badge='bookings app',
        module_description='Manages confirmed customer bookings, pickup scheduling, and vehicle/driver resource assignment.',
        module_role='Customer (View Confirmed) & Transport Staff (Dispatch Scheduling)',
        module_status='Active Portal Module',
        module_access_note='Requires authentication. Bookings are generated upon quotation acceptance.',
        planned_features=[
            'Unique Booking Reference IDs (BKG-YYYYMMDD-XXXX)',
            'Vehicle class and driver assignment for confirmed pickups',
            'Dispatch readiness checklist and schedule confirmation',
        ],
    )
