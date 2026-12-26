from django.apps import apps
from django.conf import settings
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class ProjectSetupAndCorePagesTests(TestCase):
    """Verify project initialization, core pages, forms, permissions, and responsive shell."""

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

    def test_public_pages_success_and_responsive_shell(self):
        for route_name in ('core:home', 'core:services', 'core:workflow', 'core:quick_track'):
            response = self.client.get(reverse(route_name))
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, 'name="viewport"')
            self.assertContains(response, 'data-nav-toggle')
            self.assertContains(response, 'css/styles.css')
            self.assertContains(response, 'images/logo.svg')

        home_resp = self.client.get(reverse('core:home'))
        self.assertContains(home_resp, 'Connected')
        self.assertNotContains(home_resp, 'Week 1')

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

        empty_resp = self.client.post(
            reverse('core:quick_track'),
            {'tracking_code': '   '},
        )
        self.assertEqual(empty_resp.status_code, 200)
        self.assertContains(empty_resp, 'This field is required')

    def test_protected_modules_require_login_and_admin_requires_staff(self):
        protected_routes = [
            'customers:home',
            'transport_requests:home',
            'quotations:home',
            'bookings:home',
            'shipments:home',
            'administration:home',
            'accounts:profile',
        ]
        login_url = reverse('accounts:login')
        for route_name in protected_routes:
            resp = self.client.get(reverse(route_name))
            self.assertEqual(resp.status_code, 302)
            self.assertTrue(resp.url.startswith(login_url))

        # Customer can access operational portal pages, but gets 403 on administration
        self.client.force_login(self.customer)
        for route_name in (
            'customers:home',
            'transport_requests:home',
            'quotations:home',
            'bookings:home',
            'shipments:home',
        ):
            self.assertEqual(self.client.get(reverse(route_name)).status_code, 200)

        admin_denied = self.client.get(reverse('administration:home'))
        self.assertEqual(admin_denied.status_code, 403)

        # Staff user can access administration
        self.client.force_login(self.staff_user)
        self.assertEqual(self.client.get(reverse('administration:home')).status_code, 200)

    def test_unknown_route_returns_404(self):
        resp = self.client.get('/nonexistent-route-check/')
        self.assertEqual(resp.status_code, 404)
