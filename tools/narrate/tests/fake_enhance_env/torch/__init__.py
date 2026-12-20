"""Tiny numpy stand-in for torch, just enough for enhance_worker.py tests."""
import numpy as np


class Tensor:
    def __init__(self, a):
        self.a = np.asarray(a, dtype=np.float32)

    def mean(self, axis):
        return Tensor(self.a.mean(axis))

    def detach(self):
        return self

    def cpu(self):
        return self

    def float(self):
        return self

    def __getitem__(self, idx):
        return Tensor(self.a[idx])


def set_grad_enabled(flag):
    return None
