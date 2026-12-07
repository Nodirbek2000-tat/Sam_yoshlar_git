"""So'rovnoma turlari: oddiy (variantlar) va tanlov (nomzodlar ariza beradi)."""

import json

from django.contrib.auth import get_user_model
from django.test import TestCase

from apps.content.models import Poll, PollCategory, PollOption

from .auth_views import tokens_for

User = get_user_model()
URL = '/api/v1/panel/polls/'


def auth(user):
    return {'HTTP_AUTHORIZATION': f"Bearer {tokens_for(user)['access']}"}


class PollKindTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(email='a@test.uz', password='x',
                                                   full_name="Admin", telegram_id=500)
        self.voter = User.objects.create_user(email='u@test.uz', full_name="Yosh",
                                              telegram_id=1001)

    def create(self, options, **fields):
        data = {'title': "Tadbir qaysi kuni bo'lsin?", 'is_active': 'true',
                'show_results': 'true', 'options': json.dumps(options), **fields}
        return self.client.post(URL, data, **auth(self.admin))

    def simple(self, **fields):
        return self.create([{'key': 'a', 'name': "Shanba"},
                            {'key': 'b', 'name': "Yakshanba", 'note': "Dam olish kuni"}],
                           kind='simple', **fields)

    def test_simple_poll_has_variants_and_no_application_link(self):
        # Yo'nalish yuborilsa ham oddiy so'rovnomada e'tiborga olinmaydi
        categories = json.dumps([{'key': 'x', 'title': "Ortiqcha"}])
        response = self.simple(categories=categories)
        self.assertEqual(response.status_code, 201, response.content)
        data = response.json()

        self.assertEqual(data['kind'], 'simple')
        self.assertIsNone(data['apply_url'])
        self.assertEqual(data['categories'], [])
        self.assertEqual([row['name'] for row in data['editable']], ["Shanba", "Yakshanba"])
        self.assertFalse(PollCategory.objects.exists())

    def test_simple_poll_needs_at_least_two_variants(self):
        response = self.create([{'key': 'a', 'name': "Yolg'iz variant"}], kind='simple')
        self.assertEqual(response.status_code, 400)
        self.assertIn("2 ta", str(response.json()['options']))
        self.assertFalse(Poll.objects.exists())

    def test_simple_poll_takes_no_applications(self):
        self.simple()
        token = Poll.objects.get().apply_token
        self.assertFalse(self.client.get(f'/api/v1/polls/ariza/{token}/').json()['accepts'])
        response = self.client.post(f'/api/v1/polls/ariza/{token}/',
                                    {'name': "Begona", 'phone': '+998901234567'})
        self.assertEqual(response.status_code, 400)
        self.assertEqual(PollOption.objects.count(), 2)

    def test_kind_cannot_change_after_creation(self):
        poll_id = self.simple().json()['id']
        response = self.client.patch(f'{URL}{poll_id}/', {'kind': 'contest'},
                                     content_type='application/json', **auth(self.admin))
        self.assertEqual(response.status_code, 400)
        self.assertEqual(Poll.objects.get().kind, 'simple')

    def test_poll_without_kind_stays_a_contest(self):
        response = self.create([], title="Eng yaxshi mahalla yetakchisi")
        self.assertEqual(response.status_code, 201, response.content)
        self.assertEqual(response.json()['kind'], 'contest')
        self.assertTrue(response.json()['apply_url'])

    def test_simple_poll_is_public_and_votable(self):
        data = self.simple().json()
        shanba = PollOption.objects.get(name="Shanba")

        public = self.client.get(f"/api/v1/polls/{data['slug']}/").json()
        self.assertEqual(public['kind'], 'simple')

        response = self.client.post(f"/api/v1/polls/{data['slug']}/vote/", {'option': shanba.pk},
                                    content_type='application/json', **auth(self.voter))
        self.assertEqual(response.status_code, 201, response.content)
        self.assertEqual(response.json()['my_vote'], shanba.pk)
