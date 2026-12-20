import os
import stat
import sys
import wave
from pathlib import Path

import numpy as np
import pytest

from narrate import tts
from narrate.tts.base import TTSBackend, WordMark

FAKE_ENV = Path(__file__).parent / "fake_enhance_env"


class ToneBackend(TTSBackend):
    """Offline test backend: one 0.25 s tone per word, 0.08 s gap, 0.3 s
    after sentence punctuation, plus 0.2 s of silence at both ends."""

    name = "tone"
    extension = ".wav"
    commercial_use = True
    sr = 24000
    calls: list[str] = []

    def cache_key(self) -> str:
        return "tone"

    async def synthesize(self, text, out_path):
        ToneBackend.calls.append(text)
        sr = self.sr
        parts = [np.zeros(int(0.2 * sr), np.float32)]
        marks, t = [], 0.2
        for w in text.split():
            n = int(0.25 * sr)
            tone = 0.3 * np.sin(2 * np.pi * 220 * np.arange(n) / sr).astype(np.float32)
            parts.append(tone)
            marks.append(WordMark(w.strip(".,!?"), t, t + 0.25))
            t += 0.25
            gap = 0.3 if w[-1] in ".!?" else 0.08
            parts.append(np.zeros(int(gap * sr), np.float32))
            t += gap
        parts.append(np.zeros(int(0.2 * sr), np.float32))
        a = np.concatenate(parts)
        with wave.open(str(out_path), "wb") as f:
            f.setnchannels(1)
            f.setsampwidth(2)
            f.setframerate(sr)
            f.writeframes((a * 32767).astype("<i2").tobytes())
        return marks


tts.register("tone", "conftest:ToneBackend")


@pytest.fixture
def fake_enhance(tmp_path, monkeypatch):
    """A fake enhance venv + model folder wired up through the env vars."""
    venv = tmp_path / "venv"
    (venv / "bin").mkdir(parents=True)
    py = venv / "bin" / "python"
    py.write_text(f'#!/bin/sh\nPYTHONPATH="{FAKE_ENV}" exec "{sys.executable}" "$@"\n')
    py.chmod(py.stat().st_mode | stat.S_IEXEC)
    model = tmp_path / "enhancer_stage2"
    (model / "ds" / "G" / "default").mkdir(parents=True)
    (model / "hparams.yaml").write_text("fake: true\n")
    (model / "ds" / "G" / "default" / "mp_rank_00_model_states.pt").write_bytes(b"0" * 1_100_000)
    monkeypatch.setenv("NARRATE_ENHANCE_VENV", str(venv))
    monkeypatch.setenv("NARRATE_ENHANCE_MODEL", str(model))
    monkeypatch.delenv("FAKE_ENHANCE_CRASH_AFTER", raising=False)
    return venv, model
