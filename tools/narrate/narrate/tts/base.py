"""The interface every TTS backend implements.

A backend turns one paragraph of text into an audio file. If it can, it also
returns word timings, which narrate uses to place sentence pauses and to time
subtitles. A backend that returns no timings still works: narrate then asks
for one clip per sentence and joins them itself.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path


@dataclass
class WordMark:
    text: str      # the word as sent to TTS (respelled form)
    start: float   # seconds from the start of the clip
    end: float


class TTSBackend(ABC):
    #: short name used in voice.toml ([tts] backend = "...")
    name: str = ""
    #: file extension of the audio the backend writes
    extension: str = ".mp3"
    #: True if this backend may be used for commercial videos as configured
    commercial_use: bool = False

    def __init__(self, cfg: dict):
        self.cfg = cfg

    @abstractmethod
    def cache_key(self) -> str:
        """Everything that changes the audio for the same text (voice, rate...)."""

    @abstractmethod
    async def synthesize(self, text: str, out_path: Path) -> list[WordMark]:
        """Write audio for ``text`` to ``out_path``; return word timings or []."""

    def licence_note(self) -> str | None:
        return None
