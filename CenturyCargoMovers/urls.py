"""
URL configuration for CenturyCargoMovers project.

Routes public core pages and all modular transport management apps,
and serves user-uploaded media in development mode.
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('', include('core.urls')),
    path('accounts/', include('accounts.urls')),
    path('customers/', include('customers.urls')),
    path('requests/', include('transport_requests.urls')),
    path('quotations/', include('quotations.urls')),
    path('bookings/', include('bookings.urls')),
    path('shipments/', include('shipments.urls')),
    path('administration/', include('administration.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
