"""Step 2 (release only): Resemble Enhance in ~6 s chunks, resumable.

The stock resemble-enhance CLI peaks above 6.6 GB of RAM on long files. We
cut the narration into ~6 s chunks at quiet points, enhance them one by one
in a separate process (its own venv), and crossfade them back together.
Each finished chunk is saved, so a crash resumes where it stopped.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

from . import audio as A
from .config import ENV_ENHANCE_MODEL, ENV_ENHANCE_VENV, enhance_paths

OUT_SR = 44100  # Resemble Enhance's output rate
WORKER = Path(__file__).with_name("enhance_worker.py")

SETUP_HINT = (
    "Run tools/narrate/scripts/setup_enhance.sh once, then set:\n"
    f"  export {ENV_ENHANCE_VENV}=~/.venvs/resemble-enhance\n"
    f"  export {ENV_ENHANCE_MODEL}=<model folder printed by the script>/enhancer_stage2"
)


class EnhanceError(RuntimeError):
    pass


def venv_python(venv: Path) -> Path:
    for rel in ("bin/python", "Scripts/python.exe"):
        p = venv / rel
        if p.exists():
            return p
    raise EnhanceError(f"No python found in {ENV_ENHANCE_VENV}={venv}\n{SETUP_HINT}")


def check_setup() -> tuple[Path, Path]:
    venv, model = enhance_paths()
    if venv is None or model is None:
        raise EnhanceError(f"{ENV_ENHANCE_VENV} and {ENV_ENHANCE_MODEL} must be set.\n{SETUP_HINT}")
    py = venv_python(venv)
    weights = model / "ds" / "G" / "default" / "mp_rank_00_model_states.pt"
    if not (model / "hparams.yaml").exists() or not weights.exists():
        raise EnhanceError(
            f"{ENV_ENHANCE_MODEL}={model} does not look like the enhancer_stage2 model "
            f"(need hparams.yaml and ds/G/default/mp_rank_00_model_states.pt).\n{SETUP_HINT}")
    if weights.stat().st_size < 1_000_000:
        raise EnhanceError(f"{weights} is tiny: the Git LFS download did not finish. "
                           "Run `git lfs pull` in the model repo.")
    return py, model


def plan_chunks(audio: np.ndarray, sr: int, chunk_s: float, search_s: float = 1.0) -> list[int]:
    """Cut points (sample indices, including 0 and len) near every ``chunk_s``,
    moved to the quietest spot within +-``search_s`` so cuts land in pauses."""
    cuts = [0]
    n = len(audio)
    step = int(chunk_s * sr)
    while n - cuts[-1] > step + int(search_s * sr):
        target = cuts[-1] + step
        lo = max(cuts[-1] + int(0.5 * chunk_s * sr), target - int(search_s * sr))
        hi = min(n, target + int(search_s * sr))
        cuts.append(A.quietest_point(audio, sr, lo, hi))
    cuts.append(n)
    return cuts


def crossfade_join(chunks: list[np.ndarray], cuts_out: list[int], half: int) -> np.ndarray:
    """Overlap-add chunks that each extend ``half`` samples past their cut points."""
    total = cuts_out[-1]
    out = np.zeros(total + 2 * half, dtype=np.float32)
    weight = np.zeros_like(out)
    ramp = np.linspace(0.0, 1.0, 2 * half, dtype=np.float32) if half > 0 else None
    for i, ch in enumerate(chunks):
        a, b = cuts_out[i], cuts_out[i + 1]
        start = a - half if i > 0 else a
        end = b + half if i < len(chunks) - 1 else b
        want = end - start
        seg = np.zeros(want, dtype=np.float32)
        seg[: min(want, len(ch))] = ch[:want]
        w = np.ones(want, dtype=np.float32)
        if ramp is not None:
            if i > 0:
                w[: 2 * half] = ramp[: min(2 * half, want)]
            if i < len(chunks) - 1:
                w[-2 * half:] = np.minimum(w[-2 * half:], ramp[::-1])
        out[start + half: end + half] += seg * w
        weight[start + half: end + half] += w
    out = out[half: half + total]
    weight = weight[half: half + total]
    return out / np.maximum(weight, 1e-6)


@contextlib.contextmanager
def heavy_job_lock(log):
    """Only one Resemble Enhance job at a time on this machine."""
    path = Path(tempfile.gettempdir()) / "narrate-enhance.lock"
    f = open(path, "w")
    try:
        try:
            import fcntl
        except ImportError:  # Windows: no lock, just run
            yield
            return
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            log("Another enhance job is running; waiting for it to finish...")
            fcntl.flock(f, fcntl.LOCK_EX)
        yield
    finally:
        f.close()


def enhance_audio(audio: np.ndarray, sr: int, settings: dict, work_root: Path,
                  log=print, python: Path | None = None, model: Path | None = None) -> np.ndarray:
    """Enhance ``audio`` (mono float32 at ``sr``); returns float32 at 44.1 kHz,
    same duration."""
    if python is None or model is None:
        python, model = check_setup()
    key_src = hashlib.sha256(audio.tobytes())
    key_src.update(json.dumps(settings, sort_keys=True).encode())
    work = work_root / key_src.hexdigest()[:16]
    (work / "in").mkdir(parents=True, exist_ok=True)
    (work / "out").mkdir(parents=True, exist_ok=True)

    cf = float(settings["crossfade_seconds"])
    half_in = int(cf / 2 * sr)
    cuts = plan_chunks(audio, sr, float(settings["chunk_seconds"]))
    chunks_meta = []
    for i in range(len(cuts) - 1):
        a = cuts[i] - (half_in if i > 0 else 0)
        b = cuts[i + 1] + (half_in if i < len(cuts) - 2 else 0)
        seg = audio[a:b]
        peak_db = 20 * np.log10(max(float(np.max(np.abs(seg))) if len(seg) else 0.0, 1e-9))
        silent = peak_db < float(settings["silence_dbfs"])
        name = f"{i:04d}.wav"
        if not silent and not (work / "in" / name).exists():
            A.write_wav(work / "in" / name, seg, sr)
        chunks_meta.append({"index": i, "in": f"in/{name}", "out": f"out/{name}",
                            "silent": bool(silent), "samples": int(b - a)})

    manifest = {"settings": settings, "model_dir": str(model), "sample_rate": sr,
                "chunks": chunks_meta}
    manifest_path = work / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=1))

    todo = [c for c in chunks_meta if not c["silent"] and not (work / c["out"]).exists()]
    speech = sum(1 for c in chunks_meta if not c["silent"])
    log(f"Resemble Enhance: {len(chunks_meta)} chunks ({speech} with speech, "
        f"{speech - len(todo)} already done). Work folder: {work}")
    if todo:
        with heavy_job_lock(log):
            t0 = time.time()
            env = dict(os.environ)
            env.setdefault("PYTHONUNBUFFERED", "1")
            proc = subprocess.Popen([str(python), str(WORKER), str(manifest_path)], env=env,
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            assert proc.stdout is not None
            tail: list[str] = []
            for line in proc.stdout:
                line = line.rstrip()
                tail = (tail + [line])[-30:]
                if line.startswith("enhance:"):
                    log("  " + line[len("enhance: "):])
            if proc.wait() != 0:
                raise EnhanceError("Resemble Enhance worker failed. Progress is saved; "
                                   "run the same command again to resume.\n" + "\n".join(tail))
            log(f"Resemble Enhance finished in {(time.time() - t0) / 60:.1f} min")

    ratio = OUT_SR / sr
    cuts_out = [int(round(c * ratio)) for c in cuts]
    half_out = int(round(half_in * ratio))
    pieces = []
    for c in chunks_meta:
        n_out = int(round(c["samples"] * ratio))
        if c["silent"]:
            pieces.append(np.zeros(n_out, dtype=np.float32))
            continue
        path = work / c["out"]
        if not path.exists():
            raise EnhanceError(f"Missing enhanced chunk {path}; run again to resume.")
        pieces.append(A.read_audio(path, OUT_SR))
    return crossfade_join(pieces, cuts_out, half_out)


def main_check() -> int:  # `narrate --check-enhance`
    try:
        py, model = check_setup()
    except EnhanceError as e:
        print(e, file=sys.stderr)
        return 1
    proc = subprocess.run([str(py), "-c", "import resemble_enhance, torch; print(torch.__version__)"],
                          capture_output=True, text=True)
    if proc.returncode != 0:
        print(f"resemble-enhance is not importable in {py}:\n{proc.stderr[-1500:]}", file=sys.stderr)
        return 1
    print(f"OK: torch {proc.stdout.strip()} in {py}; model {model}")
    return 0
