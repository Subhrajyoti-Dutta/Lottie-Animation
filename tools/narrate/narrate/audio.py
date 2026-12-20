"""Small audio helpers built on ffmpeg and numpy (mono float32 everywhere)."""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

import numpy as np

from .config import ffmpeg_bin, ffprobe_bin


class FFmpegError(RuntimeError):
    pass


def run_ffmpeg(args: list[str], *, input_bytes: bytes | None = None,
               capture: bool = True) -> subprocess.CompletedProcess:
    cmd = [ffmpeg_bin(), "-hide_banner", "-nostdin", *args]
    proc = subprocess.run(cmd, input=input_bytes, capture_output=capture)
    if proc.returncode != 0:
        err = proc.stderr.decode(errors="replace")[-2000:] if proc.stderr else ""
        raise FFmpegError(f"ffmpeg failed ({' '.join(args[:6])} ...):\n{err}")
    return proc


def read_audio(path: Path, sr: int, channels: int = 1) -> np.ndarray:
    """Decode any audio file to float32 at ``sr`` (mono unless ``channels`` > 1,
    then interleaved samples)."""
    proc = run_ffmpeg(["-i", str(path), "-ac", str(channels), "-ar", str(sr),
                       "-f", "f32le", "-"])
    return np.frombuffer(proc.stdout, dtype=np.float32).copy()


def write_wav(path: Path, audio: np.ndarray, sr: int, codec: str = "pcm_f32le") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.stem + ".part" + path.suffix)
    run_ffmpeg(["-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-",
                "-c:a", codec, str(tmp)],
               input_bytes=np.ascontiguousarray(audio, dtype=np.float32).tobytes())
    tmp.replace(path)


def silence(seconds: float, sr: int) -> np.ndarray:
    return np.zeros(max(0, int(round(seconds * sr))), dtype=np.float32)


def frame_rms_db(audio: np.ndarray, sr: int, frame_s: float = 0.01) -> np.ndarray:
    n = max(1, int(sr * frame_s))
    frames = len(audio) // n
    if frames == 0:
        return np.array([-120.0])
    x = audio[: frames * n].reshape(frames, n).astype(np.float64)
    rms = np.sqrt(np.mean(x * x, axis=1))
    return 20 * np.log10(np.maximum(rms, 1e-6))


def trim_silence(audio: np.ndarray, sr: int, threshold_db: float = -45.0,
                 keep_s: float = 0.03) -> tuple[np.ndarray, int]:
    """Trim quiet edges. Returns (trimmed, samples removed from the start)."""
    frame = int(sr * 0.01)
    db = frame_rms_db(audio, sr)
    loud = np.nonzero(db > threshold_db)[0]
    if len(loud) == 0:
        return audio[:0], 0
    keep = int(sr * keep_s)
    start = max(0, loud[0] * frame - keep)
    end = min(len(audio), (loud[-1] + 1) * frame + keep)
    out = audio[start:end].copy()
    fade(out, sr, 0.005)
    return out, start


def fade(audio: np.ndarray, sr: int, seconds: float) -> None:
    """In-place short fade in and out to avoid clicks at cut points."""
    n = min(len(audio) // 2, int(sr * seconds))
    if n <= 0:
        return
    ramp = np.linspace(0.0, 1.0, n, dtype=np.float32)
    audio[:n] *= ramp
    audio[-n:] *= ramp[::-1]


def quietest_point(audio: np.ndarray, sr: int, lo: int, hi: int, win_s: float = 0.02) -> int:
    """Sample index of the quietest short window between lo and hi."""
    lo, hi = max(0, lo), min(len(audio), hi)
    if hi - lo <= 1:
        return max(0, min(len(audio), (lo + hi) // 2))
    win = max(1, int(sr * win_s))
    seg = audio[lo:hi].astype(np.float64) ** 2
    if len(seg) <= win:
        return (lo + hi) // 2
    energy = np.convolve(seg, np.ones(win), mode="valid")
    return lo + int(np.argmin(energy)) + win // 2


def silent_span(audio: np.ndarray, sr: int, center: int, threshold_db: float = -50.0) -> float:
    """Length in seconds of the quiet region around ``center``."""
    frame = int(sr * 0.005)
    if frame <= 0 or len(audio) == 0:
        return 0.0

    def quiet(i: int) -> bool:
        seg = audio[i:i + frame]
        if len(seg) == 0:
            return False
        rms = float(np.sqrt(np.mean(seg.astype(np.float64) ** 2)))
        return 20 * np.log10(max(rms, 1e-6)) < threshold_db

    left = center
    while left - frame >= 0 and quiet(left - frame):
        left -= frame
    right = center
    while right + frame <= len(audio) and quiet(right):
        right += frame
    return (right - left) / sr


def loudness_stats(path: Path) -> dict:
    """Integrated loudness (LUFS), loudness range and true peak (dBTP)."""
    proc = run_ffmpeg(["-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"])
    text = proc.stderr.decode(errors="replace")
    summary = text[text.rfind("Summary:"):]

    def grab(label: str) -> float | None:
        m = re.search(rf"{label}:\s*(-?[\d.]+|-inf)", summary)
        if not m:
            return None
        return float("-inf") if m.group(1) == "-inf" else float(m.group(1))

    return {"integrated_lufs": grab("I"), "lra": grab("LRA"), "true_peak_db": grab("Peak")}


def loudnorm_measure(path: Path, target: float, tp: float, lra: float,
                     pre: str = "") -> dict:
    proc = run_ffmpeg(["-i", str(path), "-af",
                       f"{pre}loudnorm=I={target}:TP={tp}:LRA={lra}:print_format=json",
                       "-f", "null", "-"])
    text = proc.stderr.decode(errors="replace")
    blob = text[text.rfind("{"): text.rfind("}") + 1]
    return json.loads(blob)


def count_clipped(audio: np.ndarray, limit: float = 0.999) -> int:
    return int(np.count_nonzero(np.abs(audio) >= limit))


def channel_count(path: Path) -> int:
    proc = subprocess.run([ffprobe_bin(), "-v", "error", "-select_streams", "a:0",
                           "-show_entries", "stream=channels", "-of", "csv=p=0", str(path)],
                          capture_output=True, text=True)
    try:
        return max(1, int(proc.stdout.strip().split()[0]))
    except (ValueError, IndexError):
        return 1
