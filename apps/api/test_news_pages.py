"""Yangiliklar ko'p bo'lganda ham hammasi ko'rinadi: sayt va panel sahifalari."""

from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone

from apps.api.admin_views import PanelNews
from apps.content.models import News

from .auth_views import tokens_for

User = get_user_model()


class NewsPagesTests(TestCase):
    TOTAL = 75

    def setUp(self):
        now = timezone.now()
        News.objects.bulk_create([
            News(title=f"Xabar {i}", slug=f"xabar-{i}", category='forum',
                 excerpt="Qisqacha", body="Matn", published_at=now - timedelta(minutes=i))
            for i in range(self.TOTAL)
        ])
        admin = User.objects.create_superuser(email='a@test.uz', password='x', full_name="A")
        self.auth = {'HTTP_AUTHORIZATION': f"Bearer {tokens_for(admin)['access']}"}

    def collect(self, url, key):
        """Hamma sahifalarni aylanib, xabar sarlavhalarini yig'adi."""
        titles, page = [], 1
        while True:
            body = self.client.get(url, {'page': page}, **self.auth).json()
            titles += [row['title'] for row in body['results']]
            if not key(body, page):
                return body, titles
            page += 1

    def test_public_list_reaches_every_news_through_pages(self):
        body, titles = self.collect('/api/v1/news/', lambda body, _: body['next'])
        self.assertEqual(body['count'], self.TOTAL)
        self.assertEqual(len(set(titles)), self.TOTAL)

    def test_panel_list_is_not_capped(self):
        body, titles = self.collect('/api/v1/panel/news/', lambda body, page: page < body['pages'])
        self.assertEqual(body['count'], self.TOTAL)
        self.assertEqual(body['pages'], -(-self.TOTAL // PanelNews.PAGE_SIZE))
        self.assertEqual(len(set(titles)), self.TOTAL)
        self.assertEqual(titles[0], "Xabar 0")  # eng yangisi birinchi

    def test_panel_bad_page_falls_back(self):
        last = self.client.get('/api/v1/panel/news/', {'page': 999}, **self.auth).json()
        self.assertEqual(last['page'], last['pages'])
        first = self.client.get('/api/v1/panel/news/', {'page': 'abc'}, **self.auth).json()
        self.assertEqual(first['page'], 1)
