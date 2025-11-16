from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from .models import MenuItem, Order, ContactMessage, FileUpload, Post


class AuthenticationTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user_data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'testpass123',
            'password_confirm': 'testpass123'
        }

    def test_user_registration(self):
        response = self.client.post('/api/auth/register/', self.user_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('user', response.data)

    def test_user_login(self):
        # First create a user
        User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        
        # Then try to login
        response = self.client.post('/api/auth/login/', {
            'username': 'testuser',
            'password': 'testpass123'
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('user', response.data)


class MenuItemTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.admin = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin123'
        )
        self.menu_item_data = {
            'name': 'Test Coffee',
            'description': 'A test coffee',
            'price': '5.99',
            'category': 'Coffee'
        }

    def test_create_menu_item_as_admin(self):
        self.client.force_authenticate(user=self.admin)
        response = self.client.post('/api/menu/', self.menu_item_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_list_menu_items(self):
        MenuItem.objects.create(**self.menu_item_data)
        response = self.client.get('/api/menu/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)


class OrderTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.order_data = {
            'customer_name': 'John Doe',
            'customer_email': 'john@example.com',
            'items': [{'name': 'Coffee', 'quantity': 2}],
            'total_amount': '10.00'
        }

    def test_create_order(self):
        response = self.client.post('/api/orders/', self.order_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)


class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_menu_item_creation(self):
        menu_item = MenuItem.objects.create(
            name='Test Coffee',
            description='A test coffee',
            price=5.99,
            category='Coffee'
        )
        self.assertEqual(str(menu_item), 'Test Coffee')

    def test_order_creation(self):
        order = Order.objects.create(
            user=self.user,
            customer_name='Test User',
            customer_email='test@example.com',
            items=[],
            total_amount=10.00
        )
        self.assertEqual(order.status, 'pending')

    def test_post_creation(self):
        post = Post.objects.create(
            title='Test Post',
            content='This is a test post',
            author=self.user
        )
        self.assertEqual(str(post), 'Test Post')
        self.assertFalse(post.is_published)
