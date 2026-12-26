from django.contrib.auth.decorators import login_required
from core.views import render_module_overview


@login_required
def home(request):
    """Transport Requests module overview page."""
    return render_module_overview(
        request,
        module_name='Transport Requests',
        module_badge='transport_requests app',
        module_description='Structured cargo intake capturing pickup/delivery addresses, schedules, cargo categories, weight, dimensions, and handling notes.',
        module_role='Customer (Submit / View Own) & Transport Staff (Triage Queue)',
        module_status='Active Portal Module',
        module_access_note='Requires authentication. Customers submit requests; Transport Staff triage incoming submissions.',
        planned_features=[
            'Multi-section transport request intake form with cargo validation',
            'Unique Request Reference IDs (REQ-YYYYMMDD-XXXX)',
            'Staff triage queue with status filtering and clarification notes',
        ],
    )
