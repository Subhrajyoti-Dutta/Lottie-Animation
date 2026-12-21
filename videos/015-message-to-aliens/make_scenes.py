"""Writes scenes.json for video 015 (The Message We Sent to Aliens). Times are fractions of each scene.

Run: python3 videos/015-message-to-aliens/make_scenes.py
Follows screenplay.md (S01..S70) and docs/production/LESSONS-FROM-001.md.
Every action is timed with w('phrase'): the scene fraction at which the narrator says that phrase.
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *  # noqa: F401,F403
import scenekit as SK

init(__file__)
HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = re.findall(r"'([01]{23})'", open(os.path.join(HERE, 'props.tsx')).read())
assert len(ROWS) == 73, len(ROWS)
FLOOR = 950


# ---------------------------------------------------------------- timing helpers
def para(sid):
    return next(q for q in SK.TIMING['paragraphs'] if q['scene'] == sid)


def W(sid, phrase, n=0):
    """Seconds after the scene's speech start at which `phrase` (its n-th use) is spoken (linear in characters)."""
    p = para(sid)
    k = 0
    for s in p['sentences']:
        low = s['text'].lower()
        i = low.find(phrase.lower())
        while i >= 0:
            if k == n:
                frac = i / max(1, len(s['text']))
                return round(s['start'] - p['start'] + frac * (s['end'] - s['start']), 3)
            k += 1
            i = low.find(phrase.lower(), i + 1)
    raise KeyError(f'{sid}: "{phrase}" not found in: {p["text"]}')


def cw(sid):
    c = cue(sid)
    return c, (lambda phrase, off=0.0, n=0: c(W(sid, phrase, n) + off))


def walk_path(sid, x, arrive, leave=None, frm=None, to=None, h=300, stay=None):
    """x keyframes for a cast member who walks in (arriving at fraction `arrive`) and optionally walks out at `leave`."""
    sec = SK.secs(sid)
    def edge(side): return -h * 0.6 if side == 'left' else W_ + h * 0.6
    frm = frm or ('left' if x < W_ / 2 else 'right')
    to = to or ('left' if x < W_ / 2 else 'right')
    ks = []
    at = 0.0
    if arrive is not None and arrive > 0:
        d = min(2.4, max(1.1, abs(x - edge(frm)) / 520)) / sec
        a0 = max(0.0, arrive - d)
        ks += [[round(a0, 4), round(edge(frm))], [round(arrive, 4), x]]
        at = round(a0, 4)
    else:
        ks += [[0, x]]
    if leave is not None:
        d = min(2.4, max(1.1, abs(x - edge(to)) / 520)) / sec
        leave = min(leave, 0.985 - d)  # always reach the edge before the scene ends (no vanishing mid-stage)
        ks += [[round(leave, 4), x], [round(min(1.0, leave + d), 4), round(edge(to))]]
    return dict(x=ks, at=at)


W_ = 1920


def ch(who, x, y, h=320, expr='neutral', path=None, **k):
    """scenekit ch(), plus path=walk_path(...) to replace x and at."""
    if path:
        x = path['x']; k.setdefault('at', path['at'])
    return SK.ch(who, x, y, h, expr, **k)


ANT_DY = {'kiki': -42, 'tess': -46}


def alien(who, x, y=FLOOR, h=260, expr='neutral', sag=None, extra=None, **k):
    wear = [dict(t='x015_antenna', at='head', dy=ANT_DY[who], scale=1.0, **({'sag': sag} if sag is not None else {}))] + (extra or [])
    return ch(who, x, y, h, expr, hat=False, wear=wear, **k)


def grid(x, y, **k):
    k.setdefault('ident', 'grid')
    return dict(t='x015_grid', x=x, y=y, cell=k.pop('cell', 12), **k)


def region(r0, r1, c0, c1, mark=None):
    """Rows of the real message for x015_pix; mark(r, c) -> character code (colour) for on cells."""
    out = []
    for r in range(r0, r1 + 1):
        out.append(''.join((mark(r, c) if mark else '#') if ROWS[r][c] == '1' else '.' for c in range(c0, c1 + 1)))
    return out


def pix(rows, x, y, cell=22, color='paper', **k):
    return dict(t='x015_pix', rows=rows, x=x, y=y, cell=cell, color=color, **k)


def dish(x, y, **k):
    k.setdefault('ident', 'dish')
    return dict(t='x015_dish', x=x, y=y, s=900, **k)


def dome_y(y, scale=1.0):
    """y of the dish's glowing dome for x015_dish(s=900) drawn at y with `scale`."""
    return y + (-170 + 34) * 900 / 640 * scale


def ribbon(x, y, **k):
    k.setdefault('ident', 'ribbon')
    return dict(t='x015_ribbon', x=x, y=y, **k)


def far(x=960, y=900, **k):
    k.setdefault('ident', 'far')
    return dict(t='x015_farplanet', x=x, y=y, **k)


def panel(x, y, w, h, at=0, **k):
    k.setdefault('fill', 'grid')
    return dict(t='rect', x=x, y=y, w=w, h=h, rx=26, stroke='paper', at=at, **k)


def label(s, x, y, size=40, color='paper', **k):
    return tx(s, x, y, size, color, **k)


def quote(s, x, y, size=54, color='lemon', **k):
    """Quotes keep the speaker's own capitals (no Title Case)."""
    return dict(t='text', s=s, x=x, y=y, size=size, color=color, **k)


def scale_in(a, b, sid, secs=1.2):
    """Scale keyframes for a carried prop that changes size: from the last scene's scale to the new one."""
    f = min(0.3, secs / SK.secs(sid))
    return [[0, a], [round(f, 4), b]] if a != b else b


# real-message pieces used as small pictures
HUMAN = region(46, 54, 5, 15)
DNA = region(30, 45, 0, 22)
SOLAR = region(56, 59, 0, 22)
SCOPE = region(60, 72, 0, 22)
TOP = region(0, 3, 0, 22)
ATOMS = region(5, 9, 9, 13)
PART5 = region(45, 54, 0, 22, mark=lambda r, c: 'c' if c <= 4 else ('a' if c >= 16 else 'b'))
MARTINI = ['#############', '.#.........#.', '..#.......#..', '...#.oo..#...', '....#oo.#....', '.....#.#.....',
           '......#......', '......#......', '......#......', '....#####....']
SIGN = ['....................', '.a.a......b.........', '..a.....b.b.........', '.a.a.......b........', '....................',
        '.........c.c........', '..........c.........', '........c..c.c......', '....................',
        '...d.d.........e....', '....d.........e.e...', '...d.d..........e...', '....................']

# ===================================================================== 1. Hook
c, w = cw('S01')
DY1 = dome_y(830)
scene('S01', [
    dish(960, 830, glow=[[w('message', -0.4), 0], [w('message', 0.5), 1]], sfx=[[w('message'), 'rise', 4]]),
    ribbon(960, DY1, ang=-40, len=1150, grow=[[w('message'), 0], [1, 0.62]], at=w('message', -0.1), enter='fade'),
    tx('16 November 1974', 480, 130, 64, 'lemon', at=c(0.1)),
    ch('stella', 330, FLOOR, 290, [[0, 'happy'], [w('message', 0.4), 'amazed']], at=c(1.2)),
], bg='space')

c, w = cw('S02')
TILES = [(HUMAN, 22, 'flamingo', 'A Human', 'a human'), (DNA, 12, 'cobalt', 'DNA Chemistry', 'chemistry'),
         (SOLAR, 13, 'lemon', 'Our Solar System', 'solar system'), (SCOPE, 12, 'tangerine', 'The Telescope', 'machine')]
els = [
    ribbon(120, 300, ang=[[0, -40], [0.12, -4]], len=1700, grow=1),
    tx('Under 3 Minutes', 960, 140, 64, 'lemon', at=c(0.4)),
    ch('stella', 230, FLOOR, 280, [[0, 'amazed'], [w('a human'), 'happy'], [w('machine'), 'excited']],
       pose=[[0, None]] + [[w(ph, -0.1), 'point'] for *_, ph in TILES]),
]
for i, (rows, cell, colr, name, ph) in enumerate(TILES):
    x = 600 + i * 350
    a = w(ph, -0.3)
    els += [pix(rows, x, [[a, 320], [a + 0.08, 620]], cell=cell, color=colr, at=a, scale=[[a, 0.25], [a + 0.08, 1]],
                show=[[a, 0.3], [a + 0.1, 1]], sfx=[[a, 'appear', 3]] if i % 2 == 0 else None),
            label(name, x, 840, 40, 'paper', at=a + 0.04)]
scene('S02', [e for e in els if e], bg='space')
for e in S[-1]['els']:
    if e.get('sfx') is None: e.pop('sfx', None)

c, w = cw('S03')
scene('S03', [
    dict(t='x015_tent', x=960, y=560, w=1640, h=780, sound=[[w('sound', -0.2), 0], [w('sound', 0.6), 1], [w('walked out'), 1], [w('walked out', 1.0), 0.2]]),
    tx('The Ceremony', 960, 120, 56, 'paper', at=c(0.1)),
    dict(t='x015_crowd', x=1040, y=800, rows=3, cols=8, s=66, gap=118, stand=[[w('stood up', -0.2), 0], [w('stood up', 1.2), 1]],
         leave=[[w('walked out', -0.2), 0], [w('walked out', 3.2), 1]], exit=1000, sfx=[[w('stood up'), 'step', 3]]),
    ch('stella', 470, FLOOR, 250, [[0, 'happy'], [w('stood up'), 'shocked']], path=walk_path('S03', 470, None, leave=w('walked out', 1.2), to='right', h=250)),
])

c, w = cw('S04')
scene('S04', [
    dish(1220, 900, scale=0.85, beam=[[w('firing'), 0], [w('firing', 1.6), 1]], beamAng=-62, glow=[[w('firing', -0.5), 0], [w('firing'), 1]],
         sfx=[[w('firing'), 'zap', 4]]),
    tx('Not in Protest', 480, 130, 64, 'lemon', at=c(0.05)),
    dict(t='x015_crowd', x=[[0, -700], [w('stare up'), 380]], y=880, rows=2, cols=5, s=62, gap=110, stand=1,
         walking=[[0, 1], [w('stare up'), 1], [w('stare up', 0.3), 0]], look=[[w('stare up'), 0], [w('stare up', 0.6), 1]]),
    ch('stella', 640, FLOOR, 250, [[0, 'happy'], [w('giant telescope'), 'amazed']], at=w('stare up', -0.5)),
], bg='space')

c, w = cw('S05')
scene('S05', [
    dict(t='globe', x=130, y=640, r=60),
    ribbon(170, 630, ang=-5, len=[[0, 360], [w('still flying', 1.5), 900]], grow=1),
    counter(0, 52, 1060, 470, suffix=' Light-Years', prefix='About ', size=60, at=w('fifty-two'), secs=2),
    badge(1060, 540, at=w('fifty-two', 1.0), s='our calculation'),
    dict(t='x015_cluster', x=[[0, 1600], [w('moved', -1.2), 1600], [w('moved', 0.8), 1700]], y=[[0, 380], [w('moved', -1.2), 380], [w('moved', 0.8), 250]],
         r=110, at=w('target', -0.4), sfx=[[w('target'), 'reveal', 3]]),
    dict(t='x015_cluster', x=1600, y=380, r=110, ghost=1, at=w('moved', -0.4)),
    label('Target', 1600, 540, 40, 'paper', at=w('target'), until=w('moved', -0.6)),
    stamp('!', 520, 560, at=w('three', 0.1), color='tangerine', size=110),
    stamp('!', 720, 545, at=w('facts', 0.0), color='tangerine', size=110),
    stamp('!', 920, 530, at=w('now wrong', -0.1), color='tangerine', size=110),
    tx('At Least 3 Facts Now Wrong', 760, 820, 56, 'tangerine', at=w('now wrong', 0.2)),
], bg='space')

c, w = cw('S06')
Q = [('What Did We Say?', 330, 0.0), ('Who Decided?', 760, None), ('What Did We Get Wrong?', 1190, None), ('Has Anyone Answered?', 1620, None)]
qs = [0.1, w('Who decided'), w('What did we get wrong'), w('has anyone')]
LEAVEQ = w("Let's open", -0.3)
scene('S06', [
    tx('What Did We Say?', 330, 200, 46, 'paper', at=qs[0], until=LEAVEQ),
    tx('Who Decided?', 760, 200, 46, 'paper', at=qs[1], until=LEAVEQ),
    tx('What Did We Get Wrong?', 1190, 200, 46, 'paper', at=qs[2], until=LEAVEQ),
    tx('Has Anyone Answered?', 1620, 200, 46, 'paper', at=qs[3], until=LEAVEQ),
    ch('stella', 330, 820, 260, [[0, 'thinking']], at=0),
    ch('ollie', 760, 820, 260, [[0, 'confused']], path=walk_path('S06', 760, qs[1], frm='right', h=260)),
    ch('bo', 1190, 820, 260, [[0, 'worried']], at=qs[2], entrance='peek'),
    panel(1620, 600, 400, 440, at=qs[3] - 0.03),
    far(1620, 700, scale=0.17, box=[400 / 0.17, 100 / 0.17, 120 / 0.17], px=0, py=-1300, pr=260, at=qs[3] - 0.03),
    dict(t='x015_hoverdisc', x=[[qs[3], 2100], [qs[3] + 0.1, 1620]], y=790, s=0.9, at=qs[3]),
    alien('kiki', [[qs[3], 2050], [qs[3] + 0.1, 1570]], 780, 170, [[0, 'confused']], at=qs[3]),
    alien('tess', [[qs[3], 2150], [qs[3] + 0.1, 1670]], 780, 170, [[0, 'thinking']], at=qs[3]),
    grid(960, 360, scale=0.42, show=[[w("Let's open"), 0], [w('line by line', 0.5), 1]], off=0.55, at=w("Let's open"),
         sfx=[[w("Let's open"), 'tick', 3]]),
    tx('Line by Line', 960, 640, 56, 'lemon', at=w('line by line')),
])

# ===================================================================== 2. The Biggest Ear on Earth
c, w = cw('S07')
scene('S07', [
    dish(960, 790, build=[[w('sinkhole', -0.5), 0], [w('three hundred', 0.2), 1]], sfx=[[w('scientists built'), 'rise', 3]]),
    tx('Start With the Machine', 960, 140, 60, 'paper', at=c(0.2), until=w('Puerto Rico', -0.3)),
    tx('Puerto Rico', 960, 140, 64, 'lemon', at=w('Puerto Rico', -0.2)),
    dict(t='line', x=538, y=790, dx=844, dy=0, color='lemon', w=6, at=w('three hundred')),
    tx('305 Metres Wide', 960, 1005, 52, 'lemon', at=w('three hundred', 0.3)),
    tx('About 1,000 Feet', 1560, 1005, 44, 'paper', at=w('thousand feet', -0.3)),
])

c, w = cw('S08')
scene('S08', [
    dish(960, 790),
    dict(t='timeline', x=960, y=150, marks=[dict(year=1963, label='Opened', at=w('half a century', -0.4)), dict(year=2016, label='Overtaken', at=w('half a century', 0.6))],
         sweep=[[w('half a century'), 1963], [w('planet', 0.3), 2016]]),
    tx('Largest Single-Dish Radio Telescope', 960, 250, 44, 'paper', at=w('largest')),
    tx('Arecibo', 960, 330, 90, 'lemon', enter='stamp', at=w('Arecibo'), sfx=[[w('Arecibo'), 'reveal', 4]]),
])

c, w = cw('S09')
CARDS = [('moon', 'Spin of Mercury', 'Mercury'), ('star', 'Neutron Stars', 'neutron'), ('rock', 'Radar on Asteroids', 'asteroids')]
els = [
    dish(1430, 980, scale=scale_in(1, 0.55, 'S09'), hills=True),
    ch('bo', 380, FLOOR, 300, [[0, 'happy'], [w('listen'), 'thinking'], [w('Mercury'), 'neutral'], [w('neutron'), 'amazed'], [w('asteroids'), 'happy']], at=c(0.9)),
    dict(t='icon', k='radio', x=620, y=820, s=110, at=w('listen', -0.3)),
    tx('Meet Bo', 380, 520, 56, 'lemon', at=c(0.1), until=w('Arecibo measured', -0.3)),
]
for i, (kind, name, ph) in enumerate(CARDS):
    x = 780 + i * 390
    a = w(ph, -0.4)
    els.append(panel(x, 330, 330, 300, at=a))
    if kind == 'moon':
        els.append(dict(t='x015_planet', x=x, y=300, r=62, color='tangerine', at=a + 0.01, rot=[[a, 0], [1, 260]]))
    elif kind == 'star':
        els += [dict(t='x015_planet', x=x, y=300, r=26, color='aqua', star=True, at=a + 0.01),
                dict(t='ring', x=x, y=300, r=60, n=14, secs=0.8, color='aqua', pulse=[[a, 0], [a + 0.05, 1], [1, 0.5]], at=a + 0.01)]
    else:
        els += [dict(t='icon', k='rock', x=x, y=300, s=110, at=a + 0.01), dict(t='ring', x=x, y=300, r=80, n=16, secs=1.2, color='lemon', at=a + 0.03)]
    els.append(label(name, x, 440, 34, 'paper', at=a + 0.02))
scene('S09', els)

c, w = cw('S10')
PLAT = dome_y(840, 0.9) - 40
scene('S10', [
    dish(960, 840, scale=scale_in(0.55, 0.9, 'S10'), glow=[[w('send a message'), 0], [w('stars'), 1]]),
    dict(t='x015_box', x=960, y=[[w('radar transmitter', -2.2), -120], [w('radar transmitter', 0.4), PLAT]], rope=500, s=0.8,
         at=w('upgrade', -0.3), sfx=[[w('radar transmitter', 0.3), 'impact', 3]]),
    tx('1974 Upgrade', 960, 130, 64, 'lemon', at=w('1974', -0.1)),
    tx('New Radar Transmitter', 1500, 300, 44, 'paper', at=w('radar transmitter')),
    ch('bo', 300, FLOOR, 300, [[0, 'happy'], [w('celebrate'), 'excited']], pose=[[0, None], [w('stars', -0.2), 'armsUp']]),
])

c, w = cw('S11')
scene('S11', [
    tx("Let's Be Honest", 960, 130, 60, 'paper', at=c(0.1)),
    panel(1150, 450, 1100, 380, at=w('Donald Campbell', -0.3)),
    quote('"Strictly a symbolic event,\nto show that we could do it."', 1150, 400, 56, 'lemon', at=w('strictly', -0.2)),
    tx('Donald Campbell, Cornell Astronomer', 1150, 580, 36, 'paper', at=w('Donald Campbell')),
    stamp('Demonstration of Power', 1150, 820, at=w('demonstration', 0.6), color='tangerine', size=72),
    ch('bo', 300, FLOOR, 300, [[0, 'neutral'], [w('symbolic'), 'thinking'], [w('demonstration'), 'confused']]),
])

c, w = cw('S12')
scene('S12', [
    dish(960, 860, scale=scale_in(1, 0.95, 'S12'), glow=[[c(0.2), 0], [w('powerful'), 1]],
         beam=[[w('narrow beam', -0.8), 0], [w('narrow beam', 0.8), 1]], beamAng=-66, sfx=[[w('narrow beam', -0.6), 'zap', 4]]),
    tx('Powerful', 960, 130, 64, 'lemon', at=c(0.2)),
    counter(0, 450, 1520, 330, suffix=' kW', size=100, at=w('four hundred'), secs=2.4),
    tx('One Narrow Beam', 1520, 440, 44, 'paper', at=w('narrow beam')),
    ch('bo', 260, FLOOR, 300, [[0, 'excited'], [w('four hundred'), 'amazed']], path=walk_path('S12', 260, None, leave=w('narrow beam', 0.6), to='left')),
])

c, w = cw('S13')
scene('S13', [
    ch('ollie', 300, FLOOR, 300, [[0, 'proud'], [w('ten million'), 'excited']], at=c(0.6)),
    name_tag('Frank Drake', 300, 1010, at=w('Frank Drake', 0.4)),
    dict(t='sun', x=860, y=470, r=110, at=w('the guests')),
    label('The Sun', 860, 640, 40, 'lemon', at=w('the guests', 0.3)),
    dict(t='globe', x=1430, y=470, r=70, at=w('Earth would')),
    dict(t='x015_beam', x=1430, y=470, dx=420, dy=-330, kind='dots', grow=[[w('Earth would'), 0], [w('brighter'), 1]], at=w('Earth would')),
    counter(0, 10000000, 1300, 760, prefix='About ', suffix=' Times Brighter', size=64, at=w('ten million'), secs=2.2),
    tx('At One Radio Frequency', 1100, 880, 40, 'aqua', at=w('one radio frequency')),
    ch('stella', 1750, FLOOR, 260, [[0, 'happy'], [w('ten million'), 'amazed']], at=w('Earth would')),
])

c, w = cw('S14')
scene('S14', [
    dict(t='galaxy', x=960, y=520, r=440, at=0),
    dict(t='globe', x=880, y=560, r=24),
    dict(t='x015_beam', x=880, y=560, dx=760, dy=-360, kind='dots', grow=[[w('lighthouse', -0.5), 0], [w('one direction'), 1]], at=c(0.2)),
    dict(t='ring', x=880, y=560, r=50, n=16, secs=1.0, color='lemon', at=w('lighthouse')),
    tx('A Radio Lighthouse', 960, 130, 64, 'lemon', at=w('lighthouse')),
    dict(t='circle', x=1640, y=200, r=16, fill='lemon', at=w('one thing'), opacity=[[w('one thing'), 1], [w('one thing', 0.4), 0.3], [w('one thing', 0.8), 1], [w('what', -0.1), 0.3], [w('what', 0.3), 1]]),
    tx('What?', 960, 860, 110, 'lemon', enter='stamp', at=w('what'), sfx=[[w('what'), 'reveal', 3]]),
    ch('stella', 1700, 1010, 230, [[0, 'amazed'], [w('what'), 'thinking']]),
], bg='space')

# ===================================================================== 3. How to Write to Aliens
c, w = cw('S15')
scene('S15', [
    dict(t='rect', x=480, y=870, w=460, h=40, rx=14, fill='tangerine'),
    dict(t='envelope', x=560, y=810, s=120, at=w('write a letter')),
    ch('stella', 330, FLOOR, 280, [[0, 'thinking'], [w('eyes'), 'confused']], at=0),
    panel(1430, 560, 900, 880, at=0, fill='deep'),
    far(1430, 820, scale=0.34, box=[880 / 0.34, 400 / 0.34, 180 / 0.34], px=300, py=-1300, pr=170),
    alien('kiki', 1290, 960, 230, [[0, 'happy'], [w('language'), 'neutral'], [w('eyes'), 'confused']], at=w('never meet', -0.2)),
    alien('tess', 1580, 960, 230, [[0, 'happy'], [w('alphabet'), 'thinking'], [w('eyes'), 'confused']], at=w('never meet', 0.2)),
    tx('Language', 1430, 230, 48, 'paper', at=w('language', -0.3)),
    dict(t='strike', x=1430, y=240, s=110, at=w('language', 0.4)),
    tx('Alphabet', 1430, 360, 48, 'paper', at=w('alphabet', -0.3)),
    dict(t='strike', x=1430, y=370, s=110, at=w('alphabet', 0.4)),
    tx('Eyes?', 1430, 490, 48, 'paper', at=w('eyes', -0.4)),
    dict(t='strike', x=1430, y=500, s=110, at=w('eyes', 0.3)),
])

c, w = cw('S16')
PRIMES = {2, 3, 5, 7, 11, 13}
els = [
    ch('ollie', 330, FLOOR, 300, [[0, 'happy'], [w('maths'), 'proud'], [w('prime numbers'), 'excited']], at=c(1.0)),
    name_tag('Frank Drake', 330, 1010, at=w('Frank Drake', 0.3)),
    ch('stella', 330, FLOOR, 280, [[0, 'confused'], [w('Meet Ollie'), 'happy']], path=walk_path('S16', 330, None, leave=c(0.0), to='left', h=280)),
    tx('Meet Ollie', 1150, 420, 72, 'lemon', at=c(1.3), until=w('maths', -0.5)),
    tx("Drake's Bet: Maths", 1150, 170, 64, 'lemon', at=w('maths', -0.2)),
    dict(t='icon', k='telescope', x=1150, y=330, s=110, at=w('radio telescope', -0.3), until=w('find prime', -0.2)),
    label('Can Count', 1150, 430, 40, 'paper', at=w('can count'), until=w('find prime', -0.2)),
]
for n in range(1, 14):
    x = 640 + (n - 1) * 88
    a = w('can count', 0.3 + n * 0.12)
    if n in PRIMES:
        els += [tx(str(n), x, 620, 72, 'paper', at=a, until=w('prime numbers', 0.1)),
                tx(str(n), x, 620, 72, 'lemon', at=w('prime numbers', 0.1), enter='stamp')]
    else:
        els.append(tx(str(n), x, 620, 72, 'paper', at=a, opacity=[[w('prime numbers'), 1], [w('prime numbers', 0.6), 0.25]]))
els.append(tx('Prime Numbers', 1170, 800, 60, 'lemon', at=w('prime numbers', 0.4)))
scene('S16', els)

c, w = cw('S17')
TGT = [880, 1120, 1360]
els = [
    ch('ollie', 330, FLOOR, 300, [[0, 'happy'], [w('Only one'), 'amazed']]),
    tx('1961', 960, 140, 80, 'lemon', at=w('1961', -0.2)),
    paper := dict(t='paper', x=640, y=560, w=230, h=270, title='Puzzle', lines=3, tilt=-4, at=w('puzzle', -0.2)),
]
for i, x in enumerate(TGT):
    a = w('mailed', 0.4 + i * 0.5)
    els += [dict(t='envelope', x=[[a, 640], [a + 0.06, x]], y=[[a, 560], [a + 0.03, 460], [a + 0.06, 560]], s=90, at=a, sfx=[[a, 'move', 2]] if i == 0 else []),
            tx('?', x, 430, 80, 'paper', at=w('other scientists', 0.3 + i * 0.25))]
els += [
    ch('bo', 1640, FLOOR, 300, [[0, 'confused'], [w('cracked it'), 'excited']], at=w('Only one', -0.2)),
    dict(t='envelope', x=[[w('Only one', -0.2), 640], [w('Only one', 0.5), 1640]], y=560, s=90, at=w('Only one', -0.2)),
    stamp('!', 1640, 430, at=w('cracked it'), color='lemon', size=110),
    name_tag('Bernard Oliver', 1640, 1010, at=w('Bernard Oliver')),
]
for e in els:
    if e.get('sfx') == []: e.pop('sfx')
scene('S17', els)

c, w = cw('S18')
scene('S18', [
    ch('ollie', 330, FLOOR, 300, [[0, 'happy'], [w('an olive', 0.1), 'excited']]),
    ch('bo', 1640, FLOOR, 300, [[0, 'proud'], [w('martini'), 'happy']]),
    name_tag('Bernard Oliver', 1640, 1010, at=0, until=0.5),
    pix(MARTINI, 980, 500, cell=30, color='paper', show=[[w('coded picture', -0.4), 0], [w('an olive', 0.3), 1]], at=w('coded picture', -0.5),
        sfx=[[w('martini'), 'reveal', 3]]),
    badge(980, 160, at=w('reportedly'), s='reportedly'),
    tx('A Martini, With an Olive', 980, 870, 52, 'lemon', at=w('martini')),
])

c, w = cw('S19')
scene('S19', [
    ch('ollie', 330, FLOOR, 300, [[0, 'thinking'], [w('new puzzle'), 'proud']]),
    ch('bo', 1640, FLOOR, 300, [[0, 'happy']], path=walk_path('S19', 1640, None, leave=c(0.0), to='right')),
    tx('1974', 960, 140, 80, 'lemon', at=w('1974', -0.2)),
    dict(t='rect', x=900, y=560, w=520, h=560, rx=18, fill='paper', opacity=0.1, at=w('new puzzle', -0.4)),
    grid(900, 560, scale=0.6, show=[[w('new puzzle', -0.3), 0], [1, 0.5]], off=0.5, at=w('new puzzle', -0.4)),
    tx('With Help From Students and Colleagues', 1430, 420, 40, 'paper', at=w('students')),
    tx('Including Carl Sagan', 1430, 500, 48, 'lemon', at=w('Carl Sagan', -0.3)),
])

c, w = cw('S20')
scene('S20', [
    ch('ollie', 230, FLOOR, 280, [[0, 'happy'], [w('23 times'), 'excited']], pose=[[0, None], [w('23 times', -0.2), 'point']]),
    ribbon(-20, 420, ang=0, len=1960, amp=0, gap=22, grow=[[w('exactly', -0.3), 0], [w('bits long', 0.6), 1]], at=w('exactly', -0.4), head=False, ident='line'),
    tx("Here's the Trick", 960, 240, 64, 'paper', at=c(0.1), until=w('one thousand', -0.4)),
    counter(0, 1679, 960, 240, size=110, at=w('one thousand'), secs=3),
    tx('Bits', 960, 330, 44, 'paper', at=w('bits long', 0.0)),
    tx('1 = On   0 = Off', 960, 560, 56, 'aqua', at=w('A bit is'), until=w('the only way', -0.3)),
    tx('1,679 =', 700, 700, 96, 'paper', at=w('the only way')),
    tx('23', 1000, 700, 96, 'lemon', at=w('23 times')),
    tx('×', 1120, 700, 96, 'paper', at=w('23 times', 0.3)),
    tx('73', 1240, 700, 96, 'lemon', at=w('times 73', 0.4)),
    tx('Prime', 1000, 820, 40, 'aqua', at=w('Both are prime')),
    tx('Prime', 1240, 820, 40, 'aqua', at=w('Both are prime', 0.3)),
])

c, w = cw('S21')
T73 = w('seventy-three across', -0.3)
K23 = w('twenty-three across', -0.3)
scene('S21', [
    far(960, 900, px=700, py=-660),
    ribbon(-40, 120, ang=12, len=1100, grow=[[0, 0], [w('pulses', 0.6), 1]], ident='line'),
    tx('Only 2 Ways to Stack Them', 960, 120, 56, 'paper', at=w('two ways'), until=w('Kiki and Tess', -0.2)),
    alien('tess', 520, FLOOR, 250, [[0, 'happy'], [w('Tess tries'), 'thinking'], [w('Noise'), 'confused']], at=w('Kiki and Tess', 0.2),
          sag=[[w('Noise'), 0], [w('Noise', 0.8), 1]]),
    alien('kiki', 1420, FLOOR, 250, [[0, 'happy'], [w('Kiki tries'), 'thinking'], [w('picture appears'), 'excited']], at=w('Kiki and Tess', 0.6)),
    label('73 Across', 520, 270, 44, 'paper', at=T73),
    grid(520, 420, cols=73, cell=7, show=[[T73, 0], [w('Noise', -0.2), 1]], off=0.4, at=T73, ident='g73'),
    stamp('Noise', 520, 560, at=w('Noise'), color='tangerine', size=64),
    label('23 Across', 1250, 180, 44, 'paper', at=K23),
    grid(1250, 430, cell=6, show=[[K23, 0], [w('picture appears', 0.4), 1]], off=0.4, at=K23),
], bg='space')

c, w = cw('S22')
scene('S22', [
    far(960, 900, px=700, py=-660),
    dict(t='x015_wave', x=960, y=400, w=1300, h=140, bitw=60, rate=180, at=c(0.0), sfx=[[c(0.3), 'tick', 2]]),
    tx('Two Slightly Different Radio Frequencies', 960, 160, 48, 'paper', at=w('two very')),
    tx('10 Bits Every Second', 960, 640, 60, 'lemon', at=w('ten bits')),
    alien('tess', 520, FLOOR, 250, [[0, 'confused'], [w('ten bits'), 'happy']], sag=[[0, 1], [c(1.5), 0]], path=walk_path('S22', 520, None, leave=0.78, to='left', h=250)),
    alien('kiki', 1420, FLOOR, 250, [[0, 'excited'], [c(1.0), 'happy']], path=walk_path('S22', 1420, None, leave=0.8, to='right', h=250)),
], bg='space')

c, w = cw('S23')
scene('S23', [
    tx('The Surprise', 960, 130, 60, 'paper', at=c(0.1)),
    tx('About 210 Bytes', 560, 360, 90, 'lemon', at=w('two hundred')),
    tx('1,679 Bits ÷ 8', 560, 460, 44, 'paper', at=w('two hundred', 1.0)),
    badge(560, 530, at=w('two hundred', 1.4), s='our calculation'),
    dict(t='x015_phone', x=1350, y=540, s=0.95, fill=[[w('one hundred and forty', -0.3), 0], [w('one hundred and forty', 0.6), 1],
                                                     [w('one and a half', -0.2), 1], [w('one and a half', 0.8), 1.5]], at=w('old-style', -0.3)),
    tx('Old Text Message: 140 Bytes', 1350, 880, 40, 'paper', at=w('one hundred and forty')),
    tx('= 1.5 Texts', 560, 680, 84, 'aqua', enter='stamp', at=w('one and a half', 0.3), sfx=[[w('one and a half', 0.3), 'reveal', 3]]),
    ch('stella', 300, FLOOR, 260, [[0, 'happy'], [w('one and a half', 0.6), 'excited']], at=w('humanity', -0.2)),
])

# ===================================================================== 4. Reading the Message
GX, GY = 330, 540
STRIP = [dict(t='circle', x=1580, y=975 + 1300, r=1300, fill='grape', ident='strip')]


def readers(sid, kexpr, texpr, at=None, **kk):
    k = dict(kk.get('k', {}))
    t = dict(kk.get('t', {}))
    if at is not None:
        k.setdefault('at', at); t.setdefault('at', at + 0.03)
    return [alien('kiki', 1450, FLOOR, 220, kexpr, **k), alien('tess', 1720, FLOOR, 220, texpr, **t)]


c, w = cw('S24')
scene('S24', [
    grid(GX, GY, lit=7, color=[[0, 1], [w('just on and off', -0.2), 1], [w('just on and off', 1.0), 0]],
         brackets=[[w('seven parts', -0.2), 0], [w('seven parts', 1.6), 7]], sfx=[[w('just on and off'), 'glide_down', 3]]),
    tx('Coloured In Later', 1050, 260, 60, 'lemon', at=c(0.2), until=w('just on and off', -0.3)),
    tx('Really Just On and Off', 1050, 260, 60, 'paper', at=w('just on and off')),
    tx('Top to Bottom, in 7 Parts', 1050, 420, 56, 'aqua', at=w('seven parts', -0.6)),
    *STRIP,
    *readers('S24', [[0, 'happy']], [[0, 'happy']], at=w('Kiki and Tess', 0.3)),
])

c, w = cw('S25')
NUMCOL = [0, 2, 4, 6, 8, 10, 12, 14.5, 17.5, 20.5]
P0X, P0Y, CELL0 = 1030, 330, 28
els = [
    grid(GX, GY, lit=[[0, 0], [w('counting'), 1]], color=0.0001 + 1, brackets=7, dim=[[0, 0], [w('counting'), 1]], focus=0,
         hl=[[0, 'nums']], hlK=[[w('very top'), 0], [w('very top', 0.6), 1]]),
    tx('Part 1: Counting', 1030, 140, 64, 'paper', at=c(0.1)),
    pix(TOP, P0X, P0Y, cell=CELL0, color='paper', at=w('very top', -0.2), show=[[w('very top', -0.2), 0], [w('very top', 1.4), 1]]),
]
for i, col_ in enumerate(NUMCOL):
    x = P0X - 23 * CELL0 / 2 + (col_ + 0.5) * CELL0
    els.append(tx(str(i + 1), round(x), 440, 40, 'lemon' if i >= 7 else 'paper', at=w('one to ten', 0.2 + i * 0.25)))
for a, b in [(14, 15), (17, 18), (20, 21)]:
    x = P0X - 23 * CELL0 / 2 + (a + b + 1) / 2 * CELL0
    els.append(dict(t='rect', x=round(x), y=P0Y, w=2 * CELL0 + 10, h=4 * CELL0 + 14, rx=10, fill='none', stroke='lemon', sw=4, at=w('Eight'), fill_=None))
els += [tx('Too Big: Spill Into a 2nd Column', 1030, 560, 44, 'lemon', at=w('spill')),
        tx('This Is How We Count', 1030, 700, 56, 'aqua', at=w('how we count'))]
els += readers('S25', [[0, 'happy'], [w('how we count'), 'excited']], [[0, 'happy'], [w('very top'), 'thinking'], [w('how we count'), 'happy']])
for e in els: e.pop('fill_', None)
scene('S25', els)

c, w = cw('S26')
ATOMX, ATOMY, ACELL = 1000, 300, 52
EL = [('1', 'H', 'Hydrogen', 'one,'), ('6', 'C', 'Carbon', 'six'), ('7', 'N', 'Nitrogen', 'seven'), ('8', 'O', 'Oxygen', 'eight and'), ('15', 'P', 'Phosphorus', 'fifteen')]
ELW = ['hydrogen', 'carbon', 'nitrogen', 'oxygen', 'phosphorus']
els = [
    grid(GX, GY, lit=[[0, 1], [w('atoms of life'), 2]], brackets=7, dim=1, focus=[[0, 0], [w('atoms of life'), 1]],
         hl=[[0, 'atoms']], hlK=[[0, 0], [w('five numbers'), 1]]),
    tx('Part 2: The Atoms of Life', 1000, 120, 60, 'grape', at=c(0.1)),
    pix(ATOMS, ATOMX, ATOMY, cell=ACELL, color='grape', at=w('five numbers', -0.4)),
]
for i, (num, sym, name, ph) in enumerate(EL):
    x = ATOMX - 5 * ACELL / 2 + (i + 0.5) * ACELL
    els.append(tx(num, round(x), 460, 40, 'paper', at=w(ph, -0.1)))
    tx_x = 680 + i * 150
    els += [dict(t='rect', x=tx_x, y=640, w=120, h=120, rx=20, fill='grape', at=w(ELW[i], -0.2)),
            tx(sym, tx_x, 615, 64, 'paper', at=w(ELW[i], -0.15)),
            label(name, tx_x, 740, 26, 'paper', at=w(ELW[i], 0.0))]
els += [tx('The Atoms DNA Is Made Of', 980, 870, 52, 'paper', at=w('The five elements'))]
els += readers('S26', [[0, 'happy'], [w('atomic numbers'), 'amazed']], [[0, 'thinking'], [w('DNA is made'), 'happy']])
scene('S26', els)

c, w = cw('S27')
els = [
    grid(GX, GY, lit=[[0, 2], [w('the recipe'), 3]], brackets=7, dim=1, focus=[[0, 1], [w('the recipe'), 2]],
         hl=[[0, 'part2']], hlK=[[0, 0], [w('twelve'), 1]]),
    tx('Part 3: The Recipe', 1000, 120, 60, 'aqua', at=c(0.1)),
    tx('12 Chemical Formulas', 1000, 220, 44, 'paper', at=w('twelve')),
]
for i in range(12):
    r, k = divmod(i, 4)
    x0, y0 = 790 + k * 140, 320 + r * 90
    a = w('twelve', 0.2 + i * 0.15)
    tgt_x, tgt_y = [(760, 640), (900, 640), (1040, 640), (1180, 640)][i % 4] if i < 4 else ((760 + (i % 4) * 140), 640)
    els.append(dict(t='rect', x=[[a, x0], [w('pieces of DNA', -0.2), x0], [w('pieces of DNA', 0.8), 700 + (i % 6) * 120]],
                    y=[[a, y0], [w('pieces of DNA', -0.2), y0], [w('pieces of DNA', 0.8), 610 + (i // 6) * 26]],
                    w=110, h=60, rx=12, fill='aqua', opacity=[[a, 0.8], [w('pieces of DNA', 0.6), 0.8], [w('pieces of DNA', 1.0), 0]], at=a))
PIECES = [('Sugar', 'sugar', 760, 'aqua'), ('Phosphate', 'phosphate', 1020, 'aqua')]
for s, ph, x, colr in PIECES:
    els += [dict(t='rect', x=x, y=620, w=230, h=86, rx=18, fill=colr, at=w(ph, -0.2)), tx(s, x, 600, 40, 'ink', at=w(ph, -0.1))]
for i, L in enumerate('ATGC'):
    x = 700 + i * 120
    els += [dict(t='rect', x=x, y=780, w=96, h=96, rx=18, fill=['flamingo', 'lemon', 'grape', 'tangerine'][i], at=w('four letters', 0.1 + i * 0.12)),
            tx(L, x, 755, 56, 'ink', at=w('four letters', 0.15 + i * 0.12))]
els += [label('The Genetic Code', 1300, 780, 40, 'paper', at=w('genetic code'))]
els += readers('S27', [[0, 'happy'], [w('genetic code'), 'amazed']], [[0, 'happy']], t=dict(pose=[[0, None], [w('sugar', -0.2), 'point']]))
scene('S27', els)

c, w = cw('S28')
els = [
    grid(GX, GY, lit=[[0, 3], [w('double helix'), 4]], brackets=7, dim=1, focus=[[0, 2], [w('double helix'), 3]],
         hl=[[0, 'part3'], [w('long number', -0.3), 'dna']], hlK=[[0, 0], [w('double helix'), 1]]),
    tx('Part 4: The Double Helix', 1000, 120, 60, 'cobalt', at=c(0.1)),
    pix(DNA, 1000, 380, cell=20, color='cobalt', at=w('double helix', -0.2), twinkle=True),
    counter(0, 4.3, 1000, 640, prefix='About ', suffix=' Billion', dec=1, size=72, at=w('four point three'), secs=2.2),
    tx('Letter Pairs in Human DNA (1974 Estimate)', 1000, 740, 40, 'paper', at=w('1974 estimate')),
    stamp('Remember This', 1000, 860, at=w('Remember that'), color='lemon', size=64),
]
els += readers('S28', [[0, 'amazed'], [w('Remember'), 'thinking']], [[0, 'thinking'], [w('four point three'), 'amazed']])
scene('S28', els)

c, w = cw('S29')
P5 = dict(t='x015_pix', rows=PART5, x=1000, y=360, cell=26, color='flamingo', ident='p5')
els = [
    grid(GX, GY, lit=[[0, 4], [w('us.'), 5]], brackets=7, dim=1, focus=[[0, 3], [w('us.'), 4]],
         hl=[[0, 'human'], [w('another huge'), 'pop']], hlK=[[0, 0], [w('little figure'), 1]]),
    tx('Part 5: Us', 1000, 120, 60, 'flamingo', at=c(0.1)),
    dict(P5, at=w('little figure', -0.3), show=[[w('little figure', -0.3), 0], [w('little figure', 1.2), 1]]),
    label("That's a Human", 1000, 560, 44, 'flamingo', at=w("That's a human")),
    counter(0, 4.29, 1110, 660, prefix='About ', suffix=' Billion People', dec=2, size=56, at=w('four point two nine'), secs=2.2),
    tx('Population of Earth in 1974', 1110, 750, 40, 'paper', at=w('in 1974')),
    ch('stella', 740, FLOOR, 250, [[0, 'happy'], [w("That's a human"), 'excited']], pose=[[0, None], [w("That's a human"), 'armsUp']],
       at=w('little figure'), entrance='peek'),
]
els += readers('S29', [[0, 'happy']], [[0, 'amazed'], [w('another huge'), 'shocked']])
scene('S29', els)

c, w = cw('S30')
els = [
    grid(GX, GY, lit=5, brackets=7, dim=1, focus=4, hl=[[0, 'height']], hlK=1),
    dict(P5),
    tx('14', 1000 - 23 * 26 / 2 + 2.5 * 26, 520, 64, 'aqua', enter='stamp', at=w('fourteen.')),
    tx('Fourteen What?', 1100, 140, 60, 'paper', at=w('Fourteen what')),
    tx('Not Metres', 1250, 540, 44, 'paper', at=w('Not metres', -0.1)), dict(t='strike', x=1250, y=548, s=90, at=w('Not metres', 0.5)),
    tx('Not Feet', 1500, 540, 44, 'paper', at=w('or feet', -0.1)), dict(t='strike', x=1500, y=548, s=90, at=w('or feet', 0.4)),
    tx('The Unit: Its Own Radio Wave', 1150, 660, 44, 'lemon', at=w('The unit')),
    tx('About 12.6 cm', 1150, 730, 40, 'paper', at=w('twelve point six')),
    dict(t='x015_stack', x=890, y=FLOOR, h=240, n=[[w('Fourteen of them', -0.4), 0], [w('Fourteen of them', 2.2), 14]], ident='stack',
         at=w('Fourteen of them', -0.5), sfx=[[w('Fourteen of them'), 'stretch', 3]]),
    tx('14 × 12.6 cm ≈ 1.76 m', 1200, 850, 56, 'lemon', at=w('one point seven six')),
    tx('Average American Man, 1974', 1200, 930, 36, 'paper', at=w('average height')),
    ch('stella', 740, FLOOR, 250, [[0, 'happy'], [w('Fourteen what'), 'confused'], [w('Fourteen of them'), 'proud'], [w('average height', 0.8), 'happy']]),
]
els += readers('S30', [[0, 'thinking'], [w('Aliens wouldn'), 'happy']], [[0, 'confused'], [w('The unit'), 'amazed']])
scene('S30', els)

c, w = cw('S31')
els = [
    grid(GX, GY, lit=5, brackets=7, dim=1, focus=4),
    dict(t='x015_stack', x=[[0, 890], [c(1.6), 1340]], y=[[0, FLOOR], [c(1.6), 760]], h=240, n=14, ident='stack', sfx=[[c(0.2), 'move', 3]]),
    tx('Its Own Ruler', 1000, 180, 72, 'lemon', at=c(0.2)),
    tx('The Measuring Tape Comes With It', 1000, 300, 44, 'paper', at=w('measuring tape', -0.6)),
    ch('stella', 740, FLOOR, 250, [[0, 'happy']]),
]
els += readers('S31', [[0, 'excited']], [[0, 'happy'], [w('measuring tape'), 'excited']], k=dict(pose=[[0, None], [c(1.4), 'armsUp']]))
scene('S31', els)

c, w = cw('S32')
PL = [(640, 40, 'lemon')] + [(770 + i * 95, 16 if i in (0, 1, 2, 3, 8) else 26, 'paper') for i in range(9)]
els = [
    grid(GX, GY, lit=[[0, 5], [w('our address'), 6]], brackets=7, dim=1, focus=[[0, 4], [w('our address'), 5]],
         hl=[[0, 'planets'], [w('third one'), 'earth']], hlK=[[0, 0], [w('One big dot'), 1]]),
    tx('Part 6: Our Address', 1050, 120, 60, 'lemon', at=c(0.1)),
    ch('stella', 740, FLOOR, 250, [[0, 'happy']], path=walk_path('S32', 740, None, leave=c(0.4), to='left', h=250)),
]
for i, (x, r, colr) in enumerate(PL):
    a = w('One big dot', -0.1) if i == 0 else w('nine smaller', 0.1 + i * 0.18)
    y = [[0, 420], [w('lifted up', -0.2), 420], [w('lifted up', 0.5), 330]] if i == 3 else 420
    els.append(dict(t='circle', x=x, y=y, r=r, fill='lemon' if i == 0 else ('aqua' if i == 3 else 'paper'), at=a,
                    sfx=[[a, 'appear', 2]] if i in (0, 5) else None))
els += [label('Sun', 640, 510, 36, 'lemon', at=w('the Sun')), label('Planets', 1150, 510, 36, 'paper', at=w('its planets')),
        label('Earth', 1055, 250, 40, 'aqua', at=w('lifted up', 0.4)),
        tx('This Is Where We Live', 1050, 680, 60, 'aqua', at=w('This is where'))]
els += readers('S32', [[0, 'happy'], [w('where we live'), 'love']], [[0, 'happy']], t=dict(pose=[[0, None], [w('third one', -0.1), 'point']]))
for e in els:
    if e.get('sfx', 1) is None: e.pop('sfx')
scene('S32', els)

c, w = cw('S33')
DX, DYY = 1040, 640
els = [
    grid(GX, GY, lit=[[0, 6], [w('the sender'), 7]], brackets=7, dim=1, focus=[[0, 5], [w('the sender'), 6]],
         hl=[[0, 'dish'], [w('its width'), 'width']], hlK=[[0, 0], [w('curved bowl'), 1]]),
    tx('Part 7: The Sender', 1040, 120, 60, 'tangerine', at=c(0.1)),
    dish(DX, DYY, scale=0.7, hills=False, build=[[w('curved bowl', -0.4), 0], [w('telescope itself', 0.4), 1]]),
    label('The Arecibo Telescope', 1040, 290, 44, 'paper', at=w('telescope itself', -0.4)),
    dict(t='line', x=DX - 295, y=DYY + 90, dx=590, dy=0, color='tangerine', w=6, at=w('its width')),
    tx('2,430 Waves', 1040, DYY + 150, 48, 'tangerine', at=w('measured in waves')),
    tx('≈ 306 m', 1040, DYY + 220, 56, 'lemon', at=w('three hundred and six')),
]
els += readers('S33', [[0, 'happy'], [w('three hundred'), 'amazed']], [[0, 'thinking'], [w('telescope itself'), 'happy']])
scene('S33', els)

c, w = cw('S34')
els = [
    grid(GX, GY, lit=7, brackets=7, dim=[[0, 1], [c(0.6), 0]], focus=6, hl=[[0, 'pop']], hlK=[[w('not perfect', -0.2), 0], [w('not perfect', 0.2), 1]]),
    tx('Impressive', 1050, 300, 72, 'lemon', at=c(0.3)),
    stamp('But Not Perfect', 1050, 500, at=w('not perfect', -0.1), color='tangerine', size=80),
]
els += readers('S34', [[0, 'happy'], [w('not perfect'), 'worried']], [[0, 'excited'], [w('not perfect'), 'confused']])
scene('S34', els)

# ===================================================================== 5. What We Got Wrong
c, w = cw('S35')
scene('S35', [
    grid(GX, GY, lit=7, brackets=7, hl=[[0, 'dna']], hlK=[[w('Remember that', -0.2), 0], [w('Remember that', 0.4), 1]]),
    tx('Aged Badly', 1100, 150, 64, 'tangerine', at=w('aged badly', -0.3)),
    dict(t='bar', x=720, y=420, w=760, f=[[w('Remember that'), 0], [w('Remember that', 1.2), 1]], color='cobalt', label='1974 Message',
         val=[[w('Remember that', 1.0), 'About 4.3 Billion']], lsize=34, at=w('Remember that', -0.2)),
    dict(t='bar', x=720, y=580, w=760, f=[[w('three billion', -0.4), 0], [w('three billion', 0.8), 0.7]], color='aqua', label='Today',
         val=[[w('three billion', 0.6), 'About 3 Billion']], lsize=34, at=w('Human Genome', -0.2), sfx=[[w('three billion'), 'glide_down', 3]]),
    tx('After the Human Genome Project', 1100, 760, 40, 'paper', at=w('Human Genome')),
    ch('bo', 1680, FLOOR, 280, [[0, 'neutral'], [w('Human Genome'), 'worried']], at=w('Remember that', -0.3)),
])

c, w = cw('S36')
els = [
    grid(GX, GY, lit=7, brackets=7, hl=[[0, 'planets'], [w('Pluto'), 'pluto']], hlK=[[0, 0], [w('nine planets'), 1]],
         pluto=[[w('dwarf planet', -0.2), 0], [w('dwarf planet', 0.8), 1]]),
    tx('Nine Planets?', 1100, 150, 64, 'paper', at=w('nine planets')),
    ch('bo', 1680, FLOOR, 280, [[0, 'worried']], path=walk_path('S36', 1680, None, leave=c(0.2), to='right', h=280)),
    ch('stella', 1500, FLOOR, 260, [[0, 'happy'], [w('dwarf planet'), 'sad'], [w('So any alien', 0.6), 'happy']], at=w('Pluto', -0.4)),
    tx('2006: Dwarf Planet', 1500, 620, 44, 'lemon', at=w('dwarf planet')),
]
for i in range(9):
    x = 740 + i * 95
    a = w('nine planets', 0.1 + i * 0.14)
    if i == 8:
        els.append(dict(t='x015_planet', x=x, y=420, r=22, color='paper', dash=[[w('dwarf planet', -0.1), 0], [w('dwarf planet', 0.8), 1]], at=a))
    else:
        els.append(dict(t='circle', x=x, y=420, r=18 if i < 4 else 28, fill='aqua' if i == 2 else 'paper', at=a))
els += [label('Pluto', 1500, 500, 36, 'paper', at=w('Pluto')),
        tx('A Count Earth No Longer Uses', 1100, 800, 48, 'paper', at=w('no longer uses', -0.6))]
scene('S36', els)

c, w = cw('S37')
scene('S37', [
    grid(GX, GY, lit=7, brackets=7, hl=[[0, 'pop']], hlK=[[0, 0], [w('the population'), 1]]),
    tx('The Population', 1100, 140, 64, 'paper', at=c(0.1)),
    dict(t='x015_dots', x=1100, y=480, cols=14, gap=44, r=15, max=84, n=[[w('four point three', -0.3), 0], [w('four point three', 1.4), 43],
                                                                  [w('eight billion', -0.8), 43], [w('eight billion', 1.4), 80]], at=w('four point three', -0.4)),
    counter(4.3, 8.0, 1100, 700, prefix='About ', suffix=' Billion', dec=1, size=64, at=w('eight billion', -0.8), secs=2.2),
    tx('About 4.3 Billion', 1100, 700, 64, 'flamingo', at=w('four point three', 0.4), until=w('eight billion', -0.9)),
    tx('1 Dot = 100 Million People', 1100, 280, 34, 'paper', at=w('four point three')),
    tx('The Message Counts Only About Half of Us', 1100, 830, 48, 'aqua', at=w('only about half')),
    badge(1100, 900, at=w('only about half', 0.6), s='our calculation'),
    ch('stella', 1700, FLOOR, 260, [[0, 'happy'], [w('eight billion'), 'amazed'], [w('half of us'), 'confused']]),
    cap('United Nations, World Population Prospects 2022', at=w('United Nations')),
])

c, w = cw('S38')
scene('S38', [
    far(960, 900, px=-560, py=-640, sky=False),
    grid(960, 470, cell=9, lit=0, off=0.5, inv=[[w('means one', -0.3), 0], [w('means one', 0.5), 1], [w('Which way'), 1], [w('Which way', 0.6), 0.3]],
         rot=[[w('Which way', -0.1), 0], [w('Which way', 1.0), 180]], noise=[[w('nonsense', -0.6), 0], [w('nonsense', 0.4), 1]],
         sfx=[[w('Which way'), 'glide_up', 3]]),
    tx('Just Guesses', 960, 90, 56, 'paper', at=c(0.1), until=w('means one', -0.4)),
    tx('Which Frequency Means 1?', 480, 240, 44, 'lemon', at=w('means one', -0.6)),
    tx('Which Way Up?', 1440, 240, 44, 'lemon', at=w('Which way')),
    stamp('Nonsense', 960, 520, at=w('nonsense'), color='tangerine', size=80),
    alien('tess', 560, FLOOR, 250, [[0, 'thinking'], [w('Which way'), 'confused'], [w('nonsense'), 'shocked']], at=c(0.3)),
    alien('kiki', 1380, FLOOR, 250, [[0, 'happy'], [w('has to guess'), 'confused']], at=c(0.6)),
], bg='space')

c, w = cw('S39')
scene('S39', [
    tx('August 2001', 420, 150, 64, 'lemon', at=c(0.1)),
    tx('Did Aliens Reply?', 420, 250, 48, 'paper', at=w('had replied', -0.4)),
    dict(t='x015_wheat', x=1000, y=560, w=520, h=860, at=w('wheat field', -0.6)),
    grid(1000, 560, cell=9, crop=1, off=0, show=[[w('giant pattern', -0.2), 0], [w('Chilbolton', 0.4), 1]], at=w('giant pattern', -0.3),
         ident='crop', sfx=[[w('giant pattern'), 'reveal', 3]]),
    tx('England', 1000, 1040, 36, 'paper', at=w('England')),
    dish(1600, 760, scale=0.32, hills=False, ident='chil', at=w('radio telescope', -0.3)),
    tx('Chilbolton', 1600, 860, 44, 'lemon', at=w('Chilbolton')),
    tx('Almost Exactly Like the Message', 420, 420, 40, 'aqua', at=w('almost exactly')),
    ch('stella', 260, FLOOR, 260, [[0, 'happy'], [w('giant pattern'), 'amazed']], at=w('people thought', -0.2)),
    ch('bo', 470, FLOOR, 260, [[0, 'neutral'], [w('almost exactly'), 'amazed']], at=w('people thought', 0.4)),
])

c, w = cw('S40')
CH = [('Silicon Added', 'silicon', 'atoms'), ('DNA Different', 'DNA was', 'part3'), ('Big Head', 'big head', 'human'), ('A Crop Circle', 'crop circle', 'part6')]
scene('S40', [
    tx('But It Had Been Changed', 960, 90, 56, 'paper', at=c(0.1)),
    grid(760, 580, cell=9, lit=7, ident='grid', hl=[[0, '']] + [[w(ph, -0.2), r] for _, ph, r in CH], hlK=[[w('silicon', -0.4), 0], [w('silicon'), 1]], at=c(0.2)),
    tx('1974', 760, 190, 40, 'paper', at=c(0.3)),
    dict(t='x015_wheat', x=1180, y=580, w=280, h=720),
    grid(1180, 580, cell=9, crop=1, off=0, ident='crop', hl=[[0, '']] + [[w(ph, -0.2), r] for _, ph, r in CH], hlK=[[w('silicon', -0.4), 0], [w('silicon'), 1]]),
    tx('2001 Field', 1180, 190, 40, 'lemon', at=c(0.3)),
    *[tx(s, 1600, 300 + i * 140, 44, 'lemon', at=w(ph, -0.1)) for i, (s, ph, _) in enumerate(CH)],
    ch('stella', 260, FLOOR, 260, [[0, 'amazed'], [w('been changed'), 'confused'], [w('big head'), 'happy']]),
    ch('bo', 470, FLOOR, 260, [[0, 'amazed'], [w('been changed'), 'thinking']]),
    cap('field pattern redrawn by us, simplified', at=c(0.4)),
])

c, w = cw('S41')
scene('S41', [
    tx('Almost Certainly Made by Humans', 960, 130, 56, 'paper', at=c(0.0)),
    panel(1150, 410, 1000, 300, at=w('SETI Institute', -0.3)),
    quote('"highly improbable"', 1150, 380, 84, 'lemon', at=w('highly improbable', -0.3)),
    tx('SETI Institute', 1150, 490, 40, 'paper', at=w('SETI Institute')),
    ch('stella', 260, FLOOR, 260, [[0, 'happy'], [w('flattening'), 'excited']]),
    ch('bo', 470, FLOOR, 260, [[0, 'thinking'], [w('highly improbable'), 'proud']]),
    panel(1500, 800, 620, 360, at=w('If you could', -0.2), fill='deep'),
    far(1500, 900, scale=0.24, box=[620 / 0.24, 260 / 0.24, 80 / 0.24], px=900, py=-1100, pr=200, at=w('If you could', -0.2)),
    dict(t='x015_hoverdisc', x=[[w('If you could'), 2100], [w('If you could', 1.6), 1500]], y=950, s=0.7, at=w('If you could')),
    alien('kiki', [[w('If you could'), 2050], [w('If you could', 1.6), 1450]], 945, 150, [[0, 'happy'], [w('flattening'), 'confused']], at=w('If you could')),
    alien('tess', [[w('If you could'), 2150], [w('If you could', 1.6), 1550]], 945, 150, [[0, 'thinking'], [w('flattening'), 'confused']], at=w('If you could')),
    tx('Answer by Flattening Wheat?', 1500, 670, 40, 'lemon', at=w('flattening')),
])

# ===================================================================== 6. Where Is It Going?
c, w = cw('S42')
scene('S42', [
    dict(t='x015_cluster', x=960, y=440, r=210, n=320, scale=[[0, 0.3], [w('star cluster', -0.3), 0.3], [w('tight ball', 0.5), 1]], ident='m13'),
    tx('So Where Did We Send It?', 960, 120, 56, 'paper', at=c(0.0), until=w('star cluster', -0.3)),
    tx('Messier 13 (M13)', 960, 760, 64, 'lemon', at=w('Messier')),
    tx('More Than 100,000 Stars', 960, 850, 48, 'paper', at=w('hundred thousand')),
    tx('More Stars = More Chances', 960, 940, 44, 'aqua', at=w('More stars')),
    dict(t='icon', k='telescope', x=320, y=860, s=150, at=c(0.2)),
    ch('stella', 160, FLOOR, 230, [[0, 'thinking'], [w('tight ball'), 'amazed'], [w('someone is listening'), 'happy']], at=c(0.4)),
], bg='space')

c, w = cw('S43')
TL_Y = 600
scene('S43', [
    dict(t='x015_cluster', x=1640, y=250, r=210, n=320, scale=scale_in(1, 0.45, 'S43'), ident='m13'),
    tx('About 25,000 Light-Years Away', 760, 160, 56, 'lemon', at=c(0.1)),
    dict(t='line', x=260, y=TL_Y, dx=1400, dy=0, color='paper', w=6, at=w('So the message', -0.3), secs=1.2),
    dict(t='circle', x=260, y=TL_Y, r=16, fill='paper', at=w('So the message')), label('1974: Sent', 260, TL_Y + 70, 36, 'paper', at=w('So the message')),
    dict(t='circle', x=960, y=TL_Y, r=16, fill='lemon', at=w('to get there')), label('About 26,974: Arrives', 960, TL_Y + 70, 36, 'lemon', at=w('to get there')),
    dict(t='circle', x=1660, y=TL_Y, r=16, fill='aqua', at=w('to come back')), label('About 51,974: Reply', 1660, TL_Y + 70, 36, 'aqua', at=w('to come back')),
    dict(t='circle', x=[[w('So the message'), 260], [w('to get there'), 960], [w('to come back', -0.5), 960], [w('to come back'), 1660]], y=TL_Y - 40, r=10, fill='lemon', at=w('So the message')),
    tx('50,000 Years for One Hello and One Hi', 960, 860, 56, 'paper', at=w('Fifty thousand')),
    badge(960, 930, at=w('Fifty thousand', 0.8), s='our calculation'),
    ch('stella', 160, FLOOR, 230, [[0, 'happy'], [w('to get there'), 'worried'], [w('Fifty thousand'), 'sad']]),
], bg='space')

c, w = cw('S44')
import math
def orb(cx, cy, r, a0, a1, f0, f1, flat=0.45):
    return ([[0, round(cx + r * math.cos(a0))], [f0, round(cx + r * math.cos(a0))], [f1, round(cx + r * math.cos(a1))]],
            [[0, round(cy + r * math.sin(a0) * flat)], [f0, round(cy + r * math.sin(a0) * flat)], [f1, round(cy + r * math.sin(a1) * flat)]])
MV0, MV1 = w('will have moved', -2.6), w('will have moved', 0.6)
sx, sy = orb(960, 560, 250, 2.2, 2.6, MV0, MV1)
mx, my = orb(960, 560, 520, -0.9, -0.55, MV0, MV1, flat=0.7)
scene('S44', [
    tx('A Bigger Problem', 960, 110, 56, 'tangerine', at=c(0.0)),
    dict(t='galaxy', x=960, y=560, r=380, flat=0.45, at=0),
    dict(t='circle', x=sx, y=sy, r=12, fill='lemon', at=w('just like the Sun', -0.4)),
    label('Sun', sx[0][1], sy[0][1] + 40, 30, 'lemon', at=w('just like the Sun', -0.3), until=MV0),
    dict(t='x015_cluster', x=mx, y=my, r=40, n=80, ident='m13', at=0),
    label('M13', mx[0][1], my[0][1] - 70, 34, 'paper', at=w('M13 is orbiting'), until=MV0),
    dict(t='x015_cluster', x=mx[0][1], y=my[0][1], r=40, n=0, ghost=1, at=MV0),
    dict(t='x015_beam', x=sx[0][1], y=sy[0][1], dx=mx[0][1] - sx[0][1], dy=my[0][1] - sy[0][1], kind='dots', grow=[[w('By the time'), 0], [MV1, 1]], at=w('By the time')),
    tx('The Cluster Will Have Moved', 960, 980, 52, 'lemon', at=w('will have moved')),
], bg='space')

c, w = cw('S45')
scene('S45', [
    tx('How Much Will We Miss By?', 960, 120, 56, 'paper', at=c(0.0), until=w("don't agree", -0.3)),
    tx("Astronomers Don't Agree", 960, 120, 64, 'lemon', at=w("don't agree", -0.2)),
    panel(560, 470, 640, 420, at=w('Some say', -0.2)),
    dict(t='x015_cluster', x=560, y=420, r=110, n=140, at=w('Some say', -0.1)),
    dict(t='line', x=240, y=420, dx=640, dy=0, color='lemon', w=6, at=w('still reach'), secs=1.0),
    tx('Still Reaches the Middle', 560, 610, 40, 'paper', at=w('middle of the cluster', -0.4)),
    panel(1360, 470, 640, 420, at=w('Others say', -0.2)),
    dict(t='x015_cluster', x=[[w('drifted', -0.6), 1360], [w('drifted', 1.0), 1450]], y=[[w('drifted', -0.6), 420], [w('drifted', 1.0), 370]], r=110, n=140, at=w('Others say', -0.1)),
    dict(t='line', x=1040, y=420, dx=640, dy=0, color='lemon', w=6, at=w('Others say', 0.4), secs=1.0),
    tx('Most Stars Drift Out of the Beam', 1360, 610, 40, 'paper', at=w('out of the beam', -0.6)),
    ch('bo', 560, FLOOR, 240, [[0, 'happy'], [w('Others say'), 'confused']], at=w('Some say')),
    ch('stella', 1360, FLOOR, 240, [[0, 'thinking'], [w('out of the beam'), 'worried']], at=w('Others say')),
], bg='space')

c, w = cw('S46')
scene('S46', [
    dict(t='globe', x=140, y=560, r=56),
    ribbon(190, 560, ang=0, len=[[0, 200], [c(1.5), 520]], grow=1),
    counter(0, 52, 720, 450, prefix='About ', suffix=' Light-Years Out', size=52, at=w('fifty-two'), secs=2),
    badge(720, 515, at=w('fifty-two', 1.0), s='our calculation'),
    tx("Hasn't Passed a Single Star", 720, 680, 44, 'paper', at=w('single star', -0.6)),
    dict(t='x015_planet', x=1700, y=560, r=26, color='lemon', star=True, at=w('first star', -0.3), sfx=[[w('first star'), 'appear', 3]]),
    tx('First Star in Its Path', 1650, 420, 40, 'lemon', at=w('first star')),
    tx('About 395 Light-Years', 1650, 680, 40, 'paper', at=w('three hundred and ninety-five')),
    dict(t='line', x=730, y=600, dx=930, dy=0, color='paper', w=4, dashed=True, at=w('three hundred and ninety-five', 0.5), secs=1.2),
    tx('About 340 More Years', 1180, 860, 64, 'aqua', at=w('three hundred and forty')),
    badge(1180, 940, at=w('three hundred and forty', 1.0), s='our calculation'),
    cap('National Geographic (2024)', at=w('National Geographic')),
], bg='space')

c, w = cw('S47')
scene('S47', [
    far(960, 900, px=-560, py=-640, sky=False),
    tx('Could They Hear Us?', 960, 150, 72, 'paper', at=w('could they hear', -0.6)),
    tx('A 2025 Study', 960, 270, 52, 'lemon', at=w('2025 study')),
    tx('Aliens With Our Technology: How Far Could They Detect Earth?', 960, 360, 40, 'paper', at=w('exactly our technology')),
    alien('kiki', 1320, FLOOR, 260, [[0, 'thinking'], [w('could they hear'), 'happy']], at=c(0.3),
          extra=[dict(t='icon', k='radio', at='body', dx=70, dy=-10, scale=0.55)]),
    alien('tess', 620, FLOOR, 250, [[0, 'happy'], [w('how far'), 'thinking']], at=c(0.8)),
], bg='space')

c, w = cw('S48')
MAXLY = 25000
scene('S48', [
    tx('How Far Can Our Signals Be Spotted?', 960, 120, 52, 'paper', at=c(0.0)),
    dict(t='bar', x=330, y=320, w=1100, f=[[w('mobile phone'), 0], [w('four light-years'), 0.012]], color='aqua', label='Mobile Phones',
         val=[[w('four light-years'), 'About 4 Light-Years']], lsize=34, at=w('mobile phone', -0.2)),
    dict(t='bar', x=330, y=470, w=1100, f=[[w('planetary radar'), 0], [w('twelve thousand', 0.6), 12000 / MAXLY]], color='lemon', label='Planetary Radar',
         val=[[w('twelve thousand', 0.4), 'About 12,000 Light-Years']], lsize=34, at=w('planetary radar', -0.3), sfx=[[w('twelve thousand'), 'stretch', 3]]),
    tx('Fades Into the Noise', 880, 600, 40, 'paper', at=w('fade into')),
    alien('kiki', 1700, FLOOR, 230, [[0, 'happy'], [w('twelve thousand'), 'amazed']]),
    cap('Sheikh et al. 2025, Astronomical Journal', at=w('mobile phone')),
])

c, w = cw('S49')
scene('S49', [
    dict(t='bar', x=330, y=320, w=1100, f=0.012, color='aqua', label='Mobile Phones', val='About 4 Light-Years', lsize=34, at=-0.3, until=w('full hour', -1.0)),
    dict(t='bar', x=330, y=470, w=1100, f=12000 / MAXLY, color='lemon', label='Planetary Radar', val='About 12,000 Light-Years', lsize=34, at=-0.3, until=w('full hour', -1.0)),
    dict(t='bar', x=330, y=620, w=1100, f=[[c(0.4), 0], [w('twice as far', 0.4), 1]], color='flamingo', label='M13',
         val=[[w('twice as far'), 'About 25,000 Light-Years']], lsize=34, at=c(0.2), until=w('full hour', -1.0)),
    tx('Twice as Far', 880, 760, 56, 'flamingo', at=w('twice as far'), until=w('full hour', -1.0)),
    dict(t='bar', x=330, y=360, w=1100, f=[[w('full hour'), 0], [w('full hour', 0.6), 1]], color='lemon', label='Study: Listener Watches',
         val=[[w('full hour', 0.4), '1 Hour']], lsize=34, at=w('full hour', -0.5)),
    dict(t='bar', x=330, y=520, w=1100, f=[[w('under three'), 0], [w('under three', 0.6), 0.047]], color='flamingo', label='Our Message',
         val=[[w('under three', 0.4), 'Under 3 Minutes']], lsize=34, at=w('Our message lasted', -0.3)),
    tx('Right Ear · Right Way · Right Moment', 960, 720, 48, 'aqua', at=w('far better')),
    ribbon([[w('exactly the right', -0.4), -300], [w('exactly the right', 0.9), 2300]], 640, ang=0, len=500, amp=6, at=w('exactly the right', -0.4),
           ident='zip', sfx=[[w('exactly the right', -0.2), 'fast', 4]]),
    alien('kiki', 1700, FLOOR, 230, [[0, 'happy'], [w('far better'), 'thinking'], [w('right moment', 0.2), 'shocked']]),
])

# ===================================================================== 7. Should We Be Shouting?
c, w = cw('S50')
scene('S50', [
    tx('Not Everyone Was Happy', 760, 140, 60, 'paper', at=c(0.0)),
    ch('reggie', 1500, FLOOR, 330, [[0, 'neutral'], [w('worriers'), 'worried'], [w('malevolent'), 'scared']], at=w('Meet Reggie', 0.6)),
    tx('Meet Reggie', 1500, 520, 52, 'lemon', at=w('Meet Reggie'), until=w('Days after', -0.3)),
    name_tag('Martin Ryle', 1500, 1010, at=w('Martin Ryle', -0.2), until=1.0),
    tx("Britain's Astronomer Royal", 760, 300, 44, 'paper', at=w('Astronomer Royal', -0.3)),
    panel(760, 520, 900, 260, at=w('malevolent', -0.5)),
    quote('"malevolent or hungry"', 760, 500, 76, 'tangerine', at=w('malevolent', -0.2)),
    badge(760, 680, at=w('reportedly'), s='reportedly'),
    dict(t='sign', x=1160, y=830, w=280, h=110, pole=120, s='Ban Future\nMessages', size=32, color='red', at=w('banned', -0.4), sfx=[[w('banned'), 'impact', 3]]),
])

c, w = cw('S51')
scene('S51', [
    ch('reggie', 1500, FLOOR, 330, [[0, 'worried'], [w('little warning'), 'thinking']], pose=[[0, None], [w('little warning', -0.1), 'point']]),
    name_tag('Tony Lawton', 1500, 1010, at=c(0.1)),
    tx('In the Journal Nature', 760, 140, 52, 'paper', at=w('Nature', -0.4)),
    quote('"a very nasty precedent"', 760, 270, 64, 'tangerine', at=w('very nasty', -0.3)),
    dict(t='globe', x=760, y=640, r=110, at=w('Now any country', -0.4)),
    dict(t='x015_signals', x=760, y=640, r=120, n=[[w('Now any country'), 0], [w('anywhere', 0.5), 8]], at=w('Now any country'), sfx=[[w('any signal'), 'zap', 3]]),
    quote('"A little warning, a little consultation,\nwould have been better."', 760, 930, 42, 'lemon', at=w('little warning', -0.2)),
    cap('Ridpath, Nature (1975)', at=w('Nature')),
])

c, w = cw('S52')
scene('S52', [
    ch('reggie', 1500, FLOOR, 330, [[0, 'thinking'], [w('if aliens visit'), 'worried']]),
    name_tag('Stephen Hawking', 1500, 1010, at=c(0.1)),
    tx('2010', 760, 140, 72, 'lemon', at=w('In 2010', -0.2)),
    panel(760, 520, 1100, 440, at=w('if aliens visit', -0.4)),
    quote('"The outcome would be much as when\nColumbus landed in America, which\ndidn\'t turn out well for the\nNative Americans."', 760, 520, 46, 'paper', at=w('the outcome', -0.2)),
    tx('The Same Fear, Made Famous', 760, 860, 44, 'aqua', at=w('same fear')),
])

c, w = cw('S53')
scene('S53', [
    ch('reggie', 1500, FLOOR, 330, [[0, 'worried'], [w('prudent'), 'thinking']], pose=[[0, None], [w('prudent'), 'chin']]),
    tx('2015 Statement', 760, 140, 64, 'lemon', at=c(0.1)),
    dict(t='paper', x=760, y=470, w=520, h=440, title='Statement, 2015', lines=6, doodle=True, at=w('signed', -0.6)),
    quote('"it is prudent to listen\nbefore we shout."', 760, 860, 60, 'lemon', at=w('prudent', -0.6), sfx=[[w('prudent'), 'reveal', 3]]),
])

c, w = cw('S54')
scene('S54', [
    tx('The Other Side', 500, 140, 56, 'paper', at=c(0.0)),
    dict(t='scale', x=960, y=520, at=w('tiny risk', -0.6)),
    tx('One Short Message = Tiny Risk', 500, 300, 40, 'aqua', at=w('tiny risk')),
    tx('We Already Leak Radar', 500, 380, 40, 'aqua', at=w('leaks radar')),
    tx('Risky', 1450, 300, 44, 'tangerine', at=w('tiny risk', 0.3)),
    ch('bo', 420, FLOOR, 300, [[0, 'neutral'], [w('leaks radar'), 'proud']], pose=[[0, None], [w('tiny risk'), 'point']], at=c(0.5)),
    ch('reggie', 1500, FLOOR, 330, [[0, 'worried']]),
    ch('stella', 960, FLOOR, 260, [[0, 'thinking'], [w('Nobody knows'), 'confused']], at=w('who is right'), entrance='peek'),
    stamp('Nobody Knows', 960, 790, at=w('Nobody knows'), color='lemon', size=84),
])

# ===================================================================== 8. We Kept Shouting Anyway
EARTH = dict(t='globe', x=260, y=640, r=80)
TL = lambda marks: dict(t='timeline', x=960, y=140, drawn=True, marks=marks)
M = [dict(year=1962, label='Venus', at=-1), dict(year=2008, label='Polaris', at=-1), dict(year=2009, label='Gliese', at=-1), dict(year=2017, label='GJ 273', at=-1)]

c, w = cw('S55')
scene('S55', [
    dict(t='timeline', x=960, y=140, marks=[dict(M[0], at=w('In 1962'))]),
    dict(EARTH, at=0),
    tx("Not the First, Not the Last", 960, 300, 52, 'paper', at=c(0.1), until=w('In 1962', -0.3)),
    dict(t='x015_planet', x=1000, y=600, r=50, color='lemon', at=w('off Venus', -0.4)),
    label('Venus', 1000, 700, 36, 'lemon', at=w('off Venus')),
    dict(t='x015_beam', x=340, y=630, dx=610, dy=-20, kind='morse', n=8, grow=[[w('bounced'), 0], [w('Morse', 0.6), 1]], at=w('bounced')),
    dict(t='x015_beam', x=1050, y=590, dx=780, dy=-200, kind='morse', n=6, color='paper', grow=[[w('still travelling', -0.6), 0], [w('outwards'), 1]], at=w('still travelling', -0.6)),
    tx('Mir', 760, 820, 60, 'lemon', at=w('Mir')), tx('Peace / World', 760, 890, 32, 'aqua', at=w('meaning')),
    tx('Lenin', 1000, 820, 60, 'lemon', at=w('Lenin')),
    tx('USSR', 1240, 820, 60, 'lemon', at=w('USSR')),
    tx('Still Travelling Outwards', 1500, 300, 44, 'paper', at=w('still travelling')),
], bg='space')

c, w = cw('S56')
scene('S56', [
    dict(t='timeline', x=960, y=140, drawn=True, marks=[dict(M[0], at=-1), dict(M[1], at=w('In 2008'))]),
    dict(EARTH),
    dict(t='x015_planet', x=1640, y=420, r=26, color='lemon', star=True, at=w('Polaris', -0.4)),
    tx('Polaris, the North Star', 1640, 300, 40, 'lemon', at=w('Polaris')),
    tx('About 431 Light-Years', 1640, 520, 36, 'paper', at=w('four hundred')),
    dict(t='x015_beam', x=340, y=620, dx=1270, dy=-190, kind='notes', n=7, grow=[[w('beamed', -0.2), 0], [w('North Star'), 1]], at=w('beamed', -0.2)),
    tx('"Across the Universe"', 960, 300, 48, 'paper', at=w('Across the Universe', -0.2)),
    panel(1000, 820, 980, 200, at=w('reaction', -0.4)),
    quote('"Send my love to the aliens."', 1000, 800, 56, 'lemon', at=w('Send my love', -0.2)),
    tx('Paul McCartney', 1000, 880, 34, 'paper', at=w("McCartney's")),
], bg='space')

c, w = cw('S57')
scene('S57', [
    dict(t='timeline', x=960, y=140, drawn=True, marks=[dict(M[0], at=-1), dict(M[1], at=-1)]),
    dict(EARTH),
    tx('Same Year: A Snack Advert', 960, 300, 52, 'paper', at=w('That same year', 0.4)),
    dict(t='x015_planet', x=1640, y=470, r=22, color='tangerine', star=True, at=w('star system', -0.5)),
    tx('42 Light-Years', 1640, 560, 36, 'paper', at=w('forty-two')),
    dict(t='x015_beam', x=340, y=620, dx=1270, dy=-150, kind='bag', n=5, grow=[[w('beamed', -0.2), 0], [w('star system'), 1]], at=w('beamed', -0.2)),
    panel(1420, 820, 640, 320, at=w('If anyone', -0.3), fill='deep'),
    far(1420, 900, scale=0.24, box=[640 / 0.24, 240 / 0.24, 80 / 0.24], px=-900, py=-1100, pr=200, at=w('If anyone', -0.3)),
    alien('tess', [[w('If anyone'), 2050], [w('If anyone', 1.4), 1400]], 955, 160, [[0, 'happy'], [w('around 2050'), 'confused'], [w('snack advert'), 'happy']], at=w('If anyone')),
    tx('First Contact: About 2050', 760, 840, 48, 'lemon', at=w('around 2050')),
    badge(760, 910, at=w('around 2050', 0.8), s='our calculation'),
], bg='space')

c, w = cw('S58')
scene('S58', [
    dict(t='timeline', x=960, y=140, drawn=True, marks=[dict(M[0], at=-1), dict(M[1], at=-1, off=w('In 2009', -0.6)), dict(M[2], at=w('In 2009'))]),
    dict(EARTH),
    dict(t='x015_beam', x=340, y=620, dx=1210, dy=-80, kind='bubbles', n=9, grow=[[w('sent more'), 0], [w('Gliese 581d'), 1]], at=w('sent more', -0.2)),
    counter(0, 25000, 900, 330, prefix='More Than ', suffix=' Texts', size=52, at=w('twenty-five thousand'), secs=2),
    dict(t='x015_planet', x=1600, y=540, r=50, color='cobalt', dash=[[w('probably does not exist', -0.3), 0], [w('probably does not exist', 1.2), 1]],
         at=w('Gliese 581d', -0.5), sfx=[[w('probably does not exist'), 'glide_down', 4]]),
    dict(t='x015_planet', x=1760, y=430, r=20, color='tangerine', star=True, at=w('Gliese 581d', -0.5)),
    tx('Gliese 581d', 1600, 660, 40, 'paper', at=w('Gliese 581d')),
    tx('Arrive About 2029', 900, 420, 44, 'lemon', at=w('They arrive')),
    tx('2014: Probably Not There', 1500, 760, 44, 'tangerine', at=w('probably does not exist')),
    dict(t='ring', x=1760, y=430, r=40, n=14, secs=1.0, color='tangerine', pulse=[[w('magnetic', -0.4), 0], [w('magnetic', 0.4), 1], [1, 0.4]], at=w('magnetic', -0.4)),
    tx("The Star's Own Magnetic Activity", 1440, 330, 36, 'paper', at=w('magnetic')),
    tx('An Empty Address?', 900, 880, 56, 'lemon', at=w('empty address', -0.6)),
    ch('stella', 300, 1000, 240, [[0, 'neutral'], [w('empty address'), 'sad']], at=w('empty address', -1.0), entrance='peek'),
], bg='space')

c, w = cw('S59')
scene('S59', [
    dict(t='timeline', x=960, y=140, drawn=True, marks=[dict(M[0], at=-1), dict(M[1], at=-1, quiet=True), dict(M[2], at=-1, off=w('In 2017', -0.6)), dict(M[3], at=w('In 2017'))]),
    dict(EARTH),
    tx('Sónar Calling', 960, 300, 52, 'paper', at=w('Calling', -0.3)),
    dict(t='x015_planet', x=1640, y=470, r=22, color='flamingo', star=True, at=w('to a star', -0.5)),
    tx('About 12 Light-Years', 1640, 560, 36, 'paper', at=w('twelve light')),
    dict(t='x015_beam', x=340, y=620, dx=1270, dy=-150, kind='notes', n=5, grow=[[w('sent music'), 0], [w('to a star'), 1]], at=w('sent music', -0.2)),
    dict(t='x015_beam', x=340, y=660, dx=1270, dy=-150, kind='math', n=4, color='aqua', grow=[[w('maths lesson'), 0], [w('to a star', 0.6), 1]], at=w('maths lesson', -0.2)),
    dict(t='x015_beam', x=1600, y=520, dx=-1220, dy=170, kind='dots', n=5, color='aqua', grow=[[w('reply could', -0.2), 0], [w('early 2040s'), 1]], at=w('reply could', -0.2)),
    tx('Earliest Reply: Early 2040s', 960, 860, 52, 'aqua', at=w('early 2040s', -0.3)),
    badge(960, 930, at=w('early 2040s', 0.6), s='our calculation'),
    ch('stella', 300, 1000, 240, [[0, 'sad'], [w('reply could'), 'excited']]),
], bg='space')

# ===================================================================== 9. The Sender Is Gone
c, w = cw('S60')
MARS = (1480, 380)
scene('S60', [
    dict(EARTH, x=300, y=700),
    tx('Now Flip It Around', 960, 120, 60, 'paper', at=c(0.0), until=w('In 2023', -0.3)),
    tx('A Sign in Space (2023)', 960, 120, 60, 'lemon', at=w('A Sign in Space', -0.2)),
    dict(t='x015_planet', x=[[c(1.0), 1900], [w('arrives here'), MARS[0]]], y=[[c(1.0), 220], [w('arrives here'), MARS[1]]], r=80, color='tangerine', at=c(1.0)),
    label('Mars', MARS[0], MARS[1] + 120, 36, 'tangerine', at=w('arrives here')),
    dict(t='x015_orbiter', x=[[w('spacecraft'), MARS[0] + 200], [w('back to Earth'), MARS[0] - 160]], y=[[w('spacecraft'), MARS[1] - 60], [w('back to Earth'), MARS[1] - 120]],
         s=0.55, at=w('spacecraft', -0.3)),
    dict(t='x015_beam', x=MARS[0] - 160, y=MARS[1] - 120, dx=-1080, dy=440, kind='dots', n=7, color='aqua', grow=[[w('beamed'), 0], [w('back to Earth', 0.6), 1]], at=w('beamed', -0.1)),
    tx('A Fake Alien Message', 900, 780, 48, 'aqua', at=w('fake alien')),
    ch('stella', 600, FLOOR, 250, [[0, 'happy'], [w('What if'), 'amazed'], [w('fake alien'), 'excited']], at=c(0.4)),
], bg='space')

c, w = cw('S61')
FIVE = ['............................', '.aa.......bbb........c......', '.aa.a.....b.b......ccc......', '..a.......bb........c.c.....',
        '............................', '.......dd..........ee.......', '......d.d.........e.e.e.....', '.......dd.........ee........', '............................']
scene('S61', [
    dict(t='x015_crowd', x=960, y=620, rows=3, cols=9, s=50, gap=90, stand=1, until=w('June 2024', 0.4)),
    counter(0, 5000, 960, 260, prefix='About ', suffix=' People', size=72, at=c(0.2), secs=2.4, color='lemon'),
    tx('Signal Found in 10 Days', 960, 360, 48, 'aqua', at=w('ten days', -0.3), until=w('June 2024', 0.4)),
    tx('Decoded: June 2024', 960, 360, 52, 'lemon', at=w('June 2024', 0.5)),
    pix(FIVE, 960, 600, cell=26, color='paper', at=w('five clusters', -0.6), show=[[w('five clusters', -0.6), 0], [w('five clusters', 0.8), 1]],
        sfx=[[w('five clusters'), 'reveal', 3]]),
    tx('5 Amino Acids: Building Blocks of Life', 960, 860, 44, 'lemon', at=w('amino acids')),
    ch('bo', 380, FLOOR, 280, [[0, 'happy'], [w('cracked it'), 'excited']], at=w('Ken and Keli', -0.6)),
    name_tag('Ken Chaffin', 380, 1010, at=w('Ken and Keli')),
    ch('stella', 1540, FLOOR, 260, [[0, 'excited'], [w('amino'), 'proud']], at=w('Ken and Keli', -0.2)),
    name_tag('Keli Chaffin', 1540, 1010, at=w('Keli')),
    cap('A Sign in Space (2024); picture redrawn by us, simplified', at=w('five clusters')),
])

c, w = cw('S62')
scene('S62', [
    pix(FIVE, 960, 600, cell=26, color='paper'),
    tx('Made by Humans · For Humans · Expected', 960, 200, 44, 'paper', at=w('A message made')),
    tx('Still About a Year to Understand', 960, 320, 60, 'lemon', at=w('about a year', -0.4)),
    ch('bo', 380, FLOOR, 280, [[0, 'proud'], [w('about a year'), 'amazed']]),
    ch('stella', 1540, FLOOR, 260, [[0, 'happy'], [w('Think about'), 'thinking']]),
])

c, w = cw('S63')
scene('S63', [
    dish(960, 800, snap1=[[w('cables broke', -0.2), 0], [w('cables broke', 0.6), 1]], gash=[[w('gash', -0.2), 0], [w('gash', 0.6), 1]],
         snap2=[[w('too dangerous', -0.8), 0], [w('too dangerous', -0.2), 1]], sfx=[[w('cables broke'), 'impact', 4]]),
    tx('And Arecibo?', 960, 120, 60, 'paper', at=c(0.0), until=w('In 2020', -0.3)),
    tx('2020', 960, 120, 72, 'lemon', at=w('In 2020', -0.1)),
    tx('Cables Broke', 420, 300, 48, 'tangerine', at=w('cables broke')),
    dict(t='sign', x=1650, y=760, w=300, h=120, pole=140, s='Too Dangerous\nto Repair', size=30, color='red', at=w('too dangerous', -0.3)),
    tx('National Science Foundation', 1650, 940, 30, 'paper', at=w('National Science')),
    ch('bo', 320, FLOOR, 280, [[0, 'neutral'], [w('broke'), 'worried'], [w('too dangerous'), 'sad']], at=w('cables broke', -0.6)),
], bg='space')

c, w = cw('S64')
scene('S64', [
    dish(960, 800, snap1=1, gash=1, snap2=1, fall=[[w('crashing', -0.6), 0], [w('down', 0.4), 1]], dust=[[w('down', 0.2), 0], [w('down', 2.6), 1]],
         sfx=[[w('down', 0.3), 'rumble', 5]]),
    tx('1 December 2020', 960, 120, 64, 'lemon', at=c(0.1)),
    tx('900-Ton Platform', 1500, 330, 44, 'paper', at=w('nine-hundred')),
    tx('Nobody Was Hurt', 960, 1000, 52, 'aqua', at=w('Nobody was hurt', -0.2)),
    ch('bo', 320, FLOOR, 280, [[0, 'worried'], [w('crashing'), 'shocked'], [w('Nobody'), 'sad']]),
], bg='space')

c, w = cw('S65')
scene('S65', [
    dict(t='envelope', x=520, y=560, s=200, at=0),
    tx('Last Arecibo Message', 520, 380, 48, 'lemon', at=c(0.1)),
    tx('Written by Students', 520, 700, 36, 'paper', at=w('written by students')),
    stamp('Never Sent', 520, 800, at=w('never sent'), color='tangerine', size=64),
    grid(1300, 540, lit=7, ghost=[[w('no longer exists', -0.4), 0], [w('no longer exists', 1.0), 1]], at=w('So the last', -0.4)),
    ribbon(1440, 160, ang=-30, len=600, grow=[[w('So the last'), 0.3], [1, 1]], at=w('So the last', -0.2)),
    tx('The Message Outlived Its Sender', 960, 1010, 52, 'lemon', at=w('outlived')),
    ch('bo', 320, FLOOR, 280, [[0, 'sad']], path=walk_path('S65', 320, None, leave=w('So the last'), to='left', h=280)),
])

# ===================================================================== 10. What It Really Said
c, w = cw('S66')
CAPS = [('We Can Count', 'we can count', 120), ('We Are Made of These Atoms', 'made of these', 186), ('We Look Like This', 'look like this', 680),
        ('There Were 4 Billion of Us', 'four billion', 740), ('We Live on the Third Planet', 'third planet', 800), ('And We Built This', 'we built', 900)]
LIT = [[0, 0], [w('we can count', -0.2), 1], [w('made of these', -0.2), 2], [w('made of these', 0.2), 4], [w('look like this', -0.2), 5],
       [w('third planet', -0.2), 6], [w('we built', -0.2), 7]]
FOC = [[0, -1], [w('we can count', -0.2), 0], [w('made of these', -0.2), 1], [w('look like this', -0.2), 4], [w('third planet', -0.2), 5], [w('we built', -0.2), 6], [0.97, -1]]
els = [
    grid(960, 540, lit=LIT, dim=[[w('we can count', -0.4), 0], [w('we can count'), 1], [0.95, 1], [1, 0]], focus=FOC, color=1),
    tx('Not "Take Me to Your Leader"', 520, 120, 48, 'paper', at=w('take me', -0.4), until=w('It said', 0.4)),
    dict(t='strike', x=520, y=130, s=120, at=w('take me', 1.0), until=w('It said', 0.4)),
]
for i, (s, ph, y) in enumerate(CAPS):
    y2 = y
    els.append(tx(s, 520, y2, 40, ['paper', 'grape', 'flamingo', 'lemon', 'lemon', 'tangerine'][i], at=w(ph, -0.2)))
CAST = [('ollie', 1350), ('tess', 1530), ('kiki', 1710)]
for i, (who, x) in enumerate(CAST):
    els.append(ch(who, x, FLOOR, 240 if who == 'ollie' else 230, [[0, 'proud' if who == 'ollie' else 'happy'], [w('we built'), 'excited']],
                  at=c(0.3 + 0.6 * i)))
scene('S66', els)

c, w = cw('S67')
els = [
    grid(960, 540, lit=7, hl=[[0, 'dna'], [w('moving target', -0.2), 'part6'], [w('odds', -0.2), 'pop']], hlK=[[0, 0], [w('out of date'), 1]], pluto=1),
    stamp('Out of Date', 520, 300, at=w('out of date'), color='tangerine', size=56),
    stamp('Moving Target', 520, 480, at=w('moving target'), color='tangerine', size=56),
    stamp('Tiny Odds', 520, 660, at=w('tiny'), color='tangerine', size=56),
    tx('They Knew', 520, 860, 60, 'lemon', at=w('knew that', -0.4)),
]
for who, x in CAST:
    els.append(ch(who, x, FLOOR, 240 if who == 'ollie' else 230, [[0, 'happy'], [w('knew that'), 'proud' if who == 'ollie' else 'thinking']]))
scene('S67', els)

c, w = cw('S68')
ANS = [('Chemistry', 'chemistry', 'grape'), ('Shape', 'shape', 'flamingo'), ('Home', 'home', 'lemon'), ('Curiosity', 'curiosity', 'tangerine')]
els = [
    grid([[0, 960], [c(3.0), 1500]], [[0, 540], [c(3.0), 330]], lit=7, scale=[[0, 1], [c(3.0), 0.45]]),
    dict(t='circle', x=960, y=1560, r=760, fill='grid', at=0),
    tx('Maybe Aliens Were Never the Real Audience', 760, 120, 48, 'paper', at=c(0.2)),
    tx('200 Bytes to Explain Humanity?', 760, 260, 52, 'lemon', at=w('two hundred bytes', -0.4)),
    *[tx(s, 420 + i * 300, 420, 48, colr, at=w(ph, -0.2)) for i, (s, ph, colr) in enumerate(ANS)],
    ch('stella', 560, 860, 250, [[0, 'thinking'], [w('curiosity'), 'love']], at=c(0.8)),
    ch('ollie', 800, 860, 240, [[0, 'happy'], [w('our home'), 'proud']]),
    ch('kiki', 1120, 870, 230, [[0, 'thinking'], [w('our shape'), 'happy']]),
    ch('tess', 1340, 870, 230, [[0, 'happy']], hat=True),
],
scene('S68', els[0], bg='space')

# ===================================================================== 11. Outro
c, w = cw('S69')
scene('S69', [
    grid(1300, 540, blank=1, cursor=True, lit=0, off=0.6, at=0),
    tx('Your Turn', 620, 160, 72, 'lemon', at=c(0.1)),
    tx('1,679 Bits. What Would You Send?', 620, 300, 52, 'paper', at=w('what would you')),
    tx('Tell Us in the Comments', 760, 620, 56, 'aqua', at=w('Tell us')),
    ch('ollie', 380, FLOOR, 260, [[0, 'happy'], [w('Tell us'), 'excited']], pose=[[0, None], [w('your turn'), 'point']], at=c(0.3)),
    ch('stella', 820, FLOOR, 260, [[0, 'thinking'], [w('what would you'), 'excited']], at=c(0.8)),
])

c, w = cw('S70')
scene('S70', [
    tx('Next: The Wow! Signal', 1300, 130, 64, 'lemon', at=w('Wow!', -0.4)),
    panel(1300, 420, 760, 400, at=w('watch our video', -0.2)),
    dict(t='x015_wave', x=1300, y=420, w=560, h=120, bitw=40, rate=90, labels=False, at=w('Wow!')),
    tx('The Radio Burst That Came the Other Way', 1300, 680, 40, 'paper', at=w('strange radio')),
    dict(t='circle', x=1180, y=880, r=90, fill='grid', stroke='lemon', w=6, at=w('Subscribe', -0.2)), tx('Subscribe', 1180, 880, 34, 'lemon', at=w('Subscribe')),
    dict(t='ring', x=1180, y=880, r=106, n=20, secs=0.8, color='lemon', pulse=[[w('Subscribe'), 0], [w('Subscribe', 0.6), 1], [1, 0.4]], at=w('Subscribe')),
    tx('Keep Asking the Big Questions', 640, 1000, 46, 'lemon', at=w('keep asking', -0.2)),
    panel(520, 560, 700, 520, at=0, fill='deep'),
    far(520, 760, scale=0.27, box=[700 / 0.27, 400 / 0.27, 120 / 0.27], px=-500, py=-1100, pr=200),
    alien('kiki', 420, 860, 200, [[0, 'happy'], [w('Subscribe'), 'excited']], pose=[[0, 'wave']], at=c(0.3)),
    alien('tess', 640, 860, 200, [[0, 'happy']], pose=[[0, 'waveL']], at=c(0.6)),
    ch('stella', 1700, FLOOR, 260, [[0, 'happy'], [w('keep asking'), 'excited']], pose=[[0, None], [w('keep asking'), 'wave']]),
])

finish()


# ---------------------------------------------------------------- smooth carry
# A carried prop (same ident in back-to-back scenes of one chapter) must not snap its settings at the
# scene change: ease every numeric setting from where the old scene left it to the new value over ~1 s.
SMOOTH = {
    'x015_grid': dict(cell=12, show=1, lit=0, color=1, inv=0, noise=0, ghost=0, pluto=0, dim=0, off=0.55, brackets=0, blank=0, hlK=0),
    'x015_dish': dict(build=1, glow=0, beam=0, fall=0, dust=0, hills=1, scale=1),
    'x015_farplanet': dict(px=0, py=0, pr=0, scale=1),
    'x015_ribbon': dict(len=0, grow=1, amp=0, scale=1),
}


def _end(v, dflt):
    if v is None: return dflt
    if isinstance(v, list):
        return v[-1][1] if v and isinstance(v[-1], list) else None
    return v if isinstance(v, (int, float)) else None


def _start(v, dflt):
    if v is None: return dflt
    if isinstance(v, list):
        return v[0][1] if v and isinstance(v[0], list) else None
    return v if isinstance(v, (int, float)) else None


def smooth_carry(path):
    data = json.load(open(path))
    tm = json.load(open(os.path.join(HERE, 'narration', 'timing.json')))
    chap = {pp['scene']: pp['chapter'] for pp in tm['paragraphs'] if pp.get('scene')}
    n = 0
    for a, b in zip(data, data[1:]):
        if chap.get(a['id']) != chap.get(b['id']):
            continue
        d = min(0.3, 1.0 / max(1.0, SK.secs(b['id'])))
        olds = {e.get('ident'): e for e in a['els'] if e.get('ident') and (e.get('until') or 1) >= 1}
        for e in b['els']:
            o = olds.get(e.get('ident'))
            if not o or o.get('t') != e.get('t') or e['t'] not in SMOOTH or (e.get('at') or 0) > 0.01:
                continue
            for f, dflt in SMOOTH[e['t']].items():
                v0, v1 = _end(o.get(f), dflt), _start(e.get(f), dflt)
                if v0 is None or v1 is None or abs(v0 - v1) < 1e-6:
                    continue
                cur = e.get(f, dflt)
                if isinstance(cur, list):
                    t0 = cur[0][0]
                    e[f] = [[0, v0]] + ([[d, v1]] if t0 > d + 0.002 else []) + cur
                else:
                    e[f] = [[0, v0], [d, v1]]
                n += 1
    json.dump(data, open(path, 'w'), indent=1)
    print('smooth carry: eased', n, 'settings')


smooth_carry(os.path.join(HERE, 'scenes.json'))


# ---------------------------------------------------------------- keyframe hygiene
# Keyframe times must rise strictly (Remotion's interpolate). Nudge equal times apart and keep everything in 0..1.
def _fix(v):
    if not (isinstance(v, list) and v and all(isinstance(k, list) and len(k) == 2 and isinstance(k[0], (int, float)) for k in v)):
        return v
    out = []
    for t_, val in sorted(v, key=lambda k: k[0]):
        t_ = min(1.0, max(0.0, t_))
        if out and t_ <= out[-1][0]:
            t_ = round(out[-1][0] + 0.0005, 5)
            if t_ > 1.0:
                out[-1][1] = val
                continue
        out.append([round(t_, 5), val])
    return out


_path = os.path.join(HERE, 'scenes.json')
_data = json.load(open(_path))
for _s in _data:
    for _e in _s['els']:
        for _k in list(_e):
            _e[_k] = _fix(_e[_k])
json.dump(_data, open(_path, 'w'), indent=1)
