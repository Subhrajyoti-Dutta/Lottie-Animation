"""Builds the channel's sound library from code: sound effects and music beds.

Every sound is synthesised here from sine waves and noise. No samples or third-party
recordings are used, so the output is original work owned by the channel (see
shared/audio/LICENSES.md). Same seed -> same files, so the WAVs never need to go to Git.

Run (numpy only):  python3 tools/sound/make_sounds.py [--out public]
Writes public/sfx/*.wav (48 kHz mono) and public/music/*.wav (48 kHz stereo).
"""
import argparse
import os
import wave

import numpy as np

SR = 48000
rng = np.random.default_rng(1729)


# ---------------------------------------------------------------- helpers
def t_axis(sec):
    return np.arange(int(sec * SR)) / SR


def env_ad(n, attack=0.005, decay_pow=3.0):
    """Fast attack, curved decay to zero over n samples."""
    a = max(1, int(attack * SR))
    e = np.ones(n)
    e[:a] = np.linspace(0, 1, a)
    rest = n - a
    if rest > 0:
        e[a:] = (1 - np.linspace(0, 1, rest)) ** decay_pow
    return e


def env_adsr(n, a=0.02, r=0.1):
    e = np.ones(n)
    ai, ri = int(a * SR), int(r * SR)
    if ai: e[:ai] = np.linspace(0, 1, ai)
    if ri: e[-ri:] *= np.linspace(1, 0, ri)
    return e


def osc(freq, sec=None, n=None, shape='sine', phase=0.0):
    """freq may be a scalar or a per-sample array (for glides)."""
    if n is None: n = int(sec * SR)
    f = np.broadcast_to(np.asarray(freq, dtype=float), (n,))
    ph = 2 * np.pi * np.cumsum(f) / SR + phase
    if shape == 'sine': return np.sin(ph)
    if shape == 'tri': return 2 / np.pi * np.arcsin(np.sin(ph))
    if shape == 'soft_saw':  # band-limited-ish saw: 6 harmonics
        return sum(np.sin(ph * k) / k for k in range(1, 7)) * 0.6
    raise ValueError(shape)


def svf(x, cutoff, q=0.7, mode='lp'):
    """State-variable filter with per-sample cutoff (Hz). mode lp / bp / hp."""
    n = len(x)
    fc = np.broadcast_to(np.asarray(cutoff, dtype=float), (n,))
    f = 2 * np.sin(np.pi * np.clip(fc, 20, SR / 6) / SR)
    damp = 1 / q
    low = band = 0.0
    out = np.empty(n)
    for i in range(n):
        low += f[i] * band
        high = x[i] - low - damp * band
        band += f[i] * high
        out[i] = low if mode == 'lp' else band if mode == 'bp' else high
    return out


def fft_lowpass(x, cutoff):
    X = np.fft.rfft(x)
    fr = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / np.sqrt(1 + (fr / cutoff) ** 4)
    return np.fft.irfft(X, len(x))


def noise(sec):
    return rng.standard_normal(int(sec * SR))


def brown(sec):
    b = np.cumsum(noise(sec))
    b -= np.convolve(b, np.ones(4801) / 4801, mode='same')  # remove drift
    return b / (np.abs(b).max() + 1e-9)


def reverb(x, sec=1.6, mix=0.25):
    """Convolution with synthetic decaying noise (a small, soft room)."""
    n = int(sec * SR)
    ir = rng.standard_normal(n) * np.exp(-np.linspace(0, 7, n))
    ir = fft_lowpass(ir, 5000)
    ir /= np.sqrt((ir ** 2).sum())
    L = len(x) + n
    wet = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L)[: len(x) + n]
    out = np.concatenate([x, np.zeros(n)])
    return out * (1 - mix) + wet * mix * 3


def fade(x, fin=0.003, fout=0.01):
    a, b = int(fin * SR), int(fout * SR)
    if a: x[:a] *= np.linspace(0, 1, a)
    if b: x[-b:] *= np.linspace(1, 0, b)
    return x


def norm(x, peak_db=-1.0):
    return x / (np.abs(x).max() + 1e-9) * 10 ** (peak_db / 20)


def write(path, x, stereo=False):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    x = np.clip(x, -1, 1)
    data = (x * 32767).astype('<i2')
    with wave.open(path, 'wb') as w:
        w.setnchannels(2 if stereo else 1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((data.T.reshape(-1) if stereo else data).tobytes())


# ---------------------------------------------------------------- sound effects
def whoosh(sec=0.7, lo=300, hi=3500, peak=0.45):
    n = int(sec * SR)
    u = np.linspace(0, 1, n)
    cut = np.where(u < peak, lo + (hi - lo) * np.clip(u / peak, 0, 1) ** 1.5, hi - (hi - lo) * np.clip((u - peak) / (1 - peak), 0, 1) ** 0.8)
    e = np.where(u < peak, np.clip(u / peak, 0, 1) ** 2, np.clip(1 - (u - peak) / (1 - peak), 0, 1) ** 2)
    return fade(svf(noise(sec), cut, q=2.2, mode='bp') * e)


def pop(f0=900, f1=280, sec=0.14):
    n = int(sec * SR)
    f = f1 + (f0 - f1) * np.exp(-np.linspace(0, 1, n) * 25)
    return fade(osc(f, n=n) * env_ad(n, 0.001, 4) + noise(sec) * env_ad(n, 0.0005, 30) * 0.15)


def boing(sec=0.55, base=220):
    tt = t_axis(sec)
    f = base * (1 + 0.9 * np.exp(-tt * 9)) * (1 + 0.06 * np.sin(2 * np.pi * 16 * tt) * np.exp(-tt * 3))
    x = osc(f, n=len(tt), shape='tri') * env_ad(len(tt), 0.003, 2)
    return fade(x)


def thud(sec=0.5):
    tt = t_axis(sec)
    f = 45 + 80 * np.exp(-tt * 18)
    x = osc(f, n=len(tt)) * env_ad(len(tt), 0.001, 2.5)
    x += svf(noise(sec), 900) * env_ad(len(tt), 0.0005, 12) * 0.6
    return fade(x)


def boom(sec=2.6):
    tt = t_axis(sec)
    f = 32 + 60 * np.exp(-tt * 6)
    x = osc(f, n=len(tt)) * env_ad(len(tt), 0.002, 1.6)
    x += svf(brown(sec), 220) * env_ad(len(tt), 0.003, 1.8) * 0.9
    x += svf(noise(sec), 1500) * env_ad(len(tt), 0.0005, 20) * 0.25
    return fade(reverb(x, 1.8, 0.2))


def rumble_loop(sec=8.0):
    """Black hole ambience: deep, slowly breathing rumble that loops seamlessly."""
    tt = t_axis(sec)
    lfo = 0.6 + 0.4 * np.sin(2 * np.pi * tt / sec * 2)  # 2 cycles per loop -> seamless
    x = fft_lowpass(noise(sec), 110) * 3
    x += 0.5 * osc(36, n=len(tt)) + 0.25 * osc(54.0, n=len(tt))
    x *= lfo
    # make the loop seamless: crossfade tail into head
    k = int(0.5 * SR)
    x[:k] = x[:k] * np.linspace(0, 1, k) + x[-k:] * np.linspace(1, 0, k)
    return x[: len(tt) - k]


def riser(sec=2.0):
    tt = t_axis(sec)
    u = tt / sec
    x = svf(noise(sec), 400 + 6000 * u ** 2, q=3, mode='bp') * u ** 2
    x += osc(200 * 2 ** (u * 2), n=len(tt), shape='soft_saw') * u ** 3 * 0.3
    return fade(x, 0.01, 0.03)


def sparkle(sec=1.2, count=9):
    n = int(sec * SR)
    x = np.zeros(n)
    for i in range(count):
        st = int(rng.uniform(0, sec * 0.6) * SR)
        f = rng.choice([1568, 1760, 2093, 2349, 2637, 3136])
        m = n - st
        x[st:] += osc(f, n=m) * env_ad(m, 0.001, 6) * rng.uniform(0.4, 1)
    return fade(reverb(x, 1.0, 0.3)[:n])


def ding(sec=1.4, f=1318.5):
    n = int(sec * SR)
    x = sum(osc(f * r, n=n) * a * env_ad(n, 0.001, d) for r, a, d in [(1, 1, 3), (2.76, 0.4, 5), (5.4, 0.2, 8), (0.5, 0.3, 2)])
    return fade(x)


def tick(sec=0.05):
    n = int(sec * SR)
    return fade(osc(2400, n=n) * env_ad(n, 0.0005, 10) + noise(sec) * env_ad(n, 0.0002, 30) * 0.3)


def slide(sec=0.55, f0=300, f1=1100):
    tt = t_axis(sec)
    u = tt / sec
    f = f0 * (f1 / f0) ** (u ** 0.8) * (1 + 0.01 * np.sin(2 * np.pi * 6 * tt))
    return fade(osc(f, n=len(tt)) * np.sin(np.pi * u) ** 0.6)


def wobble(sec=0.7):
    tt = t_axis(sec)
    x = osc(140 * (1 + 0.12 * np.sin(2 * np.pi * 11 * tt)), n=len(tt), shape='tri')
    return fade(x * env_adsr(len(tt), 0.02, 0.3))


def step(sec=0.09):
    n = int(sec * SR)
    return fade(svf(noise(sec), 700) * env_ad(n, 0.001, 6) * 2 + osc(110, n=n) * env_ad(n, 0.001, 8) * 0.4)


def stretch(sec=1.6):
    """Rubbery stretching creak for spaghettification."""
    tt = t_axis(sec)
    u = tt / sec
    f = 90 * 2 ** (u * 2.5)
    x = osc(f * (1 + 0.03 * np.sin(2 * np.pi * 23 * tt)), n=len(tt), shape='soft_saw')
    x = svf(x, 600 + 2500 * u, q=4, mode='bp')
    return fade(x * np.sin(np.pi * u) ** 0.5, 0.02, 0.05)


def zap(sec=0.45):
    tt = t_axis(sec)
    f = 1800 * np.exp(-tt * 9) + 80
    x = np.sign(osc(f, n=len(tt))) * 0.5 + noise(sec) * 0.3
    return fade(svf(x, 3000) * env_ad(len(tt), 0.001, 2))



def air(sec=1.1, center=900, width=2.0):
    """A soft breath of air: much gentler than a whoosh, for calm movement."""
    tt = t_axis(sec)
    u = tt / sec
    e = np.sin(np.pi * u) ** 2
    x = svf(noise(sec), center * (0.8 + 0.4 * u), q=width, mode='bp')
    return fade(x * e, 0.02, 0.05)


def marimba(f, sec=1.0):
    """Wooden mallet tone, tuned to the music's keys."""
    n = int(sec * SR)
    x = osc(f, n=n) * env_ad(n, 0.001, 4) + 0.35 * osc(f * 3.9, n=n) * env_ad(n, 0.0005, 12) + 0.15 * osc(f * 9.2, n=n) * env_ad(n, 0.0003, 30)
    return fade(x)


def bloop(sec=0.3, f0=380, f1=760):
    tt = t_axis(sec)
    u = tt / sec
    return fade(osc(f0 * (f1 / f0) ** (u ** 0.5), n=len(tt)) * env_ad(len(tt), 0.004, 2.5))


def swell(sec=2.8):
    """Soft pad swell with a little shimmer: the chapter card arriving."""
    n = int(sec * SR)
    u = np.linspace(0, 1, n)
    fr = chord('F', 'add9', 4)
    x = sum(osc(f * d, n=n, phase=rng.uniform(0, 6)) for f in fr for d in (0.998, 1.002))
    e = np.where(u < 0.6, (u / 0.6) ** 2, (1 - (u - 0.6) / 0.4) ** 1.5)
    x = x * e + sparkle(sec, 5)[:n] * 0.5 * u
    return fade(reverb(x, 1.8, 0.35)[:n], 0.01, 0.2)


def click(sec=0.06, f=1800):
    n = int(sec * SR)
    return fade(osc(f, n=n) * env_ad(n, 0.0005, 12) + svf(noise(sec), 3000) * env_ad(n, 0.0002, 40) * 0.4)


SFX = {
    'whoosh': lambda: whoosh(0.7),
    'whoosh_long': lambda: whoosh(1.3, 200, 2800, 0.55),
    'swish': lambda: whoosh(0.28, 900, 6000, 0.4),
    'pop': lambda: pop(),
    'pop_soft': lambda: pop(650, 260, 0.12),
    'boing': lambda: boing(),
    'boing_small': lambda: boing(0.35, 330),
    'thud': thud,
    'boom': boom,
    'rumble_loop': rumble_loop,
    'riser': riser,
    'sparkle': sparkle,
    'ding': ding,
    'tick': tick,
    'slide': slide,
    'slide_down': lambda: slide(0.55, 1000, 280),
    'wobble': wobble,
    'step': step,
    'stretch': stretch,
    'zap': zap,
    'air_1': lambda: air(1.1, 700),
    'air_2': lambda: air(1.3, 1100, 1.6),
    'air_3': lambda: air(0.9, 1600, 2.5),
    'whoosh_b': lambda: whoosh(0.9, 250, 2200, 0.5),
    'mallet_c': lambda: marimba(hz('C', 5)),
    'mallet_e': lambda: marimba(hz('E', 5)),
    'mallet_g': lambda: marimba(hz('G', 5)),
    'mallet_a': lambda: marimba(hz('A', 5)),
    'mallet_d': lambda: marimba(hz('D', 6)),
    'bloop': lambda: bloop(),
    'bloop_low': lambda: bloop(0.35, 220, 440),
    'chime_hi': lambda: ding(1.6, 1567.98),
    'chime_lo': lambda: ding(1.8, 783.99),
    'swell': swell,
    'click': lambda: click(),
    'click_lo': lambda: click(0.07, 1100),
}


# ---------------------------------------------------------------- music beds
NOTE = {n: i for i, n in enumerate(['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'])}


def hz(name, octave):
    return 440 * 2 ** ((NOTE[name] + 12 * (octave + 1) - 69) / 12)


def chord(root, kind, octave=3):
    iv = {'maj7': [0, 4, 7, 11], 'add9': [0, 4, 7, 14], 'min7': [0, 3, 7, 10], 'min9': [0, 3, 7, 14],
          'sus2': [0, 2, 7, 12], 'sus4': [0, 5, 7, 12], 'lyd': [0, 4, 6, 11]}[kind]
    r = hz(root, octave)
    return [r * 2 ** (i / 12) for i in iv]


def pad(freqs, sec, bright=1400):
    n = int(sec * SR)
    x = sum(osc(f * d, n=n, shape='soft_saw', phase=rng.uniform(0, 6)) for f in freqs for d in (0.997, 1.003))
    x = fft_lowpass(x, bright)
    return x * env_adsr(n, min(1.5, sec / 3), min(1.5, sec / 3))


def pluck(f, sec=0.9, bright=1.0):
    n = int(sec * SR)
    return (osc(f, n=n) + 0.3 * bright * osc(2 * f, n=n) + 0.1 * bright * osc(3 * f, n=n)) * env_ad(n, 0.002, 3)


def kick(sec=0.35):
    tt = t_axis(sec)
    return osc(50 + 90 * np.exp(-tt * 30), n=len(tt)) * env_ad(len(tt), 0.001, 3)


def bed_dry(prog, bpm, bars_per_chord=2, arp=True, arp_oct=5, pulse=False, beat=False, bright=1400, arp_pattern=(0, 1, 2, 3, 2, 1, 3, 2), arp_gain=0.10, pulse_gain=0.16):
    """One section of a music bed, dry (no reverb). Returns (L, R, n): n samples of music plus a 2.5 s release tail."""
    beat_s = 60 / bpm
    bar = 4 * beat_s
    seg = bar * bars_per_chord
    total = seg * len(prog)
    n = int(total * SR)
    tail = int(2.5 * SR)
    L = np.zeros(n + tail)
    R = np.zeros(n + tail)

    def add(buf, x, at, gain=1.0):
        i = int(at * SR)
        m = min(len(x), len(buf) - i)
        buf[i:i + m] += x[:m] * gain

    for ci, (root, kind) in enumerate(prog):
        t0 = ci * seg
        fr = chord(root, kind, 3)
        p = pad(fr, seg + 1.2, bright)
        add(L, p, t0, 0.22); add(R, p, t0 + 0.012, 0.22)
        sub = osc(hz(root, 2), n=int((seg + 0.5) * SR)) * env_adsr(int((seg + 0.5) * SR), 0.3, 0.6)
        add(L, sub, t0, 0.18); add(R, sub, t0, 0.18)
        if arp:
            notes = [f * 2 ** (arp_oct - 3) for f in chord(root, kind, 3)]
            steps = int(seg / (beat_s / 2))
            for s in range(steps):
                f = notes[arp_pattern[s % len(arp_pattern)] % len(notes)]
                pl = pluck(f, beat_s * 2)
                pan = 0.5 + 0.35 * np.sin(s * 0.9)
                add(L, pl, t0 + s * beat_s / 2, arp_gain * (1 - pan) * 2)
                add(R, pl, t0 + s * beat_s / 2, arp_gain * pan * 2)
        if pulse:
            for b in range(int(seg / beat_s)):
                pp = osc(hz(root, 2), n=int(0.25 * SR), shape='soft_saw') * env_ad(int(0.25 * SR), 0.005, 3)
                pp = fft_lowpass(pp, 500)
                add(L, pp, t0 + b * beat_s, pulse_gain); add(R, pp, t0 + b * beat_s, pulse_gain)
        if beat:
            for b in range(int(seg / beat_s)):
                add(L, kick(), t0 + b * beat_s, 0.35); add(R, kick(), t0 + b * beat_s, 0.35)
                hat = svf(noise(0.05), 8000, mode='hp') * env_ad(int(0.05 * SR), 0.0005, 6)
                add(L, hat, t0 + b * beat_s + beat_s / 2, 0.05); add(R, hat, t0 + b * beat_s + beat_s / 2, 0.06)
    return L, R, n


def seamless(sections):
    """Joins dry sections end to end (each release tail rings into the next section, the last one into the
    first), then adds reverb as if the loop had already been playing, so the end flows straight back into
    the start with no seam at all (creator's rule, 24 Dec 2026: no abrupt end or restart)."""
    total = sum(n for _, _, n in sections)
    L = np.zeros(total)
    R = np.zeros(total)
    at = 0
    for l, r, n in sections:
        for buf, x in ((L, l), (R, r)):
            idx = (at + np.arange(len(x))) % total
            np.add.at(buf, idx, x)
        at += n
    # reverb over two copies of the loop; keep the second copy, which already holds the first copy's tail
    L = reverb(np.concatenate([L, L]), 2.4, 0.3)[total:2 * total]
    R = reverb(np.concatenate([R, R]), 2.6, 0.3)[total:2 * total]
    x = np.stack([L, R])
    return x / (np.abs(x).max() + 1e-9) * 10 ** (-3 / 20)


def bed(prog, bpm, **kw):
    """A music bed that loops seamlessly."""
    return seamless([bed_dry(prog, bpm, **kw)])


def journey():
    """One long, slowly changing bed (about 2 min 48 s) that loops seamlessly, for a whole video in one piece:
    soft pads with a sparse arpeggio, then a fuller one, a deeper passage, a questioning passage and a brighter one."""
    return seamless([
        bed_dry([('F', 'lyd'), ('C', 'add9'), ('A', 'min7'), ('G', 'sus2')], 80, arp_gain=0.045, arp_pattern=(0, 2, 3, 2), bright=1200),
        bed_dry([('D', 'min7'), ('A#', 'maj7'), ('F', 'add9'), ('C', 'sus2'), ('F', 'lyd'), ('C', 'add9'), ('A', 'min7'), ('G', 'sus2')], 80, arp_gain=0.08),
        bed_dry([('D', 'min9'), ('A#', 'maj7'), ('G', 'min9'), ('A', 'sus4')], 80, arp_oct=4, pulse=True, pulse_gain=0.09, bright=1000,
                arp_pattern=(0, 2, 1, 3, 0, 2, 1, 2), arp_gain=0.08),
        bed_dry([('A', 'min9'), ('F', 'maj7'), ('C', 'add9'), ('G', 'sus4')], 80, arp_pattern=(3, 1, 2, 0, 2, 1), arp_gain=0.07, bright=1100),
        bed_dry([('D', 'min7'), ('A#', 'maj7'), ('F', 'add9'), ('C', 'sus2'), ('A#', 'lyd'), ('F', 'add9'), ('G', 'sus2'), ('C', 'sus2')], 80, bright=1500, arp_gain=0.09),
    ])


MUSIC = {
    # calm curiosity: hook, explainer chapters
    'wonder': lambda: bed([('F', 'lyd'), ('C', 'add9'), ('A', 'min7'), ('G', 'sus2'), ('D', 'min7'), ('A#', 'maj7'), ('F', 'add9'), ('C', 'sus2')], 84),
    # building unease: the approach, Bo and Stella's stories
    'tension': lambda: bed([('D', 'min9'), ('A#', 'maj7'), ('D', 'min9'), ('A', 'sus4'), ('G', 'min9'), ('A#', 'lyd'), ('D', 'sus2'), ('A', 'sus4')], 92, arp_oct=4, pulse=True, bright=900,
                           arp_pattern=(0, 2, 1, 3, 0, 2, 1, 2)),
    # open questions: physics breaks, unsolved mystery
    'mystery': lambda: bed([('E', 'sus2'), ('C', 'lyd'), ('A', 'min9'), ('B', 'sus4'), ('C', 'maj7'), ('G', 'sus2'), ('A', 'min7'), ('B', 'sus4')], 70, arp=True, bright=1100,
                           arp_pattern=(3, 1, 2, 0, 2, 1)),
    # bright ending: both true, outro
    'outro': lambda: bed([('G', 'add9'), ('D', 'sus2'), ('E', 'min7'), ('C', 'maj7')], 100, beat=True, bright=1800, bars_per_chord=2),
    # one long seamless bed for a whole video (001 uses it for every chapter)
    'journey': journey,
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=os.path.join(os.path.dirname(__file__), '..', '..', 'public'))
    ap.add_argument('--only', default='')
    a = ap.parse_args()
    if os.path.islink(os.path.normpath(a.out)) and not os.path.isdir(a.out):
        raise SystemExit('STOPPED: the secondary drive is not connected (public/ lives there). Nothing was written.')
    only = set(a.only.split(',')) - {''}
    for name, fn in SFX.items():
        if only and name not in only: continue
        write(os.path.join(a.out, 'sfx', name + '.wav'), norm(fn()))
        print('sfx', name)
    for name, fn in MUSIC.items():
        if only and name not in only: continue
        write(os.path.join(a.out, 'music', name + '.wav'), fn(), stereo=True)
        print('music', name)


if __name__ == '__main__':
    main()
