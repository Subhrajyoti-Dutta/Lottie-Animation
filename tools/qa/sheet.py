"""Stacks finished stills into sheets while tools/qa/stills.mjs is still running: python3 tools/qa/sheet.py 008 [first] [count] [cols]"""
import glob, os, sys
from PIL import Image, ImageDraw
no = sys.argv[1]; a = int(sys.argv[2]) if len(sys.argv) > 2 else 0; n = int(sys.argv[3]) if len(sys.argv) > 3 else 24; cols = int(sys.argv[4]) if len(sys.argv) > 4 else 4
F = sorted(glob.glob(f'.tmp/stills/{no}/f*.jpg'))[a:a + n]; W, H = 480, 270
out = Image.new('RGB', (cols * W, -(-len(F) // cols) * (H + 18)), 'white'); d = ImageDraw.Draw(out)
for i, f in enumerate(F):
    x, y = i % cols * W, i // cols * (H + 18); out.paste(Image.open(f).resize((W, H)), (x, y + 18)); d.text((x + 4, y + 3), os.path.basename(f)[6:-4], fill='black')
os.path.isdir('.tmp') or sys.exit('STOPPED: the secondary drive is not connected (.tmp lives there)'); os.makedirs('.tmp/x', exist_ok=True); p = f'.tmp/x/{no}-{a}.jpg'; out.save(p, quality=88); print(p, len(F))
