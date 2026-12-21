"""Writes scenes.json for video 010 (Yellowstone supervolcano). Times are fractions of each scene.

Run: python3 videos/010-yellowstone-supervolcano/make_scenes.py
Scene ids follow narration/script.md and screenplay.md (S01..S63). Every action lands on its word:
w('phrase') is the scene fraction at which the narrator starts saying `phrase` (worked out from the
sentence times in narration/timing.json, so a re-recorded narration re-times everything).
"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
import scenekit as SK

init(__file__)
GY = 930  # feet line of the cast on the studio floor


def _norm(s):
    s = s.lower().replace("\u2019", "'")
    s = re.sub(r"(?<=\d)[,.](?=\d)", '', s)   # 2,450 -> 2450 ; 3.46 -> 346 (same rule for phrase and text)
    s = s.replace("'", '')
    return re.sub(r"[^a-z0-9 ]", ' ', s)


def _match(words, target, i):
    """Whole words, except the last target word may be the start of a longer word (Let -> lets)."""
    for j, tw in enumerate(target):
        w_ = words[i + j]
        if not (w_ == tw or (j == len(target) - 1 and w_.startswith(tw))):
            return False
    return True


def word_time(sid, phrase, n=0):
    """Seconds after the scene's speech start at which `phrase` starts (n = which occurrence)."""
    P = next(p for p in SK.TIMING['paragraphs'] if p['scene'] == sid)
    t0 = P['start']
    hits = 0
    for s in P['sentences']:
        words = _norm(s['text']).split()
        target = _norm(phrase).split()
        for i in range(len(words) - len(target) + 1):
            if _match(words, target, i):
                if hits == n:
                    per = (s['end'] - s['start']) / max(1, len(words))
                    return round(s['start'] - t0 + i * per, 3)
                hits += 1
    raise KeyError(f'{sid}: "{phrase}" not found')


def K(sid):
    c = cue(sid)
    def w(phrase, d=0.0, n=0): return c(word_time(sid, phrase, n) + d)
    return c, w


def tag(s, x, y, at, color=None, until=None):
    e = dict(t='x010_tag', s=s, x=x, y=y, at=at)
    if color: e['color'] = color
    if until is not None: e['until'] = until
    return e


# =====================================================================================  1. Hook
c, w = K('S01')
scene('S01', [
    dict(t='x010_pool', x=1180, y=GY + 10, r=260, ident='pool'),
    dict(t='x010_boardwalk', x=960, y=GY + 4, w=2100, ident='walk'),
    ch('kiki', [[0, -160], [w('Kiki'), -160], [w('standing'), 640]], GY, 300, [[0, 'happy'], [w('photo'), 'excited'], [w('no idea'), 'neutral'], [w('feet'), 'confused']],
       pose=[[0, None], [w('taking'), 'point'], [w('no idea'), None]], entrance='none'),
    dict(t='x010_phone', x=740, y=GY - 190, s=0.45, screen='', bg='cobalt', at=w('taking'), until=w('no idea'), ident='camera'),
    dict(t='burst', x=760, y=GY - 210, r=90, color='paper', at=w('photo'), secs=0.5, sfx=[[w('photo'), 'tick', 3]]),
    tx('Yellowstone National Park', 960, 150, 64, 'paper', at=w('Yellowstone')),
])

c, w = K('S02')
scene('S02', [
    dict(t='x010_ground', x=960, y=[[0, GY + 30], [w('Four'), GY + 30], [w('under the rock'), 330]], h=1500, ident='ground'),
    dict(t='x010_boardwalk', x=960, y=[[0, GY + 4], [w('Four'), GY + 4], [w('under the rock'), 304]], w=2100, ident='walk'),
    ch('kiki', 640, [[0, GY], [w('Four'), GY], [w('under the rock'), 300]], [[0, 300], [w('Four'), 300], [w('under the rock'), 150]], [[0, 'confused'], [w('giant'), 'amazed']], entrance='none'),
    dict(t='x010_magma', x=960, y=[[0, 1500], [w('Four'), 1500], [w('under the rock'), 800]], r=230, swell=[[w('breathing'), 0], [w('breathing', 0.9), 1], [w('breathing', 2.6), 0]], ident='magma',
         sfx=[[w('giant'), 'rumble', 4]]),
    dict(t='line', x=1500, y=330, dx=0, dy=420, color='paper', w=4, dashed=True, at=w('Four', 0.6)),
    tx('≈ 4 km Down', 1650, 560, 56, 'lemon', at=w('Four', 0.6)),
    tx('Partly Melted', 960, 640, 46, 'paper', at=w('Some of it')),
    cap('Rice University; Duan et al., Nature 2025', w('breathing')),
])

c, w = K('S03')
scene('S03', [
    dict(t='x010_magma', x=[[0, 960], [w('threw out', -0.6), 960], [w('threw out', 0.6), 260]], y=[[0, 800], [w('threw out', 0.6), 900]],
         r=[[0, 230], [w('threw out', 0.6), 90]], ident='magma'),
    dict(t='x010_cube', x=620, y=640, e=[[w('threw out'), 12], [w('threw out', 2.2), 250], [w('Spread', 0.2), 250], [w('bury', 0.2), 0]],
         at=w('threw out'), sfx=[[w('threw out'), 'rumble', 3]]),
    counter(0, 1000, x=620, y=230, suffix=' km³', size=96, at=w('threw out'), secs=2.2, color='lemon'),
    tx('Rock and Ash', 620, 330, 44, 'paper', at=w('rock and ash')),
    dict(t='x010_state', k='ct', x=1300, y=600, s=1.2, color='#9AA0B5', label='Connecticut', at=w('Spread', -0.4),
         f=[[w('bury'), 0], [w('seventy'), 0.85]]),
    tx('≈ 70 m Deep', 1200, 880, 56, 'lemon', at=w('seventy')),
    badge(1450, 880, at=w('seventy', 0.5)),
    dict(t='x010_rect', anchor='bottom', x=1760, y=820, w=80, h=[[w('twenty'), 10], [w('border'), 440]], rx=8, fill='grape', at=w('twenty')),
    tx('20 Storeys', 1740, 330, 40, 'paper', at=w('twenty', 0.6)),
    cap('USGS; US Census Bureau', w('threw out')),
])

c, w = K('S04')
scene('S04', [
    ch('bo', 1240, GY, 320, [[0, 'worried'], [w('fleeing'), 'shocked'], [w('overdue'), 'scared']], at=w('Every', -0.2)),
    dict(t='x010_phone', x=1110, y=GY - 200, s=0.55, screen=[[0, 'NEWS'], [w('animals'), 'ANIMALS\nFLEEING'], [w('ground'), 'GROUND\nBULGING'], [w('overdue'), 'OVERDUE!!']], at=w('Every')),
    dict(t='chips', x=540, y=300, items=['Animals Fleeing!', 'Ground Bulging!', "It's Overdue!"], colors=['flamingo', 'tangerine', 'lemon'], vertical=True, gap=130, size=44,
         on=[[w('animals'), 0], [w('animals', 0.6), 1], [w('ground'), 1], [w('ground', 0.6), 2], [w('overdue'), 2], [w('overdue', 0.6), 3]], at=w('animals', -0.1)),
    tx('Every Year or Two...', 960, 130, 64, 'paper', at=0),
    cap('USGS Yellowstone Volcano Observatory', w('overdue')),
])

c, w = K('S05')
scene('S05', [
    tx('Two Honest Questions', 960, 150, 64, 'paper', at=0, until=w('Let', -0.4)),
    ch('ollie', 300, GY, 300, [[0, 'thinking'], [w('Is Yellowstone'), 'confused'], [w('behind'), 'excited']], at=w('So today', -0.3)),
    ch('bo', 1560, GY, 320, [[0, 'scared'], [w('how bad'), 'worried']]),
    dict(t='bubble', x=900, y=380, w=800, h=280, at=w('Is Yellowstone', -0.3), until=w('next door', 0.2)),
    tx('Is It About to Blow?', 900, 330, 54, 'paper', at=w('Is Yellowstone'), until=w('next door', 0.2)),
    tx('How Bad Would It Be?', 900, 430, 54, 'lemon', at=w('how bad'), until=w('next door', 0.2)),
    dict(t='town', x=620, y=700, w=260, at=w('next door')),
    dict(t='city', x=920, y=700, w=240, fill='cobalt', at=w('your city')),
    dict(t='globe', x=1220, y=600, r=[[w('whole planet'), 30], [w('whole planet', 1.2), 130]], at=w('whole planet'), ident='globe5'),
    tx("Let's Go Behind the Question", 960, 160, 60, 'lemon', at=w('Let'), enter='stamp'),
])

# =====================================================================================  2. A Volcano You Can Drive Through
c, w = K('S06')
scene('S06', [
    dict(t='x010_cone', x=900, y=820, s=1.0, sink=[[w('No cone'), 0], [w('No peak'), 1]], ident='cone', sfx=[[w('No cone'), 'glide_down', 3]]),
    dict(t='rect', x=960, y=835, w=1920, h=30, fill='#3C8C5A', at=0),
    ch('stella', 1500, GY, 300, [[0, 'happy'], [w('climb'), 'thinking'], [w('No cone'), 'happy']], pose=[[0, None], [w('No cone', -0.3), 'point'], [w('No peak', 1.0), None]]),
    tx('Not a Mountain', 900, 180, 72, 'paper', at=w('No cone')),
])

c, w = K('S07')
scene('S07', [
    dict(t='circle', x=900, y=520, r=[[0, 40], [w('hole', 0.4), 150], [w('bowl'), 300]], fill='grid', stroke='paper', w=6, at=0, ident='caldera', scale=1),
    tx('Instead: a Hole', 900, 150, 64, 'paper', at=0, until=w('85', -0.4)),
    dict(t='circle', x=900, y=520, r=[[w('bowl'), 0], [w('caldera'), 250]], fill='#2F7A55', at=w('bowl')),
    dict(t='line', x=600, y=520, dx=600, dy=0, color='paper', w=10, at=w('caldera')),
    dict(t='x010_truck', x=[[w('Millions', -0.3), 560], [w('noticing'), 1140]], y=505, s=0.32, at=w('Millions', -0.3), sfx=[[w('Millions'), 'move', 2]]),
    tx('85 km', 900, 180, 52, 'lemon', at=w('85')),
    tx('45 km', 1310, 520, 52, 'lemon', at=w('45')),
    counter(0, 4.8, x=900, y=900, suffix=' Million Visits (2025)', dec=1, size=60, at=w('In 2025'), secs=1.8, color='paper'),
    ch('stella', 1600, GY, 280, [[0, 'happy'], [w('without noticing'), 'amazed']]),
    cap('USGS; National Park Service', w('In 2025')),
])

c, w = K('S08')
scene('S08', [
    dict(t='x010_collapse', x=900, y=560, drain=[[w('empties'), 0], [w('so fast'), 1]], fall=[[w('falls'), 0], [w('hole'), 1]], ident='collapse', sfx=[[w('falls', 0.3), 'impact', 4]]),
    ch('stella', 1600, GY, 280, [[0, 'thinking'], [w('falls'), 'shocked'], [w('cave'), 'happy']], pose=[[0, None], [w('falls', -0.2), 'armsUp'], [w('cave'), None]]),
    tx('Caldera = Collapse', 900, 150, 72, 'lemon', at=w('less like')),
])

c, w = K('S09')
scene('S09', [
    tx('Why Is There a Volcano Here?', 960, 150, 60, 'paper', at=0, until=w('Deep', -0.2)),
    dict(t='x010_ground', x=960, y=420, h=900, ident='ground9', grass=True),
    dict(t='x010_hotspot', x=960, y=1100, h=560, k=[[w('hotspot'), 0], [w('rising'), 1]], at=w('Deep', -0.3), sfx=[[w('rising'), 'rise', 3]]),
    tx('Hotspot', 1300, 700, 64, 'lemon', at=w('hotspot')),
    ch('stella', 400, 420, 200, [[0, 'thinking'], [w('hotspot'), 'excited'], [w('stays put'), 'happy']], pose=[[0, None], [w('hotspot'), 'point'], [w('stays put'), None]]),
    cap('USGS', w('stays put')),
])

c, w = K('S10')
scene('S10', [
    dict(t='x010_sheet', x=1180, y=420, w=1300, slide=[[w('North America'), 0], [w('continent'), 420]], marks=4, ident='sheet'),
    dict(t='arrow', x=1500, y=280, dx=-300, dy=0, color='aqua', w=8, at=w('slides')),
    tx('Southwest', 1360, 240, 40, 'aqua', at=w('slides')),
    tx('A Few cm a Year', 1100, 640, 56, 'lemon', at=w('few centimetres')),
    dict(t='x010_gauge', x=300, y=740, h=200, w=50, f=[[w('fingernails'), 0], [w('grow'), 0.6]], label='Fingernail', at=w('fingernails', -0.2)),
    ch('ollie', 520, GY, 260, [[0, 'happy'], [w('fingernails'), 'amazed'], [w('candle'), 'thinking']], at=w('fingernails', -0.4)),
    cap('USGS; Yaemsiri et al. 2010', w('fingernails')),
])

c, w = K('S11')
scene('S11', [
    dict(t='x010_track', x=960, y=540, k=[[w('scorch', -0.3), 0], [w('scorch', 1.6), 3], [w('750'), 5], [w('seventeen'), 9]], ident='track'),
    tx('750+ km · ≈ 17 Million Years', 960, 860, 56, 'lemon', at=w('750')),
    tx('Idaho', 560, 760, 40, 'paper', at=w('Idaho')),
    tx('Yellowstone', 1340, 300, 44, 'tangerine', at=w('Yellowstone is')),
    ch('ollie', 1650, GY, 260, [[0, 'thinking'], [w('Yellowstone is'), 'happy']]),
    cap('USGS', w('750')),
])

# =====================================================================================  3. The Three Giant Eruptions
c, w = K('S12')
scene('S12', [
    dict(t='line', x=260, y=640, dx=1400, dy=0, color='paper', w=6, ident='tline'),
    dict(t='circle', x=300, y=640, r=[[w('three'), 0], [w('three', 0.4), 18]], fill='tangerine', at=w('three'), ident='dot1'),
    dict(t='circle', x=820, y=640, r=[[w('three', 0.3), 0], [w('three', 0.7), 18]], fill='tangerine', at=w('three', 0.3)),
    dict(t='circle', x=1270, y=640, r=[[w('three', 0.6), 0], [w('three', 1.0), 18]], fill='tangerine', at=w('three', 0.6)),
    tx('2.1 Million Years Ago', 300, 720, 32, 'paper', at=w('three', 0.2), ident='lab1'),
    tx('1.3 Million', 820, 720, 32, 'paper', at=w('three', 0.5)),
    tx('631,000', 1270, 720, 32, 'paper', at=w('three', 0.8)),
    tx('Today', 1640, 720, 32, 'aqua', at=w('caldera')),
    ch('stella', [[0, -150], [w('In the last'), 1640]], GY, 260, [[0, 'happy'], [w('three'), 'excited']], entrance='none'),
    cap('USGS', w('three')),
])

c, w = K('S13')
scene('S13', [
    dict(t='line', x=260, y=640, dx=1400, dy=0, color='paper', w=6, ident='tline', until=w('monster', -0.2)),
    dict(t='circle', x=300, y=640, r=[[0, 18], [w('first'), 18], [w('first', 0.6), 34]], fill='tangerine', ident='dot1', until=w('monster', -0.2)),
    tx('2.1 Million Years Ago', 300, 720, 32, 'paper', at=0, ident='lab1', until=w('monster', -0.2)),
    tx('The First', 960, 160, 64, 'paper', at=w('first', -0.2), until=w('monster', -0.3)),
    dict(t='x010_cube', x=700, y=560, e=[[w('monster', -0.4), 0], [w('monster', 0.8), 380]], color='tangerine', label='2,450 km³', sub='2.1 Million Years Ago', below=80, ident='cube1', sfx=[[w('monster'), 'big', 4]]),
    tx('The Monster', 1300, 300, 80, 'lemon', at=w('monster')),
    ch('stella', 1500, GY, 280, [[0, 'happy'], [w('monster'), 'amazed']]),
    cap('USGS', w('2,450')),
])

c, w = K('S14')
scene('S14', [
    dict(t='x010_cube', x=620, y=520, e=380, color='tangerine', label='2,450 km³', below=80, ident='cube1'),
    dict(t='x010_cone', x=1400, y=700, s=0.45, at=w('meet'), ident='helens'),
    dict(t='burst', x=1400, y=560, r=140, color='paper', at=w('blew'), secs=0.9, sfx=[[w('blew'), 'impact', 3]]),
    tx('Mount St. Helens, 1980', 1400, 330, 48, 'paper', at=w('meet')),
    dict(t='x010_cube', x=1080, y=640, e=[[w('produced'), 0], [w('1.3', 0.5), 30]], color='paper', label='1.3 km³', size=34, below=50, at=w('produced')),
    ch('ollie', [[0, 620], [w('produced'), 620], [w('produced', 1.0), 930]], [[0, 1150], [w('produced'), 1150], [w('produced', 1.0), GY]], 220,
       [[0, 'thinking'], [w('produced'), 'confused'], [w('first Yellowstone'), 'amazed']], entrance='none', at=w('produced')),
    tx('≈ 1,900× Bigger', 600, 160, 70, 'lemon', at=w('two thousand')),
    badge(960, 160, at=w('two thousand', 0.6)),
    cap('USGS', w('killed')),
])

c, w = K('S15')
scene('S15', [
    dict(t='x010_state', k='ct', x=900, y=560, s=1.3, color='tangerine', label='Connecticut', f=[[w('scorching'), 0], [w('15,500'), 1]],
         over=[[w('more than'), 0], [w('Connecticut', 0.5), 1]], ident='ct'),
    tx('≈ 15,500 km² Buried', 900, 150, 64, 'lemon', at=w('buried')),
    ch('ollie', 1600, GY, 260, [[0, 'amazed'], [w('more than'), 'shocked']]),
    cap('USGS; US Census Bureau', w('buried')),
])

c, w = K('S16')
scene('S16', [
    dict(t='x010_cube', x=520, y=560, e=[[w('second'), 0], [w('second', 1.0), 170]], color='cobalt', label='280 km³', sub='1.3 Million Years Ago', size=40, below=70, at=w('second', -0.2), ident='cube2'),
    dict(t='x010_cube', x=1100, y=560, e=[[w('third'), 0], [w('third', 1.2), 300]], color='flamingo', label='1,000 km³', sub='631,000 Years Ago', size=40, below=70, at=w('third', -0.2), ident='cube3'),
    tx('Made Today’s Caldera', 1100, 200, 52, 'lemon', at=w('drive through')),
    ch('stella', 1650, GY, 260, [[0, 'happy'], [w('third'), 'excited']]),
    cap('USGS', w('third')),
])

c, w = K('S17')
scene('S17', [
    dict(t='x010_cube', x=440, y=655, e=170, color='cobalt', label='280 km³', size=40, below=70, ident='cube2'),
    dict(t='x010_cube', x=860, y=574, e=300, color='flamingo', label='1,000 km³', size=40, below=70, ident='cube3'),
    dict(t='x010_cube', x=1430, y=524, e=[[0, 0], [w('super eruption', -0.6), 380]], color='tangerine', label='2,450 km³', size=40, below=70, at=0),
    dict(t='line', x=250, y=390, dx=1520, dy=0, color='flamingo', w=6, dashed=True, at=w('super eruption', -0.8)),
    tx('Super Eruption: 1,000+ km³', 960, 300, 56, 'flamingo', at=w('super eruption')),
    tx('Twice', 960, 150, 80, 'lemon', at=w('twice'), enter='stamp'),
    ch('bo', 170, GY, 240, [[0, 'worried'], [w('twice'), 'shocked']]),
    cap('USGS', w('super eruption')),
])

c, w = K('S18')
scene('S18', [
    tx('Not Even the Biggest', 960, 160, 64, 'paper', at=0, until=w('five times', -0.4)),
    dict(t='x010_cube', x=440, y=840, e=[[0, 300], [c(0.4), 110]], color='flamingo', label='Yellowstone', size=32, below=46, ident='cube3'),
    dict(t='x010_cube', x=1250, y=[[w('volcano', -0.2), -300], [w('Toba'), 560]], e=480, color='grape', label='Toba ≈ 5,300 km³', sub='≈ 74,000 Years Ago', size=44, below=80, at=w('volcano', -0.2), ident='toba',
         sfx=[[w('Toba'), 'big', 4]]),
    dict(t='rect', x=1450, y=300, w=170, h=120, rx=6, fill='lemon', rot=8, at=w('Remember')),
    dict(t='text', s='Remember\nMe', x=1450, y=290, size=32, color='ink', font='body', at=w('Remember', 0.2), rot=8),
    tx('≈ 5× Bigger', 420, 300, 64, 'lemon', at=w('five times')),
    ch('ollie', 210, GY, 240, [[0, 'happy'], [w('Toba'), 'amazed'], [w('good news'), 'happy']]),
    ch('bo', 680, GY, 240, [[0, 'shocked'], [w('Toba'), 'scared'], [w('good news'), 'confused']]),
    cap('USGS', w('five times')),
])

# =====================================================================================  4. What's Really Down There
c, w = K('S19')
scene('S19', [
    dict(t='x010_ground', x=960, y=300, h=900, ident='ground'),
    dict(t='x010_rect', x=960, y=740, w=[[w('lake'), 0], [w('lava'), 1100]], h=240, rx=120, fill='tangerine', at=w('imagine'), until=w('wrong', 0.8)),
    ch('bo', 1600, 300, 220, [[0, 'excited'], [w('wrong'), 'confused']]),
    dict(t='x010_phone', x=1470, y=150, s=0.45, screen='LAVA\nLAKE!', at=w('imagine')),
    tag('MYTH', 960, 740, w('wrong')),
])

c, w = K('S20')
scene('S20', [
    dict(t='x010_ground', x=960, y=300, h=900, ident='ground'),
    tx('Scanning Yellowstone', 960, 140, 60, 'aqua', at=0, until=w('Melted', -0.4)),
    dict(t='line', x=180, y=[[0, 330], [w('body'), 1000]], dx=1560, dy=0, color='aqua', w=6, at=w('scan', -0.2), until=w('send')),
    dict(t='ring', x=960, y=300, r=[[w('send'), 40], [w('slow down'), 600]], n=30, color='paper', at=w('send'), secs=1.2),
    dict(t='x010_magma', x=960, y=760, r=200, at=w('slow down'), melt=0.5, ident='magma'),
    tx('Slow Waves = Melted Rock', 960, 140, 60, 'lemon', at=w('Melted')),
    ch('stella', 260, 300, 220, [[0, 'thinking'], [w('slow down'), 'happy']], pose=[[0, None], [w('slow zones'), 'point']]),
])

c, w = K('S21')
scene('S21', [
    dict(t='x010_mush', x=780, y=560, melt=[[w('16'), 0], [w('melted'), 0.18]], ident='mush'),
    dict(t='bar', x=1240, y=420, w=520, h=44, f=[[w('16'), 0], [w('melted'), 0.18]], color='tangerine', label='Melted', val=[[w('melted'), '16–20%']], at=w('2022')),
    tx('Mostly Solid', 1500, 250, 64, 'aqua', at=w('mostly solid')),
    tag('FACT', 1500, 640, w('no sign'), color='aqua'),
    ch('stella', 1700, GY, 260, [[0, 'happy'], [w('no sign'), 'proud']]),
    cap('Maguire et al., Science 2022; USGS', w('2022')),
])

c, w = K('S22')
scene('S22', [
    dict(t='rect', x=960, y=860, w=1920, h=20, fill='#2D5E46', at=0),
    tx('2025: A New Scan', 960, 160, 64, 'paper', at=0, until=w('53,000', -0.3)),
    dict(t='x010_truck', x=[[w('team', -0.3), -260], [w('night'), 1000]], y=850, s=0.9, at=w('team', -0.3), sfx=[[w('shaking'), 'rumble', 3]]),
    dict(t='row', x=960, y=930, n=14, rate=4, gap=110, r=9, color='aqua', at=w('600', -0.3)),
    tx('600+ Sensors', 960, 990, 48, 'aqua', at=w('600')),
    tx('53,000 lb Shaking Truck', 960, 160, 56, 'lemon', at=w('53,000')),
    ch('reggie', 1620, GY - 40, 260, [[0, 'happy'], [w('listened'), 'thinking']], at=w('team', -0.3)),
    cap('Rice University', w('600')),
], bg='space')

c, w = K('S23')
scene('S23', [
    dict(t='x010_ground', x=960, y=260, h=900, ident='ground', cracks=[[w('leaking'), 0], [w('cracks'), 1]]),
    dict(t='x010_magma', x=960, y=760, r=210, swell=[[w('steady'), 0], [w('breathing'), 1], [w('Not a bomb'), 0]], ident='magma'),
    dict(t='line', x=560, y=560, dx=800, dy=0, color='lemon', w=8, at=w('lid')),
    tx('Cap ≈ 3.8 km Down', 960, 500, 48, 'lemon', at=w('3.8')),
    ch('reggie', 1650, 260, 240, [[0, 'thinking'], [w('steady'), 'happy'], [w('asleep'), 'proud']], ident='reggie23', entrance='walk', pose=[[0, None], [w('steady'), 'point'], [w('Not a bomb'), None]]),
    name_tag('Brandon Schmandt · Rice University', 1500, 330, at=w('Brandon')),
    tx('"Steady Breathing"', 960, 130, 72, 'paper', at=w('steady')),
    cap('Duan et al., Nature 2025; Rice University', w('Brandon')),
])

# =====================================================================================  5. Three Myths
c, w = K('S24')
scene('S24', [
    ch('bo', 1200, GY, 320, [[0, 'excited'], [w('overdue'), 'scared']]),
    dict(t='x010_phone', x=1060, y=GY - 200, s=0.55, screen='OVERDUE!!', at=w('rumours')),
    tag('MYTH 1', 600, 420, w('Myth')),
    tx('Yellowstone Is Overdue', 600, 600, 60, 'paper', at=w('overdue')),
])

c, w = K('S25')
scene('S25', [
    dict(t='line', x=260, y=600, dx=1400, dy=0, color='paper', w=6, ident='tline'),
    tx('The Maths Behind It', 960, 160, 64, 'paper', at=0, until=w('gaps', -0.4)),
    *[dict(t='circle', x=x, y=600, r=[[w(k, -0.1), 0], [w(k, 0.4), 18]], fill='tangerine', at=w(k, -0.1), sfx=[[w(k), 'tick', 2]]) for x, k in ((300, '2.1'), (820, '1.3'), (1270, '631,000'))],
    tx('2.1 Ma', 300, 680, 32, 'paper', at=w('2.1')), tx('1.3 Ma', 820, 680, 32, 'paper', at=w('1.3')), tx('631,000', 1270, 680, 32, 'paper', at=w('631,000')),
    dict(t='x010_rect', anchor='left', x=300, y=520, w=[[w('gaps'), 0], [w('800,000'), 520]], h=8, rx=4, fill='lemon', at=w('gaps')),
    tx('≈ 800,000 yrs', 560, 470, 36, 'lemon', at=w('800,000')),
    dict(t='x010_rect', anchor='left', x=820, y=520, w=[[w('670,000', -0.4), 0], [w('670,000', 0.6), 450]], h=8, rx=4, fill='lemon', at=w('670,000', -0.4)),
    tx('≈ 670,000 yrs', 1045, 470, 36, 'lemon', at=w('670,000')),
    dict(t='x010_rect', anchor='left', x=1270, y=520, w=[[w('since'), 0], [w('last one'), 400]], h=8, rx=4, fill='flamingo', at=w('since')),
    tx('631,000 so far', 1470, 470, 36, 'flamingo', at=w('last one')),
    tx('Any Day Now?', 960, 160, 64, 'flamingo', at=w('any day'), enter='stamp'),
    ch('bo', 1600, GY, 260, [[0, 'thinking'], [w('any day'), 'excited']], pose=[[0, None], [w('any day'), 'point']]),
])

c, w = K('S26')
scene('S26', [
    dict(t='x010_week', x=960, y=480, k=[[w('Monday'), 0], [w('Monday', 0.5), 1], [w('Wednesday'), 1], [w('Wednesday', 0.5), 2], [w('Friday'), 2], [w('Friday', 0.5), 3]],
         q=[[w('Sunday', -0.3), 0], [w('Sunday', 0.4), 1]], at=w('No', -0.5)),
    tx("Two Gaps Aren't a Pattern", 960, 150, 64, 'lemon', at=w('Two gaps')),
    tag('FACT', 1500, 800, w('plainly'), color='aqua'),
    ch('ollie', 400, GY, 260, [[0, 'confused'], [w('plainly'), 'happy']], at=w('phone')),
    cap('USGS', w('plainly')),
])

c, w = K('S27')
scene('S27', [
    dict(t='x010_odds', x=960, y=520, on=[[w('730,000'), 0], [w('730,000', 0.8), 1]], at=0),
    tx('1 in 730,000 a Year', 960, 140, 68, 'lemon', at=w('730,000')),
    dict(t='icon', k='rock', x=[[w('same', -0.3), 2050], [w('asteroid', 0.5), 1560]], y=800, s=120, at=w('same', -0.3)),
    tx('≈ Same Odds as a 1 km Asteroid Hit', 960, 960, 44, 'paper', at=w('same')),
    cap('USGS', w('730,000')),
])

c, w = K('S28')
scene('S28', [
    tag('MYTH 2', 420, 200, w('Myth')),
    tx('The Animals Are Fleeing', 1100, 200, 60, 'paper', at=w('fleeing')),
    dict(t='circle', x=1000, y=600, r=260, fill='#2F7A55', at=w('filmed', -0.3)),
    tx('Park', 1000, 450, 40, 'paper', at=w('filmed')),
    *[dict(t='x010_bison', x=[[w('filmed'), 1500 + i * 90], [w('deeper'), 1150 + i * 90], [1, 1050 + i * 70]], y=650 + i * 30, s=0.7, flip=-1, ph=i, at=w('filmed')) for i in range(3)],
    tag('FACT', 1550, 880, w('deeper'), color='aqua'),
    tx('Running Into the Park', 1000, 950, 44, 'aqua', at=w('deeper')),
    ch('bo', 260, GY, 260, [[0, 'excited'], [w('In fact'), 'confused']]),
    cap('USGS Yellowstone Volcano Observatory', w('In fact')),
])

c, w = K('S29')
scene('S29', [
    tx('Viral Video, 2025', 960, 150, 60, 'paper', at=0),
    ch('bo', 260, GY, 260, [[0, 'confused'], [w('hundreds'), 'excited'], [w('July'), 'sad']]),
    dict(t='x010_phone', x=640, y=520, s=1.3, screen=[[0, 'NEW VIDEO'], [w('hundreds', -0.2), 'HUNDREDS\nOF LIONS!'], [w('snow'), 'ON SNOW?']], bg='flamingo', at=0),
    dict(t='flip', x=1560, y=420, s=220, pages=[[0, 'JUL'], [w('July'), 'JULY']], color='flamingo', at=w('July', -0.5)),
    ch('reggie', 1240, GY, 260, [[0, 'happy'], [w('40'), 'proud']], pose=[[0, None], [w('40'), 'point']], at=w('The park', -0.3)),
    dict(t='sign', x=1000, y=640, s='About 40', w=260, h=100, color='aqua', pole=200, at=w('40', -0.4)),
    cap('USGS Yellowstone Volcano Observatory', w('40')),
])

c, w = K('S30')
scene('S30', [
    tag('MYTH 3', 420, 200, w('Myth')),
    tx('The Ground Is Rising Fast', 1100, 200, 56, 'paper', at=w('rising')),
    dict(t='x010_wave', x=900, y=780, w=1400, amp=60, gps=True, calm=[[w('breathing'), 0], [w('bulging'), 1]], at=w('does move', -0.3)),
    tx('2004–2010: up 7–12 cm a Year', 960, 380, 52, 'lemon', at=w('2004')),
    ch('ollie', 1780, GY, 220, [[0, 'happy'], [w('rises'), 'excited']], at=w('does move')),
    tag('FACT', 1550, 520, w('breathing'), color='aqua'),
    cap('USGS', w('2004')),
])

c, w = K('S31')
scene('S31', [
    dict(t='x010_seismo', x=760, y=460, w=700, amp=0.1, at=0),
    tx('1,000–3,000 Quakes a Year', 760, 200, 56, 'lemon', at=w('one and three')),
    tx('Rocks Cracking, Not Magma Moving', 760, 700, 44, 'paper', at=w('cracking')),
    dict(t='chips', x=1380, y=600, items=['Alert Level: Normal'], colors=['aqua'], size=56, on=[[w('right now', -0.2), 0], [w('right now', 0.3), 1]], at=w('right now', -0.3)),
    ch('bo', [[0, 1500], [w('Normal', 0.8), 1500], [1, 2100]], GY, 260, [[0, 'confused'], [w('Normal'), 'sad']], entrance='none'),
    cap('USGS, monthly update Oct 2026', w('Normal')),
])

# =====================================================================================  6. What If It Woke Up?
c, w = K('S32')
scene('S32', [
    dict(t='chips', x=640, y=330, items=['Not Overdue', 'No Fleeing Animals', 'No Runaway Bulge'], colors=['aqua', 'aqua', 'aqua'], vertical=True, gap=120, size=48,
         on=[[w('overdue', -0.2), 0], [w('overdue', 0.3), 1], [w('fleeing', -0.2), 1], [w('fleeing', 0.3), 2], [w('bulge', -0.2), 2], [w('bulge', 0.3), 3]], at=0, until=w('pretend', -0.6)),
    ch('ollie', 1100, GY, 300, [[0, 'happy'], [w('thought'), 'thinking'], [w('pretend'), 'excited'], [w('for real'), 'worried']]),
    dict(t='rect', x=[[w('pretend', -0.5), 560], [w('odds'), 760]], y=[[w('pretend', -0.5), 620], [w('odds'), 760]], w=110, h=110, rx=20, fill='paper',
         rot=[[w('pretend', -0.5), 0], [w('odds'), 360]], at=w('pretend', -0.5), sfx=[[w('odds'), 'impact', 3]]),
    *[dict(t='circle', x=x, y=y, r=10, fill='ink', at=w('odds')) for x, y in ((735, 735), (785, 785))],
    tx('What If?', 960, 200, 110, 'lemon', at=w('pretend'), enter='stamp'),
])

c, w = K('S33')
scene('S33', [
    dict(t='x010_seismo', x=640, y=440, w=640, amp=[[w('earthquake'), 0.1], [w('swarms'), 1]], at=0),
    ch('stella', 280, GY, 260, [[0, 'neutral'], [w('swarms'), 'worried'], [w('time to leave'), 'thinking']]),
    tx('Warning: Weeks to Years', 640, 180, 60, 'lemon', at=w('weeks')),
    dict(t='x010_usmap', x=1460, y=560, s=0.5, at=w('most watched', -0.5)),
    *[dict(t='arrow', x=1310, y=490, dx=dx, dy=dy, color='aqua', w=6, at=w('leave', -0.4 + i * 0.2)) for i, (dx, dy) in enumerate(((-160, 0), (0, -140), (160, 40), (60, 150)))],
    tx('Time to Leave', 1460, 860, 48, 'aqua', at=w('leave')),
    cap('USGS', w('weeks')),
])

c, w = K('S34')
scene('S34', [
    dict(t='x010_layers', x=900, y=560, w=1000, n=[[w('rain'), 0], [w('rain', 0.4), 1], [w('snow'), 1], [w('snow', 0.4), 2], [w('hail'), 2], [w('hail', 0.4), 3]], ident='layers'),
    tx('Not One Bang?', 900, 140, 72, 'lemon', at=w('one giant')),
    ch('stella', [[w('layers', -1.2), 2080], [w('layers'), 1640]], GY, 260, [[0, 'thinking'], [w('rain'), 'amazed']], entrance='none', at=w('layers', -1.2)),
    cap('USGS', w('rain')),
])

c, w = K('S35')
scene('S35', [
    tx('Start, Stop, Start…', 960, 180, 60, 'paper', at=0, until=w('terrible season', -0.5)),
    dict(t='x010_rect', anchor='left', x=280, y=540, w=[[0, 140], [w('decades'), 1300]], h=6, rx=3, fill='paper', at=0),
    dict(t='chips', x=900, y=650, items=['Weeks', 'Days', 'Months', 'Years', 'Decades'], colors=['paper', 'lemon', 'paper', 'tangerine', 'flamingo'], gap=290, size=48,
         on=[[w('several weeks', -0.2), 0], [w('several weeks', 0.3), 1], [w('days'), 2], [w('months'), 3], [w('years'), 4], [w('decades'), 5]], at=w('several weeks', -0.3)),
    *[dict(t='burst', x=x, y=540, r=60, color='tangerine', at=w(word), secs=0.9) for x, word in ((610, 'blasts'), (900, 'months'), (1480, 'last one'))],
    tx('A Terrible Season… or a Generation', 960, 180, 60, 'lemon', at=w('terrible season')),
    ch('ollie', 1720, GY, 220, [[0, 'thinking'], [w('decades'), 'amazed'], [w('generation'), 'worried']]),
    cap('USGS', w('youngest')),
])

# =====================================================================================  7. The Flows and the Ash
c, w = K('S36')
scene('S36', [
    tx('The Deadliest Part Isn’t Lava', 960, 160, 64, 'paper', at=0, until=w('pyroclastic', -0.4)),
    dict(t='x010_flow', x=960, y=760, w=1800, k=[[w('pyroclastic'), 0], [w('pours'), 0.35], [0.98, 1]], sfx=[[w('pyroclastic'), 'rumble', 3], [w('pours'), 'rumble', 4]]),
    tx('Pyroclastic Flow', 960, 160, 80, 'flamingo', at=w('pyroclastic')),
    tx('80+ km/h · 200–700 °C', 960, 900, 56, 'lemon', at=w('80')),
    cap('USGS Volcano Hazards Program', w('80')),
])

c, w = K('S37')
scene('S37', [
    dict(t='x010_usmap', x=900, y=560, s=0.8, zone=[[w('covered'), 0], [w('7,500'), 1]], ident='usmap'),
    dict(t='x010_state', k='de', x=1520, y=520, s=0.6, color='tangerine', label='Delaware', f=0.9, at=w('Delaware', -0.3)),
    tx('≈ 7,500 km²', 900, 160, 64, 'lemon', at=w('7,500')),
    ch('reggie', 1650, GY, 240, [[0, 'neutral'], [w('Anyone'), 'sad'], [w('ash'), 'worried']]),
    dict(t='sign', x=1450, y=GY, s='Evacuated', w=260, h=90, color='red', pole=150, at=w('warning')),
    cap('USGS; US Census Bureau', w('7,500')),
])

c, w = K('S38')
scene('S38', [
    dict(t='x010_plume', x=960, y=900, k=[[0, 0.5], [w('super eruption'), 1]], umbrella=[[w('umbrella'), 0], [w('against the wind'), 1]]),
    tx('Umbrella Cloud', 960, 120, 76, 'lemon', at=w('umbrella')),
    tx('Even Against the Wind', 960, 220, 48, 'aqua', at=w('against')),
    ch('ollie', 1700, GY, 220, [[0, 'thinking'], [w('makes its own'), 'shocked']]),
    cap('USGS; Mastin et al. 2014', w('umbrella')),
])

c, w = K('S39')
scene('S39', [
    dict(t='x010_usmap', x=980, y=560, s=0.85, ash=[[w('simulated'), 0], [w('bull'), 1]], ident='usmap'),
    ch('ollie', 200, GY, 240, [[0, 'thinking'], [w('bull'), 'amazed']], at=w('team', -0.3)),
    name_tag('Larry Mastin · USGS', 330, 690, at=w('Larry')),
    tx('Ash 1,500+ km Upwind', 980, 120, 60, 'lemon', at=w('1,500')),
    cap('Mastin et al., G-cubed 2014', w('Larry')),
])

c, w = K('S40')
SC = 0.85
def cpos(k): return (980 + CITY[k][0] * SC, 560 + CITY[k][1] * SC)
CITY = {'billings': (-200, -190), 'casper': (-200, -60), 'minneapolis': (80, -170), 'desmoines': (90, -40), 'seattle': (-640, -280), 'portland': (-650, -200),
        'california': (-620, 40), 'newyork': (560, -120), 'washington': (520, -30)}
G40 = [('billings', 'Billings', 'Billings', 1.0, '1 m+'), ('minneapolis', 'Minneapolis', 'Minneapolis', 0.35, 'cm'), ('seattle', 'Seattle', 'Seattle', 0.18, 'a few cm'),
       ('california', 'California', 'California', 0.1, 'mm–cm'), ('newyork', 'New York', 'New York', 0.03, 'mm')]
scene('S40', [
    dict(t='x010_usmap', x=980, y=560, s=0.85, ash=1, pins=[[0, []], [w('Billings'), ['billings', 'casper']], [w('Minneapolis'), ['billings', 'casper', 'minneapolis', 'desmoines']],
         [w('Seattle'), ['billings', 'casper', 'minneapolis', 'desmoines', 'seattle', 'portland']], [w('California'), ['billings', 'casper', 'minneapolis', 'desmoines', 'seattle', 'portland', 'california']],
         [w('New York'), ['billings', 'casper', 'minneapolis', 'desmoines', 'seattle', 'portland', 'california', 'newyork', 'washington']]], ident='usmap'),
    tx('City by City', 980, 120, 60, 'paper', at=0, until=w('Billings', -0.3)),
    *[dict(t='x010_gauge', x=cpos(k)[0], y=cpos(k)[1] - 60, h=140, w=44, f=[[w(word), 0], [w(word, 1.2), f]], label=lab, size=34, at=w(word, -0.2))
      for k, word, _, f, lab in G40],
    ch('kiki', 1780, GY, 220, [[0, 'happy'], [w('New York'), 'confused']], at=w('California')),
    cap('Mastin et al. 2014; AGU', w('Billings')),
])

c, w = K('S41')
scene('S41', [
    dict(t='x010_shards', x=520, y=440, scale=1.5, spark=[[w('conducts'), 0], [w('wet'), 1]], at=0),
    dict(t='x010_barn', x=1380, y=800, load=[[w('Wet ash'), 0], [w('weak roofs'), 1]], at=w('Wet ash', -0.4)),
    tx('10 cm+ Can Collapse Weak Roofs', 1380, 300, 44, 'lemon', at=w('ten centimetres')),
    tx('Wet = up to 2× Heavier', 1380, 380, 40, 'paper', at=w('twice')),
    dict(t='sign', x=500, y=GY + 20, s='Road Closed', w=300, h=90, color='red', pole=140, at=w('close the roads')),
    dict(t='burst', x=860, y=760, r=80, color='lemon', at=w('cut the power'), secs=0.6),
    cap('USGS Volcanic Ash Impacts', w('Wet ash')),
])

c, w = K('S42')
scene('S42', [
    tx('Farm Country Under the Bull’s-Eye', 960, 120, 56, 'paper', at=0, until=w('farming', -0.4)),
    dict(t='x010_usmap', x=700, y=500, s=0.6, ash=1, plains=[[w('Montana'), 0], [w('grey blanket'), 1]], ident='usmap'),
    dict(t='x010_crops', x=1300, y=900, n=7, wilt=[[w('grey blanket'), 0], [w('many years'), 1]], at=w('farm', -0.4)),
    ch('tess', 1750, GY, 260, [[0, 'worried'], [w('grey blanket'), 'sad']], at=w('farm')),
    tx('Farming Hit for Many Years', 960, 120, 60, 'lemon', at=w('farming')),
    cap('USGS', w('farming')),
])

# =====================================================================================  8. The Cold Years
c, w = K('S43')
scene('S43', [
    dict(t='globe', x=760, y=560, r=230, ident='globe'),
    dict(t='x010_haze', x=760, y=560, r=230, h=[[w('sulfur'), 0], [w('haze'), 1]], bounce=[[w('bounce'), 0], [w('space'), 1]], at=w('sulfur', -0.3), ident='haze'),
    tx('Sulfur Haze Reflects Sunlight', 960, 120, 60, 'lemon', at=w('haze')),
    dict(t='x010_thermo', x=1650, y=320, h=420, v=[[w('cools'), 0], [w('cools', 1.5), 0.6]], max=8, at=w('cools', -0.3), ident='thermo'),
])

c, w = K('S44')
scene('S44', [
    dict(t='globe', x=760, y=560, r=230, ident='globe'),
    dict(t='x010_haze', x=760, y=560, r=230, h=1, bounce=0.5, ident='haze'),
    dict(t='burst', x=900, y=520, r=70, color='paper', at=w('Pinatubo'), secs=1.0),
    tx('Pinatubo, 1991', 760, 120, 60, 'paper', at=w('Pinatubo')),
    tx('≈ 1,000× Smaller', 760, 880, 48, 'lemon', at=w('thousand times')),
    dict(t='x010_thermo', x=1650, y=320, h=420, v=[[w('cooled'), 0.2], [w('0.7', 0.6), 0.7]], max=8, ident='thermo', label='Pinatubo'),
    ch('stella', 1350, GY, 240, [[0, 'thinking'], [w('cooled'), 'amazed']], pose=[[0, None], [w('0.7'), 'point']]),
    cap('USGS', w('0.7')),
])

c, w = K('S45')
P45 = [('New England', 'frost', 'Frost', 400), ('India', 'Famine', 'Famine', 960), ('China', 'Rice', 'Rice Failed', 1520)]
scene('S45', [
    dict(t='globe', x=760, y=560, r=230, ident='globe', until=w('year without', -0.3)),
    dict(t='x010_haze', x=760, y=560, r=230, h=[[0, 1], [w('Tambora'), 0.2], [w('haze'), 1]], bounce=0.5, until=w('year without', -0.3), ident='haze'),
    dict(t='burst', x=930, y=640, r=70, color='tangerine', at=w('Tambora'), secs=1.0, sfx=[[w('Tambora'), 'impact', 3]]),
    tx('Go Back to 1815', 760, 120, 60, 'paper', at=0, until=w('Tambora', -0.3)),
    dict(t='x010_thermo', x=1650, y=320, h=420, v=[[0, 0.7], [w('cooled'), 0.7], [w('half'), 0.5]], max=8, ident='thermo', label='Tambora', until=w('year without', -0.3)),
    tx('1816: The Year Without a Summer', 960, 120, 64, 'lemon', at=w('year without')),
    tx('Tambora, 1815 · −0.5 °C', 960, 220, 44, 'paper', at=w('year without', 0.4)),
    *[x for name, word, lab, X in P45 for x in (
        dict(t='rect', x=X, y=600, w=480, h=440, rx=24, fill='#22346B', at=w(word, -0.4)),
        tx(name, X, 440, 40, 'paper', at=w(word, -0.2)),
        tx(lab, X, 780, 38, 'cobalt', at=w(word, 0.2)),
    )],
    dict(t='x010_crops', x=400, y=700, n=4, wilt=[[w('Frost'), 0], [w('New England'), 1]], at=w('Frost', -0.3)),
    dict(t='circle', x=960, y=660, r=70, fill='paper', at=w('Famine')),
    dict(t='circle', x=960, y=650, r=56, fill='navy', at=w('Famine')),
    dict(t='rect', x=1520, y=680, w=360, h=60, rx=10, fill='cobalt', at=w('Rice')),
    ch('tess', 400, 760, 160, [[0, 'sad']], at=w('Frost'), entrance='peek'),
    cap('National Geographic; Live Science', w('Tambora')),
])

c, w = K('S46')
scene('S46', [
    dict(t='x010_thermo', x=720, y=300, h=520, v=[[w('8'), 0], [w('Celsius'), 8]], max=8, color='flamingo', label='Older Estimate (Toba)', ident='thermo'),
    badge(720, 960, at=w('Celsius')),
    tx('So What Would Yellowstone Do?', 1300, 200, 56, 'paper', at=0, until=w('honest', -0.4)),
    tx("What We Don't Know", 1300, 200, 60, 'lemon', at=w('honest')),
    ch('bo', 1400, GY, 280, [[0, 'thinking'], [w('8'), 'shocked']], at=w('older', -0.5)),
    cap('National Geographic', w('8')),
])

c, w = K('S47')
scene('S47', [
    dict(t='x010_thermo', x=420, y=300, h=520, v=8, max=8, color='flamingo', label='Older Estimate (Toba)', ident='thermo', until=w('biggest blasts', 0.4)),
    dict(t='x010_thermo', x=800, y=300, h=520, v=[[w('Their result'), 0], [w('one and a half'), 1.5]], max=8, color='cobalt', label='2024 Study', ident='thermo2', at=w('team')),
    badge(800, 960, at=w('one and a half', 0.6)),
    *[dict(t='circle', x=[[w('clump'), 1250 + (i % 3) * 70], [w('bigger'), 1320 + (i % 3) * 20]], y=[[w('clump'), 420 + (i // 3) * 70], [w('bigger'), 480 + (i // 3) * 20]],
           r=[[w('clump'), 16], [w('bigger'), 30]], fill='paper', at=w('droplets')) for i in range(6)],
    tx('Bigger Droplets Block Less Sun', 1250, 780, 40, 'paper', at=w('worse')),
    ch('tess', 1720, GY, 240, [[0, 'thinking'], [w('Their result'), 'happy']], at=w('team')),
    name_tag('Zachary McGraw · NASA / Columbia', 1560, 640, at=w('Zachary')),
    cap('McGraw et al., J. Climate 2024', w('Their result')),
])

c, w = K('S48')
scene('S48', [
    dict(t='x010_thermo', x=420, y=300, h=520, v=0.5, max=8, color='paper', label='1816'),
    dict(t='x010_thermo', x=800, y=300, h=520, v=1.5, max=8, color='cobalt', label='2024 Study', ident='thermo2'),
    tx('≈ 3×', 610, 920, 60, 'lemon', at=w('three times')),
    badge(780, 920, at=w('three times', 0.4)),
    *[dict(t='x010_price', x=1200 + i * 200, y=420 + (i % 2) * 120, v=[[w('higher food'), 1.0 + i * 0.5], [w('struggle'), 1.6 + i * 0.8]], ph=i, at=w('higher food', -0.4 + i * 0.2)) for i in range(3)],
    ch('tess', 1500, GY, 260, [[0, 'worried'], [w('hunger'), 'sad']]),
    tx('Latest Estimate, Not the Final Word', 960, 120, 56, 'paper', at=0, until=w("can't predict", -0.4)),
    tx("Can't Predict Exactly", 960, 120, 56, 'paper', at=w("can't predict")),
    cap('USGS', w("can't predict")),
])

# =====================================================================================  9. Is It the End of Humanity?
c, w = K('S49')
scene('S49', [
    dict(t='x010_cube', x=1100, y=[[0, -300], [w('Remember', 0.5), 600]], e=520, color='grape', label='Toba ≈ 5,300 km³', size=44, below=80, ident='toba', at=0),
    dict(t='rect', x=1300, y=[[0, -500], [w('Remember', 0.5), 280]], w=170, h=120, rx=6, fill='lemon', rot=8, at=0),
    ch('ollie', 380, GY, 280, [[0, 'worried'], [w('wiped out'), 'scared']]),
    tx('The End of Us?', 600, 200, 64, 'flamingo', at=w('wiped out')),
    cap('USGS', w('wiped out')),
])

c, w = K('S50')
scene('S50', [
    dict(t='x010_world', x=560, y=480, k=[[w('matched'), 0], [w('kilometres'), 1]], la='Toba', lb='Pinnacle Point', at=0),
    tx('≈ 9,000 km', 560, 120, 56, 'lemon', at=w('nine thousand')),
    badge(780, 120, at=w('nine thousand', 0.5)),
    dict(t='x010_dig', x=1260, y=660, scale=0.6, n=[[w('400,000'), 0], [w('Below'), 3], [w('in it'), 6], [w('above it'), 9]], at=w('Around', -0.4), ident='dig'),
    tx('Toba Ash Layer', 1260, 860, 36, 'paper', at=w('in it')),
    counter(0, 400000, x=1260, y=430, suffix='+ Finds', size=60, at=w('400,000'), secs=2.0, color='lemon'),
    ch('stella', 1790, GY, 220, [[0, 'thinking'], [w('400,000'), 'excited']], at=w('digging')),
    cap('Smith et al., Nature 2018; National Geographic', w('digging')),
])

c, w = K('S51')
scene('S51', [
    dict(t='x010_dig', x=[[0, 1260], [c(0.6), 1050]], y=[[0, 660], [c(0.6), 540]], scale=[[0, 0.6], [c(0.6), 0.9]], n=9, newer=[[w('new tools'), 0], [w('new tools', 0.8), 1]], ident='dig'),
    tx('They Thrived', 1000, 150, 90, 'lemon', at=w('kept going'), enter='stamp'),
    tx('No Extinctions From Yellowstone', 1050, 880, 48, 'aqua', at=w('extinctions')),
    ch('ollie', 260, GY, 260, [[0, 'worried'], [w("didn't die"), 'amazed'], [w('extinctions'), 'happy']]),
    cap('Nature 2018; USGS', w('extinctions')),
])

c, w = K('S52')
scene('S52', [
    tx('So, How Bad Would It Really Be?', 960, 150, 64, 'paper', at=0),
    dict(t='chips', x=960, y=320, items=['Near the Park: Catastrophic', 'The Heartland: Years', 'The World: Hard Years'], colors=['flamingo', 'tangerine', 'lemon'], vertical=True, gap=125, size=52,
         on=[[w('catastrophic', -0.4), 0], [w('catastrophic'), 1], [w('heartland'), 2], [w('the world'), 3]], at=w('For the land', -0.2)),
    tag('End of Humanity? No', 960, 770, w('Not even close'), color='aqua'),
    *[ch(k, x, GY, 200, [[0, 'worried'], [w('Not even close'), 'happy']], at=w('how bad', 0.2 * i)) for i, (k, x) in enumerate((('kiki', 260), ('tess', 480), ('bo', 700), ('ollie', 1220), ('reggie', 1440), ('stella', 1660)))],
])

# =====================================================================================  10. What's Actually Coming
c, w = K('S53')
scene('S53', [
    dict(t='chips', x=960, y=520, items=['Lava Flows', 'Earthquakes', 'Steam Blasts'], colors=['tangerine', 'paper', 'aqua'], gap=420, size=52, on=[[w('Smaller'), 0], [w('Much more'), 3]], at=w('Smaller', -0.2)),
    tx('So What Should You Expect?', 960, 200, 64, 'paper', at=0, until=w('Smaller', -0.3)),
    tx('Smaller Things, More Often', 960, 200, 70, 'lemon', at=w('Smaller')),
    ch('stella', 960, GY, 260, [[0, 'thinking'], [w('Smaller'), 'happy']]),
])

c, w = K('S54')
scene('S54', [
    tx('Since the Last Super Eruption…', 960, 200, 60, 'paper', at=0, until=w('80', -0.3)),
    dict(t='x010_lava', x=960, y=760, k=[[w('80'), 0], [w('explode'), 0.5], [1, 0.9]], at=w('80', -0.5)),
    counter(0, 80, x=960, y=200, prefix='≈ ', suffix=' Smaller Eruptions', size=64, at=w('80'), secs=1.6, color='lemon'),
    tx('Last One ≈ 70,000 Years Ago', 960, 320, 48, 'paper', at=w('70,000')),
    ch('ollie', 1720, GY, 220, [[0, 'thinking'], [w('slow lava'), 'happy'], [w('very unlikely'), 'proud']], at=w('slow lava', -0.5)),
    cap('USGS', w('80')),
])

c, w = K('S55')
scene('S55', [
    dict(t='x010_slide', x=960, y=780, k=[[w('side of a mountain'), 0], [w('campground'), 1]], lake=[[w('dammed'), 0], [w('brand new lake'), 1]], at=0),
    tx('1959 · Magnitude 7.3', 960, 160, 64, 'paper', at=w('1959')),
    tx('At Least 26 Died', 960, 260, 48, 'paper', at=w('At least')),
    tx('Earthquake Lake', 1460, 720, 48, 'aqua', at=w('Earthquake Lake')),
    cap('USGS', w('1959')),
], bg='space')

c, w = K('S56')
B56 = w('exploded')
scene('S56', [
    dict(t='x010_pool', x=1180, y=GY + 10, r=260, burst=[[B56 - 0.01, 0], [w('into the air', 1.0), 1]], hmax=640, ident='pool', sfx=[[B56, 'big', 4]]),
    dict(t='x010_boardwalk', x=960, y=GY + 4, w=2100, ident='walk'),
    ch('kiki', 640, GY, 280, [[0, 'happy'], [B56, 'shocked'], [w('Nobody'), 'worried']], pose=[[0, 'point'], [B56, None]], at=w('Steam')),
    ch('reggie', [[w('in front', -0.5), -160], [w('smashed'), 380]], GY, 300, [[0, 'worried']], entrance='none', at=w('in front', -0.5)),
    tx('July 23, 2024 · Biscuit Basin', 960, 130, 56, 'paper', at=w('July')),
    tx('120–180 m', 1500, 250, 56, 'lemon', at=w('120')),
    dict(t='photo', x=[[w('smashed', -0.6), 2400], [w('smashed', 0.4), 1540]], y=500, s=480, ar=1.7778, **real('biscuit_basin'), k=1, at=w('smashed', -0.6), ident='photo'),
    tx('No Warning on Instruments', 700, 260, 48, 'flamingo', at=w('saw nothing')),
    cap('USGS Yellowstone Volcano Observatory', w('120')),
])

c, w = K('S57')
scene('S57', [
    dict(t='x010_cooker', x=760, y=720, pop=[[w('losing'), 0], [w('lid'), 1]], heat=1, at=0),
    tx('Hydrothermal Explosion', 760, 140, 64, 'lemon', at=w('hydrothermal')),
    dict(t='chips', x=1500, y=360, items=['June 2026', 'Sept 2026'], colors=['paper', 'paper'], gap=90, vertical=True, size=40, on=[[w('again'), 0], [w('June'), 1], [w('September'), 2]], at=w('again', -0.2)),
    tx('A Few Every Year', 760, 920, 44, 'paper', at=w('few times')),
    dict(t='x010_boardwalk', x=1500, y=GY + 4, w=700, at=w('boardwalk', -1.0)),
    dict(t='arrow', x=1500, y=640, dx=0, dy=160, color='aqua', w=10, at=w('stay')),
    tx('Stay on the Boardwalk', 1500, 600, 48, 'aqua', at=w('stay')),
    ch('reggie', 1300, GY, 260, [[0, 'neutral'], [w('stay'), 'happy']], pose=[[0, None], [w('stay'), 'point']], at=w('most likely')),
    ch('kiki', 1700, GY, 240, [[0, 'worried'], [w('stay', 0.4), 'happy']], at=w('boring')),
    cap('USGS', w('again')),
])

# =====================================================================================  11. Could We Switch It Off?
c, w = K('S58')
scene('S58', [
    tx('Could We Turn It Off?', 960, 140, 64, 'paper', at=0, until=w('3.46', -0.4)),
    dict(t='x010_ground', x=960, y=560, h=700, ident='ground'),
    dict(t='x010_magma', x=960, y=1000, r=160, ident='magma'),
    dict(t='x010_drill', x=960, y=560, k=[[w('Drill'), 0], [w('hot rock'), 1]], flow=[[w('pump'), 0], [w('heat out'), 1]], bulb=[[w('electricity'), 0], [w('electricity', 0.5), 1]], at=w('Drill', -0.4), ident='drill'),
    ch('bo', 1700, 560, 240, [[0, 'thinking'], [w('electricity'), 'excited']], at=w('NASA')),
    name_tag('Brian Wilcox · NASA JPL', 1600, 640, at=w('Brian'), until=w('Rough cost')),
    tx('≈ $3.46 Billion (2017 Idea)', 960, 140, 60, 'lemon', at=w('3.46')),
    cap('NBC News, 2017', w('3.46')),
])

c, w = K('S59')
scene('S59', [
    dict(t='x010_ground', x=960, y=560, h=700, ident='ground'),
    dict(t='x010_magma', x=960, y=1000, r=160, swell=[[w('trigger'), 0], [w('trigger', 0.6), 1], [w('stop'), 0]], ident='magma'),
    dict(t='x010_drill', x=960, y=560, k=1, flow=[[0, 1], [c(0.5), 0.6]], bulb=[[0, 1], [c(0.5), 0]], seal=[[w('seal up', -0.6), 0], [w('seal up', 0.6), 1]], ident='drill'),
    dict(t='flip', x=270, y=220, s=170, pages=[[0, '1'], [w('thousands', -0.6), '100'], [w('thousands'), '1,000'], [w('thousands', 0.5), '5,000']], color='grape', at=w('catch')),
    tx('Thousands of Years', 270, 360, 40, 'paper', at=w('thousands')),
    dict(t='warn', x=960, y=860, s=120, at=w('trigger')),
    ch('bo', 1700, 560, 240, [[0, 'excited'], [w('catch'), 'confused'], [w('seal up'), 'thinking']]),
    cap('NBC News 2017; USGS', w('trigger')),
])

c, w = K('S60')
scene('S60', [
    dict(t='x010_seismo', x=560, y=520, w=500, amp=0.1, at=w('Seismometers', -0.2)),
    dict(t='circle', x=1120, y=560, r=70, fill='paper', at=w('GPS', -0.2)),
    dict(t='line', x=1120, y=560, dx=0, dy=160, color='paper', w=10, at=w('GPS', -0.2)),
    tx('Seismometers', 560, 690, 38, 'aqua', at=w('Seismometers')),
    tx('GPS', 1120, 770, 38, 'aqua', at=w('GPS')),
    dict(t='x010_sat', x=[[w('satellites', -0.4), 1300], [1, 1700]], y=[[w('satellites', -0.4), 300], [1, 220]], at=w('satellites', -0.4)),
    tx('Our Best Tool: Watching', 960, 140, 70, 'lemon', at=w('watching')),
    ch('stella', 400, GY, 240, [[0, 'thinking'], [w('every single day'), 'happy']]),
    ch('reggie', 1500, GY, 240, [[0, 'thinking'], [w('every single day'), 'happy']], at=w('GPS')),
])

# =====================================================================================  12. Outro
c, w = K('S61')
scene('S61', [
    tx('So, Is Yellowstone About to Blow?', 960, 150, 64, 'paper', at=0),
    dict(t='chips', x=960, y=300, items=['Not Overdue', 'Mostly Solid', 'Breathing Out'], colors=['aqua', 'aqua', 'aqua'], gap=420, size=50, on=[[w('overdue', -0.2), 0], [w('overdue'), 1], [w('mostly solid'), 2], [w('breathing out'), 3]], at=w('No', -0.2)),
    dict(t='x010_magma', x=960, y=820, r=150, ident='magma', at=w('magma', -0.4)),
    tx('We Would See It Coming', 960, 520, 56, 'lemon', at=w('see it coming')),
    ch('ollie', 300, GY, 260, [[0, 'thinking'], [w('No'), 'happy'], [w('awful'), 'worried'], [w('see it coming'), 'happy']]),
])

c, w = K('S62')
scene('S62', [
    dict(t='x010_pool', x=1400, y=GY + 10, r=200, ident='pool', at=0),
    dict(t='x010_boardwalk', x=760, y=GY + 4, w=1300, ident='walk'),
    *[ch(k, x, GY, 220, [[0, 'happy']], at=w('dangerous', 0.25 * i)) for i, (k, x) in enumerate((('kiki', 260), ('tess', 460), ('bo', 660), ('ollie', 860), ('stella', 1060)))],
    ch('reggie', 1240, GY, 260, [[0, 'proud']], pose=[[0, None], [w('boiling'), 'point']], at=w('isn')),
    tx('The Real Danger: a Few Steps off the Boardwalk', 960, 160, 54, 'lemon', at=w('boiling')),
])

c, w = K('S63')
scene('S63', [
    dict(t='sun', x=1300, y=420, r=150, dark=0.35, at=0),
    dict(t='circle', x=1300, y=420, r=200, fill='paper', o=0.18, at=w('dim')),
    tx('Next: The Year 536', 1300, 700, 64, 'lemon', at=w('536')),
    tx('Subscribe', 510, 420, 70, 'flamingo', at=w('Subscribe'), enter='stamp'),
    ch('ollie', 380, GY, 260, [[0, 'happy']], pose=[[0, 'wave']]),
    ch('stella', 640, GY, 260, [[0, 'happy']], pose=[[0, 'waveL']]),
    cap('Gibbons, Science 2018', w('worst year')),
])



def _fix_keys(o, where=''):
    """Keyframe times must rise strictly (two words can map to the same fraction). Nudge ties apart."""
    bad = 0
    if isinstance(o, dict):
        for k, v in o.items(): bad += _fix_keys(v, where + '.' + str(k))
    elif isinstance(o, list):
        if len(o) > 1 and all(isinstance(p, list) and len(p) == 2 and isinstance(p[0], (int, float)) and not isinstance(p[0], bool) for p in o):
            for j in range(1, len(o)):
                if o[j][0] <= o[j - 1][0]:
                    o[j][0] = round(o[j - 1][0] + 0.002, 4); bad += 1
        else:
            for v in o: bad += _fix_keys(v, where)
    return bad


finish()
import json as _json
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.json')
_d = _json.load(open(_p))
_n = _fix_keys(_d)
_json.dump(_d, open(_p, 'w'), indent=1)
print('keyframe ties nudged:', _n)
