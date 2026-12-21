"""Writes scenes.json for video 003, "What If a Neutron Star Hit Earth?".

Run: python3 videos/003-neutron-star-impact/make_scenes.py
Follows screenplay.md (v4, S01..S70). Every action is timed to the narrator's word with a(phrase):
the phrase is found in the scene's narration (narration/timing.json) and its time is read from the
sentence it sits in, so a re-recorded narration re-times every action by itself.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
import scenekit as SK

init(__file__)
# names that must stay in capitals inside Title Case headings
SK.KEEP.update({w: w for w in ('SGR', 'RX', 'NICER', 'LGM', 'ISS', 'ESA')})
PARA = {p['scene']: p for p in SK.TIMING['paragraphs']}


def wsec(sid, phrase, end=False):
    """Seconds after the scene's first word at which `phrase` is spoken (interpolated inside its sentence)."""
    p = PARA[sid]; ph = phrase.lower()
    for s in p['sentences']:
        i = s['text'].lower().find(ph)
        if i >= 0:
            pos = i + (len(ph) if end else 0)
            return round(s['start'] - p['start'] + (s['end'] - s['start']) * pos / max(1, len(s['text'])), 3)
    raise KeyError(f'{sid}: "{phrase}" is not in the narration')


def W(sid):
    """c(sec) as in the kit, plus a(phrase, dt=0, end=False): the scene fraction when `phrase` is spoken."""
    c = cue(sid)
    return c, (lambda phrase, dt=0.0, end=False: c(wsec(sid, phrase, end) + dt))


# ---------------------------------------------------------------- shared pieces of this video
def badge(x, y, at=0, s='estimate', **k):
    """The kit's estimate badge, plus until= and other element fields."""
    return dict(SK.badge(x, y, at, s), **k)


def NS(x, y, r, **k):
    """The neutron star: always the same thing, so it glides from scene to scene."""
    big = r if isinstance(r, (int, float)) else max(v for _, v in r)
    return dict(t='x003_ns', x=x, y=y, r=r, ident=k.pop('ident', 'ns'), morphKey={'shape': 'circle', 'colour': 'cobalt', 'w': max(60, 2 * big)}, **k)


def CHIP(pages, **k):
    """Countdown chip, top left (from S31): a tear-off page that flips on the narrator's words."""
    return dict(t='flip', x=170, y=235, s=200, head='Time Left', color='flamingo', ident='chip', pages=pages, **k)


def TIDE(v, x=1720, y=170, **k):
    """Tide meter, top right (from S38): tidal pull compared with the Moon's (Moon = 1x)."""
    return dict(t='digital', x=x, y=y, w=300, h=96, size=54, fmt='int', suffix='x', label='Tide vs Moon', lsize=30,
                color='aqua', v=v, ident='tide', **k)


def STUDIO(**k):
    """The safe studio panel the cast watches from (S48 onwards)."""
    return dict(t='x003_studio', x=1560, y=880, w=560, h=280, ident='studio', **k)


def studio_cast(exprs, at=0, poses=None):
    """Four small cast members inside the studio panel. exprs: who -> expression keyframes."""
    pos = {'ollie': 1360, 'tess': 1480, 'bo': 1620, 'stella': 1750}
    out = []
    for who, x in pos.items():
        if who in exprs:
            out.append(ch(who, x, 1000, 170, exprs[who], at=at, pose=(poses or {}).get(who)))
    return out


def arrows_ring(x, y, r0, r1, n, color, at, until=None, rot0=0, w=10, grow=None):
    """n arrows around a point, from radius r0 to r1 (r1 > r0: outwards; r1 < r0: inwards)."""
    out = []
    for i in range(n):
        a = math.radians(rot0 + i * 360 / n)
        dx = math.cos(a) * (r1 - r0); dy = math.sin(a) * (r1 - r0)
        e = dict(t='arrow', x=round(x + math.cos(a) * r0), y=round(y + math.sin(a) * r0), dx=round(dx), dy=round(dy), color=color, w=w, at=at)
        if grow:  # grow = [[frac, factor], ...]
            e['dx'] = [[f, round(dx * g)] for f, g in grow]; e['dy'] = [[f, round(dy * g)] for f, g in grow]
        if until is not None: e['until'] = until
        out.append(e)
    return out


import math

# ================================================================ 1. Hook
# S01: Earth on its orbit, Ollie waving at the Sun. On "stop belonging" the orbit fades and a dark point appears.
c, a = W('S01')
scene('S01', [
    dict(t='sun', x=330, y=560, r=130, enter='fade'),
    dict(t='circle', x=330, y=560, r=700, stroke='paper', w=3, dashed=True, o=0.35, opacity=[[0, 1], [a('stop belonging'), 1], [a('stop belonging', 1.0), 0.15]], enter='fade'),
    dict(t='globe', x=1000, y=650, r=130, enter='fade'),
    ch('ollie', 1000, 528, 170, [[0, 'happy'], [a('Nobody'), 'confused'], [a('Nobody', 1.2), 'happy']], pose=[[0, 'wave'], [a('Nobody'), None]], entrance='none'),
    NS(1640, 230, 16, rim=[[0, 0], [a('stop belonging'), 0], [a('stop belonging', 1.2), 1]], at=a('stop belonging', -0.2), enter='fade',
       sfx=[[a('stop belonging'), 'fear', 4]]),
], bg='space')

# S02: we glide to the dark point: the neutron star. Size, weight and speed build word by word.
c, a = W('S02')
scene('S02', [
    NS([[0, 1640], [c(1.0), 1000], [1, 900]], [[0, 230], [c(1.0), 500], [1, 520]], [[0, 16], [c(1.6), 150]], rim=[[0, 0.5], [a('no one can see', end=True), 1]]),
    tx('Something No One Can See', 960, 120, 64, 'paper', at=a('something no one'), until=a('A dead star', -0.2)),
    tx('A Dead Star', 960, 120, 76, 'lemon', at=a('A dead star')),
    dict(t='ruler', x=[[0, 1000], [a('twenty-five'), 960]], y=730, w=300, label='25 km Wide', size=44, at=a('twenty-five')),
    dict(t='sun', x=1540, y=330, r=60, at=a('heavier'), enter='fade'),
    tx('Heavier Than the Sun', 1540, 450, 46, 'lemon', at=a('heavier')),
    counter(0, 400, 400, 420, suffix=' km/s', size=80, at=a('four hundred', -0.3), secs=1.6),
    dict(t='arrow', x=560, y=520, dx=-300, dy=0, color='flamingo', w=12, at=a('coming at us')),
    tx('Coming at Us', 400, 610, 44, 'flamingo', at=a('coming at us')),
], bg='space')

# S03: the name writes on. Earth glides in from the left and stops short; a dashed line with a cross.
c, a = W('S03')
scene('S03', [
    tx('A Neutron Star', 960, 120, 84, 'lemon', at=a('neutron star', -0.4)),
    NS(1380, 560, 130),
    dict(t='globe', x=[[0, -200], [a('never crash', -0.6), 520]], y=580, r=120),
    dict(t='line', x=660, y=575, dx=560, dy=0, dashed=True, color='paper', w=5, at=a('never crash')),
    icon('cross', 940, 575, 110, at=a('never crash', 0.4), color='red', sfx=[[a('never crash', 0.4), 'impact', 3]]),
    tx('Never a Crash', 940, 700, 48, 'red', at=a('never crash', 0.6), until=a('never reach', -0.2)),
    tx('Earth Breaks Apart First', 940, 760, 52, 'flamingo', at=a('in one piece', -0.4)),
    ch('tess', [[a('strange part', -0.2), 300], [a('strange part', 0.8), 260]], 960, 280, [[0, 'worried'], [a('never reach'), 'scared']],
       at=a('strange part', -0.2), entrance='peek'),
], bg='space')

# S04: the road map of the video, then the gold ring that Kiki looks at.
c, a = W('S04')
scene('S04', [
    tx('What Would Really Happen?', 960, 120, 70, 'paper', at=a('what would really', -0.3)),
    dict(t='chips', x=760, y=330, items=['First Clue', 'Final Day', 'Last Half Hour'], gap=420, size=40, color='paper',
         on=[[a('first clue', -0.2), 0], [a('first clue', 0.4), 1], [a('final day', 0.4), 2], [a('last half hour', 0.4), 3]], at=a('first clue', -0.2)),
    icon('telescope', 340, 500, 120, at=a('first clue')),
    icon('calendar', 760, 500, 120, at=a('final day')),
    dict(t='x003_egg', x=1180, y=500, r=60, egg=[[a('last half hour'), 1], [a('last half hour', 1.5), 1.6]], at=a('last half hour')),
    dict(t='x003_goldring', x=1000, y=800, s=170, at=a('wearing', -0.3), sfx=[[a('wearing'), 'reveal', 3]]),
    tx('?', 1000, 690, 90, 'lemon', at=a('tiny piece')),
    ch('kiki', 1640, 960, 320, [[0, 'happy'], [a('wearing'), 'amazed'], [a('monsters'), 'excited']], at=a('wearing', -0.4)),
])

# ================================================================ 2. A Star That Died
# S05: the weapon, then a rewind: the neutron star is what is left of a big star.
c, a = W('S05')
scene('S05', [
    tx('The Weapon', 960, 130, 80, 'lemon', at=a('the weapon', -0.2), until=a('A neutron star', -0.3)),
    NS(960, 540, 90, opacity=[[0, 1], [a('big star', -0.2), 1], [a('big star', 0.8), 0]], enter='fade'),
    dict(t='bigstar', x=960, y=540, r=200, k=0, ident='bigstar', opacity=[[a('big star', -0.2), 0], [a('big star', 0.9), 1]], at=a('big star', -0.2), enter='fade',
         sfx=[[a('big star'), 'glide_up', 3]]),
    tx('What Is Left When a Big Star Dies', 960, 130, 64, 'paper', at=a('what is left')),
])

# S06: heat pushes out, gravity pulls in. Reggie is on the heat team, Ollie on the gravity team.
c, a = W('S06')
STAR = (960, 560)
scene('S06', [
    dict(t='bigstar', x=STAR[0], y=STAR[1], r=200, k=0, ident='bigstar'),
    tx('7 to 19 Times the Sun', 960, 120, 66, 'lemon', at=a('seven to nineteen', -0.2), until=a('millions of years', -0.2)),
    tx('Burning Fuel for Millions of Years', 960, 120, 60, 'paper', at=a('millions of years')),
    dict(t='bar', x=760, y=900, w=400, h=36, f=1, label='Fuel', color='lemon', at=a('burns fuel')),
    *arrows_ring(STAR[0], STAR[1], 280, 380, 8, 'paper', a('pushes outwards', -0.3)),
    *arrows_ring(STAR[0], STAR[1], 520, 400, 8, 'grape', a('gravity'), rot0=22.5),
    ch('reggie', 260, 960, 330, [[0, 'happy'], [a('pushes outwards'), 'excited']], at=a('heat', -0.6), pose=[[0, None], [a('pushes outwards'), 'armsUp']]),
    tx('Heat Pushes Out', 260, 1010, 38, 'paper', at=a('pushes outwards')),
    ch('ollie', 1660, 960, 330, [[0, 'neutral'], [a('gravity'), 'excited']], at=a('gravity', -0.8), pose=[[0, None], [a('gravity'), 'point']]),
    tx('Gravity Pulls In', 1660, 1010, 38, 'grape', at=a('gravity')),
])

# S07: the fuel runs out, the push stops, gravity wins.
c, a = W('S07')
scene('S07', [
    dict(t='bigstar', x=STAR[0], y=STAR[1], r=200, k=[[0, 0], [a('gravity wins'), 0], [a('gravity wins', 1.0), 0.5]], ident='bigstar'),
    dict(t='bar', x=760, y=900, w=400, h=36, f=[[0, 1], [a('runs out'), 1], [a('runs out', 0.8), 0]], label='Fuel', color='lemon', sfx=[[a('runs out'), 'glide_down', 3]]),
    *arrows_ring(STAR[0], STAR[1], 280, 380, 8, 'paper', 0, grow=[[a('push stops'), 1], [a('push stops', 0.6), 0.15]], until=a('push stops', 0.6)),
    *arrows_ring(STAR[0], STAR[1], 520, 400, 8, 'grape', 0, rot0=22.5, grow=[[a('gravity wins'), 1], [a('gravity wins', 0.6), 1.6]]),
    ch('reggie', 260, 960, 330, [[0, 'excited'], [a('push stops'), 'worried'], [a('gravity wins'), 'sad']]),
    tx('Heat Pushes Out', 260, 1010, 38, 'paper', until=a('push stops', 0.6)),
    ch('ollie', 1660, 960, 330, [[0, 'excited'], [a('gravity wins'), 'excited']], pose=[[0, 'point'], [a('gravity wins'), 'armsUp']]),
    tx('Gravity Pulls In', 1660, 1010, 38, 'grape'),
    tx('Gravity Wins', 960, 120, 80, 'grape', at=a('gravity wins')),
])

# S08: the core falls in in under a second; the outer layers blast away in a supernova. The cast walks off first.
c, a = W('S08')
scene('S08', [
    dict(t='bigstar', x=STAR[0], y=STAR[1], r=200, k=[[0, 0.5], [a('collapses', -0.2), 0.5], [a('less than a second', 0.3), 1]], ident='bigstar',
         sfx=[[a('collapses'), 'impact', 4]]),
    tx('Less Than a Second', 960, 120, 70, 'lemon', at=a('less than a second', -0.2), until=a('outer layers', -0.2)),
    NS(STAR[0], STAR[1], [[0, 16], [a('blasted away'), 16], [a('blasted away', 1.5), 22]], at=a('less than a second', 0.2), enter='fade'),
    dict(t='ring', x=STAR[0], y=STAR[1], r=46, n=14, color='aqua', pulse=[[a('less than a second', 0.2), 1], [a('blasted away'), 0.4]], at=a('less than a second', 0.2),
         until=a('supernova', 0.5)),
    dict(t='burst', x=STAR[0], y=STAR[1], r=160, color='aqua', k=[[a('less than a second', 0.1), 0], [a('less than a second', 0.9), 1]], at=a('less than a second', 0.1)),
    dict(t='x003_shell', x=STAR[0], y=STAR[1], r=430, k=[[a('blasted away', -0.2), 0], [a('supernova', 1.0), 0.8], [1, 1]], at=a('blasted away', -0.2), enter='fade'),
    dict(t='burst', x=STAR[0], y=STAR[1], r=520, color='lemon', k=[[a('blasted away', -0.2), 0], [a('blasted away', 1.3), 1]], at=a('blasted away', -0.2),
         sfx=[[a('blasted away'), 'big', 5]]),
    tx('Supernova', 960, 120, 84, 'tangerine', at=a('supernova')),
    ch('reggie', [[0, 260], [a('collapses', 1.0), 260], [a('blasted away', -0.3), -260]], 960, 330, 'scared'),
    ch('ollie', [[0, 1660], [a('collapses', 1.0), 1660], [a('blasted away', -0.3), 2180]], 960, 330, 'shocked'),
], bg='space')

# S09: inside the leftover core, electrons and protons are pressed together into neutrons.
c, a = W('S09')
scene('S09', [
    NS(960, 540, [[0, 14], [c(1.2), 330]], opacity=[[0, 1], [a('atoms break'), 1], [a('atoms break', 0.8), 0.12]]),
    tx('Crushed So Hard Atoms Break', 960, 110, 64, 'paper', at=a('crushed'), until=a('Electrons', -0.2)),
    dict(t='x003_atoms', x=960, y=560, R=330, k=[[a('pressed together', -0.3), 0], [a('into neutrons', 0.3), 1]], at=a('atoms break'), enter='fade',
         sfx=[[a('pressed together'), 'stretch', 3]]),
    tx('Electrons', 360, 420, 52, 'cobalt', at=a('Electrons'), until=a('name comes from', -0.2)),
    tx('Protons', 1560, 420, 52, 'flamingo', at=a('protons'), until=a('name comes from', -0.2)),
    tx('Neutrons', 960, 110, 96, 'paper', at=a('neutrons', -0.1), sfx=[[a('name comes from'), 'reveal', 3]]),
    tx('Neutron Star', 960, 960, 60, 'lemon', at=a('name comes from')),
], bg='space')

# S10: 1967. Kiki plays Jocelyn Bell at the chart recorder; a squiggle appears.
c, a = W('S10')
scene('S10', [
    tx('1967', 960, 120, 90, 'lemon', at=a('1967', -0.3)),
    dict(t='x003_chart', x=1080, y=520, w=760, h=300, on=a('squiggle'), period=1.33, ident='chart', at=a('first time', 0.4)),
    icon('radio', 1640, 880, 150, at=a('radio telescope')),
    ch('kiki', 340, 960, 330, [[0, 'neutral'], [a('noticed'), 'thinking'], [a('squiggle', 0.4), 'amazed']], at=a('student', -0.4)),
    name_tag('Jocelyn Bell, 1967', 340, 560, at=a('Jocelyn Bell')),
    tx('Student, Age 24, Cambridge', 1080, 860, 40, 'paper', at=a('twenty-four'), until=a('squiggle', -0.3)),
    tx('A Strange Little Squiggle', 1080, 860, 46, 'lemon', at=a('squiggle')),
    cap('University of Cambridge', a('Cambridge')),
])

# S11: the squiggle repeats like a clock: LGM, "little green men".
c, a = W('S11')
scene('S11', [
    tx('1967', 960, 120, 90, 'lemon'),
    dict(t='x003_chart', x=1080, y=520, w=760, h=300, on=-1, period=1.33, ident='chart'),
    icon('radio', 1640, 880, 150),
    ch('kiki', 340, 960, 330, [[0, 'amazed'], [a('regular as a clock'), 'thinking'], [a('little green'), 'confused'], [a('little green', 1.6), 'happy']]),
    name_tag('Jocelyn Bell, 1967', 340, 560),
    tx('Every 1.33 Seconds', 1080, 860, 46, 'lemon', at=a('every one and a third', -0.2), until=a('As a joke', -0.2)),
    tx('LGM?', 1080, 860, 70, 'aqua', at=a('LGM'), rot=-4, sfx=[[a('LGM'), 'appear', 3]]),
    tx('Little Green Men', 1080, 940, 40, 'aqua', at=a('little green')),
])

# S12: not aliens: a spinning neutron star sweeping a beam past Earth like a lighthouse. A pulsar.
c, a = W('S12')
scene('S12', [
    dict(t='x003_chart', x=1080, y=520, w=760, h=300, on=-1, period=1.33, ident='chart', until=a('spinning', 0.2)),
    dict(stamp('Not Aliens', 1080, 520, at=a("wasn't aliens", -0.2), size=110), until=a('spinning', 0.2)),
    NS(900, 560, 70, beams=[[a('spinning'), 0], [a('beam'), 1]], spin=110, at=a('spinning', -0.2), enter='fade'),
    dict(t='globe', x=1620, y=300, r=56, at=a('past Earth', -0.4)),
    tx('Like a Lighthouse', 960, 120, 70, 'paper', at=a('lighthouse', -0.3), until=a('pulsars', -0.3)),
    tx('Pulsar', 960, 120, 96, 'lemon', at=a('pulsars', -0.2), sfx=[[a('pulsars'), 'reveal', 3]]),
    ch('kiki', [[0, 340], [a('pulsars', -0.2), 340], [1, -260]], 960, 330, [[0, 'happy'], [a('spinning'), 'amazed']]),
    dict(name_tag('Jocelyn Bell, 1967', 340, 560), until=a('spinning')),
], bg='space')

# ================================================================ 3. Heavier Than the Sun
# S13: the pulsar slows into the plain neutron star. NICER on the space station measures it.
c, a = W('S13')
scene('S13', [
    NS(960, 540, 150, beams=[[0, 1], [c(1.5), 0]], spin=60),
    tx('How Big Is It?', 960, 120, 76, 'paper', at=a('how big', -0.3), until=a('In 2019', -0.2)),
    dict(t='x003_sat', kind='iss', x=[[a('NICER', -1.0), 300], [1, 1500]], y=170, at=a('NICER', -1.0), enter='fade'),
    tx('NICER, 2019', 960, 260, 46, 'aqua', at=a('NICER')),
    tx('1.4 Times the Sun\'s Mass', 960, 860, 56, 'lemon', at=a('1.4', -0.2)),
    dict(t='ruler', x=960, y=760, w=300, label='26 km Across', size=46, at=a('26 kilometres', -0.3), below=False),
    cap('NASA SVS: NICER', a('NICER')),
], bg='space')

# S14: drive across it in about fifteen minutes. But it outweighs the Sun, and 1.3 million Earths fit in the Sun.
c, a = W('S14')
CAR = [[0, -200], [a('fifteen minutes', 0.2), 1120], [a('weighs more', -0.2), 2200]]
scene('S14', [
    NS(960, 380, 150),
    dict(t='rect', x=960, y=720, w=1700, h=90, rx=12, fill='deep', at=0),
    dict(t='line', x=150, y=720, dx=1620, dy=0, dashed=True, color='lemon', w=6, at=0, secs=1.0),
    ch('reggie', CAR, 655, 120, [[0, 'happy'], [a('fifteen minutes'), 'excited']], entrance='none', pose=[[0, None], [a('drive'), 'wave']]),
    dict(t='x003_car', x=CAR, y=690, s=200, color='aqua', ident='car', sfx=[[a('drive'), 'fast', 3]]),
    dict(t='digital', x=960, y=900, v=[[a('drive', 0.4), 0], [a('fifteen minutes', 0.3), 15]], fmt='min', w=300, h=100, size=54, label='Drive Across',
         at=a('drive'), until=a('weighs more', -0.2)),
    badge(1210, 900, a('fifteen minutes'), until=a('weighs more', -0.2)),
    dict(t='sun', x=1500, y=[[a('weighs more', -0.3), 1400], [a('weighs more', 1.2), 760]], r=260, at=a('weighs more', -0.3), enter='fade'),
    tx('Heavier Than the Whole Sun', 700, 900, 50, 'lemon', at=a('weighs more')),
    tx('1.3 Million Earths\nFit Inside the Sun', 1500, 300, 46, 'paper', at=a('1.3 million', -0.2)),
    cap('C1 our calculation; NASA Sun Facts', a('fifteen minutes')),
])

# S15: a sugar cube of neutron star weighs a billion tonnes, like a mountain. Bo tries to lift it.
c, a = W('S15')
scene('S15', [
    dict(t='rect', x=760, y=760, w=600, h=40, rx=10, fill='grid', stroke='paper', sw=3, until=a('a mountain', -0.2)),
    dict(t='x003_cube', x=760, y=690, s=90, at=0, until=a('a mountain', -0.2), sfx=[[a('sugar cube'), 'appear', 2]]),
    tx('Sugar Cube Size', 760, 580, 46, 'paper', at=a('sugar cube'), until=a('a mountain', -0.2)),
    counter(0, 1_000_000_000, 960, 140, suffix=' tonnes', size=80, at=a('a billion', -0.3), secs=1.6),
    dict(t='x003_balance', x=960, y=540, tilt=[[a('a mountain'), -3], [a('two fingers'), 0]], at=a('a mountain', -0.2), enter='fade'),
    tx('= a Mountain', 1280, 420, 48, 'lemon', at=a('a mountain', 0.6)),
    ch('bo', 1640, 960, 320, [[0, 'neutral'], [a('lift it'), 'worried'], [a("You couldn't"), 'confused']], at=a('lift it', -1.2),
       pose=[[0, None], [a('lift it'), 'armsUp'], [a("You couldn't"), None]]),
    cap('NASA', a('NASA')),
])

# S16: gravity a hundred billion times Earth's; a rocket can't climb out.
c, a = W('S16')
scene('S16', [
    tx('Brutal Gravity', 960, 120, 80, 'red', at=a('brutal', -0.3), until=a('one hundred billion', -0.4)),
    NS(960, 640, 120),
    dict(t='well', x=960, y=640, R=560, D=200, depth=[[0, 0.3], [a('surface'), 0.3], [a('one hundred billion'), 1]], o=0.6, at=0, enter='fade'),
    counter(1, 100_000_000_000, 960, 130, suffix=' x Earth', size=78, at=a('one hundred billion', -0.3), secs=1.8),
    dict(t='flyer', kind='rocket', face='out', x=960, y=640, s=80, color='paper', fadeEnd=True, at=a('To escape', -0.2), enter='fade',
         pts=[(60, -140), (140, -260), (200, -360), (190, -300), (130, -200), (60, -130)], f=[[a('To escape'), 0], [a('fly', 0.6), 0.5], [a('speed of light', 0.6), 1]],
         sfx=[[a('To escape'), 'glide_up', 3]]),
    tx('Escape Speed: Half the Speed of Light', 960, 960, 50, 'lemon', at=a('half the speed', -0.2)),
    cap('Ohio State University (Ryden)', a('one hundred billion')),
], bg='space')

# S17: Ollie drops a pebble from one metre: 1,400 km/s at the ground.
c, a = W('S17')
scene('S17', [
    dict(t='rect', x=960, y=920, w=1800, h=40, rx=8, fill='deep', at=0),
    ch('ollie', 560, 900, 300, [[0, 'happy'], [a('hit the ground'), 'shocked']], at=a('Drop', -0.6), pose=[[0, None], [a('Drop'), 'point'], [a('hit the ground'), None]]),
    dict(t='line', x=760, y=560, dx=0, dy=340, color='paper', w=5, at=a('one metre', -0.3)),
    tx('1 m', 830, 730, 44, 'paper', at=a('one metre')),
    dict(t='flyer', kind='rock', x=760, y=560, s=90, color='paper', pts=[(0, 0), (0, 120), (0, 240), (0, 340)], f=[[a('one metre', 0.4), 0], [a('one metre', 0.6), 1]],
         rest=True, at=a('Drop'), sfx=[[a('one metre', 0.6), 'impact', 4]]),
    dict(t='burst', x=760, y=900, r=120, color='paper', k=[[a('one metre', 0.6), 0], [a('one metre', 1.4), 1]], at=a('one metre', 0.5)),
    counter(0, 1400, 1300, 420, suffix=' km/s', size=96, at=a('1,400', -0.3), secs=1.4),
    tx('At the Ground', 1300, 520, 44, 'paper', at=a('1,400')),
    tx('About 4,000 x the Speed of Sound', 1300, 660, 46, 'lemon', at=a('four thousand', -0.2)),
    badge(1300, 740, a('four thousand')),
    cap('Hessels et al. 2006; C2 our calculation', a('1,400')),
])

# S18: they spin. Stella pulls her arms in like a skater; 716 turns a second, faster than a blender.
c, a = W('S18')
scene('S18', [
    tx('They Spin', 960, 120, 80, 'paper', at=a('spin', -0.3), until=a('fastest one', -0.2)),
    NS(560, 520, 130, rot=[[0, 0], [a('kept its spin'), 60], [a('much faster'), 360], [1, 4000]], beams=[[a('fastest'), 0], [a('716'), 0.7]], spin=700),
    ch('stella', 1500, 960, 330, [[0, 'happy'], [a('ice skater'), 'excited'], [a('spins much faster', end=True), 'confused'], [a('716'), 'amazed']],
       at=a('core collapsed', -0.4),
       motion=[[0, 'idle'], [a('ice skater'), 'spin'], [a('spins much faster', end=True), 'shake'], [a('spins much faster', 1.0), 'idle'], [a('716'), 'jump'], [a('716', 1.0), 'idle']]),
    counter(0, 716, 960, 120, suffix=' Turns a Second', size=76, at=a('716', -0.3), secs=1.6),
    dict(t='x003_blender', x=1080, y=720, s=240, at=a('kitchen blender', -0.4), sfx=[[a('kitchen blender'), 'zap', 2]]),
    tx('City-Sized Ball', 560, 760, 44, 'paper', at=a('size of a city', -0.2)),
    cap('Hessels et al. 2006; NASA', a('716')),
], bg='space')

# S19: magnetic: Earth's small field against the neutron star's huge one; a magnetar is a thousand times more.
c, a = W('S19')
scene('S19', [
    tx('Magnetic', 960, 120, 80, 'cobalt', at=a('magnetic', -0.3), until=a('magnetar', -0.4)),
    dict(t='globe', x=420, y=600, r=90, at=a('Earth', -1.5)),
    dict(t='circle', x=420, y=600, r=150, stroke='cobalt', w=4, dashed=True, at=a("Earth's", -0.6)),
    tx("Earth's Field", 420, 820, 40, 'paper', at=a("Earth's", -0.6)),
    NS(1240, 580, 70, field=[[0, 0], [a('billions to trillions', -0.3), 0], [a('billions to trillions', 1.2), 1], [a('thousand times', -0.2), 1], [a('thousand times', 1.2), 1.7]]),
    tx('Billions to Trillions of Times Stronger', 960, 960, 48, 'lemon', at=a('billions to trillions')),
    tx('Magnetar', 960, 120, 96, 'cobalt', at=a('magnetar', -0.2), sfx=[[a('magnetar'), 'zap', 3]]),
    cap('NASA APOD 2004', a('magnetar')),
], bg='space')

# S20: a magnetar halfway to the Moon would wipe Tess's credit card and pull her pens out.
c, a = W('S20')
scene('S20', [
    NS(260, 520, 60, field=1.7),
    dict(t='line', x=380, y=520, dx=760, dy=0, dashed=True, color='paper', w=4, at=a('halfway')),
    tx('Halfway to the Moon', 760, 460, 44, 'paper', at=a('halfway')),
    icon('moon', 1800, 520, 90, at=0),
    ch('tess', 1360, 960, 310, [[0, 'happy'], [a('credit cards'), 'shocked'], [a('pull the pens'), 'scared']], at=a('magnet that strong', -0.4)),
    ch('kiki', 1640, 960, 300, [[0, 'happy'], [a('pull the pens'), 'shocked']], at=a('magnet that strong')),
    dict(t='x003_card', x=[[a('credit cards'), 1370], [a('pull the pens'), 1370], [1, 380]], y=[[a('credit cards'), 820], [a('pull the pens'), 820], [1, 540]], spin=180,
         at=a('credit cards', -0.2), sfx=[[a('pull the pens'), 'glide_down', 3]]),
    icon('cross', 1370, 820, 70, color='red', at=a('wipe'), until=a('pull the pens')),
    dict(t='x003_pen', x=[[a('pull the pens'), 1340], [1, 420]], y=[[a('pull the pens'), 860], [1, 500]], spin=-300, at=a('pull the pens', -0.1)),
    cap('NASA APOD, 26 Nov 2004', a('Astronomy Picture')),
], bg='space')

# ================================================================ 4. Could One Come for Us?
# S21: the uneven explosion kicks the newborn star out like a cannonball.
c, a = W('S21')
scene('S21', [
    tx('Where It Gets Uncomfortable', 960, 120, 64, 'paper', at=0, until=a('explosion', -0.3)),
    dict(t='x003_shell', x=760, y=560, r=380, k=[[a('explosion', -0.3), 0], [a('perfectly even'), 0.85]], at=a('explosion', -0.4), enter='fade'),
    tx('Not Perfectly Even', 760, 120, 60, 'tangerine', at=a('perfectly even', -0.3), until=a('kick', -0.3)),
    NS([[0, 760], [a('kick'), 760], [a('cannonball', 0.6), 1560]], 560, 46, at=0),
    dict(t='line', x=780, y=560, dx=700, dy=0, color='paper', w=4, at=a('kick', 0.2), secs=0.8),
    tx('A Kick', 1450, 420, 72, 'lemon', at=a('kick'), sfx=[[a('kick'), 'fast', 4]]),
], bg='space')

# S22: 233 pulsars tracked; young ones race at about 400 km/s; Earth crossed in about thirty seconds.
c, a = W('S22')
scene('S22', [
    dict(t='x003_arrows', x=820, y=560, n=233, w=1160, h=600, ident='arrows', at=0),
    tx('Astronomers Tracked 233 Pulsars', 820, 120, 66, 'paper', at=a('tracked', -0.3), until=a('400', -0.4)),
    tx('About 400 km/s on Average', 820, 120, 64, 'lemon', at=a('400', -0.2)),
    ch('bo', 1660, 960, 320, [[0, 'neutral'], [a('tracked'), 'thinking'], [a('thirty seconds'), 'shocked']], at=a('tracked', -0.6)),
    icon('notebook', 1520, 760, 90, at=a('tracked')),
    dict(t='globe', x=820, y=930, r=56, at=a('whole width', -0.4)),
    dict(t='flyer', kind='photon', x=820, y=930, color='lemon', pts=[(-120, 0), (-40, 0), (40, 0), (120, 0)], f=[[a('cross', 0), 0], [a('thirty seconds', 0.4), 1]],
         at=a('cross'), fadeEnd=True),
    tx('Across Earth in About 30 Seconds', 1180, 930, 40, 'paper', at=a('thirty seconds', -0.3)),
    badge(1180, 990, a('thirty seconds')),
    cap('Hobbs et al. 2005', a('233')),
])

# S23: most are invisible: the young ones glow in X-rays and radio; older ones cool and fade.
c, a = W('S23')
scene('S23', [
    dict(t='x003_arrows', x=820, y=560, n=233, w=1160, h=600, ident='arrows', glow=[[a('glow'), 0], [a('X-rays'), 1]], fade=[[a('cool down'), 0], [a('fade'), 1]]),
    tx('Most Are Invisible', 820, 120, 72, 'paper', at=a('invisible', -0.3), until=a('X-rays', -0.3)),
    dict(t='chips', x=820, y=120, items=['X-Rays', 'Radio'], colors=['cobalt', 'lemon'], gap=300, size=46, on=[[a('X-rays', -0.1), 0], [a('X-rays', 0.3), 1], [a('radio', 0.3), 2]],
         at=a('X-rays', -0.1), until=a('cool down', -0.3)),
    tx('Older Ones Cool and Fade', 820, 120, 64, 'paper', at=a('cool down', -0.2)),
    ch('bo', 1660, 960, 320, [[0, 'thinking'], [a('invisible'), 'worried'], [a('fade'), 'sad']]),
    icon('notebook', 1520, 760, 90),
])

# S24: tens to hundreds of millions in our galaxy, a few thousand found. Stella searches with her telescope.
c, a = W('S24')
scene('S24', [
    dict(t='galaxy', x=860, y=560, r=430, flat=0.5, speed=3, o=0.6),
    dict(t='x003_dots', x=860, y=560, R=420, flat=0.5, ghost=[[a('tens of millions', -0.2), 0], [a('in our galaxy'), 1]], lit=[[a('a few thousand', -0.3), 0], [a('a few thousand', 1.2), 1]],
         q=[[a('no idea'), 0], [a('no idea', 1.5), 1]], at=a('NASA estimates')),
    tx('Tens to Hundreds of Millions', 860, 120, 60, 'paper', at=a('tens of millions', -0.2), until=a('only a few', -0.3)),
    tx('Found: Only a Few Thousand', 860, 120, 64, 'aqua', at=a('only a few', -0.2)),
    badge(860, 190, a('estimates'), s='NASA estimate'),
    ch('stella', 1660, 960, 320, [[0, 'neutral'], [a('in the dark'), 'worried']], at=a('a few thousand', -0.5)),
    icon('telescope', 1520, 780, 110, at=a('a few thousand')),
    cap('NASA (Roman Space Telescope)', a('NASA estimates')),
], bg='space')

# S25: the nearest known one, RX J1856.5-3754, a few hundred light-years away.
c, a = W('S25')
scene('S25', [
    dict(t='sun', x=560, y=640, r=40, at=0),
    tx('Sun', 560, 730, 38, 'paper', at=0),
    NS(1360, 400, 30, at=a('closest', -0.3)),
    dict(t='ring', x=1360, y=400, r=70, n=20, color='lemon', pulse=[[a('RX'), 0], [a('RX', 1.0), 1]], at=a('closest')),
    tx('RX J1856.5-3754', 1360, 290, 50, 'lemon', at=a('RX', -0.2)),
    tx('Closest Known', 960, 120, 76, 'paper', at=a('closest', -0.3)),
    dict(t='line', x=600, y=620, dx=720, dy=-200, dashed=True, color='paper', w=4, at=a('few hundred', -0.3)),
    tx('A Few Hundred Light-Years', 960, 600, 46, 'paper', at=a('few hundred'), rot=-15),
    dict(t='flyer', kind='photon', x=560, y=640, color='lemon', pts=[(800, -240), (600, -180), (400, -120), (200, -60)], f=[[a('Even its light'), 0], [1, 0.45]],
         at=a('Even its light')),
    tx('Its Light Takes Centuries', 960, 960, 48, 'lemon', at=a('centuries', -0.4)),
    cap('NASA Hubble', a('RX')),
], bg='space')

# S26: how worried should we be? Gaia tracked 7 million stars: one passes within 3 light-years every 50,000 years.
c, a = W('S26')
scene('S26', [
    tx('How Worried Should We Be?', 960, 120, 68, 'paper', at=0, until=a('European', -0.3)),
    ch('tess', 1680, 960, 300, [[0, 'worried'], [a('honest'), 'thinking'], [a('50,000'), 'happy']], at=a('worried')),
    dict(t='x003_sat', kind='gaia', x=[[a('Gaia', -0.8), 1200], [1, 700]], y=[[a('Gaia', -0.8), -60], [a('Gaia', 0.8), 200], [1, 220]], at=a('Gaia', -0.8), until=a('From that'), enter='fade'),
    tx('Gaia: Over 7 Million Stars Tracked', 960, 120, 60, 'aqua', at=a('seven million', -0.3), until=a('From that', -0.2)),
    dict(t='x003_arrows', x=800, y=600, n=140, w=1200, h=620, ident='stars', at=a('tracked the movement')),
    dict(t='sun', x=800, y=600, r=26, at=a('within about three', -0.6)),
    dict(t='ring', x=800, y=600, r=190, n=36, color='aqua', at=a('within about three', -0.4)),
    tx('3 Light-Years', 800, 380, 44, 'aqua', at=a('three light-years', -0.2)),
    dict(t='flyer', kind='photon', x=800, y=600, color='lemon', pts=[(-560, -300), (-200, -120), (0, -30), (220, 80), (560, 260)], f=[[a('once every', -0.2), 0], [a('50,000 years', 1.2), 1]],
         fadeEnd=True, at=a('once every', -0.3), sfx=[[a('once every'), 'glide_up', 2]]),
    tx('Once Every 50,000 Years', 960, 120, 64, 'lemon', at=a('50,000', -0.3)),
    cap('ESA Gaia; Bailer-Jones et al. 2018', a('Gaia')),
], bg='space')

# S27: Gliese 710 in 1.3 million years: within 17,000 times the Earth to Sun distance. Still a huge miss, and an ordinary star.
c, a = W('S27')
G = [[a('Gliese', -0.2), (1900, 150)], [a('17,000', 0.6), (1060, 420)], [a('huge miss', 0.6), (700, 760)], [1, (420, 1000)]]
scene('S27', [
    tx('The Closest Pass We Know Of', 960, 120, 70, 'paper', at=0, until=a('1.3 million', -0.4)),
    tx('In 1.3 Million Years', 960, 120, 70, 'paper', at=a('1.3 million', -0.3), until=a('huge miss', -0.3)),
    dict(t='sun', x=960, y=600, r=14, at=0),
    dict(t='ring', x=960, y=600, r=330, n=40, color='aqua', at=a('17,000', -0.4)),
    tx('17,000 x Earth to Sun Distance', 960, 230, 44, 'aqua', at=a('17,000', -0.2), until=a('huge miss', -0.3)),
    dict(t='circle', x=[[f, p[0]] for f, p in G], y=[[f, p[1]] for f, p in G], r=24, fill='tangerine', at=a('Gliese', -0.2)),
    tx('Gliese 710', [[f, p[0] + 140] for f, p in G], [[f, p[1] - 40] for f, p in G], 40, 'tangerine', at=a('Gliese')),
    tx('Earth\'s Orbit: Too Small to See Here', 960, 660, 34, 'paper', at=a('distance from Earth', -0.2), until=a('ordinary star')),
    stamp('A Huge Miss', 960, 120, at=a('huge miss', -0.2), color='aqua', size=90),
    tx('An Ordinary Star, Not a Neutron Star', 960, 960, 48, 'paper', at=a('ordinary star', -0.3)),
    cap('ESA Gaia; Bailer-Jones et al. 2018', a('Gliese')),
], bg='space')

# S28: Earth is a tiny target. Not worth losing sleep over: that's our judgement.
c, a = W('S28')
scene('S28', [
    dict(t='x003_arrows', x=820, y=560, n=140, w=1200, h=620, ident='stars', fade=0.6),
    dict(t='globe', x=820, y=560, r=26, at=a('tiny target', -0.6)),
    dict(t='ring', x=820, y=560, r=60, n=14, color='lemon', pulse=[[a('tiny target'), 0], [a('tiny target', 0.8), 1]], at=a('tiny target', -0.3)),
    tx('Earth Is a Tiny Target', 820, 120, 66, 'paper', at=a('tiny target', -0.3), until=a('not worth', -0.3)),
    tx('Not Worth Losing Sleep Over', 820, 120, 66, 'lemon', at=a('not worth', -0.2)),
    ch('bo', 1660, 960, 320, [[0, 'thinking'], [a('so unlikely'), 'happy']], at=a('Neutron stars'), pose=[[0, None], [a('tiny target'), 'point'], [a('so unlikely'), None]]),
    badge(820, 960, a('our judgement', -0.2), s='our judgement'),
], bg='space')

# S29: unlikely is not impossible. Tess peeks, worried; Stella can't wait.
c, a = W('S29')
scene('S29', [
    tx('Unlikely Is Not Impossible', 960, 420, 84, 'lemon', at=0),
    ch('tess', 760, 960, 300, 'worried', at=a('impossible', -0.4), entrance='peek'),
    ch('stella', 1220, 960, 320, [[0, 'happy'], [a('imagine'), 'excited']], at=a('unlikely', 0.4)),
    tx("So Let's Imagine It", 960, 560, 52, 'paper', at=a('imagine', -0.4)),
])

# ================================================================ 5. The Countdown
# S30: the rules of our scenario, one line on each number; then the source pill and the estimate badge.
c, a = W('S30')
SC = 1100
scene('S30', [
    tx('The Rules', SC, 120, 80, 'lemon', at=a('rules', -0.3)),
    dict(t='rect', x=SC, y=520, w=900, h=560, rx=30, fill='grid', stroke='paper', sw=4, at=a('rules')),
    NS(SC - 330, 320, 30, at=a('One typical')),
    tx('One Typical Neutron Star', SC + 40, 320, 46, 'paper', at=a('One typical', -0.1)),
    tx('1.4 Times the Sun\'s Mass', SC, 410, 46, 'paper', at=a('1.4', -0.2)),
    tx('25 km Across', SC, 490, 46, 'paper', at=a('25 kilometres', -0.2)),
    tx('400 km/s', SC, 570, 46, 'paper', at=a('400', -0.2)),
    tx('Aimed Straight at Earth', SC, 650, 46, 'flamingo', at=a('aimed', -0.1)),
    dict(t='text', s='Source: research', x=SC - 200, y=740, size=28, color='paper', bg='grid', font='body', at=a('research', -0.2)),
    badge(SC + 200, 740, a('estimate', -0.2)),
    ch('bo', 300, 960, 330, [[0, 'happy'], [a('our own calculation'), 'thinking'], [a('estimate'), 'proud']], at=a('rules', -0.4),
       pose=[[0, None], [a('One typical'), 'point'], [a('aimed', 1.0), None], [a('estimate'), 'point']]),
])

# S31: one moment to count down to: zero hour, when Earth starts to break apart.
c, a = W('S31')
scene('S31', [
    CHIP([[0, '?'], [a('zero hour', -0.1), 'Zero Hour']], at=a('count down', -0.3), sfx=[[a('count down'), 'tick', 3]]),
    tx('We Count Down to One Moment', 960, 440, 64, 'paper', at=0, until=a('zero hour', -0.3)),
    tx('Zero Hour', 960, 440, 100, 'flamingo', at=a('zero hour', -0.2)),
    tx('Earth Starts to Break Apart', 960, 560, 52, 'paper', at=a('break apart', -0.5)),
    ch('tess', 1640, 960, 300, [[0, 'worried'], [a('break apart'), 'scared']], at=a('count down')),
])

# S32: one year out. The neutron star is a dark point far beyond Neptune. It can't hide its gravity.
c, a = W('S32')
SYS = dict(t='x003_system', x=820, y=560, k=70, ident='sys')
scene('S32', [
    CHIP([[0, 'Zero Hour'], [a('One year', -0.1), '1 Year']], sfx=[[a('One year'), 'card', 3]]),
    dict(SYS, nsx=[[0, 760], [1, 700]], nsy=[[0, -220], [1, -200]], at=0),
    dict(t='ring', x=1520, y=360, r=40, n=12, color='lemon', pulse=[[a('hundred times'), 0], [a('hundred times', 0.8), 1]], at=a('hundred times', -0.3), until=a('cold and dark')),
    tx('About 100 x Earth to Sun Distance', 1360, 980, 44, 'paper', at=a('hundred times', -0.2), until=a('cold and dark', -0.2)),
    badge(1720, 1030, a('hundred times'), until=a('cold and dark', -0.2)),
    tx('Cold and Dark', 1360, 980, 52, 'paper', at=a('cold and dark', -0.1), until=a('can\'t hide', -0.2)),
    tx('But It Can\'t Hide Its Gravity', 1360, 980, 52, 'lemon', at=a('can\'t hide', -0.2)),
    tx('Neptune', 820, 150, 34, 'aqua', at=a('One year')),
], bg='space')

# S33: gravity bends light: stars near an empty point brighten and shift; icy objects drift; Stella spots it.
c, a = W('S33')
ICY = [(-260, -60), (-180, -200), (40, -265), (230, -150), (250, 110), (-120, 240)]
scene('S33', [
    CHIP([[0, '1 Year']]),
    tx('Gravity Bends Light', 760, 120, 70, 'paper', at=a('bends light', -0.3), until=a('Icy objects', -0.3)),
    dict(t='x003_lens', x=760, y=560, R=340, mask='scope', k=[[a('brighten', -0.3), 0], [a('shift', 0.4), 0.7], [a('Icy objects', -0.2), 0.7]], until=a('Icy objects')),
    dict(t='ring', x=760, y=560, r=270, n=36, color='aqua', at=a('Icy objects', -0.2)),
    *[dict(t='circle', x=[[a('drift off'), 760 + px], [a('drift off', 2.5), 760 + round(px * 1.5) + 80]], y=[[a('drift off'), 560 + py], [a('drift off', 2.5), 560 + round(py * 1.5) - 30]],
           r=12, fill='aqua', at=a('Icy objects', 0.1 * i)) for i, (px, py) in enumerate(ICY)],
    tx('Icy Objects Drift Off Their Paths', 760, 120, 58, 'aqua', at=a('Icy objects', -0.2), until=a('Astronomers', -0.2)),
    tx('Heading Our Way', 760, 120, 76, 'flamingo', at=a('heading our way', -0.3), sfx=[[a('heading our way'), 'fear', 4]]),
    ch('stella', 1420, 960, 300, [[0, 'neutral'], [a('Astronomers'), 'thinking'], [a('heading our way'), 'shocked']], at=0),
    icon('telescope', 1300, 760, 110, at=0),
    ch('bo', 1720, 960, 300, [[0, 'neutral'], [a('realise'), 'worried']], at=a('do the maths', -0.5)),
    icon('notebook', [[a('do the maths'), 1460], [a('realise'), 1610]], [[a('do the maths'), 720], [a('realise'), 760]], 80, at=a('do the maths')),
    cap('NASA (Roman); C5 our calculation', a('brighten')),
], bg='space')

# S34: four months out. It crosses Neptune's orbit, bends the giant planets' orbits, even tugs the Sun.
c, a = W('S34')
scene('S34', [
    CHIP([[0, '1 Year'], [a('Four months', -0.1), '4 Months']]),
    dict(SYS, nsx=[[0, 700], [a('crosses', 0.8), 400]], nsy=[[0, -200], [a('crosses', 0.8), -120]], bend=[[a('start to bend', -0.4), 0], [a('start to bend', 1.2), 1]],
         sunx=[[a('tugged', -0.4), 0], [a('heavier than the Sun'), 22]]),
    tx('Neptune', 820, 150, 34, 'aqua'),
    tx('It Crosses Neptune\'s Orbit', 1440, 980, 48, 'paper', at=a('crosses', -0.1), until=a('start to bend', -0.4)),
    tx('Orbits Start to Bend', 1440, 980, 50, 'lemon', at=a('start to bend', -0.3), until=a('tugged', -0.4)),
    tx('Even the Sun Gets Tugged', 1440, 980, 50, 'tangerine', at=a('tugged', -0.3), sfx=[[a('tugged'), 'stretch', 3]]),
], bg='space')

# S35: three weeks out. Ollie on a night hill with binoculars sees nothing; only big telescopes see a tiny bend.
c, a = W('S35')
scene('S35', [
    CHIP([[0, '4 Months'], [a('Three weeks', -0.1), '3 Weeks']]),
    tx('It Passes Jupiter', 960, 120, 64, 'paper', at=a('Jupiter', -0.4), until=a('good binoculars', -0.3)),
    dict(t='circle', x=520, y=1900, r=1000, fill='grape', o=0.45, at=0),
    ch('ollie', 520, 910, 280, [[0, 'happy'], [a('nothing at all'), 'confused']], at=a('Look up', -0.3), pose=[[0, None], [a('Look up'), 'point'], [a('nothing at all', 0.8), None]]),
    dict(t='x003_lens', x=1240, y=440, R=300, mask='binoc', k=0, at=a('binoculars', -0.2), until=a('Only big', -0.2)),
    tx('Nothing at All', 1240, 820, 50, 'paper', at=a('nothing at all', -0.2), until=a('Only big', -0.2)),
    dict(t='x003_lens', x=1240, y=440, R=300, mask='scope', k=[[a('tiny bending', -0.3), 0], [a('empty point'), 0.25]], at=a('Only big', -0.2)),
    tx('Big Telescopes: a Tiny Bend', 1240, 820, 50, 'lemon', at=a('Only big')),
    cap('C4, C5 our calculations', a('Three weeks')),
], bg='space')

# S36: five days out. Earth between the Sun and the neutron star: the neutron star's pull grows past the Sun's.
c, a = W('S36')
scene('S36', [
    CHIP([[0, '3 Weeks'], [a('Five days', -0.1), '5 Days']]),
    dict(t='sun', x=330, y=560, r=130, at=0),
    dict(t='globe', x=960, y=560, r=80, at=0),
    NS(1520, 560, 40, at=a('neutron star is now', -0.2)),
    dict(t='arrow', x=880, y=560, dx=-260, dy=0, color='lemon', w=14, at=a('neutron star is now')),
    tx('Sun\'s Pull', 750, 470, 40, 'lemon', at=a('neutron star is now')),
    dict(t='arrow', x=1040, y=560, dx=[[a('pulls on Earth', -0.2), 120], [a('harder than the Sun', 0.6), 380]], dy=0, color='flamingo', w=14, at=a('neutron star is now'),
         sfx=[[a('harder than the Sun'), 'stretch', 3]]),
    tx('Neutron Star\'s Pull', 1220, 470, 40, 'flamingo', at=a('neutron star is now')),
    tx('About 1.2 x Earth to Sun Distance', 960, 860, 46, 'paper', at=a('1.2 times', -0.2), until=a('from this moment', -0.3)),
    tx('Now It Pulls Harder Than the Sun', 960, 860, 54, 'flamingo', at=a('from this moment', -0.2)),
    badge(960, 940, a('1.2 times')),
    cap('C6 our calculation', a('1.2 times')),
], bg='space')

# S37: Earth's orbit peels away from the Sun towards the neutron star. We now belong to it.
c, a = W('S37')
scene('S37', [
    CHIP([[0, '5 Days']]),
    dict(t='x003_system', x=860, y=560, k=150, nsx=300, nsy=-90, ns=1, peel=[[a('no longer ours', -0.6), 0], [a('belong'), 1]], ident='sys2', at=0, enter='fade'),
    tx('Our Path for 4.5 Billion Years', 960, 950, 50, 'paper', at=a('four and a half', -0.4), until=a('We now belong', -0.3)),
    tx('We Now Belong to the Neutron Star', 960, 950, 56, 'flamingo', at=a('We now belong', -0.2), sfx=[[a('belong'), 'fear', 3]]),
    ch('tess', 1680, 900, 280, [[0, 'worried'], [a('We now belong'), 'shocked']], at=0),
    ch('reggie', 240, 900, 300, [[0, 'neutral'], [a('no longer ours'), 'sad']], at=a('steady years')),
], bg='space')

# ================================================================ 6. The Tides Arrive
# S38: Ollie walks onto the beach. The tide meter arrives: the neutron star now pulls on the oceans as much as the Moon.
c, a = W('S38')
scene('S38', [
    CHIP([[0, '5 Days'], [a('Three and a half', -0.1), '3.5 Days']], at=0),
    dict(t='x003_beach', x=960, y=780, level=0.3, ident='beach', at=0),
    dict(t='x003_towel', x=700, y=880, ident='towel', at=0),
    ch('ollie', 480, 900, 300, [[0, 'happy'], [a('as the Moon'), 'thinking']], at=a('oceans', -1.0)),
    TIDE([[0, 0], [a('as strongly', 0), 0], [a('the Moon does', 0.3), 1]], at=a('pulls on our oceans', -0.2), sfx=[[a('the Moon does'), 'appear', 3]]),
    tx('As Strong as the Moon\'s Pull', 960, 300, 56, 'aqua', at=a('as strongly', -0.2)),
    cap('C7 our calculation', a('the Moon')),
])

# S39: why tides happen: the near side is pulled harder than the far side, the oceans follow the stretch.
c, a = W('S39')
EC = (720, 560)
scene('S39', [
    CHIP([[0, '3.5 Days']]),
    TIDE(1),
    dict(t='circle', x=EC[0], y=EC[1], r=168, fill='aqua', o=0.7, rot=90, stretch=[[a('stretches', -0.2), 0.0], [a('oceans follow', 0.4), 0.12]], at=a('stretches', -0.4)),
    dict(t='x003_egg', x=EC[0], y=EC[1], r=160, egg=[[a('stretches'), 1], [a('very slightly', 0.4), 1.04]], at=0),
    NS(1620, 560, 36, at=0),
    dict(t='arrow', x=EC[0] + 190, y=EC[1], dx=340, dy=0, color='flamingo', w=14, at=a('pulls harder', -0.2), sfx=[[a('pulls harder'), 'stretch', 2]]),
    tx('Near Side: Pulled Harder', EC[0] + 360, 450, 40, 'flamingo', at=a('pulls harder', -0.2)),
    dict(t='arrow', x=EC[0] - 330, y=EC[1], dx=120, dy=0, color='paper', w=10, at=a('more weakly', -0.2)),
    tx('Far Side: Weaker', EC[0] - 300, 450, 40, 'paper', at=a('more weakly', -0.2)),
    tx('Two High Tides a Day', 960, 950, 56, 'aqua', at=a('two high tides', -0.3)),
    cap('NOAA', a('Tides happen')),
], bg='space')

# S40: halve the distance and the tide gets eight times stronger; the gap closes by 400 km every second.
c, a = W('S40')
scene('S40', [
    CHIP([[0, '3.5 Days']]),
    TIDE(1),
    tx('Distance Matters, Brutally', 960, 120, 62, 'paper', at=0, until=a('Halve', -0.3)),
    dict(t='bar', x=420, y=420, w=900, h=44, f=[[a('Halve', 0), 1], [a('the distance', 0.6), 0.5]], label='Distance', val=[[0, ''], [a('the distance', 0.6), 'Half']], color='paper', at=a('distance in a brutal')),
    dict(t='bar', x=420, y=620, w=900, h=44, f=[[a('eight times', -0.3), 0.1], [a('eight times', 0.8), 0.8]], label='Tidal Pull', val=[[0, '1x'], [a('eight times', 0.6), '8x']], color='flamingo',
         at=a('Halve'), sfx=[[a('eight times'), 'rise', 3]]),
    tx('Half the Distance, 8 Times the Tide', 960, 120, 60, 'lemon', at=a('eight times', -0.2), until=a('gap is closing', -0.3)),
    tx('Closing at 400 km Every Second', 960, 120, 60, 'flamingo', at=a('gap is closing', -0.2)),
    ch('bo', 1640, 960, 320, [[0, 'neutral'], [a('Halve'), 'thinking'], [a('eight times'), 'shocked'], [a('400'), 'worried']], at=a('brutal', -0.5)),
    icon('notebook', 1500, 780, 90, at=a('Halve')),
    cap('NOAA', a('eight times')),
])

# S41: two days out: five times the Moon's tide. Each high tide reaches further; Ollie pulls his towel back.
c, a = W('S41')
L41 = [[0, 0.3], [a('several times'), 0.3], [a('higher than normal'), 0.55], [a('higher again', -0.6), 0.4], [a('every cycle', -0.2), 0.75], [a('every cycle', 1.2), 0.6], [1, 0.9]]
scene('S41', [
    CHIP([[0, '3.5 Days'], [a('Two days', -0.1), '2 Days']]),
    TIDE([[a('five times', -0.3), 1], [a("Moon's", 0.2), 5]], sfx=[[a('five times'), 'tick', 2]]),
    dict(t='x003_beach', x=960, y=780, level=L41, ident='beach', at=0, sfx=[[a('higher again'), 'move', 2]]),
    dict(t='x003_towel', x=[[0, 700], [a('higher than normal', 0.4), 700], [a('higher than normal', 1.6), 520], [a('every cycle', 0.2), 520], [a('every cycle', 1.4), 330]], y=880, ident='towel'),
    ch('ollie', [[0, 480], [a('higher than normal', 0.3), 480], [a('higher than normal', 1.6), 300], [a('every cycle', 0.1), 300], [a('every cycle', 1.4), 150]], 900, 300,
       [[0, 'thinking'], [a('several times'), 'worried'], [a('every cycle'), 'scared']]),
    tx('Higher Every Cycle', 1000, 330, 56, 'aqua', at=a('higher again', -0.3)),
    badge(1000, 400, a('higher again', -0.3)),
    cap('C7 our calculation', a('five times')),
])

# S42: somewhere between two days and one day out, Earth can no longer hold on to the Moon.
c, a = W('S42')
scene('S42', [
    CHIP([[0, '2 Days'], [a('one day out', -0.1), '1-2 Days']]),
    TIDE(5),
    dict(t='x003_moonorbit', x=720, y=580, R=240, r=100, pull=[[a("can't hold", -0.3), 0], [a('own Moon', 0.8), 1]], snap=0, ident='moonorbit', at=0),
    NS(1640, 580, 40, at=0),
    tx('We Lose the Moon', 960, 120, 76, 'paper', at=a('lose the Moon', -0.3), sfx=[[a("can't hold"), 'stretch', 3]]),
    badge(960, 960, a('between two days')),
    cap('C8 our calculation', a('between two days')),
], bg='space')

# S43: the Moon may be flung away, swallowed, or sent into Earth. Tess waves goodbye.
c, a = W('S43')
scene('S43', [
    CHIP([[0, '1-2 Days']]),
    TIDE(5),
    dict(t='x003_moonorbit', x=720, y=580, R=240, r=100, pull=1, snap=[[a('It depends'), 0], [1, 1]], ident='moonorbit'),
    NS(1640, 580, 40),
    dict(t='chips', x=960, y=330, items=['Flung Into Space', 'Swallowed', 'Crashes Into Earth'], colors=['aqua', 'flamingo', 'tangerine'], gap=480, size=40,
         on=[[a('flung off', -0.1), 0], [a('flung off', 0.3), 1], [a('swallowed', 0.3), 2], [a('crashing', 0.3), 3]], at=a('flung off', -0.1)),
    tx('It Depends Where the Moon Is', 960, 960, 50, 'paper', at=a('It depends', -0.2)),
    ch('tess', 1660, 960, 280, [[0, 'worried'], [a('It depends'), 'sad']], at=a('swallowed', -0.6), pose=[[0, None], [a('It depends', 0.6), 'wave']]),
], bg='space')

# ================================================================ 7. The Last Day
# S44: eight hours out. The tide meter shoots past 600. Bo drops his notebook.
c, a = W('S44')
scene('S44', [
    CHIP([[0, '1-2 Days'], [a('Eight hours', -0.1), '8 Hours']], at=0),
    TIDE([[0, 5], [a('six hundred', -0.3), 5], [a('six hundred', 0.8), 640]], x=[[0, 1720], [a('Its tidal pull', -0.4), 1720], [a('Its tidal pull', 0.3), 960]],
         y=[[0, 170], [a('Its tidal pull', -0.4), 170], [a('Its tidal pull', 0.3), 480]], at=0, sfx=[[a('six hundred'), 'rise', 4]]),
    tx('A Tenth of the Earth to Sun Distance', 960, 300, 50, 'paper', at=a('a tenth', -0.3), until=a('Its tidal pull', -0.4)),
    badge(960, 380, a('a tenth'), until=a('Its tidal pull', -0.4)),
    tx('Over 600 Times the Moon\'s Pull', 960, 640, 56, 'flamingo', at=a('six hundred', -0.2)),
    tx('Not Just Water Anymore', 960, 780, 56, 'lemon', at=a('no longer', -0.3)),
    ch('bo', 1640, 960, 320, [[0, 'worried'], [a('six hundred'), 'shocked']], at=a('Eight hours', 0.3)),
    icon('notebook', 1500, [[0, 780], [a('six hundred', 0.2), 780], [a('six hundred', 0.8), 960]], 90, rot=[[a('six hundred', 0.2), 0], [a('six hundred', 0.8), 70]], at=a('Eight hours', 0.5)),
    cap('C7 our calculation', a('six hundred')),
])

# S45: even solid ground rises and falls a little with the Moon; six hundred times that and the rock flexes.
c, a = W('S45')
scene('S45', [
    CHIP([[0, '8 Hours']]),
    TIDE(640),
    dict(t='x003_ground', x=960, y=640, w=1700, flex=[[a('rises and falls', -0.2), 0], [a('rises and falls', 0.6), 0.06], [a('Multiply', -0.2), 0.06], [a('flex', 0.4), 1]], ident='ground', at=0),
    tx('Solid Ground Rises and Falls', 960, 330, 56, 'paper', at=a('solid ground', -0.3), until=a("You've never", -0.2)),
    tx('Only Instruments Notice', 960, 330, 56, 'paper', at=a('Only instruments', -0.3), until=a('Multiply', -0.3)),
    tx('Times 600: the Rock Flexes', 960, 330, 60, 'flamingo', at=a('Multiply', -0.2), sfx=[[a('flex'), 'rumble', 4]]),
    tx('Not to Scale', 1700, 1000, 30, 'paper', at=a('rises and falls')),
    cap('NOAA', a('solid ground')),
])

# S46: very likely earthquakes and eruptions around the planet. Ollie and Tess peek up, shaking.
c, a = W('S46')
scene('S46', [
    CHIP([[0, '8 Hours']]),
    TIDE(640),
    dict(t='x003_ground', x=960, y=640, w=1700, flex=1, crack=[[a('earthquakes', -0.2), 0], [a('volcanic', -0.2), 1]], puff=[[a('volcanic', -0.1), 0], [a('eruptions', 0.8), 1]], ident='ground',
         sfx=[[a('earthquakes'), 'rumble', 4], [a('volcanic'), 'big', 3]]),
    tx('Nobody Can Say Exactly', 960, 330, 56, 'paper', at=0, until=a('very likely', -0.2)),
    tx('Earthquakes and Eruptions', 960, 330, 60, 'flamingo', at=a('earthquakes', -0.3)),
    badge(960, 400, a('very likely')),
    tx('Life on the Surface in Serious Trouble', 960, 460, 46, 'paper', at=a('serious trouble', -0.4)),
    ch('ollie', 220, 1060, 240, [[0, 'worried'], [a('earthquakes'), 'scared']], at=a('very likely', -0.2), entrance='peek', motion=[[0, 'idle'], [a('earthquakes'), 'shake'], [a('eruptions', 1.0), 'idle']]),
    ch('tess', 1700, 1060, 240, [[0, 'worried'], [a('volcanic'), 'scared']], at=a('very likely'), entrance='peek', motion=[[0, 'idle'], [a('earthquakes'), 'shake'], [a('eruptions', 1.0), 'idle']]),
])

# S47: you still can't see it. In Stella's telescope, stars around an empty point smear into little arcs.
c, a = W('S47')
scene('S47', [
    CHIP([[0, '8 Hours']]),
    TIDE(640),
    dict(t='x003_lens', x=800, y=560, R=360, mask='scope', k=[[a('smearing', -0.6), 0.3], [a('little arcs', 0.6), 1]], at=0, enter='fade', sfx=[[a('smearing'), 'reveal', 3]]),
    tx('Still Invisible', 800, 120, 70, 'paper', at=0, until=a('What you', -0.3)),
    tx('Stars Smear Into Little Arcs', 800, 120, 64, 'lemon', at=a('smearing', -0.3)),
    ch('stella', 1560, 960, 320, [[0, 'thinking'], [a('too dark'), 'worried'], [a('little arcs'), 'amazed']], at=a('telescope', -0.6)),
    icon('telescope', 1420, 780, 110, at=a('telescope', -0.6)),
    cap('C5 our calculation', a('little arcs')),
], bg='space')

# S48: just over an hour out. Earth stretches into an egg. The cast moves into the safe studio to watch.
c, a = W('S48')
scene('S48', [
    CHIP([[0, '8 Hours'], [a('hour out', -0.4), '1 Hour']]),
    TIDE([[a('tens of thousands', -0.3), 640], [a('tens of thousands', 1.0), 38000]], sfx=[[a('tens of thousands'), 'rise', 3]]),
    dict(t='x003_egg', x=640, y=520, r=170, egg=[[a('stretches', -0.2), 1], [a('into an egg', 0.6), 1.55]], at=0),
    NS(1360, 430, 40, at=a('ten times', -0.5)),
    tx('10 x the Moon\'s Distance', 1300, 330, 44, 'paper', at=a('ten times', -0.2), until=a('tens of thousands', -0.2)),
    tx('Tens of Thousands x the Moon', 1000, 330, 50, 'flamingo', at=a('tens of thousands', -0.2), until=a('near side', -0.3)),
    tx('Earth Stretches Into an Egg', 760, 120, 66, 'lemon', at=a('into an egg', -0.4)),
    STUDIO(at=a('near side', -0.4)),
    *studio_cast({'ollie': 'worried', 'tess': 'worried', 'bo': 'worried', 'stella': 'worried'}, at=a('near side', 0.2)),
    cap('C7 our calculation', a('tens of thousands')),
], bg='space')

# ================================================================ 8. Zero Hour
STUD = lambda exprs, poses=None: [STUDIO(at=0)] + studio_cast(exprs, 0, poses)
# S49: every planet has a danger zone around a heavy object: the Roche limit.
c, a = W('S49')
NSP = (700, 600)
scene('S49', [
    CHIP([[0, '1 Hour']], at=0),
    NS(*NSP, 60, at=0),
    dict(t='ring', x=NSP[0], y=NSP[1], r=[[a('danger zone', -0.3), 80], [a('heavy object'), 320]], n=40, color='flamingo', pulse=[[a('beats'), 0], [a('beats', 1.0), 1]], at=a('danger zone', -0.3)),
    dict(t='globe', x=1180, y=330, r=90, at=a('Every planet')),
    tx('A Danger Zone', 760, 120, 70, 'flamingo', at=a('danger zone', -0.3), until=a('stretching force', -0.3)),
    tx('Inside: Stretching Beats Gravity', 760, 120, 60, 'paper', at=a('stretching force', -0.3), until=a('Roche limit', -0.4)),
    tx('The Roche Limit', 760, 120, 84, 'lemon', at=a('Roche limit', -0.3), sfx=[[a('Roche limit'), 'reveal', 3]]),
    *STUD({'ollie': 'worried', 'tess': 'worried', 'bo': [[0, 'worried'], [a('Roche'), 'thinking']], 'stella': 'thinking'}),
    cap('Roche limit (textbook formula)', a('Roche limit')),
], bg='space')

# S50: for Earth: 600,000 to 1.2 million km. It depends on how stiff or runny a planet behaves.
c, a = W('S50')
scene('S50', [
    CHIP([[0, '1 Hour']]),
    NS(*NSP, 60),
    dict(t='ring', x=NSP[0], y=NSP[1], r=320, n=40, color='flamingo', until=a('600,000', 0.4)),
    dict(t='x003_band', x=NSP[0], y=NSP[1], r0=240, r1=[[a('600,000', -0.2), 240], [a('1.2 million'), 400]], k=[[a('600,000', -0.3), 0], [a('600,000', 0.4), 1]], ident='band', at=a('600,000', -0.3)),
    dict(t='globe', x=1180, y=330, r=90),
    tx('600,000 to 1.2 Million km', 760, 120, 64, 'lemon', at=a('600,000', -0.3), until=a('one and a half', -0.3)),
    tx('1.5 to 3 Times the Moon\'s Distance', 760, 120, 58, 'paper', at=a('one and a half', -0.2), until=a('stiff', -0.6)),
    badge(760, 190, a('600,000')),
    dict(t='circle', x=170, y=500, r=50, fill='flamingo', at=a('stiff', -0.3)),
    tx('Stiff', 170, 590, 42, 'flamingo', at=a('stiff', -0.3)),
    dict(t='circle', x=170, y=760, r=46, fill='cobalt', at=a('runny', -0.3), stretch=[[a('runny'), 0], [a('runny', 0.8), 0.25]]),
    tx('Runny', 170, 860, 42, 'cobalt', at=a('runny', -0.3)),
    tx('How Does a Planet Behave?', 760, 120, 58, 'paper', at=a('stiff', -0.5)),
    *STUD({'ollie': 'worried', 'tess': 'worried', 'bo': 'thinking', 'stella': 'thinking'}, {'bo': [[0, None], [a('600,000'), 'point'], [a('one and a half', 1.0), None]]}),
    cap('C9 our calculation', a('600,000')),
], bg='space')

# S51: Earth crosses the line. Zero hour.
c, a = W('S51')
scene('S51', [
    CHIP([[0, '1 Hour'], [a('Zero hour', -0.1), 'Zero Hour']], sfx=[[a('Zero hour'), 'card', 4]]),
    NS(*NSP, 60),
    dict(t='x003_band', x=NSP[0], y=NSP[1], r0=240, r1=400, k=1, glow=[[a('crosses'), 0], [a('the line', 0.4), 1]], ident='band'),
    dict(t='globe', x=[[0, 1180], [a('crosses', 0.1), 1180], [a('the line', 0.8), 1040]], y=[[0, 330], [a('crosses', 0.1), 330], [a('the line', 0.8), 420]], r=90),
    tx('Zero Hour', 760, 120, 96, 'flamingo', at=a('Zero hour', -0.2)),
    *STUD({'ollie': 'scared', 'tess': 'scared', 'bo': 'shocked', 'stella': 'shocked'}),
], bg='space')

# S52: the myth is a crash. Really, Earth comes apart like chewing gum, into a long glowing stream.
c, a = W('S52')
scene('S52', [
    CHIP([[0, 'Zero Hour']]),
    NS(*NSP, 60),
    dict(t='x003_band', x=NSP[0], y=NSP[1], r0=240, r1=400, k=1, glow=1, ident='band'),
    dict(t='globe', x=1040, y=420, r=90, until=a('chewing gum', 0.2)),
    icon('rock', 1200, 210, 100, at=a('giant crash', -0.4), until=a('chewing gum', -0.4)),
    dict(t='arrow', x=1180, y=270, dx=-70, dy=70, color='paper', w=8, at=a('giant crash'), until=a('chewing gum', -0.4)),
    dict(stamp('Myth', 1150, 230, at=a("That's the myth", 0.2), size=110), until=a('chewing gum', -0.1)),
    dict(t='x003_stream', x=1040, y=420, r=90, dx=-340, dy=180, k=[[a('chewing gum', -0.1), 0], [a('chewing gum', 1.6), 0.1], [a('long, glowing stream', 0.8), 0.14]], ident='stream',
         at=a('chewing gum', -0.1), sfx=[[a('chewing gum'), 'stretch', 4]]),
    tx('Not a Crash', 760, 120, 72, 'paper', at=a("doesn't happen", -0.2), until=a('chewing gum', -0.3)),
    tx('Pulled Apart Like Chewing Gum', 760, 120, 64, 'lemon', at=a('chewing gum', -0.3)),
    *STUD({'ollie': [[0, 'worried'], [a('chewing gum'), 'shocked']], 'tess': [[0, 'worried'], [a('chewing gum'), 'scared']], 'bo': [[0, 'thinking'], [a('chewing gum'), 'shocked']],
           'stella': [[0, 'thinking'], [a('glowing stream'), 'amazed']]}),
], bg='space')

# S53: the layers peel off in order: oceans, crust, rock, iron core. A quarter to half an hour.
c, a = W('S53')
scene('S53', [
    CHIP([[0, 'Zero Hour']]),
    NS(*NSP, 60),
    dict(t='x003_band', x=NSP[0], y=NSP[1], r0=240, r1=400, k=1, glow=1, ident='band'),
    dict(t='x003_stream', x=1040, y=420, r=90, dx=-340, dy=180, ident='stream',
         k=[[0, 0.14], [a('Then the crust', -0.1), 0.14], [a('Then the crust', 0.8), 0.3], [a('rock below', 0.6), 0.47], [a('iron core', 0.6), 0.64], [1, 0.8]]),
    dict(t='chips', x=1300, y=200, vertical=True, gap=80, size=38, items=['Oceans', 'Crust', 'Rock', 'Iron Core'], colors=['cobalt', 'tangerine', 'flamingo', 'lemon'],
         on=[[a('oceans', -0.2), 0], [a('oceans', 0.3), 1], [a('crust', 0.3), 2], [a('rock below', 0.3), 3], [a('iron core', 0.3), 4]], at=a('oceans', -0.2)),
    tx('15 to 30 Minutes', 760, 120, 72, 'lemon', at=a('quarter of an hour', -0.4)),
    badge(760, 190, a('quarter of an hour')),
    *STUD({'ollie': 'shocked', 'tess': 'scared', 'bo': [[0, 'shocked'], [a('In our scenario'), 'thinking']], 'stella': 'amazed'}),
    cap('C10 our calculation', a('quarter of an hour')),
], bg='space')

# S54: the stream pours onto the neutron star at more than half the speed of light.
c, a = W('S54')
scene('S54', [
    CHIP([[0, 'Zero Hour']]),
    NS(*NSP, 60),
    dict(t='x003_band', x=NSP[0], y=NSP[1], r0=240, r1=400, k=1, glow=1, ident='band'),
    dict(t='x003_stream', x=1040, y=420, r=90, dx=-340, dy=180, ident='stream', k=[[0, 0.8], [a('pours onto', 1.2), 1]]),
    dict(t='burst', x=NSP[0], y=NSP[1], r=300, color='lemon', k=[[a('hits', -0.2), 0], [a('hits', 1.0), 1]], at=a('hits', -0.3), sfx=[[a('hits'), 'impact', 4]]),
    tx('More Than Half the Speed of Light', 760, 120, 60, 'lemon', at=a('half the speed', -0.4)),
    *STUD({'ollie': 'shocked', 'tess': 'scared', 'bo': 'shocked', 'stella': 'amazed'}),
    cap('Ohio State University (Ryden); C11', a('half the speed')),
], bg='space')

# S55: we worked out the energy: almost ten to the power of forty-one joules. A one with forty-one zeros.
c, a = W('S55')
ZEROS = '1' + '0' * 41
scene('S55', [
    CHIP([[0, 'Zero Hour']]),
    NS(*NSP, 60),
    dict(t='digital', x=760, y=340, w=520, h=110, size=60, fmt='int', v=[[a('worked out', 0.3), 0], [a('forty-one', -0.6), 9_999_999]], color='lemon', label="Bo's Calculator",
         at=a('worked out'), until=a('forty-one', -0.4)),
    stamp('Error', 760, 340, at=a('forty-one', -0.4), size=100, color='red'),
    tx('About 10⁴¹ Joules', 700, 790, 80, 'lemon', at=a('ten to the power', -0.2), sfx=[[a('forty-one'), 'big', 3]]),
    badge(700, 880, a('ten to the power')),
    tx(ZEROS, [[a('a one followed', -0.2), 2400], [1, -900]], 150, 64, 'paper', at=a('a one followed', -0.2)),
    *STUD({'ollie': 'amazed', 'tess': 'shocked', 'bo': [[0, 'thinking'], [a('forty-one', -0.4), 'confused']], 'stella': 'amazed'}),
    cap('C11 our calculation', a('worked out')),
], bg='space')

# S56: the dinosaur asteroid against Earth falling onto a neutron star, on a log bar chart.
c, a = W('S56')
scene('S56', [
    tx('Energy (Each Step = 10 Times More)', 960, 120, 52, 'paper', at=0),
    dict(t='bar', x=300, y=420, w=1100, h=56, f=[[a('dinosaurs', -0.3), 0], [a('dinosaurs', 0.6), 0.16]], label='Dinosaur Asteroid', val=[[0, ''], [a('twenty-three', 0), '10²³ to 10²⁴ J']],
         color='tangerine', at=a('asteroid', -0.3)),
    dict(t='bar', x=300, y=640, w=1100, h=56, f=[[a('Earth falling', 0), 0.16], [a('billion times more', 0.4), 0.98], [a('ten times more', 0.4), 1]], label='Earth Onto a Neutron Star',
         val=[[0, ''], [a('billion times more'), 'About 10⁴¹ J']], more=True, color='flamingo', at=a('Earth falling', -0.3), sfx=[[a('hundred million billion'), 'rise', 4]]),
    tx('100 Million Billion Times More', 960, 840, 60, 'lemon', at=a('hundred million billion', -0.2)),
    tx('Maybe 10 Times More Than That', 960, 920, 44, 'paper', at=a('possibly ten times', -0.2)),
    badge(1560, 640, a('billion times more')),
    *STUD({'ollie': 'amazed', 'tess': 'shocked', 'bo': 'thinking', 'stella': 'amazed'}),
    cap('Pope et al. 1997 via Wikipedia; C11', a('dinosaurs')),
])

# S57: as much energy as the Sun gives out in about seven million years; mostly X-rays and gamma rays;
# from another star system, a sudden flash from a dark spot.
c, a = W('S57')
scene('S57', [
    dict(t='sun', x=760, y=520, r=[[0, 150], [a('X-rays', -0.4), 150], [a('X-rays', 0.6), 0]], at=0, until=a('X-rays', 0.6)),
    counter(0, 7_000_000, 760, 800, suffix=' Years', size=80, at=a('seven million', -0.4), secs=1.6),
    tx('The Sun\'s Output For...', 760, 120, 60, 'paper', at=a('Sun gives out', -0.4), until=a('X-rays', -0.3)),
    badge(760, 880, a('seven million')),
    tx('Mostly X-Rays and Gamma Rays', 760, 120, 60, 'cobalt', at=a('X-rays', -0.3), until=a('another star system', -0.3)),
    dict(t='circle', x=1240, y=480, r=8, fill='deep', stroke='paper', w=2, at=a('another star', -0.4)),
    dict(t='burst', x=1240, y=480, r=420, color='paper', k=[[a('sudden flash', -0.1), 0], [a('sudden flash', 1.6), 1]], at=a('sudden flash', -0.2), sfx=[[a('sudden flash'), 'big', 4]]),
    dict(t='circle', x=300, y=860, r=46, fill='grape', at=a('another star system', -0.2)),
    dict(t='circle', x=420, y=780, r=20, fill='cobalt', at=a('another star system')),
    tx('A Sudden Flash From a Dark Spot', 760, 120, 58, 'lemon', at=a('sudden flash', -0.2)),
    *STUD({'ollie': 'amazed', 'tess': [[0, 'shocked'], [a('sudden flash'), 'scared']], 'bo': 'amazed', 'stella': [[0, 'thinking'], [a('sudden flash'), 'amazed']]}),
    cap('NASA Sun Fact Sheet; C11 our calculation', a('seven million')),
], bg='space')

# S58: the neutron star barely notices: two millionths heavier. Earth at its density: a ball 300 m across.
c, a = W('S58')
scene('S58', [
    NS(560, 460, [[0, 120], [a('Squeeze'), 120], [a('Squeeze', 1.0), 70]], at=0),
    tx('It Barely Notices', 960, 120, 72, 'paper', at=a('barely', -0.3), until=a('Squeeze', -0.3)),
    tx('+0.0002% Heavier', 560, 660, 56, 'lemon', at=a('two millionths', -0.2), until=a('Squeeze', -0.3)),
    badge(560, 740, a('two millionths'), until=a('Squeeze', -0.3)),
    dict(t='x003_pitches', x=1160, y=640, pw=230, at=a('football pitches', -0.6)),
    dict(t='globe', x=[[a('Squeeze', -0.2), 1160], [a('300 metres'), 1160], [a('300 metres', 1.0), 1250]], y=[[a('Squeeze', -0.2), 560], [a('300 metres', 1.0), 430]],
         r=[[a('Squeeze', -0.2), 220], [a('every city'), 220], [a('300 metres', -0.4), 22]], at=a('Squeeze', -0.4), enter='fade', sfx=[[a('every city', 0.2), 'stretch', 3]]),
    tx('A Ball About 300 m Across', 960, 120, 66, 'lemon', at=a('300 metres', -0.2)),
    tx('About 3 Football Pitches', 1160, 860, 46, 'paper', at=a('football pitches', -0.4)),
    badge(1160, 930, a('300 metres')),
    ch('reggie', 1640, 960, 300, [[0, 'neutral'], [a('Squeeze'), 'thinking'], [a('300 metres'), 'amazed']], at=a('Squeeze', -0.3)),
    cap('C12, C13 our calculations', a('two millionths')),
], bg='space')

# ================================================================ 9. It Doesn't Even Need to Hit
# S59: perfect aim was the worst case. It wouldn't need it.
c, a = W('S59')
NSPATH = [[0, (900, -440)], [a('perfect aim', 0.2), (520, -220)], [a("wouldn't need"), (360, -80)], [1, (120, 160)]]
scene('S59', [
    dict(t='x003_system', x=960, y=560, k=150, ident='sys3', nsx=[[f, p[0]] for f, p in NSPATH], nsy=[[f, p[1]] for f, p in NSPATH], at=0),
    tx('Perfect Aim: the Worst Case', 960, 120, 64, 'paper', at=a('worst case', -0.4), until=a("wouldn't need", -0.3)),
    tx('It Wouldn\'t Need Perfect Aim', 960, 120, 64, 'flamingo', at=a("wouldn't need", -0.2)),
], bg='space')

# S60: a near miss can still bend our orbit: closer, further, or out. Too hot or too cold.
c, a = W('S60')
scene('S60', [
    dict(t='sun', x=760, y=560, r=60, at=0),
    dict(t='circle', x=760, y=560, r=220, stroke='aqua', w=4, dashed=True, at=0, opacity=[[a('Closer to the Sun', -0.3), 1], [a('Closer to the Sun', 0.6), 0.3]]),
    dict(t='globe', x=980, y=560, r=26, at=0),
    tx('Remember: 5 Days Out', 960, 120, 60, 'paper', at=0, until=a('missed us', -0.4)),
    NS([[a('missed us', -0.6), 1950], [a('could still bend', 0.4), 1250], [a('Closer', -0.4), 520]], [[a('missed us', -0.6), 300], [a('could still bend', 0.4), 230], [a('Closer', -0.4), -120]], 30,
       at=a('missed us', -0.6), sfx=[[a('missed us'), 'glide_down', 2]]),
    dict(t='circle', x=760, y=560, r=220, stroke='aqua', w=3, o=0.6, at=a('bend our orbit', -0.3), until=a('Closer', -0.3),
         stretch=[[a('bend our orbit', -0.3), 0], [a('bend our orbit', 0.6), 0.12]], rot=40),
    tx('A Near Miss Still Bends Our Orbit', 960, 120, 60, 'paper', at=a('missed us', -0.4), until=a('Closer to the Sun', -0.4)),
    dict(t='circle', x=760, y=560, r=130, stroke='red', w=4, dashed=True, at=a('Closer', -0.2)),
    tx('Closer', 760, 400, 40, 'red', at=a('Closer', -0.2)),
    dict(t='circle', x=760, y=560, r=360, stroke='cobalt', w=4, dashed=True, at=a('further away', -0.2)),
    tx('Further', 760, 170, 40, 'cobalt', at=a('further away', -0.2)),
    dict(t='arrow', x=1000, y=520, dx=520, dy=-260, color='paper', w=8, at=a('out of the Solar System', -0.2)),
    tx('Out', 1460, 230, 40, 'paper', at=a('out of the Solar System', -0.2)),
    dict(t='x003_thermo', x=1500, y=700, level=[[a('too hot', -0.3), 0], [a('too hot', 0.4), 1], [a('too cold', -0.2), 1], [a('too cold', 0.6), -1]], at=a('big enough', -0.2)),
    tx('Too Hot or Too Cold', 1500, 930, 44, 'paper', at=a('too hot', -0.2)),
    tx('We Might Survive the Fly-By, Not the New Orbit', 960, 120, 52, 'lemon', at=a('We might survive', -0.2)),
    ch('ollie', 1760, 960, 280, [[0, 'neutral'], [a('too hot'), 'worried'], [a('too cold'), 'scared']], at=a('big enough', -0.5)),
    cap('C6 our calculation', a('missed us')),
], bg='space')

# S61: a young magnetar can hurt us from much further: SGR 1806-20, 27 December 2004, halfway across the galaxy.
c, a = W('S61')
GAL = (960, 560)
SGR = (1240, 470)
SUN = (680, 650)
scene('S61', [
    dict(t='galaxy', x=GAL[0], y=GAL[1], r=480, flat=0.5, speed=2, ident='gal'),
    tx('From Much Further Away', 960, 120, 64, 'paper', at=0, until=a('27th', -0.3)),
    dict(t='circle', x=SUN[0], y=SUN[1], r=10, fill='lemon', at=a('much further')),
    tx('Us', SUN[0], SUN[1] + 50, 36, 'lemon', at=a('much further')),
    NS(SGR[0], SGR[1], 20, field=0.8, at=a('magnetar', -0.3)),
    dict(t='ring', x=SGR[0], y=SGR[1], r=50, n=14, color='flamingo', pulse=[[a('giant flare'), 0], [a('giant flare', 0.6), 1]], at=a('SGR')),
    tx('SGR 1806-20', SGR[0], SGR[1] - 90, 48, 'flamingo', at=a('SGR', -0.2)),
    tx('27 December 2004', 960, 120, 72, 'lemon', at=a('27th', -0.2)),
    dict(t='burst', x=SGR[0], y=SGR[1], r=180, color='flamingo', k=[[a('giant flare', -0.1), 0], [a('giant flare', 1.0), 1]], at=a('giant flare', -0.2), sfx=[[a('giant flare'), 'zap', 4]]),
    dict(t='line', x=SUN[0], y=SUN[1], dx=SGR[0] - SUN[0], dy=SGR[1] - SUN[1], dashed=True, color='paper', w=4, at=a('50,000', -0.3), secs=1.0),
    tx('50,000 Light-Years Away', 960, 960, 54, 'paper', at=a('50,000', -0.3)),
    cap('Harvard-Smithsonian CfA', a('SGR')),
], bg='space')

# S62: in a fraction of a second, more energy than the Sun in 150,000 years; brighter than the full Moon in gamma rays;
# it even disturbed Earth's upper atmosphere. Stella's telescope rattles.
c, a = W('S62')
scene('S62', [
    dict(t='galaxy', x=GAL[0], y=GAL[1], r=480, flat=0.5, speed=2, ident='gal', o=[[0, 1], [a('outshone'), 1], [a('upper atmosphere', -0.6), 0.25]]),
    NS(SGR[0], SGR[1], 20, field=0.8),
    counter(0, 150_000, 960, 120, suffix=' Years of Sunshine', size=66, at=a('150,000', -0.3), secs=1.4),
    tx('Released in a Fraction of a Second', 960, 210, 44, 'paper', at=a('fraction', -0.2)),
    icon('moon', 1500, 800, 90, at=a('full Moon', -0.6)),
    dict(t='burst', x=1650, y=800, r=110, color='paper', k=[[a('outshone', 0), 0], [a('outshone', 1.0), 1]], at=a('outshone', -0.1)),
    tx('Brighter Than the Full Moon (Gamma Rays)', 1240, 940, 40, 'paper', at=a('outshone', -0.2), until=a('upper atmosphere', -0.6)),
    dict(t='flyer', kind='wave', x=SUN[0], y=SUN[1], s=90, color='flamingo', pts=[(SGR[0] - SUN[0], SGR[1] - SUN[1]), (300, -100), (150, -50), (0, 0)],
         f=[[a('even from that far', -0.4), 0], [a('disturbed', 0.2), 1]], fadeEnd=True, at=a('even from that far', -0.4)),
    dict(t='globe', x=SUN[0], y=SUN[1], r=[[a('upper atmosphere', -0.8), 10], [a('upper atmosphere', 0.4), 110]], at=a('upper atmosphere', -0.8)),
    dict(t='circle', x=SUN[0], y=SUN[1], r=[[a('upper atmosphere', -0.2), 112], [a('upper atmosphere', 0.4), 128]], stroke='aqua', w=6, at=a('upper atmosphere', -0.2),
         motion=[[0, 'shake'], [a('upper atmosphere', 1.6), 'none']]),
    tx("Earth's Upper Atmosphere Disturbed", 960, 960, 46, 'aqua', at=a('upper atmosphere', -0.2)),
    ch('stella', 1660, 960, 280, [[0, 'neutral'], [a('150,000'), 'shocked'], [a('disturbed'), 'scared']], at=a('fraction', -0.4)),
    cap('NASA Swift; Harvard-Smithsonian CfA', a('150,000')),
], bg='space')

# S63: within ten light-years, a flare like that could destroy much of the ozone layer. None is known that close.
c, a = W('S63')
scene('S63', [
    dict(t='globe', x=560, y=560, r=150, at=0),
    dict(t='circle', x=560, y=560, r=172, stroke='aqua', w=10, o=0.8, at=a('ozone', -0.4), opacity=[[a('ozone', 0.4), 1], [a('harmful rays'), 0.25], [a('good news'), 0.25], [a('no known'), 1]]),
    tx('The Ozone Layer', 560, 820, 50, 'aqua', at=a('ozone', -0.3)),
    tx('A Flare Within 10 Light-Years?', 960, 120, 64, 'paper', at=a('ten light-years', -0.4), until=a('good news', -0.3)),
    dict(t='circle', x=1340, y=560, r=12, fill='lemon', at=a('ten light-years', -0.4)),
    dict(t='ring', x=1340, y=560, r=240, n=36, color='aqua', at=a('ten light-years', -0.3)),
    tx('10 Light-Years', 1340, 290, 40, 'aqua', at=a('ten light-years')),
    tx('No Known Magnetar This Close', 960, 120, 64, 'aqua', at=a('no known', -0.3), sfx=[[a('no known'), 'reveal', 3]]),
    ch('tess', 1700, 960, 280, [[0, 'worried'], [a('good news'), 'happy']], at=a('ozone')),
    cap('Harvard-Smithsonian CfA', a('ozone')),
], bg='space')

# ================================================================ 10. The Gold Connection
# S64: neutron stars are dangerous and invisible. But here's the twist: gold. Kiki holds up her ring.
c, a = W('S64')
scene('S64', [
    NS(480, 520, 100, at=0),
    dict(t='warn', x=480, y=300, s=90, at=a('most dangerous', -0.3)),
    tx('Dangerous and Invisible', 960, 120, 66, 'paper', at=a('most dangerous', -0.3), until=a('twist', -0.3)),
    tx('The Twist', 960, 120, 84, 'lemon', at=a('twist', -0.2)),
    dict(t='x003_goldring', x=1200, y=560, s=200, at=a('made of gold', -0.6), sfx=[[a('gold'), 'reveal', 3]]),
    tx('Gold?', 1200, 400, 60, 'lemon', at=a('gold', -0.2)),
    ch('kiki', 1660, 960, 330, [[0, 'happy'], [a('twist'), 'excited'], [a('gold'), 'love']], at=a('twist', -0.6), pose=[[0, None], [a('gold', -0.2), 'armsUp']]),
])

# S65: 17 August 2017: a gravitational wave from two neutron stars crashing 130 million light-years away.
c, a = W('S65')
scene('S65', [
    tx('17 August 2017', 960, 120, 72, 'lemon', at=a('17th', -0.3)),
    dict(t='chirp', x=960, y=900, w=900, h=120, k=[[a('detectors', -0.2), 0], [a('gravitational wave', 0.6), 1]], color='aqua', at=a('detectors', -0.3)),
    tx('A Gravitational Wave', 960, 220, 50, 'aqua', at=a('gravitational wave', -0.3)),
    dict(t='x003_pair', x=960, y=540, d=280, r=34, k=[[a('two neutron stars', -0.3), 0], [a('crashing together', 0.2), 1]], flash=[[a('crashing together', 0.2), 0], [1, 1]],
         at=a('detectors'), sfx=[[a('crashing together', 0.2), 'big', 4]]),
    dict(t='ripple', x=960, y=540, at=a('shiver', -0.2)),
    tx('130 Million Light-Years Away', 960, 760, 46, 'paper', at=a('130 million', -0.2)),
    cap('NASA SVS (GW170817)', a('17th')),
], bg='space')

# S66: telescopes turned to look; the glowing cloud was making heavy elements: hundreds of Earth masses of gold and platinum.
c, a = W('S66')
scene('S66', [
    dict(t='x003_cloud', x=960, y=540, n=12, k=[[a('heavy elements', -0.6), 0], [a('gold and platinum', 0.6), 1]], at=0, sfx=[[a('gold and platinum'), 'reveal', 3]]),
    icon('telescope', 220, 820, 120, at=a('Telescopes', -0.2)),
    icon('telescope', 1700, 820, 120, at=a('turned to look', -0.4)),
    icon('radio', 1700, 300, 110, at=a('turned to look', -0.2)),
    tx('Heavy Elements Being Made', 960, 120, 62, 'paper', at=a('heavy elements', -0.4), until=a('NASA says', -0.2)),
    tx('Hundreds of Earth Masses of Gold and Platinum', 960, 120, 54, 'lemon', at=a('hundreds of Earth', -0.3)),
    cap('NASA SVS (GW170817)', a('NASA says')),
], bg='space')

# S67: one of the main ways the universe makes heavy elements (still debated). Maybe the gold in your ring.
c, a = W('S67')
scene('S67', [
    dict(t='x003_goldring', x=900, y=520, s=[[0, 200], [a('quite possible', -0.2), 200], [a('ring near you'), 320]], at=0),
    tx('A Main Source of Heavy Elements?', 960, 120, 60, 'paper', at=0, until=a('still debating', -0.4)),
    dict(t='chips', x=900, y=120, items=['Neutron Star Crashes', 'Other Exploding Stars'], colors=['lemon', 'tangerine'], gap=620, size=42,
         on=[[a('from neutron stars', -0.4), 0], [a('from neutron stars', 0.4), 1], [a('other exploding', 0.4), 2]], at=a('still debating', -0.4), until=a('But it', -0.2)),
    badge(900, 220, a('still debating'), s='still debated'),
    dict(t='sign', x=1430, y=980, s='Maybe', color='grape', w=240, h=100, pole=160, at=a('still debating', 0.4)),
    ch('bo', 1640, 960, 280, [[0, 'neutral'], [a('still debating'), 'thinking']], at=a('Scientists', -0.4)),
    ch('kiki', 300, 960, 320, [[0, 'happy'], [a('ring near you'), 'amazed'], [a('before Earth'), 'love']]),
    tx('Made Before Earth Existed', 900, 120, 62, 'lemon', at=a('long before', -0.4)),
    cap('US Department of Energy', a('Scientists')),
])

# S68: the same objects that could tear the planet apart may have helped to build it.
c, a = W('S68')
scene('S68', [
    dict(t='globe', x=960, y=560, r=200, at=0),
    dict(t='x003_goldring', x=1240, y=760, s=110, at=a('helped', -0.4), sfx=[[a('helped'), 'reveal', 2]]),
    tx('Tear It Apart, or Help Build It', 960, 120, 66, 'lemon', at=a('tear', -0.4)),
    ch('kiki', 300, 960, 320, [[0, 'love'], [a('helped'), 'happy']]),
    ch('bo', 1640, 960, 280, [[0, 'thinking'], [a('helped'), 'happy']]),
], bg='space')

# ================================================================ 11. Outro
# S69: the recap rewinds the countdown: orbit, Moon, oceans, planet. No neutron star is heading our way.
c, a = W('S69')
scene('S69', [
    tx('What If a Neutron Star Came for Earth?', 960, 120, 60, 'paper', at=0, until=a('Long before', -0.3)),
    dict(t='chips', x=960, y=330, items=['Our Orbit', 'Our Moon', 'Our Oceans', 'The Planet'], colors=['aqua', 'paper', 'cobalt', 'flamingo'], gap=380, size=42,
         on=[[a('our orbit', -0.2), 0], [a('our orbit', 0.3), 1], [a('our Moon', 0.3), 2], [a('our oceans', 0.3), 3], [a('the planet itself', 0.3), 4]], at=a('our orbit', -0.2)),
    tx('Long Before Any Crash', 960, 120, 66, 'lemon', at=a('Long before', -0.2), until=a('right now', -0.3)),
    tx('None Known Heading Our Way', 960, 120, 66, 'aqua', at=a('right now', -0.2), sfx=[[a('no neutron star'), 'reveal', 3]]),
    dict(t='globe', x=960, y=620, r=140, at=a('right now', -0.4)),
    ch('stella', 320, 960, 320, [[0, 'thinking'], [a('right now'), 'happy']]),
    ch('ollie', 1600, 960, 320, [[0, 'worried'], [a('heading our way'), 'happy']], at=a('right now', -0.6)),
])

# S70: next time: the Sun and how it will one day swallow Earth. Subscribe. Keep asking the big questions.
c, a = W('S70')
scene('S70', [
    dict(t='sun', x=960, y=460, r=[[0, 120], [a('swallow'), 120], [a('swallow', 1.2), 170]], at=0),
    dict(t='globe', x=[[0, 1300], [a('swallow'), 1300], [a('swallow', 1.4), 1180]], y=460, r=40, at=a('Sun', -0.2)),
    tx('Next: the Sun Swallows Earth', 960, 120, 66, 'lemon', at=a('Next time', -0.2)),
    tx('Subscribe', 960, 760, 60, 'flamingo', at=a('Subscribe', -0.2), sfx=[[a('Subscribe'), 'appear', 2]]),
    tx('Keep Asking the Big Questions', 960, 860, 56, 'paper', at=a('keep asking', -0.2)),
    ch('stella', 300, 960, 300, [[0, 'happy'], [a('keep asking'), 'excited']], pose=[[0, None], [a('Subscribe'), 'wave']]),
    ch('ollie', 1620, 960, 300, [[0, 'happy'], [a('keep asking'), 'excited']], at=a('Subscribe', -0.4)),
    ch('kiki', 1780, 960, 260, [[0, 'happy'], [a('keep asking'), 'excited']], at=a('Subscribe')),
])

# Keyframe times must rise strictly (the engine refuses equal times): when two cues land on the
# same moment, for example both clamped to the scene end, nudge the later one a hair forward.
SKIP = {'pts', 'items', 'colors', 'marks', 'pages_list'}


def tidy(v):
    if not (isinstance(v, list) and v and all(isinstance(k, (list, tuple)) and len(k) == 2 and isinstance(k[0], (int, float)) for k in v)):
        return v
    out = []
    for t, val in sorted(v, key=lambda k: k[0]):
        if out and t <= out[-1][0]:
            t = round(out[-1][0] + 0.0005, 4)
        out.append([t, val])
    return out


for sc in SK.S:
    for el in sc['els']:
        for key in list(el):
            if key not in SKIP:
                el[key] = tidy(el[key])

# A prop of our own that carries into the next scene keeps its position smoothly (the engine glides it),
# but its own settings (size, beams, field) would jump. Ease each changed setting from its old value
# over the first second of the new scene.
def first(v): return v[0][1] if isinstance(v, list) else v
def last(v): return v[-1][1] if isinstance(v, list) else v


EASE = {'r': None, 'beams': 0, 'field': 0, 'rim': 1, 'egg': 1, 'pull': 0, 'level': 0.3, 'k': 0, 'glow': 0, 'fade': 0}
for prev, cur in zip(SK.S, SK.S[1:]):
    if SK.WIN[cur['id']]['first']:
        continue
    lead = min(0.3, 1.2 / secs(cur['id']))
    for e in cur['els']:
        if not (e['t'].startswith('x003') and e.get('ident')) or (e.get('at', 0) or 0) > 0.01:
            continue
        f = next((f for f in prev['els'] if f.get('ident') == e['ident'] and f['t'] == e['t'] and f.get('until', 1.01) >= 1), None)
        if not f:
            continue
        for key, dflt in EASE.items():
            old = last(f.get(key, dflt)); new = first(e.get(key, dflt))
            if old is None or new is None or old == new or not isinstance(old, (int, float)):
                continue
            v = e.get(key, dflt)
            if isinstance(v, list):
                e[key] = [[0, old]] + (v[1:] if v[0][0] <= 0.001 else v)
            else:
                e[key] = [[0, old], [lead, v]]
            e[key] = tidy(e[key])

finish()
