import os
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from .models import Task

User = get_user_model()


class HealthCheckTests(TestCase):
    def test_health_check_endpoint_returns_healthy(self):
        os.environ["APP_ENV"] = "testing"
        response = self.client.get(reverse("health_check"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(data["status"], "healthy")
        self.assertEqual(data["environment"], "testing")
        self.assertEqual(data["database"], "connected")


class TaskCleanCodeTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.alice = User.objects.create_user(
            username="alice",
            password="password123",
        )
        self.bob = User.objects.create_user(
            username="bob",
            password="password123",
        )

    def test_unauthenticated_user_cannot_access_tasks(self):
        response = self.client.get(reverse("task_list_create"))
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_authenticated_user_can_create_valid_task(self):
        self.client.force_authenticate(user=self.alice)
        payload = {
            "title": "Finaliser la revue de code",
            "priority": Task.PRIORITY_URGENT,
        }
        response = self.client.post(reverse("task_list_create"), payload)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Task.objects.count(), 1)
        self.assertEqual(Task.objects.first().owner, self.alice)

    def test_short_title_is_rejected_by_serializer(self):
        self.client.force_authenticate(user=self.alice)
        response = self.client.post(
            reverse("task_list_create"),
            {"title": "ab"},
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_user_cannot_access_another_users_task(self):
        alices_task = Task.objects.create(
            owner=self.alice,
            title="Tâche privée d'Alice",
        )
        self.client.force_authenticate(user=self.bob)

        url = reverse("task_detail", kwargs={"pk": alices_task.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
