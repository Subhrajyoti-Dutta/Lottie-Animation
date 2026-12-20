import struct
import wave

import numpy as np

from torch import Tensor


def load(path):
    """Read 16-bit PCM or 32-bit float WAV (whatever ffmpeg wrote)."""
    raw = open(path, "rb").read()
    pos, fmt, ch, sr, bits, data = 12, None, 1, 0, 16, b""
    while pos + 8 <= len(raw):
        cid, size = raw[pos:pos + 4], struct.unpack("<I", raw[pos + 4:pos + 8])[0]
        body = raw[pos + 8:pos + 8 + size]
        if cid == b"fmt ":
            fmt, ch, sr = struct.unpack("<HHI", body[:8])
            bits = struct.unpack("<H", body[14:16])[0]
            if fmt == 0xFFFE:  # WAVE_FORMAT_EXTENSIBLE
                fmt = struct.unpack("<H", body[24:26])[0]
        elif cid == b"data":
            data = body
        pos += 8 + size + (size & 1)
    if fmt == 3 and bits == 32:
        a = np.frombuffer(data, dtype="<f4")
    else:
        a = np.frombuffer(data, dtype="<i2").astype(np.float32) / 32767
    return Tensor(a.reshape(-1, ch).T), sr


def save(path, tensor, sr):
    a = np.clip(tensor.a.reshape(-1), -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((a * 32767).astype("<i2").tobytes())
