"""Writes scenes.json for video 012 (Why the Dead Sea is dying). Times are fractions of each scene.

Run: python3 videos/012-dead-sea-dying/make_scenes.py
The scene list follows screenplay.md v2 (S01..S71). Every action is timed to the narrator:
w(k, n) is the moment the narrator reaches word n (from 0) of sentence k (from 0) of that scene.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *  # noqa: F401,F403

init(__file__)

WPS = 0.38  # seconds per word at the channel's pace (Brian, -15%)
import json as _js
_SENTS = {}  # scene id -> [(spoken seconds, word count) per sentence]
for _p in _js.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'narration', 'timing.json')))['paragraphs']:
    if not _p.get('heading'):
        _SENTS.setdefault(_p['scene'], []).extend((q['end'] - q['start'], max(1, len(q['text'].split()))) for q in _p['sentences'])


def T(sid):
    """c(sec) and w(sentence, word, extra seconds) for scene `sid`."""
    c = cue(sid)

    def w(k, n=0, d=0.0):
        s = sent(sid, k)
        if s is None:
            return c(d)
        # word n of sentence k, spread evenly over the sentence's real spoken length (narration/timing.json)
        sp = _SENTS.get(sid, [])
        step = WPS
        if k < len(sp) and sp[k][1] > 0:
            step = sp[k][0] / sp[k][1]
        return c(s + n * step + d)
    return c, w


def lake(x=960, y=560, w=1700, d=440, lvl=0.75, **k):
    return dict(t='x012_lake', x=x, y=y, w=w, d=d, lvl=lvl, ident=k.pop('ident', 'lake'), **k)


def surf(y, d, lvl):
    """Screen y of a lake's water surface."""
    return round(y + d * (1 - lvl))


def ic(k, x, y, s=100, **kw): return dict(t='x012_ic', k=k, x=x, y=y, s=s, **kw)
def strike(x, y, s, at, **kw): return dict(t='strike', x=x, y=y, s=s, at=at, **kw)
def heat(x=960, y=470, w=1500, at=0, **kw): return dict(t='x012_heat', x=x, y=y, w=w, at=at, **kw)
def gauge(x=1700, y=560, h=760, top=0, bot=-600, ticks=100, v=-440, **k):
    return dict(t='x012_gauge', x=x, y=y, h=h, top=top, bot=bot, ticks=ticks, v=v, ident=k.pop('ident', 'gauge'), **k)
def bar(x, y, f, label, val='', color='cobalt', w=1200, **k):
    return dict(t='bar', x=x, y=y, w=w, h=46, f=f, label=label, val=val, color=color, lsize=40, **k)
def ramp(a, b, v0=0, v1=1): return [[a, v0], [b, v1]]


# =====================================================================================
# 1. Hook
# =====================================================================================

# S01: Stella floats on the lake; she can't sink; the whole lake drops one step and she drops with it.
c, w = T('S01')
L1 = [[0, 0.75], [w(3, 7), 0.75], [w(3, 7, 1.6), 0.68]]
y1 = lambda lv: surf(560, 440, lv) + 80
scene('S01', [
    heat(at=0),
    ch('stella', 960, [[0, y1(0.75)], [w(2, 0), y1(0.75)], [w(2, 0, 0.45), y1(0.75) + 46], [w(2, 0, 1.1), y1(0.75) - 8],
                       [w(2, 0, 1.5), y1(0.75)], [w(3, 7), y1(0.75)], [w(3, 7, 1.6), y1(0.68)]], 300,
       [[0, 'happy'], [w(1, 0), 'neutral'], [w(2, 0), 'confused'], [w(2, 2), 'happy'], [w(3, 6), 'worried']],
       motion='float', entrance='none'),
    lake(lvl=L1, ghost=[[w(3, 8), 0], [w(3, 9, 0.6), 1]], oldLvl=0.75),
    tx('Floating, Not Swimming', 960, 150, 72, 'paper', until=w(3, 0)),
    tx('About 1 m Lower Every Year', 960, 150, 76, 'lemon', at=w(3, 8)),
    cap('Dead Sea level records (ISRAMAR, via Wikipedia)', w(3, 8)),
], bg='grid')

# S02: dry shore; the ground cracks and a hole sags open in front of Ollie, big enough for a house.
c, w = T('S02')
scene('S02', [
    dict(t='x012_ground', x=960, y=760, w=2000, d=520, ident='ground'),
    dict(t='x012_hole', x=820, y=775, r=170, k=[[w(0, 6), 0], [w(0, 6, 1.8), 1]], sfx=[[w(0, 6), 'rumble', 2]]),
    ic('house', 560, 690, 95, at=w(0, 11)),
    tx('Deep Enough to Swallow a House', 960, 160, 72, 'paper', at=w(0, 8)),
    ch('ollie', 1450, 775, 280, [[0, 'happy'], [w(0, 7), 'shocked'], [w(0, 12), 'scared']]),
])

# S03: underwater, salt snow starts; one flake grows into a big crystal. Kiki swims down and catches it.
c, w = T('S03')
scene('S03', [
    dict(t='x012_under', x=960, y=540, o=1, ident='under'),
    dict(t='x012_snow', x=960, y=140, w=1700, h=860, n=70, rate=[[w(0, 1), 0], [w(0, 2, 1.0), 1]]),
    tx('Not Ice.', 760, 170, 80, 'paper', at=w(1, 0)),
    tx('Salt.', 1150, 170, 90, 'lemon', at=w(2, 0)),
    ic('crystal', 960, 560, [[w(2, 0), 40], [w(2, 0, 1.0), 220]], at=w(2, 0), enter='fade'),
    ch('kiki', 1400, [[0, -120], [c(1.6), 760]], 260, [[0, 'happy'], [w(0, 2), 'amazed'], [w(2, 0), 'excited']], helmet=True, hat=False, motion='float'),
], bg='grid')

# S04: a hotel; pond water creeps up towards it; below the floor a drill core draws on and a pebble rolls out.
c, w = T('S04')
scene('S04', [
    dict(t='rect', x=960, y=960, w=2000, h=280, rx=0, fill='tangerine', o=0.3, at=0),
    dict(t='x012_block', x=440, y=820, n=7, fw=270, fh=48, color='grape', wl=[[w(0, 7), 0.0], [w(0, 10, 0.4), 0.16]], ident='hotel'),
    ch('reggie', [[0, 440], [c(1.2), 800], [w(0, 9), 800], [w(0, 10, 0.4), 900]], 820, 280,
       [[0, 'happy'], [w(0, 9), 'worried'], [w(1, 7), 'amazed']], entrance='none', at=0),
    dict(t='x012_core', x=960, y=950, w=1700, h=80, k=[[w(1, 2), 0], [w(1, 7), 1]], hi=[[w(1, 10), 0], [w(1, 11), 1]], at=w(1, 1), enter='fade'),
    ic('pebble', [[w(1, 12), 800], [w(1, 12, 1.4), 1240]], [[w(1, 12), 950], [w(1, 12, 0.5), 860], [w(1, 12, 1.4), 880]], 90,
       rot=[[w(1, 12), 0], [w(1, 12, 1.3), 300]], at=w(1, 12), enter='fade'),
    tx('Flooding Hotels?', 1250, 200, 72, 'paper', at=w(0, 8), until=w(1, 6)),
    tx('Proof It Almost Vanished Before', 1250, 200, 60, 'lemon', at=w(1, 7)),
])

# S05: the title builds; a calm counter for ten thousand steady years; then "dying" sinks a little.
c, w = T('S05')
L5 = [[0, 0.75], [w(2, 2), 0.75], [w(2, 2, 2.0), 0.7]]
scene('S05', [
    heat(at=0),
    tx('This Is the Dead Sea', 960, 150, 96, 'paper', at=w(0, 0)),
    counter(0, 10000, 960, 300, suffix=' Years', at=w(1, 3), secs=2.6, size=76, color='aqua'),
    tx('Roughly the Same Size', 960, 400, 48, 'paper', at=w(1, 9), until=w(2, 0)),
    tx("Now It's Dying", 960, [[w(2, 1), 410], [w(2, 2, 1.6), 440]], 70, 'red', at=w(2, 1)),
    ch('stella', 1350, [[0, y1(0.75) - 40], [w(2, 2), y1(0.75) - 40], [w(2, 2, 2.0), y1(0.7) - 40]], 240,
       [[0, 'happy'], [w(2, 2), 'sad']], motion='float', entrance='float', at=w(0, 2)),
    lake(lvl=L5),
])

# S06: Stella sits up, confused: it probably won't disappear. Then she paddles off to find out.
c, w = T('S06')
scene('S06', [
    heat(at=0),
    tx("But Here's the Strange Part", 960, 150, 72, 'paper', until=w(1, 0)),
    tx("It Probably Won't Disappear", 960, 150, 76, 'aqua', at=w(1, 1), until=w(2, 0)),
    tx('So Why Is It Dying?', 960, 150, 80, 'lemon', at=w(2, 1)),
    tx("And What's Left?", 960, 260, 56, 'paper', at=w(2, 7)),
    ch('stella', [[0, 1350], [w(3, 0), 1350], [w(3, 2, 1.8), 2080]], [[0, y1(0.7) - 40]], 240,
       [[0, 'neutral'], [w(1, 2), 'confused'], [w(2, 1), 'thinking'], [w(3, 0), 'excited']], motion='float'),
    lake(lvl=0.7),
])

# =====================================================================================
# 2. The Strangest Lake on Earth
# =====================================================================================

# S07: the map; a rift line draws along the valley; three labels.
c, w = T('S07')
scene('S07', [
    dict(t='x012_map', x=960, y=620, scale=0.95, coast=1, now=1, south=0, ponds=1, rift=[[w(1, 7), 0], [w(1, 9, 1.0), 1]], ident='map'),
    tx('Not a Sea. A Lake.', 1440, 130, 72, 'lemon', at=w(1, 0)),
    tx('Jordan', 1250, 560, 50, 'paper', at=w(1, 12, -0.3)),
    tx('Israel', 700, 860, 50, 'paper', at=w(1, 13, -0.3)),
    tx('West Bank', 720, 470, 50, 'paper', at=w(1, 15, -0.3)),
    tx('Mediterranean Sea', 300, 300, 40, 'paper', at=w(1, 5)),
    ch('kiki', 1640, 960, 260, [[0, 'happy'], [w(1, 8), 'amazed']], pose=[[0, None], [w(1, 11), 'point'], [1, 'point']]),
])

# S08: sea level line, depth gauge, the Empire State Building upside down, lowest dry land, deep lake.
c, w = T('S08')
SEA = 200  # screen y of sea level: 1 px per metre
scene('S08', [
    dict(t='line', x=80, y=SEA, dx=1430, dy=0, color='aqua', dashed=True, w=5, secs=1.0, at=0),
    tx('Sea Level', 230, SEA - 40, 36, 'aqua', at=0),
    gauge(1700, SEA + 375, 750, 0, -750, 100, v=[[w(0, 6), 0], [w(0, 6, 2.0), -440]], mark2=-740, m2O=[[w(4, 0), 0], [w(4, 1), 1]], lsize=40),
    lake(820, 620, 1100, 320, lvl=round(1 - 20 / 320, 4)),
    tx('About 440 m Below Sea Level', 820, 110, 64, 'lemon', at=w(0, 6), until=w(4, 0)),
    ic('tower', 1180, SEA, 120, rot=180, at=w(1, 5), until=w(2, 0), enter='fade'),
    tx('Empire State Building,\nUpside Down', 880, 360, 42, 'paper', at=w(1, 7), until=w(2, 0)),
    dict(t='circle', x=292, y=640, r=16, fill='lemon', at=w(2, 3)),
    tx('Lowest Dry Land on Earth', 420, 560, 42, 'lemon', at=w(2, 4), until=w(3, 0)),
    dict(t='arrow', x=820, y=670, dx=0, dy=240, color='paper', w=8, at=w(3, 4)),
    tx('Close to 300 m Deep', 1100, 800, 46, 'paper', at=w(3, 5)),
    tx('No Lake This Salty Is Deeper', 820, 110, 60, 'aqua', at=w(4, 0)),
    cap('Wikipedia (ISRAMAR); Empire State Building facts', w(1, 6)),
])

# S09: Kiki's two glasses: a little salt in ocean water, a tall pile in Dead Sea water.
c, w = T('S09')
scene('S09', [
    tx('How Salty?', 960, 140, 76, 'paper', at=0),
    dict(t='x012_glass', x=640, y=560, w=230, h=320, fill=0.85, salt=[[w(1, 4), 0], [w(1, 6, 0.6), 0.07]], at=0),
    dict(t='x012_glass', x=1120, y=560, w=230, h=320, fill=0.85, salt=[[w(2, 5), 0], [w(2, 6, 1.0), 0.62]], at=w(0, 3)),
    tx('Ocean: 3.5%', 640, 800, 52, 'paper', at=w(1, 4)),
    tx('Dead Sea: 34%', 1120, 800, 52, 'lemon', at=w(2, 5)),
    tx('Close to 10x Saltier', 880, 920, 60, 'lemon', at=w(3, 3)),
    ch('kiki', 1620, 960, 300, [[0, 'happy'], [w(2, 5), 'amazed'], [w(3, 3), 'excited']],
       pose=[[0, None], [w(1, 0), 'point'], [w(1, 9), None], [w(2, 0), 'point'], [w(2, 8), None]]),
    cap('NASA Aquarius; PBS NOVA', w(1, 4)),
])

# S10: a litre weighs 1.24 kg; Ollie dives in and pops straight back up like a cork.
c, w = T('S10')
P10 = surf(600, 340, 0.8)
scene('S10', [
    dict(t='rect', x=1700, y=360, w=130, h=130, rx=10, fill='cobalt', at=0),
    tx('1 Litre', 1700, 250, 40, 'paper', at=0),
    ic('scale', 1700, 470, 170, at=0),
    counter(1.0, 1.24, 1700, 600, suffix=' kg', dec=2, at=w(1, 3), secs=1.6, size=70),
    ch('ollie', [[0, -150], [c(1.8), 1330], [w(2, 4), 1330], [w(2, 4, 0.9), 900]],
       [[0, 600], [w(2, 4), 600], [w(2, 4, 0.35), 500], [w(2, 4, 0.9), P10 + 200], [w(2, 8), P10 + 200], [w(2, 8, 0.7), P10 + 70]], 260,
       [[0, 'happy'], [w(2, 3), 'excited'], [w(2, 8), 'amazed'], [w(2, 11), 'confused']],
       motion=[[0, 'walk'], [c(1.8), 'idle'], [w(2, 4), 'tumble'], [w(2, 8, 0.7), 'float']], entrance='none',
       sfx=[[w(2, 4, 0.8), 'impact', 2], [w(2, 8, 0.4), 'glide_up', 2]]),
    lake(760, 600, 1000, 340, lvl=0.8, ident='tank'),
    tx('Like a Cork', 760, 160, 72, 'lemon', at=w(2, 11)),
    tx('Heavy Water', 760, 160, 72, 'paper', at=w(0, 4), until=w(2, 10)),
])

# S11: no fish, no plants, no crabs; each crossed out on its word. A faint glow deep down: a secret.
c, w = T('S11')
scene('S11', [
    heat(at=0),
    lake(lvl=0.8),
    ic('fish', 560, 800, 120, at=w(0, 0)), strike(560, 800, 110, w(0, 1, 0.4)),
    ic('plant', 960, 800, 120, at=w(1, 0)), strike(960, 800, 110, w(1, 1, 0.3)),
    ic('crab', 1360, 800, 120, at=w(2, 0)), strike(1360, 800, 110, w(2, 1, 0.3)),
    tx("That's Why It's Called Dead", 960, 150, 70, 'paper', at=w(3, 0), until=w(5, 0)),
    dict(t='ring', x=960, y=930, r=34, n=14, secs=1.0, color='lemon', pulse=[[w(5, 3), 0], [w(5, 5), 1], [1, 0.3]], at=w(5, 2)),
    tx('The Dead Sea Has a Secret', 960, 150, 72, 'lemon', at=w(5, 0)),
])

# S12: rivers flow in, nothing flows out, water leaves upward, salt stays behind.
c, w = T('S12')
scene('S12', [
    tx('How Does It Get This Salty?', 960, 140, 70, 'paper', until=w(2, 0)),
    lake(lvl=[[0, 0.8], [c(1.6), 0.75]], salt=[[w(5, 5), 0], [w(5, 9), 0.6]]),
    dict(t='arrow', x=80, y=600, dx=250, dy=40, color='aqua', w=14, at=w(2, 1)),
    tx('Rivers In', 210, 520, 44, 'aqua', at=w(2, 1)),
    dict(t='arrow', x=1580, y=640, dx=240, dy=0, color='paper', w=14, at=w(3, 2)),
    strike(1700, 640, 100, w(3, 3, 0.3)),
    tx('Nothing Out', 1700, 540, 44, 'paper', at=w(3, 3)),
    dict(t='x012_vapor', x=960, y=660, w=1000, n=12, rate=[[w(4, 4), 0], [w(4, 8), 1]], at=w(4, 3)),
    dict(t='sun', x=1650, y=210, r=[[w(4, 10), 0], [w(4, 11, 0.6), 80]], at=w(4, 10), enter='fade'),
    tx('The Only Way Out Is Up', 960, 140, 70, 'lemon', at=w(4, 4), until=w(5, 0)),
    tx('The Salt Stays Behind', 960, 140, 70, 'paper', at=w(5, 6)),
])

# S13: the bank account: income and spending bars, balanced for thousands of years.
c, w = T('S13')
scene('S13', [
    tx("The Lake's Bank Account", 960, 150, 76, 'paper', at=0),
    bar(360, 430, [[w(1, 2), 0], [w(1, 4, 0.8), 0.62], [w(3, 3), 0.62], [w(3, 4), 0.58], [w(3, 6), 0.63], [1, 0.6]], 'Income: Rivers', color='cobalt', at=w(1, 0)),
    bar(360, 640, [[w(2, 2), 0], [w(2, 4, 0.8), 0.6], [w(3, 3), 0.6], [w(3, 4), 0.64], [w(3, 6), 0.6], [1, 0.61]], 'Spending: Evaporation', color='tangerine', at=w(2, 0)),
    dict(t='x012_balance', x=960, y=860, tilt=[[w(3, 3), 0.5], [w(3, 8), 0]], at=w(3, 2)),
    tx('Roughly Balanced', 1500, 860, 48, 'lemon', at=w(3, 7)),
])

# S14: the Jordan River carried 1.3 billion cubic metres a year: half a million Olympic pools.
c, w = T('S14')
RIV = dict(t='x012_river', x=1300, y=540, scale=0.8, ident='river')
scene('S14', [
    dict(RIV, flow=1, ds=1, glow=0),
    tx('The Jordan River', 560, 160, 70, 'paper', at=w(0, 4)),
    tx('About 1.3 Billion\nCubic Metres a Year', 560, 320, 54, 'lemon', at=w(1, 13), until=1.0),
    dict(t='x012_pools', x=560, y=700, cols=12, rows=5, s=56, k=[[w(2, 2), 0], [w(2, 8), 1]], ident='pools', at=w(2, 1)),
    tx('About 500,000 Olympic Pools', 560, 920, 44, 'paper', at=w(2, 5)),
    tx('Before the 1950s', 560, 450, 40, 'aqua', at=w(1, 4), until=w(2, 1)),
    cap('PBS NOVA; Wikipedia', w(1, 13)),
])

# S15: today it brings about 100 million: the pools drain in a wave, the river thins.
c, w = T('S15')
scene('S15', [
    dict(RIV, flow=[[w(0, 3), 1], [w(0, 5, 1.5), 0.12]], ds=1),
    tx('Today: About\n100 Million', 560, 320, 54, 'red', at=w(0, 2)),
    dict(t='x012_pools', x=560, y=700, cols=12, rows=5, s=56, k=1, drain=[[w(0, 4), 0], [w(0, 5, 2.0), 1]], keep=0.08, ident='pools'),
    stamp('A Cut of Over 90%', 560, 940, w(1, 3), 'red', 64),
])

# S16: Reggie's pay drops from 1,300 to 100, rent stays the same: he will go broke.
c, w = T('S16')
scene('S16', [
    dict(t='x012_card', x=950, y=480, title='Monthly Pay', v=[[0, '1,300'], [w(1, 7), '100']], s=[[w(1, 7), 1.05], [w(1, 8, 0.6), 0.8]],
         color='ink', w=380, h=250, at=w(1, 0), sfx=[[w(1, 7), 'glide_down', 2]]),
    ic('rent', 1450, 470, 160, at=w(2, 1)),
    tx('Rent: the Same', 1450, 680, 44, 'paper', at=w(2, 3)),
    tx('Reggie Gets the Same Shock', 960, 140, 66, 'paper', at=0, until=w(2, 6)),
    tx('Not Overnight. But Broke.', 960, 140, 70, 'red', at=w(3, 0)),
    ch('reggie', 400, 960, 320, [[0, 'happy'], [w(1, 6), 'shocked'], [w(2, 3), 'worried'], [w(4, 2), 'sad']]),
])

# =====================================================================================
# 3. Who Turned Off the Tap?
# =====================================================================================

# S17: the river again; people along both banks need water; the big projects start.
c, w = T('S17')
scene('S17', [
    dict(RIV, flow=1, ds=1),
    tx('Where Did the River Go?', 560, 160, 66, 'paper', at=0),
    tx('People Needed It', 560, 300, 54, 'lemon', at=w(1, 0)),
    tx('1950s and 60s:\nBig Water Projects', 560, 500, 50, 'aqua', at=w(2, 9)),
    ch('bo', 1040, 820, 160, 'happy', at=w(1, 0)),
    ch('tess', 1580, 760, 150, 'happy', at=w(1, 1)),
    ch('ollie', 560, 960, 240, [[0, 'neutral'], [w(2, 0), 'thinking']], at=w(2, 2)),
])

# S18: Jordan, 1959: a 110 km canal takes Yarmouk water to farms in the valley.
c, w = T('S18')
scene('S18', [
    dict(RIV, flow=1, ds=1, east=[[w(0, 8), 0], [w(0, 10, 1.4), 1]], eastQ=[[w(0, 9), 0], [w(1, 0), 0.55]]),
    tx('1959', 520, 240, 120, 'lemon', at=w(0, 5)),
    tx('Jordan: a 110 km Canal', 520, 400, 54, 'paper', at=w(0, 8)),
    tx('Yarmouk River', 1580, 300, 38, 'aqua', at=w(1, 4)),
    ic('field', 1580, 820, 110, at=w(1, 12)),
    tx('Farms', 1580, 910, 38, 'paper', at=w(1, 12)),
    tx('King Abdullah Canal', 520, 520, 46, 'aqua', at=w(2, 3)),
    ch('ollie', 560, 960, 240, [[0, 'thinking'], [w(1, 12), 'neutral']], at=0),
    cap('Wikipedia, King Abdullah Canal', w(0, 8)),
])

# S19: Israel, 1964: the National Water Carrier pumps from the Sea of Galilee and sends it south.
c, w = T('S19')
scene('S19', [
    dict(RIV, flow=1, ds=1, east=1, eastQ=0.55, west=[[w(1, 15), 0], [w(1, 18, 1.4), 1]], westQ=[[w(1, 16), 0], [w(2, 0), 0.5]],
         glow=[[w(1, 6), 0], [w(1, 8), 1], [w(2, 0), 1], [w(2, 2), 0]]),
    tx('1964', 520, 240, 120, 'lemon', at=w(0, 1)),
    tx('Israel: National\nWater Carrier', 520, 420, 54, 'paper', at=w(0, 5)),
    tx('Sea of Galilee', 1300, 120, 40, 'aqua', at=w(1, 6)),
    tx('About 1.7 Million\nCubic Metres a Day', 520, 620, 50, 'lemon', at=w(2, 6)),
    ch('ollie', 560, 960, 240, [[0, 'neutral'], [w(2, 6), 'amazed']], at=0),
    cap('Israel Education Center; Wikipedia', w(0, 5)),
])

# S20: more dams and pumps; Ollie fills a glass at a tap; farmers grow food; together they drink the river.
c, w = T('S20')
scene('S20', [
    dict(RIV, flow=[[w(4, 2), 1], [w(4, 5, 1.5), 0.12]], ds=1, east=1, eastQ=0.55, west=1, westQ=0.5, extra=[[w(0, 1), 0], [w(0, 5), 1]]),
    tx('Other Dams and Pumps', 560, 160, 60, 'paper', at=w(0, 1), until=w(1, 0)),
    ic('tap', 520, 470, 130, at=w(2, 0)),
    dict(t='x012_glass', x=545, y=650, w=110, h=150, fill=[[w(2, 2), 0], [w(2, 5), 0.8]], at=w(2, 1)),
    ic('field', 820, 760, 110, at=w(3, 1)),
    tx('Each Made Sense', 560, 160, 60, 'aqua', at=w(1, 0), until=w(4, 0)),
    tx('Together, They Drank\nMost of the River', 560, 190, 58, 'lemon', at=w(4, 1)),
    ch('ollie', 280, 960, 260, [[0, 'neutral'], [w(2, 2), 'happy'], [w(4, 3), 'worried']]),
])

# S21: the second drain at the south end: potash for fertiliser, two companies, two million tonnes a year.
c, w = T('S21')
scene('S21', [
    tx('A Second Drain', 960, 140, 76, 'paper', at=w(0, 2), until=w(2, 0)),
    ic('sack', 960, 430, 150, at=w(1, 8)),
    tx('Potash', 960, 560, 46, 'paper', at=w(1, 8)),
    ic('field', 1220, 440, 90, at=w(1, 13)),
    tx('Fertiliser', 1220, 540, 36, 'aqua', at=w(1, 13)),
    tx('Two Companies', 960, 140, 72, 'lemon', at=w(2, 0)),
    ic('factory', 520, 760, 170, at=w(3, 0)),
    tx('Dead Sea Works\nIsraeli Side', 520, 900, 38, 'paper', at=w(3, 0)),
    ic('factory', 1400, 760, 170, at=w(3, 7)),
    tx('Arab Potash Company\nJordanian Side', 1400, 900, 38, 'paper', at=w(3, 7)),
    tx('About 2 Million Tonnes a Year', 1400, 600, 42, 'lemon', at=w(4, 7)),
    ch('bo', 1780, 960, 230, [[0, 'neutral'], [w(1, 8), 'happy'], [w(4, 8), 'amazed']], at=w(1, 0)),
    cap('CNN (2026)', w(4, 7)),
])

# S22: Bo shows how: pump water into shallow ponds, the sun evaporates it, minerals stay, the water is gone.
c, w = T('S22')
scene('S22', [
    ic('pump', 420, 640, 120, at=0),
    dict(t='x012_ponds', x=1080, y=600, cols=3, rows=2, water=[[w(1, 0), 0], [w(1, 6), 1], [w(3, 1), 1], [w(3, 4, 1.4), 0.12]],
         crust=[[w(3, 5), 0], [w(3, 9), 1]], at=0),
    dict(t='sun', x=1680, y=190, r=[[w(2, 2), 0], [w(2, 4), 80]], at=w(2, 2), enter='fade'),
    dict(t='x012_vapor', x=1080, y=420, w=800, n=10, rate=[[w(3, 1), 0], [w(3, 3), 1], [w(4, 0), 0.25]], at=w(3, 0)),
    tx('Let the Sun Do the Work', 1000, 150, 62, 'paper', at=w(2, 0), until=w(4, 0)),
    tx("That Water Is Gone From the Lake", 1000, 150, 62, 'lemon', at=w(4, 2)),
    ch('bo', 240, 960, 280, [[0, 'happy'], [w(3, 9), 'proud'], [w(4, 2), 'worried']], pose=[[0, None], [w(1, 0), 'point'], [w(1, 8), None]]),
])

# S23: how big is the industry's share? Two estimates, one disputed. The missing river is still the main cause.
c, w = T('S23')
scene('S23', [
    tx("The Industry's Share?", 960, 140, 72, 'paper', until=w(5, 0)),
    bar(300, 400, [[w(2, 5), 0], [w(2, 7, 0.6), 0.38]], 'One Estimate', val=[[w(2, 7), '38% of the Loss']], color='tangerine', w=1200, at=w(2, 0)),
    badge(1640, 400, w(2, 8)),
    bar(300, 600, [[w(3, 3), 0], [w(3, 4, 0.6), 0.14]], 'Another Estimate', val=[[w(3, 4), '14%']], color='lemon', w=1200, at=w(3, 0)),
    badge(1640, 600, w(3, 5)),
    stamp('Disputed', 1000, 500, w(4, 3), 'red', 56),
    ic('drop', 760, 810, [[w(5, 8), 60], [w(5, 11), 180]], at=w(5, 8), enter='fade'),
    tx('Main Cause: the Missing River', 960, 140, 66, 'aqua', at=w(5, 9)),
    ch('bo', 1560, 960, 260, [[0, 'thinking'], [w(4, 3), 'confused'], [w(5, 9), 'neutral']]),
    cap('CNN (2026); PBS NOVA', w(2, 7)),
])

# S24: late 1970s: the falling water splits the lake; the south dries out and becomes industrial ponds.
c, w = T('S24')
scene('S24', [
    dict(t='x012_map', x=980, y=560, scale=1.6, now=[[w(0, 5), 0], [w(0, 7, 1.6), 1]], south=[[w(2, 4), 1], [w(2, 6, 1.4), 0]],
         split=[[w(0, 6), 0], [w(0, 8, 1.0), 1]], ponds=[[w(3, 5), 0], [w(3, 7, 1.0), 1]], old=0, ident='map'),
    tx('Late 1970s', 440, 260, 76, 'lemon', at=w(0, 1)),
    tx('The Lake Splits in Two', 440, 380, 50, 'paper', at=w(0, 7)),
    tx('North: Natural Lake', 1450, 300, 44, 'aqua', at=w(1, 3)),
    tx('South: Dried Out', 1450, 880, 44, 'paper', at=w(2, 5), until=w(3, 0)),
    tx('South: Industrial Ponds', 1450, 880, 44, 'lemon', at=w(3, 5)),
    dict(t='arrow', x=1110, y=660, dx=0, dy=110, color='lemon', w=10, at=w(3, 11)),
    ch('stella', 300, 960, 240, [[0, 'neutral'], [w(0, 8), 'shocked'], [w(3, 5), 'thinking']], at=w(0, 4)),
])

# S25: the twist: salt settles in the biggest pond, the floor rises, the water rises towards the hotels.
c, w = T('S25')
PL = [[w(2, 3), 0.55], [w(2, 9, 1.4), 0.82]]
scene('S25', [
    tx("Here's the Twist", 960, 140, 72, 'lemon', at=w(0, 2), until=w(2, 0)),
    lake(820, 560, 1000, 300, lvl=PL, salt=[[w(1, 5), 0], [w(1, 10), 0.9]], ident='pond', edgeR=800),
    tx('About 20 cm of Salt a Year', 820, 250, 54, 'paper', at=w(1, 5), until=w(3, 0)),
    dict(t='x012_block', x=1640, y=560, n=5, fw=220, fh=46, color='grape', wl=[[w(2, 12), 0], [w(2, 14, 1.0), 0.12]], ident='hotel', at=0),
    ch('reggie', [[0, 2100], [c(1.8), 1400]], 560, 230,
       [[0, 'happy'], [w(2, 9), 'worried'], [w(3, 4), 'neutral']], entrance='none', at=0),
    ic('dredger', [[w(3, 4), 480], [1, 760]], surf(560, 300, 0.82) - 20, 110, at=w(3, 4)),
    tx('A Long Project Scoops the Salt Away', 960, 140, 58, 'aqua', at=w(3, 5)),
    cap('ICL Sustainability Report (company source)', w(1, 5)),
])

# S26: same lake, same moment: one end shrinks, the other could flood hotels. Stella in the middle.
c, w = T('S26')
scene('S26', [
    tx('Same Lake, Same Moment', 960, 140, 72, 'paper', at=0),
    lake(480, 540, 760, 300, lvl=[[w(1, 2), 0.72], [w(1, 4, 1.5), 0.42]], ident='lakeL'),
    dict(t='arrow', x=480, y=330, dx=0, dy=110, color='red', w=12, at=w(1, 3)),
    tx('North: Shrinking', 480, 920, 44, 'paper', at=w(1, 2)),
    lake(1440, 540, 760, 300, lvl=[[w(2, 3), 0.5], [w(2, 5, 1.5), 0.82]], salt=0.8, ident='lakeR'),
    dict(t='arrow', x=1440, y=440, dx=0, dy=-110, color='lemon', w=12, at=w(2, 3)),
    tx('South Ponds: Rising', 1440, 920, 44, 'paper', at=w(2, 3)),
    ch('stella', 960, 700, 250, [[0, 'neutral'], [w(1, 2), 'confused'], [w(2, 3), 'shocked'], [w(3, 0), 'happy']],
       pose=[[0, None], [w(3, 0), 'armsUp'], [1, 'armsUp']]),
    tx('Welcome to the Dead Sea', 960, 1000, 50, 'lemon', at=w(3, 0)),
])

# =====================================================================================
# 4. Watching a Sea Fall
# =====================================================================================

# S27: the level chart draws year by year, matching the depth gauge; the line steepens.
c, w = T('S27')
PTS = [[1930, -390], [1970, -395], [1997, -410], [2008, -421], [2026, -440]]
N27 = [[w(1, 1), 0], [w(1, 1, 0.7), 1], [w(2, 1), 1], [w(2, 1, 0.8), 2], [w(3, 1), 2], [w(3, 1, 0.8), 3], [w(4, 1), 3], [w(4, 1, 0.8), 4], [w(5, 1), 4], [w(5, 1, 0.8), 5]]
V27 = [[w(1, 1), -390], [w(2, 1), -390], [w(2, 1, 0.8), -395], [w(3, 1), -395], [w(3, 1, 0.8), -410], [w(4, 1), -410], [w(4, 1, 0.8), -421], [w(5, 1), -421], [w(5, 1, 0.8), -440]]
scene('S27', [
    tx('Watch the Main Lake Fall', 920, 120, 66, 'paper', at=0, until=w(6, 0)),
    dict(t='x012_chart', x=920, y=560, w=1000, h=560, pts=PTS, n=N27, hi=[[w(8, 2), 0], [w(8, 3, 0.6), 1]], at=0),
    gauge(1690, 560, 560, -380, -450, 10, v=V27, lsize=36),
    tx("It's Falling Faster", 920, 120, 66, 'red', at=w(8, 0)),
    tx('About 45 m Since 1970,\nin One Lifetime', 700, 700, 46, 'lemon', at=w(9, 0)),
    ch('reggie', 165, 960, 250, [[0, 'neutral'], [w(6, 0), 'thinking'], [w(8, 2), 'worried']], pose=[[0, None], [w(6, 1), 'point'], [w(7, 4), None]]),
    cap('Wikipedia (ISRAMAR, Steinhorn 1983); Yechieli and Gavrieli 1998', w(1, 1)),
])

# S28: a fifteen-floor building: water used to reach the roof; now it's down at the pavement.
c, w = T('S28')
scene('S28', [
    tx('15 Floors, About 45 m', 960, 130, 70, 'paper', at=w(0, 2)),
    dict(t='x012_block', x=960, y=980, n=15, fw=260, fh=38, color='grape', wl=[[0, 0], [w(1, 2), 0], [w(1, 5, 0.8), 1], [w(2, 2), 1], [w(2, 5, 1.0), 0.03]], at=0),
    ch('stella', 1460, 980, 250, [[0, 'neutral'], [w(1, 5), 'amazed'], [w(2, 5), 'sad']], pose=[[0, None], [w(1, 3), 'point'], [w(2, 0), None]]),
])

# S29: the map: about a third of the surface lost since the 1960s.
c, w = T('S29')
scene('S29', [
    dict(t='x012_map', x=980, y=560, scale=1.6, old=1, now=1, ponds=1, lost=[[w(0, 6), 0], [w(0, 8, 0.6), 1]], ident='map'),
    tx('About a Third\nof the Surface Lost', 460, 400, 60, 'lemon', at=w(0, 6)),
    tx('Since the 1960s', 460, 560, 44, 'paper', at=w(0, 10)),
    tx('1960s Shore', 1420, 240, 38, 'paper', at=w(0, 10)),
    ch('stella', 1600, 960, 240, [[0, 'sad'], [w(0, 7), 'shocked']]),
    cap('AFP via Phys.org (2021)', w(0, 6)),
])

# S30: swimmers crossed the lake in 2026; ten years earlier the same crossing was about 11 m higher.
c, w = T('S30')
SW30 = surf(560, 440, 0.6)
OLD30 = surf(560, 440, 0.75)
swimmers = []
for i, who in enumerate(['stella', 'bo', 'reggie', 'ollie', 'kiki', 'tess']):
    x0 = 400 + i * 110
    swimmers.append(ch(who, [[w(1, 3), x0], [w(1, 4, 4.0), x0 + 560]], SW30 + 38, 100, 'happy', motion='swim', entrance='none',
                       at=w(1, 3), opacity=[[w(1, 3), 0], [w(1, 3, 0.6), 1]]))
scene('S30', [
    lake(lvl=0.6, ghost=[[w(2, 0), 0], [w(2, 2), 1]], oldLvl=0.75),
    tx('About 1 m a Year', 960, 140, 70, 'paper', until=w(1, 0)),
    tx('November 2026: Swimmers Cross', 960, 140, 64, 'lemon', at=w(1, 1), until=w(2, 0)),
    *swimmers,
    dict(t='row', x=820, y=OLD30 - 20, n=6, r=20, gap=120, color='paper', rate=10, opacity=0.4, at=w(2, 0)),
    tx('2016', 340, OLD30 - 20, 40, 'paper', at=w(2, 0)),
    tx('Ten Years Earlier', 960, 140, 64, 'paper', at=w(2, 0), until=w(3, 0)),
    dict(t='arrow', x=1560, y=OLD30 - 10, dx=0, dy=SW30 - OLD30, color='lemon', w=10, at=w(3, 6)),
    tx('About 11 m Lower', 960, 140, 66, 'lemon', at=w(3, 6)),
    cap('Times of Israel (13 Nov 2026)', w(1, 2)),
])

# S31: Jake Ben Zaken steers in on his boat; the shore runs away from the pier, about 7.5 m a year.
c, w = T('S31')
L31 = [[w(1, 9), 0.6], [w(1, 10, 2.5), 0.45]]
SY = lambda lv: surf(560, 300, lv)
scene('S31', [
    lake(1500, 560, 2600, 300, lvl=L31, ident='shore'),
    ic('pier', 300, 668, 100, c=[[w(1, 9), 0], [w(1, 10, 2.5), 1]], at=0, until=0.94),
    ic('boat', [[0, 2150], [c(2.4), 1250], [0.9, 1250], [1.0, 2150]], [[0, SY(0.6) - 10], [w(1, 9), SY(0.6) - 10], [w(1, 10, 2.5), SY(0.45) - 10]], 120, at=0),
    ch('bo', [[0, 2150], [c(2.4), 1240], [0.9, 1240], [1.0, 2150]], [[0, SY(0.6) - 18], [w(1, 9), SY(0.6) - 18], [w(1, 10, 2.5), SY(0.45) - 18]], 200,
       [[0, 'happy'], [w(1, 10), 'neutral'], [w(3, 4), 'worried']], entrance='none', at=0, motion='idle'),
    name_tag('Jake Ben Zaken, Boat Tour Guide', 1240, 380, w(0, 0), until=0.9),
    tx('About 7.5 m of New Shore a Year', 960, 130, 60, 'lemon', at=w(1, 9)),
    badge(960, 210, w(2, 4), "one man's view"),
    tx('Gentle Slope: 1 m Down, Many Metres Out', 960, 295, 44, 'paper', at=w(3, 3)),
    cap('CNN (2026)', w(1, 9)),
])

# S32: Ein Gedi: steps down to the water; now broken steps and a long walk; 3 km by 2021.
c, w = T('S32')
ST = dict(t='x012_steps', x=800, y=560, scale=1.6, ident='steps')
TOP = 560 - 132 * 1.6
FLOOR = round(560 + (44 * 3.4 + 12) * 1.6)
scene('S32', [
    dict(t='rect', x=184, y=TOP + 300, w=368, h=600, rx=0, fill='paper', o=0.85, ident='landing'),
    dict(ST, water=[[w(0, 6), 1], [w(1, 1), 1], [w(1, 3, 1.2), 0]], brk=[[w(1, 1), 0], [w(1, 3, 1.0), 1]]),
    tx('Ein Gedi', 1180, 130, 72, 'lemon', at=0),
    tx('Steps Down to the Water', 1180, 240, 50, 'paper', at=w(0, 5), until=w(1, 0)),
    tx('Now: a Long Walk', 1180, 240, 50, 'paper', at=w(1, 8), until=w(2, 0)),
    ch('stella', [[0, -150], [c(1.8), 300], [w(1, 9), 300], [w(2, 0, 0.2), 1000], [w(2, 8), 1560]],
       [[0, TOP], [w(1, 9), TOP], [w(2, 0, 0.2), FLOOR], [1, FLOOR]], 210,
       [[0, 'happy'], [w(1, 2), 'shocked'], [w(1, 9), 'neutral'], [w(2, 10), 'worried']], entrance='none', at=0),
    counter(0, 3, 1400, 330, suffix=' km', dec=1, at=w(2, 6), secs=1.8, size=90),
    tx('By 2021, From the Old Spa', 1400, 440, 40, 'paper', at=w(2, 7)),
    cap('AFP via Phys.org (2021)', w(2, 6)),
])

# S33: the new dry land isn't safe: a crack runs across the ground in front of Stella.
c, w = T('S33')
scene('S33', [
    dict(t='rect', x=184, y=TOP + 300, w=368, h=600, rx=0, fill='paper', o=0.85, ident='landing'),
    dict(ST, water=0, brk=1),
    dict(t='line', x=1150, y=FLOOR + 14, dx=330, dy=18, color='deep', w=9, secs=0.9, at=c(1.0), sfx=[[c(1.0), 'impact', 2]]),
    tx("And It Isn't Safe", 1180, 150, 66, 'red', at=c(0.6)),
    ch('stella', 1560, FLOOR, 210, [[0, 'worried'], [c(1.2), 'scared']]),
])

# =====================================================================================
# 5. The Ground Bites Back
# =====================================================================================

# S34: holes open along the shore, one by one; a room, half a football field; one opens behind Stella.
c, w = T('S34')
GY = 760
scene('S34', [
    dict(t='x012_ground', x=960, y=GY, w=2000, d=520, ident='ground'),
    tx('Sinkholes', 960, 140, 80, 'paper', at=0, until=w(1, 0)),
    tx('Since the 1980s', 960, 250, 46, 'aqua', at=w(0, 1), until=w(1, 0)),
    dict(t='x012_hole', x=330, y=GY + 20, r=70, k=[[w(0, 5), 0], [w(0, 6, 1.2), 1]]),
    dict(t='x012_hole', x=620, y=GY + 34, r=55, k=[[w(0, 7), 0], [w(0, 8, 1.2), 1]]),
    dict(t='x012_hole', x=1020, y=GY + 24, r=190, k=[[w(2, 4), 0], [w(2, 7, 1.0), 1]], sfx=[[w(2, 4), 'rumble', 2]]),
    ic('room', 330, 560, 120, at=w(1, 4)),
    tx('A Room', 330, 440, 40, 'paper', at=w(1, 4)),
    ic('pitch', 1020, 520, 110, at=w(2, 6)),
    tx('Half a Football Field', 1020, 380, 40, 'paper', at=w(2, 6)),
    dict(t='x012_hole', x=1780, y=GY + 30, r=60, k=[[w(3, 3), 0], [w(3, 3, 1.0), 1]]),
    ch('stella', [[0, 2100], [c(2.0), 1520], [w(3, 3, 0.2), 1520], [w(3, 3, 1.2), 1440]], GY, 250,
       [[0, 'neutral'], [w(0, 6), 'worried'], [w(3, 3, 0.1), 'shocked']], entrance='none', at=0),
    tx('Little Warning', 960, 140, 76, 'red', at=w(3, 4)),
])

# S35: more than six thousand of them: dots spread along the shores on the map.
c, w = T('S35')
scene('S35', [
    dict(t='x012_map', x=1240, y=560, scale=1.6, now=1, ponds=1, dots=[[c(0.2), 0], [c(2.4), 1]], ident='map'),
    counter(0, 6000, 560, 420, prefix='More Than ', at=c(0.4), secs=1.6, size=86),
    tx('Sinkholes', 560, 540, 56, 'paper', at=c(0.6)),
    cap('CNN (2026)', c(0.4)),
])

# S36: how they form: salt layers in the ground; salty lake water on top can't dissolve more salt.
c, w = T('S36')
scene('S36', [
    tx('How Sinkholes Form', 960, 130, 72, 'paper', at=0),
    dict(t='x012_ground', x=960, y=480, w=1700, d=540, lake=[[0, 0], [w(2, 1), 0], [w(2, 6, 1.4), 1]], ident='ground'),
    tx('Layers of Salt', 300, 650, 44, 'paper', at=w(1, 10)),
    dict(t='arrow', x=300, y=680, dx=120, dy=50, color='paper', w=8, at=w(1, 10)),
    tx('Salty Lake Water on Top', 1300, 330, 44, 'aqua', at=w(2, 6)),
    tx("Salty Water Can't Dissolve Much More Salt", 960, 250, 46, 'lemon', at=w(3, 2)),
    strike(1020, 620, 90, w(3, 4)),
    cap('Frumkin, Hebrew University (SERC)', w(1, 10)),
])

# S37: Yael Kiro explains: the lake pulls back, fresh groundwater eats the salt, a hollow, a crust, collapse.
c, w = T('S37')
scene('S37', [
    dict(t='x012_ground', x=960, y=480, w=1700, d=540, lake=[[w(1, 3), 1], [w(1, 6, 1.6), 0.15]], gw=[[w(1, 8), 0], [w(1, 14, 1.0), 1]],
         cav=[[w(3, 0), 0], [w(3, 8, 0.6), 1]], sag=[[w(5, 0, -0.2), 0], [w(5, 0, 0.8), 1]], ident='ground',
         sfx=[[w(5, 0), 'rumble', 3]]),
    ch('kiki', 1720, 480, 240, [[0, 'happy'], [w(2, 0), 'excited'], [w(5, 1), 'shocked']], pose=[[0, None], [w(1, 9), 'point'], [w(2, 6), None]]),
    name_tag('Yael Kiro, Weizmann Institute', 1360, 120, w(0, 1)),
    tx('Fresh Water Eats Salt Fast', 600, 130, 54, 'aqua', at=w(2, 0), until=w(4, 0)),
    ic('pie', 360, 300, 150, c=[[w(4, 10), 0], [w(4, 12, 0.8), 1]], at=w(4, 9)),
    tx('A Crust Over a Hollow Pie', 600, 130, 54, 'lemon', at=w(4, 9), until=w(5, 0)),
    tx('Then It Collapses', 600, 130, 60, 'red', at=w(5, 1)),
    cap('CNN (2026); Frumkin (SERC)', w(1, 8)),
])

# S38: Mineral Beach closed in 2015; Jake had to move; an empty tourist complex behind a fence.
c, w = T('S38')
scene('S38', [
    dict(t='x012_ground', x=960, y=880, w=2000, d=520, ident='ground38'),
    dict(t='sign', x=520, y=880, s='Mineral Beach', color='cobalt', w=420, h=110, pole=230, size=42, at=0),
    stamp('Closed in 2015', 520, 360, w(0, 9), 'red', 64),
    dict(t='x012_hole', x=330, y=910, r=70, k=[[w(0, 12), 0], [w(0, 13, 1.0), 1]]),
    ch('bo', [[w(1, 0), -150], [w(1, 0, 2.0), 900], [w(2, 0), 900], [w(2, 3, 1.4), 1100]], 880, 250,
       [[0, 'sad'], [w(2, 4), 'worried']], at=w(1, 0), entrance='none'),
    name_tag('Jake Ben Zaken', 900, 540, w(1, 4)),
    dict(t='x012_block', x=1560, y=880, n=4, fw=320, fh=46, color='grape', at=w(3, 1), opacity=0.7),
    dict(t='rect', x=1560, y=840, w=460, h=80, rx=4, fill='grid', stroke='paper', sw=5, o=0.75, at=w(3, 7)),
    tx('Empty, Behind a Fence', 1560, 560, 42, 'paper', at=w(3, 7)),
    cap('AFP via Phys.org (2021); CNN (2026)', w(0, 9)),
])

# S39: roads crack, tourism folds, at least four people have fallen in (shown only as a warning sign).
c, w = T('S39')
scene('S39', [
    ic('road', 520, 600, 200, c=[[w(0, 3), 0], [w(0, 3, 0.9), 1]], at=0),
    tx('Roads', 520, 720, 44, 'paper', at=w(0, 3)),
    ic('house', 960, 590, 140, at=w(0, 5)),
    tx('Buildings', 960, 720, 44, 'paper', at=w(0, 5)),
    ic('umbrella', 1400, 590, 160, c=[[w(0, 9), 0], [w(0, 10, 0.8), 1]], at=w(0, 8)),
    tx('Tourism', 1400, 720, 44, 'paper', at=w(0, 9)),
    dict(t='warn', x=960, y=300, s=140, at=w(1, 0)),
    tx('At Least 4 People Have Fallen In', 960, 900, 54, 'lemon', at=w(1, 2)),
    ch('bo', 1720, 960, 220, [[0, 'worried'], [w(1, 2), 'sad']]),
    cap('AFP via Phys.org (2021)', w(1, 2)),
])

# S40: Gidon Bromberg: "nature's revenge". Ittai Gavrieli: "dangerous, but magnificent". Both true.
c, w = T('S40')
scene('S40', [
    dict(t='x012_ground', x=960, y=860, w=2000, d=520, ident='ground'),
    dict(t='x012_hole', x=960, y=880, r=200, k=1, at=0),
    ch('reggie', 420, 860, 280, [[0, 'neutral'], [w(0, 6), 'worried']]),
    name_tag('Gidon Bromberg, Environmentalist', 420, 470, w(0, 0)),
    tx('"Nature\'s Revenge"', 520, 200, 64, 'red', at=w(0, 6)),
    ch('kiki', [[w(1, 0, -0.6), 2100], [w(1, 0, 1.4), 1500], [w(1, 6), 1500], [w(1, 7), 1330], [w(2, 0, 0.6), 1460]], 860, 260,
       [[0, 'happy'], [w(1, 5), 'amazed'], [w(2, 0), 'happy']], entrance='none', at=w(1, 0, -0.6)),
    name_tag('Ittai Gavrieli, Geologist', 1500, 480, w(1, 1)),
    tx('"Dangerous, but Magnificent"', 1340, 200, 56, 'aqua', at=w(1, 5)),
    tx('Both Are True', 960, 340, 56, 'lemon', at=w(2, 0)),
    cap('AFP via Phys.org (2021)', w(0, 6)),
])

# =====================================================================================
# 6. It Snows Salt
# =====================================================================================

# S41: two layers like a drink with syrup at the bottom: lighter on top, heavier below, never mixed.
c, w = T('S41')
scene('S41', [
    tx('Two Layers', 960, 130, 76, 'paper', at=w(1, 7)),
    dict(t='x012_glass', x=960, y=560, w=320, h=440, fill=0.85, two=[[w(1, 9), 0], [w(1, 12, 1.0), 1]], at=0),
    tx('Lighter', 1360, 430, 46, 'aqua', at=w(2, 1)),
    tx('Heavier, Saltier', 1400, 680, 46, 'paper', at=w(3, 1)),
    tx('Never Mixed', 960, 900, 54, 'lemon', at=w(4, 1)),
    ch('kiki', 400, 960, 280, [[0, 'happy'], [w(4, 1), 'proud']], pose=[[0, None], [w(2, 0), 'point'], [w(3, 6), None]]),
])

# S42: the top got saltier and heavier; winter 1978-79 it sank; the whole lake turned over and mixed.
c, w = T('S42')
scene('S42', [
    lake(960, 560, 1500, 420, lvl=0.8, two=[[0, 1], [w(0, 8), 1], [w(0, 12, 1.0), 0.45]], topT=120,
         mixed=[[w(2, 3), 0], [w(2, 6, 1.6), 1]]),
    tx('Top Layer: Saltier, Heavier', 960, 140, 60, 'paper', at=w(0, 8), until=w(1, 0)),
    tx('Winter 1978 to 1979', 960, 140, 64, 'lemon', at=w(1, 3)),
    dict(t='arrow', x=760, y=690, dx=0, dy=200, color='paper', w=10, at=w(1, 8)),
    dict(t='arrow', x=1160, y=890, dx=0, dy=-200, color='paper', w=10, at=w(2, 3)),
    tx('It Sank. The Lake Mixed.', 960, 260, 50, 'aqua', at=w(2, 4)),
    ch('kiki', 1760, 560, 230, [[0, 'neutral'], [w(1, 8), 'amazed']]),
    cap('PBS NOVA; Wikipedia', w(1, 3)),
])

# S43: since the early 1980s too salty to hold it all: crystals form, and in summer it snows.
c, w = T('S43')
SNOWY = surf(560, 420, 0.8)
scene('S43', [
    lake(960, 560, 1500, 420, lvl=0.8, mixed=1),
    dict(t='x012_snow', x=960, y=SNOWY, w=1200, h=330, n=60, rate=[[w(1, 5), 0], [w(1, 9), 0.25], [w(2, 3), 0.25], [w(2, 5, 1.0), 1]], ident='snow'),
    tx('Since the Early 1980s', 960, 140, 60, 'paper', at=w(0, 1), until=w(2, 0)),
    tx('Too Salty to Hold It All', 960, 250, 50, 'lemon', at=w(0, 9), until=w(2, 0)),
    tx('In Summer, It Snows', 960, 140, 72, 'lemon', at=w(2, 2)),
    ch('kiki', 1760, 560, 230, [[0, 'neutral'], [w(1, 5), 'thinking'], [w(2, 3), 'amazed']]),
])

# S44: how summer snow works: warm salty top, heat escapes faster than salt, fingers sink, crystals form; winter too.
c, w = T('S44')
scene('S44', [
    lake(960, 560, 1500, 420, lvl=0.8, two=[[w(1, 1), 0], [w(1, 4), 1]], warm=[[w(1, 2), 0], [w(1, 5), 1], [w(6, 1), 1], [w(7, 1, 1.5), 0]],
         topT=110, mixed=[[w(7, 1), 0], [w(7, 4, 1.5), 1]]),
    dict(t='sun', x=1650, y=180, r=[[w(1, 1), 0], [w(1, 3), 80], [w(6, 1), 80], [w(6, 4), 0]], at=w(1, 1), enter='fade'),
    dict(t='x012_heat', x=960, y=SNOWY - 10, w=1100, at=w(3, 1)),
    dict(t='x012_snow', x=960, y=SNOWY + 6, w=1200, h=330, n=60, fingers=[[w(4, 0), 0], [w(4, 6, 1.0), 1], [w(6, 0), 1], [w(6, 3), 0]],
         rate=[[0, 1], [c(1.6), 0.15], [w(5, 8), 0.15], [w(5, 12), 0.7], [w(7, 4), 0.7], [w(7, 8), 1]], ident='snow'),
    tx('Summer', 300, 140, 60, 'tangerine', at=w(1, 0), until=w(6, 0)),
    tx('Warm, Salty Water Stays on Top', 1000, 140, 54, 'paper', at=w(2, 0), until=w(3, 0)),
    tx('Heat Escapes Faster Than Salt', 1000, 140, 54, 'paper', at=w(3, 0), until=w(4, 0)),
    tx('Salty Fingers Cool and Sink', 1000, 140, 54, 'paper', at=w(4, 0), until=w(5, 0)),
    tx('Tiny Crystals Drift Down', 1000, 140, 54, 'lemon', at=w(5, 9), until=w(6, 0)),
    tx('Winter', 300, 140, 60, 'aqua', at=w(6, 0)),
    tx('The Whole Lake Cools', 1000, 140, 54, 'paper', at=w(7, 0)),
    ch('kiki', 1760, 560, 230, [[0, 'happy'], [w(3, 0), 'thinking'], [w(5, 12), 'amazed'], [w(7, 4), 'happy']]),
    cap('UC Santa Barbara; Ouillon et al. 2019', w(4, 0)),
])

# S45: Nadav Lensky: rock salt is growing on the floor right now; a rare place to watch it happen.
c, w = T('S45')
scene('S45', [
    lake(960, 560, 1500, 420, lvl=0.8, mixed=1, salt=[[w(1, 2), 0], [w(1, 6, 1.4), 1]]),
    dict(t='x012_snow', x=960, y=SNOWY + 6, w=1200, h=330, n=60, rate=1, ident='snow'),
    ch('kiki', 1760, 560, 230, [[0, 'neutral'], [w(1, 6), 'amazed'], [w(2, 23), 'excited']]),
    name_tag('Nadav Lensky, Geological Survey', 1260, 300, w(0, 0)),
    tx('Rock Salt Growing on the Floor', 960, 140, 60, 'lemon', at=w(1, 2), until=w(2, 0)),
    tx('How Giant Salt Layers Formed', 960, 140, 60, 'paper', at=w(2, 4), until=w(2, 20)),
    tx('A Rare Place to Watch It Happen', 960, 140, 60, 'aqua', at=w(2, 20)),
    cap('CNN (2026)', w(1, 2)),
])

# S46: the secret: 2011 divers find craters with fresh water bubbling up, carpets of microbes; Danny Ionescu.
c, w = T('S46')
scene('S46', [
    dict(t='x012_under', x=960, y=540, o=1, ident='under'),
    dict(t='rect', x=960, y=1000, w=2000, h=200, rx=0, fill='tangerine', o=0.35, ident='seafloor', at=0),
    dict(t='x012_hole', x=640, y=930, r=170, k=[[w(2, 4), 0], [w(2, 5, 1.0), 1]], ident='crater1'),
    dict(t='x012_hole', x=1320, y=950, r=120, k=[[w(2, 6), 0], [w(2, 7, 1.0), 1]], ident='crater2'),
    dict(t='x012_vapor', x=640, y=920, w=220, n=4, rate=[[w(2, 13), 0], [w(2, 15), 1]], at=w(2, 12), ident='seep1'),
    dict(t='x012_vapor', x=1320, y=940, w=160, n=3, rate=[[w(2, 14), 0], [w(2, 16), 1]], at=w(2, 13), ident='seep2'),
    ic('microbe', 640, 860, 150, at=w(3, 3), ident='microbes'),
    ic('microbe', 1320, 890, 110, at=w(3, 4), ident='microbes2'),
    dict(t='ring', x=960, y=560, r=40, n=14, secs=1.0, color='lemon', pulse=[[0, 0], [w(0, 2), 1], [w(1, 0), 0]], at=0, until=w(1, 2)),
    tx('And the Secret?', 960, 140, 72, 'lemon', until=w(1, 0)),
    tx('2011: First Scientific Dive', 960, 140, 66, 'paper', at=w(1, 1), until=w(2, 0)),
    tx('Craters About 15 m Wide', 960, 140, 62, 'paper', at=w(2, 7), until=w(3, 0)),
    tx('Fresh Water Bubbling Up', 960, 230, 48, 'aqua', at=w(2, 13), until=w(3, 0)),
    tx('Carpets of Microbes', 960, 140, 66, 'lemon', at=w(3, 3)),
    ch('tess', [[w(1, 3), 980]], [[w(1, 3), -120], [w(1, 3, 2.0), 560]], 240, [[0, 'happy'], [w(2, 5), 'amazed']],
       helmet=True, hat=False, motion='float', at=w(1, 3), entrance='none'),
    ch('ollie', [[w(4, 1), 2100], [w(4, 1, 2.0), 1480]], 540, 240, [[0, 'happy'], [w(4, 14), 'excited']],
       helmet=True, hat=False, motion='float', at=w(4, 1), entrance='none'),
    name_tag('Danny Ionescu, Microbiologist', 1300, 240, w(4, 1)),
    cap('LiveScience; National Geographic (2011)', w(1, 3)),
], bg='grid')

# S47: so it isn't completely dead: its life is just very, very small.
c, w = T('S47')
scene('S47', [
    dict(t='x012_under', x=960, y=540, o=1, ident='under'),
    dict(t='rect', x=960, y=1000, w=2000, h=200, rx=0, fill='tangerine', o=0.35, ident='seafloor'),
    dict(t='x012_hole', x=640, y=930, r=170, k=1, ident='crater1'),
    dict(t='x012_hole', x=1320, y=950, r=120, k=1, ident='crater2'),
    dict(t='x012_vapor', x=640, y=920, w=220, n=4, rate=1, ident='seep1'),
    dict(t='x012_vapor', x=1320, y=940, w=160, n=3, rate=1, ident='seep2'),
    ic('microbe', 640, [[0, 860], [1, 760]], [[0, 150], [1, 360]], ident='microbes'),
    ic('microbe', 1320, 890, 110, ident='microbes2'),
    tx("Not Completely Dead", 960, 140, 72, 'lemon', at=w(0, 3)),
    tx('Life, Just Very, Very Small', 960, 250, 56, 'paper', at=w(1, 2)),
    ch('tess', 980, 620, 240, [[0, 'happy'], [w(1, 3), 'love']], pose=[[0, None], [w(1, 2), 'wave'], [1, 'wave']], helmet=True, hat=False, motion='float'),
    ch('ollie', 1480, 600, 240, [[0, 'happy'], [w(0, 6), 'excited']], helmet=True, hat=False, motion='float'),
], bg='grid')

# =====================================================================================
# 7. It Almost Died Before
# =====================================================================================

# S48: maybe this is just nature? Let's go back in time: a year counter runs backwards.
c, w = T('S48')
scene('S48', [
    tx('Maybe This Is Just Nature?', 960, 160, 70, 'paper', at=w(1, 0)),
    dict(t='clock', x=1160, y=560, r=170, rate=[[0, 0], [w(2, 3), 0], [w(2, 4, 0.5), -8], [1, -8]], at=0, label='Back in Time'),
    ch('stella', 600, 960, 290, [[0, 'thinking'], [w(1, 0), 'confused'], [w(2, 3), 'excited']], pose=[[0, 'chin'], [w(2, 0), None]]),
])

# S49: 27,000 years ago, Lake Lisan fills the valley: -160 m, about 200 km long; then it shrinks.
c, w = T('S49')
scene('S49', [
    dict(t='x012_map', x=860, y=600, scale=0.9, coast=1, now=1,
         lisan=[[w(0, 9), 0], [w(0, 12, 2.0), 1], [w(3, 5), 1], [w(3, 6, 2.0), 0]], ident='map'),
    tx('About 27,000 Years Ago', 860, 110, 62, 'lemon', at=w(0, 1), until=w(3, 0)),
    tx('Lake Lisan', 1200, 400, 56, 'aqua', at=w(1, 2), until=w(3, 6)),
    gauge(1700, 560, 700, 0, -500, 100, v=[[w(2, 3), -440], [w(2, 4, 1.4), -160], [w(3, 5), -160], [w(3, 6, 2.0), -440]], lsize=40),
    tx('About 200 km Long', 1200, 760, 46, 'paper', at=w(2, 19), until=w(3, 6)),
    tx('The Ice Age Ended. It Shrank.', 860, 110, 58, 'paper', at=w(3, 1)),
    cap('Wikipedia, Lake Lisan; Quaternary Research', w(1, 2)),
])

# S50: 2010-11: scientists from six countries drill for forty days and pull up 400+ m of mud and salt.
c, w = T('S50')
RIGY = surf(640, 360, 0.8) - 30
crew = []
for i, who in enumerate(['stella', 'bo', 'reggie', 'ollie', 'kiki', 'tess']):
    xx = 790 + i * 66
    a0 = w(0, 6, i * 0.25)
    crew.append(ch(who, [[a0, 560], [a0 + 0.06, xx]], RIGY + 14, 80, 'happy', entrance='none', at=a0, opacity=[[a0, 0], [a0 + 0.03, 1]]))
scene('S50', [
    lake(960, 640, 1700, 360, lvl=0.8),
    ic('rig', 960, RIGY, 150, c=[[w(0, 12), 0], [w(1, 5, 1.0), 1]], at=0),
    *crew,
    tx('2010 and 2011', 960, 120, 64, 'lemon', at=w(0, 1), until=w(1, 4)),
    tx('Six Countries', 600, 260, 48, 'paper', at=w(0, 6)),
    counter(1, 40, 1360, 260, prefix='Day ', at=w(0, 9), secs=2.4, size=64),
    tx('400+ m of Mud and Salt', 960, 120, 60, 'paper', at=w(1, 5)),
    tx('About 200,000 Years of History', 960, 380, 48, 'aqua', at=w(1, 13)),
    cap('CBS News / LiveScience (2011)', w(0, 6)),
])

# S51: deep in the core: 45 m of salt, and on top, rounded beach pebbles. Steven Goldstein.
c, w = T('S51')
scene('S51', [
    tx('Deep in the Core', 960, 120, 70, 'paper', until=w(1, 0)),
    dict(t='x012_core', x=960, y=900, w=1600, h=100, k=[[0, 0], [c(2.0), 1]], hi=[[w(2, 4), 0], [w(2, 5), 1]], at=0),
    tx('About 45 m of Salt', 1300, 760, 46, 'paper', at=w(1, 6)),
    tx('Rounded Pebbles', 760, 760, 42, 'lemon', at=w(2, 5)),
    ic('pebble', 870, [[w(3, 0), 900], [w(3, 0, 1.2), 520]], 70, at=w(3, 0), enter='fade'),
    ch('tess', [[0, -150], [c(2.2), 400], [w(3, 0), 400], [w(3, 0, 0.8), 480]], 820, 280,
       [[0, 'happy'], [w(0, 2), 'thinking'], [w(3, 0), 'shocked'], [w(4, 0), 'amazed']], entrance='none', at=0),
    tx('Beach Pebbles!', 960, 120, 76, 'lemon', at=w(3, 0)),
    name_tag('Steven Goldstein, Lead Scientist', 560, 380, w(5, 0)),
    tx('"Just Like the Beach on Today\'s Shore"', 1200, 260, 44, 'aqua', at=w(5, 9)),
    cap('CBS News / LiveScience (2011)', w(1, 6)),
])

# S52: 120,000 years ago the lake dried up almost completely; the middle was a beach; rain fell to a fifth.
c, w = T('S52')
scene('S52', [
    lake(960, 560, 1700, 420, lvl=[[w(0, 11), 0.75], [w(0, 15, 2.0), 0.03]], dry=[[w(0, 16), 0], [w(1, 5), 1]], ident='lake'),
    tx('About 120,000 Years Ago', 960, 130, 64, 'lemon', at=w(0, 1)),
    tx('A Warm Period Between Ice Ages', 960, 230, 44, 'paper', at=w(0, 5), until=w(1, 4)),
    ic('pebble', 900, 950, 60, at=w(1, 4)), ic('pebble', 1010, 960, 48, at=w(1, 5)),
    tx('The Middle Was a Beach', 960, 230, 48, 'paper', at=w(1, 4), until=w(2, 0)),
    ic('cloud', 1600, 300, [[w(2, 6), 170], [w(2, 10, 1.4), 70]], c=[[w(2, 6), 1], [w(2, 10, 1.4), 0.2]], at=w(2, 1)),
    tx('Rain: About a Fifth of Today', 960, 230, 48, 'aqua', at=w(2, 8)),
    ch('tess', [[w(1, 3), 640], [w(1, 3, 2.4), 820]], 975, 150, [[0, 'happy'], [w(1, 5), 'amazed']], at=w(1, 3), entrance='none', enter='fade'),
    cap('Inside Science (AIP, 2017)', w(0, 14)),
])

# S53: back then it was the climate; today the rain still falls but the water is taken. Zvi Ben-Avraham.
c, w = T('S53')
scene('S53', [
    tx('So Yes, It Nearly Died Before', 960, 120, 60, 'paper', until=w(1, 0)),
    tx('Then: Climate', 480, 120, 56, 'tangerine', at=w(1, 4), until=w(6, 10)),
    dict(t='x012_river', x=480, y=650, scale=0.55, flow=0.15, ds=0.35),
    ic('cloud', 480, 330, 70, at=w(2, 3)),
    tx('Rain Moved Away', 480, 215, 38, 'paper', at=w(2, 6)),
    tx('Now: People', 1440, 120, 56, 'lemon', at=w(3, 0), until=w(6, 10)),
    dict(t='x012_river', x=1440, y=650, scale=0.55, flow=[[w(4, 2), 1], [w(5, 1), 1], [w(5, 6, 1.0), 0.2]], ds=1,
         east=[[w(5, 3), 0], [w(5, 6), 1]], west=[[w(5, 3), 0], [w(5, 6), 1]], eastQ=0.5, westQ=0.5, at=w(3, 0)),
    ic('cloud', 1440, 330, 120, c=1, at=w(3, 2)),
    tx('Taken Before It Arrives', 1440, 215, 38, 'paper', at=w(5, 4)),
    ch('ollie', [[w(6, 0), -150], [w(6, 0, 2.2), 960]], 960, 260, [[0, 'neutral'], [w(6, 9), 'proud']], entrance='none', at=w(6, 0)),
    name_tag('Zvi Ben-Avraham, Chief Scientist', 960, 400, w(6, 0)),
    tx('Caused by People, Not Climate', 960, 120, 64, 'lemon', at=w(6, 11)),
    cap('CBS News / LiveScience (2011)', w(6, 11)),
])

# S54: Lake Lisan took thousands of years to shrink; today's 45 m drop took about 55 years.
c, w = T('S54')
scene('S54', [
    tx('The Same Kind of Drop', 960, 140, 70, 'paper', at=0),
    bar(300, 420, [[w(0, 1), 0], [w(0, 6, 1.0), 1]], 'Lake Lisan Shrinking', val=[[w(0, 4), 'Thousands of Years']], color='aqua', w=1320),
    bar(300, 640, [[w(1, 6), 0], [w(1, 9), 0.035]], "Today's 45 m Drop", val=[[w(1, 8), 'About 55 Years']], color='red', w=1320, at=w(1, 0)),
    ch('ollie', 1560, 960, 240, [[0, 'neutral'], [w(1, 8), 'shocked']]),
])

# =====================================================================================
# 8. Will It Disappear?
# =====================================================================================

# S55: recap icons pulse on their words, slide away; then the big question over an empty lake bed.
c, w = T('S55')
scene('S55', [
    tx("Let's Put the Pieces Together", 960, 130, 62, 'paper', until=w(4, 0)),
    ic('tap', 360, 440, 130, at=w(1, 4), until=w(4, 2)),
    ic('field', 620, 460, 110, at=w(1, 6), until=w(4, 2)),
    dict(t='x012_ponds', x=960, y=450, scale=0.35, cols=3, rows=2, water=1, crust=0.6, at=w(2, 1), until=w(4, 2)),
    gauge(1330, 450, 300, -400, -460, 20, v=[[w(3, 2), -430], [w(3, 7), -445]], lsize=30, at=w(3, 1), until=w(4, 2), ident='g55'),
    dict(t='x012_hole', x=1640, y=480, r=90, k=[[w(3, 10), 0], [w(3, 12, 0.8), 1]], until=w(4, 2)),
    lake(820, 640, 1200, 320, lvl=0.03, dry=1, at=w(4, 3), ident='bed'),
    tx('If It Keeps Falling 1 m a Year...', 960, 130, 58, 'paper', at=w(5, 0), until=w(5, 8)),
    tx('Will It Vanish Completely?', 960, 130, 70, 'lemon', at=w(5, 9)),
    ch('stella', 1640, 960, 260, [[0, 'neutral'], [w(4, 3), 'thinking'], [w(5, 9), 'worried']]),
])

# S56: the myth: "gone by 2050" (one scientist, 2016); most research disagrees; the reason is beautiful.
c, w = T('S56')
scene('S56', [
    badge(960, 200, w(0, 2), 'myth'),
    tx("Here's a Myth", 960, 120, 64, 'paper', at=0),
    dict(t='x012_card', x=900, y=440, title='Headline', v=[[0, 'Gone by 2050?']], size=60, w=640, h=260, at=w(1, 6), tilt=-4),
    tx('One Scientist, 2016', 900, 650, 46, 'paper', at=w(2, 0)),
    stamp('Most Research Disagrees', 900, 790, w(3, 2), 'red', 60),
    tx('And the Reason Is Beautiful', 900, 930, 54, 'lemon', at=w(4, 1)),
    ch('kiki', [[w(3, 0), 2100], [w(3, 0, 1.4), 1620]], 960, 270, [[0, 'neutral'], [w(3, 2), 'proud'], [w(4, 3), 'love']],
       pose=[[0, None], [w(3, 2), 'point'], [w(3, 6), None]], entrance='none', at=w(3, 0)),
    cap('PBS NOVA (2016)', w(2, 0)),
])

# S57: salt holds on to water: drops try to rise and are held; evaporation slows.
c, w = T('S57')
S57Y = surf(560, 440, 0.75)
scene('S57', [
    lake(lvl=0.75),
    dict(t='x012_vapor', x=960, y=S57Y, w=1100, n=12, rate=[[0, 1], [w(2, 10), 1], [w(2, 16, 1.0), 0.2]], at=0),
    dict(t='x012_hold', x=960, y=S57Y, w=900, n=9, hold=[[w(1, 0), 0], [w(1, 4, 1.0), 0.6], [w(2, 10), 0.6], [w(2, 16), 0.95]], at=w(0, 3)),
    tx('Saltier Water Is Harder to Evaporate', 960, 140, 56, 'paper', until=w(1, 0)),
    tx('Salt Holds On to Water', 960, 140, 70, 'lemon', at=w(1, 0), until=w(2, 0)),
    tx('Slower, and Slower', 960, 140, 70, 'aqua', at=w(2, 11)),
    ch('kiki', 1700, 560, 220, [[0, 'happy'], [w(1, 0), 'love'], [w(2, 11), 'proud']]),
])

# S58: evaporation shrinks until it matches the little water flowing in: balanced again, lower down.
c, w = T('S58')
scene('S58', [
    bar(360, 380, 0.14, 'Income: What Still Flows In', color='cobalt', w=1200, at=0),
    bar(360, 560, [[0, 0.6], [w(0, 5), 0.6], [w(0, 11, 1.4), 0.14]], 'Spending: Evaporation', color='tangerine', w=1200, at=0),
    dict(t='x012_balance', x=960, y=800, tilt=[[0, 0.6], [w(0, 5), 0.6], [w(0, 11, 1.4), 0]], at=w(0, 2)),
    tx('Balanced Again', 960, 150, 72, 'lemon', at=w(1, 3)),
    tx('Just Much Lower Down', 1480, 800, 46, 'paper', at=w(1, 6)),
    ch('kiki', 1790, 960, 210, [[0, 'proud'], [w(1, 3), 'happy']]),
])

# S59: how low? model estimates on the gauge: 1998 study band -510 to -560 after ~400 years; 2000 study ~-500.
c, w = T('S59')
G59 = dict(x=1000, y=540, h=700, top=0, bot=-600, ticks=100, band=[-560, -510], lsize=44)
scene('S59', [
    tx('How Low?', 1000, 110, 72, 'paper', until=w(1, 0)),
    badge(1500, 130, w(1, 2)),
    tx('Estimates From Models', 1000, 110, 60, 'lemon', at=w(1, 0)),
    gauge(**G59, v=[[0, -440], [w(2, 9), -440], [w(2, 13, 2.0), -535]], bandO=[[w(2, 9), 0], [w(2, 13), 1]],
          mark2=-500, m2O=[[w(4, 17), 0], [w(4, 18), 1]]),
    tx('1998 Study:\nAbout 400 Years', 450, 460, 50, 'paper', at=w(2, 17)),
    tx('-510 to -560 m', 450, 640, 56, 'lemon', at=w(3, 2)),
    tx('2000 Study:\nAbout -500 m', 1560, 480, 50, 'aqua', at=w(4, 1)),
    ch('kiki', 1620, 960, 210, [[0, 'happy'], [w(0, 1), 'thinking'], [w(3, 2), 'amazed']]),
    cap('Yechieli and Gavrieli 1998; Krumgalz et al. 2000', w(2, 1)),
])

# S60: Emi Ito warned it might go dry much sooner; real uncertainty (a dotted line below the band).
c, w = T('S60')
scene('S60', [
    gauge(**G59, v=-535, bandO=1, mark2=-500, m2O=1, q=[[w(1, 8), 0], [w(1, 12, 1.4), 1]]),
    tx('?', 1080, 960, 80, 'lemon', at=w(1, 12)),
    tx('Not Everyone Is So Sure', 1000, 110, 62, 'paper', until=w(2, 0)),
    ch('tess', 440, 960, 290, [[0, 'neutral'], [w(1, 8), 'worried'], [w(2, 2), 'thinking']]),
    name_tag('Emi Ito, Researcher', 440, 600, w(1, 4)),
    tx('Real Uncertainty', 1000, 110, 66, 'lemon', at=w(2, 2)),
    tx('Dry Much Sooner?', 1520, 820, 46, 'paper', at=w(1, 12)),
    cap('CBS News / LiveScience (2011)', w(1, 4)),
])

# S61: the likely future: a smaller, saltier lake far down, a ring of cracked land; beaches, roads, farms, tourism fade.
c, w = T('S61')
L61 = [[0, 0.6], [w(1, 4), 0.6], [w(1, 9, 2.0), 0.22]]
OLD = surf(520, 460, 0.6)
scene('S61', [
    lake(960, 520, 1700, 460, lvl=L61, salt=[[w(1, 6), 0], [w(1, 9, 2.0), 0.8]], dry=[[w(1, 15), 0], [w(1, 20, 1.0), 1]],
         ghost=[[w(1, 9), 0], [w(1, 11), 1]], oldLvl=0.6),
    tx('Not an Empty Hole', 960, 130, 66, 'paper', at=w(0, 4), until=w(1, 0)),
    tx('Smaller, Saltier, Further Down', 960, 130, 64, 'lemon', at=w(1, 4), until=w(2, 0)),
    dict(t='x012_hole', x=560, y=surf(520, 460, 0.32) + 6, r=44, k=[[w(1, 17), 0], [w(1, 19), 1]]),
    dict(t='x012_hole', x=1380, y=surf(520, 460, 0.36) + 6, r=50, k=[[w(1, 18), 0], [w(1, 20), 1]]),
    tx('The Dead Sea Will Probably Survive', 960, 130, 60, 'aqua', at=w(2, 0), until=w(3, 0)),
    tx("A Lot Around It Won't", 960, 130, 66, 'red', at=w(3, 0)),
    ic('umbrella', 1480, OLD - 70, 80, at=0, opacity=[[w(3, 5), 1], [w(3, 6, 0.8), 0.15]]),
    ic('road', 1600, OLD - 20, 60, at=0, opacity=[[w(3, 6), 1], [w(3, 7, 0.8), 0.15]]),
    ic('field', 1700, OLD - 70, 60, at=0, opacity=[[w(3, 7), 1], [w(3, 8, 0.8), 0.15]]),
    ic('house', 1800, OLD - 90, 60, at=0, opacity=[[w(3, 10), 1], [w(3, 11, 0.8), 0.15]]),
    ch('stella', 300, OLD, 200, [[0, 'neutral'], [w(3, 4), 'sad']], at=w(0, 2)),
    ch('reggie', 170, OLD - 20, 210, [[0, 'neutral'], [w(3, 6), 'sad']], at=w(0, 3)),
    ch('ollie', 430, OLD + 30, 180, [[0, 'neutral'], [w(3, 8), 'sad']], at=w(0, 4)),
])

# =====================================================================================
# 9. Can It Be Saved?
# =====================================================================================

# S62: to hold its level the lake needs about 800 million cubic metres a year; it gets about an eighth.
c, w = T('S62')
scene('S62', [
    tx('To Hold Its Level Today', 960, 150, 66, 'paper', at=0),
    bar(300, 430, [[w(0, 9), 0], [w(0, 12, 1.0), 1]], 'Needed', val=[[w(0, 9), 'About 800 Million m³ a Year']], color='aqua', w=1320),
    bar(300, 650, [[w(1, 4), 0], [w(1, 6), 0.125]], 'Gets', val=[[w(1, 5), 'About an Eighth']], color='red', w=1320, at=w(1, 0)),
    ch('ollie', 960, 960, 240, [[0, 'neutral'], [w(1, 5), 'worried']]),
])

# S63: the Red Sea pipeline hope: 2013 agreement; a plant in Jordan; leftover salty water piped north.
c, w = T('S63')
scene('S63', [
    dict(t='x012_map', x=1500, y=470, scale=0.55, coast=0, now=1, ponds=1, gulf=[[w(0, 9), 0], [w(0, 11), 1]],
         pipe=[[w(2, 20), 0], [w(2, 24, 1.4), 1]], ident='map'),
    tx('Red Sea', 1650, 960, 40, 'aqua', at=w(0, 10), ident='lbl_red'),
    tx('Dead Sea', 1660, 470, 40, 'paper', at=0, ident='lbl_dead'),
    tx('The Big Hope: a Pipeline', 520, 120, 56, 'paper', at=w(0, 5), until=w(1, 0)),
    tx('2013 Agreement', 520, 120, 60, 'lemon', at=w(1, 1), ident='agree'),
    dict(t='chips', x=520, y=260, items=['Jordan', 'Israel', 'Palestinian Authority'], vertical=True, gap=84, size=40,
         on=[[w(1, 3), 0], [w(1, 8), 3]], at=w(1, 3), ident='parties'),
    ch('reggie', 320, 900, 200, 'happy', at=w(1, 4)),
    ch('bo', 520, 900, 190, 'happy', at=w(1, 5)),
    ch('ollie', 720, 900, 180, 'happy', at=w(1, 7)),
    tx('Sea Water to Drinking Water', 1180, 880, 34, 'paper', at=w(2, 6), ident='seawater'),
    cap('Wilson Center (2024)', w(1, 1)),
])

# S64: it stalled: money, politics, algae and gypsum worries; 2021 Jordan dropped it; Eran Halfi: slow, not stop.
c, w = T('S64')
scene('S64', [
    dict(t='x012_map', x=1500, y=470, scale=0.55, coast=0, now=1, ponds=1, gulf=1, pipe=[[0, 1], [w(0, 1), 1], [w(0, 1, 1.0), 0.5], [w(2, 4), 0.5], [w(2, 6, 1.2), 0]], ident='map'),
    tx('Red Sea', 1650, 960, 40, 'aqua', at=0, ident='lbl_red'),
    tx('Dead Sea', 1660, 470, 40, 'paper', at=0, ident='lbl_dead'),
    tx('2013 Agreement', 520, 120, 60, 'lemon', at=0, until=c(0.6), ident='agree'),
    dict(t='chips', x=520, y=260, items=['Jordan', 'Israel', 'Palestinian Authority'], vertical=True, gap=84, size=40, on=3, at=0, until=c(1.4), ident='parties'),
    tx('Sea Water to Drinking Water', 1180, 880, 34, 'paper', at=0, until=c(0.8), ident='seawater'),
    ch('reggie', [[0, 320], [c(2.4), -200]], 900, 200, 'neutral', entrance='none'),
    ch('bo', [[0, 520], [c(0.4), 520], [c(2.8), -200]], 900, 190, 'neutral', entrance='none'),
    tx('It Stalled', 520, 120, 66, 'red', at=c(0.9), until=w(2, 0)),
    dict(t='bubble', x=560, y=420, w=600, h=280, tail=1, at=w(1, 4), until=w(3, 8)),
    tx('Money, Politics', 560, 350, 40, 'paper', at=w(1, 0), until=w(3, 8)),
    ic('microbe', 460, 450, 90, at=w(1, 10), until=w(3, 8)),
    tx('Algae', 460, 520, 34, 'aqua', at=w(1, 10), until=w(3, 8)),
    ic('crystal', 680, 440, 80, at=w(1, 16), until=w(3, 8)),
    tx('Gypsum', 680, 520, 34, 'paper', at=w(1, 16), until=w(3, 8)),
    tx('2021: Jordan Dropped the Plan', 560, 120, 52, 'lemon', at=w(2, 1)),
    ch('kiki', 1000, 960, 230, [[0, 'neutral'], [w(1, 9), 'worried']], at=w(1, 4)),
    ch('ollie', [[0, 720], [w(3, 0), 720], [w(3, 0, 1.6), 360]], [[0, 900], [c(1.0), 960]], 230, [[0, 'neutral'], [w(3, 3), 'thinking']], entrance='none'),
    name_tag('Eran Halfi, Hydrologist', 360, 650, w(3, 3)),
    tx('"Slow the Drop, Not Stop It"', 600, 420, 54, 'lemon', at=w(3, 10)),
    cap('Times of Israel (2021); AFP via Phys.org (2021)', w(2, 1)),
])

# S65: Project Prosperity: solar power one way, water the other; froze in late 2023; a yearly water deal expired in 2026.
c, w = T('S65')
scene('S65', [
    tx('Next: Project Prosperity', 960, 120, 66, 'paper', at=w(0, 1), until=w(1, 0)),
    dict(t='line', x=960, y=330, dx=0, dy=420, color='paper', dashed=True, w=5, at=0),
    tx('Jordan', 1360, 300, 46, 'paper', at=w(0, 6)),
    tx('Israel', 560, 300, 46, 'paper', at=w(0, 12)),
    ic('panel', [[w(0, 4), 1360], [w(0, 7, 1.6), 560]], 560, 150, at=w(0, 4), opacity=[[w(1, 9), 1], [w(1, 11, 1.4), 0.4]]),
    ic('drop', [[w(0, 9), 560], [w(0, 12, 1.6), 1360]], 560, 150, at=w(0, 9), opacity=[[w(1, 9), 1], [w(1, 11, 1.4), 0.4]]),
    tx('Late 2023: Frozen', 960, 120, 66, 'lemon', at=w(1, 7), until=w(2, 0)),
    dict(t='x012_card', x=960, y=850, title='Yearly Water Deal', v=[[w(2, 0), '2026'], [w(2, 10), 'Expired']], color='red', size=60,
         w=520, h=220, at=w(2, 1), tilt=-3),
    cap('Wilson Center (2024); The National (2026)', w(1, 7)),
])

# S66: November 2026: Jordan breaks ground at Aqaba; ready ~2030; 300 million m³ a year for taps, not the lake.
c, w = T('S66')
scene('S66', [
    tx('November 2026: Aqaba', 960, 120, 66, 'lemon', at=w(0, 1)),
    dict(t='rect', x=620, y=900, w=900, h=40, rx=12, fill='tangerine', o=0.5, at=0),
    ic('factory', 620, [[w(0, 5), 940], [w(0, 7, 1.6), 790]], [[w(0, 5), 120], [w(0, 7, 1.6), 220]], at=w(0, 5), enter='fade'),
    tx('Planned: End of 2030', 620, 300, 50, 'paper', at=w(1, 4)),
    counter(0, 300, 620, 440, suffix=' Million m³ a Year', at=w(1, 13), secs=1.8, size=56),
    ic('tap', 1500, 400, 130, at=w(2, 3)),
    dict(t='arrow', x=880, y=700, dx=520, dy=-260, color='aqua', w=12, at=w(2, 4)),
    tx('Taps', 1500, 520, 44, 'aqua', at=w(2, 4)),
    lake(1500, 760, 460, 160, lvl=0.6, ident='minilake', at=w(2, 5)),
    dict(t='arrow', x=880, y=820, dx=440, dy=20, color='paper', w=10, at=w(2, 6)),
    strike(1120, 830, 90, w(2, 7, 0.2)),
    ch('bo', 220, 960, 250, [[0, 'happy'], [w(0, 7), 'excited'], [w(2, 7), 'neutral']], at=w(0, 4)),
    cap('Smart Water Magazine; JICA (Nov 2026)', w(0, 5)),
])

# S67: Peleg Gottdiener: a treasure, but no urgency. The 1960s level is gone; slow the fall, share the river.
c, w = T('S67')
scene('S67', [
    lake(820, 600, 1220, 360, lvl=0.7, ident='lake'),
    dict(t='ring', x=820, y=surf(600, 360, 0.7) + 40, r=60, n=16, secs=1.2, color='lemon', pulse=[[w(0, 11), 0], [w(0, 12), 1], [w(1, 0), 0.2]], at=w(0, 11)),
    ch('reggie', [[0, -150], [c(2.0), 280]], 600, 230, [[0, 'happy'], [w(1, 6), 'worried'], [w(5, 19), 'happy']], entrance='none', at=0),
    name_tag('Peleg Gottdiener, EcoPeace', 640, 120, w(0, 0)),
    tx('"A Treasure"', 860, 240, 60, 'lemon', at=w(0, 12), until=w(1, 0)),
    dict(t='clock', x=1500, y=300, r=110, rate=[[0, 0.15], [1, 0.05]], at=w(1, 6), until=w(3, 0), label='No Sense of Urgency'),
    tx('Back to the 1960s Level?\nProbably Impossible', 860, 230, 50, 'paper', at=w(3, 1), until=w(4, 0)),
    gauge(1800, 600, 620, -400, -560, 40, v=[[w(4, 2), -440], [w(4, 12, 3.0), -470]], lsize=36, at=w(4, 0)),
    tx('Slow the Fall, One Day Stop It', 860, 240, 52, 'lemon', at=w(4, 4), until=w(5, 0)),
    tx('More Water Down the Jordan River', 860, 240, 52, 'aqua', at=w(5, 3), until=w(5, 16)),
    tx('Work Together', 860, 240, 70, 'lemon', at=w(5, 19)),
    ch('bo', [[w(5, 14), -150], [w(5, 14, 1.8), 150]], 600, 220, [[0, 'happy']], entrance='none', at=w(5, 14)),
    ch('ollie', [[w(5, 15), 2100], [w(5, 15, 2.0), 1520]], 600, 210, [[0, 'happy']], entrance='none', at=w(5, 15)),
    cap('CNN (2026); AFP via Phys.org (2021)', w(1, 6)),
])

# =====================================================================================
# 10. Down, but Not Gone
# =====================================================================================

# S68: not a curse, not mainly climate: taps, fields and ponds. Each made sense; together they drained a sea.
c, w = T('S68')
L68 = [[0, 0.8], [w(5, 3), 0.8], [w(5, 4, 2.0), 0.45]]
scene('S68', [
    tx('Why Is the Dead Sea Dying?', 960, 120, 66, 'paper', until=w(1, 0)),
    tx('Not a Curse', 960, 120, 66, 'paper', at=w(1, 0), until=w(2, 0)), strike(960, 120, 200, w(1, 2), until=w(2, 0)),
    tx('Not Mainly Climate', 960, 120, 66, 'paper', at=w(2, 0), until=w(3, 0)), strike(960, 120, 280, w(2, 3), until=w(3, 0)),
    ic('tap', [[w(3, 9), 520], [w(5, 0), 720]], 340, 120, at=w(3, 9)),
    ic('field', 960, 360, 110, at=w(3, 10)),
    dict(t='x012_ponds', x=[[w(3, 13), 1400], [w(5, 0), 1200]], y=340, scale=0.32, cols=3, rows=2, water=1, crust=0.6, at=w(3, 12)),
    tx('Each Made Sense on Its Own', 960, 120, 62, 'aqua', at=w(4, 0), until=w(5, 0)),
    tx('Together, They Drained a Sea', 960, 120, 66, 'lemon', at=w(5, 0)),
    lake(860, 560, 1300, 400, lvl=L68, ident='lake'),
    ch('reggie', 150, 560, 200, [[0, 'neutral'], [w(1, 0), 'thinking'], [w(5, 0), 'sad']]),
    ch('ollie', 1570, 560, 180, [[0, 'neutral'], [w(2, 0), 'thinking'], [w(5, 0), 'worried']], at=w(0, 3)),
])

# S69: it probably won't vanish: it sinks for centuries until salt and physics slow it to a stop.
c, w = T('S69')
scene('S69', [
    lake(860, 560, 1300, 400, lvl=[[0, 0.45], [w(2, 3), 0.45], [w(2, 12, 3.0), 0.25]], ident='lake'),
    gauge(1810, 560, 600, -400, -600, 50, v=[[w(2, 3), -440], [w(2, 12, 3.0), -530]], band=[-560, -500], bandO=[[w(2, 3), 0], [w(2, 6), 1]], lsize=36),
    tx("It Probably Won't Vanish", 860, 130, 64, 'aqua', at=w(1, 1), until=w(2, 0)),
    tx('It Sinks for Centuries, Then Stops', 860, 130, 58, 'paper', at=w(2, 2), until=w(3, 0)),
    ic('umbrella', 380, 470, 80, at=0, opacity=[[w(4, 4), 1], [w(4, 7, 1.0), 0.15]]),
    ic('house', 1360, 470, 70, at=0, opacity=[[w(4, 5), 1], [w(4, 8, 1.0), 0.15]]),
    tx('How Much Do We Lose\non the Way Down?', 860, 160, 60, 'lemon', at=w(4, 0)),
    ch('reggie', 150, 560, 200, [[0, 'sad'], [w(1, 1), 'happy'], [w(4, 4), 'sad']]),
    ch('ollie', 1570, 560, 180, [[0, 'worried'], [w(1, 1), 'happy'], [w(4, 5), 'worried']]),
])

# =====================================================================================
# 11. Outro
# =====================================================================================

# S70: Stella floats again; it nearly vanished once; this time it's up to us; two choice cards.
c, w = T('S70')
scene('S70', [
    heat(at=0),
    ch('stella', 960, y1(0.75), 260, [[0, 'happy'], [w(1, 5), 'proud'], [w(2, 3), 'thinking'], [w(3, 0), 'happy']], motion='float', entrance='float'),
    lake(lvl=0.75, ghost=[[w(0, 3), 0], [w(0, 6), 1], [w(1, 0), 0]], oldLvl=0.05),
    tx('It Nearly Disappeared Once', 960, 130, 62, 'paper', at=w(0, 3), until=w(1, 0)),
    tx('This Time, It Is Up to Us', 960, 130, 66, 'lemon', at=w(1, 2), until=w(3, 0)),
    dict(t='x012_card', x=480, y=330, title='More Drinking Water', v=[[0, 'A']], color='cobalt', size=80, w=440, h=220, at=w(2, 5), tilt=-3),
    dict(t='x012_card', x=1440, y=330, title='Save a Famous Lake', v=[[0, 'B']], color='flamingo', size=80, w=440, h=220, at=w(2, 12), tilt=3),
    tx('Tell Us in the Comments', 960, 130, 62, 'lemon', at=w(3, 0)),
])

# S71: next time: antibiotics; subscribe; keep asking the big questions.
c, w = T('S71')
scene('S71', [
    tx('Next Time', 960, 130, 60, 'paper', at=0),
    dict(t='x012_card', x=960, y=360, title='What If Antibiotics', v=[[0, 'Stopped Working?']], color='red', size=56, w=640, h=230, at=w(0, 2), tilt=-2),
    ic('microbe', 960, 560, 160, at=w(0, 6)),
    dict(t='chips', x=960, y=720, items=['Subscribe'], color='red', size=56, at=w(1, 0)),
    tx('Keep Asking the Big Questions', 960, 880, 60, 'lemon', at=w(2, 0)),
    ch('stella', 300, 960, 280, [[0, 'happy'], [w(2, 0), 'excited']], pose=[[0, None], [w(2, 0), 'wave'], [1, 'wave']]),
    ch('ollie', 1620, 960, 260, [[0, 'happy'], [w(2, 0), 'excited']], pose=[[0, None], [w(2, 1), 'waveL'], [1, 'waveL']], at=w(1, 0)),
])

SKIP_KEYS = {'pts', 'band', 'sfx', 'items', 'marks', 'wear'}


def strict(v):
    """Keyframe times must rise strictly (the engine interpolates between them). Nudge ties apart."""
    if not (isinstance(v, list) and len(v) > 1 and all(isinstance(q, list) and len(q) == 2 and isinstance(q[0], (int, float)) for q in v)):
        return v
    a = [float(q[0]) for q in v]
    for i in range(1, len(a)):
        if a[i] <= a[i - 1]: a[i] = a[i - 1] + 0.0004
    if a[-1] > 1.0:
        a[-1] = 1.0
        for i in range(len(a) - 2, -1, -1):
            if a[i] >= a[i + 1]: a[i] = a[i + 1] - 0.0004
    return [[round(x, 4), q[1]] for x, q in zip(a, v)]


finish()
import json as _json
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.json')
_S = _json.load(open(_p))
for _s in _S:
    for _e in _s['els']:
        for _k in list(_e):
            if _k not in SKIP_KEYS: _e[_k] = strict(_e[_k])
_json.dump(_S, open(_p, 'w'), indent=1)
