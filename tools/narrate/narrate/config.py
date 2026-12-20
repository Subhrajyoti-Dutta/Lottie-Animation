"""Load voice.toml and pronunciation.toml, with built-in defaults."""

from __future__ import annotations

import copy
import os
import tomllib
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parent.parent  # tools/narrate

DEFAULTS: dict = {
    "tts": {
        "backend": "edge",
        "voice": "en-US-BrianNeural",
        "rate": "-12%",
        "pitch": "+0Hz",
        "volume": "+0%",
        "output_format": "audio-24khz-96kbitrate-mono-mp3",
        "concurrency": 3,
        "retries": 3,
    },
    "pauses": {
        "sentence": 0.4,
        "paragraph": 1.0,
        "chapter": 2.0,
        "lead_in": 0.5,
        "tail": 1.5,
    },
    "script": {
        "speak_headings": False,
        "skip_front_matter": True,
        "strip_patterns": [
            r"\s*\[S\d+(?:\s*[,;]\s*S?\d+)*\]",
            r"\s*\((?:estimate|est\.)[^)]*\)",
        ],
    },
    "enhance": {
        "device": "cpu",
        "mode": "full",
        "nfe": 64,
        "solver": "midpoint",
        "lambd": 0.9,
        "tau": 0.5,
        "chunk_seconds": 6.0,
        "crossfade_seconds": 0.25,
        "silence_dbfs": -60.0,
    },
    "mix": {
        "target_lufs": -16.0,
        "true_peak_db": -1.5,
        "lra": 11.0,
        "sample_rate": 48000,
        "music_lufs": -30.0,
        "duck_threshold": 0.03,
        "duck_ratio": 8.0,
        "duck_attack_ms": 20,
        "duck_release_ms": 400,
        "music_fade_out": 3.0,
    },
}

ENV_ENHANCE_VENV = "NARRATE_ENHANCE_VENV"
ENV_ENHANCE_MODEL = "NARRATE_ENHANCE_MODEL"
ENV_FFMPEG = "NARRATE_FFMPEG"


def _merge(base: dict, override: dict) -> dict:
    out = copy.deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(out.get(key), dict):
            out[key] = _merge(out[key], value)
        else:
            out[key] = value
    return out


def find_file(name: str, script_path: Path | None, explicit: Path | None) -> Path | None:
    """Explicit path, else next to the script, else cwd, else tools/narrate."""
    if explicit is not None:
        if not explicit.is_file():
            raise FileNotFoundError(f"{explicit} not found")
        return explicit
    candidates = []
    if script_path is not None:
        candidates.append(script_path.resolve().parent / name)
    candidates += [Path.cwd() / name, PACKAGE_ROOT / name]
    for c in candidates:
        if c.is_file():
            return c
    return None


def load_config(path: Path | None) -> dict:
    if path is None:
        return copy.deepcopy(DEFAULTS)
    with open(path, "rb") as f:
        user = tomllib.load(f)
    unknown = set(user) - set(DEFAULTS)
    if unknown:
        raise ValueError(f"{path}: unknown section(s) {sorted(unknown)}")
    return _merge(DEFAULTS, user)


def load_pronunciations(path: Path | None) -> tuple[dict[str, str], dict[str, str]]:
    """Return (case_sensitive, case_insensitive) maps."""
    if path is None:
        return {}, {}
    with open(path, "rb") as f:
        data = tomllib.load(f)
    words = {str(k): str(v) for k, v in data.get("words", {}).items()}
    icase = {str(k): str(v) for k, v in data.get("words_ignore_case", {}).items()}
    return words, icase


def enhance_paths() -> tuple[Path | None, Path | None]:
    venv = os.environ.get(ENV_ENHANCE_VENV)
    model = os.environ.get(ENV_ENHANCE_MODEL)
    return (Path(venv).expanduser() if venv else None,
            Path(model).expanduser() if model else None)


def ffmpeg_bin() -> str:
    return os.environ.get(ENV_FFMPEG, "ffmpeg")


def ffprobe_bin() -> str:
    ff = ffmpeg_bin()
    return ff[: -len("ffmpeg")] + "ffprobe" if ff.endswith("ffmpeg") else "ffprobe"
