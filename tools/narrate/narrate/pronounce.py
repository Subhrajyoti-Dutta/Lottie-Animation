"""Swap hard names for phonetic respellings before text goes to TTS."""

from __future__ import annotations

import re


class Pronouncer:
    def __init__(self, words: dict[str, str] | None = None,
                 words_ignore_case: dict[str, str] | None = None):
        self.words = dict(words or {})
        self.icase = {k.lower(): v for k, v in (words_ignore_case or {}).items()}
        self._re = self._compile(self.words, 0)
        self._re_i = self._compile(self.icase, re.IGNORECASE)

    @staticmethod
    def _compile(mapping: dict[str, str], flags: int) -> re.Pattern | None:
        if not mapping:
            return None
        keys = sorted(mapping, key=len, reverse=True)
        alt = "|".join(re.escape(k) for k in keys)
        return re.compile(rf"(?<!\w)(?:{alt})(?!\w)", flags)

    def __call__(self, text: str) -> str:
        if self._re is not None:
            text = self._re.sub(lambda m: self.words[m.group(0)], text)
        if self._re_i is not None:
            text = self._re_i.sub(lambda m: self.icase[m.group(0).lower()], text)
        return text

    def used_in(self, text: str) -> set[str]:
        found: set[str] = set()
        if self._re is not None:
            found.update(m.group(0) for m in self._re.finditer(text))
        if self._re_i is not None:
            found.update(m.group(0) for m in self._re_i.finditer(text))
        return found
