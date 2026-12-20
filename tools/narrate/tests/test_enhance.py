import subprocess
import sys

import numpy as np
import pytest

from narrate.enhance import EnhanceError, crossfade_join, enhance_audio, plan_chunks

SETTINGS = {"device": "cpu", "mode": "full", "nfe": 64, "solver": "midpoint", "lambd": 0.9,
            "tau": 0.5, "chunk_seconds": 6.0, "crossfade_seconds": 0.25, "silence_dbfs": -60.0}


def speechy(seconds, sr, seed=0):
    """Noise bursts (words) with short pauses, plus one long silent stretch."""
    rng = np.random.default_rng(seed)
    t = np.arange(int(seconds * sr)) / sr
    env = (np.sin(2 * np.pi * 1.3 * t) > -0.3).astype(np.float32)
    a = 0.2 * rng.standard_normal(len(t)).astype(np.float32) * env
    a[int(14 * sr):int(22 * sr)] = 0.0   # a long pause that should be skipped
    return a


def test_plan_chunks_near_six_seconds():
    sr = 24000
    a = speechy(40, sr)
    cuts = plan_chunks(a, sr, 6.0)
    lengths = np.diff(cuts) / sr
    assert cuts[0] == 0 and cuts[-1] == len(a)
    assert all(3.0 <= x <= 8.0 for x in lengths)


def test_crossfade_join_identity():
    sr = 1000
    a = np.random.default_rng(1).standard_normal(20 * sr).astype(np.float32)
    cuts = plan_chunks(a, sr, 6.0)
    half = 125
    chunks = []
    for i in range(len(cuts) - 1):
        lo = cuts[i] - (half if i > 0 else 0)
        hi = cuts[i + 1] + (half if i < len(cuts) - 2 else 0)
        chunks.append(a[lo:hi])
    out = crossfade_join(chunks, cuts, half)
    assert np.allclose(out, a, atol=1e-5)


def test_enhance_chunked_with_resume(fake_enhance, tmp_path, monkeypatch):
    sr = 24000
    a = speechy(30, sr)
    monkeypatch.setenv("FAKE_ENHANCE_CRASH_AFTER", "2")
    with pytest.raises(EnhanceError, match="resume"):
        enhance_audio(a, sr, SETTINGS, tmp_path / "work", log=lambda m: None)
    done = list((tmp_path / "work").glob("*/out/*.wav"))
    assert len(done) == 2                       # progress was saved
    monkeypatch.delenv("FAKE_ENHANCE_CRASH_AFTER")
    lines = []
    out = enhance_audio(a, sr, SETTINGS, tmp_path / "work", log=lines.append)
    assert any("2 already done" in m for m in lines)
    assert abs(len(out) - len(a) * 44100 / sr) <= 2   # same duration at 44.1 kHz
    # fake enhancer halves the gain; silent chunks stay silent
    ref = np.interp(np.linspace(0, len(a) - 1, len(out)), np.arange(len(a)), a)
    body = slice(int(1 * 44100), int(13 * 44100))
    assert abs(np.std(out[body]) / np.std(ref[body]) - 0.5) < 0.05
    assert np.abs(out[int(16 * 44100):int(20 * 44100)]).max() == 0.0


def test_missing_setup_is_explained(monkeypatch, tmp_path):
    monkeypatch.delenv("NARRATE_ENHANCE_VENV", raising=False)
    monkeypatch.delenv("NARRATE_ENHANCE_MODEL", raising=False)
    with pytest.raises(EnhanceError, match="setup_enhance.sh"):
        enhance_audio(np.zeros(100, np.float32), 24000, SETTINGS, tmp_path)


def test_worker_has_no_narrate_imports():
    from narrate import enhance_worker
    src = open(enhance_worker.__file__).read()
    import re
    assert not re.search(r"^\s*(from|import)\s+narrate", src, re.M)
    subprocess.run([sys.executable, "-m", "py_compile", enhance_worker.__file__], check=True)
