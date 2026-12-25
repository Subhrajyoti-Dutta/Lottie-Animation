"""Writes scenes.json for video 008 (mind-control parasites). Times are fractions of each scene.

Run: python3 videos/008-mind-control-parasites/make_scenes.py
Every action is timed to the narrator's word with a('phrase') (from narration/timing.json, so a re-recorded narration
re-times everything). Every scene happens in a drawn place (places.tsx). The cast plays the animals in costume.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
import scenekit as sk
from channel import end_screen, finish_checked
from captions import fit_captions, merge_captions
from places import finish_places, settle, end_sky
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


# ---------------------------------------------------------------- costumes
def costume(kind):
    return {
        None: [],
        'cricket': [dict(t='x008_hindlegs', at='body', dy=-28, behind=True), dict(t='x008_antennae', at='head', dy=6, len=120, spread=30)],
        'fish': [dict(t='x008_fins', at='body', dy=-42, behind=True)],
        'ant': [dict(t='x008_antennae', at='head', dy=6, len=80, spread=24)],
        'roach': [dict(t='x008_shell', at='body', dy=-36, behind=True), dict(t='x008_antennae', at='head', dy=6, len=150, spread=28)],
        'caterpillar': [dict(t='x008_segments', at='body', dy=-30, behind=True), dict(t='x008_antennae', at='head', dy=6, len=46, spread=20)],
        'rat': [dict(t='x008_tail', k='rat', at='body', dy=-10, behind=True), dict(t='x008_ears', k='rat', at='head', dy=10)],
        'chimp': [dict(t='x008_ears', k='chimp', at='head', dy=0)],
        'hyena': [dict(t='x008_tail', k='cat', at='body', dy=-20, behind=True, color='tangerine'), dict(t='x008_ears', k='hyena', at='head', dy=10)],
        'wolf': [dict(t='x008_tail', k='wolf', at='body', dy=-20, behind=True, color='paper'), dict(t='x008_ears', k='wolf', at='head', dy=12, color='paper')],
        # Bo, the predators
        'bird': [dict(t='x008_wings', at='body', dy=-40, behind=True), dict(t='x008_beak', at='face', dy=34)],
        'cow': [dict(t='x008_ears', k='cow', at='head', dy=22, color='grape')],
        'cat': [dict(t='x008_tail', k='cat', at='body', dy=-20, behind=True, color='grape'), dict(t='x008_ears', k='cat', at='head', dy=16, color='grape')],
        'lion': [dict(t='x008_mane', at='face', dy=0, behind=True)],
        'cougar': [dict(t='x008_tail', k='cat', at='body', dy=-20, behind=True, color='tangerine'), dict(t='x008_ears', k='wolf', at='head', dy=16, color='tangerine')],
        # researchers
        'coat': [dict(t='x008_coat', at='body', dy=-50)],
    }[kind]



# ---------------------------------------------------------------- helpers
OUT = dict(floor=False)     # every place brings its own ground
G = 960                     # where the cast stands


def X(name, x, y, **k): return dict(t='x008_' + name, x=x, y=y, enter=k.pop('enter', 'fade'), **k)
def place(name, *items, **k):
    """A full-frame place; items: the furniture to draw (none given = the place's usual furniture, '-' = none)."""
    if items: k['items'] = [i for i in items if i != '-']
    return X(name, 960, 540, ident='place-' + name, enter='iris', **k)
def small(s, x, y, at=0, size=42, color='paper', **k): return tx(s, x, y, size, color, at=at, **k)
def head(s, at=0, color='lemon', size=68, y=120, **k):
    """Heading, kept clear of the chapter label on the left."""
    return tx(s, k.pop('x', 980), y, min(size, int(900 / (0.53 * max(map(len, s.split('\n')))))), color, at=at, **k)
def ramp(p, q, v0=0, v1=1): return [[p, v0], [q, v1]]
def cast(who, x, expr, kind=None, **k):
    """A cast member in an animal costume."""
    return ch(who, x, k.pop('y', G), k.pop('h', 320), expr, wear=costume(kind) + list(k.pop('extra', ())), **k)
def ollie(x, expr, kind=None, **k): return cast('ollie', x, expr, kind, **k)
def bo(x, expr, kind=None, **k): return cast('bo', x, expr, kind, hat=kind is None, **k)
def ic(k, x, y, s=120, **kw): return X('icon', x, y, k=k, s=s, **kw)
def strings(s=1.0, snap=0.0, **k): return dict(t='x008_strings', at='head', s=s, snap=snap, **k)
def xray(mode, k=1, o=1, side=1, r=130, **kw):
    """A round window beside the head that shows what is inside, with a pointer to the body."""
    dx, dy = 250 * side, -215
    return dict(t='x008_xray', at='body', mode=mode, k=k, o=o, dx=dx, dy=dy, r=r, px=-dx * 0.62, py=-dy * 0.55, **kw)
def show(p, q): return [[0, 0], [p, 0], [q, 1]]
def gone(o, sec): return o + [[1 - 0.6 / sec, 1], [1, 0]]                                      # fades before the scene ends
def source(s, at): return cap(s, at=at)
LX, LY, LH = 1540, 560, 600
def ladder(lit, wheel=None, **k): return X('ladder', LX, LY, h=LH, lit=lit, wheel=lit if wheel is None else wheel, ident='ladder', **k)


# ================================================================ 1. The Cricket and the Pond
a = A('S01')
scene('S01', [
    place('pondside'),
    ollie([[0, 240], [a("he's walking", 0.2), 240], [1, 470]], [[0, 'happy'], [a("he's walking"), 'excited']], 'cricket', h=350, entrance='none', pose=[[0, None], [a('playing a cricket', -0.2), 'wave'], [a("he's walking"), None]]),
    head('A Quiet Night', a("It's a quiet"), size=84, until=a('Ollie is', -0.1)), head('Ollie Is a Cricket', a('Ollie is playing', 0.1), until=a("he's walking", -0.1)), head('A Pond', a('towards a pond', -0.3), 'aqua', 84),
], **OUT)
a = A('S02')
scene('S02', [
    place('pondside', glint=[[0, 1], [a('drown', -0.3), 1], [a.end, 1.3]]),
    ollie(470, [[0, 'happy'], [a('one problem'), 'confused'], [a("can't swim"), 'worried'], [a('drown'), 'scared']], 'cricket', h=350, pose=[[0, None], [a("can't swim"), 'shrug'], [a('If he goes'), None]]),
    head("Crickets Can't Swim!", a('Crickets', -0.1), 'flamingo', 84, until=a('If he goes', -0.1)), head('He Will Almost Certainly Drown', a('almost certainly', -0.4)),
], **OUT)
a = A('S03')
IN = a('wants to reach', 0.4)
scene('S03', [
    place('pondside', ripple=[[0, 0], [IN, 0], [min(1, IN + 1.4 / a.sec), 1]], ripX=760, ripY=850),
    ollie([[0, 470], [a('going in anyway', -0.2), 470], [a('going in anyway', 1.0), 580], [a('And it wants', 0.1), 580], [IN, 660]], [[0, 'scared'], [a('going in'), 'neutral'], [a('Because something'), 'worried']], 'cricket', h=350,
          extra=[xray('worm', k=[[a('growing', -0.2), 0.1], [a('for weeks', 0.4), 1]], o=show(a('growing', -0.4), a('growing')), r=150)], sfx=[[a('growing'), 'reveal', 3]]),
    head("He's Going in Anyway!", a('going in anyway', -0.2), until=a('Not because', -0.1)), head('Not Because He Is Thirsty', a('Not because'), 'paper', until=a('Because something', -0.1)), head('Something Is Growing Inside Him', a('Because something'), 'flamingo', until=a('And it wants', -0.1)), head('It Wants the Water', a('And it wants'), 'aqua', 80),
], **OUT)
a = A('S04')
def port(x, a0, label, kids): return [dict(t='circle', x=x, y=410, r=200, fill='#3E7FC4', stroke='lemon', w=9, at=a0, sfx=[[a0, 'appear', 3]]), *kids, small(label, x, 655, a0, 52, 'lemon')]
W1, W2, W3 = a('A worm', -0.1), a('A fungus', -0.1), a('And a wasp', -0.1)
scene('S04', [
    place('hall', '-'),
    ch('stella', 960, G, 250, [[0, 'happy'], [W1, 'excited'], [W3, 'scared']], pose=[[0, 'wide'], [W1, 'pointL'], [W2, None], [W3, 'point']], entrance='none'),
    head('They Steer Animals to Their Deaths', a('that steer', -0.2), size=62),
    *port(400, W1, 'A Worm', [X('squiggle', 430, 330, len=230, sw=15, color='#FFE6B8', at=W1), ic('cricket', 380, 470, 230, at=W1)]),
    *port(960, W2, 'A Fungus', [ic('ant', 960, 450, 250, at=W2), *[dict(t='line', x=960 + d, y=220, dx=d * 0.3, dy=190, color='paper', w=6, secs=0.6, at=min(1, W2 + 0.03)) for d in (-60, 0, 60)]]),
    *port(1520, W3, 'A Wasp', [ic('roach', 1480, 480, 230, at=W3), X('wasp', [[W3, 1660], [min(1, W3 + 1.2 / a.sec), 1580]], [[W3, 300], [min(1, W3 + 1.2 / a.sec), 370]], s=1.15, at=W3, sfx=[[W3, 'zap', 2]])]),
], **OUT)
a = A('S05')
ONE = a('one in four', -0.1)
CR = [('ollie', 380), ('bo', 770), ('tess', 1150), ('kiki', 1540)]
scene('S05', [
    place('town', sx=1720),
    *[ch(w, x, G, 320, [[0, 'happy'], [ONE, 'neutral'], [a('uncomfortable'), 'worried']] if w != 'kiki' else [[0, 'happy'], [ONE, 'confused'], [a('uncomfortable'), 'thinking'], [a('steering you'), 'scared']], wear=[strings(s=[[0, 0], [a('Could one'), 0], [a('steering you', 0.2), 1]])] if w == 'kiki' else [], at=a([0.9, 0.1, 0.4, 1.2][i])) for i, (w, x) in enumerate(CR)],
    X('toxo', [[a('tiny parasite', -0.3), 960], [ONE, 960], [a('one in four', 0.7), 1540]], [[a('tiny parasite', -0.3), 400], [ONE, 400], [a('one in four', 0.7), 560]], s=[[a('tiny parasite', -0.3), 300], [ONE, 300], [a('one in four', 0.7), 130]], at=a('tiny parasite', -0.3), sfx=[[a('tiny parasite'), 'reveal', 3]]),
    head('A Tiny Parasite', a('tiny parasite', -0.2), 'flamingo', 84, until=ONE - 0.005), head('About 1 in 4 People on Earth', ONE, until=a('So by the end', -0.1)), dict(badge(980, 205, at=ONE), until=a('So by the end', -0.1)),
    head('Could One Be Steering You?', a('Could one', -0.2), 'lemon', 78),
], **OUT)

# ================================================================ 2. Why a Parasite Wants You Dead
OX, BX = 560, 1380
a = A('S06')
scene('S06', [
    place('hall', '-'),
    ollie(960, [[0, 'happy'], [a('its food', -0.1), 'worried'], [a('So why'), 'confused']], h=360, extra=[xray('worm', k=1, o=gone(show(a('For a parasite', -0.2), a('For a parasite', 0.3)), a.sec))], pose=[[0, None], [a('So why'), 'shrug']], entrance='none'),
    ic('house', 380, 360, 260, at=a('its house', -0.1), sfx=[[a('its house'), 'appear', 2]]), small('Its House', 380, 540, a('its house'), 52), ic('apple', 960, 300, 230, at=a('its food', -0.1), sfx=[[a('its food'), 'tick', 2]]), small('Its Food', 960, 460, a('its food'), 52), ic('car', 1540, 360, 260, at=a('its ride', -0.1), sfx=[[a('its ride'), 'move', 2]]), small('Its Ride', 1540, 540, a('its ride'), 52),
    head('Why Kill Your Own Home?', a('So why'), 'flamingo', 76),
], **OUT)
a = A('S07')
GO = a('completely different', -0.2)
scene('S07', [
    place('meadow', 'fence', sx=1660),
    ollie(OX, [[0, 'neutral'], [a('their childhood'), 'worried'], [GO, 'neutral']], h=360, extra=[xray('worm', k=[[0, 0.3], [a('their childhood'), 0.3], [a('in one creature', 0.4), 0.8]], side=-1, o=[[0, 0], [a(0.2), 0], [a(0.7), 1], [GO, 1], [min(1, GO + 0.04), 0]])]),
    bo(BX, [[0, 'happy'], [GO, 'shocked']], h=360, at=a('But they can', -0.2), extra=[xray('worm', k=1, side=1, o=gone(show(GO + 0.05, min(1, GO + 0.09)), a.sec))]),
    dict(t='arrow', x=OX + 230, y=560, dx=BX - OX - 460, dy=0, color='flamingo', w=14, at=GO),
    head('1 Animal Is Not Enough!', a('just one animal', -0.4), until=a('They spend', -0.1)), small('Childhood', OX, 480, a('their childhood', -0.1), 60, 'ink'), small('Babies', BX, 480, a('only have babies', -0.1), 60, 'ink'), head('Two Different Animals', GO),
], **OUT)
a = A('S08')
EAT = a('It has to be', -0.1)
scene('S08', [
    place('meadow', 'fence', sx=1660),
    ollie(OX, [[0, 'neutral'], [a('no legs'), 'sad'], [EAT, 'scared']], h=360, extra=[xray('worm', k=1, side=-1, o=gone([[0, 0], [a(0.2), 0], [a(0.7), 1]], a.sec))]),
    bo(BX, [[0, 'happy'], [a('only one way'), 'thinking'], [EAT, 'love']], h=360, pose=[[0, None], [EAT, 'reach']]),
    small('Animal 1', OX, 480, 0, 60, 'ink'), small('Animal 2', BX, 480, 0, 60, 'ink'),
    ic('car', 830, 330, 170, at=a('no legs', -0.1), until=EAT), dict(t='strike', x=830, y=330, s=190, at=a('no legs', 0.3), until=EAT, sfx=[[a('no legs', 0.3), 'tick', 3]]), ic('map', 1110, 330, 170, at=a('no map', -0.1), until=EAT), dict(t='strike', x=1110, y=330, s=190, at=a('no map', 0.3), until=EAT, sfx=[[a('no map', 0.3), 'tick', 2]]),
    head('Stuck Inside', a('stuck inside', -0.2), 'paper', 80, until=a('Often', -0.1)), head('Get Eaten!', EAT, 'flamingo', 110, sfx=[[EAT, 'impact', 3]]),
], **OUT)
a = A('S09')
CHG = a('They change', -0.1)
scene('S09', [
    place('meadow', 'fence', sx=1660),
    ollie([[0, OX], [a('in the wrong place', -0.4), OX], [a('at the wrong time', 0.4), 1080]], [[0, 'scared'], [CHG, 'neutral'], [a('at the wrong time'), 'happy']], h=360, extra=[strings(s=[[0, 0], [CHG, 0], [a('They change', 1.0), 1]])], sfx=[[CHG, 'stretch', 3]]),
    bo(BX, [[0, 'happy'], [a('wrong time'), 'excited']], h=360, pose=[[0, None], [a('wrong time'), 'armsUp']]),
    head('Like Science Fiction!', a('science fiction', -0.4), until=CHG - 0.005), head('They Change How It Behaves', CHG, 'aqua', until=a('Just enough', -0.1)), head('Wrong Place...', a('wrong place', -0.1), 'paper', 84, until=a('at the wrong time', -0.1)), head('...Wrong Time!', a('at the wrong time'), 'flamingo', 92),
], **OUT)
a = A('S10')
scene('S10', [
    place('hall', 'frames'),
    ladder(0, [[0, 0.02], [a('grab the steering', -0.2), 0.02], [a('steering wheel', 0.8), 0.6]], at=0, sfx=[[a('steering wheel'), 'glide_up', 3]]),
    ch('stella', 960, G, 340, [[0, 'happy'], [a('Others grab'), 'shocked'], [a("let's climb"), 'excited']], pose=[[0, None], [a('Some parasites'), 'point'], [a('Others grab', -0.1), 'reach'], [a("let's climb"), 'armsUp']], at=a(0.3)),
    head('It Comes in Levels', a('in levels', -0.3), until=a('Some parasites', -0.1)), head('A Gentle Nudge...', a('a gentle nudge', -0.3), 'aqua', until=a('Others grab', -0.1)), head('...or the Steering Wheel!', a('Others grab'), 'flamingo', until=a("So let's climb", -0.1)), head('Up the Ladder!', a("So let's climb"), size=84),
], **OUT)

# ================================================================ 3. Level One: The Nudge
FY = 830
a = A('S11')
scene('S11', [
    place('marsh'),
    ollie([[0, 700], [a.end, 1000]], [[0, 'happy'], [a('is playing one'), 'excited']], 'fish', y=[[0, FY], [0.5, FY - 40], [1, FY]], h=330, motion='swim', entrance='none', pose=[[0, None], [a('Ollie is playing'), 'wave']]),
    X('dots', 1430, 640, n=12, cols=4, gap=92, r=22, kind='fish', color='#DCEBFA', at=a('silvery fish', -0.3)),
    head('A Salt Marsh in California', a('salt marshes', -0.2), 'paper', until=a("It's called", -0.1)), head('The Killifish', a('a killifish', -0.3), 'paper', 88),
], **OUT)
a = A('S12')
BR = a('Well', 0)
scene('S12', [
    place('marsh'),
    ollie(960, [[0, 'happy'], [a('It covers'), 'neutral'], [a('completely fine'), 'proud'], [a('Mostly'), 'shocked']], 'fish', y=[[0, FY], [a('Mostly'), FY], [a('Mostly', 0.35), FY - 130], [a('Mostly', 0.9), FY]], h=330, motion='swim', rot=[[0, 0], [a('Mostly'), 0], [a('Mostly', 0.35), -30], [a('Mostly', 0.9), 0]],
          extra=[xray('brain', k=ramp(a('It covers'), a('thin carpet', 0.6)), o=[[0, 0], [a('tiny worm', -0.2), 0], [a('tiny worm', 0.3), 1], [a('From the outside', -0.1), 1], [a('From the outside', 0.4), 0]], r=165)]),
    head('A Tiny Worm...', a('a tiny worm', -0.2), 'paper', 80, until=a('It covers', -0.1)), head('...Covers the Brain Like a Carpet!', a('It covers'), 'paper', until=a('From the outside', -0.1)), head('It Looks Fine', a('completely fine', -0.5), 'paper', 80, until=BR), head('Mostly.', a('Mostly'), 'paper', 100),
], **OUT)
a = A('S13')
UP, TW, RO, FL = a('shot up', -0.1), a('They twisted', -0.1), a('they rolled', -0.1), a('flashed', -0.1)
scene('S13', [
    place('marsh'),
    ollie(960, [[0, 'happy'], [UP, 'excited'], [TW, 'shocked'], [RO, 'happy']], 'fish', h=330, motion='swim', y=[[0, FY], [UP, FY], [a('shot up', 0.6), FY - 160], [1, FY - 170]], rot=[[TW, 0], [a('They twisted', 0.35), -28], [a('They twisted', 0.8), 24], [a('they jerked', 0.2), -20], [a('they jerked', 0.6), 0], [RO, 0], [a('they rolled', 0.7), 74], [1, 80]], sfx=[[UP, 'jump', 3], [TW, 'stretch', 3]]),
    dict(t='burst', x=1010, y=560, r=280, color='#FFFFFF', at=FL, sfx=[[FL, 'reveal', 3]]), 
    head('Up to the Surface!', UP, 'paper', until=TW - 0.005), head('Twisting and Jerking', TW, 'paper', until=RO - 0.005), head('Rolling Over', RO, 'paper', until=FL - 0.005), head('Flash!', FL, 'paper', 110), source('Lafferty & Morris, Ecology (1996)', a('watched closely')),
], **OUT)
a = A('S14')
H1, H2 = a('the birds caught', -0.1), a('But they ate', 0.1)
scene('S14', [
    place('marsh'),
    X('dots', 480, 720, n=50, cols=10, gap=66, r=20, kind='fish', color='#E6F0FA', gone=[[0, 0], [H1, 0], [a('Just one'), 1]], at=a('healthy fish and', -0.2)), X('dots', 1440, 720, n=50, cols=10, gap=66, r=20, kind='fish', color='#FFD36A', gone=[[0, 0], [H2, 0], [a('half of the', 0.8), 26]], at=a('and infected fish', -0.2)),
    small('Healthy', 480, 510, a('healthy fish and'), 52, 'ink'), small('Infected', 1440, 510, a('and infected fish'), 52, 'ink'),
    bo([[0, 960], [H1, 960], [a('the birds caught', 0.7), 560], [H2, 960], [a('But they ate', 0.8), 1330], [a('But they ate', 1.5), 1530], [a('But they ate', 2.2), 1330], [1, 1440]], [[0, 'happy'], [a('hungry birds'), 'excited']], 'bird', y=[[0, 400], [H1, 400], [a('the birds caught', 0.7), 520], [H2, 390], [a('But they ate', 0.8), 540], [a('But they ate', 1.5), 460], [a('But they ate', 2.2), 540], [1, 410]], h=210, motion='float', entrance='float', at=a('hungry birds', -0.6), sfx=[[a('Just one'), 'tick', 3], [H2, 'move', 3]]),
    head('A Test in the Wild', a('they ran a test', -0.2), 'paper', until=a('Out of fifty', -0.1)), head('Healthy: Only 1 Eaten', a('the birds caught', -0.2), 'paper', until=a('But they ate', -0.1)), head('Infected: About Half Eaten!', H2, 'paper', 76), source('Lafferty & Morris, Ecology (1996)', a('they ran a test')),
], **OUT)
a = A('S15')
BD = a('Into a bird', -0.1)
scene('S15', [
    place('marsh'),
    ollie(620, [[0, 'neutral'], [a('to grow up'), 'worried'], [BD, 'scared']], 'fish', y=FY, h=300, motion='swim', extra=[xray('worm', k=0.6, side=1, r=110, o=[[0, 1], [BD, 1], [min(1, BD + 0.08), 0]])]),
    bo([[0, 2150], [BD - 0.02, 2150], [min(1, BD + 0.9 / a.sec), 1200]], [[0, 'happy'], [BD, 'excited']], 'bird', y=[[0, 250], [BD, 250], [min(1, BD + 0.9 / a.sec), 540]], h=300, motion='float', entrance='none', at=max(0, BD - 0.02), sfx=[[BD, 'big', 3]]),
    head('Where Does the Worm Grow Up?', a('And where'), 'paper', until=BD - 0.005), head('Into a Bird!', BD, 'paper', 100),
], **OUT)
a = A('S16')
ND = a('only a nudge', -0.1)
scene('S16', [
    place('hall', 'frames'),
    ladder([[0, 0], [ND, 0], [a('only a nudge', 0.8), 1]], [[0, 0.02], [ND, 0.02], [a('only a nudge', 1.0), 1]], at=0, sfx=[[ND, 'reveal', 3]]),
    ch('stella', 1010, G, 340, [[0, 'neutral'], [a('flashes a little'), 'worried'], [ND, 'happy'], [a('a nudge is enough'), 'proud']], pose=[[0, None], [ND, 'point']], at=a(0.2)),
    ic('fish', [[a('It just', -0.1), 560], [a('right where', 0.4), 760]], 500, 220, at=a('It just', -0.1), until=ND), dict(t='burst', x=700, y=470, r=150, color='lemon', at=a('flashes a little', 0.2), until=ND),
    head('Not a Zombie', a("isn't a zombie", -0.2), 'paper', 80, until=a('It just', -0.1)), head('Too Flashy, in the Wrong Place', a('It just'), until=ND - 0.005), head('Just a Nudge', ND, 'aqua', 88, until=a('But for the worm', -0.1)), head('A Nudge Is Enough!', a('a nudge is enough', -0.2), size=84),
], **OUT)

# ================================================================ 4. Level Two: The Timetable
a = A('S17')
scene('S17', [
    place('meadow', 'barn', sx=300),
    bo(1240, [[0, 'happy'], [a('liver fluke'), 'confused'], [a('grows up inside'), 'worried']], 'cow', h=370, entrance='none'),
    X('squiggle', 640, 560, len=ramp(a('the liver fluke', -0.3), a('flat worm', 0.3), 120, 420), sw=30, color='#FF9A7A', at=a('the liver fluke', -0.3), ident='fluke', sfx=[[a('the liver fluke'), 'reveal', 3]]),
    head('Level 2 Has a Schedule!', a('Level two', -0.1), until=a('Meet the', -0.1)), head('The Liver Fluke', a('the liver fluke', -0.2), 'flamingo', 88, until=a('it grows up', -0.1)), head('It Grows Up Inside Cows and Sheep', a('it grows up')),
], **OUT)
a = A('S18')
STP = [('cow', "cow's droppings", 'Eggs Come Out', 330, 0.62), ('snail', 'a snail eats', 'A Snail Eats Them', 750, 1), ('slime', 'coughs up', 'Balls of Slime', 1170, 1), ('ant', 'an ant eats', 'An Ant Eats Those', 1590, 1)]
scene('S18', [
    place('meadow', 'barn', sx=300),
    *[ic(k, x, 420, 270 * m + 40, at=a(p, -0.2), sfx=[[a(p), ['appear', 'tick', 'jump', 'reveal'][i], 3]], **({'ident': 'first'} if not i else {})) for i, (k, p, s, x, m) in enumerate(STP)],
    *[small(s, x, 590, a(p), 44, 'ink') for k, p, s, x, m in STP],
    *[dict(t='arrow', x=x0 + 130, y=420, dx=160, dy=0, color='flamingo', w=11, at=a(p, -0.3)) for x0, p in ((330, 'a snail eats'), (750, 'coughs up'), (1170, 'an ant eats'))],
    ch('kiki', 960, G, 270, [[0, 'neutral'], [a('a snail eats'), 'confused'], [a('coughs up'), 'worried'], [a('an ant eats'), 'shocked'], [a('Nature is'), 'scared']], pose=[[0, None], [a('Nature is'), 'shrug']], at=a(0.4)),
    head('Nature Is Disgusting!', a('Nature is', -0.1), 'flamingo', 88),
], **OUT)
a = A('S19')
scene('S19', [
    place('meadow', 'barn', sx=300),
    ollie(600, [[0, 'neutral'], [a('inside a cow'), 'worried'], [a("cows don't"), 'happy'], [a('not on purpose'), 'scared']], 'ant', h=300, extra=[xray('flukes', k=0, side=-1, r=120)]),
    bo(1320, [[0, 'happy'], [a("cows don't"), 'confused'], [a('At least'), 'thinking']], 'cow', h=370, pose=[[0, None], [a("cows don't"), 'shrug']]),
    dict(t='arrow', x=780, y=560, dx=340, dy=0, color='lemon', w=12, at=a('it needs to be', -0.1)), dict(t='strike', x=950, y=560, s=180, at=a("cows don't", 0.2), sfx=[[a("cows don't"), 'tick', 3]]),
    head('Inside an Ant...', a('inside an ant', -0.3), 'paper', until=a('But it needs', -0.1)), head('...but It Needs a Cow', a('But it needs'), until=a("And cows don't", -0.1)), head("Cows Don't Eat Ants!", a("And cows don't"), 'flamingo', until=a('At least', -0.1)), head('Not on Purpose...', a('At least'), 'paper', 80),
], **OUT)
a = A('S20')
JW = a('right beside', -0.2)
scene('S20', [
    place('micro', '-', warm=0.2),
    X('antinside', 940, 560, fluke=[[0, 0.02], [a('travels up', -0.1), 0.02], [a("the ant's head", 0.8), 0.9], [JW, 0.9], [a('control the jaws'), 1]], bite=[[0, 0], [a('control the jaws'), 0], [a('control the jaws', 0.5), 1]], at=0, sfx=[[a('travels up'), 'glide_up', 3], [a('control the jaws', 0.4), 'impact', 3]]),
    head('1 Fluke Goes to the Head', a('one single fluke', -0.2), until=JW - 0.005), head('Right Beside the Jaw Nerves', JW, 'aqua'),
    small('Jaws', 420, 800, a('the jaws', -0.2), 50, 'lemon'), source('Natural History Museum, London', a('one single fluke')),
], **OUT)
GX, GB, GH = 960, 980, 560
TOP = GB - GH + 190
a = A('S21')
CLB, BT = a('It climbs', -0.1), a('bites down', -0.1)
scene('S21', [
    place('meadow', '-', sx=300, day=[[0, 0.9], [a('evening comes', -0.4), 0.8], [a('cools down', 0.6), 0.32], [a('Right where', -0.2), 0.3], [a('for breakfast', 0.4), 0.62]]),
    X('blade', GX, GB, h=GH, at=0, ident='blade'),
    *[ic('ant', [[0, 420 + 110 * i], [a('leaves its sisters', -0.2), 420 + 110 * i], [a('leaves its sisters', 2.6), -260 + 110 * i]], 990, 90, pop=False) for i in range(3)],
    ollie([[0, 760], [a('leaves its sisters', 0.2), 760], [CLB, 930]], [[0, 'happy'], [a('The ant leaves'), 'neutral'], [BT, 'asleep']], 'ant', y=[[0, G], [CLB, G], [BT, TOP]], h=[[0, 280], [CLB, 280], [BT, 200]], sfx=[[CLB, 'glide_up', 3], [BT, 'impact', 2]]),
    bo([[0, 2200], [a('Right where', -0.3), 2200], [a('Right where', 1.3), 1450]], [[0, 'happy'], [a('for breakfast'), 'excited']], 'cow', h=360, entrance='none', at=a('Right where', -0.3)),
    head('The Evening Cools Down', a('evening comes', -0.1), 'paper', until=a('The ant leaves', -0.1)), head('Up the Grass...', CLB, until=BT - 0.005), head('...Bite, and Hang On!', BT, 'aqua', until=a('Right where', -0.1)), head('Breakfast Time', a('Right where'), 'flamingo', 84),
], **OUT)
a = A('S22')
LG = a('lets go', -0.1)
scene('S22', [
    place('meadow', '-', sx=300, day=[[0, 0.62], [a('midday sun', 0.4), 1]]),
    X('blade', GX, GB, h=GH, ident='blade'),
    X('thermo', 1420, 740, h=360, v=[[a('midday sun', -0.4), 0.25], [a('would cook', 0.4), 0.95]], at=a('midday sun', -0.4), sfx=[[a('would cook'), 'rise', 3]]),
    ollie([[0, 930], [LG, 930], [a('climbs down', 0.6), 760]], [[0, 'asleep'], [a('would cook'), 'worried'], [a('would die'), 'scared'], [LG, 'neutral'], [a('back to normal'), 'happy']], 'ant', y=[[0, TOP], [LG, TOP], [a('climbs down', 0.6), G]], h=[[0, 200], [LG, 200], [a('climbs down', 0.6), 280]], sfx=[[LG, 'glide_down', 3]]),
    head('The Clever Part!', a('the clever part', -0.3), until=a('In the midday', -0.1)), head('Too Hot Up There!', a('would cook', -0.3), 'flamingo', 80, until=a('So when', -0.1)), head('So It Lets Go', LG, until=a('and goes back', -0.1)), head('Back to Normal', a('and goes back'), 'aqua', 80), source('University of Copenhagen (2023)', a('So when')),
], **OUT)
a = A('S23')
U1, D1, AG, TT = a('Cool evening', -0.2), a('Hot day', -0.2), a('Again and again', -0.2), a("That's a timetable", -0.1)
cyc = [[0, 1], [U1, 0.9], [a('Cool evening', 0.8), 0.3], [D1, 0.3], [a('Hot day', 0.8), 1], [AG, 1], [a('Again and again', 0.7), 0.3], [a('Again and again', 1.6), 1], [a('until a cow', 0.6), 0.55]]
scene('S23', [
    place('meadow', '-', sx=300, day=cyc),
    X('blade', GX, GB, h=GH, ident='blade'),
    ollie([[0, 760], [U1, 760], [a('Cool evening', 0.8), 930]], [[0, 'happy'], [U1, 'neutral']], 'ant', y=[[0, G], [U1, G], [a('Cool evening', 0.9), TOP], [D1, TOP], [a('Hot day', 0.9), G], [AG, G], [a('Again and again', 0.7), TOP], [a('Again and again', 1.5), G], [a('until a cow', 0.5), TOP]], h=[[0, 280], [U1, 280], [a('Cool evening', 0.9), 200]]),
    X('dial', 480, 520, r=130, a=[[0, 0], [U1, 0], [a('Cool evening', 0.8), 180], [D1, 180], [a('Hot day', 0.8), 360], [AG, 360], [a('Again and again', 1.6), 1080], [a('until a cow', 0.6), 1260]], at=a(0.1), sfx=[[AG, 'step', 3]]),
    bo([[0, 2200], [a('until a cow', -0.5), 2200], [a('until a cow', 0.9), 1450]], [[0, 'happy'], [TT, 'excited']], 'cow', h=360, entrance='none', at=a('until a cow', -0.5)),
    head('Cool: Up the Grass', U1, 'aqua', until=D1 - 0.005), head('Hot: Back Down', D1, 'tangerine', until=AG - 0.005), head('Again and Again', AG, 'paper', until=a("That's not", -0.1)), head('Not a Mistake...', a("That's not"), 'paper', until=TT - 0.005), head('...a Timetable!', TT, size=96),
], **OUT)

# ================================================================ 5. Level Three: The Leash
CX = 430
a = A('S24')
scene('S24', [
    place('pondside'),
    ollie(CX, [[0, 'happy'], [a('is a hairworm'), 'worried'], [a('three or four'), 'shocked']], 'cricket', h=350, entrance='none', extra=[xray('worm', k=1, r=130, o=[[0, 0], [a('The creature inside', -0.2), 0], [a('The creature inside', 0.3), 1], [a('And it can grow', -0.1), 1], [a('And it can grow', 0.3), 0]])]),
    X('squiggle', 1130, 470, len=[[a('And it can grow', -0.2), 160], [a('longer than', 0.4), 1080]], sw=20, color='#FFE6B8', at=a('And it can grow', -0.2), ident='worm', sfx=[[a('three or four'), 'stretch', 3]]),
    head('Back to Our Cricket!', a('Now, back', -0.1), until=a('The creature', -0.1)), head('The Hairworm', a('a hairworm', -0.2), 'flamingo', 92, until=a('And it can', -0.1)), head('3 or 4 Times Longer Than the Cricket!', a('three or four', -0.3)),
], **OUT)
a = A('S25')
scene('S25', [
    place('pondside'),
    X('squiggle', 1130, 470, len=1080, sw=20, color='#FFE6B8', until=a('Imagine a rope', 0.3), ident='worm'),
    X('longrope', 1080, 500, w=1140, k=ramp(a('Imagine a rope'), a('as you are', 0.2)), at=a('Imagine a rope', -0.1), until=a('folded up', 0.4), sfx=[[a('Imagine a rope'), 'stretch', 3]]),
    ch('kiki', 1000, 1040, 340, [[0, 'happy'], [a('three times'), 'amazed'], [a('folded up'), 'scared'], [a('Sorry'), 'worried']], pose=[[0, None], [a('Imagine a rope'), 'reach'], [a('folded up'), 'hug'], [a('Sorry'), 'shrug']], at=a(0.2), wear=[xray('worm', k=ramp(a('folded up', 0.3), a('your belly', 0.4), 0.3, 1.0), r=150, o=show(a('folded up', 0.2), a('folded up', 0.6)))]),
    ollie(CX, [[0, 'worried'], [a('Yeah'), 'sad']], 'cricket', h=350),
    head('A Rope 3 Times as Long as You...', a('Imagine a rope'), until=a('folded up', -0.1)), head('...Inside Your Belly!', a('folded up'), 'flamingo', 84, until=a('Yeah', -0.1)), head('Sorry About That', a('Sorry'), 'paper', 76),
], **OUT)
a = A('S26')
J = a('The cricket jumps', -0.1); LD = a('The cricket jumps', 0.6)
scene('S26', [
    place('pondside', ripple=[[0, 0], [LD, 0], [min(1, LD + 1.6 / a.sec), 1]], ripX=880, ripY=850),
    ollie([[0, CX], [a('So it needs', 0.3), CX], [J, 580], [LD, 880]], [[0, 'neutral'], [J, 'excited']], 'cricket', y=[[0, G], [J, G], [a('The cricket jumps', 0.3), 640], [LD, 870]], h=350, until=min(1, LD + 0.3 / a.sec), sfx=[[J, 'jump', 3], [LD, 'impact', 3]]),
    X('squiggle', [[0, 1200], [a('wriggles out', -0.1), 900], [1, 1560]], [[0, 850], [a('wriggles out', -0.1), 850], [1, 830]], len=ramp(a('wriggles out', -0.1), a('swims away'), 80, 520), sw=20, color='#FFE6B8', speed=7, at=a('wriggles out', -0.1), sfx=[[a('wriggles out'), 'reveal', 3]]),
    X('squiggle', 1240, 500, len=420, sw=20, color='#FFE6B8', at=a(0.0), until=a('So it needs', 0.1), ident='worm'),
    head('The Worm Lives in Water', a('lives in water', -0.5), until=a('So it needs', -0.1)), head('It Needs a Ride!', a('So it needs'), 'aqua', 84, until=J - 0.005), head('Splash!', LD - 0.01, 'aqua', 110, until=a('and the worm', -0.1)), head('The Worm Is Free', a('and the worm'), size=84),
], **OUT)
a = A('S27')
scene('S27', [
    place('lab', 'window', 'shelf'),
    ollie(700, [[0, 'neutral'], [a('thirsty'), 'tired'], [a('a myth'), 'happy']], 'cricket', h=340, at=a(0.1)),
    ic('glass', 1080, 420, 300, at=a('thirsty', -0.4), until=a('In 2011', 0.3), sfx=[[a('thirsty'), 'appear', 2]]), stamp('Myth!', 1080, 420, at=a('a myth', -0.1), size=130),
    ch('tess', 1200, G, 340, [[0, 'happy'], [a('to the test'), 'excited']], pose=[[0, None], [a('to the test', -0.3), 'point']], wear=costume('coat'), at=a('In 2011', -0.2)),
    head('Does the Worm Make It Thirsty?', a('makes the cricket', -0.4), 'paper', until=a("But that's", -0.1)), head("No! That's a Myth", a("But that's"), 'flamingo', 80, until=a('In 2011', -0.1)), head('Tested in 2011', a('In 2011'), 'paper', 80),
], **OUT)
a = A('S28')
EV, HL = a('Every single', -0.2), a('Healthy ones', -0.2)
scene('S28', [
    place('lab', '-'),
    X('arena', 520, 520, w=720, h=440, mode='light', k=[[0, 0], [EV, 0], [a('towards a lamp', 0.6), 1]], lamp=show(a('It was light'), a('It was light', 0.5)), at=a('It was light', -0.5), sfx=[[a('It was light'), 'reveal', 3]]), small('Infected: All of Them', 520, 800, EV, 46, 'lemon'),
    X('arena', 1400, 520, w=720, h=440, mode='wander', at=HL, sfx=[[HL, 'move', 2]]), small("Healthy: Many Don't Bother", 1440, 800, HL, 46, 'paper'),
    ch('tess', 960, G + 20, 230, [[0, 'neutral'], [a('It was light'), 'amazed'], [HL, 'happy']], pose=[[0, None], [EV, 'pointL'], [HL, 'point']], wear=costume('coat')),
    head('Not Thirst...', a('had nothing', -0.2), 'paper', 80, until=a('It was light', -0.1)), head('...Light!', a('It was light'), size=100, until=EV - 0.005), head('Every Single One Went to the Lamp', EV), source('Ponton et al., Behavioral Ecology (2011)', EV),
], **OUT)
a = A('S29')
WT = a('Water!', -0.1)
scene('S29', [
    place('pondside', glint=[[0, 0.6], [a('What shines'), 0.6], [WT, 1], [a('Water!', 0.8), 1.5]]),
    ollie([[0, CX], [a('may simply', 0.2), CX], [1, 640]], [[0, 'thinking'], [WT, 'amazed'], [a('straight into'), 'love']], 'cricket', h=350, pose=[[0, 'chin'], [WT, 'reach'], [a('The cricket may'), None]], at=a(0.2)),
    head('Why Light?', a('So why light', -0.1), 'paper', 92, until=a('Well, think', -0.1)), head('What Shines at Night?', a('What shines', -0.1), 'paper', 76, until=WT - 0.005), head('Water!', WT, 'aqua', 112, sfx=[[WT, 'reveal', 3]], until=a('The cricket may', -0.1)), head('Following the Shimmer...', a('The cricket may')),
], **OUT)
a = A('S30')
FD = a('the spell fades', -0.1)
scene('S30', [
    place('pondside', glint=[[0, 1.5], [0.12, 0.6]]),
    ollie([[0, 640], [a('climb back out', -0.3), 640], [a('climb back out', 0.8), 470]], [[0, 'confused'], [a('climb back out'), 'worried'], [FD, 'happy'], [a('live on'), 'excited']], 'cricket', h=350,
          extra=[dict(t='x008_wet', at='body', o2=[[0, 1], [FD, 1], [min(1, FD + 0.1), 0]]), strings(s=[[0, 0], [a(0.9), 0.9], [1, 0.9]], snap=[[0, 0], [FD, 0], [a('the spell fades', 0.8), 1]])], pose=[[0, None], [a('live on'), 'armsUp']], sfx=[[FD, 'stretch', 3]]),
    X('tl', 1230, 500, w=820, k=[[0, 0], [a('about a day', -0.3), 0.02], [a('about a day', 0.3), 0.16], [a('for months', -0.2), 0.16], [a('for months', 0.8), 1]], marks=[dict(x=0.14, label='1 Day'), dict(x=0.96, label='Months')], size=52, at=a('about a day', -0.3)),
    head("It Doesn't Always Die!", a("doesn't always", -0.2), 'aqua', until=a('If it can', -0.1)), head('The Spell Fades', FD, size=84, until=a('And some', -0.1)), head('Some Live On for Months', a('And some'), 'aqua'),
], **OUT)
a = A('S31')
LS = a("It's on a leash", -0.1)
scene('S31', [
    place('hall', 'frames'),
    ladder([[0, 2], [LS, 2], [a("It's on a leash", 0.8), 3]], sfx=[[LS, 'reveal', 3]]),
    ollie(560, [[0, 'happy'], [LS, 'confused'], [a('the zombies'), 'scared']], 'cricket', h=330, at=a(0.1)),
    ch('stella', 1050, G, 330, [[0, 'happy'], [LS, 'excited'], [a('the zombies'), 'shocked']], pose=[[0, None], [LS, 'point'], [a('the zombies'), 'shrug']], at=a(0.4)),
    ic('leash', 800, 410, 280, at=LS), head('Not Destroyed...', a("isn't destroyed", -0.3), 'paper', until=LS - 0.005), head('...on a Leash!', LS, size=92, until=a('But first', -0.1)), head('But First: Zombies!', a('But first'), 'flamingo', 84),
], **OUT)

# ================================================================ 6. Level Four: The Puppet
SX, LFY = 1180, 330
UNDER = LFY + 275
def march(a0=0, n=6, y=1010, **k): return [ic('ant', [[0, 1500 - 250 * i], [1, 2150 - 250 * i]], y, 110, pop=False, at=a0, **k) for i in range(n)]
a = A('S32')
scene('S32', [
    place('rainforest', 'big'),
    *march(),
    ollie(960, [[0, 'happy'], [a('is hunting ants'), 'scared'], [a('the very same'), 'worried']], 'ant', h=330, entrance='none'),
    X('spores', 960, 150, w=1300, h=680, n=44, k=show(a('is hunting'), a('is hunting', 1.0)), at=a('a fungus', -0.2)),
    head('A Fungus Is Hunting Ants!', a('a fungus', -0.2), 'flamingo', 76, until=a("It isn't even", -0.1)), head('Not Even an Animal', a("It isn't even"), 'paper', until=a('But it plays', -0.1)), head('The Same Deadly Game', a('But it plays')),
], **OUT)
a = A('S33')
LV, CL, BT, DI = a('leaves the trail', -0.1), a('It climbs', -0.1), a('It bites', -0.1), a('And it dies', -0.1)
stem = [X('stem', SX, 975, h=975 - LFY, ident='stem'), X('leaf', SX + 230, LFY, w=560, ident='leaf')]
scene('S33', [
    place('rainforest', 'big'), *march(), *stem,
    ollie([[0, 700], [LV, 700], [CL, SX - 90]], [[0, 'happy'], [LV, 'neutral'], [BT, 'neutral'], [DI, 'asleep']], 'ant', y=[[0, G], [CL, G], [BT, UNDER]], h=[[0, 320], [CL, 320], [BT, 240]], extra=[strings(s=[[0, 0], [LV, 0], [a('leaves the trail', 0.6), 1]])], sfx=[[LV, 'stretch', 3], [CL, 'glide_up', 3], [BT, 'impact', 2]]),
    head('It Leaves the Trail', LV, 'paper', until=CL - 0.005, x=780), head('Climbs a Plant', CL, 'paper', until=BT - 0.005, x=780), head('Bites a Leaf', BT, size=84, x=780, until=DI - 0.005), head('...and Never Lets Go', DI, 'flamingo', x=780), source('Hughes et al., BMC Ecology (2011)', CL),
], **OUT)
a = A('S34')
scene('S34', [
    place('rainforest', 'big'), *stem,
    ollie(SX - 90, 'asleep', 'ant', y=UNDER, h=240, extra=[strings(s=1)]),
    *[dict(t='circle', x=x, y=500, r=120, fill='#2F6A8A', stroke='lemon', w=8, at=a(p, -0.1), sfx=[[a(p), 'appear', 3]]) for x, p in ((280, "It's cool"), (560, 'damp'), (840, 'and shady'))],
    X('thermo', 280, 560, h=130, v=0.2, at=a("It's cool")), ic('smell', 560, 500, 130, at=a('damp')), ic('leaf', 840, 500, 170, at=a('and shady')),
    small('Cool', 280, 680, a("It's cool"), 50), small('Damp', 560, 680, a('damp'), 50), small('Shady', 840, 680, a('and shady'), 50),
    head('Why There?', a('Why there', -0.1), 'paper', 84, until=a('Because that spot', -0.1), x=780), head('The Perfect Spot for a Fungus', a('Because that spot'), x=780, until=a('Like a green', -0.1)), head('Like a Greenhouse!', a('Like a green'), 'aqua', 80, x=780),
], **OUT)
a = A('S35')
SK_, SP = a('a stalk grows', -0.1), a('it rains spores', -0.1)
scene('S35', [
    place('rainforest', 'big'), *stem,
    X('stalk', SX - 110, UNDER - 190, k=ramp(SK_, a('a stalk grows', 1.4)), at=SK_, sfx=[[SK_, 'stretch', 3]]),
    ollie(SX - 90, 'asleep', 'ant', y=UNDER, h=240, extra=[strings(s=[[0, 1], [SK_, 1], [min(1, SK_ + 0.1), 0]])]),
    X('spores', SX - 370, UNDER - 270, w=620, h=640, n=60, k=show(SP, a('it rains spores', 0.8)), at=SP, sfx=[[SP, 'fear', 2]]), *march(SP),
    head('A Few Days Later...', a('A few days', -0.1), 'paper', until=SK_ - 0.005, x=780), head('A Stalk Grows Out!', SK_, 'flamingo', 80, x=780, until=SP - 0.005), head("It's Raining Spores", SP, size=80, x=780),
], **OUT)
a = A('S36')
scene('S36', [
    place('hall', 'frames'),
    X('leaf', 1040, 470, w=700, stone=ramp(a('a fossil leaf', -0.6), a('a fossil leaf', 0.3)), bites=ramp(a('the same bite', -0.2), a('bite marks', 0.8)), still=True, at=a(0.0), sfx=[[a('a fossil leaf'), 'reveal', 3]]),
    ch('reggie', 1560, G, 330, [[0, 'neutral'], [a('Scientists found'), 'amazed'], [a('million years'), 'shocked']], pose=[[0, None], [a('the same bite', -0.2), 'pointL']], wear=costume('coat'), at=a('Scientists found', -0.4)),
    head('For a Very Long Time...', a('very long time', -0.5), 'paper', until=a('Scientists found', -0.1)), head('The Same Bite Marks!', a('the same bite', -0.2), until=a("It's about", -0.1)), head('48 Million Years Old', a('48 million', -0.3), 'aqua', 84), dict(badge(980, 205, at=a('48 million'), s='estimate')),
], **OUT)
a = A('S37')
WR = a("And it's wrong", -0.1)
scene('S37', [
    place('hall', '-'),
    ch('kiki', 1500, G, 340, [[0, 'thinking'], [a('Right?'), 'happy'], [a('almost everybody'), 'proud'], [WR, 'shocked']], pose=[[0, 'chin'], [a('Right?'), 'wide'], [WR, 'shrug']], at=a(0.2)),
    dict(t='circle', x=760, y=520, r=290, fill='#3E7FC4', stroke='lemon', w=9, at=a(0.1)), ollie(760, 'neutral', 'ant', y=770, h=290, at=a(0.3), entrance='none', extra=[strings(s=ramp(a('pulling the strings', -0.2), a('pulling the strings', 0.4)), len=175)]), X('brain', 760, 330, s=170, glow=1, at=a("the ant's brain", -0.3), sfx=[[a("the ant's brain"), 'appear', 3]]),
    stamp('Wrong!', 760, 520, at=WR, size=150),
    head('The Fungus Sits in the Brain?', a('must be sitting', -0.3), 'paper', until=WR - 0.005), head('Not True!', WR, 'flamingo', 92),
], **OUT)
a = A('S38')
EV = a('There was fungus', -0.1)
scene('S38', [
    place('lab', '-'),
    X('antinside', 960, 500, split=[[0, 0], [a('sliced infected'), 0], [a('paper-thin', 0.3), 1], [a('rebuilt them'), 1], [a('on a computer', 0.5), 0]], fungus=ramp(EV, a('like a net', 0.4)), at=0, sfx=[[a('sliced infected'), 'step', 3], [EV, 'reveal', 3]], ident='antx'),
    ch('reggie', 230, G, 270, [[0, 'happy'], [EV, 'shocked']], pose=[[0, None], [a('rebuilt them'), 'point']], wear=costume('coat'), at=a(0.1)),
    head('About 2,000 Paper-Thin Slices', a('sliced infected', -0.1), 'paper', until=a('and rebuilt', -0.1)), head('Rebuilt on a Computer', a('and rebuilt'), 'paper', until=EV - 0.005), head('Fungus Everywhere!', EV, 'flamingo', 88, until=a('It wrapped', -0.1)), head('Around the Muscles, and Inside', a('It wrapped')), source('Fredericksen et al., PNAS (2017)', a('In 2017')),
], **OUT)
a = A('S39')
NO = a('Nothing!', -0.1)
scene('S39', [
    place('lab', '-'),
    X('antinside', 960, 500, fungus=1, clean=ramp(NO, a('Nothing!', 0.6)), ident='antx', sfx=[[NO, 'impact', 3]]),
    ch('reggie', 230, G, 270, [[0, 'thinking'], [NO, 'shocked'], [a('So how'), 'confused']], pose=[[0, 'chin'], [NO, None], [a('So how'), 'shrug']], wear=costume('coat')),
    head('But Inside the Brain?', a('But inside', -0.1), 'paper', until=NO - 0.005), head('Nothing!', NO, size=104, until=a('The fungus was', -0.1)), head('All Around It, but Not in It', a('The fungus was'), 'aqua', until=a('So how', -0.1)), head('How Does It Steer? Still a Mystery', a('So how'), 'lemon'),
], **OUT)

# ================================================================ 7. Level Five: The Surgeon
RX = 760
a = A('S40')
scene('S40', [
    place('garden', 'pots'),
    ollie(RX, [[0, 'happy'], [a('jewel wasp'), 'worried'], [a('is playing a cockroach', -0.2), 'happy'], [a('Sorry'), 'sad']], 'roach', h=350, entrance='none', pose=[[0, None], [a('is playing a cockroach', -0.2), 'wave'], [a('Sorry'), 'shrug']]),
    X('wasp', [[a('Meet the', -0.2), 2060], [a('jewel wasp', 0.5), 1300]], [[a('Meet the', -0.2), 200], [a('jewel wasp', 0.5), 470]], s=2.3, at=a('Meet the', -0.2), ident='wasp', sfx=[[a('Meet the'), 'move', 3]]),
    head('It Operates!', a('It operates', -0.1), 'flamingo', 100, until=a('Meet the', -0.1)), head('The Emerald Jewel Wasp', a('emerald', -0.2), 'paper', until=a('And Ollie', -0.1)), head('Ollie, the Cockroach', a('And Ollie'), 'paper', until=a('Sorry', -0.1)), head('Sorry, Ollie!', a('Sorry'), 'flamingo', 88),
], **OUT)
a = A('S41')
S1, S2 = a('First, the wasp', 0.4), a('Straight into', -0.2)
def dive(s, x, y, h0=1300, v0=470): q = 1 / a.sec; return [[s, h0, v0], [s + 0.55 * q, x, y], [s + 1.0 * q, x, y], [s + 1.7 * q, h0, v0]]
D = dive(S1, RX + 330, 730) + [[S2 - 0.01, 1300, 470]] + dive(S2, RX + 235, 600)[:3] + [[1, RX + 330, 480]]
scene('S41', [
    place('garden', 'pots'),
    ollie(RX, [[0, 'worried'], [S1 + 0.03, 'shocked'], [a('its front legs'), 'confused'], [a('the second sting'), 'scared'], [S2 + 0.03, 'shocked'], [min(1, S2 + 0.12), 'neutral']], 'roach', h=350, pose=[[0, None], [a('its front legs'), 'relaxed']]),
    X('wasp', [[0, 1300]] + [[p, x] for p, x, y in D], [[0, 470]] + [[p, y] for p, x, y in D], s=2.3, ident='wasp', sfx=[[S1 + 0.4 / a.sec, 'zap', 3], [S2 + 0.4 / a.sec, 'zap', 3]]),
    X('target', RX + 120, 790, n=1, at=min(1, S1 + 0.55 / a.sec), until=a('And then comes', -0.1)), X('target', RX + 60, 665, n=2, at=min(1, S2 + 0.55 / a.sec)),
    head('Sting 1: the Body', S1, 'paper', until=a('and its front', -0.1)), head('The Front Legs Stop', a('and its front'), 'paper', until=a('And then comes', -0.1)), head('Sting 2...', a('And then comes'), 'paper', 84, until=S2 - 0.005), head('...Into the Brain!', S2, 'flamingo', 92),
], **OUT)
a = A('S42')
WK, RN, DW = a('can still walk', -0.3), a('It can still run', -0.1), a("It just doesn't", -0.1)
scene('S42', [
    place('garden', 'pots'),
    ollie([[0, RX], [WK, RX], [a('can still walk', 0.9), RX + 170], [RN, RX + 170], [a('It can still run', 0.8), 420], [a('It can still run', 1.4), RX]], [[0, 'neutral'], [WK, 'happy'], [RN, 'excited'], [DW, 'neutral']], 'roach', h=350, sfx=[[RN, 'move', 3]]),
    X('wasp', 1390, 440, s=2.3, ident='wasp'),
    dict(t='sign', x=300, y=G, s='Way Out', color='aqua', w=300, h=110, size=52, pole=220, at=a('want to escape', -0.8)),
    head('It Can Still Walk...', WK, 'paper', until=RN - 0.005), head('...and Run!', RN, 'paper', 84, until=DW - 0.005), head("It Just Doesn't Want to Escape", DW, 'flamingo'),
], **OUT)
a = A('S43')
TK, LK = a('takes it by', -0.2), a('Like a dog', -0.2)
UX = 1480
scene('S43', [
    place('garden', 'burrow', ux=UX),
    X('wasp', [[0, 1390], [a('takes it by', 0.5), RX + 270], [a('walks it home'), RX + 270], [1, 1150]], [[0, 440], [a('takes it by', 0.5), 640]], s=2.3, fx=[[0, 1], [a('and walks', -0.2), 1], [a('and walks', 0.3), -1]], ident='wasp', sfx=[[TK, 'stretch', 3]]),
    ollie([[0, RX], [a('walks it home'), RX], [1, 880]], [[0, 'neutral'], [a('almost a real'), 'worried']], 'roach', h=350),
    ic('leash', 420, 420, 260, at=LK, sfx=[[LK, 'reveal', 3]]),
    head('By the Antenna...', TK, 'paper', until=a('and walks', -0.1)), head('...and Home It Goes', a('and walks'), 'paper', until=LK - 0.005), head('Like a Dog on a Leash!', LK, 'paper', 80, until=a('This time', -0.1)), head('Almost a Real One', a('This time'), 'flamingo', 80),
], **OUT)
a = A('S44')
IN_, CLS, HT = a('Inside the burrow', -0.6), a('closes the door', -0.2), a('And when the egg', -0.1)
scene('S44', [
    place('garden', 'burrow', ux=UX),
    ollie([[0, 880], [IN_, 940], [a('the wasp lays', 0.1), UX]], [[0, 'neutral'], [a('lays an egg'), 'confused']], 'roach', h=[[0, 350], [IN_, 350], [a('the wasp lays', 0.1), 190]], y=[[0, G], [a('the wasp lays', 0.1), 956]], until=a('closes the door', 0.9), entrance='none'),
    dict(t='circle', x=UX + 38, y=905, r=17, fill='paper', stroke='paper', w=2, at=a('lays an egg', 0.2), until=a('closes the door', 0.9)),
    X('stones', UX, 956, k=ramp(CLS, a('closes the door', 1.3)), at=CLS, sfx=[[CLS, 'impact', 3]]),
    X('wasp', [[0, 1150], [a('lays an egg'), 1150], [a('closes the door'), 1050], [a('and leaves'), 1050], [a('and leaves', 1.4), -320]], [[0, 640], [a('and leaves'), 640], [a('and leaves', 1.4), 180]], s=2.3, fx=[[0, -1], [a('and leaves', -0.3), -1], [a('and leaves', 0.1), 1]], ident='wasp', sfx=[[a('and leaves'), 'move', 2]]),
    ch('kiki', 560, G, 330, [[0, 'worried'], [a('Let\'s just say'), 'scared'], [a('plenty to eat'), 'shocked']], pose=[[0, None], [a('Let\'s just say'), 'shrug'], [a('plenty to eat'), 'hug']], at=HT),
    head('An Egg...', a('lays an egg', -0.2), 'paper', 80, until=CLS - 0.005), head('...and a Closed Door', CLS, 'paper', until=HT - 0.005), head('When the Egg Hatches...', HT, 'paper', until=a("Let's just", -0.1)), head('Dinner Is Ready', a("Let's just"), 'flamingo', 84),
], **OUT)
a = A('S45')
OFFV, ON_ = a('turns down', -0.1), a('it can even wear', -0.2)
scene('S45', [
    place('micro', '-', warm=0.5),
    X('nerve', 960, 480, v=[[0, 1], [OFFV, 1], [a('want to move', 0.2), 0.08], [ON_, 0.08], [a('wear off', 0.6), 1]], at=0, sfx=[[OFFV, 'glide_down', 3], [ON_, 'glide_up', 3]]),
    X('dial', 960, 850, mode='go', r=150, label='Wants to Move', v=[[0, 0.9], [OFFV, 0.9], [a('want to move', 0.2), 0.08], [ON_, 0.08], [a('wear off', 0.6), 0.9]], at=a('the brain chemicals', -0.3)),
    head('Venom Turns the Signal Down', OFFV, 'flamingo', until=a('After about', -0.1)), head('About 3 Days Later: Back!', a('After about'), 'aqua', until=a("It isn't magic", -0.1)), head("It Isn't Magic, It's Chemistry", a("It isn't magic")), source('Gal & Libersat, Current Biology (2008)', OFFV),
], **OUT)

# ================================================================ 8. Level Six: One Gene
a = A('S46')
Q = [a("Now, let's go", 0.1), a('Smaller than a wasp', -0.1), a('Smaller than a worm', -0.1), a('Smaller than a single', -0.1)]
scene('S46', [
    place('micro'),
    X('wasp', 960, 520, s=3.4, at=0, until=Q[1] + 0.02, ident='wasp'),
    X('squiggle', 960, 540, len=[[Q[1], 620], [Q[2], 420]], sw=34, color='#FFE6B8', at=Q[1], until=Q[2] + 0.02, sfx=[[Q[1], 'glide_down', 2]]),
    ic('cell', 960, 540, [[Q[2], 420], [Q[3], 300]], at=Q[2], until=Q[3] + 0.02, sfx=[[Q[2], 'glide_down', 3]]), ic('virus', 960, 540, [[Q[3], 60], [min(1, Q[3] + 0.8 / a.sec), 300]], at=Q[3], sfx=[[Q[3], 'reveal', 3]]),
    head("Let's Go Smaller!", Q[0], size=84, until=Q[1] - 0.005), head('Smaller Than a Wasp', Q[1], 'paper', until=Q[2] - 0.005), head('Smaller Than a Worm', Q[2], 'paper', until=Q[3] - 0.005), head('Smaller Than a Cell!', Q[3], 'aqua', 84),
], **OUT)
CTX = 1195
def cater(y, **k): return X('cater', k.pop('x', CTX), y, s=k.pop('s', 125), ident=k.pop('ident', 'cater'), **k)
a = A('S47')
CL, ML, DR = a('were climbing', -0.2), a('And then, they melted', 0.3), a('They dripped', -0.1)
scene('S47', [
    place('oak'),
    cater([[0, 640], [CL, 640], [a('the trees', 0.5), 130]], walk=1, melt=ramp(ML, a('They dripped', 1.0)), fall=560, sfx=[[CL, 'glide_up', 3], [ML, 'glide_down', 3]]),
    ch('stella', 560, G + 20, 320, [[0, 'happy'], [a('something creepy'), 'worried'], [ML, 'shocked'], [DR, 'scared']], pose=[[0, None], [CL, 'point'], [ML, 'hug']], at=a(0.2)),
    head('Over 100 Years Ago...', a('More than a hundred', -0.1), 'paper', until=a('Sick cater', -0.1), x=720), head('Up to the Very Top', CL, 'paper', x=720, until=ML - 0.005), head('...and They Melted!', ML, 'lemon', 84, x=720, until=DR - 0.005), head('Drip, Drip, Drip', DR, 'paper', 80, x=720),
], **OUT)
a = A('S48')
SW, KE = a('that blocks', -0.1), a('So the caterpillar', -0.1)
scene('S48', [
    place('micro'),
    X('genes', 620, 500, n=7, hi=3, out=ramp(a('carries one gene', -0.1), a('carries one gene', 0.6)), glow=ramp(a('carries one gene', -0.1), a('carries one gene', 0.6)), at=a('But this virus', -0.2), scale=1.3, sfx=[[a('carries one gene'), 'reveal', 3]]), small('One Gene', 620, 740, a('one gene', -0.1), 56, 'lemon'),
    ic('virus', [[0, 960], [a('Normally', -0.3), 960], [a('Normally', 0.6), 620]], 480, [[0, 330], [a('Normally', -0.3), 330], [a('Normally', 0.6), 260]], at=0, until=a('carries one gene', -0.1)),
    X('switch', 1330, 480, on=[[0, 1], [SW, 1], [a('that blocks', 0.5), 0]], label='Time to Rest', at=a('stops eating', -0.2), scale=1.9, sfx=[[SW, 'tick', 3]]),
    head('A Virus Did It!', a('A virus was', -0.1), 'flamingo', 84, until=a('And in 2011', -0.1)), head('How? Solved in 2011', a('And in 2011'), 'paper', until=a('Normally', -0.1)), head('Time to Change Its Skin: Rest!', a('Normally', 0.1), 'aqua', until=a('But this virus', -0.1)), head('1 Gene Blocks the Signal', a('But this virus'), until=KE - 0.005), head('Keep Eating, Keep Climbing!', KE, 'flamingo'), source('Hoover et al., Science (2011)', a('And in 2011')),
], **OUT)
a = A('S49')
RM, BO = a('But at the bottom', -0.1), a('when they removed', -0.1)
scene('S49', [
    place('oak'),
    cater([[0, 600], [1, 580]], melt=ramp(a('still died', -0.2), a('still died', 1.0)), fall=120, at=0),
    dict(t='arrow', x=1500, y=300, dx=0, dy=460, color='flamingo', w=14, at=RM, sfx=[[RM, 'glide_down', 3]]),
    ch('stella', 560, G + 20, 320, [[0, 'thinking'], [a('still died'), 'worried'], [RM, 'amazed']], pose=[[0, 'chin'], [RM, 'point']]),
    head('Without That Gene?', BO, 'paper', 80, x=720, until=a('The caterpillars', -0.1)), head('They Still Died...', a('The caterpillars'), 'paper', x=720, until=RM - 0.005), head('...but at the Bottom!', RM, 'lemon', 80, x=720), source('Hoover et al., Science (2011)', BO),
], **OUT)
a = A('S50')
RN, NB = a('the virus rains', -0.1), a('A virus has no brain', -0.1)
scene('S50', [
    place('oak'),
    cater(130, ident='cater-top', melt=[[0, 0.3], [a('caterpillar melts', 0.5), 1]], fall=700, at=0),
    *[ic('virus', x, [[RN, 60], [min(1, RN + (1.6 + 0.3 * i) / a.sec), 700 + 40 * (i % 3)]], 84, at=RN + 0.015 * i, until=min(1.01, RN + (1.9 + 0.3 * i) / a.sec), pop=False, **({'sfx': [[RN, 'rumble', 2]]} if not i else {})) for i, x in enumerate((420, 700, 900, 300, 560, 820))],
    ollie(560, [[0, 'happy'], [RN, 'scared'], [NB, 'confused'], [a('with one gene'), 'shocked']], 'caterpillar', y=G + 20, h=300, pose=[[0, None], [RN, 'hug'], [NB, 'shrug']], at=a(0.1)),
    head("It's Raining Virus!", RN, 'lemon', 84, x=720, until=NB - 0.005), head('No Brain. Not Even a Cell!', NB, 'paper', x=720, until=a('And with one', -0.1)), head('1 Gene Is Enough', a('And with one'), 'paper', 88, x=720),
], **OUT)

# ================================================================ 9. The Cat Parasite
a = A('S51')
BIG = a('Surely this', -0.1)
scene('S51', [
    place('hall', '-'),
    *[ic(k, 420 + 270 * i, 330, 190, at=a(p, -0.1), **({'ident': 'first'} if not i else {})) for i, (k, p) in enumerate((('fish', "we've had fish"), ('ant', 'and insects'), ('cricket', 'and insects'), ('roach', 'and insects')))], *[X('brain', 420 + 270 * i, 510, s=88, at=a('Tiny brains', 0.1 * i), sfx=[[a('Tiny brains'), 'tick', 2]] if not i else []) for i in range(4)],
    X('brain', 1560, 420, s=ramp(BIG, a('a big brain', 0.4), 60, 330), at=BIG, sfx=[[BIG, 'big', 3]]),
    ch('kiki', 960, G, 320, [[0, 'happy'], [BIG, 'proud'], [a("let's talk"), 'worried']], pose=[[0, None], [BIG, 'point'], [a("let's talk"), 'hug']]),
    head('Tiny Brains!', a('Tiny brains', -0.1), size=88, until=BIG - 0.005), head("But Not a Big Brain... Right?", BIG, 'paper', until=a("let's talk", -0.3)), head("Let's Talk About Mammals", a("let's talk"), 'flamingo'),
], **OUT)
a = A('S52')
CT, CP = a('Cats!', -0.1), a('in one family', -0.3)
scene('S52', [
    place('micro', 'cells', warm=0.3, until=CP + 0.12), place('meadow', 'fence', sx=1660, at=CP),
    X('toxo', [[0, 960], [a('almost any', -0.2), 960], [a('almost any', 0.6), 960]], [[0, 520], [CP, 520], [a('in one family', 0.7), 330]], s=[[0, 420], [CP, 420], [a('in one family', 0.7), 210]], at=0),
    *[ic(k, x, y, 170, at=a('almost any', 0.25 * i), until=CP - 0.02, **({'sfx': [[a('almost any'), 'tick', 2]]} if not i else {})) for i, (k, x, y) in enumerate((('rat', 460, 380), ('cow', 1460, 380), ('bird', 460, 720), ('human', 1460, 720)))],
    bo(960, [[0, 'happy'], [CT, 'excited']], 'cat', h=380, at=CT, entrance='peek', pose=[[0, 'wide']], sfx=[[CT, 'reveal', 3]]),
    head('Toxoplasma', a('Toxoplasma', -0.1), 'flamingo', 96, until=a("It's a parasite", -0.1)), head('Just a Single Cell', a("It's a parasite"), until=a('It can live', -0.1)), head('Almost Any Warm-Blooded Animal', a('It can live'), 'paper', until=a('But it can only', -0.1)), head('Babies: Only in One Family...', a('But it can only'), 'paper', until=CT - 0.005), head('Cats!', CT, size=112),
], **OUT)
a = A('S53')
CAT = a('waits for a cat', -0.2)
scene('S53', [
    place('cellar', 'window', 'crates', wx=700),
    ollie(960, [[0, 'happy'], [a('a waiting room'), 'confused'], [a('It hides'), 'neutral'], [CAT, 'worried']], 'rat', h=360, entrance='none', extra=[xray('chair', side=1, r=170, o=gone(show(a('just a waiting', -0.2), a('just a waiting', 0.3)), a.sec))]),
    dict(t='clock', x=1590, y=560, r=100, speed=1.6, color='lemon', at=a('and it waits', -0.3), sfx=[[a('and it waits'), 'step', 2]]),
    head('A Rat Is Just a Waiting Room', a('just a waiting', -0.4), until=a('It hides', -0.1)), head('In the Muscles and the Brain', a('It hides'), 'paper', until=a('and it waits', -0.1)), head('Waiting... for a Cat', a('and it waits'), 'flamingo'), source('US CDC, Toxoplasmosis', a('It hides')),
], **OUT)
a = A('S54')
RUN, ODD, LIK = a('runs away', -0.1), a("weren't scared", -0.2), a('A few even', -0.1)
scene('S54', [
    place('cellar', 'crates', wx=700),
    bo(1500, [[0, 'happy'], [LIK, 'love']], 'cat', h=360, at=a('the smell of cat', -0.8), pose=[[0, None], [LIK, 'reach']]),
    *[ic('smell', 1300 - 130 * i, 680 - 20 * i, 130, at=a('the smell of cat', 0.15 * i)) for i in range(3)],
    ollie([[0, 760], [RUN, 760], [a('runs away', 1.0), -220]], [[0, 'happy'], [RUN, 'scared']], 'rat', h=320, until=a('runs away', 1.1), sfx=[[RUN, 'move', 3]]),
    cast('reggie', [[0, 520], [ODD, 520], [LIK, 700], [a('seemed to like', 0.8), 1080]], [[0, 'neutral'], [a('Some infected'), 'confused'], [ODD, 'happy'], [LIK, 'love']], 'rat', h=320, at=a('noticed something', -0.4), extra=[xray('chair', side=-1, r=110, o=show(a('Some infected', -0.2), a('Some infected', 0.3)))]),
    head('A Healthy Rat Runs!', RUN, 'aqua', 80, until=a('But in the year', -0.1)), head('Oxford, 2000: Something Strange', a('But in the year'), 'paper', until=a('Some infected', -0.1)), head('Not Scared Any More', ODD, until=a('They called', -0.1)), head('"Fatal Attraction"', a('They called'), 'flamingo', 88), source('Berdoy et al., Proceedings B (2000)', a('But in the year')),
], **OUT)
a = A('S55')
LOST, LEO = a('lost their fear', -0.1), a('Leopard!', -0.1)
scene('S55', [
    place('rainforest', 'big'),
    ollie([[0, 560], [LOST, 560], [LEO, 780]], [[0, 'neutral'], [LOST, 'thinking'], [LEO, 'happy'], [a('that hunt them'), 'shocked']], 'chimp', h=350, extra=[xray('chair', side=-1, r=120, o=gone(show(a('infected chimp', -0.2), a('infected chimp', 0.3)), a.sec))], entrance='none'),
    ic('leopard', 1380, 600, 360, at=LEO, sfx=[[LEO, 'fear', 3]]), *[ic('smell', 1130 + 180 * i, 760, 150, at=a('of one smell', 0.15 * i)) for i in range(3)],
    head('Not Only Rats?', a('might not stop', -0.2), 'paper', 80, until=a('In a small', -0.1)), head('A Small Study on Chimps', a('In a small'), 'paper', until=LOST - 0.005), head('No Fear of One Smell...', LOST, until=LEO - 0.005), head('Leopard!', LEO, 'flamingo', 108), source('Poirotte et al., Current Biology (2016)', a('In a small')),
], **OUT)
a = A('S56')
YS = a('And in Yellowstone', -0.2)
scene('S56', [
    place('savanna', until=YS + 0.1), place('snow', at=YS),
    ollie([[0, 480], [a('walked closer', -0.1), 480], [a('closer to lions', 0.9), 900]], [[0, 'happy'], [a('closer to lions'), 'excited']], 'hyena', h=280, until=YS + 0.02, entrance='peek', ident='ollie-hyena', at=a(0.5)), bo(1380, [[0, 'neutral'], [a('closer to lions'), 'love']], 'lion', h=400, until=YS + 0.02, at=a(0.1), entrance='none'),
    cast('reggie', [[0, 900], [a('leave home'), 900], [a('leave home', 1.0), 1180]], [[0, 'neutral'], [a('leave home'), 'excited'], [a('lead the pack'), 'proud']], 'wolf', h=370, at=YS + 0.02, entrance='none', extra=[dict(t='x008_crown', at='head', dy=-22, wob=1)]),
    *[ic('wolf', 330 + 190 * i, 880 + 24 * (i % 2), 190, at=YS + 0.03 + 0.01 * i) for i in range(2)],
    head('Hyena Cubs in Kenya', a('In Kenya', -0.1), 'paper', until=a('walked closer', -0.1)), head('Closer to the Lions!', a('walked closer'), size=84, until=YS - 0.005), head('Wolves in Yellowstone', YS, 'paper', until=a('were much more', -0.1)), head('More Likely to Leave Home...', a('were much more'), 'paper', until=a('Or even', -0.1)), head('...or to Lead the Pack!', a('Or even'), 'paper', 76), source('Gering et al. (2021), Meyer et al. (2022)', a('infected hyena')),
], **OUT)
a = A('S57')
BB = a('the biggest brain', -0.3)
scene('S57', [
    place('hall', 'frames'),
    ch('stella', 760, G, 340, [[0, 'neutral'], [a('But careful'), 'worried'], [a("isn't proof"), 'thinking'], [BB, 'excited']], pose=[[0, None], [a('But careful'), 'wide'], [a("isn't proof"), 'chin'], [BB, 'point']], entrance='none'),
    *[X('brain', [1030, 1230][i], 470, s=s, at=a('The bigger the brain', 0.35 * i), sfx=[[a('The bigger the brain', 0.35 * i), 'tick', 2]]) for i, s in enumerate((70, 130))], X('brain', 1580, 470, s=ramp(a('The bigger the brain', 0.7), BB + 0.05, 190, 300), glow=show(BB, min(1, BB + 0.06)), at=a('The bigger the brain', 0.7)),
    head('Small Groups. Be Careful!', a('But careful', -0.1), 'flamingo', until=a('And a link', -0.1)), head("A Link Isn't Proof", a('And a link'), size=84, until=a('The bigger', -0.1)), head('Bigger Brain, Messier Story', a('The bigger'), 'paper', until=a('And that brings', -0.1)), head('The Biggest Brain on Our List...', a('And that brings')),
], **OUT)

# ================================================================ 10. Is It Steering You?
a = A('S58')
F3 = [('steak', 'from undercooked', 'Undercooked Meat', 420), ('leaf', 'from unwashed', 'Unwashed Vegetables', 960), ('litter', 'or from cat', 'Cat Litter', 1500)]
scene('S58', [
    place('kitchen', '-'),
    ollie(960, [[0, 'happy'], [a('People can catch'), 'worried'], [a('from cat litter'), 'scared'], [a('never notice'), 'happy']], h=310, entrance='none', pose=[[0, 'wave'], [a('People can catch'), None], [a('never notice'), 'shrug']]),
    *[ic(k, x, 330, 250, at=a(p, -0.1), sfx=[[a(p), ['appear', 'tick', 'jump'][i], 3]]) for i, (k, p, s, x) in enumerate(F3)], *[small(s, x, 480, a(p), 46, 'ink') for k, p, s, x in F3],
    head('Yours!', a('Yours', -0.1), 'flamingo', 110, until=a('People can', -0.1)), head('People Can Catch It Too', a('People can'), 'ink', until=a('And most', -0.1)), head('Most People Never Notice!', a('And most'), 'ink', 76),
], **OUT)
a = A('S59')
Q1, Q2, Q3 = a('about one in four', -0.1), a("it's almost nobody", -0.3), a("it's most people", -0.3)
scene('S59', [
    place('town', sx=1720),
    *[ch(w, x, G, 300, [[0, 'happy'], [Q1, 'confused' if w == 'kiki' else 'happy']], at=a([0.5, 0.0, 0.2, 0.7][i]), until=Q2, pose=[[0, None], [Q1, 'shrug' if w == 'kiki' else None]]) for i, (w, x) in enumerate(CR)], X('toxo', 1540, 560, s=130, at=Q1, until=Q2, sfx=[[Q1, 'reveal', 3]]),
    dict(t='rect', x=520, y=620, w=720, h=680, rx=36, fill='paper', stroke='lemon', at=Q2), dict(t='rect', x=1400, y=620, w=720, h=680, rx=36, fill='paper', stroke='lemon', at=Q3 - 0.01),
    X('dots', 520, 660, n=30, cols=6, gap=104, r=34, kind='people', badge=[[0, 0], [Q2, 0], [a("it's almost nobody", 0.4), 1]], at=Q2 + 0.02), X('dots', 1400, 660, n=30, cols=6, gap=104, r=34, kind='people', badge=[[0, 0], [Q3, 0], [a("it's most people", 1.0), 22]], at=Q3, sfx=[[Q3, 'rise', 3]]),
    small('Almost Nobody', 520, 345, Q2 + 0.02, 54, 'ink'), small('Most People', 1400, 345, Q3, 54, 'ink'),
    head('About 1 in 4 People', Q1, 'paper', 84, until=Q2 - 0.005), dict(badge(980, 210, at=Q1), until=Q2 - 0.005), head('It Depends on Where You Live', Q2 + 0.02, 'paper'), source('Molan et al. (2019)', Q1),
], **OUT)
a = A('S60')
SB = a('infected students', -0.2)
scene('S60', [
    place('lab', 'board', bx=1130),
    ollie(380, [[0, 'thinking'], [a('people reckless'), 'excited'], [a('And some studies'), 'amazed'], [SB, 'proud']], h=340, pose=[[0, 'chin'], [a('people reckless'), 'armsUp'], [SB, 'point']], at=a(0.1)),
    X('toxo', 1130, 440, s=230, at=0, until=a('people reckless', -0.3)), ic('car', [[a('people reckless', -0.4), 820], [a('people reckless', 0.8), 1130]], 440, 360, at=a('people reckless', -0.4), until=a('In one of them', -0.1), sfx=[[a('people reckless'), 'move', 3]]),
    X('bars', 1130, 575, vals=[1, 1.4], max=1.6, fmt=['', ''], colors=['cobalt', 'flamingo'], bw=170, gap=150, h=300, f=ramp(SB, a('study business', 0.4)), at=a('In one of them', -0.1), sfx=[[a('study business'), 'rise', 2]]), small('Not Infected', 970, 608, a('In one of them'), 34, 'ink'), small('Infected', 1290, 608, a('In one of them'), 34, 'ink'), small('Studying Business', 1130, 240, a('In one of them'), 46, 'ink'),
    head('Does It Change Us?', a('does it change', -0.2), 'paper', 80, until=a('You may have', -0.1)), head('Does It Make People Reckless?', a('You may have'), 'paper', until=a('And some', -0.1)), head('Some Studies Found a Link', a('And some'), until=SB - 0.005), head('A Bit More Likely', SB, size=80), source('Johnson et al., Proceedings B (2018)', a('In one of them')),
], **OUT)
a = A('S61')
ME, WC = a('Maybe people', -0.1), a('So what causes', -0.1)
scene('S61', [
    place('kitchen', '-'),
    ollie(960, [[0, 'happy'], [ME, 'thinking'], [a('eat more'), 'excited'], [WC, 'confused']], h=310, pose=[[0, None], [ME, 'chin'], [WC, 'shrug']]),
    ic('car', 420, 360, 270, at=a('who like risks', -0.2), sfx=[[a('who like risks'), 'move', 2]]), small('Likes Risks', 420, 480, a('who like risks'), 46, 'ink'), ic('steak', 960, 360, 260, at=a('eat more', -0.1), sfx=[[a('eat more'), 'tick', 2]]), small('Raw Meat', 960, 480, a('eat more'), 46, 'ink'), X('toxo', 1500, 350, s=210, at=WC), small('Parasite', 1500, 480, WC, 46, 'ink'),
    *[tx('?', x, 360, 130, 'flamingo', at=WC) for x in (690, 1230)],
    head('But Wait!', a('But wait', -0.1), 'flamingo', 96, until=ME - 0.005), head('Maybe It Is the Other Way Around', ME, 'ink', until=WC - 0.005), head('Which Causes Which?', WC, 'ink', until=a('Nobody', -0.1)), head('Nobody Knows!', a('Nobody'), 'flamingo', 84),
], **OUT)
a = A('S62')
AN = a('And they found', -0.1)
scene('S62', [
    place('meadow', 'peaks', sx=1640),
    dict(t='rect', x=1110, y=560, w=1240, h=440, rx=36, fill='paper', stroke='lemon', at=a('more than eight', -0.4)), X('dots', 1110, 560, n=80, cols=16, gap=72, r=24, kind='people', at=a('more than eight', -0.3), sfx=[[a('more than eight'), 'appear', 3]]),
    ch('tess', 330, G, 330, [[0, 'happy'], [a('more than eight'), 'amazed'], [AN, 'shocked'], [a('Hardly any'), 'happy']], pose=[[0, None], [a('more than eight', -0.2), 'point'], [AN, 'shrug']], wear=costume('coat'), at=a(0.1)),
    head('New Zealand', a('New Zealand', -0.1), 'paper', 88, until=a('looked at', -0.1)), head('More Than 800 People', a('looked at'), 'paper', until=a('who had been', -0.1)), head('Followed Since Birth', a('who had been'), 'paper', until=AN - 0.005), head('Almost No Effect!', AN, 'flamingo', 88), source('Sugden et al., PLOS ONE (2016)', a('looked at')),
], **OUT)
a = A('S63')
DG, NOE = a('Toxoplasma can be', -0.1), a('But secretly', -0.1)
scene('S63', [
    place('lab', 'board'),
    ch('stella', 250, G, 330, [[0, 'happy'], [DG, 'worried'], [NOE, 'thinking'], [a("There's no good"), 'proud']], pose=[[0, None], [DG, 'point'], [NOE, 'chin'], [a("There's no good"), 'armsUp']], wear=costume('coat'), at=a(0.1)),
    X('toxo', 960, 410, s=230, at=DG, until=a('During pregnancy', 0.1)), small('Pregnancy', 960, 370, a('During pregnancy'), 60, 'ink', until=NOE), small('Being Very Ill Already', 960, 480, a("or if you're", -0.1), 60, 'ink', until=NOE),
    ic('human', 960, 440, 300, at=NOE + 0.02), *[dict(t='line', x=960 + d, y=190, dx=0, dy=110, color='flamingo', w=6, secs=0.4, at=NOE + 0.03, until=a("There's no good", 0.1)) for d in (-50, 0, 50)],
    head('The Honest Answer', a("here's the honest", -0.1), size=80, until=DG - 0.005), head('Dangerous for Some People', DG, 'flamingo', until=NOE - 0.005), head('Secretly Steering Millions?', NOE, 'paper', until=a("There's no good", -0.1)), head('No Good Evidence!', a("There's no good"), 'aqua', 88), source('US CDC, Toxoplasmosis', DG),
], **OUT)
a = A('S64')
PR = a('Probably', -0.1)
scene('S64', [
    place('town', sx=1720),
    ch('kiki', 960, G, 390, [[0, 'worried'], [a('So relax'), 'happy'], [a('not a zombie'), 'proud'], [PR, 'shocked']], pose=[[0, None], [a('So relax'), 'hips'], [PR, 'hug']], entrance='none', wear=[strings(s=[[0, 0], [PR, 0], [min(1, PR + 0.5 / a.sec), 1]])], sfx=[[PR, 'stretch', 3]]),
    head('Relax!', a('So relax', -0.1), 'paper', 96, until=a('You are', -0.1)), head('Almost Certainly Not a Zombie', a('You are'), 'paper', until=PR - 0.005), head('Probably.', PR, 'flamingo', 104),
], **OUT)

# ================================================================ 11. Who Is Really in Control?
a = A('S65')
RC = [('fish', 'A fish that', 'Nudge'), ('ant', 'An ant with', 'Timetable'), ('cricket', 'A cricket on', 'Leash'), ('leaf', 'An ant that', 'Puppet'), ('caterpillar', 'And a caterpillar', 'One Gene')]
PXY = [(330, 340), (690, 340), (1050, 340), (510, 640), (870, 640)]
scene('S65', [
    place('hall', '-'),
    ladder(6, 6, at=0),
    *[dict(t='circle', x=x, y=y, r=122, fill='#3E7FC4', stroke='lemon', w=8, at=a(p, -0.1), sfx=[[a(p), ['appear', 'tick', 'jump', 'reveal', 'step'][i], 3]]) for i, ((k, p, s), (x, y)) in enumerate(zip(RC, PXY))], *[ic(k, x, y, 170, at=a(p, -0.1)) for (k, p, s), (x, y) in zip(RC, PXY)], ic('ant', 510, 672, 110, at=a('An ant that')),
    ch('stella', 1190, G, 270, [[0, 'happy'], [a('A fish that'), 'neutral'], [a('And a caterpillar'), 'amazed']], pose=[[0, None], [a('A fish that'), 'pointL']], at=a(0.1)),
    head("Who's Really in Control?", a("who's really", -0.1), size=76),
], **OUT)
a = A('S66')
NP, MO = a('None of these', -0.1), a('had more babies', -0.5)
scene('S66', [
    place('micro', '-', warm=0.2),
    X('squiggle', 960, 700, len=720, sw=42, color='#FFE6B8', at=0, until=MO), ic('map', 760, 480, 190, at=NP, until=a('The ones', -0.1)), dict(t='strike', x=760, y=480, s=210, at=a('has a plan', 0.2), until=a('The ones', -0.1)), ic('lamp', 1160, 480, 190, at=a("They don't think", -0.2), until=a('The ones', -0.1)), dict(t='strike', x=1160, y=480, s=210, at=a("They don't think", 0.3), until=a('The ones', -0.1)),
    X('evolve', 960, 560, at=a('The ones'), k=[[0, 1], [MO, 1], [a('had more babies', 0.4), 2], [a('Again, and', 0.4), 4], [a('millions of years'), 5]], sfx=[[MO, 'rise', 3]]),
    head('The Strangest Thing of All', a('the strangest', -0.2), until=NP - 0.005), head('No Plan. No Thinking!', NP, 'paper', 80, until=a('The ones', -0.1)), head('The Right Push = More Babies', a('The ones'), until=a('Again, and', -0.1)), head('For Millions of Years', a('Again, and'), 'aqua', 80),
], **OUT)
a = A('S67')
HJ = a('even that can', -0.2)
scene('S67', [
    place('meadow', 'fence', sx=1690, day=[[0, 1], [HJ, 1], [a.end, 0.55]]),
    ollie([[0, 700], [a('Where it walks', -0.1), 700], [a('Where it walks', 0.9), 960]], [[0, 'happy'], [a('What an animal fears'), 'scared'], [a('Where it walks'), 'happy'], [a('When it climbs'), 'excited'], [a('It feels like'), 'love'], [HJ, 'shocked'], [a('And the hijackers'), 'neutral']], h=380, entrance='none',
          pose=[[0, None], [a('What an animal fears', -0.1), 'hug'], [a('Where it walks', -0.1), None], [a('When it climbs', -0.1), 'armsUp'], [a('It feels like'), 'hug'], [HJ, None]], extra=[strings(s=[[0, 0], [HJ, 0], [a('can be hijacked', 0.3), 1]])], sfx=[[HJ, 'stretch', 3]]),
    ic('virus', 380, 440, 170, at=a('And the hijackers', 0.2), sfx=[[a('And the hijackers', 0.2), 'tick', 3]]), X('toxo', 1370, 520, s=170, at=a('are tiny', 0.0)), X('squiggle', 1330, 320, len=210, sw=17, color='#FFE6B8', at=a('brainless', -0.1)), ic('cell', 560, 320, 130, at=a('are tiny', 0.3)),
    head('Fears', a('What an animal', -0.1), 'paper', 88, until=a('Where it walks', -0.1)), head('Walks', a('Where it walks'), 'paper', 88, until=a('When it climbs', -0.1)), head('Climbs', a('When it climbs'), 'paper', 88, until=a('It feels like', -0.1)), head('The Most Private Thing?', a('It feels like'), until=HJ - 0.005), head('Even That Can Be Hijacked!', HJ, 'flamingo', 76, until=a('And the hijackers', -0.1)), head('Tiny, Brainless, Very Patient', a('And the hijackers')),
], **OUT)
a = A('S68')
LK = a('take a second look', -0.2)
scene('S68', [
    place('meadow', '-', sx=1690, day=[[0, 0.55], [0.2, 0.62]]),
    X('blade', 1260, GB, h=600, at=0, ident='blade'), ic('ant', 1262, 362, [[0, 150], [LK, 150], [a('take a second look', 0.5), 210]], at=0.0),
    ch('kiki', [[0, 560], [LK, 560], [a('take a second look', 0.8), 860]], G, 360, [[0, 'happy'], [LK, 'thinking'], [a('just be an ant'), 'happy'], [a('Or it might'), 'shocked']], pose=[[0, None], [LK, 'point'], [a('just be an ant'), 'relaxed'], [a('Or it might'), 'hug']], wear=[dict(t='x008_glass', at='body', dx=125, dy=-20)], entrance='none'),
    *[dict(t='line', x=1262 + d, y=-20, dx=0, dy=330, color='paper', w=5, secs=0.7, at=a('Or it might', 0.2)) for d in (-40, 0, 40)],
    head('An Ant on a Blade of Grass?', a('you see an ant', -0.2), 'paper', x=800, until=LK - 0.005), head('Take a Second Look!', LK, x=800, size=80, until=a('It might just', -0.1)), head('Just an Ant...', a('It might just'), 'paper', 80, x=800, until=a('Or it might', -0.1)), head('...or Not in Charge!', a('Or it might'), 'flamingo', 72, x=640),
], **OUT)
end_screen('S69', who=('stella', 'kiki'))
sk.S[-1]['els'][-1]['entrance'] = 'peek'
end_sky()

settle(('S03', 'glint', 1))
finish_places()
merge_captions([
    ('S01', 'Ollie Is a Cricket', 'A Pond', 'Ollie the Cricket Finds a Pond'),
    ('S03', "He's Going in", 'Not Because He', "He's Going In... but Not to Drink!"),
    ('S09', 'Wrong Place', '...Wrong Time', 'Wrong Place, Wrong Time!'),
    ('S10', 'A Gentle Nudge', '...or the Steering', 'A Gentle Nudge... or the Wheel!'),
    ('S16', 'Just a Nudge', 'A Nudge Is Enough', 'Just a Nudge, and It Is Enough!'),
    ('S19', '...but It Needs', "Cows Don't Eat", 'But It Needs a Cow... and Cows Eat Grass!'),
    ('S23', 'Not a Mistake', '...a Timetable', "It's a Timetable!"),
    ('S25', '...Inside Your', 'Sorry About That', '...Inside Your Belly! (Sorry)'),
    ('S26', 'It Needs a Ride', 'Splash', 'It Needs a Ride... Splash!'),
    ('S28', 'Not Thirst', '...Light', 'Not Thirst... Light!'),
    ('S39', 'But Inside the Brain', 'Nothing', 'Inside the Brain? Nothing!'),
    ('S41', 'Sting 2', '...Into the Brain', 'Sting 2: Into the Brain!'),
    ('S42', 'It Can Still Walk', '...and Run', 'It Can Still Walk and Run!'),
    ('S43', 'By the Antenna', '...and Home', 'Home by the Antenna'),
    ('S43', 'Like a Dog', 'Almost a Real', 'Like a Dog on a Leash!'),
    ('S52', 'Babies: Only', 'Cats', 'Babies: Only in Cats!'),
    ('S53', 'In the Muscles', 'Waiting', 'Hidden, Waiting... for a Cat'),
    ('S56', 'More Likely to Leave', '...or to Lead', 'They Leave Home, or Lead the Pack!'),
    ('S61', 'Which Causes', 'Nobody Knows', 'Which Causes Which? Nobody Knows!'),
    ('S64', 'Almost Certainly', 'Probably', 'Almost Certainly Not a Zombie. Probably.'),
    ('S67', 'The Most Private', 'Even That', 'Even Your Wishes Can Be Hijacked!'),
    ('S68', 'Just an Ant', '...or Not', 'Just an Ant... or Not in Charge!'),
])
fit_captions()
finish_checked(expect=[f'S{i:02d}' for i in range(1, 70)])
