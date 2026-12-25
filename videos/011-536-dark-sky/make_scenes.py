"""Writes scenes.json for video 011 (536 AD, the year the Sun went dim). Times are fractions of each scene.

Run: python3 videos/011-536-dark-sky/make_scenes.py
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


# ---------------------------------------------------------------- costumes (in the character's own units, tuned per cast member)
HEAD = {'stella': (0, -6), 'bo': (0, 6), 'reggie': (0, 0), 'ollie': (0, 10), 'kiki': (0, -6), 'tess': (0, -10)}
def garb(who, k, dy=0, dx=0):
    hx, hy = HEAD[who]; return dict(hat=False, wear=[dict(t='x011_garb', k=k, at='head', dx=hx + dx, dy=hy + dy)])
SLEUTH = garb('ollie', 'sleuth')                                                             # Ollie, the detective
PROC, CASS = garb('reggie', 'laurel'), garb('bo', 'laurel')                                  # Reggie = Procopius, Bo = Cassiodorus
FARMER = dict(hat=False, wear=[dict(t='x011_wear', k='strawhat', at='head', dy=6)])          # Bo, the farmer of 536
GIRL, NORTH, ICE = garb('kiki', 'hood'), garb('bo', 'hood'), garb('stella', 'hood')          # winter clothes
DOC = dict(wear=[dict(t='x010_wear', k='steth', at='body')])                                 # Tess checks the facts

# ---------------------------------------------------------------- helpers
OUT = dict(floor=False)     # every place brings its own ground
G = 960                     # where the cast stands
TOP = 414                   # the snow line of the cut-open ice


def X(name, x, y, **k): return dict(t=k.pop('lib', 'x011_') + name, x=x, y=y, enter=k.pop('enter', 'fade'), **k)
def place(name, *items, **k):
    """A full-frame place; items: the furniture to draw (none given = the place's usual furniture, '-' = none)."""
    if items: k['items'] = [i for i in items if i != '-']
    lib = k.pop('lib', 'x011_'); return dict(t=lib + name, x=960, y=540, ident=k.pop('ident', 'place-' + name), enter='iris', **k)
def home(*items, **k): return place('home', *(items or ('window', 'lamp')), lib='x009_', **dict(dict(wx=330), **k))
def lab(*items, **k): return place('lab', *(items or ('-',)), lib='x008_', **k)
def small(s, x, y, at=0, size=46, color='paper', **k): return tx(s, x, y, size, color, at=at, **k)
def head(s, at=0, color='lemon', size=76, y=120, **k):
    """Heading, kept clear of the chapter label on the left."""
    return tx(s, k.pop('x', 980), y, min(size, int(980 / (0.53 * max(map(len, s.split('\n')))))), color, at=at, **k)
def name(s, x, at, y=1022, **k): return name_tag(s, x, y, at=at, **k)
def pin(k, label, x, y, at=0, **q): return X('pin', x, y, k=k, label=label, at=at, enter='none', ident=q.pop('ident', 'pin-' + k), **q)
def ramp(p, q, v0=0, v1=1): return [[p, v0], [q, v1]]
def source(s, at, **k): return dict(cap(s, at=at), **k)

# ================================================================ 1. The Broken Sun
a = A('S01')
EX = a('Except for', -0.1)
scene('S01', [
    place('village', dim=ramp(EX, min(1, a('one thing', 0.6)), 0, 0.35)),
    ch('ollie', [[0, 270], [a(0.2), 270], [a("It's a perfectly"), 760], [1, 790]], G, 330, [[0, 'happy'], [a("It's a perfectly"), 'excited'], [EX, 'confused']], pose=[[0, None], [a("It's a perfectly"), 'armsUp'], [EX, 'chin']], entrance='none'),
    head('A Perfectly Normal Morning!', a("It's a perfectly", -0.1), 'paper', until=EX - 0.005), head('Except for One Thing...', EX, size=84),
], **OUT)
a = A('S02')
PA, ST = a("It's pale", -0.1), a('He can stare', -0.1)
scene('S02', [
    place('village', dim=ramp(a(0.1), a('looks wrong', 0.8), 0.35, 1), sx=[[0, 1480], [PA, 1480], [a("It's pale", 1.6), 1160]], sfx=[[a('looks wrong', -0.2), 'glide_down', 3]]),
    ch('ollie', 790, G, 330, [[0, 'confused'], [PA, 'shocked'], [ST, 'amazed']], pose=[[0, 'chin'], [PA, 'point'], [ST, 'armsUp']], entrance='none'),
    head('The Sun Looks Wrong', a('The Sun', -0.1), 'paper', 88, until=PA - 0.005), head('Pale, and a Little Blue', PA, 'paper', 84, until=ST - 0.005), head('Like Staring at the Moon!', ST, size=84),
], **OUT)
a = A('S03')
TM, NX, YR = a('Not tomorrow', -0.1), a('Not next month', -0.1), a('It stays like this', -0.1)
scene('S03', [
    place('village', dim=1, sx=1160, snow=ramp(NX, a('It stays', 0.8), 0, 0.5)),
    ch('ollie', 790, G, 330, [[0, 'thinking'], [a("But it isn't"), 'worried'], [YR, 'scared']], pose=[[0, 'shrug'], [a("But it isn't"), None], [NX, 'hug']], entrance='none'),
    X('page', 1420, 660, s='1', c='red', ident='pg1', off=ramp(TM, a('Not tomorrow', 0.5)), at=a("It'll be gone", -0.1), sfx=[[a("It'll be gone"), 'card', 3], [TM, 'move', 3]]),
    X('page', 1420, 660, s='May', c='grape', ident='pg2', off=ramp(NX + 0.02, a('Not next month', 0.7)), at=TM + 0.02, sfx=[[NX, 'move', 3]]), X('page', 1420, 660, s='1 Year', fs=84, c='cobalt', ident='pg3', z=[[YR, 0.9], [a('about a year', 0.4), 1.25]], at=NX + 0.04, sfx=[[YR, 'impact', 3]]),
    head('Just Strange Clouds?', a('Strange clouds', -0.1), 'paper', 84, until=TM - 0.005), head('Still There!', TM, 'paper', 92, until=YR - 0.005), head('For About a Year!', YR, size=96),
], **OUT)
a = A('S04')
IT, CN, IR = a('Italy saw', -0.1), a('China had', -0.1), a('And in Ireland', -0.1); FB = a('failure of', -0.1)
scene('S04', [
    place('forum', 'hills', dim=1, shade=0, until=min(1, CN + 1.7 / a.sec)), place('china', snow=ramp(CN, a('snow in', 0.4)), at=CN, until=min(1, IR + 1.7 / a.sec)), place('den', 'lamp', at=IR),
    X('scroll', 1060, 580, open=ramp(IR + 0.03, FB), lines=['failure', 'of bread'], w=760, h=430, size=96, at=IR + 0.03, sfx=[[IR, 'card', 4]]),
    head('The Year Was 536', a('The year was', -0.1), size=100, until=IT - 0.005), head('Italy: a Sun With No Strength', IT, 'paper', until=CN - 0.005), head('China: Snow in Summer', CN, 'paper', 88, until=IR - 0.005), head('Ireland: Just 3 Words', IR, 'paper', 88),
    source('Cassiodorus; Annals of Ulster', IT),
], **OUT)
a = A('S05')
WO = a('it was the start', -0.1)
scene('S05', [
    place('den', 'lamp'),
    ch('ollie', 900, G, 340, [[0, 'neutral'], [WO, 'scared']], pose=[[0, 'point'], [WO, 'hug']], at=a(0.05)), name('A Harvard Historian', 900, a('One historian')),
    X('page', 1300, 600, s='536', c='red', fs=130, z=[[WO, 1.3], [min(1, a('to be alive', 0.3)), 1.75]], at=a('One historian', 0.4), sfx=[[WO, 'fear', 3]]),
    head('One of the Worst Times\nEver to Be Alive', WO, size=76, y=110), source('M. McCormick, Harvard', WO),
], **OUT)
a = A('S06')
DE, L1, L2, L3, GO = a("So today", -0.1), a('We have old', -0.1), a('ancient trees', -0.1), a('and ice', -0.1), a("Let's go", -0.1)
scene('S06', [
    place('den'), pin('q', 'Why?', 1190, 250, a(0.3), s=1.0),
    pin('letter', 'Letters', 800, 330, L1, r=-3, sfx=[[L1, 'card', 3]]), pin('tree', 'Trees', 1190, 545, L2, ph=2, s=0.95, sfx=[[L2, 'card', 4]]), pin('ice', 'Ice', 1580, 330, L3, r=3, ph=4, sfx=[[L3, 'card', 3]]),
    ch('ollie', 340, G, 330, [[0, 'confused'], [DE, 'proud'], [GO, 'excited']], pose=[[0, 'shrug'], [DE, 'point'], [GO, 'armsUp']], at=a(0.1), **SLEUTH),
    head('Nobody Knew Why!', a('nobody knew', -0.1), 'paper', 92, until=DE - 0.005), head("Today, We're Detectives", DE, size=84, until=L1 - 0.005), head('3 Clues', L1, 'paper', 96, until=GO - 0.005), head("Let's Go!", GO, size=110),
], **OUT)

# ================================================================ 2. The Witnesses
a = A('S07')
WH = a('Who was', -0.1)
scene('S07', [
    place('den'), pin('letter', 'Letters', 1190, 330, 0, s=1.35, r=-2), pin('q', 'Who?', 760, 420, WH, r=4, ph=3, ident='pin-w1', sfx=[[WH, 'card', 3]]), pin('q', 'Who?', 1620, 420, WH + 0.03, r=-4, ph=5, ident='pin-w2'),
    ch('ollie', 340, G, 330, [[0, 'happy'], [WH, 'thinking']], pose=[[0, 'point'], [WH, 'chin']], entrance='none', **SLEUTH),
    head('First: the Witnesses', a('Every good', -0.1), 'paper', 88, until=WH - 0.005), head('Who Was Actually There?', WH, size=84),
], **OUT)
a = A('S08')
TR = a('who travelled', -0.1)
scene('S08', [
    place('forum', 'camp', dim=0, shade=1),
    ch('reggie', [[0, 640], [TR, 640], [1, 960]], G, 350, [[0, 'happy'], [a('Procopius'), 'proud']], pose=[[0, 'wave'], [a('Procopius'), 'hips'], [TR, None]], at=a(0.1), **PROC), name('Procopius', [[0, 640], [TR, 640], [1, 960]], a('Procopius')),
    head('Meet Reggie!', a('Meet Reggie', -0.1), 'paper', 100, until=a('Today he', -0.1)), head('Procopius, a Writer', a('Today he'), size=88, until=TR - 0.005), head('He Travelled With an Army', TR, 'paper', 80),
], **OUT)
a = A('S09')
LM, WY = a('like the Moon', -0.1), a('for the whole', -0.1)
scene('S09', [
    place('forum', 'camp', dim=ramp(a('without', -0.4), a('without', 1.0)), shade=ramp(a('without', -0.4), a('without', 1.0), 1, 0), sfx=[[a('without', -0.3), 'glide_down', 3]]), X('moon', 1230, 330, r=80, at=LM, sfx=[[LM, 'appear', 3]]),
    ch('reggie', 960, G, 350, [[0, 'neutral'], [a('without'), 'shocked'], [WY, 'worried']], pose=[[0, 'reach'], [a('without'), 'armsUp'], [WY, 'shrug']], entrance='none', **PROC), name('Procopius', 960, 0),
    head('Light Without Brightness', a('The Sun gave', -0.1), 'paper', 84, until=LM - 0.005), head('Like the Moon...', LM, 'paper', 92, until=WY - 0.005), head('...for a Whole Year!', WY, size=92), source('Procopius, History of the Wars', a('The Sun gave')),
], **OUT)
a = A('S10')
W1, W2, W3, MT = a('from war', -0.1), a('or disease', -0.1), a('or death', -0.1), a('It sounds like', -0.1)
scene('S10', [
    place('forum', 'camp', dim=1, shade=0, eve=ramp(a(0.1), W1, 0, 0.7)),
    ch('reggie', 960, G, 350, [[0, 'worried'], [W1, 'scared'], [MT, 'excited']], pose=[[0, 'reach'], [W1, 'hug'], [MT, 'armsUp']], entrance='none', **PROC), name('Procopius', 960, 0),
    *[small(s, x, 470, q, 84, 'paper', until=MT - 0.005, sfx=[[q, sf, 3]]) for s, x, q, sf in (('War', 640, W1, 'impact'), ('Disease', 960, W2, 'impact'), ('Death', 1290, W3, 'big'))],
    dict(t='rect', x=960, y=22, w=2200, h=[[MT, 4], [a('movie trailer'), 110]], fill='ink', at=MT, nokey=True), dict(t='rect', x=960, y=1058, w=2200, h=[[MT, 4], [a('movie trailer'), 70]], fill='ink', at=MT, nokey=True),
    head('And Then It Gets Darker', a('And then', -0.1), 'paper', 84, until=MT - 0.005), head('Like a Movie Trailer!', MT, size=92, y=170),
], **OUT)
a = A('S11')
SE = a('So we need', -0.1); BO = a('Bo is playing', -0.1)
scene('S11', [
    place('forum', 'sea', 'hills', ident='place-italy', dim=0.25, shade=0.7),
    ch('ollie', 720, G, 310, [[0, 'thinking'], [SE, 'happy'], [BO, 'excited']], pose=[[0, 'chin'], [SE, 'point'], [BO, 'reach']], at=a(0.1), **SLEUTH),
    ch('bo', 1230, G, 340, [[0, 'proud']], pose=[[0, 'wave'], [a('a top official'), 'hips']], at=BO, entrance='walk', **CASS), name('Cassiodorus', 1230, a('Cassiodorus')),
    head('Maybe He Exaggerated?', a('But maybe', -0.1), 'paper', 84, until=SE - 0.005), head('A Second Witness!', SE, size=92, until=BO - 0.005), head('Cassiodorus, Italy', BO, 'paper', 92),
], **OUT)
a = A('S12')
CR, SH = a('And something', -0.1), a('At midday', -0.1)
scene('S12', [
    place('forum', 'sea', 'hills', ident='place-italy', dim=ramp(a(0.1), a('bluish', 0.4), 0.25, 1), shade=[[0, 0.7], [SH, 0.7], [a('had no', 0.6), 0]], who=[720, 1230], sfx=[[a('had no'), 'glide_down', 3]]),
    ch('ollie', 720, G, 310, [[0, 'worried'], [SH, 'confused'], [a('no shadows'), 'scared']], pose=[[0, None], [SH, 'point'], [a('no shadows'), 'armsUp']], entrance='none', **SLEUTH), ch('bo', 1230, G, 340, [[0, 'worried'], [a('no shadows'), 'shocked']], pose=[[0, 'reach'], [CR, 'hug'], [a('no shadows'), 'shrug']], entrance='none', **CASS), name('Cassiodorus', 1230, 0),
    head('A Weak, Bluish Sun Too', a('He describes', -0.1), 'paper', 84, until=CR - 0.005), head('Something Creepy...', CR, 'paper', 88, until=SH - 0.005), head('People Had No Shadows!', SH, size=88), source('Cassiodorus, letters (Variae)', a('He describes')),
], **OUT)
a = A('S13')
P1, P2, P3, FR = a('the winter had', -0.1), a('the spring was', -0.1), a('and the summer', -0.1), a('The frost', -0.1)
scene('S13', [
    place('forum', 'sea', 'hills', ident='place-italy', dim=1, shade=0, frost=ramp(FR, a('harvest time', 0.3)), sfx=[[FR, 'stretch', 3]]),
    ch('bo', 960, G, 340, [[0, 'worried'], [P3, 'sad'], [FR, 'shocked']], pose=[[0, 'reach'], [P2, 'shrug'], [FR, 'hug']], entrance='none', **CASS), name('Cassiodorus', 960, 0),
    *[X('page', x, 420, s=s, fs=62, c=c, z=0.86, at=q, ident='se' + s, sfx=[[q, 'card', 3]]) for s, x, c, q in (('Winter', 640, 'cobalt', P1), ('Spring', 960, 'aqua', P2), ('Summer', 1280, 'tangerine', P3))],
    head('Every Season Was Wrong', P1, 'paper', 84, until=FR - 0.005), head('Frost at Harvest Time!', FR, size=88),
], **OUT)
a = A('S14')
YD = a('One of them even', -0.1)
scene('S14', [
    place('china', snow=[[0, 0], [a('about frost', -0.2), 0.1], [a('hunger'), 0.8], [YD, 0.6], [a('like ash'), 0]], dust=ramp(YD, a('from the sky', 0.3))),
    ch('ollie', [[0, -160], [a(0.3), -160], [a('In China', 0.8), 420], [1, 640]], G, 320, [[0, 'happy'], [a('about frost'), 'worried'], [YD, 'shocked']], pose=[[0, None], [a('about frost'), 'hug'], [YD, 'armsUp']], entrance='none', motion='slow', **SLEUTH),
    head('Much Further Away: China', a("Now let's", -0.1), 'paper', 84, until=a('about frost', -0.1)), head('Frost, Hail and Hunger', a('about frost'), 'paper', 84, until=YD - 0.005), head('Yellow Dust, Like Ash!', YD, size=88), source('Chinese dynastic histories', a('In China')),
], **OUT)
a = A('S15')
PT = a("That's a pattern", -0.1); Q = [a(w, -0.1) for w in ('Italy', 'Constantinople', 'Ireland', 'China')]
scene('S15', [
    place('den'), X('map', 1190, 516, w=1208, h=588, cx=50, cy=44, z=0.8, bright=1, ident='map', at=0.02, pins=[dict(lon=lo, lat=la, at=q, label=l, c='red', **o) for l, lo, la, q, o in (('Italy', 13, 42, Q[0], dict(lx=-60)), ('Constantinople', 29, 41, Q[1], dict(lx=70)), ('Ireland', -8, 53, Q[2], {}), ('China', 110, 35, Q[3], {}))],
      strings=[dict(a=[2, 0, 1, 3], at=a('all of them'), c='red')], sfx=[[Q[0], 'tick', 4], [Q[1], 'tick', 4], [Q[2], 'tick', 4], [Q[3], 'tick', 4]]),
    ch('ollie', 340, G, 330, [[0, 'thinking'], [a('all of them'), 'amazed'], [PT, 'excited']], pose=[[0, 'point'], [a("That's not one"), 'shrug'], [PT, 'armsUp']], entrance='none', **SLEUTH),
    head('4 Places, Thousands of Km Apart', a('Thousands of', -0.1), 'paper', until=a('That\'s not one', -0.1)), head('The Same Bad Year', a("That's not one"), 'paper', 92, until=PT - 0.005), head("That's a Pattern!", PT, size=100, sfx=[[PT, 'big', 3]]),
], **OUT)

# ================================================================ 3. Dim, Not Dark
a = A('S16')
TS = a('Tess has', -0.1)
scene('S16', [
    place('village', 'cypress', 'village', dim=1, dark=[[0, 0], [a('pitch black', -0.4), 0], [a('pitch black', 0.4), 0.78], [TS, 0.78], [a('Tess has', 0.9), 0]], sfx=[[a('pitch black', -0.3), 'fear', 3]]),
    X('post', 1260, 520, lib='x010_', k='clock', s2='18 Months of Darkness!', c='grape', s=150, r=-2, at=a('The internet', -0.1), until=TS + 0.05, sfx=[[a('The internet'), 'appear', 3]]),
    ch('ollie', 440, G, 320, [[0, 'worried'], [a('pitch black'), 'scared'], [TS, 'confused']], pose=[[0, 'point'], [a('pitch black'), 'hug'], [TS, 'chin']], at=a(0.1)), ch('tess', 1180, G, 330, [[0, 'angry']], pose='hips', at=TS + 0.04, entrance='walk', **DOC),
    head('Careful!', a('But careful', -0.1), 'flamingo', 110, until=a('The internet', -0.1)), head('The Whole World Went Black?', a('The internet'), 'paper', 80, until=TS - 0.005), head('Tess Has Something to Say', TS, size=80),
], **OUT)
a = A('S17')
DY, CU = a('There was still day', -0.1), a('The Sun was just', -0.1)
scene('S17', [
    place('village', 'cypress', 'village', dim=[[0, 1], [a(0.6), 0.2], [CU, 0.2], [a('in front of it', 0.3), 0.9]], veil=ramp(a('as if someone', -0.2), a('in front of it', 0.2)), sx=1480, sfx=[[a('as if someone'), 'glide_down', 3]]),
    ch('ollie', 440, G, 320, [[0, 'confused'], [DY, 'thinking'], [CU, 'amazed']], pose=[[0, 'chin'], [CU, 'point']], entrance='none'), ch('tess', [[0, 1180], [CU, 1180], [a('as if someone'), 1080]], G, 330, [[0, 'angry'], [DY, 'proud']], pose=[[0, 'hips'], [DY, 'shrug'], [CU, 'reach'], [a('as if someone'), 'armsUp']], entrance='none', **DOC),
    head("No, It Didn't!", a('No, it', -0.1), 'flamingo', 100, until=DY - 0.005), head('Still Day, Still Night', DY, 'paper', 88, until=CU - 0.005), head('Dim, Like Behind a Curtain', CU, size=80),
], **OUT)
a = A('S18')
NB = a('Now imagine', -0.1)
scene('S18', [
    place('village', 'cypress', 'village', dim=ramp(0, a('smoke', 0.4), 0.9, 0.6), smoke=ramp(a('a day with'), a('smoke', 0.8)), sfx=[[a('heavy'), 'rumble', 3]]),
    ch('ollie', 440, G, 320, [[0, 'thinking'], [a('smoke'), 'worried'], [NB, 'scared']], pose=[[0, 'chin'], [a('smoke'), 'shrug'], [NB, 'hug']], entrance='none'), ch('tess', 1080, G, 330, [[0, 'neutral'], [NB, 'worried']], pose=[[0, 'point'], [NB, 'shrug']], entrance='none', **DOC),
    head('Like Heavy Wildfire Smoke', a('Think of', -0.1), 'paper', 84, until=NB - 0.005), head("...That Doesn't Blow Away!", NB, size=84),
], **OUT)
a = A('S19')
LT, YR = a('That number', -0.1), a('The people who', -0.1)
scene('S19', [
    place('den', 'lamp'),
    X('page', 760, 560, s='18', c='grape', fs=170, z=1.35, ident='p18', at=a('And the eighteen', -0.1), sfx=[[a('And the eighteen'), 'card', 3]]), dict(t='strike', x=760, y=570, s=330, at=YR, sfx=[[YR, 'impact', 3]]),
    X('page', 1420, 560, s='1 Year', c='aqua', fs=88, z=1.35, ident='p12', at=YR + 0.02, sfx=[[YR + 0.02, 'card', 3]]), small('Months', 760, 830, a('eighteen'), 56), small('Written\nCenturies Later', 700, 915, LT, 46, 'lemon', until=YR - 0.005), small('About', 1420, 830, YR + 0.03, 56),
    ch('tess', 1090, G, 300, [[0, 'thinking'], [YR, 'proud']], pose=[[0, 'pointL'], [YR, 'point']], entrance='none', **DOC),
    head('And the 18 Months?', a('And the eighteen', -0.1), 'paper', 88, until=YR - 0.005), head('The Witnesses: About a Year', YR, size=80),
], **OUT)
a = A('S20')
TE, PL, WE = a('But a year', -0.1), a('Because plants', -0.1), a('And we eat', -0.1)
scene('S20', [
    place('farm', lib='x010_', wilt=ramp(PL, min(1, a('eat plants', 0.4)), 0, 0.5)), X('ear', 700, 620, s=115, ripe=0.55, sad=ramp(PL, a('eat sunlight', 0.6), 0, 0.8), at=PL, sfx=[[PL, 'glide_up', 3]]), X('ear', 540, 680, s=95, ph=2, ripe=0.45, sad=ramp(PL, a('eat sunlight', 0.6), 0, 0.8), at=PL + 0.02),
    ch('ollie', 1160, G, 330, [[0, 'neutral'], [TE, 'scared'], [WE, 'shocked']], pose=[[0, 'shrug'], [TE, 'hug'], [PL, 'pointL'], [WE, 'armsUp']], at=a(0.1)),
    head('Not Black, but Terrifying', TE, 'paper', 84, until=PL - 0.005), head('Plants Eat Sunlight', PL, 'paper', 92, until=WE - 0.005), head('And We Eat Plants!', WE, size=96),
], **OUT)

# ================================================================ 4. A Summer Without Heat
a = A('S21')
CO = a('Summers in Europe', -0.1)
scene('S21', [
    place('village', 'cypress', 'village', dim=ramp(0, a('Less sunlight', 0.8), 0.4, 1), snow=ramp(CO, min(1, a('two degrees', 0.4)), 0, 0.15)),
    X('thermo', 1330, 760, h=470, v=[[0, 0.72], [CO, 0.72], [a('two degrees', 0.5), 0.48]], at=a(0.2), sfx=[[CO, 'glide_down', 4]]),
    ch('kiki', 760, G, 320, [[0, 'happy'], [a('colder ground'), 'worried'], [CO, 'sad']], pose=[[0, 'point'], [CO, 'hug']], at=a(0.1), **GIRL),
    head('Less Sun, Colder Ground', a('Less sunlight', -0.1), 'paper', 84, until=CO - 0.005), head('About 2 Degrees Colder', CO, size=88), badge(980, 200, at=CO + 0.05), source('Tree-ring studies, summer 536', CO),
], **OUT)
a = A('S22')
SJ, YO = a("That's a slightly", -0.1), a('Well, for you', -0.1)
scene('S22', [
    place('village', 'cypress', 'village', dim=1, snow=0.15), X('jacket', 1240, 640, s=170, puff=ramp(SJ, a('thicker jacket', 0.3)), at=SJ, sfx=[[SJ, 'appear', 3]]),
    ch('kiki', 760, G, 320, [[0, 'confused'], [a("That's nothing"), 'happy'], [SJ, 'proud'], [YO, 'worried']], pose=[[0, 'shrug'], [SJ, 'reach'], [YO, None]], entrance='none', **GIRL),
    head("2 Degrees? That's Nothing!", a('Two degrees', -0.1), 'paper', 84, until=SJ - 0.005), head('A Thicker Jacket!', SJ, 'paper', 92, until=YO - 0.005), head('Well... for You', YO, size=96),
], **OUT)
a = A('S23')
NE, TK, GR = a('Wheat needs', -0.1), a('Take a little', -0.1), a('the grain stays', -0.1)
scene('S23', [
    place('farm', lib='x010_', wilt=ramp(TK, 1, 0, 0.6)),
    *[X('ear', x, y, s=z, ph=i * 1.7, ripe=[[0, 0.1], [NE, 0.1], [a('to ripen', 0.2), 1], [TK, 1], [a('Take a little', 0.7), 0.15], [1, 0]], sad=ramp(GR, 1, 0, 0.7), at=0.02 + 0.03 * i, ident=f'ear{i}') for i, (x, y, z) in enumerate([(700, 690, 108), (980, 710, 98), (1260, 695, 106)])],
    X('thermo', 1560, 780, h=440, v=[[NE, 0.5], [a('to ripen', 0.2), 0.8], [TK, 0.8], [GR, 0.45]], at=NE, sfx=[[TK, 'glide_down', 3]]), ch('bo', 330, G, 320, [[0, 'worried'], [NE, 'happy'], [TK, 'worried'], [GR, 'sad']], pose=[[0, 'shrug'], [NE, 'point'], [GR, 'hug']], at=a(0.1), **FARMER),
    head('But Not for Wheat!', a('But not', -0.1), size=96, until=NE - 0.005), head('It Needs a Whole Warm Summer', NE, 'paper', 80, until=TK - 0.005), head('A Little Less, Every Day...', TK, 'paper', 80, until=GR - 0.005), head('It Stays Green', GR, size=100),
], **OUT)
a = A('S24')
SP, WF, SF, YE = a("There's no supermarket", -0.1), a('No weather', -0.1), a('No ship', -0.1), a('You eat what', -0.1)
scene('S24', [
    place('farmhouse', jar=0.8, dim=1),
    ch('bo', 420, G, 340, [[0, 'happy'], [SP, 'worried'], [YE, 'proud']], pose=[[0, 'wave'], [SP, 'shrug'], [YE, 'point']], at=a(0.1), **FARMER), ch('kiki', 860, G, 280, [[0, 'happy'], [SP, 'confused'], [YE, 'happy']], pose=[[0, 'wave'], [SP, None], [SF, 'shrug'], [YE, 'armsUp']], at=a('Kiki is', -0.2), **GIRL),
    head('A Family in 536', a('Now meet', -0.1), 'paper', 100, until=SP - 0.005), head('No Supermarket', SP, 'paper', 92, until=WF - 0.005), head('No Weather Forecast', WF, 'paper', 92, until=SF - 0.005), head('No Ships Full of Food', SF, 'paper', 88, until=YE - 0.005), head('You Eat What You Grow!', YE, size=88),
], **OUT)
a = A('S25')
OP, HO = a('you open', -0.1), a('And you hope', -0.1)
scene('S25', [
    place('farmhouse', jar=ramp(OP, a('of grain', 0.6), 0.8, 0.22), dim=1, sfx=[[OP, 'glide_down', 3]]),
    ch('bo', [[0, 420], [OP, 420], [a('jars of grain'), 700]], G, 340, [[0, 'worried'], [HO, 'happy']], pose=[[0, 'hug'], [OP, 'reach'], [HO, 'shrug']], entrance='none', **FARMER), ch('kiki', [[0, 860], [OP, 860], [a('jars of grain'), 1010]], G, 280, [[0, 'worried'], [HO, 'love']], pose=[[0, None], [HO, 'hug']], entrance='none', **GIRL),
    head('The Harvest Failed', a('So when', -0.1), 'paper', 92, until=OP - 0.005), head('The Last Jars of Grain', OP, 'paper', 88, until=HO - 0.005), head('Next Year Will Be Better!', HO, size=84),
], **OUT)
a = A('S26')
scene('S26', [
    place('farmhouse', jar=ramp(0, a('is not', 0.3), 0.22, 0.04), dim=1, snow=ramp(0, a('is not')), fire=ramp(0, 1, 1, 0.55), sfx=[[a('is not'), 'impact', 3]]),
    ch('bo', 700, G, 340, [[0, 'happy'], [a('is not'), 'sad']], pose=[[0, None], [a('is not'), 'hug']], entrance='none', **FARMER), ch('kiki', 1010, G, 280, [[0, 'happy'], [a('is not'), 'sad']], pose=[[0, None], [a('is not'), 'hug']], entrance='none', **GIRL),
    head('Next Year Is Not Better', a('And next', -0.1), size=88),
], **OUT)
a = A('S27')
SO = a('So what on', -0.1)
scene('S27', [
    place('village', 'cypress', 'village', dim=1, snow=ramp(0, a('two thousand', 0.4), 0.1, 0.8)),
    ch('ollie', 760, G, 330, [[0, 'worried'], [a('two thousand'), 'shocked'], [SO, 'thinking']], pose=[[0, 'hug'], [a('two thousand'), 'armsUp'], [SO, 'point']], at=a(0.1), **SLEUTH),
    head('The Coldest 10 Years\nin More Than 2,000 Years!', a('the coldest', -0.1), 'paper', 72, until=SO - 0.005, y=104), head('What Can Dim the Sun?', SO, size=92), source('Büntgen et al., Nature Geoscience (2016)', a('the coldest')),
], **OUT)

# ================================================================ 5. The Trees Remember
a = A('S28')
CC, NW, TR_ = a('The case went cold', -0.1), a('Then a new', -0.1), a('A tree!', -0.1)
scene('S28', [
    place('den', until=min(1, TR_ + 1.7 / a.sec)), pin('letter', 'Letters', 1190, 330, 0, s=1.35, r=-2, until=TR_), X('stamp', 1190, 640, s='Cold Case', c='cobalt', r=-6, at=CC, until=TR_, sfx=[[CC, 'impact', 3]]), place('woods', at=TR_, sfx=[[TR_, 'reveal', 3]]),
    ch('ollie', 340, G, 330, [[0, 'neutral'], [CC, 'sad'], [NW, 'happy'], [TR_, 'amazed']], pose=[[0, 'point'], [CC, 'hug'], [NW, 'reach'], [TR_, 'armsUp']], at=a(0.05), **SLEUTH),
    head('Just a Spooky Story?', a('a dim Sun', -0.1), 'paper', 88, until=CC - 0.005), head('The Case Went Cold', CC, 'paper', 88, until=NW - 0.005), head('Then a New Witness...', NW, 'paper', 88, until=TR_ - 0.005), head('A Tree!', TR_, size=130),
], **OUT)
a = A('S29')
WW, CW, DI = a('A warm year', -0.1), a('A cold year', -0.1), a('So a tree', -0.1)
RN = [[0, 3], [a('Every year', -0.1), 3], [WW, 14], [CW, 17], [a('a thin one', 0.3), 20], [DI, 24]]
scene('S29', [
    place('woods', '-'), X('rings', 1190, 580, r=330, N=26, n=RN, thin=[17, 18, 19], ident='rings', at=0.02, sfx=[[a('Every year'), 'rise', 3]]),
    ch('kiki', 460, G, 320, [[0, 'happy'], [WW, 'excited'], [CW, 'worried'], [DI, 'amazed']], pose=[[0, 'wave'], [WW, 'point'], [CW, 'hug'], [DI, 'armsUp']], at=a(0.1)),
    head('1 New Ring Every Year', a('Every year', -0.1), 'paper', 84, until=WW - 0.005), head('Warm Year: Wide Ring', WW, 'paper', 88, until=CW - 0.005), head('Cold Year: Thin Ring', CW, 'paper', 88, until=DI - 0.005), head('A Tree Is a Diary!', DI, size=96),
], **OUT)
a = A('S30')
IR = a('In Ireland', -0.1)
scene('S30', [
    place('woods', '-', dim=ramp(a('page for 536'), IR), gold=ramp(IR, 1, 0, 0.7)), X('rings', 1190, 580, r=330, N=26, n=[[0, 24], [0.12, 26]], thin=[17, 18, 19], hot=18, ident='rings', sfx=[[a('page for 536'), 'tick', 4]]),
    small('536', 1660, 470, a('536', -0.1), 84, 'lemon'),
    ch('kiki', 460, G, 320, [[0, 'thinking'], [IR, 'shocked']], pose=[[0, 'point'], [IR, 'armsUp']], entrance='none'),
    head('Find the Page for 536', a('Now find', -0.1), 'paper', 88, until=IR - 0.005), head('The Oaks Almost Stopped Growing!', IR, size=80), source('Irish oak tree rings (M. Baillie)', IR),
], **OUT)
a = A('S31')
AS, EXG = a('So do trees', -0.1), a('And trees don', -0.1)
scene('S31', [
    place('woods', 'alps', ident='place-alps', dim=1, gold=[[0, 0.7], [1, 1]], snow=ramp(AS, EXG, 0, 0.35)),
    ch('kiki', [[0, 460], [AS, 460], [EXG, 760]], G, 320, [[0, 'amazed'], [EXG, 'proud']], pose=[[0, 'point'], [AS, 'reach'], [EXG, 'hips']], entrance='none', **GIRL),
    ch('ollie', 1240, G, 320, [[0, 'amazed'], [EXG, 'excited']], pose=[[0, 'chin'], [EXG, 'armsUp']], at=AS, entrance='walk', **SLEUTH),
    head('The Alps Say the Same', a('Trees in the', -0.1), 'paper', 88, until=AS - 0.005), head("Asia's Mountains Too", AS, 'paper', 88, until=EXG - 0.005), head("And Trees Don't Exaggerate!", EXG, size=84),
], **OUT)
a = A('S32')
IF, WD = a("The question isn't", -0.1), a('The question is,', -0.1)
scene('S32', [
    place('den'), pin('letter', 'Letters', 780, 270, 0.02), pin('tree', 'Trees', 1190, 270, 0.04, ph=2), pin('q', 'Who?', 1600, 270, WD, ph=4, s=1.25, sfx=[[WD, 'card', 4]]), X('thread', 960, 540, pts=[[780, 285], [1190, 285], [1600, 285]], k=ramp(a('really happened', -0.3), WD), at=a('really happened', -0.3)),
    small('It Happened', 985, 600, a('really happened'), 80, 'ink'), X('stamp', 985, 745, s='Proved', c='aqua', r=-5, at=a('really happened', 0.3), sfx=[[a('really happened', 0.3), 'impact', 3]]),
    ch('ollie', 340, G, 330, [[0, 'proud'], [IF, 'thinking'], [WD, 'excited']], pose=[[0, 'armsUp'], [IF, 'chin'], [WD, 'point']], entrance='none', **SLEUTH),
    head('So It Really Happened!', a('So it really', -0.1), 'paper', 88, until=IF - 0.005), head('Not If...', IF, 'paper', 100, until=WD - 0.005), head('...but Who Did It?', WD, size=100),
], **OUT)

# ================================================================ 6. The Ice Remembers
a = A('S33')
LU, ICE_ = a('Luckily', -0.1), a("And it's made", -0.1)
scene('S33', [
    place('den', until=min(1, LU + 1.7 / a.sec)), pin('q', 'Who?', 1190, 330, 0, s=1.4, until=LU), place('ice', 'tent', 'snow', at=LU, sfx=[[LU, 'reveal', 3]]),
    ch('ollie', 340, G, 330, [[0, 'thinking']], pose=[[0, 'chin']], entrance='none', until=LU + 0.06, **SLEUTH),
    ch('stella', 760, TOP, 190, [[0, 'excited'], [ICE_, 'proud']], pose=[[0, 'wave'], [ICE_, 'armsUp']], at=LU + 0.9 / a.sec, **ICE),
    head('We Need a Time Machine', a('we need', -0.1), 'paper', 84, until=LU - 0.005), head('Earth Has One!', LU + 1.2 / a.sec, 'ink', 100, until=ICE_ - 0.005), head('Made of Ice', ICE_, 'ink', 110),
], **OUT)
a = A('S34')
NS, SQ, DR = a('Every year', -0.1), a('and squeezes', -0.1), a('Drill down', -0.1)
scene('S34', [
    place('ice', 'tent', 'snow', 'rig', pile=[[0, 0], [NS, 0], [SQ, 1.6], [DR, 2.9], [1, 2.9]], drill=ramp(DR, min(1, a('back in time', 0.3)), 0, 0.85), sfx=[[NS, 'glide_down', 3], [DR, 'rumble', 3]]),
    ch('stella', 760, TOP, 190, [[0, 'happy'], [NS, 'amazed'], [DR, 'excited']], pose=[[0, 'point'], [SQ, 'hug'], [DR, 'armsUp']], entrance='none', **ICE),
    head('Greenland: the Snow Never Melts', a('In Greenland', -0.1), 'ink', until=NS - 0.005), head('New Snow on Old Snow', NS, 'ink', 88, until=SQ - 0.005), head('Squeezed Into Ice', SQ, 'ink', 92, until=DR - 0.005), head('Drill Down, Go Back in Time!', DR, 'ink', 80),
], **OUT)
a = A('S35')
D1, D2, SU = a('Dust', -0.1), a('Smoke', -0.1), a('And our most', -0.1)
scene('S35', [
    place('ice', 'tent', 'snow', 'rig', pile=2.9, drill=0.85, bits=ramp(a('traps whatever'), SU), sfx=[[D1, 'tick', 3], [D2, 'tick', 3]]),
    *[g for i, (s, x, q, c, f) in enumerate([('Dust', 360, D1, 'tangerine', 0.55), ('Smoke', 720, D2, 'ink', 0.5), ('Sulfur!', 1500, SU, 'lemon', 1)]) for g in (dict(t='circle', x=x, y=720, r=[[q, 0], [min(1, q + 0.06), 130 if i < 2 else 165]], fill='paper', at=q, nokey=True), dict(t='circle', x=x, y=690, r=[[q, 0], [min(1, q + 0.07), 44 if i < 2 else 62]], fill=c, at=q, nokey=True), small(s, x, 800, q + 0.02, 52 if i < 2 else 66, 'ink'))],
    ch('stella', 760, TOP, 190, [[0, 'happy'], [SU, 'excited']], pose=[[0, 'reach'], [SU, 'armsUp']], entrance='none', **ICE),
    head('The Ice Traps the Air', a('And that ice', -0.1), 'ink', 88, until=SU - 0.005), head('Our Best Clue: Sulfur', SU, 'ink', 88),
], **OUT)
a = A('S36')
SH, RA, HZ = a('it shoots', -0.1), a('Up there', -0.1), a('So it spreads', -0.1)
scene('S36', [
    place('strato', up=ramp(a('erupts', -0.3), a('above the clouds', 0.4)), haze=ramp(HZ, min(1, a('thin haze', 0.4)), 0, 1), sfx=[[a('erupts', -0.2), 'big', 3], [HZ, 'glide_up', 3]]),
    head('A Really Big Volcano...', a('when a really', -0.1), 'paper', 88, until=SH - 0.005), head('Sulfur, Far Above the Clouds!', SH, size=80, until=RA - 0.005), head('No Rain Up There', RA, 'paper', 92, until=HZ - 0.005), head('It Spreads Into a Thin Haze', HZ, 'paper', 80),
], **OUT)
a = A('S37')
PL, GC = a('The Sun looks', -0.1), a('And the ground', -0.1)
scene('S37', [
    place('strato', up=[[0, 1], [0.5, 0.4], [1, 0]], haze=1, rays=ramp(0.02, a('bounces', 0.2)), bounce=ramp(a('bounces'), a('into space', 0.5)), cold=ramp(GC, min(1, a('gets cold', 0.4))), sfx=[[a('bounces'), 'zap', 3], [GC, 'glide_down', 3]]),
    head('Sunlight Bounces Back', a('That haze', -0.1), 'paper', 88, until=PL - 0.005), head('A Pale Sun...', PL, 'paper', 100, until=GC - 0.005), head('...and a Cold Ground!', GC, size=92),
], **OUT)
a = A('S38')
LA, FP = a('Some of it', -0.1), a("And that's a", -0.1)
scene('S38', [
    place('ice', 'tent', fall=ramp(a('the haze falls', -0.2), FP), hl=ramp(FP, a('fingerprint', 0.5)), sfx=[[LA, 'glide_down', 3], [FP, 'reveal', 4]]),
    ch('stella', 760, TOP, 190, [[0, 'amazed'], [FP, 'excited']], pose=[[0, 'reach'], [FP, 'armsUp']], at=a(0.2), **ICE),
    head('The Haze Falls Down', a('the haze', -0.1), 'ink', 88, until=LA - 0.005), head('...and Lands on the Ice', LA, 'ink', 84, until=FP - 0.005), head("That's a Fingerprint!", FP, 'ink', 92),
], **OUT)
a = A('S39')
FN, WR, OO = a('And they found', -0.1), a('But in the wrong', -0.1), a('Oops', -0.1)
def cores(**k): return X('cores', 960, 520, **dict(dict(ident='cores'), **k))
scene('S39', [
    lab(), cores(slide=0, fp=ramp(FN, a('found one', 0.4)), join=ramp(WR, a('wrong year', 0.5)), at=0.02, sfx=[[FN, 'reveal', 3], [WR, 'fear', 3]], ident='cores'),
    ch('stella', 960, 1000, 240, [[0, 'thinking'], [FN, 'excited'], [WR, 'confused'], [OO, 'worried']], pose=[[0, 'chin'], [FN, 'armsUp'], [WR, 'shrug']], at=a(0.2)),
    head('Looking for 536...', a('So scientists', -0.1), 'paper', 88, until=FN - 0.005), head('Found One!', FN, size=100, until=WR - 0.005), head('In the Wrong Year?', WR, 'paper', 92, until=OO - 0.005), head('Oops!', OO, 'flamingo', 120),
], **OUT)
a = A('S40')
FI, CA = a('The fingerprint was', -0.1), a('The calendar was', -0.1)
scene('S40', [
    lab(), cores(slide=0, fp=1, join=1, ident='cores'),
    ch('stella', 960, 1000, 240, [[0, 'neutral'], [a('found the mistake'), 'excited'], [CA, 'shocked']], pose=[[0, 'chin'], [a('found the mistake'), 'point'], [CA, 'armsUp']], entrance='none'), name('Michael Sigl', 1180, a('a team'), 980),
    head('2015: They Found the Mistake', a('in 2015', -0.1), 'paper', 80, until=FI - 0.005), head('The Fingerprint Was Fine...', FI, 'paper', 84, until=CA - 0.005), head('...the Calendar Was Wrong!', CA, size=84), source('Sigl et al., Nature (2015)', a('in 2015')),
], **OUT)
a = A('S41')
BU, MK, LN = a('Around the year', -0.1), a('It left a mark', -0.1), a('So the two marks', -0.1)
scene('S41', [
    lab(until=min(1, BU + 1.7 / a.sec)), cores(slide=0, fp=1, join=1, until=BU + 0.02, ident='cores'),
    place('orbit', lib='x010_', at=BU, until=min(1, MK + 1.7 / a.sec)), X('burst', 960, 540, k=ramp(a('a burst of', -0.2), a('whole Earth', 0.8)), at=a('a burst of', -0.2), until=MK + 0.05, nokey=True, sfx=[[a('a burst of', -0.2), 'zap', 4]]),
    lab(at=MK, ident='place-lab2'), cores(slide=0, fp=1, m=ramp(MK + 0.03, a('in the ice', 0.3)), join=ramp(LN, a('line up', 0.2)), at=MK + 0.03, sfx=[[a('in the trees'), 'tick', 4], [a('in the ice'), 'tick', 4]], ident='cores2'),
    head('How Did They Notice?', a('How did', -0.1), 'paper', 88, until=BU - 0.005), head('774: a Burst From Space!', BU, size=84, until=MK - 0.005), head('It Marked Trees and Ice', MK, 'paper', 84, until=LN - 0.005), head('These 2 Must Line Up!', LN, size=88),
], **OUT)
a = A('S42')
RI, CL, GO = a('And the fingerprint', -0.1), a('Click', -0.1), a("We've got you", -0.1)
scene('S42', [
    lab(ident='place-lab2'), cores(slide=ramp(a('slid the ice', -0.3), a('on 536', 0.1)), fp=1, m=1, join=1, sfx=[[a('slid the ice', -0.2), 'stretch', 3], [CL, 'tick', 5]], ident='cores2'),
    ch('stella', 960, 1000, 240, [[0, 'thinking'], [RI, 'amazed'], [GO, 'excited']], pose=[[0, 'reach'], [CL, 'armsUp']], at=a(0.1)),
    head('Slide the Ice Into Place...', a('They slid', -0.1), 'paper', 84, until=RI - 0.005), head('Right on 536!', RI, 'paper', 100, until=CL - 0.005), head('Click!', CL, size=130, until=GO - 0.005), head("We've Got You!", GO, size=110, sfx=[[GO, 'big', 3]]),
], **OUT)
a = A('S43')
VO, WI = a('A volcano!', -0.1), a('But which', -0.1)
scene('S43', [
    place('den'), pin('ice', 'Ice', 780, 270, 0.02), pin('volcano', 'Volcano', 1190, 340, VO, s=1.3, ph=2, sfx=[[VO, 'card', 4]]), pin('q', 'Which?', 1600, 270, WI, ph=4, s=1.1, sfx=[[WI, 'card', 3]]), X('thread', 960, 540, pts=[[780, 285], [1190, 355], [1600, 285]], k=ramp(VO, WI), at=VO),
    ch('ollie', 340, G, 330, [[0, 'happy'], [VO, 'excited'], [WI, 'thinking']], pose=[[0, 'point'], [VO, 'armsUp'], [WI, 'chin']], at=a(0.05), **SLEUTH),
    head('We Know the Weapon', a('So now', -0.1), 'paper', 92, until=VO - 0.005), head('A Volcano!', VO, size=120, until=WI - 0.005), head('But Which One?', WI, 'paper', 100),
], **OUT)

# ================================================================ 7. The Suspects
def sus(k, i, **q): return X('suspect', [560, 1080, 1600][i], 890, k=k, ph=i * 2, ident='sus-' + k, **q)
TRIO = [('iceland', 0), ('salvador', 1), ('comet', 2)]
a = A('S44')
KG = a('keep getting', -0.1)
scene('S44', [
    place('lineupwall', on1=ramp(a(0.4), a(0.8)), on2=ramp(a(0.8), a(1.2)), on3=ramp(a(1.2), a(1.6)), sfx=[[a(0.4), 'tick', 4], [a(1.2), 'tick', 4]]), *[sus(k, i, at=0.03 + 0.04 * i) for k, i in TRIO],
    ch('ollie', 230, G, 300, [[0, 'excited'], [KG, 'confused']], pose=[[0, 'armsUp'], [KG, 'shrug']], at=a(0.1), **SLEUTH),
    head('This Is Where It Gets Good!', a('And this', -0.1), 'paper', 80, until=a('Because the suspects', -0.1)), head('The Suspects Keep Getting Away!', a('Because the suspects'), size=78),
], **OUT)
a = A('S45')
GL, SAY = a('In 2018', -0.1), a("They said, it's", -0.1)
scene('S45', [
    place('lineupwall', on1=1, on2=ramp(0, 0.06, 1, 0), on3=ramp(0, 0.06, 1, 0)), *[sus(k, i) for k, i in TRIO if i == 0], *[sus(k, i, out=ramp(0, 0.08)) for k, i in TRIO if i],
    X('lens', 1130, 560, s=[[0, 105], [a('And it was', -0.5), 105], [a('And it was', 0.1), 84]], sort=0, at=GL, sfx=[[GL, 'appear', 3]]), X('phone', 1620, 580, s="It's\nIceland!", at=a('And it was', -0.1), sfx=[[a('And it was', -0.1), 'card', 3]]),
    ch('ollie', 230, G, 300, [[0, 'happy'], [SAY, 'excited']], pose=[[0, 'point'], [SAY, 'armsUp']], entrance='none', **SLEUTH),
    head('Suspect 1: Iceland', a('Suspect number', -0.1), size=92, until=GL - 0.005), head('Volcanic Glass in the Alps', GL, 'paper', 82, until=SAY - 0.005), head("They Said: It's Iceland!", SAY, 'paper', 88), source('Loveluck et al., Antiquity (2018)', GL),
], **OUT)
a = A('S46')
NM = a("And it didn't", -0.1)
scene('S46', [
    place('lineupwall', on1=ramp(NM, a('Iceland at all'), 1, 0)), sus('iceland', 0, out=ramp(NM, a('Iceland at all'))), X('stamp', 560, 470, s='No Match', r=-8, at=a('match Iceland'), sfx=[[a('match Iceland'), 'impact', 4]]),
    X('lens', 1230, 560, s=105, sort=0), ch('stella', 1660, G, 320, [[0, 'thinking'], [NM, 'proud']], pose=[[0, 'chin'], [NM, 'shrug']], at=a('another team', -0.1), entrance='walk', **ICE),
    ch('ollie', 230, G, 300, [[0, 'happy'], [NM, 'shocked']], pose=[[0, None], [NM, 'armsUp']], entrance='none', **SLEUTH),
    head("Greenland's Glass, Tested", a('But in 2023', -0.1), 'paper', 84, until=NM - 0.005), head('Not Iceland at All!', NM, size=96), source('Plunkett et al. (2023)', a('But in 2023')),
], **OUT)
a = A('S47')
TH, MB, T3 = a('the glass came', -0.1), a("So maybe it wasn't", -0.1), a('Maybe it was three', -0.1)
scene('S47', [
    place('lab', '-', lib='x008_', until=min(1, MB + 1.7 / a.sec)), X('lens', 960, 560, s=150, sort=ramp(TH, a('different kinds', 0.3)), ident='lens-big', at=0.02, until=MB, sfx=[[TH, 'move', 3]]),
    ch('stella', 380, G, 320, [[0, 'confused'], [TH, 'amazed']], pose=[[0, 'chin'], [TH, 'point']], at=a(0.05), until=MB, **ICE),
    place('village', '-', dim=0.8, at=MB),
    *[X('suspect', x, y, k='iceland', ph=i * 2, ident=f'v{i}', at=q, sfx=[[q, 'big', 3]]) for i, (x, y, q) in enumerate([(960, 900, MB + 0.05), (480, 900, T3 + 0.03), (1440, 900, T3 + 0.07)])],
    head('Even Stranger...', a('Even stranger', -0.1), 'paper', 92, until=TH - 0.005), head('3 Different Kinds of Glass!', TH, size=80, until=MB - 0.005), head('Not 1 Volcano...', MB, 'paper', 92, until=T3 - 0.005), head('...but Maybe 3 at Once!', T3, size=88),
], **OUT)
a = A('S48')
GI, EA, DM = a('It had a gigantic', -0.1), a('But about a hundred', -0.1), a('Case dismissed', -0.1)
scene('S48', [
    place('lineupwall', on2=ramp(EA, DM, 1, 0.3)), sus('salvador', 1, out=ramp(DM, a('Case dismissed', 0.8)), at=0.02), X('blast', 1080, 480, lib='x010_', r=120, k=[[GI, 0], [a('gigantic eruption', 0.4), 1], [EA, 1], [min(1, EA + 0.12), 0]], c='grey', at=GI, until=min(1, EA + 0.13), sfx=[[GI, 'big', 4]]),
    X('page', 1600, 560, s='431', c='cobalt', z=1.1, at=EA, sfx=[[EA, 'card', 3]]), X('stamp', 1080, 560, s='Too Early', r=-8, at=DM, sfx=[[DM, 'impact', 5]]),
    ch('ollie', 480, G, 320, [[0, 'happy'], [GI, 'excited'], [EA, 'confused'], [DM, 'sad']], pose=[[0, 'point'], [GI, 'armsUp'], [EA, 'chin'], [DM, 'shrug']], at=a(0.05), **SLEUTH),
    head('Suspect 2: Ilopango', a('Suspect number', -0.1), size=92, until=GI - 0.005), head('A Gigantic Eruption!', GI, 'paper', 92, until=EA - 0.005), head('100 Years Too Early', EA, 'paper', 92, until=DM - 0.005), head('Case Dismissed!', DM, 'flamingo', 104), source('Smith et al., PNAS (2020)', EA),
], **OUT)
a = A('S49')
GR, FU, EV = a('A few scientists', -0.1), a("It's a fun idea", -0.1), a('But the evidence', -0.1)
scene('S49', [
    place('lineupwall', on3=[[0, 0], [0.8 / a.sec, 1], [EV, 1], [a('stronger'), 0.2]]), sus('comet', 2, out=ramp(EV, a('stronger')), at=0.02),
    X('lens', 1040, 580, s=90, sort=0, at=GR, until=EV, sfx=[[GR, 'appear', 3]]),
    X('link', 1000, 560, k='volcano', s=1, at=EV + 0.02, sfx=[[EV + 0.02, 'reveal', 4]]), small('Much Stronger', 1000, 800, a('much, much'), 64, 'lemon'),
    ch('ollie', 420, G, 320, [[0, 'amazed'], [FU, 'happy'], [EV, 'neutral']], pose=[[0, 'armsUp'], [GR, 'chin'], [FU, 'wave'], [EV, 'point']], entrance='none', **SLEUTH),
    head('Suspect 3: a Comet!', a('Suspect number', -0.1), size=92, until=GR - 0.005), head('Strange Little Grains', GR, 'paper', 88, until=FU - 0.005), head('A Fun Idea, But...', FU, 'paper', 92, until=EV - 0.005), head('It Was Probably Volcanoes', EV, 'paper', 84),
], **OUT)
a = A('S50')
NO, WI, OPN = a('probably somewhere', -0.1), a('But which ones', -0.1), a('The case is', -0.1)
scene('S50', [
    place('den'), X('map', 1190, 516, w=1208, h=588, cx=-40, cy=50, z=0.95, bright=1, ident='map', at=0.02, blobs=[dict(lon=x, lat=y, rx=9, ry=6, at=NO, c='tangerine') for x, y in ((-150, 60), (-20, 65), (-120, 40))]),
    *[X('stamp', x, 520, s='?', r=r, at=WI + 0.02 * i, sfx=[[WI + 0.02 * i, 'tick', 4]]) for i, (x, r) in enumerate(((800, -6), (1190, 4), (1580, -4)))],
    ch('ollie', 340, G, 330, [[0, 'neutral'], [WI, 'confused'], [OPN, 'excited']], pose=[[0, 'point'], [WI, 'shrug'], [OPN, 'armsUp']], entrance='none', **SLEUTH),
    head('Volcanoes in the North, Probably', a('It was volcanoes', -0.1), 'paper', until=WI - 0.005), head('Which Ones? Nobody Knows!', WI, size=84, until=OPN - 0.005), head('Case Still Open', OPN, 'flamingo', 100),
], **OUT)

# ================================================================ 8. The Second Punch
a = A('S51')
UP, P2 = a('But the Earth', -0.1), a('when the second', -0.1)
scene('S51', [
    place('arena'), X('boxer', 800, 690, down=[[0, 1], [UP, 1], [a('getting up again', 0.3), 0], [a('punch landed', -0.1), 0], [min(1, a('punch landed', 0.6)), 1]], hit=[[a('punch landed', -0.1), 0], [a('punch landed', 0.1), 1], [1, 0]], cold=0.4, ident='boxer', at=0.02, sfx=[[UP, 'rise', 3]]),
    X('glove', 1120, 640, k=[[P2, 0], [a('punch landed', -0.1), 1], [1, 0.6]], at=P2, sfx=[[a('punch landed', -0.1), 'impact', 6]]),
    head('1 Bad Year? Just Sad', a('One bad year', -0.1), 'paper', 88, until=UP - 0.005), head('Earth Was Getting Up Again...', UP, 'paper', 80, until=P2 - 0.005), head('The Second Punch!', P2, 'flamingo', 100),
], **OUT)
a = A('S52')
MO, EVT = a('And maybe one', -0.1), a('Every time', -0.1)
scene('S52', [
    place('arena'), X('warmth', 960, 580, k=[[0, 0.15], [a('Around 540'), 0.4], [a('another giant', 0.8), 0.56], [MO, 0.62], [a('few years after', 0.4), 0.78], [1, 1]], at=0.02, sfx=[[a('another giant'), 'big', 4], [MO, 'big', 3], [EVT, 'glide_down', 3]]),
    small('536', 580, 862, 0.05, 44), small('540', 906, 862, a('Around 540'), 44), small('547?', 1233, 862, MO, 44),
    head('540: Another Giant Eruption', a('Around 540', -0.1), size=80, until=MO - 0.005), head('...and Maybe One More', MO, 'paper', 88, until=EVT - 0.005), head('Knocked Down Again and Again', EVT, 'paper', 80), source('Sigl et al., Nature (2015); idea, not to scale', a('Around 540')),
], **OUT)
a = A('S53')
GU = a('You could grow', -0.1)
scene('S53', [
    place('village', 'house', 'cypress', dim=1, snow=[[0, 0.4], [GU, 0.8], [1, 0.45]]),
    ch('kiki', [[0, 820], [1, 1020]], G, 170, [[0, 'happy'], [GU, 'thinking'], [a('normal summer'), 'sad']], pose=[[0, 'wave'], [GU, None], [a('normal summer'), 'hug']], at=a(0.1), scale=[[0, 1], [GU, 1], [a('normal summer', 0.3), 1.8]], **GIRL),
    *[X('page', x, 430, s=s, c=c, fs=70, z=0.72, at=q, ident='yr' + s, sfx=[[q, 'card', 3]]) for s, x, c, q in (('536', 760, 'red', GU), ('540', 1010, 'grape', GU + 0.12), ('545', 1260, 'cobalt', GU + 0.24), ('550', 1510, 'tangerine', GU + 0.36))],
    head('Imagine Being a Kid in 536', a('Imagine', -0.1), 'paper', 80, until=GU - 0.005), head('Never a Normal Summer!', GU, size=88),
], **OUT)
a = A('S54')
scene('S54', [
    place('village', 'house', 'cypress', dim=1, snow=0.45, dark=[[0, 0], [1, 0.25]]),
    ch('kiki', 1020, G, 170, scale=1.8, expr=[[0, 'sad'], [a('got even'), 'scared']], pose=[[0, 'hug']], entrance='none', **GIRL),
    head('And Then, It Got Even Worse', a('And then', -0.1), 'flamingo', 84, sfx=[[a('got even'), 'fear', 4]]),
], **OUT)

# ================================================================ 9. Then Came the Plague
a = A('S55')
SHP = a('And then it got', -0.1)
scene('S55', [
    place('harbour', 'ship', city=0, dim=0.4, ship=[[0, 1080], [a('on the ships', -0.4), 1080], [1, 1330]], ident='place-egypt', sfx=[[SHP, 'move', 3]]),
    *[X('link', [[0, x], [SHP, x], [min(1, a('on the ships', 0.2)), 960 + 150 * i], [1, 1130 + 170 * i]], [[0, y], [SHP, y], [min(1, a('on the ships', 0.2)), 740], [1, 740]], k='germ', s=0.6, ph=i * 2, at=a('a deadly') + 0.03 * i, ident=f'germ{i}', sfx=[[a('a deadly') + 0.03 * i, 'fear', 3]]) for i, (x, y) in enumerate([(560, 560), (760, 460), (400, 440)])],
    head('541: a Harbour in Egypt', a('In 541', -0.1), 'paper', 88, until=SHP - 0.005), head('Then It Got on the Ships', SHP, size=84), source('Procopius', a('In 541')),
], **OUT)
a = A('S56')
PR, BU = a('And Procopius', -0.1), a('He says', -0.1)
scene('S56', [
    place('harbour', 'ship', city=1, dim=0.6, ship=[[0, 1500], [PR, 1160], [1, 1160]], night=ramp(PR, a('the dead'), 0, 0.85), ident='place-const'),
    ch('reggie', 520, G, 340, [[0, 'happy'], [PR, 'worried'], [BU, 'sad']], pose=[[0, 'point'], [PR, 'wave'], [BU, 'hug']], at=PR, entrance='walk', **PROC), name('Procopius', 520, PR + 0.06),
    X('gate', 1420, 960, at=BU, sfx=[[BU, 'glide_down', 3]]),
    head('Constantinople, 542', a('By the next', -0.1), 'paper', 92, until=PR - 0.005), head('Procopius Was There Again!', PR, 'paper', 80, until=BU - 0.005), head('The City Ran Out of Graves', BU, size=80),
], **OUT)
a = A('S57')
DN, PQ, BD = a('Scientists found', -0.1), a('It was the plague', -0.1), a('The same kind', -0.1)
scene('S57', [
    lab(), X('tooth', 1020, 560, k=ramp(DN, a('its DNA', 0.8)), at=0.03, sfx=[[DN, 'reveal', 3]]), X('link', 1520, 520, k='germ', s=1.15, at=PQ, sfx=[[PQ, 'fear', 4]]), small('Black Death', 1520, 760, BD, 64, 'lemon'),
    ch('stella', 420, G, 330, [[0, 'thinking'], [DN, 'amazed'], [PQ, 'shocked']], pose=[[0, 'chin'], [DN, 'point'], [PQ, 'armsUp']], at=a(0.1)),
    head('We Know What It Was', a('we even know', -0.1), 'paper', 88, until=DN - 0.005), head('DNA in Very Old Teeth', DN, 'paper', 88, until=PQ - 0.005), head('It Was the Plague', PQ, 'flamingo', 100),
], **OUT)
a = A('S58')
SL, HU, HE, NP = a('Slow down', -0.1), a('Hungry people', -0.1), a('So the cold', -0.1), a('But nobody', -0.1)
scene('S58', [
    lab(), X('link', 520, 440, k='volcano', at=a('did the volcanoes'), sfx=[[a('did the volcanoes'), 'tick', 4]]), X('link', 960, 440, k='cold', at=HE, ph=1, ident='lk-cold', sfx=[[HE, 'tick', 4]]), X('link', 1400, 440, k='germ', at=a('cause the plague'), ph=2, sfx=[[a('cause the plague'), 'tick', 4]]),
    X('thread', 960, 540, pts=[[676, 440], [804, 440]], k=ramp(HE, a('may have')), at=HE), small('?', 1180, 470, NP, 130, 'lemon'),
    X('link', 1180, 760, k='hunger', s=0.72, at=HU, ph=3, sfx=[[HU, 'tick', 3]]),
    ch('tess', 520, G, 300, [[0, 'thinking'], [SL, 'angry'], [HU, 'neutral'], [NP, 'proud']], pose=[[0, 'chin'], [SL, 'armsUp'], [HU, 'point'], [NP, 'shrug']], at=a(0.2), **DOC),
    head('Did Volcanoes Cause the Plague?', a('did the volcanoes', -0.1), 'paper', until=SL - 0.005), head('Slow Down!', SL, 'flamingo', 110, until=HU - 0.005), head('Hungry People Get Sick Easily', HU, 'paper', 78, until=NP - 0.005), head('Maybe. Nobody Has Proved It', NP, size=80),
], **OUT)
a = A('S59')
S1, S2, ST = a('Some say', -0.1), a('Others say', -0.1), a('Historians are', -0.1)
scene('S59', [
    lab(), X('people', 590, 560, s=112, n=10, out=ramp(S1, a('around the', 0.3), 0, 0.45), at=0.03, ident='pp1'), X('people', 1390, 560, s=112, n=10, out=ramp(S2, a('far fewer', 0.5), 0, 0.1), at=S2, ident='pp2', sfx=[[S2, 'card', 3]]),
    small('Almost Half?', 590, 850, S1, 64, 'lemon'), small('Far Fewer?', 1390, 850, S2, 64, 'lemon'),
    ch('ollie', 890, 1010, 220, [[ST, 'angry']], pose=[[ST, 'point']], at=ST, **SLEUTH), ch('tess', 1080, 1010, 220, [[ST, 'angry']], pose=[[ST, 'pointL']], at=ST + 0.03, **DOC),
    head('How Many People Died?', a('And how many', -0.1), 'paper', 88, until=ST - 0.005), head('Still Arguing Today!', ST, size=92), source('Mordechai et al., PNAS (2019)', S2),
], **OUT)

# ================================================================ 10. Three Winters in a Row
a = A('S60')
EM = a('whole farms', -0.1)
scene('S60', [
    place('norse', day=0.6, snow=0.3, lit=ramp(EM, a('left empty', 0.2), 1, 0), sfx=[[EM, 'glide_down', 3]]),
    ch('bo', [[0, 700], [EM, 700], [1, 420]], G, 320, [[0, 'neutral'], [EM, 'sad']], pose=[[0, 'point'], [EM, None]], at=a(0.1), **NORTH), ch('kiki', [[0, 480], [EM, 480], [1, 210]], G, 270, [[0, 'neutral'], [EM, 'sad']], at=a(0.2), **GIRL),
    head('The Far North', a('In the far', -0.1), 'paper', 100, until=EM - 0.005), head('Whole Farms Left Empty', EM, size=84),
], **OUT)
a = A('S61')
W3, NS = a('It starts with', -0.1), a('and no summer', -0.1)
WN = [W3 + i * (NS - W3) / 3 for i in range(3)]
scene('S61', [
    place('norse', day=[[0, 0.6], [a('people told', 0.4), 0.05]] , snow=ramp(W3, NS, 0.3, 0.9), aurora=ramp(a('people told'), W3), fire=ramp(a('people told', -0.2), a('a story', 0.3)), sfx=[[a('people told'), 'reveal', 3]]),
    ch('bo', 620, G, 320, [[0, 'neutral'], [a('end of the'), 'scared']], pose=[[0, 'wave'], [a('end of the'), 'armsUp'], [W3, 'point']], entrance='none', **NORTH), ch('kiki', 1300, G, 270, [[0, 'happy'], [a('end of the'), 'shocked'], [NS, 'scared']], pose=[[0, None], [a('end of the'), 'hug']], entrance='none', **GIRL),
    *[X('page', x, 420, s='Winter', fs=66, c='cobalt', z=0.8, ident=f'wn{i}', at=q, sfx=[[q, 'card', 3]]) for i, (x, q) in enumerate(zip((660, 960, 1260), WN))],
    head('A Story About the End', a('people told', -0.1), 'paper', 88, until=W3 - 0.005), head('3 Winters in a Row...', W3, 'paper', 92, until=NS - 0.005), head('...and No Summer!', NS, size=96), source('Norse myth: Fimbulwinter', W3),
], **OUT)
a = A('S62')
SM, SU_, GB = a('Some researchers', -0.1), a("We can't be", -0.1), a('But it gives', -0.1)
scene('S62', [
    place('norse', day=0.05, snow=[[0, 0.9], [0.25, 0.5]], aurora=1, fire=1),
    ch('bo', 620, G, 320, [[0, 'thinking']], pose=[[0, 'chin'], [SU_, 'shrug']], entrance='none', **NORTH), ch('kiki', 1300, G, 270, [[0, 'confused'], [GB, 'scared']], pose=[[0, None], [GB, 'hug']], entrance='none', **GIRL),
    ch('ollie', 960 - 760, G, 310, [[0, 'thinking'], [SU_, 'confused'], [GB, 'scared']], pose=[[0, 'chin'], [SU_, 'shrug'], [GB, 'hug']], at=a(0.1), **SLEUTH),
    head('A Memory of 536?', a('Is that', -0.1), 'paper', 96, until=SU_ - 0.005), head("We Can't Be Sure...", SU_, 'paper', 92, until=GB - 0.005), head('...but: Goosebumps!', GB, size=96, sfx=[[GB, 'zap', 3]]),
], **OUT)
a = A('S63')
HY, SV, TD = a('About a hundred', -0.1), a('Smoke from', -0.1), a('People were making', -0.1)
scene('S63', [
    place('harbour', '-', city=1, dim=ramp(0, HY, 0.6, 0), ident='place-market'),
    X('furnace', 700, 930, k=ramp(SV, TD), s=1, at=SV, sfx=[[SV, 'rumble', 3]]), X('stall', 1330, 960, at=TD, sfx=[[TD, 'appear', 3]]), X('coin', 1040, 560, flip=ramp(TD, a('making coins', 0.6)), mult=ramp(TD, a('trading'), 1, 6), at=TD, sfx=[[TD, 'tick', 5]]),
    ch('bo', 380, G, 320, [[0, 'happy'], [SV, 'proud']], pose=[[0, 'armsUp'], [SV, 'point']], at=a(0.1), **CASS), ch('kiki', 1640, G, 280, [[TD, 'excited']], pose=[[TD, 'wave']], at=TD, entrance='walk'),
    head("People Didn't Give Up!", a("people didn't", -0.1), size=92, until=HY - 0.005), head('100 Years Later...', HY, 'paper', 92, until=SV - 0.005), head('Smoke From Silver Mines!', SV, 'paper', 84, until=TD - 0.005), head('Coins and Trade Again', TD, size=88), source('Loveluck et al. (2018)', SV),
], **OUT)

# ================================================================ 11. Could It Happen Again?
a = A('S64')
AL, TA = a('It already did', -0.1), a('In 1815', -0.1)
scene('S64', [
    place('erupt', lib='x010_', day=0.8, k=[[0, 0], [AL, 0.05], [a('Tambora'), 0.6], [1, 1]], sfx=[[a('erupted'), 'big', 4]]),
    ch('ollie', 400, G, 320, [[0, 'thinking'], [AL, 'shocked'], [TA, 'scared']], pose=[[0, 'chin'], [AL, 'armsUp'], [TA, 'hug']], at=a(0.1)),
    head('Could It Happen Again?', a('could it', -0.1), 'paper', 88, until=AL - 0.005), head('It Already Did!', AL, size=100, until=TA - 0.005), head('1815: Tambora, Indonesia', TA, 'paper', 84),
], **OUT)
a = A('S65')
JU, HF = a('In America', -0.1), a('Around the world', -0.1)
scene('S65', [
    place('farm', lib='x010_', frost=ramp(JU, a('in July', 0.2)), wilt=ramp(HF, min(1, a('harvests failed', 0.3))), sfx=[[JU, 'stretch', 3]]), X('page', 1380, 480, s='July', c='red', z=1.1, at=JU, sfx=[[JU, 'card', 3]]),
    ch('kiki', 760, G, 310, [[0, 'happy'], [JU, 'shocked'], [HF, 'sad']], pose=[[0, 'reach'], [JU, 'armsUp'], [HF, 'hug']], at=a(0.1), **GIRL),
    head('1816: No Summer', a('And 1816', -0.1), 'paper', 100, until=JU - 0.005), head('Frost in July!', JU, size=100, until=HF - 0.005), head('Harvests Failed Everywhere', HF, 'paper', 82),
], **OUT)
a = A('S66')
CH, RO = a('Scientists say', -0.1), a("That's one roll", -0.1)
scene('S66', [
    place('home', 'window', 'lamp', lib='x009_', wx=330), X('die', 1080, 620, roll=[[RO, 0], [min(1, a('of a dice', 0.5)), 1]], at=RO - 0.02, sfx=[[RO, 'tick', 5]]),
    *[dict(t='circle', x=760 + i * 150, y=420, r=48, fill='tangerine' if i == 3 else 'paper', at=a('about one in six', -0.2) + 0.015 * i, sfx=[[a('about one in six', -0.2) + 0.015 * i, 'tick', 3]]) for i in range(6)],
    ch('ollie', 480, G, 330, [[0, 'thinking'], [CH, 'worried'], [RO, 'shocked']], pose=[[0, 'chin'], [CH, 'point'], [RO, 'armsUp']], at=a(0.1)),
    head('And the Next One?', a('And the next', -0.1), 'paper', 96, until=CH - 0.005), head('About 1 in 6 in 100 Years', CH, 'paper', 82, until=RO - 0.005), head("That's 1 Roll of a Dice!", RO, size=88), badge(1290, 190, at=CH + 0.05), source('Newhall, Self & Robock (2018)', CH),
], **OUT)
a = A('S67')
SEE, KN, FD, RD = a("We'd see it", -0.1), a("We'd know", -0.1), a('And we can', -0.1), a('We just have', -0.1)
scene('S67', [
    place('watch', lib='x010_', until=min(1, FD + 1.7 / a.sec)), place('harbour', '-', city=1, dim=0, at=FD, ident='place-port'),
    X('cargo', [[FD, 1700], [1, 900]], 760, at=FD + 0.02, enter='fade', sfx=[[FD, 'move', 3]]), X('cargo', [[FD, 2300], [1, 1450]], 830, at=FD + 0.02, enter='fade', ident='cargo2'),
    ch('stella', 480, G, 330, [[0, 'happy'], [SEE, 'thinking'], [KN, 'proud'], [RD, 'excited']], pose=[[0, 'wave'], [SEE, 'point'], [KN, 'hips'], [RD, 'armsUp']], at=a(0.1)),
    head("We're Not in 536 Anymore", a("But we're", -0.1), 'paper', 84, until=SEE - 0.005), head("We'd See It Coming", SEE, 'paper', 92, until=FD - 0.005), head('And Share Our Food', FD, 'paper', 92, until=RD - 0.005), head('We Just Have to Be Ready!', RD, size=84),
], **OUT)

# ================================================================ 12. The Case So Far
a = A('S68')
C1, C2, C3, VO, NA = a('The witnesses', -0.1), a('The trees felt', -0.1), a('And the ice', -0.1), a('It was volcanoes', -0.1), a('But their names', -0.1)
scene('S68', [
    place('den'), pin('letter', 'Letters', 800, 250, C1, sfx=[[C1, 'card', 3]]), pin('tree', 'Trees', 1190, 250, C2, ph=2, sfx=[[C2, 'card', 4]]), pin('ice', 'Ice', 1580, 250, C3, ph=4, sfx=[[C3, 'card', 3]]), pin('volcano', 'Volcanoes', 1010, 530, VO, ph=1, s=0.95, sfx=[[VO, 'card', 4]]), pin('q', 'Names?', 1370, 530, NA, ph=3, s=0.95, sfx=[[NA, 'reveal', 3]]),
    X('thread', 960, 540, pts=[[800, 265], [1010, 545], [1190, 265], [1370, 545], [1580, 265]], k=ramp(VO, NA), at=VO),
    ch('ollie', 340, G, 330, [[0, 'proud'], [VO, 'excited'], [NA, 'thinking']], pose=[[0, 'wave'], [C1, 'point'], [VO, 'armsUp'], [NA, 'shrug']], at=a(0.05), **SLEUTH),
    head("Let's Close the File", a("let's close", -0.1), 'paper', 92, until=C1 - 0.005), head('A Pale Sun', C1, 'paper', 100, until=C2 - 0.005), head('Cold Trees', C2, 'paper', 100, until=C3 - 0.005), head('A Fingerprint in the Ice', C3, 'paper', 84, until=VO - 0.005), head('It Was Volcanoes!', VO, size=100, until=NA - 0.005), head('Their Names? Still a Secret!', NA, 'flamingo', 80),
], **OUT)
end_screen('S69', who=('ollie', 'kiki'), videos='mysteries like', first=[(None, 'What Would\nYou Do?'), ('Tell us', 'Tell Us\nin the Comments!')])
end_sky()

# ---------------------------------------------------------------- write
settle(('S18', 'veil'), ('S49', 'on2'))
finish_places()
merge_captions([  # two captions that would each be gone too fast become one
    ('S02', 'The Sun Looks', 'Pale, and', 'The Sun Is Pale and Blue'), ('S08', 'Meet Reggie', 'Procopius, a', 'Reggie Plays Procopius'), ('S09', 'Like the Moon', '...for a', 'Like the Moon, All Year!'),
    ('S17', "No, It", 'Still Day', 'No! Still Day and Night'), ('S23', 'But Not', 'It Needs', 'Wheat Needs a Warm Summer'), ('S23', 'A Little Less', 'It Stays', 'Less Sun: It Stays Green'),
    ('S25', 'The Harvest', 'The Last', 'The Harvest Failed!'), ('S43', 'We Know', 'A Volcano', 'The Weapon: a Volcano!'), ('S47', 'Even Stranger', '3 Different', '3 Kinds of Glass?!'),
])
fit_captions()
finish_checked(expect=[f'S{i:02d}' for i in range(1, 70)])
