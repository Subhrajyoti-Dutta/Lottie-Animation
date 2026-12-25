#!/usr/bin/env python3
"""Downloads the real pictures listed in shared/images/images.json into public/img/.

The pictures are media, so they are NOT stored in Git (see .gitignore). Run this once on the
machine that renders:

    python3 tools/images/fetch_images.py          # download what is missing
    python3 tools/images/fetch_images.py --force  # download again (e.g. after changing a crop)

Each entry is cropped (crop.cx, crop.cy = centre as a fraction of the picture; crop.size = crop
height as a fraction of the picture's height; crop.ar = width / height) and resized to out_width.
Needs Pillow (pip install pillow); without it, falls back to ffmpeg.
Every picture must also be listed in shared/images/LICENSES.md with its credit and licence.
"""
import json, os, shutil, subprocess, sys, tempfile, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'public', 'img')
UA = {'User-Agent': 'Mozilla/5.0 (image fetch script)'}


def download(url, dest):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r, open(dest, 'wb') as f:
        shutil.copyfileobj(r, f)


def box(w, h, crop):
    ch = min(h, round(h * crop.get('size', 1.0)))
    cw = min(w, round(ch * crop.get('ar', 1.0)))
    ch = min(ch, round(cw / crop.get('ar', 1.0)))
    x = min(max(0, round(w * crop.get('cx', 0.5) - cw / 2)), w - cw)
    y = min(max(0, round(h * crop.get('cy', 0.5) - ch / 2)), h - ch)
    return x, y, cw, ch


def process(src, dest, crop, out_w):
    try:
        from PIL import Image
        Image.MAX_IMAGE_PIXELS = None
        im = Image.open(src).convert('RGB')
        x, y, cw, ch = box(im.width, im.height, crop)
        im = im.crop((x, y, x + cw, y + ch))
        if cw > out_w:
            im = im.resize((out_w, round(out_w * ch / cw)), Image.LANCZOS)
        im.save(dest, quality=92)
        return f'{im.width}x{im.height} (Pillow)'
    except ImportError:
        probe = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', src],
                               capture_output=True, text=True, check=True).stdout.strip().split(',')
        w, h = int(probe[0]), int(probe[1])
        x, y, cw, ch = box(w, h, crop)
        vf = f'crop={cw}:{ch}:{x}:{y}' + (f',scale={out_w}:-2:flags=lanczos' if cw > out_w else '')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', vf, '-q:v', '2', dest], check=True)
        return f'cropped {cw}x{ch} from {w}x{h} (ffmpeg)'


def main():
    force = '--force' in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith('--')]
    items = json.load(open(os.path.join(ROOT, 'shared', 'images', 'images.json')))
    if subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'storage', 'storage.py'), 'ensure', '--lenient'], stdout=subprocess.DEVNULL).returncode: sys.exit(1)
    os.makedirs(OUT, exist_ok=True)
    failed = 0
    for it in items:
        if only and it['id'] not in only:
            continue
        dest = os.path.join(OUT, it['file'])
        if os.path.exists(dest) and not force:
            print(f"have    {it['file']}")
            continue
        got = False
        for url in [it['url']] + it.get('alt_urls', []) if not os.environ.get('IMG_URL_' + it['id'].upper().replace('-', '_')) else [os.environ['IMG_URL_' + it['id'].upper().replace('-', '_')]]:
            tmp = tempfile.NamedTemporaryFile(suffix=os.path.splitext(url)[1] or '.jpg', delete=False).name
            try:
                download(url, tmp)
                info = process(tmp, dest, it.get('crop', {}), it.get('out_width', 1600))
                print(f"fetched {it['file']}  {info}\n        from {url}\n        credit: {it['credit']} ({it['licence']})")
                got = True
                break
            except Exception as e:  # try the next address
                print(f"FAILED  {url}: {e}")
            finally:
                if os.path.exists(tmp):
                    os.remove(tmp)
        if not got:
            failed += 1
    if failed:
        print(f'{failed} picture(s) missing: scenes fall back to drawn versions until they are fetched.')
        sys.exit(1)


if __name__ == '__main__':
    main()
