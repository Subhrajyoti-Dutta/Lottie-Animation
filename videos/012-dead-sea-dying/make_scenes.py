"""Writes scenes.json for video 012 (the Dead Sea is dying). Times are fractions of each scene.

Run: python3 videos/012-dead-sea-dying/make_scenes.py
Every action is timed to the narrator's word with a('phrase') (from narration/timing.json, so a re-recorded narration
re-times everything). Every scene happens in a drawn place (places.tsx). Real people are played by the cast, with name tags.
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
DIVER = dict(hat=False, wear=[dict(t='x011_wear', k='goggles', at='face')])                  # under the water
FARMER = dict(hat=False, wear=[dict(t='x011_wear', k='strawhat', at='head', dy=6)])          # Bo grows tomatoes
DOC = dict(wear=[dict(t='x010_wear', k='steth', at='body')])                                 # Tess checks the facts

# ---------------------------------------------------------------- helpers
OUT = dict(floor=False)     # every place brings its own ground
G = 960                     # where the cast stands
BL, BR, BY = 455, 1490, 636  # the two beaches of the cut-open valley (to scale), and their height
WL = lambda v: 770 - 210 * v   # the surface of the aquarium view for lvl v


def X(name, x, y, **k): return dict(t=k.pop('lib', 'x012_') + name, x=x, y=y, enter=k.pop('enter', 'fade'), **k)
def place(name, *items, **k):
    """A full-frame place; items: the furniture to draw (none given = the place's usual furniture, '-' = none)."""
    if items: k['items'] = [i for i in items if i != '-']
    lib = k.pop('lib', 'x012_'); return dict(t=lib + name, x=960, y=540, ident=k.pop('ident', 'place-' + name), enter='iris', **k)
def home(*items, **k): return place('home', *(items or ('window', 'lamp')), lib='x009_', **dict(dict(wx=330), **k))
def lab(*items, **k): return place('lab', *(items or ('-',)), lib='x008_', **k)
def small(s, x, y, at=0, size=46, color='paper', **k): return tx(s, x, y, size, color, at=at, **k)
def head(s, at=0, color='lemon', size=76, y=120, **k):
    """Heading, kept clear of the chapter label on the left."""
    return tx(s, k.pop('x', 980), y, min(size, int(980 / (0.53 * max(map(len, s.split('\n')))))), color, at=at, **k)
def name(s, x, at, y=1022, **k): return name_tag(s, x, y, at=at, **k)
def thing(k, x, y, s=100, **q): return X('thing', x, y, k=k, s=s, ident=q.pop('ident', 'th-' + k), **q)
def ic(k, x, y, s=120, **q): return X('ic', x, y, k=k, s=s, **q)
def strike(x, y, s, at): return dict(t='strike', x=x, y=y, s=s, at=at, sfx=[[at, 'tick', 3]])
def ramp(p, q, v0=0, v1=1): return [[p, v0], [q, v1]]
def source(s, at, **k): return dict(cap(s, at=at), **k)

# ================================================================ 1. The Sea You Can't Sink In
a = A('S01')
NB, CS = a('No boat', -0.1), a("She can't sink", -0.1)
scene('S01', [
    place('float', lvl=1),
    ch('stella', 1130, [[0, WL(1) + 40], [a('even if she', -0.1), WL(1) + 40], [a('even if she', 0.45), WL(1) + 150], [min(1, a('she tries', 0.6)), WL(1) + 26], [1, WL(1) + 40]], 330, [[0, 'happy'], [CS, 'excited'], [a('even if she'), 'confused'], [a('she tries', 0.4), 'love']], pose=[[0, 'armsUp']], turn=-78, motion='float', entrance='none', sfx=[[a('even if she'), 'glide_down', 3], [a('she tries', 0.3), 'jump', 3]]),
    thing('book', 640, WL(1) - 130, 84, at=a('reading', -0.3), until=a('even if she'), sfx=[[a('reading', -0.3), 'card', 3]]),
    head('No Boat, No Swim Ring', NB, 'paper', 88, until=CS - 0.005), head("She Can't Sink!", CS, size=108),
], **OUT)
a = A('S02')
EV = a('Every single year', -0.1)
scene('S02', [
    place('float', lvl=ramp(EV, min(1, a('about a metre', 0.6)), 1, 0.3), old=ramp(EV, a('the water drops')), sfx=[[EV, 'glide_down', 4]]),
    ch('stella', 1130, ramp(EV, min(1, a('about a metre', 0.6)), WL(1) + 40, WL(0.3) + 40), 330, [[0, 'happy'], [a('it has a problem'), 'worried'], [EV, 'shocked']], pose=[[0, 'armsUp']], turn=-78, motion='float', entrance='none'),
    dict(t='arrow', x=1560, y=575, dx=0, dy=120, color='flamingo', w=16, at=a('the water drops')),
    head('The Dead Sea', a('This is', -0.1), size=110, until=EV - 0.005), head('1 Metre Lower, Every Year!', EV, 'paper', 88), source('Israel lake level records', EV),
], **OUT)
a = A('S03')
SW = a('Some of the holes', -0.1)
scene('S03', [
    place('shore', '-', low=0.6, holes=ramp(a('the ground is', -0.1), a('opening up', 0.5)), sfx=[[a('the ground is'), 'rumble', 5]]),
    ic('house', 1370, [[0, 740], [a('swallow a', 0.1), 740], [min(1, a('whole house', 0.7)), 930]], [[0, 330], [a('swallow a', 0.1), 330], [min(1, a('whole house', 0.7)), 0]], at=a(0.15), sfx=[[a(0.15), 'appear', 3], [a('swallow a'), 'glide_down', 4]]),
    ch('ollie', [[0, 640], [SW, 640], [1, 560]], G, 330, [[0, 'happy'], [a('the ground is'), 'shocked'], [SW, 'scared']], pose=[[0, None], [a('the ground is'), 'armsUp'], [SW, 'hug']], at=a(0.05)),
    head('The Ground Is Opening Up', a('the ground is', -0.1), 'paper', 88, until=SW - 0.005), head('Big Enough for a House!', SW, size=88),
], **OUT)
a = A('S04')
IS = a("And that snow", -0.1)
scene('S04', [
    place('under', snow=ramp(a('it\'s snowing', -0.2), a('Underwater', 0.3), 0, 1), pile=0.25, sfx=[[a("it's snowing"), 'reveal', 3]]),
    thing('crystal', 1330, 560, ramp(IS, a("It's salt", 0.3), 60, 150), at=IS, sfx=[[a("It's salt"), 'reveal', 4]]),
    ch('stella', 700, G, 320, [[0, 'amazed'], [a('Underwater'), 'love'], [IS, 'confused'], [a("It's salt"), 'excited']], pose=[[0, 'armsUp'], [IS, 'point']], motion='float', at=a(0.1), **DIVER),
    head("It's Snowing Underwater!", a("it's snowing", -0.1), 'paper', 88, until=IS - 0.005), head("It Isn't Ice. It's Salt!", IS, size=92),
], **OUT)
a = A('S05')
OT = a('At the other', -0.1)
scene('S05', [
    place('shore', low=ramp(a('the sea is'), OT), until=min(1, OT + 1.7 / a.sec), sfx=[[a('the sea is'), 'move', 3]]), place('hotel', salt=ramp(OT, min(1, a('the hotels', 0.4))), at=OT, sfx=[[a('trying to'), 'glide_up', 3]]),
    ch('bo', [[0, 760], [a('the sea is'), 760], [OT, 1000]], G, 320, [[0, 'happy'], [a('running away'), 'shocked']], pose=[[0, 'wave'], [a('running away'), 'reach']], at=a(0.1), until=OT + 0.02),
    ch('kiki', 1805, 706, 220, [[OT, 'happy'], [a('trying to'), 'shocked']], pose=[[OT, 'wave'], [a('trying to'), 'armsUp']], at=OT + 0.9 / a.sec),
    head('One End Runs Away...', a('At one end', -0.1), 'paper', 92, until=OT - 0.005), head('...the Other Floods the Hotels!', OT, size=84),
], **OUT)
a = A('S06')
CD, LF = a('And could it', -0.1), a("Let's find out", -0.1)
scene('S06', [
    place('shore', 'umbrella', 'chairs', low=ramp(0, CD, 0.3, 0.6)),
    ch('ollie', 480, G, 320, [[0, 'confused'], [CD, 'scared'], [LF, 'excited']], pose=[[0, 'shrug'], [CD, 'hug'], [LF, 'armsUp']], at=a(0.1)), ch('kiki', 880, G, 310, [[0, 'thinking'], [CD, 'worried'], [LF, 'excited']], pose=[[0, 'chin'], [LF, 'armsUp']], at=a(0.2)), ch('stella', 1250, G, 320, [[0, 'thinking'], [CD, 'worried'], [LF, 'excited']], pose=[[0, None], [CD, 'shrug'], [LF, 'wave']], at=a(0.3)),
    head('Who Is Draining the Dead Sea?', a('So who', -0.1), 'paper', 84, until=CD - 0.005), head('Could It Disappear Forever?', CD, 'flamingo', 88, until=LF - 0.005), head("Let's Find Out!", LF, size=110),
], **OUT)

# ================================================================ 2. The Strangest Lake on Earth
a = A('S07')
LK, CR, JO = a("It's a lake", -0.1), a('It sits in', -0.1), a('with Jordan', -0.1)
scene('S07', [
    place('basin', river=0.4, vapor=0.2, crack=ramp(CR, a('in the Earth', 0.4)), sfx=[[CR, 'rumble', 4]]),
    small('Jordan', 1700, 800, JO, 60), small('Israel and\nthe West Bank', 270, 800, a('and Israel', -0.1), 56),
    ch('kiki', BL, BY, 210, [[0, 'happy'], [LK, 'confused'], [CR, 'shocked']], pose=[[0, 'wave'], [LK, 'shrug'], [CR, 'armsUp']], at=a(0.1)),
    head("The Dead Sea Isn't a Sea!", a("The Dead Sea isn't", -0.1), 'paper', 84, until=CR - 0.005), head('A Lake in a Deep Crack', CR, size=92),
], **OUT)
a = A('S08')
TP = a('The tip of', -0.1)
scene('S08', [
    place('basin', river=0.4, vapor=0.2, tower=ramp(a('Imagine', -0.1), a('standing on', 0.4)), ocean=ramp(TP, a('only just', 0.4)), sfx=[[a('Imagine'), 'rise', 4], [a('level of the ocean'), 'reveal', 4]]),
    small('Ocean Level', 620, 268, TP + 0.03, 46, 'navy'),
    ch('kiki', BL, BY, 210, [[0, 'happy'], [a('Imagine'), 'amazed'], [TP, 'shocked']], pose=[[0, None], [a('Imagine'), 'point'], [TP, 'armsUp']], entrance='none'),
    head('Really, Really Low', a("it's really", -0.1), 'paper', 92, until=a('Imagine', -0.1) - 0.005), head('The Empire State Building...', a('Imagine', -0.1), 'paper', 84, until=TP - 0.005), head('...Only Just Reaches the Ocean!', TP, size=80),
], **OUT)
a = A('S09')
scene('S09', [
    place('basin', river=0.4, vapor=0.2, tower=ramp(0, a('lowest'), 1, 0), ocean=1), small('Ocean Level', 620, 268, 0, 46, 'navy'),
    dict(t='arrow', x=BL + 170, y=330, dx=0, dy=230, color='flamingo', w=18, at=a('the lowest', -0.1), sfx=[[a('the lowest'), 'glide_down', 4]]),
    ch('kiki', BL, BY, 210, [[0, 'happy'], [a('the lowest'), 'proud']], pose=[[0, 'point'], [a('the lowest'), 'armsUp']], entrance='none'),
    head('The Lowest Dry Land on Earth!', a('is the lowest', -0.1), size=84), source('About 440 m below the ocean', a('the lowest')),
], **OUT)
a = A('S10')
OC, TE = a('The ocean is', -0.1), a('But this is', -0.1)
scene('S10', [
    place('shore', '-', low=0.4), X('glasses', 1220, 520, k=ramp(OC, min(1, a('times saltier', 0.2))), at=OC, sfx=[[TE, 'rise', 5]]),
    thing('water', 600, 640, 80, at=a('Kiki', -0.3), until=OC),
    ch('kiki', 440, G, 320, [[0, 'happy'], [a("don't drink"), 'shocked'], [TE, 'amazed']], pose=[[0, 'reach'], [a("don't drink"), 'armsUp'], [OC, 'point']], at=a(0.05)),
    head("Kiki, Don't Drink That!", a('Kiki', -0.1), 'flamingo', 92, until=OC - 0.005), head('10 Times Saltier Than the Ocean', OC, size=78),
], **OUT)
a = A('S11')
DV, PO = a('dives in', -0.1), a('and pops', -0.1); CK = a('Like a cork', -0.1)
scene('S11', [
    place('float', lvl=1, dive=[[DV, 0], [a('dives in', 0.7), 1], [min(1, a('Like a cork', 0.8)), 0]], bx=880),
    ch('ollie', [[0, 70], [DV, 70], [a('dives in', 0.9), 880], [1, 900]], [[0, 545], [DV, 545], [a('dives in', 0.35), 400], [a('dives in', 0.95), 860], [a('and pops', 0.15), 900], [a('back up', 0.35), WL(1) - 40], [min(1, a('Like a cork', 0.4)), WL(1) + 130], [1, WL(1) + 100]], 280,
       [[0, 'happy'], [a('takes a big'), 'excited'], [PO, 'shocked'], [CK, 'love']], pose=[[0, None], [a('takes a big'), 'armsUp'], [CK, 'wave']], motion=[[0, 'idle'], [a('dives in', 0.9), 'float']], entrance='none', sfx=[[DV, 'jump', 4], [a('dives in', 0.9), 'glide_down', 4], [PO, 'rise', 4]]),
    thing('cork', 1330, WL(1) + 6, 110, at=CK, sfx=[[CK, 'appear', 4]]),
    head('Very Heavy Water', a('All that salt', -0.1), 'paper', 92, until=PO - 0.005), head('Like a Cork!', PO, size=116),
], **OUT)
a = A('S12')
F1, F2, F3, WD = a('No fish', -0.1), a('No crabs', -0.1), a('No seaweed', -0.1), a('But remember', -0.1)
scene('S12', [
    place('shore', '-', low=0.4), *[g for k, x, q in (('fish', 700, F1), ('crab', 1000, F2), ('plant', 1300, F3)) for g in (ic(k, x, 560, 230, at=q, until=WD, ident='no' + k), dict(strike(x, 560, 230, min(1, q + 0.03)), until=WD))],
    thing('crystal', 1160, 560, 120, at=WD, sfx=[[WD, 'reveal', 4]]),
    ch('tess', 400, G, 320, [[0, 'sad'], [WD, 'excited']], pose=[[0, 'shrug'], [WD, 'point']], at=a(0.05)),
    head("That's Why It's Called Dead", a("That's why", -0.1), 'paper', 84, until=WD - 0.005), head('But It Has a Secret...', WD, size=96),
], **OUT)

# ================================================================ 3. Where Does the Salt Come From?
a = A('S13')
RF = a('A river flows', -0.1)
scene('S13', [
    place('basin', river=ramp(RF, a('flows in', 0.5)), vapor=0, salt=ramp(a('and it brings', -0.1), 1, 0, 0.16), sfx=[[RF, 'move', 4]]),
    ch('tess', BR, BY, 210, [[0, 'thinking'], [RF, 'happy']], pose=[[0, 'chin'], [RF, 'pointL']], at=a(0.1), **DOC),
    head('Watch the Water', a('Watch the', -0.1), 'paper', 96, until=a('and it brings', -0.1) - 0.005), head('A Tiny Bit of Salt', a('and it brings', -0.1), size=92),
], **OUT)
a = A('S14')
BT = a("It's the bottom", -0.1)
scene('S14', [
    place('basin', river=1, vapor=0, salt=0.16),
    ch('tess', BR, BY, 210, [[0, 'worried'], [BT, 'amazed']], pose=[[0, 'shrug'], [BT, 'armsUp']], entrance='none', **DOC),
    dict(t='arrow', x=1150, y=700, dx=230, dy=-30, color='flamingo', w=16, at=a('No river', -0.1), until=BT), dict(strike(1290, 680, 150, a('No river', 0.4)), until=BT),
    head('No Way Out!', a("there's no way", -0.1), 'flamingo', 110, until=BT - 0.005), head('The Bottom of the World', BT, size=92),
], **OUT)
a = A('S15')
SU, SA = a('The desert sun', -0.1), a("But salt can't", -0.1)
scene('S15', [
    place('basin', river=1, vapor=ramp(SU, a('it floats away')), salt=ramp(0, 1, 0.16, 0.2), sfx=[[SU, 'glide_up', 4]]),
    ch('tess', BR, BY, 210, [[0, 'happy'], [SU, 'amazed'], [SA, 'confused']], pose=[[0, None], [SU, 'armsUp'], [SA, 'shrug']], entrance='none', **DOC),
    head('The Only Exit Is Up', a('The only exit', -0.1), 'paper', 96, until=SA - 0.005), head("But Salt Can't Fly!", SA, size=104),
], **OUT)
a = A('S16')
MO = a('More water in', -0.1)
scene('S16', [
    place('basin', river=1, vapor=1, salt=ramp(a('for thousands', -0.1), 1, 0.2, 0.9), sfx=[[MO, 'rise', 4]]),
    ch('tess', BR, BY, 210, [[0, 'thinking'], [MO, 'excited']], pose=[[0, 'chin'], [MO, 'pointL']], entrance='none', **DOC),
    head('For Thousands of Years...', a('for thousands', -0.1), 'paper', 88, until=MO - 0.005), head('A Little More Salt, Every Time!', MO, size=80),
], **OUT)
a = A('S17')
CI, CO, SM = a('The river puts', -0.1), a('The sun takes', -0.1), a('And for a very', -0.1)
scene('S17', [
    home(wx=250), X('pig', 1180, 590, k=[[0, 0.6], [1, 0.6]], inn=ramp(CI, a('puts coins', 0.3)), out=ramp(CO, a('takes coins', 0.3)), ident='pig', at=a('piggy bank', -0.4), sfx=[[a('piggy bank', -0.4), 'appear', 4], [CI, 'tick', 4], [CO, 'tick', 4]]),
    ch('reggie', 520, G, 330, [[0, 'happy'], [CI, 'excited'], [CO, 'worried'], [SM, 'proud']], pose=[[0, 'point'], [CO, 'shrug'], [SM, 'hips']], at=a(0.1)),
    head('A Giant Piggy Bank', a('Think of', -0.1), 'paper', 96, until=CI - 0.005), head('River: Coins In', CI, 'paper', 96, until=CO - 0.005), head('Sun: Coins Out', CO, 'paper', 96, until=SM - 0.005), head('About the Same!', SM, size=104),
], **OUT)
a = A('S18')
scene('S18', [
    home(wx=250), X('pig', 1180, 590, k=ramp(a('stopped', -0.2), 1, 0.6, 0.36), inn=ramp(a('stopped', -0.3), a('stopped', 0.1), 1, 0), out=1, ident='pig', sfx=[[a('stopped'), 'fear', 4]]),
    ch('reggie', 520, G, 330, [[0, 'confused'], [a('stopped'), 'shocked']], pose=[[0, 'chin'], [a('stopped'), 'armsUp']], entrance='none'),
    head('Then the Coins Stopped...', a('Then somebody', -0.1), 'flamingo', 92),
], **OUT)

# ================================================================ 4. Who Turned Off the Tap?
a = A('S19')
VI, JR = a('Well, the main', -0.1), a('The Jordan River', -0.1)
scene('S19', [
    place('river', on=0),
    ch('ollie', 640, 980, 300, [[0, 'thinking'], [VI, 'sad'], [JR, 'happy']], pose=[[0, 'chin'], [VI, 'shrug'], [JR, 'point']], at=a(0.1)),
    small('The Dead Sea', 1740, 650, a('it kept'), 50, 'navy'),
    head('The Main Suspect? The Victim!', a('Meet the', -0.1), 'paper', 80, until=JR - 0.005), head('The Jordan River', JR, size=104),
], **OUT)
a = A('S20')
BD, C1, C2, C3 = a('So in the nineteen', -0.1), a('Canals', -0.1), a('pumps', -0.1), a('and dams', -0.1)
scene('S20', [
    place('river', on=[[0, 0], [C1, 0], [a('Canals', 0.45), 1], [C2, 1], [a('pumps', 0.4), 2], [C3, 2], [min(1, a('and dams', 0.6)), 3]], low=ramp(C1, 1, 0, 0.6), sfx=[[C1, 'appear', 4], [C2, 'appear', 5], [C3, 'impact', 3]]),
    ch('ollie', 640, 980, 300, [[0, 'neutral'], [BD, 'thinking'], [C1, 'amazed']], pose=[[0, 'shrug'], [BD, 'chin'], [C1, 'armsUp']], entrance='none'),
    head('A Dry Place, a Lot of People', a('But this is', -0.1), 'paper', 80, until=BD - 0.005), head('The 1950s and 60s', BD, 'paper', 96, until=C1 - 0.005), head('Canals, Pumps and Dams!', C1, size=92),
], **OUT)
a = A('S21')
OW, BT, MS = a('Ollie wants', -0.1), a('Bo wants', -0.1), a('It all makes', -0.1)
scene('S21', [
    place('river', on=3, low=0.6), thing('water', 830, 760, 76, at=OW, sfx=[[OW, 'tick', 4]]), thing('tomato', 1330, 780, 84, at=BT, sfx=[[BT, 'tick', 4]]),
    ch('ollie', 640, 980, 300, [[0, 'worried'], [OW, 'happy']], pose=[[0, 'shrug'], [OW, 'reach'], [MS, 'hips']], entrance='none'), ch('bo', 1130, 980, 310, [[0, 'happy'], [MS, 'proud']], pose=[[0, 'wave'], [BT, 'reach'], [MS, 'hips']], at=a(0.4), entrance='walk', **FARMER),
    head('Can You Blame Them?', a('can you blame', -0.1), 'paper', 96, until=MS - 0.005), head('It All Makes Sense', MS, size=96),
], **OUT)
a = A('S22')
NT = a('almost nothing', -0.1); MT = a('More than nine', -0.1)
scene('S22', [
    place('river', on=3, low=ramp(NT, 1, 0.6, 1)), X('sips', 960, 520, n=[[0, 0], [a('But everybody'), 0], [NT, 0.85], [min(1, a('More than nine', 0.4)), 1]], at=0.03, sfx=[[a('everybody'), 'tick', 4], [a('took a sip'), 'tick', 5], [NT, 'glide_down', 4]]),
    ch('ollie', 420, 980, 300, [[0, 'happy'], [NT, 'shocked']], pose=[[0, 'reach'], [NT, 'armsUp']], entrance='none'), ch('bo', 1500, 980, 310, [[0, 'happy'], [NT, 'worried']], pose=[[0, 'pointL'], [NT, 'shrug']], entrance='none', **FARMER),
    head('Everybody Took a Sip', a('But everybody', -0.1), 'paper', 92, until=MT - 0.005), head('More Than 9 Tenths Gone!', MT, 'flamingo', 88), source('CNN (2026), Jordan River flow', MT),
], **OUT)
a = A('S23')
TC, NW, RN = a('Reggie used', -0.1), a('Now he gets', -0.1), a('But his rent', -0.1)
scene('S23', [
    home(wx=250), X('pay', 1160, 480, k=ramp(NW, a('less than one', 0.4)), at=TC, ident='pay', sfx=[[TC, 'card', 4], [NW, 'glide_down', 4]]), ic('rent', 1160, 790, 170, at=RN, sfx=[[RN, 'card', 4]]),
    ch('reggie', 460, G, 330, [[0, 'happy'], [NW, 'shocked'], [RN, 'worried']], pose=[[0, 'wave'], [TC, 'point'], [NW, 'armsUp'], [RN, 'hug']], at=a(0.1)),
    head('What if It Were Your Pay?', a('Imagine', -0.1), 'paper', 84, until=TC - 0.005), head('Reggie Used to Get 10 Coins', TC, 'paper', 80, until=NW - 0.005), head('Now Less Than 1!', NW, 'flamingo', 104, until=RN - 0.005), head('Same Rent...', RN, size=104),
], **OUT)
a = A('S24')
WB, EX = a('But he will', -0.1), a("And that's exactly", -0.1)
scene('S24', [
    home(wx=250), X('pig', 1180, 590, k=ramp(0, 1, 0.36, 0.05), inn=0, out=1, ident='pig', at=0.03, sfx=[[WB, 'glide_down', 4]]),
    ch('reggie', 460, G, 330, [[0, 'worried'], [WB, 'sad'], [EX, 'shocked']], pose=[[0, 'shrug'], [WB, 'hug'], [EX, 'point']], entrance='none'),
    head('Not Broke Tomorrow...', a("He won't", -0.1), 'paper', 92, until=WB - 0.005), head('...but One Day', WB, 'paper', 96, until=EX - 0.005), head('Just Like the Dead Sea', EX, size=92),
], **OUT)

# ================================================================ 5. One Lake, Two Ends
a = A('S25')
MN = a('The Dead Sea is full', -0.1); PT = a("It's called", -0.1)
scene('S25', [
    place('ponds', pump=0), thing('sack', 1130, 750, 160, at=MN, sfx=[[MN, 'appear', 4]]),
    ch('bo', 560, G, 330, [[0, 'shocked'], [MN, 'happy'], [PT, 'excited']], pose=[[0, 'armsUp'], [MN, 'point'], [PT, 'wave']], at=a(0.05), **FARMER),
    head('A Second Thief!', a('But wait', -0.1), 'flamingo', 110, until=MN - 0.005), head('Minerals: Great Plant Food', MN, 'paper', 84, until=PT - 0.005), head('Potash', PT, size=120),
], **OUT)
a = A('S26')
CK, LV = a('Then they let', -0.1), a('The water leaves', -0.1)
scene('S26', [
    place('ponds', pump=ramp(a(0.0), a('pump the water', 0.3)), cook=ramp(CK, min(1, a('the minerals stay', 0.4))), sfx=[[a('pump the water'), 'move', 4], [CK, 'glide_up', 4]]),
    ch('bo', 560, G, 330, [[0, 'happy'], [CK, 'amazed'], [LV, 'proud']], pose=[[0, 'point'], [CK, 'armsUp'], [LV, 'hips']], entrance='none', **FARMER),
    head('Huge, Shallow Pools', a('huge, shallow', -0.1), 'paper', 92, until=CK - 0.005), head('The Sun Cooks the Water', CK, 'paper', 88, until=LV - 0.005), head('The Minerals Stay!', LV, size=100),
], **OUT)
a = A('S27')
AR, RL, BG = a('People argue', -0.1), a("It's a real part", -0.1), a('But the missing', -0.1)
scene('S27', [
    place('ponds', cook=ramp(0, 0.3, 1, 0.3)),
    ch('bo', 560, G, 330, [[0, 'confused'], [AR, 'angry'], [RL, 'neutral'], [BG, 'sad']], pose=[[0, 'shrug'], [AR, 'point'], [RL, None]], entrance='none', **FARMER), ch('tess', 1040, G, 320, [[0, 'thinking'], [AR, 'angry'], [RL, 'proud'], [BG, 'neutral']], pose=[[0, 'chin'], [AR, 'pointL'], [RL, 'shrug'], [BG, 'reach']], at=a(0.05), entrance='walk', **DOC),
    dict(t='circle', x=1290, y=560, r=[[RL, 0], [min(1, RL + 0.06), 76]], fill='tangerine', at=RL, nokey=True), small('Pools', 1290, 700, RL + 0.02, 54, 'navy'), dict(t='circle', x=1640, y=500, r=[[BG, 0], [min(1, BG + 0.07), 150]], fill='cobalt', at=BG, nokey=True), small('Missing River', 1640, 700, BG + 0.02, 54, 'navy'),
    head('How Much? People Argue!', a('How much', -0.1), 'paper', 88, until=BG - 0.005), head('The Missing River Is Bigger', BG, size=84),
], **OUT)
a = A('S28')
DL = a('that dry land', -0.1)
scene('S28', [
    place('top', split=ramp(a('got so low'), a('in the middle', 0.3)), sfx=[[a('broke in two'), 'impact', 4], [DL, 'rumble', 4]]),
    ch('stella', 480, G, 330, [[0, 'shocked'], [DL, 'amazed']], pose=[[0, 'armsUp'], [a('In the late'), 'point']], at=a(0.1)),
    head('The Lake Broke in 2!', a('And then the lake', -0.1), 'ink', 80, x=540, y=200, until=a('In the late', -0.1) - 0.005), head('Late 1970s', a('In the late', -0.1), 'ink', 100, x=560, y=200),
], **OUT)
a = A('S29')
SO_ = a('But the south', -0.1)
scene('S29', [
    place('top', split=1, pond=ramp(SO_, a('pumping water', 0.3)), sfx=[[SO_, 'appear', 4]]),
    small('A Deep Lake', 1520, 360, a('the north'), 64, 'ink'), small('Pumped In', 1460, 850, a('pumping water'), 64, 'ink'),
    ch('stella', 480, G, 330, [[0, 'happy'], [SO_, 'confused']], pose=[[0, 'point'], [SO_, 'shrug']], entrance='none'),
    head('North: Still Deep', a('Today, the north', -0.1), 'ink', 88, x=560, y=200, until=SO_ - 0.005), head('South: Only Pools', SO_, 'ink', 88, x=560, y=200),
], **OUT)
a = A('S30')
PI_, CR = a('In those southern', -0.1), a('So the water', -0.1)
scene('S30', [
    place('hotel', salt=ramp(PI_, min(1, a('the hotels', 0.3))), sfx=[[PI_, 'glide_down', 4], [CR, 'glide_up', 4]]),
    ch('kiki', 1805, 706, 230, [[0, 'happy'], [CR, 'shocked'], [a('the hotels'), 'scared']], pose=[[0, 'wave'], [CR, 'armsUp']], at=a(0.1)),
    head('The Crazy Part...', a("here's the crazy", -0.1), 'paper', 96, until=PI_ - 0.005), head('Salt Piles Up on the Floor', PI_, 'paper', 84, until=CR - 0.005), head('So the Water Rises!', CR, 'flamingo', 100), source('ICL salt harvesting report (2018)', CR),
], **OUT)
a = A('S31')
OE, WE = a('The other end', -0.1), a('Welcome', -0.1)
scene('S31', [
    place('shore', low=ramp(0, OE, 0.3, 1), until=min(1, OE + 1.7 / a.sec)), place('hotel', salt=ramp(OE, 1, 0.5, 1), at=OE, sfx=[[OE, 'glide_up', 3]]),
    ch('bo', [[0, 700], [OE, 980]], G, 320, [[0, 'shocked']], pose=[[0, 'reach']], at=0.03, until=OE + 0.02), ch('kiki', 1805, 706, 230, [[OE, 'scared'], [WE, 'happy']], pose=[[OE, 'armsUp'], [WE, 'wave']], at=OE + 0.9 / a.sec),
    head('One End Runs Away...', a('One end runs', -0.1), 'paper', 92, until=OE - 0.005), head('...the Other Wants Your Room!', OE, 'paper', 80, until=WE - 0.005), head('Welcome to the Dead Sea!', WE, size=92),
], **OUT)

# ================================================================ 6. Watching It Fall
a = A('S32')
NS, TO = a('In nineteen seventy', -0.1), a('Today', -0.1)
scene('S32', [
    place('shore', '-', low=0.8), X('floors', 1190, 930, k=ramp(TO, min(1, a('on the street', 0.2))), at=a('Picture', -0.1), sfx=[[a('Picture'), 'rise', 4], [TO, 'glide_down', 5]]),
    small('1970', 720, 350, NS, 70, 'navy'), small('Today', 720, 900, a('on the street', -0.3), 70, 'navy'),
    ch('kiki', 430, G, 320, [[0, 'thinking'], [a('Picture'), 'amazed'], [TO, 'shocked']], pose=[[0, 'chin'], [a('Picture'), 'point'], [TO, 'armsUp']], at=a(0.05)),
    head('How Fast Is It Falling?', a('How fast', -0.1), 'paper', 92, until=a('Picture', -0.1) - 0.005), head('15 Floors in 1 Lifetime!', a('Picture', -0.1), size=92),
], **OUT)
a = A('S33')
Y1, Y2 = a('One year later', -0.1), a('And one more', -0.1)
def mark(s, v, q): return [dict(t='rect', x=1480, y=WL(v), w=260, h=9, rx=4, fill='flamingo', at=q, nokey=True, sfx=[[q, 'tick', 4]]), small(s, 1480, WL(v) - 34, q, 42, 'ink')]
scene('S33', [
    place('float', lvl=[[0, 1], [Y1, 1], [a('One year later', 1.0), 0.66], [Y2, 0.66], [min(1, a('Down there', 0.3)), 0.32]], sfx=[[Y1, 'glide_down', 4], [Y2, 'glide_down', 5]]),
    *mark('Start', 1, a('makes a mark')), *mark('1 Year', 0.66, a('is down here')), *mark('2 Years', 0.32, a('Down there')),
    ch('kiki', 96, 550, 200, [[0, 'happy'], [Y1, 'shocked'], [Y2, 'worried']], pose=[[0, 'point'], [Y1, 'armsUp'], [Y2, 'reach']], at=a(0.05)),
    head('Kiki Makes a Mark', a('Kiki makes', -0.1), 'paper', 96, until=Y1 - 0.005), head('1 Year Later: Down Here', Y1, 'paper', 88, until=Y2 - 0.005), head('And Down Again!', Y2, size=100),
], **OUT)
a = A('S34')
RU = a('the beach runs', -0.1)
scene('S34', [
    place('shore', 'umbrella', low=ramp(a('So when'), min(1, a('runs away a lot', 0.6))), sfx=[[a('So when'), 'move', 4]]),
    ch('bo', [[0, 620], [RU, 620], [1, 900]], G, 320, [[0, 'happy'], [RU, 'shocked']], pose=[[0, 'wave'], [a('So when'), 'point'], [RU, 'reach']], at=a(0.05)),
    head('A Very Flat Shore', a('And the shore', -0.1), 'paper', 96, until=a('So when', -0.1) - 0.005), head('The Beach Runs Away!', a('So when', -0.1), size=96),
], **OUT)
a = A('S35')
TG, KM = a('Today, guests', -0.1), a('The sea is about', -0.1)
scene('S35', [
    place('shore', 'spa', low=ramp(TG, a('a really long'), 0, 1), ident='place-spa', sfx=[[TG, 'move', 4]]),
    X('way', 1330, 770, w=820, arc=3, k=ramp(a('a really long', -0.2), KM), at=a('a really long', -0.2), sfx=[[a('a really long', -0.2), 'step', 4]]),
    ch('bo', [[0, 640], [a('a really long'), 640], [1, 740]], G, 320, [[0, 'happy'], [TG, 'confused'], [KM, 'shocked']], pose=[[0, 'wave'], [TG, 'shrug'], [KM, 'armsUp']], motion=[[0, 'idle'], [a('a really long'), 'walk']], at=a(0.1)),
    head('A Spa Next to the Water', a('There was a spa', -0.1), 'paper', 88, until=KM - 0.005), head('Now It\'s 3 km Away!', KM, size=100), source('Ein Gedi spa, AFP (2021)', KM),
], **OUT)
a = A('S36')
PC, NO = a('Great place', -0.1), a('No!', -0.1)
scene('S36', [
    place('shore', '-', low=1, holes=ramp(NO, a("Don't step", 0.6), 0, 0.12), sfx=[[NO, 'rumble', 5]]),
    ch('kiki', [[0, 480], [PC, 480], [NO, 1010], [1, 940]], G, 310, [[0, 'happy'], [PC, 'excited'], [NO, 'shocked']], pose=[[0, 'wave'], [PC, 'armsUp'], [NO, 'hug']], at=a(0.05)), ch('tess', 330, G, 320, [[NO, 'scared']], pose=[[NO, 'reach']], at=NO, entrance='walk', **DOC),
    head('New, Empty Land', a("So now there's", -0.1), 'paper', 96, until=PC - 0.005), head('Great for a Picnic?', PC, 'paper', 96, until=NO - 0.005), head("No! Don't Step There!", NO, 'flamingo', 100),
], **OUT)

# ================================================================ 7. The Ground Bites Back
a = A('S37')
TS, TD = a('They started', -0.1), a('And today', -0.1)
scene('S37', [
    place('shore', '-', low=1, holes=[[0, 0.12], [a('Boom', -0.05), 0.12], [a('Boom', 0.7), 1], [TD, 1], [min(1, a('six thousand', 0.8)), 5]], sfx=[[a('Boom', -0.05), 'big', 6], [TD, 'rumble', 4]]),
    ch('kiki', 860, G, 310, [[0, 'scared'], [a('Boom'), 'shocked'], [TD, 'worried']], pose=[[0, 'hug'], [a('Boom'), 'armsUp'], [TS, 'reach'], [TD, 'hug']], entrance='none'), ch('tess', 330, G, 320, [[0, 'scared'], [TS, 'neutral'], [TD, 'worried']], pose=[[0, 'reach'], [TS, 'point']], entrance='none', **DOC),
    head('Boom! A Sinkhole!', a('Boom', -0.1), 'flamingo', 110, until=TD - 0.005), head('More Than 6,000 Today!', TD, size=92), source('CNN (2026)', TD),
], **OUT)
a = A('S38')
HF, WN = a('Some are half', -0.1), a('And they can', -0.1)
scene('S38', [
    place('shore', '-', low=1, holes=5), ic('room', 700, 520, 190, at=a('small as', -0.1), sfx=[[a('small as'), 'tick', 4]]), ic('pitch', 1250, 500, 230, at=HF, sfx=[[HF, 'appear', 4]]),
    ch('tess', 330, G, 320, [[0, 'neutral'], [HF, 'shocked'], [WN, 'scared']], pose=[[0, 'point'], [HF, 'armsUp'], [WN, 'hug']], entrance='none', **DOC),
    head('As Small as a Room...', a('Some are as', -0.1), 'paper', 88, until=HF - 0.005), head('...or Half a Football Field Wide!', HF, 'paper', 78, until=WN - 0.005), head('Almost No Warning!', WN, 'flamingo', 100),
], **OUT)
a = A('S39')
HD = a('Hidden down', -0.1)
scene('S39', [
    place('ground', lake=1, show=ramp(HD, a('thick layer', 0.4)), sfx=[[a("Let's cut"), 'stretch', 4], [HD, 'reveal', 4]]),
    ch('tess', 380, 468, 200, [[0, 'thinking'], [HD, 'amazed']], pose=[[0, 'chin'], [HD, 'point']], at=a(0.1), **DOC),
    small('Old Salt', 830, 790, a('old salt', -0.2), 84, 'navy'),
    head('But Why?', a('But why', -0.1), 'paper', 110, until=a("Let's cut", -0.1) - 0.005), head('A Thick Layer of Old Salt', a("Let's cut", -0.1), size=84),
], **OUT)
a = A('S40')
FU = a('Salty water is already', -0.1)
scene('S40', [
    place('ground', lake=1), small('Old Salt', 830, 790, 0, 84, 'navy'),
    ch('tess', 380, 468, 200, [[0, 'happy'], [FU, 'proud']], pose=[[0, 'point'], [FU, 'hips']], entrance='none', **DOC),
    head('Safe in Salty Water', a('As long as', -0.1), 'paper', 92, until=FU - 0.005), head("Salty Water Is Already Full!", FU, size=84),
], **OUT)
a = A('S41')
FR, HU = a('and fresh water', -0.1), a('And fresh water is', -0.1)
scene('S41', [
    place('ground', lake=ramp(a('the lake pulls', -0.1), FR, 1, 0), fresh=ramp(FR, a('from the hills', 0.6), 0, 0.85), sfx=[[a('the lake pulls'), 'move', 4], [FR, 'glide_up', 4]]),
    ch('tess', 380, 468, 200, [[0, 'worried'], [FR, 'shocked'], [HU, 'scared']], pose=[[0, 'reach'], [FR, 'armsUp'], [HU, 'hug']], entrance='none', **DOC),
    head('The Lake Pulls Back...', a('But then the lake', -0.1), 'paper', 92, until=HU - 0.005), head('Fresh Water Is Hungry!', HU, 'flamingo', 92),
], **OUT)
a = A('S42')
PI_, CU = a('For a while', -0.1), a('crunch', -0.1)
scene('S42', [
    place('ground', lake=0, fresh=ramp(0, a('eats the salt'), 0.85, 1), cave=ramp(a('It eats', -0.05), PI_), fall=ramp(CU, min(1, a('crunch', 0.8))), sfx=[[a('It eats'), 'stretch', 4], [CU, 'big', 6]]),
    thing('pie', 1500, 310, 140, at=PI_, c=ramp(CU, min(1, a('crunch', 0.4))), sfx=[[PI_, 'appear', 4]]),
    ch('tess', 380, 468, 200, [[0, 'worried'], [PI_, 'neutral'], [CU, 'shocked']], pose=[[0, 'point'], [PI_, 'shrug'], [CU, 'armsUp']], entrance='none', **DOC),
    head('It Leaves an Empty Cave', a('and leaves', -0.1), 'paper', 88, until=PI_ - 0.005), head('Like an Empty Pie...', PI_, 'paper', 92, until=CU - 0.005), head('Crunch!', CU, 'flamingo', 130),
], **OUT)
a = A('S43')
RB, PF, NR = a('Roads broke', -0.1), a('Palm trees', -0.1), a('One man', -0.1)
scene('S43', [
    place('shore', 'palms', 'fence', low=1, holes=ramp(RB, a('Palm trees fell', 0.6), 0, 5), fall=ramp(PF, a('fell in', 0.6)), ident='place-closed', sfx=[[RB, 'rumble', 5], [PF, 'glide_down', 5]]),
    ch('bo', 800, G, 330, [[0, 'sad'], [RB, 'shocked'], [NR, 'worried']], pose=[[0, 'shrug'], [RB, 'armsUp'], [NR, 'point']], at=a(0.1)), name('Gidon Bromberg', 800, NR),
    head('A Popular Beach Had to Close', a('A popular', -0.1), 'paper', 80, until=NR - 0.005), head("Nature's Revenge!", NR, 'flamingo', 104), source('AFP (2021)', NR),
], **OUT)

# ================================================================ 8. It Snows Salt
a = A('S44')
SN = a("It's snowing", -0.1)
scene('S44', [
    place('under', snow=ramp(a('something magical'), a("It's snowing", 0.4), 0.15, 1), pile=0.2, sfx=[[SN, 'reveal', 4]]),
    ch('stella', 560, G, 320, [[0, 'happy'], [SN, 'love']], pose=[[0, 'wave'], [SN, 'armsUp']], motion='float', at=a(0.1), **DIVER), ch('kiki', 1330, G, 310, [[0, 'happy'], [SN, 'amazed']], pose=[[0, None], [SN, 'armsUp']], motion='float', at=a(0.2), **DIVER),
    head('Under the Water', a("let's go under", -0.1), 'paper', 100, until=SN - 0.005), head("It's Snowing!", SN, size=120),
], **OUT)
a = A('S45')
TC = a('So the extra', -0.1)
scene('S45', [
    place('under', snow=1, pile=0.2), thing('crystal', 960, [[TC, 420], [1, 560]], ramp(TC, a('tiny crystals', 0.4), 20, 150), at=TC, sfx=[[TC, 'reveal', 4]]),
    ch('stella', 560, G, 320, [[0, 'happy'], [TC, 'amazed']], pose=[[0, 'shrug'], [TC, 'point']], motion='float', entrance='none', **DIVER), ch('kiki', 1330, G, 310, [[0, 'confused'], [TC, 'love']], pose=[[0, 'chin'], [TC, 'pointL']], motion='float', entrance='none', **DIVER),
    head('Too Much Salt to Hold', a('The water is so', -0.1), 'paper', 92, until=TC - 0.005), head('It Turns Into Tiny Crystals', TC, size=84),
], **OUT)
a = A('S46')
YA = a('Year after year', -0.1)
scene('S46', [
    place('under', snow=1, pile=ramp(YA, 1, 0.2, 1), sfx=[[YA, 'rise', 4]]),
    ch('stella', 560, ramp(YA, 1, G, G - 50), 320, [[0, 'confused'], [YA, 'happy']], pose=[[0, 'shrug'], [YA, 'armsUp']], motion='float', entrance='none', **DIVER), ch('kiki', 1330, ramp(YA, 1, G, G - 50), 310, [[0, 'amazed'], [YA, 'excited']], pose=[[0, None], [YA, 'armsUp']], motion='float', entrance='none', **DIVER),
    head('And It Never Melts!', a('And they never', -0.1), 'paper', 100, until=YA - 0.005), head('The Salt Snow Piles Up', YA, size=92),
], **OUT)
a = A('S47')
GI, WA = a('All over the world', -0.1), a('And this is one', -0.1)
scene('S47', [
    place('under', snow=1, pile=1, until=min(1, GI + 1.7 / a.sec)), place('ground', lake=0, at=GI, until=min(1, WA + 1.7 / a.sec)), place('under', snow=1, pile=1, at=WA, ident='place-under2'),
    ch('stella', 560, G - 50, 320, [[0, 'love']], pose='armsUp', motion='float', entrance='none', until=GI + 0.02, **DIVER), ch('tess', 380, 468, 200, [[GI, 'amazed']], pose='point', at=GI + 0.9 / a.sec, until=WA + 0.02, **DOC),
    ch('stella', 700, G - 50, 320, [[WA, 'excited']], pose='armsUp', motion='float', at=WA + 0.9 / a.sec, ident='stella2', **DIVER),
    head('Scientists Love This', a('Scientists love', -0.1), 'paper', 96, until=GI - 0.005), head('Giant Salt Layers Everywhere', GI, 'paper', 80, until=WA - 0.005), head('Watch One Being Made!', WA, size=92),
], **OUT)
a = A('S48')
FO, FW = a('And they found', -0.1), a('with fresh water', -0.1)
scene('S48', [
    place('under', snow=0.3, pile=0.4, crater=ramp(FO, a('giant craters', 0.6)), sfx=[[FO, 'rumble', 4], [FW, 'glide_up', 4]]),
    ch('stella', [[0, 300], [FO, 620], [1, 620]], [[0, 520], [FO, 900], [1, 900]], 310, [[0, 'happy'], [FO, 'shocked'], [FW, 'amazed']], pose=[[0, 'wave'], [FO, 'point'], [FW, 'armsUp']], motion='swim', at=a(0.1), **DIVER),
    head('And Now, the Secret', a('And now, the', -0.1), 'paper', 100, until=FO - 0.005), head('Giant Craters!', FO, 'paper', 110, until=FW - 0.005), head('Fresh Water Bubbles Out!', FW, size=88), source('Ionescu et al., PLOS ONE (2012)', FO),
], **OUT)
a = A('S49')
SI = a("So the Dead Sea isn't", -0.1)
scene('S49', [
    place('under', snow=0.3, pile=0.4, crater=1, life=ramp(a('there was life', -0.2), a('tiny microbes')), sfx=[[a('there was life'), 'reveal', 5]]),
    ch('stella', 480, 900, 310, [[0, 'amazed'], [SI, 'love']], pose=[[0, 'reach'], [SI, 'armsUp']], motion='swim', entrance='none', **DIVER),
    head('There Was Life!', a('there was life', -0.1), size=110, until=a('Soft', -0.1) - 0.005), head('Carpets of Tiny Microbes', a('Soft', -0.1), 'paper', 88, until=SI - 0.005), head("Not Dead. Just Very Small!", SI, size=88),
], **OUT)

# ================================================================ 9. It Almost Died Before
a = A('S50')
GQ, TB = a('Good question', -0.1), a("So let's go", -0.1)
scene('S50', [
    place('shore', '-', low=0.6),
    ch('ollie', 620, G, 330, [[0, 'thinking'], [GQ, 'happy'], [TB, 'excited']], pose=[[0, 'chin'], [a('Maybe this'), 'shrug'], [GQ, 'point'], [TB, 'armsUp']], at=a(0.1)), ch('tess', 1200, G, 320, [[0, 'neutral'], [GQ, 'proud'], [TB, 'excited']], pose=[[0, 'hips'], [GQ, 'pointL'], [TB, 'wave']], at=a(0.3), **DOC),
    head('Maybe This Is Just Nature?', a('Maybe this', -0.1), 'paper', 84, until=TB - 0.005), head("Let's Go Back in Time!", TB, size=92),
], **OUT)
a = A('S51')
DP = a('almost three hundred', -0.1)
scene('S51', [
    place('basin', river=1, vapor=0, salt=0.1, m=ramp(a('this whole valley', -0.1), a('giant lake', 0.7), 440, 160), ice=ramp(0, a('Ice Age', 0.4)), ghost=440, ghostO=ramp(DP, a('three hundred', 0.4)), sfx=[[a('this whole valley'), 'rise', 5]]),
    small('Today', 960, 596, DP + 0.02, 60, 'navy'), dict(t='arrow', x=1130, y=624, dx=0, dy=-180, color='flamingo', w=16, at=DP),
    head('The Last Ice Age', a('In the last', -0.1), 'navy', 100, until=a('this whole valley', -0.1) - 0.005), head('1 Giant Lake!', a('this whole valley', -0.1), 'navy', 104, until=DP - 0.005), head('Almost 300 Metres Deeper!', DP, 'navy', 84),
], **OUT)
a = A('S52')
SC, DE = a('To find out', -0.1), a('right in the middle', -0.1)
scene('S52', [
    place('drill', k=ramp(SC, 1), sfx=[[SC, 'rumble', 4]]),
    ch('tess', 740, 488, 170, [[0, 'thinking'], [SC, 'excited']], pose=[[0, 'chin'], [SC, 'point']], at=a(0.2), **DOC),
    head('Even Further Back?', a('And even', -0.1), 'paper', 96, until=SC - 0.005), head('A Very Deep Hole in the Lake', SC, size=84), source('Dead Sea Deep Drilling Project, 2010-11', SC),
], **OUT)
a = A('S53')
SL, ST, MI = a('A thick layer', -0.1), a('And on top', -0.1), a('In the middle', -0.1)
scene('S53', [
    lab(), X('corestick', 1010, 500, k=ramp(0.02, SL), hi=ramp(ST, a('little round', 0.3)), at=0.02, sfx=[[0.03, 'move', 4], [ST, 'reveal', 4]]),
    ch('tess', 400, 1000, 280, [[0, 'excited'], [ST, 'confused'], [a('Beach stones'), 'shocked']], pose=[[0, 'armsUp'], [SL, 'point'], [MI, 'shrug']], at=a(0.05), **DOC),
    head('A Thick Layer of Salt', SL, 'paper', 92, until=ST - 0.005), head('Little Round Stones?', ST, 'paper', 92, until=a('Beach stones', -0.1) - 0.005), head('Beach Stones!', a('Beach stones', -0.1), size=110),
], **OUT)
a = A('S54')
DR = a('The Dead Sea had', -0.1)
scene('S54', [
    place('basin', river=ramp(0, a('this was a beach'), 0.5, 0), vapor=ramp(0, DR, 1, 0.3), salt=0.45, m=ramp(a('years ago', -0.4), a('dried up', 0.6), 440, 690), sfx=[[a('years ago', -0.4), 'glide_down', 5]]),
    ch('ollie', BL, BY, 210, [[0, 'happy'], [DR, 'shocked']], pose=[[0, 'point'], [DR, 'armsUp']], at=a(0.2)),
    head('120,000 Years Ago', a('So about', -0.1), 'paper', 96, until=DR - 0.005), head('It Dried Up, Almost Completely!', DR, size=80), source('Stein et al. / LDEO drill core', DR),
], **OUT)
a = A('S55')
TD, DK, US = a('Today', -0.1), a('We just drink', -0.1), a("So this time", -0.1)
scene('S55', [
    place('river', on=3, low=0.9),
    ch('ollie', 640, 980, 300, [[0, 'sad'], [TD, 'thinking'], [US, 'worried']], pose=[[0, 'shrug'], [TD, 'point'], [US, 'hug']], at=a(0.1)), ch('bo', 1130, 980, 310, [[0, 'neutral'], [DK, 'worried'], [US, 'sad']], pose=[[0, None], [DK, 'pointL'], [US, 'shrug']], at=TD, **FARMER),
    head('Back Then: No Rain', a('But back then', -0.1), 'paper', 96, until=TD - 0.005), head('Today: We Drink the River', TD, 'paper', 84, until=US - 0.005), head("Not Nature. It's Us", US, 'flamingo', 96),
], **OUT)

# ================================================================ 10. Will It Disappear?
a = A('S56')
YM = a('You may have', -0.1)
scene('S56', [
    home(wx=250), X('phone', 1230, 560, lib='x011_', s='Dead Sea\nGone by 2050!', ident='phone', at=YM, sfx=[[YM, 'card', 4]]),
    ch('kiki', 560, G, 330, [[0, 'thinking'], [YM, 'shocked']], pose=[[0, 'chin'], [YM, 'point']], at=a(0.1)),
    head('Will the Dead Sea Disappear?', a('Will the', -0.1), 'paper', 84, until=a('gone by', -0.1) - 0.005), head('Gone by 2050?', a('gone by', -0.1), 'flamingo', 110),
], **OUT)
a = A('S57')
SV = a('And the reason', -0.1)
scene('S57', [
    home(wx=250), X('phone', 1230, 560, lib='x011_', s='Dead Sea\nGone by 2050!', ident='phone', until=SV), X('stamp', 1230, 640, lib='x011_', s='Probably Not!', r=-8, at=a('Probably not'), until=SV, sfx=[[a('Probably not'), 'impact', 5]]),
    thing('crystal', 1230, 560, 200, at=SV, sfx=[[SV, 'reveal', 5]]),
    ch('kiki', 560, G, 330, [[0, 'happy'], [SV, 'love']], pose=[[0, 'armsUp'], [SV, 'point']], entrance='none'),
    head('The Salt Is Saving It', SV, size=100),
], **OUT)
a = A('S58')
SR = a('So the saltier', -0.1)
scene('S58', [
    place('float', lvl=0.45), X('hug', 1080, 560, k=ramp(a('Salt holds', 0.1), SR, 0, 1), pull=ramp(SR, a('for the sun')), at=0.03, sfx=[[a('like a hug'), 'appear', 4], [a('for the sun'), 'stretch', 4]]),
    head('Salt Hugs the Water', a('Salt holds', -0.1), 'paper', 96, until=SR - 0.005), head('Harder for the Sun to Steal!', SR, size=84),
], **OUT)
a = A('S59')
OD, BL_ = a('And one day', -0.1), a('The piggy bank', -0.1)
scene('S59', [
    place('basin', river=0.3, vapor=ramp(0, OD, 1, 0.35), salt=0.5, m=ramp(0, OD, 440, 540), sfx=[[a('So the lake'), 'glide_down', 3]]),
    ch('reggie', BR, BY, 210, [[0, 'worried'], [OD, 'happy'], [BL_, 'love']], pose=[[0, 'chin'], [OD, 'pointL'], [BL_, 'armsUp']], at=a(0.1)),
    head('Slower and Slower...', a('So the lake', -0.1), 'paper', 96, until=OD - 0.005), head('A Little Water Is Enough', OD, 'paper', 88, until=BL_ - 0.005), head('Balanced Again!', BL_, size=110),
], **OUT)
a = A('S60')
LW, NE, BM = a('And by then', -0.1), a('Not everybody', -0.1), a('But most of', -0.1)
scene('S60', [
    place('basin', river=0.3, vapor=0.35, salt=ramp(0, 1, 0.5, 0.55), m=ramp(LW, a('or even more', 0.2), 540, 560), ghost=440, ghostO=ramp(LW, a('hundred metres', 0.3)), sfx=[[LW, 'glide_down', 3]]),
    small('Today', 960, 596, LW + 0.02, 60, 'navy'), dict(t='arrow', x=1130, y=640, dx=0, dy=80, color='flamingo', w=16, at=LW),
    ch('reggie', BR, BY, 210, [[0, 'happy'], [LW, 'amazed'], [NE, 'confused'], [BM, 'proud']], pose=[[0, None], [LW, 'pointL'], [NE, 'shrug'], [BM, 'hips']], entrance='none'),
    head('Hundreds of Years', a('Scientists think', -0.1), 'paper', 96, until=LW - 0.005), head('100 Metres Lower, or More', LW, 'paper', 84, until=NE - 0.005), head("Most Think It Won't Vanish", NE, size=84), badge(1200, 200, at=LW + 0.03), source('Yechieli et al. (1998); Krumgalz et al. (2000)', LW),
], **OUT)
a = A('S61')
FD, EV = a('It will be a small', -0.1), a('And everything', -0.1)
scene('S61', [
    place('basin', river=0.3, vapor=0.35, salt=0.55, m=560, until=min(1, EV + 1.7 / a.sec)), place('shore', 'palms', 'spa', low=1, holes=ramp(EV, 1, 1, 4), at=EV, sfx=[[EV, 'rumble', 3]]),
    ch('reggie', BR, BY, 210, [[0, 'neutral'], [FD, 'thinking']], pose=[[0, 'shrug'], [FD, 'pointL']], entrance='none', until=EV + 0.02), ch('bo', 760, G, 320, [[EV, 'worried']], pose=[[EV, 'shrug']], at=EV + 0.9 / a.sec),
    head('Not an Empty Hole', a("So it won't", -0.1), 'paper', 100, until=FD - 0.005), head('Small, Salty, and Far Down', FD, size=84),
], **OUT)

# ================================================================ 11. Can We Save It?
a = A('S62')
HI, PP = a('People had', -0.1), a('A pipe', -0.1)
scene('S62', [
    place('pipe', pipe=ramp(PP, min(1, a('from the Red Sea', 0.7))), sfx=[[PP, 'stretch', 5]]), small('Red Sea', 150, 748, a('from the Red Sea', -0.3), 44), small('Dead Sea', 1690, 800, PP, 54, 'navy'),
    ch('kiki', 900, G, 310, [[0, 'thinking'], [HI, 'excited'], [PP, 'amazed']], pose=[[0, 'shrug'], [HI, 'armsUp'], [PP, 'pointL']], at=a(0.1)),
    head("Can't We Fill It Up Again?", a("can't we", -0.1), 'paper', 84, until=PP - 0.005), head('A Pipe From the Red Sea!', PP, size=92),
], **OUT)
a = A('S63')
WH, AL, JD = a('What if the mix', -0.1), a('or full of', -0.1), a('In the end', -0.1)
scene('S63', [
    place('pipe', pipe=1, mix=[[0, 0], [WH, 0], [a('lake white', 0.4), 1], [AL, 1], [a('algae', 0.3), 0.1], [1, 0]], algae=[[0, 0], [AL, 0], [a('algae', 0.3), 1], [JD, 1], [a('dropped the plan'), 0]], off=ramp(a('dropped the plan', -0.2), 1), sfx=[[WH, 'fear', 3], [a('dropped the plan', -0.2), 'glide_down', 5]]),
    small('Red Sea', 150, 748, 0, 44), small('Dead Sea', 1690, 800, 0, 54, 'navy'),
    ch('kiki', 900, G, 310, [[0, 'worried'], [WH, 'shocked'], [JD, 'sad']], pose=[[0, 'shrug'], [WH, 'point'], [JD, 'hug']], entrance='none'),
    head('Expensive and Complicated', a('But it was', -0.1), 'paper', 84, until=WH - 0.005), head('White Water? Algae?', WH, 'paper', 96, until=JD - 0.005), head('Jordan Dropped the Plan', JD, 'flamingo', 88), source('Times of Israel (2021)', JD),
], **OUT)
a = A('S64')
GP, NL = a("That's great", -0.1), a("But it isn't", -0.1)
scene('S64', [
    place('pipe', 'plant', tap=ramp(a('into drinking', -0.2), GP), ident='place-plant', sfx=[[a('into drinking'), 'glide_up', 4]]),
    ch('kiki', 900, G, 310, [[0, 'happy'], [GP, 'excited'], [NL, 'sad']], pose=[[0, 'point'], [GP, 'armsUp'], [NL, 'shrug']], at=a(0.2)), thing('water', 1040, 800, 70, at=GP, sfx=[[GP, 'tick', 4]]),
    head('Sea Water Into Drinking Water', a('Now Jordan', -0.1), 'paper', 80, until=GP - 0.005), head('Great for Thirsty People!', GP, 'paper', 88, until=NL - 0.005), head('But Not for the Lake', NL, 'flamingo', 96),
], **OUT)
a = A('S65')
LR, TG = a('Let more of', -0.1), a('And that only', -0.1)
scene('S65', [
    place('river', on=ramp(LR, a('flow again', 0.6), 3, 0.6), low=ramp(LR, 1, 1, 0.1), sfx=[[LR, 'glide_up', 5]]),
    *[ch(w, x, 980, 300, [[0, 'thinking'], [LR, 'excited'], [TG, 'love']], pose=[[0, None], [LR, 'point'], [TG, 'armsUp']], at=a(0.1 + 0.12 * i)) for i, (w, x) in enumerate((('ollie', 560), ('kiki', 860), ('bo', 1160), ('tess', 1460)))],
    head('Only 1 Real Cure', a("There's really", -0.1), 'paper', 100, until=LR - 0.005), head('Let the River Flow Again!', LR, size=88, until=TG - 0.005), head('Together!', TG, size=120),
], **OUT)

# ================================================================ 12. Down, but Not Gone
a = A('S66')
NC, NB_, MS = a("It isn't a curse", -0.1), a("It isn't one bad", -0.1), a("It's a million", -0.1)
scene('S66', [
    place('river', on=3, low=0.8), X('sips', 1160, 640, scale=0.78, n=[[0, 0], [MS, 0], [min(1, MS + 0.75 * (1 - MS)), 1]], at=MS, sfx=[[MS, 'tick', 5]]),
    ch('ollie', 560, 980, 300, [[0, 'thinking'], [NC, 'neutral'], [MS, 'sad']], pose=[[0, 'chin'], [NC, 'shrug'], [MS, 'point']], entrance='none'),
    head('Not a Curse...', NC, 'paper', 100, until=NB_ - 0.005), head('...Not 1 Bad Guy', NB_, 'paper', 100, until=MS - 0.005), head('A Million Little Sips', MS, size=96),
], **OUT)
a = A('S67')
SK_, SP_ = a('It will sink', -0.1), a('until the salt', -0.1)
scene('S67', [
    place('basin', river=0.3, vapor=ramp(SK_, SP_, 1, 0.3), salt=0.55, m=ramp(SK_, SP_, 440, 560), sfx=[[SK_, 'glide_down', 5]]), X('stamp', 985, 560, lib='x011_', s='Stop!', c='red', r=-7, at=a('says stop'), sfx=[[a('says stop'), 'impact', 5]]),
    ch('kiki', BR, BY, 210, [[0, 'happy'], [SK_, 'worried'], [a('says stop'), 'proud']], pose=[[0, None], [SK_, 'pointL'], [a('says stop'), 'armsUp']], at=a(0.1)),
    head("It Probably Won't Disappear", a("it probably won't", -0.1), 'paper', 84, until=SK_ - 0.005), head('Until the Salt Says Stop!', SK_, size=88),
], **OUT)
a = A('S68')
scene('S68', [
    place('shore', 'palms', 'spa', low=ramp(a('how much', -0.2), 1, 0.2, 1), holes=ramp(a('do we lose'), 1, 0, 3), sfx=[[a('do we lose'), 'fear', 4]]),
    ch('kiki', 860, G, 310, [[0, 'thinking'], [a('how much'), 'sad']], pose=[[0, 'chin'], [a('how much'), 'shrug']], at=a(0.1)),
    head('How Much Do We Lose\non the Way Down?', a('how much', -0.1), size=78, y=135),
], **OUT)
end_screen('S69', who=('stella', 'bo'), videos='strange places', first=[(None, 'What Would\nYou Choose?'), ('Tell us', 'Tell Us\nin the Comments!')])
end_sky()

# ---------------------------------------------------------------- write
settle(('S08', 'crack'), ('S61', 'ghostO'))
finish_places()
merge_captions([  # two captions that would each be gone too fast become one
    ('S24', 'Not Broke', '...but', 'Broke... One Day'), ('S39', 'But Why', 'A Thick', 'Why? A Layer of Old Salt!'), ('S51', 'The Last', '1 Giant', 'Ice Age: 1 Giant Lake!'),
    ('S52', 'Even', 'A Very', 'A Very Deep Hole in the Lake'),
])
fit_captions()
finish_checked(expect=[f'S{i:02d}' for i in range(1, 70)])
