"""narrate SCRIPT_FILE [--release] [--no-enhance] [--music FILE] ..."""

from __future__ import annotations

import argparse
import asyncio
import json
import subprocess
import sys
import time
from pathlib import Path

from . import __version__
from . import audio as A
from . import config as C
from . import tts
from .assemble import assemble, srt, timing_json
from .generate import WORK_SR, synthesize_all
from .pronounce import Pronouncer
from .script import parse_script


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="narrate",
        description="Turn a script into a YouTube voiceover: Edge TTS clips with real "
                    "pauses, optional Resemble Enhance, -16 LUFS, 48 kHz, subtitles "
                    "and a timing file.")
    p.add_argument("script", nargs="?", type=Path, help="script file (.md or .txt)")
    p.add_argument("--release", action="store_true",
                   help="final release: adds Resemble Enhance (slow)")
    p.add_argument("--no-enhance", action="store_true",
                   help="with --release, skip Resemble Enhance")
    p.add_argument("--music", type=Path, help="background music to duck under the voice")
    p.add_argument("--out", type=Path,
                   help="output folder (default: <script folder>/<script name>.narration)")
    p.add_argument("--config", type=Path, help="voice.toml to use")
    p.add_argument("--pronunciation", type=Path, help="pronunciation.toml to use")
    p.add_argument("--backend", help=f"TTS backend (available: {', '.join(tts.available())})")
    p.add_argument("--voice", help="override the voice from voice.toml")
    p.add_argument("--rate", help="override the rate, e.g. -12%%")
    p.add_argument("--dry-run", action="store_true",
                   help="show paragraphs, sentences and respellings; make no audio")
    p.add_argument("--scan", action="store_true",
                   help="list words the voice may mispronounce (rare words, names, digits); "
                        "make no audio")
    p.add_argument("--test-words", nargs="*", metavar="WORD",
                   help="make one short test clip per word (default: every flagged or "
                        "respelled word in the script) to listen to")
    p.add_argument("--whisper", action="store_true",
                   help="after generating, transcribe with Whisper and list spots that "
                        "differ from the script")
    p.add_argument("--check", type=Path, metavar="RUN_DIR",
                   help="run only the Whisper check on an earlier output folder")
    p.add_argument("--whisper-model", default="small.en",
                   help="Whisper model for --whisper/--check (default: small.en)")
    p.add_argument("--check-enhance", action="store_true",
                   help="check the Resemble Enhance venv and model, then exit")
    p.add_argument("--list-voices", action="store_true", help="list English Edge voices")
    p.add_argument("--version", action="version", version=f"narrate {__version__}")
    return p


def project_storage(script: Path) -> bool:
    """In the video project recordings live on the secondary drive (tools/storage/storage.py): make this video's
    link, or stop when the drive is not connected. True for any script outside that project."""
    for p in script.resolve().parents:
        tool = p / "tools" / "storage" / "storage.py"
        if tool.is_file():
            return subprocess.run([sys.executable, str(tool), "ensure", "--lenient"],
                                  stdout=subprocess.DEVNULL).returncode == 0
    return True


def next_version_dir(base: Path) -> Path:
    """New v1, v2, ... folder each run, so earlier versions are never overwritten.
    ``<mode>/latest`` points at the newest one."""
    base.mkdir(parents=True, exist_ok=True)
    n = 1 + max((int(p.name[1:]) for p in base.glob("v*") if p.name[1:].isdigit()), default=0)
    out = base / f"v{n}"
    out.mkdir()
    latest = base / "latest"
    try:
        if latest.is_symlink() or latest.exists():
            latest.unlink()
        latest.symlink_to(out.name, target_is_directory=True)
    except OSError:
        pass  # symlinks may be unavailable (e.g. Windows without dev mode)
    return out


def log(msg: str) -> None:
    print(msg, flush=True)


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.check_enhance:
        from .enhance import main_check
        return main_check()
    if args.list_voices:
        from .tts.edge import list_voices
        print("\n".join(asyncio.run(list_voices())))
        return 0
    if args.check is not None:
        from .words import run_whisper_check
        return run_whisper_check(args.check, args.whisper_model, log=log)[0]
    if args.script is None:
        build_parser().error("SCRIPT_FILE is required")
    if not args.script.is_file():
        build_parser().error(f"{args.script} not found")
    if args.no_enhance and not args.release:
        log("Note: --no-enhance only matters with --release (drafts never enhance).")

    cfg_path = C.find_file("voice.toml", args.script, args.config)
    cfg = C.load_config(cfg_path)
    pron_paths = C.pronunciation_files(args.script, args.pronunciation)
    pronounce = Pronouncer(*C.load_pronunciations(pron_paths))
    pron_path = " + ".join(str(p) for p in pron_paths) or None
    if args.backend:
        cfg["tts"]["backend"] = args.backend
    if args.voice:
        cfg["tts"]["voice"] = args.voice
    if args.rate:
        cfg["tts"]["rate"] = args.rate

    sc = cfg["script"]
    chapters = parse_script(args.script.read_text(encoding="utf-8"),
                            speak_headings=sc["speak_headings"],
                            skip_front_matter=sc["skip_front_matter"],
                            strip_patterns=sc["strip_patterns"])
    paragraphs = [p for ch in chapters for p in ch.paragraphs]
    if not paragraphs:
        log("No narration text found in the script.")
        return 1

    release = args.release
    enhance = release and not args.no_enhance
    mode = "release" if release else "draft"
    log(f"narrate {__version__}: {args.script} ({mode}{', enhanced' if enhance else ''})")
    log(f"  config: {cfg_path or 'built-in defaults'}; pronunciation: {pron_path or 'none'}")
    log(f"  {len(chapters)} chapters, {len(paragraphs)} paragraphs, "
        f"{sum(len(p.sentences) for p in paragraphs)} sentences, "
        f"{sum(len(p.text.split()) for p in paragraphs)} words")

    if args.dry_run:
        for ch in chapters:
            log(f"\n== Chapter {ch.index + 1}: {ch.title or '(untitled)'}")
            for p in ch.paragraphs:
                tag = f" [scene {p.scene}]" if p.scene else ""
                log(f"-- paragraph {p.index + 1}{tag}" +
                    (f" (+{p.extra_pause:g} s pause)" if p.extra_pause else ""))
                for s in p.sentences:
                    spoken = pronounce(s)
                    log(f"   {s}" + (f"\n     spoken: {spoken}" if spoken != s else ""))
        return 0

    out_root = args.out or args.script.resolve().parent / f"{args.script.stem}.narration"
    if not args.out and not project_storage(args.script):
        return 1

    if args.scan or args.test_words is not None:
        from . import words as W
        wl = W.WordList()
        review, covered = W.scan(chapters, pronounce, wl, C.load_reviewed(pron_paths))
        if args.scan:
            text = W.scan_report(review, covered, pronounce, wl)
            out_root.mkdir(parents=True, exist_ok=True)
            (out_root / "pronunciation-scan.md").write_text(text, encoding="utf-8")
            log(text)
            log(f"Saved -> {(out_root / 'pronunciation-scan.md').resolve().as_uri()}")
            if args.test_words is None:
                return 0
        targets = args.test_words or [f.word for f in review + covered]
        backend = tts.get_backend(cfg["tts"]["backend"], cfg["tts"])
        from .generate import ClipCache
        tdir = next_version_dir(out_root / "word-tests")
        log(f"Making {len(targets)} test clips ({cfg['tts']['voice']}, rate {cfg['tts']['rate']})...")
        res = asyncio.run(W.make_word_tests(targets, chapters, pronounce,
                                            ClipCache(out_root / ".cache" / "tts", backend), tdir,
                                            int(cfg["tts"].get("retries", 3)), log=log))
        (tdir / "word-tests.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
        if args.whisper:
            run, engine = W.load_whisper(args.whisper_model)
            if run is None:
                log("Whisper is not installed (pip install faster-whisper); skipping the check.")
            else:
                for r in res:
                    r["whisper_heard"] = " ".join(w for _, _, w in run(tdir / r["file"])).strip()
                    log(f"  {r['word']:<24} heard: {r['whisper_heard']}")
                (tdir / "word-tests.json").write_text(json.dumps(res, indent=2, ensure_ascii=False),
                                                      encoding="utf-8")
        log(f"Test clips -> {tdir.resolve().as_uri()}")
        log("Listen to each one. Fix a respelling in pronunciation.toml and run --test-words WORD again.")
        return 0

    out = next_version_dir(out_root / mode)
    cache = out_root / ".cache"
    t0 = time.time()

    # 1. Generation
    backend = tts.get_backend(cfg["tts"]["backend"], cfg["tts"])
    note = backend.licence_note()
    if note:
        log(f"  licence: {note}")
    log(f"Generating {len(paragraphs)} clips with {backend.name} "
        f"({cfg['tts']['voice']}, rate {cfg['tts']['rate']})...")
    clips = asyncio.run(synthesize_all(chapters, backend, pronounce, cfg, cache / "tts", log=log))
    tl = assemble(chapters, clips, WORK_SR, cfg["pauses"])
    raw_path = cache / f"{mode}-narration-raw.wav"
    A.write_wav(raw_path, tl.audio, WORK_SR)
    log(f"Narration: {tl.duration / 60:.1f} min")

    # 2. Refinement (release only)
    voice_src = raw_path
    if enhance:
        from .enhance import EnhanceError, enhance_audio
        est = tl.duration / 21 * 3.5
        log(f"Running Resemble Enhance (roughly {est:.0f} min on a laptop CPU)...")
        try:
            enhanced = enhance_audio(tl.audio, WORK_SR, cfg["enhance"], cache / "enhance", log=log)
        except EnhanceError as e:
            log(f"ERROR: {e}")
            return 2
        voice_src = cache / "release-narration-enhanced.wav"
        A.write_wav(voice_src, enhanced, 44100)

    # 3. Mixing
    mix = cfg["mix"]
    sr = int(mix["sample_rate"])
    narration = out / "narration.wav"
    log(f"Normalising to {mix['target_lufs']} LUFS and exporting {sr} Hz...")
    from .mix import check, duck_music, normalise
    normalise(voice_src, narration, mix)
    files = {"narration": narration.name}
    report: dict = {"mode": mode, "enhanced": enhance, "backend": backend.name,
                    "voice": cfg["tts"]["voice"], "rate": cfg["tts"]["rate"],
                    "commercial_use_ok": backend.commercial_use, "licence_note": note,
                    "checks": {"narration": check(narration, mix, sr)}}
    if args.music:
        if not args.music.is_file():
            log(f"ERROR: music file {args.music} not found")
            return 1
        mixed = out / "mix.wav"
        log(f"Ducking {args.music.name} under the voice...")
        spans = [(sn["start"], sn["end"]) for p in tl.paragraphs if not p["heading"] for sn in p["sentences"]]
        duck_music(narration, args.music, mixed, mix, tl.duration, spans)
        files["mix"] = mixed.name
        report["checks"]["mix"] = check(mixed, mix, sr)

    (out / "subtitles.srt").write_text(srt(tl), encoding="utf-8")
    files["subtitles"] = "subtitles.srt"
    timing = timing_json(tl, script=str(args.script), mode=mode, sample_rate=sr, audio_files=files)
    (out / "timing.json").write_text(json.dumps(timing, indent=2, ensure_ascii=False),
                                     encoding="utf-8")
    report["duration"] = round(tl.duration, 3)
    report["seconds_taken"] = round(time.time() - t0, 1)
    (out / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")

    log(f"\nDone in {report['seconds_taken']:.0f} s -> {out.resolve().as_uri()}")
    for f in [*files.values(), "timing.json", "report.json"]:
        log(f"  {(out / f).resolve().as_uri()}")
    for name, c in report["checks"].items():
        log(f"  {name}: {c['integrated_lufs']} LUFS, true peak {c['true_peak_db']} dBTP, "
            f"{c['clipped_samples']} clipped samples")
        for w in c["warnings"]:
            log(f"  WARNING ({name}): {w}")
    if args.whisper:
        from .words import run_whisper_check
        run_whisper_check(out, args.whisper_model, log=log)
    return 0


if __name__ == "__main__":
    sys.exit(main())
