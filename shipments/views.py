from django.contrib.auth.decorators import login_required
from core.views import render_module_overview


@login_required
def home(request):
    """Shipments module overview page."""
    return render_module_overview(
        request,
        module_name='Shipments & Live Tracking',
        module_badge='shipments app',
        module_description='Tracks confirmed consignments across pickup, in-transit, out-for-delivery, and delivered milestones with timestamped status history.',
        module_role='Transport Staff (Update Statuses) & Customer (Live Timeline)',
        module_status='Active Portal Module',
        module_access_note='Requires authentication for management views; public lookup via Tracking ID is available on Quick Track.',
        planned_features=[
            'Immutable ShipmentStatusLog tracking every milestone transition',
            'Delay/exception logging with operational remarks',
            'Proof-of-delivery attachment support under media/',
        ],
    )
