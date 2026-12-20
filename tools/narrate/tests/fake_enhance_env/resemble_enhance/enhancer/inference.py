"""Fake Resemble Enhance: resample to 44.1 kHz and halve the gain.

FAKE_ENHANCE_CRASH_AFTER=N makes the process die after N chunks (resume test).
"""
import os

import numpy as np

from torch import Tensor

_calls = 0


def _fake(dwav, sr):
    global _calls
    limit = os.environ.get("FAKE_ENHANCE_CRASH_AFTER")
    if limit is not None and _calls >= int(limit):
        raise SystemExit(3)
    _calls += 1
    x = dwav.a
    n = int(round(len(x) * 44100 / sr))
    y = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)
    return Tensor(0.5 * y), 44100


def enhance(dwav, sr, device, nfe=32, solver="midpoint", lambd=0.5, tau=0.5, run_dir=None):
    return _fake(dwav, sr)


def denoise(dwav, sr, device, run_dir=None):
    return _fake(dwav, sr)
