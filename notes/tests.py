from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Category, Note


class NotesAccessTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='alice', email='alice@example.com', password='secret123'
        )
        self.other_user = get_user_model().objects.create_user(
            username='bob', email='bob@example.com', password='secret123'
        )
        self.category = Category.objects.create(user=self.user, name='Work')
        self.note = Note.objects.create(
            user=self.user,
            title='Project plan',
            content='Prepare the release',
            category=self.category,
        )

    def test_user_sees_only_own_notes(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse('note_list'))
        self.assertContains(response, 'Project plan')
        self.assertEqual(response.context['object_list'].count(), 1)

    def test_other_user_cannot_edit_note(self):
        self.client.force_login(self.other_user)
        response = self.client.get(reverse('note_edit', args=[self.note.pk]))
        self.assertEqual(response.status_code, 403)

    def test_search_finds_note_by_title(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse('note_list'), {'q': 'project'})
        self.assertContains(response, 'Project plan')

    def test_user_can_create_category(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse('category_create'), {'name': 'Personal'})
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Category.objects.filter(user=self.user, name='Personal').exists())
