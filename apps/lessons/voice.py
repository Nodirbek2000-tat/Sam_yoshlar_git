"""Dars qadamlarini ElevenLabs bilan ovozlashtirish.

Kalit va ovoz (`ELEVENLABS_API_KEY`, `ELEVENLABS_VOICE_ID`) bo'lmasa —
`VoiceUnavailable`; darslar ovozsiz ham ishlaydi (matn vaqt bo'yicha almashadi).
"""

import json
import urllib.error
import urllib.request

from django.conf import settings
from django.core.files.base import ContentFile

#: mp3, 44.1 kHz, 128 kbit/s — doimiy bitreyt, davomiylikni hajmdan hisoblash mumkin
OUTPUT_FORMAT = 'mp3_44100_128'
BITRATE = 128_000


class VoiceUnavailable(Exception):
    """ElevenLabs kaliti yoki ovozi sozlanmagan, yoki xizmat xato qaytardi."""


def synthesize(text):
    if not (settings.ELEVENLABS_API_KEY and settings.ELEVENLABS_VOICE_ID):
        raise VoiceUnavailable("ElevenLabs sozlanmagan.")
    url = (f"https://api.elevenlabs.io/v1/text-to-speech/{settings.ELEVENLABS_VOICE_ID}"
           f"?output_format={OUTPUT_FORMAT}")
    body = json.dumps({'text': text, 'model_id': settings.ELEVENLABS_MODEL_ID}).encode()
    request = urllib.request.Request(url, data=body, method='POST', headers={
        'xi-api-key': settings.ELEVENLABS_API_KEY,
        'Content-Type': 'application/json',
        'Accept': 'audio/mpeg',
    })
    try:
        with urllib.request.urlopen(request, timeout=90) as response:
            return response.read()
    except urllib.error.HTTPError as error:
        detail = error.read()[:300].decode(errors='replace')
        raise VoiceUnavailable(f"ElevenLabs {error.code}: {detail}") from error
    except urllib.error.URLError as error:
        raise VoiceUnavailable(f"ElevenLabs bilan aloqa yo'q: {error.reason}") from error


def voice_lesson(lesson, force=False):
    """Ovozi yo'q qadamlarni ovozlashtiradi (`force` — hammasini qaytadan). Nechtasi bo'lganini qaytaradi."""
    done = 0
    for step in lesson.steps.all():
        if step.audio and not force:
            continue
        data = synthesize(step.narration)
        old = step.audio.name if step.audio else ''
        step.audio.save(f"{lesson.slug}-{step.order + 1}.mp3", ContentFile(data), save=False)
        step.audio_seconds = round(len(data) * 8 / BITRATE, 2)
        step.save(update_fields=['audio', 'audio_seconds', 'updated_at'])
        if old and old != step.audio.name:
            step.audio.storage.delete(old)
        done += 1
    return done
