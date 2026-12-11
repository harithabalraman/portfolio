from django.test import TestCase, override_settings
from django.urls import reverse

from .models import SkillCategory


@override_settings(ALLOWED_HOSTS=["localhost", "127.0.0.1", "::1", "testserver"])
class DashboardAccessTests(TestCase):
    def test_dashboard_is_available_on_localhost_without_login(self):
        response = self.client.get(reverse("dashboard"), HTTP_HOST="localhost")

        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "Sign in")

    def test_dashboard_rejects_non_local_clients(self):
        response = self.client.get(
            reverse("dashboard"),
            REMOTE_ADDR="192.0.2.1",
            HTTP_HOST="localhost",
        )

        self.assertEqual(response.status_code, 404)

    def test_local_editor_can_add_skill_visible_on_public_site(self):
        response = self.client.post(
            reverse("dashboard_create", kwargs={"section": "skills"}),
            {
                "name": "DevOps",
                "items": "Docker, CI/CD",
                "display_order": 20,
            },
            HTTP_HOST="localhost",
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(SkillCategory.objects.filter(name="DevOps").exists())
        self.assertContains(self.client.get(reverse("home")), "DevOps")
