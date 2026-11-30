"""Bosh sahifadagi xarita: har bir tumanda nechta yosh va nechta startap."""

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import TestCase, override_settings

from apps.core.constants import SamarqandDistrict, Status
from apps.startups.models import OfficeStartup, Startup

User = get_user_model()

LOCMEM = {'default': {'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
                      'LOCATION': 'district-map-tests'}}
URL = '/api/v1/hududlar/'


def youth(email, district, **extra):
    data = {'full_name': "Yosh", 'role': 'yosh', 'age': 22, 'district': district, **extra}
    return User.objects.create_user(email=email, **data)


def startup(district, **extra):
    data = {'name': "Startap", 'sphere': 'it', 'about': "Tavsif", 'full_name': "Ega",
            'region': 'samarqand', 'district': district, 'status': Status.APPROVED,
            'is_public': True, **extra}
    return Startup.objects.create(**data)


@override_settings(CACHES=LOCMEM)
class DistrictMapTests(TestCase):
    def setUp(self):
        cache.clear()

    def rows(self):
        response = self.client.get(URL)
        self.assertEqual(response.status_code, 200)
        return {row['value']: row for row in response.json()['districts']}

    def test_every_district_is_listed_even_without_people(self):
        rows = self.rows()
        self.assertEqual(list(rows), SamarqandDistrict.values)
        self.assertEqual(rows['urgut'], {'value': 'urgut', 'label': "Urgut tumani",
                                         'youth': 0, 'startups': 0})

    def test_youth_counted_by_code_or_name_and_outsiders_skipped(self):
        youth('a@t.uz', 'urgut')
        youth('b@t.uz', "Urgut tumani")
        youth('c@t.uz', 'samarqand_shahri')
        youth('d@t.uz', "Chilonzor")                       # noma'lum tuman
        youth('e@t.uz', 'urgut', age=40)                   # yosh chegarasidan o'tgan
        youth('f@t.uz', 'urgut', role='organization')      # tashkilot — yosh emas
        youth('g@t.uz', 'urgut', is_active=False)          # o'chirilgan

        rows = self.rows()
        self.assertEqual(rows['urgut']['youth'], 2)
        self.assertEqual(rows['samarqand_shahri']['youth'], 1)

    def test_startups_join_site_and_office_registries(self):
        startup("Samarqand shahri")
        startup('samarqand_shahri')
        startup('urgut', status=Status.PENDING)             # hali tasdiqlanmagan
        startup('urgut', is_public=False)                   # yashirilgan
        OfficeStartup.objects.create(full_name="Asoschi", name="Ofis", district='urgut')
        OfficeStartup.objects.create(full_name="Asoschi", name="Yashirin", district='urgut',
                                     is_published=False)

        rows = self.rows()
        self.assertEqual(rows['samarqand_shahri']['startups'], 2)
        self.assertEqual(rows['urgut']['startups'], 1)

    def test_totals_match_rows(self):
        youth('a@t.uz', 'jomboy')
        startup('narpay')
        body = self.client.get(URL).json()
        self.assertEqual(body['total'], {'youth': 1, 'startups': 1})

    def test_answer_is_cached_for_guests(self):
        self.rows()
        youth('late@t.uz', 'urgut')
        self.assertEqual(self.rows()['urgut']['youth'], 0)  # keshdan
        cache.clear()
        self.assertEqual(self.rows()['urgut']['youth'], 1)
