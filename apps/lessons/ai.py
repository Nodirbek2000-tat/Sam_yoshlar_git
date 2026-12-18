"""Darsliklar uchun Claude: o'quvchi savoliga javob va AI agent (matndan dars tuzish).

Kalit (`ANTHROPIC_API_KEY`) bo'lmasa `AiUnavailable` — sayt ishlayveradi.
Model xavfsizlik sababli rad etsa, server o'zi zaxira modelga o'tadi
(`fallbacks="default"`); zanjirning hammasi rad etsa — `AiRefused`.
"""

import json

import anthropic
from django.conf import settings

#: Rad javobida server o'zi boshqa modelga o'tkazadi (Claude Opus 5.5 tavsiyasi)
FALLBACK_BETA = 'server-side-fallback-2026-07-01'

#: Doskadagi ikonkalar — front shu nomlarni chizadi (lucide)
BOARD_ICONS = [
    'lightbulb', 'target', 'users', 'user', 'search', 'message-circle', 'handshake', 'rocket',
    'trending-up', 'chart-column', 'coins', 'wallet', 'shopping-cart', 'store', 'megaphone',
    'phone', 'mail', 'calendar', 'clock', 'check', 'x', 'circle-help', 'puzzle', 'layers',
    'smartphone', 'globe', 'brain', 'shield-check', 'scale', 'trophy', 'flag', 'map',
    'briefcase', 'gift', 'heart', 'star', 'thumbs-up', 'repeat', 'filter', 'list-checks',
    'presentation', 'file-text', 'pen-tool', 'hammer', 'package', 'truck', 'building',
    'graduation-cap', 'sparkles', 'flame', 'zap', 'eye', 'ear', 'crown', 'swords',
]

TUTOR_SYSTEM = (
    "Siz Samarqand yoshlari platformasidagi startap darsliklari bo'yicha o'qituvchisiz. "
    "O'quvchi quyidagi dars bo'yicha savol beradi. Javobni o'zbek tilida (lotin yozuvi), "
    "sodda va qisqa (3-8 gap) yozing, kerak bo'lsa bitta hayotiy misol keltiring. "
    "Savol dars yoki startap mavzusidan butunlay tashqarida bo'lsa, muloyimlik bilan "
    "shu darsga qaytaring. Siyosat, tibbiy va moliyaviy shaxsiy maslahat bermang."
)

AGENT_SYSTEM = (
    "Siz startap darsliklari muharririsiz. Admin bergan matndan «AI doska» uchun dars tuzasiz. "
    "Til: o'zbek (lotin). Dars 6-10 qadamdan iborat bo'lsin. Har qadamda: `narration` — "
    "ovozda o'qiladigan 1-3 gap (30-60 so'z), jonli va sodda; `heading` — doskadagi qisqa sarlavha "
    "(2-5 so'z); `note` — qo'lda yozilgandek qisqa izoh (ixtiyoriy, 3-8 so'z, bo'sh bo'lishi mumkin); "
    "`items` — 0-4 ta ikonkali band (`label` 1-4 so'z). Oxirida 4 ta test savoli: har birida 4 variant, "
    "`correct` — to'g'ri variant indeksi (0 dan), `explanation` — nega to'g'ri ekanini bir gapda. "
    "Matnda yo'q faktlarni o'ylab topmang."
)

LESSON_SCHEMA = {
    'type': 'object',
    'additionalProperties': False,
    'required': ['summary', 'steps', 'quiz'],
    'properties': {
        'summary': {'type': 'string'},
        'steps': {
            'type': 'array',
            'items': {
                'type': 'object',
                'additionalProperties': False,
                'required': ['narration', 'heading', 'note', 'items'],
                'properties': {
                    'narration': {'type': 'string'},
                    'heading': {'type': 'string'},
                    'note': {'type': 'string'},
                    'items': {
                        'type': 'array',
                        'items': {
                            'type': 'object',
                            'additionalProperties': False,
                            'required': ['icon', 'label'],
                            'properties': {
                                'icon': {'type': 'string', 'enum': BOARD_ICONS},
                                'label': {'type': 'string'},
                            },
                        },
                    },
                },
            },
        },
        'quiz': {
            'type': 'array',
            'items': {
                'type': 'object',
                'additionalProperties': False,
                'required': ['text', 'options', 'correct', 'explanation'],
                'properties': {
                    'text': {'type': 'string'},
                    'options': {'type': 'array', 'items': {'type': 'string'}},
                    'correct': {'type': 'integer'},
                    'explanation': {'type': 'string'},
                },
            },
        },
    },
}


class AiUnavailable(Exception):
    """Kalit yo'q — AI hali ulanmagan."""


class AiRefused(Exception):
    """Model (va zaxira modellar) javob berishni rad etdi."""


def _client(timeout=60.0, retries=2):
    if not settings.ANTHROPIC_API_KEY:
        raise AiUnavailable("AI hali ulanmagan.")
    return anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY, timeout=timeout, max_retries=retries)


def _text(response):
    if response.stop_reason == 'refusal':
        raise AiRefused("AI bu savolga javob bera olmaydi.")
    return ''.join(block.text for block in response.content if block.type == 'text').strip()


def answer_question(lesson, question):
    """O'quvchi savoliga dars mazmuni asosida javob: (javob, input_tokens, output_tokens)."""
    response = _client().beta.messages.create(
        model=settings.LESSON_AI_MODEL,
        max_tokens=2000,
        betas=[FALLBACK_BETA],
        fallbacks='default',
        # Qisqa savol-javob — chuqur o'ylash shart emas, narx past bo'lsin
        output_config={'effort': 'low'},
        system=[
            {'type': 'text', 'text': TUTOR_SYSTEM},
            {'type': 'text', 'text': f"Dars: {lesson.title}\n\n{lesson.transcript()}",
             'cache_control': {'type': 'ephemeral'}},
        ],
        messages=[{'role': 'user', 'content': question}],
    )
    usage = response.usage
    return _text(response), usage.input_tokens, usage.output_tokens


def draft_lesson(title, text):
    """AI agent: admin matnidan doska qadamlari va test savollari (lug'at)."""
    response = _client(timeout=100.0, retries=0).beta.messages.create(  # nginx/gunicorn 120s
        model=settings.LESSON_AI_MODEL,
        max_tokens=12000,
        betas=[FALLBACK_BETA],
        fallbacks='default',
        output_config={
            'effort': 'medium',
            'format': {'type': 'json_schema', 'schema': LESSON_SCHEMA},
        },
        system=AGENT_SYSTEM,
        messages=[{'role': 'user', 'content': f"Dars nomi: {title}\n\nMatn:\n{text}"}],
    )
    return json.loads(_text(response))
