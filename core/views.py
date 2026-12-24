from django.apps import apps
from django.conf import settings
from django.db import connection
from django.db.utils import OperationalError
from django.shortcuts import render

from .forms import QuickTrackForm


PROJECT_MODULES = [
    'core',
    'accounts',
    'customers',
    'transport_requests',
    'quotations',
    'bookings',
    'shipments',
    'administration',
]


def _database_is_connected() -> bool:
    """Return True if the default SQLite database responds to a connection check."""
    try:
        connection.ensure_connection()
        return True
    except OperationalError:
        return False


def render_module_overview(request, *, module_name, module_badge, module_description, module_role, module_status, module_access_note, planned_features):
    """Shared renderer for Week 1 initialized module overview pages."""
    return render(
        request,
        'module_overview.html',
        {
            'module_name': module_name,
            'module_badge': module_badge,
            'module_description': module_description,
            'module_role': module_role,
            'module_status': module_status,
            'module_access_note': module_access_note,
            'planned_features': planned_features,
        },
    )


def home(request):
    """Render the Century Cargo Movers landing page with system setup status."""
    registered_apps = [
        app_config.name
        for app_config in apps.get_app_configs()
        if app_config.name in PROJECT_MODULES
    ]
    folders_configured = {
        'templates': any(d.exists() for d in settings.TEMPLATES[0]['DIRS']),
        'static': any(d.exists() for d in settings.STATICFILES_DIRS),
        'media': settings.MEDIA_ROOT.exists(),
    }
    return render(
        request,
        'core/home.html',
        {
            'db_connected': _database_is_connected(),
            'registered_apps': registered_apps,
            'folders_configured': folders_configured,
        },
    )


def services(request):
    """Display Century Cargo Movers freight service categories and fleet classes."""
    cargo_categories = [
        ('General Commercial Freight', 'Boxed goods, retail stock, and non-perishable commercial cargo.'),
        ('Fragile & High-Value Goods', 'Electronics, glassware, and equipment with protective handling.'),
        ('Palletized & Bulk Loads', 'Standardized pallets and warehouse-to-warehouse freight.'),
        ('Scheduled Commercial Moves', 'Time-bound B2B consignments with milestone tracking.'),
    ]
    fleet_classes = [
        ('Light Cargo Van', 'Ideal for urban parcel batches and urgent point-to-point deliveries.'),
        ('14ft Closed Box Truck', 'Weather-protected mid-volume freight across regional corridors.'),
        ('20ft Container Truck', 'Heavy commercial and palletized long-haul transport.'),
        ('Flatbed Carrier', 'Oversized industrial machinery and construction materials.'),
    ]
    return render(
        request,
        'core/services.html',
        {
            'cargo_categories': cargo_categories,
            'fleet_classes': fleet_classes,
        },
    )


def workflow(request):
    """Display the end-to-end transport request, quotation, booking, and tracking flow."""
    workflow_steps = [
        ('1. Transport Request', 'Customer', 'Submits pickup, delivery, cargo weight, dimensions, and handling notes.'),
        ('2. Quotation Review', 'Transport Staff', 'Evaluates cargo specifications and sends an itemized price quote.'),
        ('3. Booking Confirmation', 'Customer', 'Reviews quote terms and confirms booking to generate a Tracking ID.'),
        ('4. Dispatch & Live Tracking', 'Transport Staff', 'Assigns transport resources and logs real-time pickup-to-delivery milestones.'),
        ('5. Operations Oversight', 'Administrator', 'Monitors customer records, staff permissions, SLAs, and active shipments.'),
    ]
    return render(request, 'core/workflow.html', {'workflow_steps': workflow_steps})


def quick_track(request):
    """Validate public shipment tracking ID lookups."""
    lookup_result = None
    if request.method == 'POST':
        form = QuickTrackForm(request.POST)
        if form.is_valid():
            lookup_result = {
                'tracking_code': form.cleaned_data['tracking_code'],
                'status': 'Shipment Tracking Module Ready (Week 1 Initialization)',
                'detail': (
                    'Tracking ID format is valid. Live shipment records will be queried '
                    'from the Shipments ORM once shipment models are introduced in the next sprint.'
                ),
            }
    else:
        form = QuickTrackForm()

    return render(
        request,
        'core/quick_track.html',
        {
            'form': form,
            'lookup_result': lookup_result,
        },
    )
