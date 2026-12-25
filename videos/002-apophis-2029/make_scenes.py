"""Writes scenes.json for video 002 (Apophis 2029). Times are fractions of each scene.

Run: python3 videos/002-apophis-2029/make_scenes.py
Follows screenplay.md (draft 4, S01..S62). Every action is timed to the narrator with
T('phrase'): the scene fraction at which that phrase is spoken (from the sentence times in
narration/timing.json, spread over the sentence by character position), so a re-recorded
narration only moves the actions with the words.
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
import scenekit as SK

init(__file__)


# ---------------------------------------------------------------- timing helpers
def words(sid):
    """T(phrase, off=0, k=0): scene fraction when `phrase` (k-th time) is spoken, plus `off` seconds.
    T(None, off) = fraction `off` seconds after the narration starts. T.d(sec) = a duration as a fraction."""
    c = cue(sid)
    P = next(p for p in SK.TIMING['paragraphs'] if p['scene'] == sid)

    def T(phrase=None, off=0.0, k=0):
        if phrase is None:
            return c(off)
        n = -1
        for s in P['sentences']:
            low = s['text'].lower()
            i = -1
            while True:
                i = low.find(phrase.lower(), i + 1)
                if i < 0:
                    break
                n += 1
                if n == k:
                    sec = s['start'] + (s['end'] - s['start']) * i / max(1, len(s['text'])) - P['start']
                    return c(sec + off)
        raise KeyError(f'{sid}: {phrase!r} not in the narration')

    T.d = lambda sec: round(sec / secs(sid), 4)
    return T


def walk(x0, x1, a, dur_frac):
    """Hand-made walk path: from x0 at fraction a to x1 at a + dur_frac (the motion director adds the walk)."""
    return [[round(max(0, a), 4), x0], [round(min(0.99, a + dur_frac), 4), x1]]


# ---------------------------------------------------------------- recurring pieces
def earth(x, y, r, **k): return dict(t='globe', x=x, y=y, r=r, **k)
def moon(x, y, s=80, **k): return icon('moon', x, y, s, **k)
def rock(x, y, r, **k): return dict(t='x002_rock', ident='rock', x=x, y=y, r=r, **k)
def label(s, x, y, size=36, color='paper', **k): return tx(s, x, y, size, color, font='body', **k)
def card(x, y, w, h, **k): return dict(t='rect', x=x, y=y, w=w, h=h, **{'rx': 24, 'fill': 'grid', 'stroke': 'paper', **k})
# The giant Earth the cast stands on: wide enough that everyone fits on a gentle curve. The engine keeps the feet on it
# (on=ON_EARTH, also while walking), leans them with it (shared/engine/ground.tsx).
ON_EARTH = dict(cx=960, cy=4100, r=3200)
def horizon(**k): return earth(960, 4100, 3200, **{'spin': 0.2, 'nokey': True, 'isGround': True, **k})
def hill(x): return round(4108 - (3200 ** 2 - (x - 960) ** 2) ** 0.5)  # feet height on it at x
NO_FLOOR = {'S01', 'S02', 'S03', 'S45', 'S46', 'S61'}  # space views and the giant Earth (the cast stands on its curve)
OWN_GROUND = {'S10', 'S11', 'S12', 'S30'}  # scenes that draw their own ground (the lift, the golf course)
def mk(shape, colour, w, h=None, **k): return dict(shape=shape, colour=colour, w=w, h=h or w, **k)  # key shape for morphs
ROCK_KEY = '#8A8A94'


# =================================================================== 1. Friday the 13th
T = words('S01')
scene('S01', [
    earth(760, 640, 200, spin=0.2),
    moon(1660, 250, 90),
    tx('Friday 13 April 2029', 960, 110, 64, 'lemon', at=T('Friday')),
    rock([[T('mountain', -0.6), 2080], [T('Not past'), 1500], [1, 1250]], [[T('mountain', -0.6), 230], [T('Not past'), 260], [1, 300]], 46,
         tumble=8, at=T('mountain', -0.6), sfx=[[T('mountain'), 'glide_down', 2]]),
    dict(t='ring', x=1660, y=250, r=95, n=22, secs=0.6, color='paper', at=T('Not past the Moon'), until=T('Past us', 0.6)),
    dict(t='strike', x=1660, y=250, s=110, at=T('Not past', 0.5), until=T('Past us', 0.8)),
    dict(t='ring', x=760, y=640, r=250, n=34, secs=0.9, color='lemon', pulse=[[T('Past us'), 0], [T('Past us', 0.6), 1], [1, 0.4]], at=T('Past us')),
], bg='space')

T = words('S02')
GO2 = T('if you stand', -0.2)
scene('S02', [
    earth([[0, 760], [GO2, 760], [GO2 + T.d(2.0), 960]], [[0, 640], [GO2, 640], [GO2 + T.d(2.0), 4100]],
          [[0, 200], [GO2, 200], [GO2 + T.d(2.0), 3200]], spin=0.2, isGround=True),
    dict(t='sats', x=760, y=640, r=340, flat=1, n=9, speed=0.12, at=T('ring'), until=GO2 + T.d(0.4)),
    tx('The Satellite Ring', 760, 230, 52, 'aqua', at=T('It will slip', 0.6), until=GO2),
    rock([[0, 1250], [T('ring'), 1060], [GO2, 280]], [[0, 300], [T('ring'), 330], [GO2, 460]], 46, tumble=8, until=GO2 + T.d(0.3)),
    label('Not to Scale', 400, 1012, 30, at=T('slip')),
    moon(1660, 250, 90, until=GO2 + T.d(0.3)),
    dict(t='ring', x=760, y=640, r=250, n=34, color='lemon', until=T('ring')),
    ch('stella', 760, hill(760), 250, [[0, 'happy'], [T('own eyes'), 'amazed'], [T('sliding'), 'excited']],
       pose=[[0, None], [T('sliding'), 'point']], at=T('own eyes', -0.2), look=[0.4, -1]),
    ch('ollie', 1060, hill(1060), 240, [[0, 'happy'], [T('No telescope'), 'amazed']], at=T('No telescope', -0.4), look=[0.4, -1]),
    dict(t='x002_star', ident='dot', x=[[T('small point'), 1560], [1, 640]], y=[[T('small point'), 230], [1, 330]], r=6,
         at=T('small point'), enter='fade', sfx=[[T('small point'), 'reveal', 2]]),
], bg='space')

T = words('S03')
scene('S03', [
    horizon(),
    ch('stella', 760, hill(760), 250, [[0, 'excited'], [T('scared'), 'worried']]),
    ch('ollie', 1060, hill(1060), 240, [[0, 'amazed'], [T('climbed'), 'worried'], [T('dangerous'), 'shocked']]),
    dict(t='flip', x=620, y=330, s=270, pages=[[0, '2029'], [T('Twenty five'), '2004'], [T('Christmas'), 'Dec 2004']],
         sfx=[[T('Twenty five'), 'card', 2]]),
    label('Chance of Hitting Earth', 1300, 150, 40, at=T('odds')),
    counter(300, 37, x=1300, y=275, prefix='1 in ', size=130, at=T('climbed'), secs=round((T('thirty seven') - T('climbed')) * secs('S03'), 2), color='flamingo'),
    ch('kiki', 1360, hill(1360), 240, [[0, 'neutral'], [T('climbed'), 'worried'], [T('thirty seven'), 'shocked']], at=T('Around Christmas')),
    stamp('Most Dangerous Ever Rated', 960, 560, at=T('No asteroid', -0.2), size=64),
], bg='space')

T = words('S04')
SERP = dict(t='x002_serpent', x=960, y=598, ident='serpent')
scene('S04', [
    dict(**SERP, k=[[0, 0.02], [T('swallow', -0.5), 1]], bite=[[T('swallow', -0.3), 0], [T('Sun god', 0.4), 1]],
         egypt=[[T('Egypt', -0.4), 0], [T('Egypt', 0.8), 1]], at=0, sfx=[[T('Apep'), 'move', 2], [T('swallow'), 'fear', 2]]),
    tx('Apophis', 960, 130, 110, 'lemon', at=0),
    label('After Apep, the Serpent of Chaos', 960, 245, 40, at=T('Apep')),
    label('Ancient Egypt', 370, 960, 34, at=T('Egypt')),
], bg='space')

T = words('S05')
scene('S05', [
    card(420, 400, 470, 360, at=T('So how')),
    # the serpent from S04 shrinks into the centre in the pause, and the asteroid named after it appears there
    dict(**SERP, k=1, bite=1, egypt=[[0, 1], [T(None, -0.6), 0]], straighten=[[0, 0], [T(None, -0.3), 1]], until=T(None, -0.3)),
    *orbit([rock([[0, 960], [T(None, -0.3), 960], [T('So how', 0.6), 420]], [[0, 560], [T(None, -0.3), 560], [T('So how', 0.6), 360]],
                 [[0, 150], [T(None, -0.3), 150], [T('So how', 0.6), 66]], tumble=3, at=T(None, -0.9), enter='fade',
                 opacity=[[T(None, -0.9), 0], [T(None, -0.3), 1]])],
           x=420, y=360, r=165, flat=0.34, n=4, speed=0.5, at=T('free show')),
    label('Disaster or Free Show?', 420, 520, 34, at=T('free show')),
    card(960, 400, 470, 360, at=T('Why did')),
    dict(t='x002_updown', x=960, y=365, w=310, h=180, k=[[T('Why did', 0.2), 0.02], [T('before', 0.1), 0.6], [T('went down', 0.9), 1]], at=T('Why did')),
    label('Up Before Down?', 960, 520, 34, at=T('Why did')),
    card(1500, 400, 470, 360, at=T('And what')),
    earth(1500, 360, 80, at=T('And what')),
    label('What Will Earth Do to It?', 1500, 520, 34, at=T('And what')),
    ch('ollie', 960, 940, 280, [[0, 'thinking'], [T("Let's find"), 'excited']], pose=[[0, 'chin'], [T("Let's find"), 'point']], at=T('So how', 0.5)),
])


# =================================================================== 2. Meet the Rock
T = words('S06')
STAND = T('Stand it on', 0.2)
scene('S06', [
    dict(t='line', x=200, y=940, dx=1520, dy=0, color='paper', w=4, at=0),
    rock(760, [[0, 640], [STAND, 640], [STAND + T.d(1.6), 688]], [[0, 180], [STAND, 180], [STAND + T.d(1.6), 254]],
         rot=[[STAND, 0], [STAND + T.d(1.6), -90]], tumble=0, wobble=2, sfx=[[STAND, 'rise', 2]]),
    label('Hundreds of Metres Across', 760, 425, 38, 'lemon', at=T('Apophis is', 0.2), until=STAND),
    dict(t='x002_tower', x=1230, y=938, h=490, at=T('it would be', -0.1), enter='fade', sfx=[[T('it would be'), 'glide_up', 2]]),
    label("At Least as Tall as the Eiffel Tower", 1000, 360, 40, 'lemon', at=T('at least', -0.3)),
    ch('reggie', 1560, 940, 120, [[0, 'happy'], [T('Eiffel'), 'amazed']], at=T('First', 0.6), look=[-0.6, -1]),
])

T = words('S07')
SHRINK = T('formed', -0.3)
scene('S07', [
    rock([[0, 760], [SHRINK, 760], [SHRINK + T.d(1.6), 960 - 2.4 * 140 * 0.77]], [[0, 688], [SHRINK, 688], [SHRINK + T.d(1.6), 540 + 2.4 * 140 * 0.64]],
         [[0, 254], [SHRINK, 254], [SHRINK + T.d(1.6), 10]], rot=[[0, -90], [T('stony'), -90], [T('rock,'), -20]],
         cut=[[T('rock,'), 0], [T('nickel'), 1], [SHRINK - T.d(0.2), 1], [SHRINK, 0]], until=SHRINK + T.d(1.8), sfx=[[T('nickel'), 'reveal', 2]]),
    label('Stone, With Nickel and Iron', 760, 330, 40, 'lemon', at=T('rock,', -0.2), until=SHRINK),
    dict(t='x002_tower', x=1230, y=938, h=490, grow=1, until=T('stony')),
    dict(t='x002_system', x=960, y=540, s=140, belt=[[SHRINK, 0], [T('asteroid belt'), 1]], jupiter=True, jr=3.3, labels=True,
         show=[[T('Today', -0.3), 0], [T('Today', 0.8), 1]], go=[[T('Today'), 0], [T('Today', 1.6), 1]], at=SHRINK, enter='fade', morphKey=mk('circle', 'lemon', 440)),
    label('Over 4 Billion Years Ago', 1560, 120, 40, 'lemon', at=T('more than four'), until=T('Today')),
    tx('Again and Again', 1560, 120, 56, 'flamingo', at=T('close to Earth', -0.3)),
    ch('reggie', 230, 940, 260, [[0, 'amazed'], [T('nickel'), 'happy'], [T('again and again'), 'excited']], entrance='walk', at=T('stony')),
], bg='space')

T = words('S08')
THROW = T('badly thrown')
scene('S08', [
    rock(960, 470, [[0, 40], [T('strange', 0.4), 210]], tumble=24, wobble=12, at=0, enter='fade', morphKey=mk('circle', ROCK_KEY, 240)),
    tx('It Tumbles', 420, 330, 60, 'lemon', at=T('tumbles')),
    tx('And Wobbles', 1500, 330, 60, 'aqua', at=T('wobbles')),
    ch('bo', 1500, 940, 260, [[0, 'happy'], [THROW, 'excited'], [THROW + T.d(1.6), 'amazed']],
       pose=[[0, None], [THROW - T.d(0.4), 'armsUp'], [THROW + T.d(0.6), None]], at=T('rugby', -1.2), look=[0.5, -1]),
    dict(t='x002_ball', x=[[THROW, 1460], [1, 2050]], y=[[THROW, 640], [1, -120]], s=90, spin=260, at=THROW, enter='fade',
         sfx=[[THROW, 'fast', 2]]),
], bg='space')

T = words('S09')
scene('S09', [
    dict(t='x002_system', x=960, y=470, s=210, a=0.922, show=1, go=1, labels=True, dotR=12, speed=1.2, enter='fade', morphKey=mk('circle', 'cobalt', 440)),
    label('Apophis: a Little Faster', 1470, 220, 36, 'flamingo', at=T('a little faster')),
    label('Than Earth', 1470, 280, 36, 'flamingo', at=T('a little faster', 0.3)),
    dict(t='chips', x=960, y=900, items=['2004', '2013', '2021', '2029'], colors=['paper', 'paper', 'paper', 'tangerine'], gap=260, size=48,
         on=[[T('every eight'), 0], [T('come close'), 3], [T('the one in 2029'), 3], [T('the one in 2029', 0.4), 4]]),
    dict(t='burst', x=960 + 1.5 * 260, y=900, r=140, color='tangerine', at=T('Not boring'), sfx=[[T('Not boring'), 'impact', 2]]),
    label('Far Away and Boring', 700, 990, 32, at=T('far away', -0.2), until=T('Not boring')),
    ch('ollie', 220, 940, 240, [[0, 'neutral'], [T('boring'), 'confused'], [T('Not boring'), 'amazed']], at=T('Right now', 0.4)),
], bg='space')

T = words('S10')
BASE = 980
RING = dict(x=760, y=BASE - 480, r=170, flat=0.2, n=5, speed=0.35)  # satellites round the lift: far half behind it, near half in front
def plat(h): return BASE - h - 10  # Ollie's feet on the platform
UP1 = T('400', -1.0); UP2 = T('much higher', -1.6)
scene('S10', [
    dict(t='x002_ground', x=760, y=BASE - 8, isGround=True, nokey=True, enter='fade'),
    label('Atmosphere', 1650, 862, 30, 'aqua', at=T('ground')),
    dict(t='sats', half='back', **RING, at=T('much higher')),
    dict(t='x002_elevator', x=760, y=BASE, H=860, h=[[0, 0], [UP1, 0], [T('400'), 130], [UP2, 130], [T('much higher'), 480]],
         rungs=[dict(y=0, label='Ground', at=0), dict(y=130, label='Space Station', at=T('400', -0.3)),
                dict(y=480, label='Weather and TV Satellites: Almost 100 Times Higher', at=T('much higher', -0.3), color='aqua')], at=T('To see why'), morphKey=mk('tall', 'paper', 60, 860, dy=-430)),
    ch('ollie', [[T('Ollie', -1.6), -200], [T('Ollie', 0.4), 760]], [[0, plat(0)], [UP1, plat(0)], [T('400'), plat(130)], [UP2, plat(130)], [T('much higher'), plat(480)]],
       210, [[0, 'happy'], [T('400'), 'excited'], [T('much higher'), 'amazed']], at=T('Ollie', -1.6), sfx=[[UP1, 'rise', 2]]),
    dict(t='sats', half='front', **RING, at=T('much higher')),
    tx('How Far Is Close?', 1420, 140, 64, 'paper', at=T('To see why', 0.1)),
    label('Not to Scale', 1540, 1042, 28, at=T('elevator')),
], bg='space')

T = words('S11')
scene('S11', [
    dict(t='x002_ground', x=760, y=BASE - 8, isGround=True, nokey=True, enter='fade'),
    label('Atmosphere', 1650, 862, 30, 'aqua', at=0),
    dict(t='sats', half='back', **RING),
    dict(t='x002_elevator', x=760, y=BASE, H=860, broken=T('Moon', -1.0), h=[[0, 480], [T('Moon', -1.0), 480], [T('ten times'), 720], [T('And on'), 720], [T('underneath', -0.6), 420]],
         rungs=[dict(y=0, label='Ground'), dict(y=130, label='Space Station'), dict(y=480, label='Weather and TV Satellites: Almost 100 Times Higher', color='aqua'),
                dict(y=720, label='Moon', at=T('ten times', -0.6)), dict(y=420, label='Apophis in 2029', at=T('underneath'), color='flamingo')]),
    moon(560, BASE - 720, 80, at=T('Moon')),
    rock([[T('underneath', -0.4), -80], [T('underneath', 0.8), 580]], BASE - 420, 34, tumble=10, at=T('underneath', -0.4), sfx=[[T('underneath'), 'move', 2]]),
    ch('ollie', 760, [[0, plat(480)], [T('Moon', -1.0), plat(480)], [T('ten times'), plat(720)], [T('And on'), plat(720)], [T('underneath', -0.6), plat(420)]], 210,
       [[0, 'amazed'], [T('Moon'), 'happy'], [T('underneath'), 'worried'], [T('twelve'), 'shocked']], look=[-1, 0.5]),
    dict(t='sats', half='front', **RING),
    tx('12 Times Closer Than the Moon', 1480, 740, 52, 'lemon', at=T("That's about", -0.1)),
    label('Not to Scale', 1540, 1042, 28),
], bg='space')

T = words('S12')
scene('S12', [
    dict(t='x002_ground', x=760, y=BASE - 8, isGround=True, nokey=True, enter='fade'),
    label('Atmosphere', 1650, 862, 30, 'aqua', at=0),
    dict(t='sats', half='back', **RING, until=T('civilisation', -0.4)),
    dict(t='x002_elevator', x=760, y=BASE, H=860, broken=True, h=[[0, 420], [T('few thousand', -1.0), 420], [T('few thousand', 1.4), 0]],
         rungs=[dict(y=0, label='Ground'), dict(y=130, label='Space Station'), dict(y=480, label='Weather and TV Satellites: Almost 100 Times Higher', color='aqua'),
                dict(y=720, label='Moon'), dict(y=420, label='Apophis in 2029', color='flamingo')], until=T('civilisation', -0.4)),
    moon(560, BASE - 720, 80, until=T('civilisation', -0.4)),
    rock(580, BASE - 420, 34, tumble=10, until=T('civilisation', -0.4)),
    ch('ollie', [[0, 760], [T('few thousand', 1.5), 760], [T('few thousand', 3.0), 420]],
       [[0, plat(420)], [T('few thousand', -1.0), plat(420)], [T('few thousand', 1.4), plat(0)]], 210,
       [[0, 'worried'], [T('once in a lifetime'), 'thinking'], [T('civilisation'), 'amazed']]),
    dict(t='sats', half='front', **RING, until=T('civilisation', -0.4)),
    stamp('Once Every Few Thousand Years', 1340, 360, at=T('few thousand'), color='lemon', size=62),
    tx('Once in a Civilisation', 1340, 560, 72, 'flamingo', at=T('more like', -0.2)),
    cap('NASA', at=T('NASA')),
], bg='space')


# =================================================================== 3. The Dot That Got Away
T = words('S13')
scene('S13', [
    dict(t='x002_dome', x=400, y=758, s=145, open=[[T('searching', -1.4), 0], [T('searching', 0.8), 1]], sfx=[[T('searching', -1.2), 'move', 3]]),
    tx('Kitt Peak, Arizona', 1200, 140, 64, 'paper', at=T('Kitt Peak')),
    label('June 2004', 1200, 230, 40, 'lemon', at=T('June')),
    ch('bo', 960, 940, 250, [[0, 'happy']], at=T('Roy'), look=[-0.6, -0.8]),
    name_tag('Roy Tucker', 960, 610, at=T('Roy')),
    ch('reggie', 1260, 940, 270, [[0, 'happy']], at=T('David'), look=[-0.6, -0.8]),
    name_tag('David Tholen', 1260, 590, at=T('David')),
    ch('tess', 1560, 940, 250, [[0, 'happy'], [T('searching'), 'thinking']], at=T('Fabrizio'), look=[-0.6, -0.8]),
    name_tag('Fabrizio Bernardi', 1560, 610, at=T('Fabrizio')),
], bg='space')

T = words('S14')
scene('S14', [
    dict(t='x002_dome', x=400, y=758, s=145, view=[[T('spot', -0.6), 0], [T('spot', 0.6), 1]], to=[545, -620, 545, -300]),
    dict(t='x002_field', x=1260, y=300, w=640, h=330, dot=[[T('spot'), 0.05], [T('two nights', -0.3), 0.25], [T('two nights', 0.8), 0.5]],
         lost=[[T('lose it', -0.2), 0], [T('lose it', 1.0), 1]], at=T('spot', -0.4)),
    label('Night 1', 1050, 520, 32, 'lemon', at=T('They follow'), until=T('lose it')),
    label('Night 2', 1260, 520, 32, 'lemon', at=T('two nights', -0.1), until=T('lose it')),
    tx('Lost', 1260, 540, 72, 'flamingo', at=T('lose it', 0.2), enter='stamp', until=T('With only', -0.2)),
    tx('Where Next?', 1260, 540, 64, 'paper', at=T('nobody can say')),
    ch('bo', 960, 940, 250, [[0, 'happy'], [T('faint dot'), 'amazed'], [T('lose it'), 'confused'], [T('normal'), 'neutral']], look=[0.4, -1]),
    ch('reggie', 1260, 940, 270, [[0, 'happy'], [T('faint dot'), 'amazed'], [T('lose it'), 'sad'], [T('nobody'), 'thinking']], look=[0, -1]),
    ch('tess', 1560, 940, 250, [[0, 'thinking'], [T('lose it'), 'worried'], [T('normal'), 'neutral']], look=[-0.3, -1]),
], bg='space')

T = words('S15')
scene('S15', [
    dict(t='x002_map', x=1000, y=400, w=920, at=0, enter='fade',
         marks=[dict(lon=-111.6, lat=32, label='Arizona', on=[[0, 1], [T('Siding'), 1], [T('Siding', 0.6), 0.5]]),
                dict(lon=149, lat=-31, label='Siding Spring, Australia', dx=-130, dy=48, on=[[T('Siding', -0.2), 0], [T('Siding', 0.6), 1]])]),
    dict(t='flip', x=1680, y=230, s=200, pages=[[0, 'Jun 2004'], [T('Six months'), 'Dec 2004']], sfx=[[T('Six months'), 'card', 2]]),
    dict(t='x002_fan', x=1180, y=770, L=480, spread=30, n=9, k=[[T('orbit', -0.2), 0], [T('orbit', 1.2), 1]], at=T('enough positions')),
    label('Possible Orbits', 1380, 990, 32, at=T('orbit')),
    ch('reggie', 520, 940, 270, [[0, 'thinking'], [T('same dot'), 'happy'], [T('strange'), 'confused']]),
    ch('bo', 300, 940, 250, [[0, 'neutral'], [T('same dot'), 'amazed']]),
    ch('tess', 760, 940, 250, [[0, 'neutral'], [T('strange'), 'worried']]),
], bg='space')


# =================================================================== 4. Why the Odds Went Up
TUBE = dict(x=240, y=430, L=1380)
T = words('S16')
scene('S16', [
    dict(t='x002_tube', **TUBE, w=[[0, 40], [T('blurry', -0.4), 40], [T('blurry', 1.2), 280]], copies=[[0, 0]], o=[[0, 0.3], [T('range'), 1]]),
    dict(t='x002_fan', x=240, y=430, L=1380, spread=12, n=7, k=[[0, 1], [T('blurry'), 0.6]], until=T('blurry', 1.0)),
    tx('Almost Everyone Gets This Wrong', 960, 120, 64, 'lemon', at=T("Here's"), until=T('When you first')),
    label('A Range of Possible Paths', 960, 120, 44, 'paper', at=T('range')),
    dict(t='x002_rock', ident='rock-real', x=1150, y=420, r=26, tumble=10, at=T('somewhere inside'), enter='fade'),
    label('The Real Asteroid Is Somewhere in Here', 1150, 640, 36, 'flamingo', at=T('The real', -0.2)),
    ch('ollie', 260, 940, 260, [[0, 'thinking'], [T('range'), 'neutral'], [T('somewhere inside'), 'happy']],
       pose=[[0, None], [T('Picture'), 'point'], [T('somewhere inside', 1.4), None]], at=T('When you first')),
], bg='space')

T = words('S17')
scene('S17', [
    dict(t='x002_tube', **TUBE, w=280),
    dict(t='x002_rock', ident='rock-real', x=1150, y=420, r=26, tumble=10, until=T('hurricane')),
    label('The Real Asteroid Is Somewhere in Here', 1150, 640, 36, 'flamingo', until=T('hurricane', -0.3)),
    dict(t='x002_hurricane', x=[[T('hurricane', -0.4), 1160], [1, 1250]], y=770, r=115, at=T('hurricane', -0.4), sfx=[[T('hurricane'), 'move', 2]]),
    dict(t='x002_tube', x=1260, y=770, L=520, w0=24, w=[[T('hurricane'), 24], [T('cone', 0), 220]], at=T('hurricane'), ident='cone'),
    label('Hurricane Forecast', 1300, 960, 34, at=T('hurricane')),
    tx('Somewhere in Here', 1520, 634, 48, 'lemon', at=T('a cone', 0.2)),
    ch('ollie', 260, 940, 260, [[0, 'happy'], [T('hurricane'), 'thinking'], [T('somewhere in here'), 'happy']], pose=[[0, None], [T('somewhere'), 'point']]),
], bg='space')

T = words('S18')
EIN = T('If Earth', 0.3)
scene('S18', [
    dict(t='x002_tube', **TUBE, w=280),
    earth([[0, 1720], [EIN, 1720], [EIN + T.d(1.6), 1340]], 430, 70, at=0, enter='fade'),
    dict(t='x002_meter', x=520, y=780, w=700, h=46, f=[[T('chance of impact'), 0], [T('how much', 0.6), 0.25]], color='flamingo',
         label='Chance of Impact', at=T('chance of impact')),
    label('= How Much of the Tube Earth Fills', 870, 850, 34, 'flamingo', at=T('simply', -0.3)),
    ch('ollie', 260, 940, 260, [[0, 'happy'], [T('chance of impact'), 'worried'], [T('simply'), 'thinking']]),
], bg='space')

T = words('S19')
scene('S19', [
    dict(t='x002_tube', **TUBE, w=[[0, 280], [T('thinner', -0.4), 280], [T('thinner', 1.0), 150]],
         off=[[0, 0], [T('shrinks away'), 0], [T('shrinks away', 1.6), -260]]),
    earth(1340, 430, 70),
    dict(t='x002_meter', x=520, y=780, w=700, h=46, f=[[0, 0.25], [T('thinner', 1.0), 0.4], [T('shrinks away', 1.6), 0.0]], color='flamingo',
         label='Chance of Impact'),
    label('Danger Drops to Zero', 870, 850, 34, 'aqua', at=T('the danger', -0.4)),
    ch('ollie', 260, 940, 260, [[0, 'thinking'], [T('zero'), 'happy']]),
    ch('bo', 1500, 940, 240, [[0, 'neutral'], [T('zero'), 'proud']], at=T('Most of the time')),
], bg='space')

T = words('S20')
scene('S20', [
    dict(t='x002_tube', **TUBE, w=[[0, 150], [T('But sometimes'), 300], [T('shrinks around', 0.2), 300], [T('smaller', 0.0, 0), 160]],
         off=[[0, -260], [T('But sometimes'), 0]], copies=0),
    earth(1340, 430, 70),
    dict(t='x002_meter', x=520, y=780, w=700, h=46, f=[[0, 0], [T('But sometimes'), 0.25], [T('fills more'), 0.25], [T('The odds go up'), 0.8]], color='flamingo',
         label='Chance of Impact', sfx=[[T('The odds go up'), 'glide_up', 2]]),
    label('Odds Go Up', 870, 850, 34, 'flamingo', at=T('The odds go up')),
    tx('Not Because It Moved Closer', 1260, 140, 52, 'paper', at=T('Not because'), until=T('Only because')),
    tx('Odds Up = Uncertainty Down', 1260, 140, 60, 'lemon', at=T('uncertainty got smaller', -0.4)),
    ch('ollie', 260, 940, 260, [[0, 'happy'], [T('odds go up'), 'shocked'], [T('Only because'), 'thinking']]),
    ch('bo', [[0, 1500], [T('But sometimes', 0.2), 1500], [T('But sometimes', 2.4), 2150]], 940, 240, [[0, 'proud'], [T('But sometimes'), 'confused']], until=T('But sometimes', 2.6)),
    ch('kiki', 1560, 940, 250, [[0, 'neutral'], [T('The odds go up'), 'shocked'], [T('exactly what happened'), 'worried']], at=T('The odds go up', -0.6)),
], bg='space')

T = words('S21')
scene('S21', [
    dict(t='flip', x=300, y=300, s=220, pages=[[0, '24 Dec']], at=0),
    label('Christmas Eve 2004', 960, 120, 44, 'lemon', at=0),
    tx('1 in 60', 960, 260, 130, 'flamingo', at=T('one in sixty'), enter='stamp'),
    dict(t='x002_torino', x=960, y=560, w=1300, h=80, v=[[T('level 4', -0.6), 0], [T('level 4', 1.0), 4]], at=T('danger scale', -0.4),
         sfx=[[T('level 4'), 'glide_up', 2]]),
    label('Asteroid Danger Scale, 0 to 10', 960, 680, 36, at=T('danger scale')),
    stamp('Never Reached Before or Since', 960, 790, at=T('Nothing had ever', 0.4), color='red', size=60),
    ch('kiki', 1560, 940, 240, [[0, 'worried'], [T('level 4'), 'scared'], [T('nothing has since'), 'shocked']]),
    cap('NASA JPL', at=T('NASA')),
], bg='space')

T = words('S22')
scene('S22', [
    dict(t='flip', x=300, y=300, s=220, pages=[[0, '24 Dec'], [T('next few days'), '25 Dec'], [T('kept rising'), '26 Dec'], [T('December 27th'), '27 Dec']],
         sfx=[[T('December 27th'), 'card', 2]]),
    tx('1 in 60', 960, [[0, 260], [T('odds', -0.6), 260], [T('odds', 0.6), 300]], 130, 'flamingo', at=0, until=T('kept rising', 0.4)),
    counter(60, 37, x=960, y=470, prefix='1 in ', size=210, at=T('kept rising', 0.3), secs=round((T('thirty seven') - T('kept rising', 0.3)) * secs('S22'), 2), color='flamingo'),
    ch('kiki', 1560, 940, 240, [[0, 'shocked'], [T('thirty seven'), 'scared']]),
], bg='space')

T = words('S23')
scene('S23', [
    dict(t='x002_dots', x=760, y=470, n=37, cols=10, hot=1, gap=70, k=[[0, 0], [T('very likely', -0.6), 1]]),
    tx('Very Likely a Miss', 760, 130, 64, 'aqua', at=T('very likely')),
    dict(t='x002_plane', x=[[T('plane', -0.4), -300], [1, 2200]], y=[[T('plane', -0.4), 330], [1, 250]], s=260, at=T('plane', -0.4), sfx=[[T('plane'), 'fast', 2]]),
    tx('Would You Get on It?', 760, 985, 60, 'lemon', at=T('chance of', 0.1)),
    ch('kiki', 1540, 940, 260, [[0, 'scared'], [T('very likely'), 'thinking'], [T('would you'), 'worried']], motion=[[0, 'idle'], [T('would you', 0.4), 'shake'], [T('would you', 1.6), 'idle']]),
], bg='space')


# =================================================================== 5. The Photo That Changed Everything
T = words('S24')
scene('S24', [
    # the observatory's photo archive: a filing cabinet with one drawer pulled out
    dict(t='x002_cabinet', x=390, y=938, open=[[0, 0], [T('digging', -0.5), 0], [T('digging', 0.6), 1]], at=T('Spacewatch', -0.3), enter='rise', sfx=[[T('digging', -0.4), 'move', 2]]),
    label('Photo Archive', 390, 330, 38, 'lemon', at=T('Spacewatch', 0.3)),
    tx('The Twist', 1300, 120, 76, 'lemon', at=T('twist'), enter='stamp'),
    label('Spacewatch, Tucson, Arizona', 1300, 230, 40, at=T('Spacewatch')),
    # the old photos come up out of the open drawer
    dict(t='x002_plates', x=[[T('digging', 0.7), 430], [T('old photos', 1.0), 900]], y=[[T('digging', 0.7), 520], [T('old photos', 0.2), 470], [T('old photos', 1.0), 560]], scale=[[T('digging', 0.7), 0.35], [T('old photos', 1.0), 1]], n=5, at=T('digging', 0.7), enter='fade'),
    ch('stella', [[T('Anne', -1.6), 2050], [T('Anne', 0.4), 1340]], 940, 250, [[0, 'happy'], [T('digging'), 'thinking'], [T('old photos'), 'excited']], at=T('Anne', -1.6)),
    name_tag('Anne Descour', 1340, 620, at=T('Anne')),
    ch('bo', [[T('Jeff', -1.6), 2150], [T('Jeff', 0.4), 1640]], 940, 250, [[0, 'happy'], [T('old photos'), 'amazed']], at=T('Jeff', -1.6)),
    name_tag('Jeff Larsen', 1640, 620, at=T('Jeff')),
])

T = words('S25')
scene('S25', [
    # the observatory's photo archive: a filing cabinet with one drawer pulled out
    dict(t='x002_cabinet', x=390, y=938, open=1),
    label('Photo Archive', 390, 330, 38, 'lemon'),
    dict(t='x002_plates', x=900, y=560, n=5, flip=[[0, 0], [T('On pictures'), 0], [T('March'), 4]], mag=[[T('found it', -0.2), 0], [T('found it', 0.8), 1]], date='March 2004',
         sfx=[[T('found it'), 'reveal', 2]]),
    label('March 2004', 900, 330, 44, 'lemon', at=T('March')),
    tx('3 Months Before Discovery', 1000, 120, 64, 'paper', at=T('Three months')),
    ch('bo', 1640, 940, 250, [[0, 'thinking'], [T('found it'), 'amazed'], [T('Nobody'), 'happy']], look=[-1, -0.4]),
    ch('stella', 1340, 940, 250, [[0, 'thinking'], [T('found it'), 'amazed'], [T('Nobody'), 'confused']], look=[-1, -0.4]),
])

T = words('S26')
scene('S26', [
    dict(t='bar', x=320, y=230, w=900, h=44, f=[[0, 0.67], [T('three months', -0.3), 0.67], [T('three months', 0.9), 1]], color='aqua',
         label='Record of Where Apophis Has Been'),
    label('+3 Months', 1340, 230, 36, 'aqua', at=T('three months', 0.9)),
    dict(t='x002_tube', x=240, y=560, L=1380, w=[[0, 280], [T('tube shrank', -0.2), 280], [T('tube shrank', 1.2), 140]],
         off=[[0, 0], [T('Earth fell', -0.4), 0], [T('Earth fell', 1.4), -240]], at=0, enter='fade'),
    earth(1340, 560, 70, at=0, enter='fade'),
    tx('Earth Is Outside', 1340, 680, 56, 'aqua', at=T('Earth fell', -0.4)),
    ch('stella', 1560, 940, 240, [[0, 'happy'], [T('Earth fell'), 'excited']]),
    ch('bo', 160, 940, 240, [[0, 'happy'], [T('sharper'), 'thinking'], [T('Earth fell'), 'excited']]),
], bg='space')

T = words('S27')
scene('S27', [
    earth([[T('close pass', -0.8), 1340], [T('close pass', 0.4), 1480]], 560, 70),
    tx('Earth Is Outside', 1340, 680, 56, 'aqua', until=T('Moon', -0.5)),
    stamp('2029 Hit: Ruled Out', 960, 220, at=T('A hit in 2029', 0.8), color='aqua', size=72),
    stamp('Moon Hit: Ruled Out', 960, 380, at=T('Moon'), color='aqua', size=64),
    tx('The Close Pass Stayed', 960, 560, 56, 'lemon', at=T('close pass')),
    ch('bo', 560, 940, 240, [[0, 'happy'], [T('ruled out'), 'excited']]),
    ch('stella', 960, 940, 240, [[0, 'happy'], [T('ruled out'), 'excited']], pose=[[0, None], [T('ruled out'), 'armsUp']]),
    ch('kiki', 1360, 940, 240, [[0, 'happy'], [T('collision was gone'), 'excited']], pose=[[0, None], [T('collision'), 'armsUp']], at=T('Moon', -0.4)),
])


# =================================================================== 6. The Keyhole Problem
T = words('S28')
BEND = T('bends', -0.2)
scene('S28', [
    earth(960, 600, 120),
    dict(t='line', x=1900, y=260, dx=-1880, dy=420, color='paper', w=4, dashed=True, at=T('close to a planet'), until=BEND + T.d(2.5)),
    dict(t='flyer', kind='rock', x=0, y=0, s=180, color='flamingo', pts=[(1900, 260), (1400, 360), (1080, 440), (880, 450), (600, 380), (40, 160)],
         f=[[BEND - T.d(1.4), 0], [BEND + T.d(2.2), 1]], at=BEND - T.d(1.4), fadeEnd=True, enter='fade', sfx=[[BEND, 'glide_up', 2]]),
    label('Bent by Earth (Exaggerated)', 960, 130, 44, 'flamingo', at=BEND),
    tx('New Path, New Future', 960, 985, 64, 'lemon', at=T('Change the path')),
    ch('ollie', 260, 940, 250, [[0, 'thinking'], [T('bends'), 'amazed'], [T('years later'), 'thinking']], at=T('But Apophis')),
], bg='space')

T = words('S29')
KH = (1260, 440)
scene('S29', [
    earth(960, 600, 120),
    dict(t='x002_keyhole', x=KH[0], y=KH[1], r=[[T('keyholes'), 10], [T('tiny window'), 34]], at=T('keyholes', -0.2), sfx=[[T('keyholes'), 'reveal', 2]]),
    tx('Gravitational Keyhole', 960, 130, 64, 'lemon', at=T('keyholes')),
    label('A Tiny Window Near Earth', 1500, 540, 34, at=T('tiny window')),
    dict(t='flyer', kind='rock', x=0, y=0, s=110, color='flamingo', pts=[(1900, 240), (1260, 440), (760, 520), (380, 430), (310, 270), (560, 210), (860, 320), (1000, 470), (1040, 540)],
         f=[[T('If Apophis'), 0], [T('direct hit', 0.2), 1]], at=T('If Apophis'), enter='fade', sfx=[[T('If Apophis'), 'move', 3]]),
    dict(t='burst', x=1040, y=560, r=180, color='flamingo', at=T('direct hit', 0.3)),
    label('Years Later', 700, 930, 38, 'paper', at=T('years later', -1.4)),
    ch('ollie', 260, 940, 250, [[0, 'thinking'], [T('direct hit'), 'scared']]),
], bg='space')

T = words('S30')
scene('S30', [
    dict(t='x002_golf', x=1130, y=690, isGround=True, nokey=True, swing=[[T('golf putt', -0.3), 0], [T('golf putt', 1.7), 1]],
         hit=[T('golf putt', 0.78), T('misses', 0.9)], ball=[[T('one exact', -0.9), 0.56], [T('one exact', 0.7), 0.72], [T('slope curls', -0.1), 0.76], [T('back toward', 1.1), 1]],
         patch=[[T('one exact', -0.7), 0], [T('one exact', 0.1), 1]],
         sfx=[[T('golf putt', 0.9), 'tick', 4], [T('slope curls'), 'glide_down', 2], [T('back toward', 1.0), 'impact', 3]]),
    tx('A Golf Putt on a Slope', 960, 130, 64, 'paper', at=T('golf')),
    label('One Exact Patch', 1532, 500, 34, 'lemon', at=T('one exact patch')),
    ch('bo', 300, 948, 250, [[0, 'happy'], [T('misses'), 'confused'], [T('curls'), 'amazed']], pose=[[0, None], [T('one exact'), 'point'], [T('one exact', 2.2), None]], at=T('Think')),
])

T = words('S31')
scene('S31', [
    dict(t='x002_keyhole', x=600, y=470, r=90),
    label('2036', 600, 300, 64, 'lemon', at=0),
    dict(t='ruler', x=600, y=740, w=180, label='Under a Kilometre', at=T('less than')),
    rock([[0, 1900], [T('hundreds', 0), 1700], [T('faster than a bullet', 1.0), 1120]], 330, 70, tumble=16, at=T('A rock', -0.4), sfx=[[T('faster than a bullet'), 'fast', 2]]),
    label('Hundreds of Metres', 1400, 210, 34, at=T('hundreds')),
    label('Faster Than a Bullet', 1400, 440, 34, 'flamingo', at=T('faster than a bullet')),
    dict(t='town', x=1380, y=935, w=480, at=T('came down', -0.2)),
    label('A Village Is Bigger', 1380, 1005, 36, at=T('smaller', -0.4)),
    ch('ollie', 220, 940, 240, [[0, 'thinking'], [T('2036'), 'worried'], [T('village'), 'amazed']], look=[1, -0.3]),
], bg='space')

T = words('S32')
scene('S32', [
    dict(t='x002_keyhole', x=600, y=470, r=[[0, 90], [T('almost nothing'), 40]], glow=[[0, 1], [T('almost nothing'), 0.2]]),
    label('2036', 600, 300, 64, 'lemon', opacity=[[0, 1], [T('almost nothing'), 0.3]]),
    rock(960, 330, 34, tumble=10, at=T('In 2013', -0.3), enter='fade'),
    dict(t='x002_dish', x=1240, y=872, dx=-280, dy=-542, wave=[[T('radar', -0.2), T('radar', 1.4)], [T('danger shrank', -0.4), T('danger shrank', 1.0)]], trip=0.9, beam=9, at=T('In 2013', -0.3),
         sfx=[[T('radar'), 'zap', 2]]),
    label('Goldstone, California, 2013', 1260, 1000, 34, at=T('Goldstone')),
    label('Each Observation: Lower', 1300, 200, 40, 'paper', at=T('pushed'), until=T('the danger shrank', -0.4)),
    tx('Almost Nothing', 1300, 200, 80, 'aqua', at=T('the danger shrank', 0.1), enter='stamp'),
    ch('ollie', 220, 940, 240, [[0, 'worried'], [T('lower'), 'happy'], [T('almost nothing'), 'excited']]),
    cap('NASA JPL', at=T('radar')),
], bg='space')

T = words('S33')
scene('S33', [
    card(560, 440, 360, 240, at=0, opacity=0.5),
    tx('2036', 560, 420, 80, 'paper', at=0, opacity=0.5),
    dict(t='strike', x=560, y=440, s=200, at=0),
    card([[0, 1260], [T('wouldn', 0), 1260], [T('wouldn', 0.5), 1200], [T('wouldn', 1.3), 1260]], 440, 460, 300, at=T('2068', -0.4), stroke='flamingo'),
    tx('2068', [[0, 1260], [T('wouldn', 0), 1260], [T('wouldn', 0.5), 1200], [T('wouldn', 1.3), 1260]], 400, 96, 'flamingo', at=T('2068', -0.2)),
    label('Tiny, but Not Zero', [[0, 1260], [T('wouldn', 0), 1260], [T('wouldn', 0.5), 1200], [T('wouldn', 1.3), 1260]], 520, 44, at=T('tiny')),
    ch('ollie', [[0, 220], [T('But it just', -0.8), 220], [T('wouldn', -0.1), 960]], 940, 250,
       [[0, 'happy'], [T('2068'), 'worried'], [T('wouldn', 0.5), 'confused']], pose=[[0, None], [T('wouldn', -0.3), 'point'], [T('wouldn', 1.0), None]],
       sfx=[[T('wouldn', 0.4), 'impact', 2]]),
], bg='space')


# =================================================================== 7. Sunlight Pushes Asteroids
T = words('S34')
scene('S34', [
    dict(t='sun', x=1640, y=220, r=[[0, 0], [T('Sunlight', -0.6), 0], [T('Sunlight', 0.6), 150]], at=0),
    tx('Why Was 2068 So Stubborn?', 760, 200, 64, 'paper', at=0, until=T('Sunlight', -0.2)),
    tx('Sunlight Pushes Asteroids', 760, 200, 72, 'lemon', at=T('Sunlight')),
    rock(760, 600, 170, tumble=5, at=T('effect', -0.6), enter='fade'),
    ch('reggie', 260, 940, 260, [[0, 'thinking'], [T('made up'), 'confused'], [T('Sunlight'), 'amazed']], at=0),
], bg='space')

T = words('S35')
scene('S35', [
    dict(t='sun', x=1640, y=220, r=150),
    rock(760, 600, 170, tumble=5),
    dict(t='x002_heat', x=760, y=600, r=180, dir=[[0, -30], [T('turns away', -0.2), -30], [T('turns away', 2.4), 200]], warm=[[T('heats', -0.2), 0], [T('heats', 1.0), 1]], waves=[[T('heat escapes'), 0], [T('invisible'), 1]],
         push=[[T('tiny push'), 0], [T('tiny push', 1.2), 1]], at=T('warming', -0.4)),
    dict(t='line', x=1540, y=280, dx=-560, dy=220, color='lemon', w=6, dashed=True, at=T('heats'), until=T('heat escapes')),
    tx('Not Wind', 760, 200, 60, 'paper', at=T('Not by blowing'), until=T('warming', 0.6)),
    dict(t='strike', x=950, y=200, s=76, at=T('Not by blowing', 0.9), until=T('warming', 0.6)),
    label('Warm Side Turns Away', 760, 200, 44, 'tangerine', at=T('turns away'), until=T("It's called", -0.5)),
    ch('reggie', 260, 940, 260, [[0, 'amazed'], [T('warming'), 'thinking'], [T('tiny push'), 'amazed'], [T('Yarkovsky'), 'happy']],
       pose=[[0, None], [T('turns away'), 'point'], [T('turns away', 2.5), None]]),
    label('Invisible Light', 760, 840, 36, 'flamingo', at=T('invisible')),
    label('Tiny Push', 1080, 440, 40, 'lemon', at=T('tiny push', 0.6)),
    tx('The Yarkovsky Effect', 760, 200, 72, 'lemon', at=T("It's called", -0.1)),
], bg='space')

T = words('S36')
scene('S36', [
    rock(1350, 330, [[0, 170], [T('In 2020'), 90]], tumble=5),
    dict(t='x002_heat', x=1350, y=330, r=[[0, 180], [T('In 2020'), 100]], dir=200, warm=1, waves=1, push=1),
    dict(t='x002_dome', x=690, y=783, s=125, at=T('Subaru', -1.0), enter='rise'),
    label('Subaru Telescope, Hawaii', 690, 985, 36, at=T('Subaru'), until=T('nudging', -0.3)),
    ch('reggie', 340, 940, 270, [[0, 'happy'], [T('measured'), 'thinking'], [T('football'), 'amazed']], at=T('David', -0.4)),
    name_tag('David Tholen', 340, 600, at=T('David')),
    tx('Over a Football Field', 1350, 640, 72, 'lemon', at=T('nudging', 0.2), enter='stamp'),
    label('Pushed Off Course, Every Year', 1350, 740, 40, at=T('off course', 0.2)),
    cap('University of Hawaii; Tholen et al. 2020', at=T('football')),
], bg='space')

T = words('S37')
scene('S37', [
    dict(t='x002_drift', x=850, y=520, w=980, h=460, k=[[T('sounds like nothing'), 0], [T('matters', 0.6), 1]], at=0),
    tx('Over a Football Field a Year', 960, 120, 64, 'lemon', at=0),
    dict(t='sign', x=1580, y=935, s='2068: Still\nin Play', color='tangerine', w=340, h=150, size=40, pole=375, at=T('plainly', -0.3), sfx=[[T('plainly'), 'appear', 2]]),
    label('October 2020', 1580, 1000, 32, at=T('October')),
    ch('kiki', 240, 940, 240, [[0, 'neutral'], [T('sounds like nothing'), 'happy'], [T('matters a lot'), 'worried'], [T('still in play'), 'scared']], at=T('It sounds')),
], bg='space')


# =================================================================== 8. The All Clear
T = words('S38')
scene('S38', [
    earth(260, 560, 60),
    moon(390, 500, 34),
    rock(1660, 520, 26, tumble=10, at=T('passed Earth', -0.6), enter='fade'),
    dict(t='ruler', x=960, y=680, w=1400, label='Over 40 Times Farther Than the Moon', at=T('more than forty')),
    label('March 2021', 960, 160, 44, 'paper', at=T('March')),
    tx('Close Enough for Radar', 960, 260, 60, 'aqua', at=T('close enough')),
    ch('stella', 1640, 940, 240, [[0, 'happy'], [T('more than forty'), 'amazed'], [T('close enough'), 'excited']], at=T('Five months'), look=[0.2, -1]),
], bg='space')

T = words('S39')
scene('S39', [
    earth(260, 560, 60),
    moon(390, 500, 34),
    rock(1660, 520, 26, tumble=10),
    # Goldstone sends, and both dishes hear the echo come back (that is how the two worked together in March 2021)
    dict(t='x002_dish', x=300, y=[[T('Goldstone', -0.8), 1250], [T('Goldstone', 0.4), 872]], dx=1360, dy=-352, wave=[[T('bounced', -0.2), T('bounced', 1.9)], [T('Time the echo', -0.4), T('Time the echo', 0.9)]],
         trip=1.25, step=0.11, beam=5.5, spread=9, turn=-2.5, at=T('Goldstone', -0.8), sfx=[[T('bounced'), 'zap', 2]]),
    label('Goldstone, California', 300, 1010, 30, at=T('Goldstone')),
    dict(t='x002_dish', x=720, y=[[T('Green Bank', -0.8), 1250], [T('Green Bank', 0.4), 872]], dx=940, dy=-352, listen=True, wave=[[T('bounced', -0.2), T('bounced', 1.9)], [T('Time the echo', -0.4), T('Time the echo', 0.9)]], trip=1.25, at=T('Green Bank', -0.8)),
    label('Green Bank, West Virginia', 760, 1010, 30, at=T('Green Bank')),
    tx('Echo Time = Distance', 1200, 200, 60, 'lemon', at=T('Time the echo')),
    ch('stella', 1540, 940, 240, [[0, 'excited'], [T('bounced'), 'amazed'], [T('Time the echo'), 'thinking']], look=[0.2, -1]),
], bg='space')

T = words('S40')
scene('S40', [
    # where will it be on 13 April 2029? A cloud of possible places on its way past Earth, shrinking round the real one
    earth([[0, 260], [T('fuzzy', 0.6), 400]], [[0, 560], [T('fuzzy', 0.6), 620]], [[0, 60], [T('fuzzy', 0.6), 96]], until=T('NASA and ESA', 0.8)),
    dict(t='x002_swarm', x=960, y=400, f=[[0, 1], [T('collapsed', -0.4), 1], [T('just a', 0.2), 0]], path=[-840, 840], at=T('fuzzy', -0.5), enter='fade', until=T('NASA and ESA', 0.8), sfx=[[T('collapsed'), 'glide_down', 3]]),
    rock([[0, 1660], [T('fuzzy', 0.4), 960]], [[0, 520], [T('fuzzy', 0.4), 400]], [[0, 26], [T('fuzzy', 0.4), 30], [T('collapsed'), 30], [T('just a', 0.2), 44]], tumble=10, until=T('NASA and ESA', 0.8)),
    label('Where Will Apophis Be in 2029?', 960, 140, 44, 'lemon', at=T('fuzzy', -0.3), until=T('NASA and ESA', 0.6)),
    label('Somewhere Within Hundreds of km', 960, 570, 38, at=T('2029', -0.3), until=T('just a', -0.4)),
    label('Within a Few km', 960, 500, 38, 'aqua', at=T('just a', -0.1), until=T('NASA and ESA', 0.8)),
    tx('No Impact for 100+ Years', 960, 200, 72, 'aqua', at=T('ruled out', 1.1)),
    label('Including 2068', 960, 310, 44, 'lemon', at=T('includes 2068')),
    dict(t='x002_list', x=1500, y=620, w=440, title='Risk List', rows=['...', 'Apophis', '...'], strike=1, at2=T('came off', 0.2), at=T('risk list', -1.6)),
    label('March 2021', 1500, 440, 36, at=T('came off', -0.6)),
    ch('kiki', 340, 940, 240, [[0, 'worried'], [T('ruled out'), 'excited']], at=T('NASA and ESA', 1.5)),
    ch('bo', walk(2080, 620, T('includes 2068', -2.2), T.d(2.8)), 940, 240, [[0, 'happy'], [T('includes 2068'), 'excited']], at=T('includes 2068', -2.2)),
    ch('ollie', walk(2080, 900, T('after almost', -1.4), T.d(2.4)), 940, 240, [[0, 'happy'], [T('came off'), 'excited']], pose=[[0, None], [T('came off', 0.3), 'armsUp']], at=T('after almost', -1.4)),
    cap('ESA Planetary Defence Office; NASA JPL', at=T('NASA and ESA')),
], bg='space')


# =================================================================== 9. What If It Had Hit?
TAG = dict(t='text', s='Thought Experiment: This Will Not Happen', x=960, y=60, size=30, color='ink', bg='lemon', font='body', w=760)
T = words('S41')
scene('S41', [
    {**TAG, 'at': T('thought experiment', -0.3)},
    dict(t='sign', x=300, y=935, s='What If?', color='grape', w=300, h=120, size=48, pole=275, at=0),
    tx('Apophis Will Not Hit Us', 960, 220, 64, 'aqua', at=T('will not hit')),
    rock([[T('a rock this big', -0.5), 2060], [T('enormous', -0.1), 1060]], [[T('a rock this big', -0.5), 180], [T('enormous', -0.1), 490]], [[T('a rock this big', -0.5), 60], [T('enormous', -0.1), 130]], tumble=10, at=T('a rock this big', -0.5), sfx=[[T('a rock this big'), 'move', 3]]),
    dict(t='ring', x=1060, y=490, r=170, n=30, secs=0.8, color='flamingo', pulse=[[T('enormous'), 0], [T('enormous', 0.6), 1], [1, 0.4]], at=T('enormous')),
    tx('Enormous Energy', 1060, 745, 72, 'flamingo', at=T('enormous'), enter='stamp'),
    label('Depends on Speed and Angle', 1060, 820, 36, at=T('depend')),
    ch('ollie', 560, 940, 250, [[0, 'thinking'], [T('will not hit'), 'happy'], [T('enormous'), 'shocked'], [T('depend'), 'thinking']], at=0),
    cap('JPL Sentry estimate, 2021', at=T('enormous')),
], bg='space')

T = words('S42')
scene('S42', [
    {**TAG},
    dict(t='bar', x=260, y=420, w=1300, h=56, f=[[T('ever tested', -0.4), 0], [T('ever tested', 0.4), 0.042]], color='paper',
         label='Most Powerful Bomb Ever Tested', at=T('most powerful', -0.2)),
    dict(t='bar', x=260, y=640, w=1300, h=56, f=[[T('Apophis would', 0.5), 0], [T('twenty times', 0.8), 1]], color='flamingo',
         label='Apophis (Estimate)', at=T('Apophis would', -0.4), sfx=[[T('twenty times'), 'glide_up', 2]]),
    tx('Over 20 Times More', 960, 850, 64, 'lemon', at=T('more than', 0.1)),
    ch('ollie', 1560, 940, 230, [[0, 'thinking'], [T('twenty times'), 'shocked']]),
], bg='space')

T = words('S43')
BOOM = T('exploded')
scene('S43', [
    dict(t='x002_town', x=700, y=934, bx=60, by=-545, boom=BOOM, shock=[T('shockwave', -0.3), T('shockwave', 1.5)], at=0, enter='fade',
         sfx=[[BOOM - T.d(1.4), 'fast', 2], [BOOM, 'big', 1], [T('shockwave', 0.6), 'rumble', 3], [T('shockwave', 1.0), 'reveal', 4]]),
    label('Chelyabinsk, Russia, 2013', 700, 170, 44, 'paper', at=T('In 2013')),
    label('A Rock as Big as a Six Storey Building', 700, 236, 36, 'lemon', at=T('six storey'), until=T('shockwave')),
    tx('Thousands', 1560, 390, 90, 'lemon', at=T('thousands of buildings'), until=T('Apophis would', -0.4)),
    label('Buildings Damaged', 1560, 480, 34, at=T('buildings'), until=T('Apophis would', -0.4)),
    tx('Over a Thousand', 1560, 630, 68, 'flamingo', at=T('more than a thousand'), until=T('Apophis would', -0.4)),
    label('People Needed Medical Help', 1560, 715, 34, at=T('people needed'), until=T('Apophis would', -0.4)),
    stamp('Thousands of Times the Energy', 1490, 520, at=T('Apophis would', 0.4), color='red', size=46),
    cap('NASA JPL CNEOS; The Planetary Society', at=T('shockwave')),
], bg='space')

T = words('S44')
scene('S44', [
    {**TAG, 'until': T('terrible', 0.6)},
    {**stamp('Myth: It Would End the World', 760, 200, at=T('end the world', -0.6), color='red', size=64), 'until': T('exactly why', -0.5)},
    dict(t='strike', x=1262, y=130, s=92, at=T('No.'), until=T('exactly why', -0.5), sfx=[[T('No.'), 'impact', 2]]),  # beside the words, not on them
    earth(600, 560, 220, at=0),
    dict(t='circle', x=540, y=510, r=[[T('whole region', -0.6), 0], [T('whole region', 0.4), 62]], fill='flamingo', o=0.55, at=T('whole region', -0.6)),
    label('Damage to a Whole Region', 640, 860, 36, 'flamingo', at=T('whole region')),
    dict(t='x002_giant', x=[[T('dinosaurs', -0.9), 2350], [T('thirty times', 0.2), 1480]], y=[[T('dinosaurs', -0.9), 330], [T('thirty times', 0.2), 590]], r=335, at=T('dinosaurs', -0.9), sfx=[[T('dinosaurs', -0.6), 'rumble', 3]]),
    rock(985, 590, 12, tumble=10, at=T('But the asteroid'), enter='fade'),
    label('Apophis', 985, 548, 30, at=T('But the asteroid')),
    label('Dinosaur Asteroid: 30 Times Wider', 1500, 246, 38, 'tangerine', at=T('thirty times')),
    tx('Tracking Them Matters', 960, 120, 64, 'lemon', at=T('exactly why')),
    ch('reggie', 220, 940, 240, [[0, 'thinking'], [T('No.'), 'proud'], [T('terrible'), 'sad'], [T('exactly why'), 'proud']], pose=[[0, None], [T('half its size'), 'point'], [T('half its size', 2.4), None]], at=0),
    cap('NASA Planetary Defense', at=T('NASA')),
], bg='space')


# =================================================================== 10. The Night of the Flyby
T = words('S45')
DOT = dict(t='x002_star', ident='dot', r=9)
scene('S45', [
    horizon(),
    dict(t='flip', x=330, y=300, s=240, pages=[[0, '13 Apr 2029']], at=0),
    label('Late Evening in Europe', 330, 470, 34, 'lemon', at=T('late in the evening')),
    dict(t='x002_dipper', x=1350, y=280, s=110, on=[[T('Big Dipper', -0.6), 0], [T('Big Dipper', 1.2), 1]]),
    {**DOT, 'x': [[T('as bright'), 1600], [1, 1480]], 'y': [[T('as bright'), 520], [1, 505]], 'at': T('as bright', -0.4), 'enter': 'fade'},
    label('As Bright as These Stars', 1350, 120, 36, at=T('as bright')),
    ch('stella', 760, hill(760), 250, [[0, 'happy'], [T('Big Dipper'), 'amazed'], [T('Easy to spot'), 'excited']], pose=[[0, None], [T('Easy to spot'), 'point']], at=T('good news'), look=[0.6, -1]),
    label('If the Sky Is Clear', 960, 1010, 34, at=T('Easy to spot', 0.3)),
], bg='space')

T = words('S46')
scene('S46', [
    horizon(),
    dict(t='x002_dipper', x=1350, y=280, s=110),
    {**DOT, 'x': [[0, 1480], [T('near its closest', 0), 1380], [T('every minute', 0.4), 420], [1, 260]],
     'y': [[0, 505], [T('near its closest', 0), 495], [T('every minute', 0.4), 470], [1, 480]]},
    tx('Not a Shooting Star', 780, 120, 56, 'paper', at=0, until=T('For hours')),
    label('A Slow, Drifting Star', 780, 120, 44, 'lemon', at=T('For hours'), until=T('speeds up')),
    dict(t='ruler', x=700, y=380, w=70, label='Full Moon Width', at=T('width of the full')),
    dict(t='digital', x=1500, y=760, v=[[T('every minute', -0.6), 0], [T('every minute', 2.0), 60]], fmt='s1', w=260, h=100, size=50, label='One Minute', at=T('every minute', -0.6)),
    ch('stella', 760, hill(760), 250, [[0, 'excited'], [T('speeds up'), 'amazed']], look=[0.6, -1]),
    ch('ollie', 1060, hill(1060), 240, [[0, 'happy'], [T('speeds up'), 'amazed']], at=T('For hours', -0.6), look=[0.3, -1]),
], bg='space')

T = words('S47')
scene('S47', [
    dict(t='x002_map', x=960, y=500, w=1400, at=0, enter='fade',
         zones=[dict(lon=118, lat=5, rx=48, ry=40, color='lemon', on=[[T('Early'), 0], [T('Australia'), 1]]),
                dict(lon=40, lat=25, rx=40, ry=30, color='aqua', on=[[T('Around the middle'), 0], [T('eastern Africa'), 1]]),
                dict(lon=-20, lat=5, rx=42, ry=34, color='flamingo', on=[[T('Near the closest'), 0], [T('South America'), 1]])],
         dim=[dict(lon=-100, lat=45, rx=50, ry=30, on=[[T('North America', -0.2), 0], [T('no clear view'), 1]])]),
    label('Early in the Pass', 1300, 940, 34, 'lemon', at=T('Early'), until=T('Around the middle', -0.2)),
    label('Middle of the Pass', 1300, 940, 34, 'aqua', at=T('Around the middle'), until=T('Near the closest', -0.2)),
    label('Closest Point', 1300, 940, 34, 'flamingo', at=T('Near the closest'), until=T('North America', -0.2)),
    label('North America: No Clear View', 1300, 940, 34, 'paper', at=T('North America')),
    tx('Where You Are Matters', 960, 100, 60, 'paper', at=0),
    label('Approximate', 140, 1010, 28, at=T('Where')),
])

T = words('S48')
scene('S48', [
    stamp('Myth: It Will Hit Our Satellites', 960, 130, at=T('Here', 0.4), color='red', size=56),
    *orbit([earth(960, 600, 110, at=T('smash', -0.4), enter='fade')], x=960, y=600, r=420, flat=0.12, n=10, speed=0.1, at=T('satellite ring', -0.8)),
    label('The Busy Belt Above the Equator', 860, 775, 30, 'aqua', at=T('busy belt')),
    dict(t='flyer', kind='rock', x=0, y=0, s=110, color='flamingo', pts=[(1700, -40), (1300, 300), (1150, 440), (1190, 640), (1280, 850)],
         f=[[T('pass inside', -0.4), 0], [T('No collision'), 1]], at=T('pass inside', -0.4), fadeEnd=True, enter='fade', sfx=[[T('angle'), 'move', 3]]),
    label('Comes In at an Angle', 1520, 420, 34, 'flamingo', at=T('angle')),
    tx('No Collision Expected', 860, 950, 64, 'aqua', at=T('No collision', -0.4)),
    ch('bo', 300, 940, 240, [[0, 'worried'], [T('smash'), 'scared'], [T('keeps it clear'), 'happy']], at=T('And our')),
], bg='space')

T = words('S49')
scene('S49', [
    dict(t='x002_map', x=760, y=420, w=1100, at=0, morphKey=mk('square', 'cobalt', 1000, 500),
         zones=[dict(lon=118, lat=5, rx=48, ry=40, color='lemon'), dict(lon=40, lat=25, rx=40, ry=30, color='aqua'), dict(lon=-20, lat=5, rx=42, ry=34, color='flamingo')]),
    ch('kiki', [[T('Richard', -1.6), 2100], [T('Richard', 0.4), 1600]], 940, 250, [[0, 'happy'], [T('two billion'), 'amazed'], [T('Clouds'), 'confused']], at=T('Richard', -1.6)),
    name_tag('Richard Binzel, MIT', 1600, 620, at=T('Richard')),
    tx('Up to 2 Billion', 480, 860, 80, 'lemon', at=T('two billion', -0.2), enter='stamp'),
    label('Near the Closest Approach', 480, 950, 30, at=T('two billion')),
    tx('Most of Humanity', 1100, 860, 56, 'aqua', at=T('most of humanity', -0.2), enter='stamp'),
    label('Might Get a Chance at Some Point', 1100, 950, 30, at=T('at some point')),
    badge(1100, 775, at=T('prediction'), s='prediction'),
    dict(t='x002_cloud', x=[[T('Clouds', -0.2), 2100], [1, 1180]], y=230, w=280, at=T('Clouds', -0.2), sfx=[[T('Clouds'), 'move', 3]]),
    dict(t='x002_cloud', x=[[T('Clouds', 0.2), 2250], [1, 1520]], y=300, w=200, seed=2, at=T('Clouds', 0.2)),
    cap('Binzel, EPSC-DPS 2025; Live Science; Space.com', at=T('estimates')),
], bg='space')


# =================================================================== 11. What Earth Does to Apophis
T = words('S50')
scene('S50', [
    tx('Apophis Is the One in Danger', 960, 120, 60, 'lemon', at=T('Apophis is', -0.2)),
    earth(-80, 560, 300, at=T('As it passes', -0.6), enter='fade'),
    rock(1040, 560, [[0, 30], [T('In 2029', 0), 220]], tidal=[[T('near end', -0.4), 0], [T('stretching', 0.8), 1]], tumble=0, wobble=3, rot=0),
    dict(t='arrow', x=820, y=560, dx=[[T('harder'), 0], [T('harder', 0.6), -260]], dy=0, color='lemon', w=16, at=T('harder')),
    label('Stronger Pull', 690, 470, 34, 'lemon', at=T('harder')),
    dict(t='arrow', x=1420, y=560, dx=[[T('far end'), 0], [T('far end', 0.6), -110]], dy=0, color='lemon', w=10, at=T('far end')),
    label('Weaker Pull', 1380, 470, 34, 'lemon', at=T('far end')),
    ch('kiki', 1580, 940, 250, [[0, 'happy'], [T('Apophis is'), 'worried'], [T('stretching'), 'amazed']], at=T('Apophis is', -0.6)),
    tx('Tidal Force', 960, 985, 64, 'paper', at=T('tidal force')),
    dict(t='tide', x=1650, y=300, r=90, k=[[T('the same kind', 0.2), 0], [T('ocean tides', 0.8), 1]], at=T('the same kind', -0.2)),
    label('Ocean Tides', 1650, 440, 30, at=T('the same kind', 0.4)),
], bg='space')

T = words('S51')
scene('S51', [
    rock(1040, 560, 220, morphKey=mk('circle', ROCK_KEY, 440), tidal=1, slide=[[T('landslides', -0.6), 0], [T('landslides', 1.4), 1]], fresh=[[T('Fresh rock'), 0], [T('uncovered'), 1]],
         wobble=3, tumble=0, rot=[[T('spins', -0.3), 0], [T('spins', 1.6), 14]], sfx=[[T('quakes'), 'rumble', 2]],
         motion=[[0, 'none'], [T('quakes'), 'shake'], [T('landslides', 1.0), 'none']]),
    label('Small Quakes and Landslides', 1040, 220, 40, 'paper', at=T('quakes'), until=T("won't break", -0.3)),
    label('New Spin', 1040, 790, 36, 'aqua', at=T('spins')),
    label('Fresh Rock Uncovered', 1040, 850, 36, 'lemon', at=T('Fresh rock')),
    dict(t='tide', x=1650, y=300, r=90, k=1, until=T('quakes', -0.2)),
    label('Ocean Tides', 1650, 440, 30, until=T('quakes', -0.2)),
    stamp("Won't Break Apart", 1040, 220, at=T("won't break"), color='aqua', size=72),
    ch('kiki', 1580, 940, 250, [[0, 'amazed'], [T('quakes'), 'scared'], [T("won't break"), 'happy']], at=0),
    cap('ESA', at=T('ESA')),
], bg='space')

T = words('S52')
scene('S52', [
    dict(t='x002_system', x=900, y=520, s=260, a=[[T('Afterwards', -0.2), 0.932], [T('a little slower'), 1.13]], e=0.19, show=1, go=1, labels=True, speed=1.0, at=0, enter='fade', morphKey=mk('circle', 'cobalt', 500)),
    label('Before: a Bit Faster', 1540, 160, 36, 'flamingo', at=T('Before 2029'), until=T('Afterwards')),
    label('After: a Bit Slower', 1540, 160, 44, 'flamingo', at=T('Afterwards')),
    tx('Path, Spin and Surface', 1560, 235, 48, 'lemon', at=T('reshape')),
    tx('No Lab Could Do This', 1540, 820, 56, 'paper', at=T('No lab')),
    ch('reggie', 300, 940, 260, [[0, 'thinking'], [T('reshape'), 'amazed'], [T('No lab'), 'confused'], [T('Nature'), 'happy']], at=T('Earth will')),
], bg='space')


# =================================================================== 12. Two Spacecraft, One Appointment
T = words('S53')
FLY = T('reach Apophis', -0.4)
scene('S53', [
    tx('Ramses', 1200, 120, 76, 'paper', at=T('Ramses')),
    label('Europe, With Help From Japan', 1200, 220, 38, at=T("Europe")),
    dict(t='x002_craft', kind='ramses', x=[[0, 600], [FLY, 600], [T('ride alongside'), 1240]], y=[[0, 520], [FLY, 520], [T('ride alongside'), 470]], s=1.0,
         cubes=[[T('CubeSats', -0.4), 0], [T('CubeSats', 0.4), 1]], thrust=[[FLY, 0], [FLY + T.d(0.4), 1], [T('ride alongside'), 0]], at=T('building', -0.4), enter='rise',
         sfx=[[FLY, 'rise', 2]]),
    rock(1520, 520, 90, tumble=5, at=0),
    dict(t='chips', x=1000, y=790, items=['Launch: 2028', 'Arrive Before the Flyby', 'Flyby: April 2029'], colors=['paper', 'aqua', 'lemon'], gap=470, size=34,
         on=[[T('launch'), 0], [T('launch', 0.6), 1], [T('reach Apophis'), 2], [T('flyby'), 3]]),
    label('Main Computer: Switched On', 1000, 975, 36, at=T('main computer')),
    ch('tess', 230, 940, 230, [[0, 'happy'], [T('switched on'), 'excited'], [T('tight'), 'worried']], look=[1, -0.3], at=0),
    stamp('No Room to Be Late', 1420, 660, at=T('The schedule', 0.3), color='red', size=48),
    cap('ESA, 2026', at=T('Europe')),
], bg='space')

T = words('S54')
EX, EY, RP = 960, 560, 200       # Earth, and the closest point of the swing below it (x002_swing: a true hyperbola)
CX, CY = EX - 649, EY - 158      # where the craft waits: the start of that path
FLY = T('In September', -0.1)
scene('S54', [
    earth(EX, EY, 125),
    dict(t='x002_swing', x=EX, y=EY, rp=RP, s=0.6, f=[[FLY, 0], [1, 1]], ghost=[[FLY, 0], [T('swung past', 0.4), 1]], at=T('NASA', -0.2), sfx=[[T('swung past'), 'glide_up', 2]]),
    label('OSIRIS-REx', CX + 20, CY - 130, 44, 'lemon', at=T('OSIRIS-REx'), until=T('new name', 0.3)),
    label('OSIRIS-APEX', CX + 20, CY - 130, 48, 'lemon', at=T('new name', 0.6)),
    dict(t='circle', x=[[T('brought'), CX + 30], [T('2023', 0.2), EX - 70]], y=[[T('brought'), CY + 20], [T('2023', 0.2), EY - 60]], r=15, fill='tangerine', stroke='paper', w=4, at=T('brought'), until=T('2023', 0.9)),
    label('Bennu Sample, Back in 2023', EX, 780, 34, at=T('2023'), until=FLY),
    label('Without Earth, It Would Fly Straight On', 1420, 850, 30, at=T('swung past', 0.2)),
    rock(1742, 236, 52, tumble=6, at=T('new target', -0.3), enter='fade'),
    label('Apophis', 1742, 156, 34, 'flamingo', at=T('new target')),
    ch('tess', 220, 940, 240, [[0, 'happy'], [T('Bennu'), 'excited'], [T('new target'), 'amazed']], at=T('NASA', -0.4)),
    tx('Swung Past Earth: September 2025', 960, 130, 52, 'paper', at=T('September 2025')),
    cap('NASA', at=T('NASA')),
], bg='space')

T = words('S55')
SPIN = round((6 * SK.WIN['S55']['frm'] / 30 + 180) % 360 - 180, 1)  # how far the tumbling rock of S54 has turned by now: it eases to a stop
scene('S55', [
    rock(960, 760, [[0, 52], [T.d(1.6), 300]], tumble=0, rot=[[0, SPIN], [T.d(2.6), 0]], wobble=1, slide=[[T('blowing away', -0.4), 0], [T('pebbles', 1.0), 1]], fresh=[[T('underneath', -0.4), 0], [T('underneath', 0.6), 1]]),
    dict(t='x002_craft', kind='apex', x=960, y=[[0, -120], [T('arrive', 0.6), 220], [T('dip to', -0.2), 220], [T('few metres', 0.4), 420]], s=0.9,
         thrust=[[T('fire its thrusters', 0.2), 0], [T('downward'), 1], [T('underneath'), 0]], at=0, sfx=[[T('downward'), 'rumble', 2]]),
    label('A Year and a Half of Study', 1500, 160, 40, 'lemon', at=T('a year and a half'), until=T('United Nations', -0.4)),
    ch('tess', 240, 940, 240, [[0, 'happy'], [T('blowing away'), 'amazed'], [T('International Year'), 'excited']]),
    dict(t='line', x=1090, y=462, dx=0, dy=112, color='lemon', w=6, dashed=True, at=T('few metres')),
    label('Just a Few Metres', 1330, 500, 36, 'lemon', at=T('few metres')),
    label('United Nations: 2029 Is the International Year', 960, 1000, 30, at=T('United Nations'), until=0.99),
    tx('Year of Asteroid Awareness', 960, 120, 56, 'lemon', at=T('International Year')),
    cap('NASA OSIRIS-APEX mission', at=T('a year and a half'), until=T('United Nations', -0.4)),
], bg='space')


# =================================================================== 13. Could Anything Still Go Wrong?
T = words('S56')
scene('S56', [
    rock(1300, 420, 120, tumble=5, at=0),
    dict(t='flyer', kind='rock', x=0, y=0, s=60, color='paper', pts=[(1920, 120), (1600, 260), (1420, 280), (1200, 230), (900, 120)],
         f=[[T('small asteroid'), 0], [T('knocked it'), 1]], at=T('small asteroid'), fadeEnd=True, enter='fade', sfx=[[T('small asteroid'), 'move', 3]]),
    tx('What If Something Hit It First?', 960, 110, 60, 'paper', at=T('What if'), until=T('In 2024')),
    ch('bo', 680, 940, 250, [[0, 'confused'], [T('What if'), 'worried'], [T('far smaller'), 'happy']], at=0),
    ch('tess', 300, 940, 250, [[0, 'thinking'], [T('worked it out'), 'proud']], at=T('Paul', -0.4)),
    name_tag('Paul Wiegert', 300, 620, at=T('Paul')),
    card(1290, 680, 800, 110, at=T('push Apophis', -0.6)),
    label('Pushed Toward a Keyhole: Under 1 in a Million', 1290, 680, 30, at=T('push Apophis', -0.6)),
    card(1290, 830, 800, 110, at=T('really changes', -0.6)),
    label('2029 Path Changed: Far Less Likely Still', 1290, 830, 30, at=T('really changes', -0.6)),
    cap('Wiegert, 2024', at=T('Wiegert')),
], bg='space')

T = words('S57')
scene('S57', [
    rock(1300, 420, 120, tumble=5),
    icon('telescope', 1300, 805, 260, at=T('notice', -0.3), sfx=[[T('notice'), 'appear', 3]]),
    tx('One Check in 2027', 1300, 1000, 48, 'lemon', at=T('2027')),
    ch('bo', 680, 940, 250, [[0, 'happy'], [T('notice'), 'excited']], pose=[[0, None], [T('rule out'), 'armsUp']]),
    ch('tess', 300, 940, 250, [[0, 'proud'], [T('single check'), 'happy']], pose=[[0, None], [T('single check'), 'point']]),
], bg='space')


# =================================================================== 14. The Real Lesson
T = words('S58')
scene('S58', [
    tx('2024 YR4', 960, 110, 72, 'lemon', at=T('2024 YR4', -0.3)),
    dict(t='x002_odds', x=760, y=520, w=1000, h=420, morphKey=mk('triangle', 'flamingo', 700, 380), k=[[T('briefly', -0.8), 0], [T('one in thirty', 0.4), 0.62], [T('Within days', -0.1), 0.62], [T('close to zero', 0.6), 1]],
         ghost=[[T('same pattern', -0.2), 0], [T('odds rise', 2.6), 1]], at=T('February')),
    label('February 2025', 760, 960, 34, at=T('February')),
    label('Much Smaller', 1640, 700, 34, at=T('smaller asteroid')),
    dict(t='x002_rock', ident='yr4', x=1640, y=600, r=[[T('smaller asteroid', -0.4), 0], [T('smaller asteroid', 0.4), 18]], seed=5, tumble=12, at=T('smaller asteroid', -0.4)),
    rock(1640, 380, [[T('Apophis isn', 0), 100]], tumble=4, at=0),
    label('Apophis', 1640, 250, 32, at=T('one off')),
    cap('NASA CNEOS, 2025', at=T('one in thirty')),
], bg='space')

T = words('S59')
HIT = T('crashed', 0.4)
scene('S59', [
    dict(t='x002_moonlet', x=1060, y=455, s=145, hitAt=HIT, at=0, morphKey=mk('circle', ROCK_KEY, 320), enter='fade', sfx=[[HIT, 'impact', 1]]),
    dict(t='text', s='DART, 2022', x=1060, y=110, size=64, color='lemon', at=T('In 2022')),
    label('Dimorphos', 1580, 500, 34, at=T('Dimorphos', -0.4), until=T('shortened', 1.4)),
    dict(t='digital', x=1060, y=815, v=[[0, 715], [T('shortened', -0.2), 715], [T('half an hour', 0.4), 683]], fmt='hm', w=420, h=110, size=54, label='One Orbit Takes', at=T('orbit', -0.4)),
    tx('Humans Moved an Object in Space on Purpose', 1060, 970, 40, 'aqua', at=T('For the first time')),
    ch('tess', 250, 940, 250, [[0, 'thinking'], [T('crashed', 0.6), 'amazed'], [T('half an hour'), 'excited']], pose=[[0, None], [T('For the first time'), 'armsUp']], at=0),
    cap('NASA DART mission', at=T('NASA')),
], bg='space')

T = words('S60')
scene('S60', [
    dict(t='x002_plates', x=[[T('old photo', -0.8), -300], [T('old photo', 0.5), 300]], y=690, n=2, scale=0.6, at=T('old photo', -0.8), until=T('Knowledge', -0.1)),
    dict(t='x002_dish', x=1560, y=[[T('old photo', 0.4), 1250], [T('old photo', 1.4), 872]], dx=-600, dy=-432, wave=[[T('radar echo', -0.4), T('radar echo', 0.8)]], trip=0.8, beam=8, at=T('old photo', 0.4), until=T('Knowledge', -0.1)),
    # the same cloud of possible places as in chapter 8, shrinking round the rock as each observation comes in
    dict(t='x002_swarm', x=960, y=440, rx=520, ry=170, n=150, f=[[T('Every observation'), 1], [T('radar echo', 0.7), 0.45], [T('known path', -0.6), 0.45], [T('known path', 0.6), 0]], path=[-780, 780], at=T('Every observation', -0.6), enter='fade', until=T('Knowledge', 0.4)),
    rock(960, 440, 44, tumble=10, at=T('Every observation', -0.3), enter='fade', until=T('Knowledge', 0.4)),
    rock(960, 420, 120, tumble=5, at=0, morphKey=mk('circle', ROCK_KEY, 260), until=T('not knowing', -0.2)),
    dict(t='strike', x=960, y=420, s=220, at=T('from the rock'), until=T('not knowing', -0.2)),
    tx('Fear Came From Not Knowing', 960, 140, 72, 'lemon', at=T('not knowing', -0.6)),
    tx('From Panic to a Front Row Seat', 960, 420, 60, 'paper', at=T('It moved us', 0.2)),
    ch('ollie', 830, 940, 240, [[0, 'thinking'], [T('front row'), 'excited']], at=0),
    ch('kiki', 580, 940, 230, [[0, 'happy']], at=T('Knowledge', -0.4)),
    ch('bo', 1080, 940, 230, [[0, 'happy']], at=T('Knowledge', -0.4)),
    ch('stella', 330, 940, 230, [[0, 'happy']], at=T('moved us', -0.4)),
    ch('reggie', 1330, 940, 250, [[0, 'happy']], at=T('moved us', -0.4)),
    ch('tess', 1580, 940, 230, [[0, 'happy'], [T('front row'), 'excited']], at=T('from panic', -0.4)),
], bg='space')


# =================================================================== 15. Look Up
T = words('S61')
scene('S61', [
    horizon(),
    dict(t='x002_dipper', x=1350, y=280, s=110, at=T('look for', -0.4)),
    {**DOT, 'x': [[T('look for'), 1700], [1, 560]], 'y': [[T('look for'), 300], [1, 390]], 'at': T('look for', -0.3), 'enter': 'fade',
     'sfx': [[T('small star'), 'reveal', 2]]},
    tx('13 April 2029: Look Up', 960, 120, 72, 'lemon', at=T('Friday')),
    *[ch(w, x, hill(x), h, [[0, 'happy'], [T('wonder'), 'love']], look=[0.4, -1], at=T('go outside', -0.2 + 0.3 * i))
      for i, (w, x, h) in enumerate([('stella', 420, 230), ('kiki', 636, 220), ('ollie', 852, 230), ('bo', 1068, 220), ('reggie', 1284, 250), ('tess', 1500, 220)])],
    label('A Mountain From the Birth of the Solar System', 960, 540, 36, at=T('mountain from')),
], bg='space')

# S62: the end screen, laid out like video 001 for YouTube's end-screen elements (YouTube Help, "Add end screens to
# videos": the last 5 to 20 s, up to 4 elements, placed on a grid). Subscribe on the left, two video slots on the right,
# each an empty frame sized so YouTube's element snaps onto it: video slots 640 x 360 centred at (1390, 335) and
# (1390, 755); subscribe circle 300 across at (460, 560). The narration ends with a 12 s pause, so the end screen
# holds for the last ~20 s. No named next video (posting order is open), no "Outro" anywhere.
END_V = [(1390, 335), (1390, 755)]
END_S = (460, 560)
T = words('S62')
scene('S62', [
    tx('Thanks for Watching', END_S[0], 190, 66, 'lemon', at=T(None, 0.2), until=T('keep asking', -0.3)),
    tx('Keep Asking\nthe Big Questions', END_S[0], 210, 58, 'lemon', at=T('keep asking')),
    dict(t='endslot', kind='video', x=END_V[0][0], y=END_V[0][1], w=640, at=T('other videos', -0.4), sfx=[[T('other videos'), 'reveal', 3]]),
    dict(t='endslot', kind='video', x=END_V[1][0], y=END_V[1][1], w=640, phase=0.8, at=T('other videos', 0.3)),
    dict(t='endslot', kind='subscribe', x=END_S[0], y=END_S[1], w=300, color='lemon', at=T('Subscribe', -0.2), sfx=[[T('Subscribe'), 'reveal', 3]]),
    ch('ollie', 690, 1000, 280, [[0, 'happy'], [T('keep asking'), 'excited']], pose=[[0, 'wave'], [T('Subscribe'), 'point'], [T('keep asking', -0.4), 'wave']]),
    ch('stella', 240, 1000, 280, [[0, 'happy'], [T('Subscribe'), 'excited']], pose=[[0, None], [T('Subscribe'), 'point'], [T('keep asking', -0.4), None]]),
], bg='space')


def check_keys():
    """Every keyframe list must have strictly increasing times (the engine refuses others). Report and repair."""
    bad = 0
    for sc in SK.S:
        for e in sc['els']:
            for k, v in e.items():
                if not (isinstance(v, list) and v and all(isinstance(q, list) and len(q) == 2 and isinstance(q[0], (int, float)) for q in v)):
                    continue
                for i in range(1, len(v)):
                    if v[i][0] <= v[i - 1][0]:
                        bad += 1
                        print(f"keys: {sc['id']} {e['t']} {k}: {v[i - 1][0]} then {v[i][0]}")
                        v[i][0] = round(v[i - 1][0] + 0.002, 4)
    return bad


check_keys()
_before = {(sc['id'], i): at_of(e) for sc in SK.S for i, e in enumerate(sc['els'])}
finish()
for sc in SK.S:
    for i, e in enumerate(sc['els']):
        b = _before.get((sc['id'], i))
        if e.get('t') != 'char' and b is not None and b > 0 and at_of(e) == 0:
            print(f"lead moved to 0: {sc['id']} {e['t']} {e.get('s', '')!r} (was {b})")
n = check_keys()
print('keyframe problems after finish():', n)


# ---------------------------------------------------------------- safe margins and the watermark corner
# Creator's notes (24 Dec 2026): text never runs to the screen edge (title-safe side margin SAFE_X), and the bottom-right
# corner stays free for the channel watermark YouTube draws there. Each label's width is estimated from its font size;
# a label closer than SAFE_X to an edge slides inwards; anything that reaches into the watermark corner is reported.
SAFE_X = 110
WM = (1660, 880)  # watermark corner: x > 1660 and y > 880 (design pixels)


def text_w(e):
    if e['t'] == 'counter':
        v = max(abs(e['from']), abs(e['to']))
        s = f"{e.get('prefix', '')}{v:,.{e.get('dec', 0)}f}{e.get('suffix', '')}"
        size, k, pad = e.get('size', 110), 0.53, 0
    else:
        s = str(e['s'])
        size = e.get('size', 26 if e['t'] == 'cap' else 72)
        k = 0.62 if e.get('font') == 'body' or e['t'] == 'cap' else 0.56
        pad = 60 if e.get('bg') else 0
    if isinstance(size, list): size = max(q[1] for q in size)
    w = max(len(l) for l in s.split('\n')) * size * k + pad
    return min(w, e.get('w', 1600))


def xs(v): return [q[1] for q in v] if isinstance(v, list) else [v]


for sc in SK.S:
    if sc['id'] in OWN_GROUND: sc['floor'] = False
    if sc['id'] in NO_FLOOR:
        sc['floor'] = False
        for e in sc['els']:
            if e.get('t') == 'char': e['on'] = ON_EARTH
    if any(e.get('t') == 'cap' for e in sc['els']):  # a name tag low on the screen keeps clear of the source line
        for e in sc['els']:
            if e.get('bg') and not isinstance(e['y'], list) and e['y'] > 935: e['y'] = 935
    for e in sc['els']:
        t = e.get('t')
        if t in ('text', 'counter', 'cap'):
            w = text_w(e)
            lo, hi = (SAFE_X, 1920 - SAFE_X - w) if t == 'cap' else (SAFE_X + w / 2, 1920 - SAFE_X - w / 2)
            if isinstance(e['x'], list):
                for _, x in e['x']:
                    if not lo - 1 <= x <= hi + 1: print(f"margin WARNING {sc['id']}: {str(e.get('s', ''))[:30]!r} key x={x} outside {lo:.0f}..{hi:.0f}")
            else:
                x = min(max(e['x'], lo), max(lo, hi))
                if abs(x - e['x']) > 0.5:
                    if os.environ.get('MARGINDBG'): print(f"margin: {sc['id']} {str(e.get('s', t))[:34]!r} x {e['x']} -> {x:.0f}")
                    e['x'] = round(x)
            right = (max(xs(e['x'])) + (w if t == 'cap' else w / 2))
            size = e.get('size', 26 if t == 'cap' else 72)
            if isinstance(size, list): size = max(q[1] for q in size)
            if right > WM[0] and max(xs(e['y'])) + size * 0.6 > WM[1]:
                print(f"watermark WARNING {sc['id']}: {str(e.get('s', ''))[:30]!r} reaches the bottom-right corner")
        elif t == 'char':
            h = e.get('h', 250)
            if isinstance(h, list): h = max(q[1] for q in h)
            if max(xs(e['x'])) + h * 0.3 > WM[0] and max(xs(e['y'])) > WM[1] and max(xs(e['x'])) < 1980:
                print(f"watermark note {sc['id']}: {e.get('who')} stands in the bottom-right corner")

# a cast member walking in from the edge must not walk through someone already standing there
for sc in SK.S:
    cast = [e for e in sc['els'] if e.get('t') == 'char']
    for e in cast:
        if not isinstance(e['x'], list) or len(e['x']) != 2: continue
        (a0, x0), (a1, x1) = e['x']
        if 0 <= x0 <= 1920: continue
        for o in cast:
            if o is e or isinstance(o['x'], list): continue
            oat = o.get('at', 0) if not isinstance(o.get('at', 0), list) else 0
            if oat <= a1 and o.get('until', 2) > a0 and min(x0, x1) + 40 < o['x'] < max(x0, x1) - 40:
                print(f"walk-in WARNING {sc['id']}: {e.get('who')} walks through {o.get('who')}")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.json')
json.dump(SK.S, open(out, 'w'), indent=1)
print('margins and watermark corner checked, scenes.json rewritten')
