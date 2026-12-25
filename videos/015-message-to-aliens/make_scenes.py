"""Writes scenes.json for video 015 (the message to aliens). Times are fractions of each scene.

Run: python3 videos/015-message-to-aliens/make_scenes.py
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
ANT_DY = {'kiki': -42, 'tess': -46}
HAT = {'stella': (96, 30), 'bo': (72, 70), 'reggie': (54, 50), 'ollie': (80, 54), 'kiki': (70, 26), 'tess': (104, 34)}
FACE = {'stella': 144, 'bo': 122, 'reggie': 108, 'ollie': 128, 'kiki': 130, 'tess': 158}
def ALIEN(who, *extra): return dict(hat=False, wear=[dict(t='x015_antenna', at='head', dy=ANT_DY[who], scale=1.0), *extra])   # Kiki and Tess, the aliens
def specs(who): return dict(t='x013_specs', at='face', dy=FACE[who] - 126)
def tie(who, **k): return dict(t='x013_tie', at='face', dy=FACE[who] - 58, kind='long', **k)
def beard(who, g): return dict(t='x015_beard', at='face', dy=FACE[who] - 96, scale=0.62, g=g)
DRAKE = dict(hat=False, wear=[specs('ollie'), tie('ollie', color='flamingo')])             # Ollie, Frank Drake
RYLE = dict(hat=False, wear=[tie('reggie')])                                               # Reggie, Martin Ryle

# ---------------------------------------------------------------- helpers
OUT = dict(floor=False)     # every place brings its own ground
G = 960                     # where the cast stands


def X(name, x, y, **k): return dict(t=k.pop('lib', 'x015_') + name, x=x, y=y, enter=k.pop('enter', 'fade'), **k)
def place(name, *items, **k):
    """A full-frame place; items: the furniture to draw (none given = the place's usual furniture, '-' = none)."""
    if items: k['items'] = [i for i in items if i != '-']
    lib = k.pop('lib', 'x015_'); return dict(t=lib + name, x=960, y=540, ident=k.pop('ident', 'place-' + name), enter='iris', **k)
def small(s, x, y, at=0, size=46, color='paper', **k): return tx(s, x, y, size, color, at=at, **k)
def head(s, at=0, color='lemon', size=76, y=120, **k):
    """Heading, kept clear of the chapter label on the left."""
    return tx(s, k.pop('x', 980), y, min(size, int(980 / (0.53 * max(map(len, s.split('\n')))))), color, at=at, **k)
def name(s, x, at, y=1022, **k): return name_tag(s, x, y, at=at, **k)
def strike(x, y, s, at, **k): return dict(t='strike', x=x, y=y, s=s, at=at, sfx=[[at, 'tick', 3]], **k)
def ramp(p, q, v0=0, v1=1): return [[p, v0], [q, v1]]
def source(s, at, **k): return dict(cap(s, at=at), **k)
PX, PY = 1010, 490          # the middle of the light panel in the hall
def part(r0, r1, c0, c1, cell, x=PX, y=PY, **k): return X('part', x, y, r0=r0, r1=r1, c0=c0, c1=c1, cell=cell, **k)
def person(cell, x=PX, y=PY, **k): return part(46, 54, 6, 14, cell, x, y, **k)
REGION = dict(nums=(0, 3, 0, 22), atoms=(5, 9, 9, 13), part2=(11, 29, 0, 22), part3=(26, 45, 2, 20), pop=(48, 53, 16, 22), height=(45, 54, 0, 4), human=(46, 54, 6, 14),
              part5=(56, 59, 2, 22), planets=(56, 59, 6, 22), part6=(60, 72, 0, 22), dna=(26, 45, 9, 12))
_last = [None]


def letter(hl='', at0=0, lit=7, color=1, **k):
    """The whole letter in its golden frame on the right of the hall; hl = the part with a glowing box around it (the box glides from part to part)."""
    out = [X('grid', 1690, 480, cell=10.2, lit=lit, color=color, off=0.4, ident='letter', **k)]
    if hl:
        new = REGION[hl]; old = _last[0] or new; q = min(1, at0 + 0.12)
        out.append(X('frame', 1690, 480, cell=10.2, ident='lframe', k=1 if _last[0] else ramp(at0, q), **{n: (b if a == b else [[0, a], [at0, a], [q, b]]) for n, a, b in zip(('r0', 'r1', 'c0', 'c1'), old, new)}))
    _last[0] = REGION.get(hl)
    return out
def env(x, y, s=1, **k): return X('envelope', x, y, s=s, **k)


# ================================================================ 1. Hello, Aliens!
a = A('S01')
RE = a('A real one', -0.1)
scene('S01', [
    place('arecibo', beam=ramp(a('sent', -0.2), a('to aliens', 0.4)), glow=ramp(a(0.3), a('sent'))),
    ch('ollie', 330, G, 320, [[0, 'amazed'], [RE, 'excited']], pose=[[0, 'point'], [RE, 'armsUp']], entrance='none'),
    ch('stella', 600, G, 310, [[0, 'happy'], [RE, 'love']], pose=[[0, 'wave'], [RE, 'armsUp']], entrance='peek', at=a(0.1)),
    head('1974', a(0.1), size=130, until=a('sent') - 0.005), head('A Letter to Aliens!', a('sent'), 'paper', 100, until=RE - 0.005), head('A Real One!', RE, size=120),
], **OUT)
a = A('S02')
MP, RC = a('A map', -0.1), a('Even the recipe', -0.1)
scene('S02', [
    place('space', '-'),
    env(960, 800, 1.35, trail=0, open=ramp(a(0.1), a('a drawing')), at=0),
    person(30, 500, 470, at=a('a drawing', -0.1), pulse=True, c='flamingo', sfx=[[a('a drawing'), 'appear', 4]]),
    X('planets', 980, 440, w=760, k=ramp(MP, a('where we live', 0.2), 0, 10), lift=ramp(a('we live'), a('we live', 0.6)), at=MP, scale=0.62, sfx=[[MP, 'move', 4]]),
    X('helix', 1480, 470, h=340, w=170, k=ramp(RC, a('for life', 0.3)), at=RC, sfx=[[RC, 'glide_up', 4]]),
    small('A Person', 500, 670, a('a drawing'), 50, until=.999), small('A Map', 980, 570, MP, 50), small('The Recipe for Life', 1480, 700, RC, 50),
    ch('kiki', 330, 960, 230, [[0, 'happy'], [MP, 'amazed'], [RC, 'excited']], pose=[[0, 'point'], [RC, 'armsUp']], motion='float', at=a(0.1)),
    ch('ollie', 1600, 960, 230, [[0, 'happy'], [RC, 'amazed']], pose=[[0, 'pointL'], [RC, 'armsUp']], motion='float', at=a(0.2)),
    head("What's Inside?", a(0.1), size=96),
], **OUT)
a = A('S03')
ST, WO = a('And when it started', -0.1), a('stood up', -0.05)
scene('S03', [
    place('tentin', sound=ramp(a('as a sound', -0.1), a('as a sound', 0.3))),
    ch('tess', [[0, 700], [WO, 700], [1, 1560]], [[0, 906], [WO, 906], [min(1, WO + .03), 960]], 270, [[0, 'happy'], [ST, 'amazed'], [WO, 'shocked']], pose=[[0, None], [ST, 'armsUp'], [WO, 'point']], motion=[[0, 'idle'], [WO, 'walk']], at=a(0.05)),
    ch('reggie', [[0, 940], [WO, 940], [1, 1800]], [[0, 906], [WO, 906], [min(1, WO + .03), 960]], 280, [[0, 'happy'], [ST, 'amazed'], [WO, 'excited']], pose=[[0, 'hips'], [WO, 'point']], motion=[[0, 'idle'], [WO, 'walk']], at=a(0.15)),
    ch('kiki', [[0, 1180], [WO, 1180], [1, 2060]], [[0, 906], [WO, 906], [min(1, WO + .03), 960]], 270, [[0, 'happy'], [ST, 'amazed'], [WO, 'excited']], pose=[[0, None], [ST, 'armsUp'], [WO, 'point']], motion=[[0, 'idle'], [WO, 'walk']], at=a(0.25)),
    head('A Big Party', a('a big party', -0.2), size=100, until=a('as a sound', -0.1) - 0.005), head('The Letter as a Sound', a('as a sound', -0.1), 'paper', 88, until=WO - 0.005), head('...and They Walked Out!', WO, size=88),
    source('Cornell Chronicle, 1999', ST, color='ink'),
], **OUT)
a = A('S04')
WE = a('They went outside', -0.1); TE = a('the giant telescope', -0.1)
scene('S04', [
    place('arecibo', beam=ramp(a('that was sending', -0.1), a('into space', 0.2)), glow=ramp(TE, a('that was sending'))),
    ch('kiki', [[0, 300], [a('outside', 0.6), 680]], G, 270, [[0, 'excited'], [TE, 'amazed']], pose=[[0, None], [TE, 'point']], motion=[[0, 'walk'], [a('outside', 0.6), 'idle']], entrance='walk'),
    ch('reggie', [[0, 100], [a('outside', 0.6), 420]], G, 290, [[0, 'happy'], [TE, 'love']], pose=[[0, None], [TE, 'armsUp']], motion=[[0, 'walk'], [a('outside', 0.6), 'idle']], entrance='walk'),
    ch('tess', [[0, -160], [a('outside', 0.6), 170]], G, 270, [[0, 'happy'], [TE, 'amazed']], pose=[[0, None], [TE, 'armsUp']], motion=[[0, 'walk'], [a('outside', 0.6), 'idle']], entrance='none'),
    head("They Weren't Angry...", a(0.2), 'paper', 88, until=WE - 0.005), head('They Went to Watch!', WE, size=96),
], **OUT)
a = A('S05')
SO = a('And some of', -0.1)
scene('S05', [
    place('space', 'earth', ex=330, ey=700, es=150),
    env([[0, 560], [1, 1330]], [[0, 560], [1, 400]], 0.95, a=-14, trail=1, ident='envA'),
    ch('ollie', 960, 930, 260, [[0, 'excited'], [SO, 'worried'], [a('already wrong'), 'shocked']], pose=[[0, 'point'], [SO, 'chin'], [a('already wrong'), 'armsUp']], motion='float', at=a(0.1)),
    head('Still Flying, Right Now!', a('still flying', -0.2), size=92, until=SO - 0.005), head('...and Already Wrong?', SO, 'flamingo', 92),
], **OUT)
a = A('S06')
Q2, Q3, OP = a('What did we get wrong', -0.1), a('And has anybody', -0.1), a("Let's open", -0.1)
scene('S06', [
    place('space', '-'),
    env([[0, 1330], [0.16, 960], [1, 960]], [[0, 400], [0.16, 560], [1, 560]], [[0, 0.95], [0.16, 1.3], [OP, 1.3], [min(1, a('the letter', 0.4)), 1.7]], a=-14, trail=ramp(0, 0.12, 1, 0), ident='envA', open=ramp(OP, a('the letter', 0.3)), sfx=[[a('the letter'), 'reveal', 5]]),
    ch('stella', 400, 900, 290, [[0, 'thinking'], [OP, 'excited']], pose=[[0, 'chin'], [OP, 'armsUp']], motion='float', at=a(0.1)),
    ch('bo', 1520, 900, 280, [[Q2, 'worried'], [OP, 'excited']], pose=[[Q2, 'shrug'], [OP, 'armsUp']], motion='float', at=Q2), ch('kiki', 1560, 430, 200, [[Q3, 'amazed'], [OP, 'excited']], pose=[[Q3, 'wave'], [OP, 'armsUp']], motion='float', entrance='float', at=Q3),
    head('What Did We Say?', a('what did we tell'), size=96, until=Q2 - 0.005), head('What Did We Get Wrong?', Q2, 'paper', 88, until=Q3 - 0.005), head('Has Anybody Answered?', Q3, size=88, until=OP - 0.005), head("Let's Open It!", OP, 'paper', 110),
], **OUT)

# ================================================================ 2. The Giant Ear
a = A('S07')
BG = a('A radio telescope', -0.1)
scene('S07', [
    place('arecibo', build=ramp(a(0.2), a('inside a hole', 0.5))),
    ch('stella', 380, G, 320, [[0, 'happy'], [BG, 'amazed']], pose=[[0, 'wave'], [BG, 'point']], at=a(0.1)),
    head('Arecibo, Puerto Rico', a(0.2), size=92, until=BG - 0.005), head('Built in a Hole in the Hills!', BG, 'paper', 88),
], sfx=[[a('they built it'), 'rise', 4]], **OUT)
a = A('S08')
FO = a('You could fit', -0.1)
scene('S08', [
    place('arecibo', foot=ramp(FO, a('football fields', 0.7))),
    ch('stella', 380, G, 320, [[0, 'proud'], [FO, 'excited']], pose=[[0, 'hips'], [FO, 'armsUp']], entrance='none'),
    head('The Biggest Dish on Earth', a('no single dish', -0.1), size=88, until=FO - 0.005), head('Whole Football Fields!', FO, 'paper', 92),
    source('Astronomy.com, 2022', a('no single dish'), color='ink'),
], sfx=[[a('football fields', 0.15 * i), 'card', 3] for i in range(4)], **OUT)
a = A('S09')
LI, PL = a('And most days', -0.1), a('To planets', -0.1)
scene('S09', [
    place('arecibo', foot=ramp(0, 0.09, 1, 0), ear=ramp(LI, a('to listen'))),
    ch('bo', 420, G, 340, [[0, 'happy'], [LI, 'thinking'], [PL, 'amazed']], pose=[[0, 'wave'], [LI, 'chin'], [PL, 'point']], at=a(0.05)),
    X('planet', 150, 330, r=58, color='tangerine', at=PL, sfx=[[PL, 'appear', 3]]), X('planet', 330, 420, r=26, color='#C8B8A8', at=a('to asteroids', -0.05), sfx=[[a('to asteroids'), 'tick', 3]]), X('planet', 460, 300, r=30, color='lemon', star=True, at=a('to dead stars', -0.05), sfx=[[a('tick like', 0.35 * i), 'tick', 3] for i in range(3)]),
    head('Meet Bo!', a(0.1), size=110, until=LI - 0.005), head('His Job Is to Listen', LI, 'paper', 92, until=PL - 0.005), head('Planets, Asteroids, Dead Stars', PL, size=80),
], **OUT)
a = A('S10')
SH = a('So now', -0.1)
scene('S10', [
    place('arecibo', ear=ramp(0, 0.09, 1, 0), box=ramp(a('a powerful', -0.2), a('radio transmitter', 0.3)), glow=ramp(a('radio transmitter', 0.2), SH), beam=ramp(a('shout', -0.1), a('shout', 0.6))),
    ch('bo', 420, G, 340, [[0, 'happy'], [a('a powerful'), 'amazed'], [SH, 'excited']], pose=[[0, None], [a('a powerful'), 'point'], [SH, 'armsUp']], entrance='none'),
    head('A Powerful New Transmitter', a('a powerful', -0.1), 'paper', 84, until=SH - 0.005), head('Now It Can Shout!', SH, size=104),
], sfx=[[a('a powerful'), 'rise', 4], [a('shout'), 'zap', 5]], **OUT)
a = A('S11')
SA = a('You say hello', -0.1)
scene('S11', [
    place('arecibo', n=ramp(0, a('loudest voice', 0.5)), glow=[[0, 1], [0.12, 0], [SA, 0], [a('hello', 0.2), 1]], beam=[[0, 1], [0.12, 0], [a('hello', -0.1), 0], [a('to the stars', 0.2), 1]]),
    ch('bo', 420, G, 340, [[0, 'thinking'], [SA, 'excited']], pose=[[0, 'chin'], [SA, 'armsUp']], entrance='none'), ch('stella', 690, G, 290, [[0, 'happy'], [SA, 'love']], pose=[[0, None], [SA, 'wave']], entrance='peek', at=a(0.2)),
    head('The Loudest Voice on Earth', a('the loudest', -0.1), 'paper', 84, until=SA - 0.005), head('Hello, Stars!', SA, size=120),
], **OUT)
a = A('S12')
OS = a('Earth outshone', -0.1)
scene('S12', [
    place('space', 'star', cx=1480, cy=500),
    X('shine', 600, 500, r=150, k=ramp(OS, a('the sun', 0.3)), at=OS, ident='shine', sfx=[[OS, 'reveal', 5]]), X('globe', 600, 500, r=150),
    small('Earth', 600, 870, a(0.3), 60), small('The Sun', 1480, 660, a('the sun', -0.1), 60),
    ch('ollie', 1080, 940, 240, [[0, 'happy'], [OS, 'amazed']], pose=[[0, 'point'], [OS, 'armsUp']], motion='float', at=a(0.15)),
    head('Almost 3 Minutes', a('almost three', -0.1), 'paper', 96, until=OS - 0.005), head('Brighter Than the Sun!', OS, size=92), source('On that one radio channel. Frank Drake, 1974', OS),
], **OUT)

# ================================================================ 3. A Letter to a Stranger
a = A('S13')
W1, W2, W3 = a("They don't know your words", -0.1), a("They don't know your letters", -0.1), a('They may not', -0.1)
scene('S13', [
    place('study', 'board', 'window', 'shelf'),
    ch('ollie', 420, G, 330, [[0, 'thinking'], [W1, 'worried'], [W3, 'shocked']], pose=[[0, 'chin'], [W1, 'shrug'], [W3, 'armsUp']], at=a(0.05), **DRAKE),
    small('Hello!', 1180, 460, a(0.4), 170, 'paper', until=W2), strike(1180, 460, 330, a('words'), until=W2),
    small('A B C', 1180, 460, W2, 190, 'lemon', until=W3), strike(1180, 460, 330, a('letters'), until=W3),
    X('eyes', 1180, 460, scale=1.4, at=W3, sfx=[[W3, 'appear', 4]]), strike(1180, 460, 330, a('eyes')),
    head('What Do You Write?', a('what do you', -0.1), size=96, until=W1 - 0.005), head('No Words...', W1, 'paper', 100, until=W2 - 0.005), head('No Letters...', W2, 'paper', 100, until=W3 - 0.005), head('Maybe No Eyes!', W3, 'flamingo', 100),
], **OUT)
a = A('S14')
DR = a("he's playing", -0.1)
scene('S14', [
    place('study', 'desk', 'window', 'shelf'),
    ch('ollie', 620, G, 360, [[0, 'happy'], [DR, 'proud']], pose=[[0, 'wave'], [DR, 'hips']], entrance='none', **DRAKE), name('Frank Drake', 620, a('Frank Drake', -0.1)),
    env(1180, 560, 1.1, trail=0, at=a('who wrote', -0.1), sfx=[[a('who wrote'), 'appear', 4]]),
    head('This Is Ollie!', a(0.1), size=100, until=DR - 0.005), head('Today: Frank Drake', DR, 'paper', 92, until=a('who wrote') - 0.005), head('He Wrote Most of the Letter', a('who wrote'), size=84),
], **OUT)
a = A('S15')
AN = a('Anybody who', -0.1)
scene('S15', [
    place('study', 'board', 'window', 'shelf'),
    ch('ollie', 420, G, 330, [[0, 'thinking'], [a('an idea'), 'excited'], [AN, 'proud']], pose=[[0, 'chin'], [a('an idea'), 'armsUp'], [AN, 'point']], entrance='none', **DRAKE),
    X('count', 1180, 620, k=ramp(a('can build'), a('can count', 0.4), 0, 10), g=84, q=32, at=AN, sfx=[[a('can count', -0.9 + 0.25 * i), 'step', 3] for i in range(4)]),
    head('He Had an Idea!', a('an idea', -0.3), size=100, until=AN - 0.005), head('Everybody Can Count!', AN, 'paper', 92),
], **OUT)
a = A('S16')
OZ, ON = a('Ones and zeros', -0.1), a('On, and off', -0.1)
scene('S16', [
    place('study', 'board', 'window', 'shelf', bits=ramp(a('the whole letter', -0.2), a('ones and zeros', 0.8))),
    ch('ollie', 420, G, 330, [[0, 'happy'], [OZ, 'proud'], [ON, 'excited']], pose=[[0, 'point'], [ON, 'wave']], entrance='none', **DRAKE),
    head('Just 2 Signs', a('just two', -0.1), size=100, until=OZ - 0.005), head('Ones and Zeros', OZ, 'paper', 100, until=ON - 0.005), head('On, and Off', ON, size=110),
], sfx=[[a('ones and'), 'tick', 3], [a('zeros'), 'tick', 3]], **OUT)
a = A('S17')
CA, CN = a('They catch', -0.1), a('And they count', -0.1)
scene('S17', [
    place('alien', 'ear', **{'in': ramp(CA, a('a long', 0.2))}),
    ch('kiki', 820, G, 330, [[0, 'happy'], [CA, 'amazed'], [CN, 'thinking']], pose=[[0, 'wave'], [CA, 'point'], [CN, 'chin']], at=a(0.1), **ALIEN('kiki')),
    ch('tess', 1240, G, 330, [[0, 'happy'], [CA, 'excited'], [CN, 'thinking']], pose=[[0, 'waveL'], [CA, 'armsUp'], [CN, 'chin']], at=a(0.3), **ALIEN('tess')),
    head('Meet the Aliens!', a('meet the', -0.2), size=104, until=CA - 0.005), head('A Long String of Beeps', CA, 'paper', 88, until=CN - 0.005), head('1... 2... 3...', CN, size=110),
], sfx=[[CA + 0.03 * i, 'tick', 2] for i in range(5)], **OUT)
a = A('S18')
TW = a('There are only', -0.1)
scene('S18', [
    place('alien', 'screen', up=ramp(a('a secret', -0.2), a('a secret', 0.4)), **{'in': 1}),
    ch('kiki', 250, G, 320, [[0, 'thinking'], [TW, 'amazed']], pose=[[0, 'chin'], [TW, 'point']], entrance='none', **ALIEN('kiki')), ch('tess', 550, G, 320, [[0, 'thinking'], [TW, 'happy']], pose=[[0, 'chin'], [TW, 'point']], entrance='none', **ALIEN('tess')),
    X('sheet', 1040, 485, cols=73, rows=23, cell=7.2, show=ramp(a('two ways', -0.1), a('to stack', 0.6)), at=a('two ways', -0.1), ident='wide'), X('sheet', 1470, 485, cols=23, rows=73, cell=7.4, show=ramp(a('all those'), a('rectangle', 0.3)), at=a('all those'), ident='tall'),
    small('or', 1348, 485, a('all those'), 54, 'lemon'),
    head('The Number Has a Secret', a('a secret', -0.3), size=88, until=TW - 0.005), head('Only 2 Ways to Stack Them', TW, 'paper', 88),
], sfx=[[a('two ways'), 'card', 4], [a('all those'), 'card', 4]], **OUT)
a = A('S19')
ME, KI, LO = a('Just a mess', -0.1), a('Kiki tries', -0.1), a('And look', -0.1)
scene('S19', [
    place('alien', 'screen'),
    ch('kiki', 250, G, 320, [[0, 'neutral'], [ME, 'confused'], [KI, 'proud'], [LO, 'excited']], pose=[[0, None], [KI, 'point'], [LO, 'armsUp']], entrance='none', **ALIEN('kiki')), ch('tess', 550, G, 320, [[0, 'happy'], [ME, 'confused'], [LO, 'amazed']], pose=[[0, 'point'], [ME, 'shrug'], [LO, 'armsUp']], entrance='none', **ALIEN('tess')),
    X('grid', 1160, 485, cols=73, cell=11, color=0, show=ramp(a(0.1), a('the wide one', 0.4)), until=KI, ident='messy'), X('grid', 1160, 487, cell=7.9, color=0, show=ramp(a('the tall one', -0.2), LO), at=KI, ident='good', sfx=[[LO, 'reveal', 5]]),
    head('Tess Tries Wide', a(0.1), 'paper', 92, until=ME - 0.005), head('Just a Mess!', ME, 'flamingo', 104, until=KI - 0.005), head('Kiki Tries Tall', KI, 'paper', 92, until=LO - 0.005), head('A Picture!', LO, size=120),
], **OUT)
a = A('S20')
FI = a('It would fit', -0.1)
scene('S20', [
    place('study', 'window', 'shelf'),
    env(760, 480, [[0, 1.3], [a('is tiny'), 1.3], [a('is tiny', 0.6), 0.55]], trail=0), X('phone', 1230, 510, s=1.12, fill=ramp(FI, a('text messages', 0.3), 0, 2), at=a('the whole letter', 0.3), sfx=[[a('about two'), 'appear', 4], [a('text messages'), 'appear', 4]]),
    ch('ollie', 420, G, 330, [[0, 'happy'], [a('is tiny'), 'shocked'], [FI, 'excited']], pose=[[0, 'wave'], [a('is tiny'), 'armsUp'], [FI, 'point']], entrance='none', **DRAKE),
    head('The Whole Letter Is Tiny!', a('the whole letter', -0.1), size=88, until=FI - 0.005), head('About 2 Text Messages', FI, 'paper', 92),
], **OUT)

# ================================================================ 4. Open the Letter
a = A('S21')
CO = a('The colours', -0.1)
scene('S21', [
    place('gallery', 'letter', 'bench'),
    *letter(lit=ramp(CO, a('to see', 0.2), 0, 7), color=ramp(CO, a('later')), show=ramp(a(0.1), a('to bottom', 0.4))),
    ch('ollie', 760, G, 340, [[0, 'happy'], [CO, 'love']], pose=[[0, 'point'], [CO, 'armsUp']], at=a(0.05)), ch('kiki', 1160, G, 310, [[0, 'happy'], [CO, 'amazed']], pose=[[0, 'point'], [CO, 'armsUp']], at=a(0.2), **ALIEN('kiki')),
    head("Let's Read It!", a('read it', -0.3), size=108, until=CO - 0.005), head('Colours Were Added Later', CO, 'paper', 88),
], **OUT)
a = A('S22')
TH, EV = a("That's how", -0.1), a('Everything else', -0.1)
scene('S22', [
    place('gallery', 'letter', 'panel'), *letter('nums', a('the numbers', -0.2)),
    X('count', PX, 680, k=ramp(a('the numbers'), a('one to ten', 0.5), 0, 10), sfx=[[a('from one', 0.2 * i), 'step', 3] for i in range(5)]),
    ch('kiki', 330, G, 320, [[0, 'happy'], [TH, 'thinking'], [EV, 'proud']], pose=[[0, 'point'], [TH, 'chin'], [EV, 'armsUp']], entrance='none', **ALIEN('kiki')),
    head('First, the Numbers', a(0.2), size=96, until=TH - 0.005), head("That's How We Count", TH, 'paper', 92, until=EV - 0.005), head('It All Starts Here', EV, size=96),
], **OUT)
a = A('S23')
AT, BU = a('They stand for', -0.1), a('And those five', -0.1)
scene('S23', [
    place('gallery', 'letter', 'panel'), *letter('atoms', a('five little', -0.2)),
    X('atoms', PX, PY, g=190, scale=0.8, k=ramp(AT, a('of atoms', 0.4), 0, 5), at=AT, join=ramp(BU, a('something', 0.3)), sfx=[[a('stand for', 0.2 * i), 'appear', 3] for i in range(4)] + [[BU, 'stretch', 4]]),
    part(5, 9, 9, 13, 88, until=AT - 0.005, show=ramp(a(0.1), a('five little', 0.5))),
    ch('kiki', 330, G, 320, [[0, 'thinking'], [AT, 'happy'], [BU, 'amazed']], pose=[[0, 'chin'], [AT, 'point'], [BU, 'armsUp']], entrance='none', **ALIEN('kiki')),
    head('5 Little Numbers', a('five little', -0.2), size=96, until=AT - 0.005), head('5 Kinds of Atoms', AT, 'paper', 96, until=BU - 0.005), head('Together, They Build...', BU, size=92),
], **OUT)
a = A('S24')
LI2 = a('The letter lists', -0.1)
scene('S24', [
    place('gallery', 'letter', 'panel'), *letter('part2', LI2),
    X('helix', [[0, PX], [LI2, PX], [min(1, LI2 + .08), 1200]], PY, h=500, w=230, k=ramp(0, a('DNA', 0.7)), ident='helix', sfx=[[a('DNA'), 'reveal', 5]]),
    part(11, 29, 0, 22, 15, 810, PY, ident='p24', show=ramp(LI2, a('one by one', 0.4)), at=LI2),
    ch('kiki', 330, G, 320, [[0, 'amazed'], [LI2, 'happy']], pose=[[0, 'armsUp'], [LI2, 'point']], entrance='none', **ALIEN('kiki')),
    head('DNA!', a(0.05), size=140, until=a('The recipe') - 0.005), head('The Recipe for Life', a('The recipe'), 'paper', 96, until=LI2 - 0.005), head('Piece by Piece', LI2, size=100),
], **OUT)
a = A('S25')
LA = a('The famous', -0.1)
scene('S25', [
    place('gallery', 'letter', 'panel'), *letter('part3', 0),
    X('helix', [[0, 1200], [LA, 1200]], PY, h=500, w=230, ident='helix'), part(26, 45, 2, 20, 21, 814, PY, ident='p25', show=ramp(0, a('there it is', 0.5)), pulse=True, sfx=[[a('there it is'), 'reveal', 4]]),
    ch('kiki', 330, G, 320, [[0, 'excited'], [LA, 'love']], pose=[[0, 'point'], [LA, 'armsUp']], entrance='none', **ALIEN('kiki')),
    head('There It Is!', a(0.1), size=110, until=LA - 0.005), head('The Twisted Ladder', LA, 'paper', 96),
], **OUT)

# ================================================================ 5. This Is Us
a = A('S26')
YO, BL = a("That's you", -0.1), a('Well, a very', -0.1)
scene('S26', [
    place('gallery', 'letter', 'panel'), *letter('human', a('right under', -0.1)),
    person(46, show=ramp(a('right under'), YO), pulse=True, sfx=[[YO, 'reveal', 5]]),
    ch('bo', 340, G, 340, [[0, 'thinking'], [YO, 'shocked'], [BL, 'proud']], pose=[[0, 'chin'], [YO, 'point'], [BL, 'hips']], at=a(0.05)),
    head('Under the Ladder...', a(0.1), 'paper', 92, until=YO - 0.005), head("That's You!", YO, size=120, until=BL - 0.005), head('A Very Blocky You', BL, 'paper', 96),
], **OUT)
a = A('S27')
HM, FB = a("That's how many", -0.1), a('A bit more', -0.1)
scene('S27', [
    place('gallery', 'letter', 'panel'), *letter('pop', a('a number', -0.1)),
    part(48, 53, 16, 22, 70, until=HM - 0.005, show=ramp(a(0.2), a('a number', 0.3))),
    X('folk', PX, PY, n=ramp(HM, a('back then', 0.4), 0, 43), g=50, ident='folk', at=HM, sfx=[[a('how many', 0.22 * i), 'step', 2] for i in range(6)]), 
    ch('bo', 340, G, 340, [[0, 'happy'], [HM, 'amazed'], [FB, 'excited']], pose=[[0, 'point'], [FB, 'armsUp']], entrance='none'),
    head('Next to the Person: a Number', a(0.2), 'paper', 80, until=HM - 0.005), head('How Many of Us', HM, size=100, until=FB - 0.005), head('More Than 4 Billion', FB, 'paper', 96), source('1 figure = 100 million people', FB, color='ink'),
], **OUT)
a = A('S28')
NR = a("They've never", -0.1)
scene('S28', [
    place('gallery', 'letter', 'panel'), *letter('human', 0),
    person(46, 1040), dict(t='arrow', x=790, y=700, dx=0, dy=-420, color='lemon', w=16, at=a('how tall', -0.1)), small('?', 700, 490, a('how tall'), 190, 'lemon'),
    ch('bo', 250, G, 330, [[0, 'thinking'], [NR, 'happy']], pose=[[0, 'chin'], [NR, 'shrug']], entrance='none'), ch('kiki', 500, G, 290, [[0, 'confused'], [NR, 'confused']], pose=[[0, None], [NR, 'shrug']], entrance='peek', at=a('an alien', -0.1), **ALIEN('kiki')),
    head('How Tall Are We?', a('how tall', -0.1), size=100, until=NR - 0.005), head('Aliens Have No Rulers!', NR, 'paper', 92),
], **OUT)
a = A('S29')
EW, SK = a('Every radio wave', -0.1), a('Stack fourteen', -0.1)
scene('S29', [
    place('gallery', 'letter', 'panel'), *letter('height', 0),
    person(46, 1180), X('ruler', 800, 697, h=414, w=110, n=ramp(SK, a('one grown-up', 0.2), 0, 14), at=SK, ident='stack', sfx=[[a('fourteen', 0.18 * i), 'step', 3] for i in range(6)]),
    X('ruler', 690, 610, h=3080, w=110, n=1, at=EW, until=SK, ident='wave1', sfx=[[EW, 'appear', 4]]), X('phone', 850, 500, s=0.5, fill=0, at=a('a little shorter', -0.1), until=SK, sfx=[[a('a little shorter'), 'appear', 3]]),
    ch('kiki', 340, G, 320, [[0, 'confused'], [EW, 'thinking'], [SK, 'amazed'], [a('one grown-up'), 'excited']], pose=[[0, 'shrug'], [EW, 'chin'], [SK, 'point'], [a('one grown-up'), 'armsUp']], entrance='none', **ALIEN('kiki')),
    head('The Letter Uses Itself!', a(0.2), size=92, until=EW - 0.005), head('One Radio Wave', EW, 'paper', 100, until=SK - 0.005), head('14 Waves = 1 Human', SK, size=96),
], **OUT)
a = A('S30')
LF, WL = a('And one of them', -0.1), a('We live here', -0.1)
scene('S30', [
    place('gallery', 'letter', 'panel'), *letter('part5', a('our address', -0.1)),
    X('planets', PX, 580, w=750, k=ramp(a('the sun', -0.6), a('nine planets', 0.2), 0, 10), lift=ramp(LF, a('lifted up', 0.4)), ident='planets', at=a('the sun', -0.1), sfx=[[a('nine planets'), 'move', 4], [a('lifted up'), 'glide_up', 4]]),
    part(56, 59, 2, 22, 34, until=a('the sun', 0.3), show=ramp(0, a('our address', 0.3))),
    person(17, PX - 102, 372, c='flamingo', at=a('the person', -0.3)),
    ch('bo', 340, G, 340, [[0, 'happy'], [LF, 'thinking'], [WL, 'excited']], pose=[[0, 'point'], [LF, 'chin'], [WL, 'armsUp']], at=a(0.05)),
    head('Our Address', a('our address', -0.2), size=110, until=LF - 0.005), head('One Is Lifted Up...', LF, 'paper', 96, until=WL - 0.005), head('We Live Here!', WL, size=110),
], **OUT)
a = A('S31')
SG = a("It's signed", -0.1)
scene('S31', [
    place('gallery', 'letter', 'panel'), *letter('part6', a('at the very bottom', -0.1)),
    part(60, 72, 0, 22, 31, show=ramp(a(0.1), a('itself', 0.2)), pulse=True, sfx=[[a('the telescope'), 'reveal', 4]]),
    ch('bo', 340, G, 340, [[0, 'happy'], [SG, 'love']], pose=[[0, 'point'], [SG, 'armsUp']], entrance='none'),
    head('The Telescope Itself', a('the telescope', -0.2), 'paper', 92, until=SG - 0.005), head("It's Signed!", SG, size=120),
], **OUT)

# ================================================================ 6. Oops!
a = A('S32')
BU2 = a('But today', -0.1)
scene('S32', [
    place('gallery', 'letter', 'bench'), *letter(),
    *[strike(1690 + dx, y, 74, a('is wrong', -0.3 + 0.2 * i)) for i, (dx, y) in enumerate([(60, 640), (90, 700), (-10, 420)])],
    ch('stella', 960, G, 360, [[0, 'love'], [BU2, 'worried'], [a('is wrong'), 'shocked']], pose=[[0, 'armsUp'], [BU2, 'chin'], [a('is wrong'), 'point']], entrance='peek', at=a(0.05)),
    head('A Beautiful Letter', a('beautiful', -0.2), size=96, until=BU2 - 0.005), head('But Some of It Is Wrong', BU2, 'flamingo', 88),
], **OUT)
a = A('S33')
NA, SR = a('Not anymore', -0.1), a('Sorry, Pluto', -0.1)
scene('S33', [
    place('gallery', 'letter', 'panel'), *letter('planets', 0),
    X('planets', PX, 460, w=750, off=ramp(a('was moved', -0.1), a('a new group', 0.4)), ident='planets2', sfx=[[a('was moved'), 'glide_down', 5]]),
    small('Dwarf Planets', 1240, 725, a('to a new group', -0.3), 48), *[X('planet', x, 640, r=q, color=c, at=a('to a new group', -0.3)) for x, q, c in ((1160, 13, 'aqua'), (1330, 11, 'tangerine'))],
    ch('stella', 340, G, 330, [[0, 'happy'], [NA, 'shocked'], [SR, 'sad']], pose=[[0, 'point'], [NA, 'shrug'], [SR, 'wave']], entrance='none'),
    head('9 Planets?', a(0.05), size=110, until=NA - 0.005), head('Not Anymore!', NA, 'paper', 104, until=SR - 0.005), head('Sorry, Pluto!', SR, 'flamingo', 110),
], **OUT)
a = A('S34')
NW, HF = a('Now we', -0.1), a('The aliens would', -0.1)
scene('S34', [
    place('gallery', 'letter', 'panel'), *letter('pop', 0),
    X('folk', PX, PY, g=50, n=[[0, 43], [NW, 43], [a('eight billion', 0.4), 82]], ident='folk', sfx=[[a('more than eight', 0.2 * i), 'step', 2] for i in range(6)]),
    ch('stella', 340, G, 330, [[0, 'happy'], [NW, 'amazed'], [HF, 'excited']], pose=[[0, 'point'], [NW, 'armsUp'], [HF, 'shrug']], entrance='none'),
    head('4 Billion People?', a(0.05), size=100, until=NW - 0.005), head('More Than 8 Billion!', NW, 'paper', 96, until=HF - 0.005), head('They Expect Half of Us', HF, size=92), source('United Nations, 2022. 1 figure = 100 million people', NW, color='ink'),
], **OUT)
a = A('S35')
NB, GU = a('In 1974', -0.1), a('So it was', -0.1)
scene('S35', [
    place('gallery', 'letter', 'panel'), *letter('dna', 0),
    X('helix', 830, 445, h=410, w=190, k=ramp(0, a('was off', 0.3)), ident='h1'), X('helix', 1190, 510, h=280, w=190, k=ramp(GU, a('best guess', 0.6)), at=GU, ident='h2', sfx=[[GU, 'appear', 4]]),
    small('The Guess', 830, 728, a(0.3), 46), small('The Real One', 1190, 728, GU, 46, 'lemon'),
    ch('stella', 340, G, 330, [[0, 'worried'], [NB, 'thinking'], [GU, 'happy']], pose=[[0, 'point'], [NB, 'chin'], [GU, 'shrug']], entrance='none'),
    head('The DNA Number Was Off', a(0.1), 'paper', 88, until=NB - 0.005), head('Nobody Had Read It All', NB, size=88, until=GU - 0.005), head('A Good Guess, but Too Big', GU, 'paper', 84),
], **OUT)
a = A('S36')
WR = a('we look', -0.1)
scene('S36', [
    place('alien', 'screen'),
    person(50, 1160, 485, turn=[[0, 0], [a('the wrong way', -0.2), 0], [a('way round', 0.6), 180]], c='flamingo', pulse=True, sfx=[[a('the wrong way'), 'move', 4]]),
    ch('kiki', 250, G, 320, [[0, 'happy'], [a('the wrong way'), 'confused'], [WR, 'shocked']], pose=[[0, 'point'], [WR, 'armsUp']], at=a(0.05), **ALIEN('kiki')), ch('tess', 550, G, 320, [[0, 'happy'], [a('the wrong way'), 'confused'], [WR, 'scared']], pose=[[0, None], [WR, 'armsUp']], entrance='peek', at=a(0.2), **ALIEN('tess')),
    head('One More Thing...', a(0.1), 'paper', 96, until=a('the wrong way') - 0.005), head('Upside Down?', a('the wrong way'), size=110, until=WR - 0.005), head('We Look Very Strange!', WR, 'paper', 92),
], **OUT)

# ================================================================ 7. Did They Answer?
a = A('S37')
MO = a('And one morning', -0.1)
scene('S37', [
    place('field', 'dish', d=ramp(MO, a('a giant picture', 0.4), 0.1, 1), pic=ramp(a('right next', -0.2), a('one morning', 0.6))),
    ch('reggie', 420, G, 320, [[0, 'happy'], [MO, 'shocked']], pose=[[0, 'wave'], [MO, 'armsUp']], at=a(0.2)),
    head('England, 2001', a('2001', -0.2), size=110, until=MO - 0.005), head('A Giant Picture!', MO, 'paper', 108),
], sfx=[[a('a giant picture'), 'reveal', 5]], **OUT)
a = A('S38')
CH, HD, DN = a('But somebody', -0.1), a('The person has', -0.1), a('And the DNA', -0.1)
scene('S38', [
    place('gallery', 'panel'),
    person(28, 820, 450, c='flamingo', until=DN), part(46, 54, 5, 15, 28, 1200, 450, crop=True, at=a('changed it', -0.2), until=DN, pulse=True, sfx=[[HD, 'appear', 5]]),
    part(30, 45, 2, 20, 18, 820, 450, at=DN), part(30, 45, 0, 20, 18, 1200, 450, crop=True, at=DN, pulse=True, sfx=[[DN, 'appear', 4]]),
    small('Ours', 820, 690, a(0.2), 54), small('In the Wheat', 1200, 690, a('changed it', -0.2), 54, 'lemon'),
    ch('reggie', 340, G, 320, [[0, 'amazed'], [CH, 'confused'], [HD, 'shocked'], [DN, 'thinking']], pose=[[0, 'point'], [HD, 'armsUp'], [DN, 'chin']], entrance='none'),
    head('Just Like Our Letter...', a(0.1), 'paper', 92, until=CH - 0.005), head('But Changed!', CH, size=108, until=HD - 0.005), head('A Huge Head!', HD, 'paper', 108, until=DN - 0.005), head('Different DNA!', DN, size=104),
], **OUT)
a = A('S39')
WI = a('People went wild', -0.1)
scene('S39', [
    place('field', 'dish', pic=1),
    ch('reggie', 340, G, 310, [[0, 'amazed'], [WI, 'excited']], pose=[[0, 'chin'], [WI, 'armsUp']], motion=[[0, 'idle'], [WI, 'bounce']], entrance='none'), ch('stella', 640, G, 300, [[0, 'shocked'], [WI, 'excited']], pose=[[0, None], [WI, 'armsUp']], motion=[[0, 'idle'], [WI, 'bounce']], entrance='peek', at=a(0.15)),
    ch('ollie', 1330, G, 290, [[WI, 'amazed']], pose=[[WI, 'armsUp']], motion='bounce', entrance='peek', at=WI), ch('bo', 1620, G, 290, [[WI, 'excited']], pose=[[WI, 'wave']], motion='bounce', at=a('went wild')),
    head('Had the Aliens Written Back?', a(0.1), 'paper', 84, until=WI - 0.005), head('People Went Wild!', WI, size=104),
], sfx=[[WI, 'big', 4]], **OUT)
a = A('S40')
YA = a('And you answer', -0.1)
scene('S40', [
    place('space', 'ship', run=ramp(0, a('whole galaxy', 1.0), 0.1, 0.95), until=min(1, YA + 1.7 / a.sec)), place('field', 'dish', pic=1, at=YA),
    ch('reggie', 520, G, 320, [[0, 'thinking'], [YA, 'confused'], [a('flattening'), 'shocked']], pose=[[0, 'chin'], [YA, 'shrug']], motion=[[0, 'float'], [YA, 'idle']], entrance='none'),
    ch('kiki', 1180, G, 300, [[0, 'happy'], [a('flattening'), 'proud']], pose=[[0, None], [a('flattening'), 'armsUp']], entrance='peek', at=YA + 2.0 / a.sec, **ALIEN('kiki')), X('plank', 1180, 950, at=a('flattening', -0.1), sfx=[[a('flattening'), 'impact', 5]]),
    head('Cross the Whole Galaxy...', a('you can cross', -0.1), 'paper', 88, until=YA - 0.005), head('...to Flatten Some Wheat?', YA + 1.2 / a.sec, size=88),
], **OUT)
a = A('S41')
NO = a('So, no', -0.1)
scene('S41', [
    place('field', 'dish', pic=1),
    ch('bo', 700, G, 320, [[0, 'happy'], [a('people having'), 'excited'], [NO, 'love']], pose=[[0, None], [a('people having'), 'armsUp'], [NO, 'shrug']], at=a(0.1)), ch('ollie', 1180, G, 310, [[0, 'happy'], [a('people having'), 'excited'], [NO, 'happy']], pose=[[0, None], [a('people having'), 'armsUp'], [NO, 'shrug']], at=a(0.3)),
    X('plank', 940, 985, at=a(0.3)), 
    head('Just People Having Fun', a('it was people', -0.1), 'paper', 92, until=NO - 0.005), head('Nobody Has Answered Yet', NO, size=88), source('SETI Institute', a('almost certainly'), color='ink'),
], **OUT)

# ================================================================ 8. Where Is It Now?
a = A('S42')
BA = a('To a giant ball', -0.1)
scene('S42', [
    place('space', 'ball', cx=1240, cy=560, cs=330),
    ch('stella', 480, 900, 310, [[0, 'thinking'], [BA, 'amazed']], pose=[[0, 'chin'], [BA, 'point']], motion='float', at=a(0.1)),
    head('Where Is It Going?', a(0.1), 'paper', 96, until=BA - 0.005), head('A Giant Ball of Stars!', BA, size=96), source('Star cluster M13. NASA', a('more than a hundred')),
], sfx=[[BA, 'reveal', 5]], **OUT)
a = A('S43')
FA = a('So far that', -0.1); TT = a('the trip takes', -0.1)
scene('S43', [
    place('space', 'ball', 'earth', 'road', cx=ramp(0, a("it's far", 0.6), 1240, 1580), cy=ramp(0, a("it's far", 0.6), 560, 400), cs=ramp(0, a("it's far", 0.6), 330, 170), ex=330, ey=700, es=140, let=ramp(FA, 1, 0, 0.22)),
    ch('stella', 960, 950, 260, [[0, 'worried'], [FA, 'amazed'], [TT, 'shocked']], pose=[[0, 'shrug'], [TT, 'armsUp']], motion='float', at=a(0.2)),
    head("But It's Far", a("it's far", -0.2), 'paper', 100, until=TT - 0.005), head('About 25,000 Years!', TT, size=100), source('Even at the speed of light', TT),
], **OUT)
a = A('S44')
AN2, SL = a("That's another", -0.1), a('The slowest', -0.1)
scene('S44', [
    place('space', 'ball', 'earth', 'road', cx=1580, cy=400, cs=170, ex=330, ey=700, es=140, let=ramp(0, a('say hi', -0.3), 0.22, 1), back=ramp(a('say hi back', -0.1), SL, 0, 1)),
    ch('ollie', 610, 950, 250, [[0, 'happy'], [AN2, 'tired'], [SL, 'asleep']], pose=[[0, 'wave'], [AN2, None]], motion='float', at=a(0.1), hat=False, wear=[beard('ollie', ramp(AN2, SL))]),
    ch('kiki', 1390, 900, 230, [[0, 'happy'], [AN2, 'tired'], [SL, 'asleep']], pose=[[0, 'waveL'], [AN2, None]], motion='float', at=a('say hi', -0.2), **ALIEN('kiki', beard('kiki', ramp(AN2, SL)))),
    head('Then They Say Hi Back', a('say hi', -0.3), 'paper', 88, until=AN2 - 0.005), head('25,000 More Years!', AN2, size=96, until=SL - 0.005), head('The Slowest Chat Ever', SL, 'paper', 92),
], **OUT)
a = A('S45')
MV, WH = a('The ball of stars', -0.1), a('When the letter', -0.1)
scene('S45', [
    place('space', 'ball', 'earth', 'road', cx=1580, cy=400, cs=170, ex=330, ey=700, es=140, mv=ramp(MV, a('somewhere else')), let=ramp(WH, a('somewhere else', 0.4), 0, 1), back=1),
    ch('stella', 960, 950, 260, [[0, 'worried'], [MV, 'shocked'], [a('somewhere else'), 'confused']], pose=[[0, 'chin'], [MV, 'point'], [a('somewhere else'), 'shrug']], motion='float', at=a(0.1)),
    head("There's a Problem...", a(0.1), 'paper', 96, until=MV - 0.005), head('The Stars Are Moving!', MV, size=96, until=WH - 0.005), head('They May Be Gone by Then', WH, 'paper', 88),
], sfx=[[MV, 'glide_down', 4]], **OUT)
a = A('S46')
HA, TI = a("It hasn't even", -0.1), a('That will take', -0.1)
scene('S46', [
    place('space', 'star', 'earth', 'road', cx=1580, cy=400, ex=330, ey=700, es=140, mv=1, let=ramp(0, a('fifty years', 0.3), 0, 0.2)),
    ch('ollie', 960, 950, 260, [[0, 'happy'], [HA, 'shocked'], [TI, 'tired']], pose=[[0, 'point'], [HA, 'armsUp'], [TI, 'shrug']], motion='float', at=a(0.1)),
    small('Its First Star', 1580, 560, HA, 54), head('More Than 50 Years...', a('more than fifty', -0.2), 'paper', 92, until=HA - 0.005), head('Not Even at Its First Star', HA, size=84, until=TI - 0.005), head('A Few Hundred Years More!', TI, 'paper', 84), source('National Geographic, 2024', TI),
], **OUT)

# ================================================================ 9. Should We Be Shouting?
a = A('S47')
RY = a("He's playing", -0.1)
scene('S47', [
    place('office', 'window', 'desk', 'plant', lib='x013_'),
    ch('reggie', 800, G, 370, [[0, 'worried'], [RY, 'angry']], pose=[[0, None], [a('Meet Reggie'), 'wave'], [RY, 'hips']], at=a(0.05), **RYLE), name('Martin Ryle', 800, a('Martin Ryle', -0.1)),
    head('Not Everybody Was Happy', a('not everybody', -0.1), 'paper', 88, until=a('Meet Reggie') - 0.005), head('Meet Reggie!', a('Meet Reggie'), size=108, until=RY - 0.005), head('Today: Martin Ryle', RY, 'paper', 96),
], **OUT)
a = A('S48')
MN, HU = a('might be mean', -0.1), a('Or hungry', -0.1)
XX = a('that the aliens', -0.5)
scene('S48', [
    place('office', 'window', 'desk', 'plant', lib='x013_', until=min(1, XX + 1.7 / a.sec)), place('alien', '-', at=XX),
    ch('reggie', 480, G, 330, [[0, 'worried'], [MN, 'scared']], pose=[[0, 'chin'], [MN, 'hug']], motion=[[0, 'idle'], [MN, 'shake']], entrance='none', **RYLE),
    ch('kiki', 1080, G, 360, [[0, 'neutral'], [MN, 'angry'], [HU, 'excited']], pose=[[0, None], [MN, 'hips'], [HU, 'armsUp']], entrance='peek', at=XX + 2.0 / a.sec, **ALIEN('kiki')), ch('tess', 1480, G, 380, [[0, 'neutral'], [MN, 'angry'], [HU, 'excited']], pose=[[0, None], [MN, 'hips'], [HU, 'armsUp']], entrance='peek', at=XX + 2.2 / a.sec, **ALIEN('tess')),
    X('fork', 1280, 720, s=1.1, at=HU, sfx=[[HU, 'fear', 5]]),
    head('A Warning', a(0.3), 'paper', 104, until=XX), head('They Might Be Mean...', MN, 'flamingo', 96, until=HU - 0.005), head('...or Hungry!', HU, size=120),
], **OUT)
a = A('S49')
SP = a('If strangers', -0.1); EN = a("it doesn't always", -0.1)
scene('S49', [
    place('shore', '-', lib='x012_'),
    ch('stella', 480, G, 330, [[0, 'thinking'], [SP, 'worried'], [EN, 'scared']], pose=[[0, 'chin'], [SP, 'point'], [EN, 'hug']], at=a(0.1), hat=False, wear=[specs('stella')]), name('Stephen Hawking', 480, a('Stephen Hawking', -0.1), until=SP - 0.03),
    *[X('ship', [[SP, x0], [1, x1]], [[SP, 600], [1, y1]], s=[[SP, 0.22], [1, s1]], seed=i, at=SP + 0.02 * i, ident=f'ship{i}') for i, (x0, x1, y1, s1) in enumerate([(1200, 1160, 770, 0.8), (1420, 1540, 730, 0.62), (1010, 860, 690, 0.45)])],
    head('Stephen Hawking Worried Too', a('Stephen Hawking', -0.1), 'paper', 80, until=SP - 0.005), head('Strangers With Better Ships', SP, size=84, until=EN - 0.005), head("Doesn't Always End Well", EN, 'flamingo', 88), source('NPR, 2010', SP + 0.03, color='ink'),
], **OUT)
a = A('S50')
RA, SH2 = a('Our radars', -0.1), a('And one short', -0.1)
scene('S50', [
    place('station', 'desert', 'leak', go=0),
    ch('ollie', 420, G, 330, [[0, 'happy'], [RA, 'proud'], [SH2, 'love']], pose=[[0, 'wave'], [RA, 'point'], [SH2, 'hips']], at=a(0.1)),
    head('Others Say: Relax!', a(0.1), size=100, until=RA - 0.005), head('Radar Leaks Out Anyway', RA, 'paper', 88, until=SH2 - 0.005), head("One Hello Won't Change Much", SH2, size=80),
], **OUT)
a = A('S51')
NK = a('Nobody knows', -0.1); BE = a('Because nobody', -0.1)
scene('S51', [
    place('hill'),
    ch('ollie', 520, G, 330, [[0, 'thinking'], [NK, 'confused'], [BE, 'amazed']], pose=[[0, 'chin'], [NK, 'shrug'], [BE, 'point']], entrance='none'), ch('reggie', 960, G, 340, [[0, 'thinking'], [NK, 'confused'], [BE, 'amazed']], pose=[[0, 'hips'], [NK, 'shrug'], [BE, 'point']], at=a(0.15), **RYLE),
    head("So Who's Right?", a(0.1), 'paper', 104, until=NK - 0.005), head('Nobody Knows!', NK, size=110, until=BE - 0.005), head("Who's Out There?", BE, 'paper', 104),
], **OUT)

# ================================================================ 10. Songs, Texts and Snacks
a = A('S52')
IN8 = a('In 2008', -0.1)
scene('S52', [
    place('station', 'desert', 'notes', go=ramp(IN8, a('North Star'))),
    ch('kiki', 280, G, 310, [[0, 'happy'], [IN8, 'excited']], pose=[[0, 'shrug'], [IN8, 'armsUp']], motion=[[0, 'idle'], [IN8, 'bounce']], at=a(0.1)), ch('tess', 590, G, 310, [[0, 'happy'], [IN8, 'love']], pose=[[0, 'shrug'], [IN8, 'wave']], motion=[[0, 'idle'], [IN8, 'bounce']], entrance='peek', at=a(0.2)),
    head('Did We Stop? No!', a('of course', -0.2), 'paper', 100, until=IN8 - 0.005), head('A Beatles Song!', IN8, size=108), source('NASA, 2008', a('NASA')),
], **OUT)
a = A('S53')
SF = a('So the first', -0.1)
scene('S53', [
    place('station', 'snow', 'bag', 'world', ident='place-stsnow', go=ramp(a('beamed', -0.1), a('into space'))),
    ch('bo', 420, G, 340, [[0, 'happy'], [SF, 'shocked'], [a('a snack'), 'love']], pose=[[0, 'wave'], [SF, 'armsUp'], [a('a snack'), 'hug']], at=a(0.1)),
    X('bag', 720, 780, s=0.9, pour=True, at=a('corn chips', -0.1), sfx=[[a('corn chips'), 'appear', 4]]),
    head('An Advert for Corn Chips!', a('an advert', -0.1), size=88, until=SF - 0.005), head('Our First Words: a Snack?', SF, 'paper', 88), source('University of Leicester, 2008', a('an advert')),
], **OUT)
a = A('S54')
TH2, LK = a('Then scientists', -0.1), a('And that planet', -0.1)
scene('S54', [
    place('station', 'bush', 'texts', 'world', ident='place-stbush', go=ramp(a('people sent'), a('faraway planet')), gone=ramp(LK, a('even there'))),
    ch('reggie', 340, G, 320, [[0, 'happy'], [TH2, 'thinking'], [LK, 'shocked']], pose=[[0, 'wave'], [TH2, 'chin'], [LK, 'armsUp']], at=a(0.1)), X('phone', 610, 730, s=0.6, fill=ramp(a('people sent'), a('text messages', 0.4), 0, 2), at=a(0.4)),
    head('Thousands of Text Messages', a('thousands of', -0.1), size=84, until=TH2 - 0.005), head('Then They Looked Again...', TH2, 'paper', 88, until=LK - 0.005), head("It Probably Isn't There!", LK, 'flamingo', 88), source('NASA Astrobiology, 2014', LK),
], sfx=[[a('even there'), 'glide_down', 4]], **OUT)
a = A('S55')
WM = a('We may have', -0.1)
scene('S55', [
    place('empty', n=ramp(WM, 1), gone=ramp(a('an empty house'), 1, 0, 1)),
    ch('reggie', 420, G, 330, [[0, 'shocked'], [WM, 'worried'], [a('an empty house'), 'confused']], pose=[[0, 'armsUp'], [WM, 'chin'], [a('an empty house'), 'shrug']], entrance='none'),
    head('Oops!', a(0.05), size=140, until=WM - 0.005), head('We Texted an Empty House', WM, 'paper', 84),
], sfx=[[WM + 0.05 * i, 'card', 3] for i in range(4)], **OUT)

# ================================================================ 11. The Broken Ear
a = A('S56')
YR, SC = a('In 2023', -0.1), a('A spacecraft', -0.1)
scene('S56', [
    place('space', 'mars', 'earth', ex=330, ey=560, es=150, mx=1500),
    X('orbiter', [[0, 1700], [1, 1340]], [[0, 330], [1, 380]], s=1.35, at=a(0.1), ident='orb'), X('beam', 1340, 400, dx=-800, dy=130, grow=ramp(a('sent a'), a('to Earth', 0.2)), kind='math', color='aqua', at=a('sent a'), sfx=[[a('sent a'), 'zap', 4]]),
    ch('stella', 820, 930, 270, [[0, 'thinking'], [YR, 'happy'], [SC, 'amazed']], pose=[[0, 'chin'], [YR, 'wave'], [SC, 'point']], motion='float', at=a(0.1)),
    head('What if One Comes to Us?', a('what if', -0.2), 'paper', 88, until=YR - 0.005), head('An Art Project, 2023', YR, size=92, until=SC - 0.005), head('A Pretend Alien Message', SC, 'paper', 88), source('ESA, 2024', SC),
], **OUT)
a = A('S57')
YE, HW = a('It took', -0.1), a('And that one', -0.1)
scene('S57', [
    place('library', 'shelf', lib='x014_'),
    X('screen', 1120, 480, fix=ramp(YE, a('a year', 0.8)), at=a(0.1), sfx=[[a('a year'), 'reveal', 4]]),
    ch('stella', 420, G, 320, [[0, 'thinking'], [YE, 'tired'], [HW, 'shocked']], pose=[[0, 'chin'], [YE, None], [HW, 'armsUp']], entrance='none'), ch('bo', 1640, G, 300, [[0, 'confused'], [YE, 'tired'], [HW, 'shocked']], pose=[[0, 'shrug'], [YE, None], [HW, 'armsUp']], at=a(0.2)),
    head('Thousands of People Tried', a(0.1), 'paper', 84, until=YE - 0.005), head('It Took About a Year!', YE, size=92, until=HW - 0.005), head('...and Humans Wrote It!', HW, 'paper', 92),
], **OUT)
a = A('S58')
IT, TO = a('In 2020', -0.1), a('One of them', -0.1)
scene('S58', [
    place('arecibo', 'rail', snap1=ramp(a('began to snap', 0.1), a('began to snap', 0.2)), gash=ramp(a('tore a hole', -0.1), a('tore a hole', 0.4))),
    ch('bo', 420, G, 340, [[0, 'thinking'], [IT, 'worried'], [TO, 'shocked']], pose=[[0, 'chin'], [IT, 'point'], [TO, 'armsUp']], at=a(0.1)),
    head('And the Giant Telescope?', a(0.1), 'paper', 88, until=IT - 0.005), head('Its Cables Began to Snap', IT, 'paper', 88, until=TO - 0.005), head('A Hole in the Dish!', TO, size=100), source('NPR, 2020', IT, color='ink'),
], sfx=[[a('to snap'), 'zap', 5], [a('tore a hole'), 'impact', 5]], **OUT)
a = A('S59')
CR, LU = a('came crashing', -0.1), a('Luckily', -0.1)
scene('S59', [
    place('arecibo', 'rail', snap1=1, gash=1, snap2=ramp(CR - 0.02, CR), fall=ramp(CR, a('crashing down', 0.5)), dust=ramp(a('crashing down', 0.3), 1)),
    ch('bo', 420, G, 340, [[0, 'worried'], [CR, 'shocked'], [LU, 'sad']], pose=[[0, None], [CR, 'armsUp'], [LU, 'hug']], motion=[[0, 'idle'], [CR, 'shake'], [LU, 'slow']], entrance='none'),
    head('One Morning in December...', a('one morning', -0.1), 'paper', 84, until=CR - 0.005), head('It All Came Down', CR, 'lemon', 104, until=LU - 0.005), head('Nobody Was Hurt', LU, 'paper', 100),
], sfx=[[a('crashing down', 0.4), 'big', 6]], **OUT)
a = A('S60')
OL = a('The letter has', -0.1)
scene('S60', [
    place('arecibo', 'rail', snap1=1, gash=1, snap2=1, fall=1, dust=1, n=ramp(0, OL)),
    part(60, 72, 0, 22, 17, 330, 420, c='tangerine', pulse=True, at=a('the last picture', -0.1), until=OL), env([[OL, 760], [1, 1420]], [[OL, 480], [1, 250]], 0.8, a=-20, trail=1, at=OL, ident='env60', sfx=[[OL, 'glide_up', 4]]),
    ch('bo', 420, G, 340, [[0, 'sad'], [OL, 'love']], pose=[[0, None], [OL, 'wave']], entrance='none'),
    head("A Machine That's Gone", a('a machine', -0.1), 'paper', 92, until=OL - 0.005), head('The Letter Lives On!', OL, size=100),
], **OUT)

# ================================================================ 12. What Did We Really Say?
a = A('S61')
C1, C2, C3, C4, C5 = a('We can count', -0.1), a("We're made", -0.1), a('We look like', -0.1), a('We live here', -0.1), a('And we built', -0.1)
scene('S61', [
    place('gallery', 'letter', 'panel'), *letter('', 0),
    X('count', PX, 680, k=ramp(C1, a('count', 0.4), 0, 10), at=C1, until=C2, sfx=[[C1, 'step', 4]]), X('atoms', PX, PY, g=190, scale=0.8, join=ramp(C2, C3), at=C2, until=C3, sfx=[[C2, 'appear', 4]]), person(46, at=C3, until=C4, c='flamingo', pulse=True, sfx=[[C3, 'reveal', 3]]),
    X('planets', PX, 540, w=750, lift=ramp(C4, a('live here', 0.4)), at=C4, until=C5, sfx=[[C4, 'glide_up', 4]]), part(60, 72, 0, 22, 31, at=C5, pulse=True, sfx=[[C5, 'impact', 4]]),
    ch('kiki', 330, G, 320, [[0, 'thinking'], [C1, 'happy'], [C3, 'amazed'], [C5, 'excited']], pose=[[0, 'chin'], [C1, 'point'], [C5, 'armsUp']], at=a(0.05), **ALIEN('kiki')),
    head('So, What Did We Say?', a(0.1), 'paper', 92, until=C1 - 0.005), head('We Can Count', C1, size=100, until=C2 - 0.005), head("We're Made of This", C2, 'paper', 100, until=C3 - 0.005), head('We Look Like This', C3, size=100, until=C4 - 0.005), head('We Live Here', C4, 'paper', 100, until=C5 - 0.005), head('And We Built That!', C5, size=100),
], **OUT)
a = A('S62')
PN = a('Probably not', -0.1); KN = a('And the people', -0.1)
scene('S62', [
    place('space', '-', sw=2), env([[0, 700], [1, 1180]], [[0, 640], [1, 440]], 1.15, a=-22, ident='env62'),
    ch('stella', 420, 930, 280, [[0, 'thinking'], [PN, 'sad'], [KN, 'happy']], pose=[[0, 'chin'], [PN, 'shrug'], [KN, 'wave']], motion='float', at=a(0.1)),
    head('Will Anybody Read It?', a(0.1), 'paper', 92, until=PN - 0.005), head('Probably Not', PN, size=108, until=KN - 0.005), head('...and They Knew That!', KN, 'paper', 92),
], **OUT)
a = A('S63')
US = a('Maybe it was for us', -0.1)
scene('S63', [
    place('gallery', 'letter', 'bench'), *letter('', 0),
    ch('stella', 760, G, 340, [[0, 'thinking'], [US, 'love']], pose=[[0, 'chin'], [US, 'hug']], entrance='none'), ch('ollie', 1080, G, 320, [[0, 'happy'], [US, 'love']], pose=[[0, 'point'], [US, 'armsUp']], at=a(0.1)), ch('bo', 1370, G, 300, [[US, 'love']], pose=[[US, 'armsUp']], at=US),
    head('Never Really for Aliens?', a(0.1), 'paper', 88, until=US - 0.005), head('Maybe It Was for Us', US, size=100),
], **OUT)
a = A('S64')
IF, DW = a('If you had', -0.1), a('what would you', -0.1)
HEART = [(4, 6), (5, 5), (6, 6), (7, 7), (8, 6), (9, 5), (10, 6), (10, 7), (10, 8), (9, 9), (8, 10), (7, 11), (6, 10), (5, 9), (4, 8), (4, 7)]
scene('S64', [
    place('study', 'window', 'shelf', '-'),
    X('easel', 1180, 520, dots=[[x, y + 2, 'flamingo', DW + (0.96 - DW) * i / len(HEART)] for i, (x, y) in enumerate(HEART)], at=a('one tiny', -0.6), sfx=[[a('one tiny'), 'appear', 4], [DW, 'tick', 3]]),
    ch('ollie', 760, G, 340, [[0, 'happy'], [IF, 'thinking'], [DW, 'excited']], pose=[[0, 'wave'], [IF, 'chin'], [DW, 'point']], entrance='none'),
    head('A Wonderful Question', a('a wonderful', -0.2), size=96, until=IF - 0.005), head('1 Tiny Picture...', IF, 'paper', 100, until=DW - 0.005), head('What Would You Draw?', DW, size=96),
], **OUT)
a = A('S65')
OH = a('Oh', -0.08)
scene('S65', [
    place('alien', 'ear', **{'in': ramp(a('any news'), a('from space'))}),
    ch('kiki', 820, G, 340, [[0, 'neutral'], [a('Kiki'), 'happy'], [OH, 'excited']], pose=[[0, None], [a('any news'), 'chin'], [OH, 'armsUp']], at=a(0.05), **ALIEN('kiki')), ch('tess', 1460, G, 350, [[0, 'happy'], [OH, 'love']], pose=[[0, 'wave'], [OH, 'armsUp']], at=a(0.15), **ALIEN('tess')),
    X('bag', 1140, 820, s=1.05, pour=True, at=a('the snacks', -0.2), sfx=[[a('the snacks'), 'reveal', 5]]),
    head('Any News From Space?', a('any news', -0.1), 'paper', 92, until=OH - 0.005), head('Where Are the Snacks?', a('They want'), size=96),
], **OUT)
end_screen('S66', who=('tess', 'ollie'), videos='watch another video', first=[(None, 'What Would You Put\nin the Letter?'), ('Tell me', 'Tell Me\nin the Comments!')])
end_sky()

# ---------------------------------------------------------------- write
finish_places()
merge_captions([
    ('S06', 'Has Anybody', "Let's Open", 'Has Anybody Answered? Open It!'),
    ('S14', 'This Is Ollie', 'Today: Frank', 'Ollie Plays Frank Drake'),
    ('S16', 'Ones and Zeros', 'On, and', 'Ones and Zeros. On, and Off'),
    ('S24', 'DNA!', 'The Recipe', 'DNA, the Recipe for Life!'),
    ('S48', 'They Might', '...or Hungry', 'They Might Be Mean... or Hungry!'),
    ('S51', "So Who's", 'Nobody Knows', "Who's Right? Nobody Knows!"),
    ('S55', 'Oops', 'We Texted', 'Oops! An Empty House'),
    ('S62', 'Will Anybody', 'Probably Not', 'Will Anybody Read It? Probably Not'),
])
fit_captions()
finish_checked(expect=[f'S{i:02d}' for i in range(1, 67)])
