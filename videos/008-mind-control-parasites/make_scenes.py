"""Writes scenes.json for video 008 (mind-control parasites). Times are fractions of each scene.

Run: python3 videos/008-mind-control-parasites/make_scenes.py
The scene list follows screenplay.md v4 (S01..S76). Every action is timed to the narrator's
words with w('phrase'): the word's place inside its sentence (from narration/timing.json), so a
re-timed release narration moves the actions with it.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
import scenekit as K

init(__file__)
PAR = {p['scene']: p for p in K.TIMING['paragraphs']}


def W(sid):
    """w(phrase, dt=0, end=False, nth=0): the scene fraction at which the narrator says `phrase`
    (estimated inside its sentence by character position; end=True = the end of the phrase)."""
    c = cue(sid); p = PAR[sid]; t0 = p['start']

    def f(phrase, dt=0.0, end=False, nth=0):
        ph = phrase.lower(); seen = 0
        for s in p['sentences']:
            txt = s['text'].lower(); j = txt.find(ph)
            while j >= 0:
                if seen == nth:
                    pos = (j + (len(ph) if end else 0)) / max(1, len(txt))
                    a, b = s['start'] - t0, s['end'] - t0
                    return c(a + (b - a) * pos + dt)
                seen += 1; j = txt.find(ph, j + 1)
        raise KeyError(f'{sid}: "{phrase}" is not in the narration')
    f.c = c
    return f


def after(a, sec, sid):
    """a fraction plus `sec` seconds of scene sid."""
    return round(min(1.0, a + sec / secs(sid)), 4)


# ------------------------------------------------------------------ costumes (worn props, see props.tsx)
def costume(kind):
    return {
        None: [],
        'cricket': [dict(t='x008_hindlegs', at='body', dy=-28, behind=True), dict(t='x008_antennae', at='head', dy=6, len=120, spread=30)],
        'fish': [dict(t='x008_fins', at='body', dy=-42, behind=True)],
        'ant': [dict(t='x008_antennae', at='head', dy=6, len=80, spread=24)],
        'roach': [dict(t='x008_shell', at='body', dy=-36, behind=True), dict(t='x008_antennae', at='head', dy=6, len=150, spread=28)],
        'caterpillar': [dict(t='x008_segments', at='body', dy=-30, behind=True), dict(t='x008_antennae', at='head', dy=6, len=46, spread=20)],
        'rat': [dict(t='x008_tail', k='rat', at='body', dy=-10, behind=True), dict(t='x008_ears', k='rat', at='head', dy=10)],
        'chimp': [dict(t='x008_ears', k='chimp', at='head', dy=0)],
        'hyena': [dict(t='x008_tail', k='cat', at='body', dy=-20, behind=True, color='tangerine'), dict(t='x008_ears', k='hyena', at='head', dy=10)],
        'wolf': [dict(t='x008_tail', k='wolf', at='body', dy=-20, behind=True, color='paper'), dict(t='x008_ears', k='wolf', at='head', dy=12, color='paper')],
        # Bo, the predators
        'bird': [dict(t='x008_wings', at='body', dy=-40, behind=True), dict(t='x008_beak', at='face', dy=34)],
        'cow': [dict(t='x008_ears', k='cow', at='head', dy=22, color='grape')],
        'cat': [dict(t='x008_tail', k='cat', at='body', dy=-20, behind=True, color='grape'), dict(t='x008_ears', k='cat', at='head', dy=16, color='grape')],
        'lion': [dict(t='x008_mane', at='face', dy=0, behind=True)],
        'cougar': [dict(t='x008_tail', k='cat', at='body', dy=-20, behind=True, color='tangerine'), dict(t='x008_ears', k='wolf', at='head', dy=16, color='tangerine')],
        # researchers
        'coat': [dict(t='x008_coat', at='body', dy=-50)],
    }[kind]


def ollie(x, y, kind=None, h=300, expr='happy', extra=(), **k):
    return ch('ollie', x, y, h, expr, wear=costume(kind) + list(extra), **k)


def bo(x, y, kind=None, h=300, expr='happy', extra=(), **k):
    k.setdefault('hat', kind is None)
    return ch('bo', x, y, h, expr, wear=costume(kind) + list(extra), **k)


def sci(who, x, name, at, y=900, h=320, expr='neutral', tag_at=None, **k):
    """A researcher: Reggie or Tess in a lab coat with a name tag under them."""
    k.setdefault('at', at)   # the researcher enters on their cue, not at scene start
    return [ch(who, x, y, h, expr, wear=costume('coat'), **k),
            name_tag(name, x, y + 56, at=tag_at if tag_at is not None else at)]


def strings(s=1.0, snap=0.0, **k):
    """Puppet strings worn on the head."""
    return dict(t='x008_strings', at='head', s=s, snap=snap, **k)


def xray(mode, k=1, o=1, side=1, r=120, **kw):
    """X-ray inset: a round window beside the head that shows what is inside, with a pointer to the body."""
    dx, dy = 230 * side, -215
    return dict(t='x008_xray', at='body', mode=mode, k=k, o=o, dx=dx, dy=dy, r=r, px=-dx * 0.62, py=-dy * 0.55, **kw)


def P(t, x, y, **k):
    """A video-008 prop: P('pond', 960, 800, w=900)."""
    return dict(t='x008_' + t, x=x, y=y, **k)


def ic(k, x, y, s=120, **kw):
    return dict(t='x008_icon', k=k, x=x, y=y, s=s, **kw)


LADDER = dict(x=1590, y=500, h=640)


def ladder(lit, wheel=None, **k):
    """The Control Ladder in its docked place (right third). lit/wheel may be keyframes."""
    return P('ladder', LADDER['x'], LADDER['y'], h=LADDER['h'], lit=lit, wheel=wheel if wheel is not None else lit, ident='ladder', **k)


def chip(s, at, until=None):
    return cap(s, at=at, until=until if until is not None else min(1.0, at + 0.55))


GALLERY = '--gallery' in sys.argv

if GALLERY:
    scene('S01', [
        ollie(220, 520, 'cricket'), ollie(560, 520, 'fish'), ollie(900, 520, 'ant'), ollie(1240, 520, 'roach'), ollie(1620, 520, 'caterpillar'),
        ollie(220, 980, 'rat'), ollie(560, 980, 'chimp'), ollie(900, 980, 'hyena'), ollie(1240, 980, 'wolf', extra=[strings(1)]), ollie(1620, 980, None, extra=[xray('worm')]),
    ], bg='grid')
    scene('S02', [
        bo(220, 520, 'bird'), bo(560, 520, 'cow'), bo(900, 520, 'cat'), bo(1240, 520, 'lion'), bo(1620, 520, 'cougar'),
        *sci('reggie', 300, 'Kevin Lafferty', 0, y=960), *sci('tess', 700, 'Kimo Morris', 0, y=960),
        ch('stella', 1100, 960, 300, 'happy', wear=[dict(t='x008_glass', at='body', dx=120, dy=-10)]),
        ch('kiki', 1500, 960, 300, 'confused'),
    ])
    scene('S03', [
        P('pond', 1200, 820, w=1000, h=220), P('moon', 1500, 200), P('grass', 500, 900, w=900, tall=400, tx=200),
        ladder(3.5, 3), P('squiggle', 300, 300, len=200), P('squiggle', 600, 300, len=200, coil=1),
        P('wasp', 900, 300), P('loop', 700, 620, items=['bird', 'snail', 'fish'], k=3.5, r=170),
    ], bg='space')
    scene('S04', [
        P('dots', 400, 300, n=100, cols=10, gap=40, r=13, kind='people', badge=26), P('bars', 1000, 400, vals=[5.3, 21.0], labels=['Healthy', 'Infected']),
        P('line', 1400, 300, w=600, h=260, pts=[[0, 0.1, '1x'], [0.25, 0.5, '5x'], [0.55, 1, '10x'], [1, 0.1, 'Normal']], ylabel='Pulse needed'),
        P('pin', 300, 800, label='Gabon'), P('dial', 700, 820, a=120), P('dial', 1000, 860, mode='go', v=0.3), P('thermo', 1200, 900, v=0.3),
        P('jar', 1450, 950, pos=0.8, label='Gene'), P('genes', 1700, 800, n=5, hi=2, glow=1, out=0.5),
    ])
    scene('S05', [
        P('tree', 300, 1000, h=700), P('leaf', 800, 300, w=400, bites=1), P('stem', 800, 900, h=500), P('slices', 1300, 300, k=0.7),
        P('burrow', 1300, 900, k=0.5), P('fence', 960, 700, w=800, smells=[dict(k='leopard', x=-200, mark='!'), dict(k='lion', x=200, mark='?')]),
        P('ranges', 400, 600, k=1), P('arena', 1600, 560, w=420, h=280, k=0.7, label='Infected'), P('tl', 960, 1000, w=700, marks=[dict(x=0.1, label='1 Day'), dict(x=0.9, label='Months')]),
    ])
    import json
    json.dump(K.S, open(os.path.join(K.VDIR, 'scenes.json'), 'w'), indent=1)
    sys.exit(0)

# ======================================================================== 1. Hook
POND = dict(x=1240, y=820, w=1160, h=280)
MOON = (1680, 200)


def pond(**k):
    return P('pond', POND['x'], POND['y'], w=POND['w'], h=POND['h'], rx=MOON[0] - POND['x'] - 40, ident='pond', **k)


def night(extra_grass=0):
    return [P('moon', *MOON, r=80, ident='moon'), P('grass', 400, 905, w=900, n=34, h=90, ident='bank')]


w = W('S01')
scene('S01', [
    *night(), pond(),
    ollie(520, 900, 'cricket', 360, 'happy', at=w('walking towards')),
], bg='space')

w = W('S02')
scene('S02', [
    *night(), pond(),
    ollie(520, 900, 'cricket', 360, [[0, 'happy'], [w("can't swim"), 'worried'], [w('drown'), 'scared']]),
    tx("Crickets Can't Swim", 800, 190, 96, 'paper', at=w('Crickets')),
    tx('He Would Drown', 800, 300, 64, 'red', at=w('drown')),
], bg='space')

w = W('S03')
IN = w('needs to reach', dt=0.6)
scene('S03', [
    *night(), pond(ripple=[[IN, 0], [after(IN, 1.6, 'S03'), 1]], ripX=800 - POND['x'], ripY=30),
    ollie([[0, 520], [w('going in'), 520], [w('Not because'), 640], [w('something'), 640], [IN, 800]],
          [[0, 900], [after(IN, -0.6, 'S03'), 900], [IN, 940]], 'cricket', 360,
          [[0, 'scared'], [w('going in'), 'neutral']],
          extra=[xray('worm', k=[[w('growing'), 0.1], [w('weeks'), 1]], o=[[0, 0], [w('growing'), 0], [after(w('growing'), 0.6, 'S03'), 1]], side=1, r=130)],
          opacity=[[after(IN, -0.5, 'S03'), 1], [IN, 0]]),
    tx('Not Thirsty', 1240, 360, 80, 'lemon', at=w('Not because'), until=w('something')),
    tx('Something Is Growing Inside', 900, 190, 76, 'paper', at=w('growing')),
], bg='space')

w = W('S04')
def card(x, label, a, inner, ident=None):
    return [dict(t='circle', x=x, y=540, r=270, fill='grid', stroke='lemon', w=7, at=a, **({'ident': ident} if ident else {})),
            *[dict(e, at=a) for e in inner],
            tx(label, x, 880, 72, 'lemon', at=a)]
scene('S04', [
    P('moon', *MOON, r=80, ident='moon'),
    tx('Creatures That Steer Other Animals', 860, 150, 80, 'paper', at=0),
    # the hosts march in a line, led on a leash, until the cards take over
    *[ic(k, [[0, x0 - 300], [w('creatures'), x0 - 300], [w('deaths'), x0], [w('A worm', dt=-0.3), x0 + 140]], 560, 300,
         at=w('creatures', dt=-0.4 + 0.3 * i), until=w('A worm', dt=-0.3))
      for i, (k, x0) in enumerate([('cricket', 520), ('ant', 860), ('roach', 1200)])],
    ic('leash', [[0, 1240], [w('steer'), 1240], [w('deaths'), 1520], [w('A worm', dt=-0.3), 1660]], 520, 260,
       at=w('steer'), until=w('A worm', dt=-0.3)),
    *card(380, 'A Worm', w('A worm'), [P('pond', 400, 700, w=380, h=90, rx=60), ollie(330, 700, 'cricket', 230, 'neutral')], ident='card1'),
    *card(960, 'A Fungus', w('A fungus'), [P('leaf', 1000, 430, w=360, still=True), ollie(960, 730, 'ant', 230, 'neutral', extra=[strings(1, len=330)])]),
    *card(1540, 'A Wasp', w('A wasp'), [P('wasp', 1640, 420, s=1.0, flip=True), ollie(1500, 730, 'roach', 230, 'worried')]),
], bg='space')

w = W('S05')
scene('S05', [
    P('moon', *MOON, r=80, ident='moon', until=after(0, 1.4, 'S05')),   # fades instead of cutting
    dict(t='circle', x=700, y=580, r=[[0, 270], [0.12, 400]], stroke='lemon', w=7, ident='card1'),   # no fill: the worm card's cricket fades out inside it instead of being covered
    P('dots', 700, 580, n=100, cols=10, gap=62, r=21, kind='people', badge=[[w('one in four'), 0], [after(w('one in four'), 2.4, 'S05'), 26]], at=0),
    tx('About 1 in 4 People', 1470, 420, 72, 'lemon', at=w('one in four')),
    badge(1470, 500, at=w('one in four', dt=0.4)),
    chip('Molan et al., 2019 (review)', at=w('one in four')),
    tx('Could One Be Steering You?', 1440, 220, 68, 'paper', at=w('uncomfortable question')),
    ch('kiki', 1450, 930, 360, [[0, 'neutral'], [w('uncomfortable'), 'thinking'], [w('steering'), 'worried']], at=w('uncomfortable question')),
], bg='grid')

# ======================================================================== 2. Why a Parasite Wants You Dead
OX, BX = 620, 1300           # Ollie (first host) and Bo (second host) in chapter 2
w = W('S06')
scene('S06', [
    ollie(OX, 920, None, 380, [[0, 'happy'], [w('why would'), 'confused']],
          extra=[xray('worm', k=1, o=[[0, 0], [w('parasite'), 0], [after(w('parasite'), 0.6, 'S06'), 1]], side=-1)], at=w('strange part')),
    ic('house', OX - 300, 260, 200, label='House', at=w('house'), ident='house'),
    ic('apple', OX, 230, 200, label='Food', at=w('food')),
    ic('car', OX + 300, 260, 200, label='Ride', at=w('ride')),
    ch('kiki', [[0, 2150], [w('why would', dt=-1.6), 2150], [w('why would'), 1400]], 920, 360, [[0, 'neutral'], [w('why would'), 'confused']],
       at=w('why would', dt=-1.6)),
    tx('Why Kill Your Own Home?', 960, 110, 80, 'lemon', at=w('why would', dt=0.6)),
])

w = W('S07')
scene('S07', [
    ollie(OX, 920, None, 380, 'neutral', extra=[xray('worm', k=1, side=-1)]),
    ic('house', OX - 300, 260, 200, label='House', ident='house', until=w('childhood')),
    tx('Childhood Here', OX, 380, 64, 'paper', at=w('childhood')),
    bo(BX, 920, None, 380, 'happy', at=w('completely different', dt=-0.4)),
    dict(t='arrow', x=OX + 220, y=700, dx=BX - OX - 440, dy=0, color='lemon', w=8, at=w('completely different')),
    tx('Adults Here', BX, 380, 64, 'lemon', at=w('completely different', dt=0.3)),
])

w = W('S08')
scene('S08', [
    ollie(OX, 920, None, 380, 'neutral', extra=[xray('worm', k=1, side=-1)]),
    bo(BX, 920, None, 380, 'happy'),
    dict(t='arrow', x=OX + 220, y=700, dx=BX - OX - 440, dy=0, color='lemon', w=8),
    tx('Intermediate Host', OX, 380, 64, 'paper', at=w('intermediate host')),
    tx('Final Host', BX, 380, 64, 'lemon', at=w('final host')),
    tx('1', OX, 290, 80, 'paper', at=w('intermediate host'), until=0.98), tx('2', BX, 290, 80, 'lemon', at=w('final host'), until=0.98),
])

w = W('S09')
scene('S09', [
    ollie([[0, OX], [w('get eaten'), OX], [after(w('get eaten'), 0.9, 'S09'), OX - 140]], 920, None, 380,
          [[0, 'neutral'], [w('no legs'), 'sad'], [w('get eaten'), 'scared']], extra=[xray('worm', k=1, side=-1)]),
    bo(BX, 920, None, 380, [[0, 'happy'], [w('get eaten'), 'love']]),
    tx('Intermediate Host', OX, 380, 64, 'paper', until=w('no legs')),
    tx('Final Host', BX, 380, 64, 'lemon'),
    ic('map', 960, 300, 220, at=w('no map')), dict(t='strike', x=960, y=300, s=230, at=w('no map', dt=0.3), sfx=[[w('no map', dt=0.3), 'tick', 3]]),
    tx('Get Eaten', 960, 520, 96, 'red', at=w('get eaten'), enter='stamp'),
])

w = W('S10')
scene('S10', [
    ollie(OX - 140, 920, None, 380, [[0, 'scared'], [w('change how'), 'neutral']],
          extra=[xray('worm', k=1, side=-1, o=[[0, 1], [w('science fiction'), 0]]), strings(s=[[w('change how'), 0], [after(w('change how'), 1.2, 'S10'), 0.35]])]),
    bo(BX, 920, None, 380, 'happy'),
    tx('Final Host', BX, 380, 64, 'lemon', until=w('wrong place')),
    tx('Wrong Place', 520, 200, 80, 'lemon', at=w('wrong place')),
    tx('Wrong Time', 960, 300, 80, 'lemon', at=w('wrong time')),
    tx('Wrong Animal', 1400, 200, 80, 'lemon', at=w('wrong animal')),
])

w = W('S11')
LIN = w('host manipulation', dt=-1.2)
scene('S11', [
    ollie(OX - 140, 920, None, 380, 'neutral', extra=[strings(s=0.35)]),
    bo([[0, BX], [LIN, BX], [after(LIN, 1.4, 'S11'), 900]], 920, None, 380, 'happy'),
    tx('Host Manipulation', 700, 170, 96, 'paper', at=w('host manipulation')),
    P('ladder', [[0, 2300], [LIN, 2300], [after(LIN, 1.8, 'S11'), LADDER['x']]], LADDER['y'], h=LADDER['h'], ident='ladder',
      lit=0, wheel=[[0, 0], [w('take the wheel'), 0], [after(w('take the wheel'), 0.4, 'S11'), 0.02]], at=LIN),
    ch('stella', [[0, 2450], [LIN, 2450], [after(LIN, 1.8, 'S11'), 1290]], 930, 340, [[0, 'happy'], [w('climb the ladder'), 'excited']],
       pose=[[0, None], [w('climb the ladder'), 'point']], at=LIN),
    tx('Gentle Nudge', 700, 320, 64, 'aqua', at=w('gentle nudge'), until=0.98),
    tx('Take the Wheel', 700, 410, 64, 'flamingo', at=w('take the wheel'), until=0.98),
])

# ======================================================================== 3. Level One: The Nudge
WATER = dict(t='rect', x=700, y=930, w=1300, h=230, rx=70, fill='cobalt', o=0.28, ident='water')
FX, FY = 720, 900          # the killifish (Ollie) in the marsh water
w = W('S12')
scene('S12', [
    ladder(0, 0.02),
    WATER,
    P('pin', 600, 500, w=620, label='Southern California', size=60, at=0),
    tx('California Killifish', 700, 170, 88, 'paper', at=w('killifish')),
    ollie(FX, FY, 'fish', 320, 'happy', motion='swim', at=w('Ollie is playing')),
])

w = W('S13')
scene('S13', [
    ladder(0, 0.02), WATER,
    P('pin', 600, 500, w=620, label='Southern California', size=60, at=0, until=w('flatworm', dt=-0.4)),
    tx('California Killifish', 700, 170, 88, 'paper', at=0, until=w('flatworm', dt=-0.4)),
    tx('A Tiny Flatworm', 700, 170, 88, 'paper', at=w('flatworm')),
    ollie(FX, FY, 'fish', 320, [[0, 'neutral'], [w('looks fine'), 'happy']], motion='swim',
          extra=[xray('brain', k=[[w('larvae'), 0], [w('thin carpet', end=True), 1]], o=[[0, 0], [w('flatworm'), 0], [w('larvae'), 1], [w('looks fine'), 1], [after(w('looks fine'), 0.7, 'S13'), 0]], side=1)]),
    tx('Looks Fine', 1160, 420, 72, 'aqua', at=w('looks fine')),
])

w = W('S14')
M = w('Mostly')
scene('S14', [
    ladder(0, 0.02), WATER,
    ollie(FX, [[0, FY], [M, FY], [after(M, 0.45, 'S14'), FY - 150], [after(M, 1.0, 'S14'), FY]], 'fish', 320, [[0, 'happy'], [M, 'excited']],
          rot=[[M, 0], [after(M, 0.45, 'S14'), -28], [after(M, 1.0, 'S14'), 0]], motion='swim'),
    dict(t='burst', x=FX, y=FY - 300, r=260, color='lemon', at=after(M, 0.4, 'S14'), sfx=[[after(M, 0.4, 'S14'), 'zap', 3]]),
    tx('Mostly.', 700, 220, 110, 'lemon', at=M),
])

w = W('S15')
D, T, R = w('darted'), w('twisted'), w('rolled')
scene('S15', [
    ladder(0, 0.02), WATER,
    *sci('reggie', 230, 'Kevin Lafferty', w('Kevin')),
    *sci('tess', 1250, 'Kimo Morris', w('Kimo'), expr='happy'),
    tx('1996', 720, 160, 88, 'paper', at=w('In 1996')),
    ollie(FX, [[0, FY], [D, FY], [after(D, 0.5, 'S15'), FY - 170], [after(D, 1.4, 'S15'), FY]], 'fish', 320,
          [[0, 'neutral'], [D, 'excited']], motion='swim',
          rot=[[T, 0], [after(T, 0.35, 'S15'), -22], [after(T, 0.75, 'S15'), 20], [after(T, 1.1, 'S15'), 0],
               [R, 0], [after(R, 0.6, 'S15'), 70], [after(R, 1.8, 'S15'), 70], [after(R, 2.4, 'S15'), 0]]),
    dict(t='burst', x=FX + 60, y=FY - 120, r=180, color='paper', at=w('flashed')),
    tx('Darted', 420, 320, 64, 'aqua', at=D, until=w('showy')), tx('Twisted', 720, 320, 64, 'aqua', at=T, until=w('showy')),
    tx('Rolled', 1020, 320, 64, 'aqua', at=R, until=w('showy')),
    P('bars', 720, 460, vals=[1, 4], fmt=['1x', 'About 4x'], labels=['Healthy', 'Infected'], colors=['paper', 'lemon'], h=230, bw=150, gap=120,
      f=[[w('four times'), 0], [after(w('four times'), 1.2, 'S15'), 1]], at=w('showy')),
    chip('Lafferty & Morris, Ecology, 1996', at=w('Kevin')),
])

w = W('S16')
A47, A1 = w('47 of 91'), w('just one')
scene('S16', [
    ladder(0, 0.02),
    tx('Infected', 420, 330, 72, 'lemon', at=0), tx('Healthy', 1080, 330, 72, 'paper', at=0),
    P('dots', 420, 560, n=91, cols=13, gap=46, r=14, kind='fish', color='lemon', gone=[[A47, 0], [after(A47, 2.8, 'S16'), 47]], at=0),
    P('dots', 1080, 560, n=50, cols=10, gap=46, r=14, kind='fish', gone=[[A1, 0], [after(A1, 0.6, 'S16'), 1]], at=0),
    tx('47 of 91 Eaten', 420, 800, 68, 'lemon', at=A47), tx('1 of 50 Eaten', 1080, 800, 68, 'paper', at=A1),
    bo(750, [[0, -120], [w('local birds', dt=-0.6), -120], [w('local birds', dt=1.2), 290]], 'bird', 240, 'happy', motion='float', at=w('local birds', dt=-0.6)),
    chip('Lafferty & Morris, Ecology, 1996', at=w('experiment')),
])

w = W('S17')
scene('S17', [
    ladder(0, 0.02),
    # the results stay up until the estimate replaces them
    tx('Infected', 420, 330, 72, 'lemon', at=0, until=w('ten and thirty', dt=-0.4)),
    tx('Healthy', 1080, 330, 72, 'paper', at=0, until=w('ten and thirty', dt=-0.4)),
    P('dots', 420, 560, n=91, cols=13, gap=46, r=14, kind='fish', color='lemon', gone=47, at=0, until=w('ten and thirty', dt=-0.4)),
    P('dots', 1080, 560, n=50, cols=10, gap=46, r=14, kind='fish', gone=1, at=0, until=w('ten and thirty', dt=-0.4)),
    tx('47 of 91 Eaten', 420, 800, 68, 'lemon', at=0, until=w('ten and thirty', dt=-0.4)),
    tx('1 of 50 Eaten', 1080, 800, 68, 'paper', at=0, until=w('ten and thirty', dt=-0.4)),
    bo([[0, 750], [w('ten and thirty', dt=-0.4), 750], [w('ten and thirty', dt=1.2), 1200]],
       [[0, 290], [w('ten and thirty', dt=-0.4), 290], [w('ten and thirty', dt=1.2), 430]], 'bird', 260,
       [[0, 'happy'], [w('Into a bird'), 'excited']], motion='float'),
    tx('10x to 30x More Likely Eaten', 700, 160, 80, 'lemon', at=w('ten and thirty')),
    badge(700, 250, at=w('ten and thirty', dt=0.5)),
    P('loop', 640, 630, items=['bird', 'snail', 'fish'], labels=['Bird', 'Snail', 'Fish'], r=210,
      k=[[w('where does'), 0], [w('where does', dt=1.6), 2.2], [w('Into a bird'), 2.2], [after(w('Into a bird'), 1.0, 'S17'), 3.6]],
      run=[[w('Into a bird'), 0.67], [after(w('Into a bird'), 1.0, 'S17'), 0.99]], at=w('where does'), ident='loop'),
])

w = W('S18')
N = w('A nudge')
scene('S18', [
    ladder([[N, 0], [after(N, 0.9, 'S18'), 1]], [[N, 0.02], [after(N, 1.3, 'S18'), 1]], sfx=[[N, 'reveal', 3]]),
    WATER,
    bo(950, 380, 'bird', 260, 'happy', motion='float'),
    ollie([[0, 380], [w('flashes'), 520]], FY, 'fish', 300, [[0, 'neutral'], [w('flashes'), 'excited']], motion='swim', at=w('zombie')),
    dict(t='burst', x=520, y=FY - 120, r=160, color='lemon', at=w('flashes', dt=0.6)),
    tx('Not a Zombie', 600, 170, 80, 'paper', at=w('zombie'), until=N),
    ch('stella', 1290, 930, 340, [[0, 'happy'], [N, 'proud']], pose=[[0, None], [N, 'point']], at=after(N, -0.6, 'S18')),
    tx('Odds: 10x or More', 600, 170, 88, 'lemon', at=w('ten times')),
])

# ------------------------------------------------------------------ ladder slides in and out between levels
def ladder_in(sid, a, lit, wheel, **k):
    """The ladder rides in from the right edge at fraction a (eased over 1.6 s) and docks."""
    return P('ladder', [[0, 2300], [a, 2300], [after(a, 1.6, sid), LADDER['x']]], LADDER['y'], h=LADDER['h'], ident='ladder', lit=lit, wheel=wheel, at=a, **k)


def ladder_out(sid, lit, a=0.0, **k):
    """The docked ladder slides out to the right at fraction a (it carries in from the last scene)."""
    return P('ladder', [[0, LADDER['x']], [a, LADDER['x']], [after(a, 1.6, sid), 2300]], LADDER['y'], h=LADDER['h'], ident='ladder', lit=lit, wheel=lit,
             opacity=[[after(a, 1.4, sid), 1], [after(a, 1.6, sid), 0]], **k)


# ======================================================================== 4. Level Two: The Timetable
BOX = 1200                      # Bo the cow
w = W('S19')
scene('S19', [
    ladder_out('S19', 1, a=w('Meet the', dt=-1.2)),
    tx('Level Two: A Schedule', 640, 150, 88, 'paper', at=0),
    P('squiggle', 640, 420, len=320, sw=10, color='paper', at=w('lancet liver fluke'), ident='fluke'),
    tx('Lancet Liver Fluke', 640, 540, 72, 'lemon', at=w('lancet liver fluke', dt=0.3)),
    bo(BOX, 920, 'cow', 360, 'happy', motion='talk', at=w('cows and sheep')),
    tx('Lives in Cows and Sheep', 640, 660, 60, 'paper', at=w('livers')),
])

w = W('S20')
scene('S20', [
    tx('Level Two: A Schedule', 640, 150, 88, 'paper'),
    bo(BOX, 920, 'cow', 360, 'happy', motion='talk'),
    P('loop', 620, 600, items=['cow', 'snail', 'slime', 'ant'], labels=['Cow', 'Snail', 'Slime', 'Ant'], r=220,
      k=[[0, 0], [w('droppings'), 0.2], [after(w('droppings'), 0.8, 'S20'), 1], [w('A snail'), 1], [after(w('A snail'), 0.8, 'S20'), 2],
         [w('balls of slime'), 2], [after(w('balls of slime'), 0.8, 'S20'), 3], [w('an ant'), 3], [after(w('an ant'), 0.8, 'S20'), 4.6]],
      at=w('droppings', dt=-0.3), ident='loop2'),
])

w = W('S21')
OAX = 560
scene('S21', [
    bo(BOX, 920, 'cow', 360, [[0, 'happy'], [w("cows don't"), 'confused'], [w('Not on purpose'), 'thinking']]),
    ollie(OAX, 930, 'ant', 330, [[0, 'neutral'], [w('needs to be inside a cow'), 'worried'], [w("cows don't"), 'happy'], [w('Not on purpose'), 'worried']],
          at=w('inside an ant')),
    tx('Inside an Ant', 640, 170, 88, 'paper', at=w('inside an ant')),
    tx('Needs a Cow', 640, 270, 72, 'lemon', at=w('needs to be')),
    tx("Cows Don't Eat Ants", 900, 420, 76, 'paper', at=w("cows don't")),
    tx('Not on Purpose', 900, 510, 72, 'red', at=w('Not on purpose')),
])

w = W('S22')
scene('S22', [
    ollie(OAX, 930, 'ant', 330, 'neutral',
          extra=[xray('flukes', k=[[w('Just one'), 0], [w('jaws'), 1]], o=[[0, 0], [w('travel'), 0], [after(w('travel'), 0.6, 'S22'), 1]], side=1)]),
    bo([[0, BOX], [0.25, 2150]], 920, 'cow', 360, 'happy', opacity=[[0.22, 1], [0.25, 0]]),
    tx("To the Ant's Head", 640, 170, 88, 'paper', at=w('travel')),
    tx('Next to the Jaw Nerves', 1200, 640, 60, 'lemon', at=w('jaws')),
])

w = W('S23')
GX, GY, GT = 960, 960, 560          # the grass blade: x, ground y, height
CL, BD = w('climbs'), w('bites down')
scene('S23', [
    P('grass', GX, GY, w=1200, n=40, h=60, tall=GT, tx=0, ident='grass'),
    P('thermo', 300, 560, v=[[0, 0.7], [w('cools'), 0.7], [after(w('cools'), 2, 'S23'), 0.2]], at=0),
    tx('Evening', 300, 680, 60, 'aqua', at=w('evening')),
    *[ic('ant', [[0, 560 + 70 * i], [w('leaves its sisters'), 560 + 70 * i], [after(w('leaves its sisters'), 3, 'S23'), -150 + 70 * i]], 955, 60, pop=False) for i in range(3)],
    ollie([[0, OAX], [w('leaves'), OAX], [CL, GX]], [[0, 930], [CL, 930], [BD, GY - GT + 40]], 'ant', [[0, 260], [CL, 260], [BD, 180]],
          [[0, 'neutral'], [BD, 'neutral']]),
    tx('Bites Down and Hangs On', 1380, 300, 64, 'lemon', at=BD),
    bo([[0, 2150], [w('in the morning', dt=-1.4), 2150], [w('in the morning'), 1500]], 960, 'cow', 320, 'happy', at=w('in the morning', dt=-1.4)),
])

w = W('S24')
LG = w('lets go')
scene('S24', [
    P('grass', GX, GY, w=1200, n=40, h=60, tall=GT, tx=0, ident='grass'),
    P('thermo', 300, 560, v=[[0, 0.2], [w('midday heat'), 0.2], [after(w('midday heat'), 1.5, 'S24'), 0.95]]),
    P('sun', 760, 560, k=[[0, 0.05], [w('midday heat'), 0.5]], R=420, at=w('midday', dt=-0.6)),
    ollie(GX, [[0, GY - GT + 40], [LG, GY - GT + 40], [after(LG, 1.6, 'S24'), 940]], 'ant', [[0, 220], [LG, 220], [after(LG, 1.6, 'S24'), 300]],
          [[0, 'neutral'], [w('die'), 'worried'], [LG, 'happy']]),
    bo([[0, 1500], [w('midday heat', dt=-1.0), 1500], [w('midday heat', dt=0.8), 2300]], 960, 'cow', 320, 'happy'),
    *sci('tess', 1560, 'Copenhagen Team', w('In 2023'), expr='happy'),
    P('dots', 1560, 330, n=40, cols=10, gap=30, r=8, color='paper', mark=[[w('tagged'), 0], [after(w('tagged'), 1.5, 'S24'), 40]], at=w('tagged')),
    tx('Several Hundred Ants Tagged', 1520, 210, 52, 'paper', at=w('tagged')),
    tx('Temperature Decides', 1300, 470, 60, 'lemon', at=w('clear link')),
    chip('Univ. of Copenhagen, Behavioral Ecology, 2023', at=w('In 2023')),
])

w = W('S25')
U1, D1, NN, TT = w('Cool evening'), w('Hot day'), w('Night after night'), w('timetable')
TOP, BOT = GY - GT + 40, 940
scene('S25', [
    P('grass', GX, GY, w=1200, n=40, h=60, tall=GT, tx=0, ident='grass'),
    P('dial', 400, 440, r=140, a=[[0, 0], [U1, 180], [D1, 360], [NN, 540], [after(NN, 2.0, 'S25'), 900]], at=0),
    ollie(GX, [[0, BOT], [U1, BOT], [after(U1, 1.5, 'S25'), TOP], [D1, TOP], [after(D1, 1.5, 'S25'), BOT], [NN, BOT], [after(NN, 1.0, 'S25'), TOP], [after(NN, 2.0, 'S25'), BOT], [after(NN, 2.6, 'S25'), BOT], [after(NN, 3.6, 'S25'), TOP]],
          'ant', [[0, 300], [U1, 300], [after(U1, 1.5, 'S25'), 220], [D1, 220], [after(D1, 1.5, 'S25'), 300], [NN, 300], [after(NN, 1.0, 'S25'), 220], [after(NN, 2.0, 'S25'), 300], [after(NN, 2.6, 'S25'), 300], [after(NN, 3.6, 'S25'), 220]],
          'neutral'),
    tx('Cool: Up', 400, 680, 64, 'aqua', at=U1), tx('Hot: Down', 400, 760, 64, 'tangerine', at=D1),
    bo([[0, 2150], [w('grazing animal', dt=-1.0), 2150], [w('grazing animal', dt=0.6), 1240]], 960, 'cow', 320, 'happy', at=w('grazing animal', dt=-1.0)),
    tx('Not a Random Fault', 640, 170, 80, 'paper', at=w('random fault'), until=TT),
    ladder_in('S25', w('random fault', dt=-1.6), [[0, 1], [w('timetable', dt=-0.4), 1], [w('timetable', dt=0.4), 2]], [[0, 1], [w('timetable', dt=-0.4), 1], [w('timetable', dt=0.8), 2]], sfx=[[w('timetable', dt=-0.2), 'reveal', 3]]),
    tx('A Timetable', 640, 170, 96, 'lemon', at=TT),
])

# ======================================================================== 5. Level Three: The Leash
P2 = dict(x=1150, y=830, w=1100, h=270)        # the pond again, a little to the left (no ladder in the way)
M2 = (1560, 190)
CX = 380                                        # Ollie the cricket on the bank


def pond2(**k):
    return P('pond', P2['x'], P2['y'], w=P2['w'], h=P2['h'], rx=M2[0] - P2['x'] - 30, ident='pond2', **k)


def night2():
    return [P('moon', *M2, r=76, ident='moon2'), P('grass', 300, 905, w=620, n=24, h=90, ident='bank2')]


w = W('S26')
scene('S26', [
    *night2(), pond2(),
    ollie(CX, 900, 'cricket', 340, 'happy', at=w('creature inside')),
    tx('The Hairworm', 820, 170, 88, 'paper', at=w('hairworm')),
    P('squiggle', 860, 420, len=[[w('three to four'), 60], [after(w('three to four'), 1.6, 'S26'), 820]], sw=10, color='paper', at=w('A single worm'), ident='worm'),
    tx('3 to 4 Times Longer Than Its Host', 860, 560, 60, 'lemon', at=w('three to four')),
], bg='space')

w = W('S27')
scene('S27', [
    *night2(), pond2(),
    ollie(CX, 900, 'cricket', 340, 'neutral', extra=[xray('worm', k=1, o=[[0, 0], [0.5, 0], [0.62, 1]], side=1)]),
    P('squiggle', [[0, 860], [0.45, 860], [0.6, CX + 230]], [[0, 420], [0.45, 420], [0.6, 640]], len=[[0, 820], [0.45, 820], [0.6, 260]],
      coil=[[0.45, 0], [0.6, 1]], sw=10, color='paper', ident='worm', opacity=[[0.58, 1], [0.64, 0]]),
    ch('kiki', [[0, 2150], [w('Imagine', dt=-1.2), 2150], [w('Imagine', dt=0.6), 1700]], 930, 340, [[0, 'neutral'], [w('rope'), 'shocked'], [w('belly'), 'worried']],
       at=w('Imagine', dt=-1.2)),
    P('rope', 1830, 930, h=[[w('rope'), 0], [after(w('rope'), 1.4, 'S27'), 860]], at=w('rope')),
    tx('3x Your Height', 1150, 330, 72, 'lemon', at=w('three times')),
], bg='space')

w = W('S28')
J = w('jumping into pools')
scene('S28', [
    *night2(), pond2(ripple=[[after(J, 0.6, 'S28'), 0], [after(J, 2.6, 'S28'), 1]], ripX=780 - P2['x'], ripY=20),
    tx('The Adult Worm Lives in Water', 860, 170, 80, 'paper', at=0),
    ollie([[0, CX], [J, CX], [after(J, 0.7, 'S28'), 780]], [[0, 900], [J, 900], [after(J, 0.35, 'S28'), 760], [after(J, 0.7, 'S28'), 900], [after(J, 1.2, 'S28'), 950]],
          'cricket', 340, [[0, 'neutral'], [J, 'neutral']], opacity=[[after(J, 0.75, 'S28'), 1], [after(J, 1.2, 'S28'), 0]],
          sfx=[[after(J, 0.7, 'S28'), 'impact', 3]]),
    P('squiggle', [[0, 800], [w('wriggles out'), 800], [after(w('wriggles out'), 3, 'S28'), 1400]], 860, len=260, sw=9, color='paper',
      at=w('wriggles out'), opacity=[[w('wriggles out'), 0], [after(w('wriggles out'), 0.5, 'S28'), 1]]),
    tx('Pools and Streams', 1300, 560, 60, 'aqua', at=J),
], bg='space')

w = W('S29')
TA = w('Fleur Ponton', dt=-1.6)
scene('S29', [
    ollie(CX + 40, 920, 'cricket', 340, [[0, 'neutral'], [w('thirsty'), 'confused'], [w('myth'), 'happy']]),
    ic('glass', 820, 330, 220, at=w('thirsty')),
    tx('Thirsty?', 820, 520, 72, 'paper', at=w('thirsty')),
    stamp('Myth', 820, 360, at=w('myth'), size=130),
    *sci('tess', [[0, 2150], [TA, 2150], [after(TA, 1.6, 'S29'), 1420]], 'Fleur Ponton', TA, tag_at=w('Fleur Ponton'), expr='happy'),
    ic('lamp', [[0, 2280], [TA, 2280], [after(TA, 1.6, 'S29'), 1600]], 600, 170, at=TA, ident='lamp', pop=False),
    tx('2011: Tested in the Lab', 1420, 200, 64, 'lemon', at=w('In 2011')),
])

w = W('S30')
B1 = w('blind infected')
scene('S30', [
    ic('lamp', 1600, 600, 170, ident='lamp', until=0.1),
    P('arena', 560, 470, w=600, h=360, mode='light', k=[[w('Every single'), 0], [after(w('Every single'), 2.5, 'S30'), 1]], label='Infected: All Go to the Light',
      at=w('Every single', dt=-0.4), until=B1),
    P('arena', 1290, 470, w=600, h=360, mode='wander', label='Healthy: About Half Never Do', at=w('About half')),
    tx('Thirsty Healthy Crickets: No', 1290, 830, 52, 'paper', at=w('Thirsty healthy')),
    P('arena', 560, 470, w=600, h=360, mode='light', blind=True, label='Blind Infected: Ignore It', at=B1),
    chip('Ponton et al., Behavioral Ecology, 2011', at=w('Every single')),
])

w = W('S31')
WA = w('Water.')
scene('S31', [
    *night2(), pond2(shimmer=[[0, 1], [WA, 1], [after(WA, 1, 'S31'), 1.7]]),
    ollie([[0, CX], [w('straight into'), CX], [after(w('straight into'), 1.6, 'S31'), 520]], 900, 'cricket', 340,
          [[0, 'thinking'], [WA, 'amazed']], look=[1, -0.3]),
    tx('Why Light?', 820, 170, 96, 'paper', at=0),
    tx('Water', 1200, 560, 110, 'aqua', at=WA),
    tx('Only Works Near Water', 820, 290, 60, 'lemon', at=w('only seems')),
], bg='space')

w = W('S32')
FD = w('fades')
scene('S32', [
    *night2(), pond2(),
    ollie([[0, 520], [w('climbs out', dt=-0.4), 520], [w('climbs out', dt=1.2), CX]], 900, 'cricket', 340,
          [[0, 'confused'], [FD, 'happy'], [w('months'), 'excited']],
          extra=[dict(t='x008_wet', at='body', o2=[[0, 1], [FD, 1], [after(FD, 2, 'S32'), 0]]), strings(s=0.35, snap=[[FD, 0], [after(FD, 0.6, 'S32'), 1]])],
          sfx=[[FD, 'stretch', 3]]),
    tx("The Cricket Doesn't Always Die", 820, 170, 76, 'paper', at=w("doesn't always")),
    P('tl', 820, 380, w=900, k=[[w('about a day'), 0], [after(w('about a day'), 0.8, 'S32'), 0.15], [w('months'), 0.15], [after(w('months'), 1.4, 'S32'), 1]],
      marks=[dict(x=0.12, label='About 1 Day'), dict(x=0.92, label='Months')], size=48, at=w('about a day')),
], bg='space')

w = W('S33')
LS = w('on a leash')
scene('S33', [
    # the moon drifts left to make room for the ladder
    P('moon', [[0, M2[0]], [w('Remember', dt=-1.2), M2[0]], [w('Remember', dt=0.8), 1200]], M2[1], r=76, ident='moon2'),
    P('grass', 300, 905, w=620, n=24, h=90, ident='bank2'),
    ollie(CX, 900, 'cricket', 340, [[0, 'happy'], [w('the zombies'), 'scared']]),
    tx('Not Destroyed', 760, 200, 80, 'paper', at=0, until=LS),
    ic('leash', 760, 420, 240, at=LS, ident='leash'),
    tx('On a Leash', 760, 600, 88, 'lemon', at=LS),
    ladder_in('S33', w('Remember'), [[0, 2], [LS, 2], [w('Remember', dt=1.8), 2], [w('Remember', dt=2.7), 3]], [[0, 2], [w('Remember', dt=1.8), 2], [w('Remember', dt=3.0), 3]],
              sfx=[[w('Remember', dt=1.8), 'reveal', 3]]),
    tx('Next: the Zombies', 760, 760, 60, 'flamingo', at=w('the zombies')),
], bg='space')

# ======================================================================== 6. Level Four: The Puppet
JUNGLE = P('jungle', 960, 540, ident='jungle')
SX, SG, LY = 1150, 960, 360        # plant stem x, ground, leaf height
UNDER = LY + 290                    # Ollie's feet when he hangs under the leaf


def trail(a, sid, n=5, y=968):
    """Mini ants marching along the forest floor, left to right."""
    return [ic('ant', [[0, -60 - 140 * i], [1, 2100 - 140 * i]], y, 60, pop=False, at=a) for i in range(n)]


w = W('S34')
scene('S34', [
    JUNGLE,
    tx('Ophiocordyceps', 760, 170, 96, 'lemon', at=w('Ophiocordyceps')),
    tx('Infects Carpenter Ants', 760, 280, 60, 'paper', at=w('carpenter ants')),
    *trail(0, 'S34'),
    ollie(700, 930, 'ant', 330, 'happy', at=w('carpenter ants')),
    ch('stella', 1450, 930, 340, [[0, 'happy'], [w('not an animal'), 'proud']], pose=[[0, None], [w("It's a fungus"), 'point']], at=w("It's a fungus", dt=-0.4),
       wear=[dict(t='x008_glass', at='body', dx=125, dy=-10)]),
    dict(t='text', s='A Fungus, Not an Animal', x=1450, y=480, size=46, color='ink', bg='paper', font='body', at=w("It's a fungus"), w=640),
])

w = W('S35')
LV, CB, BT, DI = w('leaves the trail'), w('climbs a plant'), w('bites the main vein'), w('dies there')
scene('S35', [
    JUNGLE,
    *trail(0, 'S35'),
    P('stem', SX, SG, h=SG - LY, at=w('leaves the trail', dt=-0.6)),
    P('leaf', SX + 200, LY, w=480, at=w('leaves the trail', dt=-0.3), ident='leaf'),
    ollie([[0, 700], [LV, 700], [CB, SX - 70]], [[0, 930], [CB, 930], [BT, UNDER]], 'ant', [[0, 330], [CB, 330], [BT, 240]],
          [[0, 'happy'], [LV, 'neutral'], [DI, 'sad']], extra=[strings(s=[[BT, 0], [after(BT, 1.2, 'S35'), 1]], len=900)],
          sfx=[[BT, 'stretch', 3]]),
    dict(t='line', x=SX - 260, y=SG, dx=0, dy=-(SG - UNDER + 30), color='lemon', w=6, secs=1.2, at=w('25')),
    tx('25 cm', SX - 390, 760, 64, 'lemon', at=w('25')),
    tx('Leaves the Trail', 520, 200, 72, 'paper', at=LV, until=BT),
    tx('Bites the Vein Under a Leaf', 520, 200, 72, 'paper', at=BT),
    tx('Dies Still Biting', 520, 300, 60, 'flamingo', at=DI),
])

w = W('S36')
scene('S36', [
    JUNGLE,
    P('stem', SX, SG, h=SG - LY), P('leaf', SX + 200, LY, w=480, ident='leaf'),
    ollie(SX - 70, UNDER, 'ant', 240, 'sad', extra=[strings(s=1, len=900)]),
    P('sun', 760, 600, k=[[0, 0.1], [w('middle of the day'), 0.1], [after(w('middle of the day'), 2.2, 'S36'), 0.5]], R=480, at=0),
    *sci('reggie', 300, 'David Hughes', w('David Hughes', dt=-1.6), tag_at=w('David Hughes')),
    tx('Around Midday', 760, 400, 64, 'lemon', at=w('middle of the day')),
    tx('Best Spot for the Fungus to Grow', 760, 500, 52, 'paper', at=w('best conditions')),
    chip('Hughes et al., BMC Ecology, 2011', at=w('David Hughes')),
])

w = W('S37')
ST = w('a stalk grows')
scene('S37', [
    JUNGLE,
    P('stem', SX, SG, h=SG - LY), P('leaf', SX + 200, LY, w=480, ident='leaf'),
    ollie(SX - 70, UNDER, 'ant', 240, 'sad', opacity=[[0, 1], [ST, 1], [after(ST, 1.5, 'S37'), 0.45]], extra=[strings(s=[[0, 1], [ST, 1], [after(ST, 1, 'S37'), 0]], len=900)]),
    P('stem', SX - 160, UNDER - 170, h=[[ST, 0], [after(ST, 1.5, 'S37'), 200]], rot=-60, at=ST),
    P('spores', SX - 330, UNDER - 250, w=300, h=420, k=[[w('rains spores'), 0], [after(w('rains spores'), 1, 'S37'), 1]], at=w('rains spores')),
    tx('A Few Days Later', 520, 200, 72, 'paper', at=after(0, 1.0, 'S37'), until=w('Scientists')),
    # S36's researcher, sun and captions fade out together instead of the tag cutting
    *[dict(e, until=after(0, 1.2, 'S37')) for e in sci('reggie', 300, 'David Hughes', 0)],
    P('sun', 760, 600, k=0.5, R=480, at=0, until=after(0, 1.2, 'S37')),
    tx('Around Midday', 760, 400, 64, 'lemon', at=0, until=after(0, 1.2, 'S37')),
    tx('Best Spot for the Fungus to Grow', 760, 500, 52, 'paper', at=0, until=after(0, 1.2, 'S37')),
    P('leaf', 520, 520, w=420, stone=1, bites=[[w('bite marks'), 0], [after(w('bite marks'), 1.2, 'S37'), 1]], still=True, at=w('fossil leaf', dt=-0.6)),
    tx('48 Million Years Old', 520, 760, 72, 'lemon', at=w('48 million')),
])

w = W('S38')
scene('S38', [
    JUNGLE,
    ch('kiki', 1600, 930, 360, [[0, 'thinking'], [w('wrong'), 'shocked']], pose=[[0, 'chin'], [w('wrong'), None]], at=w('So surely', dt=-0.5)),
    dict(t='bubble', x=900, y=430, w=560, h=420, tail=1, at=w('So surely')),
    P('xray', 900, 430, mode='fungus', k=1, clear=0, r=150, at=w('inside the ant', dt=0.2)),
    tx('Fungus in the Brain?', 900, 760, 60, 'paper', at=w('inside the ant')),
    stamp('Wrong', 900, 430, at=w('wrong', dt=-0.3), size=140),
])

w = W('S39')
SL = w('sliced')
scene('S39', [
    *sci('reggie', 280, 'Penn State Team', w('In 2017', dt=-0.6), tag_at=w('Penn State')),
    ch('kiki', 1600, 930, 340, [[0, 'shocked'], [w('everywhere'), 'amazed']]),
    P('slices', 900, 520, k=[[SL, 0], [w('3D'), 1]], at=SL, until=w('everywhere')),
    tx('Thousands of Thin Slices', 900, 180, 72, 'paper', at=SL, until=w('everywhere')),
    P('xray', 900, 520, mode='fungus', k=[[w('everywhere'), 0], [w('network'), 1]], clear=0, r=260, at=w('everywhere'), ident='antx'),
    tx('Fungus Everywhere', 900, 180, 80, 'lemon', at=w('everywhere')),
    tx('Muscles of the Legs, Head and Body', 900, 860, 56, 'paper', at=w('muscles')),
    chip('Fredericksen et al., PNAS, 2017', at=w('In 2017')),
])

w = W('S40')
NO = w('Nothing')
scene('S40', [
    P('xray', 900, 520, mode='fungus', k=1, clear=[[NO, 0], [after(NO, 0.8, 'S40'), 1]], r=260, ident='antx', until=w('fungus in ants', dt=-0.3)),
    ch('kiki', [[0, 1600], [w('Exactly how', dt=-2.4), 1600], [w('Exactly how', dt=-0.8), 1250]], 930, 340, [[0, 'thinking'], [NO, 'shocked'], [w('still being'), 'confused']]),
    tx('Inside the Brain?', 900, 180, 80, 'paper', at=0, until=NO),
    tx('Nothing', 900, 180, 110, 'lemon', at=NO, until=w('fungus in ants', dt=-0.3)),
    tx('Around the Brain, Not in It', 900, 860, 60, 'paper', at=w('packed around'), until=w('fungus in ants', dt=-0.3)),
    tx('"A Fungus in Ants\' Clothing"', 760, 480, 84, 'lemon', at=w('fungus in ants')),
    tx('How It Steers: Still Being Worked Out', 760, 640, 52, 'paper', at=w('Exactly how')),
    ladder_in('S40', w('Exactly how', dt=-1.8), [[0, 3], [w('Exactly how'), 3], [w('Exactly how', dt=1.0), 4]], [[0, 3], [w('Exactly how', dt=1.4), 4]],
              sfx=[[w('Exactly how'), 'reveal', 3]]),
])

# ======================================================================== 7. Level Five: The Surgeon
RX = 620                      # Ollie the cockroach
w = W('S41')
WS = w('jewel wasp')
scene('S41', [
    ladder_out('S41', 4, a=w('operates', dt=0.4)),
    tx('Level Five: It Operates', 700, 170, 88, 'paper', at=0),
    P('wasp', [[0, 2100], [WS, 2100], [after(WS, 1.6, 'S41'), 1250]], [[0, 120], [WS, 120], [after(WS, 1.6, 'S41'), 420]], s=1.6, at=WS, ident='wasp'),
    tx('Emerald Jewel Wasp', 1250, 600, 64, 'aqua', at=WS),
    ollie(RX, 930, 'roach', 360, [[0, 'happy'], [w('Sorry'), 'sad']], at=w('cockroach now')),
    tx('Sorry, Ollie', RX, 460, 64, 'flamingo', at=w('Sorry')),
])

w = W('S42')
S1, S2 = w('stings the cockroach'), w('second, precise sting')
WX1, WY1 = RX + 230, 700
scene('S42', [
    P('wasp', [[0, 1250], [S1, 1250], [after(S1, 0.8, 'S42'), WX1], [after(S1, 1.8, 'S42'), WX1], [after(S1, 2.6, 'S42'), 1250], [S2, 1250], [after(S2, 0.8, 'S42'), WX1 - 20], [after(S2, 1.8, 'S42'), WX1 - 20], [after(S2, 2.6, 'S42'), 1250]],
      [[0, 420], [S1, 420], [after(S1, 0.8, 'S42'), WY1], [after(S1, 1.8, 'S42'), WY1], [after(S1, 2.6, 'S42'), 420], [S2, 420], [after(S2, 0.8, 'S42'), 560], [after(S2, 1.8, 'S42'), 560], [after(S2, 2.6, 'S42'), 420]],
      s=1.6, ident='wasp', sfx=[[after(S1, 0.8, 'S42'), 'zap', 3], [after(S2, 0.8, 'S42'), 'zap', 3]]),
    ollie(RX, 930, 'roach', 360, [[0, 'sad'], [after(S1, 0.8, 'S42'), 'shocked'], [w('front legs'), 'worried'], [after(S2, 0.8, 'S42'), 'shocked'], [after(S2, 2.0, 'S42'), 'neutral']]),
    P('target', RX + 70, 780, n=1, at=after(S1, 0.8, 'S42'), pulse=[[after(S1, 0.8, 'S42'), 1], [S2, 0.3]]),
    tx('1: Body', RX + 350, 860, 56, 'red', at=after(S1, 0.8, 'S42')),
    tx('Front Legs Stop', 1300, 300, 64, 'paper', at=w('front legs')),
    P('target', RX + 30, 650, n=2, at=after(S2, 0.8, 'S42')),
    tx('2: Into the Brain', RX + 420, 640, 56, 'red', at=after(S2, 0.8, 'S42')),
])

w = W('S43')
scene('S43', [
    P('wasp', 1250, 420, s=1.6, ident='wasp'),
    dict(t='sign', x=1500, y=960, s='EXIT', color='aqua', w=300, h=120, size=56, pole=240, at=w('no longer wants', dt=-0.6)),
    ollie([[0, RX], [w('walk perfectly'), RX], [after(w('walk perfectly'), 1.2, 'S43'), RX + 260], [after(w('walk perfectly'), 2.4, 'S43'), RX]], 930, 'roach', 360,
          [[0, 'neutral']]),
    tx('Not Paralysed', 700, 170, 80, 'paper', at=0, until=w('walk perfectly')),
    tx('Walks Perfectly Well', 700, 170, 80, 'paper', at=w('walk perfectly'), until=w('no longer')),
    tx('No Urge to Escape', 700, 170, 88, 'lemon', at=w('no longer')),
])

w = W('S44')
LD = w('leads it')
BUX = 1450
scene('S44', [
    P('burrow', BUX, 965, at=w('burrow', dt=-0.8), ident='burrow'),
    P('wasp', [[0, 1250], [LD, 1250], [after(LD, 0.8, 'S44'), RX + 300], [w('like a dog'), RX + 300], [after(w('like a dog'), 2.6, 'S44'), BUX - 360]],
      [[0, 420], [LD, 420], [after(LD, 0.8, 'S44'), 620]], s=1.6, fx=[[0, 1], [LD, 1], [after(LD, 0.6, 'S44'), -1]], ident='wasp'),
    ollie([[0, RX], [w('like a dog'), RX], [after(w('like a dog'), 2.6, 'S44'), BUX - 560]], 930, 'roach', 360, 'neutral',
          extra=[dict(t='x008_icon', at='head', k='leash', s=[[w('Remember that'), 0.01], [after(w('Remember that'), 0.6, 'S44'), 110]], dx=110, dy=-90, pop=False)]),
    tx('Like a Dog on a Leash', 760, 170, 80, 'paper', at=w('like a dog')),
    ic('leash', [[0, 1800], [w('Remember that'), 1800], [after(w('Remember that'), 1.0, 'S44'), RX + 120]], [[0, 140], [w('Remember that'), 140], [after(w('Remember that'), 1.0, 'S44'), 600]],
       200, at=w('Remember that'), opacity=[[after(w('Remember that'), 0.9, 'S44'), 1], [after(w('Remember that'), 1.1, 'S44'), 0]], pop=False),
    tx("This Time It's Real", 760, 280, 72, 'lemon', at=w('This time')),
])

w = W('S45')
GI = w('Inside')
scene('S45', [
    P('burrow', BUX, 965, k=[[w('seals'), 0], [after(w('seals'), 1.4, 'S45'), 1]], ident='burrow', sfx=[[after(w('seals'), 1.4, 'S45'), 'impact', 2]]),
    P('wasp', [[0, BUX - 360], [GI, BUX - 360], [after(GI, 1.4, 'S45'), BUX]], [[0, 620], [GI, 620], [after(GI, 1.4, 'S45'), 880]], s=1.6, flip=True, ident='wasp',
      opacity=[[after(GI, 1.1, 'S45'), 1], [after(GI, 1.4, 'S45'), 0]]),
    ollie([[0, BUX - 560], [GI, BUX - 560], [after(GI, 1.6, 'S45'), BUX - 60]], 930, 'roach', [[0, 360], [GI, 360], [after(GI, 1.6, 'S45'), 260]], 'neutral',
          opacity=[[after(GI, 1.3, 'S45'), 1], [after(GI, 1.6, 'S45'), 0]]),
    tx('An Egg, a Sealed Door', 700, 170, 80, 'paper', at=w('lays an egg')),
    tx("The Roach Doesn't Fight Back", 700, 300, 64, 'lemon', at=w("doesn't fight")),
    tx('A Larva Hatches Inside', 700, 420, 56, 'paper', at=w('larva hatches')),
    dict(t='circle', x=BUX, y=900, r=[[w('larva hatches'), 6], [after(w('larva hatches'), 1.2, 'S45'), 22]], fill='lemon', o=0.8, at=w('larva hatches')),
])

w = W('S46')
scene('S46', [
    *sci('reggie', 250, 'Ram Gal', w('Ram Gal', dt=-1.4), tag_at=w('Ram Gal')),
    *sci('tess', 1650, 'Frederic Libersat', w('Libersat', dt=-1.4), tag_at=w('Libersat'), expr='happy'),
    P('line', 950, 520, w=1000, h=440, ylabel='Push Needed to Make It Move',
      pts=[[0, 0.1, '1x', 'Before'], [0.12, 0.5, '5x', '1 h'], [0.3, 1, '10x', '4 h'], [1, 0.1, 'Normal', '3 Days']],
      f=[[w('One hour'), 0], [w('five times'), 0.27], [w('four hours'), 0.27], [w('ten times'), 0.5], [w('three days'), 0.5], [after(w('three days'), 1.4, 'S46'), 1]],
      at=w('One hour', dt=-0.5)),
    tx('How Hard to Get It Moving?', 950, 140, 72, 'paper', at=w('measured')),
    chip('Gal & Libersat, Current Biology, 2008', at=w('Ram Gal')),
])

w = W('S47')
NM = w('No magic')
scene('S47', [
    dict(t='circle', x=700, y=520, r=290, fill='grid', stroke='paper', w=5, at=0),
    P('dial', 700, 560, mode='go', v=[[0, 0.9], [w('dampens'), 0.9], [after(w('dampens'), 2, 'S47'), 0.15]], label='Urge to Move', r=190, at=0),
    tx('Venom Dampens Brain Chemicals', 700, 150, 72, 'paper', at=w('dampens'), until=NM),
    tx('No Magic', 700, 150, 88, 'lemon', at=NM, until=w('Just the right')),
    ladder_in('S47', w('Just the right', dt=-1.6), [[0, 4], [w('right moment'), 4], [w('right moment', dt=0.9), 5]], [[0, 4], [w('right moment', dt=1.3), 5]],
              sfx=[[w('right moment'), 'reveal', 3]]),
    ch('stella', 1250, 930, 340, [[0, 'happy'], [w('right moment'), 'proud']], pose=[[0, None], [w('right moment'), 'point']], at=w('Just the right', dt=-0.5)),
    tx('Right Chemical, Right Spot, Right Moment', 700, 150, 64, 'lemon', at=w('Just the right')),
])

# ======================================================================== 8. Level Six: One Gene
w = W('S48')
A1, A2, A3 = w('Smaller than a wasp'), w('Smaller than a worm'), w('single cell')


def shrink(e, a, b):
    """Shown big at a, shrinks away towards the centre by b."""
    return dict(e, at=a, scale=[[a, 1], [b, 0.15]], opacity=[[after(b, -0.3, 'S48'), 1], [b, 0]])


scene('S48', [
    tx("Let's Go Smaller", 960, 170, 96, 'paper', at=0),
    shrink(P('wasp', 960, 560, s=2.6), A1, A2),
    shrink(P('squiggle', 960, 560, len=700, sw=16, color='paper'), A2, A3),
    shrink(dict(t='circle', x=960, y=560, r=230, fill='grape', stroke='paper', w=6), A3, after(A3, 1.6, 'S48')),
    ic('virus', 960, 560, [[after(A3, 0.6, 'S48'), 60], [after(A3, 1.4, 'S48'), 260]], at=after(A3, 0.6, 'S48'), ident='virus'),
    tx('Smaller Than a Cell', 960, 880, 64, 'lemon', at=A3),
])

TX, TG, TH = 1180, 1000, 720          # the tree
w = W('S49')
LQ = w('turned to liquid')
scene('S49', [
    ic('virus', 380, 320, 160, ident='virus'),
    tx('A Virus', 380, 460, 56, 'lemon', at=0, until=w('tops of trees')),
    P('tree', TX, TG, h=TH, at=w('caterpillars climbed', dt=-0.8), ident='tree'),
    ollie(TX - 20, [[0, 1000], [w('caterpillars climbed'), 1000], [w('died there'), TG - TH + 120]], 'caterpillar', [[0, 260], [w('died there'), 200]],
          [[0, 'neutral'], [w('died'), 'sad']], at=w('sick caterpillars'), entrance='peek', opacity=[[LQ, 1], [after(LQ, 1.4, 'S49'), 0]]),
    *[dict(t='circle', x=TX - 60 + 50 * i, y=[[after(LQ, 0.6 + 0.3 * i, 'S49'), TG - TH + 160], [after(LQ, 2.4 + 0.3 * i, 'S49'), TG - TH + 520]], r=12, fill='aqua',
           at=after(LQ, 0.6 + 0.3 * i, 'S49'), opacity=[[after(LQ, 1.8 + 0.3 * i, 'S49'), 1], [after(LQ, 2.4 + 0.3 * i, 'S49'), 0]]) for i in range(3)],
    tx('Wipfelkrankheit', 560, 500, 84, 'paper', at=w('In German')),
    tx('"Tree-Top Disease"', 560, 610, 64, 'lemon', at=w('tree-top disease')),
    tx('100+ Years Ago', 560, 200, 72, 'paper', at=w('More than')),
])

w = W('S50')
OG, SW = w('one gene'), w('switches off')
scene('S50', [
    P('tree', TX, TG, h=TH, ident='tree'),
    ollie(TX - 20, [[0, TG - 200], [SW, TG - 200], [w('keeps climbing'), TG - TH + 120]], 'caterpillar', 220, [[0, 'happy'], [w('keeps eating'), 'excited']],
          at=w('The cause', dt=0.2), entrance='peek'),
    ic('virus', 380, 320, 160, ident='virus'),
    *sci('tess', 300, 'Kelli Hoover', w('Kelli Hoover', dt=-1.6), tag_at=w('Kelli Hoover'), expr='happy'),
    tx('2011', 700, 170, 72, 'paper', at=w('in 2011')),
    P('genes', 680, 470, n=7, hi=3, glow=[[OG, 0], [after(OG, 0.8, 'S50'), 1]], at=w('one gene', dt=-0.6), ident='genes'),
    tx('1 Gene', 680, 300, 72, 'lemon', at=OG),
    P('switch', 680, 720, on=[[SW, 1], [after(SW, 0.6, 'S50'), 0]], label='Moulting Hormone', at=SW, sfx=[[after(SW, 0.3, 'S50'), 'tick', 3]]),
    chip('Hoover et al., Science, 2011', at=w('Kelli Hoover')),
])

w = W('S51')
RM, PB = w('removed that one gene'), w('put the gene back')
scene('S51', [
    P('genes', 960, 280, n=7, hi=3, glow=1, out=[[RM, 0], [after(RM, 0.8, 'S51'), 1], [PB, 1], [after(PB, 0.8, 'S51'), 0]], ident='genes'),
    P('jar', 620, 900, pos=0, still=True, scale=1.3, label='Gene Removed: Dies at the Bottom', at=RM),
    P('jar', 1300, 900, scale=1.3, pos=[[PB, 0], [after(PB, 2.2, 'S51'), 0.95]], label='Gene Back: Climbs Again', at=PB),
    tx('Still Died, but Not at the Top', 960, 420, 60, 'paper', at=w('still died'), until=PB),
])

w = W('S52')
ML = w('melts')
scene('S52', [
    P('tree', TX - 80, TG, h=TH, ident='tree2', at=0),
    ollie(TX - 100, TG - TH + 120, 'caterpillar', 200, 'sad', entrance='peek', at=0, opacity=[[ML, 1], [after(ML, 1.4, 'S52'), 0]]),
    *[ic('virus', TX - 160 + 60 * i, [[after(ML, 0.5 + 0.25 * i, 'S52'), TG - TH + 140], [after(ML, 3 + 0.25 * i, 'S52'), TG - TH + 470]], 40,
         at=after(ML, 0.5 + 0.25 * i, 'S52'), pop=False) for i in range(4)],
    tx('No Brain. Not Even a Cell.', 480, 170, 64, 'paper', at=w('no brain')),
    tx('One Gene Changes Behaviour', 480, 270, 56, 'lemon', at=w('with one gene')),
    ladder_in('S52', w('A virus has', dt=-0.8), [[0, 5], [w('with one gene'), 5], [w('with one gene', dt=1.2), 6]], [[0, 5], [w('with one gene', dt=1.6), 6]],
              sfx=[[w('with one gene', dt=1.2), 'reveal', 3]]),
])

# ======================================================================== 9. The Cat Parasite
w = W('S53')
scene('S53', [
    ladder_out('S53', 6, a=w('Small brains', dt=-0.4)),
    tx('So Far: Insects and Fish', 760, 170, 80, 'paper', at=0),
    tx('Small Brains', 760, 280, 64, 'aqua', at=w('Small brains')),
    ch('kiki', 760, 930, 380, [[0, 'happy'], [w('big brain'), 'proud'], [w('mammals'), 'excited']], pose=[[0, None], [w('big brain'), 'chin']],
       at=w('Surely', dt=-0.4)),
    tx('Mammals', 1350, 520, 96, 'lemon', at=w('mammals')),
])

w = W('S54')
BCX = 1450
scene('S54', [
    ic('crescent', 520, 360, 220, at=0, ident='toxo'),
    tx('Toxoplasma gondii', 520, 560, 72, 'lemon', at=w('Toxoplasma')),
    tx('A Single-Celled Parasite', 520, 650, 52, 'paper', at=w('single-celled')),
    *[ic(k, 240 + 190 * i, 850, 140, at=w('warm-blooded', dt=0.25 * i), until=w('only complete')) for i, k in enumerate(['rat', 'cow', 'bird', 'human'])],
    tx('Almost Any Warm-Blooded Animal', 520, 960, 44, 'paper', at=w('warm-blooded'), until=w('only complete')),
    bo(BCX, 930, 'cat', 360, [[0, 'happy'], [w('cats'), 'excited']], at=w('one family', dt=0.4)),
    tx('Only in Cats', BCX, 220, 84, 'lemon', at=w('cats')),
    *[ic(k, 980 + 200 * i, 860, 140, at=w('wild relatives', dt=0.25 * i)) for i, k in enumerate(['lion', 'leopard', 'tiger'])],
    chip('CDC', at=w('Toxoplasma')),
])

w = W('S55')
scene('S55', [
    ic('crescent', 520, 360, 220, ident='toxo', until=w('waiting room')),
    bo(BCX, 930, 'cat', 360, 'happy'),
    ollie(560, 930, 'rat', 360, [[0, 'happy'], [w('waits for a cat'), 'neutral']], at=w('a rat is', dt=0.4),
          extra=[xray('chair', k=1, o=[[0, 0], [w('waiting room'), 0], [after(w('waiting room'), 0.6, 'S55'), 1]], side=1)]),
    tx('A Waiting Room', 960, 170, 96, 'paper', at=w('waiting room')),
    tx('Tiny Cysts: Muscles and Brain', 960, 290, 56, 'lemon', at=w('tiny cysts')),
])

w = W('S56')
EX, EY, EW, EH = 1100, 540, 900, 560          # the enclosure
IA = w('imprudent attraction')
scene('S56', [
    *sci('reggie', 260, 'Manuel Berdoy', w('Manuel Berdoy', dt=-1.6), tag_at=w('Manuel Berdoy')),
    dict(t='rect', x=EX, y=EY, w=EW, h=EH, rx=40, fill='grid', stroke='paper', sw=5, at=w('gave rats')),
    dict(t='line', x=EX, y=EY - EH / 2, dx=0, dy=EH, color='paper', w=3, dashed=True, at=w('gave rats')),
    dict(t='line', x=EX - EW / 2, y=EY, dx=EW, dy=0, color='paper', w=3, dashed=True, at=w('gave rats')),
    ic('smell', EX + 230, EY - 190, 100, at=w('different smells')), ic('cat', EX + 230, EY - 90, 130, at=w('different smells')),
    tx('Cat Smell', EX + 230, EY - 20, 40, 'flamingo', at=w('different smells')),
    ic('smell', EX - 230, EY + 70, 100, at=w('different smells', dt=0.3)), ic('rat', EX - 230, EY + 170, 110, at=w('different smells', dt=0.3)),
    ic('rat', [[0, EX - 300], [w('Healthy rats'), EX - 300], [after(w('Healthy rats'), 1.5, 'S56'), EX - 130]], [[0, EY - 150], [w('Healthy rats'), EY - 150], [after(w('Healthy rats'), 1.5, 'S56'), EY + 150]],
       120, at=w('Healthy rats', dt=-0.4), label='Healthy', lsize=34),
    ollie([[0, EX - 200], [IA, EX - 200], [after(IA, 1.8, 'S56'), EX + 150]], [[0, EY + 250], [IA, EY + 250], [after(IA, 1.8, 'S56'), EY - 10]], 'rat', 220,
          [[0, 'neutral'], [IA, 'love'], [w('seemed normal'), 'happy']], at=w('In infected rats', dt=-0.4), entrance='none'),
    tx('"An Imprudent Attraction"', EX, 140, 64, 'lemon', at=IA, until=w('called their paper')),
    tx('"Fatal Attraction"', EX, 140, 96, 'red', at=w('Fatal attraction'), enter='stamp'),
    chip('Berdoy et al., Proc. R. Soc. B, 2000', at=w('Manuel Berdoy')),
])

# ======================================================================== 10. Bigger Brains
w = W('S57')
FY2 = 820
scene('S57', [
    P('pin', 300, 300, w=420, label='Gabon', size=60, at=0, ident='pin'),
    tx('Bigger, Smarter Animals?', 1060, 150, 80, 'paper', at=0),
    P('fence', 1100, FY2, w=1300, k=[[w('dabbed'), 0], [w('around the'), 4]],
      smells=[dict(k='leopard', x=-480), dict(k='lion', x=-160), dict(k='tiger', x=160), dict(k='human', x=480)], at=w('dabbed', dt=-0.5)),
    # healthy chimps back away from the leopard smell (left end of the fence), the infected one walks towards it
    ic('chimp', [[0, 1420], [w('Healthy chimps'), 1420], [after(w('Healthy chimps'), 1.4, 'S57'), 1760]], 950, 170, at=w('Healthy chimps', dt=-0.5), label='Healthy', lsize=38),
    ollie([[0, 1250], [w('Infected chimps'), 1250], [after(w('Infected chimps'), 1.6, 'S57'), 760]], 1000, 'chimp', 300,
          [[0, 'neutral'], [w('lost that aversion'), 'love']], at=w('Infected chimps', dt=-0.6)),
    tx('Leopard Smell: Drawn In', 840, 300, 52, 'lemon', at=w('lost that aversion')),
    tx('Lion, Tiger, Human: No Change', 1320, 430, 52, 'paper', at=w('only for leopards')),
    chip('Poirotte et al., Current Biology, 2016', at=w('In 2016')),
])

w = W('S58')
scene('S58', [
    P('pin', 300, 300, w=420, label='Gabon', size=60, ident='pin'),
    P('dots', 960, 520, n=33, cols=11, gap=70, r=24, color='paper', mark=[[w('9 of the 33'), 0], [after(w('9 of the 33'), 1.4, 'S58'), 9]], markColor='flamingo', at=0),
    tx('9 of 33 Chimps Infected', 960, 200, 80, 'flamingo', at=w('9 of the 33')),
    tx('Small Study', 960, 800, 64, 'paper', at=w('small study')),
    dict(t='text', s='A Link, Not Proof', x=960, y=900, size=56, color='ink', bg='lemon', font='body', at=w('link, not proof'), w=700),
])

w = W('S59')
HX, LX = 640, 1450
CL2 = w('closer to lions')
scene('S59', [
    P('pin', 300, 300, w=420, label='Maasai Mara, Kenya', size=50, ident='pin_kenya', at=after(0, 0.7, 'S59')),
    tx('Wild Hyenas, Followed 30+ Years', 1060, 150, 68, 'paper', at=0),
    bo(LX, 930, 'lion', 340, 'happy', at=w('2021 study', dt=-0.5)),
    ollie([[0, HX], [CL2, HX], [after(CL2, 1.8, 'S59'), 1050]], 930, 'hyena', 280, [[0, 'happy'], [CL2, 'love']], at=w('hyena cubs', dt=-0.8)),
    tx('Infected Cubs Went Closer', 960, 270, 56, 'lemon', at=CL2),
    P('dots', 960, 440, n=11, cols=11, gap=64, r=20, color='paper', mark=[[w('every death'), 0], [after(w('every death'), 2, 'S59'), 11]], markColor='red', at=w('11 hyenas')),
    tx('11 Hyenas Infected as Cubs: Every Known Death, a Lion', 960, 540, 44, 'paper', at=w('every death')),
    chip('Gering et al., Nature Communications, 2021', at=w('2021 study')),
])

w = W('S60')
scene('S60', [
    P('dots', 960, 440, n=11, cols=11, gap=64, r=20, color='paper', mark=11, markColor='red'),
    bo(LX, 930, 'lion', 340, 'happy'),
    ollie(1050, 930, 'hyena', 280, 'neutral'),
    ch('reggie', [[0, -200], [0.12, -200], [0.4, 300]], 930, 360, [[0, 'neutral'], [w('does not prove'), 'proud']], at=0.12, entrance='none'),
    dict(t='sign', x=[[0, -60], [0.12, -60], [0.4, 440]], y=960, s='Link, Not Proof', color='cobalt', w=420, h=110, size=46, pole=260, at=0.12),
    tx('Groups Were Small', 960, 200, 72, 'paper', at=w('groups were small')),
])

w = W('S61')
WX0 = 700
LV2 = w('leaving their family pack')
scene('S61', [
    P('pin', 300, 300, w=420, label='Yellowstone', size=56, ident='pin_ys', at=after(0, 0.7, 'S61')),
    tx('26 Years of Wolf Records', 1060, 150, 72, 'paper', at=0),
    *[ic('wolf', WX0 - 220 + 150 * i, 950, 130, at=w('wolf records', dt=0.2 * i), until=w('cougars')) for i in range(3)],
    ollie([[0, WX0 + 200], [LV2, WX0 + 200], [after(LV2, 2.0, 'S61'), 1200]], 930, 'wolf', 300,
          [[0, 'neutral'], [LV2, 'happy'], [w('very uncertain'), 'confused']], at=w('Infected wolves', dt=-0.6),
          extra=[dict(t='x008_crown', at='head', dy=-34, wob=1, scale=[[w('pack leaders'), 0.01], [after(w('pack leaders'), 0.6, 'S61'), 1.0]])],
          opacity=[[w('cougars'), 1], [after(w('cougars'), 0.6, 'S61'), 0]]),
    tx('About 11x the Odds of Leaving the Pack', 1060, 270, 52, 'lemon', at=w('11 times')),
    tx('Leaders? Very Uncertain', 1300, 470, 52, 'paper', at=w('very uncertain'), until=w('cougars')),
    P('ranges', 960, 620, k=[[after(w('cougars'), 0.5, 'S61'), 0], [after(w('cougars'), 2.0, 'S61'), 1]], at=after(w('cougars'), 0.5, 'S61')),
    bo(1600, 930, 'cougar', 280, 'happy', at=w('cougars', dt=0.2)),
    chip('Meyer et al., Communications Biology, 2022', at=w('2022 study')),
])

w = W('S62')
KINDS = [('fish', 'Fish'), ('ant', 'Ant'), ('rat', 'Rat'), ('chimp', 'Chimp'), ('wolf', 'Wolf')]
scene('S62', [
    tx('Notice the Pattern', 960, 160, 88, 'paper', at=0),
    *[dict(t='line', x=360 + 300 * i, y=250, dx=0, dy=300, color='paper', w=max(1.5, 9 - 2 * i), dashed=i >= 3, secs=1.0,
           at=w('bigger the brain', dt=0.3 * i)) for i in range(5)],
    *[ic(k, 360 + 300 * i, 620, 150 + 20 * i, label=lab, lsize=36, at=w('bigger the brain', dt=0.3 * i - 0.6)) for i, (k, lab) in enumerate(KINDS)],
    tx('Bigger Brain: Subtler Effect', 960, 840, 64, 'lemon', at=w('subtler')),
    dict(t='chips', x=960, y=950, items=['Messier Evidence', 'More Careful Words'], gap=560, size=40, color='paper',
         on=[[w('messier'), 0], [w('messier', dt=0.6), 1], [w('more careful'), 1], [w('more careful', dt=0.6), 2]], at=w('messier', dt=-0.2)),
])

# ======================================================================== 11. Is It Steering You?
w = W('S63')
scene('S63', [
    P('spot', 960, 940, w=420, at=0, ident='spot'),
    tx('The Biggest Brain on This List', 960, 170, 84, 'paper', at=w('biggest brain')),
    ch('kiki', [[0, -250], [w('Kiki is playing', dt=-1.6), -250], [w('Kiki is playing'), 960]], 930, 380, [[0, 'happy'], [w('playing you'), 'shocked']],
       pose=[[0, None], [w('playing you', dt=0.3), 'point']], at=w('Kiki is playing', dt=-1.6), entrance='none'),
    tx('You', 960, 420, 96, 'lemon', at=w('playing you')),
])

w = W('S64')
US = w('In the United States')
scene('S64', [
    P('spot', 960, 940, w=420, ident='spot'),
    ch('kiki', 960, 930, 380, [[0, 'neutral'], [w('undercooked'), 'worried'], [w('Most never'), 'happy']]),
    ic('steak', 480, 470, 170, label='Undercooked Meat', at=w('undercooked meat'), until=US),
    ic('apple', 760, 300, 170, label='Unwashed Fruit and Veg', at=w('unwashed fruit'), until=US),
    ic('soil', 1160, 300, 170, label='Soil', at=w('or soil'), until=US),
    ic('litter', 1440, 470, 170, label='Cat Litter', at=w('cat litter'), until=US),
    dict(t='counter', **{'from': 0}, to=40, x=960, y=260, suffix=' Million+', size=110, at=w('more than 40', dt=-0.4), secs=1.8, color='lemon'),
    tx('Infected in the US (CDC Estimate)', 960, 380, 52, 'paper', at=w('more than 40')),
    tx('Most Never Have Symptoms', 960, 470, 64, 'aqua', at=w('Most never')),
    *sci('tess', 1600, 'Data', w('CDC estimates', dt=-1.4), tag_at=w('CDC estimates'), expr='happy'),
    chip('CDC', at=w('CDC estimates')),
])

w = W('S65')
scene('S65', [
    dict(t='circle', x=700, y=580, r=400, fill='grid', stroke='lemon', w=7, o=0.6, at=0),
    P('dots', 700, 580, n=100, cols=10, gap=62, r=21, kind='people', badge=[[w('one in four'), 0], [after(w('one in four'), 2.4, 'S65'), 26]], at=0),
    tx('Worldwide: About 1 in 4', 1420, 260, 72, 'lemon', at=w('one in four')),
    badge(1420, 340, at=w('one in four', dt=0.4)),
    tx('Varies Hugely', 1420, 480, 64, 'paper', at=w('varies hugely')),
    P('dots', 1270, 680, n=20, cols=5, gap=34, r=11, kind='people', badge=[[w('almost nobody'), 0], [w('almost nobody', dt=0.6), 1]], at=w('almost nobody', dt=-0.3)),
    P('dots', 1570, 680, n=20, cols=5, gap=34, r=11, kind='people', badge=[[w('most people'), 0], [w('most people', dt=1.4), 15]], at=w('most people', dt=-0.3)),
    tx('Some Places', 1270, 820, 40, 'paper', at=w('almost nobody')), tx('Others', 1570, 820, 40, 'paper', at=w('most people')),
    chip('Molan et al., 2019 (review)', at=w('2019 review')),
])

w = W('S66')
IN18 = w('In 2018')
scene('S66', [
    tx('Does It Change Us?', 960, 160, 88, 'paper', at=0, until=IN18),
    tx('"Toxoplasma Makes People Reckless"', 960, 330, 64, 'paper', at=w('popular myth'), until=IN18),
    dict(stamp('Myth', 960, 480, at=w('myth', dt=0.1), size=140), until=IN18),
    ch('kiki', 1600, 930, 360, [[0, 'thinking'], [w('myth'), 'confused'], [w('business'), 'shocked']], entrance='walk'),
    tx('Some Studies Found Links', 960, 680, 56, 'lemon', at=w('Some studies'), until=IN18),
    tx('1,300 Students', 760, 160, 80, 'paper', at=IN18),
    P('bars', 760, 720, vals=[1, 1.4], fmt=['1x', 'About 1.4x'], labels=['Not Infected', 'Infected'], colors=['paper', 'lemon'], h=320, bw=170, gap=140,
      f=[[w('infected students'), 0], [after(w('infected students'), 1.6, 'S66'), 1]], at=IN18),
    tx('Studying Business', 760, 260, 64, 'lemon', at=w('business')),
    chip('Johnson et al., Proc. R. Soc. B, 2018', at=IN18),
])

w = W('S67')
CO = w('correlation')
scene('S67', [
    P('bars', 760, 720, vals=[1, 1.4], fmt=['1x', 'About 1.4x'], labels=['Not Infected', 'Infected'], colors=['paper', 'lemon'], h=320, bw=170, gap=140,
      until=w('People who')),
    ch('kiki', 1600, 930, 360, [[0, 'shocked'], [w('not proof'), 'happy']],
       wear=[strings(s=[[0, 0], [CO, 0], [after(CO, 0.7, 'S67'), 0.7]], snap=[[w('not proof'), 0], [after(w('not proof'), 0.6, 'S67'), 1]])],
       sfx=[[after(w('not proof'), 0.1, 'S67'), 'stretch', 3]]),
    tx('Correlation, Not Proof', 760, 170, 88, 'lemon', at=CO),
    ic('steak', 760, 600, 200, at=w('People who'), label='Risk-Takers May Eat More Undercooked Meat', lsize=40),
])

w = W('S68')
scene('S68', [
    P('pin', 330, 320, w=440, label='New Zealand', size=56, at=0),
    tx('The Dunedin Study', 960, 160, 88, 'paper', at=w('Dunedin')),
    tx('800+ People, Followed Since Birth', 960, 260, 52, 'paper', at=w('followed since birth')),
    dict(t='flip', x=960, y=560, s=320, color='aqua', head='Toxoplasma Link?', pages=[[0, '800+'], [w('little evidence'), 'Little']], at=w('checked over')),
    tx('Little Evidence', 960, 800, 80, 'lemon', at=w('little evidence')),
    tx('Mental Illness, Self-Control, Personality, Thinking', 960, 890, 40, 'paper', at=w('mental illness')),
    *sci('reggie', 1560, 'Dunedin Team', w('scientists checked', dt=-1.2), tag_at=w('Dunedin')),
    chip('Sugden et al., PLOS ONE, 2016', at=w('Dunedin')),
])

w = W('S69')
scene('S69', [
    tx('The Honest Answer', 960, 150, 88, 'paper', at=0),
    dict(t='rect', x=760, y=440, w=1100, h=260, rx=40, fill='grid', stroke='aqua', sw=6, at=w('dangerous')),
    tx('Real Risk: Pregnancy,\nWeak Immune System', 760, 440, 60, 'paper', at=w('dangerous')),
    tx('Well Established', 760, 620, 56, 'aqua', at=w('well established')),
    tx('Secretly Steering Millions?', 760, 760, 64, 'paper', at=w('secretly steering')),
    stamp('Not Shown', 760, 880, at=w('The evidence', dt=0.2), size=96, color='lemon'),
    ch('kiki', 1600, 930, 380, [[0, 'worried'], [w('well established'), 'thinking'], [w("doesn't show"), 'happy']], entrance='walk'),
])

w = W('S70')
scene('S70', [
    ch('kiki', 960, 930, 400, [[0, 'happy'], [w('Probably'), 'confused'], [w('Probably', dt=0.6), 'happy']]),
    tx('You Are Almost Certainly Not a Zombie', 960, 200, 76, 'paper', at=0),
    tx('Probably.', 960, 320, 80, 'lemon', at=w('Probably')),
])

# ======================================================================== 12. Who Is Really in Control?
w = W('S71')
ROLES = [('fish', 'A Fish That Flashes', 'A fish'), ('ant', 'An Ant on a Timetable', 'An ant on'), ('cricket', 'A Cricket on a Leash', 'A cricket'),
         ('ant', "A Fungus's Ant", 'An ant whose'), ('roach', 'A Roach on a Leash', 'A roach'), ('caterpillar', 'A Caterpillar, One Gene', 'A caterpillar')]
scene('S71', [
    ladder(6, 6),
    *[ollie((260, 660, 1060, 260, 660, 1060)[i], (480, 480, 480, 920, 920, 920)[i], k, 230, 'neutral', at=w(cue_), entrance='peek',
            extra=[strings(s=0.3 + 0.12 * i, len=700 if i < 3 else 260)]) for i, (k, _, cue_) in enumerate(ROLES)],
    *[tx(lab, (260, 660, 1060, 260, 660, 1060)[i], (530, 530, 530, 970, 970, 970)[i], 36, 'lemon', at=w(cue_, dt=0.3)) for i, (k, lab, cue_) in enumerate(ROLES)],
])

w = W('S72')
scene('S72', [
    tx('No Plan. No Thinking.', 960, 170, 88, 'paper', at=0),
    # act out "no plan" and "no thinking": a map and an empty thought bubble get crossed out
    ic('map', 700, 500, 220, at=w('a plan', dt=-0.4), until=w('Over millions', dt=-0.3)),
    dict(t='strike', x=700, y=500, s=230, at=w('a plan', dt=0.3), until=w('Over millions', dt=-0.3), sfx=[[w('a plan', dt=0.3), 'tick', 3]]),
    dict(t='bubble', x=1220, y=500, w=320, h=230, tail=-1, at=w('thinking', dt=-0.5), until=w('Over millions', dt=-0.3)),
    dict(t='strike', x=1220, y=500, s=230, at=w('thinking', dt=0.3), until=w('Over millions', dt=-0.3)),
    P('tl', 960, 820, w=1500, k=[[w('Over millions'), 0], [w('more offspring'), 1]], marks=[dict(x=0.02, label='Millions of Years Ago'), dict(x=0.98, label='Today')], size=40, at=w('Over millions', dt=-0.3)),
    *[P('squiggle', 260 + 200 * (i % 8), 420 + 170 * (i // 8), len=150, sw=7, seed=i * 1.7, color='paper', rot0=-20 + 40 * ((i * 7) % 5) / 4,
        glow=([[w('more offspring'), 0], [w('more offspring', dt=0.8), 1]] if i in (2, 9, 13) else 0),
        opacity=([[w('more offspring'), 1], [w('more offspring', dt=1.2), 1 if i in (2, 9, 13) else 0.12]]), at=w('Over millions', dt=0.15 * i), ident=('hero' if i == 9 else None))
      for i in range(16)],
    tx('Those That Pushed the Right Way Left More Offspring', 960, 290, 48, 'lemon', at=w('more offspring')),
])

w = W('S73')
scene('S73', [
    P('squiggle', 1060, 590, len=150, sw=7, seed=9 * 1.7, color='paper', glow=1, ident='hero', until=w('A gene')),
    *sci('reggie', 260, 'Richard Dawkins', w('Richard Dawkins', dt=-1.6), tag_at=w('Richard Dawkins')),
    tx('The Extended Phenotype', 960, 170, 96, 'lemon', at=w('extended phenotype')),
    ollie(760, 930, None, 360, 'neutral', at=w('A gene', dt=-0.6), entrance='peek', extra=[dict(t='x008_genes', at='body', n=1, hi=0, glow=1, dy=-40, scale=0.6)]),
    ch('kiki', 1450, 930, 360, [[0, 'neutral'], [w('reaches out'), 'shocked']], at=w('A gene', dt=-0.6)),
    dict(t='arrow', x=860, y=600, dx=440, dy=40, color='lemon', w=8, at=w('reaches out')),
    tx('Shapes Its Own Body', 760, 400, 52, 'paper', at=w('shape the body')),
    tx("...and Someone Else's Behaviour", 1300, 400, 52, 'lemon', at=w("someone else's")),
    chip('Dawkins, The Extended Phenotype, 1982', at=w('Richard Dawkins')),
])

w = W('S74')
HJ = w('And the hijackers')
scene('S74', [
    ch('kiki', [[0, 700], [HJ, 700], [after(HJ, 1.8, 'S74'), -250]], 930, 360, [[0, 'thinking'], [w('hijacked'), 'shocked']], entrance='walk'),
    ch('stella', [[0, 2200], [0.02, 2200], [after(0.02, 1.6, 'S74'), 1250], [HJ, 1250], [after(HJ, 1.8, 'S74'), 2200]], 930, 360, [[0, 'thinking'], [w('hijacked'), 'worried']], entrance='none', at=0.02),
    tx('The Most Private Thing', 960, 160, 80, 'paper', at=0, until=HJ),
    ic('cat', 560, 360, 150, label='What It Fears', at=w('What it fears'), until=HJ),
    ic('map', 960, 330, 150, label='Where It Walks', at=w('Where it walks'), until=HJ),
    ic('tree', 1360, 360, 150, label='When It Climbs', at=w('When it climbs'), until=HJ),
    tx('Behaviour Can Be Hijacked', 960, 560, 80, 'lemon', at=w('hijacked'), until=after(HJ, 1.0, 'S74')),
    P('squiggle', 960, 620, len=[[w('tiny'), 60], [after(w('tiny'), 1.2, 'S74'), 300]], sw=10, color='paper', glow=1, speed=1.5, at=w('tiny', dt=-0.3), ident='hero2'),
    tx('Tiny. Brainless. Very Patient.', 960, 420, 72, 'paper', at=w('very patient')),
])

# ======================================================================== 13. Outro
w = W('S75')
scene('S75', [
    P('moon', 1560, 200, r=76, at=0),
    P('grass', 960, 960, w=1800, n=60, h=80, tall=560, tx=0, at=0, ident='grass3'),
    ollie(960, 450, 'ant', 220, [[0, 'happy'], [w('not be the one'), 'worried']], entrance='none', at=0.0,
          extra=[strings(s=[[0, 0], [w('not be the one'), 0], [after(w('not be the one'), 1.2, 'S75'), 0.4]], len=700)],
          look=None),
    tx('Take a Second Look', 960, 170, 80, 'paper', at=w('second look')),
    tx('Just an Ant?', 560, 640, 60, 'paper', at=w('just be an ant')),
    tx('Or Not in Charge?', 1360, 640, 60, 'lemon', at=w('not be the one')),
], bg='space')

w = W('S76')
scene('S76', [
    dict(t='rect', x=960, y=340, w=860, h=380, rx=40, fill='grid', stroke='lemon', sw=6, at=0),
    tx('Next Time', 960, 230, 56, 'lemon', at=0),
    tx('Survive a 10 km Fall,\nDie From a Tiny One?', 960, 360, 64, 'paper', at=0.02),
    ollie(300, 970, None, 250, [[0, 'happy'], [w('Subscribe'), 'excited']], at=w('next time', dt=0.2), entrance='walk'),
    ch('kiki', 520, 970, 250, 'happy', at=w('next time', dt=0.4)),
    ch('tess', 740, 970, 250, 'happy', at=w('ten kilometres')),
    bo(1180, 970, None, 250, 'happy', at=w('next time', dt=0.4)),
    ch('reggie', 1400, 970, 270, 'happy', at=w('ten kilometres')),
    ch('stella', 1620, 970, 250, [[0, 'happy'], [w('Subscribe'), 'excited']], at=w('tiny fall')),
    tx('Subscribe', 960, 600, 80, 'lemon', at=w('Subscribe'), enter='stamp'),
    tx('Keep Asking the Big Questions', 960, 680, 52, 'paper', at=w('keep asking')),
])

# ======================================================================== finish
def _sig(e, last):
    def v(x):
        return (x[-1][1] if last else x[0][1]) if isinstance(x, list) and x and isinstance(x[0], list) else x
    return (e.get('t'), e.get('who') or e.get('k') or e.get('s') or '', round(v(e.get('x', 960)) or 0), round(v(e.get('y', 540)) or 0))


def _ident(e):
    if e.get('ident'): return str(e['ident'])
    if e.get('t') == 'char': return 'char|' + e['who']
    if e.get('t') == 'icon': return 'icon|' + e.get('k', '')
    return ''


def mark_carried(S):
    """Props that carry over from the previous scene are already grown (props.tsx reads el.carried)."""
    for a, b in zip(S, S[1:]):
        live = [e for e in a['els'] if (e.get('until') if e.get('until') is not None else 1) >= 1]
        used = set()
        for e in b['els']:
            if e.get('t') == 'char' or at_of(e) > 0.01: continue
            for i, q in enumerate(live):
                if i in used: continue
                if _sig(q, True) == _sig(e, False) or (_ident(e) and _ident(q) == _ident(e)):
                    used.add(i); e['carried'] = True; break


def _is_kf(v):
    return isinstance(v, list) and len(v) > 1 and all(isinstance(q, list) and len(q) == 2 and isinstance(q[0], (int, float)) for q in v)


def clean_keyframes(o):
    """Keyframe times must rise strictly (Remotion's interpolate): sort, and nudge equal times apart."""
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ('pts',): continue
            if _is_kf(v):
                v.sort(key=lambda q: q[0])
                for i in range(1, len(v)):
                    if v[i][0] <= v[i - 1][0]: v[i][0] = round(v[i - 1][0] + 0.0005, 5)
            else:
                clean_keyframes(v)
    elif isinstance(o, list):
        for q in o: clean_keyframes(q)


def walk_carries(S):
    """A cast member who stays on stage between two scenes of a chapter but stands somewhere else in the
    new scene walks there (instead of the engine's glide, which would slide the body)."""
    def first(v): return v[0][1] if isinstance(v, list) else v
    def last(v): return v[-1][1] if isinstance(v, list) else v
    for a, b in zip(S, S[1:]):
        if K.WIN[b['id']]['first']: continue
        prev = {e['who']: e for e in a['els'] if e.get('t') == 'char' and (e.get('until') or 1) >= 1}
        sec = secs(b['id'])
        for e in b['els']:
            if e.get('t') != 'char' or e['who'] not in prev or at_of(e) > 0.01: continue
            p = prev[e['who']]
            x0, x1 = last(p['x']), first(e['x'])
            if abs(x1 - x0) < 60 or isinstance(e['x'], list): continue
            d = min(0.5, max(0.8, abs(x1 - x0) / 420) / sec)
            e['x'] = [[0, x0], [round(d, 4), x1]]
            e['y'] = [[0, last(p['y'])], [round(d, 4), first(e['y'])]] if not isinstance(e['y'], list) and abs(last(p['y']) - e['y']) > 20 else e['y']
            if not isinstance(e.get('h'), list) and abs((p.get('h') if not isinstance(p.get('h'), list) else p['h'][-1][1]) - e.get('h', 320)) > 10:
                e['h'] = [[0, p['h'] if not isinstance(p['h'], list) else p['h'][-1][1]], [round(d, 4), e.get('h', 320)]]
            print('walk carry', b['id'], e['who'], x0, '->', x1)


FADEABLE = {'x008_xray': 'o', 'x008_strings': 's', 'x008_wet': 'o2'}


def fade_lost_wear(S):
    """A carried cast member who loses an x-ray inset, strings or drips at a scene change fades them out
    over the first half second of the new scene instead of dropping them on the cut."""
    def lastv(v, d):
        return v[-1][1] if isinstance(v, list) else (d if v is None else v)
    for a, b in zip(S, S[1:]):
        prev = {e['who']: e for e in a['els'] if e.get('t') == 'char' and (e.get('until') or 1) >= 1}
        for e in b['els']:
            if e.get('t') != 'char' or e['who'] not in prev or at_of(e) > 0.01: continue
            have = {wv['t'] for wv in e.get('wear', [])}
            for wv in prev[e['who']].get('wear', []):
                k = FADEABLE.get(wv['t'])
                if not k or wv['t'] in have: continue
                v0 = lastv(wv.get(k), 1)
                if not v0: continue
                if wv['t'] == 'x008_strings' and lastv(wv.get('snap'), 0) >= 1: continue
                if wv['t'] == 'x008_xray' and lastv(wv.get('o'), 1) <= 0: continue
                nw = dict(wv); nw[k] = [[0, v0], [round(0.5 / secs(b['id']), 4), 0]]
                for kk in ('k', 'snap', 'glow'):
                    if isinstance(nw.get(kk), list): nw[kk] = lastv(nw[kk], 0)
                e.setdefault('wear', []).append(nw)
                print('fade wear', b['id'], e['who'], wv['t'])


import json as _json
fade_lost_wear(K.S)
for _s in K.S: clean_keyframes(_s['els'])
walk_carries(K.S)
finish()
for _s in K.S: clean_keyframes(_s['els'])
mark_carried(K.S)
_json.dump(K.S, open(os.path.join(K.VDIR, 'scenes.json'), 'w'), indent=1)
