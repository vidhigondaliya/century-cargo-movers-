from django.contrib import messages
from django.db import connection
from django.db.utils import OperationalError
from django.shortcuts import redirect, render

from .forms import ContactInquiryForm, QuickTrackForm, QuoteRequestForm


COMPANY_CONTACT = {
    'company_name': 'Century Cargo Movers',
    'address': 'Plot 42, Ring Road Freight Terminal, Surat, Gujarat 395002',
    'phone': '+91 261 555 0190',
    'dispatch_phone': '+91 261 555 0195',
    'email': 'support@centurycargomovers.com',
    'hours': 'Monday – Saturday, 08:00 AM – 08:00 PM IST',
}


def _database_is_connected() -> bool:
    """Return True if the default SQLite database responds to a connection check."""
    try:
        connection.ensure_connection()
        return True
    except OperationalError:
        return False


def render_module_overview(
    request,
    *,
    module_name,
    module_badge,
    module_description,
    module_role,
    module_status,
    module_access_note,
    planned_features,
):
    """Shared renderer for portal module overview pages."""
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
    """Render the Century Cargo Movers public home page."""
    featured_services = [
        ('Full Truckload (FTL)', 'Dedicated trucks for large commercial consignments with direct door-to-door transit.'),
        ('Part-Load / LTL Freight', 'Cost-effective consolidated shipping for palletized and medium-volume business cargo.'),
        ('Express Point-to-Point', 'Priority scheduled pickups and time-sensitive inter-city cargo movement.'),
        ('Fragile & Equipment Care', 'Protective crating, cushioned strapping, and supervised loading for sensitive goods.'),
    ]
    coverage_highlights = [
        ('Western Industrial Corridor', 'Surat, Ahmedabad, Vadodara, Vapi, Mumbai, Pune'),
        ('Northern & Central Lanes', 'Delhi NCR, Jaipur, Indore, Nagpur'),
        ('Southern Logistics Hubs', 'Bengaluru, Chennai, Hyderabad'),
    ]
    return render(
        request,
        'core/home.html',
        {
            'featured_services': featured_services,
            'coverage_highlights': coverage_highlights,
            'contact': COMPANY_CONTACT,
            'db_connected': _database_is_connected(),
        },
    )


def about(request):
    """Render the About Century Cargo Movers page."""
    pillars = [
        ('Safety-First Cargo Handling', 'Every shipment undergoes weight, dimension, and packaging verification prior to dispatch.'),
        ('Transparent Freight Quoting', 'Clear, itemized quotations before booking confirmation—no hidden transit surcharges.'),
        ('Milestone Tracking Visibility', 'Structured status updates from pickup scheduling through final delivery.'),
        ('Role-Driven Operations', 'Dedicated portals for Customers, Transport Staff, and Administrators.'),
    ]
    return render(
        request,
        'core/about.html',
        {
            'pillars': pillars,
            'contact': COMPANY_CONTACT,
        },
    )


def services(request):
    """Display Century Cargo Movers transport service descriptions, cargo categories, and fleet."""
    service_offerings = [
        (
            'Full Truckload (FTL)',
            'Dedicated vehicle allocation for high-volume factory, warehouse, or commercial shipments requiring direct origin-to-destination movement.',
            'Best for 3+ tons or full-container loads',
        ),
        (
            'Part-Load / LTL Consolidation',
            'Pay only for the cargo space you use while benefiting from scheduled trunk-line departures and hub consolidation.',
            'Best for 100 kg – 2,500 kg consignments',
        ),
        (
            'Express Commercial Cargo',
            'Priority pickup windows and accelerated highway routing for urgent spare parts, retail restocks, and time-critical B2B goods.',
            'Next-day / priority corridor transit',
        ),
        (
            'Fragile & Specialized Handling',
            'Supervised loading, shock-protected placement, and moisture-safe enclosed containers for electronics, medical, or laboratory equipment.',
            'High-care enclosed transport',
        ),
    ]
    cargo_categories = [
        ('General Commercial Freight', 'Boxed goods, retail stock, textiles, and non-perishable commercial cargo.'),
        ('Fragile & High-Value Goods', 'Electronics, precision instruments, and delicate equipment with protective handling.'),
        ('Palletized & Bulk Loads', 'Standardized pallets and warehouse-to-warehouse industrial freight.'),
        ('Scheduled Business Moves', 'Recurring B2B consignments with milestone tracking and dispatch coordination.'),
    ]
    fleet_classes = [
        ('Light Cargo Van (Up to 1.5 Tons)', 'Urban pickups, parcel batches, and rapid point-to-point deliveries.'),
        ('14ft Closed Box Truck (Up to 3.5 Tons)', 'Weather-protected mid-volume freight across regional corridors.'),
        ('20ft Container Truck (Up to 9 Tons)', 'Heavy commercial and palletized long-haul transport.'),
        ('Flatbed & Heavy Carrier (15+ Tons)', 'Oversized industrial machinery and structural cargo.'),
    ]
    return render(
        request,
        'core/services.html',
        {
            'service_offerings': service_offerings,
            'cargo_categories': cargo_categories,
            'fleet_classes': fleet_classes,
        },
    )


def service_areas(request):
    """Display pickup and delivery service coverage regions and transit lanes."""
    coverage_zones = [
        {
            'region': 'West India Core Hub (Daily Departures)',
            'cities': 'Surat, Ahmedabad, Vadodara, Bharuch, Vapi, Rajkot, Mumbai, Navi Mumbai, Thane, Pune, Nashik',
            'pickup_window': 'Same-day pickup available for bookings confirmed before 12:00 PM',
            'transit_sla': '1 – 2 business days',
        },
        {
            'region': 'North & Central Express Corridors',
            'cities': 'Delhi NCR, Gurugram, Noida, Jaipur, Udaipur, Indore, Bhopal, Nagpur',
            'pickup_window': 'Scheduled next-morning dispatch windows',
            'transit_sla': '2 – 4 business days',
        },
        {
            'region': 'South India Commercial Hubs',
            'cities': 'Bengaluru, Chennai, Hyderabad, Coimbatore, Kochi',
            'pickup_window': 'Scheduled container & part-load departures',
            'transit_sla': '3 – 5 business days',
        },
    ]
    return render(
        request,
        'core/service_areas.html',
        {
            'coverage_zones': coverage_zones,
            'contact': COMPANY_CONTACT,
        },
    )


def contact(request):
    """Display contact details and handle ContactInquiry submissions."""
    if request.method == 'POST':
        form = ContactInquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Thank you for contacting Century Cargo Movers. Our dispatch team will respond shortly.',
            )
            return redirect('core:contact')
    else:
        form = ContactInquiryForm()

    return render(
        request,
        'core/contact.html',
        {
            'form': form,
            'contact': COMPANY_CONTACT,
        },
    )


def request_quote(request):
    """Handle public Request a Quote submissions and link visitors to registration/portal."""
    if request.method == 'POST':
        form = QuoteRequestForm(request.POST)
        if form.is_valid():
            inquiry = form.save()
            messages.success(
                request,
                f'Quote request submitted ({inquiry.reference_code}). Register or sign in to track quotations online.',
            )
            return render(
                request,
                'core/request_quote.html',
                {
                    'form': QuoteRequestForm(),
                    'submitted_inquiry': inquiry,
                },
            )
    else:
        form = QuoteRequestForm()

    return render(
        request,
        'core/request_quote.html',
        {
            'form': form,
            'submitted_inquiry': None,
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
                'status': 'Valid Tracking ID Format',
                'detail': (
                    'Tracking ID format is verified. Live consignment status updates '
                    'will appear here once shipment dispatch records are active.'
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
