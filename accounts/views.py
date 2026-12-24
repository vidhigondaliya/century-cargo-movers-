from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms import CustomerRegistrationForm, StyledAuthenticationForm


def _resolve_user_role(user) -> str:
    """Return a human-readable role label for an authenticated user."""
    if user.is_superuser:
        return 'Administrator'
    if user.is_staff:
        return 'Transport Staff'
    return 'Customer'


def _resolve_dashboard_route(user) -> str:
    """Return the named URL for the user's primary portal."""
    if user.is_staff or user.is_superuser:
        return 'administration:home'
    return 'customers:home'


def accounts_home(request):
    """Render the accounts overview page."""
    role = _resolve_user_role(request.user) if request.user.is_authenticated else 'Guest'
    return render(request, 'accounts/home.html', {'user_role': role})


def login_view(request):
    """Authenticate a user and route them safely to their portal."""
    if request.user.is_authenticated:
        return redirect(_resolve_dashboard_route(request.user))

    if request.method == 'POST':
        form = StyledAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}.')
            next_url = request.POST.get('next') or request.GET.get('next')
            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)
            return redirect(_resolve_dashboard_route(user))
    else:
        form = StyledAuthenticationForm(request)

    return render(
        request,
        'accounts/login.html',
        {
            'form': form,
            'next': request.GET.get('next', ''),
        },
    )


@require_POST
def logout_view(request):
    """Terminate the current session and return to the home page."""
    logout(request)
    messages.info(request, 'You have been signed out.')
    return redirect('core:home')


def register_view(request):
    """Register a standard customer account (non-staff)."""
    if request.user.is_authenticated:
        return redirect('accounts:profile')

    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_staff = False
            user.is_superuser = False
            user.save()
            messages.success(request, 'Account created successfully. Please sign in.')
            return redirect('accounts:login')
    else:
        form = CustomerRegistrationForm()

    return render(request, 'accounts/register.html', {'form': form})


@login_required
def profile_view(request):
    """Display the signed-in user's account and role information."""
    return render(
        request,
        'accounts/profile.html',
        {
            'user_role': _resolve_user_role(request.user),
        },
    )


@login_required
def dashboard_redirect(request):
    """Route authenticated users to the portal matching their role."""
    return redirect(_resolve_dashboard_route(request.user))
