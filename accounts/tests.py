from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AuthTests(TestCase):
    def test_register_logs_user_in(self):
        response = self.client.post(reverse('accounts:register'), {
            'username': 'newuser', 'password1': 'Tricky-pass-987', 'password2': 'Tricky-pass-987'})
        self.assertRedirects(response, reverse('blog:home'))
        self.assertTrue(User.objects.filter(username='newuser').exists())
        self.assertIn('_auth_user_id', self.client.session)

    def test_weak_password_rejected(self):
        self.client.post(reverse('accounts:register'), {
            'username': 'weak', 'password1': '12345678', 'password2': '12345678'})
        self.assertFalse(User.objects.filter(username='weak').exists())

    def test_login_and_logout(self):
        User.objects.create_user('carol', password='Tricky-pass-987')
        response = self.client.post(reverse('accounts:login'),
                                    {'username': 'carol', 'password': 'Tricky-pass-987'})
        self.assertRedirects(response, reverse('blog:home'))
        self.client.post(reverse('accounts:logout'))
        self.assertNotIn('_auth_user_id', self.client.session)
