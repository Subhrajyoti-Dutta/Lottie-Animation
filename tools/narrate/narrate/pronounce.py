"""Swap hard words for phonetic respellings before text goes to TTS.

Only the text sent to the voice changes. Script, subtitles and timing keep the
real spelling. Matching is whole-word and case-insensitive, longest phrases
first; entries in ``exact`` only match with the same capitals and win over
the case-insensitive ones.
"""

from __future__ import annotations

import re


class Pronouncer:
    def __init__(self, words: dict[str, str] | None = None,
                 words_ignore_case: dict[str, str] | None = None,
                 exact: dict[str, str] | None = None):
        # [words] and the older [words_ignore_case] are both case-insensitive.
        self.icase: dict[str, str] = {}
        for m in (words_ignore_case or {}, words or {}):
            self.icase.update({k.lower(): v for k, v in m.items()})
        self.exact = dict(exact or {})
        keys = sorted({*self.icase, *self.exact}, key=len, reverse=True)
        if keys:
            alt = "|".join(re.escape(k) for k in keys)
            self._re = re.compile(rf"(?<!\w)(?:{alt})(?!\w)", re.IGNORECASE)
        else:
            self._re = None

    def _lookup(self, found: str) -> str | None:
        if found in self.exact:
            return self.exact[found]
        return self.icase.get(found.lower())

    def __call__(self, text: str) -> str:
        if self._re is None:
            return text

        def sub(m: re.Match) -> str:
            r = self._lookup(m.group(0))
            return m.group(0) if r is None else r

        return self._re.sub(sub, text)

    def used_in(self, text: str) -> set[str]:
        if self._re is None:
            return set()
        return {m.group(0) for m in self._re.finditer(text) if self._lookup(m.group(0)) is not None}

    def __contains__(self, word: str) -> bool:
        return word in self.exact or word.lower() in self.icase

    def __len__(self) -> int:
        return len(self.icase) + len(self.exact)
