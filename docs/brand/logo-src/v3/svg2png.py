"""Draw the logo SVGs to PNG with pycairo. Covers only what logo.mjs writes."""
import cairo, math, re, sys
import xml.etree.ElementTree as ET
S = '{http://www.w3.org/2000/svg}'

def arc(c, x0, y0, rx, ry, large, sweep, x, y):
    dx, dy = (x0 - x) / 2 / rx, (y0 - y) / 2 / ry
    d = math.hypot(dx, dy)
    if d > 1: rx, ry, dx, dy, d = rx * d, ry * d, dx / d, dy / d, 1
    k = math.sqrt(max(0, 1 / (d * d) - 1)) * (-1 if large == sweep else 1)
    ux, uy = k * dy, -k * dx
    cx, cy = ux * rx + (x0 + x) / 2, uy * ry + (y0 + y) / 2
    a0, a1 = math.atan2((y0 - cy) / ry, (x0 - cx) / rx), math.atan2((y - cy) / ry, (x - cx) / rx)
    c.save(); c.translate(cx, cy); c.scale(rx, ry)
    (c.arc if sweep else c.arc_negative)(0, 0, 1, a0, a1); c.restore()

def path(c, d):
    t = re.findall(r'[MLQTAZ]|-?\d*\.?\d+', d); i = 0; q = None
    while i < len(t):
        cmd = t[i]; i += 1
        if cmd == 'Z': c.close_path(); continue
        while i < len(t) and not t[i].isalpha():
            n = {'M': 2, 'L': 2, 'Q': 4, 'T': 2, 'A': 7}[cmd]
            v = [float(z) for z in t[i:i + n]]; i += n
            p = c.get_current_point() if c.has_current_point() else (0, 0)
            if cmd == 'M': c.move_to(*v)
            elif cmd == 'L': c.line_to(*v)
            elif cmd == 'A': arc(c, *p, v[0], v[1], int(v[3]), int(v[4]), v[5], v[6])
            else:
                q = (v[0], v[1]) if cmd == 'Q' else (2 * p[0] - q[0], 2 * p[1] - q[1])
                e = v[-2:]
                c.curve_to(*[p[j] + 2 / 3 * (q[j] - p[j]) for j in (0, 1)], *[e[j] + 2 / 3 * (q[j] - e[j]) for j in (0, 1)], *e)

def shape(c, e):
    g = lambda k, z=0: float(e.get(k, z)); k = e.tag.replace(S, ''); c.new_path()
    if k == 'path': path(c, e.get('d'))
    elif k == 'circle': c.arc(g('cx'), g('cy'), g('r'), 0, 2 * math.pi)
    elif k == 'ellipse':
        c.save(); c.translate(g('cx'), g('cy')); c.scale(g('rx'), g('ry')); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    elif k == 'rect':
        x, y, w, h, r = g('x'), g('y'), g('width'), g('height'), g('rx')
        if not r: c.rectangle(x, y, w, h); return
        for a, b, s in ((x + w - r, y + r, -1), (x + w - r, y + h - r, 0), (x + r, y + h - r, 1), (x + r, y + r, 2)):
            c.arc(a, b, r, s * math.pi / 2, (s + 1) * math.pi / 2)
        c.close_path()

def draw(c, e, ids):
    k = e.tag.replace(S, '')
    if k in ('defs', 'clipPath'): return
    c.save()
    m = re.match(r'rotate\((\S+) (\S+) (\S+)\)', e.get('transform', ''))
    if m:
        a, x, y = map(float, m.groups()); c.translate(x, y); c.rotate(math.radians(a)); c.translate(-x, -y)
    if e.get('clip-path'):
        shape(c, ids[e.get('clip-path')[5:-1]][0]); c.clip()
    if k in ('g', 'svg'):
        for ch in e: draw(c, ch, ids)
    else:
        shape(c, e); rgb = lambda h: [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        if e.get('fill') != 'none': c.set_source_rgb(*rgb(e.get('fill', '#000000'))); c.fill_preserve()
        if e.get('stroke'):
            c.set_source_rgb(*rgb(e.get('stroke'))); c.set_line_width(float(e.get('stroke-width', 1)))
            c.set_line_cap(cairo.LINE_CAP_ROUND if e.get('stroke-linecap') == 'round' else cairo.LINE_CAP_BUTT)
            c.set_line_join(cairo.LINE_JOIN_ROUND if e.get('stroke-linejoin') == 'round' else cairo.LINE_JOIN_MITER); c.stroke()
    c.restore()

for f in sys.argv[1:]:
    r = ET.parse(f).getroot(); ids = {e.get('id'): e for e in r.iter(S + 'clipPath')}
    big = cairo.ImageSurface(cairo.FORMAT_RGB24, 800, 800); c = cairo.Context(big)
    c.set_antialias(cairo.ANTIALIAS_BEST); draw(c, r, ids); big.write_to_png(f[:-4] + '.png')
