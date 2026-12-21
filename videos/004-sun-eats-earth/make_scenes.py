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

init(__file__)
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


ROPE_Y = 880
TEAM = {'bo': 400, 'reggie': 230, 'ollie': 1520, 'kiki': 1690}


def team(who, m_keys, expr='neutral', h=230, travel=110, **k):
    """A cast member holding the rope: moves with the rope (m = -1 Tide side wins .. 1 Wind side wins)."""
    x0 = TEAM[who]
    xs = [[a, round(x0 + m * travel)] for a, m in m_keys] if isinstance(m_keys, list) else round(x0 + m_keys * travel)
    return ch(who, xs, ROPE_Y + 60, h, expr, **k)


def rope(m, **k):
    return dict(t='x004_rope', x=960, y=ROPE_Y, w=1100, m=m, travel=110, ident='rope', enter='fade', **k)


# ================================================================ 1. Hook
c, w = cw('S01')
scene('S01', [
    sun([[0, 2400], [c(w('same answer') + 0.5), 1780]], 540, 560, 3, bulge=[[c(w('swallow')), 0], [c(w('swallow') + 1.0), 1]], ba=180),
    earth(380, 500, 46),
    tx('For Decades, One Answer', 620, 150, 60, 'paper', until=c(w('In about') - 0.1)),
    tx('In About 7.5 Billion Years...', 620, 150, 60, 'paper', at=c(w('In about'))),
    tx('...the Sun Swallows Earth', 620, 240, 52, 'red', at=c(w('swallow'))),
    ch('bo', 560, 900, 230, [[0, 'neutral'], [c(w('seven and')), 'worried'], [c(w('swallow') + 0.2), 'shocked']], helmet=True, motion='float',
       at=c(w('same answer'))),
], bg='space')

c, w = cw('S02')
scene('S02', [
    sun(1780, 540, 560, 3, bulge=[[0, 1], [c(w('Nobody')), 1], [c(w('Nobody') + 1.2), 0.35]], ba=180),
    earth(380, 500, 46),
    tx('June 2026', 620, 150, 60, 'lemon', at=c(w('June'))),
    dict(t='paper', x=700, y=540, w=240, h=300, title='New Model', lines=4, k=[[c(w('ran the numbers')), 0], [c(w('ran the numbers') + 1.4), 1]],
         at=c(w('a small team')), until=c(w('Nobody') - 0.2), enter='fade'),
    stamp('Not So Sure', 760, 400, at=c(w('Nobody')), color='red', size=96),
    ch('bo', 560, 900, 230, [[0, 'shocked'], [c(w('June')), 'thinking'], [c(w('And now')), 'confused']], helmet=True, motion='float'),
], bg='space')

c, w = cw('S03')
scene('S03', [
    sun(1780, 540, 560, 3, bulge=0.35, ba=180),
    earth([[0, 380], [c(w('Long before')), 380], [c(w('Long before') + 1.4), 700]], [[0, 500], [c(w('Long before')), 500], [c(w('Long before') + 1.4), 470]],
          [[0, 46], [c(w('Long before')), 46], [c(w('Long before') + 1.4), 140]],
          dry=[[c(w('stops being')), 0], [c(w('stops being') + 2.4), 1]]),
    tx('One Part Nobody Argues About', 620, 150, 54, 'paper', until=c(w('much, much') - 0.2)),
    tx('The Real Deadline Is Closer', 620, 150, 60, 'lemon', at=c(w('much, much'))),
    ch('bo', [[0, 560], [c(w('Long before')), 560], [c(w('Long before') + 1.4), 330]], 900, 230,
       [[0, 'confused'], [c(w('one part')), 'neutral'], [c(w('stops being')), 'worried'], [c(w('much, much')), 'scared']], helmet=True, motion='float'),
], bg='space')

c, w = cw('S04')
E4 = w('elevator')
scene('S04', [
    earth([[0, 700], [c(E4 - 0.6), 700]], [[0, 470], [c(E4 - 0.6), 470], [c(E4 + 0.6), 520]], [[0, 140], [c(E4 - 0.6), 140], [c(E4 + 0.6), 110]],
          dry=[[0, 1], [c(E4 - 0.6), 1], [c(E4 + 0.6), 0]], opacity=[[0, 1], [c(w('open the doors') - 0.4), 1]]),
    dict(t='x004_doors', x=900, y=520, scale=0.5, open=[[0, 0], [c(w('open the doors') + 0.2), 0], [c(w('open the doors') + 1.4), 1]],
         ding=[[0, 0.3], [c(w('open the doors')), 1], [c(w('open the doors') + 1.4), 0.3]],
         floor=[[0, 'Today'], [c(w('Every floor') + 0.5), '1 Billion'], [c(w('Every floor') + 1.3), '3.5 Billion'], [c(w('Every floor') + 2.1), '7.6 Billion'],
                [c(w('top') + 0.2), 'Top Floor'], [c(w('open the doors') - 0.6), 'Today']], at=c(E4 - 0.2), enter='fade', sfx=[[c(w('open the doors') + 0.2), 'reveal', 4]]),
    tx("The Time Elevator", 900, 150, 64, 'lemon', at=c(E4 + 0.4)),
    dict(t='chips', x=1740, y=300, vertical=True, gap=92, size=30, items=['Today', '1 Billion', '3.5 Billion', '5 Billion', '7.6 Billion', 'Top Floor'],
         on=[[c(w('Every floor')), 0], [c(w('Every floor') + 2.6), 6]], colors=['aqua', 'lemon', 'lemon', 'tangerine', 'red', 'grape'],
         at=c(w('Every floor')), until=c(w('Some of these') - 0.3)),
    ch('ollie', 300, 950, 300, [[0, 'happy'], [c(w('into the future')), 'excited'], [c(w('see what')), 'amazed']], pose=[[0, None], [c(w('Ollie')), 'wave'], [c(w('Ollie') + 2.0), None]], at=c(w('Ollie') - 0.3)),
    ch('tess', 1490, 950, 280, [[0, 'happy'], [c(w('top')), 'excited'], [c(w('rough')), 'neutral']], pose=[[0, None], [c(w('Ollie') + 0.3), 'wave'], [c(w('Ollie') + 2.2), None]], at=c(w('So today'))),
    badge(1740, 520, at=c(w('rough'))),
    tx('Rough Numbers Wear This Tag', 1290, 520, 36, 'paper', at=c(w('rough') + 0.4)),
    ch('reggie', 1740, 950, 280, [[0, 'neutral'], [c(w("I'll tell you")), 'happy']], at=c(w('rough') - 0.2)),
])

# ================================================================ 2. The Ground Floor
c, w = cw('S05')
scene('S05', [
    sun(1300, 400, 180, 0),
    earth(640, 520, 100),
    tx('4.57 Billion Years Old', 1300, 740, 56, 'lemon', at=c(w('4.57'))),
    tx('Comfortable Middle Age', 1300, 830, 44, 'aqua', at=c(w('middle age'))),
    tx('It Looks Calm', 640, 760, 44, 'paper', at=c(w('It looks calm')), until=c(w("It won't") - 0.1)),
    tx("It Won't Last Forever", 640, 760, 44, 'red', at=c(w("It won't"))),
    cap('ESA Gaia (2022)', c(w('European'))),
    ch('ollie', 300, 950, 300, [[0, 'happy'], [c(w('It looks like it')), 'love'], [c(w("It won't")), 'worried']],
       motion=[[0, 'lean'], [c(w("It won't")), 'idle']], entrance='none'),
    doors_open(c, w, 'Today'),
], bg='space')

c, w = cw('S06')
D6 = w('Deep in')
scene('S06', [
    sun(1300, 400, 180, 0, until=c(D6 + 0.2)),
    dict(t='x004_core', x=[[0, 1300], [c(D6 + 0.3), 1300], [c(D6 + 1.6), 1150]], y=[[0, 400], [c(D6 + 0.3), 400], [c(D6 + 1.6), 480]],
         R=[[0, 180], [c(D6 + 0.3), 180], [c(D6 + 1.6), 280]], core=[[0, 0], [c(D6), 0], [c(D6 + 1.6), 110]], fuse=[[c(w('crushes')), 0], [c(w('crushes') + 0.8), 1]],
         ident='core', at=c(D6 - 0.1), enter='fade'),
    tx('Myth: The Sun Is a Fire', 700, 170, 60, 'paper', at=c(w('common myth')), until=c(D6 - 0.2)),
    icon('flame', 700, 500, 420, at=c(w('giant fire')), until=c(D6 - 0.2), opacity=[[c(w('dimmer')), 1], [c(w('dimmer') + 1.4), 0.45]]),
    dict(t='strike', x=700, y=500, s=300, at=c(w('not a fire')), until=c(D6 - 0.2), sfx=[[c(w('not a fire')), 'tick', 4]]),
    tx('Hydrogen Into Helium', 1150, 120, 56, 'lemon', at=c(w('hydrogen together'))),
    counter(0, 600000000, 1150, 930, suffix=' Tonnes a Second', size=54, at=c(w('600')), secs=2.2),
    ch('ollie', 300, 950, 300, [[0, 'worried'], [c(w('campfire')), 'thinking'], [c(w('not a fire')), 'amazed'], [c(w('crushes')), 'excited']]),
])

c, w = cw('S07')
scene('S07', [
    dict(t='x004_core', x=1150, y=480, R=280, core=110, fuse=1, ident='core', enter='fade'),
    dict(t='x004_spark', x=1150, y=480, dx=500, dy=250, n=12, size=24, k=[[c(w('pure energy')), 0], [c(w('pure energy') + 0.8), 1]], at=c(w('pure energy') - 0.1), enter='fade'),
    counter(0, 4000000, 1150, 930, suffix=' Tonnes Become Light', size=54, at=c(w('4 million')), secs=2.0),
    tx('Since This Video Began', 430, 330, 44, 'paper', at=c(w('Since the start'))),
    dict(t='digital', x=430, y=450, w=560, size=52, v=[[c(w('Since the start')), 0], [c(w('into light')), round(4e6 * (PARA['S07']['start'] + w('into light')))]],
         fmt='num', suffix=' t', at=c(w('Since the start') + 0.2)),
    ch('ollie', 300, 950, 300, [[0, 'excited'], [c(w('vanish')), 'shocked'], [c(w('Since the start')), 'amazed']]),
    ch('stella', 1660, 950, 290, [[0, 'happy'], [c(w('sunlight on your face') + 0.6), 'love']], at=c(w("That's the sunlight") - 0.2)),
])

c, w = cw('S08')
M8 = w("doesn't get dimmer")
scene('S08', [
    dict(t='x004_core', x=[[0, 1150], [c(M8), 1150], [c(M8 + 1.4), 560]], y=[[0, 480], [c(M8), 480], [c(M8 + 1.4), 380]],
         R=[[0, 280], [c(M8), 280], [c(M8 + 1.4), 110]], core=[[0, 110], [c(w('packed tighter')), 110], [c(w('packed tighter') + 1.0), 92], [c(M8), 92], [c(M8 + 1.4), 40]],
         ash=[[c(w('helium piles')), 0], [c(w('helium piles') + 2.5), 0.55]], glow=[[c(w('hotter')), 0], [c(w('hotter') + 0.8), 1]], fuse=1, ident='core'),
    dict(t='x004_chart', x=1150, y=520, w=860, h=360, pts=[[0, 0.25], [1, 0.8]], smooth=False, f=[[c(w('It gets brighter')), 0], [c(w('every billion') + 0.6), 1]],
         yl="Sun's Brightness", xl='Billions of Years', ident='chart', at=c(w('It gets brighter') - 0.4), enter='fade'),
    tx('+10% Per Billion Years', 1150, 200, 56, 'lemon', at=c(w('10 percent'))),
    ch('ollie', 300, 950, 300, [[0, 'amazed'], [c(w('strange part')), 'confused'], [c(w('It gets brighter')), 'amazed']]),
    ch('reggie', 1740, 950, 280, [[0, 'neutral'], [c(w('brighter')), 'happy']], pose=[[0, None], [c(w('It gets brighter')), 'point'], [c(w('every billion') + 1), None]], at=c(w('So the Sun'))),
])

c, w = cw('S09')
scene('S09', [
    dict(t='x004_chart', x=1150, y=520, w=860, h=360, pts=[[0, 0.25], [1, 0.8]], smooth=False, f=[[0, 1], [c(w('rewinding')), 1], [c(w('rewinding') + 1.8), 0.02]],
         yl="Sun's Brightness", xl='Billions of Years', ident='chart'),
    tx('4 Billion Years Ago: ~75% as Bright', 1150, 200, 50, 'paper', at=c(w('three-quarters'))),
    sun(980, 420, [[c(w('young Sun')), 60], [c(w('three-quarters') + 1.0), 52]], 0, opacity=[[0, 1], [c(w('three-quarters')), 1], [c(w('three-quarters') + 1.0), 0.55]], ident='youngsun', at=c(w('young Sun') - 0.3)),
    earth(560, 400, 120, ice=[[0, 1], [c(w('liquid water')), 1], [c(w('liquid water') + 1.6), 0.3]], at=c(w('Early Earth') - 0.2), ident='young'),
    tx('Frozen?', 560, 590, 44, 'aqua', at=c(w('frozen solid')), until=c(w('liquid water') - 0.1)),
    tx('Liquid Water!', 560, 590, 44, 'aqua', at=c(w('liquid water'))),
    tx('The Faint Young Sun Paradox', 1050, 860, 56, 'lemon', at=c(w('faint young'))),
    cap('NASA Goddard', c(w('faint young'))),
    ch('ollie', 300, 950, 300, [[0, 'amazed'], [c(w('frozen solid')), 'scared'], [c(w('liquid water')), 'confused']],
       motion=[[0, 'idle'], [c(w('frozen solid')), 'shake'], [c(w('liquid water')), 'idle']]),
    ch('reggie', 1740, 950, 280, [[0, 'happy'], [c(w('still debating')), 'confused']]),
])

c, w = cw('S10')
scene('S10', [
    dict(t='x004_chart', x=1150, y=520, w=860, h=360, pts=[[0, 0.25], [1, 0.8]], smooth=False, f=[[0, 0.02], [c(w('Ten percent')), 0.02], [c(w('Ten percent') + 1.4), 0.2]],
         yl="Sun's Brightness", xl='Billions of Years', ident='chart'),
    tx('10% Brighter: No Big Deal?', 1150, 200, 54, 'paper', at=c(w('Ten percent'))),
    sun(980, 420, 52, 0, opacity=[[0, 0.55], [c(w('Ten percent')), 0.55], [c(w('Ten percent') + 1.4), 1]], ident='youngsun'),
    ch('ollie', 300, 950, 300, [[0, 'confused'], [c(w("let's find out")), 'excited']]),
    ch('reggie', 1740, 950, 280, [[0, 'confused'], [c(w("let's find out")), 'happy']]),
    doors_close(c, w, 'Today'),
])

# ================================================================ 3. The Real Deadline
c, w = cw('S11')
scene('S11', [
    sun(1450, 330, 200, 0.35),
    dict(t='x004_sea', x=1300, y=990, w=1320, h=180),
    dict(t='rect', x=330, y=990, w=700, h=180, rx=0, fill='#3E9E6E'),
    dict(t='chips', x=560, y=420, vertical=True, gap=84, size=32, items=['Blue Sky', 'Oceans', 'Nothing Wrong?'], colors=['aqua', 'aqua', 'lemon'],
         on=[[c(w('sky is still')), 0], [c(w('sky is still') + 0.4), 1], [c(w('oceans are')), 1], [c(w('oceans are') + 0.4), 2], [c(w('Nothing looks')), 2], [c(w('Nothing looks') + 0.4), 3]],
         at=c(w('sky is still')), until=c(w('in trouble') + 0.4)),
    tx('But Trouble Is Coming', 560, 470, 52, 'red', at=c(w('in trouble') + 0.6), until=c(w('Rocks') - 0.1)),
    dict(t='x004_plant', x=560, y=840, s=150, droop=0),
    dict(t='icon', k='rock', x=820, y=870, s=110, scale=[[0, 1], [c(w('Rocks')), 1], [c(w('Rocks') + 1.6), 1.5]], ident='rock'),
    tx('1 Billion Years From Now', 960, 150, 64, 'paper', at=c(w('One billion'))),
    tx('Sun: ~10% Brighter', 1450, 620, 46, 'lemon', at=c(w('roughly 10'))),
    tx('Rocks?', 820, 700, 64, 'lemon', at=c(w('Rocks'))),
    ch('ollie', 260, 910, 260, [[0, 'happy'], [c(w('Nothing looks wrong')), 'confused'], [c(w('in trouble')), 'worried'], [c(w('Rocks')), 'amazed']],
       pose=[[0, None], [c(w('Ollie looks out')), 'chin'], [c(w('Nothing looks')), None]], entrance='none'),
    doors_open(c, w, '1 Billion Years'),
])

c, w = cw('S12')
scene('S12', [
    tx("Earth's Natural Thermostat", 960, 130, 64, 'lemon', at=c(w('thermostat'))),
    dict(t='icon', k='rock', x=760, y=820, s=200, ident='rock'),
    dict(t='x004_rain', x=760, y=560, w=520, h=360, rate=[[0, 1], [c(w('warms up')), 1], [c(w('happens faster')), 2.2], [c(w('cools down')), 1]], co2=1,
         at=c(w('Rain pulls')), enter='fade', ident='rain'),
    tx('CO2', 470, 330, 40, 'paper', at=c(w('carbon dioxide'))),
    tx('Locked in Rock', 760, 980, 40, 'paper', at=c(w('locks it'))),
    dict(t='x004_dial', x=1450, y=500, r=150, v=[[0, 0.45], [c(w('warms up')), 0.45], [c(w('warms up') + 1.0), 0.78], [c(w('cools down')), 0.78], [c(w('cools down') + 1.2), 0.45]],
         at=c(w('thermostat')), enter='fade', ident='dial'),
    tx('Warms Up', 1450, 720, 44, 'red', at=c(w('warms up')), until=c(w('cools down') - 0.1)),
    tx('Cools Down', 1450, 720, 44, 'aqua', at=c(w('cools down'))),
    ch('ollie', 300, 950, 300, [[0, 'amazed'], [c(w('rain and stone')), 'thinking'], [c(w('cools down')), 'happy']]),
])

c, w = cw('S13')
scene('S13', [
    tx("Earth's Natural Thermostat", 960, 130, 64, 'lemon'),
    dict(t='icon', k='rock', x=760, y=820, s=200, ident='rock'),
    dict(t='x004_rain', x=760, y=560, w=520, h=360, rate=1, co2=[[0, 1], [c(w('keep pulling')), 1], [c(w('enough left')), 0.12]], ident='rain'),
    dict(t='x004_dial', x=1450, y=500, r=150, v=[[0, 0.45], [c(w('a limit') - 0.4), 0.45], [c(w('a limit') + 0.4), 1]], ident='dial', sfx=[[c(w('a limit') + 0.3), 'impact', 5]]),
    tx('Limit!', 1450, 720, 48, 'red', at=c(w('a limit') + 0.2)),
    sun(1700, 240, 70, [[0, 0.2], [c(w('turned up')), 0.2], [c(w('turned up') + 1.5), 0.6]], at=c(w('Sun turned') - 0.2), ident='smallsun'),
    dict(t='x004_plant', x=1120, y=900, s=200, droop=[[c(w('plants need')), 0], [c(w('their food')), 0.75]], at=c(w('enough left for plants') + 0.4), enter='fade', ident='plant'),
    ch('ollie', 300, 950, 300, [[0, 'happy'], [c(w('a limit')), 'worried'], [c(w('plants need')), 'sad']]),
])

c, w = cw('S14')
AX0, PX = 360, 600  # axis start, pixels per billion years
scene('S14', [
    tx('When Do Plants Hit the Wall?', 960, 130, 64, 'lemon', at=c(w('When does'))),
    dict(t='line', x=AX0, y=640, dx=1200, w=6, secs=1.2, at=c(w('When does') + 0.4)),
    tx('Today', AX0, 700, 36, 'paper', at=c(w('When does') + 0.6)),
    tx('1 Billion', AX0 + PX, 700, 36, 'paper', at=c(w('When does') + 0.9)),
    tx('2 Billion', AX0 + 2 * PX, 700, 36, 'paper', at=c(w('When does') + 1.2)),
    dict(t='circle', x=AX0 + PX, y=640, r=18, fill='paper', at=c(w('Older models'))),
    tx('Older Models', AX0 + PX, 560, 42, 'paper', at=c(w('Older models'))),
    dict(t='x004_range', x=AX0 + 1.75 * PX, y=640, w=0.3 * PX, color='aqua', f=[[c(w('up to about')), 0], [c(w('1.9')), 1]], at=c(w('2024 study'))),
    tx('2024 Study', AX0 + 1.75 * PX, 560, 42, 'aqua', at=c(w('2024 study'))),
    badge(AX0 + 1.75 * PX, 770, at=c(w('1.6'))),
    tx('A Range, Not a Date', 960, 880, 58, 'lemon', at=c(w('a range'))),
    cap('Mello et al. 2024 (arXiv)', c(w('2024 study'))),
    ch('ollie', 200, 950, 260, [[0, 'sad'], [c(w('disagree')), 'thinking'], [c(w('hang on')), 'happy']]),
])

c, w = cw('S15')
scene('S15', [
    tx('A Second Clock', 960, 130, 64, 'lemon', at=c(w('second clock'))),
    dict(t='clock', x=800, y=470, r=110, speed=1.2, color='aqua', at=c(w('second clock') - 0.2), until=c(w("Earth's future") - 0.4)),
    earth(800, 470, 80, at=c(w("Earth's future") - 0.3), opacity=[[c(w('ran it')), 1], [c(w('ran it') + 0.8), 0]], ident='e15'),
    dict(t='x004_dots', x=800, y=470, w=680, h=340, cols=44, rows=20, f=[[c(w('ran it')), 0], [c(w('400,000') + 1.0), 1]], at=c(w('ran it') - 0.2), enter='fade', ident='dots'),
    counter(0, 400000, 800, 780, suffix=' Model Runs', size=54, at=c(w('more than')), secs=1.8),
    ch('tess', 1200, 930, 270, [[0, 'happy'], [c(w('ran it')), 'thinking']], at=c(w('Kazumi'))),
    name_tag('Kazumi Ozaki, Japan', 1200, 990, at=c(w('Kazumi') + 0.3)),
    ch('reggie', 1660, 930, 270, [[0, 'happy'], [c(w('ran it')), 'proud']], at=c(w('Chris'))),
    name_tag('Chris Reinhard, USA', 1660, 990, at=c(w('Chris') + 0.3)),
    ch('ollie', 200, 950, 260, [[0, 'happy'], [c(w('400,000')), 'amazed']]),
])

c, w = cw('S16')
CR = w('It crashes')
scene('S16', [
    dict(t='x004_dots', x=800, y=470, w=680, h=340, cols=44, rows=20, f=1, o=[[0, 1], [c(w('Their answer') + 0.6), 0]], ident='dots', until=c(w('Their answer') + 0.8)),
    dict(t='x004_chart', x=800, y=470, w=720, h=320, pts=[[0, 0.85], [0.62, 0.82], [0.72, 0.12], [1, 0.06]], f=[[c(w('Their answer') + 0.2), 0], [c(w('another billion') + 0.8), 0.6], [c(CR - 0.1), 0.62], [c(CR + 0.9), 1]],
         yl='Oxygen in the Air', xl='Billions of Years From Now', color='aqua', at=c(w('Their answer')), enter='fade', ident='o2'),
    tx('~1 Billion Years, Give or Take 140 Million', 960, 130, 50, 'paper', at=c(w('another billion'))),
    badge(1600, 230, at=c(w('give or take'))),
    stamp('It Crashes', 1000, 420, at=c(CR), color='red', size=80),
    dict(t='chips', x=1560, y=420, vertical=True, gap=96, size=34, items=['Lots of Methane', 'Little Oxygen', 'No Ozone Layer'], colors=['tangerine', 'aqua', 'red'],
         on=[[c(w('lots of methane')), 0], [c(w('lots of methane') + 0.4), 1], [c(w('very little')), 1], [c(w('very little') + 0.4), 2], [c(w('no ozone')), 2], [c(w('no ozone') + 0.4), 3]],
         at=c(w('lots of methane'))),
    tx('A World of Anaerobic Life', 820, 820, 52, 'lemon', at=c(w('anaerobic'))),
    tx('Microbes. Not Animals. Not Us.', 820, 905, 42, 'paper', at=c(w('microbes'))),
    cap('Ozaki & Reinhard, Nature Geoscience (2021)', c(w('Their answer'))),
    ch('ollie', 200, 950, 260, [[0, 'amazed'], [c(CR), 'shocked'], [c(w('Not animals')), 'sad']]),
    ch('bo', 1560, 960, 260, [[0, 'neutral'], [c(w('no ozone')), 'worried'], [c(w('Not us')), 'sad']], at=c(w('The air would'))),
])

c, w = cw('S17')
scene('S17', [
    dict(t='x004_sea', x=1100, y=980, w=1720, h=220, at=c(w('the water') - 0.3), enter='fade', ident='sea'),
    sun(1700, 220, 90, 0.35, ident='smallsun', at=c(w('When the Sun') - 0.2)),
    tx('~10% Brighter', 1700, 370, 40, 'lemon', at=c(w('10 percent')), until=c(w('traps heat') - 0.4)),
    dict(t='x004_steam', x=1100, y=900, w=1300, k=[[c(w('evaporate')), 0], [c(w('evaporate') + 1.2), 1]], at=c(w('evaporate') - 0.2), enter='fade', ident='steam'),
    tx('The Oceans Start to Evaporate', 960, 130, 60, 'paper', at=c(w('evaporate'))),
    dict(t='x004_loop', x=1200, y=440, r=190, items=['More Heat', 'More Vapour', 'Traps Heat'], color='red',
         speed=[[0, 0.6], [c(w('So more heat')), 0.6], [c(w('So more heat') + 2.0), 1.6], [c(w('traps more heat')), 2.6]], at=c(w('traps heat') - 0.3), enter='fade'),
    ch('ollie', 200, 880, 260, [[0, 'sad'], [c(w('evaporate')), 'worried'], [c(w('traps more heat')), 'scared']]),
])

c, w = cw('S18')
scene('S18', [
    dict(t='x004_sea', x=1100, y=980, w=1720, h=220, lvl=[[c(w('Very slowly')), 0], [c(w('away')), 60]], ident='sea'),
    dict(t='x004_steam', x=1100, y=900, w=1300, k=1, ident='steam'),
    dict(t='x004_h2o', x=900, y=[[0, 780], [c(w('breaks') - 0.3), 300]], s=110, k=[[c(w('breaks')), 0], [c(w('breaks') + 1.0), 1]], at=c(w('High up') - 0.3), enter='fade',
         sfx=[[c(w('breaks')), 'zap', 4]]),
    sun(1700, 220, 90, 0.35, ident='smallsun'),
    tx('Lost for Good', 900, 130, 60, 'lemon', at=c(w('lost for good'))),
    earth(1450, 620, 150, dry=[[c(w('bleeds')), 0.1], [c(w('away')), 0.55]], at=c(w('Very slowly') - 0.3)),
    ch('ollie', 200, 880, 260, [[0, 'scared'], [c(w('breaks')), 'shocked'], [c(w('bleeds')), 'sad']]),
])

c, w = cw('S19')
scene('S19', [
    earth([[0, 1450], [c(w('this is the real')), 1450], [c(w('this is the real') + 1.2), 1150]], [[0, 620], [c(w('this is the real') + 1.2), 780]],
          [[0, 150], [c(w('this is the real') + 1.2), 120]], dry=0.55),
    tx('The Real Twist', 1150, 150, 60, 'paper', at=c(w('real twist')), until=c(w('stops being') - 0.2)),
    tx('Earth Stops Being a Home', 1150, 150, 64, 'paper', at=c(w('stops being'))),
    tx('~1 to 2 Billion Years From Now', 1150, 260, 52, 'lemon', at=c(w('one to two'))),
    badge(1150, 360, at=c(w('one to two') + 0.6)),
    sun(1700, 200, [[0, 90], [c(w('turn up the heat')), 90], [c(w('turn up the heat') + 0.8), 115]], [[0, 0.4], [c(w('turn up the heat')), 0.4], [c(w('turn up the heat') + 0.8), 0.9]], ident='smallsun'),
    ch('ollie', 260, 950, 280, [[0, 'sad'], [c(w('stops being')), 'worried'], [c(w('need to eat')), 'confused']]),
    ch('bo', 620, 950, 260, [[0, 'worried'], [c(w('turn up the heat')), 'scared']], at=c(w('Whatever'))),
])

c, w = cw('S20')
scene('S20', [
    dict(t='bar', x=330, y=400, w=1300, h=44, f=0.0003, label='Our Species: ~300,000 Years', color='aqua', at=c(w('our own species'))),
    dict(t='bar', x=330, y=580, w=1300, h=44, f=[[c(w('A billion')), 0], [c(w('A billion') + 2.0), 1]], more=True, label='1 Billion Years', color='lemon', at=c(w('A billion') - 0.2)),
    tx('3,000+ Times Longer', 1150, 720, 56, 'lemon', at=c(w('three thousand'))),
    tx("Not Your Problem. The Planet's.", 960, 150, 56, 'paper', at=c(w("isn't your problem"))),
    cap('Smithsonian Institution', c(w('our own species'))),
    ch('ollie', 260, 950, 280, [[0, 'confused'], [c(w('Before you panic')), 'neutral'], [c(w("isn't your problem")), 'happy']]),
    ch('bo', 620, 950, 260, [[0, 'scared'], [c(w('three thousand')), 'amazed'], [c(w("isn't your problem")), 'happy']]),
    doors_close(c, w, '1 Billion Years'),
])

# ================================================================ 4. The Quiet Floors
c, w = cw('S21')
scene('S21', [
    earth(960, 470, 230, dry=1),
    tx('3.5 Billion Years From Now', 960, 130, 64, 'paper', at=c(w('three and a half'))),
    tx('Oceans Gone. Forests Gone.', 960, 790, 52, 'paper', at=c(w('oceans are'))),
    tx('A Hot, Dry Rock', 960, 870, 56, 'tangerine', at=c(w('hot, dry'))),
    badge(960, 950, at=c(w('little or no life'))),
    ch('ollie', 330, 950, 290, [[0, 'amazed'], [c(w('oceans are')), 'shocked'], [c(w('hot, dry')), 'sad']], entrance='none'),
    ch('bo', 1590, 950, 270, [[0, 'worried'], [c(w('hot, dry')), 'scared']], entrance='none'),
    doors_open(c, w, '3.5 Billion Years'),
], bg='space')

c, w = cw('S22')
scene('S22', [
    earth([[0, 960], [c(0.06), 960], [c(1.5), 300]], [[0, 470], [c(1.5), 330]], [[0, 230], [c(1.5), 90]], dry=1),
    sun(1450, 330, [[0, 150], [c(w('starts to grow')), 150], [c(w('starts to grow') + 2.0), 190]], [[0, 0.5], [c(w('at its peak')), 1]], at=c(w('And the Sun') - 0.2)),
    dict(t='x004_chart', x=880, y=700, w=860, h=280, pts=[[0, 0.25], [0.55, 0.92], [1, 0.55]], f=[[c(w('Data from')), 0], [c(w('8 billion')), 0.55], [c(w('starts to cool')), 0.55], [c(w('starts to cool') + 1.6), 1]],
         yl='Temperature', xl="Sun's Age", color='lemon', at=c(w('Data from') - 0.2), enter='fade'),
    tx('Peak at Age ~8 Billion', 940, 490, 44, 'lemon', at=c(w('8 billion'))),
    tx('Then It Cools and Grows', 880, 960, 44, 'tangerine', at=c(w('starts to cool'))),
    cap('ESA Gaia (2022)', c(w('Gaia'))),
    ch('kiki', 1700, 950, 270, [[0, 'happy'], [c(w('at its peak')), 'amazed'], [c(w('starts to grow')), 'worried']], at=c(w('And the Sun') + 0.6)),
], bg='space')

c, w = cw('S23')
MO = w('hundred thousand')
scene('S23', [
    earth([[0, 300], [c(0.1), 300], [c(1.6), 420]], [[0, 330], [c(1.6), 540]], [[0, 90], [c(1.6), 110]], dry=1),
    planet('moon', [[0, 760], [c(w('drifts away')), 760], [c(w('a year')), 840], [c(MO - 0.6), 840], [c(MO + 1.6), 1380]], 540, [[0, 40], [c(w('look smaller')), 40], [c(w('look smaller') + 1.4), 28]],
           at=c(w('The Moon') - 0.2), ident='moon'),
    dict(t='x004_laser', x=420, y=540, dx=[[0, 420], [c(w('a year')), 420], [c(MO - 0.6), 420], [c(MO + 1.6), 960]], dy=0, k=[[c(w('bounce lasers')), 0], [c(w('bounce lasers') + 0.6), 1]], at=c(w('mirrors')), enter='fade'),
    tx('+3.8 cm a Year', 960, 200, 60, 'lemon', at=c(w('3.8'))),
    tx('Mirrors on the Moon', 960, 820, 44, 'paper', at=c(w('mirrors')), until=c(MO - 0.4)),
    tx('100,000+ km Farther', 960, 820, 52, 'lemon', at=c(MO)),
    badge(960, 900, at=c(MO + 0.5)),
    tx('A Ballpark Only', 960, 980, 36, 'paper', at=c(w('ballpark'))),
    cap('NASA JPL', c(w('3.8'))),
    ch('kiki', 1700, 950, 270, [[0, 'worried'], [c(w('The Moon')), 'amazed'], [c(w('look smaller')), 'sad']]),
], bg='space')

c, w = cw('S24')
CF = w('coin flip')
scene('S24', [
    tx('Myth: The Crash Is Certain', 960, 130, 60, 'paper', at=c(w('quick myth'))),
    dict(t='strike', x=1270, y=130, s=110, at=c(CF), sfx=[[c(CF), 'tick', 4]]),
    dict(t='x004_g', **{'as': 'galaxy'}, x=[[0, 520], [c(w('definitely crash')), 520], [c(CF - 0.3), 640]], y=440, r=230, tilt=-18, speed=8, at=c(w('You may have') - 0.3), ident='mw', enter='fade'),
    tx('Milky Way', 520, 660, 40, 'paper', at=c(w('Milky Way')), until=c(CF - 0.3)),
    dict(t='x004_g', **{'as': 'galaxy'}, x=[[0, 1400], [c(w('definitely crash')), 1400], [c(CF - 0.3), 1280]], y=440, r=210, tilt=24, speed=-7, at=c(w('Andromeda') - 0.3), ident='an', enter='fade'),
    tx('Andromeda', 1400, 660, 40, 'paper', at=c(w('Andromeda')), until=c(CF - 0.3)),
    dict(t='x004_coin', x=960, y=640, r=80, k=[[c(CF), 0], [c(CF + 1.8), 1]], at=c(CF - 0.3), sfx=[[c(CF), 'jump', 3]]),
    tx('~50% Within 10 Billion Years', 960, 840, 50, 'lemon', at=c(w('50 percent'))),
    tx('~2% Head-On in 4 to 5 Billion', 960, 930, 44, 'aqua', at=c(w('2 percent'))),
    cap('ESA/Hubble (2025)', c(w('In 2025'))),
    ch('kiki', 1700, 950, 270, [[0, 'sad'], [c(w('definitely crash')), 'scared'], [c(CF + 1.6), 'excited']]),
], bg='space')

c, w = cw('S25')
scene('S25', [
    dict(t='x004_g', **{'as': 'galaxy'}, x=640, y=440, r=230, tilt=-18, speed=8, ident='mw', enter='fade'),
    dict(t='x004_g', **{'as': 'galaxy'}, x=1280, y=440, r=210, tilt=24, speed=-7, ident='an', enter='fade'),
    tx('~50% Within 10 Billion Years', 960, 840, 50, 'lemon', until=c(w('The Sun is'))),
    sun(1500, 300, [[0, 60], [c(w('different story')), 60], [c(w('different story') + 1.4), 150]], [[0, 1], [c(w('different story') + 1.4), 1.6]], at=c(w('The Sun is') - 0.2)),
    tx('The Sun Is Another Story', 960, 130, 60, 'tangerine', at=c(w('different story'))),
    ch('kiki', 1700, 950, 270, [[0, 'excited'], [c(w('might be fine')), 'happy'], [c(w('different story')), 'worried']]),
    doors_close(c, w, '3.5 Billion Years'),
], bg='space')

# ================================================================ 5. The Sun Runs Out
c, w = cw('S26')
scene('S26', [
    sun(960, 470, 240, 2, flicker=[[c(w('runs out')), 0], [c(w('runs out') + 0.8), 1]]),
    tx('5 to 6.5 Billion Years From Now', 960, 120, 58, 'paper', at=c(w('Somewhere'))),
    badge(1530, 120, at=c(w('six and a half'))),
    tx('Out of Hydrogen in the Core', 960, 870, 54, 'tangerine', at=c(w('runs out'))),
    ch('stella', 1640, 950, 280, [[0, 'happy'], [c(w('runs out')), 'worried']], entrance='none'),
    doors_open(c, w, '5 to 6.5 Billion'),
], bg='space')

c, w = cw('S27')
SW = w('They swell')
scene('S27', [
    sun(960, 470, 240, 2, flicker=1, until=c(0.6)),
    dict(t='x004_core', x=960, y=470, R=[[0, 240], [c(SW), 240], [c(SW + 2.0), 360]], core=[[0, 100], [c(w('squeezes')), 100], [c(w('squeezes') + 1.2), 70]],
         age=[[0, 2], [c(w('red giant')), 2], [c(w('red giant') + 1.2), 3]], ash=[[c(w('piling up')), 0], [c(w('ash in a fireplace')), 1]],
         fuse=[[0, 0.6], [c(w('mostly helium')), 0]], shell=[[c(w('thin shell')), 0], [c(w('thin shell') + 1.2), 0.3]], glow=[[c(w('heats up')), 0], [c(w('heats up') + 0.8), 1]],
         cut=[[0, 1], [c(min(w('red giant') + 0.2, w.end() - 1.6)), 1], [c(min(w('red giant') + 1.6, w.end() - 0.2)), 0.0]], ident='giant', at=c(0.3), enter='fade'),
    tx('Like Ash in a Fireplace', 960, 120, 54, 'paper', at=c(w('like ash')), until=c(w('thin shell') - 0.6)),
    tx('Burning Moves to a Shell', 960, 120, 54, 'lemon', at=c(w('thin shell')), until=c(SW - 0.4)),
    tx('A Red Giant', 960, 970, 64, 'red', at=c(w('red giant'))),
    dict(t='bubble', x=1560, y=320, w=400, h=170, tail=1, at=c(SW + 0.3), until=c(w('red giant') + 0.2)),
    tx('Is That Normal?', 1560, 320, 40, 'paper', at=c(SW + 0.5), until=c(w('red giant') + 0.2)),
    ch('stella', 1640, 950, 280, [[0, 'worried'], [c(w('squeezes')), 'shocked'], [c(SW), 'worried']], pose=[[0, None], [c(SW), 'chin'], [c(w('red giant') + 1), None]]),
], bg='space')

c, w = cw('S28')
scene('S28', [
    dict(t='x004_core', x=[[0, 960], [c(0.4), 960], [c(1.8), 1150]], y=[[0, 470], [c(1.8), 500]], R=[[0, 360], [c(1.8), 300], [c(w('far more light')), 300], [c(w('far more light') + 1.5), 330]],
         core=70, age=3, cut=0, ident='giant'),
    sun(420, 460, 100, 0, at=c(w('Today')), ident='today'),
    tx("Today: ~6,000 K", 420, 650, 44, 'lemon', at=c(w('6,000'))),
    tx("Giant: ~2,600 K", 1150, 900, 44, 'red', at=c(w('2,600'))),
    tx('That Is Why It Glows Red', 560, 160, 50, 'paper', at=c(w('glows red')), until=c(w('far more light') - 0.2)),
    counter(0, 2700, 560, 160, suffix=' Times More Light', size=56, at=c(w('2,700') - 0.6), secs=1.6),
    badge(560, 250, at=c(w('2,700') + 0.6)),
    cap('Space.com', c(w('2,600'))),
    ch('stella', 1700, 950, 260, [[0, 'worried'], [c(w('cools')), 'confused'], [c(w('2,700')), 'amazed']]),
], bg='space')

c, w = cw('S29')
NO = w('No explosion')
scene('S29', [
    dict(t='x004_core', x=[[0, 1150], [c(0.3), 1150], [c(1.6), 1460]], y=[[0, 500], [c(1.6), 520]], R=[[0, 330], [c(1.6), 230], [c(w('swelling') - 1.0), 230], [c(w('swelling') + 1.5), 300]],
         core=70, age=3, cut=0, ident='giant'),
    tx('Myth: The Sun Will Explode', 620, 150, 58, 'paper', at=c(w('biggest myth')), until=c(w('Only stars') - 0.2)),
    dict(t='x004_boom', x=620, y=500, r=230, k=[[c(w('will not explode')), 0], [c(w('will not explode') + 1.4), 0.75]], at=c(w('biggest myth')), until=c(w('Only stars') - 0.2)),
    dict(t='strike', x=620, y=500, s=280, at=c(w('will not explode')), until=c(w('Only stars') - 0.2), sfx=[[c(w('will not explode')), 'tick', 4]]),
    tx('Supernova: Only for Heavy Stars', 620, 150, 52, 'lemon', at=c(w('Only stars'))),
    dict(t='bar', x=260, y=400, w=700, h=46, f=1, label='Mass Needed for a Neutron Star', color='grape', at=c(w('NASA says'))),
    dict(t='bar', x=260, y=560, w=700, h=46, f=[[c(w('one tenth')), 0.02], [c(w('one tenth') + 1.0), 0.1]], label='Our Sun', color='lemon', at=c(w('NASA says') + 0.4)),
    tx('About 1/10 of What It Needs', 620, 700, 48, 'lemon', at=c(w('one tenth') + 0.3)),
    tx('No Explosion, Just Slow Swelling', 620, 880, 52, 'tangerine', at=c(NO)),
    cap('NASA', c(w('NASA says'))),
])

c, w = cw('S30')
GU = w('Going up')
scene('S30', [
    dict(t='x004_core', x=[[0, 1460], [c(0.3), 1460], [c(w('Imagine') + 1.8), 1250], [c(w.end() - 0.2), 1200]], y=[[0, 520], [c(w('Imagine') + 1.8), 700]], R=[[0, 300], [c(w('Imagine') + 1.8), 760], [c(w.end() - 0.2), 830]],
         core=70, age=3, cut=0, ident='giant'),
    dict(t='rect', x=520, y=1000, w=1040, h=200, rx=0, fill='#6B4A2E', at=c(w('standing on Earth') - 0.2)),
    dict(t='x004_heat', x=520, y=880, w=1000, n=6, k=[[c(w('glowing wall') - 0.2), 0], [c(w('glowing wall') + 1.0), 0.3], [c(w('melt rock') - 0.6), 0.3], [c(w('melt rock') + 0.8), 1]], at=c(w('glowing wall') - 0.4), enter='fade'),
    tx('Like a Glowing Wall', 520, 200, 56, 'tangerine', at=c(w('glowing wall')), until=c(w('melt rock') - 0.3)),
    tx('Hot Enough to Melt Rock', 520, 200, 60, 'lemon', at=c(w('melt rock'))),
    badge(520, 290, at=c(w('melt rock') + 0.6), s='rough calculation'),
    tx("It Hasn't Touched Earth Yet", 520, 400, 46, 'paper', at=c(w("hasn't touched"))),
    ch('ollie', 300, 900, 260, [[0, 'amazed'], [c(w('melt rock')), 'scared']], motion=[[0, 'idle'], [c(w('melt rock')), 'shake'], [c(w('melt rock') + 1.2), 'idle']], at=c(w('standing on Earth'))),
    ch('stella', 620, 900, 240, [[0, 'worried'], [c(w('cooking it')), 'shocked']], at=c(w('standing on Earth') + 0.5)),
    doors_close(c, w, '5 to 6.5 Billion', then=('big one', 'Next: The Big One')),
], bg='space')

# ================================================================ 6. Tug of War
c, w = cw('S31')
OX, OY, OF = 760, 420, 0.72      # orbit view centre and flattening
A0, SPD = 20, 9                   # Earth's angle and degrees per second, shared by bulge and orbit
scene('S31', [
    dict(t='x004_wind', x=OX, y=OY, r0=180, r1=520, flat=OF, k=[[c(w('strong wind')) - 0.02, 0], [c(w('strong wind') + 1.0), 1]], at=c(w('strong wind') - 0.4), enter='fade', ident='wind'),
    sun(OX, OY, 170, 3, baSpeed=SPD, a0=A0, bulge=0, ident='giant6'),
    dict(t='x004_orbit', x=OX, y=OY, R=330, r=26, flat=OF, a0=A0, speed=SPD, ident='orbit'),
    rope(0),
    tx('Tide', 315, 640, 46, 'red', at=c(w('tug of war'))),
    tx('Wind', 1605, 640, 46, 'aqua', at=c(w('tug of war'))),
    dict(t='bar', x=1180, y=220, w=560, h=44, f=[[0, 1], [c(w('a third')), 1], [c(w('a third') + 1.4), 0.67]], label="Sun's Mass", val=[[0, '100%'], [c(w('a third') + 1.4), '~67%']],
         color='lemon', at=c(w('loses about'))),
    team('bo', 0, [[0, 'neutral'], [c(w('tug of war')), 'excited']], entrance='none'),
    team('reggie', 0, [[0, 'neutral'], [c(w('tug of war')), 'proud']], entrance='none'),
    team('ollie', 0, [[0, 'neutral'], [c(w('tug of war')), 'excited']], entrance='none'),
    team('kiki', 0, [[0, 'happy'], [c(w('strong wind')), 'excited']], entrance='none'),
    doors_open(c, w, 'Red Giant'),
], bg='space')

c, w = cw('S32')
DO = w('drift outward')
M32 = [[0, 0], [c(DO), 0], [c(DO + 1.6), 0.35]]
scene('S32', [
    dict(t='x004_wind', x=OX, y=OY, r0=180, r1=520, flat=OF, k=1, ident='wind'),
    sun(OX, OY, [[0, 170], [c(w('Less mass')), 170], [c(w('Less mass') + 1.2), 160]], 3, baSpeed=SPD, a0=A0, bulge=0, ident='giant6'),
    dict(t='x004_orbit', x=OX, y=OY, R=[[0, 330], [c(DO), 330], [c(DO + 2.0), 410]], r=26, flat=OF, a0=A0, speed=SPD, ident='orbit'),
    rope(M32),
    tx('Tide', 315, 640, 46, 'red'), tx('Wind', 1605, 640, 46, 'aqua'),
    tx('Less Mass, Weaker Gravity', 1450, 200, 48, 'lemon', at=c(w('Less mass'))),
    tx('Earth Drifts Out', 1450, 290, 44, 'aqua', at=c(DO)),
    team('bo', M32, [[0, 'excited'], [c(DO + 0.5), 'worried']]),
    team('reggie', M32, [[0, 'proud'], [c(DO + 0.5), 'shocked']]),
    team('ollie', M32, [[0, 'excited'], [c(w('escape')), 'happy']]),
    team('kiki', M32, [[0, 'excited'], [c(w('escape')), 'excited']]),
], bg='space')

c, w = cw('S33')
DR = w('drags it inward')
M33 = [[0, 0.35], [c(DR), 0.35], [c(DR + 1.6), -0.3]]
scene('S33', [
    dict(t='x004_wind', x=OX, y=OY, r0=180, r1=520, flat=OF, k=[[0, 1], [c(w('the tide')), 0.4]], ident='wind'),
    sun(OX, OY, 160, 3, baSpeed=SPD, a0=A0, bulge=[[c(w('raises a bulge')), 0], [c(w('raises a bulge') + 1.4), 1.4]], ident='giant6'),
    dict(t='x004_orbit', x=OX, y=OY, R=[[0, 410], [c(DR), 410], [c(DR + 2.2), 300]], r=26, flat=OF, a0=A0, speed=SPD, ident='orbit'),
    rope(M33),
    tx('Tide', 315, 640, 46, 'red'), tx('Wind', 1605, 640, 46, 'aqua'),
    tx('A Bulge on the Sun', 1450, 200, 48, 'red', at=c(w('raises a bulge'))),
    tx('It Drags Earth In', 1450, 290, 44, 'red', at=c(DR)),
    team('bo', M33, [[0, 'worried'], [c(w('tugs back')), 'excited']]),
    team('reggie', M33, [[0, 'shocked'], [c(w('tugs back')), 'proud']]),
    team('ollie', M33, [[0, 'happy'], [c(DR), 'shocked']]),
    team('kiki', M33, [[0, 'excited'], [c(DR), 'worried']]),
], bg='space')

c, w = cw('S34')
M34 = [[0, -0.3], [c(w('escape against')), -0.3], [c(w('escape against') + 1.2), 0.2], [c(w('Wind against') + 0.4), -0.15], [c(w('whichever') + 0.6), 0.08], [c(w('fate')), 0]]
scene('S34', [
    dict(t='x004_wind', x=OX, y=OY, r0=180, r1=520, flat=OF, k=0.4, ident='wind'),
    sun(OX, OY, 160, 3, baSpeed=SPD, a0=A0, bulge=1.4, ident='giant6'),
    dict(t='x004_orbit', x=OX, y=OY, R=[[0, 300], [c(w('escape against') + 1.2), 360], [c(w('Wind against') + 0.4), 320], [c(w('whichever') + 0.6), 345]], r=26, flat=OF, a0=A0, speed=SPD, ident='orbit'),
    rope(M34),
    tx('Tide', 315, 640, 46, 'red'), tx('Wind', 1605, 640, 46, 'aqua'),
    tx('Wind vs Tide', 1450, 230, 72, 'lemon', at=c(w('Wind against'))),
    team('bo', M34, 'excited'), team('reggie', M34, 'proud'),
    team('ollie', M34, [[0, 'worried'], [c(w('escape against') + 0.6), 'excited']]), team('kiki', M34, [[0, 'worried'], [c(w('escape against') + 0.6), 'excited']]),
], bg='space')

c, w = cw('S35')
WZ = w('races outward')
scene('S35', [
    sun([[0, OX], [c(0.2), OX], [c(1.8), 240]], [[0, OY], [c(1.8), 520]], [[0, 160], [c(1.8), 110]], 3, bulge=[[0, 1.4], [c(1.8), 0]], ident='giant6'),
    dict(t='circle', x=240, y=520, r=[[c(w('the warm zone')), 220], [c(WZ), 260], [c(WZ + 2.4), 1240]], stroke='aqua', w=70, o=0.28, at=c(w('the warm zone') - 0.2)),
    tx('The Warm Zone', 640, 200, 50, 'aqua', at=c(w('the warm zone'))),
    planet('neptune', 1120, 760, 36, at=c(w('past Neptune') - 1.0)),
    tx('Neptune', 1120, 840, 36, 'paper', at=c(w('past Neptune') - 0.8)),
    planet('saturn', 1520, 380, 70, ring=True, at=c(w('Titan') - 0.4)),
    planet('titan', [[0, 1700], [c(w('Titan')), 1700]], 520, 36, at=c(w('Titan') - 0.2), ident='titan'),
    tx('Titan', 1700, 600, 40, 'tangerine', at=c(w('Titan'))),
    tx('Water and Ammonia Melt?', 1400, 160, 48, 'lemon', at=c(w('water mixed'))),
    badge(1400, 250, at=c(w('speculation')), s='speculation'),
    icon('rocket', 1450, 820, 110, at=c(w('packing') - 0.4)),
    cap('Lorenz, Lunine & McKay (1997)', c(w('Back in 1997'))),
    ch('kiki', 1700, 950, 260, [[0, 'excited'], [c(w('Titan')), 'amazed'], [c(w('packing')), 'excited']], pose=[[0, None], [c(w('packing')), 'armsUp'], [c(w('packing') + 2), None]]),
], bg='space')

c, w = cw('S36')
scene('S36', [
    sun(240, 520, 110, 3, ident='giant6'),
    planet('titan', 1700, 520, 36, ident='titan'),
    rope([[0, 0], [c(w('who wins')), 0], [c(w('who wins') + 0.8), 0.12], [c(w('For a long')), -0.08], [c(w('thought they knew')), 0]], at=c(w('So, who')) - 0.01),
    tx('Who Wins?', 960, 420, 96, 'lemon', at=c(w('who wins'))),
    ch('kiki', 1700, 950, 260, [[0, 'excited'], [c(w('who wins')), 'thinking']]),
    doors_close(c, w, 'Red Giant'),
], bg='space')

# ================================================================ 7. The Old Answer
c, w = cw('S37')
TW = w('the tide wins')
M37 = [[0, 0], [c(TW), 0], [c(TW + 1.4), -1]]
scene('S37', [
    sun(960, 300, 150, 3, ident='giant7'),
    dict(t='paper', x=1450, y=380, w=260, h=320, title='2008 Model', lines=5, k=[[c(w('published')), 0], [c(w('published') + 1.6), 1]], at=c(w('published') - 0.2), enter='fade'),
    tx('7.59 Billion Years From Now', 960, 110, 58, 'paper', at=c(w('7.59'))),
    rope(M37),
    tx('Tide', 315, 640, 46, 'red'), tx('Wind', 1605, 640, 46, 'aqua'),
    tx('The Tide Wins', 960, 620, 64, 'red', at=c(TW)),
    team('bo', M37, [[0, 'neutral'], [c(w('Klaus')), 'proud'], [c(TW), 'excited']], entrance='none'),
    name_tag('Klaus-Peter Schröder', 330, 470, at=c(w('Klaus'))),
    team('reggie', M37, [[0, 'neutral'], [c(w('Robert')), 'proud'], [c(TW), 'excited']], entrance='none'),
    name_tag('Robert Connon Smith', 330, 545, at=c(w('Robert'))),
    team('ollie', M37, [[0, 'neutral'], [c(TW), 'shocked']], entrance='none'),
    team('kiki', M37, [[0, 'neutral'], [c(TW), 'scared']], entrance='none'),
    cap('Schröder & Smith 2008', c(w('In 2008'))),
    doors_open(c, w, '7.6 Billion Years'),
], bg='space')

c, w = cw('S38')
ME, VE = w('Mercury'), w('Then Venus')
G0 = c(0.1); G1 = c(1.9)
scene('S38', [
    sun([[0, 960], [G0, 960], [G1, 520]], [[0, 300], [G0, 300], [G1, 500]], [[0, 150], [G0, 150], [G1, 320]], 3, ident='giant7'),
    planet('mercury', [[0, 1000], [c(ME + 0.3), 1000], [c(ME + 2.2), 820]], 470, 20, opacity=[[c(ME + 1.9), 1], [c(ME + 2.3), 0]], at=c(ME - 0.3)),
    dict(t='burst', x=830, y=470, r=90, color='lemon', at=c(ME + 2.1), sfx=[[c(ME + 2.1), 'impact', 4]]),
    planet('venus', [[0, 1150], [c(VE + 0.2), 1150], [c(VE + 2.0), 830]], 580, 34, opacity=[[c(VE + 1.7), 1], [c(VE + 2.1), 0]], at=c(VE - 0.3)),
    dict(t='burst', x=840, y=580, r=110, color='lemon', at=c(VE + 1.9)),
    tx('Mercury: 3.8 Million Years Before Earth', 1240, 200, 42, 'paper', at=c(w('3.8'))),
    tx('Venus: 1 Million Years Before Earth', 1240, 280, 42, 'paper', at=c(w('one million'))),
    earth(1500, 700, 46, ident='earth7', at=c(ME)),
    ch('ollie', 1720, 950, 270, [[0, 'shocked'], [c(ME + 2.1), 'scared'], [c(VE + 1.9), 'sad']]),
], bg='space')

c, w = cw('S39')
CA = w('caught by')
scene('S39', [
    sun(520, 500, [[0, 320], [c(CA - 0.6), 320], [c(CA + 2.4), 1000], [c(w.end() - 0.1), 1060]], 3, ident='giant7'),
    earth(1500, 700, 46, glow=[[c(CA + 1.6), 0], [c(CA + 2.6), 0.7]], ident='earth7'),
    tx('~250 Times Wider Than Today', 1250, 200, 52, 'paper', at=c(w('250'))),
    sun(1700, 300, 7, 0, ident='today7', at=c(w('250'))),
    tx("Today's Sun", 1700, 360, 34, 'lemon', at=c(w('250') + 0.3)),
    tx('~500,000 Years Before Its Peak', 1250, 280, 40, 'paper', at=c(w('half a million'))),
    tx("Earth's Turn", 1250, 120, 56, 'paper', at=c(w('our turn'))),
    ch('ollie', 1720, 950, 270, [[0, 'sad'], [c(w('our turn')), 'scared'], [c(CA + 2.0), 'shocked']]),
], bg='space')

c, w = cw('S40')
PL = w('plough through')
scene('S40', [
    sun(520, 500, [[0, 1060], [c(w('thin gas') + 1.5), 1100]], 3, opacity=[[0, 1], [c(w('thin gas')), 1], [c(w('thin gas') + 1.5), 0.55]], ident='giant7'),
    dict(t='x004_fog', x=960, y=540, r=900, k=[[c(w('thin gas')), 0], [c(w('thin gas') + 1.5), 1]], at=c(w('thin gas') - 0.2), enter='fade'),
    dict(t='burst', x=1500, y=700, r=200, color='paper', at=c(w('in a flash'))),
    tx('In a Flash?', 900, 140, 56, 'paper', at=c(w('imagine')), until=c(w('thin gas') - 1.2)),
    tx('Not a Flash', 900, 140, 56, 'paper', at=c(w('thin gas') - 0.4), until=c(PL - 0.2)),
    tx('Thin Gas, Slow Drag', 900, 140, 56, 'paper', at=c(PL)),
    earth([[0, 1500], [c(PL), 1500], [c(w('until it breaks')), 1040], [c(w('part of the Sun')), 960]], [[0, 700], [c(PL), 700], [c(w('spiralling')), 520], [c(w('until it breaks')), 600]],
          [[0, 46], [c(w('until it breaks')), 44]], glow=[[0, 0.7], [c(w('getting hotter')), 0.7], [c(w('until it breaks')), 1]],
          opacity=[[c(w('breaks apart') - 0.1), 1], [c(w('breaks apart') + 0.5), 0]], ident='earth7'),
    dict(t='x004_shards', x=1040, y=600, r=60, k=[[c(w('breaks apart')), 0], [c(w('part of the Sun') + 1.0), 1]], at=c(w('breaks apart') - 0.1), enter='fade'),
    ch('ollie', 1720, 950, 270, [[0, 'shocked'], [c(w('thin gas')), 'worried'], [c(w('breaks apart')), 'sad']]),
    ch('bo', 220, 950, 250, [[0, 'sad']], at=c(w('getting hotter') - 0.6)),
], bg='space')

c, w = cw('S41')
scene('S41', [
    dict(t='paper', x=500, y=470, w=420, h=520, title='The Textbook', lines=6, k=[[c(w('textbook')), 0], [c(w('textbook') + 1.6), 1]], at=c(w('textbook') - 0.4), enter='fade'),
    tx('The Textbook Ending', 500, 120, 56, 'lemon', at=c(w('textbook'))),
    dict(t='line', x=1000, y=600, dx=800, w=5, secs=1.0, at=c(w('closest call'))),
    sun(1000, 600, 40, 3, ident='mini7', at=c(w('closest call'))),
    earth(1600, 600, 22, dry=1, ident='mini7e', at=c(w('closest call') + 0.3)),
    tx('Earth', 1600, 680, 36, 'paper', at=c(w('closest call') + 0.5)),
    dict(t='line', x=1690, y=420, dy=360, w=5, dashed=True, color='aqua', secs=0.8, at=c(w('15 percent'))),
    tx('Safe Beyond ~1.15x', 1600, 360, 44, 'aqua', at=c(w('15 percent'))),
    tx('Not Close Enough', 1400, 820, 48, 'red', at=c(w("wasn't close"))),
    ch('bo', 220, 950, 250, [[0, 'sad'], [c(w('15 percent')), 'thinking']]),
], bg='space')

# ================================================================ 8. Caught in the Act
c, w = cw('S42')
BR = w('100 times')
scene('S42', [
    sun(700, 420, [[0, 26], [c(BR - 0.3), 26], [c(BR + 1.2), 70]], [[0, 2.5], [c(BR - 0.3), 2.5], [c(BR + 1.2), 1.2]], ident='zstar'),
    dict(t='burst', x=700, y=420, r=240, color='lemon', at=c(BR), sfx=[[c(BR), 'big', 5]]),
    tx('Planets Really Fall Into Stars', 960, 120, 58, 'paper', at=c(w('Planets really'))),
    tx('~12,000 Light-Years Away', 700, 620, 44, 'paper', at=c(w('12,000'))),
    counter(0, 100, 700, 740, prefix='x', suffix=' Brighter in ~10 Days', size=52, at=c(BR), secs=1.4),
    icon('telescope', 1250, 820, 140),
    ch('tess', 1560, 950, 280, [[0, 'happy'], [c(w('spotted')), 'thinking'], [c(BR), 'amazed']], pose=[[0, None], [c(w('spotted')), 'point'], [c(BR + 2), None]], at=c(w('In 2023'))),
    name_tag('Kishalay De, 2023', 1560, 1010, at=c(w('Kishalay'))),
    cap('MIT (2023)', c(w('Kishalay'))),
], bg='space')

c, w = cw('S43')
DV = w('diving')
scene('S43', [
    sun(700, 420, 70, 1.2, ident='zstar'),
    planet('jupiter', [[0, 1100], [c(DV - 0.6), 1100], [c(DV + 1.4), 720]], [[0, 260], [c(DV + 1.4), 410]], 36, opacity=[[c(DV + 1.1), 1], [c(DV + 1.5), 0]], at=c(w('planet about') - 0.3)),
    tx('A Planet the Size of Jupiter', 960, 120, 54, 'paper', at=c(w('size of Jupiter'))),
    dict(t='x004_nebula', x=700, y=420, r=180, k=[[c(w('dusty')), 0], [c(w('dusty') + 2.0), 1]], o=0.6, at=c(w('dusty') - 0.2), enter='fade'),
    tx('Dusty Afterglow', 700, 660, 44, 'tangerine', at=c(w('dusty'))),
    dict(t='x004_g', **{'as': 'bubble'}, x=1300, y=400, w=440, h=280, tail=1, at=c(w('At first')), ident='bubble', enter='fade'),
    sun(1300, 400, [[c(w('swollen up')), 30], [c(w('swollen up') + 1.2), 90]], 3, ident='bubsun', at=c(w('At first') + 0.3)),
    ch('tess', 1560, 950, 280, [[0, 'amazed'], [c(DV + 1.4), 'shocked'], [c(w('At first')), 'thinking']]),
], bg='space')

c, w = cw('S44')
SP = w('Surprise')
SH = w('orbit had')
scene('S44', [
    sun(700, 420, [[0, 70], [c(w('too dim')), 70], [c(w('too dim') + 1.0), 40]], [[0, 1.2], [c(w('too dim') + 1.0), 2.2]], ident='zstar'),
    dict(t='x004_g', **{'as': 'bubble'}, x=1300, y=400, w=440, h=280, tail=1, ident='bubble', until=c(SP)),
    sun(1300, 400, 90, 3, ident='bubsun', until=c(SP)),
    dict(t='burst', x=1300, y=400, r=200, color='paper', at=c(SP), sfx=[[c(SP), 'impact', 5]]),
    dict(t='x004_webb', x=330, y=380, s=130, at=c(w('James Webb') - 0.3)),
    tx('Webb Telescope', 330, 540, 40, 'paper', at=c(w('James Webb'))),
    stamp('Not a Red Giant', 1250, 420, at=c(w('not a swollen')), color='red', size=72),
    tx('Too Dim for That', 1250, 560, 44, 'paper', at=c(w('too dim'))),
    dict(t='spiral', x=700, y=420, r=260, turns=2.5, f=[[c(SH), 0], [c(w('fell in')), 1]], at=c(SH - 0.2), enter='fade'),
    tx('Dragged In by Tides', 1250, 700, 48, 'lemon', at=c(w('dragged in'))),
    cap('Lau et al. 2025', c(w('James Webb'))),
    ch('bo', 640, 950, 260, [[0, 'happy'], [c(SP), 'amazed'], [c(SH), 'thinking']], at=c(w('Ryan Lau') - 0.3)),
    name_tag('Ryan Lau, 2025', 640, 1010, at=c(w('Ryan Lau'))),
    ch('tess', 1560, 950, 280, [[0, 'thinking'], [c(SP), 'shocked'], [c(w('dragged in')), 'amazed']]),
], bg='space')

c, w = cw('S45')
scene('S45', [
    sun(700, 420, 40, 2.2, ident='zstar', until=c(w('Which makes'))),
    dict(t='spiral', x=700, y=420, r=260, turns=2.5, f=1, until=c(w('Which makes'))),
    tx('Tides Can Kill Planets', 960, 160, 60, 'red', at=c(w('So tides')), until=c(w('How strong') - 0.2)),
    tx('How Strong Are the Tides?', 960, 160, 68, 'lemon', at=c(w('How strong'))),
    rope(0, at=c(w('Which makes'))),
    tx('Tide', 315, 640, 46, 'red', at=c(w('Which makes') + 0.3)), tx('Wind', 1605, 640, 46, 'aqua', at=c(w('Which makes') + 0.3)),
    sun(960, 470, [[c(w('our future Sun')), 120], [c(w('our future Sun') + 1.4), 170]], 3, ident='giant9', at=c(w('How strong'))),
    ch('bo', [[0, 360], [c(w('Which makes')), 360], [c(w('Which makes') + 1.0), 330]], 940, 230, [[0, 'thinking'], [c(w('How strong')), 'worried']]),
    ch('tess', [[0, 1560], [c(w('Which makes')), 1560], [c(w('Which makes') + 1.0), 1590]], 940, 230, [[0, 'amazed'], [c(w('How strong')), 'thinking']]),
], bg='space')

# ================================================================ 9. The New Answer
c, w = cw('S46')
scene('S46', [
    sun(960, 470, 170, 3, ident='giant9'),
    tx('The New Study, June 2026', 960, 120, 58, 'lemon', at=c(w('new study'))),
    dict(t='paper', x=1500, y=430, w=300, h=360, title='Tides in Giants', lines=5, k=[[c(w('more detailed')), 0], [c(w('giant stars')), 1]], at=c(w('used a')), enter='fade'),
    ch('kiki', 960, 950, 280, [[0, 'happy'], [c(w('more detailed')), 'proud']], at=c(w('Mats'))),
    name_tag('Mats Esseldeurs, KU Leuven', 960, 1010, at=c(w('Mats') + 0.3)),
    tx('With Colleagues in Belgium and France', 1500, 690, 36, 'paper', at=c(w('colleagues'))),
    cap('Esseldeurs, Mathis & Decin, A&A (2026)', c(w('June 2026'))),
])

c, w = cw('S47')
GE = w('gentler')
M47 = [[0, 0], [c(GE), 0], [c(GE + 1.4), 0.35]]
scene('S47', [
    sun(960, 470, 170, 3, ident='giant9', bulge=[[0, 1.2], [c(w('weaker')), 1.2], [c(w('weaker') + 1.4), 0.4]], ba=180),
    tx('Tides: Weaker Than Thought', 960, 120, 64, 'lemon', at=c(w('weaker'))),
    rope(M47, at=c(0.0)),
    tx('Tide', 315, 640, 46, 'red'), tx('Wind', 1605, 640, 46, 'aqua'),
    tx('Gentler Drag on Earth', 960, 760, 46, 'aqua', at=c(GE)),
    team('bo', M47, [[0, 'proud'], [c(GE + 0.3), 'shocked']]),
    team('reggie', M47, [[0, 'proud'], [c(GE + 0.3), 'worried']]),
    team('ollie', M47, [[0, 'worried'], [c(w('changes everything')), 'excited']]),
    ch('kiki', [[0, 960], [c(0.4), 960], [c(2.4), TEAM['kiki']]], [[0, 950], [c(2.4), ROPE_Y + 60]], [[0, 280], [c(2.4), 230]], [[0, 'proud'], [c(w('changes everything')), 'excited']]),
])

c, w = cw('S48')
scene('S48', [
    sun(960, 470, 170, 3, ident='giant9', bulge=0.4, ba=180, opacity=[[0, 1], [c(w('Nobody can')), 1], [c(w('Nobody can') + 1.0), 0.35]]),
    tx('Now: How Much Mass Will the Sun Lose?', 960, 120, 54, 'lemon', at=c(w('How much mass'))),
    rope(0.35),
    tx('Tide', 315, 640, 46, 'red'), tx('Wind', 1605, 640, 46, 'aqua', scale=[[0, 1], [c(w("It's the wind")), 1], [c(w("It's the wind") + 0.6), 1.3]]),
    icon('telescope', 600, 420, 150, at=c(w('looked at a star') - 0.3), rot=[[c(w('looked at')), 0], [c(w('looked at') + 1.4), -18]]),
    sun(1500, 260, 26, 3, ident='puppis', at=c(w('living it') - 0.4)),
    team('bo', 0.35, 'worried'), team('reggie', 0.35, 'worried'),
    team('ollie', 0.35, [[0, 'excited'], [c(w('How much mass')), 'thinking']]), team('kiki', 0.35, [[0, 'excited'], [c(w('living it')), 'amazed']]),
])

c, w = cw('S49')
TWN = w('perfect twin')
scene('S49', [
    sun([[0, 1500], [c(0.3), 1500], [c(2.0), 960]], [[0, 260], [c(2.0), 440]], [[0, 26], [c(0.3), 26], [c(2.0), 220]], 3, ident='puppis'),
    tx('L2 Puppis, ~200 Light-Years Away', 960, 110, 56, 'paper', at=c(w('L2 Puppis'))),
    dict(t='x004_wind', x=960, y=440, r0=240, r1=430, flat=1, k=[[c(w('old giant')), 0], [c(w('old giant') + 1.4), 1]], at=c(w('old giant') - 0.2), enter='fade', ident='pwind'),
    icon('radio', 330, 760, 150, at=c(w('ALMA') - 0.4)),
    tx('ALMA, Chile', 330, 880, 38, 'paper', at=c(w('ALMA'))),
    tx('~10 Billion Years Old', 960, 760, 48, 'lemon', at=c(w('10 billion'))),
    sun(840, 900, 44, 0, ident='young', at=c(TWN - 1.0)),
    sun(1080, 900, 44, 0, ident='ours', at=c(TWN - 0.4)),
    tx('Twins', 960, 990, 40, 'lemon', at=c(TWN)),
    tx('5 Billion Years Ago', 840, 990, 30, 'paper', at=c(TWN - 0.8), until=c(TWN - 0.1)),
    cap('KU Leuven (2016)', c(w('In 2016'))),
    ch('stella', 1620, 950, 280, [[0, 'happy'], [c(w('10 billion')), 'amazed'], [c(TWN), 'love']], at=c(w('Leen Decin') - 0.3)),
    name_tag('Leen Decin, KU Leuven', 1620, 1010, at=c(w('Leen Decin'))),
], bg='space')

c, w = cw('S50')
scene('S50', [
    sun(960, 440, [[0, 220], [c(w('a third')), 220], [c(w('a third') + 1.6), 190]], 3, ident='puppis'),
    dict(t='x004_wind', x=960, y=440, r0=240, r1=430, flat=1, k=[[0, 1], [c(w('a third')), 1], [c(w('a third') + 1.6), 1.0]], ident='pwind'),
    dict(t='bar', x=1260, y=180, w=520, h=44, f=[[0, 1], [c(w('a third')), 1], [c(w('a third') + 1.6), 0.67]], label='Mass', val=[[0, '100%'], [c(w('a third') + 1.6), '~67%']], color='lemon', at=c(w('Since then'))),
    tx('Already Lost ~1/3', 1520, 270, 40, 'lemon', at=c(w('a third') + 0.6)),
    dict(t='x004_orbit', x=960, y=440, R=420, r=18, k='mars', flat=0.42, a0=200, speed=14, at=c(w('orbiting') - 0.3), enter='fade'),
    tx('Likely a Planet, ~2x Earth-Sun Distance', 960, 780, 42, 'paper', at=c(w('most likely'))),
    tx('A Preview of Our Sun', 960, 900, 62, 'lemon', at=c(w('preview'))),
    tx('L2 Puppis', 420, 200, 48, 'paper', at=c(0.0)),
    ch('stella', 1620, 950, 280, [[0, 'love'], [c(w('a third')), 'amazed'], [c(w('preview')), 'excited']]),
], bg='space')

c, w = cw('S51')
WW, TT = w('If the wind'), w('If the Sun loses')
M51 = [[0, 0.35], [c(w('gets away')), 0.35], [c(w('survives')), 1], [c(TT), 1], [c(w('Earth is swallowed')), -1], [c(w('researchers')), -1], [c(w('likely') + 1.2), 0.45]]
scene('S51', [
    sun(960, [[0, 440], [c(0.2), 440], [c(1.8), 430]], [[0, 190], [c(0.2), 190], [c(1.8), 90]], 3, ident='puppis'),
    dict(t='x004_orbit', x=960, y=430, R=[[0, 200], [c(w('gets away')), 200], [c(w('survives')), 290], [c(TT), 290], [c(w('Earth is swallowed')), 80], [c(w('researchers')), 80], [c(w('likely') + 1.2), 270]],
         o=[[c(w('Earth is swallowed')) - 0.02, 1], [c(w('Earth is swallowed')), 0.2], [c(w('researchers')), 0.2], [c(w('researchers')) + 0.04, 1]], r=22, flat=0.5, a0=10, speed=12, at=c(max(w('Using that'), 1.5)) - 0.01, enter='fade'),
    tx('Wind Wins: Earth Escapes', 960, 120, 56, 'aqua', at=c(WW), until=c(TT - 0.2)),
    tx('Tide Wins: Earth Is Swallowed', 960, 120, 56, 'red', at=c(TT), until=c(w('researchers') - 0.2)),
    tx('Survival: Likely, Not Certain', 960, 120, 60, 'lemon', at=c(w('researchers'))),
    badge(960, 210, at=c(w('likely')), s='model'),
    rope(M51),
    tx('Tide', 315, 640, 46, 'red'), tx('Wind', 1605, 640, 46, 'aqua'),
    team('bo', M51, [[0, 'worried'], [c(w('the tide wins')), 'excited'], [c(w('researchers')), 'neutral']]),
    team('reggie', M51, [[0, 'worried'], [c(w('the tide wins')), 'proud'], [c(w('researchers')), 'neutral']]),
    team('ollie', M51, [[0, 'thinking'], [c(w('survives')), 'excited'], [c(TT), 'worried'], [c(w('likely')), 'happy']]),
    team('kiki', M51, [[0, 'amazed'], [c(w('survives')), 'excited'], [c(TT), 'scared'], [c(w('likely')), 'happy']]),
])

c, w = cw('S52')
scene('S52', [
    sun(960, [[0, 430], [c(0.3), 430], [c(1.8), 470]], [[0, 90], [c(0.3), 90], [c(1.8), 120]], 3, ident='puppis'),
    dict(t='x004_orbit', x=960, y=470, R=180, r=12, k='mercury', flat=0.5, a0=60, speed=20, o=[[c(w('still lost')), 1], [c(w('still lost') + 1.0), 0]], at=c(0.0), enter='fade'),
    dict(t='x004_orbit', x=960, y=470, R=250, r=18, k='venus', flat=0.5, a0=200, speed=15, o=[[c(w('still lost')) + 0.02, 1], [c(w('still lost') + 1.3), 0]], at=c(0.0), enter='fade'),
    dict(t='x004_orbit', x=960, y=470, R=360, r=22, k='earth', flat=0.5, a0=10, speed=11, dry=[[c(w('scorched')), 0], [c(w('scorched') + 1.4), 1]], at=c(0.0), enter='fade'),
    dict(t='x004_orbit', x=960, y=470, R=500, r=18, k='mars', flat=0.5, a0=130, speed=8, at=c(w('Mars') - 0.2), enter='fade'),
    tx('Mercury and Venus: Lost', 960, 110, 54, 'red', at=c(w('still lost'))),
    tx('Mars: Good Chance', 1500, 300, 44, 'tangerine', at=c(w('Mars'))),
    tx('Earth: Scorched and Lifeless', 960, 900, 54, 'paper', at=c(w('scorched'))),
    team('ollie', 0.45, [[0, 'happy'], [c(w('scorched')), 'sad']], h=210),
])

c, w = cw('S53')
GR = w('one and a half')
scene('S53', [
    sun(760, 520, [[0, 90], [c(w('red giant swelling')), 90], [c(w('red giant swelling') + 1.2), 120], [c(w('still there') - 0.6), 90]], [[0, 2.6]], ident='baekdu'),
    dict(t='x004_orbit', x=760, y=520, R=300, r=22, k='jupiter', flat=0.55, a0=30, speed=10, enter='fade'),
    dict(t='circle', x=760, y=520, r=[[c(GR), 90], [c(GR + 1.6), 450]], stroke='red', w=5, dashed=True, o=0.8, at=c(GR), until=c(w('still there'))),
    tx("Halla: The Planet That Shouldn't Exist", 960, 110, 54, 'lemon', at=c(w('called Halla'))),
    tx('Baekdu', 760, 660, 38, 'paper', at=c(w('called Baekdu'))),
    tx('It Should Have Been Swallowed', 760, 940, 44, 'red', at=c(GR), until=c(w('still there') - 0.1)),
    tx('Still There', 760, 940, 52, 'aqua', at=c(w('still there'))),
    dict(t='bubble', x=1440, y=420, w=420, h=260, tail=1, at=c(w('One idea') - 0.2)),
    sun([[c(w('two stars')), 1380], [c(w('merged') + 0.6), 1440]], 400, 36, 1, ident='m1', at=c(w('two stars'))),
    sun([[c(w('two stars')), 1500], [c(w('merged') + 0.6), 1440]], 400, 30, 2, ident='m2', at=c(w('two stars'))),
    tx('Two Stars Merged?', 1440, 500, 38, 'paper', at=c(w('merged'))),
    cap('University of Hawaii (2023)', c(w('Astronomers have'))),
    ch('kiki', 1690, 950, 270, [[0, 'happy'], [c(w('still there')), 'amazed'], [c(w('Nobody is sure')), 'confused'], [c(w('One idea')), 'thinking']], at=c(w('Astronomers have'))),
], bg='space')

# ================================================================ 10. After the Meal
c, w = cw('S54')
HF = w('helium flash')
scene('S54', [
    dict(t='x004_core', x=960, y=470, R=[[0, 360], [c(w('shrinks back')), 360], [c(w('shrinks back') + 2.0), 210]], core=[[0, 80], [c(w('hot enough')), 80], [c(w('hot enough') + 1.0), 100]],
         age=[[0, 3], [c(w('shrinks back')), 3], [c(w('shrinks back') + 2.0), 2.2]], ash=1, fuse=0, glow=[[c(w('hot enough')), 0], [c(w('hot enough') + 1.0), 1]], cut=1, ident='core10'),
    dict(t='burst', x=960, y=470, r=260, color='lemon', at=c(HF), sfx=[[c(HF), 'big', 5]]),
    tx('Top Floor', 960, 110, 60, 'paper', at=c(w('Top floor'))),
    tx('The Helium Flash', 960, 960, 64, 'lemon', at=c(HF)),
    ch('tess', 1640, 950, 280, [[0, 'happy'], [c(HF), 'shocked'], [c(w('shrinks back')), 'happy']], entrance='none'),
    doors_open(c, w, 'Top Floor'),
], bg='space')

c, w = cw('S55')
LG = w('lets go')
scene('S55', [
    dict(t='x004_core', x=960, y=470, R=[[0, 210], [c(w('swells one')), 210], [c(w('swells one') + 1.6), 330], [c(LG), 330], [c(w('drift away') + 1.0), 40]],
         core=[[0, 100], [c(LG), 100], [c(w('drift away') + 1.0), 30]], age=[[0, 2.2], [c(w('swells one') + 1.6), 3], [c(LG), 3], [c(w('drift away') + 1.0), 0.6]],
         ash=1, fuse=0, glow=1, cut=[[0, 1], [c(LG), 1], [c(LG + 1.0), 0]], ident='core10'),
    dict(t='x004_nebula', x=960, y=470, r=400, k=[[c(LG), 0], [c(w('planetary nebula')), 1]], at=c(LG - 0.2), enter='fade', ident='nebula'),
    tx('A Planetary Nebula', 960, 110, 64, 'aqua', at=c(w('planetary nebula'))),
    tx('Glows ~10,000 Years', 960, 920, 50, 'lemon', at=c(w('10,000'))),
    tx('Models Disagree on How Bright', 960, 995, 36, 'paper', at=c(w('Not every'))),
    cap('University of Manchester (2018)', c(w('2018 study')), until=c(w('Not every') - 0.2)),
    ch('tess', 1640, 950, 280, [[0, 'happy'], [c(LG), 'amazed'], [c(w('planetary nebula') + 0.8), 'love']]),
], bg='space')

c, w = cw('S56')
WD = w('white dwarf')
FE = w('dark, frozen')
scene('S56', [
    dict(t='x004_nebula', x=960, y=470, r=400, k=1, o=[[0, 1], [c(WD), 1], [c(WD + 2.0), 0.35]], ident='nebula'),
    dict(t='x004_core', x=960, y=470, R=40, core=30, age=0.6, ash=1, fuse=0, glow=1, cut=0, ident='core10', until=c(WD + 0.4)),
    planet('wd', 960, 470, 34, at=c(WD - 0.2), ident='wd'),
    tx('A White Dwarf', 960, 110, 64, 'paper', at=c(WD)),
    earth(1100, 470, 34, at=c(w('size of Earth') - 0.2), opacity=[[0, 1], [c(w('In 2021')), 1], [c(w('In 2021') + 1.0), 0]], ident='earthsize'),
    tx("Half the Sun's Mass, Earth-Sized", 960, 210, 46, 'lemon', at=c(w('half its old'))),
    dict(t='x004_orbit', x=960, y=470, R=560, r=30, k='jupiter', flat=0.42, a0=-30, speed=6, at=c(w('Jupiter-like') - 0.3), enter='fade'),
    tx('Like a Planet Found in 2021', 960, 900, 44, 'paper', at=c(w('Jupiter-like'))),
    dict(t='x004_orbit', x=960, y=470, R=330, r=20, k='earth', flat=0.42, a0=150, speed=9, dark=0.6, at=c(FE - 0.3), enter='fade'),
    tx('A Dark, Frozen Earth?', 960, 990, 46, 'aqua', at=c(FE)),
    cap('University of Tasmania (2021)', c(w('In 2021')), until=c(FE - 0.3)),
    ch('tess', 1700, 950, 260, [[0, 'love'], [c(w('Jupiter-like')), 'amazed'], [c(FE), 'happy']]),
], bg='space')

# ================================================================ 11. The Whole Ride
c, w = cw('S57')
TL, PXG = 200, 190    # timeline start and pixels per billion years


def gx(gyr):
    return round(TL + gyr * PXG)


MARKS = [('Today', 0, 'Today'), ('one to two', 1.5, '1 to 2 Billion'), ('three and a half', 3.5, '3.5 Billion'), ('five to six', 5.75, '5 to 6.5 Billion'), ('seven and a half', 7.5, '~7.5 Billion')]
ox = [[0, gx(0)]]
for k, (word, g, _) in enumerate(MARKS):
    if k:
        ox += [[c(w(word) - 1.6), ox[-1][1]], [c(w(word) - 0.2), gx(g)]]
scene('S57', [
    tx('The Whole Ride', 960, 120, 64, 'lemon', at=c(w('whole ride'))),
    dict(t='line', x=TL, y=560, dx=8 * PXG, w=6, secs=1.6, at=c(w('look at')), until=1.0),
    sun(gx(0), 450, 44, 0, ident='tl0', at=c(w('Today') - 0.2)),
    tx('Today', gx(0), 620, 36, 'paper', at=c(w('Today'))),
    dict(t='x004_range', x=gx(1.5), y=560, w=PXG, color='aqua', f=[[c(w('one to two')), 0], [c(w('one to two') + 1.0), 1]], at=c(w('one to two') - 0.2)),
    earth(gx(1.5), 450, 44, dry=[[c(w('oxygen crashes')), 0], [c(w('vanish')), 0.8]], ident='tl1', at=c(w('one to two'))),
    tx('1 to 2 Billion', gx(1.5), 620, 34, 'aqua', at=c(w('one to two'))),
    badge(gx(1.5), 340, at=c(w('vanish'))),
    sun(gx(3.5), 450, 50, 1, ident='tl2', at=c(w('three and a half') - 0.2)),
    tx('3.5 Billion', gx(3.5), 620, 34, 'paper', at=c(w('three and a half'))),
    dict(t='x004_range', x=gx(5.75), y=560, w=1.5 * PXG, color='red', f=[[c(w('five to six')), 0], [c(w('five to six') + 1.0), 1]], at=c(w('five to six') - 0.2)),
    sun(gx(5.75), 430, 72, 3, ident='tl3', at=c(w('red giant') - 0.4)),
    tx('5 to 6.5 Billion', gx(5.75), 620, 34, 'tangerine', at=c(w('five to six'))),
    tx('~7.5 Billion', gx(7.5), 620, 34, 'paper', at=c(w('seven and a half'))),
    tx('Swallowed?', gx(7.5), 400, 40, 'red', at=c(w('swallowed'))),
    tx('Or Escapes?', gx(7.5), 470, 40, 'aqua', at=c(w('might just escape'))),
    ch('ollie', ox, 950, 260, [[0, 'happy'], [c(w('oxygen crashes')), 'worried'], [c(w('hottest')), 'amazed'], [c(w('red giant')), 'shocked'], [c(w('might just escape')), 'thinking']]),
])

c, w = cw('S58')
NW = w("Let's not waste it")
RX = [('kiki', 420, 'girl'), ('reggie', 640, ''), ('bo', 860, ''), ('ollie', 1080, ''), ('tess', 1300, ''), ('stella', 1520, '')]


def ground(x):
    return round(2200 - (1400 ** 2 - (x - 960) ** 2) ** 0.5) + 6


scene('S58', [
    earth(960, 2200, 1400, ident='home', at=c(w('So will')) - 0.01),
    sun(1640, 230, 110, 0, ident='home_sun', at=c(w('first floor'))),
    tx('So Will the Sun Eat Earth?', 860, 120, 60, 'paper', at=c(w('So will'))),
    stamp('Maybe', 860, 240, at=c(w('Maybe')), color='lemon', size=80),
    tx('~1 Billion Years of Livable Planet', 860, 400, 52, 'lemon', at=c(w('roughly a billion'))),
    badge(860, 480, at=c(w('roughly a billion') + 0.8)),
    *[ch(who, x, ground(x), 230, [[0, 'happy'], [c(w('first floor')), 'neutral'], [c(w('ground floor')), 'happy'], [c(NW), 'excited']],
         pose=[[0, None], [c(NW), 'armsUp']], at=c(w(word)), entrance='peek')
      for (who, x, _), word in zip(RX, ['So will', 'Maybe', 'real deadline', None, 'right now', 'ground floor']) if word],
    # Ollie rode the whole timeline: he walks over from the last mark and climbs onto Earth with the others
    ch('ollie', [[0, gx(7.5)], [c(w('So will') + 0.6), gx(7.5)], [c(w('So will') + 3.0), 1080]], [[0, 950], [c(w('So will') + 3.0), ground(1080)]],
       [[0, 260], [c(w('So will') + 3.0), 230]], [[0, 'thinking'], [c(w('Maybe')), 'happy'], [c(w('first floor')), 'neutral'], [c(w('ground floor')), 'happy'], [c(NW), 'excited']],
       pose=[[0, None], [c(NW), 'armsUp']]),
])

# ================================================================ 12. Outro
c, w = cw('S59')
scene('S59', [
    tx('Next Time: The Wow! Signal', 960, 110, 72, 'lemon', at=c(w('next time'))),
    dict(t='rect', x=620, y=500, w=640, h=420, rx=24, fill='grid', stroke='paper', at=c(w('next time') + 0.2)),
    icon('radio', 460, 520, 200, at=c(w('radio signal'))),
    tx('1977', 460, 680, 44, 'paper', at=c(w('1977'))),
    dict(t='paper', x=760, y=500, w=220, h=300, lines=6, at=c(w('astronomer'))),
    tx('Wow!', 760, 500, 60, 'red', at=c(w('Wow'))),
    dict(t='circle', x=760, y=500, r=82, stroke='red', w=6, at=c(w('Wow') + 0.1)),
    dict(t='circle', x=1240, y=800, r=96, fill='grid', stroke='lemon', w=6, at=c(w('Subscribe'))),
    tx('Subscribe', 1240, 800, 36, 'lemon', at=c(w('Subscribe') + 0.1)),
    dict(t='ring', x=1240, y=800, r=112, n=20, secs=0.8, color='lemon', pulse=[[c(w('Subscribe') + 0.3), 0], [c(w('Subscribe') + 0.9), 1], [1, 0.4]], at=c(w('Subscribe') + 0.1)),
    ch('tess', 1620, 930, 280, [[0, 'happy'], [c(w('Wow')), 'amazed'], [c(w('big questions')), 'excited']], pose=[[0, None], [c(w('Subscribe')), 'wave']], at=c(w('next time'))),
    tx('Keep Asking the Big Questions', 1300, 1005, 46, 'lemon', at=c(w('keep asking'))),
], bg='space')



REORDERED = []


def _clean_keys(v):
    """Keyframe lists must have strictly increasing times (cue times clamp to 0 and 1, so they can collide):
    sort them, and where two keys share a time keep the later one for numbers (a jump would be a snap anyway)."""
    if not (isinstance(v, list) and v and all(isinstance(k, list) and len(k) == 2 and isinstance(k[0], (int, float)) for k in v)):
        return v
    if any(b[0] < a[0] - 1e-4 for a, b in zip(v, v[1:])):
        REORDERED.append(v)
    v = sorted(v, key=lambda k: k[0])
    numeric = all(isinstance(k[1], (int, float)) for k in v)
    out = []
    for a, b in v:
        if out and a <= out[-1][0] + 1e-4:
            if numeric:
                out[-1] = [out[-1][0], b]
                continue
            a = round(out[-1][0] + 0.0005, 4)
        out.append([a, b])
    return out


for _s in SK.S:
    for _e in _s['els']:
        for _k in list(_e):
            if _k in ('sfx',):
                continue
            _n = len(REORDERED)
            _e[_k] = _clean_keys(_e[_k])
            if len(REORDERED) > _n:
                print(f"warning: {_s.get('id')} {_e.get('t')} {_k}: keyframes out of order {REORDERED[-1]}")

finish()
