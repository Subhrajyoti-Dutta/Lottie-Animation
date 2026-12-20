"""Step 3: loudness-normalise the narration, duck music under it, export 48 kHz."""

from __future__ import annotations

import math
from pathlib import Path

from . import audio as A


# Mono -> stereo with both channels at full level. (aformat's rematrix would
# drop a mono source by 3 dB.) The outputs are dual-mono stereo on purpose:
# loudness is measured the way YouTube measures a stereo upload, so the file
# really is -16 LUFS once it sits in the video.
TO_STEREO = "pan=stereo|c0=c0|c1=c0,"


def normalise(src: Path, dst: Path, mix: dict) -> dict:
    """Two-pass EBU R128 loudnorm to ``target_lufs`` and resample to 48 kHz."""
    target, tp, lra = mix["target_lufs"], mix["true_peak_db"], mix["lra"]
    m = A.loudnorm_measure(src, target, tp, lra, pre=TO_STEREO)
    af = (f"{TO_STEREO}loudnorm=I={target}:TP={tp}:LRA={lra}"
          f":measured_I={m['input_i']}:measured_TP={m['input_tp']}"
          f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}"
          f":offset={m['target_offset']}:linear=true:print_format=json"
          f",aresample={mix['sample_rate']}:resampler=soxr")
    try:
        A.run_ffmpeg(["-y", "-i", str(src), "-af", af, "-ar", str(mix["sample_rate"]),
                      "-c:a", "pcm_s24le", str(dst)])
    except A.FFmpegError:
        # Some ffmpeg builds lack soxr; fall back to the default resampler.
        A.run_ffmpeg(["-y", "-i", str(src), "-af", af.replace(":resampler=soxr", ""),
                      "-ar", str(mix["sample_rate"]), "-c:a", "pcm_s24le", str(dst)])
    return m


def swell_gaps(spans: list[tuple[float, float]], duration: float, min_gap: float) -> list[tuple[float, float]]:
    """Pauses longer than ``min_gap`` seconds (including before the first and after the last
    sentence). Only these let the music rise; shorter pauses keep it ducked."""
    gaps, t = [], 0.0
    for a, b in sorted(spans):
        if a - t > min_gap:
            gaps.append((t, a))
        t = max(t, b)
    if duration - t > min_gap:
        gaps.append((t, duration))
    return gaps


def music_gain_expr(gaps: list[tuple[float, float]], duck_db: float, ramp: float) -> str:
    """ffmpeg volume expression: ``duck_db`` under the voice, 0 dB inside long pauses,
    with ``ramp`` second eased rises and falls that stay inside the pause."""
    duck = 10 ** (duck_db / 20)
    if not gaps:
        return f"{duck:.5f}"
    parts = []
    for a, b in gaps:
        r = min(ramp, (b - a) / 2)
        # trapezoid: rise over [a, a+r], hold, fall over [b-r, b]
        parts.append(f"clip(min((t-{a:.3f})/{r:.3f},({b:.3f}-t)/{r:.3f}),0,1)")
    up = "max(" + ",".join(parts) + ")" if len(parts) > 1 else parts[0]
    # max() in ffmpeg takes two arguments: fold the list
    if len(parts) > 2:
        up = parts[0]
        for q in parts[1:]:
            up = f"max({up},{q})"
    return f"{duck:.5f}+(1-{duck:.5f})*{up}"


def duck_music(voice: Path, music: Path, dst: Path, mix: dict, duration: float,
               spans: list[tuple[float, float]] | None = None) -> None:
    """Loop/trim the music to the narration, level it, and keep it ducked under the voice.
    With sentence ``spans`` the music only rises in pauses longer than
    ``mix['music_swell_min_gap']`` (default 2.5 s); without them a sidechain compressor ducks it."""
    sr = mix["sample_rate"]
    if spans is not None:
        gaps = swell_gaps(spans, duration, float(mix.get("music_swell_min_gap", 2.5)))
        expr = music_gain_expr(gaps, float(mix.get("music_duck_db", -14.0)), float(mix.get("music_swell_ramp", 0.8)))
        _mix_with_envelope(voice, music, dst, mix, duration, expr)
        return
    music_channels = A.channel_count(music)
    fade_start = max(0.0, duration - float(mix["music_fade_out"]))
    graph = (
        f"[1:a]aresample={sr},aformat=channel_layouts=stereo|mono,"
        f"pan=stereo|c0=c0|c1=c{'1' if music_channels > 1 else '0'},"
        f"loudnorm=I={mix['music_lufs']}:TP=-3:LRA=11,aresample={sr},"
        f"atrim=0:{duration:.3f},asetpts=N/SR/TB,"
        f"afade=t=out:st={fade_start:.3f}:d={mix['music_fade_out']}[music];"
        f"[0:a]asplit=2[voice][key];"
        f"[music][key]sidechaincompress=threshold={mix['duck_threshold']}"
        f":ratio={mix['duck_ratio']}:attack={mix['duck_attack_ms']}"
        f":release={mix['duck_release_ms']}:makeup=1[ducked];"
        f"[voice][ducked]amix=inputs=2:duration=first:normalize=0,"
        f"alimiter=limit={10 ** (mix['true_peak_db'] / 20):.4f}:level=false:latency=1[out]"
    )
    A.run_ffmpeg(["-y", "-i", str(voice), "-stream_loop", "-1", "-i", str(music),
                  "-filter_complex", graph, "-map", "[out]", "-ar", str(sr),
                  "-c:a", "pcm_s24le", "-t", f"{duration:.3f}", str(dst)])


def check(path: Path, mix: dict, sr: int) -> dict:
    """Loudness, true peak and clipped-sample count, with warnings."""
    stats = A.loudness_stats(path)
    samples = A.read_audio(path, sr, channels=A.channel_count(path))
    stats["clipped_samples"] = A.count_clipped(samples)
    stats["sample_peak_db"] = round(
        20 * math.log10(max(float(abs(samples).max()) if len(samples) else 0, 1e-9)), 2)
    warnings = []
    if stats["clipped_samples"]:
        warnings.append(f"{stats['clipped_samples']} clipped samples")
    if stats["true_peak_db"] is not None and stats["true_peak_db"] > mix["true_peak_db"] + 0.5:
        warnings.append(f"true peak {stats['true_peak_db']} dBTP is above {mix['true_peak_db']}")
    if stats["integrated_lufs"] is not None and abs(stats["integrated_lufs"] - mix["target_lufs"]) > 1.0:
        warnings.append(f"loudness {stats['integrated_lufs']} LUFS is off target {mix['target_lufs']}")
    stats["warnings"] = warnings
    return stats


def _mix_with_envelope(voice: Path, music: Path, dst: Path, mix: dict, duration: float, expr: str) -> None:
    sr = mix["sample_rate"]
    music_channels = A.channel_count(music)
    fade_start = max(0.0, duration - float(mix["music_fade_out"]))
    graph = (
        f"[1:a]aresample={sr},aformat=channel_layouts=stereo|mono,"
        f"pan=stereo|c0=c0|c1=c{'1' if music_channels > 1 else '0'},"
        f"loudnorm=I={mix['music_lufs']}:TP=-3:LRA=11,aresample={sr},"
        f"atrim=0:{duration:.3f},asetpts=N/SR/TB,"
        f"volume=eval=frame:volume='{expr}',"
        f"afade=t=out:st={fade_start:.3f}:d={mix['music_fade_out']}[music];"
        f"[0:a][music]amix=inputs=2:duration=first:normalize=0,"
        f"alimiter=limit={10 ** (mix['true_peak_db'] / 20):.4f}:level=false:latency=1[out]"
    )
    A.run_ffmpeg(["-y", "-i", str(voice), "-stream_loop", "-1", "-i", str(music),
                  "-filter_complex", graph, "-map", "[out]", "-ar", str(sr),
                  "-c:a", "pcm_s24le", "-t", f"{duration:.3f}", str(dst)])
