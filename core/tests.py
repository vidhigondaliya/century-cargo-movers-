from datetime import timedelta

from django.apps import apps
from django.conf import settings
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import ContactInquiry, QuoteInquiry


class PublicWebsiteAndPermissionsTests(TestCase):
    """Verify Week 2 public website pages, inquiry forms, permissions, and responsive layout."""

    def setUp(self):
        self.customer = User.objects.create_user(
            username='cust_user',
            email='cust@example.com',
            password='StrongPassword123!',
            is_staff=False,
            is_superuser=False,
        )
        self.staff_user = User.objects.create_user(
            username='staff_user',
            email='staff@example.com',
            password='StrongPassword123!',
            is_staff=True,
            is_superuser=False,
        )

    def test_all_project_apps_and_folders_registered(self):
        expected_apps = {
            'core',
            'accounts',
            'customers',
            'transport_requests',
            'quotations',
            'bookings',
            'shipments',
            'administration',
        }
        installed_names = {cfg.name for cfg in apps.get_app_configs()}
        self.assertTrue(expected_apps.issubset(installed_names))
        self.assertTrue(any(d.exists() for d in settings.TEMPLATES[0]['DIRS']))
        self.assertTrue(any(d.exists() for d in settings.STATICFILES_DIRS))
        self.assertTrue(settings.MEDIA_ROOT.exists())

    def test_public_website_pages_and_responsive_layout(self):
        public_routes = (
            'core:home',
            'core:about',
            'core:services',
            'core:service_areas',
            'core:contact',
            'core:request_quote',
            'core:workflow',
            'core:quick_track',
        )
        for route_name in public_routes:
            response = self.client.get(reverse(route_name))
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, 'name="viewport"')
            self.assertContains(response, 'data-nav-toggle')
            self.assertContains(response, 'css/styles.css')
            self.assertContains(response, 'images/logo.svg')
            self.assertContains(response, 'support@centurycargomovers.com')

        home_resp = self.client.get(reverse('core:home'))
        self.assertContains(home_resp, reverse('core:request_quote'))
        self.assertContains(home_resp, reverse('transport_requests:home'))
        self.assertContains(home_resp, reverse('accounts:register'))
        self.assertNotContains(home_resp, 'Week 1')

    def test_contact_inquiry_success_and_invalid_inputs(self):
        # Invalid submission: bad email, short phone, empty subject/message
        bad_resp = self.client.post(
            reverse('core:contact'),
            {
                'full_name': 'Meera Joshi',
                'email': 'not-an-email',
                'phone': '123',
                'subject': '',
                'message': '',
            },
        )
        self.assertEqual(bad_resp.status_code, 200)
        self.assertEqual(ContactInquiry.objects.count(), 0)
        self.assertContains(bad_resp, 'Enter a valid email address')
        self.assertContains(bad_resp, '7 to 15 digits')

        # Valid submission
        good_resp = self.client.post(
            reverse('core:contact'),
            {
                'full_name': 'Meera Joshi',
                'email': 'meera@example.com',
                'phone': '+91 98765 43210',
                'subject': 'Bulk Textile Shipment Inquiry',
                'message': 'Need weekly pickup from Surat to Mumbai.',
            },
            follow=True,
        )
        self.assertRedirects(good_resp, reverse('core:contact'))
        self.assertEqual(ContactInquiry.objects.count(), 1)
        self.assertContains(good_resp, 'Thank you for contacting Century Cargo Movers')

    def test_quote_request_success_and_invalid_inputs(self):
        past_date = (timezone.localdate() - timedelta(days=1)).isoformat()
        future_date = (timezone.localdate() + timedelta(days=2)).isoformat()

        # Invalid submission: past date, zero weight, short phone
        bad_resp = self.client.post(
            reverse('core:request_quote'),
            {
                'contact_name': 'Karan Desai',
                'email': 'karan@example.com',
                'phone': '999',
                'pickup_city': 'Surat',
                'delivery_city': 'Pune',
                'service_type': 'ftl',
                'estimated_weight_kg': '0',
                'preferred_pickup_date': past_date,
                'cargo_notes': 'Pallets',
            },
        )
        self.assertEqual(bad_resp.status_code, 200)
        self.assertEqual(QuoteInquiry.objects.count(), 0)
        self.assertContains(bad_resp, 'greater than zero')
        self.assertContains(bad_resp, 'cannot be in the past')
        self.assertContains(bad_resp, '7 to 15 digits')

        # Valid submission
        good_resp = self.client.post(
            reverse('core:request_quote'),
            {
                'contact_name': 'Karan Desai',
                'email': 'karan@example.com',
                'phone': '+91 98250 11223',
                'pickup_city': 'Surat',
                'delivery_city': 'Pune',
                'service_type': 'ftl',
                'estimated_weight_kg': '1250.50',
                'preferred_pickup_date': future_date,
                'cargo_notes': '12 wrapped pallets',
            },
        )
        self.assertEqual(good_resp.status_code, 200)
        self.assertEqual(QuoteInquiry.objects.count(), 1)
        created = QuoteInquiry.objects.first()
        self.assertTrue(created.reference_code.startswith('QT-'))
        self.assertContains(good_resp, created.reference_code)

    def test_quick_track_valid_and_invalid_inputs(self):
        valid_resp = self.client.post(
            reverse('core:quick_track'),
            {'tracking_code': 'trk-20261224-1001'},
        )
        self.assertEqual(valid_resp.status_code, 200)
        self.assertContains(valid_resp, 'TRK-20261224-1001')

        invalid_short = self.client.post(
            reverse('core:quick_track'),
            {'tracking_code': '123'},
        )
        self.assertEqual(invalid_short.status_code, 200)
        self.assertContains(invalid_short, 'Enter a valid tracking ID')

        invalid_chars = self.client.post(
            reverse('core:quick_track'),
            {'tracking_code': '<script>alert(1)</script>'},
        )
        self.assertEqual(invalid_chars.status_code, 200)
        self.assertContains(invalid_chars, 'Enter a valid tracking ID')

    def test_protected_modules_and_inquiries_permissions(self):
        protected_routes = [
            'customers:home',
            'transport_requests:home',
            'quotations:home',
            'bookings:home',
            'shipments:home',
            'administration:home',
            'administration:inquiries',
            'accounts:profile',
        ]
        login_url = reverse('accounts:login')
        for route_name in protected_routes:
            resp = self.client.get(reverse(route_name))
            self.assertEqual(resp.status_code, 302)
            self.assertTrue(resp.url.startswith(login_url))

        # Customer can access customer/request/quote/booking/shipment modules,
        # but is blocked (403) from administration dashboard and public inquiries log.
        self.client.force_login(self.customer)
        for route_name in (
            'customers:home',
            'transport_requests:home',
            'quotations:home',
            'bookings:home',
            'shipments:home',
        ):
            self.assertEqual(self.client.get(reverse(route_name)).status_code, 200)

        self.assertEqual(self.client.get(reverse('administration:home')).status_code, 403)
        self.assertEqual(self.client.get(reverse('administration:inquiries')).status_code, 403)

        # Staff user can view administration dashboard and submitted inquiries
        QuoteInquiry.objects.create(
            contact_name='Test Shipper',
            email='shipper@example.com',
            phone='9876543210',
            pickup_city='Ahmedabad',
            delivery_city='Mumbai',
            service_type='express',
            estimated_weight_kg='450',
            preferred_pickup_date=timezone.localdate() + timedelta(days=1),
        )
        self.client.force_login(self.staff_user)
        self.assertEqual(self.client.get(reverse('administration:home')).status_code, 200)
        inquiries_resp = self.client.get(reverse('administration:inquiries'))
        self.assertEqual(inquiries_resp.status_code, 200)
        self.assertContains(inquiries_resp, 'Test Shipper')

    def test_unknown_route_returns_404(self):
        resp = self.client.get('/nonexistent-route-check/')
        self.assertEqual(resp.status_code, 404)
