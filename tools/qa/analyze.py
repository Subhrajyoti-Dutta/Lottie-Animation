"""QA analysis of rendered 480p30 chapter files (see qa.sh).

For every chapter file chNN.mp4 in the run folder:
  - contact sheets: one frame per second, 6 x 5 per sheet, each labelled with video time, chapter time and scene;
  - pop/snap detector on EVERY frame: a tile of the picture changes a lot in one frame while the frames
    around it are calm (something appeared, vanished or jumped in one frame);
  - frozen-stretch detector: 4+ seconds where almost nothing moves (the user dislikes static shots);
  - strips: 8 frames across every scene change (the transition, frame by frame) and around every flag.
Writes report.md with every flag (time, scene, kind, strip image).
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'scenekit'))
import scenekit as sk  # noqa: E402

FPS = 30
SW, SH = 320, 180     # thumbnail size in sheets and strips
GW, GH = 160, 90      # analysis size
TX, TY = 8, 6         # tiles


def vdir_of(vid):
    for d in sorted(os.listdir(os.path.join(ROOT, 'videos'))):
        if d.startswith(vid + '-'): return os.path.join(ROOT, 'videos', d)
    raise SystemExit('no video folder for ' + vid)


def layout(timing):
    W = sk.scene_windows(timing)
    L = [(sid, w['frm'], w['len'], w['chapter']) for sid, w in W.items()]
    L.sort(key=lambda x: x[1])
    return L


def scene_at(L, f):
    for sid, frm, ln, chp in L:
        if frm <= f < frm + ln: return sid
    return L[-1][0]


def mmss(s): return f'{int(s // 60)}:{s % 60:04.1f}'


def frames(path, w, h, gray=True, vf_extra=''):
    fmt = 'gray' if gray else 'rgb24'
    vf = f'scale={w}:{h}:flags=area' + vf_extra
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', fmt, '-'],
                       capture_output=True, check=True)
    c = 1 if gray else 3
    a = np.frombuffer(p.stdout, np.uint8)
    return a.reshape(-1, h, w) if gray else a.reshape(-1, h, w, c)


def label(img, text):
    d = ImageDraw.Draw(img)
    d.rectangle([0, SH - 18, SW, SH], fill=(0, 0, 0))
    d.text((4, SH - 16), text, fill=(255, 255, 0))
    return img


def main(vid, run):
    vdir = vdir_of(vid)
    sk.init(os.path.join(vdir, 'make_scenes.py'))
    T = sk.TIMING
    L = layout(T)
    chap_from = {}
    for sid, frm, ln, chp in L:
        chap_from.setdefault(chp, frm)
    os.makedirs(os.path.join(run, 'sheets'), exist_ok=True)
    os.makedirs(os.path.join(run, 'strips'), exist_ok=True)
    flags, sheets, strips = [], [], []
    files = sorted(f for f in os.listdir(run) if f.startswith('ch') and f.endswith('.mp4'))
    for fn in files:
        ci = int(fn[2:4]) - 1
        base = chap_from.get(ci, 0)
        path = os.path.join(run, fn)
        g = frames(path, GW, GH).astype(np.int16)
        n = len(g)
        # per-frame tile change
        d = np.abs(np.diff(g, axis=0))  # n-1, GH, GW
        tiles = d.reshape(n - 1, TY, GH // TY, TX, GW // TX).mean(axis=(2, 4))
        m = tiles.max(axis=(1, 2))
        whole = d.mean(axis=(1, 2))
        for t in range(1, n - 1):
            lo, hi = max(0, t - 8), min(n - 1, t + 9)
            around = np.concatenate([m[lo:t - 1], m[t + 2:hi]]) if t > 1 else m[t + 2:hi]
            if len(around) < 4: continue
            med = float(np.median(around))
            v = float(m[t])
            if v > 14 and v > 4.0 * med + 4 and m[t + 1] < 0.5 * v if t + 1 < len(m) else False:
                F = base + t + 1
                flags.append(dict(ch=ci + 1, frame=t + 1, video_s=F / FPS, scene=scene_at(L, F), kind='pop/snap',
                                  value=round(v, 1), calm=round(med, 1)))
        # frozen stretches (whole-frame change tiny for 4 s or more)
        still = whole < 0.12
        run_len = 0
        for t, s in enumerate(list(still) + [False]):
            if s: run_len += 1
            else:
                if run_len >= 4 * FPS:
                    F = base + t - run_len
                    flags.append(dict(ch=ci + 1, frame=t - run_len, video_s=F / FPS, scene=scene_at(L, F), kind=f'frozen {run_len / FPS:.1f} s',
                                      value=0, calm=0))
                run_len = 0
        # contact sheets: one frame per second
        c = frames(path, SW, SH, gray=False, vf_extra='')
        per = 30
        secs_idx = list(range(0, n, FPS))
        for si in range(0, len(secs_idx), per):
            sheet = Image.new('RGB', (SW * 6, SH * 5), (0, 0, 0))
            for j, fi in enumerate(secs_idx[si:si + per]):
                F = base + fi
                im = label(Image.fromarray(c[fi]), f'{mmss(F / FPS)}  ch{ci + 1} {mmss(fi / FPS)}  {scene_at(L, F)}')
                sheet.paste(im, ((j % 6) * SW, (j // 6) * SH))
            out = os.path.join(run, 'sheets', f'ch{ci + 1:02d}-{si // per + 1:02d}.jpg')
            sheet.save(out, quality=80); sheets.append(out)

        def strip(name, centre, offs):
            ims = []
            for o in offs:
                fi = min(n - 1, max(0, centre + o))
                ims.append(label(Image.fromarray(c[fi]), f'{o:+d}f {mmss((base + fi) / FPS)} {scene_at(L, base + fi)}'))
            s = Image.new('RGB', (SW * 4, SH * 2))
            for j, im in enumerate(ims[:8]): s.paste(im, ((j % 4) * SW, (j // 4) * SH))
            out = os.path.join(run, 'strips', name + '.jpg'); s.save(out, quality=80); return out

        # every scene change inside this chapter: the hand-over, frame by frame (6 frames apart)
        for sid, frm, ln, chp in L:
            if chp != ci or frm == base: continue
            fi = frm - base
            strips.append((sid, strip(f'ch{ci + 1:02d}-{sid}-in', fi, [-6, 0, 6, 12, 18, 24, 32, 44])))
        for fl in flags:
            if fl['ch'] == ci + 1 and 'strip' not in fl:
                fl['strip'] = strip(f"ch{ci + 1:02d}-flag-{fl['frame']}", fl['frame'], [-3, -2, -1, 0, 1, 2, 3, 6])
    with open(os.path.join(run, 'report.md'), 'w') as f:
        f.write(f'# QA {vid} ({run})\n\n')
        f.write(f'{len(sheets)} contact sheets (1 frame per second), {len(strips)} scene-change strips, {len(flags)} flags.\n\n')
        f.write('## Flags (check every one)\n\n| video time | chapter | frame | scene | kind | value / calm | strip |\n|---|---|---|---|---|---|---|\n')
        for fl in flags:
            f.write(f"| {mmss(fl['video_s'])} | {fl['ch']} | {fl['frame']} | {fl['scene']} | {fl['kind']} | {fl['value']} / {fl['calm']} | {fl.get('strip', '')} |\n")
        f.write('\n## Contact sheets\n\n' + '\n'.join('- ' + s for s in sheets) + '\n')
        f.write('\n## Scene-change strips\n\n' + '\n'.join(f'- {sid}: {p}' for sid, p in strips) + '\n')
    print(f'{len(sheets)} sheets, {len(strips)} strips, {len(flags)} flags -> {run}/report.md')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
