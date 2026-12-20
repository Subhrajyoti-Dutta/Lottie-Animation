import json
import wave

import numpy as np

from conftest import ToneBackend
from narrate.cli import main

SCRIPT = """# Test video

---

## 1. Start

Riemann was here [S1]. He left.

Second paragraph.

[pause 1.5]

## 2. End

[scene S09]
Last words.
"""


def write_music(path, seconds=3.0, sr=44100):
    t = np.arange(int(seconds * sr)) / sr
    a = 0.5 * np.sin(2 * np.pi * 440 * t)
    with wave.open(str(path), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(sr)
        f.writeframes((a * 32767).astype("<i2").tobytes())


def run(tmp_path, *extra):
    script = tmp_path / "script.md"
    script.write_text(SCRIPT)
    (tmp_path / "pronunciation.toml").write_text('[words]\n"Riemann" = "REE-mahn"\n')
    (tmp_path / "voice.toml").write_text('[tts]\nbackend = "tone"\n')
    return main([str(script), "--out", str(tmp_path / "out"), *extra])


def test_draft_end_to_end(tmp_path):
    ToneBackend.calls.clear()
    music = tmp_path / "music.wav"
    write_music(music)
    assert run(tmp_path, "--music", str(music)) == 0
    out = tmp_path / "out" / "draft" / "v1"
    assert any("REE-mahn" in c for c in ToneBackend.calls)         # respelled for TTS
    timing = json.loads((out / "timing.json").read_text())
    paras = timing["paragraphs"]
    assert paras[0]["sentences"][0]["text"] == "Riemann was here."  # real spelling
    assert paras[2]["scene"] == "S09"
    # paragraph gap 1.0 s; chapter gap 2.0 s + the [pause 1.5]
    assert abs(paras[1]["start"] - paras[0]["end"] - 1.0) < 0.01
    assert abs(paras[2]["start"] - paras[1]["end"] - 3.5) < 0.01
    s = paras[0]["sentences"]
    assert s[1]["start"] - s[0]["end"] >= 0.39
    srt = (out / "subtitles.srt").read_text()
    assert "Riemann was here." in srt and "REE-mahn" not in srt and "[S1]" not in srt
    report = json.loads((out / "report.json").read_text())
    for name in ("narration", "mix"):
        c = report["checks"][name]
        assert c["clipped_samples"] == 0
        assert c["true_peak_db"] <= -1.0
    assert abs(report["checks"]["narration"]["integrated_lufs"] + 16) < 1.0
    # 48 kHz output, same length as the timeline
    with wave.open(str(out / "narration.wav")) as w:
        assert w.getframerate() == 48000
        assert abs(w.getnframes() / 48000 - timing["duration"]) < 0.01
    # second run hits the cache: no new TTS calls
    n = len(ToneBackend.calls)
    assert run(tmp_path) == 0
    assert len(ToneBackend.calls) == n
    # ...and writes v2 without touching v1
    assert (tmp_path / "out" / "draft" / "v2" / "timing.json").exists()
    assert (out / "mix.wav").exists()
    assert (tmp_path / "out" / "draft" / "latest").resolve().name == "v2"


def test_release_with_fake_enhance(tmp_path, fake_enhance):
    assert run(tmp_path, "--release") == 0
    report = json.loads((tmp_path / "out" / "release" / "v1" / "report.json").read_text())
    assert report["enhanced"] is True
    assert not (tmp_path / "out" / "draft").exists()


def test_release_no_enhance(tmp_path, monkeypatch):
    monkeypatch.delenv("NARRATE_ENHANCE_VENV", raising=False)
    assert run(tmp_path, "--release", "--no-enhance") == 0
    report = json.loads((tmp_path / "out" / "release" / "v1" / "report.json").read_text())
    assert report["enhanced"] is False


def test_release_without_setup_fails_clearly(tmp_path, monkeypatch, capsys):
    monkeypatch.delenv("NARRATE_ENHANCE_VENV", raising=False)
    assert run(tmp_path, "--release") == 2
    assert "setup_enhance.sh" in capsys.readouterr().out
