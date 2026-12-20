"""Writes scenes.json for video 001 (rough cut). Times are fractions of each scene.

Run: python3 videos/001-black-hole-fall/make_scenes.py
The scene list follows screenplay.md (S01..S58).
"""
import json, os

def ch(who, x, y, h=320, expr='neutral', **k): return dict(t='char', who=who, x=x, y=y, h=h, expr=expr, **k)
SMALL = {'a', 'an', 'and', 'the', 'of', 'to', 'in', 'on', 'or', 'not', 'for', 'at', 'by', 'is'}
KEEP = {"BO'S": "Bo's", "STELLA'S": "Stella's", 'TB': 'TB', 'M87*': 'M87*', 'A*': 'A*', 'NASA': 'NASA', '2029': '2029'}
def title_case(s):
    """Standing rule: Title Case headings. Turns ALL-CAPS words into Title Case."""
    out = []
    for i, w in enumerate(s.split(' ')):
        core = w.strip('.,?!:')
        if w in KEEP or core in KEEP: out.append(KEEP.get(w, w)); continue
        if w == 'A' and i: out.append('a'); continue
        if len(core) > 1 and core.isupper() and core.isalpha():
            lw = w.lower()
            w = lw if (i and core.lower() in SMALL) else lw[:1].upper() + lw[1:]
        elif len(core) > 1 and core.endswith("'S") and core[:-2].isupper():
            w = w[:1] + w[1:].lower()
        out.append(w)
    return ' '.join(out)
def tx(s, x=960, y=160, size=72, color='paper', **k): return dict(t='text', s='\n'.join(title_case(l) for l in s.split('\n')), x=x, y=y, size=size, color=color, **k)
def name_tag(s, x, y, at=0): return dict(t='text', s=s, x=x, y=y, size=34, color='ink', bg='lemon', font='body', at=at, w=700)
def cap(s, at=0.1): return dict(t='cap', s='Source: ' + s, x=60, y=1000, at=at, until=min(1.0, at + 0.6))
def badge(x, y, at=0, s='estimate'): return dict(t='badge', s=s, x=x, y=y, at=at)
def bh(x=960, y=480, r=120, **k): return dict(t='bh', x=x, y=y, r=r, **k)
def icon(k, x, y, s=120, **kw): return dict(t='icon', k=k, x=x, y=y, s=s, **kw)
def counter(fr, to, x=960, y=200, suffix='', prefix='', dec=0, size=110, at=0, secs=2, color='lemon'):
    return dict(t='counter', **{'from': fr}, to=to, x=x, y=y, suffix=suffix, prefix=prefix, dec=dec, size=size, at=at, secs=secs, color=color)
def stamp(s, x=960, y=420, at=0.3, color='red', size=120): return dict(t='text', s=title_case(s), x=x, y=y, size=size, color=color, enter='stamp', at=at, rot=-8)

S = []
def scene(id, els, bg='grid', **k): S.append(dict(id=id, bg=bg, els=els, **k))

# ---------------- Act 1: Hook ----------------
scene('S01', [
    bh(960, 1750, 1000, lens=False),
    dict(t='line', x=0, y=[[0, 640], [1, 220]], dx=1920, dy=0, dashed=True, color='paper', w=4),
    ch('stella', 960, [[0, 520], [1, 580]], 340, 'happy', pose='wave', helmet=True, motion='float', hat=False),
], bg='space')
scene('S02', [
    bh(960, 1750, 1000, lens=False),
    ch('stella', 960, 580, 340, 'happy', helmet=True, motion='float', hat=False),
    counter(12.8, 12.0, x=1600, y=170, dec=1, size=150, secs=4, color='flamingo'),
], bg='space')
scene('S03', [
    dict(t='ship', x=420, y=420, s=1.3, who='bo', expr=[[0, 'neutral'], [0.35, 'worried']]),
    bh(1400, 480, 150),
    ch('stella', 1650, 470, 110, 'happy', pose='wave', helmet=True, hat=False, redshift=[[0.3, 0], [1, 0.6]], motion=[[0, 'float'], [0.5, 'slow']]),
    tx('???', 420, 200, 80, 'lemon', at=0.6),
], bg='space')
scene('S04', [
    dict(t='line', x=960, y=80, dx=0, dy=700, color='paper', w=6),
    tx("BO'S STORY", 480, 150, 64, 'grape'), tx("STELLA'S STORY", 1440, 150, 64, 'flamingo', at=0.2),
    bh(480, 560, 90), ch('stella', 640, 560, 150, 'happy', pose='wave', helmet=True, hat=False, redshift=[[0, 0.2], [1, 0.8]], opacity=[[0, 1], [1, 0.3]]),
    bh(1440, 560, 90), ch('stella', 1440, [[0, 330], [1, 600]], 150, 'amazed', helmet=True, hat=False, at=0.2, motion='float'),
    tx('BOTH ARE TRUE', 960, 900, 80, 'lemon', at=0.7, enter='stamp'),
], bg='space')
scene('S05', [
    tx('WHAT HAPPENS IF YOU FALL\nINTO A BLACK HOLE?', 960, 300, 110, 'paper'),
    ch('stella', 960, [[0, 900], [0.7, 900], [1, 940]], 240, 'excited', helmet=True, hat=False, at=0.15, opacity=[[0, 1], [0.72, 1], [0.92, 0]]),
])

# ---------------- Act 2: What a black hole is ----------------
scene('S06', [
    ch('reggie', 400, 820, 420, [[0, 'neutral'], [0.3, 'confused'], [0.8, 'happy']], pose='point'),
    icon('hole', 900, 450, 220, at=0.15), icon('cross', 900, 450, 200, at=0.22),
    icon('tunnel', 1250, 450, 220, at=0.32), icon('cross', 1250, 450, 200, at=0.4),
    icon('vacuum', 1600, 450, 220, at=0.5), icon('cross', 1600, 450, 200, at=0.58),
    tx('NOT A HOLE', 1250, 200, 80, 'lemon', at=0.65),
])
scene('S07', [
    dict(t='circle', x=960, y=560, r=[[0, 330], [0.55, 330], [0.75, 30]], fill='lemon', o=0.9, until=0.78),
    ch('ollie', 960, 820, [[0, 520], [0.55, 520], [0.75, 60]], [[0, 'happy'], [0.6, 'shocked']], motion='idle'),
    tx('THE SUN: 1.4 million km', 960, 130, 64, 'lemon', until=0.6),
    tx('SQUEEZED TO 6 km', 960, 130, 72, 'lemon', at=0.75),
    dict(t='circle', x=960, y=800, r=26, fill='deep', stroke='paper', w=3, at=0.78),
    cap('NASA; Swinburne University', 0.2),
])
scene('S08', [
    bh(960, 520, 70, lens=False),
    icon('rocket', [[0, 1200], [0.4, 1450], [0.7, 1000]], [[0, 520], [0.4, 300], [0.7, 520]], 120, at=0.1, until=0.7),
    icon('radio', [[0, 700], [0.5, 450], [0.8, 900]], [[0, 520], [0.5, 300], [0.8, 520]], 120, at=0.25, until=0.8),
    icon('light', [[0, 960], [0.6, 960], [0.95, 960]], [[0, 380], [0.6, 150], [0.95, 470]], 140, at=0.5, until=0.95),
    tx('NOTHING GETS OUT', 960, 860, 64, 'paper', at=0.7),
])
scene('S09', [
    icon('earth', 960, 450, [[0, 420], [0.45, 420], [0.7, 22]]),
    tx('EARTH: 12,742 km', 960, 140, 64, 'aqua', until=0.6),
    tx('A MARBLE: under 2 cm', 960, 140, 72, 'lemon', at=0.65),
    ch('kiki', 1600, 820, 300, [[0, 'neutral'], [0.6, 'amazed']], motion='idle'),
    cap('Swinburne University', 0.6),
])
scene('S10', [
    bh(960, 480, 140),
    dict(t='circle', x=960, y=480, r=260, stroke='paper', dashed=True, w=5, at=0.1),
    tx('EVENT HORIZON', 960, 140, 70, 'paper', at=0.15),
    ch('reggie', [[0, 1800], [0.4, 1650]], 860, 360, [[0, 'neutral'], [0.5, 'thinking'], [0.7, 'happy']], pose=[[0, None], [0.45, 'point']]),
    dict(t='arrow', x=1240, y=560, dx=240, dy=0, color='aqua', at=0.6), tx('can escape', 1360, 500, 40, 'aqua', at=0.6),
    tx("can't escape", 960, 480, 40, 'red', at=0.75),
], bg='space')
scene('S11', [
    dict(t='timeline', x=960, y=260, marks=[dict(year=1916, label='the maths')], hi=1916),
    icon('notebook', 1300, 650, 200, at=0.3),
    ch('reggie', 800, 860, 360, 'thinking', pose='chin', at=0.2),
    name_tag('Karl Schwarzschild (1916)', 800, 900, at=0.25),
    cap('EBSCO Research Starters', 0.3),
])
scene('S12', [
    dict(t='timeline', x=960, y=300, marks=[dict(year=1916)]),
    tx('?', 960, 600, 260, 'lemon', enter='pop'),
    tx('Real, or just maths?', 960, 860, 56, 'paper', at=0.3),
])
scene('S13', [
    dict(t='timeline', x=960, y=230, marks=[dict(year=1916), dict(year=2015, label='first "shiver"')], hi=2015),
    dict(t='ripple', x=960, y=600, at=0.45),
    dict(t='merge', x=960, y=600, secs=4),
    tx('29 Suns', 700, 520, 44, 'lemon', until=0.5), tx('36 Suns', 1220, 520, 44, 'lemon', until=0.5),
    cap('LIGO, 2016'),
])
scene('S14', [
    dict(t='timeline', x=960, y=230, marks=[dict(year=2019, label='M87*'), dict(year=2022, label='Sgr A*', at=0.55)], hi=2022),
    bh(620, 560, 120, lens=False), tx('M87 (2019)', 620, 820, 48, 'paper'),
    bh(1300, 560, 120, lens=False, at=0.55), tx('Milky Way centre (2022)', 1300, 820, 48, 'paper', at=0.55),
    cap('NASA JPL; NSF / EHT', 0.1),
], bg='space')
scene('S15', [
    icon('earth', 300, 450, 120), tx('Earth', 300, 560, 40),
    dict(t='line', x=380, y=450, dx=1150, dy=0, dashed=True, color='paper'),
    bh(1620, 450, 50), tx('Gaia BH1', 1620, 560, 40),
    tx('1,600 light-years', 960, 380, 60, 'lemon', at=0.15),
    ch('bo', 700, 880, 260, [[0, 'neutral'], [0.4, 'happy']], at=0.3),
    ch('stella', 1250, 880, 260, [[0, 'happy'], [0.75, 'excited']], helmet=True, hat=False, pose=[[0, None], [0.75, 'armsUp']], at=0.7),
    cap('Gemini Observatory / NOIRLab', 0.15),
], bg='space')

# ---------------- Act 3: Choose your black hole ----------------
board = [dict(t='rect', x=1250, y=430, w=700, h=420, fill='grid', stroke='paper'),
         tx('CHOOSE YOUR\nBLACK HOLE', 1250, 300, 56, 'lemon'), tx('SMALL', 1080, 520, 64), tx('GIANT', 1420, 520, 64)]
scene('S16', board + [ch('stella', 500, 840, 400, [[0, 'neutral'], [0.4, 'thinking']], pose=[[0.4, 'chin']], helmet=True, hat=False)])
scene('S17', [
    dict(t='city', x=960, y=720, w=640), bh(960, 600, 70, lens=False, at=0.4),
    dict(t='line', x=640, y=760, dx=640, dy=0, color='lemon', at=0.5),
    tx('Gaia BH1: about 60 km across', 960, 840, 52, 'lemon', at=0.5), badge(1460, 760, at=0.55),
    tx('STELLAR BLACK HOLE', 960, 160, 70, 'paper'), tx('a few to a few dozen Suns', 960, 240, 44, 'paper', at=0.2),
    cap('NASA', 0.2),
], bg='space')
scene('S18', [
    bh(960, 560, 260, lens=False),
    dict(t='row', x=960, y=560, n=18, r=14, gap=28, at=0.55, rate=10),
    tx('SAGITTARIUS A*', 960, 110, 70, 'paper'),
    counter(0, 4000000, 960, 200, suffix=' Suns', size=64, at=0.15, secs=2.5),
    tx('25 million km across', 960, 920, 52, 'lemon', at=0.4),
    badge(1320, 920, at=0.6),
    cap('NSF; NASA', 0.2),
], bg='space')
scene('S19', [
    dict(t='circle', x=960, y=540, r=[[0, 60], [0.4, 330]], fill='deep', stroke='paper', w=4),
    dict(t='orbits', x=960, y=540, k=55, at=0.45),
    tx('M87*: 6.5 billion Suns', 960, 120, 64, 'lemon'),
    tx('every planet fits inside', 960, 910, 48, 'paper', at=0.55), badge(1350, 910, at=0.6),
    cap('NASA JPL', 0.1),
], bg='space')
scene('S20', board + [
    ch('stella', 500, 840, 400, [[0, 'thinking'], [0.4, 'confused']], pose=[[0, 'chin'], [0.4, 'shrug']], helmet=True, hat=False),
    tx('?', 1080, 760, 90, 'lemon', at=0.35, motion='bounce'), tx('?', 1420, 760, 90, 'lemon', at=0.45, motion='bounce'),
])
scene('S21', [
    bh(340, 480, 110),
    ch('kiki', [[0, 760], [1, 680]], 700, 300, [[0, 'happy'], [0.5, 'worried']], pose='armsUp', motion='float'),
    ch('tess', [[0, 1000], [1, 1150]], 700, 300, [[0, 'happy'], [0.5, 'worried'], [0.85, 'happy']], pose='armsUp', motion='float'),
    dict(t='arrow', x=700, y=760, dx=-260, dy=0, color='red', w=12, at=0.35), dict(t='arrow', x=1000, y=760, dx=-120, dy=0, color='lemon', w=12, at=0.4),
    tx('stronger pull', 570, 830, 36, 'red', at=0.4), tx('weaker pull', 1000, 830, 36, 'lemon', at=0.45),
])
scene('S22', [
    tx('TIDAL FORCE', 960, 150, 90, 'lemon'),
    icon('earth', 800, 520, 260, at=0.3), dict(t='circle', x=800, y=520, r=150, stroke='aqua', w=6, at=0.35, scale=1),
    icon('moon', 1350, 520, 120, at=0.3),
    cap('NOAA Ocean Service', 0.4),
])
scene('S23', [
    bh(700, 1150, 260),
    ch('stella', 700, 820, 240, [[0, 'neutral'], [0.25, 'worried'], [0.5, 'amazed']], helmet=False, hat=False, stretch=[[0.25, 0], [0.55, 1]]),
    dict(t='arrow', x=950, y=520, dx=0, dy=100, color='lemon', w=8, at=0.15, until=0.5),
    dict(t='arrow', x=950, y=660, dx=0, dy=220, color='red', w=14, at=0.15, until=0.5),
    tx('head', 1050, 560, 36, 'lemon', at=0.15, until=0.5), tx('feet', 1050, 780, 36, 'red', at=0.15, until=0.5),
    icon('spaghetti', 1450, 520, 260, at=0.6),
    tx('SPAGHETTIFICATION', 960, 140, 92, 'lemon', at=0.58, enter='stamp'),
    cap('NASA', 0.6),
], bg='space')
scene('S24', [
    bh(960, 1500, 900, lens=False),
    ch('stella', 960, 700, 330, [[0, 'neutral'], [0.4, 'happy']], helmet=True, hat=False, motion='float', pose=[[0.6, 'armsUp']]),
    tx('GIANT = GENTLE', 960, 110, 84, 'lemon', at=0.55, enter='stamp'),
], bg='space')

# ---------------- Act 4: The approach ----------------
scene('S25', [
    icon('server', 700, 480, 320), counter(0, 10, 700, 760, suffix=' TB', size=80, at=0.3),
    icon('laptop', 1320, 500, 220, at=0.45), tx('more than\n10 years', 1320, 720, 52, 'lemon', at=0.5),
    tx('NASA SIMULATION, 2024', 960, 140, 70, 'paper'),
    ch('reggie', 1680, 860, 300, 'amazed', at=0.15),
    name_tag('Jeremy Schnittman, NASA', 1640, 900, at=0.2),
    cap('NASA, 2024', 0.1),
])
scene('S26', [
    dict(t='ship', x=[[0, 400], [1, 360]], y=480, s=1.1, who='bo', expr='happy', pose='wave'),
    ch('stella', [[0, 560], [1, 1400]], [[0, 520], [1, 560]], 200, 'excited', helmet=True, hat=False, motion='float'),
    tx('640 million km', 960, 160, 72, 'lemon', at=0.2), tx('about 4.3 times Earth to Sun', 960, 240, 44, 'paper', at=0.35),
    bh(1720, 560, 40),
    cap('NASA', 0.2),
], bg='space')
scene('S27', [
    bh(960, 480, [[0, 60], [1, 130]]),
    icon('drain', 1550, 300, 200, at=0.55),
    tx('hot glowing gas, circling', 960, 860, 52, 'paper', at=0.4),
], bg='space')
scene('S28', [
    bh(960, 470, [[0, 130], [1, 300]], lens=True),
    ch('stella', 300, [[0, 800], [1, 760]], 240, [[0, 'neutral'], [0.15, 'amazed']], helmet=True, hat=False, motion='float'),
    tx('light bends', 1550, 150, 56, 'lemon', at=0.3),
    cap('NASA', 0.3),
], bg='space', lens=[0, 1.0], lensAt=[960, 470])
scene('S29', [
    bh(960, 500, 70, lens=False), dict(t='spiral', x=960, y=500, r=380, turns=2),
    dict(t='clock', x=1650, y=300, r=90, speed=6, color='flamingo', label='about 3 hours'),
    cap('NASA', 0.2),
], bg='space')
scene('S30', [
    dict(t='ship', x=960, y=520, s=1.8, who='bo', expr='worried'),
    icon('telescope', 1420, 420, 180, at=0.3),
], bg='space')

# ---------------- Act 5: Bo's story ----------------
scene('S31', [
    tx('TIME RUNS SLOWER NEAR GRAVITY', 960, 140, 64, 'paper'),
    dict(t='clock', x=600, y=520, r=150, speed=4, color='grape', label="Bo's clock"),
    dict(t='clock', x=1320, y=520, r=150, speed=[[0, 4], [1, 1]] if False else 1.2, color='flamingo', label="Stella's clock", at=0.3),
    cap('NASA', 0.3),
])
scene('S32', [
    bh(960, 520, 110),
    dict(t='ship', x=320, y=300, s=0.9, who='reggie', expr=[[0, 'neutral'], [0.6, 'amazed']]),
    ch('tess', [[0, 500], [0.25, 1300], [0.45, 960], [0.65, 720], [0.8, 640]], [[0, 300], [0.25, 520], [0.45, 760], [0.65, 520], [0.8, 380]], 160, 'happy', helmet=True, hat=False, motion='float'),
    tx('6 hours for her', 1500, 160, 56, 'flamingo', at=0.4),
    tx('36 MINUTES YOUNGER', 1300, 860, 72, 'lemon', at=0.7, enter='stamp'),
    cap('NASA', 0.4),
], bg='space')
scene('S33', [
    bh(960, 480, 160, spin=6),
    tx('Fast spin: years', 960, 860, 72, 'lemon', at=0.3),
    cap('NASA', 0.3),
], bg='space')
scene('S34', [
    bh(960, 600, 240, lens=False),
    ch('stella', 960, 370, 200, 'happy', pose='wave', helmet=True, hat=False, motion='slow', redshift=[[0.45, 0], [1, 0.8]], opacity=[[0.6, 1], [1, 0.55]]),
    dict(t='scope', x=960, y=420, r=380),
    ch('bo', 1700, 1000, 300, [[0, 'worried'], [0.7, 'sad']]),
], bg='space')
scene('S35', [
    bh(960, 600, 240, lens=False),
    ch('stella', 960, 370, 160, 'happy', pose='wave', helmet=True, hat=False, redshift=0.8, opacity=0.55),
    tx('FROZEN STAR', 960, 110, 90, 'paper', enter='stamp'),
    cap('NASA', 0.2),
], bg='space')
scene('S36', [
    bh(960, 600, 240, lens=False),
    ch('stella', 960, 370, 160, 'happy', pose='wave', helmet=True, hat=False, redshift=0.9, opacity=[[0, 0.55], [0.3, 0.55], [0.45, 0]]),
    tx('FROZEN FOREVER?', 960, 110, 80, 'paper', until=0.35),
    stamp('MYTH', 960, 120, at=0.38, size=110),
    tx('giant black hole: fades in minutes', 960, 930, 44, 'paper', at=0.65), badge(1440, 930, at=0.65),
    tx('small black hole: a fraction of a second', 960, 995, 44, 'paper', at=0.8),
    cap('Physics FAQ (UC Riverside)', 0.6),
], bg='space')
scene('S37', [
    dict(t='ship', x=960, y=520, s=1.8, who='bo', expr='sad'),
], bg='space')

# ---------------- Act 6: Stella's story ----------------
scene('S38', [
    ch('stella', 760, 760, 400, 'happy', helmet=True, hat=False, motion='float'),
    dict(t='clock', x=1350, y=420, r=120, speed=1, color='flamingo', label='1 second = 1 second'),
    icon('heart', 1350, 760, 260, at=0.5),
], bg='space')
scene('S39', [
    ch('stella', 960, 640, 360, [[0, 'happy'], [0.7, 'neutral']], helmet=True, hat=False, motion='float'),
    dict(t='line', x=0, y=[[0, 900], [0.3, 200]], dx=1920, dy=0, dashed=True, color='red', w=5, until=0.45),
    tx('POINT OF NO RETURN', 960, 110, 56, 'red', until=0.45),
    tx('(she feels nothing)', 960, 900, 48, 'paper', at=0.5),
    cap('Physics FAQ', 0.5),
], bg='space')
scene('S40', [
    tx('OUTSIDE', 520, 150, 64, 'aqua'), tx('INSIDE', 1400, 150, 64, 'red', at=0.25),
    dict(t='circle', x=520, y=520, r=30, fill='deep', stroke='paper'),
    *[dict(t='arrow', x=520 + 70 * dx, y=520 + 70 * dy, dx=150 * dx, dy=150 * dy, color='aqua', at=0.1) for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1), (0.7, 0.7), (-0.7, -0.7)]],
    dict(t='circle', x=1400, y=520, r=30, fill='deep', stroke='paper', at=0.25, until=0.75),
    *[dict(t='arrow', x=1400 + 230 * dx, y=520 + 230 * dy, dx=-150 * dx, dy=-150 * dy, color='red', at=0.3) for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1), (0.7, 0.7), (-0.7, -0.7)]],
    icon('calendar', 1400, 520, 130, at=0.78), tx('TOMORROW', 1400, 680, 52, 'lemon', at=0.8),
])
scene('S41', [
    ch('stella', 960, [[0, 500], [1, 760]], 340, [[0, 'worried'], [0.5, 'sad']], helmet=True, hat=False),
    icon('thruster', 960, 520, 160),
    tx('+ a little time', 1450, 400, 56, 'lemon', at=0.5), tx('never a way out', 1450, 480, 48, 'paper', at=0.6),
    cap('Lewis and Kwan, 2007', 0.4),
], bg='space')
scene('S42', [
    bh(960, 1500, 900, lens=False),
    ch('stella', 960, 640, 360, 'neutral', helmet=True, hat=False, motion='float'),
    counter(12.8, 0, x=1600, y=170, dec=1, size=150, secs=12.8, color='flamingo', at=0.2),
    tx('"in the blink of an eye"', 960, 160, 52, 'paper', at=0.6),
    cap('NASA', 0.2),
], bg='space')
scene('S43', [
    tx('12.8 seconds', 960, 400, 100, 'flamingo', until=0.4),
    tx('up to about a day', 960, 400, 110, 'lemon', at=0.4, enter='pop'), badge(960, 520, at=0.45),
    tx('in a far bigger black hole like M87*', 960, 640, 48, 'paper', at=0.45),
])
scene('S44', [
    ch('stella', 600, 800, 380, [[0, 'thinking'], [0.55, 'confused']], helmet=True, hat=False),
    dict(t='circle', x=1250, y=420, r=260, fill='grid', stroke='paper', w=4, until=0.6),
    bh(1250, 320, 50, spin=20, until=0.6), tx('billions of years\nin a second?', 1250, 540, 44, 'paper', at=0.1, until=0.6),
    stamp('MYTH', 1250, 420, at=0.62),
    tx('She sees the stars behind her,\nbent and warped', 1250, 760, 44, 'paper', at=0.7),
    cap('Physics FAQ', 0.5),
], bg='space', lens=[0.3, 0.3], lensAt=[1250, 420])

# ---------------- Act 7: The centre ----------------
scene('S45', [
    dict(t='rect', x=1150, y=420, w=900, h=480, fill='paper', o=0.95),
    tx('gravity = ∞', 1150, 420, 100, 'ink', at=0.45),
    tx('SINGULARITY', 1150, 120, 80, 'lemon', at=0.75),
    ch('reggie', 450, 860, 420, 'thinking', pose='point'),
])
scene('S46', [
    dict(t='rect', x=1150, y=420, w=900, h=480, fill='paper', o=0.95),
    tx('gravity = ∞', 1150, 420, 100, 'ink', rot=[[0, 0], [0.5, 0], [0.7, 12]], opacity=[[0.5, 1], [0.8, 0.3]]),
    stamp('EQUATION BREAKS', 1150, 760, at=0.45, size=70),
    ch('reggie', 450, 860, 420, [[0, 'thinking'], [0.4, 'confused']], pose=[[0.4, 'shrug']]),
])
scene('S47', [
    tx('NOT SPINNING', 520, 150, 56, 'paper'), tx('SPINNING', 1400, 150, 56, 'paper', at=0.35),
    ch('stella', 520, 760, 240, 'amazed', hat=False, stretch=0.9, at=0.05),
    bh(1400, 520, 100, spin=5, at=0.35),
    ch('stella', 1400, 820, 240, 'amazed', hat=False, squash=[[0.5, 0], [0.75, 0.6]], at=0.45, id='s2'),
    tx('spaghetti', 520, 860, 48, 'lemon', at=0.15), tx('pancake', 1400, 880, 48, 'lemon', at=0.75),
    cap('JILA, CU Boulder', 0.3),
])
scene('S48', [
    *[ch(w, 260 + i * 280, 840, 320, 'confused', pose='shrug', motion='bounce') for i, w in enumerate(['stella', 'bo', 'reggie', 'ollie', 'kiki', 'tess'])],
    tx('NOBODY KNOWS. YET.', 960, 200, 96, 'lemon', at=0.3),
])

# ---------------- Act 8: The mystery ----------------
scene('S49', [
    dict(t='timeline', x=960, y=230, marks=[dict(year=1916), dict(year=1974, label='Hawking radiation')], hi=1974),
    bh(960, 580, [[0, 140], [1, 120]], lens=False), dict(t='hawking', x=960, y=580, r=160, at=0.2),
    tx('never observed', 960, 820, 52, 'paper', at=0.75),
    ch('ollie', 1600, 860, 280, 'thinking', pose='point', at=0.05),
    name_tag('Stephen Hawking (1974)', 1600, 900, at=0.1),
    cap('Live Science', 0.3),
], bg='space')
scene('S50', [
    icon('book', 960, 520, [[0, 260], [0.5, 260], [0.7, 0]]),
    dict(t='smoke', x=960, y=520, at=0.45),
    icon('flame', 960, 600, 180, at=0.4, until=0.85),
    tx('scrambled, not gone', 960, 880, 60, 'lemon', at=0.75),
])
scene('S51', [
    bh(960, 480, [[0, 140], [0.3, 40]], lens=False, until=0.32),
    tx('?', 960, 480, 260, 'lemon', at=0.25),
    ch('bo', 450, 860, 340, 'thinking', pose='chin', at=0.33), tx('LOST?', 450, 400, 64, 'red', at=0.38),
    ch('reggie', 1470, 860, 380, 'thinking', pose='chin', at=0.36), tx('ESCAPED?', 1470, 380, 64, 'aqua', at=0.42),
    cap('Live Science', 0.6),
])
scene('S52', [
    bh(960, 480, 160, lens=False),
    dict(t='circle', x=960, y=480, r=230, stroke='paper', dashed=True, w=4, until=0.3),
    dict(t='firewall', x=960, y=480, r=230, at=0.28),
    tx('FIREWALL?', 960, 110, 90, 'tangerine', at=0.3),
    *[ch(w, 180 + i * 150, 880, 170, 'thinking', at=0.05, id='amps' + w) for i, w in enumerate(['bo', 'kiki', 'ollie', 'tess'])],
    name_tag('Four physicists, 2012', 405, 920, at=0.1),
    ch('stella', [[0, 1600], [0.6, 1400]], 860, 300, [[0, 'neutral'], [0.35, 'worried'], [0.6, 'shocked']], helmet=True, hat=False),
    cap('Scientific American', 0.3),
], bg='space')
scene('S53', [
    bh(960, 480, 160, lens=False),
    dict(t='firewall', x=960, y=480, r=230, until=0.5),
    dict(t='circle', x=960, y=480, r=230, stroke='paper', dashed=True, w=4, at=0.5),
    stamp('IDEA, NOT DISCOVERY', 960, 880, at=0.1, color='lemon', size=90),
    ch('reggie', 400, 880, 320, 'confused', pose='shrug', at=0.5), ch('bo', 1550, 880, 280, 'confused', pose='shrug', at=0.55),
], bg='space')

# ---------------- Act 9: Takeaway ----------------
scene('S54', [
    dict(t='line', x=960, y=80, dx=0, dy=640, color='paper', w=6),
    tx("BO SAW", 480, 140, 60, 'grape'), tx("STELLA FELT", 1440, 140, 60, 'flamingo'),
    tx('slow', 480, 300, 56, at=0.1), tx('red', 480, 400, 56, 'red', at=0.2), tx('faint', 480, 500, 56, at=0.3, opacity=0.5), tx('gone', 480, 600, 56, at=0.4, opacity=0.25),
    tx('crossed', 1440, 300, 56, at=0.15), tx('normal time', 1440, 400, 56, at=0.25), tx('12.8 seconds', 1440, 500, 56, 'lemon', at=0.35), tx('the end', 1440, 600, 56, at=0.45),
    tx('BOTH TRUE', 960, 860, 90, 'lemon', at=0.65, enter='stamp'),
])
scene('S55', [
    bh(960, 520, 120, lens=False),
    icon('puzzleA', [[0, 600], [0.4, 860], [0.6, 700]], 520, 260, motion='shake'), icon('puzzleB', [[0, 1320], [0.4, 1060], [0.6, 1220]], 520, 260, motion='shake'),
    tx('GRAVITY', 600, 260, 56, 'cobalt'), tx('QUANTUM', 1320, 260, 56, 'flamingo'),
    tx("they don't fit (yet)", 960, 860, 56, 'paper', at=0.55),
], bg='space')
scene('S56', [
    bh(960, 540, [[0, 140], [1, 470]], lens=False),
], bg='space')

# ---------------- Act 10: Outro ----------------
scene('S57', [
    ch('stella', 820, 840, 400, [[0, 'happy'], [0.5, 'excited']], pose=[[0, 'wave'], [0.5, 'armsUp']], hat=True, motion='bounce'),
    ch('bo', [[0, 2100], [0.45, 1180]], 840, 360, 'excited', pose='armsUp', motion='bounce'),
])
scene('S58', [
    icon('earth', 500, 480, 220), icon('rock', [[0, 1100], [1, 200]], [[0, 250], [1, 330]], 90, motion='spin'),
    tx('NEXT: THE 2029 ASTEROID', 500, 760, 54, 'lemon', at=0.15),
    dict(t='rect', x=1450, y=330, w=640, h=360, fill='grid', stroke='paper', at=0.3), tx('next video', 1450, 330, 44, 'paper', at=0.3),
    dict(t='circle', x=1450, y=780, r=120, fill='grid', stroke='paper', w=4, at=0.4), tx('subscribe', 1450, 780, 36, 'paper', at=0.4),
    ch('stella', 960, 900, 240, 'happy', pose='wave', motion='idle', at=0.2),
], bg='space')


# ---------------- Motion director ----------------
# Gives every cast member real movement timed to the narration:
#  - entrances: walk in when sliding sideways on the ground, float when in a helmet
#  - reactions: a short gesture whenever the expression changes (cheer, shake, shrug...)
#  - poses: point / wave poses get their matching motion
#  - quiet stretches: a small nod or lean on sentence starts, so nobody stands frozen
# Explicit motion keyframe lists in a scene win; plain 'idle'/'bounce'/... strings are
# treated as the character's resting motion between gestures.
TIMING = json.load(open(os.path.join(os.path.dirname(__file__), 'narration', 'timing.json')))
FPS = 30
GESTURE = {  # expression -> (motion, seconds)
    'excited': ('celebrate', 1.8), 'happy': ('bounce', 1.2), 'amazed': ('jump', 0.9),
    'shocked': ('shake', 1.0), 'worried': ('shake', 0.8), 'scared': ('shake', 1.0),
    'confused': ('shrug', 1.6), 'thinking': ('think', 2.5), 'sad': ('still', 0.1),
    'love': ('bounce', 1.2), 'proud': ('nod', 1.0), 'neutral': ('nod', 0.8),
}
QUIET = ['nod', 'bounce', 'lean', 'excite', 'hop', 'nod', 'think', 'bounce']

def scene_windows():
    P = TIMING['paragraphs']; out = {}
    for i, p in enumerate(P):
        frm = 0 if i == 0 else round(P[i - 1]['end'] * FPS)
        to = round((TIMING['duration'] if i == len(P) - 1 else p['end']) * FPS)
        first = i == 0 or P[i - 1]['chapter'] != p['chapter']
        speech = round(p['start'] * FPS) - frm
        start_at = max(45, speech) + 4 if first and p['chapter'] > 0 else 0
        out[p['scene']] = dict(frm=frm, len=to - frm, start_at=start_at, sents=[s['start'] for s in p['sentences']])
    return out

def keys(v):
    if isinstance(v, list): return [(a, b) for a, b in v]
    return [(0, v)]

def direct(scene, win):
    sec = max(1, (win['len'] - win['start_at']) / FPS)
    frac = lambda s: s / sec
    sent_p = [((s * FPS - win['frm'] - win['start_at']) / max(1, win['len'] - win['start_at'])) for s in win['sents']]
    mids = [(a + b) / 2 for a, b in zip(sent_p, sent_p[1:] + [1.0]) if b - a > 0.3]
    sent_p = sorted(p for p in sent_p + mids if 0.03 < p < 0.95)
    for n, el in enumerate(scene['els']):
        if el.get('t') != 'char': continue
        if isinstance(el.get('motion'), list): continue  # hand-made, keep
        rest = el.get('motion') or ('float' if el.get('helmet') else 'idle')
        at = el.get('at', 0)
        ev = []  # (p, motion, seconds or None = until next)
        # entrance: sideways slide on the ground -> walk; otherwise a small hop-in
        xs = keys(el['x'])
        for (a0, x0), (a1, x1) in zip(xs, xs[1:]):
            if abs(x1 - x0) > 60 and rest != 'float':
                ev.append((max(a0, at), 'walk', (a1 - max(a0, at)) * sec))
        if at > 0 and rest != 'float' and not any(e[1] == 'walk' for e in ev):
            ev.append((at, 'hop', 0.6))
        # reactions to expression changes
        for a, e in keys(el.get('expr', 'neutral')):
            if a <= 0 or e not in GESTURE: continue
            m, s = GESTURE[e]
            if rest == 'float' and m in ('jump', 'celebrate', 'bounce', 'hop'): m = 'swim'
            ev.append((a, m, s))
        # poses
        for a, po in keys(el.get('pose')):
            if po == 'point': ev.append((max(a, at) + 0.01, 'point', 2.0))
            if po in ('wave', 'waveL'): ev.append((max(a, at) + 0.01, 'wave', 2.2))
            if po == 'chin': ev.append((max(a, at) + 0.01, 'think', 3.0))
            if po == 'armsUp' and rest != 'float': ev.append((max(a, at) + 0.01, 'cheer', 1.8))
        ev.sort(key=lambda e: e[0])
        # quiet stretches -> small beat on sentence starts
        busy = [(p, p + frac(s or 1)) for p, _, s in ev]
        k = n
        for p in sent_p:
            if p < at + 0.02: continue
            if any(b0 - frac(0.2) < p < b1 + frac(0.2) for b0, b1 in busy): continue
            m = 'swim' if rest == 'float' else QUIET[k % len(QUIET)]; k += 1
            if m == rest: continue
            ev.append((p, m, 1.8)); busy.append((p, p + frac(1.8)))
        ev.sort(key=lambda e: e[0])
        kf = [[0, rest]]
        for p, m, s in ev:
            p = round(min(0.99, max(0, p)), 4)
            if kf and kf[-1][0] >= p: p = round(kf[-1][0] + 0.005, 4)
            kf.append([p, m])
            if s is not None:
                end = round(p + frac(s), 4)
                kf.append([min(0.995, end), rest])
        # drop overlaps: a later gesture cuts the earlier one's return
        clean = []
        for a, m in kf:
            while clean and clean[-1][0] >= a: clean.pop()
            if clean and clean[-1][1] == m: continue
            clean.append([a, m])
        el['motion'] = clean

W = scene_windows()
for s in S: direct(s, W[s['id']])

ids = [s['id'] for s in S]
assert ids == [f'S{i:02d}' for i in range(1, 59)], ids
out = os.path.join(os.path.dirname(__file__), 'scenes.json')
json.dump(S, open(out, 'w'), indent=1)
print('wrote', len(S), 'scenes')
