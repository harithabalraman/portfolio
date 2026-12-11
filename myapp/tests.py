from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse

from .models import ResumeDocument


class HomePageTests(TestCase):
    def test_home_page_renders_portfolio(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Haritha")
        self.assertContains(response, "My tech stack")
        self.assertContains(response, "haritha@dev:~$")
        self.assertContains(response, "./projects")
        self.assertContains(response, 'class="typing-cursor"')
        self.assertContains(response, 'class="theme-toggle"')
        self.assertContains(response, reverse("resume"))


class ResumePageTests(TestCase):
    def test_resume_page_shows_profile_and_dashboard_upload_message(self):
        response = self.client.get(reverse("resume"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "My Resume")
        self.assertContains(response, "Haritha")
        self.assertContains(response, 'class="theme-toggle"')
        self.assertContains(response, "A resume PDF is not available yet.")
        self.assertNotContains(response, "Resume preview")
        self.assertNotContains(response, reverse("resume_pdf"))

    def test_uploaded_resume_can_be_downloaded(self):
        resume_file = SimpleUploadedFile(
            "haritha-resume.pdf",
            b"%PDF-1.4 test resume",
            content_type="application/pdf",
        )
        resume_document = ResumeDocument.objects.create(file=resume_file)
        self.addCleanup(resume_document.file.delete, save=False)

        page = self.client.get(reverse("resume"))
        self.assertContains(page, reverse("resume_pdf"))
        self.assertContains(page, 'download="Haritha_Resume.pdf"')
        self.assertContains(page, "Resume\n          </a>")

        response = self.client.get(reverse("resume_pdf"))
        self.assertEqual(response.status_code, 200)
        self.assertIn("attachment", response["Content-Disposition"])
        self.assertIn("haritha-resume.pdf", response["Content-Disposition"])
        response.close()

    def test_download_returns_404_when_no_resume_is_uploaded(self):
        response = self.client.get(reverse("resume_pdf"))

        self.assertEqual(response.status_code, 404)
