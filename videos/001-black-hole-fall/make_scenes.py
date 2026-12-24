"""Writes scenes.json for video 001 (rough cut). Times are fractions of each scene.

Run: python3 videos/001-black-hole-fall/make_scenes.py
The scene list follows screenplay.md (S01..S58).
"""
import json, math, os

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
SAFE_X = 110  # title-safe side margin (design pixels): nothing is drawn closer to the edge (creator's note, 24 Dec 2026)
def cap(s, at=0.1): return dict(t='cap', s='Source: ' + s, x=SAFE_X, y=1000, at=at, until=min(1.0, at + 0.6))
def badge(x, y, at=0, s='estimate'): return dict(t='badge', s=s, x=x, y=y, at=at)
def bh(x=960, y=480, r=120, **k): return dict(t='bh', x=x, y=y, r=r, **k)
def icon(k, x, y, s=120, **kw): return dict(t='icon', k=k, x=x, y=y, s=s, **kw)
def counter(fr, to, x=960, y=200, suffix='', prefix='', dec=0, size=110, at=0, secs=2, color='lemon'):
    return dict(t='counter', **{'from': fr}, to=to, x=x, y=y, suffix=suffix, prefix=prefix, dec=dec, size=size, at=at, secs=secs, color=color)
def stamp(s, x=960, y=420, at=0.3, color='red', size=120): return dict(t='text', s=title_case(s), x=x, y=y, size=size, color=color, enter='stamp', at=at, rot=-8)

FPS = 30
TIMING = json.load(open(os.path.join(os.path.dirname(__file__), 'narration', 'timing.json')))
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
        out[p['scene']] = dict(frm=frm, len=to - frm, start_at=start_at, speech=speech, sents=[s['start'] for s in p['sentences']])
    return out

WIN = scene_windows()
LN = math.log
def cue(sid):
    """c(sec): the fraction of scene `sid` at which the narration is `sec` seconds in (negative = in the pause before it)."""
    w = WIN[sid]; n = max(1, w['len'] - w['start_at'])
    return lambda sec: round(min(1.0, max(0.0, (w['speech'] + sec * FPS - w['start_at']) / n)), 4)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
IMAGES = {i['id']: i for i in json.load(open(os.path.join(ROOT, 'shared', 'images', 'images.json')))}
def real(id):
    """Photo fields for a real picture from shared/images/images.json (with its on-screen credit).
    If the file has not been downloaded yet (tools/images/fetch_images.py), the drawn version is used."""
    it = IMAGES[id]
    if not os.path.exists(os.path.join(ROOT, 'public', 'img', it['file'])):
        print('WARNING: public/img/' + it['file'] + ' is missing; run tools/images/fetch_images.py. Using the drawn version.')
        return {}
    return dict(img='img/' + it['file'], credit='Image: ' + it.get('screen_credit', it['credit']))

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
# Every idea is acted out, and each action is timed to the narrator: c(sec) is the moment
# `sec` seconds after the scene's narration starts (so "the squeeze" lands on "squeezing").

# S06: three wrong ideas, each crossed out as it is named; then the real idea: stuff squeezed small.
c = cue('S06')
def wrong(x, kind, name, a_in, a_x):
    dim = [[a_x, 1], [min(1, a_x + 0.04), 0.4]]
    return [
        dict(t='rect', x=x, y=440, w=320, h=300, rx=28, fill='grid', stroke='paper', at=a_in, until=c(9.9), opacity=dim),
        dict(t='mini', k=kind, x=x, y=440, s=230, at=a_in, until=c(9.9), opacity=dim),
        tx(name, x, 650, 44, 'paper', at=a_in, until=c(9.9)),
        dict(t='strike', x=x, y=440, s=210, at=a_x, until=c(9.9), sfx=[[a_x, 'tick', 3]]),
    ]
scene('S06', [
    ch('reggie', 260, 940, 340, [[0, 'happy'], [c(2.2), 'neutral'], [c(10.4), 'happy'], [c(13.0), 'amazed']], pose=[[0, None], [c(1.8), 'point'], [c(10.0), None]], nokey=True),
    tx('A Black Hole Is Not...', 960, 120, 76, 'paper', until=c(9.9)),
    *wrong(760, 'hole', 'A Hole', c(1.6), c(3.6)),
    *wrong(1140, 'tunnel', 'A Tunnel', c(4.5), c(5.9)),
    *wrong(1520, 'vacuum', 'A Vacuum Cleaner', c(6.3), c(8.5)),
    dict(t='stuff', x=1100, y=480, R0=250, n=34, R=[[c(12.4), 250], [c(13.3), 150], [c(13.6), 150], [c(14.9), 30]], at=c(10.2)),
    dict(t='hands', x=1100, y=480, gap=[[c(11.4), 2300], [c(12.3), 545], [c(12.4), 545], [c(13.3), 345], [c(13.6), 345], [c(14.9), 66]],
         strain=[[c(12.4), 0], [c(13.0), 1]], at=c(11.4), enter='fade'),
    tx('Lots of Stuff, Tiny Space', 960, 120, 76, 'lemon', at=c(13.5)),
])

# S07: Ollie plays the Sun; two hands squeeze the Sun from 1.4 million km to 6 km (a small town).
c = cue('S07')
SQ7 = [(9.9, 250), (11.0, 170), (11.2, 170), (12.2, 95), (12.4, 95), (13.6, 30)]  # the squeeze, in three pushes
scene('S07', [
    dict(t='sun', x=960, y=[[0, 560], [c(15.0), 560], [c(15.9), 520]],
         r=[[c(1.0), 0], [c(2.2), 250]] + [[c(a), r] for a, r in SQ7] + [[c(15.0), 30], [c(15.9), 90]],
         dark=[[c(11.6), 0], [c(13.4), 1]], at=c(1.0), enter='fade'),
    ch('ollie', [[0, 960], [c(13.5), 960], [c(13.6), 1600]],
       [[0, 791]] + [[c(a), round(560 + 0.55 * 420 * r / 250)] for a, r in SQ7[:-1]] + [[c(13.4), 593], [c(13.5), 593], [c(13.6), 900]],
       [[0, 420]] + [[c(a), round(420 * r / 250)] for a, r in SQ7[:-1]] + [[c(13.4), 60], [c(13.5), 60], [c(13.6), 300]],
       [[0, 'happy'], [c(9.2), 'worried'], [c(10.0), 'shocked'], [c(15.2), 'amazed']],
       opacity=[[c(12.4), 1], [c(13.3), 0], [c(15.3), 0], [c(15.9), 1]],
       shadow=[[0, False], [c(13.5), True]],   # standing on the Sun: no ground shadow (creator's note, 24 Dec 2026)
       motion=[[0, 'idle'], [c(0.0), 'wave'], [c(2.2), 'idle'], [c(4.2), 'nod'], [c(5.2), 'idle'], [c(10.0), 'shake'], [c(13.4), 'idle'], [c(15.9), 'bounce'], [c(16.9), 'idle']]),
    dict(t='ruler', x=960, y=[[0, 198]] + [[c(a), round(560 - r * 1.27 - 44)] for a, r in SQ7] + [[c(15.0), 478], [c(15.9), 370]],
         w=[[0, 500]] + [[c(a), 2 * r] for a, r in SQ7] + [[c(15.0), 60], [c(15.9), 180]],
         label=[[0, '1,400,000 km'], [c(9.9), ''], [c(13.6), '6 km']], num=[[c(9.9), LN(1.4e9)], [c(13.6), LN(6000)]], size=50, at=c(4.6)),
    dict(t='hands', x=960, y=560, gap=[[c(8.9), 2400], [c(9.8), 520]] + [[c(a), 2 * r + 20] for a, r in SQ7] + [[c(14.2), 80], [c(15.0), 2400]],
         strain=[[c(9.9), 0], [c(10.6), 1], [c(13.6), 1], [c(14.2), 0]], at=c(8.9), until=c(15.1), enter='fade'),
    dict(t='town', x=960, y=800, w=180, at=c(15.2)),
    tx('A Small Town', 960, 860, 40, 'paper', at=c(15.6)),
    cap('NASA; Swinburne University', c(4.6)),
])

# S08: same mass, but space sinks into a deep well; a rocket, a radio wave and light all try to climb out and fall back.
c = cue('S08')
scene('S08', [
    dict(t='well', x=960, y=545, R=540, D=230, depth=[[c(2.6), 0], [c(5.6), 1]], at=c(1.7), enter='fade'),
    dict(t='sun', x=960, y=[[0, 520], [c(2.6), 520], [c(5.6), 768]], r=[[0, 90], [c(2.6), 90], [c(5.6), 52]], dark=1),
    dict(t='flyer', kind='rocket', face='out', x=960, y=545, s=90, color='paper', fadeEnd=True, at=c(6.9), enter='fade',
         pts=[(30, 215), (140, 150), (270, 40), (350, -70), (330, 20), (200, 125), (70, 200), (10, 225)],
         f=[[c(7.0), 0], [c(7.9), 0.46], [c(8.2), 0.5], [c(9.0), 1]], sfx=[[c(7.0), 'glide_up', 3]]),
    dict(t='flyer', kind='wave', face='out', x=960, y=545, s=90, color='aqua', fadeEnd=True, at=c(8.5), enter='fade',
         pts=[(-30, 215), (-150, 150), (-290, 30), (-380, -80), (-350, 10), (-210, 125), (-70, 200), (-10, 225)],
         f=[[c(8.6), 0], [c(9.6), 0.46], [c(9.9), 0.5], [c(10.6), 1]], sfx=[[c(8.6), 'reveal', 3]]),
    dict(t='flyer', kind='photon', x=960, y=545, color='lemon', fadeEnd=True, at=c(10.6), enter='fade',
         pts=[(0, 205), (-34, 60), (-26, -190), (26, -190), (34, 60), (0, 205)],
         f=[[c(10.7), 0], [c(11.7), 0.46], [c(12.1), 0.54], [c(13.1), 1]], sfx=[[c(10.7), 'reveal', 3]]),
    dict(t='scale', x=960, y=215, at=c(-1.0), until=c(1.9)),
    tx('Same Mass', 1300, 290, 52, 'lemon', at=c(0.0), until=c(1.9)),
    tx('Nothing Gets Out', 960, 120, 80, 'lemon', at=c(5.0)),
    tx('Rockets', 520, 950, 50, 'paper', at=c(7.2)), dict(t='strike', x=395, y=950, s=56, at=c(8.8)),
    tx('Radio Signals', 960, 950, 50, 'paper', at=c(8.7)), dict(t='strike', x=765, y=950, s=56, at=c(10.4)),
    tx('Light', 1400, 950, 50, 'paper', at=c(10.7)), dict(t='strike', x=1300, y=950, s=56, at=c(12.9)),
    ch('ollie', 1600, 900, 300, [[0, 'amazed'], [c(0.2), 'happy'], [c(4.6), 'worried'], [c(8.9), 'sad'], [c(12.2), 'shocked']]),
])

# S09: the whole Earth squeezed, push by push, down to a marble.
c = cue('S09')
SQ9 = [(3.6, 230), (4.6, 170), (4.8, 170), (5.8, 120), (6.0, 120), (7.0, 75), (7.2, 75), (8.0, 45), (8.2, 45), (9.4, 20)]
scene('S09', [
    dict(t='globe', x=860, y=540, r=[[0, 230]] + [[c(a), r] for a, r in SQ9], dark=[[c(7.4), 0], [c(9.2), 1]], ident='bh'),
    tx('Earth as a Black Hole?', 960, 120, 76, 'paper'),
    dict(t='ruler', x=860, y=[[0, 264]] + [[c(a), 540 - r - 46 - (24 if r < 50 else 0)] for a, r in SQ9], w=[[0, 460]] + [[c(a), 2 * r] for a, r in SQ9],
         label=[[0, '12,742 km'], [c(3.6), ''], [c(9.4), '1.8 cm']], num=[[c(3.6), LN(12742e3)], [c(9.4), LN(0.018)]], sig=3, size=50),
    dict(t='hands', x=860, y=540, gap=[[c(2.6), 2400], [c(3.5), 480]] + [[c(a), 2 * r + 20] for a, r in SQ9] + [[c(9.8), 60], [c(10.6), 2400]],
         strain=[[c(3.6), 0], [c(4.4), 1], [c(9.4), 1], [c(9.8), 0]], opacity=[[c(9.8), 1], [c(10.2), 0]], at=c(2.6), until=c(10.7), enter='fade'),
    dict(t='ring', x=860, y=540, r=54, n=14, secs=1.0, color='lemon', pulse=[[c(12.9), 0], [c(13.6), 1], [c(15.0), 0.4]], at=c(10.4)),
    ch('kiki', [[0, 1600], [c(9.8), 1600], [c(11.0), 1220]], 930, 280, [[0, 'happy'], [c(3.2), 'worried'], [c(9.4), 'amazed'], [c(13.0), 'happy']]),
    tx('Less Than 2 cm Across', 860, 660, 52, 'lemon', at=c(10.35)),
    cap('Swinburne University', c(8.0)),
])

# S10: the edge gets its name. A wall builds and crumbles (not a wall), a rock drifts across it,
# a rocket outside gets away, a rocket inside is bent back to the centre.
c = cue('S10')
scene('S10', [
    bh(860, 540, [[0, 22], [c(-1.2), 22], [c(1.2), 170]], lens=False),
    dict(t='ring', x=860, y=540, r=188, n=44, secs=1.8, at=c(1.4), pulse=[[c(11.6), 0], [c(12.4), 1], [c(13.4), 0.25], [c(19.9), 0.25], [c(20.5), 1]]),
    tx('The Event Horizon', 960, 120, 80, 'lemon', at=c(2.9)),
    dict(t='wall', x=860, y=540, r=226, a0=-34, a1=34, cols=9, secs=1.0, fall=[[c(7.6), 0], [c(9.0), 1]], at=c(5.4), until=c(9.2), enter='fade', sfx=[[c(7.7), 'impact', 5]]),
    dict(t='flyer', kind='rock', x=860, y=540, s=110, color='paper', fadeEnd=True, at=c(8.9), enter='fade',
         pts=[(-800, -300), (-560, -215), (-360, -125), (-200, -55), (-90, -18), (0, 0)], f=[[c(9.0), 0], [c(11.8), 1]]),
    dict(t='flyer', kind='rocket', x=860, y=540, s=90, color='aqua', rest=True, fadeEnd=True, at=c(13.7), until=c(17.5),
         pts=[(215, -125), (300, -165), (440, -225), (600, -290), (760, -350)], f=[[c(14.6), 0], [c(17.2), 1]], sfx=[[c(14.6), 'glide_up', 3]]),
    tx('Outside: You Can Escape', 520, 950, 46, 'aqua', at=c(13.9)),
    dict(t='flyer', kind='rocket', x=860, y=540, s=88, color='red', rest=True, fadeEnd=True, at=c(17.5),
         pts=[(-70, 60), (-120, 0), (-130, -80), (-80, -70), (-40, -30), (0, 0)], f=[[c(18.2), 0], [c(20.5), 1]]),
    tx("Inside: You Can't", 1140, 950, 46, 'red', at=c(18.0)),
    ch('reggie', 1640, 900, 340, [[0, 'happy'], [c(4.6), 'neutral'], [c(13.9), 'happy'], [c(18.0), 'worried'], [c(19.9), 'sad']], pose=[[0, None], [c(4.6), 'point'], [c(9.0), None]]),
], bg='space')

# S11: a dot travels back 100 years on the timeline; Reggie (as Schwarzschild) writes the maths out from Einstein's theory.
c = cue('S11')
scene('S11', [
    dict(t='timeline', x=960, y=210, marks=[dict(year=2026, label='Today', at=c(-0.2), off=c(3.2)), dict(year=1916, label='The Maths', at=c(3.3))],
         sweep=[[c(0.6), 2026], [c(3.1), 1916]]),
    dict(t='paper', x=860, y=650, w=440, h=500, title='Schwarzschild, 1916', formula='r = 2GM / c²', lines=4, doodle=True,
         k=[[c(7.4), 0], [c(11.6), 0.72], [c(12.4), 0.72], [c(15.0), 1]], at=c(4.8)),
    dict(t='paper', x=330, y=560, w=300, h=190, title='Einstein, 1915', lines=2, tilt=4, k=[[c(8.8), 0], [c(10.2), 1]], at=c(8.6)),
    tx("Einstein's New Theory", 330, 720, 36, 'paper', at=c(9.0)),
    dict(t='arrow', x=500, y=590, dx=120, dy=16, color='lemon', w=8, at=c(9.8)),
    ch('reggie', 1540, 900, 380, [[0, 'neutral'], [c(3.6), 'thinking'], [c(11.6), 'happy'], [c(15.2), 'sad']]),
    dict(name_tag('Karl Schwarzschild', 1540, 950, at=c(5.6)), until=c(15.2)),
    name_tag('Karl Schwarzschild, 1873 to 1916', 1540, 950, at=c(15.3)),
    cap('EBSCO Research Starters', c(4.0)),
])

# S12: decades pass on the timeline. On paper (left) or made by nature (right)? The ghost black hole turns real.
c = cue('S12')
scene('S12', [
    dict(t='timeline', x=960, y=210, drawn=True, marks=[dict(year=1916, label='The Maths', at=-1, off=c(0.6)), dict(year=2026, at=-1, quiet=True)],
         sweep=[[c(0.4), 1916], [c(6.9), 2010], [c(7.7), 2010], [c(8.7), 2026]]),
    dict(t='paper', x=540, y=640, w=440, h=500, title='Schwarzschild, 1916', formula='r = 2GM / c²', lines=4, doodle=True, k=1),
    tx('Just Maths on Paper?', 540, 955, 46, 'paper', at=c(4.6), until=c(9.0)),
    bh(1340, 600, 130, lens=False, opacity=[[0, 0.25], [c(9.0), 0.25], [c(10.0), 1]], at=c(1.4)),
    tx('?', 1340, 600, 220, 'lemon', at=c(2.2), until=c(9.1)),
    tx('Made by Nature?', 1340, 880, 46, 'paper', at=c(2.6), until=c(9.0)),
    tx('Nature Makes Them', 1340, 880, 60, 'lemon', at=c(9.2)),
])

# S13: a detector on Earth shivers and draws the "chirp"; then the cause: two black holes spiral in, merge, and the ripple reaches Earth.
c = cue('S13')
scene('S13', [
    dict(t='timeline', x=960, y=210, drawn=True, marks=[dict(year=1916, at=-1, quiet=True), dict(year=2026, at=-1, quiet=True), dict(year=2015, label='A Shiver in Space', at=c(0.0))]),
    dict(t='globe', x=400, y=700, r=120),
    dict(t='detector', x=366, y=572, a=110, shake=[[c(2.6), 0], [c(3.3), 0.6], [c(4.8), 0], [c(13.9), 0], [c(14.3), 1], [c(15.2), 0.5]]),
    dict(t='chirp', x=400, y=915, w=380, h=80, k=[[c(2.6), 0], [c(5.0), 1]], at=c(2.4)),
    ch('tess', 780, 900, 270, [[0, 'neutral'], [c(3.2), 'amazed'], [c(5.7), 'thinking'], [c(12.3), 'shocked'], [c(14.3), 'excited']], nokey=True),
    dict(t='inspiral', x=1380, y=610, d=190, reach=1500, k=[[c(5.6), 0], [c(9.0), 0.35], [c(12.2), 1]], wave=[[c(12.2), 0], [c(15.2), 1]], at=c(5.4), sfx=[[c(12.2), 'big', 5]]),
    tx('29 Suns', 1190, 370, 44, 'lemon', at=c(7.6), until=c(12.0)), tx('36 Suns', 1570, 370, 44, 'lemon', at=c(8.4), until=c(12.0)),
    tx('1.3 Billion Years Ago', 1380, 880, 52, 'lemon', at=c(12.8)),
    cap('LIGO, 2016', c(1.0)),
], bg='space')

# S14: two photos develop from a blur, each on its year.
c = cue('S14')
scene('S14', [
    dict(t='timeline', x=960, y=210, drawn=True, marks=[dict(year=1916, at=-1, quiet=True), dict(year=2026, at=-1, quiet=True), dict(year=2015, label='A Shiver in Space', at=-1, off=c(-1.7)),
         dict(year=2019, label='First Picture', at=c(0.0), off=c(10.0)), dict(year=2022, label='Our Own Galaxy', at=c(10.2))]),
    dict(t='photo', x=[[0, 760], [c(9.4), 760], [c(10.6), 480]], y=590, s=400, kind='m87', **real('m87'), k=[[c(2.4), 0], [c(7.4), 1]], sfx=[[c(7.2), 'reveal', 4]]),
    tx('M87*, 2019', [[0, 760], [c(9.4), 760], [c(10.6), 480]], 880, 48, 'paper', at=c(7.8)),
    dict(t='photo', x=1040, y=590, s=400, kind='sgra', **real('sgra'), k=[[c(12.2), 0], [c(16.6), 1]], at=c(10.8), sfx=[[c(16.4), 'reveal', 4]]),
    tx('Milky Way Centre, 2022', 1040, 880, 48, 'paper', at=c(15.2)),
    ch('bo', [[0, 1260], [c(9.4), 1260], [c(10.6), 1580]], 900, 280, [[0, 'neutral'], [c(6.4), 'amazed'], [c(11.4), 'happy'], [c(16.4), 'excited']]),
    cap('NASA JPL; NSF; EHT Collaboration', c(1.0)),
], bg='space', morph=True)

# S15: the nearest one (Gaia BH21, ESA Gaia DR4, Dec 2026). Ten Suns line up, a flash of light crosses 650 light-years, Bo relaxes, then Stella arrives.
c = cue('S15')
scene('S15', [
    dict(t='globe', x=300, y=430, r=80), tx('Earth', 300, 560, 40),
    bh(1620, 430, 64, lens=False), tx('Gaia BH21', 1620, 556, 44, 'lemon', at=c(2.3)),
    dict(t='row', x=1620, y=290, n=10, r=14, gap=34, rate=5, color='lemon', at=c(4.6)), tx('10 Suns', 1620, 236, 40, 'lemon', at=c(5.8)),
    dict(t='line', x=400, y=430, dx=1060, dy=0, dashed=True, color='paper', w=4, secs=2.6, at=c(7.0)),
    dict(t='pulse', x=400, y=430, dx=1060, f=[[c(7.0), 0], [c(9.7), 1]], at=c(7.0), enter='fade'),
    counter(0, 650, 960, 340, suffix=' light-years', size=64, at=c(7.0), secs=2.7),
    tx('Safely Far Away', 960, 560, 56, 'aqua', at=c(11.9), until=c(15.0)),
    ch('bo', 1300, 900, 280, [[0, 'worried'], [c(10.5), 'happy'], [c(16.9), 'shocked']]),
    ch('stella', [[c(15.0), -180], [c(16.6), 640]], 900, 260, [[0, 'happy'], [c(16.6), 'excited']], helmet=True, hat=False, pose=[[0, None], [c(16.6), 'armsUp']], at=c(15.0)),
    cap('ESA Gaia', c(1.0)),
], bg='space', morph=True)

# ---------------- Act 3: Choose your black hole ----------------
PANEL_S, PANEL_G = 980, 1520  # the two choices: small (left), giant (right)
def panels(at_s=0, at_g=0):
    return [dict(t='rect', x=PANEL_S, y=560, w=460, h=520, rx=28, fill='grid', stroke='paper', at=at_s),
            dict(t='rect', x=PANEL_G, y=560, w=460, h=520, rx=28, fill='grid', stroke='paper', at=at_g)]

# S16: two choices appear; they start the same size, then one shrinks and one grows ("not all the same size").
c = cue('S16')
scene('S16', [
    ch('stella', 380, 900, 340, [[0, 'happy'], [c(1.5), 'thinking'], [c(5.4), 'worried'], [c(9.0), 'amazed']], pose=[[0, None], [c(1.5), 'chin'], [c(5.0), None]], helmet=True, hat=False),
    tx('Choose Your Black Hole', 960, 120, 76, 'lemon', at=c(0.9)),
    *panels(c(1.9), c(2.2)),
    bh(PANEL_S, 520, [[c(1.9), 55], [c(8.9), 55], [c(10.4), 24]], lens=False, at=c(2.0), sfx=[[c(2.0), 'reveal', 3]]),
    bh(PANEL_G, 520, [[c(2.2), 55], [c(8.9), 55], [c(10.4), 95]], lens=False, at=c(2.3)),
    tx('In One Piece?', 1250, 900, 54, 'paper', at=c(6.2), until=c(8.6)),
    tx('Small', PANEL_S, 760, 56, 'paper', at=c(9.5)), tx('Giant', PANEL_G, 760, 56, 'paper', at=c(10.1)),
])

# S17: a giant star swells, flashes and collapses into a small black hole; Suns count up; the horizon is the size of a city.
c = cue('S17')
scene('S17', [
    ch('stella', 170, 900, 230, [[0, 'happy'], [c(2.6), 'worried'], [c(3.9), 'shocked'], [c(6.0), 'thinking'], [c(14.6), 'amazed']], helmet=True, hat=False),
    tx('Stellar Black Hole', 960, 120, 76, 'lemon', at=c(1.2)),
    dict(t='bigstar', x=640, y=470, r=140, k=[[c(0.4), 0], [c(2.9), 0.55], [c(3.2), 0.6], [c(4.1), 1]], until=c(4.3), sfx=[[c(3.3), 'big', 5]]),
    dict(t='burst', x=640, y=470, r=330, color='lemon', k=[[c(3.7), 0], [c(4.9), 1]], at=c(3.6)),
    bh(640, 470, [[c(3.9), 8], [c(4.7), 62]], lens=False, at=c(3.9)),
    tx('A Giant Star Dies', 640, 250, 46, 'paper', at=c(2.6), until=c(8.7)),
    dict(t='row', x=640, y=690, n=20, r=11, gap=29, rate=8, color='lemon', at=c(5.5)),
    tx('A Few to a Few Dozen Suns', 640, 760, 44, 'lemon', at=c(6.1)),
    dict(t='ring', x=640, y=470, r=84, n=20, secs=1.0, color='paper', at=c(9.0)),
    dict(t='ruler', x=640, y=350, w=168, label='Tens of km', size=44, at=c(10.2)),
    # Gaia BH21's horizon next to a big city, same width
    dict(t='circle', x=1380, y=500, r=[[c(12.7), 30], [c(14.4), 200]], fill='deep', stroke='paper', w=5, at=c(12.7)),
    tx('Gaia BH21', 1380, 500, 50, 'lemon', at=c(13.1)),
    dict(t='ruler', x=1380, y=262, w=400, label='About 60 km', size=46, at=c(14.4)),
    badge(1650, 228, at=c(15.0)),
    dict(t='city', x=1380, y=920, w=400, at=c(16.6), sfx=[[c(16.6), 'reveal', 3]]),
    tx('A Big City', 1380, 968, 42, 'paper', at=c(17.6)),
    cap('NASA', c(5.0)),
], bg='space')

# S18: a galaxy, its centre, the real photo of Sagittarius A*, then how wide its horizon is: 18 Suns in a row.
c = cue('S18')
scene('S18', [
    ch('stella', 170, 900, 230, [[0, 'amazed'], [c(2.8), 'happy'], [c(9.5), 'amazed'], [c(15.3), 'shocked'], [c(20.5), 'amazed']], helmet=True, hat=False),
    tx('Supermassive Black Hole', 960, 120, 76, 'lemon', at=c(1.2)),
    dict(t='galaxy', x=640, y=520, r=290, at=c(-0.6), until=c(12.6)),
    dict(t='ring', x=640, y=520, r=34, n=10, secs=0.7, color='lemon', pulse=[[c(3.3), 0], [c(4.0), 1], [c(5.4), 0.4]], at=c(3.2), until=c(12.6)),
    tx('The Centre of a Galaxy', 640, 760, 44, 'paper', at=c(3.5), until=c(12.4)),
    dict(t='line', x=676, y=516, dx=440, dy=-4, dashed=True, color='lemon', w=4, secs=0.9, at=c(5.6), until=c(12.4)),
    dict(t='photo', x=[[0, 1340], [c(12.6), 1340], [c(13.9), 520]], y=[[0, 500], [c(12.6), 500], [c(13.9), 480]], s=420, kind='sgra', **real('sgra'),
         k=[[c(5.9), 0], [c(8.8), 1]], at=c(5.7), sfx=[[c(8.6), 'reveal', 4]]),
    tx('Sagittarius A*', 1340, 800, 52, 'paper', at=c(7.7), until=c(12.4)),
    dict(counter(0, 4000000, 1340, 880, suffix=' Suns', size=64, at=c(9.6), secs=2.6), until=c(12.4)),
    # its event horizon, measured
    dict(t='circle', x=1300, y=570, r=[[c(13.6), 30], [c(15.2), 250]], fill='deep', stroke='paper', w=5, at=c(13.6)),
    dict(t='ring', x=1300, y=570, r=264, n=50, secs=1.4, color='paper', at=c(14.2)),
    dict(t='ruler', x=1300, y=262, w=500, label='25 Million km', size=48, at=c(15.6)),
    badge(1640, 228, at=c(16.4)),
    dict(t='row', x=1300, y=570, n=18, r=12, gap=27.6, rate=9, color='lemon', at=c(19.2)),
    tx('18 Suns Side by Side', 1300, 900, 50, 'lemon', at=c(20.0)),
    cap('NSF; NASA', c(6.0)),
], bg='space')

# S19: the real photo of M87*, 6.5 billion Suns, and a horizon that swallows every planet's orbit.
c = cue('S19')
scene('S19', [
    ch('stella', 150, 900, 220, [[0, 'amazed'], [c(3.7), 'shocked'], [c(9.7), 'amazed']], helmet=True, hat=False),
    tx('The Giant in M87', 960, 120, 76, 'lemon', at=c(0.3)),
    dict(t='photo', x=540, y=470, s=420, kind='m87', **real('m87'), k=[[c(0.0), 0], [c(2.2), 1]], at=c(-0.4), sfx=[[c(2.0), 'reveal', 4]]),
    tx('M87*', 540, 770, 52, 'paper', at=c(1.4)),
    counter(0, 6.5, 540, 850, suffix=' Billion Suns', dec=1, size=60, at=c(3.0), secs=2.4),
    dict(t='circle', x=1300, y=560, r=[[c(7.1), 30], [c(9.6), 330]], fill='deep', stroke='paper', w=5, at=c(7.1)),
    dict(t='orbits', x=1300, y=560, k=54, at=c(9.7)),
    tx("Every Planet's Orbit Fits Inside", 1300, 940, 46, 'paper', at=c(10.6)),
    dict(t='ring', x=1300, y=560, r=344, n=60, secs=1.2, color='lemon', pulse=[[c(13.2), 0], [c(13.9), 1], [1, 0.4]], at=c(12.6)),
    badge(1700, 228, at=c(10.9)),
    cap('NASA JPL; EHT', c(3.0)),
], bg='space')

# S20: the question. A guess timer runs, each choice lights up as it is named, the warning sign lands on giant, then jumps to small.
c = cue('S20')
hi = lambda x, keys: dict(t='rect', x=x, y=560, w=478, h=538, rx=34, fill='none', stroke='lemon', sw=9, opacity=keys)
scene('S20', [
    ch('stella', 380, 900, 340, [[0, 'thinking'], [c(4.9), 'confused'], [c(11.2), 'amazed']], pose=[[0, 'chin'], [c(4.6), None]], helmet=True, hat=False),
    tx('Which One Should Stella Pick?', 960, 120, 70, 'paper', until=c(4.0)),
    tx('Which One Is More Dangerous?', 960, 120, 70, 'lemon', at=c(4.2)),
    *panels(),
    bh(PANEL_S, 520, 24, lens=False), bh(PANEL_G, 520, 95, lens=False),
    tx('Small', PANEL_S, 760, 56, 'paper'), tx('Giant', PANEL_G, 760, 56, 'paper'),
    tx('?', 380, 400, 120, 'lemon', at=c(2.2), until=c(8.0)),
    dict(t='ring', x=380, y=400, r=84, n=24, secs=5.4, color='lemon', at=c(2.3), until=c(8.0)),
    hi(PANEL_S, [[c(5.8), 0], [c(6.1), 1], [c(6.6), 1], [c(6.9), 0], [c(11.0), 0], [c(11.5), 1]]),
    hi(PANEL_G, [[c(6.8), 0], [c(7.1), 1], [c(7.8), 1], [c(8.1), 0], [c(9.1), 0], [c(9.5), 1], [c(10.7), 1], [c(11.1), 0]]),
    dict(t='warn', x=[[c(9.3), PANEL_G], [c(10.8), PANEL_G], [c(11.8), PANEL_S]], y=372, s=86, at=c(9.3), sfx=[[c(11.0), 'move', 3]]),
    tx('Most People Say This One', PANEL_G, 890, 44, 'paper', at=c(8.5), until=c(10.8)),
    tx('Actually: The Small One', PANEL_S, 890, 46, 'lemon', at=c(11.3)),
])

# S21: the game. Kiki and Tess hold hands near a black hole; Kiki is closer, gets the longer arrow, and they drift apart.
c = cue('S21')
KX = [[0, 2100], [c(2.2), 2100], [c(3.6), 820], [c(15.0), 820], [c(17.1), 700]]
TX_ = [[0, 2360], [c(2.2), 2360], [c(3.6), 1080], [c(15.0), 1080], [c(17.1), 1120]]
scene('S21', [
    bh(300, 520, 110),
    tx("Let's Play a Game", 960, 120, 76, 'lemon', at=c(1.0)),
    dict(t='link', x=[[a, v + 72] for a, v in KX], y=606, dx=[[0, 116], [c(15.0), 116], [c(17.1), 276]], L0=116, w=34, color='paper', knot=True, at=c(3.4)),
    ch('kiki', KX, 760, 340, [[0, 'happy'], [c(9.9), 'worried'], [c(15.4), 'shocked']], motion='float', look=[6, 0]),
    ch('tess', TX_, 760, 340, [[0, 'happy'], [c(12.7), 'neutral'], [c(15.6), 'worried']], motion='float', look=[-6, 0]),
    tx('Kiki', [[a, v] for a, v in KX], 828, 42, 'paper', at=c(3.0), until=c(14.8)), tx('Tess', [[a, v] for a, v in TX_], 828, 42, 'paper', at=c(3.4), until=c(14.8)),
    dict(t='ruler', x=560, y=910, w=520, label='Closer', size=40, color='lemon', at=c(6.0), until=c(9.0)),
    dict(t='ruler', x=690, y=990, w=780, label='Farther', size=40, color='paper', at=c(8.0), until=c(9.0)),
    dict(t='arrow', x=800, y=340, dx=-300, dy=0, color='red', w=14, at=c(12.0), until=c(18.4)),
    tx('Pulled Harder', 650, 282, 44, 'red', at=c(12.5), until=c(18.4)),
    dict(t='arrow', x=1100, y=340, dx=-150, dy=0, color='lemon', w=14, at=c(13.5), until=c(18.4)),
    tx('Pulled Less', 1030, 282, 44, 'lemon', at=c(13.9), until=c(18.4)),
    tx('They Drift Apart', 910, 930, 54, 'paper', at=c(16.0)),
], bg='space')

# S22: the name, then the same effect at home: the Moon pulls Earth's oceans into a bulge that follows it round.
c = cue('S22')
scene('S22', [
    tx('Tidal Force', 960, 120, 84, 'lemon', at=c(2.0)),
    dict(t='link', x=392, y=552, dx=236, L0=136, w=30, color='paper', knot=True),
    ch('kiki', 330, 650, 220, [[0, 'worried'], [c(3.5), 'happy']], motion='float', look=[6, 0]),
    ch('tess', 690, 650, 220, [[0, 'worried'], [c(3.9), 'happy']], motion='float', look=[6, 0]),
    tx('A Difference in Pull', 510, 760, 44, 'paper', at=c(0.3)),
    dict(t='tide', x=1320, y=540, r=150, d=360, k=[[c(3.4), 0], [c(6.2), 1]], at=c(2.9), sfx=[[c(5.2), 'reveal', 3]]),
    tx('The Moon Pulls the Oceans', 1320, 850, 44, 'paper', at=c(5.2)),
    tx('Why We Have Tides', 1320, 915, 50, 'lemon', at=c(7.3)),
    cap('NOAA Ocean Service', c(3.4)),
], bg='space')

# S23: Tess is the head, Kiki the feet. The feet get the long arrow, hands squeeze from the sides,
# the body between them stretches long and thin like a noodle, and it all happens above the horizon.
c = cue('S23')
TY = [[0, 440], [c(16.9), 440], [c(19.0), 330], [c(31.6), 330], [c(33.0), 300]]
KY = [[0, 700], [c(16.9), 700], [c(19.0), 800], [c(31.6), 800], [c(33.0), 850]]
BODY = [[0, 96], [c(16.9), 96], [c(19.0), 306], [c(31.6), 306], [c(33.0), 386]]
scene('S23', [
    bh(700, [[0, 1340], [c(3.7), 1340], [c(5.3), 1040]], 90, lens=False),
    dict(t='link', x=700, y=[[a, v - 8] for a, v in TY], dx=0, dy=BODY, L0=96, w=104, min=20, wob=7, color='paper', opacity=[[c(32.0), 1], [c(32.7), 0]]),
    ch('tess', 700, TY, 200, [[0, 'happy'], [c(9.4), 'worried'], [c(17.0), 'shocked'], [c(26.0), 'worried']], motion='float'),
    ch('kiki', 700, KY, 200, [[0, 'happy'], [c(5.6), 'worried'], [c(10.9), 'shocked'], [c(26.0), 'worried']], motion='float'),
    tx('Near a Small Black Hole', 960, 110, 70, 'paper', at=c(4.0), until=c(16.4)),
    tx('Head', 470, 345, 48, 'paper', at=c(2.4), until=c(13.0)), tx('Feet', 470, 605, 48, 'paper', at=c(1.6), until=c(13.0)),
    dict(t='arrow', x=910, y=300, dx=0, dy=70, color='lemon', w=14, at=c(5.8), until=c(13.0)),
    dict(t='arrow', x=910, y=540, dx=0, dy=[[c(5.8), 70], [c(6.7), 70], [c(8.1), 250]], color='red', w=14, at=c(5.8), until=c(13.0), sfx=[[c(6.9), 'stretch', 3]]),
    tx('Weak Pull', 1090, 335, 46, 'lemon', at=c(11.9), until=c(13.0)),
    tx('Much Stronger Pull', 1180, 660, 46, 'red', at=c(10.9), until=c(13.0)),
    dict(t='hands', x=700, y=560, gap=[[c(13.5), 2400], [c(15.2), 330], [c(16.9), 330], [c(18.8), 190], [c(19.8), 190], [c(21.0), 2400]],
         strain=[[c(15.2), 0], [c(15.8), 1], [c(19.6), 1], [c(20.0), 0]], at=c(13.5), until=c(21.2), enter='fade'),
    tx('Long and Thin, Like a Noodle', 1330, 420, 50, 'paper', at=c(17.3), until=c(22.2)),
    icon('spaghetti', 1330, 620, 230, at=c(18.7), until=c(25.4)),
    tx('Spaghettification', 1330, 330, 88, 'lemon', at=c(23.7), enter='stamp', sfx=[[c(23.7), 'stamp', 5]]),
    dict(t='ring', x=700, y=1040, r=112, n=22, secs=1.0, color='paper', pulse=[[c(29.4), 0], [c(30.2), 1], [1, 0.5]], at=c(27.4)),
    tx('Event Horizon', 1010, 950, 44, 'paper', at=c(29.6)),
    dict(t='arrow', x=880, y=950, dx=-70, dy=0, color='paper', w=8, at=c(29.8)),
    tx('Still Outside', 1330, 640, 60, 'aqua', at=c(33.0)),
    dict(t='burst', x=700, y=560, r=130, color='lemon', k=[[c(32.0), 0], [c(33.0), 1]], at=c(31.9)),
    cap('NASA', c(20.0)),
], bg='space')

# S24: the giant one. Its edge is a huge curve; both arrows are almost the same; they feel fine; Stella picks it.
c = cue('S24')
scene('S24', [
    bh(700, 2150, 1250, lens=False),
    dict(t='link', x=700, y=432, dx=0, dy=96, L0=96, w=104, min=20, wob=4, color='paper', at=c(0.4), enter='fade'),
    ch('tess', 700, 440, 200, [[0, 'worried'], [c(1.6), 'neutral'], [c(9.4), 'happy']], motion='float'),
    ch('kiki', 700, 700, 200, [[0, 'worried'], [c(2.0), 'neutral'], [c(9.8), 'happy']], motion='float'),
    tx('Near a Giant Black Hole', 960, 120, 70, 'paper', at=c(0.2), until=c(15.4)),
    dict(t='arrow', x=910, y=300, dx=0, dy=120, color='lemon', w=14, at=c(4.4), until=c(12.4)),
    dict(t='arrow', x=910, y=540, dx=0, dy=136, color='red', w=14, at=c(4.6), until=c(12.4)),
    tx('Almost the Same Pull', 1200, 480, 48, 'paper', at=c(5.2), until=c(12.4)),
    tx('Event Horizon', 1260, 925, 42, 'paper', at=c(8.8)),
    tx('Hardly Feel a Thing', 1250, 770, 54, 'aqua', at=c(11.0)),
    ch('stella', [[c(12.6), 2140], [c(14.2), 1500]], 560, 300, [[0, 'happy'], [c(14.3), 'excited']], helmet=True, hat=False, motion='float', pose=[[0, None], [c(14.4), 'armsUp'], [c(16.4), None]], at=c(12.6)),
    tx('Stella Picks the Giant One', 960, 120, 72, 'lemon', at=c(15.8)),
], bg='space')

# ---------------- Act 4: The approach ----------------
# S25: Reggie (as the NASA scientist) starts the supercomputer; the real NASA frame appears on the screen;
# the data counter climbs to 10 TB; a laptop would need more than 10 years.
c = cue('S25')
scene('S25', [
    dict(t='paper', x=900, y=570, w=460, h=470, title='Experiment Log', formula='4,000,000 Suns', lines=4, k=[[c(0.6), 0], [c(4.4), 1]], at=c(0.2), until=c(8.0)),
    ch('reggie', 250, 880, 330, [[0, 'happy'], [c(8.3), 'thinking'], [c(13.2), 'amazed'], [c(21.6), 'happy'], [c(26.0), 'amazed'], [c(28.9), 'excited']],
       pose=[[0, None], [c(8.4), 'point'], [c(12.0), None], [c(28.9), 'armsUp']]),
    name_tag('Jeremy Schnittman, NASA', 300, 930, at=c(6.7)),
    tx('Real Numbers, Real Experiment', 960, 120, 70, 'lemon', at=c(2.4)),
    dict(t='rack', x=740, y=480, s=300, n=3, busy=[[c(8.3), 0.3], [c(10.4), 1]], at=c(8.3), sfx=[[c(8.5), 'reveal', 3]]),
    tx('Supercomputer', 740, 650, 40, 'paper', at=c(8.9)),
    dict(t='line', x=900, y=480, dx=170, dy=0, dashed=True, color='aqua', w=5, secs=0.8, at=c(9.6)),
    dict(t='photo', x=1420, y=470, s=660, ar=16 / 9, kind='m87', **real('nasa-plunge'), k=[[c(10.4), 0], [c(14.4), 1]], at=c(9.7), sfx=[[c(14.2), 'reveal', 4]]),
    tx('NASA Simulation, 2024', 1420, 745, 46, 'paper', at=c(11.0)),
    tx('Same Mass as Our Galaxy\'s Black Hole', 1420, 815, 40, 'lemon', at=c(15.2), until=c(23.0)),
    dict(counter(0, 10, 740, 770, suffix=' TB of Data', size=64, at=c(20.4), secs=1.8), until=c(23.2)),
    icon('laptop', 620, 800, 170, at=c(25.3)),
    counter(0, 10, 900, 800, suffix='+ Years', size=60, at=c(26.3), secs=1.3),
    tx('On a Normal Laptop', 760, 900, 40, 'paper', at=c(25.6)),
    cap('NASA, 2024', c(5.0)),
])

# S26: the start line. A dashed line runs from Stella to the far-off black hole while the distance counts up;
# then Earth-to-Sun rulers are laid along it, one by one: a bit more than four.
c = cue('S26')
AU = 216
scene('S26', [
    dict(t='ship', x=[[0, 250], [1, 232]], y=400, s=0.8, who='bo', expr='happy', pose='wave'),
    ch('stella', [[0, 560], [1, 610]], 520, 190, [[0, 'excited'], [c(4.5), 'happy']], helmet=True, hat=False, motion='float'),
    bh(1720, 470, 34),
    dict(t='line', x=690, y=470, dx=960, dy=0, dashed=True, color='paper', w=4, secs=2.2, at=c(0.9)),
    counter(0, 640, 1170, 360, suffix=' Million km', size=72, at=c(1.5), secs=1.9),
    dict(t='sun', x=690, y=760, r=30, at=c(4.8)), dict(t='globe', x=690 + AU, y=760, r=15, at=c(5.2)),
    dict(t='ruler', x=690 + AU / 2, y=850, w=AU, label='Earth to Sun', size=38, color='lemon', below=True, at=c(5.4)),
    *[dict(t='ruler', x=690 + AU * (i + 0.5), y=560, w=AU - 8, color='lemon', at=c(5.9 + i * 0.3), sfx=[[c(5.9 + i * 0.3), 'tick', 2]]) for i in range(4)],
    dict(t='ruler', x=690 + AU * 4 + 48, y=560, w=88, color='lemon', at=c(7.1)),
    tx('A Bit More Than 4 Times', 1170, 640, 48, 'lemon', at=c(6.0)),
    cap('NASA', c(1.5)),
], bg='space')

# S27: the first look. Labels point at the black disc and the bright ring; the ring is renamed as hot gas; a whirlpool of
# streaks spirals into a drain (one coherent picture, creator's note 24 Dec 2026).
c = cue('S27')
scene('S27', [
    bh(960, 500, [[0, 70], [1, 140]], lens=False),
    ch('stella', 300, 820, 240, [[0, 'amazed'], [c(6.4), 'thinking'], [c(9.4), 'happy']], helmet=True, hat=False, motion='float'),
    tx('The First Look', 960, 120, 72, 'lemon', at=c(0.2)),
    tx('Black Disc', 960, 262, 46, 'paper', at=c(2.3), until=c(8.4)),
    dict(t='line', x=960, y=296, dx=0, dy=96, color='paper', w=5, at=c(2.5), until=c(8.4)),
    tx('Bright, Swirling Ring', 1520, 430, 46, 'paper', at=c(3.9), until=c(8.5)),
    dict(t='line', x=1310, y=470, dx=-100, dy=14, color='paper', w=5, at=c(4.2), until=c(8.5)),
    tx('Not the Black Hole', 1520, 500, 40, 'red', at=c(6.6), until=c(8.5)),
    tx('Hot, Glowing Gas', 1520, 440, 52, 'lemon', at=c(9.1)),
    dict(t='swirl', x=1520, y=710, s=330, at=c(11.3), sfx=[[c(11.3), 'reveal', 3]]),
    tx('Like Water Around a Drain', 1520, 900, 42, 'paper', at=c(11.6)),
], bg='space')

# S28: closer. Flashes of light curve over and under the hole, the ring folds into view above and below,
# the stars behind warp, and a hidden planet's light bends round so Stella sees it above the hole.
c = cue('S28')
scene('S28', [
    icon('marble', 960, 500, 120, at=c(22.6), motion='none'),
    bh(960, 500, [[0, 140], [c(3.0), 210]], lens=[[c(7.8), 0], [c(11.6), 1]]),
    ch('stella', 290, 840, 240, [[0, 'happy'], [c(1.3), 'confused'], [c(8.6), 'amazed'], [c(19.5), 'thinking'], [c(26.0), 'amazed']], helmet=True, hat=False, motion='float'),
    tx('Things Look Very Wrong', 960, 110, 70, 'paper', at=c(1.3), until=c(19.0)),
    dict(t='flyer', kind='photon', x=960, y=500, color='lemon', fadeEnd=True, at=c(4.2), enter='fade',
         pts=[(150, -40), (120, -250), (-120, -330), (-420, -170), (-640, 200)], f=[[c(4.3), 0], [c(6.9), 1]], sfx=[[c(4.3), 'reveal', 3]]),
    dict(t='flyer', kind='photon', x=960, y=500, color='lemon', fadeEnd=True, at=c(5.0), enter='fade',
         pts=[(150, 40), (110, 250), (-130, 330), (-400, 300), (-620, 250)], f=[[c(5.1), 0], [c(7.6), 1]]),
    tx('Bent Light', 1500, 300, 50, 'lemon', at=c(5.3), until=c(10.6)),
    tx('Above', 1320, 232, 46, 'paper', at=c(11.0), until=c(18.8)), dict(t='arrow', x=1240, y=240, dx=-110, dy=18, color='paper', w=8, at=c(11.2), until=c(18.8)),
    tx('Below', 1320, 800, 46, 'paper', at=c(11.7), until=c(18.8)), dict(t='arrow', x=1240, y=792, dx=-110, dy=-18, color='paper', w=8, at=c(11.9), until=c(18.8)),
    tx('As If Folded', 1560, 500, 50, 'lemon', at=c(12.9), until=c(18.8)),
    tx('A Giant Warped Lens', 960, 110, 72, 'lemon', at=c(19.5)),
    dict(t='flyer', kind='photon', x=960, y=500, color='aqua', fadeEnd=True, at=c(24.0), enter='fade',
         pts=[(0, -40), (60, -290), (-180, -350), (-440, -170), (-640, 210)], f=[[c(24.2), 0], [c(26.8), 1]], sfx=[[c(24.2), 'reveal', 3]]),
    icon('marble', 1185, 285, 84, at=c(26.4), opacity=0.75),
    tx('Hidden Behind, Yet Visible', 1560, 290, 44, 'aqua', at=c(26.6)),
    cap('NASA', c(4.0)),
], bg='space', lens=[0, 1.0], lensAt=[960, 500])

# S29: the way in. Stella's dot spirals almost twice round the hole as a glowing comet trail, faster as the orbit
# tightens, passing behind the hole on the far side; each finished orbit leaves a mark, while the clock runs to three hours.
c = cue('S29')
scene('S29', [
    dict(t='swirl', x=960, y=560, s=640, tilt=0.42, arms=4, n=10, color='tangerine', color2='lemon', at=c(-1.0), enter='fade'),
    bh(960, 560, 84, lens=False),
    dict(t='orbitfall', x=960, y=560, r=470, turns=1.9, tilt=0.42, hole=84, f=[[c(0.4), 0], [c(8.7), 1]], sfx=[[c(6.2), 'tick', 2]]),
    tx('The Way In', 960, 110, 72, 'lemon', at=c(0.2)),
    dict(t='digital', x=1590, y=330, v=[[c(1.5), 0], [c(4.9), 180]], fmt='hm', label='Fall Time', w=400, at=c(1.5)),
    dict(t='chips', x=1590, y=560, items=['Orbit 1', 'Orbit 2'], vertical=True, gap=120, color='flamingo', on=[[c(3.4), 0], [c(3.9), 1], [c(6.0), 1], [c(6.5), 2]], at=c(3.4)),
    tx('Almost Two Full Orbits', 1560, 800, 40, 'paper', at=c(6.6)),
    tx('Stella', 470, 380, 44, 'flamingo', at=c(0.2), until=c(2.6)),
    cap('NASA', c(0.4)),
], bg='space')

# S30: meanwhile, Bo at the window with his telescope, the black hole small and far away.
c = cue('S30')
scene('S30', [
    bh(1640, 320, 44, lens=False),
    dict(t='circle', x=1540, y=350, r=7, fill='flamingo', at=c(0.4)),
    dict(t='ship', x=700, y=560, s=1.7, who='bo', expr=[[0, 'neutral'], [c(1.9), 'worried']]),
    icon('telescope', 1180, 420, 210, at=c(0.9), sfx=[[c(0.9), 'reveal', 3]]),
    tx('Meanwhile, on the Ship', 960, 110, 70, 'lemon', at=c(0.9)),
], bg='space')

# ---------------- Act 5: Bo's story ----------------
# S31: two clocks tick together; then space sinks under Stella's clock and its hand slows right down. Ollie plays Einstein.
c = cue('S31')
scene('S31', [
    tx('Two Stories', 960, 120, 76, 'lemon', at=c(0.2), until=c(2.5)),
    tx('Time Does Not Tick the Same Everywhere', 960, 120, 60, 'paper', at=c(3.4), until=c(7.1)),
    tx('Stronger Gravity, Slower Time', 960, 120, 70, 'lemon', at=c(7.5)),
    dict(t='clock', x=470, y=450, r=130, rate=1, color='grape', label='Far Away', at=c(-1.2)),
    dict(t='well', x=1450, y=800, R=280, D=150, depth=[[c(7.4), 0], [c(9.8), 0.45], [c(12.3), 0.45], [c(14.4), 1]], at=c(6.6), enter='fade'),
    dict(t='clock', x=1450, y=450, r=130, rate=[[0, 1], [c(7.5), 1], [c(9.8), 0.38], [c(12.4), 0.38], [c(14.4), 0.05], [1, 0.05]], color='flamingo', label='Near Strong Gravity', at=c(-0.9)),
    ch('ollie', 960, 900, 300, [[0, 'happy'], [c(3.9), 'thinking'], [c(7.5), 'happy'], [c(13.4), 'amazed']], pose=[[0, None], [c(3.4), 'point'], [c(7.0), None]], at=c(2.2)),
    name_tag('Albert Einstein', 960, 950, at=c(2.8)),
    tx('Slower', 1450, 236, 50, 'flamingo', at=c(9.2), until=c(13.6)),
    tx('Much, Much Slower', 1450, 236, 50, 'flamingo', at=c(13.9)),
    cap('NASA', c(7.5)),
])

# S32: the flyby. A rocket leaves the ship, swings close round the hole and comes back, while two clocks count: hers and the ship's.
c = cue('S32')
scene('S32', [
    bh(1060, 580, 105),
    dict(t='ship', x=300, y=300, s=0.85, who='reggie', expr=[[0, 'neutral'], [c(15.4), 'amazed'], [c(22.1), 'confused'], [c(23.6), 'happy']]),
    tx('A Second Trip: The Flyby', 960, 110, 68, 'lemon', at=c(1.1)),
    dict(t='flyer', kind='rocket', x=1060, y=580, s=96, color='aqua', fadeEnd=True, at=c(6.6), enter='fade',
         pts=[(-560, -250), (-240, -330), (160, -280), (330, -60), (240, 200), (-40, 280), (-300, 160), (-450, -70), (-560, -230)],
         f=[[c(6.9), 0], [c(12.9), 1]], sfx=[[c(6.9), 'glide_up', 3]]),
    tx('Not Falling In', 1500, 830, 46, 'aqua', at=c(5.0), until=c(13.0)),
    dict(t='digital', x=1580, y=330, v=[[c(6.9), 0], [c(12.9), 360]], fmt='hm', label='Her Clock', w=400, color='flamingo', at=c(4.2)),
    dict(t='digital', x=330, y=560, v=[[c(6.9), 0], [c(12.9), 396]], fmt='hm', label='Ship Clock', w=400, color='grape', at=c(4.6)),
    ch('tess', [[c(12.8), 520], [c(14.0), 640]], 420, 190, [[0, 'happy'], [c(15.5), 'amazed'], [c(19.4), 'excited']], helmet=True, hat=False, motion='float', at=c(12.8)),
    tx('36 Minutes Younger', 960, 900, 84, 'lemon', at=c(15.5), enter='stamp'),
    tx('From One Trip', 960, 990, 44, 'paper', at=c(20.6)),
    tx('Wait, Really?', 1500, 620, 60, 'paper', at=c(22.1), until=c(23.4)), tx('Yes.', 1500, 620, 90, 'lemon', at=c(23.6)),
    cap('NASA', c(1.1)),
], bg='space')

# S33: a fast-spinning hole; the 36-minute readout turns into "Years".
c = cue('S33')
scene('S33', [
    bh(960, 480, 150, spin=6),
    tx('A Fast-Spinning Black Hole', 960, 110, 68, 'lemon', at=c(1.1)),
    tx('Like the One in the Film "Interstellar"', 960, 190, 40, 'paper', at=c(2.4)),
    dict(t='digital', x=960, y=860, v=36, fmt='min', label='The Difference', w=380, at=c(0.2), until=c(4.7)),
    tx('Years', 960, 860, 120, 'lemon', at=c(5.0), sfx=[[c(5.0), 'reveal', 4]]),
    cap('NASA', c(1.1)),
], bg='space')

# S34 to S36: Bo's telescope view. Stella's wave slows, her light stretches and reddens, she dims and seems to hang above the edge.
# The telescope shade only darkens the far-away scene (it is drawn right after the black hole); Stella, her light and
# every label stay in front of it, and her light runs bright all the way to Bo, visibly stretching and turning red
# (creator's note, 24 Dec 2026).
SCOPE = dict(t='scope', x=960, y=540, r=400, ident='scope')
BH_S = dict(bh(960, 800, 230, lens=False))
BO_EYE = (1675, 800)   # where Stella's light lands: Bo's face
def light(ys, **k):
    """Stella's light: starts at her (following her as she sinks, ys = her feet keyframes) and ends at Bo's face."""
    sy = [[a, y - 110] for a, y in ys]
    return dict(t='lightwave', ident='stella-light', x=1010, y=sy, dx=BO_EYE[0] - 1010, dy=[[a, BO_EYE[1] - y] for a, y in sy], **k)
c = cue('S34')
YS34 = [[0, 360], [c(4.5), 380], [c(14.0), 450], [c(27.7), 520], [1, 528]]
scene('S34', [
    BH_S,
    SCOPE,
    dict(t='ring', x=960, y=800, r=250, n=44, secs=1.6, color='paper', pulse=[[c(29.8), 0], [c(30.6), 1], [1, 0.5]], ident='edge'),
    light(YS34, wstretch=[[c(16.6), 0], [c(21.4), 1]], opacity=[[c(22.5), 1], [c(24.2), 0.6]], at=c(15.7), sfx=[[c(16.6), 'stretch', 3]]),
    ch('stella', 960, YS34, 190, 'happy', pose='wave', helmet=True, hat=False,
       motion=[[0, 'wave'], [c(4.5), 'slow']], redshift=[[c(19.6), 0], [c(22.0), 0.8]], opacity=[[c(22.1), 1], [c(24.2), 0.55]]),
    tx('What Bo Sees', 960, 86, 60, 'lemon', at=c(1.6)),
    dict(t='clock', x=330, y=360, r=100, rate=[[0, 1], [c(4.5), 1], [c(14.0), 0.3], [c(27.7), 0.03], [1, 0.02]], color='flamingo', label="Stella's Second", at=c(4.6)),
    tx('Longer and Longer', 330, 610, 40, 'paper', at=c(12.9)),
    tx('Stretched and Redder', 1372, 553, 38, 'red', rot=30, at=c(19.8), until=c(29.0)),   # along the wave, just above it
    dict(t='chips', x=1590, y=240, items=['Slower', 'Redder', 'Dimmer', 'Frozen'], vertical=True, gap=104, colors=['paper', 'red', 'paper', 'aqua'], size=40,
         on=[[c(6.5), 0], [c(6.9), 1], [c(20.7), 1], [c(21.1), 2], [c(22.5), 2], [c(22.9), 3], [c(29.1), 3], [c(29.5), 4]], at=c(6.5)),
    ch('bo', 1700, 1000, 300, [[0, 'neutral'], [c(5.5), 'worried'], [c(22.3), 'sad']]),
], bg='space')

c = cue('S35')
scene('S35', [
    BH_S,
    SCOPE,
    dict(t='ring', x=960, y=800, r=250, n=44, secs=0.1, color='paper', pulse=0.5, ident='edge'),
    light([[0, 528]], wstretch=1, opacity=0.6),
    ch('stella', 960, 528, 190, 'happy', pose='wave', helmet=True, hat=False, motion=[[0, 'still']], redshift=0.8, opacity=0.55, blink=False),
    tx('"Frozen Stars"', 960, 86, 64, 'lemon', at=c(3.4), sfx=[[c(3.9), 'reveal', 4]]),
    tx('An Old Name for Black Holes', 1600, 300, 38, 'paper', at=c(1.0), w=500),
    ch('bo', 1700, 1000, 300, 'sad'),
], bg='space')

c = cue('S36')
scene('S36', [
    BH_S,
    SCOPE,
    dict(t='ring', x=960, y=800, r=250, n=44, secs=0.1, color='paper', pulse=0.5, ident='edge'),
    light([[0, 528]], wstretch=1, opacity=[[0, 0.6], [c(9.4), 0.6], [c(11.2), 0]]),
    ch('stella', 960, 528, 190, 'happy', pose='wave', helmet=True, hat=False, motion=[[0, 'still']], redshift=0.9, opacity=[[0, 0.55], [c(9.4), 0.55], [c(11.2), 0]], blink=False),
    tx('Frozen Forever?', 960, 86, 64, 'paper', at=c(2.4), until=c(6.6)),
    dict(t='strike', x=960, y=86, s=90, at=c(5.6), until=c(6.6)),
    tx('Myth', 960, 86, 80, 'red', at=c(6.8), enter='stamp'),
    tx('Her Light Fades Fast', 1600, 250, 40, 'paper', at=c(9.6), w=520),
    dict(t='bar', x=1320, y=460, w=420, f=[[c(14.9), 0], [c(16.9), 1]], color='lemon', label='Giant', val=[[c(16.3), 'A Few Minutes']], lsize=32, at=c(11.6)),
    dict(t='bar', x=1320, y=610, w=420, f=[[c(20.0), 0], [c(20.2), 1]], color='flamingo', label='Small', val=[[c(20.2), 'A Split Second']], lsize=32, at=c(17.9), sfx=[[c(20.0), 'zap', 4]]),
    badge(1670, 345, at=c(15.0)),
    ch('bo', 1700, 1000, 300, [[0, 'sad'], [c(10.0), 'shocked'], [c(13.0), 'sad']]),
    cap('Physics FAQ (UC Riverside)', c(11.4)),
], bg='space')

# S37: Bo lowers the telescope. The four things he saw light up one by one; he never sees her cross.
c = cue('S37')
scene('S37', [
    bh(1500, 400, 90, lens=False),
    dict(t='ring', x=1500, y=400, r=104, n=22, secs=0.8, color='paper', pulse=[[c(5.5), 0], [c(6.1), 1], [1, 0.4]], at=c(0.2)),
    ch('bo', 520, 920, 420, [[0, 'sad'], [c(4.9), 'worried'], [c(7.1), 'sad']]),
    icon('telescope', 830, 560, 190, at=c(0.2)),
    dict(t='chips', x=1180, y=760, items=['Slow', 'Red', 'Faint', 'Gone'], gap=230, colors=['paper', 'red', 'paper', 'aqua'], size=42,
         on=[[c(1.3), 0], [c(1.7), 1], [c(2.1), 1], [c(2.5), 2], [c(2.8), 2], [c(3.2), 3], [c(3.5), 3], [c(3.9), 4]], at=c(1.3)),
    tx('He Never Sees Her Cross', 1180, 900, 54, 'paper', at=c(5.1)),
    tx("Bo's Story", 960, 120, 84, 'lemon', at=c(7.6)),
], bg='space')

# ---------------- Act 6: Stella's story ----------------
# S38: for Stella everything is normal: her watch steps once a second, her heart beats steadily; "slow" and "frozen" are crossed out.
c = cue('S38')
scene('S38', [
    ch('stella', 600, 800, 400, [[0, 'happy'], [c(5.7), 'neutral'], [c(11.4), 'happy']], helmet=True, hat=False, motion='float'),
    tx("Stella's Story", 960, 120, 84, 'lemon', at=c(0.2)),
    dict(t='chips', x=1300, y=560, items=['Slow', 'Red', 'Faint', 'Gone'], gap=190, colors=['paper', 'red', 'paper', 'aqua'], size=36, at=c(1.0), until=c(7.6)),
    tx("Bo's Story", 1300, 470, 44, 'paper', at=c(1.0), until=c(7.6)),
    dict(t='strike', x=1300, y=540, s=170, at=c(3.4), until=c(7.6)),
    tx('Hers Is Completely Different', 1300, 720, 50, 'lemon', at=c(3.2), until=c(7.6)),
    dict(t='clock', x=1200, y=400, r=120, tick=True, color='flamingo', label='One Second Per Second', at=c(8.2)),
    dict(t='heartbeat', x=1200, y=770, s=210, at=c(11.3)),
    tx('Slow?', 1640, 400, 60, 'paper', at=c(14.2)), dict(t='strike', x=1640, y=400, s=110, at=c(14.9)),
    tx('Frozen?', 1640, 760, 60, 'paper', at=c(16.2)), dict(t='strike', x=1640, y=760, s=110, at=c(16.9)),
], bg='space')

# S39: the line sweeps past her and nothing happens. A wall, a flash and a sign each appear and are crossed out.
c = cue('S39')
scene('S39', [
    dict(t='line', x=0, y=[[0, 1000], [c(0.9), 1000], [c(3.0), 250], [c(3.8), 190]], dx=1920, dy=0, dashed=True, color='red', w=6, secs=0.9, at=0, until=c(4.0)),
    tx('Event Horizon', 1560, [[0, 955], [c(0.9), 955], [c(3.0), 205], [c(3.8), 145]], 44, 'red', at=0, until=c(4.0)),
    ch('stella', 600, 720, 340, [[0, 'happy'], [c(2.5), 'neutral'], [c(11.0), 'happy'], [c(17.7), 'confused'], [c(19.4), 'happy']], helmet=True, hat=False, motion='float'),
    tx('Nothing Happens', 960, 110, 76, 'lemon', at=c(2.6), until=c(22.4)),
    dict(t='wall', x=560, y=450, r=520, a0=-9, a1=9, cols=5, secs=0.6, at=c(4.3), until=c(10.0), enter='fade'),
    dict(t='strike', x=1050, y=450, s=150, at=c(5.0), until=c(10.0)), tx('No Wall', 1050, 620, 46, 'paper', at=c(4.6), until=c(10.0)),
    dict(t='burst', x=1360, y=450, r=96, color='lemon', k=[[c(5.9), 0], [c(6.5), 0.5], [c(10.0), 0.56]], at=c(5.9), until=c(10.0)),
    dict(t='strike', x=1360, y=450, s=150, at=c(6.5), until=c(10.0)), tx('No Flash', 1360, 620, 46, 'paper', at=c(6.0), until=c(10.0)),
    dict(t='sign', x=1680, y=560, w=270, h=104, pole=120, s='Point of\nNo Return', size=30, at=c(7.5), until=c(10.0)),
    dict(t='strike', x=1680, y=450, s=150, at=c(9.3), until=c(10.0)), tx('No Sign', 1680, 620, 46, 'paper', at=c(7.7), until=c(10.0)),
    tx('Nothing Special to Feel', 1350, 400, 54, 'aqua', at=c(10.7), until=c(17.4)),
    dict(t='heartbeat', x=1350, y=600, s=200, at=c(11.4), until=c(17.4)),
    tx('Wait, Really?', 1350, 480, 76, 'paper', at=c(17.7), until=c(19.0)), tx('Yes.', 1350, 480, 110, 'lemon', at=c(19.2), until=c(22.7)),
    dict(t='line', x=0, y=240, dx=1920, dy=0, dashed=True, color='red', w=6, secs=1.2, at=c(22.8)),
    tx('The Line She Crossed', 1350, 180, 50, 'red', at=c(23.6)),
    tx("And She Can't Feel It", 1350, 480, 60, 'paper', at=c(24.6)),
    cap('Physics FAQ', c(10.4)),
], bg='space')

# S40: outside, every direction is open and the centre is a place; a calendar shows you can't dodge tomorrow;
# inside, the centre becomes "tomorrow" and every arrow bends towards it.
c = cue('S40')
scene('S40', [
    tx('Something Has Changed', 960, 110, 76, 'lemon', at=c(0.2), until=c(15.4)),
    dict(t='line', x=960, y=230, dx=0, dy=640, color='paper', w=4, secs=0.8, opacity=0.4, at=c(-1.2), until=c(15.2)),
    dict(t='burst', x=960, y=450, r=130, color='lemon', k=[[c(1.9), 0], [c(2.8), 1]], at=c(1.8), until=c(3.4), sfx=[[c(1.9), 'reveal', 3]]),
    tx('Outside', 200, 230, 56, 'aqua', at=c(3.5)),
    dict(t='compass', x=480, y=450, n=8, L=170, bend=0, at=c(8.3)),
    dict(t='circle', x=480, y=450, r=24, fill='flamingo', at=c(-0.6)),
    dict(t='circle', x=480, y=790, r=42, fill='deep', stroke='paper', w=5, at=c(5.4)),
    tx('The Centre: A Place', 480, 880, 44, 'paper', at=c(6.2)),
    dict(t='flyer', kind='rocket', x=480, y=790, s=80, color='aqua', fadeEnd=True, at=c(8.9), enter='fade',
         pts=[(60, -20), (150, -60), (250, -90), (350, -110)], f=[[c(9.0), 0], [c(10.3), 1]], sfx=[[c(9.0), 'glide_up', 3]]),
    tx('Inside', 1720, 230, 56, 'red', at=c(10.5)),
    dict(t='compass', x=1440, y=450, n=8, L=170, to=90, bend=[[c(28.2), 0], [c(31.8), 1]], at=c(11.0), sfx=[[c(28.4), 'glide_down', 4]]),
    dict(t='circle', x=1440, y=450, r=24, fill='flamingo', at=c(-0.2)),
    dict(t='circle', x=1440, y=790, r=42, fill='deep', stroke='paper', w=5, at=c(11.0), until=c(26.2)),
    tx('Not a Place Any More', 1440, 880, 44, 'paper', at=c(11.4), until=c(13.2)),
    tx('A Moment in Your Future', 1440, 880, 44, 'lemon', at=c(13.6), until=c(24.4)),
    tx("You Can't Avoid Tomorrow", 960, 110, 68, 'lemon', at=c(17.5), until=c(29.8)),
    dict(t='flip', x=[[c(15.9), 960], [c(24.8), 960], [c(26.4), 1440]], y=[[c(15.9), 500], [c(24.8), 500], [c(26.4), 800]], s=250, scale=[[c(24.8), 1], [c(26.4), 0.5]],
         head='Calendar', pages=[[0, 'Today'], [c(23.0), 'Tomorrow']], at=c(15.9), sfx=[[c(23.0), 'tick', 4]]),
    ch('ollie', [[c(18.6), 2100], [c(19.6), 1070], [c(20.9), 850], [c(21.2), 850], [c(22.6), 1070], [c(24.8), 1070], [c(26.2), 960]], 960, 220,
       [[0, 'happy'], [c(21.2), 'worried'], [c(23.2), 'shocked'], [c(26.4), 'thinking']], at=c(18.6)),
    tx('The Centre Is Like Tomorrow', 1440, 940, 44, 'lemon', at=c(26.6)),
    tx('Every Path Leads Inwards', 960, 110, 68, 'red', at=c(30.3)),
])

# S41: two ways down: falling freely, and with the best rocket burn. The burn makes a longer path, but it ends in the same place.
c = cue('S41')
scene('S41', [
    bh(960, 880, 84, lens=False),
    tx('The Centre', 960, 1010, 40, 'paper', at=c(0.4)),
    tx('Rockets Would Not Save Her', 960, 110, 70, 'lemon', at=c(0.3)),
    dict(t='flyer', kind='photon', x=960, y=880, color='flamingo', rest=True, at=c(0.2), enter='fade',
         pts=[(-330, -680), (-270, -450), (-170, -230), (0, 0)], f=[[c(0.6), 0], [c(2.6), 1]]),
    tx('Falling Freely', 440, 420, 46, 'flamingo', at=c(0.8)),
    dict(t='flyer', kind='rocket', face='out', x=960, y=880, s=110, color='aqua', rest=True, at=c(4.9), enter='fade',
         pts=[(330, -680), (450, -560), (470, -390), (340, -210), (130, -70), (0, 0)], f=[[c(5.3), 0], [c(9.2), 1]], sfx=[[c(5.3), 'glide_up', 3]]),
    tx('The Best Rocket Burn', 1500, 330, 46, 'aqua', at=c(4.9)),
    tx('A Little Extra Time', 1500, 420, 50, 'lemon', at=c(7.9)),
    tx('Never a Way Out', 1500, 510, 50, 'red', at=c(9.2)),
    ch('stella', 230, 950, 250, [[0, 'worried'], [c(9.2), 'sad']], helmet=True, hat=False),
    cap('Lewis and Kwan, 2007', c(2.8)),
], bg='space')

# S42: the countdown. From the moment the narrator says "12.8 seconds", the readout runs down in real time.
c = cue('S42')
scene('S42', [
    ch('stella', 620, 760, 360, [[0, 'neutral'], [c(10.6), 'worried'], [c(20.4), 'sad']], helmet=True, hat=False, motion='float'),
    tx('How Long Does She Have?', 960, 110, 72, 'lemon', at=c(0.1)),
    dict(t='line', x=140, y=230, dx=1640, dy=0, dashed=True, color='red', w=6, secs=1.2, at=c(4.9)),
    tx('Event Horizon: Crossed', 1500, 185, 40, 'red', at=c(5.6)),
    dict(t='digital', x=1320, y=440, v=[[0, 12.8], [c(10.5), 12.8], [c(23.3), 0]], fmt='s1', label='Time Left', w=520, h=170, size=110, lsize=44, color='flamingo', at=c(7.2), sfx=[[c(10.5), 'tick', 4]]),
    tx('The Last 128,000 km', 1320, 660, 50, 'paper', at=c(13.0)),
    dict(t='burst', x=1320, y=760, r=120, color='lemon', k=[[c(18.1), 0], [c(18.9), 1]], at=c(18.0)),
    tx('"In the Blink of an Eye"', 1320, 760, 50, 'lemon', at=c(18.3)),
    tx('The 12 Seconds From the Start', 1320, 900, 44, 'paper', at=c(23.3)),
    cap('NASA', c(2.2)),
], bg='space')

# S43: two bars. Our galaxy's black hole: a tiny dot of time. M87*: the bar runs all the way to a day.
c = cue('S43')
scene('S43', [
    tx('A Bigger Black Hole Buys More Time', 960, 110, 64, 'lemon', at=c(0.1)),
    dict(t='photo', x=300, y=390, s=200, kind='sgra', **real('sgra'), k=1, at=c(0.3)),
    dict(t='bar', x=470, y=400, w=900, f=0.0, color='flamingo', label='Milky Way Centre', val=[[0, '12.8 Seconds']], at=c(0.5)),
    dict(t='photo', x=300, y=690, s=200, kind='m87', **real('m87'), k=[[c(2.6), 0], [c(4.0), 1]], at=c(2.5)),
    dict(t='bar', x=470, y=700, w=900, f=[[c(4.5), 0], [c(7.8), 1]], color='lemon', label='M87*', val=[[c(6.9), 'Up to About a Day']], at=c(2.7), sfx=[[c(4.5), 'rise', 3]]),
    badge(1480, 700, at=c(7.6)),
    tx('A Day of Falling', 920, 880, 50, 'paper', at=c(8.8)),
    ch('stella', 1710, 970, 250, [[0, 'worried'], [c(8.9), 'sad']], helmet=True, hat=False),
], bg='space')

# S44: the myth. A thought bubble: the galaxy spins madly and the years race by. Then the honest version (creator's note,
# 24 Dec 2026, checked against the Physics FAQ and Grib & Pavlov 2009): someone HOVERING just above the edge on rockets
# sees the world outside race ahead in fast-forward; Stella, FALLING freely, crosses quickly and light from the far
# future chases her but can't catch up.
c = cue('S44')
HZ = dict(bh(960, 1780, 900, lens=False))            # the edge: a huge black hole whose horizon arcs across the bottom
SX = 1400                                            # Stella's lane on the right
scene('S44', [
    HZ,
    ch('stella', [[0, 420], [c(11.6), 420], [c(13.4), SX], [c(28.6), SX]], [[0, 760], [c(11.6), 760], [c(13.4), 560], [c(28.6), 560], [c(30.6), 700], [c(33.0), 1040]], 300,
       [[0, 'thinking'], [c(6.0), 'amazed'], [c(12.4), 'confused'], [c(19.5), 'thinking'], [c(26.6), 'happy'], [c(32.8), 'amazed'], [c(36.0), 'happy']],
       helmet=True, hat=False, motion='float'),
    tx('One More Myth', 960, 110, 76, 'lemon', at=c(0.6), until=c(11.8)),
    dict(t='bubble', x=1200, y=470, w=680, h=440, at=c(2.6), until=c(11.9)),
    dict(t='galaxy', x=1200, y=400, r=160, speed=260, at=c(4.6), until=c(11.9)),
    dict(t='digital', x=1200, y=600, v=[[c(6.2), 0], [c(10.6), 9000000000]], fmt='int', suffix=' Years', w=520, h=92, size=46, at=c(6.0), until=c(11.9)),
    tx('The Whole Future, in a Second?', 1200, 790, 44, 'paper', at=c(8.4), until=c(11.8)),
    # hovering: a ship holds itself just above the edge on its thrusters; the world outside races ahead
    tx('Hovering Near the Edge', 960, 110, 70, 'lemon', at=c(12.4), until=c(19.1)),
    dict(t='ship', x=520, y=630, s=0.9, who='tess', expr=[[0, 'neutral'], [c(20.4), 'amazed']], at=c(12.6), until=c(35.4), sfx=[[c(12.8), 'glide_up', 3]]),
    icon('flame', 450, 735, 110, rot=180, at=c(12.9), until=c(35.4), motion='none'),
    tx('Hovering', 520, 470, 46, 'aqua', at=c(14.2), until=c(35.4)),
    dict(t='ffworld', x=520, y=300, r=130, speed=[[c(15.0), 1], [c(19.4), 1], [c(22.0), 14], [1, 14]], at=c(15.0), until=c(35.4), sfx=[[c(19.6), 'rise', 3]]),
    tx('The World Outside: Fast-Forward', 960, 110, 64, 'lemon', at=c(19.5), until=c(26.3)),
    # falling: Stella drops through the edge; light from the far future chases her from above and falls behind
    tx('Stella Is Falling Freely', 960, 110, 70, 'flamingo', at=c(26.6), until=c(32.4)),
    tx('Falling Freely', SX, 250, 50, 'flamingo', at=c(28.8)),
    tx('No Fast-Forward', SX, 316, 40, 'paper', at=c(29.6)),
    *[dict(t='flyer', kind='photon', x=SX, y=0, color='lemon', rest=True, at=c(32.4 + i * 0.35), enter='fade',
           pts=[(420 - i * 40, 90 + i * 30), (300 - i * 30, 260 + i * 30), (170 - i * 20, 440 + i * 20), (40, 640)], f=[[c(32.5 + i * 0.35), 0], [c(34.6 + i * 0.35), 0.66 - i * 0.08], [1, 0.74 - i * 0.08]],
           **({'sfx': [[c(32.5), 'reveal', 3]]} if i == 0 else {})) for i in range(3)],
    tx("Light From the Future Can't Catch Up", 960, 110, 60, 'lemon', at=c(32.6)),
    tx('The Stars Behind Her: Yes', 560, 520, 46, 'aqua', at=c(36.0)),
    tx('The End of Time: No', 560, 600, 46, 'red', at=c(38.2)),
    cap('Physics FAQ', c(12.4)),   # Grib and Pavlov (2009) is credited in the description
], bg='space', lens=[0, 0.4], lensAt=[SX, 560])

# ---------------- Act 7: The centre ----------------
# S45: the equations write "gravity = infinity"; a crowd of stuff is crushed to a point while the ruler shrinks to nothing.
c = cue('S45')
EQ = dict(t='paper', x=1440, y=540, w=440, h=470, title='The Equations', formula='gravity = ∞', lines=3)
scene('S45', [
    ch('reggie', 260, 900, 330, [[0, 'thinking'], [c(5.6), 'amazed'], [c(8.2), 'worried'], [c(12.6), 'thinking']], pose=[[0, None], [c(2.6), 'point'], [c(6.6), None]]),
    tx('What Is at the Centre?', 960, 110, 74, 'lemon', at=c(0.1), ident='centreQ'),
    dict(EQ, k=[[c(4.0), 0], [c(6.2), 0.45], [c(7.0), 0.45], [c(9.6), 1]], at=c(2.4)),
    dict(t='stuff', x=850, y=520, R0=220, n=30, ball=6, R=[[c(7.1), 220], [c(8.4), 130], [c(8.6), 130], [c(10.6), 0]], at=c(6.4), sfx=[[c(8.6), 'stretch', 3]]),
    dict(t='ruler', x=850, y=[[0, 262], [c(7.1), 262], [c(10.6), 470]], w=[[0, 440], [c(7.1), 440], [c(10.6), 6]], label=[[0, ''], [c(10.3), 'No Size at All']], size=46, at=c(6.9)),
    dict(t='ring', x=850, y=520, r=40, n=12, secs=0.8, color='lemon', pulse=[[c(11.8), 0], [c(12.6), 1], [1, 0.5]], at=c(10.8)),
    tx('The Singularity', 850, 700, 70, 'lemon', at=c(13.3), enter='stamp'),
])

# S46: a warning lands on the equation: "infinity" means the maths has stopped working, not that nature is infinite.
c = cue('S46')
scene('S46', [
    ch('reggie', 260, 900, 330, [[0, 'thinking'], [c(2.4), 'confused'], [c(6.0), 'happy']], pose=[[0, None], [c(2.6), 'shrug'], [c(5.6), None]]),
    tx('What Is at the Centre?', 960, 110, 74, 'lemon', ident='centreQ'),
    dict(EQ, k=1, rot=[[c(1.7), 0], [c(2.6), -5], [c(4.4), 4]]),
    dict(t='warn', x=1640, y=330, s=110, at=c(1.7), sfx=[[c(1.7), 'fear', 4]]),
    tx('The Equation Stopped Working', 1440, 880, 46, 'red', at=c(3.5)),
    dict(t='circle', x=850, y=520, r=7, fill='paper'),
    dict(t='ring', x=850, y=520, r=40, n=12, secs=0.1, color='lemon', pulse=0.5),
    tx('?', 850, 380, 150, 'lemon', at=c(5.8)),
    tx('Nature: Probably Not Infinite', 850, 700, 46, 'aqua', at=c(6.3)),
])

PZ_X, PZ_D, PZ_W, PZ_H = 1210, 352, 320, 220   # puzzle: centre, centre-to-centre spacing, piece body size
# S47: the missing piece (quantum gravity); then a spinning hole, and what it does to a falling rock: flat, not long.
c = cue('S47')
scene('S47', [
    ch('tess', 220, 900, 260, [[0, 'neutral'], [c(5.9), 'thinking'], [c(11.5), 'happy'], [c(17.6), 'amazed']]),
    ch('kiki', 440, 900, 260, [[0, 'happy'], [c(8.3), 'confused'], [c(12.4), 'happy'], [c(20.6), 'excited']], pose=[[0, None], [c(8.4), 'shrug'], [c(10.2), None]]),
    dict(name_tag('Scientists, University of Colorado', 330, 950, at=c(0.8)), until=c(10.0)),   # gone before the rock labels arrive
    tx('The Missing Piece', 960, 110, 74, 'lemon', at=c(3.4), until=c(10.0)),
    # three jigsaw pieces with equal spacing; the missing middle one ("?") sits exactly halfway between the other two.
    # Gravity has a round tab and Quantum a square tab, so the two can never fit each other (creator's note, 24 Dec
    # 2026); only the missing piece, with one round and one square hole, could join them.
    dict(t='jigsaw', x=PZ_X - PZ_D, y=440, w=PZ_W, h=PZ_H, side='left', s2='Gravity', size=48, at=c(4.3), until=c(10.0)),
    dict(t='jigsaw', x=PZ_X + PZ_D, y=440, w=PZ_W, h=PZ_H, side='right', left='tab', knob='square', s2='Quantum', size=48, at=c(5.0), until=c(10.0)),
    dict(t='jigsaw', x=PZ_X, y=440, w=PZ_W, h=PZ_H, side='gap', left='hole', right='hole', knobL='round', knobR='square', s2='?', size=130, at=c(6.3), until=c(10.0)),
    tx('Quantum Gravity: Not Yet', PZ_X, 700, 54, 'paper', at=c(7.3), until=c(10.0)),
    bh(1180, 400, 110, spin=5, at=c(10.3)),
    tx('Most Real Black Holes Spin', 960, 110, 70, 'lemon', at=c(10.9)),
    icon('rock', 920, 770, 120, stretch=[[c(18.8), 0], [c(19.9), 0.75]], at=c(15.8), until=c(21.6), motion='none'),
    tx('Not Spinning: Stretched Long', 920, 960, 40, 'paper', at=c(18.9)),
    icon('rock', 1480, 770, 120, squash=[[c(17.5), 0], [c(18.4), 0.7]], at=c(15.8), until=c(20.6), motion='none', sfx=[[c(17.5), 'stretch', 3]]),
    tx('Spinning: Squashed Flat', 1480, 960, 40, 'lemon', at=c(17.6)),
    dict(t='pancake', x=1480, y=770, s=230, at=c(20.7), sfx=[[c(20.7), 'reveal', 3]]),
    icon('spaghetti', 920, 770, 220, at=c(21.7)),
    cap('JILA, CU Boulder', c(1.0)),
], bg='space')

# S48: everyone shrugs. Nobody knows. Not yet.
c = cue('S48')
scene('S48', [
    *[ch(w, 235 + i * 290, 930, 290, [[0, 'thinking'], [c(3.7), 'confused']], pose=[[0, None], [c(3.7), 'shrug']]) for i, w in enumerate(['stella', 'bo', 'reggie', 'ollie', 'kiki', 'tess'])],
    tx('"What Happens at the Centre?"', 960, 130, 56, 'paper', at=c(1.4)),
    tx('Nobody Knows', 960, 300, 120, 'lemon', at=c(3.7)),
    tx('Not Yet.', 960, 440, 70, 'paper', at=c(5.1)),
])

# ---------------- Act 8: The mystery ----------------
# S49: trouble at the edge too. Ollie plays Hawking; the black hole leaks tiny sparks and slowly shrinks;
# two bars compare the age of the universe with the time that takes.
c = cue('S49')
scene('S49', [
    bh(960, 520, [[0, 150], [c(17.1), 150], [c(21.4), 128]], lens=False),
    tx('Even Stranger', 960, 110, 76, 'lemon', at=c(1.1), until=c(20.2)),
    dict(t='ring', x=960, y=520, r=26, n=8, secs=0.6, color='lemon', pulse=[[c(4.7), 0], [c(5.3), 1], [c(6.4), 0.3]], at=c(4.4), until=c(8.6)),
    tx('The Centre', 960, 760, 44, 'paper', at=c(4.9), until=c(8.6)),
    dict(t='ring', x=960, y=520, r=172, n=40, secs=1.0, color='lemon', pulse=[[c(7.5), 0], [c(8.1), 1], [c(9.4), 0.4]], at=c(6.9), until=c(13.6)),
    tx('The Edge Too', 1330, 330, 50, 'lemon', at=c(7.7), until=c(13.6)),
    ch('ollie', 280, 900, 300, [[0, 'happy'], [c(11.9), 'thinking'], [c(20.0), 'happy'], [c(29.0), 'confused'], [c(31.4), 'worried']], pose=[[0, None], [c(10.9), 'point'], [c(14.0), None]], at=c(9.2)),
    name_tag('Stephen Hawking, 1974', 300, 950, at=c(9.9)),
    dict(t='hawking', x=960, y=520, r=160, at=c(14.2)),
    tx('Leaking Energy', 1330, 330, 50, 'paper', at=c(15.6), until=c(20.2)),
    tx('Hawking Radiation', 960, 110, 76, 'lemon', at=c(20.7)),
    dict(t='bar', x=1190, y=720, w=460, f=[[c(26.6), 0], [c(27.4), 0.1]], color='aqua', label='Age of the Universe', lsize=34, at=c(24.4)),
    dict(t='bar', x=1190, y=850, w=460, f=[[c(24.9), 0], [c(27.9), 1]], color='lemon', label='Time to Evaporate', more=True, lsize=34, at=c(23.2), sfx=[[c(24.9), 'rise', 3]]),
    tx('Far, Far Longer', 1420, 940, 44, 'lemon', at=c(25.8)),
    tx('Never Observed', 820, 900, 54, 'paper', at=c(29.5)),
    dict(t='warn', x=560, y=330, s=100, at=c(31.6)),
    tx('A Big Problem', 560, 440, 56, 'red', at=c(32.1)),
    cap('Live Science', c(9.2)),
], bg='space')

# S50: a book burns. Its letters are not destroyed: they scramble and drift up with the smoke.
c = cue('S50')
scene('S50', [
    ch('bo', 280, 900, 300, [[0, 'neutral'], [c(5.1), 'shocked'], [c(8.0), 'thinking'], [c(10.9), 'amazed']]),
    tx('Information Is Never Destroyed', 960, 110, 68, 'lemon', at=c(1.7)),
    icon('book', 820, 600, [[0, 300], [c(5.6), 300], [c(8.8), 0]], motion='none'),
    icon('flame', 820, 690, [[c(5.1), 60], [c(6.4), 230], [c(8.2), 230], [c(9.6), 0]], at=c(5.1), until=c(9.8), motion='none', sfx=[[c(5.1), 'rise', 3]]),
    dict(t='smoke', x=820, y=560, at=c(7.9), opacity=[[c(7.9), 1], [c(11.6), 1], [c(13.0), 0.3]]),
    dict(t='letters', x=820, y=[[0, 330], [c(7.2), 330], [c(9.4), 420]], s='INFORMATION', size=50, R=230, k=[[c(7.2), 0], [c(9.2), 1]], rise=[[c(7.2), 0], [c(9.6), 60]], at=c(1.9)),
    dict(t='chips', x=1420, y=380, items=['Smoke', 'Heat', 'Ash'], vertical=True, gap=110, size=42, on=[[c(8.2), 0], [c(8.5), 1], [c(8.7), 1], [c(9.0), 2], [c(9.2), 2], [c(9.5), 3]], at=c(8.2)),
    tx('Scrambled', 1420, 760, 60, 'paper', at=c(7.5)),
    tx('But Still There', 1420, 850, 60, 'lemon', at=c(11.2)),
])

# S51: the letters of "STELLA" fall in; the black hole shrinks away to nothing. Lost, or escaped?
c = cue('S51')
scene('S51', [
    bh(960, 470, [[0, 130], [c(2.9), 130], [c(4.9), 6]], lens=False, until=c(5.0)),
    dict(t='hawking', x=960, y=470, r=140, at=c(2.6), until=c(5.0)),
    dict(t='letters', x=[[0, 560], [c(0.9), 560], [c(2.5), 960]], y=470, s='STELLA', size=64, color='flamingo', alt='flamingo', R=120, k=[[c(1.0), 0], [c(2.4), 1]],
         scale=[[c(1.5), 1], [c(2.6), 0.15]], opacity=[[c(2.2), 1], [c(2.8), 0]], until=c(2.9)),
    tx('Information About Stella', 560, 340, 42, 'paper', at=c(0.3), until=c(2.4)),
    dict(t='burst', x=960, y=470, r=160, color='paper', k=[[c(4.6), 0], [c(5.5), 1]], at=c(4.5)),
    tx('?', 960, 470, 260, 'lemon', at=c(4.9)),
    ch('bo', 420, 930, 300, [[0, 'thinking'], [c(5.5), 'worried'], [c(11.4), 'thinking']], pose=[[0, None], [c(5.5), 'chin']]),
    tx('Lost?', 420, 300, 76, 'red', at=c(5.6)), tx('Quantum Physics Breaks', 420, 400, 44, 'paper', at=c(6.4)),
    ch('reggie', 1500, 930, 330, [[0, 'thinking'], [c(9.5), 'confused'], [c(11.4), 'thinking']], pose=[[0, None], [c(9.5), 'shrug'], [c(11.2), None]], at=c(8.6)),
    tx('Escaped?', 1500, 300, 76, 'aqua', at=c(8.9)), tx('But How?', 1500, 400, 44, 'paper', at=c(9.6)),
    tx('The Information Paradox', 960, 110, 72, 'lemon', at=c(11.7)),
    tx('Still Unsolved', 960, 760, 70, 'paper', at=c(14.2), enter='stamp'),
    cap('Live Science', c(5.4)),
])

# S52: four physicists; the smooth edge catches fire; Stella stops short; Einstein's page gets a warning; no agreed answer.
c = cue('S52')
FW = dict(t='firewall', x=1000, y=470, r=215, ident='firewall')
scene('S52', [
    bh(1000, 470, 150, lens=False),
    *[ch(w, 470 + i * 150, 950, 180, [[0, 'thinking'], [c(4.4), 'shocked'], [c(8.0), 'thinking'], [c(34.8), 'confused']], at=c(0.5 + i * 0.15), id='amps' + w) for i, w in enumerate(['bo', 'kiki', 'ollie', 'tess'])],
    name_tag('Four Physicists, 2012', 695, 990, at=c(1.5)),
    tx('A Shocking Possibility', 960, 110, 74, 'lemon', at=c(4.3), until=c(18.3)),
    dict(t='ring', x=1000, y=470, r=215, n=46, secs=1.4, color='paper', at=c(6.9), until=c(13.8)),
    tx('Not Smooth After All?', 1500, 250, 46, 'paper', at=c(8.3), until=c(13.4)),
    dict(FW, at=c(13.4), sfx=[[c(13.5), 'rise', 4]]),
    tx('A Wall of High-Energy Particles', 1510, 250, 42, 'tangerine', at=c(13.7), until=c(19.8), w=640),
    tx('The Firewall', 960, 110, 80, 'tangerine', at=c(18.9)),
    ch('stella', [[c(20.3), 2140], [c(22.0), 1640]], 540, 220, [[0, 'happy'], [c(21.8), 'worried'], [c(24.6), 'shocked'], [c(28.6), 'confused']], helmet=True, hat=False, motion='float', at=c(20.3)),
    dict(t='line', x=1520, y=450, dx=-270, dy=14, dashed=True, color='red', w=5, secs=0.5, at=c(25.3), until=c(27.4)),
    dict(t='burst', x=1232, y=466, r=110, color='lemon', k=[[c(25.7), 0], [c(26.6), 1]], at=c(25.6), sfx=[[c(25.7), 'zap', 4]]),
    tx('Gone in an Instant', 1560, 260, 46, 'red', at=c(25.0), until=c(27.4)),
    tx('Einstein: Nothing Special Here', 1500, 662, 40, 'paper', at=c(29.6)),
    dict(t='paper', x=1500, y=830, w=400, h=190, title="Einstein's Theory", lines=2, tilt=3, k=[[c(27.7), 0], [c(29.4), 1]], at=c(27.5)),
    dict(t='warn', x=1690, y=742, s=90, at=c(28.4)),
    dict(t='chips', x=480, y=400, items=['Firewall?', 'No Firewall?'], vertical=True, gap=120, size=44, colors=['tangerine', 'aqua'], on=[[c(35.4), 0], [c(35.9), 1], [c(36.6), 1], [c(37.1), 2]], at=c(35.4)),
    tx('Still No Agreed Answer', 480, 680, 48, 'lemon', at=c(39.6)),
    cap('Scientific American', c(2.0)),
], bg='space')

# S53: the flames fade back to a dashed edge: an idea, not a discovery. Other possible answers line up beside it.
c = cue('S53')
scene('S53', [
    bh(1000, 470, 150, lens=False),
    dict(FW, opacity=[[c(1.9), 1], [c(3.6), 0.22]]),
    dict(t='ring', x=1000, y=470, r=215, n=46, secs=1.4, color='paper', at=c(2.4)),
    tx('An Idea, Not a Discovery', 960, 110, 76, 'lemon', at=c(1.9), enter='stamp'),
    ch('stella', 330, 900, 300, [[0, 'confused'], [c(2.6), 'happy'], [c(6.6), 'thinking']], helmet=True, hat=False),
    tx('Nobody Has Ever Seen One', 1000, 800, 50, 'paper', at=c(4.3)),
    dict(t='chips', x=1580, y=330, items=['Firewall?', 'Another Idea?', 'Another Idea?'], vertical=True, gap=116, size=40, colors=['tangerine', 'aqua', 'flamingo'],
         on=[[c(6.5), 0], [c(6.9), 1], [c(7.2), 1], [c(7.6), 2], [c(7.9), 2], [c(8.3), 3]], at=c(6.5)),
    tx('The Puzzle Is Still Open', 1580, 700, 42, 'lemon', at=c(9.2), w=560),
], bg='space')

# ---------------- Act 9: Takeaway ----------------
# S54: the two stories side by side: on the left Stella slows, reddens and fades; on the right the line passes her and she feels nothing.
c = cue('S54')
scene('S54', [
    tx('Putting It Back Together', 960, 110, 74, 'lemon', at=c(0.2), until=c(21.2)),
    bh(960, 500, 120, lens=False, at=c(0.9), until=c(7.3)),
    ch('stella', [[c(1.2), 220], [c(4.0), 500]], 480, 200, 'happy', helmet=True, hat=False, motion='float', at=c(1.2), until=c(7.3), id='s0'),
    tx('She Chose the Giant One', 960, 760, 52, 'paper', at=c(3.2), until=c(7.3)),
    tx('And Reached the Edge in One Piece', 960, 840, 46, 'aqua', at=c(5.1), until=c(7.3)),
    dict(t='line', x=960, y=300, dx=0, dy=590, color='paper', w=4, secs=0.9, opacity=0.5, at=c(7.4)),
    tx('What Bo Saw', 480, 240, 60, 'grape', at=c(7.8)),
    ch('stella', 480, 620, 250, 'happy', pose='wave', helmet=True, hat=False, motion=[[0, 'wave'], [c(8.4), 'slow']], redshift=[[c(9.4), 0], [c(10.4), 0.8]], opacity=[[c(10.5), 1], [c(11.9), 0.15]], at=c(7.6)),
    dict(t='chips', x=480, y=780, items=['Slowed', 'Red', 'Faded'], gap=210, colors=['paper', 'red', 'aqua'], size=42, on=[[c(8.5), 0], [c(8.9), 1], [c(9.4), 1], [c(9.8), 2], [c(10.5), 2], [c(10.9), 3]], at=c(8.5)),
    tx('Never Saw Her Cross', 480, 900, 44, 'paper', at=c(11.7)),
    tx('What Stella Felt', 1440, 240, 60, 'flamingo', at=c(13.5)),
    ch('stella', 1440, 620, 250, [[0, 'happy'], [c(18.0), 'neutral']], helmet=True, hat=False, motion='float', at=c(13.6), id='s2'),
    dict(t='line', x=1040, y=[[c(14.3), 720], [c(15.8), 330]], dx=800, dy=0, dashed=True, color='red', w=5, secs=0.5, at=c(14.3), until=c(16.4)),
    dict(t='chips', x=1400, y=780, items=['Crossed', 'Seconds', 'Or Hours'], gap=255, colors=['red', 'lemon', 'lemon'], size=38, on=[[c(14.4), 0], [c(14.8), 1], [c(16.7), 1], [c(17.1), 2], [c(17.7), 2], [c(18.1), 3]], at=c(14.4)),
    tx('Felt Nothing at the Edge', 1440, 900, 44, 'paper', at=c(15.3)),
    tx('Both Stories Are True', 960, 110, 84, 'lemon', at=c(21.7), enter='stamp'),
    tx('Not a Trick', 960, 196, 44, 'paper', at=c(23.9)),
    tx('Time and Space Depend on Where You Are', 960, 990, 50, 'lemon', at=c(28.4)),
])

# S55: two jigsaw pieces (gravity, quantum) slide in to join, hit the black hole between them and bounce back.
c = cue('S55')
JL = [[c(3.3), 400], [c(6.9), 400], [c(7.7), 760], [c(8.5), 580]]     # the pieces (and their titles) close in, bump, bounce apart
JR = [[c(4.4), 1520], [c(6.9), 1520], [c(7.7), 1152], [c(8.5), 1340]]   # at the bump the round tab touches the square tab
scene('S55', [
    bh(960, 520, 130, lens=False),
    dict(t='ring', x=960, y=520, r=28, n=8, secs=0.6, color='lemon', pulse=[[c(0.8), 0], [c(1.3), 1], [c(2.2), 0.3]], at=c(0.6), until=c(9.6)),
    dict(t='ring', x=960, y=520, r=150, n=36, secs=0.9, color='lemon', pulse=[[c(2.6), 0], [c(3.1), 1], [c(4.0), 0.3]], at=c(2.3)),
    # the two theories as jigsaw pieces that bump together over the black hole and bounce apart: a round tab meets a
    # square tab, so they clearly can't fit (creator's note, 24 Dec 2026);
    # each sits the same distance from the centre, counting the left piece's knob
    dict(t='jigsaw', x=JL, y=520, w=300, h=210, side='left', s2='Gravity', size=44, at=c(3.3), sfx=[[c(7.7), 'impact', 4]]),
    dict(t='jigsaw', x=JR, y=520, w=300, h=210, side='right', left='tab', knob='square', s2='Quantum', size=44, at=c(4.4)),
    tx("Einstein's Gravity", JL, 340, 40, 'cobalt', at=c(5.2)),
    tx('Quantum Physics', JR, 340, 40, 'flamingo', at=c(6.5)),
    tx('They Stop Agreeing', 960, 820, 56, 'paper', at=c(7.7), until=c(12.8)),
    tx('Our Physics Is Unfinished', 960, 110, 76, 'lemon', at=c(13.0)),
    tx('One of the Few Places Where We Know It for Sure', 960, 900, 44, 'paper', at=c(13.3)),
], bg='space')

# S56: Stella dives in; an envelope (the answer) tries to fly out and curves back.
c = cue('S56')
scene('S56', [
    bh(960, 560, [[0, 130], [1, 300]], lens=False),
    ch('stella', [[0, 380], [c(0.9), 380], [c(2.8), 960]], [[0, 420], [c(0.9), 420], [c(2.8), 600]], [[0, 230], [c(0.9), 230], [c(2.8), 50]], 'excited', helmet=True, hat=False, motion='float',
       opacity=[[c(2.1), 1], [c(2.9), 0]], until=c(3.0)),
    tx('The Only Way to Know: Jump In', 960, 110, 68, 'lemon', at=c(0.9)),
    dict(t='envelope', x=[[c(3.4), 960], [c(4.5), 1420], [c(5.7), 1010]], y=[[c(3.4), 560], [c(4.5), 300], [c(5.7), 540]], s=120, scale=[[c(3.4), 0.3], [c(4.2), 1], [c(5.0), 1], [c(5.7), 0.2]],
         opacity=[[c(5.3), 1], [c(5.7), 0]], at=c(3.4), until=c(5.8), sfx=[[c(4.6), 'glide_down', 3]]),
    tx('No Way to Send the Answer Back', 960, 990, 50, 'paper', at=c(3.8)),
], bg='space')

# ---------------- Act 10: Keep asking (the ending) ----------------
# Never the word "Outro" on screen, and no named next video (creator's note, 24 Dec 2026: posting order unknown).
c = cue('S57')
scene('S57', [
    ch('stella', 800, 900, 420, [[0, 'happy'], [c(3.6), 'excited']], pose=[[0, 'wave'], [c(3.6), 'armsUp']], hat=True),
    tx("Don't Worry About Stella", 960, 120, 76, 'paper', at=c(0.0), until=c(3.4)),
    dict(t='rect', x=800, y=660, w=520, h=600, rx=24, fill='none', stroke='paper', sw=6, opacity=[[c(1.9), 0], [c(2.4), 0.8], [c(3.3), 0.8], [c(3.8), 0]], at=c(1.9)),
    tx('A Cartoon', 800, 1010, 44, 'paper', at=c(2.3), until=c(3.6)),
    ch('bo', [[c(2.6), 2140], [c(4.0), 1240]], 900, 360, [[0, 'excited']], pose=[[0, None], [c(4.0), 'armsUp']], at=c(2.6)),
    tx('She Is Fine', 960, 120, 90, 'lemon', at=c(3.8)),
])
# S58: the end screen. Laid out for YouTube's end-screen elements (YouTube Help, "Add end screens to videos": the last
# 5 to 20 s, up to 4 elements, placed by dragging on a grid; no fixed pixel spots are given). Subscribe on the left,
# two video slots on the right, each an empty frame sized so YouTube's element snaps right onto it:
# video slots 640 x 360 (16:9) centred at (1390, 335) and (1390, 755); subscribe circle 300 across at (460, 560).
END_V = [(1390, 335), (1390, 755)]
END_S = (460, 560)
c = cue('S58')
scene('S58', [
    tx('Thanks for Watching', END_S[0], 190, 66, 'lemon', at=c(0.2), until=c(8.6)),
    tx('Keep Asking\nthe Big Questions', END_S[0], 210, 58, 'lemon', at=c(8.8)),
    dict(t='endslot', kind='video', x=END_V[0][0], y=END_V[0][1], w=640, at=c(0.9), sfx=[[c(1.0), 'reveal', 3]]),
    dict(t='endslot', kind='video', x=END_V[1][0], y=END_V[1][1], w=640, phase=0.8, at=c(1.5)),
    dict(t='endslot', kind='subscribe', x=END_S[0], y=END_S[1], w=300, color='lemon', at=c(5.7), sfx=[[c(5.8), 'reveal', 3]]),
    ch('stella', 240, 1000, 280, [[0, 'happy'], [c(8.8), 'excited']], pose=[[0, 'wave'], [c(5.9), 'point'], [c(8.0), 'wave']], hat=True),
    ch('bo', 690, 1000, 280, [[0, 'happy'], [c(5.9), 'excited']], pose=[[0, None], [c(5.9), 'point'], [c(8.0), None]]),
], bg='space')


# ---------------- Motion director ----------------
# Gives every cast member real movement timed to the narration:
#  - entrances: walk in when sliding sideways on the ground, float when in a helmet
#  - reactions: a short gesture whenever the expression changes (cheer, shake, shrug...)
#  - poses: point / wave poses get their matching motion
#  - quiet stretches: a small nod or lean on sentence starts, so nobody stands frozen
# Explicit motion keyframe lists in a scene win; plain 'idle'/'bounce'/... strings are
# treated as the character's resting motion between gestures.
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

for s in S: direct(s, WIN[s['id']])
# From chapter 3 on, a cast member never melts into the flat morph shape between scenes: props and headings do that job.
for s in S[15:]:
    for e in s['els']:
        if e.get('t') == 'char': e.setdefault('nokey', True)

# No empty stage in the pause between paragraphs. If no prop or heading is on screen from the scene's first
# frame (only cast carried over), the scene's first prop or heading arrives at once instead, so the old scene's
# key shape morphs straight into it and it is ready when the words begin. Stamps stay on their word.
LEAD_SKIP = {'char', 'cap', 'line', 'arrow', 'burst'}
def at_of(e):
    a = e.get('at', 0)
    return a[0][0] if isinstance(a, list) else a
for s in S[15:]:
    w = WIN[s['id']]; n = max(1, w['len'] - w['start_at'])
    f0 = max(0.0, (w['speech'] - w['start_at']) / n)      # the words start here
    lead = [e for e in s['els'] if e.get('t') not in LEAD_SKIP and not e.get('nokey') and not e.get('bg')]
    if not lead or any(at_of(e) <= 0.004 for e in lead):
        continue
    pick = [e for e in lead if e.get('enter') != 'stamp' and not isinstance(e.get('at'), list) and at_of(e) <= f0 + 4.5 * FPS / n]
    if pick:
        first = min(pick, key=at_of)
        if os.environ.get('LEADDBG'):
            print(f"  {s['id']}: {first.get('t')} {str(first.get('s', ''))[:28]!r} now at the start (was {first['at'] * n / FPS:.1f} s in, words at {f0 * n / FPS:.1f} s)")
        first['at'] = 0

# Title-safe margins (creator's note, 24 Dec 2026: text must never run to the screen edge). Each label's width is
# estimated from its font size; a label that would come closer than SAFE_X to the left or right edge slides inwards.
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
    w = max(len(l) for l in s.split('\n')) * size * k + pad
    return min(w, e.get('w', 1600))
for sc in S:
    # a name tag low on the screen keeps clear of the source line under it
    if any(e.get('t') == 'cap' for e in sc['els']):
        for e in sc['els']:
            if e.get('bg') and not isinstance(e['y'], list) and e['y'] > 935: e['y'] = 935
for sc in S:
    for e in sc['els']:
        if e.get('t') not in ('text', 'counter', 'cap'): continue
        w = text_w(e)
        lo, hi = (SAFE_X, 1920 - SAFE_X - w) if e['t'] == 'cap' else (SAFE_X + w / 2, 1920 - SAFE_X - w / 2)
        if isinstance(e['x'], list):
            for _, x in e['x']:
                if not lo - 1 <= x <= hi + 1: print(f"  margin WARNING {sc['id']}: {str(e.get('s', ''))[:30]!r} key x={x} outside {lo:.0f}..{hi:.0f}")
            continue
        x = min(max(e['x'], lo), max(lo, hi))
        if abs(x - e['x']) > 0.5:
            if os.environ.get('MARGINDBG'): print(f"  margin: {sc['id']} {str(e.get('s', e['t']))[:34]!r} x {e['x']} -> {x:.0f}")
            e['x'] = round(x)

ids = [s['id'] for s in S]
assert ids == [f'S{i:02d}' for i in range(1, 59)], ids
out = os.path.join(os.path.dirname(__file__), 'scenes.json')
json.dump(S, open(out, 'w'), indent=1)
print('wrote', len(S), 'scenes')
