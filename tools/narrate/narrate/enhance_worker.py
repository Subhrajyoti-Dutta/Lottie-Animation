"""Resemble Enhance worker. Runs INSIDE the separate enhance venv.

    $NARRATE_ENHANCE_VENV/bin/python enhance_worker.py MANIFEST.json

This file must not import anything from narrate (that package lives in a
different environment). It reads the chunk list from the manifest, enhances
every chunk that has no output yet, and writes each result atomically, so a
crash or Ctrl+C loses at most the chunk in progress. Run it again to resume.
"""

from __future__ import annotations

import gc
import json
import sys
import time
from pathlib import Path


def main() -> int:
    manifest_path = Path(sys.argv[1])
    m = json.loads(manifest_path.read_text())
    s = m["settings"]
    run_dir = Path(m["model_dir"])
    work = manifest_path.parent

    import torch
    import torchaudio
    from resemble_enhance.enhancer.inference import denoise, enhance

    torch.set_grad_enabled(False)
    todo = [c for c in m["chunks"] if not c["silent"] and not (work / c["out"]).exists()]
    total = sum(1 for c in m["chunks"] if not c["silent"])
    done_before = total - len(todo)
    print(f"enhance: {done_before}/{total} chunks already done, {len(todo)} to go", flush=True)

    for n, c in enumerate(todo, start=1):
        t0 = time.perf_counter()
        dwav, sr = torchaudio.load(str(work / c["in"]))
        dwav = dwav.mean(0)
        if s["mode"] == "denoise":
            hwav, out_sr = denoise(dwav=dwav, sr=sr, device=s["device"], run_dir=run_dir)
        else:
            hwav, out_sr = enhance(
                dwav=dwav, sr=sr, device=s["device"], nfe=int(s["nfe"]),
                solver=s["solver"], lambd=float(s["lambd"]), tau=float(s["tau"]),
                run_dir=run_dir,
            )
        out = work / c["out"]
        tmp = out.with_name(out.stem + ".part.wav")
        torchaudio.save(str(tmp), hwav.detach().cpu()[None].float(), out_sr)
        tmp.replace(out)
        del dwav, hwav
        gc.collect()
        dt = time.perf_counter() - t0
        print(f"enhance: chunk {done_before + n}/{total} done in {dt:.0f} s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
