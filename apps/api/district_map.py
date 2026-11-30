"""Bosh sahifadagi xarita: har bir tuman va shaharda nechta yosh va nechta startap.

Ochiq ma'lumot — faqat sonlar, hech kimning ismi yo'q. Bosh sahifa har ochilganda
so'raladi, shuning uchun javob bir necha daqiqa keshlanadi.

Tuman bazada ikki xil yozilgan bo'lishi mumkin: kod (`urgut`) yoki nom
(«Urgut tumani»). Ikkalasi ham `district_label` orqali bitta kalitga keltiriladi;
tanilmagani (masalan, boshqa viloyat) xaritaga tushmaydi.
"""

from collections import Counter

from django.core.cache import cache
from django.db.models import Count, QuerySet
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response

from apps.core.constants import SamarqandDistrict, district_label
from apps.startups.models import OfficeStartup

from .views import public_startups, public_users

CACHE_KEY = 'district-map:v1'
#: Yangi odam xaritada shuncha vaqtdan keyin ko'rinadi (soniya)
CACHE_SECONDS = 10 * 60

#: «Urgut tumani» → `urgut`
LABEL_TO_KEY = {label: value for value, label in SamarqandDistrict.choices}


def district_key(raw: str) -> str:
    """Kod yoki nomdan tuman kaliti. Tanilmasa — bo'sh satr."""
    return LABEL_TO_KEY.get(district_label(raw), '')


def count_by_district(queryset: QuerySet) -> Counter:
    """Bazada guruhlab sanaydi (har xil yozilgan nomlar soni oz), keyin kalitga keltiradi."""
    totals = Counter()
    for row in queryset.values('district').annotate(n=Count('id')).order_by():
        key = district_key(row['district'])
        if key:
            totals[key] += row['n']
    return totals


def build_payload() -> dict:
    youth = count_by_district(public_users())
    startups = (count_by_district(public_startups())
                + count_by_district(OfficeStartup.objects.filter(is_published=True)))

    rows = [{'value': value, 'label': label,
             'youth': youth[value], 'startups': startups[value]}
            for value, label in SamarqandDistrict.choices]
    return {
        'districts': rows,
        'total': {'youth': sum(row['youth'] for row in rows),
                  'startups': sum(row['startups'] for row in rows)},
    }


@api_view(['GET'])
@permission_classes([AllowAny])
def district_map(request: Request) -> Response:
    payload = cache.get(CACHE_KEY)
    if payload is None:
        payload = build_payload()
        cache.set(CACHE_KEY, payload, CACHE_SECONDS)
    return Response(payload)
