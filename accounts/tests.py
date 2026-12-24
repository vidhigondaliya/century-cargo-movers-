from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AccountsWorkflowTests(TestCase):
    """Verify registration, login, role-based redirects, logout, and validation errors."""

    def test_registration_success_and_duplicate_email_rejection(self):
        resp = self.client.post(
            reverse('accounts:register'),
            {
                'username': 'newcustomer',
                'first_name': 'Asha',
                'last_name': 'Patel',
                'email': 'asha@example.com',
                'password1': 'CargoSecure2026!',
                'password2': 'CargoSecure2026!',
            },
        )
        self.assertRedirects(resp, reverse('accounts:login'))
        created = User.objects.get(username='newcustomer')
        self.assertFalse(created.is_staff)
        self.assertFalse(created.is_superuser)

        # Duplicate email should fail cleanly
        dup_resp = self.client.post(
            reverse('accounts:register'),
            {
                'username': 'anothercustomer',
                'first_name': 'Ravi',
                'last_name': 'Shah',
                'email': 'ASHA@example.com',
                'password1': 'CargoSecure2026!',
                'password2': 'CargoSecure2026!',
            },
        )
        self.assertEqual(dup_resp.status_code, 200)
        self.assertContains(dup_resp, 'already exists')

    def test_login_role_redirects_and_invalid_credentials(self):
        User.objects.create_user(
            username='cust1',
            email='c1@example.com',
            password='CargoSecure2026!',
            is_staff=False,
        )
        User.objects.create_user(
            username='staff1',
            email='s1@example.com',
            password='CargoSecure2026!',
            is_staff=True,
        )

        # Invalid password
        bad_login = self.client.post(
            reverse('accounts:login'),
            {'username': 'cust1', 'password': 'WrongPassword'},
        )
        self.assertEqual(bad_login.status_code, 200)
        self.assertContains(bad_login, 'Please enter a correct username and password')

        # Customer login redirects to customers:home
        cust_login = self.client.post(
            reverse('accounts:login'),
            {'username': 'cust1', 'password': 'CargoSecure2026!'},
        )
        self.assertRedirects(cust_login, reverse('customers:home'))

        # Logout requires POST
        self.assertEqual(self.client.get(reverse('accounts:logout')).status_code, 405)
        logout_resp = self.client.post(reverse('accounts:logout'))
        self.assertRedirects(logout_resp, reverse('core:home'))

        # Staff login redirects to administration:home
        staff_login = self.client.post(
            reverse('accounts:login'),
            {'username': 'staff1', 'password': 'CargoSecure2026!'},
        )
        self.assertRedirects(staff_login, reverse('administration:home'))

        # Open redirect via external next URL must be ignored
        self.client.post(reverse('accounts:logout'))
        safe_login = self.client.post(
            reverse('accounts:login'),
            {'username': 'cust1', 'password': 'CargoSecure2026!', 'next': 'https://evil.example.com/'},
        )
        self.assertRedirects(safe_login, reverse('customers:home'))
