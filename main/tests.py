from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from main.models import Note

class MainTest(TestCase):
    def setUp(self):
        self.note = Note.objects.create(
            title = "Materi Pengstat #1",
            description = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua, Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua",
        )

    def test_main_urls_is_accessible(self):
        response = self.client.get(reverse("main:show_main"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "index.html")
        self.assertNotContains(response, self.note.title)
        self.assertContains(response, f'href="{reverse("main:show_main")}')

    def test_nonexistent_page_returns_404(self):
        response = self.client.get("/chat/")

        self.assertEqual(response.status_code, 404)

    def test_note_model(self):
        self.assertEqual(str(self.note), "Materi Pengstat #1")
        self.assertTrue(self.note.description)

    def test_note_page(self):
        response = self.client.get(reverse("main:show_note"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "notes.html")
        self.assertContains(response, self.note.title)
        self.assertContains(response, self.note.description)