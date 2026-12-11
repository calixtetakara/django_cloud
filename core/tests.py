import os
from django.test import TestCase
from django.urls import reverse


class HealthCheckTests(TestCase):
    def test_health_check_endpoint_returns_healthy(self):
        os.environ["APP_ENV"] = "testing"
        response = self.client.get(reverse("health_check"))

        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["status"], "healthy")
        self.assertEqual(data["environment"], "testing")
        self.assertEqual(data["database"], "connected")
