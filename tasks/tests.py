from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework.authtoken.models import Token
from .models import Task

class TaskAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        Task.objects.create(title='Test Task 1', description='Desc 1', is_completed=False)
        Task.objects.create(title='Test Task 2', description='Desc 2', is_completed=True)

    def test_get_tasks(self):
        response = self.client.get('/api/tasks/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data['results']), 2)

    def test_create_task(self):
        data = {'title': 'New Task', 'description': 'New Desc', 'is_completed': False}
        response = self.client.post('/api/tasks/', data)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Task.objects.count(), 3)
    def test_auth_required(self):
        self.client.credentials()
        response = self.client.get('/api/tasks/')
        self.assertEqual(response.status_code, 401)

