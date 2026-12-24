"""Draw the kit's SVGs to PNG with pycairo (covers what kit.mjs and the cast use).
Usage: python3 render.py a.svg b.svg    ->  a.png b.png, see-through where empty"""
import cairo, math, re, sys
import xml.etree.ElementTree as ET
TAG = lambda e: e.tag.split('}')[-1]
N = re.compile(r'[A-Za-z]|[-+]?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?')
ARGC = dict(M=2, L=2, H=1, V=1, C=6, S=4, Q=4, T=2, A=7)
INHERIT = ('fill', 'stroke', 'stroke-width', 'stroke-linecap', 'stroke-linejoin')

def arc(c, x0, y0, rx, ry, rot, large, sweep, x, y):
    if (x0, y0) == (x, y): return
    ph = math.radians(rot); co, si = math.cos(ph), math.sin(ph)
    hx, hy = (x0 - x) / 2, (y0 - y) / 2
    dx, dy = (co * hx + si * hy) / rx, (-si * hx + co * hy) / ry
    d = math.hypot(dx, dy)
    if d > 1: rx, ry, dx, dy, d = rx * d, ry * d, dx / d, dy / d, 1
    k = math.sqrt(max(0, 1 / (d * d) - 1)) * (-1 if large == sweep else 1)
    ux, uy = k * dy, -k * dx
    cx, cy = co * ux * rx - si * uy * ry + (x0 + x) / 2, si * ux * rx + co * uy * ry + (y0 + y) / 2
    c.save(); c.translate(cx, cy); c.rotate(ph); c.scale(rx, ry)
    (c.arc if sweep else c.arc_negative)(0, 0, 1, math.atan2(dy - uy, dx - ux), math.atan2(-dy - uy, -dx - ux))
    c.restore()

def path(c, d):
    t = N.findall(d); i = 0; p = st = (0, 0); q = None; cmd = 'M'
    while i < len(t):
        if t[i].isalpha():
            cmd = t[i]; i += 1
            if cmd in 'Zz': c.close_path(); p = st; q = None; continue
        U = cmd.upper(); n = ARGC[U]; v = [float(z) for z in t[i:i + n]]; i += n
        if cmd.islower():
            if U == 'H': v = [v[0] + p[0]]
            elif U == 'V': v = [v[0] + p[1]]
            elif U == 'A': v[5] += p[0]; v[6] += p[1]
            else: v = [z + p[j % 2] for j, z in enumerate(v)]
        if U == 'H': v = [v[0], p[1]]
        if U == 'V': v = [p[0], v[0]]
        e = tuple(v[-2:])
        if U == 'M': c.move_to(*e); st = e; cmd = 'L' if cmd == 'M' else 'l'; q = None
        elif U in 'LHV': c.line_to(*e); q = None
        elif U == 'A': arc(c, *p, *v); q = None
        elif U in 'CS':
            a = v[:2] if U == 'C' else ([2 * p[0] - q[0], 2 * p[1] - q[1]] if q else p)
            c.curve_to(*a, *v[-4:]); q = v[-4:-2]
        else:
            q = v[:2] if U == 'Q' else ([2 * p[0] - q[0], 2 * p[1] - q[1]] if q else p)
            c.curve_to(*[p[j] + 2 / 3 * (q[j] - p[j]) for j in (0, 1)], *[e[j] + 2 / 3 * (q[j] - e[j]) for j in (0, 1)], *e)
        p = e

def shape(c, e):
    g = lambda k, z=0: float(e.get(k, z)); k = TAG(e)
    if k == 'path': path(c, e.get('d'))
    elif k in ('circle', 'ellipse'):
        rx, ry = (g('r'), g('r')) if k == 'circle' else (g('rx'), g('ry'))
        c.save(); c.translate(g('cx'), g('cy')); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.close_path(); c.restore()
    elif k == 'line': c.move_to(g('x1'), g('y1')); c.line_to(g('x2'), g('y2'))
    elif k == 'rect':
        x, y, w, h = g('x'), g('y'), g('width'), g('height'); r = min(g('rx'), w / 2, h / 2)
        if r <= 0: c.rectangle(x, y, w, h); return
        c.new_sub_path()
        for a, b, s in ((x + w - r, y + r, -1), (x + w - r, y + h - r, 0), (x + r, y + h - r, 1), (x + r, y + r, 2)):
            c.arc(a, b, r, s * math.pi / 2, (s + 1) * math.pi / 2)
        c.close_path()
    else: raise SystemExit('unsupported: ' + k)

def transform(c, s):
    for f, a in re.findall(r'(\w+)\(([^)]*)\)', s or ''):
        a = [float(z) for z in N.findall(a)]
        if f == 'translate': c.translate(a[0], a[1] if len(a) > 1 else 0)
        elif f == 'scale': c.scale(a[0], a[-1])
        elif f == 'rotate':
            o = a[1:] or [0, 0]; c.translate(*o); c.rotate(math.radians(a[0])); c.translate(-o[0], -o[1])
        else: raise SystemExit('unsupported: ' + f)

def rgb(h):
    h = h[1:]; h = ''.join(z * 2 for z in h) if len(h) == 3 else h
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]

def paint(c, v, ids):
    if v.startswith('url'):
        G = ids[v[5:-1]]; x0, y0, x1, y1 = c.path_extents()
        at = lambda k, d: float(G.get(k, d))
        p = cairo.LinearGradient(x0 + at('x1', 0) * (x1 - x0), y0 + at('y1', 0) * (y1 - y0), x0 + at('x2', 1) * (x1 - x0), y0 + at('y2', 0) * (y1 - y0))
        for s in G: p.add_color_stop_rgb(float(s.get('offset')), *rgb(s.get('stop-color')))
        c.set_source(p)
    else: c.set_source_rgb(*rgb(v))

def draw(c, e, ids, st, cut=False):
    """cut: inside a mask, where white shows and black hides."""
    k = TAG(e)
    if k in ('defs', 'clipPath', 'mask', 'linearGradient', 'radialGradient'): return
    st = {**st, **{a: e.get(a) for a in INHERIT if e.get(a)}}
    c.save(); transform(c, e.get('transform'))
    if e.get('clip-path'):
        c.new_path()
        for s in ids[e.get('clip-path')[5:-1]]: shape(c, s)
        c.clip()
    op = float(e.get('opacity', 1)); m = e.get('mask'); group = m or op < 1
    if group: c.push_group()
    if k in ('g', 'svg'):
        for ch in e: draw(c, ch, ids, st, cut)
    else:
        c.new_path(); shape(c, e); f, s = st.get('fill', '#000000'), st.get('stroke', 'none')
        if cut and f != 'none' and sum(rgb(f)) == 0: c.set_operator(cairo.OPERATOR_DEST_OUT)
        if f != 'none': paint(c, f, ids); c.fill_preserve()
        if s != 'none':
            c.set_source_rgb(*rgb(s)); c.set_line_width(float(st.get('stroke-width', 1)))
            c.set_line_cap(cairo.LINE_CAP_ROUND if st.get('stroke-linecap') == 'round' else cairo.LINE_CAP_BUTT)
            c.set_line_join(cairo.LINE_JOIN_ROUND if st.get('stroke-linejoin') == 'round' else cairo.LINE_JOIN_MITER); c.stroke()
        c.new_path()
    if group:
        pat = c.pop_group()
        if m:
            c.push_group()
            for ch in ids[m[5:-1]]: draw(c, ch, ids, {}, True)
            mp = c.pop_group(); c.set_source(pat); c.mask(mp)
        else: c.set_source(pat); c.paint_with_alpha(op)
    c.restore()

for f in sys.argv[1:]:
    r = ET.parse(f).getroot(); ids = {e.get('id'): e for e in r.iter() if e.get('id')}
    w, h = (int(float(z)) for z in r.get('viewBox').split()[2:])
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); c.set_antialias(cairo.ANTIALIAS_BEST)
    draw(c, r, ids, {}); s.write_to_png(f[:-4] + '.png'); print(f[:-4] + '.png', w, h)
