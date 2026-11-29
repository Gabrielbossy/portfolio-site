from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Project


class PortfolioPageTests(TestCase):
    def test_about_page_shows_profile_sections_and_actions(self):
        response = self.client.get(reverse("about"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Profile photo")
        self.assertContains(response, "HTML and CSS")
        self.assertContains(response, "Education")
        self.assertContains(response, "Currently Learning")
        self.assertContains(response, "View my projects")
        self.assertContains(response, "Contact me")

    def test_projects_page_shows_project_cards(self):
        older_project = Project.objects.create(
            title="Portfolio Website",
            description="A personal portfolio.",
            tech_stack="Django, Python, SQLite",
        )
        newer_project = Project.objects.create(
            title="StudySync",
            description="A study project.",
            tech_stack="Python",
        )
        Project.objects.filter(pk=older_project.pk).update(
            created_at=timezone.now() - timedelta(days=1)
        )

        response = self.client.get(reverse("projects"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Portfolio Website")
        self.assertContains(response, "StudySync")
        self.assertContains(response, "Django, Python, SQLite")
        self.assertEqual(list(response.context["projects"]), [newer_project, older_project])

    def test_project_buttons_only_appear_when_links_are_set(self):
        Project.objects.create(
            title="Linked project",
            description="A project with links.",
            tech_stack="Django",
            github_url="https://github.com/example/project",
            live_url="https://example.com",
        )

        response = self.client.get(reverse("projects"))

        self.assertContains(response, "GitHub")
        self.assertContains(response, "Live demo")
        self.assertContains(response, "https://github.com/example/project")

        Project.objects.all().update(github_url="", live_url="")
        response = self.client.get(reverse("projects"))

        self.assertNotContains(response, "GitHub")
        self.assertNotContains(response, "Live demo")

    def test_contact_page_shows_contact_links(self):
        response = self.client.get(reverse("contact"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "gabrielotich@gmail.com")
        self.assertContains(response, "https://github.com/Gabrielbossy")
