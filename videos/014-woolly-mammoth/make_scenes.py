"""Writes scenes.json for video 014 (Could we bring back the woolly mammoth?).

Run: python3 videos/014-woolly-mammoth/make_scenes.py
Scenes follow screenplay.md (S01..S77). Times inside a scene are fractions;
W('word') lands an action on the narrator's word (estimated inside the
sentence from timing.json), c(sec) on a time in seconds after the words start.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
import scenekit as K
from scenekit import *

init(__file__)
PARA = {p['scene']: p for p in K.TIMING['paragraphs']}
MISSING = []


def words(sid):
    """w(word, n=1, end=False): seconds after the scene's words start at which `word` (n-th time) is spoken."""
    p = PARA[sid]

    def w(word, n=1, end=False):
        cnt = 0
        for s in p['sentences']:
            txt = s['text']; low = txt.lower(); i = -1
            while True:
                i = low.find(word.lower(), i + 1)
                if i < 0: break
                cnt += 1
                if cnt == n:
                    pos = i + len(word) if end else i
                    return round(s['start'] + (s['end'] - s['start']) * pos / max(1, len(txt)) - p['start'], 2)
        print(f'MISSING WORD {sid}: "{word}"'); MISSING.append((sid, word)); return 0.0
    return w


def cw(sid):
    """c(sec) and W(word, n=1, d=0, end=False) -> scene fractions."""
    c = cue(sid); w = words(sid)
    return c, (lambda word, n=1, d=0, end=False: c(w(word, n, end) + d))


def end_of(sid):
    """Seconds after the words start at which the scene's words end."""
    p = PARA[sid]; return round(p['end'] - p['start'], 2)


# ---------------------------------------------------------------- costumes (kept identical scene to scene, so nothing pops)
def MAM(f=1, g=1, tone=1, wig=0, tail=True):
    """Tess as the mammoth: fur poncho, tusks, small fur ears, short tail."""
    out = [{'t': 'x014_fur', 'at': 'body', 'f': f, 'tone': tone},
           {'t': 'x014_tusks', 'at': 'face', 'g': g},
           {'t': 'x014_mamears', 'at': 'head', 'g': g, 'wig': wig}]
    if tail: out.append({'t': 'x014_tail', 'at': 'back', 'behind': True, 'color': '#5A3A2A', 'scale': 0.55, 'dx': -10, 'dy': 40, 'g': g})
    return out


def ELE(flap=0, o=1, scale=1):
    return [{'t': 'x014_eleears', 'at': 'face', 'behind': True, 'flap': flap, 'o': o, 'scale': scale}]


def MOUSE(seed=0, shake=0.4):
    return [{'t': 'x014_mouse', 'at': 'head', 'behind': True, 'seed': seed, 'shake': shake}]


WOLF = [{'t': 'x014_wolfears', 'at': 'head'}, {'t': 'x014_tail', 'at': 'back', 'behind': True}]
COAT = [{'t': 'x014_coat', 'at': 'body'}, {'t': 'x014_goggles', 'at': 'head', 'dy': -14}]
FURHAT = [{'t': 'x014_furhat', 'at': 'head', 'dy': -6}]
HORNS = [{'t': 'x014_horns', 'at': 'head', 'dy': 10}]

# fixed stage positions
MH = 165             # mouse extras' height
FLOOR = 930          # feet line on the studio floor
SNOW_Y = 940         # snow ground line


def tess_m(x, y=FLOOR, h=340, expr='happy', **k):
    k.setdefault('wear', MAM())
    return ch('tess', x, y, h, expr, hat=False, **k)


def kiki_e(x, y=FLOOR, h=330, expr='happy', **k):
    k.setdefault('wear', ELE())
    return ch('kiki', x, y, h, expr, **k)


def reggie_c(x, y=FLOOR, h=350, expr='happy', **k):
    k.setdefault('wear', COAT)
    return ch('reggie', x, y, h, expr, hat=False, **k)


# own ident: sharing 'ground' with the cross-section made one swap into the other in a single frame (QA r3)
def snow(**k): return dict(t='x014_snow', x=960, y=SNOW_Y, w=2400, ident='snow', **k)


def lab(**k): return dict(t='x014_bench', x=960, y=760, w=1300, lamp=True, bx=-420, ident='bench', **k)


def cap(s, at=0.1, until=None):
    """Source caption, bottom left, below the name-tag line (y 990) so the two never overlap."""
    return dict(t='cap', s='Source: ' + s, x=60, y=1050, at=at, until=until if until is not None else min(1.0, at + 0.6))


def chip(s, x, y, at, color='paper', size=40, **k):
    return dict(t='chips', x=x, y=y, items=[s], colors=[color], size=size, at=at, enter='fade', **k)


def mam_sil(x, y, s=1.0, at=0, walk=0, **k):
    return dict(t='x014_animal', kind=k.pop('kind', 'mammoth'), x=x, y=y, s=s, walk=walk, color=k.pop('color', 'fur'), at=at, **k)


# =====================================================================================================
# 1. Hook
# =====================================================================================================

# S01: a lab bench, a nest box; three tiny mice (cast in mouse ears and golden wigs) climb out on "golden, woolly hair".
c, W = cw('S01')
g = W('golden')
scene('S01', [
    ch('ollie', [[c(0.6), 1060], [c(1.6), 1060]], [[c(0.6), 760], [c(1.6), 590]], MH, [[0, 'happy'], [g, 'excited']], at=c(0.6), wear=MOUSE(0), hat=False, ident='m1', entrance='none'),
    ch('kiki', [[c(1.0), 1060], [c(2.3), 800]], 760, MH, [[0, 'happy'], [g + 0.05, 'excited']], at=c(1.0), wear=MOUSE(1), ident='m2', entrance='none'),
    ch('bo', [[c(1.3), 1060], [c(2.6), 1330]], 760, MH, [[0, 'happy'], [g + 0.08, 'love']], at=c(1.3), wear=MOUSE(2), hat=False, ident='m3', entrance='none'),
    dict(t='x014_box', x=1060, y=760, w=300, h=170, label='MICE', ident='box', at=0),
    lab(at=0),
    tx('A Lab in Texas', 960, 130, 72, 'paper', at=c(0.4)),
    tx('Long, Golden, Woolly Hair', 960, 230, 56, 'lemon', at=g),
])

# S02: the mice stay; a DNA ladder grows above the bench; Reggie (lab coat) walks in, snips on "on purpose", three rungs change.
c, W = cw('S02')
snip = [W('on purpose'), W('on purpose', d=0.5), W('on purpose', d=1.0)]
back = c(end_of('S02') + 0.4)
scene('S02', [
    ch('ollie', [[0, 1060], [back - 0.04, 1060]], [[0, 590], [back - 0.04, 590], [back, 760]], MH, [[0, 'excited'], [W('changed'), 'amazed']], wear=MOUSE(0), hat=False, ident='m1'),
    ch('kiki', [[0, 800], [back - 0.08, 800], [back, 1060]], 760, MH, [[0, 'excited'], [W('changed'), 'happy']], wear=MOUSE(1), ident='m2'),
    ch('bo', [[0, 1330], [back - 0.08, 1330], [back, 1060]], 760, MH, [[0, 'love'], [W('changed'), 'happy']], wear=MOUSE(2), hat=False, ident='m3'),
    dict(t='x014_box', x=1060, y=760, w=300, h=170, label='MICE', ident='box'),
    lab(),
    dict(t='x014_dna', x=760, y=330, w=760, n=13, amp=60, at=W('DNA', d=-0.6), secs=1.4,
         flips=[[3, snip[0], 'flamingo'], [6, snip[1], 'flamingo'], [9, snip[2], 'flamingo']], sfx=[[W('DNA'), 'reveal', 3]]),
    dict(t='x014_scissors', x=[[W('Scientists'), 1260], [snip[0], 1000], [snip[1], 760], [snip[2], 520], [c(7.0), 520]], y=250, s=130, rot=200,
         snips=snip, at=W('Scientists'), until=c(7.2), enter='fade', sfx=[[snip[0], 'zap', 4]]),
    reggie_c(1650, FLOOR, 350, [[0, 'thinking'], [snip[0], 'excited'], [W('giant'), 'happy']], pose=[[0, None], [snip[0], 'point'], [c(5.0), None]], at=W('Scientists')),
    tx('Not by Chance', 760, 120, 72, 'paper', at=0, until=W('on purpose') - 0.01),
    tx('Changed on Purpose', 760, 120, 72, 'lemon', at=W('on purpose')),
    mam_sil(1420, 470, 0.75, at=W('giant'), opacity=0.55, enter='fade'),
    tx('Gone for Thousands of Years', 1420, 590, 36, 'paper', at=W('thousands')),
])

# S03: the bench becomes a moonlit hill; three "dire wolves" (cast in wolf ears) trot in; Stella peeks over the hill on "Not everyone agrees".
c, W = cw('S03')
dw = W('dire wolf')
na = W('Not everyone')
scene('S03', [
    ch('stella', 1500, [[na - 0.06, 1240], [na + 0.04, 900]], 300, [[0, 'confused']], at=na - 0.06, entrance='none', sfx=[[na, 'appear', 3]]),
    dict(t='x014_hill', x=960, y=800, mx=560, my=-480, ident='hill', at=0),
    tx('The Same Company Says...', 760, 140, 70, 'paper', at=0, until=dw - 0.02),
    *[ch(who, [[W('brought back') - 0.03 * i, -160], [dw + 0.02 - 0.03 * i, x]], 770, 190, [[0, 'happy'], [na + 0.05, 'proud']], at=W('brought back') - 0.03 * i,
         wear=WOLF, hat=False, ident=f'w{i + 1}') for i, (who, x) in enumerate([('bo', 640), ('ollie', 470), ('kiki', 300)])],
    tx('A "Dire Wolf"?', 760, 140, 76, 'lemon', at=dw),
    tx('Gone for 10,000+ Years', 760, 240, 44, 'paper', at=W('ten thousand')),
    tx('Not Everyone Agrees', 1500, 520, 50, 'lemon', at=na + 0.03),
])

# S04: the hill becomes a snowy plain; Tess walks in as the mammoth; a value counter climbs; Bo (Ben Lamm) walks in proud.
c, W = cw('S04')
inv = W('Investors')
scene('S04', [
    snow(at=0),
    tx('Its Biggest Goal', 960, 130, 72, 'paper', at=0, until=inv - 0.02),
    tess_m(1250, SNOW_Y, 360, [[0, 'happy'], [W('tiny ears'), 'proud']], at=W('thick fur')),
    tx('Thick Fur, Tiny Ears', 1250, 470, 48, 'lemon', at=W('thick fur', d=0.6), until=inv),
    tx('The Core Traits of a Woolly Mammoth', 960, 240, 46, 'paper', at=W('core traits'), until=inv - 0.02),
    counter(0, 10_000_000_000, 720, 170, prefix='$', suffix='+', size=96, at=inv, secs=2.4, color='lemon'),
    tx('Company Value (Investors)', 720, 270, 40, 'paper', at=inv + 0.02),
    ch('bo', 560, SNOW_Y, 330, [[0, 'happy'], [W('ten billion'), 'excited']], at=inv + 0.02),
    name_tag('Ben Lamm · Colossal CEO', 560, 990, at=inv + 0.06),
    cap('TechCrunch (Jan 2025); TIME (Aug 2026)', W('ten billion')),
])

# S05: a tear-off calendar "2028"; on "pushed back" the page flips to "2030s?"; Ollie walks in and shrugs.
c, W = cw('S05')
pb = W('pushed back')
scene('S05', [
    snow(),
    dict(t='flip', x=880, y=420, s=300, head='First Calf Target', color='flamingo', pages=[[0, '2028'], [pb + 0.03, '2030s?']], at=0, sfx=[[pb + 0.03, 'card', 4]]),
    tess_m(1250, SNOW_Y, 360, [[0, 'proud'], [pb, 'worried']]),
    ch('ollie', 460, SNOW_Y, 320, [[0, 'happy'], [W('reason'), 'confused']], at=W('reason')),
    tx('How Hard Is This, Really?', 880, 130, 64, 'paper', at=W('how hard')),
])

# S06: the big question builds over Ollie and Tess; two chips: stranger than yes, more interesting than no.
c, W = cw('S06')
scene('S06', [
    snow(),
    tx('Could We Really Bring Back\nthe Woolly Mammoth?', 960, 190, 78, 'paper', at=0),
    ch('ollie', 720, SNOW_Y, 320, [[0, 'thinking'], [W('honest'), 'amazed']], look=[0.6, -0.5]),
    tess_m(1250, SNOW_Y, 360, [[0, 'worried'], [W('stranger'), 'happy']]),
    chip('Stranger Than Yes', 560, 470, W('stranger'), 'lemon', 44),
    chip('More Interesting Than No', 1360, 470, W('more interesting'), 'aqua', 44),
])

# =====================================================================================================
# 2. Meet the Mammoth
# =====================================================================================================

# S07: Tess plays the mammoth; behind her the real size appears: a big faceless mammoth silhouette with a height mark.
c, W = cw('S07')
ro = W('real one')
scene('S07', [
    snow(at=0),
    tess_m(1330, SNOW_Y, 360, [[0, 'happy'], [W('playing'), 'proud'], [ro, 'amazed']], pose=[[0, 'wave'], [c(2.2), None]]),
    tx('Tess, Playing a Woolly Mammoth', 1330, 470, 44, 'lemon', at=W('Today'), until=ro),
    mam_sil(700, SNOW_Y - 2.4 * 80, [[ro, 1.2], [ro + 0.06, 2.4]], at=ro, opacity=[[ro, 0], [ro + 0.06, 0.9]], enter='fade', sfx=[[ro, 'big', 3]]),
    dict(t='line', x=330, y=SNOW_Y, dx=0, dy=-460, color='lemon', w=8, secs=1.0, at=W('Three to')),
    tx('3 to 3.5 m\nat the Shoulder', 330, 380, 44, 'lemon', at=W('Three to', d=0.4)),
    tx('4 to 6 Tonnes', 700, 260, 60, 'paper', at=W('four to six')),
    tx('About the Size of an Elephant', 960, 120, 64, 'paper', at=W('size of'), until=W('four to six') - 0.02),
    cap('Natural History Museum, London', W('Three to')),
])

# S08: Kiki walks in as an Asian elephant; a family line links her and Tess on "closest living relative".
c, W = cw('S08')
cl = W('closest')
scene('S08', [
    snow(),
    kiki_e(640, SNOW_Y, 340, [[0, 'happy'], [cl, 'love']], pose=[[0, None], [W('Kiki', d=0.3), 'wave'], [c(3.2), None]], at=W('Kiki')),
    tess_m(1280, SNOW_Y, 360, [[0, 'amazed'], [W('Kiki'), 'happy'], [W('different world'), 'thinking']]),
    dict(t='line', x=640, y=520, dx=0, dy=-120, color='lemon', w=6, secs=0.5, at=cl),
    dict(t='line', x=640, y=400, dx=640, dy=0, color='lemon', w=6, secs=0.8, at=cl + 0.03),
    dict(t='line', x=1280, y=400, dx=0, dy=120, color='lemon', w=6, secs=0.5, at=cl + 0.07),
    tx('Closest Living Relative', 960, 340, 48, 'lemon', at=cl + 0.05),
    tx('Asian Elephant', 640, 1000, 40, 'paper', at=W('Asian')),
    tx('Built for a Different World', 960, 130, 64, 'paper', at=W('different world')),
])

# S09: the ears. Kiki flaps her big ears; Tess wiggles her tiny ones; heat leaves Kiki's ears, none from Tess's.
c, W = cw('S09')
kb = W("Kiki's are big"); tt = W("Tess's are tiny"); lh = W('loses heat')
scene('S09', [
    snow(),
    kiki_e(640, SNOW_Y, 340, [[0, 'happy'], [kb, 'proud'], [lh + 0.02, 'worried']], wear=ELE(flap=[[kb, 0], [kb + 0.02, 1], [kb + 0.14, 1], [kb + 0.17, 0]]),
           motion=[[0, 'idle'], [lh + 0.02, 'shake'], [lh + 0.16, 'idle']]),
    tess_m(1280, SNOW_Y, 360, [[0, 'thinking'], [tt, 'proud'], [W('small and close'), 'happy']],
           wear=MAM(wig=[[tt, 0], [tt + 0.02, 1], [tt + 0.12, 1], [tt + 0.15, 0]])),
    tx('Big Ears', 640, 420, 48, 'paper', at=kb),
    tx('Tiny Ears', 1280, 420, 48, 'lemon', at=tt),
    tx('Short Tail', 1530, 780, 40, 'lemon', at=W('tail')),
    dict(t='x014_heat', x=470, y=560, k=[[lh, 0], [lh + 0.05, 1]], at=lh),
    dict(t='x014_heat', x=810, y=560, k=[[lh, 0], [lh + 0.05, 1]], at=lh),
    tx('Anything That Sticks Out Loses Heat', 960, 130, 60, 'paper', at=W('anything')),
])

# S10: the coat. A light brown sample darkens to chocolate on "chocolate brown".
c, W = cw('S10')
cb = W('chocolate')
scene('S10', [
    snow(),
    kiki_e(560, SNOW_Y, 330, [[0, 'worried'], [W('coat'), 'amazed']]),
    tess_m(1180, SNOW_Y, 380, [[0, 'happy'], [W('shaggy'), 'proud']], wear=MAM(tone=[[0, 0], [cb, 0], [cb + 0.15, 1]])),
    tx('Thick and Shaggy', 1180, 440, 52, 'paper', at=W('Thick')),
    tx('Deep Chocolate Brown', 960, 130, 72, 'lemon', at=cb),
    cap('Natural History Museum, London', W('Scientists')),
])

# S11: two tubes with oxygen dots; in the cold the elephant tube slows down while the mammoth tube keeps flowing.
c, W = cw('S11')
ic = W('in the cold')
scene('S11', [
    dict(t='x014_tubes', x=860, y=500, slow=[[ic, 0], [ic + 0.12, 1]], at=0, ident='tubes'),
    tx('Even the Blood Was Different', 960, 130, 64, 'paper', at=0, until=W('hemoglobin')),
    tx('Hemoglobin: Carries Oxygen', 960, 130, 64, 'lemon', at=W('hemoglobin')),
    dict(t='x014_snow', x=960, y=1180, w=2400, flakes=30, at=ic, enter='fade'),
    reggie_c(1650, FLOOR, 350, [[0, 'happy'], [ic, 'excited']], pose=[[0, None], [ic, 'point'], [c(9.5), None]], at=W('Scientists')),
    tx('Works in the Cold', 860, 760, 44, 'aqua', at=ic + 0.05),
    cap('Campbell et al. 2010, Nature Genetics', W('rebuilt')),
])

# S12: a map of the north: the pale cold grassland shrinks as forest spreads; mammoth silhouettes walk and thin out.
c, W = cw('S12')
ie = W('Ice Age ended'); fs = W('Forests'); gs = W('grasslands shrank'); gone = W('gone')
herd = [(-260, 0.0), (-60, 0.03), (150, 0.06), (-640, 0.02)]
scene('S12', [
    dict(t='x014_map', x=960, y=560, view='north', steppe=[[ie, 1], [gs + 0.04, 0.25]], forest=[[fs, 0], [gs + 0.04, 1]], at=0, ident='map'),
    *[dict(t='x014_animal', kind='mammoth', color='fur', s=0.32, y=410, seed=i * 2.1, walk=[[0, 1], [gone, 1], [gone + 0.05, 0]],
           x=[[0, 960 + x0], [gone, 960 + x0 + 230]],
           opacity=[[0, 0.95], [gs + d, 0.95], [gs + 0.08 + d, 0.0 if i % 2 else 0.7], [gone - 0.04, 0.0 if i % 2 else 0.7], [gone + 0.06, 0]],
           at=0, ident=f'herd{i}') for i, (x0, d) in enumerate(herd)],
    tx('Cold Grassland', 1180, 300, 36, 'lemon', at=W('cold grasslands'), until=gs),
    tx('Ice Age Ends', 960, 110, 64, 'paper', at=ie),
    tx('Gone From the Mainland: About 10,500 Years Ago', 960, 960, 48, 'lemon', at=gone),
    cap('Natural History Museum, London', gone),
])

# S13: who killed them? A balance: Climate vs Hunting; it tips toward Climate on "main cause".
c, W = cw('S13')
mc = W('main cause')
scene('S13', [
    tx('Who Killed Them?', 960, 120, 76, 'paper', at=0),
    dict(t='x014_balance', x=960, y=320, left='Climate', right='Hunting?', lc='aqua', rc='flamingo',
         tilt=[[0, 0], [W('hunt'), 8], [W('hunt', d=1.2), 8], [mc, -14]], at=0, sfx=[[mc, 'move', 3]]),
    ch('stella', 300, FLOOR, 320, [[0, 'thinking'], [mc, 'proud']], pose=[[0, 'chin'], [mc, None]], at=W('Scientists')),
    ch('reggie', 1620, FLOOR, 350, [[0, 'confused'], [W('Humans'), 'worried']], hat=False, wear=COAT, at=W('Scientists')),
    tx('Humans Possibly Added Pressure', 960, 860, 42, 'paper', at=W('possibly')),
    cap('Natural History Museum, London', mc),
])

# S14: the Arctic map; a pin on Wrangel Island; three small mammoths stay there, then fade one by one.
c, W = cw('S14')
sv = W('survived'); wr = W('Wrangel'); last = W('last of them')
scene('S14', [
    dict(t='x014_map', x=960, y=520, view='arctic', pin=[[wr, 0], [wr + 0.06, 1]], at=0, ident='map'),
    *[mam_sil(1205 + 34 * i, 382, 0.16, at=sv + 0.02 * i, enter='fade', flip=i == 1,
              opacity=[[sv + 0.02 * i, 0], [sv + 0.02 * i + 0.04, 1], [last + 0.04 * i, 1], [last + 0.04 * i + 0.08, 0]]) for i in range(3)],
    tx('A Small Group Survived', 960, 110, 64, 'paper', at=sv),
    tx('Another 6,000 Years', 1230, 480, 44, 'lemon', at=W('six thousand')),
    tx('The Last Ones: About 4,000 Years Ago', 960, 930, 44, 'paper', at=last),
    cap('Stockholm University (2024); Natural History Museum, London', W('six thousand')),
])

# S15: two tracks on a BC timeline: the last mammoths on Wrangel and the Great Pyramid; the overlap glows; Ollie jumps back.
c, W = cw('S15')
gp = W('Great Pyramid'); al = W('still woolly')
scene('S15', [
    dict(t='x014_bctime', x=850, y=700, w=1300, **{'from': -3500}, to=-1500,
         tracks=[{'label': 'Last Mammoths on Wrangel', 'from': -3500, 'to': -2000, 'color': 'tangerine', 'at': 0.0},
                 {'label': 'Great Pyramid Built', 'from': -2600, 'to': -2500, 'color': 'lemon', 'at': gp}],
         glow=[[al, 0], [al + 0.08, 1]], gx0=-2600, gx1=-2500, at=0),
    dict(t='x014_pyramid', x=818, y=405, s=110, at=gp + 0.02, ident='pyr'),
    ch('ollie', [[0, 1740], [al, 1740], [al + 0.08, 1800]], FLOOR, 320, [[0, 'thinking'], [al, 'shocked']], at=W('That means')),
    tx('Mammoths Were Alive', 960, 120, 64, 'lemon', at=al),
    cap('World History Encyclopedia; Stockholm University (2024)', gp),
])

# S16: Ollie walks to centre; Earth's history as a long bar, the mammoths' end a sliver from today; "why can't we just make one?"
c, W = cw('S16')
jm = W('just missed'); fz = W('frozen mammoths'); dn = W('their DNA'); wq = W("why can't")
scene('S16', [
    dict(t='bar', x=310, y=300, w=1300, h=44, f=[[W("Earth's clock"), 0], [W("Earth's clock", d=1.4), 1]], color='aqua', label="Earth's History", at=0),
    dict(t='line', x=1600, y=260, dx=0, dy=80, color='lemon', w=6, secs=0.3, at=jm),
    tx('Last Mammoths, Then Us', 1360, 200, 40, 'lemon', at=jm),
    tx('Not Impossibly Ancient', 960, 120, 64, 'paper', at=0, until=jm - 0.02),
    ch('ollie', 960, FLOOR, 330, [[0, 'shocked'], [W('only just'), 'amazed'], [wq, 'thinking']], pose=[[0, None], [wq, 'chin']]),
    chip('Frozen Mammoths', 520, 520, fz, 'aqua', 44),
    chip('Their DNA', 1400, 520, dn, 'aqua', 44),
    tx('?', 960, 470, 160, 'lemon', at=wq + 0.03, enter='stamp'),
])

# =====================================================================================================
# 3. Why We Can't Just Clone One
# =====================================================================================================

# S17: a screen shows the film idea: DNA drops into an egg, out comes an animal; a "Myth" stamp; Ollie and Bo watch.
c, W = cw('S17')
eg = W('egg'); oc = W('out comes'); my = W('myth')
scene('S17', [
    dict(t='x014_screen', x=960, y=440, at=0, ident='screen'),
    dict(t='x014_dna', x=[[W('ancient'), 760], [eg, 760], [eg + 0.05, 1120]], y=[[0, 330], [eg, 330], [eg + 0.05, 440]], w=260, n=8, amp=28, secs=0.8,
         at=W('ancient'), opacity=[[eg + 0.04, 1], [eg + 0.07, 0]]),
    dict(t='x014_egg', x=1120, y=440, r=90, at=W('put it'), opacity=[[oc, 1], [oc + 0.05, 0]]),
    mam_sil(1120, 470, [[oc, 0.4], [oc + 0.06, 0.7]], at=oc, enter='fade', opacity=[[oc, 0], [oc + 0.06, 1]]),
    tx('In the Films', 960, 230, 48, 'paper', at=W('films')),
    stamp('Myth', 960, 440, my, 'red', 150),
    ch('ollie', 240, 980, 300, [[0, 'thinking'], [oc, 'amazed'], [my, 'confused']]),
    ch('bo', 1680, 980, 300, [[0, 'happy'], [oc, 'excited'], [my, 'confused']], at=W('films')),
    tx("Here's What Really Happens", 960, 790, 48, 'lemon', at=W("Here's what")),
])

# S18: the frozen ground with a faceless frozen calf in ice; labels skin, hair, muscle arrive on the words.
c, W = cw('S18')
scene('S18', [
    dict(t='x014_ground', x=960, y=480, w=1700, snow=0.7, cold=1, at=0, ident='ground'),
    dict(t='rect', x=960, y=660, w=520, h=260, rx=40, fill='cobalt', o=0.35, at=W('Some come'), enter='fade'),
    mam_sil(960, 690, 0.9, kind='calf', color='ice', at=W('Some come'), enter='fade'),
    tx('Siberian Permafrost', 960, 120, 70, 'paper', at=W('permafrost')),
    chip('Skin', 560, 300, W('skin'), 'lemon', 44),
    chip('Hair', 960, 300, W('hair'), 'lemon', 44),
    chip('Even Muscle', 1360, 300, W('muscle'), 'lemon', 44),
])

# S19: Yuka -> nucleus -> mouse egg. Reggie (lab coat, team tag) points the path; a nucleus travels into the egg.
c, W = cw('S19')
nu = W('nuclei'); yk = W('Yuka'); me = W('mouse eggs')
scene('S19', [
    tx('2019, Japan', 960, 120, 72, 'paper', at=0),
    mam_sil(380, 560, 0.9, kind='calf', color='ice', at=0, ident='calf'),
    tx('Yuka: 28,000 Years Old', 380, 720, 44, 'lemon', at=yk),
    dict(t='circle', x=[[nu, 380], [me, 380], [me + 0.1, 1400]], y=[[nu, 470], [me, 470], [me + 0.1, 500]], r=26, fill='grape', stroke='paper', w=4, at=nu, sfx=[[me, 'move', 3]]),
    tx('Cell Nucleus: Holds the DNA', 800, 340, 40, 'paper', at=W('the part')),
    dict(t='arrow', x=560, y=500, dx=640, dy=0, color='paper', w=8, at=W('put them')),
    dict(t='x014_egg', x=1400, y=500, r=130, label='Mouse Egg', at=W('put them'), ident='egg'),
    reggie_c(1100, FLOOR, 330, [[0, 'thinking'], [me, 'happy']], pose=[[0, None], [nu, 'point'], [c(9.0), None]], at=W('a team')),
    name_tag('Kindai University Team', 1100, 990, at=W('a team', d=0.4)),
    cap('Yamagata et al. 2019, Scientific Reports', W('a team')),
])

# S20: egg close-up: sparks on "signs of life"; a spindle grows on "structures".
c, W = cw('S20')
sl = W('signs of life'); st_ = W('structures')
scene('S20', [
    dict(t='x014_egg', x=800, y=520, r=[[0, 130], [0.06, 260]], spark=[[sl, 0], [sl + 0.08, 1]], spindle=[[st_, 0], [st_ + 0.15, 1]], at=0, ident='egg'),
    tx('Something Did Happen', 960, 120, 70, 'lemon', at=0),
    tx('Signs of Life', 800, 880, 48, 'lemon', at=sl),
    reggie_c(1560, FLOOR, 340, [[0, 'thinking'], [sl, 'excited'], [st_, 'amazed']]),
])

# S21: "cell divisions: 0"; the spindle fades on "Not once"; Reggie is sad; the team's verdict.
c, W = cw('S21')
no = W('none'); nt = W('Not once')
scene('S21', [
    dict(t='x014_egg', x=800, y=520, r=260, spark=[[0, 1], [no, 0.6], [nt, 0]], spindle=[[0, 1], [nt, 1], [nt + 0.15, 0]], dim=[[nt, 0], [nt + 0.15, 0.6]], at=0, ident='egg'),
    tx('Cell Divisions: 0', 800, 880, 56, 'red', at=no),
    tx('DNA Too Damaged', 960, 120, 70, 'paper', at=W('too damaged')),
    stamp('In Practice, Impossible', 1300, 330, W('in practice'), 'red', 56),
    reggie_c(1560, FLOOR, 340, [[0, 'amazed'], [no, 'worried'], [nt, 'sad']]),
    cap('Yamagata et al. 2019', W('The team')),
])

# S22: a book tears into strips, then confetti that drifts down; Ollie catches some, confused.
c, W = cw('S22')
tr = W('torn'); cf = W('confetti')
scene('S22', [
    dict(t='x014_book', x=760, y=470, tear=[[tr, 0], [tr + 0.12, 1]], conf=[[cf, 0], [cf + 0.2, 1]], at=0, sfx=[[tr, 'stretch', 3], [cf, 'reveal', 3]]),
    tx('DNA Breaks Apart', 960, 120, 70, 'paper', at=W('break apart')),
    tx('Thousands of Years Later...', 760, 820, 44, 'paper', at=W('After thousands')),
    tx('Confetti', 760, 900, 64, 'lemon', at=cf),
    ch('ollie', 1450, FLOOR, 320, [[0, 'happy'], [tr, 'worried'], [cf, 'confused']], pose=[[0, None], [cf, 'armsUp'], [1, 'armsUp']], at=W('When an animal')),
])

# S23: confetti gathers into a tooth; a counter climbs to a million years.
c, W = cw('S23')
mi = W('a million')
scene('S23', [
    dict(t='x014_tooth', x=620, y=500, s=260, at=0),
    tx('Reading Confetti', 960, 120, 70, 'paper', at=0),
    counter(0, 1_000_000, 1250, 440, suffix='+', size=100, at=mi - 0.04, secs=2.0),
    tx('Years Old', 1250, 540, 52, 'paper', at=mi + 0.03),
    tx('Oldest DNA Ever Read (2021)', 1250, 660, 46, 'lemon', at=W('oldest')),
    ch('ollie', 1650, FLOOR, 300, [[0, 'confused'], [mi, 'amazed']]),
    cap('van der Valk et al. 2021, Nature', mi),
])

# S24: a piece of skin turns to glass; the outline of 28 chromosome pairs draws in.
c, W = cw('S24')
gl = W('kind of glass'); tw = W('twenty-eight pairs'); ou = W('outline')
scene('S24', [
    dict(t='x014_chromo', x=780, y=520, glass=[[0, 0], [gl, 0], [gl + 0.06, 1]], n=[[ou, 0], [tw + 0.03, 28]], at=0),
    chip('2024: Something Nobody Expected', 780, 860, 0.0, 'paper', 40, until=W('fifty-two')),
    tx('Mammoth Skin', 780, 250, 44, 'paper', at=W('A piece'), until=gl),
    tx('About 52,000 Years Old', 960, 120, 64, 'paper', at=W('fifty-two'), until=gl),
    tx('Freeze-Dried Into "Glass"', 960, 120, 64, 'lemon', at=gl),
    tx('All 28 Pairs', 780, 860, 56, 'lemon', at=tw),
    reggie_c(1560, FLOOR, 340, [[0, 'happy'], [W('nobody expected'), 'amazed'], [tw, 'excited']], at=W('another team')),
    cap('Sandoval-Velasco et al. 2024, Cell', gl),
])

# S25: an instruction book with a mammoth on its cover, an arrow to an egg, a soft red cross: reading is not the same as having a copy.
c, W = cw('S25')
ns = W('not the same')
scene('S25', [
    dict(t='x014_book', x=480, y=480, cover=True, at=0),
    tx("The Mammoth's Instruction Book", 480, 200, 44, 'paper', at=0),
    dict(t='arrow', x=700, y=480, dx=480, dy=0, color='paper', w=8, at=W('living copy', d=-0.6)),
    dict(t='x014_egg', x=1360, y=480, r=120, at=W('egg', d=-0.6), ident='egg'),
    dict(t='x014_cross', x=940, y=480, s=60, k=[[ns, 0], [ns + 0.08, 1]], at=ns),
    tx('Reading ≠ Having a Living Copy', 960, 800, 50, 'lemon', at=ns),
    ch('ollie', 1720, FLOOR, 300, [[0, 'thinking'], [ns, 'sad']]),
])

# S26: the Pyrenees; Tess (ibex horns, no mammoth costume) walks in; she lowers her head on "falling branch"; Reggie sets down a vial.
c, W = cw('S26')
fb = W('falling branch'); sk = W('skin cells')
scene('S26', [
    dict(t='x014_map', x=960, y=500, view='pyrenees', at=0, ident='map'),
    tx('Even When Cloning Works...', 960, 110, 60, 'paper', at=0, until=W('In the year')),
    tx('2000: The Last Pyrenean Ibex', 960, 110, 60, 'lemon', at=W('In the year')),
    ch('tess', 420, FLOOR, 320, [[0, 'happy'], [fb, 'sad']], hat=False, wear=HORNS, at=W('Pyrenean ibex'), look=[0, 0.4]),
    tx('A Wild Goat From Spain', 760, 860, 40, 'paper', at=W('wild goat')),
    reggie_c(1560, FLOOR, 340, [[0, 'sad'], [sk, 'thinking']], at=W('Scientists had')),
    dict(t='x014_vial', x=1360, y=880, label='Skin Cells', at=sk, ident='vial'),
    cap('Folch et al. 2009, Theriogenology', fb),
])

# S27: 2000 -> 2003: a baby ibex peeks out of a basket on "was born"; on "died" it sinks back down slowly. Gentle, no fall.
c, W = cw('S27')
bn = W('was born'); dd = W('then died')
scene('S27', [
    chip('2000', 760, 160, 0.0, 'paper', 44), chip('2003', 1160, 160, W('In 2003'), 'lemon', 44),
    dict(t='x014_vial', x=1360, y=880, label='Skin Cells', ident='vial'),
    ch('tess', 1000, [[bn - 0.04, 1000], [bn + 0.06, 830], [dd, 830], [dd + 0.16, 1000]], 150, [[0, 'happy'], [dd, 'sad']], hat=False, wear=HORNS,
       at=bn - 0.04, ident='baby', entrance='none'),
    dict(t='x014_basket', x=1000, y=900, at=W('they used')),
    ch('tess', 420, FLOOR, 320, [[0, 'sad'], [bn, 'amazed'], [dd, 'sad']], hat=False, wear=HORNS),
    reggie_c(1640, FLOOR, 340, [[0, 'thinking'], [bn, 'happy'], [dd, 'sad']]),
    tx('A Clone Was Born', 960, 300, 56, 'lemon', at=bn, until=W('lived for') - 0.01),
    tx('It Lived a Few Minutes', 960, 300, 56, 'paper', at=W('lived for') + 0.03),
    tx('Its Lungs Had Not Formed Properly', 960, 1010, 40, 'paper', at=W('lungs')),
])

# S28: "Extinct twice". Ollie and Stella walk in and look at each other; Ollie shrugs on the question.
c, W = cw('S28')
et = W('extinct twice'); ad = W('actually doing')
scene('S28', [
    tx('The Only Extinct Animal Ever Cloned', 960, 160, 60, 'paper', at=0),
    stamp('Extinct Twice', 960, 400, et, 'red', 110),
    mam_sil(960, 560, 1.4, kind='ibex', color='furl', at=0, until=et - 0.01, opacity=0.8),
    tx('The Clone, 2003', 960, 690, 40, 'paper', at=W('only extinct'), until=et - 0.01),
    ch('ollie', 640, FLOOR, 320, [[0, 'sad'], [ad, 'confused']], look=[0.8, 0], at=W('only extinct')),
    ch('stella', 1280, FLOOR, 320, [[0, 'sad'], [ad, 'thinking']], look=[-0.8, 0], at=W('went extinct')),
    tx('So What Are They Doing?', 960, 640, 56, 'lemon', at=ad),
])

# =====================================================================================================
# 4. The Trick: Rewrite an Elephant
# =====================================================================================================

# S29: Kiki (elephant) stands on a small stage; Reggie lifts a giant pencil and rubs on "change it".
c, W = cw('S29')
chg = W('change it')
scene('S29', [
    dict(t='rect', x=760, y=FLOOR + 20, w=520, h=40, rx=16, fill='cobalt', at=0, ident='stage'),
    tx('Not From Nothing', 960, 120, 70, 'paper', at=0, until=W('start with')),
    tx('Start With Something Alive', 960, 120, 70, 'lemon', at=W('start with')),
    kiki_e(760, FLOOR, 340, [[0, 'happy'], [chg, 'confused']], at=W('something alive')),
    dict(t='x014_pencil', x=1250, y=560, rot=[[0, -20], [chg, -20], [chg + 0.1, -60]], rub=[[chg + 0.08, 0], [chg + 0.1, 1], [chg + 0.3, 1], [chg + 0.33, 0]],
         at=W('change it', d=-1.0), enter='fade'),
    reggie_c(1560, FLOOR, 350, [[0, 'happy'], [chg, 'excited']], pose=[[0, None], [chg, 'armsUp'], [chg + 0.3, None]], at=W('start with')),
])

# S30: a grid of 1,000 squares; on "ninety-nine point six percent" all but 4 turn aqua, 4 stay flamingo.
c, W = cw('S30')
nn = W('ninety-nine')
scene('S30', [
    dict(t='x014_grid', x=960, y=480, n=1000, cols=50, cell=14, gap=4, secs=1.6, hi=[[0, 1000], [nn, 1000], [nn + 0.2, 4]], color='aqua', hiColor='flamingo', at=0, ident='grid'),
    tx('Mammoth vs Asian Elephant DNA', 960, 120, 60, 'paper', at=0),
    counter(95, 99.6, 960, 800, suffix='% the Same', dec=1, size=84, at=nn, secs=1.8, color='aqua'),
    kiki_e(260, FLOOR, 300, [[0, 'happy'], [nn, 'amazed']]),
    tess_m(1660, FLOOR, 320, [[0, 'happy'], [nn, 'amazed']], at=0.02),
])

# S31: zoom into one flamingo square: thousands of tiny dots; on "the few that matter" four light up (hair, fat, ear, snow).
c, W = cw('S31')
fm = W('the few')
scene('S31', [
    dict(t='x014_dots', x=960, y=520, w=560, lit=[[fm, 0], [W('ready for the cold', end=True), 1]], at=0),
    tx('0.4% = Millions of Tiny Differences', 960, 120, 60, 'paper', at=W('millions')),
    tx('Find the Few That Matter', 960, 900, 56, 'lemon', at=fm),
    kiki_e(260, FLOOR, 300, [[0, 'amazed'], [W('huge'), 'thinking']]),
    tess_m(1660, FLOOR, 320, [[0, 'amazed'], [W('hairy'), 'proud']]),
])

# S32: "Colossal Biosciences, 2021"; Bo (Ben Lamm) walks in from the right, Reggie (George Church) from the left.
c, W = cw('S32')
bl = W('Ben Lamm'); gc = W('George Church')
scene('S32', [
    tx('Colossal Biosciences', 960, 160, 84, 'lemon', at=0),
    dict(t='x014_card', x=960, y=520, w=640, h=220, head='A De-Extinction Company', body='Started in 2021', color='lemon', at=0),
    ch('bo', 420, FLOOR, 340, [[0, 'happy'], [gc, 'proud']], at=bl),
    name_tag('Ben Lamm · Entrepreneur', 420, 990, at=bl + 0.04),
    reggie_c(1500, FLOOR, 350, [[0, 'happy']], at=gc),
    name_tag('George Church · Harvard Geneticist', 1500, 990, at=gc + 0.04),
])

# S33: the five-step recipe; Reggie puts on a chef's hat; two DNA ladders slide side by side and the different rungs glow; an "AI" chip.
c, W = cw('S33')
ck = W('cooking show'); s1 = W('Step one'); md = W('Put mammoth')
STEPS = dict(t='x014_steps', x=960, y=210, items=['Compare', 'Cells', 'Edit', 'Embryo', 'Pregnancy'], ident='steps')
scene('S33', [
    dict(STEPS, active=[[0, 0], [s1, 0], [s1 + 0.04, 1]], at=0),
    dict(t='x014_dna', x=[[md, 400], [md + 0.08, 820]], y=470, w=640, n=11, amp=40, colors=['tangerine'], glow=[2, 5, 8], at=md, label='Mammoth', secs=1.0),
    dict(t='x014_dna', x=[[md, 1400], [md + 0.08, 820]], y=680, w=640, n=11, amp=40, colors=['paper'], glow=[2, 5, 8], at=md + 0.02, label='Elephant', secs=1.0),
    chip('AI Helps Sort', 820, 880, W('artificial'), 'aqua', 40),
    tx('Every Step Takes Years', 960, 330, 44, 'paper', at=W('every step'), until=md - 0.01),
    reggie_c(1640, FLOOR, 350, [[0, 'happy'], [ck, 'excited'], [md, 'thinking']], wear=COAT[:1] + [{'t': 'x014_chef', 'at': 'head', 'dy': -10, 'g': [[ck, 0], [ck + 0.04, 1]]}]),
    ch('bo', 220, FLOOR, 300, [[0, 'proud']], at=0.0),
])

# S34: step 2 lights; a glowing cell splits into heart, skin, hair, bone and blood on "grow into anything"; "2024: first elephant iPS cells".
c, W = cw('S34')
ga = W('grow into')
scene('S34', [
    dict(STEPS, active=[[0, 1], [W('Step two'), 1], [W('Step two', d=0.6), 2]]),
    dict(t='x014_cells', x=820, y=580, split=[[ga, 0], [ga + 0.1, 1]], at=0),
    tx('Cells That Can Become Anything', 820, 360, 44, 'paper', at=W('need cells')),
    chip('2024: First Elephant iPS Cells', 820, 900, W('In 2024'), 'lemon', 40),
    reggie_c(1640, FLOOR, 350, [[0, 'thinking'], [ga, 'amazed'], [W('In 2024'), 'proud']], wear=COAT[:1] + [{'t': 'x014_chef', 'at': 'head', 'dy': -10}]),
    ch('stella', 220, FLOOR, 300, [[0, 'thinking'], [W('notoriously'), 'confused']], at=W('Other scientists')),
    tx('"Notoriously Difficult"', 360, 520, 44, 'flamingo', at=W('notoriously')),
    cap('NPR, March 2024', W('In 2024')),
])

# S35: step 3: scissors snip rungs and they change colour, letter by letter.
c, W = cw('S35')
ts = W('tiny scissors'); lb = W('letter by letter')
sn = [ts + 0.02, lb, lb + 0.05, lb + 0.1, lb + 0.15]
scene('S35', [
    dict(STEPS, active=[[0, 2], [W('Step three'), 2], [W('Step three', d=0.6), 3]]),
    dict(t='x014_dna', x=860, y=560, w=1000, n=15, amp=70, colors=['paper', 'grid', 'cobalt'], flips=[[2 + 3 * i, a, 'tangerine'] for i, a in enumerate(sn)], at=0),
    dict(t='x014_scissors', x=[[ts - 0.04, 400]] + [[a, 400 + (2 + 3 * i) * 1000 / 14 - 70] for i, a in enumerate(sn)], y=420, s=120, rot=90,
         snips=sn, at=ts - 0.04, enter='fade', label='CRISPR', sfx=[[sn[0], 'zap', 4]]),
    tx('Elephant → Mammoth Version', 860, 800, 48, 'lemon', at=W('match')),
    reggie_c(1660, FLOOR, 350, [[0, 'thinking'], [ts, 'happy']], wear=COAT[:1] + [{'t': 'x014_chef', 'at': 'head', 'dy': -10}]),
])

# S36: step 4: a small ball of cells grows on "embryo".
c, W = cw('S36')
em = W('embryo')
scene('S36', [
    dict(STEPS, active=[[0, 3], [W('Step four'), 3], [W('Step four', d=0.6), 4]]),
    dict(t='x014_cells', x=860, y=580, ball=[[0, 0.01], [em, 0.01], [em + 0.25, 1]], at=W('turn those')),
    tx('Embryo: The First Tiny Stage of a Baby', 860, 860, 48, 'paper', at=em),
    reggie_c(1660, FLOOR, 350, [[0, 'happy'], [em, 'love']], wear=COAT[:1] + [{'t': 'x014_chef', 'at': 'head', 'dy': -10}]),
])

# S37: step 5: a counter to 22 months; "longest pregnancy of any mammal"; Kiki walks in, tired.
c, W = cw('S37')
tm = W('twenty-two')
scene('S37', [
    dict(STEPS, active=[[0, 4], [W('Step five'), 4], [W('Step five', d=0.6), 5]]),
    tx('The Hardest', 960, 360, 52, 'flamingo', at=W('the hardest')),
    counter(0, 22, 860, 520, suffix=' Months', size=110, at=tm, secs=1.6),
    tx('Almost Two Years', 860, 640, 48, 'paper', at=W('Almost')),
    tx('Longest Pregnancy of Any Mammal', 860, 800, 52, 'lemon', at=W('longest')),
    kiki_e(260, FLOOR, 320, [[0, 'happy'], [tm, 'shocked'], [W('longest'), 'sad']], at=W('grow the baby')),
    reggie_c(1660, FLOOR, 350, [[0, 'happy'], [W('longest'), 'worried']], wear=COAT[:1] + [{'t': 'x014_chef', 'at': 'head', 'dy': -10, 'g': [[0, 1], [W('longest'), 1], [W('longest', d=1.0), 0]]}]),
    cap('TIME (Aug 2026); Guinness World Records', tm),
])

# S38: who carries the baby? Kiki on the left, the outline of an artificial womb on the right; "Not built yet" stamps on.
c, W = cw('S38')
ne = W("doesn't exist")
scene('S38', [
    tx('Who Carries the Baby?', 960, 120, 70, 'paper', at=0),
    kiki_e(480, FLOOR, 340, [[0, 'worried'], [W('Asian elephant mother'), 'thinking'], [ne, 'worried']]),
    tx('Elephant Mother?', 480, 520, 44, 'paper', at=W('Asian elephant mother')),
    dict(t='x014_womb', x=1360, y=540, stamp=[[ne, 0], [ne + 0.05, 1]], at=W('artificial womb', d=-0.5), sfx=[[ne, 'impact', 4]]),
    tx('Artificial Womb?', 1360, 280, 44, 'paper', at=W('artificial womb')),
    chip('Prototype: Small Marsupial Embryos', 1360, 880, W('marsupial'), 'aqua', 36),
    cap('Colossal, January 2025 (via Wikipedia timeline)', W('marsupial')),
])

# S39: Tess walks in as the mammoth with a tag "Elephant (edited)"; Colossal's own words appear.
c, W = cw('S39')
nm = W('Not a mammoth')
scene('S39', [
    kiki_e(400, FLOOR, 320, [[0, 'worried'], [nm, 'confused']]),
    tess_m(1240, FLOOR, 360, [[0, 'happy'], [nm, 'confused']], look=[0, 0.8], at=W('what comes out')),
    tx('What Comes Out?', 960, 120, 70, 'paper', at=0, until=nm),
    stamp('Not a Mammoth', 960, 140, nm, 'flamingo', 90),
    name_tag('Elephant (Edited)', 1240, 990, at=nm + 0.03),
    tx('"A Cold-Resistant Elephant With the Core\nBiological Traits of a Woolly Mammoth"', 960, 330, 44, 'lemon', at=W('cold-resistant')),
    cap('Colossal, quoted in TIME (Aug 2026)', W('cold-resistant')),
])

# S40: the tag flips to "Mammoth?"; Stella walks in from the left on "arguing".
c, W = cw('S40')
cm = W('calls it'); ar = W('arguing')
scene('S40', [
    kiki_e(400, FLOOR, 320, [[0, 'confused'], [ar, 'worried']]),
    tess_m(1240, FLOOR, 360, [[0, 'confused'], [cm, 'happy'], [ar, 'worried']], look=[0, 0.8]),
    name_tag('Elephant (Edited)', 1240, 990, at=0, until=cm),
    name_tag('"Mammoth"', 1240, 990, at=cm + 0.01),
    tx('Words Matter', 960, 140, 76, 'lemon', at=W('choice of words')),
    tx('Another Animal...', 960, 260, 52, 'paper', at=W('another animal')),
    ch('stella', 760, FLOOR, 330, [[0, 'thinking'], [ar, 'confused']], at=ar - 0.06),
])

# =====================================================================================================
# 5. Woolly Mice and "Dire Wolves"
# =====================================================================================================

# S41: the lab again: ten rungs with trait chips; Reggie snips on "edited them".
c, W = cw('S41')
ed = W('edited them')
sn = [ed + 0.015 * i for i in range(10)]
scene('S41', [
    lab(at=0),
    dict(t='x014_box', x=1060, y=760, w=300, h=170, label='MICE', ident='box', at=0),
    chip('March 2025', 960, 110, 0.0, 'lemon', 44),
    dict(t='x014_dna', x=760, y=350, w=900, n=10, amp=50, colors=['paper', 'cobalt'], flips=[[i, a, 'lemon'] for i, a in enumerate(sn)], at=W('ten mouse genes', d=-0.5)),
    tx('10 Mouse Genes', 760, 230, 48, 'paper', at=W('ten mouse')),
    dict(t='chips', x=760, y=520, items=['Length', 'Curl', 'Colour', 'Fat'], colors=['lemon', 'lemon', 'lemon', 'aqua'], gap=220, size=36,
         on=[[W('length'), 0], [W('length'), 1], [W('curl'), 2], [W('colour'), 3], [W('handles fat'), 4]], at=W('length')),
    dict(t='x014_scissors', x=[[ed - 0.04, 300], [sn[0], 310], [sn[-1], 1210]], y=270, s=110, rot=90, snips=sn[::3], at=ed - 0.04, until=sn[-1] + 0.1, enter='fade', sfx=[[ed, 'zap', 4]]),
    reggie_c(1650, FLOOR, 350, [[0, 'happy'], [ed, 'excited']], pose=[[0, None], [ed, 'point'], [ed + 0.2, None]], at=W('The team')),
])

# S42: the mice climb out of the nest box with long, wavy, golden fur; "34 pups".
c, W = cw('S42')
oc2 = W('Out came')
scene('S42', [
    lab(),
    ch('ollie', [[oc2, 1060], [oc2 + 0.12, 1060]], [[oc2, 760], [oc2 + 0.12, 590]], MH, [[0, 'happy'], [W('golden'), 'excited']], at=oc2, wear=MOUSE(0), hat=False, ident='m1', entrance='none'),
    ch('kiki', [[oc2 + 0.04, 1060], [oc2 + 0.2, 800]], 760, MH, [[0, 'happy'], [W('healthy'), 'love']], at=oc2 + 0.04, wear=MOUSE(1), ident='m2', entrance='none'),
    ch('bo', [[oc2 + 0.07, 1060], [oc2 + 0.23, 1330]], 760, MH, [[0, 'happy'], [W('healthy'), 'excited']], at=oc2 + 0.07, wear=MOUSE(2), hat=False, ident='m3', entrance='none'),
    dict(t='x014_box', x=1060, y=760, w=300, h=170, label='MICE', ident='box'),
    tx('Long, Wavy, Golden Fur', 960, 120, 70, 'lemon', at=W('long')),
    counter(0, 34, 960, 250, suffix=' Pups', size=84, at=W('Thirty-four'), secs=1.2, color='paper'),
    reggie_c(1650, FLOOR, 350, [[0, 'excited'], [W('healthy'), 'love']]),
    cap('MIT Technology Review, March 2025', W('Thirty-four')),
])

# S43: a thermometer and a "Cold test: not yet" stamp; one mouse shivers while its hair stays fluffy; Stella thinks.
c, W = cw('S43')
tt2 = W('test that'); fc = W('fluffy coat')
scene('S43', [
    lab(),
    ch('ollie', 1060, 590, MH, [[0, 'happy'], [fc, 'worried']], wear=MOUSE(0, shake=[[0, 0.4], [fc, 1.5]]), hat=False, ident='m1',
       motion=[[0, 'idle'], [fc, 'shake'], [1, 'shake']]),
    ch('kiki', 800, 760, MH, [[0, 'love'], [fc, 'confused']], wear=MOUSE(1), ident='m2'),
    ch('bo', 1330, 760, MH, [[0, 'excited'], [fc, 'confused']], wear=MOUSE(2), hat=False, ident='m3'),
    dict(t='x014_box', x=1060, y=760, w=300, h=170, label='MICE', ident='box'),
    dict(t='x014_thermo', x=560, y=420, v=[[0, 0.6], [W('cold'), 0.6], [W('cold', d=1.0), 0.15]], at=0),
    stamp('Cold Test: Not Yet', 960, 200, tt2, 'flamingo', 64),
    tx('Real Cold Adaptation, or Just a Fluffy Coat?', 960, 330, 44, 'paper', at=W('Was it')),
    ch('stella', 250, FLOOR, 320, [[0, 'thinking']], pose=[[0, 'chin']], at=W('But nobody')),
])

# S44: Ben Lamm's own words, word by word; Bo shrugs beside them.
c, W = cw('S44')
dg = W("don't get")
scene('S44', [
    tx('"Don\'t Get Us Any Closer\nto a Mammoth"', 860, 330, 70, 'lemon', at=dg),
    ch('bo', 1600, FLOOR, 340, [[0, 'happy'], [dg, 'confused'], [W('Their real job'), 'proud']], hat=True),
    name_tag('Ben Lamm · Colossal CEO', 1600, 990, at=0.02),
    chip('Real Goal: Many Edits at Once Can Work', 860, 640, W('Their real job'), 'aqua', 40),
    cap('TIME, August 2026', dg),
])

# S45: a moonlit hill and a spotlight; three white "dire wolf" pups step into the light on their names.
c, W = cw('S45')
rm = W('Romulus'); re_ = W('Remus'); kh = W('Khaleesi')
scene('S45', [
    dict(t='x014_hill', x=960, y=830, mx=-560, my=-560, at=0, ident='hill'),
    dict(t='x014_spot', x=960, y=860, w=480, at=0),
    tx('April 2025', 960, 110, 60, 'lemon', at=W('In April')),
    dict(t='x014_news', x=960, y=440, head='"Dire Wolves Are Back"', sub='One month later', rot=-3, at=0, until=W('three white') - 0.01),
    ch('bo', [[rm - 0.08, 2080], [rm + 0.04, 780]], 860, 200, 'happy', at=rm - 0.08, wear=WOLF, hat=False, ident='w1'),
    ch('ollie', [[re_ - 0.08, 2080], [re_ + 0.04, 960]], 860, 200, 'happy', at=re_ - 0.08, wear=WOLF, hat=False, ident='w2'),
    ch('kiki', [[kh - 0.08, 2080], [kh + 0.04, 1140]], 860, 190, 'love', at=kh - 0.08, wear=WOLF, ident='w3'),
    tx('Romulus', 780, 920, 34, 'paper', at=rm + 0.05),
    tx('Remus', 960, 920, 34, 'paper', at=re_ + 0.05),
    tx('Khaleesi', 1140, 920, 34, 'paper', at=kh + 0.05),
    stamp('"Dire Wolves"', 960, 330, W('dire wolves'), 'lemon', 96),
])

# S46: a 20-rung ladder: 15 marked "from dire wolf DNA", 5 "gray wolf versions"; "dog mothers carried the embryos".
c, W = cw('S46')
te = W('twenty edits'); ff = W('fifteen'); dm = W('dog mothers')
scene('S46', [
    tx('Colossal Said:', 960, 110, 56, 'paper', at=0),
    dict(t='x014_dna', x=960, y=330, w=1300, n=20, amp=60, colors=['paper'],
         flips=[[i, ff + 0.01 * (i % 15), 'lemon'] for i in range(15)] + [[15 + i, ff + 0.17 + 0.01 * i, 'aqua'] for i in range(5)], at=W('gray wolf cells')),
    tx('20 Edits in 14 Genes', 960, 480, 56, 'paper', at=te),
    chip('15 From Dire Wolf DNA', 640, 590, ff, 'lemon', 38),
    chip('5 Gray Wolf Versions', 1320, 590, ff + 0.17, 'aqua', 38),
    ch('bo', 780, 860, 200, 'happy', wear=WOLF, hat=False, ident='w1'),
    ch('ollie', 960, 860, 200, 'happy', wear=WOLF, hat=False, ident='w2'),
    ch('kiki', 1140, 860, 190, 'love', wear=WOLF, ident='w3'),
    tx('Carried by Dog Mothers', 960, 1000, 44, 'paper', at=dm),
    cap('NPR (Apr 2025); Scientific American', te),
])

# S47: Stella as a sceptical geneticist: "It's a dog with 20 edits"; then a card: IUCN canid experts say these are not dire wolves.
c, W = cw('S47')
dq = W("It's a dog"); iu = W('Experts')
scene('S47', [
    tx('Many Scientists Weren\'t Convinced', 960, 110, 60, 'paper', at=0),
    ch('stella', 380, FLOOR, 340, [[0, 'thinking'], [dq, 'confused'], [iu, 'proud']], pose=[[0, None], [dq, 'point'], [dq + 0.2, None]], at=W('One geneticist')),
    name_tag('Tom Gilbert · Geneticist', 380, 990, at=W('One geneticist', d=0.4)),
    dict(t='bubble', x=820, y=380, w=620, h=200, tail=-1, at=dq - 0.02),
    tx('"It\'s a Dog With\n20 Edits"', 820, 380, 52, 'paper', at=dq),
    dict(t='x014_card', x=1420, y=640, w=700, h=260, head='IUCN Canid Experts', body='Not dire wolves.\nNo help for conservation.', color='flamingo', at=iu),
    ch('bo', 1760, 940, 190, 'worried', wear=WOLF, hat=False, ident='w1'),
    cap('Scientific American; IUCN SSC Canid Specialist Group', iu),
])

# S48: Dec 2026: an investigation card; the edit count eases from 20 to 5 ("reported"); "dog DNA, not dire wolf DNA".
c, W = cw('S48')
fv = W('just five'); dog = W('taken from dog')
scene('S48', [
    tx('December 2026: The Story Got Stranger', 960, 110, 58, 'paper', at=0),
    dict(t='x014_news', x=600, y=520, head='Investigation', sub='New York Times, Dec 2026', at=W('A New York')),
    chip('Patent Filings', 600, 820, W('patent'), 'paper', 36),
    chip('A Former Executive', 600, 900, W('former'), 'paper', 36),
    tx('20', 1360, 420, 140, 'paper', at=W('company documents'), until=fv + 0.02),
    counter(20, 5, 1360, 420, size=140, at=fv, secs=1.4, color='flamingo'),
    tx('Edits Reported', 1360, 540, 44, 'paper', at=W('company documents')),
    badge(1360, 610, fv + 0.04, 'reported'),
    tx('From Dog DNA, Not Dire Wolf DNA', 1360, 720, 42, 'lemon', at=dog),
    cap('TechCrunch and Inc., 18 Dec 2026, on the NYT report', W('A New York')),
])

# S49: Khaleesi sits a little apart, with a small bandage; a soft outline beside her fades. Gentle, no detail.
c, W = cw('S49')
na2 = W('never announced')
scene('S49', [
    ch('kiki', 860, 900, 200, [[0, 'sad']], wear=WOLF + [{'t': 'x014_bandage', 'at': 'body', 'dx': 30, 'dy': 10, 'scale': 0.8}], ident='w3'),
    tx('Khaleesi', 860, 960, 34, 'paper', at=0),
    dict(t='circle', x=1080, y=820, r=70, stroke='paper', w=4, dashed=True, o=0.5, at=na2, opacity=[[na2, 0], [na2 + 0.1, 0.7], [0.85, 0.7], [1, 0.2]], enter='fade'),
    tx('Skin Sores (Reported)', 960, 200, 52, 'paper', at=W('skin sores')),
    tx('A Sister, Never Announced (Reported)', 960, 300, 44, 'paper', at=na2),
    badge(960, 380, W('died'), 'reported'),
])

# S50: two cards: the report vs Colossal; "Disputed".
c, W = cw('S50')
cs = W('Colossal says'); nt2 = W('nine and')
scene('S50', [
    dict(t='x014_card', x=560, y=440, w=680, h=240, head='The Report', body='5 edits, dog DNA', color='flamingo', at=0),
    dict(t='x014_card', x=1360, y=440, w=680, h=240, head='Colossal', body='9 to 28 edits', color='aqua', at=nt2),
    tx('"The Report Is Wrong"', 1360, 220, 46, 'aqua', at=cs),
    stamp('Disputed', 960, 680, W('disagree'), 'lemon', 96),
    ch('bo', 1600, FLOOR, 320, [[0, 'worried'], [cs, 'confused']], motion=[[0, 'idle'], [cs, 'shake'], [cs + 0.1, 'idle']], at=cs - 0.05),
    name_tag('Ben Lamm · Colossal CEO', 1600, 990, at=cs),
    ch('stella', 320, FLOOR, 320, [[0, 'thinking'], [W('disagree'), 'confused']]),
    cap('TechCrunch, 18 Dec 2026', cs),
])

# S51: the slider Elephant <-> Mammoth. Tess stands on it; on "twenty", "a hundred", "a thousand" the handle moves and she gains fur; on "no line in nature" the ticks fade.
c, W = cw('S51')
t20 = W('twenty letters'); h100 = W('a hundred'); k1 = W('a thousand'); nl = W('no line')
SW, SX = 1100, 960


def spos(v): return SX - SW / 2 + SW * v


dt = c(0.6) - c(0.0)
PS = [[0, 0.0], [t20, 0.0], [t20 + dt, 0.2], [h100, 0.2], [h100 + dt, 0.5], [k1, 0.5], [k1 + dt, 0.85], [W('At what point'), 0.85], [W('mammoth', end=True), 0.97]]
scene('S51', [
    dict(t='x014_slider', x=SX, y=640, w=SW, pos=PS, tickFade=[[nl, 0], [nl + 0.08, 1]], at=0, sfx=[[t20 + 0.01, 'move', 3], [h100 + 0.01, 'move', 3], [k1 + 0.01, 'move', 3]]),
    ch('tess', [[a, round(spos(v))] for a, v in PS], 610, 300, [[0, 'confused'], [k1, 'happy'], [nl, 'thinking']], hat=False,
       wear=MAM(f=[[a, v] for a, v in PS], g=[[a, min(1, v * 1.4)] for a, v in PS], tail=False) + ELE(o=[[a, 1 - v] for a, v in PS], scale=0.8),
       motion='idle', entrance='peek', at=0.0),
    tx('Is It a New Animal?', 960, 120, 70, 'paper', at=W('is it a new')),
    tx('No Line in Nature', 960, 200, 56, 'lemon', at=nl),
    tx('Partly a Choice of Words', 960, 880, 52, 'paper', at=W('partly')),
    ch('ollie', 220, FLOOR, 250, [[0, 'thinking'], [nl, 'amazed']], pose=[[0, 'chin'], [nl, None]], at=W('Either way')),
])

# =====================================================================================================
# 6. The Deadline That Moved
# =====================================================================================================

# S52: a calendar "Late 2028" with a small calf; Bo (Ben Lamm) presents it.
c, W = cw('S52')
scene('S52', [
    dict(t='flip', x=860, y=470, s=320, head='First Calf Target', color='flamingo', pages=[[0, 'Late 2028']], at=0, ident='cal'),
    mam_sil(1180, 650, 0.45, kind='calf', at=W('calf')),
    tx('For Years, the Target', 960, 120, 64, 'paper', at=0),
    ch('bo', 1560, FLOOR, 340, [[0, 'happy'], [W('born'), 'proud']], pose=[[0, None], [W('first'), 'point'], [W('born', d=1.0), None]]),
    name_tag('Ben Lamm · Colossal CEO', 1560, 990, at=0.02),
])

# S53: do the maths: count back 22 months from late 2028 to early 2027.
c, W = cw('S53')
ea = W('early 2027')
scene('S53', [
    dict(t='x014_span', x=860, y=560, w=900, left='Early 2027', right='Late 2028', mid='22 Months', d=[[W('twenty-two'), 0], [ea, 1]], at=0),
    tx('Do the Maths', 960, 120, 70, 'lemon', at=0),
    tx('Embryo Inside a Mother', 410, 720, 38, 'aqua', at=ea),
    tx('Calf Born', 1310, 720, 38, 'lemon', at=W('late-2028')),
    ch('ollie', 1680, FLOOR, 320, [[0, 'thinking'], [ea, 'worried']], pose=[[0, 'chin'], [ea, None]], at=W('Do the')),
])

# S54: the calendar flips to "Early 2030s" (estimate); Bo's words in a bubble; Bo loosens up, worried.
c, W = cw('S54')
e30 = W('early 2030s')
scene('S54', [
    dict(t='flip', x=760, y=470, s=320, head='First Calf Target', color='flamingo', pages=[[0, 'Late 2028'], [e30, 'Early 2030s']], at=0, ident='cal', sfx=[[e30, 'card', 4]]),
    badge(760, 760, e30 + 0.03),
    chip('August 2026', 760, 160, W('August'), 'paper', 40),
    dict(t='bubble', x=1300, y=330, w=640, h=180, tail=1, at=W('Not 2036', d=-0.3)),
    tx('"Not 2036, but\nNot 2030 Either"', 1300, 330, 48, 'paper', at=W('Not 2036')),
    ch('bo', 1600, FLOOR, 340, [[0, 'happy'], [e30, 'worried'], [W('Not 2036'), 'confused']], hat=True),
    name_tag('Ben Lamm · Colossal CEO', 1600, 990, at=0.02),
    cap('TIME, August 2026', W('TIME')),
])

# S55: the list of edits keeps growing: three bars, ~60, 65 to 85, 150+ (estimate); Reggie is shocked.
c, W = cw('S55')
b1 = W('around sixty'); b2 = W('sixty-five'); b3 = W('more than a hundred')
scene('S55', [
    tx('Why the Delay?', 960, 120, 70, 'paper', at=0, until=W('list of edits') - 0.01),
    tx('The List of Edits Keeps Growing', 960, 120, 64, 'lemon', at=W('list of edits')),
    dict(t='bar', x=300, y=360, w=1000, h=50, f=[[b1, 0], [b1 + 0.06, 0.36]], color='aqua', label='First Estimate', val=[[b1, '~60 Genes']], at=0),
    dict(t='bar', x=300, y=540, w=1000, h=50, f=[[b2, 0], [b2 + 0.06, 0.5]], color='lemon', label='Then', val=[[b2, '65 to 85']], at=0.01),
    dict(t='bar', x=300, y=720, w=1000, h=50, f=[[b3, 0], [b3 + 0.1, 1]], color='flamingo', label='Latest Analysis', val=[[b3, '150+ Edits']], more=True, at=0.02),
    badge(800, 820, b3 + 0.06),
    reggie_c(1680, FLOOR, 340, [[0, 'thinking'], [b2, 'worried'], [b3, 'shocked']]),
    cap('TIME, August 2026', b3),
])

# S56: six traits orbit Reggie like juggling balls: ears, tail, fat, metabolism, skin glands, blood flow.
c, W = cw('S56')
import math
TR = [('Ears', 'Ears'), ('Tail', 'tail'), ('Fat', 'fat'), ('Metabolism', 'metabolism'), ('Skin Glands', 'skin glands'), ('Blood Flow', 'blood flow')]
orb = []
for i, (lbl, wd) in enumerate(TR):
    a0 = W(wd)
    pts = []
    for k in range(13):
        f = min(1.0, a0 + k * (1 - a0) / 12)
        ang = -math.pi / 2 + i * math.pi / 3 + (f - a0) * 4.5
        pts.append([round(f, 4), (round(960 + 470 * math.cos(ang)), round(520 + 260 * math.sin(ang)))])
    orb.append(dict(t='chips', items=[lbl], colors=[['lemon', 'aqua', 'flamingo', 'grape', 'tangerine', 'paper'][i]], size=38,
                    x=[[f, p[0]] for f, p in pts], y=[[f, p[1]] for f, p in pts], at=a0, enter='fade'))
scene('S56', [
    tx('Every Edit Is Another Chance to Go Wrong', 960, 110, 56, 'paper', at=0),
    *orb,
    reggie_c(960, FLOOR, 330, [[0, 'worried'], [W('All of them'), 'shocked']], motion=[[0, 'excite'], [1, 'excite']]),
    tx('All in One Healthy Animal', 960, 1010, 44, 'lemon', at=W('one healthy')),
])

# S57: the money keeps growing: $10.2 billion (Jan 2025) -> $20 billion+? (reported, July 2026); Bo celebrates.
c, W = cw('S57')
tp = W('ten point two'); tb = W('twenty billion')
scene('S57', [
    tx('The Money Keeps Growing', 960, 120, 64, 'paper', at=0),
    counter(0, 10.2, 700, 400, prefix='$', suffix=' Billion', dec=1, size=96, at=W('valued'), secs=1.6),
    tx('January 2025', 700, 500, 40, 'paper', at=W('In January')),
    tx('$20 Billion+?', 1240, 640, 96, 'flamingo', at=tb, enter='stamp'),
    badge(1240, 740, tb + 0.03, 'reported, July 2026'),
    ch('bo', 300, FLOOR, 330, [[0, 'happy'], [tp, 'excited'], [tb, 'love']], pose=[[0, None], [tb, 'armsUp'], [tb + 0.15, None]]),
    cap('TechCrunch (Jan 2025); Axios (Jul 2026)', tb),
])

# S58: Ollie walks in, looks at the money, then at Tess; Tess shakes her fur on "hairy elephant".
c, W = cw('S58')
he = W('hairy elephant')
scene('S58', [
    tx('Why Spend Hundreds of Millions?', 960, 140, 64, 'lemon', at=0),
    ch('ollie', 560, FLOOR, 320, [[0, 'thinking'], [he, 'confused']], look=[0.8, 0], at=W('So why')),
    tess_m(1280, FLOOR, 360, [[0, 'happy'], [he, 'excited']], motion=[[0, 'idle'], [he, 'shake'], [he + 0.25, 'idle']], at=W('So why', d=-0.4)),
])

# =====================================================================================================
# 7. Why Bring It Back?
# =====================================================================================================

# S59: the permafrost cross-section; warm arrows on "thaws"; grey gas puffs on "greenhouse gases".
c, W = cw('S59')
th = W('thaws'); gg = W('greenhouse')
scene('S59', [
    dict(t='x014_ground', x=960, y=600, w=1700, snow=0.6, warm=[[th, 0], [th + 0.05, 1]], gas=[[gg, 0], [gg + 0.06, 1]], at=0, ident='ground'),
    tx('Reason 1: The Climate', 960, 110, 64, 'lemon', at=0),
    tx('Old Plant Material', 600, 860, 40, 'paper', at=W('old plant')),
    tx('Thaws → Rots → Greenhouse Gases', 960, 230, 52, 'paper', at=th),
])

# S60: a snowy grassland with a park gate; the Zimovs (Reggie and Ollie in fur hats) walk in; grazing animals behind.
c, W = cw('S60')
zm = W('Sergey'); ba = W('big grazing')
scene('S60', [
    snow(at=0),
    dict(t='x014_gate', x=960, y=SNOW_Y - 10, at=0),
    tx('Siberia', 960, 110, 60, 'paper', at=0),
    *[dict(t='x014_animal', kind=k, s=0.8, color='furl' if k == 'bison' else 'grey', y=SNOW_Y - 70, x=[[ba, x0], [1, x0 + 160]], walk=1, at=ba + 0.03 * i, enter='fade', seed=i)
      for i, (k, x0) in enumerate([('horse', 700), ('bison', 960), ('reindeer', 1200)])],
    ch('reggie', 400, SNOW_Y, 350, [[0, 'happy'], [ba, 'proud']], hat=False, wear=FURHAT, at=zm),
    name_tag('Sergey Zimov', 400, 1000, at=zm + 0.04),
    ch('ollie', 1540, SNOW_Y, 310, [[0, 'happy'], [ba, 'excited']], hat=False, wear=FURHAT, at=W('Nikita')),
    name_tag('Nikita Zimov', 1540, 1000, at=W('Nikita', d=0.4)),
    tx('Big Grazers Keep the Ground Frozen?', 960, 330, 48, 'lemon', at=ba),
])

# S61: back to the cross-section: fluffy snow is a blanket; animals walk across and pack it flat; the soil turns colder.
c, W = cw('S61')
bk = W('blanket'); tf = W('trample'); cg = W('cold gets')
scene('S61', [
    dict(t='x014_ground', x=960, y=640, w=1700, snow=[[0, 1], [tf, 1], [tf + 0.12, 0]], cold=[[cg, 0], [cg + 0.1, 1]], at=0, ident='ground'),
    *[dict(t='x014_animal', kind=k, s=0.7, color='furl' if k == 'bison' else 'grey', walk=1, seed=i,
           y=[[0, 640 - 130 - 56], [tf, 640 - 130 - 56], [tf + 0.12, 640 - 40 - 56]],
           x=[[tf - 0.1, -200 - 260 * i], [1, 2200 - 260 * i]], at=tf - 0.1, enter='fade') for i, k in enumerate(['horse', 'bison', 'reindeer'])],
    tx('In Winter, Snow Is a Blanket', 960, 110, 60, 'paper', at=bk),
    tx('Trampled Snow → Colder Ground', 960, 200, 52, 'lemon', at=tf + 0.05),
    cap('Beer et al. 2020, Scientific Reports', tf),
])

# S62: a 2020 model: a gauge eases to 80% on "eighty percent" (estimate, in theory).
c, W = cw('S62')
ep = W('eighty percent')
scene('S62', [
    tx('A 2020 Computer Model', 960, 120, 64, 'paper', at=0),
    dict(t='x014_gauge', x=960, y=640, r=260, v=[[ep, 0], [ep + 0.1, 0.8]], label="of today's permafrost soils kept until 2100", at=W('It found', d=-0.4)),
    badge(960, 880, ep + 0.06, 'in theory'),
    chip('Even With High Emissions', 960, 970, W('high emissions'), 'lemon', 38),
    ch('stella', 300, FLOOR, 320, [[0, 'thinking'], [ep, 'amazed']], at=W('a study')),
    cap('Beer et al. 2020, Scientific Reports', ep),
])

# S63: the small print: three lines appear; Stella reads with a magnifying glass; "theoretical".
c, W = cw('S63')
sp = W('small print'); thr = W('theoretical')
scene('S63', [
    tx('Read the Small Print', 960, 120, 70, 'lemon', at=sp),
    dict(t='rect', x=1060, y=520, w=1100, h=420, rx=24, fill='paper', o=0.95, at=sp),
    tx('1. It Was a Model', 1060, 380, 46, 'ink', at=W('It was a model'), w=1000),
    tx('2. Horses, Bison and Reindeer, Not Mammoths', 1060, 480, 42, 'ink', at=W('horses'), w=1000),
    tx('3. About 20x More Animals Than Today', 1060, 580, 42, 'ink', at=W('twenty times'), w=1000),
    stamp('Theoretical', 1060, 690, thr, 'red', 70),
    ch('stella', 300, FLOOR, 330, [[0, 'thinking'], [W('twenty times'), 'shocked'], [thr, 'proud']]),
    dict(t='x014_glass', x=[[sp, 420], [W('It was a model'), 570], [W('horses'), 570], [W('twenty times'), 570]], y=[[sp, 700], [W('It was a model'), 380], [W('horses'), 480], [W('twenty times'), 580]], s=110, rim='ink', at=sp),
])

# S64: Tess alone on a wide plain; far behind her, small mammoth silhouettes appear slowly, one by one.
c, W = cw('S64')
dc = W('decades')
scene('S64', [
    snow(at=0),
    tess_m(960, SNOW_Y, 340, [[0, 'sad'], [dc, 'happy']]),
    tx('One Calf Is Not a Herd', 960, 120, 64, 'paper', at=W('even one')),
    *[mam_sil(300 + 220 * i + (i > 2) * 560, 640, 0.3, at=dc + 0.05 * i, enter='fade', opacity=[[dc + 0.05 * i, 0], [dc + 0.05 * i + 0.1, 0.55]], flip=i % 2 == 1)
      for i in range(6)],
    tx('Herds Would Take Decades', 960, 220, 48, 'lemon', at=dc),
])

# S65: reason 2, the tools: a young elephant (small Kiki) under a soft shield; "vaccine trial, 2024".
c, W = cw('S65')
vc = W('vaccine'); fd = W('first dose')
scene('S65', [
    tx('Reason 2: The Tools', 960, 110, 64, 'lemon', at=0),
    kiki_e(860, FLOOR, 220, [[0, 'worried'], [fd, 'happy']], wear=ELE(scale=1)),
    dict(t='x014_shield', x=860, y=820, at=vc),
    tx('Elephant Herpes Virus', 860, 480, 44, 'flamingo', at=W('herpes')),
    chip('First Dose: 2024', 860, 380, fd, 'aqua', 40),
    reggie_c(1500, FLOOR, 350, [[0, 'thinking'], [fd, 'happy']], at=W('Colossal works')),
    name_tag('Baylor College of Medicine', 1500, 990, at=W('Baylor')),
    cap('Colossal and Baylor College of Medicine, July 2024', fd),
])

# S66: cards for the northern white rhino and the red wolf; on "flashy headline" Bo's spotlight lands on Tess while Reggie works at a bench in the shadow.
c, W = cw('S66')
fl = W('flashy')
scene('S66', [
    tx('Same Tools, Animals Alive Today', 960, 110, 60, 'lemon', at=0),
    dict(t='x014_dna', x=960, y=540, w=760, n=11, amp=60, colors=['paper', 'grid', 'cobalt'], at=0, until=fl),
    tx('Gene and Cloning Tools', 960, 680, 44, 'paper', at=W('tools'), until=fl),
    chip('Northern White Rhino', 600, 230, W('northern white'), 'aqua', 42),
    chip('Red Wolf', 1320, 230, W('red wolf'), 'aqua', 42),
    dict(t='x014_spot', x=1300, y=FLOOR, w=260, o=[[fl, 0], [fl + 0.06, 1]], at=fl),
    tess_m(1300, FLOOR, 340, [[0, 'happy'], [fl, 'excited']], at=fl - 0.06),
    ch('bo', 1700, FLOOR, 300, [[0, 'happy'], [fl, 'proud']], pose=[[0, None], [fl, 'point']], at=fl - 0.04),
    dict(t='x014_bench', x=520, y=820, w=560, beaker=True, bx=150, at=W('quieter', d=-0.8)),
    reggie_c(400, 820, 300, [[0, 'thinking'], [W('useful'), 'happy']], at=W('quieter', d=-0.4)),
    tx('Quieter, Useful Work', 520, 950, 40, 'paper', at=W('quieter')),
    tx('The Hopeful Version', 960, 370, 56, 'lemon', at=W('hopeful')),
])

# =====================================================================================================
# 8. The Case Against
# =====================================================================================================

# S67: 50 dots = Asian elephants left in the wild (1 dot = 1,000), the last 10 dimmed for the range 40 to 50 thousand; "Endangered".
c, W = cw('S67')
ff2 = W('forty to fifty')
scene('S67', [
    tx('Problem 1: The Mothers', 960, 110, 64, 'lemon', at=0),
    dict(t='x014_grid', x=860, y=440, n=50, cols=10, cell=46, gap=12, round=True, color='paper', fade=[[ff2, 0], [ff2 + 0.15, 10]], secs=1.4, at=W('only about', d=-0.6)),
    tx('1 Dot = 1,000 Wild Asian Elephants', 860, 760, 40, 'paper', at=W('only about')),
    tx('40,000 to 50,000 Left', 860, 840, 52, 'lemon', at=ff2),
    badge(860, 910, ff2 + 0.04),
    stamp('Endangered', 1460, 300, W('endangered'), 'red', 70),
    kiki_e(1560, FLOOR, 320, [[0, 'happy'], [ff2, 'worried'], [W('endangered'), 'sad']]),
    cap('Our World in Data (IUCN)', ff2),
])

# S68: Kiki with a "22 months" calendar; small embryo icons fade one by one on "not survive"; Stella comes to comfort her.
c, W = cw('S68')
ns2 = W('not survive')
scene('S68', [
    dict(t='flip', x=640, y=440, s=240, head='Pregnancy', color='grape', pages=[[0, '22 Months']], at=0),
    dict(t='x014_embryos', x=1180, y=420, n=8, lost=[[ns2, 0], [ns2 + 0.25, 6]], at=W('many embryos', d=-0.5)),
    tx('Many Embryos Would Likely Not Survive', 1180, 300, 42, 'paper', at=ns2),
    kiki_e(860, FLOOR, 320, [[0, 'worried'], [ns2, 'sad']]),
    ch('stella', 1240, FLOOR, 320, [[0, 'sad'], [W('artificial womb'), 'thinking']], at=W('many embryos')),
    tx('Why the Artificial Womb Matters', 960, 120, 60, 'lemon', at=W("That's why")),
])

# S69: a herd of elephants (cast in ears) walks off to the left; on the right a small calf (baby Tess) alone in a lab room.
c, W = cw('S69')
lr = W('A lab-made')
scene('S69', [
    tx('Problem 2: Loneliness', 960, 110, 64, 'lemon', at=0),
    # Kiki and Stella carry over from S68 (glide left, no crossing); Bo walks in behind them. Stella's ears fade in.
    *[ch(who, [[0, x], [W('learn how'), x], [lr, x - 1100]], FLOOR, h, 'happy', wear=wr, hat=False, at=0)
      for who, x, h, wr in [('stella', 900, 300, ELE(o=[[0, 0], [0.08, 1]], scale=0.9)), ('kiki', 680, 320, ELE()), ('bo', 440, 240, ELE(scale=0.9))]],
    tx('Calves Learn From the Herd', 600, 300, 44, 'paper', at=W('Calves'), until=lr),
    dict(t='x014_room', x=1420, y=820, at=W('A lab-made', d=-1.0)),
    ch('tess', 1420, 850, 170, [[0, 'sad']], hat=False, wear=MAM(), ident='calf', at=lr, entrance='peek', look=[-0.6, 0]),
    tx('No Mammoth to Teach It', 1420, 330, 48, 'lemon', at=W('no mammoth')),
])

# S70: the Wrangel line: fewer than 10 -> about 300 -> gone, with mutation marks gathering; five identical calves peek up on "same risk".
c, W = cw('S70')
hm = W('harmful'); sr = W('same risk')
scene('S70', [
    tx('Problem 3: Numbers', 960, 100, 60, 'lemon', at=0),
    dict(t='x014_popline', x=960, y=560, w=1300, h=340, draw=[[W('fewer than'), 0], [W('three hundred', d=1.0), 0.6], [hm, 0.6], [hm + 0.15, 1]], marks=[[hm, 0], [hm + 0.2, 1]], at=0),
    tx('Wrangel Island', 520, 220, 40, 'paper', at=W('Wrangel')),
    tx('Inbreeding: Harmful Mutations', 1300, 220, 40, 'flamingo', at=hm),
    *[ch('tess', 560 + 200 * i, 1000, 150, [[0, 'happy'], [sr + 0.05, 'worried']], hat=False, wear=MAM(), ident=f'copy{i}', at=sr - 0.06 + 0.02 * i, entrance='peek')
      for i in range(5)],
    cap('Stockholm University (2024)', hm),
])

# S71: the grassland is mostly gone on the map; then a balance: "Mammoth project" vs "Living animals now"; Stella: "a distraction".
c, W = cw('S71')
p4 = W('Problem four'); p5 = W('problem five'); ds = W('distraction')
scene('S71', [
    dict(t='x014_map', x=960, y=590, view='north', steppe=0.12, forest=1, at=0, until=p5, ident='map'),
    tx('Problem 4: The Cold Grasslands Are Mostly Gone', 960, 110, 52, 'lemon', at=p4, until=p5),
    tx('Problem 5: Money', 960, 110, 64, 'lemon', at=p5),
    dict(t='x014_balance', x=960, y=300, left='Mammoth Project', right='Living Animals Now', lc='tangerine', rc='aqua', arm=360,
         tilt=[[0, 0], [W('protect'), 0], [W('protect', d=1.4), 12]], at=p5 + 0.02),
    ch('stella', 300, FLOOR, 320, [[0, 'thinking'], [ds, 'confused']], at=W('Critics')),
    name_tag('Critics', 300, 990, at=W('Critics', d=0.3)),
    dict(t='bubble', x=560, y=520, w=380, h=140, tail=-1, at=ds - 0.02),
    tx('"A Distraction"', 560, 520, 46, 'paper', at=ds),
])

# =====================================================================================================
# 9. So, Could We?
# =====================================================================================================

# S72: Ollie in the middle; on "No" a big NO stamps; the reasons slide in below.
c, W = cw('S72')
no2 = W('No.')
scene('S72', [
    tx('Could We Bring Back the Real One?', 960, 120, 60, 'paper', at=0),
    # the "real one" as a faint ice-blue ghost while Ollie wonders; it fades as the NO lands
    mam_sil(960, 520, 0.9, at=0, color='ice', opacity=[[0, 0.45], [no2 - 0.02, 0.45], [no2 + 0.05, 0]]),
    tx('No', 960, 330, 220, 'red', at=no2, enter='stamp', ident='verdict'),
    chip('DNA Too Broken to Clone', 560, 620, W('too broken'), 'paper', 40),
    chip('Only Clone Lived Minutes', 1360, 620, W('only extinct'), 'paper', 40),
    ch('ollie', 960, FLOOR, 300, [[0, 'thinking'], [no2, 'sad']], motion=[[0, 'idle'], [no2, 'shake'], [no2 + 0.08, 'idle']]),
])

# S73: "No" becomes "Maybe"; Tess walks in, healthy and happy; "Early 2030s" (estimate), a date that moved once.
c, W = cw('S73')
mb = W('Maybe')
scene('S73', [
    tx('An Elephant That Looks Like a Mammoth?', 960, 120, 56, 'paper', at=0),
    tx('Maybe', 960, 330, 200, 'lemon', at=mb, enter='stamp', ident='verdict'),
    ch('ollie', 560, FLOOR, 300, [[0, 'sad'], [mb, 'amazed']], look=[0.8, 0]),
    tess_m(1300, FLOOR, 340, [[0, 'happy'], [mb, 'excited']], at=W('looks like')),
    chip('Nothing This Big Has Been Made', 960, 560, W('nothing this big'), 'paper', 38),
    tx('Early 2030s', 960, 680, 56, 'lemon', at=W('early 2030s')),
    badge(960, 750, W('early 2030s', d=0.4)),
    tx('Already Moved Once', 960, 820, 40, 'flamingo', at=W('moved')),
])

# S74: the scorecard builds line by line on each spoken label; Ollie nods along.
c, W = cw('S74')
ROWS = [('FACT', 'We can read mammoth DNA, even from a million-year-old tooth'),
        ('FACT', 'Cloning a mammoth has never worked'),
        ('FACT', 'Many genes edited at once in mice and wolves (how many: disputed)'),
        ('ESTIMATE', 'A first calf in the early 2030s'),
        ('UNKNOWN', 'Whether it will be healthy, and ever have a herd'),
        ('SPECULATION', 'Herds could one day help protect the permafrost')]
ons = [W('Fact', 1), W('Fact', 2), W('Fact', 3), W('Estimate'), W('Unknown'), W('Speculation')]
scene('S74', [
    tx('The Scorecard', 960, 100, 70, 'lemon', at=0),
    dict(t='x014_score', x=960, y=470, rows=ROWS, gap=100, on=[[0, 0]] + [x for i, a in enumerate(ons) for x in ([a, i], [a + 0.02, i + 1])], at=0,
         sfx=[[a, 'tick', 2] for a in ons[::2]]),
    ch('ollie', 960, 1050, 220, [[0, 'thinking'], [ons[3], 'happy'], [ons[4], 'thinking'], [ons[5], 'amazed']]),
])

# S75: Tess's tag reads "A new animal, inspired by the mammoth"; a headline card; Stella's magnifier finds the small print.
c, W = cw('S75')
hl = W('headline'); hm2 = W('how much')
scene('S75', [
    tx("We're Building a New Animal, Inspired by the Mammoth", 960, 110, 48, 'lemon', at=W('building')),
    tess_m(1500, FLOOR, 340, [[0, 'happy'], [W('up to you'), 'proud'], [hm2, 'happy']]),
    name_tag('New Animal (Mammoth-Inspired)', 1500, 990, at=W('building', d=0.4)),
    dict(t='x014_news', x=760, y=500, head='Extinct Animal Is Back!', sub='', rot=-2, at=hl),
    ch('stella', 260, FLOOR, 320, [[0, 'thinking'], [hm2, 'proud']], at=hl - 0.05),
    dict(t='x014_glass', x=[[hm2, 380], [hm2 + 0.12, 760]], y=[[hm2, 700], [hm2 + 0.12, 560]], s=130, at=hm2 - 0.02),
    tx('How Much Is the Old Animal?', 760, 820, 46, 'paper', at=hm2),
    tx('How Much Is a Costume?', 760, 900, 46, 'flamingo', at=W('in a costume', d=-1.2)),
])

# =====================================================================================================
# 10. Outro
# =====================================================================================================

# S76: Tess takes the costume off, grins; Kiki takes off her ears; both wave.
c, W = cw('S76')
off = W('taking')
OFF = [[0, 1], [off, 1], [off + 0.35, 0]]
scene('S76', [
    tx('Tess Is Fine', 960, 140, 76, 'lemon', at=0),
    tess_m(1180, FLOOR, 360, [[0, 'happy'], [off + 0.35, 'excited']], wear=MAM(f=OFF, g=OFF), pose=[[0, None], [off + 0.4, 'wave']]),
    kiki_e(720, FLOOR, 330, [[0, 'happy'], [off + 0.35, 'excited']], wear=ELE(o=OFF), pose=[[0, None], [off + 0.45, 'waveL']], at=0.02),
])

# S77: shared outro: next video (the radio message to aliens), subscribe; the cast waves.
c, W = cw('S77')
sb = W('Subscribe')
scene('S77', [
    tx('Next Time: A Message to Aliens', 960, 110, 68, 'lemon', at=W('next time')),
    dict(t='rect', x=1300, y=440, w=640, h=360, rx=24, fill='grid', stroke='paper', at=W('next time', d=0.2)),
    icon('radio', 1300, 420, 160, at=W('radio')),
    tx('What Did It Actually Say?', 1300, 560, 40, 'paper', at=W('actually said')),
    dict(t='circle', x=600, y=480, r=110, fill='grid', stroke='lemon', w=6, at=sb), tx('Subscribe', 600, 480, 40, 'lemon', at=sb + 0.01),
    dict(t='ring', x=600, y=480, r=126, n=20, secs=0.8, color='lemon', pulse=[[sb + 0.02, 0], [sb + 0.08, 1], [1, 0.4]], at=sb),
    tess_m(1180, FLOOR + 40, 280, [[0, 'happy']], wear=MAM(f=0, g=0), pose=[[0, 'wave']]),
    ch('kiki', 940, FLOOR + 40, 280, [[0, 'happy']], pose=[[0, 'waveL']]),
    ch('ollie', 1420, FLOOR + 40, 260, [[0, 'happy'], [sb, 'excited']], pose=[[0, None], [sb, 'wave']], at=W('If you')),
    ch('bo', 700, FLOOR + 40, 260, [[0, 'happy']], pose=[[0, None], [sb, 'wave']], at=W('If you', d=0.3)),
    ch('reggie', 1660, FLOOR + 40, 300, [[0, 'happy']], hat=False, pose=[[0, None], [sb, 'wave']], at=W('If you', d=0.6)),
    ch('stella', 460, FLOOR + 40, 270, [[0, 'happy']], pose=[[0, None], [sb, 'waveL']], at=W('If you', d=0.9)),
    tx('Keep Asking the Big Questions', 960, 1030, 44, 'lemon', at=W('keep asking')),
])


def sanitize(v, where):
    """Keyframe lists must have strictly increasing times (Remotion's interpolate): nudge equal times apart."""
    if isinstance(v, list) and v and all(isinstance(k, list) and len(k) == 2 and isinstance(k[0], (int, float)) for k in v):
        for i in range(1, len(v)):
            if v[i][0] <= v[i - 1][0]:
                if v[i][0] < v[i - 1][0] - 1e-6: print('NOTE: keyframes out of order in', where, v)
                v[i][0] = round(v[i - 1][0] + 0.002, 4)
    elif isinstance(v, dict):
        for k, x in v.items(): sanitize(x, where + '.' + k)
    elif isinstance(v, list):
        for x in v: sanitize(x, where)


def clear_under_snow():
    """The snow band carries into the next scene without fading and is drawn above the old scene, so a low
    name tag or caption would vanish in one frame (QA r3, S04 -> S05). Let those fade out just before the cut."""
    for a, b in zip(K.S, K.S[1:]):
        if not (any(e.get('t') == 'x014_snow' for e in a['els']) and any(e.get('t') == 'x014_snow' and (e.get('at') or 0) <= 0.01 for e in b['els'])):
            continue
        for e in a['els']:
            if e.get('t') in ('text', 'cap', 'badge') and isinstance(e.get('y'), (int, float)) and e['y'] >= 900 and (e.get('until') is None or e['until'] >= 1):
                e['until'] = 0.97


for sc in K.S: sanitize(sc['els'], sc['id'])
clear_under_snow()
finish()
for sc in K.S: sanitize(sc['els'], sc['id'])
import json
json.dump(K.S, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.json'), 'w'), indent=1)
assert not MISSING, MISSING
