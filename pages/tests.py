from django.test import TestCase
from django.urls import reverse


class PortfolioPageTests(TestCase):
    def test_projects_page_shows_project_cards(self):
        response = self.client.get(reverse("projects"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Portfolio Website")
        self.assertContains(response, "StudySync")

    def test_contact_page_shows_contact_links(self):
        response = self.client.get(reverse("contact"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "gabrielotich@gmail.com")
        self.assertContains(response, "https://github.com/Gabrielbossy")
