"""Writes scenes.json for video 004 (Will the Sun Eat Earth?). Times are fractions of each scene.

Run: python3 videos/004-sun-eats-earth/make_scenes.py
Scenes follow screenplay.md (S01..S59). Every action is timed to the narrator's words with
w(phrase): the time of that phrase, found in narration/timing.json (sentence times, the word
place inside a sentence estimated by its share of the spoken characters). So a new narration
re-times everything by itself.

Device: the Time Elevator. Each chapter opens with the elevator doors sliding apart on "Ding"
and ends with them closing on "Going up". Inside a chapter, scenes hand over by carry-overs.
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
import scenekit as SK
from channel import end_screen, finish_checked
from captions import fit_captions
from places import finish_sky

init(__file__)
SK.KEEP.update({w: w for w in ('ALMA', 'KU', 'ESA', 'USA', 'CO2')})
PARA = {p['scene']: p for p in SK.TIMING['paragraphs']}


def _weight(s):
    """Rough spoken length of a piece of text: digits are said as words, so they count more."""
    return sum(2.6 if ch.isdigit() else 0.4 if ch in ',.;:?!' else 1.0 for ch in s)


def cw(sid):
    """c(sec) and w(phrase, d=0, n=0): seconds (from the scene's first word) at which `phrase` is said."""
    c = cue(sid)
    P = PARA[sid]

    def w(phrase, d=0.0, n=0):
        hits = []
        for s in P['sentences']:
            low = s['text'].lower()
            i = low.find(phrase.lower())
            while i >= 0:
                hits.append((s, i))
                i = low.find(phrase.lower(), i + 1)
        if len(hits) <= n:
            raise KeyError(f'{sid}: "{phrase}" is not in the narration')
        s, i = hits[n]
        f = _weight(s['text'][:i]) / max(1.0, _weight(s['text']))
        return round(s['start'] + f * (s['end'] - s['start']) - P['start'] + d, 3)

    def end():
        return round(P['end'] - P['start'], 3)
    w.end = end
    return c, w


# ---------------------------------------------------------------- shared pieces
def doors_open(c, w, floor, word='Ding', secs=1.2):
    """The elevator doors (full frame, drawn on top) light up on `word`, slide apart, then the frame melts away."""
    a = c(w(word) + 0.7)
    b = c(w(word) + 0.7 + secs)
    return dict(t='x004_doors', x=960, y=540, open=[[0, 0], [a, 0], [b, 1]], ding=[[0, 0.2], [c(w(word) - 0.1), 1], [b, 0.4]],
                floor=[[0, floor]], until=min(1.0, b + 0.02), enter='fade', sfx=[[c(w(word)), 'reveal', 6]])


def doors_close(c, w, floor, word='Going up', secs=0.9, then=None):
    """The doors slide shut on "Going up" (they start a moment before the words end). then=(phrase, text): a later panel text."""
    shut = min(w(word) + 0.5, w.end() - 0.75)
    a = c(shut - secs)
    return dict(t='x004_doors', x=960, y=540, open=[[0, 1], [a, 1], [c(shut), 0]],
                ding=[[0, 0.3]], floor=[[0, floor], [c(w(word)), 'Going Up']] + ([[c(w(then[0])), then[1]]] if then else []), at=max(0.0, a - 0.01), enter='fade',
                sfx=[[a, 'glide_up', 4]])


def sun(x, y, r, age=0, **k):
    return dict(t='x004_sun', x=x, y=y, r=r, age=age, ident=k.pop('ident', 'sun'), enter=k.pop('enter', 'fade'), **k)


def earth(x, y, r, **k):
    return dict(t='x004_earth', x=x, y=y, r=r, ident=k.pop('ident', 'earth'), enter=k.pop('enter', 'fade'), **k)


def planet(k, x, y, r, **kw):
    return dict(t='x004_planet', k=k, x=x, y=y, r=r, enter=kw.pop('enter', 'fade'), **kw)


def walk_off(x0, side, p0, p1):
    """x keyframes for a cast member who walks off stage between fractions p0 and p1."""
    return [[0, x0], [p0, x0], [p1, -200 if side < 0 else 2120]]


def around(body, ident, at=0, **k):
    """A planet going around `body`: the far half of its orbit is drawn behind it, the near half in front."""
    o = dict(t='x004_orbit', x=body['x'], y=body['y'], at=at, enter='fade', **k)
    return [dict(o, half='back', ident=ident + 'back'), body, dict(o, half='front', ident=ident + 'front')]


ROPE_Y = 868          # the rope runs at hand height
TEAM = {'bo': 420, 'reggie': 240, 'ollie': 1500, 'kiki': 1680}


def team(who, m_keys, expr='neutral', h=230, travel=110, **k):
    """A cast member pulling the rope: moves with the rope (m = -1 Tide side wins .. 1 Wind side wins)."""
    x0 = TEAM[who]
    xs = [[a, round(x0 + m * travel)] for a, m in m_keys] if isinstance(m_keys, list) else round(x0 + m_keys * travel)
    return ch(who, xs, 950, h, expr, pose='pullR' if x0 < 960 else 'pullL', **k)


def rope(m, **k):
    return dict(t='x004_rope', x=960, y=ROPE_Y, w=1500, m=m, travel=110, ident='rope', enter='fade', **k)

# ================================================================ 1. An Elevator to the Future
FLOAT = dict(helmet=True, motion='float')
c, w = cw('S01')
scene('S01', [
    sun([[0, 2400], [c(w('same answer') + 0.8), 1780]], 540, 560, 3, bulge=[[c(w('swallow')), 0], [c(w('swallow') + 1.0), 1]], ba=180),
    earth(380, 480, 46),
    tx('For Decades, One Answer', 640, 190, 60, 'paper', until=c(w('in about') - 0.1)),
    tx('In About 7.5 Billion Years...', 640, 190, 60, 'paper', at=c(w('in about'))),
    tx('...the Sun Swallows Earth', 640, 280, 54, 'flamingo', at=c(w('swallow'))),
    ch('bo', 560, 900, 230, [[0, 'neutral'], [c(w('seven and')), 'worried'], [c(w('swallow') + 0.2), 'shocked']], **FLOAT, at=c(w('same answer'))),
], bg='space', floor=False)

c, w = cw('S02')
scene('S02', [
    sun(1780, 540, 560, 3, bulge=[[0, 1], [c(w('Nobody')), 1], [c(w('Nobody') + 1.2), 0.35]], ba=180),
    earth(380, 480, 46),
    tx('June 2026', 640, 190, 60, 'lemon', at=c(w('June'))),
    dict(t='paper', x=900, y=480, w=240, h=300, title='New Model', lines=4, k=[[c(w('ran the numbers')), 0], [c(w('ran the numbers') + 1.4), 1]],
         at=c(w('a small team')), until=c(w('Nobody') - 0.2), enter='fade'),
    stamp('Not So Sure', 860, 450, at=c(w('Nobody')), color='lemon', size=88),
    ch('bo', 560, 900, 230, [[0, 'shocked'], [c(w('June')), 'thinking'], [c(w('And now')), 'confused']], **FLOAT),
], bg='space', floor=False)

c, w = cw('S03')
LB = w('Long before')
scene('S03', [
    sun(1780, 540, 560, 3, bulge=0.35, ba=180),
    earth([[0, 380], [c(LB), 380], [c(LB + 1.4), 760]], [[0, 480], [c(LB), 480], [c(LB + 1.4), 520]], [[0, 46], [c(LB), 46], [c(LB + 1.4), 150]],
          dry=[[c(w('stops being')), 0], [c(w('stops being') + 2.4), 1]]),
    tx('One Part Nobody Argues About', 640, 190, 54, 'paper', until=c(w('that deadline') - 0.2)),
    tx('The Real Deadline Is Closer', 640, 190, 60, 'lemon', at=c(w('that deadline'))),
    ch('bo', [[0, 560], [c(LB), 560], [c(LB + 1.4), 330]], 900, 230,
       [[0, 'confused'], [c(w('one part')), 'neutral'], [c(w('stops being')), 'worried'], [c(w('much, much')), 'scared']], **FLOAT),
], bg='space', floor=False)

c, w = cw('S04')
E4, OP, EF = w('elevator'), w('open the doors'), w('Every floor')
scene('S04', [
    dict(t='x004_cab', x=900, y=632, scale=0.5, at=c(E4 + 0.6), enter='fade'),
    earth([[0, 760], [c(E4 - 0.6), 760], [c(E4 + 0.8), 900]], [[0, 520], [c(E4 - 0.6), 520], [c(E4 + 0.8), 650]], [[0, 150], [c(E4 + 0.8), 130]],
          dry=[[0, 1], [c(E4 - 0.6), 1], [c(E4 + 0.6), 0], [c(OP + 1.6), 0], [c(OP + 4.0), 0.9]]),
    dict(t='x004_doors', x=900, y=632, scale=0.5, keep=True, open=[[0, 0], [c(OP + 0.2), 0], [c(OP + 1.4), 1]],
         ding=[[0, 0.3], [c(OP), 1], [c(OP + 1.4), 0.5]],
         floor=[[0, 'Today'], [c(EF + 0.5), '1 Billion Years'], [c(EF + 1.3), '3.5 Billion Years'], [c(EF + 2.1), '7.5 Billion Years'],
                [c(w('top') + 0.2), 'Top Floor']], at=c(E4 - 0.2), enter='fade', sfx=[[c(OP + 0.2), 'reveal', 4]]),
    tx("The Time Elevator", 900, 170, 64, 'lemon', at=c(E4 + 0.4)),
    dict(t='chips', x=1610, y=180, vertical=True, gap=84, size=30, items=['Today', '1 Billion', '3.5 Billion', '5 Billion', '7.5 Billion', 'Top Floor'],
         on=[[c(EF), 0], [c(EF + 2.6), 6]], colors=['aqua', 'lemon', 'lemon', 'tangerine', 'red', 'grape'],
         at=c(EF), until=c(w('Some of these') - 0.3)),
    ch('ollie', 270, 950, 300, [[0, 'happy'], [c(w('into the future')), 'excited'], [c(w('see what')), 'amazed']], pose=[[0, None], [c(w('Ollie')), 'wave'], [c(w('Ollie') + 2.0), None]], at=c(w('Ollie') - 0.3)),
    ch('tess', 1500, 950, 260, [[0, 'happy'], [c(w('top')), 'excited'], [c(w('rough')), 'neutral']], pose=[[0, None], [c(w('Ollie') + 0.3), 'wave'], [c(w('Ollie') + 2.2), None]], at=c(w('So today'))),
    tx('Rough Numbers\nWear This Tag', 1610, 320, 44, 'paper', at=c(w('rough'))),
    badge(1610, 430, at=c(w('rough') + 0.4)),
    ch('reggie', 1740, 950, 260, [[0, 'neutral'], [c(w("I'll tell you")), 'happy']], at=c(w('rough') - 0.2)),
])

# ================================================================ 2. The Ground Floor
c, w = cw('S05')
scene('S05', [
    sun(1300, 400, 180, 0),
    earth(680, 440, 100),
    tx('About 4.5 Billion Years Old', 1240, 740, 54, 'lemon', at=c(w('four and a half'))),
    tx('Comfortable Middle Age', 1240, 820, 44, 'aqua', at=c(w('middle age'))),
    tx('It Looks Calm', 680, 600, 44, 'paper', at=c(w('It looks calm')), until=c(w("It won't") - 0.1)),
    tx("It Won't Last Forever", 680, 600, 44, 'flamingo', at=c(w("It won't"))),
    cap('ESA Gaia (2022)', c(w('middle age'))),
    ch('ollie', 300, 950, 300, [[0, 'happy'], [c(w('It looks like it')), 'love'], [c(w("It won't")), 'worried']],
       motion=[[0, 'lean'], [c(w("It won't")), 'idle']], entrance='none'),
    doors_open(c, w, 'Today'),
], bg='space')

c, w = cw('S06')
D6 = w('Deep in')
scene('S06', [
    sun(1300, 400, 180, 0, until=c(D6 + 1.3)),
    dict(t='x004_core', x=[[0, 1300], [c(D6 + 0.9), 1300], [c(D6 + 2.2), 1150]], y=[[0, 400], [c(D6 + 0.9), 400], [c(D6 + 2.2), 480]],
         R=[[0, 180], [c(D6 + 0.9), 180], [c(D6 + 2.2), 280]], core=[[0, 0], [c(D6 + 0.9), 0], [c(D6 + 2.2), 110]], fuse=[[c(w('crushes')), 0], [c(w('crushes') + 0.8), 1]],
         ident='core', at=c(D6 - 0.1), enter='fade'),
    tx('Myth: The Sun Is a Fire', 760, 190, 60, 'paper', at=c(w('common myth')), until=c(w('not a fire') - 0.1)),
    tx('Not a Fire at All!', 760, 190, 60, 'lemon', at=c(w('not a fire')), until=c(D6 - 0.2)),
    dict(t='x004_fire', x=760, y=935, s=430, dim=[[c(w('dimmer')), 0], [c(w('dimmer') + 1.6), 1]], at=c(w('giant fire')), until=c(D6 - 0.2), enter='fade'),
    dict(t='strike', x=760, y=800, s=230, at=c(w('not a fire')), until=c(D6 - 0.2), sfx=[[c(w('not a fire')), 'tick', 4]]),
    tx('Hydrogen Into Helium', 1150, 120, 56, 'lemon', at=c(w('hydrogen together'))),
    tx('Hundreds of Millions of Tonnes a Second', 1150, 835, 46, 'paper', at=c(w('Hundreds of millions'))),
    ch('ollie', 300, 950, 300, [[0, 'worried'], [c(w('campfire')), 'thinking'], [c(w('not a fire')), 'amazed'], [c(w('crushes')), 'excited']]),
], bg='space')

c, w = cw('S07')
SI = w('Since the start')
scene('S07', [
    dict(t='x004_core', x=1150, y=480, R=280, core=110, fuse=1, ident='core', enter='fade'),
    dict(t='x004_spark', x=1150, y=480, dx=500, dy=250, n=12, size=24, k=[[c(w('pure energy')), 0], [c(w('pure energy') + 0.8), 1]], at=c(w('pure energy') - 0.1), enter='fade'),
    tx('Millions of Tonnes Become Light', 1080, 835, 48, 'paper', at=c(w('a few million'))),
    tx('Turned Into Light\nSince This Video Began', 450, 270, 44, 'paper', at=c(SI)),
    dict(t='digital', x=450, y=420, w=560, size=52, v=[[c(SI), 0], [c(w('into light')), round(4e6 * (PARA['S07']['start'] + w('into light')))]],
         fmt='num', suffix=' t', at=c(SI + 0.2)),
    ch('ollie', 300, 950, 300, [[0, 'excited'], [c(w('vanish')), 'shocked'], [c(SI), 'amazed']]),
    ch('stella', 1660, 950, 290, [[0, 'happy'], [c(w('sunlight on your face') + 0.6), 'love']], at=c(w("That's the sunlight") - 0.2)),
], bg='space')

CHART8 = dict(t='x004_chart', x=1200, y=520, w=760, h=340, pts=[[0, 0.25], [1, 0.8]], smooth=False, yl="Sun's Brightness", xl='Billions of Years', ident='chart')
c, w = cw('S08')
M8 = w("doesn't get dimmer")
GB = w('It gets brighter')
scene('S08', [
    dict(t='x004_core', x=[[0, 1150], [c(M8), 1150], [c(M8 + 1.4), 560]], y=[[0, 480], [c(M8), 480], [c(M8 + 1.4), 420]],
         R=[[0, 280], [c(M8), 280], [c(M8 + 1.4), 110]], core=[[0, 110], [c(w('packed tighter')), 110], [c(w('packed tighter') + 1.0), 92], [c(M8), 92], [c(M8 + 1.4), 40]],
         ash=[[c(w('helium piles')), 0], [c(w('helium piles') + 2.5), 0.55]], glow=[[c(w('hotter')), 0], [c(w('hotter') + 0.8), 1]], fuse=1, ident='core'),
    dict(CHART8, f=[[c(GB), 0], [c(w('every billion') + 0.6), 1]], at=c(M8 + 1.0), enter='fade'),
    tx('Slowly Getting Brighter', 1200, 200, 56, 'lemon', at=c(GB)),
    ch('ollie', 300, 950, 300, [[0, 'amazed'], [c(w('strange part')), 'confused'], [c(GB), 'amazed']]),
    ch('reggie', 1740, 950, 260, [[0, 'neutral'], [c(w('brighter')), 'happy']], pose=[[0, None], [c(GB), 'pointL'], [c(w('every billion') + 1), None]], at=c(w('So the Sun'))),
], bg='space')

c, w = cw('S09')
scene('S09', [
    dict(CHART8, f=[[0, 1], [c(w('rewinding')), 1], [c(w('rewinding') + 1.8), 0.02]]),
    tx('4 Billion Years Ago: A Dimmer Sun', 1160, 200, 50, 'paper', at=c(w('Four billion'))),
    sun(1000, 450, [[c(w('young Sun')), 64], [c(w('three-quarters') + 1.0), 54]], 0, opacity=[[0, 1], [c(w('three-quarters')), 1], [c(w('three-quarters') + 1.0), 0.75]], ident='youngsun', at=c(w('young Sun') - 0.3)),
    earth(560, 420, 120, ice=[[0, 1], [c(w('liquid water')), 1], [c(w('liquid water') + 1.6), 0.0]], at=c(w('Early Earth') - 0.2), ident='young'),
    tx('Frozen?', 560, 600, 44, 'aqua', at=c(w('frozen solid')), until=c(w('liquid water') - 0.1)),
    tx('Liquid Water!', 560, 600, 44, 'aqua', at=c(w('liquid water'))),
    tx('Still a Mystery', 1160, 820, 56, 'lemon', at=c(w('still debating') - 0.3)),
    cap('NASA Goddard', c(w('Early Earth'))),
    ch('ollie', 300, 950, 270, [[0, 'amazed'], [c(w('frozen solid')), 'scared'], [c(w('liquid water')), 'confused']],
       motion=[[0, 'idle'], [c(w('frozen solid')), 'shake'], [c(w('liquid water')), 'idle']]),
    ch('reggie', 1740, 950, 260, [[0, 'happy'], [c(w('still debating')), 'confused']]),
], bg='space')

c, w = cw('S10')
TB = w('A tenth brighter')
scene('S10', [
    dict(CHART8, f=[[0, 0.02], [c(TB), 0.02], [c(TB + 1.4), 0.2]]),
    tx('A Bit Brighter: No Big Deal?', 1160, 200, 54, 'paper', at=c(TB)),
    sun(1000, 450, [[0, 54], [c(TB + 1.4), 62]], 0, opacity=[[0, 0.75], [c(TB), 0.75], [c(TB + 1.4), 1]], ident='youngsun'),
    earth(560, 420, 120, ident='young'),
    ch('ollie', 300, 950, 270, [[0, 'confused'], [c(w("let's find out")), 'excited']]),
    ch('reggie', 1740, 950, 260, [[0, 'confused'], [c(w("let's find out")), 'happy']]),
    doors_close(c, w, 'Today'),
], bg='space')

# ================================================================ 3. The Real Deadline
def day(heat=0, lvl=0, **k):
    """The view on Earth: sky, hills, sea and land (the land is the ground the cast stands on)."""
    return dict(t='x004_day', x=960, y=540, heat=heat, lvl=lvl, ident='day', enter='fade', **k)


c, w = cw('S11')
IT, RK = w('in trouble'), w('Rocks')
scene('S11', [
    day([[0, 0], [c(IT), 0], [c(IT + 2), 0.12]]),
    sun(1560, 330, 100, 0.35, ident='daysun'),
    dict(t='chips', x=560, y=420, vertical=True, gap=84, size=32, items=['Blue Sky', 'Oceans', 'Nothing Wrong?'], colors=['aqua', 'aqua', 'lemon'],
         on=[[c(w('sky is still')), 0], [c(w('sky is still') + 0.4), 1], [c(w('oceans are')), 1], [c(w('oceans are') + 0.4), 2], [c(w('Nothing looks')), 2], [c(w('Nothing looks') + 0.4), 3]],
         at=c(w('sky is still')), until=c(IT + 0.4)),
    tx('But Trouble Is Coming', 640, 470, 56, 'lemon', at=c(IT + 0.6), until=c(RK - 0.1)),
    dict(t='x004_plant', x=1180, y=930, s=170, droop=0, ident='plant'),
    dict(t='x004_rock', x=780, y=945, s=170, scale=[[0, 1], [c(RK), 1], [c(RK + 1.6), 1.5]], ident='rock'),
    tx('1 Billion Years From Now', 960, 150, 64, 'paper', at=c(w('One billion'))),
    tx('A Little Brighter', 1560, 540, 44, 'lemon', at=c(w('a little brighter'))),
    tx('Rocks!', 780, 700, 72, 'lemon', at=c(RK)),
    ch('ollie', 260, 960, 270, [[0, 'happy'], [c(w('Nothing looks wrong')), 'confused'], [c(IT), 'worried'], [c(RK), 'amazed']],
       pose=[[0, None], [c(w('Ollie looks out')), 'chin'], [c(w('Nothing looks')), None]], entrance='none'),
    doors_open(c, w, '1 Billion Years'),
], floor=False)

c, w = cw('S12')
scene('S12', [
    day(0.12),
    sun(1700, 220, [[0, 100], [c(1.2), 84]], 0.35, ident='daysun'),
    tx("Earth's Natural Thermostat", 900, 140, 64, 'lemon', at=c(w('thermostat'))),
    dict(t='x004_plant', x=1180, y=930, s=170, droop=0, ident='plant'),
    dict(t='x004_rock', x=780, y=945, s=[[0, 170], [c(1.2), 255]], scale=[[0, 1.5], [c(1.2), 1]], fill2=[[c(w('locks it') - 0.4), 0], [c(w('locks it') + 2.0), 0.6], [c(w('cools down')), 0.8]], ident='rock'),
    dict(t='x004_rain', x=780, y=600, w=480, h=360, rate=[[0, 1], [c(w('warms up')), 1], [c(w('happens faster')), 2.2], [c(w('cools down')), 1]], co2=1,
         at=c(w('Rain pulls') - 0.4), enter='fade', ident='rain'),
    tx('CO2 in the Air', 780, 250, 40, 'paper', at=c(w('carbon dioxide'))),
    tx('Locked in Rock', 780, 1000, 40, 'paper', at=c(w('locks it'))),
    dict(t='x004_dial', x=1450, y=500, r=150, v=[[0, 0.45], [c(w('warms up')), 0.45], [c(w('warms up') + 1.0), 0.78], [c(w('cools down')), 0.78], [c(w('cools down') + 1.2), 0.45]],
         at=c(w('thermostat')), enter='fade', ident='dial'),
    tx('Warms Up', 1450, 720, 48, 'lemon', at=c(w('warms up')), until=c(w('cools down') - 0.1)),
    tx('Cools Down', 1450, 720, 48, 'paper', at=c(w('cools down'))),
    ch('ollie', 260, 960, 270, [[0, 'amazed'], [c(w('rain and stone')), 'thinking'], [c(w('cools down')), 'happy']]),
], floor=False)

c, w = cw('S13')
LM = w('a limit')
scene('S13', [
    day([[0, 0.12], [c(LM), 0.12], [c(w.end()), 0.35]]),
    sun(1700, 220, [[0, 84], [c(w('turned up')), 84], [c(w('turned up') + 1.5), 96]], [[0, 0.35], [c(w('turned up')), 0.35], [c(w('turned up') + 1.5), 0.6]], ident='daysun'),
    tx("Earth's Natural Thermostat", 900, 140, 64, 'lemon'),
    dict(t='x004_rock', x=780, y=945, s=255, fill2=[[0, 0.8], [c(w('keep pulling')), 0.8], [c(w('enough left')), 1]], ident='rock'),
    dict(t='x004_rain', x=780, y=600, w=480, h=360, rate=1, co2=[[0, 1], [c(w('keep pulling')), 1], [c(w('enough left')), 0.12]], ident='rain'),
    dict(t='x004_dial', x=1450, y=500, r=150, v=[[0, 0.45], [c(LM - 0.4), 0.45], [c(LM + 0.4), 1]], ident='dial', sfx=[[c(LM + 0.3), 'impact', 5]]),
    tx('Limit!', 1450, 720, 52, 'lemon', at=c(LM + 0.2)),
    dict(t='x004_plant', x=1180, y=930, s=170, droop=[[c(w('plants need')), 0], [c(w('their food')), 0.75]], ident='plant'),
    ch('ollie', 260, 960, 270, [[0, 'happy'], [c(LM), 'worried'], [c(w('plants need')), 'sad']]),
], floor=False)

c, w = cw('S14')
AX0, PX = 400, 560  # axis start, pixels per billion years
WD0 = w('When does')
scene('S14', [
    tx('When Do Plants Hit the Wall?', 960, 140, 64, 'lemon', at=c(WD0)),
    dict(t='line', x=AX0, y=600, dx=1180, w=6, secs=1.2, at=c(WD0 + 0.4)),
    tx('Today', AX0, 660, 36, 'paper', at=c(WD0 + 0.6)),
    tx('1 Billion Years', AX0 + PX, 660, 36, 'paper', at=c(WD0 + 0.9)),
    tx('2 Billion Years', AX0 + 2 * PX, 660, 36, 'paper', at=c(WD0 + 1.2)),
    dict(t='x004_plant', x=AX0, y=580, s=150, droop=0, enter='fade'),
    dict(t='circle', x=AX0 + PX, y=600, r=18, fill='lemon', at=c(w('Older models'))),
    tx('Older Models', AX0 + PX, 520, 42, 'lemon', at=c(w('Older models'))),
    dict(t='x004_range', x=AX0 + 1.75 * PX, y=600, w=0.3 * PX, color='aqua', f=[[c(w('they could adapt')), 0], [c(w('twice as long')), 1]], at=c(w('2024 study'))),
    tx('2024 Study', AX0 + 1.75 * PX, 520, 42, 'aqua', at=c(w('2024 study'))),
    badge(AX0 + 1.75 * PX, 430, at=c(w('almost twice'))),
    tx('A Range, Not a Date', 960, 800, 60, 'lemon', at=c(w('So the honest'))),
    cap('Mello et al. 2024 (arXiv)', c(w('2024 study'))),
    ch('ollie', 260, 960, 270, [[0, 'sad'], [c(w('disagree')), 'thinking'], [c(w('hang on')), 'happy']]),
], morph=True)

c, w = cw('S15')
RI = w('ran it')
scene('S15', [
    tx('A Second Clock', 960, 140, 64, 'lemon', at=c(w('second clock'))),
    dict(t='clock', x=640, y=450, r=110, speed=1.2, color='aqua', at=c(w('second clock') - 0.2), until=c(w("Earth's future") - 0.4)),
    earth(640, 450, 90, at=c(w("Earth's future") - 0.3), opacity=[[c(RI), 1], [c(RI + 0.8), 0]], ident='e15'),
    dict(t='x004_dots', x=640, y=450, w=680, h=340, cols=44, rows=20, f=[[c(RI), 0], [c(w('of times')), 1]], at=c(RI - 0.2), enter='fade', ident='dots'),
    tx('Hundreds of Thousands\nof Model Runs', 640, 730, 48, 'lemon', at=c(w('hundreds of thousands'))),
    ch('tess', 1080, 950, 270, [[0, 'happy'], [c(RI), 'thinking']], at=c(w('Kazumi'))),
    name_tag('Kazumi Ozaki', 1080, 1010, at=c(w('Kazumi') + 0.3)),
    ch('reggie', 1440, 950, 270, [[0, 'happy'], [c(RI), 'proud']], at=c(w('Chris'))),
    name_tag('Chris Reinhard', 1440, 1010, at=c(w('Chris') + 0.3)),
    ch('ollie', 220, 960, 260, [[0, 'happy'], [c(w('hundreds of thousands')), 'amazed']]),
], morph=True)

c, w = cw('S16')
CR, TA = w('It crashes'), w('Their answer')
scene('S16', [
    dict(t='x004_dots', x=640, y=450, w=680, h=340, cols=44, rows=20, f=1, o=[[0, 1], [c(TA + 0.6), 0]], ident='dots', until=c(TA + 0.8)),
    dict(t='x004_chart', x=760, y=500, w=720, h=320, pts=[[0, 0.85], [0.62, 0.82], [0.72, 0.12], [1, 0.06]], f=[[c(TA + 0.2), 0], [c(w('another billion') + 0.8), 0.6], [c(CR - 0.1), 0.62], [c(CR + 0.9), 1]],
         yl='Oxygen in the Air', xl='Billions of Years From Now', color='aqua', at=c(TA), enter='fade', ident='o2'),
    tx('About Another Billion Years', 960, 140, 58, 'paper', at=c(w('another billion')), until=c(CR - 0.1)),
    tx('Then Oxygen Crashes', 960, 140, 64, 'flamingo', at=c(CR)),
    badge(1610, 140, at=c(w('another billion') + 0.5)),
    dict(t='chips', x=1520, y=330, vertical=True, gap=96, size=34, items=['Lots of Methane', 'Little Oxygen', 'No Ozone Layer'], colors=['tangerine', 'aqua', 'red'],
         on=[[c(w('lots of methane')), 0], [c(w('lots of methane') + 0.4), 1], [c(w('very little')), 1], [c(w('very little') + 0.4), 2], [c(w('no ozone')), 2], [c(w('no ozone') + 0.4), 3]],
         at=c(w('lots of methane'))),
    tx('A World for Microbes. Not for Us.', 800, 815, 50, 'lemon', at=c(w('A world for'))),
    cap('Ozaki & Reinhard, Nature Geoscience (2021)', c(TA)),
    ch('ollie', 220, 960, 260, [[0, 'amazed'], [c(CR), 'shocked'], [c(w('Not animals')), 'sad']]),
    ch('bo', 1520, 950, 270, [[0, 'neutral'], [c(w('no ozone')), 'worried'], [c(w('Not us')), 'sad']], at=c(w('The air would'))),
], morph=True)

c, w = cw('S17')
EV, MH = w('evaporate'), w('So more heat')
scene('S17', [
    day([[0, 0.35], [c(EV), 0.35], [c(w.end()), 0.6]], [[0, 0], [c(EV), 0], [c(w.end()), 0.2]], at=0),
    sun(1700, 220, [[0, 90], [c(EV), 100]], 0.5, ident='daysun'),
    dict(t='x004_steam', x=960, y=850, w=1700, h=560, k=[[c(EV), 0], [c(EV + 1.2), 1]], at=c(EV - 0.2), enter='fade', ident='steam'),
    tx('The Oceans Start to Evaporate', 960, 140, 60, 'paper', at=c(EV)),
    dict(t='x004_loop', x=1080, y=500, r=230, items=['More Heat', 'More Vapour', 'Traps Heat'], color='lemon',
         speed=[[0, 0.6], [c(MH), 0.6], [c(MH + 2.0), 1.6], [c(w('traps more heat')), 2.6]], at=c(w('traps heat') - 0.3), enter='fade'),
    ch('ollie', 260, 960, 270, [[0, 'sad'], [c(EV), 'worried'], [c(w('traps more heat')), 'scared']]),
    ch('bo', 1640, 960, 260, [[0, 'worried'], [c(w('traps more heat')), 'scared']], at=0),
], floor=False)

c, w = cw('S18')
BK, VS = w('breaks the water'), w('Very slowly')
scene('S18', [
    day([[0, 0.6], [c(VS), 0.6], [c(w.end()), 0.78]], [[0, 0.2], [c(VS), 0.25], [c(w.end()), 0.8]]),
    dict(t='x004_steam', x=960, y=850, w=1700, h=560, k=[[0, 1], [c(VS), 1], [c(w.end()), 0.4]], ident='steam'),
    sun(1700, 220, 100, 0.5, ident='daysun'),
    dict(t='x004_h2o', x=960, y=[[0, 800], [c(BK - 0.3), 470]], s=190, k=[[c(BK), 0], [c(BK + 1.0), 1]], esc=[[c(w('is lost')), 0], [c(w('is lost') + 2.2), 1]], at=c(w('High up') - 0.3), enter='fade',
         until=c(w('Earth bleeds')), sfx=[[c(BK), 'zap', 4]]),
    tx('Lost for Good', 960, 140, 60, 'lemon', at=c(w('lost for good') + 0.4), until=c(w('Earth bleeds') - 0.1)),
    tx('Earth Bleeds Its Oceans Away', 960, 140, 60, 'paper', at=c(w('Earth bleeds'))),
    ch('ollie', 260, 960, 270, [[0, 'scared'], [c(BK), 'shocked'], [c(w('bleeds')), 'sad']]),
    ch('bo', 1640, 960, 260, [[0, 'scared'], [c(BK), 'amazed'], [c(w('bleeds')), 'sad']]),
], floor=False)

c, w = cw('S19')
TU = w('turn up the heat')
scene('S19', [
    day([[0, 0.78], [c(TU), 0.8], [c(TU + 1.5), 1]], [[0, 0.8], [c(TU), 0.9], [c(TU + 1.5), 1]]),
    sun(1700, 220, [[0, 100], [c(TU), 100], [c(TU + 0.8), 130]], [[0, 0.5], [c(TU), 0.5], [c(TU + 0.8), 0.9]], ident='daysun'),
    tx('The Real Twist', 960, 160, 64, 'paper', at=c(w('real twist')), until=c(w('stops being') - 0.2)),
    tx('Earth Stops Being a Home', 960, 160, 64, 'paper', at=c(w('stops being'))),
    tx('In 1 or 2 Billion Years', 960, 260, 56, 'lemon', at=c(w('one or two'))),
    badge(960, 360, at=c(w('one or two') + 0.6)),
    dict(t='x004_plant', x=780, y=930, s=170, droop=[[0, 0.3], [c(w('stops being')), 0.4], [c(w('plants and')), 1]], enter='fade'),
    dict(t='x004_plant', x=1160, y=940, s=200, droop=[[0, 0.3], [c(w('stops being')), 0.4], [c(w('plants and') + 0.4), 1]], enter='fade'),
    ch('ollie', 260, 960, 270, [[0, 'sad'], [c(w('stops being')), 'worried'], [c(w('need to eat')), 'confused']]),
    ch('bo', 1640, 960, 260, [[0, 'worried'], [c(TU), 'scared']]),
], floor=False)

c, w = cw('S20')
AB, YP = w('A billion'), w("isn't your problem")
scene('S20', [
    earth(960, 480, [[0, 190], [c(w('our own species') - 0.6), 190], [c(w('our own species')), 60]], until=c(w('our own species') - 0.1)),
    dict(t='bar', x=310, y=360, w=1300, h=44, f=0.0003, label='Our Species: About 300,000 Years', color='aqua', at=c(w('our own species'))),
    dict(t='bar', x=310, y=540, w=1300, h=44, f=[[c(AB), 0], [c(AB + 2.0), 1]], more=True, label='1 Billion Years', color='lemon', at=c(AB - 0.2)),
    tx('Thousands of Times Longer', 960, 700, 56, 'lemon', at=c(w('thousands of times'))),
    tx("Not Your Problem. The Planet's.", 960, 150, 58, 'paper', at=c(YP)),
    cap('Smithsonian Institution', c(w('our own species'))),
    ch('ollie', 260, 960, 270, [[0, 'confused'], [c(w('Before you panic')), 'neutral'], [c(YP), 'happy']]),
    ch('bo', 1640, 960, 260, [[0, 'scared'], [c(w('thousands of times')), 'amazed'], [c(YP), 'happy']]),
    doors_close(c, w, '1 Billion Years'),
], morph=True)

# ================================================================ 4. The Quiet Floors
c, w = cw('S21')
scene('S21', [
    earth(960, 440, 210, dry=1),
    tx('3.5 Billion Years From Now', 960, 140, 64, 'paper', at=c(w('three and a half'))),
    tx('Oceans Gone. Forests Gone.', 960, 735, 52, 'paper', at=c(w('oceans are'))),
    tx('A Hot, Dry Rock', 960, 815, 56, 'tangerine', at=c(w('hot, dry'))),
    badge(1290, 440, at=c(w('little or no life'))),
    ch('ollie', 330, 950, 290, [[0, 'amazed'], [c(w('oceans are')), 'shocked'], [c(w('hot, dry')), 'sad']], entrance='none'),
    ch('bo', 1590, 950, 270, [[0, 'worried'], [c(w('hot, dry')), 'scared']], entrance='none'),
    doors_open(c, w, '3.5 Billion Years'),
], bg='space')

c, w = cw('S22')
NH = w('never be hotter')
scene('S22', [
    earth([[0, 960], [c(0.06), 960], [c(1.5), 300]], [[0, 440], [c(1.5), 330]], [[0, 210], [c(1.5), 90]], dry=1),
    sun(1480, 330, [[0, 140], [c(w('starts to grow')), 140], [c(w('starts to grow') + 2.0), 185]], [[0, 0.5], [c(w('at its peak')), 1]], at=c(w('And the Sun') - 0.2)),
    dict(t='x004_chart', x=820, y=560, w=720, h=300, pts=[[0, 0.25], [0.55, 0.92], [1, 0.55]], f=[[c(w('studied')), 0], [c(NH), 0.55], [c(w('starts to cool')), 0.55], [c(w('starts to cool') + 1.6), 1]],
         yl='Surface Heat', xl="Sun's Age", color='lemon', at=c(w('studied') - 0.2), enter='fade'),
    tx('The Hottest It Will Ever Be', 860, 250, 48, 'lemon', at=c(NH), until=c(w('starts to cool') - 0.1)),
    tx('Now It Cools and Grows', 860, 250, 48, 'tangerine', at=c(w('starts to cool'))),
    cap('ESA Gaia (2022)', c(w('Gaia'))),
    ch('kiki', 1640, 950, 270, [[0, 'happy'], [c(w('at its peak')), 'amazed'], [c(w('starts to grow')), 'worried']], at=c(w('And the Sun') + 0.6)),
], bg='space', morph=True)

c, w = cw('S23')
MO, FC = w('hundred thousand'), w('a few centimetres')
scene('S23', [
    dict(t='x004_laser', x=420, y=500, dx=[[0, 420], [c(MO - 0.6), 420], [c(MO + 1.6), 940]], dy=0, k=[[c(w('bounce lasers')), 0], [c(w('bounce lasers') + 0.6), 1]], at=c(w('mirrors')), enter='fade'),
    earth([[0, 300], [c(0.1), 300], [c(1.6), 420]], [[0, 330], [c(1.6), 500]], [[0, 90], [c(1.6), 110]], dry=1),
    planet('moon', [[0, 760], [c(w('drifts away')), 760], [c(FC + 1.4), 840], [c(MO - 0.6), 840], [c(MO + 1.6), 1360]], 500, [[0, 44], [c(w('look smaller')), 44], [c(w('look smaller') + 1.4), 30]],
           at=c(w('The Moon') - 0.2), ident='moon'),
    tx('Drifting Away, a Few Centimetres a Year', 960, 190, 50, 'lemon', at=c(FC)),
    tx('Mirrors on the Moon', 960, 760, 46, 'paper', at=c(w('mirrors')), until=c(w('Over billions'))),
    tx('Over 100,000 Kilometres Farther', 960, 740, 52, 'lemon', at=c(MO)),
    badge(960, 820, at=c(MO + 0.5)),
    cap('NASA JPL', c(FC)),
    ch('kiki', 1640, 950, 270, [[0, 'worried'], [c(w('The Moon')), 'amazed'], [c(w('look smaller')), 'sad']]),
], bg='space')

c, w = cw('S24')
CF, DC = w('coin flip'), w('definitely crash')
scene('S24', [
    tx('Myth: The Crash Is Certain', 960, 140, 60, 'paper', at=c(w('quick myth')), until=c(CF - 0.2)),
    tx('It Is a Coin Flip!', 960, 140, 64, 'lemon', at=c(CF)),
    dict(t='x004_g', **{'as': 'galaxy'}, x=[[0, 480], [c(DC), 480], [c(CF - 0.3), 600]], y=430, r=220, tilt=-18, speed=8, ident='mw', enter='fade'),
    tx('Milky Way', 480, 680, 40, 'paper', at=c(w('Milky Way')), until=c(DC)),
    dict(t='x004_g', **{'as': 'galaxy'}, x=[[0, 1440], [c(DC), 1440], [c(CF - 0.3), 1320]], y=430, r=210, tilt=24, speed=-7, ident='an', enter='fade'),
    tx('Andromeda', 1440, 680, 40, 'paper', at=c(w('will definitely') - 0.6), until=c(DC)),
    dict(t='x004_coin', x=960, y=430, r=90, k=[[c(CF), 0], [c(CF + 1.8), 1]], at=c(CF - 0.3), sfx=[[c(CF), 'jump', 3]], ident='coin'),
    tx('They Might Crash...', 960, 740, 50, 'lemon', at=c(w('They might crash'))),
    tx('...or Just Miss Each Other', 960, 815, 50, 'aqua', at=c(w('Or they might'))),
    cap('ESA/Hubble (2025)', c(w('in 2025'))),
    ch('kiki', 1640, 950, 270, [[0, 'sad'], [c(DC), 'scared'], [c(CF + 1.6), 'excited']]),
], bg='space', morph=True)

c, w = cw('S25')
DS = w('The Sun is a')
scene('S25', [
    dict(t='x004_g', **{'as': 'galaxy'}, x=[[0, 600], [c(DS), 600], [c(DS + 1.6), 400]], y=430, r=220, tilt=-18, speed=8, ident='mw', enter='fade'),
    dict(t='x004_g', **{'as': 'galaxy'}, x=[[0, 1320], [c(DS), 1320], [c(DS + 1.6), 1520]], y=430, r=210, tilt=24, speed=-7, ident='an', enter='fade'),
    sun(960, 430, [[0, 40], [c(DS), 40], [c(DS + 1.6), 170]], [[0, 1], [c(DS + 1.6), 1.6]], at=c(DS - 0.4)),
    tx('Our Galaxy Might Be Fine', 960, 140, 58, 'paper', until=c(DS - 0.1)),
    tx('The Sun Is Another Story', 960, 140, 60, 'tangerine', at=c(DS)),
    ch('kiki', 1640, 950, 270, [[0, 'excited'], [c(w('might be fine')), 'happy'], [c(w('different story')), 'worried']]),
    doors_close(c, w, '3.5 Billion Years'),
], bg='space')

# ================================================================ 5. The Sun Runs Out
c, w = cw('S26')
scene('S26', [
    sun(960, 450, 230, 2, flicker=[[c(w('runs out')), 0], [c(w('runs out') + 0.8), 1]]),
    tx('5 or 6 Billion Years From Now', 960, 120, 58, 'paper', at=c(w('Five or six'))),
    badge(1610, 120, at=c(w('Five or six') + 0.8)),
    tx('Out of Hydrogen in the Core', 960, 810, 54, 'tangerine', at=c(w('runs out'))),
    ch('stella', 1640, 950, 280, [[0, 'happy'], [c(w('runs out')), 'worried']], entrance='none'),
    doors_open(c, w, '5 or 6 Billion Years'),
], bg='space')

c, w = cw('S27')
SW, RG = w('They swell'), w('red giant')
scene('S27', [
    sun(960, 450, 230, 2, flicker=1, until=c(1.6)),
    dict(t='x004_core', x=960, y=[[0, 450], [c(SW), 450], [c(SW + 2.0), 480]], R=[[0, 230], [c(SW), 230], [c(SW + 2.0), 320]], core=[[0, 100], [c(w('squeezes')), 100], [c(w('squeezes') + 1.2), 70]],
         age=[[0, 2], [c(RG), 2], [c(RG + 1.2), 3]], ash=[[c(w('piling up')), 0], [c(w('ash in a fireplace')), 1]],
         fuse=[[0, 0.6], [c(w('mostly helium')), 0]], shell=[[c(w('thin shell')), 0], [c(w('thin shell') + 1.2), 0.3]], glow=[[c(w('heats up')), 0], [c(w('heats up') + 0.8), 1]],
         cut=[[0, 1], [c(min(RG + 0.2, w.end() - 1.6)), 1], [c(min(RG + 1.6, w.end() - 0.2)), 0.0]], ident='giant', at=c(0.3), enter='fade'),
    tx('Like Ash in a Fireplace', 960, 120, 56, 'paper', at=c(w('like ash')), until=c(w('thin shell') - 0.6)),
    tx('Burning Moves to a Shell', 960, 120, 56, 'lemon', at=c(w('thin shell')), until=c(SW - 0.4)),
    tx('A Red Giant!', 960, 90, 64, 'flamingo', at=c(RG)),
    dict(t='bubble', x=1540, y=400, w=400, h=170, tail=1, at=c(SW + 0.3), until=c(RG + 0.2)),
    tx('Is That Normal?', 1540, 400, 40, 'paper', at=c(SW + 0.5), until=c(RG + 0.2)),
    ch('stella', 1640, 950, 280, [[0, 'worried'], [c(w('squeezes')), 'shocked'], [c(SW), 'worried']], pose=[[0, None], [c(SW), 'chin'], [c(RG + 1), None]]),
], bg='space')

c, w = cw('S28')
FM, TT2 = w('far more light'), w('two thousand')
scene('S28', [
    dict(t='x004_core', x=[[0, 960], [c(0.4), 960], [c(1.8), 1120]], y=480, R=[[0, 320], [c(1.8), 285], [c(FM), 285], [c(FM + 1.5), 310]],
         core=70, age=3, cut=0, ident='giant'),
    sun(440, 460, 90, 0, at=c(w('Today')), ident='today'),
    tx('Small and Hot', 440, 640, 44, 'lemon', at=c(w('small and hot'))),
    tx('Huge, Cooler and Red', 1120, 840, 46, 'paper', at=c(w('surface cools'))),
    tx('2,000 Times More Light', 960, 105, 60, 'lemon', at=c(TT2)),
    badge(1500, 105, at=c(TT2 + 0.6)),
    dict(t='x004_spark', x=1120, y=480, dx=560, dy=330, n=16, size=22, k=[[c(FM), 0], [c(FM + 0.8), 1]], at=c(FM - 0.1), enter='fade'),
    ch('stella', 1640, 950, 260, [[0, 'worried'], [c(w('cools')), 'confused'], [c(TT2), 'amazed']]),
], bg='space')

c, w = cw('S29')
NO, OS, NE = w('No explosion'), w('Only stars'), w('will not explode')
scene('S29', [
    dict(t='x004_core', x=[[0, 1120], [c(0.3), 1120], [c(1.6), 1480]], y=480, R=[[0, 310], [c(1.6), 200], [c(w('swelling') - 1.0), 200], [c(w('swelling') + 1.5), 290]],
         core=70, age=3, cut=0, ident='giant'),
    tx('Myth: The Sun Will Explode', 640, 190, 58, 'paper', at=c(w('biggest myth')), until=c(NE - 0.1)),
    tx('The Sun Will Not Explode', 640, 190, 58, 'lemon', at=c(NE), until=c(OS + 1.0)),
    dict(t='x004_boom', x=640, y=520, r=230, k=[[c(NE), 0], [c(NE + 1.4), 0.75]], at=c(w('biggest myth')), until=c(OS - 0.2)),
    tx('Supernova: Only for Heavy Stars', 640, 190, 50, 'lemon', at=c(OS + 1.1), until=c(NO - 0.1)),
    dict(t='bar', x=290, y=380, w=700, h=46, f=1, label='A Star That Explodes', color='grape', at=c(OS + 0.4)),
    dict(t='bar', x=290, y=540, w=700, h=46, f=[[c(w('far heavier')), 0.02], [c(w('far heavier') + 1.0), 0.12]], label='Our Sun', color='lemon', at=c(w('far heavier') - 0.2)),
    tx('Just a Slow, Enormous Swelling', 640, 190, 54, 'tangerine', at=c(NO)),
    cap('NASA', c(OS)),
    ch('stella', 1080, 960, 240, [[0, 'worried'], [c(NE), 'amazed'], [c(NO), 'happy']]),
], bg='space')

c, w = cw('S30')
GU, IM, MR = w('Going up'), w('Imagine'), w('melt rock')
scene('S30', [
    dict(t='x004_core', x=[[0, 1480], [c(0.3), 1480], [c(IM + 1.8), 1560]], y=[[0, 480], [c(IM + 1.8), 660]], R=[[0, 290], [c(IM + 1.8), 740], [c(w.end() - 0.2), 790]],
         core=70, age=3, cut=0, ident='giant'),
    dict(t='x004_lava', x=960, y=540, k=[[0, 0], [c(w('glowing wall')), 0.05], [c(MR - 0.8), 0.15], [c(MR + 1.4), 1]], at=0, enter='fade', ident='lava'),
    tx('Like a Glowing Wall', 480, 220, 54, 'tangerine', at=c(w('glowing wall')), until=c(MR - 0.3)),
    tx('Hot Enough\nto Melt Rock', 480, 240, 58, 'lemon', at=c(MR)),
    badge(480, 360, at=c(MR + 0.6), s='rough calculation'),
    tx("Earth Hasn't Been\nTouched Yet", 480, 480, 46, 'paper', at=c(w("hasn't touched"))),
    ch('ollie', 290, 960, 270, [[0, 'amazed'], [c(MR), 'scared']], motion=[[0, 'idle'], [c(MR), 'shake'], [c(MR + 1.2), 'idle']], at=c(w('standing on Earth'))),
    ch('stella', 620, 960, 250, [[0, 'worried'], [c(w('cooking it')), 'shocked']]),
    doors_close(c, w, '5 or 6 Billion Years', then=('big one', 'Next: The Big One')),
], bg='space', floor=False)

# ================================================================ 6. Tug of War
OX, OY, OF = 760, 420, 0.72      # orbit view centre and flattening
A0, SPD = 20, 9                   # Earth's angle and degrees per second, shared by bulge and orbit
LBL = lambda **k: [tx('Tide', 315, 640, 46, 'red', **k), tx('Wind', 1605, 640, 46, 'aqua', **k)]
c, w = cw('S31')
scene('S31', [
    dict(t='x004_wind', x=OX, y=OY, r0=170, r1=430, flat=OF, k=[[c(w('strong wind')) - 0.02, 0], [c(w('strong wind') + 1.0), 1]], at=c(w('strong wind') - 0.4), enter='fade', ident='wind'),
    *around(sun(OX, OY, 170, 3, baSpeed=SPD, baFlat=OF, a0=A0, bulge=0, ident='giant6'), 'orbit', R=330, r=26, flat=OF, a0=A0, speed=SPD),
    rope(0),
    *LBL(at=c(w('tug of war'))),
    dict(t='bar', x=1230, y=220, w=520, h=44, f=[[0, 1], [c(w('a third')), 1], [c(w('a third') + 1.4), 0.67]], label="Sun's Mass", val=[[0, ''], [c(w('a third') + 1.0), '1/3 Gone']],
         color='lemon', at=c(w('it loses'))),
    team('bo', 0, [[0, 'neutral'], [c(w('tug of war')), 'excited']], entrance='none'),
    team('reggie', 0, [[0, 'neutral'], [c(w('tug of war')), 'proud']], entrance='none'),
    team('ollie', 0, [[0, 'neutral'], [c(w('tug of war')), 'excited']], entrance='none'),
    team('kiki', 0, [[0, 'happy'], [c(w('strong wind')), 'excited']], entrance='none'),
    doors_open(c, w, 'Red Giant'),
], bg='space')

c, w = cw('S32')
DO, LS = w('drift outward'), w('Less mass')
M32 = [[0, 0], [c(DO), 0], [c(DO + 1.6), 0.35]]
scene('S32', [
    dict(t='x004_wind', x=OX, y=OY, r0=170, r1=430, flat=OF, k=1, ident='wind'),
    *around(sun(OX, OY, [[0, 170], [c(LS), 170], [c(LS + 1.2), 160]], 3, baSpeed=SPD, baFlat=OF, a0=A0, bulge=0, ident='giant6'),
            'orbit', R=[[0, 330], [c(DO), 330], [c(DO + 2.0), 400]], r=26, flat=OF, a0=A0, speed=SPD),
    rope(M32), *LBL(),
    tx('Less Mass, Weaker Gravity', 1450, 200, 48, 'lemon', at=c(LS)),
    tx('Earth Drifts Out', 1450, 290, 46, 'aqua', at=c(DO)),
    team('bo', M32, [[0, 'excited'], [c(DO + 0.5), 'worried']]),
    team('reggie', M32, [[0, 'proud'], [c(DO + 0.5), 'shocked']]),
    team('ollie', M32, [[0, 'excited'], [c(w('escape')), 'happy']]),
    team('kiki', M32, [[0, 'excited'], [c(w('escape')), 'happy']]),
], bg='space')

c, w = cw('S33')
DR, RB = w('steals its energy'), w('raises a bulge')
M33 = [[0, 0.35], [c(DR), 0.35], [c(DR + 1.6), -0.3]]
scene('S33', [
    dict(t='x004_wind', x=OX, y=OY, r0=170, r1=430, flat=OF, k=[[0, 1], [c(w('the tide')), 0.4]], ident='wind'),
    *around(sun(OX, OY, 160, 3, baSpeed=SPD, baFlat=OF, a0=A0, bulge=[[c(RB), 0], [c(RB + 1.4), 1.4]], ident='giant6'),
            'orbit', R=[[0, 400], [c(DR), 400], [c(DR + 2.2), 300]], r=26, flat=OF, a0=A0, speed=SPD),
    rope(M33), *LBL(),
    tx('A Bulge on the Sun', 1450, 200, 48, 'flamingo', at=c(RB)),
    tx('It Drags Earth In', 1450, 290, 46, 'flamingo', at=c(DR)),
    team('bo', M33, [[0, 'worried'], [c(w('tugs back')), 'happy']]),
    team('reggie', M33, [[0, 'shocked'], [c(w('tugs back')), 'proud']]),
    team('ollie', M33, [[0, 'happy'], [c(DR), 'shocked']]),
    team('kiki', M33, [[0, 'excited'], [c(DR), 'worried']]),
], bg='space')

c, w = cw('S34')
EA, WA, WH = w('escape against'), w('Wind against'), w('whichever')
M34 = [[0, -0.3], [c(EA), -0.3], [c(EA + 1.2), 0.2], [c(WA + 0.4), -0.15], [c(WH + 0.6), 0.08], [c(w('fate')), 0]]
scene('S34', [
    dict(t='x004_wind', x=OX, y=OY, r0=170, r1=430, flat=OF, k=0.4, ident='wind'),
    *around(sun(OX, OY, 160, 3, baSpeed=SPD, baFlat=OF, a0=A0, bulge=1.4, ident='giant6'),
            'orbit', R=[[0, 300], [c(EA + 1.2), 360], [c(WA + 0.4), 320], [c(WH + 0.6), 345]], r=26, flat=OF, a0=A0, speed=SPD),
    rope(M34), *LBL(),
    tx('Wind vs Tide', 1450, 240, 76, 'lemon', at=c(WA)),
    team('bo', M34, 'excited'), team('reggie', M34, 'proud'),
    team('ollie', M34, [[0, 'worried'], [c(EA + 0.6), 'excited']]), team('kiki', M34, [[0, 'worried'], [c(EA + 0.6), 'happy']]),
], bg='space')

c, w = cw('S35')
WZ, TI = w('races outward'), w('Titan')
scene('S35', [
    dict(t='circle', x=240, y=460, r=[[c(w('the warm zone')), 190], [c(WZ), 220], [c(WZ + 3.0), 1450]], stroke='aqua', w=70, o=0.28, at=c(w('the warm zone') - 0.2)),
    sun([[0, OX], [c(0.2), OX], [c(1.8), 240]], [[0, OY], [c(1.8), 460]], [[0, 160], [c(1.8), 105]], 3, bulge=[[0, 1.4], [c(1.8), 0]], ident='giant6'),
    tx('The Warm Zone Moves Out', 960, 150, 54, 'paper', at=c(w('the warm zone')), until=c(TI - 0.5)),
    planet('neptune', 1430, 440, 46, at=c(w('past Neptune') - 1.0)),
    tx('Neptune', 1430, 540, 38, 'paper', at=c(w('past Neptune') - 0.8)),
    planet('saturn', 800, 430, 78, ring=True, at=c(TI - 0.4)),
    planet('titan', 1040, 510, 38, at=c(TI - 0.2), ident='titan'),
    tx('Titan', 1040, 595, 40, 'tangerine', at=c(TI)),
    tx('Could Titan Thaw?', 960, 150, 56, 'lemon', at=c(w('could thaw') - 0.2)),
    badge(960, 240, at=c(w('speculation')), s='speculation'),
    icon('rocket', 1390, 840, 130, at=c(w('packing') - 0.4)),
    cap('Lorenz, Lunine & McKay (1997)', c(w('Some scientists'))),
    ch('kiki', 1640, 950, 260, [[0, 'happy'], [c(TI), 'amazed'], [c(w('packing')), 'excited']]),
], bg='space')

c, w = cw('S36')
WW0 = w('who wins')
M36 = [[0, 0], [c(WW0), 0], [c(WW0 + 0.8), 0.12], [c(w('For a long')), -0.08], [c(w('thought they knew')), 0]]
scene('S36', [
    sun(240, [[0, 460], [c(1.0), 360]], 105, 3, ident='giant6'),
    rope(M36), *LBL(),
    tx('Who Wins?', 960, 420, 110, 'lemon', at=c(WW0)),
    team('bo', M36, 'excited'), team('reggie', M36, 'proud'), team('ollie', M36, [[0, 'excited'], [c(w('For a long')), 'thinking']]),
    team('kiki', M36, [[0, 'happy'], [c(WW0), 'worried']]),
    doors_close(c, w, 'Red Giant'),
], bg='space')

# ================================================================ 7. The Old Answer
c, w = cw('S37')
TW = w('In their model')
M37 = [[0, 0], [c(TW), 0], [c(TW + 1.4), -1]]
scene('S37', [
    sun(960, 370, 150, 3, ident='giant7'),
    dict(t='paper', x=1500, y=390, w=250, h=310, title='2008 Model', lines=5, k=[[c(w('published')), 0], [c(w('published') + 1.6), 1]], at=c(w('published') - 0.2), enter='fade'),
    tx('About 7.5 Billion Years From Now', 960, 120, 58, 'paper', at=c(w('seven and a half'))),
    rope(M37), *LBL(),
    tx('The Tide Wins', 960, 660, 68, 'flamingo', at=c(TW)),
    team('bo', M37, [[0, 'neutral'], [c(w('Klaus')), 'proud'], [c(TW), 'excited']], entrance='none'),
    name_tag('Klaus-Peter Schröder', 380, 420, at=c(w('Klaus'))),
    team('reggie', M37, [[0, 'neutral'], [c(w('Robert')), 'proud'], [c(TW), 'excited']], entrance='none'),
    name_tag('Robert Connon Smith', 380, 500, at=c(w('Robert'))),
    team('ollie', M37, [[0, 'neutral'], [c(TW), 'shocked']], entrance='none'),
    team('kiki', M37, [[0, 'neutral'], [c(TW), 'scared']], entrance='none'),
    cap('Schröder & Smith (2008)', c(w('In 2008'))),
    doors_open(c, w, '7.5 Billion Years'),
], bg='space')

c, w = cw('S38')
ME, VE = w('Mercury'), w('Then Venus')
G0 = c(0.1); G1 = c(1.9)
scene('S38', [
    planet('mercury', [[0, 1060], [c(ME + 0.3), 1060], [c(ME + 2.6), 640]], 440, 20, at=c(ME - 0.3), until=c(ME + 3.0)),
    planet('venus', [[0, 1180], [c(VE + 0.2), 1180], [c(VE + 2.4), 660]], 580, 34, at=c(VE - 0.3), until=c(VE + 2.8)),
    sun([[0, 960], [G0, 960], [G1, 420]], [[0, 370], [G0, 370], [G1, 520]], [[0, 150], [G0, 150], [G1, 330]], 3, ident='giant7'),
    dict(t='burst', x=755, y=440, r=80, color='lemon', at=c(ME + 1.8), sfx=[[c(ME + 1.8), 'impact', 4]]),
    dict(t='burst', x=755, y=580, r=110, color='lemon', at=c(VE + 1.7), sfx=[[c(VE + 1.7), 'impact', 4]]),
    tx('Mercury: Gone', 1300, 200, 54, 'paper', at=c(ME + 1.8)),
    tx('Venus: Gone', 1300, 290, 54, 'paper', at=c(VE + 1.7)),
    earth(1330, 700, 50, ident='earth7', at=c(ME)),
    ch('ollie', 1640, 920, 250, [[0, 'shocked'], [c(ME + 2.1), 'scared'], [c(VE + 1.9), 'sad']], **FLOAT),
], bg='space', floor=False)

c, w = cw('S39')
CA, TH = w('caught by'), w('two hundred')
scene('S39', [
    sun([[0, 420], [c(CA - 0.6), 420], [c(CA + 2.4), 60]], [[0, 520], [c(CA - 0.6), 520], [c(CA + 2.4), 640]], [[0, 330], [c(CA - 0.6), 330], [c(CA + 2.4), 1100], [c(w.end() - 0.1), 1170]], 3, ident='giant7'),
    earth(1330, 700, 50, glow=[[c(CA + 1.6), 0], [c(CA + 2.6), 0.7]], ident='earth7'),
    tx("Earth's Turn", 1520, 150, 60, 'lemon', at=c(w('our turn'))),
    tx('200 Times Wider\nThan Today', 1520, 270, 48, 'paper', at=c(TH)),
    sun(1520, 390, 6, 0, ident='today7', at=c(TH + 0.6)),
    tx("Today's Sun, to Scale", 1520, 440, 34, 'lemon', at=c(TH + 0.9)),
    ch('ollie', 1640, 920, 250, [[0, 'sad'], [c(w('our turn')), 'scared'], [c(CA + 2.0), 'shocked']], **FLOAT),
], bg='space', floor=False)

c, w = cw('S40')
PL, TG, BA = w('plough through'), w('thin gas'), w('breaks apart')
scene('S40', [
    sun(60, 640, [[0, 1170], [c(TG + 1.5), 1200]], [[0, 3], [c(TG), 3], [c(TG + 1.5), 2.6]], ident='giant7'),
    dict(t='x004_fog', x=560, y=540, r=700, k=[[c(TG), 0], [c(TG + 1.5), 0.8]], at=c(TG - 0.2), enter='fade'),
    tx('In a Flash?', 1520, 170, 60, 'paper', at=c(w('imagine')), until=c(TG - 0.2)),
    tx('Thin Gas,\nSlow Drag', 1520, 200, 60, 'lemon', at=c(TG)),
    earth([[0, 1330], [c(PL), 1330], [c(w('spiralling')), 1040], [c(w('until it breaks')), 700]], [[0, 700], [c(PL), 700], [c(w('spiralling')), 470], [c(w('until it breaks')), 560]],
          [[0, 50], [c(w('until it breaks')), 46]], glow=[[0, 0.7], [c(w('getting hotter')), 0.7], [c(w('until it breaks')), 1]],
          opacity=[[c(BA - 0.1), 1], [c(BA + 0.5), 0]], ident='earth7'),
    dict(t='x004_shards', x=700, y=560, r=80, k=[[c(BA), 0], [c(w('part of the Sun') + 1.0), 1]], at=c(BA - 0.1), enter='fade', sfx=[[c(BA), 'impact', 4]]),
    ch('ollie', 1640, 920, 250, [[0, 'shocked'], [c(TG), 'worried'], [c(BA), 'sad']], **FLOAT),
    ch('bo', 1360, 960, 220, [[0, 'sad'], [c(BA), 'shocked']], **FLOAT, at=c(w('getting hotter') - 0.6), entrance='none', enter='fade'),
], bg='space', floor=False)

c, w = cw('S41')
GA, LF = w('To get away'), w('a little farther')
scene('S41', [
    dict(t='paper', x=460, y=530, w=420, h=500, title='The Textbook', lines=6, k=[[c(w('textbook')), 0], [c(w('textbook') + 1.6), 1]], at=c(w('textbook') - 0.4), enter='fade'),
    tx('The Textbook Ending', 960, 140, 60, 'lemon', at=c(w('textbook'))),
    dict(t='line', x=860, y=500, dx=900, w=5, secs=1.0, at=c(GA)),
    sun(860, 500, 60, 3, ident='mini7', at=c(GA)),
    earth(1480, 500, 30, dry=1, ident='mini7e', at=c(GA + 0.3)),
    tx('Earth', 1480, 575, 38, 'paper', at=c(GA + 0.5)),
    dict(t='line', x=1600, y=350, dy=300, w=5, dashed=True, color='aqua', secs=0.8, at=c(LF)),
    tx('Safe', 1690, 430, 46, 'aqua', at=c(LF)),
    tx('Just a Little Farther Out', 1480, 720, 48, 'aqua', at=c(LF + 0.4)),
    ch('bo', 900, 960, 250, [[0, 'sad'], [c(GA), 'thinking'], [c(LF), 'sad']]),
], bg='space', morph=True)

# ================================================================ 8. Caught in the Act
c, w = cw('S42')
BR = w('a hundred times')
scene('S42', [
    sun(700, 420, [[0, 30], [c(BR - 0.3), 30], [c(BR + 1.2), 80]], [[0, 2.5], [c(BR - 0.3), 2.5], [c(BR + 1.2), 1.2]], ident='zstar'),
    dict(t='burst', x=700, y=420, r=240, color='lemon', at=c(BR), sfx=[[c(BR), 'big', 5]]),
    tx('Planets Really Fall Into Stars', 960, 130, 60, 'paper', at=c(w('Planets really'))),
    tx('Thousands of Light-Years Away', 700, 650, 44, 'paper', at=c(w('thousands of light'))),
    tx('100 Times Brighter, in Days!', 700, 740, 54, 'lemon', at=c(BR)),
    icon('telescope', 420, 877, 150),
    ch('tess', 1500, 950, 280, [[0, 'happy'], [c(w('spotted')), 'thinking'], [c(BR), 'amazed']], pose=[[0, None], [c(w('spotted')), 'pointL'], [c(BR + 2), None]], at=c(w('In 2023'))),
    name_tag('Kishalay De', 1500, 1010, at=c(w('Kishalay'))),
    cap('MIT (2023)', c(w('Kishalay'))),
], bg='space')

c, w = cw('S43')
DV, SU, DU = w('diving'), w('swollen up'), w('dusty')
scene('S43', [
    dict(t='x004_nebula', dust=True, x=700, y=420, r=260, k=[[c(DU), 0], [c(DU + 2.0), 1]], o=0.9, at=c(DU - 0.2), enter='fade', ident='dust'),
    planet('jupiter', [[0, 1080], [c(DV - 0.6), 1080], [c(DV + 1.4), 705]], [[0, 250], [c(DV - 0.6), 250], [c(DV + 1.4), 415]], 36, at=c(w('planet about') - 0.3), until=c(DV + 1.9)),
    sun(700, 420, 80, 1.2, ident='zstar'),
    dict(t='burst', x=740, y=400, r=160, color='lemon', at=c(DV + 1.2), sfx=[[c(DV + 1.2), 'impact', 5]]),
    tx('A Planet the Size of Jupiter', 960, 130, 58, 'paper', at=c(w('size of Jupiter'))),
    tx('Dusty Afterglow', 700, 740, 48, 'tangerine', at=c(DU)),
    dict(t='x004_g', **{'as': 'bubble'}, x=1380, y=420, w=460, h=300, tail=1, at=c(w('At first')), ident='bubble', enter='fade'),
    sun(1380, 420, [[c(SU), 30], [c(SU + 1.2), 82]], 3, ident='bubsun', at=c(w('At first') + 0.3)),
    ch('tess', 1500, 950, 270, [[0, 'amazed'], [c(DV + 1.4), 'shocked'], [c(w('At first')), 'thinking']]),
], bg='space')

c, w = cw('S44')
SP, SH, TD = w('Surprise'), w('orbit had'), w('too dim')
scene('S44', [
    dict(t='x004_nebula', dust=True, x=700, y=420, r=260, k=1, o=[[0, 0.9], [c(w('James Webb')), 0.9], [c(SP), 0]], ident='dust', until=c(SP + 0.1)),
    dict(t='x004_fall', x=700, y=420, r=260, ident='fall', k=[[c(SH), 0], [c(w('fell in')), 0.86]], at=c(SH - 0.2), enter='fade'),
    sun(700, 420, [[0, 80], [c(TD), 80], [c(TD + 1.0), 44]], [[0, 1.2], [c(TD + 1.0), 2.2]], ident='zstar'),
    dict(t='x004_g', **{'as': 'bubble'}, x=1380, y=420, w=460, h=300, tail=1, ident='bubble', until=c(SP)),
    sun(1380, 420, 82, 3, ident='bubsun', until=c(SP)),
    dict(t='burst', x=1380, y=420, r=220, color='paper', at=c(SP), sfx=[[c(SP), 'impact', 5]]),
    dict(t='x004_webb', x=290, y=330, s=120, at=c(w('James Webb') - 0.3), enter='fade'),
    tx('Webb Telescope', 290, 585, 38, 'paper', at=c(w('James Webb'))),
    tx('Not a Red Giant!', 1380, 330, 64, 'flamingo', at=c(w('not a swollen'))),
    tx('Too Dim for That', 1380, 420, 46, 'paper', at=c(TD)),
    tx('Dragged In by Tides', 1380, 540, 54, 'lemon', at=c(w('dragged in'))),
    cap('Lau et al. (2025)', c(w('James Webb'))),
    ch('bo', 640, 950, 250, [[0, 'happy'], [c(SP), 'amazed'], [c(SH), 'thinking']], at=c(w('Ryan Lau') - 0.3)),
    name_tag('Ryan Lau', 640, 1010, at=c(w('Ryan Lau'))),
    ch('tess', 1500, 950, 270, [[0, 'thinking'], [c(SP), 'shocked'], [c(w('dragged in')), 'amazed']]),
], bg='space')

c, w = cw('S45')
WM, HS = w('Which makes'), w('How strong')
scene('S45', [
    dict(t='x004_fall', x=700, y=420, r=260, ident='fall', k=[[0, 0.86], [c(1.6), 1]], until=c(WM)),
    sun([[0, 700], [c(WM), 700], [c(WM + 1.6), 960]], [[0, 420], [c(WM), 420], [c(WM + 1.6), 400]], [[0, 44], [c(WM), 44], [c(WM + 1.6), 100], [c(HS), 100], [c(HS + 1.4), 150]], [[0, 2.2], [c(WM), 2.2], [c(WM + 1.6), 3]], ident='zstar'),
    tx('Tides Can Kill Planets', 960, 140, 64, 'flamingo', at=c(w('So tides')), until=c(HS - 0.2)),
    tx('How Strong Are the Tides?', 960, 140, 68, 'lemon', at=c(HS)),
    ch('bo', 640, 950, 250, [[0, 'thinking'], [c(HS), 'worried']]),
    ch('tess', 1500, 950, 270, [[0, 'amazed'], [c(HS), 'thinking']]),
], bg='space')

# ================================================================ 9. The New Answer
c, w = cw('S46')
scene('S46', [
    sun(960, 380, 150, 3, ident='giant9'),
    tx('The New Study, June 2026', 960, 120, 60, 'lemon', at=c(w('new study'))),
    dict(t='paper', x=1480, y=430, w=300, h=360, title='Tides in Giants', lines=5, k=[[c(w('more detailed')), 0], [c(w('giant stars')), 1]], at=c(w('used a')), enter='fade'),
    ch('kiki', 960, 950, 270, [[0, 'happy'], [c(w('more detailed')), 'proud']], at=c(w('Mats'))),
    name_tag('Mats Esseldeurs', 960, 1010, at=c(w('Mats') + 0.3)),
    tx('With Colleagues in\nBelgium and France', 460, 440, 42, 'paper', at=c(w('colleagues'))),
    cap('Esseldeurs et al., A&A (2026)', c(w('June 2026'))),
], bg='space')

c, w = cw('S47')
GE, WK, CE = w('gentler'), w('weaker'), w('changes everything')
M47 = [[0, 0], [c(GE), 0], [c(GE + 1.4), 0.35]]
scene('S47', [
    sun(960, 380, 150, 3, ident='giant9', bulge=[[0, 0], [c(w('The tides inside')), 0], [c(w('The tides inside') + 1.0), 1.4], [c(WK), 1.4], [c(WK + 1.4), 0.4]], ba=180),
    tx('Tides: Weaker Than Thought', 960, 120, 64, 'lemon', at=c(WK)),
    rope(M47), *LBL(),
    tx('Gentler Drag on Earth', 960, 660, 50, 'aqua', at=c(GE)),
    team('bo', M47, [[0, 'proud'], [c(GE + 0.3), 'shocked']]),
    team('reggie', M47, [[0, 'proud'], [c(GE + 0.3), 'worried']]),
    team('ollie', M47, [[0, 'worried'], [c(CE), 'excited']]),
    team('kiki', M47, [[0, 'proud'], [c(CE), 'excited']]),
], bg='space')

c, w = cw('S48')
HM = w('How much mass')
scene('S48', [
    sun(960, 380, 150, 3, ident='giant9', bulge=0.4, ba=180),
    tx("It's All About the Wind", 960, 120, 60, 'aqua', at=c(w("It's the wind")), until=c(HM - 0.1)),
    tx('How Much Mass Will the Sun Lose?', 960, 120, 58, 'lemon', at=c(HM)),
    dict(t='x004_wind', x=960, y=380, r0=140, r1=330, flat=0.75, k=[[c(w("It's the wind")), 0], [c(w("It's the wind") + 1.2), 1]], at=c(w("It's the wind") - 0.1), enter='fade'),
    rope(0.35),
    tx('Tide', 315, 640, 46, 'red'), tx('Wind', 1605, 640, 46, 'aqua', scale=[[0, 1], [c(w("It's the wind")), 1], [c(w("It's the wind") + 0.6), 1.3]]),
    sun(1580, 330, 34, 3, ident='puppis', at=c(w('looked at a star') - 0.2)),
    tx('Living It Right Now', 1580, 430, 42, 'paper', at=c(w('living it'))),
    team('bo', 0.35, 'worried'), team('reggie', 0.35, 'worried'),
    team('ollie', 0.35, [[0, 'excited'], [c(HM), 'thinking']]), team('kiki', 0.35, [[0, 'happy'], [c(w('living it')), 'amazed']]),
], bg='space')

c, w = cw('S49')
TWN = w('perfect twin')
scene('S49', [
    dict(t='x004_wind', x=960, y=440, r0=190, r1=390, flat=0.78, k=[[c(w('old giant')), 0], [c(w('old giant') + 1.4), 1]], at=c(w('old giant') - 0.2), enter='fade', ident='pwind'),
    sun([[0, 1580], [c(0.3), 1580], [c(2.0), 960]], [[0, 330], [c(0.3), 330], [c(2.0), 440]], [[0, 34], [c(0.3), 34], [c(2.0), 200]], 3, ident='puppis'),
    tx('L2 Puppis', 960, 120, 64, 'paper', at=c(w('L2 Puppis'))),
    tx('200 Light-Years\nAway', 400, 420, 44, 'paper', at=c(w('two hundred'))),
    dict(t='x004_alma', x=400, y=950, s=100, aim=[[c(w('ALMA') - 0.4), 0], [c(w('ALMA') + 1.2), 1]], at=c(w('ALMA') - 0.4), enter='fade'),
    tx('ALMA, Chile', 400, 720, 40, 'paper', at=c(w('ALMA'))),
    tx('About 10 Billion Years Old', 960, 800, 50, 'lemon', at=c(w('ten billion'))),
    sun(1430, 380, 54, 0, ident='young', at=c(TWN - 1.6)),
    sun(1640, 380, 54, 0, ident='ours', at=c(TWN - 0.6)),
    tx('Twins, 5 Billion Years Ago', 1535, 510, 40, 'lemon', at=c(TWN - 0.6)),
    cap('KU Leuven (2016)', c(w('Astronomers studied'))),
    ch('stella', 1600, 950, 270, [[0, 'happy'], [c(w('ten billion')), 'amazed'], [c(TWN), 'love']], at=c(w('Astronomers studied'))),
], bg='space', morph=True)

c, w = cw('S50')
AT, IO = w('a third'), w('In other words')
scene('S50', [
    dict(t='x004_wind', x=960, y=440, r0=190, r1=390, flat=0.78, k=1, ident='pwind'),
    *around(sun(960, 440, [[0, 200], [c(AT), 200], [c(AT + 1.6), 175]], 3, ident='puppis'), 'porbit', at=c(w('orbiting') - 0.4), R=400, r=28, k='neptune', flat=0.3, a0=200, speed=22),
    dict(t='bar', x=1300, y=220, w=480, h=44, f=[[0, 1], [c(AT), 1], [c(AT + 1.6), 0.67]], label='Mass', val=[[0, ''], [c(AT + 1.0), '1/3 Gone']], color='lemon', at=c(w('Since then'))),
    tx('Most Likely a Planet', 960, 760, 48, 'paper', at=c(w('most likely')), until=c(IO - 0.1)),
    tx('A Preview of Our Sun', 960, 790, 64, 'lemon', at=c(IO + 0.4)),
    tx('L2 Puppis', 960, 120, 64, 'paper'),
    ch('stella', 1600, 950, 270, [[0, 'love'], [c(AT), 'amazed'], [c(w('preview')), 'excited']]),
], bg='space')

c, w = cw('S51')
WW, TT, ES, RE = w('If the wind'), w('If the Sun loses'), w('Earth is swallowed'), w('The researchers')
M51 = [[0, 0.35], [c(w('gets away')), 0.35], [c(w('survives')), 1], [c(TT), 1], [c(ES), -1], [c(RE), -1], [c(w('likely') + 1.2), 0.45]]
scene('S51', [
    *around(sun(960, [[0, 440], [c(0.2), 440], [c(1.8), 420]], [[0, 175], [c(0.2), 175], [c(1.8), 100]], 3, ident='puppis'), 'eorbit', at=c(0.3),
            R=[[0, 230], [c(w('gets away')), 230], [c(w('survives')), 340], [c(TT), 340], [c(ES), 90], [c(RE), 90], [c(w('likely') + 1.2), 310]],
            o=[[c(ES - 0.4), 1], [c(ES + 0.2), 0], [c(RE), 0], [c(RE + 0.8), 1]], r=26, flat=0.5, a0=10, speed=14),
    dict(t='burst', x=960, y=420, r=170, color='lemon', at=c(ES), sfx=[[c(ES), 'impact', 4]]),
    tx('Earth Gets Away!', 960, 130, 64, 'aqua', at=c(w('gets away')), until=c(WW - 0.1)),
    tx('Wind Wins: Earth Escapes', 960, 130, 58, 'aqua', at=c(WW), until=c(TT - 0.2)),
    tx('Tide Wins: Earth Is Swallowed', 960, 130, 58, 'flamingo', at=c(TT), until=c(RE - 0.2)),
    tx('Survival: Likely, Not Certain', 960, 130, 60, 'lemon', at=c(RE)),
    badge(1590, 130, at=c(w('likely')), s='model'),
    rope(M51), *LBL(),
    team('bo', M51, [[0, 'worried'], [c(w('the tide wins')), 'excited'], [c(RE), 'neutral']]),
    team('reggie', M51, [[0, 'worried'], [c(w('the tide wins')), 'proud'], [c(RE), 'neutral']]),
    team('ollie', M51, [[0, 'thinking'], [c(w('survives')), 'excited'], [c(TT), 'worried'], [c(w('likely')), 'happy']]),
    team('kiki', M51, [[0, 'amazed'], [c(w('survives')), 'happy'], [c(TT), 'scared'], [c(w('likely')), 'happy']]),
], bg='space')

c, w = cw('S52')
SL, SC = w('still lost'), w('scorched')
orb = lambda ident, half, **k: dict(t='x004_orbit', x=960, y=460, half=half, flat=0.5, ident=ident + half, enter='fade', **k)
RINGS = [('mc', dict(R=190, r=14, k='mercury', a0=60, speed=24, o=[[c(SL), 1], [c(SL + 1.0), 0]])),
         ('vn', dict(R=265, r=20, k='venus', a0=200, speed=18, o=[[c(SL + 0.3), 1], [c(SL + 1.4), 0]])),
         ('eorbit', dict(R=[[0, 310], [c(1.5), 370]], r=26, k='earth', a0=10, speed=14, dry=[[c(SC), 0], [c(SC + 1.4), 1]])),
         ('ma', dict(R=500, r=20, k='mars', a0=130, speed=9, at=c(w('Mars') - 0.2)))]
scene('S52', [
    *[orb(i, 'back', **k) for i, k in RINGS],
    sun(960, [[0, 420], [c(0.3), 420], [c(1.8), 460]], [[0, 100], [c(0.3), 100], [c(1.8), 115]], 3, ident='puppis'),
    *[orb(i, 'front', **k) for i, k in RINGS],
    tx('Mercury and Venus: Lost', 960, 130, 58, 'flamingo', at=c(SL), until=c(w('Mars') - 0.2)),
    tx('Mars: A Good Chance', 960, 130, 58, 'tangerine', at=c(w('Mars')), until=c(w('And even'))),
    tx('Earth: Scorched and Lifeless', 960, 130, 58, 'paper', at=c(SC)),
    ch('ollie', 1590, 950, 250, [[0, 'happy'], [c(SL), 'worried'], [c(w('Mars')), 'happy'], [c(SC), 'sad']]),
    ch('kiki', 330, 950, 250, [[0, 'happy'], [c(SL), 'sad'], [c(w('Mars')), 'happy'], [c(SC), 'worried']]),
], bg='space')

c, w = cw('S53')
GR, ST, TS = w('far beyond'), w('still there'), w('two stars')
scene('S53', [
    *around(sun(740, 470, 85, 2.6, ident='baekdu'), 'halla', R=262, r=26, k='jupiter', flat=0.45, a0=30, speed=14),
    dict(t='circle', x=740, y=470, r=[[c(GR), 90], [c(GR + 1.6), 296]], stroke='red', w=6, dashed=True, o=0.9, at=c(GR), until=c(ST)),
    tx('Halla, the Survivor', 960, 120, 62, 'lemon', at=c(w('called Halla'))),
    tx('Baekdu', 740, 690, 40, 'paper', at=c(w('called Baekdu')), until=c(GR - 0.2)),
    tx('It Should Have Been Swallowed', 740, 835, 46, 'flamingo', at=c(GR + 0.8), until=c(ST - 0.1)),
    tx('Still There!', 740, 720, 60, 'aqua', at=c(ST)),
    dict(t='bubble', x=1430, y=400, w=440, h=280, tail=1, at=c(w('One idea') - 0.2)),
    sun([[c(TS), 1350], [c(w('merged') + 0.6), 1430]], 370, 44, 1.4, ident='m1', at=c(TS)),
    sun([[c(TS), 1510], [c(w('merged') + 0.6), 1430]], 370, 36, 2.2, ident='m2', at=c(TS)),
    dict(t='burst', x=1430, y=370, r=110, color='lemon', at=c(w('merged') + 0.6)),
    tx('Two Stars Merged?', 1430, 490, 38, 'paper', at=c(w('merged'))),
    cap('University of Hawaii (2023)', c(w('Astronomers have'))),
    ch('kiki', 1600, 950, 270, [[0, 'happy'], [c(ST), 'amazed'], [c(w('Nobody is sure')), 'confused'], [c(w('One idea')), 'thinking']]),
], bg='space', morph=True)

# ================================================================ 10. After the Meal
c, w = cw('S54')
HF, SB, HE = w('helium flash'), w('shrinks back'), w('hot enough')
scene('S54', [
    dict(t='x004_core', x=960, y=500, R=[[0, 300], [c(SB), 300], [c(SB + 2.0), 190]], core=[[0, 80], [c(HE), 80], [c(HE + 1.0), 100]],
         age=[[0, 3], [c(SB), 3], [c(SB + 2.0), 2.2]], ash=1, fuse=0, glow=[[c(HE), 0], [c(HE + 1.0), 1]], cut=1, ident='core10'),
    dict(t='burst', x=960, y=500, r=260, color='lemon', at=c(HF), sfx=[[c(HF), 'big', 5]]),
    tx('Top Floor', 960, 110, 60, 'paper', at=c(w('Top floor')), until=c(HF - 0.1)),
    tx('The Helium Flash!', 960, 110, 64, 'lemon', at=c(HF)),
    ch('tess', 1600, 950, 280, [[0, 'happy'], [c(HF), 'shocked'], [c(SB), 'happy']], entrance='none'),
    doors_open(c, w, 'Top Floor'),
], bg='space')

c, w = cw('S55')
LG, SO, DA, PN = w('lets go'), w('swells one'), w('drift away'), w('planetary nebula')
scene('S55', [
    dict(t='x004_nebula', x=960, y=500, r=345, k=[[c(LG), 0], [c(PN), 1]], at=c(LG - 0.2), enter='fade', ident='nebula'),
    dict(t='x004_core', x=960, y=500, R=[[0, 190], [c(SO), 190], [c(SO + 1.6), 300], [c(LG), 300], [c(DA + 1.0), 40]],
         core=[[0, 100], [c(LG), 100], [c(DA + 1.0), 30]], age=[[0, 2.2], [c(SO + 1.6), 3], [c(LG), 3], [c(DA + 1.0), 0.6]],
         ash=1, fuse=0, glow=1, cut=[[0, 1], [c(LG), 1], [c(LG + 1.0), 0]], ident='core10'),
    tx('The Last Swelling', 960, 110, 60, 'flamingo', at=c(SO), until=c(LG - 0.1)),
    tx('A Planetary Nebula', 960, 110, 64, 'aqua', at=c(PN)),
    tx('Shines for\n10,000 Years', 360, 480, 46, 'lemon', at=c(w('shining for'))),
    cap('University of Manchester (2018)', c(PN)),
    ch('tess', 1600, 950, 280, [[0, 'happy'], [c(LG), 'amazed'], [c(PN + 0.8), 'love']]),
], bg='space')

c, w = cw('S56')
WD, FE, JL = w('white dwarf'), w('dark, frozen'), w('Jupiter-like')
jup = dict(R=520, r=32, k='jupiter', flat=0.36, a0=-30, speed=12, at=c(JL - 0.3))
fro = dict(R=300, r=24, k='earth', flat=0.36, a0=150, speed=16, dark=0.5, at=c(FE - 0.3))
orb = lambda ident, half, k: dict(t='x004_orbit', x=960, y=500, half=half, ident=ident + half, enter='fade', **k)
scene('S56', [
    dict(t='x004_nebula', x=960, y=500, r=345, k=1, o=[[0, 1], [c(WD), 1], [c(WD + 2.0), 0.4]], ident='nebula'),
    orb('jup', 'back', jup), orb('fro', 'back', fro),
    dict(t='x004_core', x=960, y=500, R=40, core=30, age=0.6, ash=1, fuse=0, glow=1, cut=0, ident='core10', until=c(WD + 0.4)),
    planet('wd', 960, 500, 34, at=c(WD - 0.2), ident='wd'),
    orb('fro', 'front', fro), orb('jup', 'front', jup),
    tx('A White Dwarf', 960, 110, 64, 'paper', at=c(WD), until=c(JL - 0.1)),
    earth([[c(w('size of Earth') - 0.2), 1240], [c(w('size of Earth') + 1.0), 1090]], 500, 34, at=c(w('size of Earth') - 0.2), until=c(w('In 2021') + 0.6), ident='earthsize'),
    tx('As Small as Earth!', 960, 640, 46, 'lemon', at=c(w('size of Earth')), until=c(w('In 2021'))),
    tx('A Giant Planet Still Circling', 960, 110, 60, 'paper', at=c(JL), until=c(FE - 0.1)),
    tx('A Dark, Frozen Earth?', 960, 110, 64, 'aqua', at=c(FE)),
    cap('University of Tasmania (2021)', c(w('In 2021'))),
    ch('tess', 1600, 950, 270, [[0, 'love'], [c(JL), 'amazed'], [c(FE), 'happy']]),
], bg='space')

# ================================================================ 11. The Whole Ride
c, w = cw('S57')
TL, PXG = 230, 190    # timeline start and pixels per billion years


def gx(gyr):
    return round(TL + gyr * PXG)


MARKS = [('Today', 0), ('one or two', 1.5), ('three and a half', 3.5), ('five or six', 5.5), ('seven and a half', 7.5)]
ox = [[0, gx(0)]]
for k, (word, g) in enumerate(MARKS):
    if k:
        ox += [[c(w(word) - 1.6), ox[-1][1]], [c(w(word) + 0.2), gx(g)]]
T1, T3, T5, T7 = w('one or two'), w('three and a half'), w('five or six'), w('seven and a half')
scene('S57', [
    tx('The Whole Ride', 960, 140, 68, 'lemon', at=c(w('whole ride'))),
    dict(t='line', x=TL, y=540, dx=7.9 * PXG, w=6, secs=1.6, at=c(w('look at')), until=1.0),
    sun(gx(0), 420, 44, 0, ident='tl0', at=c(w('Today') - 0.2)),
    tx('Today', gx(0), 610, 36, 'paper', at=c(w('Today'))),
    dict(t='x004_range', x=gx(1.5), y=540, w=PXG, color='aqua', f=[[c(T1), 0], [c(T1 + 1.0), 1]], at=c(T1 - 0.2)),
    earth(gx(1.5), 420, 50, dry=[[c(w('oxygen crashes')), 0], [c(w('vanish')), 0.8]], ident='tl1', at=c(T1)),
    tx('1 or 2 Billion', gx(1.5), 610, 36, 'aqua', at=c(T1)),
    badge(gx(1.5), 300, at=c(w('vanish'))),
    sun(gx(3.5), 420, 52, 1, ident='tl2', at=c(T3 - 0.2)),
    tx('3.5 Billion', gx(3.5), 610, 36, 'paper', at=c(T3)),
    dict(t='x004_range', x=gx(5.5), y=540, w=PXG, color='red', f=[[c(T5), 0], [c(T5 + 1.0), 1]], at=c(T5 - 0.2)),
    sun(gx(5.5), 400, 72, 3, ident='tl3', at=c(w('red giant') - 0.4)),
    tx('5 or 6 Billion', gx(5.5), 610, 36, 'tangerine', at=c(T5)),
    dict(t='circle', x=gx(7.5), y=540, r=18, fill='lemon', at=c(T7 - 0.2)),
    tx('7.5 Billion', gx(7.5), 610, 36, 'paper', at=c(T7)),
    tx('Swallowed?', gx(7.5), 370, 44, 'flamingo', at=c(w('swallowed'))),
    tx('Or Escapes?', gx(7.5), 440, 44, 'aqua', at=c(w('might just escape'))),
    ch('ollie', ox, 950, 260, [[0, 'happy'], [c(w('oxygen crashes')), 'worried'], [c(w('hottest')), 'amazed'], [c(w('red giant')), 'shocked'], [c(w('might just escape')), 'thinking']]),
], bg='space')

c, w = cw('S58')
NW, SW8 = w("Let's not waste it"), w('So will')
RX = [('kiki', 420), ('reggie', 640), ('bo', 860), ('ollie', 1080), ('tess', 1300), ('stella', 1520)]


def ground(x):
    return round(2200 - (1400 ** 2 - (x - 960) ** 2) ** 0.5) + 6


scene('S58', [
    dict(t='x004_home', x=960, y=2200, r=1400, ident='home', at=0, enter='fade'),
    sun(1620, 260, 110, 0, ident='home_sun', at=c(w('first floor'))),
    tx('So Will the Sun Eat Earth?', 900, 140, 64, 'paper', at=c(SW8), until=c(w('right now') - 0.2)),
    dict(stamp('Maybe', 900, 290, at=c(w('Maybe')), color='lemon', size=96), until=c(w('right now'))),
    tx('About a Billion Good\nYears Still Ahead', 900, 230, 68, 'lemon', at=c(w('with roughly'))),
    badge(900, 380, at=c(w('roughly a billion') + 0.8)),
    *[ch(who, x, ground(x), 230, [[0, 'happy'], [c(w('first floor')), 'neutral'], [c(w('ground floor')), 'happy'], [c(NW), 'excited']], at=c(w(word)), entrance='peek')
      for (who, x), word in zip(RX, ['So will', 'Maybe', 'real deadline', None, 'right now', 'ground floor']) if word],
    # Ollie rode the whole timeline: he walks over from the last mark and climbs onto Earth with the others
    ch('ollie', [[0, gx(7.5)], [c(SW8 + 0.6), gx(7.5)], [c(SW8 + 3.4), 1080]], [[0, 950], [c(SW8 + 0.6), 950], [c(SW8 + 3.4), ground(1080)]],
       [[0, 260], [c(SW8 + 3.4), 230]], [[0, 'thinking'], [c(w('Maybe')), 'happy'], [c(w('first floor')), 'neutral'], [c(w('ground floor')), 'happy'], [c(NW), 'excited']]),
], bg='space', floor=False, morph=True)

# the shared ending: other videos on the left to the viewer, subscribe, keep asking the big questions
end_screen('S59')

finish_sky({1: 'violet', 2: 'blue', 3: 'teal', 4: 'violet', 5: 'red', 6: 'blue', 7: 'red', 8: 'teal', 9: 'violet', 10: 'gold', 11: 'blue'})
fit_captions()
finish_checked()
