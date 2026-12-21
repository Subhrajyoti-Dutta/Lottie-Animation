"""Writes scenes.json for video 009 "Why You Could Survive the Worst Fall, but Die From a Tiny One".

Run: python3 videos/009-fall-survival/make_scenes.py
Scenes follow screenplay.md (S01..S69). Every beat is timed to a word of the narration with at(sid)('word'),
which reads the sentence times in narration/timing.json, so a new narration keeps the beats on their words.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
import scenekit as SK

init(__file__)
PAR = {p['scene']: p for p in SK.TIMING['paragraphs']}


def W(sid, phrase, n=0):
    """Seconds after the scene's narration starts at which `phrase` (its n-th use) is spoken.
    Sentence start and end come from timing.json; inside a sentence the time goes by character position."""
    p = PAR[sid]; low = phrase.lower(); hits = []
    for s in p['sentences']:
        txt = s['text'].lower(); i = txt.find(low)
        while i >= 0:
            hits.append((s, i)); i = txt.find(low, i + 1)
    if len(hits) <= n:
        raise KeyError(f'{sid}: "{phrase}" not in the narration: {p["text"]}')
    s, i = hits[n]
    return s['start'] + (s['end'] - s['start']) * i / max(1, len(s['text'])) - p['start']


def at(sid):
    """a('word', d=0.0, n=0): scene fraction when `word` is spoken (plus d seconds)."""
    c = cue(sid)
    def f(phrase, d=0.0, n=0):
        return c(W(sid, phrase, n) + d)
    f.c = c
    f.end = c(PAR[sid]['end'] - PAR[sid]['start'])
    return f


def wear(k, at_='head', **kw): return dict(t='x009_wear', k=k, at=at_, **kw)
def ico(k, x, y, s=100, **kw): return dict(t='x009_ico', k=k, x=x, y=y, s=s, **kw)
def gauge(x, y, v, s=100, **kw): return dict(t='x009_gauge', x=x, y=y, v=v, s=s, ident='gauge', **kw)


# Costumes, in the character's own units (view box 260 x 338). Tuned per cast member.
HEAD = {'stella': (0, -6), 'bo': (0, 6), 'reggie': (0, 0), 'ollie': (0, 10), 'kiki': (0, -6), 'tess': (0, -10)}
EYES = {'stella': (0, 62), 'bo': (0, 62), 'reggie': (0, 52), 'ollie': (0, 60), 'kiki': (0, 58), 'tess': (0, 72)}
def hat(who, k, dx=0, dy=0, **kw):
    hx, hy = HEAD[who]; return wear(k, 'head', dx=hx + dx, dy=hy + dy, **kw)
def specs(who):
    dx, dy = EYES[who]; return wear('glasses', 'head', dx=dx, dy=dy, scale=0.9)

STELLA_CAP = lambda: [hat('stella', 'flightcap', scale=0.8, dy=-2)]
BO_AVIATOR = lambda: [hat('bo', 'aviator')]
REGGIE_CAP = lambda: [hat('reggie', 'softcap')]
KIKI_SPECS = lambda: [specs('kiki')]
GRANDPA = lambda: [hat('ollie', 'beanie'), specs('ollie'), wear('cane', 'body', dx=86, dy=20, behind=False)]

FLOOR = 900   # feet line in studio scenes

# =====================================================================================================
# 1. Hook
# =====================================================================================================

a = at('S01')
scene('S01', [
    dict(t='x009_clouds', x=960, y=540, v=900, ident='clouds', nokey=True, at=0, enter='fade'),
    dict(t='x009_mountain', x=1580, y=[[0, 1400], [a('higher', -0.2), 1400], [a('Everest', 0.2), 1080]], w=640, h=360, at=0, nokey=True),
    tx('Mount Everest: 8,849 m', 1580, 1010, 40, 'paper', at=a('Everest', -0.2)),
    ch('stella', 840, [[0, -260], [a('falls', -0.2), -260], [a('falls', 1.4), 560]], 300, [[0, 'amazed'], [a('No parachute'), 'scared']],
       motion='tumble', hat=False, wear=STELLA_CAP(), entrance='none'),
    tx('Altitude', 260, 130, 44, 'paper', at=a('falls', 0.4)),
    dict(t='counter', **{'from': 10160}, to=9200, x=260, y=210, suffix=' m', size=90, at=a('falls', 0.4), secs=7, color='lemon', ident='alt'),
    ico('pack', 1250, 330, 110, at=a('No parachute'), until=a('higher', 0.2)),
    dict(t='strike', x=1250, y=330, s=130, at=a('No parachute', 0.3), until=a('higher', 0.2), sfx=[[a('No parachute', 0.3), 'tick', 2]]),
    dict(t='line', x=420, y=210, dx=980, dy=0, dashed=True, color='lemon', w=4, at=a('higher')),
], bg='space')

a = at('S02')
scene('S02', [
    dict(t='x009_clouds', x=960, y=540, v=900, m=[[0, 1], [0.7, 0]], o=[[0.3, 1], [0.95, 0]], ident='clouds', nokey=True),
    dict(t='x009_ground', x=960, y=[[0, 1500], [0.65, 880]], w=2200, h=320, kind='snow', puff=[[0.62, 0], [0.95, 1]], at=0, ident='snow'),
    ch('stella', 840, [[0, 560], [0.62, 880]], 300, [[0, 'scared'], [0.62, 'shocked'], [0.85, 'happy']],
       motion=[[0, 'tumble'], [0.55, 'still'], [0.7, 'idle']], hat=False, wear=STELLA_CAP()),
], bg='space')

a = at('S03')
scene('S03', [
    dict(t='x009_ground', x=960, y=[[0, 880], [a('Her name', 0.2), 880], [a('Vesna', 0.6), 1500]], w=2200, h=320, kind='snow', ident='snow', nokey=True),
    ch('stella', [[0, 840], [a('Her name', 0.2), 840], [a('Vesna', 0.4), 420]], [[0, 880], [a('Her name', 0.2), 880], [a('Vesna', 0.4), 900]], 330,
       [[0, 'happy'], [a('torn apart'), 'worried'], [a('Guinness'), 'proud']], pose=[[0, None], [a('Guinness'), 'wave'], [a('Guinness', 2.5), None]],
       hat=False, wear=STELLA_CAP()),
    name_tag('Vesna Vulović', 420, 960, at=a('Vesna')),
    dict(t='x009_map', kind='czech', x=1260, y=660, w=760, h=420, draw=[[a('January'), 0], [a('Czechoslovakia', 0.5), 1]], fill=[[a('Czechoslovakia'), 0], [a('Czechoslovakia', 1.2), 1]],
         pin=[14.35, 50.82], pinAt=a('Czechoslovakia', 0.8), at=a('January', -0.2), until=a('Guinness', -0.2)),
    tx('Flight Attendant', 1260, 170, 64, 'paper', at=a('flight attendant'), until=a('January', -0.1)),
    tx('January 1972', 1260, 170, 64, 'lemon', at=a('January'), until=a('Guinness', -0.2)),
    tx('Czechoslovakia', 1260, 900, 44, 'paper', at=a('Czechoslovakia', 0.6), until=a('Guinness', -0.2)),
    dict(t='x009_plane', x=[[a('her plane', -0.4), 900], [a('explosion', 0.6), 1240]], y=340, s=60, split=[[a('explosion'), 0], [a('explosion', 1.0), 1]],
         glow=[[a('torn apart'), 0], [a('explosion'), 1], [a('Czechoslovakia', 1), 0]], at=a('her plane', -0.4), until=a('Czechoslovakia', 1.4),
         sfx=[[a('explosion'), 'impact', 2]]),
    ico('ribbon', 1260, 470, 190, at=a('Guinness')),
    tx('Highest Fall Survived\nWithout a Parachute', 1260, 720, 62, 'paper', at=a('highest', -0.2)),
    cap('Guinness World Records', at=a('Guinness')),
])

a = at('S04')
SOFA_X = 960 - 594
scene('S04', [
    dict(t='x009_room', x=960, y=FLOOR, w=1800, at=0),
    dict(t='x009_rug', x=1110, y=FLOOR, w=460, lift=[[a('catches', -0.5), 0], [a('catches'), 1]], at=0),
    ch('ollie', [[0, SOFA_X], [a('gets up'), SOFA_X], [a('gets up', 0.6), SOFA_X + 140], [a('catches'), 880]],
       [[0, FLOOR - 120], [a('gets up'), FLOOR - 120], [a('gets up', 0.6), FLOOR]], 300,
       [[0, 'happy'], [a('catches'), 'shocked'], [a('goes down'), 'scared']],
       motion=[[0, 'idle'], [a('Now meet', 0.3), 'nod'], [a('gets up', 0.4), 'walk'], [a('catches'), 'still']],
       rot=[[a('catches'), 0], [a('goes down'), 24], [a('goes down', 0.6), 30]], pose=[[0, 'wave'], [a('gets up'), None], [a('goes down'), 'armsUp']],
       entrance='none'),
    dict(t='x009_height', x=720, y=FLOOR, h=300, label='About 1.7 m', at=a('no taller')),
    tx('A Fall No Taller Than He Is', 960, 140, 70, 'lemon', at=a('no taller', -0.2)),
])

a = at('S05')
scene('S05', [
    ch('ollie', 1760, 1010, 200, [[0, 'scared'], [0.15, 'worried']], rot=[[0, 30], [0.12, 0]], pose=[[0, 'armsUp'], [0.12, None]], motion='idle'),
    dict(t='counter', **{'from': 0}, to=842000, x=960, y=150, size=120, at=a('Every year'), secs=3.2, color='lemon'),
    tx('Fall Deaths a Year, Worldwide', 960, 255, 52, 'paper', at=a('falls kill')),
    dict(t='x009_dots', x=960, y=620, cols=30, rows=8, gap=46, hats=[[a('older people'), 0], [a('older people', 1.2), 0.7]],
         tilt=[[a('flat ground', -0.3), 0], [a('flat ground', 0.6), 1]], lit=[[a('plane'), 0], [a('plane', 0.4), 0.034]], dim=[[a('plane'), 0], [a('plane', 0.4), 0.6], [a('older people'), 0]],
         at=a('kill', -0.2)),
    dict(t='x009_plane', x=150, y=470, s=22, at=a('plane', -0.3), until=a('older people', 0.4), nokey=True),
    tx('Almost None', 150, 540, 34, 'lemon', at=a('plane', 0.4), until=a('older people', 0.4)),
    tx('Mostly Older People', 960, 940, 50, 'paper', at=a('older people', 0.3), until=a('flat ground', -0.2)),
    tx('Tripped or Slipped on Flat Ground', 960, 940, 50, 'lemon', at=a('flat ground', 0.2)),
    cap('WHO, falls fact sheet (2023 data)', at=a('kill')),
])

a = at('S06')
scene('S06', [
    dict(t='rect', x=500, y=520, w=780, h=640, rx=36, fill='grid', stroke='paper', sw=4, at=0),
    dict(t='rect', x=1420, y=520, w=780, h=640, rx=36, fill='grid', stroke='paper', sw=4, at=a('living room', -0.3)),
    dict(t='rect', x=1420, y=520, w=800, h=660, rx=40, fill='none', stroke='red', sw=10, at=a('most dangerous'), enter='fade'),
    dict(t='x009_air', x=500, y=660, w=300, at=0, nokey=True),
    ch('stella', 500, [[0, -220], [0.1, 600], [1, 640]], 230, [[0, 'amazed'], [a('jet', 0.3), 'happy']], motion='tumble', hat=False, wear=STELLA_CAP(), entrance='none', at=0.0),
    tx('Jet Height', 500, 270, 50, 'paper', at=a('height of a jet')),
    dict(t='x009_rug', x=1460, y=760, w=360, lift=1, at=a('living room', -0.3)),
    ch('ollie', 1340, 760, 230, [[0, 'worried'], [a('tripping'), 'shocked']], rot=[[a('tripping'), 0], [a('tripping', 0.8), 26]], motion='idle'),
    tx('Living Room', 1420, 270, 50, 'paper', at=a('living room')),
    tx('?', 960, 540, 220, 'lemon', at=a('survive', -0.2), until=a("It's physics"), enter='stamp'),
    tx('Physics', 960, 540, 90, 'lemon', at=a('physics'), enter='stamp', sfx=[[a('physics'), 'reveal', 2]]),
    tx('The Most Dangerous Fall?', 960, 925, 60, 'paper', at=a('most dangerous')),
], bg='grid')

# =====================================================================================================
# 2. Falling Has a Speed Limit
# =====================================================================================================
TESS = lambda: [specs('tess')]
CLOUDS = lambda v=900, **k: dict(dict(t='x009_clouds', x=960, y=540, v=v, ident='clouds', nokey=True, at=0, enter='fade'), **k)

a = at('S07')
scene('S07', [
    ch('tess', 360, FLOOR, 330, [[0, 'happy'], [a('ledge'), 'neutral']], pose=[[0, None], [a('Ollie'), 'point']], wear=TESS()),
    dict(t='x009_cliff', x=[[0, 2400], [a('scary', 0.2), 1440]], y=560, w=620, h=700, at=0, ident='cliff'),
    ch('ollie', [[0, 2360], [a('scary', 0.2), 1400], [a('please', -0.4), 1400], [1, 1500]], 560, 300,
       [[0, 'worried'], [a('step off'), 'scared']], motion=[[0, 'idle'], [a('Ollie', 0.2), 'shake'], [a('please', -0.4), 'walk']], entrance='none'),
    tx('Step Off the Ledge', 760, 200, 64, 'paper', at=a('step off')),
])

a = at('S08')
scene('S08', [
    CLOUDS(o=[[0, 0], [0.1, 1]]),
    dict(t='x009_cliff', x=1440, y=[[0, 560], [0.03, 560], [a('Gravity', 0.4), -1000]], w=620, h=700, at=0, ident='cliff', nokey=True),
    ch('ollie', [[0, 1500], [0.03, 1560], [a('Gravity', 0.4), 760]], [[0, 560], [0.03, 520], [a('Gravity', 0.4), 620]], 300, [[0, 'scared'], [a('three', 1.0), 'shocked']],
       motion=[[0, 'walk'], [0.03, 'tumble']]),
    gauge(1560, 370, [[a('one second'), 0], [a('one second', 1.0), 35], [a('After two'), 35], [a('After two', 1.0), 70], [a('After three'), 70], [a('After three', 1.0), 106]], at=a('Gravity', -0.4)),
    tx('+35 km/h Every Second', 1560, 110, 54, 'lemon', at=a('every second', -0.3)),
    ico('bike', 1240, 700, 110, color='aqua', at=a('racing cyclist', -0.2)),
    tx('Racing Cyclist', 1240, 800, 38, 'paper', at=a('racing cyclist', -0.2)),
    ico('carsmall', 1480, 700, 110, color='lemon', at=a('country road', -0.3)),
    tx('Country Road', 1480, 800, 38, 'paper', at=a('country road', -0.3)),
    ico('carsmall', 1720, 700, 110, color='flamingo', at=a('motorway', -0.3)),
    tx('Motorway', 1720, 800, 38, 'paper', at=a('motorway', -0.3)),
], bg='space')

a = at('S09')
scene('S09', [
    CLOUDS(),
    ch('ollie', 300, 600, 220, 'scared', motion='tumble'),
    gauge(1660, 210, [[0, 106], [a('fifteen hundred', -1.0), 106], [a('fifteen hundred', 0.6), 240]], s=60),
    dict(t='x009_curve', x=1060, y=560, w=860, h=440, kind='line', draw=[[a('kept going', -0.6), 0], [a('fifteen hundred', 0.4), 1]], ident='curve', at=a('kept going', -0.8)),
    tx('No Air: Over 1,500 km/h', 1000, 150, 62, 'lemon', at=a('fifteen hundred')),
    ico('sound', 1500, 880, 90, color='aqua', at=a('Faster than sound')),
    tx('Faster Than Sound', 1210, 885, 44, 'aqua', at=a('Faster than sound')),
    badge(700, 885, at=a('fifteen hundred', 0.8)),
], bg='space')

a = at('S10')
scene('S10', [
    CLOUDS(),
    ch('ollie', 300, 600, 220, [[0, 'scared'], [a('air'), 'amazed']], motion='tumble'),
    dict(t='x009_air', x=300, y=560, w=300, o=[[a('air', -0.4), 0], [a('air', 0.4), 1]], at=a('air', -0.4), nokey=True),
    gauge(1660, 210, [[0, 240], [a("doesn't"), 240], [a("doesn't", 1.2), 200]], s=60),
    dict(t='x009_curve', x=1060, y=560, w=860, h=440, kind='curve', bend=[[a("doesn't", -0.2), 0], [a("doesn't", 1.4), 1]], ident='curve'),
    tx('Not Empty Space', 1060, 200, 62, 'paper', at=a('empty space'), until=a('through air', -0.3)),
    tx('Air!', 1060, 200, 80, 'aqua', at=a('through air', 0.1), enter='stamp'),
], bg='space')

a = at('S11')
CX = [[0, -700], [a('Kiki', 0.6), 900], [0.9, 980], [1, 2400]]
scene('S11', [
    dict(t='line', x=0, y=890, dx=1920, dy=0, color='paper', w=4, at=0),
    dict(t='x009_pines', x=[[0, 1500], [1, -900]], y=888, n=7, gap=520, s=70, at=0, opacity=0.55),
    tx('Hand Out of the Window', 1500, 560, 44, 'lemon', at=a('hand out', -0.2), until=a('pushes it back', -0.2)),
    ch('bo', [[k, v + 70] for k, v in CX], 815, 170, 'happy', motion='idle', hat=False, entrance='none'),
    ch('kiki', [[k, v - 150] for k, v in CX], 815, 170, [[0, 'happy'], [a('pushes it back'), 'amazed'], [a('four times'), 'excited']],
       pose=[[0, None], [a('hand out'), 'wave']], motion='idle', hat=False, entrance='none'),
    dict(t='x009_car', x=CX, y=820, s=100, color='aqua', at=0, sfx=[[0.02, 'move', 2]]),
    dict(t='arrow', x=1500, y=640, dx=-300, dy=0, color='paper', w=10, at=a('pushes it back', -0.3)),
    dict(t='arrow', x=1540, y=700, dx=-300, dy=0, color='paper', w=10, at=a('pushes it back', -0.1)),
    tx('Air Pushes Back', 1500, 560, 48, 'paper', at=a('pushes it back')),
    dict(t='bar', x=560, y=180, w=800, h=40, f=[[a('twice', -0.2), 0.25], [a('twice', 0.6), 0.5]], label='Speed', val=[[0, '1x'], [a('twice', 0.6), '2x']], color='aqua', at=a('Go twice', -0.3)),
    dict(t='bar', x=560, y=320, w=800, h=40, f=[[a('four times', -0.2), 0.2], [a('four times', 0.8), 0.8]], label='Air Push', val=[[0, '1x'], [a('four times', 0.8), 'About 4x']], color='flamingo', at=a('Go twice', 0.1)),
])

a = at('S12')
scene('S12', [
    CLOUDS(),
    ch('ollie', 700, [[0, -320], [0.16, 600]], 280, [[0, 'scared'], [a('matches'), 'amazed'], [a('stops speeding up'), 'happy']], motion='tumble', entrance='none'),
    dict(t='arrow', x=1000, y=520, dx=0, dy=260, color='lemon', w=14, at=a('pull of gravity', -2.8)),
    tx('Gravity', 1120, 720, 44, 'lemon', at=a('pull of gravity', -2.8)),
    dict(t='arrow', x=1000, y=480, dx=0, dy=[[a('faster'), -60], [a('harder'), -140], [a('matches'), -260]], color='aqua', w=14, at=a('the harder', -0.3)),
    tx('Air', 1120, 300, 44, 'aqua', at=a('the harder', -0.3)),
    tx('Balanced', 1320, 520, 56, 'paper', at=a('cancel out'), enter='stamp'),
    gauge(1600, 260, [[0, 120], [a('faster'), 140], [a('harder'), 175], [a('matches'), 196], [a('stops speeding up'), 200]], s=80),
], bg='space')

a = at('S13')
scene('S13', [
    CLOUDS(m=0.6),
    ch('ollie', 560, 640, 300, [[0, 'happy'], [a('belly first'), 'excited']], pose=[[0, None], [a('belly first'), 'armsUp']], motion=[[0, 'tumble'], [a('top speed'), 'float']]),
    gauge(1360, 480, 200, s=140),
    tx('Terminal Velocity', 1360, 120, 84, 'lemon', at=a('terminal velocity', -0.2)),
    tx('About 200 km/h, Belly First', 1360, 830, 50, 'paper', at=a('two hundred', -0.3)),
], bg='space')

a = at('S14')
scene('S14', [
    dict(t='x009_curve', x=1080, y=520, w=1080, h=500, kind='curve', draw=[[0.02, 0], [a('almost at the limit'), 1]], ident='curve', xlabel='Time',
         marks=[dict(f=0.37, label='5-6 s: 3/4 Speed', at=a('three quarters', -0.3), dy=70, dx=150),
                dict(f=0.8, label='12 s, 450 m: Nearly Full', at=a('twelve seconds'), dy=-46)],
         until=a('So from one', -0.2)),
    badge(1500, 870, at=a('twelve seconds', 0.5)) | dict(until=a('So from one', -0.2)),
    ch('ollie', [[0, 300], [a('So from one', -0.2), 300], [a('So from one', 0.6), 560]], [[0, 640], [a('So from one', 0.6), 560]], 220, [[0, 'happy'], [a('more time to think'), 'thinking']],
       motion='float', pose=[[0, 'armsUp'], [a('So from one'), None]]),
    tx('1 km Up', 560, 200, 54, 'paper', at=a('one kilometre')),
    gauge(560, 880, 200, s=50, at=a('one kilometre', 0.4)),
    ch('ollie', 1360, [[0, -320], [a('or from ten', -1.0), -320], [a('or from ten', 0.6), 560]], 220, [[0, 'happy'], [a('more time to think'), 'thinking']], motion='float', ident='ollie_ten', entrance='none', at=a('or from ten', -1.0)),
    tx('10 km Up', 1360, 200, 54, 'paper', at=a('or from ten')),
    dict(t='x009_gauge', x=1360, y=880, v=200, s=50, at=a('or from ten', 0.4), ident='gauge2'),
    tx('Same Speed', 960, 470, 64, 'lemon', at=a('same speed'), enter='stamp'),
    dict(t='bubble', x=1620, y=300, w=230, h=170, tail=-1, at=a('more time to think')),
    dict(t='clock', x=1620, y=300, r=58, color='paper', speed=6, at=a('more time to think', 0.2)),
], bg='space')

a = at('S15')
scene('S15', [
    ch('ollie', 960, [[0, 380], [a('almost always fatal', 0.3), 600]], 260, [[0, 'scared']], motion='tumble',
       opacity=[[a('almost always fatal', 0.3), 1], [a('almost always fatal', 0.8), 0]]),
    dict(t='x009_floor', x=960, y=[[0, 1200], [a('almost always fatal', -1.2), 900]], w=1700, at=0),
    gauge(1640, 230, 200, s=60, at=0, until=a('real question')),
    ico('puff', 960, 880, 120, at=a('almost always fatal', 0.8)),
    tx('How High?', 960, 260, 90, 'paper', at=a('real question', -0.2), until=a('last split second', -0.2)),
    dict(t='strike', x=960, y=260, s=200, at=a("isn't how high"), until=a('last split second', -0.2), sfx=[[a("isn't how high"), 'tick', 2]]),
    tx('The Last Split Second', 960, 480, 100, 'lemon', at=a('last split second'), enter='stamp', sfx=[[a('last split second'), 'reveal', 3]]),
])

a = at('S16')
def drop(t0, x, y_end=905):
    return [[t0, 230], [min(1, t0 + 0.05), y_end]]
scene('S16', [
    dict(t='x009_shaft', x=960, y=300, w=460, d=640, at=0),
    tx('Size Matters', 960, 120, 72, 'lemon', at=0),
    ch('tess', 330, 300, 220, [[0, 'thinking'], [a('mouse'), 'amazed'], [a('splashes'), 'shocked']], wear=TESS(), pose=[[0, 'point']]),
    name_tag('J. B. S. Haldane, 1926', 1500, 220, at=a('1926')),
    dict(t='x009_animal', kind='mouse', x=[[a('mouse', 0.9), 900], [a('walks away', 1.0), 1140]], y=drop(a('mouse'), 900, 900), s=80, at=a('mouse'),
         until=a('A rat', 0.3), sfx=[[a('mouse'), 'glide_down', 2]]),
    tx('Walks Away', 1460, 520, 50, 'aqua', at=a('walks away'), until=a('A rat', 0.3)),
    dict(t='x009_animal', kind='rat', x=900, y=drop(a('rat', -0.2), 900, 890), s=80, at=a('rat', -0.2), until=a('A man', 0.4)),
    tx('Killed', 1460, 520, 50, 'paper', at=a('is killed'), until=a('A man', 0.4)),
    dict(t='rect', x=980, y=[[a('man', -0.2), 230], [a('man', 0.8), 860]], w=90, h=110, rx=30, fill='#C9CCDA', at=a('man', -0.2), until=a('horse', 0.2)),
    ico('bandage', 990, 860, 60, at=a('broken'), until=a('horse', 0.2)),
    tx('Broken', 1460, 520, 50, 'paper', at=a('broken'), until=a('horse', 0.2)),
    dict(t='x009_animal', kind='horse', x=960, y=[[a('horse', -0.2), 230], [a('horse', 0.8), 860]], s=55, at=a('horse', -0.2)),
    tx('Splashes', 1460, 520, 64, 'flamingo', at=a('splashes'), enter='stamp'),
])

a = at('S17')
scene('S17', [
    dict(t='x009_cube', x=560, y=[[0, 520], [a('air brake', 0.2), 520], [a('air brake', 1.2), 860]], s=300, color='aqua', at=0),
    dict(t='x009_cube', x=1160, y=[[0, 600], [a('air brake', 0.2), 600], [a('We are big', 0.5), 860]], s=30, color='lemon', rot=[[a('air brake'), 0], [a('We are big', 0.5), 160]], at=a('ten times smaller')),
    tx('10x Smaller', 1160, 470, 46, 'paper', at=a('ten times smaller', 0.3)),
    tx('Weight: 1,000x Less', 960, 130, 60, 'lemon', at=a('thousand times')),
    tx('Surface: Only 100x Less', 960, 220, 60, 'aqua', at=a('hundred times')),
    tx('More Air Brake per Kilo', 1160, 990, 44, 'paper', at=a('air brake')),
    ch('ollie', 1660, FLOOR, 320, [[0, 'thinking'], [a('big, heavy'), 'worried']], pose=[[0, None], [a('big, heavy'), 'point']], hat=True),
])

a = at('S18')
scene('S18', [
    dict(t='line', x=200, y=905, dx=1520, dy=0, color='lemon', w=6, at=a('lands', -0.2)),
    ch('bo', 420, FLOOR, 300, 'happy', wear=BO_AVIATOR(), hat=False, at=a('four people', -0.2)),
    ch('reggie', 780, FLOOR, 330, 'happy', wear=REGGIE_CAP(), hat=False, at=a('four people', 0.4)),
    ch('kiki', 1140, FLOOR, 290, 'happy', wear=KIKI_SPECS(), hat=False, at=a('found it', -0.2)),
    ch('stella', 1500, FLOOR, 300, 'happy', wear=STELLA_CAP(), hat=False, at=a('found it', 0.3)),
    ch('ollie', 1760, FLOOR, 260, [[0, 'thinking'], [a('living room'), 'amazed']], hat=True),
    tx('Watch How They Land', 960, 160, 80, 'lemon', at=a('Watch how')),
])

# =====================================================================================================
# 3. The People Who Fell From the Sky
# =====================================================================================================
a = at('S19')
PX = [[0, -700], [a('bomber', 0.8), 1100], [1, 1180]]
scene('S19', [
    dict(t='x009_plane', kind='bomber', x=PX, y=440, s=170, turret=True, glow=[[a('on fire', -0.3), 0], [a('on fire', 0.5), 1]], at=0, nokey=True),
    ch('bo', [[k, v - 445] for k, v in PX], 470, 80, [[0, 'neutral'], [a('on fire'), 'worried'], [a('out of reach'), 'scared']], wear=BO_AVIATOR(), hat=False, entrance='none', motion='still'),
    tx('March 1944, Night', 960, 120, 64, 'lemon', at=a('March')),
    tx('Over Germany', 960, 200, 48, 'paper', at=a('over Germany')),
    name_tag('Nicholas Alkemade', [[k, v - 445] for k, v in PX], 560, at=a('Nicholas')),
    ico('pack', [[k, v + 100] for k, v in PX], 400, 70, at=a('parachute'), color='paper'),
    dict(t='circle', x=[[k, v + 100] for k, v in PX], y=400, r=70, fill='none', stroke='red', w=8, at=a('out of reach'), enter='fade'),
    tx('Parachute: Out of Reach', 1180, 800, 50, 'flamingo', at=a('out of reach')),
], bg='space')

a = at('S20')
scene('S20', [
    dict(t='sign', x=520, y=[[0, -300], [a('Burn', -0.2), 640]], s='Burn', color='red', w=300, h=120, pole=320, at=a('Burn', -0.6), until=a('He jumps', 0.6)),
    dict(t='sign', x=1400, y=[[0, -300], [a('jump', -0.2), 640]], s='Jump', color='cobalt', w=300, h=120, pole=320, at=a('or jump', -0.6), until=a('He jumps', 0.6)),
    CLOUDS(o=[[a('He jumps'), 0], [a('He jumps', 1.0), 1]], at=a('He jumps')),
    ch('bo', 960, [[0, 760], [a('He jumps'), 760], [a('He jumps', 0.4), 560], [a('He jumps', 1.2), 620]], 300,
       [[0, 'scared'], [a('He jumps'), 'shocked']], wear=BO_AVIATOR(), hat=False,
       motion=[[0, 'shake'], [a('He jumps', 0.2), 'tumble']]),
    tx('About 18,000 ft', 960, 140, 80, 'lemon', at=a('eighteen thousand')),
    tx('5.5 km', 960, 240, 60, 'paper', at=a('five and a half')),
], bg='space')

a = at('S21')
scene('S21', [
    CLOUDS(m=[[0, 1], [a('crashes'), 1], [a('crashes', 1.2), 0]], o=[[a('crashes'), 1], [a('crashes', 1.2), 0]]),
    gauge(1640, 230, 200, s=60, at=0),
    tx('Full Speed', 1400, 230, 44, 'lemon', at=a('full speed')),
    dict(t='x009_ground', x=960, y=[[0, 1500], [a('branches', -0.6), 1500], [a('branches', 0.4), 930]], w=2200, h=260, kind='snow', puff=[[a('deep snow'), 0], [a('deep snow', 1.0), 1]], at=0, ident='snow'),
    dict(t='x009_pines', x=960, y=[[0, 1600], [a('branches', -0.6), 1600], [a('branches', 0.2), 960]], n=7, gap=280, s=110, bend=[[a('branches'), 0], [a('lands', 0.3), 1]], at=0),
    ch('bo', 960, [[0, 620], [a('branches', -0.6), 560], [a('branches'), 620], [a('deep snow', 0.2), 930]], 280,
       [[0, 'scared'], [a('deep snow', 0.3), 'shocked']], motion=[[0, 'tumble'], [a('deep snow', 0.2), 'still']], wear=BO_AVIATOR(), hat=False,
       sfx=[[a('branches', 0.4), 'impact', 3]]),
], bg='space')

a = at('S22')
scene('S22', [
    dict(t='x009_ground', x=960, y=930, w=2200, h=260, kind='snow', at=0, ident='snow', nokey=True),
    ch('bo', 620, 930, 300, [[0, 'confused'], [a('injuries'), 'thinking'], [a('No broken bones'), 'happy'], [a('lose both'), 'shocked']],
       motion=[[0, 'still'], [a('wakes up'), 'idle']], wear=BO_AVIATOR(), hat=False),
    ico('boot', [[a('lose both'), 600], [a('lose both', 1.2), 260]], [[a('lose both'), 900], [a('lose both', 1.2), 920]], 70, rot=[[a('lose both'), 0], [a('lose both', 1.2), -50]], at=a('lose both')),
    ico('boot', [[a('lose both'), 650], [a('lose both', 1.2), 960]], [[a('lose both'), 900], [a('lose both', 1.2), 925]], 70, rot=[[a('lose both'), 0], [a('lose both', 1.2), 40]], at=a('lose both')),
    tx('Twisted Knee', 1300, 330, 54, 'paper', at=a('twisted knee')),
    tx('Some Bruises', 1300, 430, 54, 'paper', at=a('bruises')),
    tx('Broken Bones: None', 1300, 540, 54, 'aqua', at=a('No broken bones')),
    ico('tick', 1690, 540, 60, at=a('No broken bones', 0.4)),
    tx('Boots: Gone', 1300, 650, 54, 'lemon', at=a('lose both', 0.4)),
])

a = at('S23')
scene('S23', [
    dict(t='x009_ground', x=960, y=930, w=2200, h=260, kind='snow', at=0, ident='snow', nokey=True, until=a('So they checked', 0.3)),
    ch('bo', 360, FLOOR, 300, [[0, 'worried'], [a('certificate'), 'proud']], wear=BO_AVIATOR(), hat=False, motion='idle'),
    dict(t='x009_official', x=[[0, 2200], [a("didn't believe", -0.4), 1380], [a('So they checked', 0.4), 1380], [a('harness'), 2300]], y=FLOOR, s=110, shake=[[a("didn't believe"), 0], [a("didn't believe", 0.3), 1], [a('So they checked'), 0]], at=0),
    dict(t='x009_official', x=[[0, 2400], [a("didn't believe", -0.2), 1600], [a('So they checked', 0.4), 1600], [a('harness'), 2500]], y=FLOOR, s=110, shake=[[a("didn't believe"), 0], [a("didn't believe", 0.3), 1], [a('So they checked'), 0]], at=0),
    tx('"Where Is Your Parachute?"', 1480, 300, 50, 'paper', at=a('hidden a parachute', -0.6), until=a('So they checked', 0.2)),
    ico('harness', 900, 560, 110, at=a('harness', -0.3)),
    tx('Harness', 900, 700, 40, 'paper', at=a('harness')),
    ico('pack', 1180, 560, 110, at=a('burnt remains', -0.3)),
    tx('Burnt Parachute,\nRipcord Packed', 1180, 720, 40, 'paper', at=a('ripcord', -0.4)),
    ico('magnifier', [[a('So they checked'), 700], [a('harness'), 900], [a('burnt remains'), 1180]], [[a('So they checked'), 480], [a('harness'), 540], [a('burnt remains'), 540]], 110, at=a('So they checked')),
    dict(t='paper', x=[[a('signed', -0.6), 2300], [a('certificate'), 1600]], y=520, w=380, h=480, title='Certificate', lines=5, doodle=True, at=a('signed', -0.6), sfx=[[a('certificate'), 'reveal', 2]]),
    tx('Story Confirmed', 1600, 830, 48, 'lemon', at=a('confirmed his story'), enter='stamp'),
])

a = at('S24')
scene('S24', [
    dict(t='x009_map', kind='france', x=1240, y=560, w=640, h=640, draw=[[a('Saint-Nazaire', -0.8), 0], [a('Saint-Nazaire', 0.6), 1]], fill=[[a('Saint-Nazaire'), 0], [a('Saint-Nazaire', 1.2), 1]],
         pin=[-2.2, 47.27], pinAt=a('Saint-Nazaire', 0.7), at=a('His bomber', -0.4)),
    tx('Saint-Nazaire, France', 1240, 925, 44, 'paper', at=a('Saint-Nazaire', 0.6)),
    tx('January 1943', 960, 110, 64, 'lemon', at=0),
    ch('reggie', 420, FLOOR, 340, [[0, 'happy'], [a('stranger'), 'amazed'], [a('was hit'), 'worried'], [a('no parachute'), 'scared']], wear=REGGIE_CAP(), hat=False, at=a('Fourteen months', 0.3)),
    name_tag('Alan Magee', 420, 960, at=a('Alan Magee')),
    dict(t='x009_plane', kind='bomber', x=[[a('His bomber', -0.4), 700], [a('was hit', 0.4), 1240]], y=230, s=50, split=[[a('was hit'), 0], [a('was hit', 1), 0.5]],
         glow=[[a('was hit'), 0], [a('was hit', 0.4), 1]], at=a('His bomber', -0.4), sfx=[[a('was hit'), 'impact', 2]]),
    tx('About 22,000 ft\nNo Parachute', 420, 300, 50, 'paper', at=a('twenty two thousand')),
])

a = at('S25')
scene('S25', [
    dict(t='x009_station', x=960, y=560, crack=[[a('crashed'), 0], [a('shattered', 0.6), 1]], at=0),
    ch('reggie', 960, [[0, -340], [a('crashed', -0.6), -340], [a('crashed', 0.3), 330], [a('slowed him down'), 700]], 230,
       [[0, 'scared'], [a('slowed'), 'shocked']], motion='tumble', wear=REGGIE_CAP(), hat=False, entrance='none', ident='reggie_fall',
       opacity=[[a('slowed him down'), 1], [a('slowed him down', 0.5), 0]], sfx=[[a('crashed', 0.3), 'impact', 3]]),
    gauge(1680, 230, [[0, 200], [a('shattered'), 200], [a('shattered', 0.6), 150], [a('slowed'), 150], [a('slowed', 0.8), 110]], s=60),
    tx('Glass Roof', 960, 110, 64, 'lemon', at=a('glass roof', -0.1)),
    tx("Didn't Land in a Forest", 960, 110, 56, 'paper', at=0, until=a('glass roof', -0.3)),
])

a = at('S26')
scene('S26', [
    ch('reggie', 540, FLOOR, 340, [[0, 'sad'], [a('But he survived'), 'happy'], [a('eighty four'), 'proud']], wear=REGGIE_CAP(), hat=False, at=0, entrance='peek'),
    ico('sling', 560, 800, 55, at=a('nearly severed')),
    ico('bandage', 470, 620, 60, at=a('broken bones')),
    tx('Very Badly Hurt', 1260, 260, 58, 'paper', at=a('very badly hurt')),
    dict(t='chips', x=1300, y=500, items=['1943: The Fall', '1945: Free Again', 'Lived to 84'], vertical=True, gap=110, size=48,
         on=[[a('survived the war', -0.3), 0], [a('survived the war', 0.3), 2], [a('eighty four', -0.2), 2], [a('eighty four', 0.4), 3]], at=a('survived', -0.4)),
])

a = at('S27')
scene('S27', [
    dict(t='x009_map', kind='peru', x=1180, y=560, w=520, h=700, draw=[[a('Peruvian', -0.5), 0], [a('rainforest', 0.3), 1]], forest=[[a('rainforest'), 0], [a('rainforest', 1.5), 1]],
         pin=[-74.9, -9.4], pinAt=a('broke apart', 0.4), at=a('Christmas Eve')),
    tx('Christmas Eve 1971', 440, 160, 60, 'lemon', at=a('Christmas Eve')),
    tx('Peru', 1520, 900, 50, 'paper', at=a('Peruvian')),
    dict(t='x009_plane', kind='jet', x=[[a('flying over', -0.2), 800], [a('broke apart', 0.6), 1240]], y=290, s=45, split=[[a('broke apart'), 0], [a('broke apart', 1), 1]],
         glow=[[a('lightning'), 0], [a('lightning', 0.3), 1], [a('Kiki'), 0]], at=a('flying over', -0.2), until=a('Kiki', 0.6)),
    ico('lightning', 1100, 170, 110, at=a('lightning'), until=a('broke apart', 1.2), sfx=[[a('lightning'), 'zap', 3]]),
    ch('kiki', 420, FLOOR, 300, [[0, 'happy'], [a('lightning'), 'scared'], [a('Kiki'), 'neutral']], wear=KIKI_SPECS(), hat=False, at=a('seventeen', -0.4)),
    tx('Age 17', 440, 250, 44, 'paper', at=a('seventeen')),
    name_tag('Juliane Koepcke', 420, 960, at=a('Juliane')),
])

a = at('S28')
SX = 960
scene('S28', [
    CLOUDS(v=600, m=[[0, 1], [a('canopy'), 1], [a('caught her'), 0]], o=[[a('canopy'), 1], [a('caught her'), 0]]),
    dict(t='x009_canopy', x=960, y=[[0, 1500], [a('canopy', -0.8), 1500], [a('caught her'), 860]], sink=[[a('caught her'), 0], [a('caught her', 0.8), 1]], at=0),
    ch('kiki', SX, [[0, -80], [a('fell'), 680], [a('canopy'), 720], [a('caught her', 0.3), 940]], 200, [[0, 'scared'], [a('maple seed'), 'amazed'], [a('caught her', 0.4), 'shocked']],
       motion='float', wear=KIKI_SPECS(), hat=False, entrance='none', ident='kiki_fall'),
    dict(t='x009_seats', x=SX, y=[[0, -100], [a('fell'), 660], [a('canopy'), 700], [a('caught her', 0.3), 920]], s=110, ident='seats', rot=[[0, -10], [a('spun'), 10], [a('maple seed'), -10], [a('experts'), 10], [a('canopy'), -6], [a('caught her'), 0]], at=0),
    dict(t='x009_seed', x=1500, y=[[a('maple seed', -0.4), -100], [a('slowed', 0.5), 700]], s=110, at=a('maple seed', -0.4), until=a('canopy', 0.5)),
    tx('About 3,000 m', 480, 200, 60, 'lemon', at=a('three thousand')),
    tx('Spins Like a Maple Seed', 1500, 120, 46, 'paper', at=a('maple seed'), until=a('canopy', 0.5)),
], bg='space')

a = at('S29')
scene('S29', [
    dict(t='x009_canopy', x=960, y=[[0, 860], [a('alone', -0.2), 860], [a('alone', 1.0), 760]], sink=1, at=0, nokey=True),
    dict(t='rect', x=960, y=1100, w=1920, h=400, fill='#1B8A55', at=0, nokey=True),
    ch('kiki', 960, [[0, 900], [a('alone', 1.0), 760]], [[0, 300], [a('alone', -0.2), 300], [a('alone', 1.0), 140]], [[0, 'confused'], [a('glasses'), 'worried'], [a('alone'), 'sad']], ident='kiki_fall',
       wear=[specs('kiki') | dict(o=[[a('glasses'), 1], [a('glasses', 0.8), 0]], drop=[[a('glasses'), 0], [a('glasses', 0.8), 160]])], hat=False, motion='idle'),
    dict(t='x009_seats', x=960, y=[[0, 920], [0.12, 1150]], s=110, ident='seats', opacity=[[0, 1], [0.12, 0]], nokey=True),
    ico('bandage', 900, 760, 50, at=a('collarbone'), until=a('alone', -0.2)),
    ico('bandage', 1050, 800, 50, at=a('cut on her arm'), until=a('alone', -0.2)),
    tx('Broken Collarbone', 1480, 300, 46, 'paper', at=a('collarbone'), until=a('alone', -0.2)),
    tx('Deep Cut', 1480, 380, 46, 'paper', at=a('cut on her arm'), until=a('alone', -0.2)),
    tx('Concussion', 1480, 460, 46, 'paper', at=a('concussion'), until=a('alone', -0.2)),
    tx('Alone', 960, 260, 90, 'lemon', at=a('alone')),
])

a = at('S30')
scene('S30', [
    dict(t='x009_river', x=1080, y=560, f1=[[a('a creek'), 0], [a('a creek', 0.7), 1]], f2=[[a('a stream'), 0], [a('a stream', 0.7), 1]], f3=[[a('then a river', 0.4), 0], [a('then a river', 1.3), 1]],
         walk=[[a('a creek'), 0], [a('forest workers'), 1]], hut=[[a('camp'), 0], [a('camp', 0.6), 1]], at=a('one rule', -0.3), scale=0.82),
    ch('kiki', 220, FLOOR, 280, [[0, 'thinking'], [a('one rule'), 'happy'], [a('safety'), 'excited']], pose=[[0, 'chin'], [a('one rule'), None], [a('follow it downstream'), 'point'], [a('So she followed'), None]], hat=False),
    tx('Her Parents: Biologists', 300, 300, 40, 'paper', at=a('both biologists', -0.2), until=a('find moving water', -0.3)),
    ico('magnifier', 300, 400, 60, at=a('both biologists'), until=a('find moving water', -0.3)),
    dict(t='sign', x=260, y=520, s='Lost? Follow Water\nDownstream', color='cobalt', w=420, h=150, size=36, pole=0, at=a('find moving water', -0.2)),
    tx('Creek', 640, 270, 40, 'aqua', at=a('a creek')),
    tx('Stream', 980, 430, 40, 'aqua', at=a('a stream')),
    tx('River', 1420, 560, 40, 'aqua', at=a('then a river', 0.4)),
    tx('Day', 1660, 100, 44, 'paper', at=a('Eleven days', -0.2)),
    dict(t='counter', **{'from': 1}, to=11, x=1780, y=100, size=70, at=a('Eleven days', -0.2), secs=1.6, color='lemon'),
    tx('Forest Workers', 1520, 860, 44, 'lemon', at=a('forest workers')),
])

a = at('S31')
scene('S31', [
    ch('kiki', 820, FLOOR, 320, [[0, 'sad'], [a('Juliane grew up'), 'neutral'], [a('bats'), 'happy']], hat=False,
       wear=[specs('kiki'), wear('coat', 'body', scale=0.75, dy=34, o=[[a('biologist', -0.4), 0], [a('biologist', 0.4), 1]])], motion='idle'),
    ico('heartframe', 1120, 620, 110, at=0, until=a('Juliane grew up', 0.2)),
    tx('Biologist', 1260, 380, 60, 'aqua', at=a('biologist')),
    ico('bat', [[a('biologist', 0.2), 2100], [1, 1250]], [[a('biologist', 0.2), 300], [1, 500]], 150, at=a('bats', -0.4)),
])

a = at('S32')
TUBE = [[0, 640], [a('at an angle', -0.4), 640], [a('at an angle', 2.0), 1240]]
TUBEY = [[0, 470], [a('at an angle', -0.4), 470], [a('at an angle', 2.0), 640]]
scene('S32', [
    dict(t='x009_ground', x=960, y=760, w=2600, h=600, kind='snow', tilt=12, at=0),
    dict(t='x009_pines', x=1500, y=760, n=3, gap=200, s=60, at=0),
    dict(t='x009_pines', x=300, y=560, n=2, gap=200, s=60, at=0),
    dict(t='x009_tube', x=TUBE, y=TUBEY, s=100, rot=15, at=0),
    ch('stella', [[k, v - 40] for k, v in TUBE], [[k, v + 100] for k, v in TUBEY], 170, [[0, 'scared'], [a('snowy'), 'shocked']], wear=STELLA_CAP(), hat=False, rot=15, entrance='none',
       at=0),
    dict(t='x009_trolley', x=[[k, v + 60] for k, v in TUBE], y=[[k, v + 120] for k, v in TUBEY], s=80, rot=15, at=a('catering trolley', -0.3), enter='fade'),
    name_tag('Vesna Vulović', 640, 140, at=a('Vesna')),
    tx('Pinned by a Trolley', 1300, 140, 50, 'paper', at=a('catering trolley')),
    tx('Snowy, Wooded Slope', 1300, 230, 50, 'aqua', at=a('wooded')),
], bg='grid')

a = at('S33')
XR = lambda k, x, w: dict(t='x009_xray', kind=k, x=x, y=300, s=90, crack=[[a(w, 0.2), 0], [a(w, 0.9), 1]], at=a(w, -0.3))
scene('S33', [
    XR('skull', 420, 'fractured skull'), XR('leg', 780, 'two broken legs'), XR('spine', 1140, 'three broken vertebrae'), XR('pelvis', 1500, 'broken pelvis'),
    tx('Skull', 420, 430, 38, 'paper', at=a('fractured skull')), tx('2 Legs', 780, 430, 38, 'paper', at=a('two broken legs')),
    tx('3 Vertebrae', 1140, 430, 38, 'paper', at=a('three broken vertebrae')), tx('Pelvis', 1500, 430, 38, 'paper', at=a('broken pelvis')),
    ico('wheelchair', 680, 800, 120, at=a('paralysed'), until=a('walked again', 0.6)),
    ch('stella', [[0, 960], [a('walked again'), 960], [a('walked again', 2.2), 1300]], FLOOR, 300, [[0, 'sad'], [a('recovered'), 'happy'], [a('walked again'), 'excited']],
       wear=STELLA_CAP(), hat=False, motion=[[0, 'idle'], [a('walked again'), 'walk'], [a('walked again', 2.2), 'idle']]),
    tx('Walked Again', 1300, 600, 60, 'lemon', at=a('walked again', 0.3)),
])

a = at('S34')
scene('S34', [
    ch('tess', 260, FLOOR, 320, [[0, 'thinking'], [a('Guinness still'), 'happy']], wear=TESS(), pose=[[0, 'chin'], [a('Guinness still'), 'point']], at=a('fact check', -0.4)),
    ico('magnifier', 430, 600, 90, at=a('fact check')),
    stamp('Fact Check', 960, 140, at=a('fact check'), color='lemon', size=90),
    dict(t='bar', x=620, y=330, w=1100, h=44, f=1, label='Official: 10,160 m', color='flamingo', at=a('In 2009', -0.3)),
    dict(t='bar', x=620, y=470, w=1100, h=44, f=[[a('eight hundred'), 0], [a('eight hundred', 0.6), 0.08]], label='2009 Claim: About 800 m', color='aqua', at=a('In 2009')),
    tx('Shot Down Lower?', 1500, 560, 42, 'aqua', at=a('shot down')),
    tx('Czech Aviation Authority:\n"Conspiracy Theory"', 1180, 640, 42, 'paper', at=a('conspiracy theory', -0.6)),
    tx('Evidence: Only Circumstantial', 1180, 770, 42, 'paper', at=a('circumstantial', -0.3)),
    tx('Vesna: No Memory of the Fall', 1180, 850, 42, 'paper', at=a('no memory', -0.3)),
    ico('ribbon', 1720, 760, 110, at=a('Guinness still')),
    tx('Record Still Listed', 1720, 900, 42, 'lemon', at=a('still lists')),
])

a = at('S35')
scene('S35', [
    dict(t='x009_curve', x=960, y=540, w=1080, h=480, kind='curve', xlabel='Distance Fallen', draw=[[0, 0], [a('plenty', 0.6), 1]], ident='curve',
         marks=[dict(f=0.45, label='450 m: Nearly Full Speed', at=a('Even eight'), dy=-50)], vline=dict(f=0.8, label='800 m', at=a('eight hundred', 0.2))),
    tx('Either Way: Full Speed', 960, 110, 72, 'lemon', at=a('Either way')),
    ch('stella', 1700, FLOOR, 260, [[0, 'thinking'], [a('and lived'), 'happy']], wear=STELLA_CAP(), hat=False, at=a('and lived', -1.0)),
])

a = at('S36')
PAN = [(480, 330), (1440, 330), (480, 765), (1440, 765)]
def panel(i, w_):
    x, y = PAN[i]
    return dict(t='rect', x=x, y=y, w=760, h=330, rx=30, fill='grid', stroke='paper', sw=3, at=a('side by side', -0.3 + 0.2 * i), until=a('secret', -0.2))
def spring_at(i):
    x, y = PAN[i]
    return dict(t='x009_spring', x=[[a('gave way'), x + 250], [a('secret', -0.2), 960]], y=[[a('gave way'), y + 150], [a('secret', -0.2), 820]], s=[[a('gave way'), 40]],
                scale=[[a('gave way'), 0.45], [a('secret', -0.2), 1.0]], squash=[[a('gave way'), 0], [a('gave way', 0.5), 0.6], [a('gave way', 1.0), 0.1]], at=a('gave way', -0.1 + 0.15 * i),
                **({'until': a('secret', -0.1)} if i else {}))
scene('S36', [
    panel(0, 'Pine trees'), dict(t='x009_pines', x=440, y=480, n=3, gap=150, s=50, at=a('Pine trees', -0.3), until=a('secret', -0.2)),
    dict(t='x009_ground', x=480, y=480, w=700, h=40, at=a('deep snow', -0.3), until=a('secret', -0.2)),
    panel(1, 'glass roof'), dict(t='x009_station', x=1440, y=380, scale=0.5, crack=[[a('glass roof'), 0], [a('glass roof', 0.8), 1]], at=a('glass roof', -0.3), until=a('secret', -0.2)),
    panel(2, 'canopy'), dict(t='x009_canopy', x=480, y=840, w=740, n=5, scale=0.55, base=False, at=a('canopy', -0.3), until=a('secret', -0.2)),
    panel(3, 'wooded slope'), dict(t='x009_ground', x=1440, y=830, w=700, h=120, tilt=12, at=a('wooded slope', -0.3), until=a('secret', -0.2)),
    tx('Nobody Stopped on Hard Ground in an Instant', 960, 545, 46, 'lemon', at=a('Nobody stopped'), until=a('secret', -0.2)),
    spring_at(0), spring_at(1), spring_at(2), spring_at(3),
    tx('The Secret', 960, 330, 110, 'lemon', at=a('secret'), enter='stamp', sfx=[[a('secret'), 'reveal', 3]]),
    tx('Something Gave Way', 960, 470, 60, 'paper', at=a('secret', 0.4)),
])

# =====================================================================================================
# 4. It's Not the Fall, It's the Stop
# =====================================================================================================
a = at('S37')
scene('S37', [
    ch('tess', 360, FLOOR, 330, [[0, 'happy'], [a('sudden stop'), 'excited'], [a('exactly right'), 'proud']], wear=TESS(), pose=[[0, None], [a('old joke'), 'point'], [a('exactly right'), None]]),
    dict(t='sign', x=760, y=820, s="It's Not the Fall\nThat Kills You...", color='grape', w=520, h=170, size=40, pole=260, at=a('not the fall', -0.3)),
    tx("...It's the Sudden Stop", 1400, 200, 66, 'lemon', at=a('sudden stop', -0.3)),
    dict(t='circle', x=1400, y=[[a('sudden stop'), 300], [a('at the end', 0.2), 700]], r=36, fill='paper', at=a('sudden stop'),
         opacity=[[a('at the end', 0.1), 1], [a('at the end', 0.3), 0]]),
    dict(t='x009_floor', x=1400, y=[[a('sudden stop'), 1200], [a('at the end', 0.2), 760]], w=700, at=a('sudden stop'), sfx=[[a('at the end', 0.2), 'impact', 2]]),
    tx('Exactly Right', 1400, 900, 60, 'aqua', at=a('exactly right'), enter='stamp'),
])

a = at('S38')
scene('S38', [
    CLOUDS(),
    ch('bo', [[0, 600], [1, 640]], [[0, -300], [a('Skydivers', 0.4), 480]], 260, [[0, 'happy'], [a('feel fine'), 'excited'], [a('What hurts'), 'worried']],
       pose=[[0, 'armsUp']], motion='float', wear=[hat('bo', 'roundhelmet')], hat=False, entrance='none'),
    ch('ollie', [[0, 940], [1, 900]], [[0, -400], [a('Skydivers', 0.8), 500]], 260, [[0, 'happy'], [a('feel fine'), 'excited'], [a('What hurts'), 'worried']],
       pose=[[0, 'armsUp']], motion='float', entrance='none'),
    tx("Falling Doesn't Hurt", 760, 120, 66, 'paper', at=a('Falling itself')),
    tx('Up to a Minute at Full Speed', 760, 880, 50, 'lemon', at=a('a minute', -0.5)),
    gauge(1560, 330, [[0, 200], [a('to zero', -0.1), 200], [a('to zero', 0.2), 0]], s=90, at=a('What hurts', -0.4)),
    dict(t='x009_floor', x=1560, y=[[a('to zero', -0.4), 1250], [a('to zero', 0.1), 640]], w=520, at=a('to zero', -0.4), ident='floor'),
    tx('200 to 0', 1560, 760, 50, 'flamingo', at=a('to zero')),
], bg='space')

a = at('S39')
scene('S39', [
    ch('bo', 260, FLOOR, 300, 'thinking', wear=[hat('bo', 'roundhelmet')], hat=False, pose=[[0, 'chin']]),
    ch('ollie', 1680, FLOOR, 280, [[0, 'thinking'], [a('distance'), 'amazed']]),
    tx('Not Speed.', 960, 220, 90, 'paper', at=a('not your speed')),
    tx('Distance.', 960, 340, 100, 'lemon', at=a("It's distance"), enter='stamp'),
    dict(t='x009_floor', x=960, y=760, w=900, at=0, ident='floor', opacity=0.5),
    dict(t='ruler', x=960, y=620, w=[[a('How far', -0.2), 40], [a('stopping', 0.3), 760]], label='Stopping Distance', color='aqua', at=a('How far', -0.2)),
])

a = at('S40')
EGG_Y = [[0, 160], [a('falling'), 160], [a('stone floor', -0.2), 650]]
scene('S40', [
    tx('Same Speed', 960, 110, 60, 'paper', at=a('same speed')),
    dict(t='x009_egg', x=560, y=EGG_Y, s=100, crack=[[a('stone floor'), 0], [a('stone floor', 0.6), 1]], at=a('two eggs', -0.2), sfx=[[a('stone floor'), 'impact', 2]]),
    dict(t='x009_floor', x=560, y=740, w=520, at=a('stone floor', -0.6)),
    tx('Stone Floor', 560, 860, 46, 'paper', at=a('stone floor')),
    dict(t='rect', x=560, y=930, w=8, h=30, rx=4, fill='red', at=a('fraction of a millimetre', -0.3)),
    tx('Stop: Under 1 mm', 560, 985, 38, 'flamingo', at=a('fraction of a millimetre', -0.3)),
    dict(t='x009_egg', x=1360, y=[[0, 160], [a('falling'), 160], [a('stone floor', -0.2), 610], [a('sinks', 0.6), 690]], s=100, at=a('two eggs')),
    dict(t='x009_pillow', x=1360, y=780, w=420, sink=[[a('sinks'), 0], [a('sinks', 0.8), 1]], at=a('The other', -0.6)),
    tx('Pillow', 1360, 860, 46, 'paper', at=a('pillow')),
    dict(t='rect', x=1360, y=930, w=[[a('few centimetres', -0.2), 8], [a('few centimetres', 0.6), 300]], h=30, rx=8, fill='aqua', at=a('few centimetres', -0.3)),
    tx('Stop: A Few cm', 1360, 985, 38, 'aqua', at=a('few centimetres')),
    ico('tick', 1590, 600, 70, at=a('survives')),
    tx('Spread Out', 960, 470, 70, 'lemon', at=a('spread out'), enter='stamp'),
])

a = at('S41')
scene('S41', [
    dict(t='bar', x=460, y=380, w=1000, h=56, f=[[a('Halve'), 0.8], [a('Halve', 0.7), 0.4]], label='Stopping Distance', val=[[0, '1x'], [a('Halve', 0.7), '1/2']], color='aqua', at=0),
    dict(t='bar', x=460, y=600, w=1000, h=56, f=[[a('double'), 0.3], [a('double', 0.7), 0.6]], label='Force', val=[[0, '1x'], [a('double', 0.7), '2x']], color='flamingo', at=a('Halve', -0.2)),
    tx('Halve the Distance, Double the Force', 960, 860, 60, 'lemon', at=a('double', 0.3)),
])

a = at('S42')
scene('S42', [
    ch('bo', 250, FLOOR, 300, [[0, 'thinking'], [a('fifty times'), 'happy'], [a("it's thousands"), 'shocked']], wear=BO_AVIATOR(), hat=False, pose=[[0, 'point']]),
    dict(t='x009_pines', x=250, y=480, n=2, gap=130, s=45, at=a('Alkemade', 0.2)),
    dict(t='x009_ground', x=250, y=470, w=320, h=40, at=a('Alkemade', 0.3)),
    name_tag('Nicholas Alkemade', 250, 960, at=a('Alkemade')),
    badge(1640, 110, at=a('own estimates')),
    tx('Our Rough Numbers', 960, 110, 60, 'paper', at=a('rough numbers')),
    dict(t='bar', x=560, y=320, w=1100, h=48, f=[[a('three metres'), 0], [a('fifty times', 0.5), 0.05]], label='Stopped Over 3 m (Branches, Snow)', val=[[0, ''], [a('fifty times'), 'About 50 g']], color='aqua', at=a('rough numbers', 0.3)),
    dict(t='bar', x=560, y=500, w=1100, h=48, f=[[a('one metre'), 0], [a('hundred and fifty', 0.5), 0.15]], label='Stopped Over 1 m', val=[[0, ''], [a('hundred and fifty'), 'About 150 g']], color='lemon', at=a('rough numbers', 0.6)),
    dict(t='bar', x=560, y=680, w=1100, h=48, f=[[a('frozen ground'), 0], [a("it's thousands", 0.6), 1]], more=True, label='Frozen Ground, a Few cm', val=[[0, ''], [a("it's thousands"), 'Thousands of g']], color='red', at=a('rough numbers', 0.9)),
    tx('g = Times the Force of Gravity', 1110, 880, 42, 'paper', at=a('force of gravity')),
])

a = at('S43')
SLED = [[0, 420], [a('rocket sled', -0.2), 420], [a('thousand kilometres', 0.4), 1240], [a('stopped', 0.5), 1300]]
scene('S43', [
    dict(t='line', x=0, y=860, dx=1920, dy=0, color='tangerine', w=8, at=0),
    tx('Survive 50 g?', 960, 140, 70, 'paper', at=0, until=a('1954', -0.2)),
    tx('1954', 960, 110, 60, 'lemon', at=a('1954')),
    ch('reggie', [[k, v + 60] for k, v in SLED], 820, 200, [[0, 'happy'], [a('rocket sled'), 'excited'], [a('stopped'), 'shocked'], [a('walked away'), 'happy']],
       wear=[hat('reggie', 'sledhelmet')], hat=False, entrance='none', motion=[[0, 'idle'], [a('stopped'), 'shake'], [a('walked away'), 'cheer']], at=0),
    dict(t='x009_sled', x=SLED, y=850, s=90, fire=[[0, 0], [a('rocket sled', -0.2), 0], [a('rocket sled'), 1], [a('stopped', -0.3), 1], [a('stopped'), 0]],
         brake=[[a('stopped', -0.2), 0], [a('stopped', 1.2), 1]], at=0, sfx=[[a('rocket sled'), 'fast', 2]]),
    name_tag('John Paul Stapp', 480, 960, at=a('John Paul')) | dict(until=a('rocket sled', 0.2)),
    dict(t='counter', **{'from': 0}, to=1017, x=960, y=230, suffix=' km/h', size=100, at=a('rocket sled'), secs=2.5, color='lemon'),
    tx('Stopped in About 1.4 s', 960, 340, 50, 'paper', at=a('stopped in')),
    tx('More Than 40 g', 960, 430, 60, 'flamingo', at=a('forty times'), enter='stamp'),
    tx('Walked Away (Bruised)', 1500, 560, 46, 'aqua', at=a('walked away')),
    ico('seatbelt', 420, 520, 110, at=a('seat belts', -0.2)),
    tx('Seat Belts', 420, 660, 44, 'paper', at=a('seat belts')),
    cap('US Air Force', at=a('John Paul')),
])

a = at('S44')
ITEMS = [('trees', 'trees'), ('snow', 'snow'), ('glass', 'glass'), ('seats', 'spinning row'), ('slope', 'a slope')]
els = []
for i, (k, w_) in enumerate(ITEMS):
    x = 300 + i * 330
    if k == 'trees': els.append(dict(t='x009_pines', x=x, y=400, n=1, s=70, at=a(w_, -0.2)))
    if k == 'snow': els.append(dict(t='x009_ground', x=x, y=370, w=240, h=60, at=a(w_, -0.2)))
    if k == 'glass': els.append(dict(t='x009_station', x=x, y=390, scale=0.22, at=a(w_, -0.2)))
    if k == 'seats': els.append(dict(t='x009_seats', x=x, y=350, s=60, at=a(w_, -0.2)))
    if k == 'slope': els.append(dict(t='x009_ground', x=x, y=370, w=240, h=80, tilt=15, at=a(w_, -0.2), ident='slope1'))
    els.append(dict(t='x009_spring', x=x, y=500, s=40, squash=[[a('making the stop longer'), 0], [a('making the stop longer', 0.6), 0.6], [a('making the stop longer', 1.2), 0]], at=a('ways of making', 0.1 * i)))
scene('S44', els + [
    tx('All Ways to Make the Stop Longer', 960, 120, 62, 'lemon', at=a('ways of making')),
    dict(t='x009_ground', x=760, y=720, w=1400, h=200, tilt=12, at=a('A slope is', -0.3)),
    dict(t='circle', x=[[a('at an angle'), 260], [a('slide'), 600], [a('many metres'), 1300]], y=[[a('at an angle'), 560], [a('slide'), 676], [a('many metres'), 820]], r=40, fill='flamingo', at=a('You hit', -0.2)),
    gauge(1620, 760, [[a('slide'), 200], [a('many metres', 0.6), 20]], s=70, at=a('You hit')),
    tx('Speed Bleeds Away', 1620, 1000, 44, 'paper', at=a('bleeds away')),
])

a = at('S45')
PLF = ['balls of the feet', 'calf', 'thigh', 'hip', 'the back']
scene('S45', [
    ch('bo', [[0, 520], [a('Soldiers'), 520], [a('balls of the feet'), 560], [a('the back'), 760]], [[0, -200], [a('balls of the feet', -0.4), FLOOR]], 300,
       [[0, 'happy'], [a('calf'), 'excited'], [a('five places'), 'proud']], wear=[hat('bo', 'roundhelmet')], hat=False, entrance='none',
       rot=[[a('calf'), 0], [a('hip'), -40], [a('the back'), -70], [a('Instead of one', 0.6), 0]], motion=[[0, 'float'], [a('balls of the feet'), 'idle']]),
    dict(t='x009_chute', x=[[0, 520], [a('Soldiers'), 520], [a('balls of the feet'), 560]], y=[[0, -200], [a('balls of the feet', -0.4), FLOOR - 220]], s=80,
         open=[[a('balls of the feet', -0.4), 1], [a('balls of the feet', 0.6), 0.1]], opacity=[[a('balls of the feet'), 1], [a('calf'), 0]], at=0),
    dict(t='line', x=200, y=FLOOR + 4, dx=1000, dy=0, color='paper', w=4, at=0),
    tx('Parachute Landing Roll', 960, 120, 64, 'lemon', at=a('Soldiers')),
    dict(t='chips', x=1520, y=300, items=['1. Feet', '2. Calf', '3. Thigh', '4. Hip', '5. Back'], vertical=True, gap=110, size=46,
         on=[[a(w_, -0.1), i] for i, w_ in enumerate(PLF)] + [[a(PLF[-1], 0.3), 5]], at=a(PLF[0], -0.2)),
    tx('One Stop, Spread Over Five', 960, 980, 50, 'aqua', at=a('five places')),
])

a = at('S46')
scene('S46', [
    tx('What If the Stop Is Very Short?', 960, 200, 80, 'lemon', at=a('flip it', -0.4)),
    dict(t='x009_spring', x=960, y=760, s=160, squash=[[a('long, soft'), 0], [a('long, soft', 0.6), 0.2], [a('what happens', -0.4), 0.2], [a('what happens', 0.5), 1]],
         flat=[[a('what happens', 0.5), 0], [a('very, very short', 0.2), 1]], at=0, sfx=[[a('very, very short'), 'impact', 3]]),
    tx('Long, Soft Stop', 960, 400, 54, 'aqua', at=a('long, soft'), until=a('what happens', 0.2)),
    tx('Very Short Stop', 960, 400, 60, 'red', at=a('what happens', 0.6), enter='stamp'),
])

# =====================================================================================================
# 5. The Tiny Fall
# =====================================================================================================
a = at('S47')
scene('S47', [
    dict(t='x009_room', x=960, y=FLOOR, w=1800, at=0),
    dict(t='x009_rug', x=1110, y=FLOOR, w=460, lift=[[0, 0], [a('trips again', -0.4), 1]], at=0),
    ch('ollie', [[0, 560], [a('trips again', -0.2), 880]], FLOOR, 300, [[0, 'happy'], [a('trips'), 'shocked']],
       motion=[[0, 'walk'], [a('trips again', -0.2), 'still']], rot=[[a('trips', -0.1), 0], [a('trips', 1.0), 22]], pose=[[0, None], [a('trips'), 'armsUp']]),
    tx('Back to the Living Room', 960, 140, 66, 'lemon', at=a('Back to')),
])

a = at('S48')
scene('S48', [
    dict(t='line', x=100, y=FLOOR + 4, dx=1720, dy=0, color='paper', w=5, at=0),
    tx('About 1.5 m', 300, 560, 44, 'lemon', at=a('one and a half')),
    dict(t='x009_height', x=420, y=FLOOR, h=340, at=a('one and a half', -0.3)),
    ch('ollie', 560, FLOOR, 300, [[0, 'worried'], [a('small fall'), 'thinking']], rot=[[0, 22], [0.08, 0]]),
    ch('reggie', [[0, 2200], [a('Reggie shows', -0.3), 1000]], FLOOR, 330, [[0, 'happy'], [a('topples'), 'shocked']], hat=False,
       rot=[[a('topples'), 0], [a('like a tree', 0.6), 80]], entrance='none', opacity=[[a('falling tree', -0.3), 1], [a('falling tree'), 0]]),
    dict(t='rect', x=1500, y=[[0, 760]], w=26, h=280, rx=8, fill='#8F95B2', at=a('stone', -0.4)),
    icon('rock', 1500, [[a('topples'), 590], [a('like a tree', 0.7), 880]], 80, at=a('stone', -0.3), opacity=[[a('falling tree', -0.3), 1], [a('falling tree'), 0]]),
    tx('Head: About 25 km/h', 900, 420, 46, 'flamingo', at=a('moves faster')),
    tx('Stone: About 20 km/h', 1560, 340, 46, 'paper', at=a('a stone dropped')),
    tx('Topples Like a Tree', 1260, 160, 66, 'lemon', at=a('topples')),
    badge(1260, 520, at=a('moves faster', 0.5)),
])

a = at('S49')
scene('S49', [
    gauge(700, 520, [[0, 0], [a('twenty five', -0.3), 0], [a('twenty five', 0.5), 25]], s=160, at=0),
    tx('About 25 km/h', 700, 150, 72, 'lemon', at=a('twenty five')),
    badge(700, 910, at=a('simple model')),
    tx('Real Falls Vary a Lot', 700, 975, 40, 'paper', at=a('vary a lot')),
    dict(t='x009_gauge', x=1350, y=520, v=200, s=110, at=a('nowhere near', -0.2), ident='gauge_ghost', opacity=0.5),
    tx('Nowhere Near 200', 1350, 860, 52, 'paper', at=a('nowhere near')),
    tx('But Think About the Stop...', 1350, 980, 46, 'aqua', at=a('think about the stop')),
])

a = at('S50')
scene('S50', [
    dict(t='x009_head', x=560, y=[[0, 300], [a("doesn't give", -0.3), 300], [a("doesn't give", 0.3), 490]], s=100, floor=True, at=0),
    tx("A Hard Floor Doesn't Give", 560, 100, 56, 'paper', at=a('hard floor')),
    dict(t='rect', x=560, y=760, w=12, h=40, rx=4, fill='red', at=a('about a centimetre', -0.3)),
    tx('Stop: About 1 cm', 560, 840, 44, 'flamingo', at=a('about a centimetre')),
    dict(t='bar', x=1060, y=420, w=760, h=52, f=[[a('few hundred'), 0], [a('few hundred', 0.6), 1]], more=True, label='Peak Force on the Head', val=[[0, ''], [a('few hundred'), 'A Few Hundred g']], color='red', at=a('peak', -0.3)),
    tx('For a Few Thousandths of a Second', 1440, 600, 44, 'paper', at=a('thousandths')),
    badge(1440, 700, at=a('same rough physics')),
])

a = at('S51')
scene('S51', [
    dict(t='x009_ground', x=480, y=820, w=760, h=200, kind='snow', at=0),
    ch('bo', 480, 820, 260, [[0, 'happy']], wear=BO_AVIATOR(), hat=False, at=0),
    tx('Whole Body, Trees + Snow', 480, 190, 46, 'paper', at=a('whole body')),
    dict(t='bar', x=120, y=300, w=720, h=48, f=[[a('around fifty', -0.2), 0], [a('around fifty', 0.5), 0.1]], label='', val=[[a('around fifty'), 'About 50 g']], color='aqua', at=a('whole body')),
    dict(t='x009_head', x=1440, y=640, s=70, floor=True, at=0),
    tx('Head on a Hard Floor', 1440, 190, 46, 'paper', at=a('a head hitting')),
    dict(t='bar', x=1080, y=300, w=720, h=48, f=[[a('harsher stop', -0.6), 0], [a('harsher stop', 0.3), 0.9]], label='', val=[[a('harsher stop'), 'A Few Hundred g']], color='red', at=a('a head hitting')),
    tx('Harsher Stop', 1440, 940, 60, 'lemon', at=a('harsher stop'), enter='stamp'),
    badge(960, 110, at=a('rough picture')),
])

a = at('S52')
scene('S52', [
    ch('tess', 1620, FLOOR, 330, [[0, 'thinking'], [a('lesson holds'), 'happy'], [a('how suddenly'), 'excited']], wear=TESS(), pose=[[0, 'chin'], [a('lesson holds'), 'point']]),
    dict(t='sign', x=1200, y=700, s='To Be Fair', color='grape', w=320, h=110, pole=200, at=a('To be fair', -0.2), until=a('how far you fall', -0.5)),
    tx('A Short Hit Is Not a Long One', 640, 260, 48, 'paper', at=a('very short hit')),
    tx('A Head Is Not a Whole Body', 640, 360, 48, 'paper', at=a('head is not')),
    tx('Not How Far You Fall...', 760, 560, 64, 'paper', at=a('how far you fall')),
    tx("It's How Suddenly You Stop", 760, 680, 76, 'lemon', at=a('how suddenly'), enter='stamp', sfx=[[a('how suddenly'), 'reveal', 3]]),
])

a = at('S53')
scene('S53', [
    dict(t='counter', **{'from': 0}, to=842000, x=960, y=140, size=110, at=a('Worldwide'), secs=2.5, color='lemon'),
    tx('Deaths From Falls a Year', 960, 240, 48, 'paper', at=a('falls kill')),
    dict(t='bar', x=360, y=420, w=1200, h=48, f=[[a('second biggest'), 0], [a('road traffic', 0.4), 1]], label='1. Road Injuries', color='paper', at=a('falls kill', 0.5)),
    dict(t='bar', x=360, y=540, w=1200, h=48, f=[[a('second biggest'), 0], [a('second biggest', 0.6), 0.6]], label='2. Falls', color='flamingo', at=a('falls kill', 0.8)),
    tx('Accidental Injury Deaths, Worldwide', 960, 640, 38, 'paper', at=a('accidental')),
    dict(t='x009_dots', x=960, y=850, cols=20, rows=4, gap=40, hats=[[a('seven in ten'), 0], [a('sixty or older'), 0.7]], at=a('seven in ten', -0.4)),
    tx('7 in 10: Aged 60+', 1640, 850, 46, 'lemon', at=a('sixty or older')),
    cap('WHO, falls fact sheet (2023 data)', at=a('Worldwide')),
])

a = at('S54')
scene('S54', [
    dict(t='x009_map', kind='usa', x=620, y=520, w=860, h=520, draw=[[0, 0], [a('United States', 0.8), 1]], at=0, until=a('Australian', -0.2)),
    tx('USA, 2023', 620, 140, 60, 'lemon', at=a('United States'), until=a('Australian', -0.2)),
    tx('About 41,400 Older Adults\nDied From Falls', 620, 880, 48, 'paper', at=a('forty one thousand'), until=a('Australian', -0.2)),
    tx('Leading Cause of\nInjury Death, 65+', 1460, 260, 50, 'paper', at=a('leading cause'), until=a('Australian', -0.2)),
    dict(t='x009_curve', x=1460, y=600, w=520, h=300, kind='line', bend=0, draw=[[a('keeps rising', -0.3), 0], [a('keeps rising', 1.0), 0.6]], termLabel=False,
         xlabel='Years', ylabel='Death Rate', at=a('keeps rising', -0.4), until=a('Australian', -0.2)),
    cap('CDC (2023 data)', at=a('United States')),
    dict(t='x009_map', kind='australia', x=620, y=520, w=700, h=560, draw=[[a('Australian'), 0], [a('Australian', 1.2), 1]], at=a('Australian', -0.2)),
    tx('Australia', 620, 140, 60, 'lemon', at=a('Australian')),
    dict(t='x009_dots', x=1340, y=560, cols=3, rows=1, gap=150, hats=1, tilt=[[a('A trip'), 0], [a('a stumble', 0.4), 1]], fill=[[a('three in five', -0.5), 0], [a('three in five', 1.4), 1]], at=a('three in five', -0.3)),
    dict(t='x009_dots', x=1715, y=560, cols=2, rows=1, gap=150, hats=1, dim=1, fill=[[a('three in five', -0.5), 0], [a('three in five', 1.4), 1]], at=a('three in five', -0.3)),
    tx('3 in 5 Fell on Flat Ground', 1450, 760, 50, 'paper', at=a('flat ground')),
    tx('Trip, Slip, Stumble', 1450, 860, 50, 'lemon', at=a('A trip')),
    cap('AIHW, Falls in older Australians 2019-20', at=a('Australian')),
])

a = at('S55')
scene('S55', [
    tx('57,000+ Falls From Standing', 960, 140, 64, 'paper', at=a('fifty seven')),
    dict(t='bar', x=520, y=420, w=900, h=56, f=[[a('Those aged', -0.2), 0], [a('three times', -0.6), 0.33]], label='Under 70', val=[[0, ''], [a('three times', -0.6), '1.5% Died']], color='aqua', at=a('One big study', 0.2)),
    dict(t='bar', x=520, y=600, w=900, h=56, f=[[a('three times', -0.3), 0], [a('three times', 0.5), 1]], label='70 or Older', val=[[0, ''], [a('three times', 0.5), '4.5% Died']], color='flamingo', at=a('One big study', 0.5)),
    tx('About 3x', 960, 820, 100, 'lemon', at=a('three times'), enter='stamp'),
    cap('Cheng et al., Journal of Trauma (2010), via URMC', at=a('One big study')),
])

# =====================================================================================================
# 6. Why Tiny Falls Are So Dangerous
# =====================================================================================================
def grandpa(fade_at=None):
    if fade_at is None: return GRANDPA()
    a0 = fade_at
    return [hat('ollie', 'beanie', o=[[a0, 0], [a0 + 0.04, 1]], drop=[[a0, -160], [a0 + 0.04, 0]]),
            dict(specs('ollie'), o=[[a0 + 0.03, 0], [a0 + 0.07, 1]], drop=[[a0 + 0.03, -120], [a0 + 0.07, 0]]),
            wear('cane', 'body', dx=86, dy=20, o=[[a0 + 0.06, 0], [a0 + 0.1, 1]], drop=[[a0 + 0.06, -120], [a0 + 0.1, 0]])]

a = at('S56')
CARDS = [('1. Head', 'Three reasons'), ('2. Bones', 'Three reasons'), ('3. Falling\nMore', 'Three reasons')]
scene('S56', [
    ch('ollie', 420, FLOOR, 320, [[0, 'happy'], [a('Grandpa Ollie'), 'proud']], hat=False, wear=grandpa(a('Grandpa Ollie', -0.3))),
    name_tag('Grandpa Ollie', 420, 960, at=a('Grandpa Ollie', 0.4)),
    tx('Why Are Tiny Falls So Dangerous?', 960, 130, 70, 'lemon', at=a('Why are')),
    *[dict(t='rect', x=900 + i * 330, y=480, w=290, h=200, rx=26, fill='grid', stroke='paper', sw=4, at=a('Three reasons', 0.3 * i)) for i in range(3)],
    *[tx(n, 900 + i * 330, 480, 44, 'paper', at=a('Three reasons', 0.3 * i + 0.1)) for i, (n, _) in enumerate(CARDS)],
])

a = at('S57')
scene('S57', [
    ch('ollie', [[0, 420], [a('they walk'), 420], [a('say they', 0.4), 560]], FLOOR, 320,
       [[0, 'neutral'], [a('seems fine'), 'happy'], [a('Minutes or hours'), 'worried'], [a('they collapse'), 'sad']], hat=False, wear=GRANDPA(),
       pose=[[0, None], [a('seems fine'), 'wave'], [a('Meanwhile'), None]], motion=[[0, 'idle'], [a('they walk'), 'walk'], [a('say they', 0.4), 'idle'], [a('they collapse'), 'still']],
       rot=[[a('they collapse'), 0], [a('they collapse', 0.8), -10]]),
    dict(t='bubble', x=700, y=420, w=300, h=150, tail=-1, at=a('seems fine'), until=a('Meanwhile')),
    tx("I'm Okay!", 700, 420, 46, 'paper', at=a('seems fine', 0.2), until=a('Meanwhile')),
    tx('Reason 1: The Head', 1340, 110, 62, 'lemon', at=0),
    dict(t='x009_head', x=1340, y=520, s=120, bleed=[[a('collecting'), 0], [a('Minutes or hours', 0.5), 0.9]], at=a('tear a blood vessel', -0.4)),
    tx('Epidural Haematoma', 1340, 830, 50, 'paper', at=a('epidural')),
    tx('"Talk and Die"', 1340, 910, 56, 'flamingo', at=a('talk and die')),
    dict(t='clock', x=1720, y=260, r=70, color='paper', speed=8, at=a('Minutes or hours', -0.2)),
])

a = at('S58')
KX = [[0, 700], [a('walked back'), 700], [a('walked back', 2.2), 1350]]
scene('S58', [
    dict(t='x009_ground', x=960, y=860, w=2400, h=400, kind='snow', tilt=-4, at=0),
    dict(t='sign', x=300, y=820, s='Beginners', color='aqua', w=300, h=100, pole=220, at=0),
    ico('hut', 1560, 800, 140, at=a('her hotel', -0.6)),
    tx('Hotel', 1560, 640, 40, 'paper', at=a('her hotel', -0.4)),
    ch('kiki', KX, [[0, 860], [a('fell', 0.1), 860], [a('fell', 0.7), 900], [a('joked'), 900], [a('joked', 0.6), 860]], 300,
       [[0, 'happy'], [a('fell'), 'confused'], [a('joked'), 'happy'], [a('ambulance'), 'worried']], hat=False, wear=[hat('kiki', 'skihat')],
       rot=[[a('fell'), 0], [a('fell', 0.6), -8], [a('joked', 0.4), 0]], motion=[[0, 'idle'], [a('walked back'), 'walk'], [a('walked back', 2.2), 'idle']]),
    name_tag('Natasha Richardson', 700, 960, at=a('Natasha'), until=a('walked back')),
    tx('2009, Ski Lesson', 960, 120, 60, 'lemon', at=a('In 2009')),
    tx('About 2 Hours Later: Ambulance', 960, 230, 52, 'paper', at=a('About two hours'), until=a('Two days later', -0.2)),
    tx('2 Days Later: Epidural Haematoma', 960, 230, 52, 'paper', at=a('Two days later')),
    tx('She Was 45', 960, 330, 52, 'paper', at=a('forty five', -0.3)),
    cap('ABC News; Scientific American (2009)', at=a('In 2009')),
])

a = at('S59')
scene('S59', [
    ico('hospital', 480, 460, 170, at=a('fast surgery', -0.3)),
    ico('tick', 620, 360, 70, at=a('recover well')),
    tx('Fast Surgery: Most Recover Well', 480, 720, 46, 'aqua', at=a('recover well')),
    ico('headache', 1100, 380, 90, at=a('bad headache')), tx('Bad Headache', 1450, 380, 46, 'paper', at=a('bad headache')),
    ico('zzz', 1100, 540, 90, at=a('sleepiness')), tx('Sleepiness', 1450, 540, 46, 'paper', at=a('sleepiness')),
    ico('question', 1100, 700, 90, at=a('confusion')), tx('Confusion', 1450, 700, 46, 'paper', at=a('confusion')),
    stamp('Emergency', 1300, 900, at=a('knock to the head'), color='red', size=90),
    cap('UChicago Medicine', at=a('fast surgery')),
])

a = at('S60')
scene('S60', [
    dict(t='x009_head', x=480, y=480, s=100, gap=1, bleed=[[a('subdural'), 0], [a('over weeks', 1.0), 0.6]], at=0, until=a('With age', 0.2)),
    tx('Subdural Haematoma', 480, 120, 54, 'paper', at=a('subdural'), until=a('With age', 0.2)),
    icon('calendar', 980, 480, 140, at=a('over weeks', -0.3), until=a('With age', 0.2)),
    tx('Builds Over Weeks', 980, 640, 44, 'lemon', at=a('over weeks'), until=a('With age', 0.2)),
    dict(t='x009_head', x=420, y=480, s=75, gap=0, at=a('With age', 0.2), until=a('blood thinners', -0.3)),
    tx('Younger', 420, 720, 44, 'paper', at=a('With age', 0.3), until=a('blood thinners', -0.3)),
    dict(t='x009_head', x=[[a('blood thinners', -0.4), 960], [a('blood thinners', 0.8), 640]], y=480, s=75, gap=[[a('smaller'), 0], [a('extra space'), 1]], bleed=[[a('forty times', -0.2), 0], [a('forty times', 1.4), 0.8]], at=a('With age', 0.4)),
    tx('Older: Extra Space', 960, 720, 44, 'lemon', at=a('extra space'), until=a('blood thinners', -0.3)),
    ico('bottle', 1500, 420, 130, at=a('blood thinners', -0.2)),
    tx('Blood Thinners', 1500, 600, 46, 'paper', at=a('blood thinners')),
    tx('About 40x the Risk\n(Warfarin)', 1500, 740, 50, 'lemon', at=a('forty times')),
    cap('Uno et al., Neurologia medico-chirurgica (2017)', at=a('forty times')),
    tx('Falls: No. 1 Cause of Brain Injury\nin Older Adults', 760, 900, 52, 'flamingo', at=a('most common cause')),
])

a = at('S61')
scene('S61', [
    tx('Reason 2: Bones', 960, 110, 62, 'lemon', at=0),
    dict(t='x009_honey', x=480, y=440, s=90, sparse=0, at=a('bones', -0.3)),
    tx('Healthy', 480, 640, 44, 'paper', at=a('bones')),
    dict(t='x009_honey', x=1000, y=440, s=90, sparse=[[a('lose their strength'), 0], [a('lose their strength', 1.0), 1]], at=a('With age')),
    tx('Osteoporosis', 1000, 640, 50, 'flamingo', at=a('osteoporosis')),
    dict(t='arrow', x=1500, y=260, dx=0, dy=[[a('standing height'), 0], [a('standing height', 0.6), 300]], color='lemon', w=12, at=a('standing height', -0.2)),
    dict(t='x009_xray', kind='hip', x=1500, y=700, s=110, crack=[[a('break in a fall', 0.2), 0], [a('break in a fall', 0.8), 1]], at=a('break in a fall', -0.3)),
    tx('Breaks From Standing Height', 1500, 920, 44, 'paper', at=a('standing height')),
    cap('NIAMS, osteoporosis', at=a('osteoporosis')),
])

a = at('S62')
scene('S62', [
    tx('A Broken Hip', 960, 110, 62, 'lemon', at=0),
    dict(t='x009_dots', x=600, y=360, cols=5, rows=1, gap=130, hats=1, lit=[[a('one in five'), 1], [a('die within a year'), 0.8]], dim=[[a('die within a year'), 0], [a('die within a year', 0.5), 1]],
         fill=[[a('one in five', -0.3), 0], [a('one in five', 0.5), 1]], at=a('one in five', -0.4)),
    tx('About 1 in 5 Die Within a Year', 600, 520, 50, 'paper', at=a('die within a year')),
    cap('Downey et al., World J Orthop (2019)', at=a('die within a year')),
    dict(t='x009_bed', x=1340, y=FLOOR, w=600, at=0),
    ch('ollie', 1300, [[0, FLOOR], [a('the surgery', -0.4), FLOOR], [a('the surgery', 0.4), FLOOR - 90]], 260, [[0, 'worried'], [a('time in bed'), 'sad']], hat=False, wear=GRANDPA()[:2],
       rot=[[a('the surgery', -0.4), 0], [a('the surgery', 0.4), -80]], motion=[[0, 'idle'], [a('the surgery', 0.4), 'still']]),
    icon('heart', 1020, 720, 80, at=a('other health problems')),
    ico('hospital', 1160, 640, 70, at=a('the surgery')),
    icon('calendar', 1540, 640, 80, at=a('time in bed')),
    ico('pill', 1680, 720, 70, at=a('complications')),
    tx('Not the Bone Itself', 600, 680, 46, 'aqua', at=a('Often not')),
    tx('Tips the Balance', 1340, 960, 46, 'lemon', at=a('tip the balance')),
])

a = at('S63')
RISK = [('legweak', 'Weaker muscles', 'Weaker Muscles'), ('balance', 'balance problems', 'Balance'), ('eyechart', 'poorer eyesight', 'Eyesight'), ('pill', 'medicines', 'Dizzy Medicines')]
els = []
for i, (k, w_, lab) in enumerate(RISK):
    x = 1080 + (i % 2) * 460; y = 330 + (i // 2) * 330
    els += [ico(k, x, y, 90, at=a(w_, -0.2)), tx(lab, x, y + 110, 40, 'paper', at=a(w_))]
scene('S63', [dict(t='x009_bed', x=1340, y=FLOOR, w=600, opacity=[[0, 1], [0.1, 0]], at=0, nokey=True)] + els + [
    tx('Reason 3: Falling Gets More Likely', 960, 110, 62, 'lemon', at=0),
    ch('ollie', 440, FLOOR, 320, [[0, 'sad'], [a('Weaker'), 'worried'], [a('More falls'), 'scared']], hat=False, wear=GRANDPA(), rot=[[0, -80], [0.12, 0]], motion='idle'),
    tx('More Falls', 1310, 960, 50, 'flamingo', at=a('More falls')),
    dict(t='counter', **{'from': 1}, to=5, x=1600, y=960, size=60, at=a('More falls'), secs=2.4, color='flamingo'),
    cap('CDC STEADI', at=a('Weaker')),
])

a = at('S64')
scene('S64', [
    dict(t='rect', x=500, y=520, w=780, h=640, rx=36, fill='grid', stroke='paper', sw=4, at=0),
    dict(t='rect', x=1420, y=520, w=780, h=640, rx=36, fill='grid', stroke='paper', sw=4, at=0),
    ch('stella', 420, 720, 230, [[0, 'happy']], hat=False, wear=STELLA_CAP(), at=a('survivors', -0.2)),
    dict(t='x009_spring', x=610, y=720, s=60, squash=[[a('stop was long'), 0], [a('stop was long', 0.5), 0.6], [a('stop was long', 1.0), 0]], at=a('survivors')),
    tx('Long Stop', 500, 300, 56, 'aqua', at=a('stop was long')),
    ch('ollie', 1320, 720, 230, [[0, 'worried']], hat=False, wear=GRANDPA()),
    dict(t='x009_floor', x=1440, y=740, w=640, at=a('living room fall')),
    tx('Short Stop', 1420, 300, 56, 'red', at=a('stop is short')),
    tx('+ Fragile Body', 1420, 380, 50, 'flamingo', at=a('fragile')),
    tx('?', 960, 540, 200, 'lemon', at=0, until=a('solved', -0.1), enter='stamp'),
    ico('tick', 960, 540, 110, at=a('solved'), sfx=[[a('solved'), 'reveal', 3]]),
    tx('Paradox Solved', 960, 890, 60, 'lemon', at=a('solved', 0.2)),
])

# =====================================================================================================
# 7. The Danger We Don't See
# =====================================================================================================
a = at('S65')
scene('S65', [
    dict(t='x009_news', x=520, y=500, s=80, title='Plane Crash!', at=a('plane makes the news', -0.4), until=a('So our brains', -0.2)),
    dict(t='x009_dots', x=520, y=900, cols=14, rows=3, gap=38, fill=[[a('news'), 0], [a('news', 1.0), 1]], at=a('news')),
    ico('bath', 1440, 560, 110, at=a('in a bathroom', -0.2), until=a('So our brains', -0.2)),
    tx('Nobody Looks', 1440, 700, 44, 'paper', at=a("doesn't"), until=a('So our brains', -0.2)),
    dict(t='x009_balance', x=1440, y=380, tilt=[[a('heights are dangerous'), 0], [a('heights are dangerous', 0.6), -1], [a('ordinary ones', -0.3), -1], [a('ordinary ones', 0.6), 1]],
         L='Heights', Rt='Floors', at=a('So our brains', -0.2), sfx=[[a('ordinary ones', 0.3), 'impact', 2]]),
    tx('Scared of the Wrong Falls', 960, 110, 66, 'lemon', at=a('wrong falls')),
    tx('Ordinary Falls Kill the Most', 1440, 990, 46, 'lemon', at=a('ordinary ones')),
])

a = at('S66')
TOP = [('taichi', 'tai chi', 'Strength + Balance'), ('bottle', 'checking medicines', 'Medicine Check'), ('eyechart', 'eye test', 'Eye Test'), ('scan', 'weak bones', 'Bone Check')]
els = []
for i, (k, w_, lab) in enumerate(TOP):
    x = 300 + i * 440
    els += [ico(k, x, 230, 80, at=a(w_, -0.3)), tx(lab, x, 350, 38, 'paper', at=a(w_, -0.1))]
scene('S66', els + [
    ch('ollie', 760, FLOOR, 300, [[0, 'happy'], [a('tai chi'), 'proud'], [a('brighter lights'), 'excited']], hat=False, wear=GRANDPA()[:2],
       pose=[[0, None], [a('tai chi'), 'armsUp'], [a('A doctor'), None]], motion=[[0, 'idle'], [a('tai chi'), 'slow'], [a('A doctor'), 'idle']]),
    dict(t='x009_rug', x=[[a('rails'), 1060], [a('rails', 2.0), 1960]], y=FLOOR, w=420, roll=[[a('loose rugs'), 0], [a('loose rugs', 1.0), 1]], at=0),
    ch('kiki', [[0, 2200], [a('safer home', -1.2), 2200], [a('loose rugs', -0.2), 1340], [a('rails'), 1340], [a('rails', 2.0), 2240]], FLOOR, 280,
       [[0, 'happy'], [a('loose rugs'), 'proud']], hat=True, entrance='none',
       motion=[[0, 'idle'], [a('safer home', -1.2), 'walk'], [a('loose rugs', -0.2), 'idle'], [a('rails'), 'walk']]),
    dict(t='x009_grab', x=1500, y=560, w=260, at=a('grab bars', -0.2)),
    tx('Grab Bars', 1500, 480, 38, 'paper', at=a('grab bars')),
    dict(t='x009_stairs', x=340, y=FLOOR, scale=0.7, rails=[[a('rails'), 0], [a('both sides', 0.6), 1]], at=a('rails', -0.3)),
    ico('bulb', 1760, 640, 80, at=a('brighter lights')),
    tx('Many Home Falls Can Be Prevented', 960, 100, 56, 'lemon', at=a('good news')),
    cap('CDC, falls prevention', at=a('tai chi')),
])

a = at('S67')
scene('S67', [
    dict(t='x009_grab', x=960, y=560, w=520, medal=[[a('grab bar'), 0], [a('grab bar', 1.0), 1]], at=0, scale=1.4),
    ch('ollie', 1520, FLOOR, 300, [[0, 'neutral'], [a('grab bar'), 'proud']], hat=False, wear=GRANDPA()[:2], pose=[[0, None], [a('grab bar'), 'point']]),
    tx('Not a Dramatic Video', 960, 130, 56, 'paper', at=a('dramatic video'), until=a('our opinion', -0.2)),
    badge(960, 130, at=a('our opinion'), s='our opinion'),
    tx('Probably Saved More Lives Than\nEvery Miracle Landing', 960, 850, 52, 'lemon', at=a('saved more lives')),
])

# =====================================================================================================
# 8. Outro
# =====================================================================================================
a = at('S68')
scene('S68', [
    CLOUDS(m=[[0, 1], [a('sky stops', 0.6), 1], [a('Very rarely', -0.2), 1]], o=[[0, 1], [a('can a tiny fall', -0.6), 1], [a('can a tiny fall'), 0]]),
    ch('stella', 480, [[0, -260], [0.06, 460]], 240, [[0, 'scared'], [a('Very rarely'), 'happy']], hat=False, wear=STELLA_CAP(), motion='tumble', entrance='none',
       opacity=[[a('can a tiny fall', -0.4), 1], [a('can a tiny fall'), 0]]),
    gauge(840, 300, 200, s=60, at=a('few hundred metres', -0.4), until=a('can a tiny fall')),
    tx('The Worst Fall: Very Rarely Survived', 960, 100, 52, 'lemon', at=a('worst fall'), until=a('can a tiny fall')),
    tx('Past a Few Hundred Metres,\nthe Sky Stops Making It Worse', 1300, 520, 48, 'lemon', at=a('few hundred metres'), until=a('can a tiny fall')),
    ch('ollie', 1300, FLOOR, 280, [[0, 'worried'], [a('call your grandparents'), 'happy']], hat=False, wear=GRANDPA()[:2], at=a('can a tiny fall', -0.2), ident='grandpa',
       pose=[[0, None], [a('that rug'), 'point']]),
    dict(t='x009_floor', x=1300, y=FLOOR + 10, w=700, at=a('can a tiny fall', -0.5)),
    tx('Can a Tiny Fall Kill You? Yes.', 960, 100, 52, 'paper', at=a('can a tiny fall', 0.2), until=a('the stop is short', -0.8)),
    tx('A Tiny Fall: The Stop Is Short', 960, 100, 52, 'paper', at=a('the stop is short', -0.6)),
    ch('bo', 520, FLOOR, 260, [[0, 'happy']], at=a('call your grandparents', -0.4), wear=[wear('phone', 'body', dx=60, dy=-40)]),
    ico('phone', 1450, 560, 60, at=a('call your grandparents')),
    dict(t='x009_rug', x=1660, y=FLOOR, w=300, lift=1, at=a('that rug', -0.2)),
    tx('Call Your Grandparents', 960, 230, 60, 'lemon', at=a('call your grandparents')),
])

a = at('S69')
scene('S69', [
    tx('Next Time: The Supervolcano Under Yellowstone', 960, 110, 60, 'lemon', at=a('next time', -0.2)),
    dict(t='rect', x=960, y=400, w=620, h=340, rx=24, fill='grid', stroke='paper', at=a('next time')),
    ico('volcano', 960, 420, 160, at=a('supervolcano', -0.2)),
    tx('Next Video', 960, 270, 40, 'paper', at=a('next time')),
    dict(t='circle', x=960, y=740, r=96, fill='grid', stroke='lemon', w=6, at=a('Subscribe', -0.2)), tx('Subscribe', 960, 740, 36, 'lemon', at=a('Subscribe', -0.1)),
    dict(t='ring', x=960, y=740, r=112, n=20, secs=0.8, color='lemon', pulse=[[a('Subscribe'), 0], [a('Subscribe', 0.6), 1], [1, 0.4]], at=a('Subscribe')),
    ch('tess', 220, FLOOR, 260, 'happy', wear=TESS(), pose=[[0, 'wave']], at=a('Subscribe', -0.8)),
    ch('bo', 420, FLOOR, 250, 'happy', pose=[[0, 'waveL']], at=0, wear=[wear('phone', 'body', dx=60, dy=-40, o=[[0.05, 1], [0.12, 0]])]),
    ch('kiki', 620, FLOOR, 250, 'happy', at=a('Subscribe')),
    ch('reggie', 1300, FLOOR, 280, 'happy', at=a('Subscribe', -0.4)),
    ch('stella', 1500, FLOOR, 250, 'happy', pose=[[0, 'wave']], at=a('Subscribe', -0.2)),
    ch('ollie', 1700, FLOOR, 250, [[0, 'happy'], [a('big questions'), 'excited']], pose=[[0, 'wave']], at=0, ident='grandpa', hat=False, wear=GRANDPA()[:2]),
    tx('Keep Asking the Big Questions', 960, 1000, 50, 'lemon', at=a('big questions', -0.3)),
])


NOT_KF = {'sfx', 'marks', 'items', 'pts', 'wear', 'pin', 'vline', 'look'}
def strict(v):
    """Keyframe fractions must rise strictly (Remotion's interpolate); words late in a scene can clamp to 1.0."""
    if not (isinstance(v, list) and v and all(isinstance(k, list) and len(k) == 2 and isinstance(k[0], (int, float)) for k in v)):
        return v
    out = []
    for f, val in v:
        if out and f <= out[-1][0]: f = out[-1][0] + 1e-4
        out.append([round(f, 5), val])
    return out
def clean(e):
    for k in list(e):
        if k in NOT_KF:
            if k == 'wear': e[k] = [clean(dict(w)) for w in e[k]]
            continue
        e[k] = strict(e[k])
    return e

finish()
import json
for sc in SK.S:
    sc['els'] = [clean(e) for e in sc['els']]
json.dump(SK.S, open(os.path.join(SK.VDIR, 'scenes.json'), 'w'), indent=1)
