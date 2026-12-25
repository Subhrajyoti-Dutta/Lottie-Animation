"""Writes scenes.json for video 014 (the woolly mammoth). Times are fractions of each scene.

Run: python3 videos/014-woolly-mammoth/make_scenes.py
Every action is timed to the narrator's word with a('phrase') (from narration/timing.json, so a re-recorded narration
re-times everything). Every scene happens in a drawn place (places.tsx). Real people are played by the cast, with name tags.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
import scenekit as sk
from channel import end_screen, finish_checked
from captions import fit_captions, merge_captions
from places import finish_places, end_sky, settle
init(__file__)


# ---------------------------------------------------------------- word timing
def _para(sid):
    return next(p for p in sk.TIMING['paragraphs'] if p['scene'] == sid)


def wsec(sid, phrase, occ=0):
    """Seconds after the scene's speech start at which `phrase` is spoken (by its place in the sentence)."""
    w = sk.WIN[sid]; base = (w['frm'] + w['speech']) / FPS
    n = 0
    for s in _para(sid)['sentences']:
        txt = s['text'].lower(); ph = phrase.lower(); i = txt.find(ph)
        while i >= 0:
            if n == occ:
                return s['start'] + (s['end'] - s['start']) * (i / max(1, len(txt))) - base
            n += 1; i = txt.find(ph, i + 1)
    raise KeyError(f'{sid}: "{phrase}" (#{occ}) not in the narration')


def A(sid):
    """a = A('S01'); a('phrase', d) = scene fraction when the phrase is spoken (+ d seconds); a(2.0) = 2 s in."""
    c = cue(sid)
    w = sk.WIN[sid]; base = (w['frm'] + w['speech']) / FPS
    last = _para(sid)['sentences'][-1]['end'] - base

    def a(phrase=0.0, d=0.0, occ=0):
        if isinstance(phrase, (int, float)): return c(phrase + d)
        return c(wsec(sid, phrase, occ) + d)
    a.end = c(last)
    a.sec = secs(sid)
    return a


# ---------------------------------------------------------------- costumes (the same from scene to scene, so nothing pops)
def MAM(g=1, **k):
    """Tess as the mammoth: fur, tusks, small ears, short tail. g = 0..1 how far it is on (keyframes)."""
    return dict(hat=False, wear=[dict(t='x014_fur', at='body', f=g), dict(t='x014_tusks', at='face', g=g), dict(t='x014_mamears', at='head', g=g, **k),
                                 dict(t='x014_tail', at='back', behind=True, color='#5A3A2A', scale=0.55, dx=-10, dy=40, g=g)])


def ELE(flap=0): return dict(hat=False, wear=[dict(t='x014_eleears', at='face', behind=True, flap=flap)])     # Kiki, the Asian elephant
MOUSE = dict(hat=False, wear=[dict(t='x014_mouse', at='head', behind=True, seed=1, shake=0.6)])                # Bo, the woolly mouse
WOLF = dict(hat=False, wear=[dict(t='x014_wolfears', at='head'), dict(t='x014_tail', at='back', behind=True)])  # the three white pups
COAT = dict(hat=False, wear=[dict(t='x014_coat', at='body'), dict(t='x014_goggles', at='head', dy=16)])        # Stella, the scientist
FURHAT = dict(hat=False, wear=[dict(t='x014_furhat', at='head', dy=-6)])                                       # the father and son in Siberia
CHEF = dict(hat=False, wear=[dict(t='x014_chef', at='head')])

# ---------------------------------------------------------------- helpers
OUT = dict(floor=False)     # every place brings its own ground
G = 960                     # where the cast stands


def X(name, x, y, **k): return dict(t=k.pop('lib', 'x014_') + name, x=x, y=y, enter=k.pop('enter', 'fade'), **k)
def beast(kind, x, y, s=100, **k): return X('beast', x, y, kind=kind, s=s, **k)
def pic(which, x, y, **k): return X('pic', x, y, lib='x013_', pic=which, **k)
def place(name, *items, **k):
    """A full-frame place; items: the furniture to draw (none given = the place's usual furniture, '-' = none)."""
    if items: k['items'] = [i for i in items if i != '-']
    lib = k.pop('lib', 'x014_'); return dict(t=lib + name, x=960, y=540, ident=k.pop('ident', 'place-' + name), enter='iris', **k)
def lab(*items, **k): return place('lab', *(items or ('window', 'shelf')), lib='x008_', **k)
def small(s, x, y, at=0, size=46, color='paper', **k): return tx(s, x, y, size, color, at=at, **k)
def head(s, at=0, color='lemon', size=76, y=120, **k):
    """Heading, kept clear of the chapter label on the left."""
    return tx(s, k.pop('x', 980), y, min(size, int(980 / (0.53 * max(map(len, s.split('\n')))))), color, at=at, **k)
def name(s, x, at, y=1022, **k): return name_tag(s, x, y, at=at, **k)
def strike(x, y, s, at, **k): return dict(t='strike', x=x, y=y, s=s, at=at, sfx=[[at, 'tick', 3]], **k)
def ramp(p, q, v0=0, v1=1): return [[p, v0], [q, v1]]
def source(s, at, **k): return dict(cap(s, at=at), **k)


# ================================================================ 1. The Woolly Mouse
a = A('S01')
LG = a('Long, golden', -0.1)
scene('S01', [
    place('salon'),
    ch('bo', 960, [[0, 850], [1, 850]], 330, [[0, 'happy'], [LG, 'proud'], [a('walked out'), 'love']], pose=[[0, 'wave'], [LG, 'hips'], [a('walked out'), 'armsUp']], entrance='none', **MOUSE),
    ch('stella', 610, G, 320, [[0, 'excited'], [LG, 'amazed']], pose=[[0, 'point'], [a('hair salon'), 'armsUp']], at=a(0.1)),
    head('Look at This Mouse!', a(0.15), size=96, until=LG - 0.005), head('Long, Golden, Woolly Hair', LG, 'paper', 84, until=a('It looks like') - 0.005), head('Fresh From the Salon?', a('It looks like'), size=92),
], **OUT)
a = A('S02')
SC, GI = a('Scientists', -0.1), a('A giant that', -0.1)
scene('S02', [
    lab(until=min(1, GI + 1.7 / a.sec)), place('steppe', 'snowfall', herd=ramp(GI, 1, 0.1, 0.42), at=GI),
    ch('bo', 960, G, 320, [[0, 'happy'], [SC, 'proud'], [a('the coat of a giant'), 'shocked']], pose=[[0, None], [SC, 'hips'], [a('the coat of a giant'), 'armsUp']], entrance='none', until=GI, **MOUSE),
    ch('stella', 560, G, 330, [[0, 'neutral'], [SC, 'proud']], pose=[[0, None], [SC, 'point']], at=a(0.1), until=GI, **COAT),
    head('Not by Accident', a('by accident', -0.4), 'paper', 92, until=SC - 0.005), head('The Coat of a Giant!', a('the coat of a giant', -0.2), size=92, until=GI - 0.005), head('Gone for Thousands of Years', a('died out', -0.2), 'flamingo', 88),
    source('Colossal, March 2025', SC, color='ink'),
], **OUT)
a = A('S03')
WM, BB = a('The woolly mammoth', -0.1), a('And the people', -0.1)
scene('S03', [
    place('steppe', 'snowfall', herd=ramp(0, 1, 0.42, 0.75)),
    ch('tess', [[0, -160], [a('mammoth', 0.5), 700]], G, 400, [[0, 'happy'], [WM, 'proud'], [BB, 'amazed'], [a('For real'), 'excited']], pose=[[0, None], [a('mammoth', 0.6), 'armsUp'], [a('Not in a film'), 'shrug'], [a('For real'), 'armsUp']], entrance='none', sfx=[[WM, 'reveal', 4], [a('mammoth', 0.5), 'impact', 5]], **MAM(1)),
    ch('bo', 1250, G, 250, [[BB, 'amazed'], [a('For real'), 'excited']], pose=[[BB, 'armsUp']], at=BB, **MOUSE),
    head('The Woolly Mammoth!', WM, size=104, until=BB - 0.005), head('They Want to Bring It Back', BB, 'paper', 88, until=a('For real', -0.1)), head('For Real!', a('For real', -0.05), size=120),
], **OUT)
a = A('S04')
MO = a("And they've already", -0.1)
scene('S04', [
    place('office', 'window', lib='x013_'),
    X('money', 1200, 700, scale=1.4, k=ramp(a('hundreds of millions', -0.3), a('dollars', 0.4)), at=a(0.15), until=MO, sfx=[[a('hundreds of millions'), 'appear', 5]]),
    X('cal', 1180, 520, a='2028', b='2030+', s2=88, s=130, flip=ramp(a('moved the date', -0.1), a('moved the date', 0.6)), at=MO, sfx=[[a('moved the date'), 'card', 5]]),
    ch('reggie', 620, G, 340, [[0, 'proud'], [MO, 'worried']], pose=[[0, 'armsUp'], [MO, 'shrug']], at=a(0.1), hat=False, wear=[dict(t='x013_tie', at='face', dy=108 - 120 + 62, kind='long')]),
    head('Hundreds of Millions of Dollars', a('hundreds of millions', -0.1), size=84, until=MO - 0.005), head('The Date Has Already Moved', MO, 'paper', 84), source('TechCrunch, Jan 2025', a('hundreds of millions'), color='ink'),
], **OUT)
a = A('S05')
AN, FU = a('The answer', -0.1), a('And a lot more fun', -0.1)
scene('S05', [
    place('steppe', 'snowfall', herd=0),
    ch('ollie', 560, G, 330, [[0, 'thinking'], [AN, 'confused'], [FU, 'excited']], pose=[[0, 'chin'], [AN, 'shrug'], [FU, 'armsUp']], at=a(0.15)), ch('tess', 1340, G, 400, [[0, 'happy'], [AN, 'thinking'], [FU, 'love']], pose=[[0, 'wave'], [AN, None], [FU, 'armsUp']], entrance='none', **MAM(1)),
    small('?', 950, 660, a('bring back', -0.2), 260, 'lemon'),
    head('Could We Really Bring It Back?', a('could we', -0.1), 'paper', 88, until=AN - 0.005), head('Stranger Than Yes...', a('stranger', -0.2), size=92, until=FU - 0.005), head('...and More Fun Than No!', FU, size=92),
], **OUT)

# ================================================================ 2. Meet the Mammoth
a = A('S06')
RE = a('The real one', -0.1)
scene('S06', [
    place('steppe', 'snowfall'),
    ch('tess', 640, G, 400, [[0, 'happy'], [a("she's playing"), 'proud'], [RE, 'amazed']], pose=[[0, 'wave'], [a("she's playing"), 'hips'], [RE, 'point']], entrance='none', **MAM(ramp(a("she's playing", -0.1), a('mammoth', 0.3)))),
    beast('mammoth', 1360, 860, 128, at=RE, c='#8A5236', seed=2, sfx=[[RE, 'impact', 4]]), 
    head('Meet Tess!', a(0.1), size=110, until=a('she\'s playing') - 0.005), head('Our Woolly Mammoth', a("she's playing"), 'paper', 96, until=RE - 0.005), head('As Big as an Elephant', RE, size=92),
], **OUT)
a = A('S07')
CL = a("That's the closest", -0.1)
scene('S07', [
    place('grove', n=ramp(CL, a('family', 0.3), 0, 2)),
    ch('kiki', 560, G, 340, [[0, 'happy'], [CL, 'proud']], pose=[[0, 'wave'], [CL, 'hips']], at=a(0.05), **ELE([[0, 1], [CL, 0.5]])),
    ch('tess', 940, G, 390, [[CL, 'love']], pose=[[CL, 'wave']], at=CL, **MAM(1)),
    head('This Is Kiki!', a(0.15), size=110, until=a("She's playing") - 0.005), head('Our Asian Elephant', a("She's playing"), 'paper', 96, until=CL - 0.005), head('Closest Family Alive', CL, size=96),
], **OUT)
a = A('S08')
TI, HE, SM = a("Tess's are tiny", -0.1), a('In the cold', -0.1), a('So the mammoth', -0.1)
scene('S08', [
    place('steppe', 'snowfall'),
    ch('kiki', 640, G, 390, [[0, 'proud'], [TI, 'happy'], [HE, 'scared'], [SM, 'sad']], pose=[[0, 'hips'], [HE, 'hug']], motion=[[0, 'idle'], [HE, 'shake']], at=a(0.05), **ELE([[0, 1.4], [HE, 0.3]])),
    ch('tess', 1280, G, 420, [[0, 'neutral'], [TI, 'love'], [HE, 'happy'], [SM, 'proud']], pose=[[0, None], [TI, 'point'], [HE, 'hips'], [SM, 'armsUp']], at=a(0.15), **MAM(1, wig=[[0, 0], [TI, 1], [HE, 0]])),
    *[dict(t='arrow', x=640 + sx * 180, y=640, dx=sx * [60, 110, 60][i], dy=[-90, -10, 70][i], color='tangerine', w=16, at=a('big ears', 0.1 * i)) for sx in (-1, 1) for i in range(3)],
    small('Big Ears', 640, 450, a("Kiki's are big", -0.1), 58, 'ink', until=HE), small('Tiny Ears', 1280, 450, TI, 58, 'ink', until=HE), small('Heat Gets Out', 640, 450, a('big ears'), 58, 'red'),
    head('Look at the Ears', a(0.3), 'paper', 92, until=HE - 0.005), head('Big Ears Lose Heat', HE, size=92, until=SM - 0.005), head('So Keep Everything Small!', SM, size=88),
], **OUT)
a = A('S09')
PR = a('Probably', -0.1)
scene('S09', [
    place('steppe', 'snowfall'),
    ch('tess', 660, G, 430, [[0, 'happy'], [a('Thick'), 'proud'], [PR, 'love']], pose=[[0, None], [a('Thick'), 'armsUp'], [PR, 'hug']], entrance='none', **MAM(1)),
    beast('mammoth', 1370, 850, 140, seed=2, at=a(0.2)),
    X('chocolate', 1010, 560, at=a('like chocolate', -0.1), sfx=[[a('like chocolate'), 'appear', 4]]),
    head('The Coat!', a('the coat', -0.2), size=110, until=a('Thick') - 0.005), head('Thick, Long and Shaggy', a('Thick'), 'paper', 92, until=PR - 0.005), head('Brown, Like Chocolate', PR, size=92),
], **OUT)
a = A('S10')
KE, EL = a('It kept working', -0.1), a("when an elephant's", -0.1)
scene('S10', [
    place('steppe', 'snowfall'),
    X('vessels', 1130, 500, slow=ramp(EL, a('struggle')), at=a('its blood', -0.2), sfx=[[KE, 'move', 4], [EL, 'glide_down', 4]]),
    ch('tess', 420, G, 400, [[0, 'happy'], [KE, 'proud'], [EL, 'worried']], pose=[[0, None], [KE, 'point']], entrance='none', **MAM(1)), ch('kiki', 1600, G, 320, [[EL, 'tired']], pose=[[EL, 'hug']], motion='shake', at=EL, **ELE(0)),
    head('Even Its Blood Was Special!', a(0.3), size=88, until=KE - 0.005), head('It Worked in the Cold', KE, 'paper', 92, until=EL - 0.005), head("An Elephant's Would Struggle", EL, size=84),
    source('Nature Genetics, 2010', KE, color='ink'),
], **OUT)
a = A('S11')
SN = a('Snow', -0.08)
scene('S11', [
    place('steppe', 'snowfall', herd=ramp(0, 1, 0, 0.45)),
    ch('tess', 760, G, 430, [[0, 'proud'], [SN, 'excited']], pose=[[0, 'hips'], [SN, 'armsUp']], entrance='none', motion=[[0, 'idle'], [SN, 'bounce']], **MAM(1)),
    head('Built for One Thing...', a('built for', -0.2), 'paper', 96, until=SN - 0.005), head('Snow!', SN, size=150),
], **OUT)

# ================================================================ 3. The Last Island
a = A('S12')
MF = a('Millions of footsteps', -0.1)
scene('S12', [
    place('steppe', herd=ramp(0, 1, 0.12, 0.86), tracks=ramp(a('walked across'), 1)),
    ch('ollie', 420, G, 320, [[0, 'amazed'], [MF, 'excited']], pose=[[0, 'point'], [MF, 'armsUp']], at=a(0.2)),
    head('Hundreds of Thousands of Years', a('hundreds of', -0.1), 'paper', 84, until=MF - 0.005), head('Millions of Footsteps!', MF, size=96),
], **OUT)
a = A('S13')
WA, FO = a('The world got warmer', -0.1), a('Forests grew', -0.1)
scene('S13', [
    place('steppe', warm=ramp(a('ended'), a('got warmer', 0.8)), forest=ramp(FO, min(1, a('smaller and smaller', 0.4))), herd=ramp(0, a('got warmer', 1), 0.86, 1.4), tracks=ramp(0.02, a('ended', 0.4), 1, 0), sfx=[[WA, 'glide_up', 3], [FO, 'stretch', 4]]),
    ch('tess', 760, G, 400, [[0, 'neutral'], [WA, 'tired'], [FO, 'worried'], [a('smaller and smaller'), 'sad']], pose=[[0, None], [WA, 'hug'], [FO, 'shrug'], [a('smaller and smaller'), 'hug']], at=a(0.15), **MAM(1)),
    head('Then It Got Warmer', a('Then the Ice Age', 0.1), 'paper', 92, until=FO - 0.005), head('More Forest, Less Grass', FO, size=88),
], **OUT)
a = A('S14')
WH, MS = a('So who finished', -0.1), a('Many say', -0.1)
scene('S14', [
    place('steppe', warm=1, forest=1, herd=0, tracks=0),
    ch('tess', 960, G, 380, [[0, 'worried'], [WH, 'scared'], [MS, 'sad']], pose=[[0, 'hug'], [WH, 'shrug'], [MS, None]], entrance='none', **MAM(1)),
    ch('bo', 500, G, 310, [[0, 'neutral'], [WH, 'shocked'], [MS, 'thinking']], pose=[[0, 'point'], [WH, 'shrug'], [MS, 'chin']], at=a('people', -0.4)), X('spear', 610, 770, at=a('Hunters', -0.1), sfx=[[a('Hunters'), 'tick', 4]]),
    X('pic', 1450, 500, lib='x014_', k='sun', at=a('the climate', -0.1), sfx=[[a('the climate'), 'reveal', 4]]),
    head('And There Were Hunters', a('people', -0.2), 'paper', 90, until=WH - 0.005), head('Who Finished the Mammoth?', WH, size=88, until=MS - 0.005), head('Mostly the Climate?', MS, 'paper', 92),
], **OUT)
a = A('S15')
LI = a('On a lonely', -0.1)
scene('S15', [
    place('isle', herd=ramp(LI, min(1, a('up in the arctic', 0.2)))),
    head('A Few Were Still Alive!', a('still alive', -0.5), size=92, until=LI - 0.005), head('On a Lonely Island', LI, 'paper', 100), name('Wrangel Island', 980, a('far up', -0.1), y=880),
], **OUT)
a = A('S16')
EG = a('So when the Egyptians', -0.1)
scene('S16', [
    place('isle', herd=1, both=ramp(EG, a('Egyptians', 0.6)), build=ramp(a('Egyptians', 0.5), a('Great Pyramid', 0.8)), sfx=[[EG, 'move', 4], [a('Great Pyramid'), 'step', 5]]),
    ch('reggie', 1130, 1000, 290, [[EG, 'proud'], [a('there were still', -0.1), 'shocked']], pose=[[EG, 'point'], [a('there were still', -0.1), 'armsUp']], at=a('Egyptians', 0.8), entrance='none'),
    head('6,000 More Years', a('about six thousand', -0.1), size=100, until=EG - 0.005), head('At the Same Time!', a('there were still', -0.1), size=100),
    source('Stockholm University, 2024', a('about six thousand')),
], **OUT)
a = A('S17')
FZ, SO = a('And we even', -0.1), a("So why can't", -0.1)
scene('S17', [
    place('dig', out=0, glow=ramp(FZ, a('frozen ones', 0.4))),
    ch('ollie', 420, G, 330, [[0, 'sad'], [FZ, 'amazed'], [SO, 'thinking']], pose=[[0, 'shrug'], [FZ, 'point'], [SO, 'chin']], at=a(0.1)),
    head('We Only Just Missed Them!', a(0.2), 'paper', 88, until=FZ - 0.005), head('But We Have Frozen Ones!', FZ, size=88, until=SO - 0.005), head('Can We Just Make One?', SO, 'paper', 92),
], **OUT)

# ================================================================ 4. Why Not Clone It?
a = A('S18')
EGG, DI = a('put it in an egg', -0.1), a('and out comes', -0.1)
scene('S18', [
    place('cinema', act=[[0, 0], [a('Find some', -0.1), 0], [a('old DNA'), 1], [EGG, 1], [EGG + 0.08, 2], [DI, 2], [a('a dinosaur', 0.3), 3]], sfx=[[a('Find some'), 'appear', 4], [EGG, 'move', 3], [a('a dinosaur'), 'reveal', 5]]),
    ch('bo', 560, 1000, 290, [[0, 'happy'], [EGG, 'amazed'], [DI, 'excited']], pose=[[0, None], [DI, 'armsUp']], at=a(0.1)), ch('kiki', 1360, 1000, 290, [[0, 'happy'], [EGG, 'amazed'], [DI, 'scared']], pose=[[0, None], [DI, 'hug']], at=a(0.25)),
    head('How It Works in Films', a('in films', -0.3), 'paper', 80), 
], **OUT)
a = A('S19')
SI, MC, SK = a('In Siberia', -0.1), a('And sometimes', -0.1), a('With skin', -0.1)
scene('S19', [
    place('dig', out=ramp(MC, min(1, a('comes out', 0.8))), glow=0, sfx=[[MC, 'rumble', 4], [a('comes out'), 'impact', 5]]),
    ch('stella', 420, G, 330, [[0, 'excited'], [SI, 'neutral'], [MC, 'shocked'], [SK, 'amazed']], pose=[[0, 'armsUp'], [SI, 'point'], [MC, 'armsUp'], [SK, 'point']], at=a(0.1), **FURHAT),
    head("Now, Let's Try It for Real", a(0.2), 'paper', 88, until=SI - 0.005), head('Frozen All Year', a('frozen all year', -0.2), size=100, until=MC - 0.005), head('A Mammoth!', a('a mammoth', -0.1), size=110, until=SK - 0.005), head('With Skin and Hair!', SK, size=100),
], **OUT)
a = A('S20')
YU, FR = a('a mammoth called', -0.1), a("She'd been", -0.1)
scene('S20', [
    lab('window', 'bench', hx=1240, hw=420),
    ch('stella', 520, G, 340, [[0, 'neutral'], [YU, 'proud'], [FR, 'amazed']], pose=[[0, 'point'], [YU, 'reach'], [FR, 'armsUp']], at=a(0.1), **COAT),
    X('frozencell', 1240, 560, at=a('took cells', -0.2), sfx=[[a('took cells'), 'appear', 4]]), name('Yuka', 1240, a('Yuka', -0.1), y=800),
    head('Japan, 2019', a('twenty nineteen', -0.1), 'paper', 96, until=YU - 0.005), head('Meet Yuka', YU, size=100, until=FR - 0.005), head('28,000 Years in the Ice', FR, size=88), source('Scientific Reports, 2019', YU),
], **OUT)
a = A('S21')
WT, SH = a('And then they waited', -0.1), a('something happened', -0.15)
scene('S21', [
    place('micro', put=ramp(a('They put'), a('mouse eggs', 0.6)), wake=ramp(SH, min(1, a('happened', 0.5)), 0, 0.6), sfx=[[a('They put'), 'move', 3], [WT, 'tick', 4], [SH, 'reveal', 5]]),
    ch('stella', 230, 900, 270, [[0, 'neutral'], [WT, 'thinking'], [SH, 'shocked']], pose=[[0, 'point'], [WT, 'chin'], [SH, 'armsUp']], motion='float', at=a(0.2), **COAT),
    head('Into Mouse Eggs', a('mouse eggs', -0.3), 'paper', 96, until=WT - 0.005), head('Waiting...', WT, 'paper', 96, until=SH - 0.005), head('Something Happened!', SH, size=96),
], **OUT)
a = A('S22')
GR = a('For a moment', -0.1)
scene('S22', [
    place('micro', put=1, wake=ramp(0, a('wake up', 0.3), 0.6, 1)),
    ch('stella', 230, 900, 270, [[0, 'shocked'], [GR, 'excited']], pose=[[0, 'armsUp'], [GR, 'hug']], motion='float', entrance='none', **COAT),
    head('A Few Started to Wake Up!', a('A few', 0.1), size=88, until=GR - 0.005), head('Would They Grow?', GR, 'paper', 100),
], **OUT)
a = A('S23')
BR, CM = a('The DNA was', -0.1), a('Cloning a mammoth', -0.1)
scene('S23', [
    place('micro', put=1, wake=1, stop=ramp(a(0.15), a('did', 0.6)), until=min(1, CM + 1.7 / a.sec), sfx=[[a('not one'), 'glide_down', 5]]), lab('window', at=CM),
    ch('stella', 230, 900, 270, [[0, 'worried'], [BR, 'sad']], pose=[[0, 'hug']], motion='float', entrance='none', until=CM, **COAT), ch('stella', 640, G, 340, [[CM, 'sad']], pose=[[CM, 'shrug'], [a('impossible'), 'hug']], at=CM + 0.9 / a.sec, entrance='none', **COAT),
    beast('mammoth', 1290, 850, 110, at=CM + 1.1 / a.sec, seed=3), strike(1290, 700, 260, a('impossible', -0.1)),
    head('Not One of Them Did', a('not one', -0.1), 'paper', 92, until=BR - 0.005), head('The DNA Was Too Broken', BR, 'flamingo', 88, until=CM - 0.005), head("With Today's Tools: Impossible!", a("today's tools", -0.2), size=84),
], **OUT)

# ================================================================ 5. A Book in Tiny Pieces
a = A('S24')
HU = a('A huge book', -0.1)
scene('S24', [
    place('library', read=ramp(HU, min(1, a('whole animal', 0.3)))),
    ch('ollie', 440, G, 330, [[0, 'confused'], [a('Think of DNA'), 'thinking'], [HU, 'amazed']], pose=[[0, 'shrug'], [a('Think of DNA'), 'chin'], [HU, 'point']], at=a(0.1)),
    head('DNA Is Like a Book', a('Think of DNA', 0.2), 'paper', 96, until=HU - 0.005), head('How to Build a Whole Animal', HU, size=84),
], **OUT)
a = A('S25')
TE, CO = a('the book starts', -0.1), a('Confetti', -0.1)
scene('S25', [
    place('library', read=1, tear=ramp(TE, a('Page by page', 0.8)), conf=ramp(a('And after', 0.1), min(1, a('Confetti', 0.7))), sfx=[[TE, 'stretch', 4], [CO, 'impact', 5]]),
    ch('ollie', 440, G, 330, [[0, 'neutral'], [TE, 'worried'], [CO, 'shocked']], pose=[[0, None], [TE, 'reach'], [CO, 'armsUp']], entrance='none'),
    head('The Book Starts to Tear', TE, 'paper', 88, until=a('And after', -0.1)), head('Thousands of Years Later...', a('And after', -0.05), 'paper', 84, until=CO - 0.005), head('Confetti!', CO, size=130),
], **OUT)
a = A('S26')
RD, TO = a('Scientists have learned', -0.1), a('from mammoth teeth', -0.1)
scene('S26', [
    place('library', '-', conf=1, tear=1),
    X('confread', 1080, 480, k=ramp(RD, a('read confetti', 0.6)), at=a(0.1), until=TO - 0.01, sfx=[[RD, 'rise', 4]]),
    X('tooth', 1080, 560, s=560, at=TO, sfx=[[TO, 'appear', 5]]), 
    ch('stella', 480, G, 340, [[0, 'excited'], [RD, 'proud'], [a('more than a million'), 'amazed']], pose=[[0, 'armsUp'], [RD, 'point'], [a('more than a million'), 'armsUp']], at=a(0.1), **COAT),
    head('They Can Read Confetti!', RD, size=88, until=TO - 0.005), head('Over 1 Million Years Old', a('more than a million', -0.2), size=88), source('Nature, 2021', TO),
], **OUT)
a = A('S27')
SKN, GL = a('A piece of mammoth', -0.1), a('turned into', -0.1)
scene('S27', [
    lab('window'),
    X('skin', 1180, 540, k=ramp(a('froze and dried'), a('like glass', 0.2)), read=ramp(GL, min(1, a('like glass', 0.9))), at=SKN, sfx=[[SKN, 'appear', 4], [a('froze'), 'glide_up', 5], [GL, 'reveal', 5]]),
    ch('stella', 520, G, 340, [[0, 'happy'], [SKN, 'neutral'], [GL, 'amazed']], pose=[[0, 'armsUp'], [SKN, 'point'], [GL, 'armsUp']], at=a(0.1), **COAT),
    head('One Very Lucky Find', a(0.2), 'paper', 96, until=a('froze', -0.1)), head('Frozen, Dried...', a('froze', -0.05), 'paper', 96, until=GL - 0.005), head('...Like Glass!', GL, size=110), source('Cell, 2024', GL),
], **OUT)
a = A('S28')
BU, CK = a("But a book", -0.1), a('You can read', -0.1)
scene('S28', [
    place('library', '-', conf=0, tear=0, until=min(1, CK + 1.7 / a.sec)), X('animalbook', 1080, 500, at=a(0.2), until=CK - 0.02), place('kitchen', cake=0, at=CK),
    ch('ollie', 480, G, 330, [[0, 'happy'], [BU, 'thinking']], pose=[[0, 'armsUp'], [BU, 'shrug']], at=a(0.1), until=CK),
    ch('bo', 470, G, 330, [[CK, 'happy'], [a("You still don't"), 'sad']], pose=[[CK, 'point'], [a("You still don't"), 'shrug']], at=CK + 0.9 / a.sec, entrance='none', **CHEF), small('?', 1150, 700, a("You still don't", -0.05), 170, 'ink'),
    head('We Can Read It Now!', a('we can read', -0.1), size=96, until=BU - 0.005), head("But a Book Isn't an Animal", BU, 'paper', 88, until=CK - 0.005), head('Read a Recipe All Day...', CK + 0.02, 'ink', 88, until=a("You still don't", -0.1)), head('...Still No Cake!', a("You still don't", -0.05), 'ink', 100),
], **OUT)

# ================================================================ 6. The Goat That Died Out Twice
a = A('S29')
YS, WG = a('Yes', -0.1), a('A wild goat', -0.1)
scene('S29', [
    lab('window', until=min(1, WG + 1.7 / a.sec)), place('peaks', gx=ramp(WG, 1, 1180, 1300), walk=ramp(WG, 0.99, 1, 1), at=WG),
    ch('ollie', 560, G, 330, [[0, 'thinking'], [YS, 'excited']], pose=[[0, 'chin'], [YS, 'armsUp']], at=a(0.1), until=WG),
    head('Has It Ever Worked?', a(0.3), 'paper', 96, until=YS - 0.005), head('Yes! Once.', YS, size=120, until=WG - 0.005), head('A Wild Goat in Spain', WG + 0.03, size=96), name('Pyrenean ibex', 1240, a('mountains', -0.1), y=870),
], **OUT)
a = A('S30')
BF, SV = a('A branch', -0.1), a('But scientists', -0.1)
scene('S30', [
    place('peaks', gx=ramp(0, a('died', 0.2), 1300, 1470), walk=[[0, 1], [a('died', 0.2), 0]], fall=ramp(BF, a('fell on her', 0.4)), goat=ramp(a('fell on her', 0.2), a('fell on her', 0.7), 1, 0), sfx=[[a('A branch'), 'stretch', 4], [a('fell on her', 0.3), 'impact', 5]]),
    ch('stella', 480, G, 330, [[0, 'worried'], [BF, 'shocked'], [SV, 'proud']], pose=[[0, None], [BF, 'armsUp'], [SV, 'reach']], at=a(0.2), **COAT), X('dishcells', 800, 610, at=a('saved', -0.1), sfx=[[a('saved'), 'appear', 4]]),
    head('The Very Last One', a('the very last', -0.1), 'paper', 96, until=BF - 0.005), head('Then a Branch Fell', BF, 'flamingo', 92, until=SV - 0.005), head('But They Saved Her Cells', SV, size=88),
], **OUT)
a = A('S31')
BA, FT = a('And a baby', -0.1), a('For the first time', -0.1)
scene('S31', [
    place('clinic', 'window', lib='x009_', wx=330),
    ch('stella', 520, G, 340, [[0, 'neutral'], [BA, 'amazed'], [FT, 'excited']], pose=[[0, 'point'], [BA, 'armsUp'], [FT, 'armsUp']], entrance='none', **COAT),
    X('dishcells', 1180, 620, at=a(0.1), until=BA, scale=1.5), beast('ibex', 1180, 930, [[BA, 30], [a('was born', 0.3), 105]], c='#C99A6C', seed=5, young=True, at=BA, sfx=[[BA, 'reveal', 5]]),
    head('3 Years Later: a Clone', a('Three years', 0.1), 'paper', 88, until=BA - 0.005), head("It's a Baby!", BA, size=110, until=FT - 0.005), head('Gone... and Back Again!', FT, size=92), source('National Geographic, 2009', BA, color='ink'),
], **OUT)
a = A('S32')
LV = a('It lived', -0.1)
scene('S32', [
    place('clinic', 'window', lib='x009_', wx=330),
    beast('ibex', 1180, 930, 105, c='#C99A6C', seed=5, young=True, enter='none'), X('lungs', 1500, 560, sick=ramp(a('its lungs'), a('were sick', 0.5)), at=a('its lungs', -0.2), sfx=[[a('its lungs'), 'glide_down', 5]]),
    ch('stella', 520, G, 340, [[0, 'worried'], [LV, 'sad']], pose=[[0, 'hug'], [LV, None]], entrance='none', **COAT),
    head('But Its Lungs Were Sick', a(0.15), 'paper', 88, until=LV - 0.005), head('Only a Few Minutes', LV, 'paper', 96),
], **OUT)
a = A('S33')
GC, PL = a('And that was', -0.1), a("So what's", -0.1)
scene('S33', [
    place('peaks', gx=1250, walk=0, goat=ramp(GC, a('good cells', 0.3), 1, 0)),
    ch('ollie', 520, G, 330, [[0, 'sad'], [GC, 'worried'], [PL, 'thinking']], pose=[[0, None], [GC, 'shrug'], [PL, 'chin']], at=a(0.2)), ch('tess', 860, G, 400, [[PL, 'happy']], pose=[[PL, 'wave']], at=PL, entrance='none', **MAM(1)),
    head('It Died Out Twice', a(0.3), 'paper', 100, until=GC - 0.005), head('Even With Fresh Cells!', GC, 'paper', 92, until=PL - 0.005), head('So What About the Mammoth?', PL, size=88),
], **OUT)

# ================================================================ 7. The Trick
a = A('S34')
DE, LE = a("You don't start", -0.1), a('You start with a living', -0.1)
scene('S34', [
    place('dig', out=1, glow=0, until=min(1, LE + 1.7 / a.sec)), place('grove', n=2, at=LE),
    ch('ollie', 420, G, 330, [[0, 'excited'], [DE, 'neutral']], pose=[[0, 'point'], [DE, 'shrug']], at=a(0.1), until=LE), strike(1360, 660, 300, a('dead mammoth', -0.1), until=LE + 0.3 / a.sec),
    ch('kiki', 640, G, 380, [[LE, 'happy'], [a('elephant'), 'proud']], pose=[[LE, 'wave'], [a('elephant'), 'hips']], at=LE + 0.9 / a.sec, entrance='none', **ELE(0.8)),
    head("Here's the Trick", a(0.1), size=100, until=DE - 0.005), head('Not a Dead Mammoth...', DE, 'paper', 92, until=LE - 0.005), head('...but a Living Elephant!', LE + 0.02, size=92),
], **OUT)
a = A('S35')
NN = a('More than ninety', -0.1)
scene('S35', [
    place('library', 'book', conf=0, tear=0, read=1, two=ramp(0, a('almost the same'))),
    small('Mammoth', 520, 790, a('their books', 0.6), 56), small('Elephant', 1340, 790, a('their books', 0.8), 56),
    head('Almost the Same Book!', a('almost the same', -0.2), 'paper', 92, until=NN - 0.005), head('More Than 99% the Same!', NN, size=92), source('Colossal', NN),
], **OUT)
a = A('S36')
DF, H1, H2 = a('So that tiny', -0.1), a('Which ones make you hairy', -0.1), a('Which ones make you love', -0.1)
scene('S36', [
    place('library', 'book', two=1, read=1, hi=ramp(DF, a('still a lot', 0.4)), sfx=[[a('still a lot'), 'reveal', 4]]),
    small('Mammoth', 520, 790, 0, 56, enter='none'), small('Elephant', 1340, 790, 0, 56, enter='none'),
    ch('tess', 520, 1010, 200, [[H1, 'thinking'], [H2, 'love']], pose=[[H1, 'shrug'], [H2, 'armsUp']], at=H1, **MAM(1)), ch('kiki', 1340, 1010, 200, [[H1, 'confused']], pose=[[H1, 'chin']], at=H1 + 0.02, **ELE(0.4)),
    head('Still a Lot of Letters!', DF, size=92, until=H1 - 0.005), head('Which Ones Make You Hairy?', H1, 'paper', 88, until=H2 - 0.005), head('Which Ones Love the Snow?', H2, 'paper', 88),
], **OUT)
a = A('S37')
LK = a('And you look', -0.1)
scene('S37', [
    place('library', 'book', two=1, read=1, hi=[[0, 1], [a('side by side'), 0.35], [LK, 0.35], [a('that matter'), 1]]),
    small('Mammoth', 520, 790, 0, 56, enter='none'), small('Elephant', 1340, 790, 0, 56, enter='none'),
    X('lens', [[LK, 760], [LK + 0.16, 420], [min(1, LK + 0.3), 1200], [1, 1420]], [[LK, 470], [LK + 0.16, 400], [min(1, LK + 0.3), 560], [1, 420]], at=LK, sfx=[[LK, 'move', 3]]),
    head('1: Put Them Side by Side', a('side by side', -0.4), 'paper', 88, until=LK - 0.005), head('Find the Changes That Matter', LK, size=84),
], **OUT)
a = A('S38')
FX, SZ = a('and you fix', -0.1), a('The tool works', -0.1)
CUT = [FX + (0.97 - FX) * q / 5 for q in range(5)]
scene('S38', [
    place('cell', fix=[z for q, c0 in enumerate(CUT) for z in ([c0 + 0.03, q], [c0 + 0.09, q + 1])], sfx=[[c0 + 0.04, 'tick', 5] for c0 in CUT]),
    X('snip', [z for q, c0 in enumerate(CUT) for z in ([c0, 350 + 328 * q], [min(1, c0 + 0.1), 350 + 328 * q])], 370, s=125, at=a('fix', -0.7)),
    head('2: Take an Elephant Cell', a('elephant cell', -0.3), 'paper', 88, until=FX - 0.005), head('Fix the Letters, One by One', FX, size=84, until=SZ - 0.005), head('Like Tiny Scissors!', SZ, size=100),
], **OUT)
a = A('S39')
HD = a('And that is', -0.1)
scene('S39', [
    lab('window'),
    X('grow', 1220, 940, k=ramp(a('turn that cell'), a('baby elephant', 0.6)), coat=1, at=a(0.2), sfx=[[a('turn that cell'), 'glide_up', 4], [a('baby elephant'), 'reveal', 4]]),
    ch('stella', 560, G, 340, [[0, 'neutral'], [a('baby elephant'), 'love'], [HD, 'worried']], pose=[[0, 'point'], [a('baby elephant'), 'armsUp'], [HD, 'hug']], at=a(0.1), **COAT),
    head('3: From a Cell to a Baby', a('turn that cell', -0.3), 'paper', 88, until=HD - 0.005), head('The Really Hard Part!', HD, 'flamingo', 100),
], **OUT)

# ================================================================ 8. The Longest Wait
a = A('S40')
LO = a("That's longer", -0.1)
scene('S40', [
    place('grove', n=1, eve=0),
    ch('kiki', 620, G, 390, [[0, 'happy'], [a('two years'), 'tired'], [LO, 'proud']], pose=[[0, 'hug'], [a('two years'), 'shrug'], [LO, 'hips']], at=a(0.05), **ELE(0.4)),
    X('months', 1240, 420, n=ramp(a('pregnant'), a('two years', 0.4), 0, 22), at=a('pregnant', -0.3), sfx=[[a('pregnant'), 'tick', 4]]),
    head('Almost 2 Years!', a('almost two years', -0.1), size=110, until=LO - 0.005), head('Longer Than Any Other Mammal', LO, 'paper', 80),
], **OUT)
a = A('S41')
MU, MA, NB = a('Maybe an elephant', -0.1), a('Or maybe', -0.1), a('But nobody', -0.1)
scene('S41', [
    place('grove', n=1, until=min(1, MA + 1.7 / a.sec)), place('hall', at=MA),
    ch('kiki', 620, G, 390, [[0, 'confused'], [MU, 'happy']], pose=[[0, 'shrug'], [MU, 'wave']], entrance='none', until=MA, **ELE(0.4)),
    ch('stella', 480, G, 330, [[MA, 'excited'], [NB, 'worried']], pose=[[MA, 'point'], [NB, 'shrug']], at=MA + 0.9 / a.sec, entrance='none', **COAT),
    head('Who Carries the Baby?', a(0.2), 'paper', 96, until=MU - 0.005), head('An Elephant Mum?', MU, size=100, until=MA - 0.005), head('Or a Machine?', MA + 0.02, size=110, until=NB - 0.005), head('Nobody Has Built One This Big', NB, 'paper', 80),
], **OUT)
a = A('S42')
BL = a('But then the list', -0.1)
OFF = dict(hat=False, wear=[dict(t='x013_tie', at='face', dy=108 - 120 + 62, kind='long')])       # Reggie, the company
scene('S42', [
    place('office', 'window', lib='x013_'),
    X('cal', 900, 480, a='2028', b='2028', s=110, flip=0, at=a('The first plan')), X('list', 1500, 230, n=[[BL, 4], [a('got longer', 0.3), 8], [a('And longer', 0.4), 13], [min(1, a('And longer', 0.5, 1)), 17]], at=BL, sfx=[[a('got longer'), 'stretch', 4], [a('And longer'), 'stretch', 4], [a('And longer', 0, 1), 'stretch', 5]]),
    ch('reggie', 480, G, 330, [[0, 'proud'], [BL, 'worried'], [a('And longer'), 'shocked']], pose=[[0, 'point'], [BL, 'shrug'], [a('And longer'), 'armsUp']], at=a(0.1), **OFF),
    head('The First Plan: 2028', a('The first plan'), 'paper', 96, until=BL - 0.005), head('The List Got Longer...', BL, size=92, until=a('And longer', -0.1, 1)), head('...and Longer!', a('And longer', -0.05, 1), size=110),
], **OUT)
a = A('S43')
NW = a("Now it's", -0.1)
scene('S43', [
    place('office', 'window', lib='x013_'),
    X('list', 1500, 230, n=17, enter='none'), X('count', 960, 480, n=[[a('about sixty', -0.2), 0], [a('about sixty', 0.4), 60], [NW, 60], [a('a hundred and fifty', 0.4), 150]], at=a('about sixty', -0.3), sfx=[[a('about sixty'), 'tick', 4], [NW, 'rise', 5]]),
    ch('reggie', 480, G, 330, [[0, 'neutral'], [NW, 'shocked']], pose=[[0, None], [NW, 'armsUp']], entrance='none', **OFF),
    head('At First: About 60 Genes', a('about sixty', -0.2), 'paper', 88, until=NW - 0.005), head('Now: More Than 150!', NW, size=100), source('TIME, August 2026', NW, color='ink'),
], **OUT)
a = A('S44')
MB = a('Maybe', -0.1)
scene('S44', [
    place('office', 'window', lib='x013_'),
    X('cal', 1180, 500, a='2028', b='2030+', s2=88, s=130, flip=ramp(a('some time after', -0.2), a('some time after', 0.6)), at=a(0.2), sfx=[[a('some time after'), 'card', 5]]),
    ch('reggie', 480, G, 330, [[0, 'neutral'], [MB, 'confused']], pose=[[0, 'point'], [MB, 'shrug']], entrance='none', **OFF),
    head('Some Time After 2030...', a('some time after', -0.1), 'paper', 92, until=MB - 0.005), head('Maybe!', MB, size=130), badge(1180, 780, a('some time after', 0.3)),
], **OUT)

# ================================================================ 9. The Wolf Fight
a = A('S45')
TW, DW = a('In twenty', -0.1), a('Dire wolves', -0.1)
scene('S45', [
    place('news'),
    ch('reggie', 430, 1000, 440, [[0, 'neutral'], [TW, 'excited'], [DW, 'amazed']], pose=[[0, None], [TW, 'pointL'], [DW, 'armsUp']], at=a(0.1), **OFF),
    X('desk', 430, 790, at=0), beast('wolf', 1240, 690, ramp(TW, a('in the news', 0.4), 60, 105), c='#F4F6FC', seed=4, at=TW, sfx=[[TW, 'reveal', 5]]),
    head('Didn\'t They Already Do It?', a("Didn't they", 0.1), 'paper', 80, until=TW - 0.005), head('Big News in 2025', TW, 'paper', 92, until=DW - 0.005), head('Dire Wolves!', DW, size=120),
], **OUT)
a = A('S46')
CS, TB = a('And the company', -0.1), a("they're back", -0.15)
scene('S46', [
    place('steppe', 'snowfall', herd=0, until=min(1, CS + 1.7 / a.sec)), place('news', at=CS),
    beast('wolf', [[0, 760], [CS, 980]], 940, 165, c='#B9A48E', walk=1, seed=2, at=a(0.1), until=CS, sfx=[[a('Dire wolves'), 'fear', 4]]), beast('wolf', [[0, 1300], [CS, 1520]], 900, 120, c='#A08C7C', walk=1, seed=3, at=a(0.25), until=CS),
    *[ch(w, x, G, 230, [[CS, 'happy'], [TB, 'excited']], pose=[[CS, 'wave'], [TB, 'armsUp']], at=CS + (0.9 + 0.15 * i) / a.sec, entrance='none', **WOLF) for i, (w, x) in enumerate((('bo', 960), ('ollie', 1240), ('stella', 1520)))],
    ch('reggie', 430, G, 330, [[CS, 'proud'], [TB, 'excited']], pose=[[CS, 'pointL'], [TB, 'armsUp']], at=CS + 0.9 / a.sec, entrance='none', **OFF),
    head('Big Wolves of the Ice Age', a(0.15), size=88, until=CS - 0.005), head('3 White Pups', a('three white pups', -0.1), 'paper', 100, until=TB - 0.005), head('"They\'re Back!"', TB, size=110),
], **OUT)
a = A('S47')
CG = a('and changed about', -0.1)
scene('S47', [
    lab('window'),
    beast('wolf', 1250, 930, 170, seed=1, stripes=ramp(CG, a('twenty spots', 0.6)), at=a('they took cells', -0.2), sfx=[[a('they took cells'), 'appear', 4], [CG, 'rise', 4]]),
    ch('stella', 560, G, 340, [[0, 'thinking'], [a('they took'), 'neutral'], [CG, 'amazed']], pose=[[0, 'chin'], [a('they took'), 'point'], [CG, 'armsUp']], at=a(0.1), **COAT),
    head('A Normal Grey Wolf...', a('normal grey wolf', -0.2), 'paper', 92, until=CG - 0.005), head('...With About 20 Changes', CG, size=88), source('Scientific American, 2025', CG, color='ink'),
], **OUT)
a = A('S48')
NO, GW = a("That's not a dire", -0.1), a("That's a grey wolf", -0.1)
scene('S48', [
    lab('window'),
    beast('wolf', 1250, 930, 170, seed=1, stripes=1, enter='none'),
    ch('stella', 560, G, 340, [[0, 'neutral'], [a('hold on'), 'angry'], [GW, 'thinking']], pose=[[0, None], [a('hold on'), 'reach'], [GW, 'point']], entrance='none', **COAT), ch('bo', 250, G, 310, [[a('a lot of', -0.1), 'confused'], [NO, 'angry'], [GW, 'proud']], pose=[[a('a lot of', -0.1), 'shrug'], [NO, 'hips']], at=a('a lot of', -0.1), hat=False, wear=[dict(t='x014_coat', at='body')]),
    head('Hold On!', a('hold on', -0.1), 'flamingo', 130, until=NO - 0.005), head("That's Not a Dire Wolf", NO, 'paper', 88, until=GW - 0.005), head('A Grey Wolf With a Few Changes', GW, size=78),
], **OUT)
a = A('S49')
PN, HN, TH = a('If you paint', -0.1), a('And if you change', -0.1), a('A thousand', -0.1)
scene('S49', [
    place('paddock'),
    beast('horse', 1230, 930, 170, seed=1, stripes=[[PN, 0], [a('is it a zebra', 0.3), 0.36], [HN, 0.36], [a('a hundred stripes', 0.5), 0.7], [TH, 0.7], [min(1, a('A thousand', 0.7)), 1]], at=a(0.2), ident='zebra', sfx=[[PN, 'stretch', 4], [HN, 'stretch', 4], [TH, 'reveal', 4]]),
    ch('kiki', 640, G, 330, [[0, 'happy'], [PN, 'thinking'], [HN, 'confused'], [TH, 'shocked']], pose=[[0, 'wave'], [PN, 'reach'], [HN, 'shrug'], [TH, 'armsUp']], at=a(0.1)),
    head('A Fun Question!', a('fun question', -0.3), size=96, until=PN - 0.005), head('Is It a Zebra?', a('is it a zebra', -0.1), 'paper', 110, until=HN - 0.005), head('100 Stripes? 1,000?', HN, 'paper', 100),
], **OUT)
a = A('S50')
SM2 = a('Somebody has', -0.1)
scene('S50', [
    place('paddock', line=[[0.02, 0], [a(0.9), 1], [a('that tells'), 1], [a('that tells', 1.0), 0]]),
    beast('horse', 1230, 930, 170, seed=1, stripes=1, ident='zebra', enter='none'),
    ch('kiki', 640, G, 330, [[0, 'thinking'], [SM2, 'proud']], pose=[[0, 'chin'], [SM2, 'armsUp']], entrance='none'), 
    head('No Line in Nature', a('no line', -0.1), 'paper', 100, until=SM2 - 0.005), head('Somebody Chooses the Name!', SM2, size=88),
], **OUT)

# ================================================================ 10. Why Do It at All?
a = A('S51')
RS = a('Well, one reason', -0.1)
scene('S51', [
    place('tundra', 'house', snow=1, melt=0, gas=0, n=0),
    ch('ollie', 480, 540, 290, [[0, 'confused'], [RS, 'thinking'], [a('If you live'), 'happy']], pose=[[0, 'shrug'], [RS, 'point'], [a('If you live'), 'wave']], at=a(0.1), **FURHAT),
    head('Why a Hairy Elephant?', a('why would', 0.1), 'paper', 92, until=RS - 0.005), head('The Reason Is Under Your Feet', RS, size=80),
], **OUT)
a = A('S52')
ML, WM2 = a('If it melts', -0.1), a('And that warms', -0.1)
scene('S52', [
    place('tundra', 'house', snow=ramp(ML, a('the plants rot'), 1, 0), melt=ramp(ML, a('the plants rot', 0.6)), gas=ramp(a('the plants rot'), WM2), n=0, sfx=[[ML, 'glide_down', 4], [a('the plants rot'), 'rumble', 3]]),
    ch('ollie', 480, [[0, 540], [ML, 540], [a('the plants rot'), 622]], 290, [[0, 'neutral'], [ML, 'worried'], [WM2, 'scared']], pose=[[0, 'point'], [ML, 'hug'], [WM2, 'armsUp']], entrance='none', **FURHAT),
    small('Frozen Ground, Full of Old Plants', 960, 975, a("it's full", -0.1), 54, until=ML),
    head('Frozen Ground', a(0.2), 'paper', 96, until=ML - 0.005), head('If It Melts, the Plants Rot', ML, size=84, until=WM2 - 0.005), head('That Warms the Whole Planet!', WM2, 'flamingo', 82),
], **OUT)
a = A('S53')
BL2, ST2, CD = a('It keeps', -0.1), a('But big animals', -0.1), a('And then the cold', -0.1)
scene('S53', [
    place('tundra', '-', snow=[[0, 0], [a(1.2), 1], [ST2, 1], [a('stamp it flat', 0.7), 0.25]], melt=ramp(0, a(1.2), 1, 0), gas=ramp(0, a(0.7), 1, 0), warm=ramp(BL2, a('ground warm', 0.3)), cold=ramp(CD, min(1, a('gets in', 0.4))), n=[[0, 0], [ST2, 0], [a('stamp it flat', 0.1), 5]], stamp=[[0, 0], [ST2, 0], [a('stamp it flat'), 1], [CD, 1], [CD + 0.08, 0]], sfx=[[a('stamp it flat'), 'step', 6], [CD, 'glide_down', 5]]),
    small('Warm', 960, 985, BL2, 80, 'lemon', until=CD), small('Cold!', 960, 985, CD + 0.02, 80, 'paper'),
    head('Snow Is Like a Blanket', a('snow is', -0.1), 'paper', 88, until=ST2 - 0.005), head('Big Animals Stamp It Flat!', ST2, size=84, until=CD - 0.005), head('And the Cold Gets In', CD, 'paper', 96),
], **OUT)
a = A('S54')
HB, NM = a('With horses', -0.1), a('Not mammoths', -0.1)
scene('S54', [
    place('tundra', '-', snow=0.25, warm=ramp(0, a(1.2), 1, 0), cold=ramp(0, a(1.0), 1, 0), n=[[0, 5], [a(1.2), 0], [HB, 0], [a('bison', 0.4), 4]], stamp=0, melt=0),
    ch('reggie', 250, 590, 300, [[0, 'happy'], [HB, 'proud'], [NM, 'neutral']], pose=[[0, 'wave'], [HB, 'point'], [NM, 'shrug']], at=a(0.1), **FURHAT), ch('bo', 640, 590, 270, [[0, 'happy'], [NM, 'confused']], pose=[[0, 'point'], [HB, 'armsUp'], [NM, 'shrug']], at=a('and son', -0.2), entrance='none', **FURHAT),
    name('Sergey Zimov', 250, a('a father', -0.1), y=664), name('Nikita Zimov', 640, a('and son', 0.1), y=664),
    head('Already Testing the Idea', a('already testing', -0.2), 'paper', 88, until=HB - 0.005), head('With Horses and Bison', HB, size=92, until=NM - 0.005), head('Not Mammoths!', NM, 'paper', 100), source('Scientific Reports, 2020', a('already testing')),
], **OUT)
a = A('S55')
ON = a('And one baby', -0.1)
scene('S55', [
    place('tundra', '-', snow=0.25, melt=0, warm=0, cold=0, n=ramp(0, a(0.9), 4, 0), nm=[[0, 0], [a('huge herds', -0.6), 0], [a('huge herds', 0.5), 7], [ON, 7], [ON + 0.16, 0]], stamp=0, sfx=[[a('huge herds'), 'rumble', 5]]),
    beast('mammoth', 960, 590, 46, c='#A86C48', at=ON + 0.12, seed=6, sfx=[[ON + 0.12, 'appear', 4]]),
    head("You'd Need Huge Herds", a('huge herds', -0.3), 'paper', 92, until=ON - 0.005), head('1 Baby Is Not a Herd!', ON, size=96),
], **OUT)
a = A('S56')
VA, RL = a('The same company', -0.1), a('Real ones', -0.1)
scene('S56', [
    place('grove', n=ramp(VA, a('baby elephants', 0.2), 0, 2), kid=0),
    X('syringe', 1000, 430, s=130, at=a('vaccine', -0.3), until=RL, sfx=[[a('vaccine'), 'appear', 5]]), beast('elephant', 880, 945, 82, c='#A6B2D0', seed=9, at=a('baby elephants', -0.2), sfx=[[a('baby elephants'), 'reveal', 4]]),
    ch('tess', 500, G, 340, [[0, 'thinking'], [VA, 'happy'], [RL, 'love']], pose=[[0, 'chin'], [VA, 'point'], [RL, 'armsUp']], at=a(0.1), wear=[dict(t='x013_stetho', at='face', dy=158 - 120 + 66)]),
    head('The Better Reason: the Tools', a('might be the tools', -0.5), 'paper', 80, until=VA - 0.005), head('A Vaccine for Baby Elephants', VA, size=80, until=RL - 0.005), head('Real Ones, Living Today!', RL, size=92),
], **OUT)

# ================================================================ 11. The Trouble
a = A('S57')
FI = a('There are only', -0.1)
scene('S57', [
    place('grove', n=ramp(FI, a('fifty thousand', 0.3), 5, 1), eve=ramp(a('in danger'), a('themselves', 0.5), 0, 0.7), kid=0),
    ch('kiki', 520, G, 370, [[0, 'neutral'], [a('in danger'), 'worried'], [FI, 'sad']], pose=[[0, None], [a('in danger'), 'hug']], at=a(0.1), **ELE(0.2)),
    head("They're in Danger Too", a('in danger', -0.2), 'flamingo', 92, until=FI - 0.005), head('Around 50,000 Left', FI, 'paper', 100), source('Our World in Data', FI),
], **OUT)
a = A('S58')
NOO = a('A lot of people', -0.1)
scene('S58', [
    place('grove', n=1, eve=0.7),
    ch('kiki', 700, G, 390, [[0, 'tired'], [NOO, 'worried']], pose=[[0, 'hug'], [NOO, 'shrug']], entrance='none', **ELE(0.2)), X('thought', 1230, 480, at=a('strange babies', -0.2), sfx=[[a('strange babies'), 'appear', 3]]),
    head('Should They Carry Them?', a(0.2), 'paper', 88, until=NOO - 0.005), head('Many People Say No!', NOO, 'flamingo', 96),
], **OUT)
a = A('S59')
LN, TC = a('They learn', -0.1), a('Who would teach', -0.1)
scene('S59', [
    place('grove', n=[[0, 1], [a('a family'), 4], [TC, 4], [TC + 0.1, 0]], eve=[[0, 0.7], [0.2, 0.2], [TC, 0.2], [min(1, TC + 0.3), 0.8]], kid=ramp(LN, a('from their mums'))),
    ch('tess', 560, G, 330, [[TC, 'sad'], [a('to be a mammoth'), 'worried']], pose=[[TC, 'shrug'], [a('to be a mammoth'), 'hug']], at=TC, **MAM(1)),
    head('Elephants Need a Family', a('need a family', -0.2), 'paper', 88, until=TC - 0.005), head('Who Would Teach a Mammoth?', TC, size=84),
], **OUT)
a = A('S60')
SW = a("It's forest", -0.1)
scene('S60', [
    place('steppe', warm=ramp(a('mostly gone'), a('endless grass')), forest=ramp(a('endless grass'), a('forest', 0.6)), swamp=ramp(a('swamp', -0.3), min(1, a('swamp now', 0.6))), herd=0, sfx=[[SW, 'stretch', 4], [a('swamp'), 'glide_down', 4]]),
    ch('tess', 960, G, 380, [[0, 'happy'], [a('mostly gone'), 'worried'], [SW, 'shocked']], pose=[[0, 'hips'], [a('mostly gone'), 'shrug'], [SW, 'armsUp']], at=a(0.1), **MAM(1)),
    head('The Cold, Endless Grass?', a('The cold', -0.1), 'paper', 88, until=SW - 0.005), head('Now: Forest and Swamp', SW, size=92),
], **OUT)
a = A('S61')
scene('S61', [
    place('grove', n=ramp(a('on the animals'), min(1, a('still have', 0.3)), 1, 5), eve=0, kid=1),
    ch('bo', 480, G, 320, [[0, 'neutral'], [a('spend the money'), 'proud'], [a('we still have'), 'love']], pose=[[0, None], [a('spend the money'), 'point'], [a('we still have'), 'armsUp']], at=a(0.05), **COAT),
    head('Help the Animals We Still Have!', a('spend the money', -0.1), size=78),
], **OUT)

# ================================================================ 12. So, Could We?
a = A('S62')
NN2, TN = a('No.', -0.15), a('Its book', -0.1)
scene('S62', [
    place('library', tear=ramp(TN, a('is torn', 0.6)), read=1, conf=ramp(a('and nobody'), min(1, a('clone it', 0.5)), 0, 0.96)),
    ch('ollie', 440, G, 330, [[0, 'thinking'], [NN2, 'sad'], [TN, 'neutral']], pose=[[0, 'chin'], [NN2, 'shrug'], [TN, 'point']], at=a(0.1)),
    head('The Real Woolly Mammoth?', a('the real', -0.1), 'paper', 88, until=NN2 - 0.005), head('No.', NN2, 'flamingo', 150, until=TN - 0.005), head('Its Book Is Torn', TN, 'paper', 100),
], **OUT)
a = A('S63')
MY, WK2 = a('Maybe', -0.1), a('But it could', -0.1)
scene('S63', [
    place('steppe', 'snowfall', warm=0),
    beast('elephant', 1200, 930, 175, coat=ramp(a('hairy elephant', -0.2), a('hairy elephant', 0.7)), seed=2, at=a(0.1), sfx=[[a('hairy elephant'), 'stretch', 5]]),
    ch('ollie', 480, G, 330, [[0, 'thinking'], [MY, 'happy'], [WK2, 'excited']], pose=[[0, 'chin'], [MY, 'shrug'], [WK2, 'armsUp']], at=a(0.1)),
    head('A Hairy Elephant?', a('hairy elephant', -0.2), 'paper', 96, until=MY - 0.005), head('Maybe!', MY, size=140, until=WK2 - 0.005), head('It Could Work', WK2, size=100),
], **OUT)
a = A('S64')
SN2, CT = a('It would be', -0.1), a('An elephant in', -0.1)
scene('S64', [
    place('salon', 'rack'),
    ch('kiki', 760, G, 390, [[0, 'neutral'], [SN2, 'happy'], [CT, 'proud'], [a('mammoth costume'), 'excited']], pose=[[0, None], [SN2, 'shrug'], [a('mammoth costume'), 'armsUp']], at=a(0.05), hat=False, wear=[dict(t='x014_eleears', at='face', behind=True, flap=0.3), dict(t='x014_fur', at='body', f=ramp(CT, a('costume'))), dict(t='x014_tusks', at='face', g=ramp(a('in a'), a('costume', 0.3)))]),
    head('Not the Old Mammoth', a(0.3), 'paper', 92, until=SN2 - 0.005), head('Something New', SN2, size=100, until=CT - 0.005), head('An Elephant in a Costume!', CT, size=88),
], **OUT)
a = A('S65')
HO, HN2 = a('How much of it', -0.1), a('And how much', -0.1)
scene('S65', [
    place('news'),
    beast('wolf', 1240, 690, 105, c='#F4F6FC', seed=4, at=a(0.1), until=a('ask one', -0.1)), small('?', 1240, 510, a('ask one', 0.1), 300, 'ink', until=HO),
    X('oldnew', 1240, 510, a=ramp(HO, a('is old', 0.1)), b=ramp(HN2, a('brand new')), at=HO, sfx=[[HO, 'move', 3], [HN2, 'move', 4]]),
    ch('ollie', 480, G, 330, [[0, 'happy'], [a('ask one'), 'proud'], [HO, 'thinking'], [HN2, 'excited']], pose=[[0, 'wave'], [a('ask one'), 'point'], [HO, 'chin'], [HN2, 'pointL']], at=a(0.1)),
    head('"An Animal Is Back!"', a('an animal is', -0.1), 'paper', 96, until=a('ask one', -0.1)), head('Ask 1 Question', a('ask one'), size=100, until=HO - 0.005), head('How Much Is Old or New?', HO, size=88),
], **OUT)
a = A('S66')
OF, PH = a('Tess, you can', -0.1), a('Phew', -0.1)
scene('S66', [
    place('salon', 'rack'),
    ch('tess', 760, G, 400, [[0, 'tired'], [OF, 'happy'], [PH, 'love']], pose=[[0, None], [OF, 'armsUp'], [PH, 'hips']], at=a(0.05), **MAM([[0, 1], [a('take it off'), 1], [a('take it off', 0.9), 0]])),
    ch('ollie', 1180, G, 320, [[OF, 'happy'], [PH, 'excited']], pose=[[OF, 'wave'], [PH, 'armsUp']], at=OF),
    head('Speaking of Costumes...', a(0.1), 'paper', 88, until=OF - 0.005), head('Take It Off, Tess!', OF, size=100, until=PH - 0.005), head('Phew!', PH, size=140),
], **OUT)
end_screen('S67', who=('ollie', 'tess'), videos='watch another video', first=[(None, 'Which Animal Would\nYou Bring Back?'), ('Tell me', 'Tell Me\nin the Comments!')])
end_sky()

# ---------------------------------------------------------------- write
finish_places()
merge_captions([
    ('S09', 'The Coat', 'Thick, Long', 'The Coat: Thick and Shaggy!'),
    ('S10', 'Even Its', 'It Worked', 'Special Blood, Fine in the Cold!'),
    ('S17', 'We Only Just', 'But We Have', 'Just Missed Them, but We Have Frozen Ones!'),
    ('S41', 'Who Carries', 'An Elephant', 'Who Carries It? An Elephant Mum?'),
    ('S48', "That's Not", 'A Grey Wolf', 'A Grey Wolf With a Few Changes'),
    ('S55', "You'd Need", '1 Baby', '1 Baby Is Not a Herd!'),
    ('S62', 'No.', 'Its Book', 'No. Its Book Is Torn'),
])
fit_captions()
finish_checked(expect=[f'S{i:02d}' for i in range(1, 68)])
