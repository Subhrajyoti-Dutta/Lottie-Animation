"""Writes scenes.json for video 010 (the Yellowstone supervolcano). Times are fractions of each scene.

Run: python3 videos/010-yellowstone-supervolcano/make_scenes.py
Every action is timed to the narrator's word with a('phrase') (from narration/timing.json, so a re-recorded narration
re-times everything). Every scene happens in a drawn place (places.tsx). No scene shows a real person.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
import scenekit as sk
from channel import end_screen, finish_checked
from captions import fit_captions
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
def wear(k, at_='head', **kw): return dict(t='x010_wear', k=k, at=at_, **kw)
HEAD = {'stella': (0, -6), 'bo': (0, 6), 'reggie': (0, 0), 'ollie': (0, 10), 'kiki': (0, -6), 'tess': (0, -10)}
def hat(who, k, dx=0, dy=0, **kw):
    hx, hy = HEAD[who]; return wear(k, 'head', dx=hx + dx, dy=hy + dy, **kw)
TOUR = dict(hat=False, wear=[hat('kiki', 'sunhat'), wear('cam', 'body', dy=16)])          # Kiki on holiday
RANGER = dict(hat=False, wear=[hat('reggie', 'ranger')])                                     # Reggie, the park ranger
SCI = dict(hat=False, wear=[hat('bo', 'hardhat')])                                           # Bo, the volcano scientist
DOC = dict(wear=[wear('steth', 'body')])                                                     # Tess listens to the ground

# ---------------------------------------------------------------- helpers
OUT = dict(floor=False)     # every place brings its own ground
G = 960                     # where the cast stands
TOP = 338                   # the ground line of the cut-open earth


def X(name, x, y, **k): return dict(t='x010_' + name, x=x, y=y, enter=k.pop('enter', 'fade'), **k)
def place(name, *items, **k):
    """A full-frame place; items: the furniture to draw (none given = the place's usual furniture, '-' = none)."""
    if items: k['items'] = [i for i in items if i != '-']
    lib = k.pop('lib', 'x010_'); return dict(t=lib + name, x=960, y=540, ident=k.pop('ident', 'place-' + name), enter='iris', **k)
def home(*items, **k): return place('home', *(items or ('window', 'lamp')), lib='x009_', **dict(dict(wx=330), **k))
def lab(*items, **k): return place('lab', *(items or ('-',)), lib='x008_', **k)
def small(s, x, y, at=0, size=46, color='paper', **k): return tx(s, x, y, size, color, at=at, **k)
def head(s, at=0, color='lemon', size=76, y=120, **k):
    """Heading, kept clear of the chapter label on the left."""
    return tx(s, k.pop('x', 980), y, min(size, int(980 / (0.53 * max(map(len, s.split('\n')))))), color, at=at, **k)
def ramp(p, q, v0=0, v1=1): return [[p, v0], [q, v1]]
def source(s, at, **k): return dict(cap(s, at=at), **k)

# ================================================================ 1. The Thing Under Her Feet
a = A('S01')
PH = a('taking a photo', -0.1)
scene('S01', [
    place('park'),
    ch('kiki', [[0, 260], [a('She'), 330], [PH, 620], [1, 640]], G, 340, [[0, 'happy'], [PH, 'excited'], [a('And the pool'), 'amazed']], pose=[[0, 'wave'], [a("She's in"), None], [PH, 'reach'], [a('And the pool'), 'armsUp']], entrance='none', **TOUR),
    dict(t='circle', x=690, y=780, r=[[a('a photo', 0.1), 20], [a('a photo', 0.5), 210]], fill='paper', opacity=[[a('a photo', 0.1), 0.9], [a('a photo', 0.55), 0]], at=a('a photo', 0.1), until=a('a photo', 0.6), nokey=True, sfx=[[a('a photo', 0.1), 'tick', 4]]),
    head('Kiki Is on Holiday!', a('Kiki is', -0.1), 'paper', 92, until=a("She's in", -0.1)), head('Yellowstone, America', a("She's in"), 'paper', 84, until=a('And the pool', -0.1)), head('And the Pool Is Steaming', a('And the pool'), size=80),
], **OUT)
a = A('S02')
SP, BR = a("there's a giant", -0.1), a('And it breathes', -0.1)
scene('S02', [
    place('under', show=ramp(SP, a('giant sponge', 0.5)), swell=[[0, 0], [BR, 0], [a('breathes', 0.5), 1.6], [1, 0.2]]),
    ch('kiki', 400, 306, 150, [[0, 'happy'], [a('what'), 'confused'], [SP, 'shocked'], [BR, 'scared']], pose=[[0, None], [SP, 'armsUp'], [BR, 'hug']], entrance='none', **TOUR),
    head("Look What's Under Her Feet...", a('But look', -0.1), 'paper', until=SP - 0.005), head('A Giant Sponge of Hot Rock', SP, 'paper', until=BR - 0.005), head('And It Breathes!', BR, size=100, sfx=[[BR, 'big', 3]]),
], **OUT)
a = A('S03')
BU = a('to bury a whole', -0.1); TW = a('As deep as', -0.1)
scene('S03', [
    place('erupt', day=0.7, k=ramp(a('really woke up', -0.4), a('threw out')), umb=ramp(a('threw out'), a('rock and ash', 0.8)), until=BU + 0.12), lab(at=BU),
    X('state', 620, 580, k='ct', s=1.7, color='paper', f=ramp(BU + 0.03, a('American state', 0.6)), at=BU + 0.02, sfx=[[BU, 'rumble', 3]]),
    X('tower', 1420, 960, n=20, h=600, w=240, aw=330, k=ramp(TW - 0.02, a('As deep as', 0.7)), ash=ramp(a('a twenty'), min(1, a('building', 0.4))), at=TW - 0.02, sfx=[[TW, 'rise', 3]]),
    head('The Last Time It Really Woke Up', a('The last time', -0.1), 'paper', until=BU - 0.005), head('It Could Bury a Whole State!', BU, 'paper', until=TW - 0.005), head('As Deep as 20 Storeys!', TW, size=88), small('Connecticut', 620, 850, BU + 0.03, 52),
], **OUT)
a = A('S04')
P1, P2, P3 = a('The animals', -0.1), a('The ground is', -0.1), a("It's overdue", -0.1)
scene('S04', [
    home(),
    ch('ollie', 480, G, 330, [[0, 'happy'], [a('the internet'), 'confused'], [P1, 'shocked'], [P2, 'scared'], [P3, 'scared']], pose=[[0, 'reach'], [P1, 'armsUp'], [P2, 'hug'], [P3, 'armsUp']], at=a(0.1)),
    X('post', 1260, 330, k='paw', s2='The Animals Are Leaving!', c='tangerine', s=120, r=-3, at=P1, sfx=[[P1, 'appear', 3]]), X('post', 1330, 570, k='hill', s2='The Ground Is Swelling!', c='grape', s=120, r=2, ph=2, at=P2, sfx=[[P2, 'jump', 3]]), X('post', 1240, 810, k='clock', s2="It's Overdue!", c='flamingo', s=120, r=-2, ph=4, at=P3, sfx=[[P3, 'fear', 3]]),
    head('Every Year or Two...', a('every year', -0.1), 'paper', 88),
], **OUT)
a = A('S05')
EN = a('would it be', -0.1); FO = a("Let's find", -0.1)
scene('S05', [
    place('park', 'pool', 'walk', 'pines', 'sun'),
    *[ch(w, x, G, 310, [[0, 'worried'], [EN, 'scared'], [FO, 'excited']], pose=[[0, p], [EN, 'hug'], [FO, 'armsUp']], at=0.02 + 0.03 * i, **k) for i, (w, x, p, k) in enumerate([('ollie', 330, 'shrug', {}), ('kiki', 640, 'chin', TOUR), ('reggie', 1560, 'reach', RANGER)])],
    head('Is It Really About to Blow?', a('is Yellowstone', -0.1), 'paper', 80, until=EN - 0.005), head('Would It Be the End of Us?', EN, 'flamingo', 80, until=FO - 0.005), head("Let's Find Out!", FO, size=100),
], **OUT)

# ================================================================ 2. The Volcano You Can't See
a = A('S06')
NO = a("There's no mountain", -0.1)
scene('S06', [
    place('park', 'pines', 'walk', 'sun'),
    X('helens', 1180, 560, s=120, at=a('climb this', -0.4), until=min(1, NO + 0.03), sfx=[[a('climb this', -0.4), 'rise', 3]]), dict(t='strike', x=1180, y=540, s=420, at=NO, until=a('and no smoking', -0.1), sfx=[[NO, 'impact', 3]]),
    ch('kiki', 480, G, 340, [[0, 'happy'], [a("You can't"), 'confused'], [NO, 'amazed']], pose=[[0, None], [a("You can't"), 'point'], [NO, 'shrug']], entrance='none', **TOUR),
    head("Surprise: You Can't Climb It!", a("You can't", -0.1), 'paper', 80, until=NO - 0.005), head('No Mountain, No Smoking Top', NO, 'paper', 80),
], **OUT)
a = A('S07')
CR, ML = a('so wide that', -0.1), a('Millions of', -0.1)
scene('S07', [
    place('bowl', ring=ramp(a("there's a hole", -0.1), a('A huge', 0.6)), car=ramp(CR, min(1, a('Millions', 0.4)))),
    head('A Huge, Old Bowl', a("there's a hole", -0.1), 'paper', 96, until=CR - 0.005), head('About an Hour to Drive Across!', CR, 'paper', 80, until=ML - 0.005, sfx=[[CR, 'move', 3]]), head('Most Visitors Never Notice', ML, 'paper', 80), source('US National Park Service', CR, color='ink'),
], **OUT)
a = A('S08')
EM, FA, CK = a('A volcano empties', -0.1), a('the ground above', -0.1), a("It's less like", -0.1)
scene('S08', [
    place('sinks', erupt=[[0, 0], [EM, 0.05], [a('so fast'), 1], [a('falls in', 0.1), 1], [CK + 0.1, 0.4]], drain=ramp(EM, FA), fall=ramp(FA, a('falls in', 0.7)), sfx=[[EM, 'big', 3], [FA, 'glide_down', 4]], until=CK + 0.12),
    home('lamp', 'window', at=CK), X('cake', 1100, 640, s=165, k=ramp(a('sinks', -0.3), min(1, a('middle', 0.3))), at=CK + 0.03, sfx=[[a('sinks', -0.2), 'glide_down', 4]]), ch('ollie', 420, G, 320, [[CK, 'happy'], [a('sinks', -0.2), 'shocked']], pose=[[CK, 'reach'], [a('sinks', -0.2), 'armsUp']], at=min(0.97, CK + 0.11)),
    head('How Do You Get a Hole?', a('How do you', -0.1), 'paper', 84, until=EM - 0.005), head('It Empties Itself...', EM, 'paper', 88, until=FA - 0.005), head('...and the Ground Falls In!', FA, 'paper', 84, until=CK - 0.005), head('Like a Cake That Sinks!', CK, size=88),
], **OUT)
a = A('S09')
HS = a("there's a hot spot", -0.1); HM = a('And it hardly', -0.1)
scene('S09', [
    place('under', show=0),
    dict(t='x010_rise', x=960, y=540, k=ramp(HS, a('rising from', 0.8)), still=ramp(HM, a('hardly moves', 0.5)), at=HS, enter='fade', sfx=[[HS, 'rumble', 3]]),
    ch('bo', 400, 306, 150, [[0, 'thinking'], [HS, 'amazed'], [HM, 'happy']], pose=[[0, 'chin'], [HS, 'armsUp'], [HM, 'point']], at=a(0.1), **SCI),
    head('Why Is There a Volcano Here?', a('But why', -0.1), 'paper', 76, until=HS - 0.005), head('Deep Below: a Hot Spot', HS, size=84, until=HM - 0.005), head('It Hardly Moves', HM, 'paper', 92),
], **OUT)
a = A('S10')
CA = a('So the hot spot', -0.1); MVE = a('America slides', -0.1)
scene('S10', [
    place('candle', slide=[[0, 0.08], [MVE, 0.1], [CA, 0.3], [1, 0.85]], sfx=[[MVE, 'stretch', 3]]),
    ch('kiki', 320, G, 300, [[0, 'happy'], [a('fingernails'), 'amazed'], [CA, 'confused'], [a('keeps pulling'), 'excited']], pose=[[0, 'point'], [a('fingernails', -0.4), 'reach'], [CA, None], [a('someone', -0.2), 'reach']], at=a(0.1)),
    head('The Ground Above It Moves!', a('But the ground', -0.1), 'paper', 80, until=MVE - 0.005), head('As Fast as Fingernails Grow', MVE, 'paper', 80, until=CA - 0.005), head('Like a Candle Under Paper', CA, size=84),
], **OUT)
a = A('S11')
ID, TD = a('A long line', -0.1), a('Yellowstone is just', -0.1)
scene('S11', [
    place('candle', slide=[[0, 0.85], [1, 0.97]], land=ramp(a('And you can', 0.2), ID)),
    ch('kiki', 320, G, 300, [[0, 'happy'], [ID, 'amazed'], [TD, 'happy']], pose=[[0, None], [ID, 'point'], [TD, 'wave']], entrance='none'),
    small('Idaho', 560, 380, ID, 64, 'paper'), small('Yellowstone', 1180, 380, TD, 64, 'lemon'),
    head('You Can Still See the Marks!', a('And you can', -0.1), 'paper', 80, until=ID - 0.005), head('A Long Line of Old Volcanoes', ID, 'paper', 80, until=TD - 0.005), head('Today, It Burns Here', TD, size=88), source('US Geological Survey', ID),
], **OUT)

# ================================================================ 3. Three Giant Eruptions
a = A('S12')
M1 = a('And the first', -0.1)
scene('S12', [
    place('erupt', day=0.75, k=0),
    X('blast', 480, 560, r=[300][0], k=[[a('three giant', -0.1), 0], [a('three giant', 0.4), 0.72], [M1, 0.72], [M1 + 0.06, 1]], at=a('three giant', -0.1), c=None, sfx=[[a('three giant', -0.1), 'big', 3], [M1, 'impact', 4]], ident='b1'),
    X('blast', 1000, 600, r=106, k=ramp(a('three giant', 0.2), a('three giant', 0.7)), at=a('three giant', 0.2), ident='b2', sfx=[[a('three giant', 0.2), 'jump', 3]]), X('blast', 1500, 580, r=196, k=ramp(a('three giant', 0.5), a('three giant', 1.0)), at=a('three giant', 0.5), ident='b3', sfx=[[a('three giant', 0.5), 'rumble', 3]]),
    *[small(s, x, 960, a('three giant', 0.1 + 0.3 * i), 46) for i, (s, x) in enumerate([('2 Million Years Ago', 480), ('1.3 Million', 1000), ('630,000', 1500)])],
    head('3 Giant Eruptions', a('three giant', -0.1), 'paper', 92, until=M1 - 0.005), head('The First Was a Monster!', M1, size=88), source('USGS: rounded ages', a('In the last', 0.2)),
], **OUT)
a = A('S13')
BL, TB = a('it blew', -0.1), a('It was a terrible', -0.1)
scene('S13', [
    place('air2', 'sun', lib='x009_', day=1, land=0.55, kind='fields', v=0, m=0, n=3),
    X('helens', 1060, 700, s=130, k=ramp(BL, a('whole mountain', 0.6)), at=a('meet Mount', -0.3), sfx=[[BL, 'big', 5]]),
    ch('bo', 330, G, 310, [[0, 'happy'], [BL, 'shocked'], [TB, 'sad']], pose=[[0, 'pointL'], [a('meet Mount'), 'point'], [BL, 'armsUp'], [TB, 'hug']], at=a(0.1), **SCI),
    head('Meet Mount Saint Helens', a('meet Mount', -0.1), 'paper', 84, until=BL - 0.005), head('1980: a Whole Side Gone!', BL, 'paper', 84, until=TB - 0.005), head('57 People Died', TB, 'paper', 84),
], **OUT)
a = A('S14')
B2 = a("Yellowstone's first", -0.1)
scene('S14', [
    lab(),
    X('box', [[0, 960], [B2, 960], [B2 + 0.05, 210]], [[0, 540], [B2, 540], [B2 + 0.05, 788]], s=190, scale=[[0, 1], [B2, 1], [B2 + 0.05, 0.063]], at=0.03, morphKey='box', until=B2 + 0.08, sfx=[[0.03, 'appear', 3]]),
    X('boxes', 960, 560, k=ramp(B2 + 0.04, a('two thousand', 1.0)), at=B2 + 0.04, sfx=[[B2, 'rise', 4]]),
    ch('bo', 330, G, 260, [[0, 'happy'], [B2, 'amazed'], [a('two thousand'), 'shocked']], pose=[[0, 'point'], [B2, 'armsUp']], entrance='none', until=B2 - 0.01, **SCI),
    head('Mount Saint Helens = 1 Box', a('let that blast', -0.1), 'paper', 80, until=B2 - 0.005), head('Yellowstone = 2,000 Boxes!', B2, size=84), badge(1560, 210, at=a('about two', 0.3)),
], morph=True, **OUT)
a = A('S15')
T3, BW = a('And the third', -0.1), a('made the bowl', -0.1)
scene('S15', [
    place('erupt', day=0.75, k=0, until=BW + 0.1), place('bowl', at=BW, ring=ramp(BW + 0.03, a('drive through')), car=ramp(BW, 1, 0.1, 0.6)),
    X('blast', 960, 480, r=112, k=ramp(0.02, a('The second', 0.6)), at=0.02, until=T3, ident='b2', sfx=[[0.02, 'jump', 3]]), X('blast', 960, 480, r=230, k=ramp(T3, a('And the third', 0.7)), at=T3, until=BW - 0.01, ident='b3', sfx=[[T3, 'big', 3]]),
    head('The Second Was Smaller', a('The second', -0.1), 'paper', 84, until=T3 - 0.005), head('About 630,000 Years Ago', T3, 'paper', 84, until=BW - 0.005), head('It Made the Bowl!', BW, size=92),
], **OUT)
a = A('S16')
SU, TW2 = a('Super eruptions', -0.1), a('Yellowstone has had', -0.1)
scene('S16', [
    place('erupt', day=0.75, k=0),
    X('blast', 480, 560, r=280, k=1, c=None, at=a(0.1), ident='b1'), X('blast', 1000, 600, r=100, k=1, at=a(0.3), ident='b2', until=TW2), X('blast', 1500, 580, r=186, k=1, at=a(0.5), ident='b3'),
    *[dict(t='circle', x=x, y=y, r=r, stroke='lemon', w=14, at=TW2 + 0.05 * i, enter='draw', sfx=[[TW2 + 0.05 * i, 'reveal', 3]]) for i, (x, y, r) in enumerate([(480, 560, 306), (1500, 580, 210)])],
    head('Scientists Have a Name...', a('Scientists', -0.1), 'paper', 80, until=SU - 0.005), head('Super Eruptions!', SU, size=110, until=TW2 - 0.005, sfx=[[SU, 'impact', 4]]), head('Yellowstone Has Had 2', TW2, 'paper', 88),
], **OUT)
a = A('S17')
TO, RM = a('a volcano called', -0.1), a('So remember', -0.1)
scene('S17', [
    place('erupt', day=ramp(0, 0.3, 0.75, 0.9), k=0),
    X('blast', 420, 620, r=130, k=1, at=a(0.1), ident='b3'), X('blast', 1220, 560, r=291, k=ramp(TO, a('Toba', 0.8)), at=TO, c='red', sfx=[[TO, 'big', 5]]),
    small("Yellowstone's Last One", 420, 830, a(0.2), 46), small('Toba, Indonesia', 1220, 930, a('Toba'), 60, 'lemon'),
    head("But It Isn't the Champion", a("But it isn't", -0.1), 'paper', 84, until=TO - 0.005), head('About 5 Times Bigger!', a('about five times', -0.1), size=92, until=RM - 0.005), head('Remember Toba!', RM, size=100),
], **OUT)

# ================================================================ 4. What Is Really Down There
a = A('S18')
LK, WR = a('a giant lake', -0.1), a('And that picture', -0.1)
scene('S18', [
    place('under', lava=ramp(LK, a('glowing lava', 0.2)), show=ramp(LK - 0.03, LK + 0.09)),
    ch('ollie', 420, TOP, 160, [[0, 'happy'], [LK, 'scared'], [WR, 'confused']], pose=[[0, 'chin'], [LK, 'armsUp'], [WR, 'shrug']], at=a(0.1)),
    dict(t='strike', x=960, y=800, s=520, at=WR, sfx=[[WR, 'impact', 4]]),
    head('What Does It Look Like Inside?', a('what does it', -0.1), 'paper', 76, until=LK - 0.005), head('A Giant Lake of Lava?', LK, 'paper', 88, until=WR - 0.005), head('Wrong!', WR, 'flamingo', 120),
], **OUT)
a = A('S19')
WV, SL = a('They send waves', -0.1), a('And in melted', -0.1)
scene('S19', [
    place('under', waves=ramp(WV, a('They send waves', 0.7)), show=1, sfx=[[WV, 'glide_down', 4]]),
    ch('tess', 420, TOP, 165, [[0, 'happy'], [WV, 'excited'], [SL, 'thinking']], pose=[[0, 'wave'], [WV, 'point'], [SL, 'chin']], at=a(0.1), **DOC),
    head('Like a Doctor Scans a Body', a('a bit like', -0.3), 'paper', 80, until=WV - 0.005), head('Waves Through the Ground', WV, 'paper', 84, until=SL - 0.005), head('Melted Rock Slows Them Down', SL, size=80),
], **OUT)
a = A('S20')
MS, SG, FI = a("It's mostly solid", -0.1), a("It's like a wet", -0.1), a('Even in the', -0.1)
scene('S20', [
    place('under', show=1, until=SG + 0.1), lab('-', at=SG),
    ch('tess', 420, [[0, TOP], [SG - 0.005, TOP]], 165, [[0, 'thinking'], [MS, 'amazed']], pose=[[0, 'chin'], [MS, 'armsUp']], entrance='none', until=SG, **DOC),
    X('sponge', 760, 600, s=230, at=SG + 0.03, sfx=[[SG, 'jump', 4]]), X('tank', 1500, 610, s=125, v=ramp(FI, a('about a fifth', 0.5), 0, 0.2), at=FI, sfx=[[FI, 'card', 3]]),
    head("It's Mostly Solid!", MS, 'paper', 96, until=SG - 0.005), head('Like a Wet Sponge', SG, 'paper', 92, until=FI - 0.005), head('Only About a Fifth Is Melted', FI, size=80), source('Maguire et al., Science (2022)', FI),
], **OUT)
a = A('S21')
NS = a('So it shows', -0.1)
scene('S21', [
    lab('-'),
    X('tank', 960, 590, s=165, v=0.2, need=ramp(a('a lot more', -0.3), a('a lot more', 0.2)), ny=-10, at=0.03, morphKey='tank', sfx=[[a('a lot more', -0.3), 'reveal', 3]]),
    small('Needed to Erupt', 1510, 575, a('a lot more', -0.2), 56, 'lemon'), small('Yellowstone', 1420, 790, a(0.5), 56, 'paper'),
    ch('tess', 380, G, 320, [[0, 'thinking'], [a('a lot more'), 'happy'], [NS, 'proud']], pose=[[0, 'chin'], [a('a lot more'), 'point'], [NS, 'armsUp']], at=a(0.4), **DOC),
    head('It Needs a Lot More Liquid', a('a volcano usually', -0.1), 'paper', 80, until=NS - 0.005), head('Not Getting Ready!', NS, 'lemon', 96),
], morph=True, **OUT)
a = A('S22')
BM, LS = a('Boom', -0.1), a('And hundreds', -0.1)
scene('S22', [
    place('park', 'pines', day=0.08, ident='place-nightpark'),
    X('truck', [[0, -300], [a('shaking truck'), 640], [BM, 860], [1, 900]], 936, s=2.1, at=0.01, enter='none', sfx=[[a('shaking truck', -0.4), 'move', 3]]), X('shake', 880, 950, r=900, f=0.16, at=BM, sfx=[[BM, 'big', 3], [a('Boom', 0, 1), 'big', 3], [a('Boom', 0, 2), 'big', 3]]),
    X('ears', 960, 1036, n=14, w=1800, at=LS, sfx=[[LS, 'tick', 4]]), ch('bo', 1500, 950, 290, [[0, 'happy'], [BM, 'shocked'], [LS, 'thinking']], pose=[[0, 'wave'], [BM, 'armsUp'], [LS, 'reach']], at=a('through the park', -0.3), **SCI),
    head('A Giant Shaking Truck, at Night', a('a giant shaking', -0.1), 'paper', 76, until=BM - 0.005), head('Boom! Boom! Boom!', BM, size=100, until=LS - 0.005), head('Listening to the Echoes', LS, 'paper', 84),
], **OUT)
a = A('S23')
LI, GS, SB = a('And they found', -0.1), a('and gas is', -0.1), a('One scientist', -0.1)
scene('S23', [
    place('under', lid=ramp(LI, a('the lid', 0.6)), gas=ramp(GS, a('leaking out', 0.3)), swell=[[0, 0], [SB, 0], [a('steady'), 1.4], [a('breathing', 0.4), 0]], sfx=[[LI, 'reveal', 4], [GS, 'glide_up', 3]]),
    ch('bo', 420, TOP, 165, [[0, 'happy'], [LI, 'amazed'], [SB, 'happy']], pose=[[0, None], [LI, 'armsUp'], [GS, 'point'], [SB, 'wave']], entrance='none', **SCI),
    head('They Found the Lid!', LI, 'paper', 92, until=GS - 0.005), head('Gas Slowly Leaks Out', GS, 'paper', 88, until=SB - 0.005), head('"Steady Breathing"', SB, 'lemon', 92), source('Duan et al., Nature (2025)', LI, color='paper'),
], **OUT)
a = A('S24')
AN = a("It's more like", -0.1)
scene('S24', [
    place('under', lid=1, gas=ramp(0, 0.3, 1, 0.6), swell=[[0, 0], [0.25, 1.3], [0.5, 0], [0.75, 1.3], [1, 0]]),
    dict(t='x010_bomb', x=960, y=800, s=190, out=ramp(a('burning fuse', 0.1), a('burning fuse', 0.5)), at=a('a bomb', -0.4), until=AN, enter='fade', sfx=[[a('a bomb', -0.4), 'zap', 3]]),
    X('zzz', 1180, 660, at=AN, sfx=[[AN, 'glide_down', 3]]),
    ch('kiki', 400, 306, 150, [[0, 'worried'], [AN, 'love']], pose=[[0, 'hug'], [AN, 'wave']], at=a(0.1), **TOUR),
    head('Not a Bomb With a Fuse', a('not a bomb', -0.1), 'paper', 84, until=AN - 0.005), head('A Big Animal, Asleep', AN, size=92),
], **OUT)

# ================================================================ 5. Three Myths
a = A('S25')
M1 = a('Yellowstone is overdue', -0.1)
scene('S25', [
    home(),
    ch('ollie', 480, G, 330, [[0, 'confused'], [M1, 'scared']], pose=[[0, 'reach'], [M1, 'armsUp']], at=a(0.05)),
    X('post', 1240, 560, k='clock', s2="It's Overdue!", c='flamingo', s=165, r=-2, at=M1, sfx=[[M1, 'card', 3]]),
    head('Now, the Rumours!', a('Now', -0.1), 'paper', 92, until=a('Myth number', -0.1)), head('Myth 1: "Overdue"', a('Myth number'), size=92),
], **OUT)
a = A('S26')
CL, UP_, ND = a('and they see', -0.1), a("volcanoes don't have", -0.2), a('And three eruptions', -0.1)
scene('S26', [
    home(),
    *[X('blast', x, 420, r=r, k=1, at=a('three big', 0.15 * i), ident=f'm{i}', sfx=[[a('three big', 0.15 * i), ['jump', 'appear', 'tick'][i], 3]]) for i, (x, r) in enumerate([(860, 105), (1240, 52), (1580, 80)])],
    X('clock', 1220, 730, s=115, k=ramp(CL, a("time's up")), stop=ramp(UP_, a("volcanoes don't have", 0.5)), at=CL, sfx=[[CL, 'tick', 4], [UP_, 'impact', 4]]),
    ch('ollie', 420, G, 330, [[0, 'confused'], [a("time's up", -0.1), 'scared'], [UP_, 'amazed'], [ND, 'thinking']], pose=[[0, 'point'], [a("time's up", -0.1), 'armsUp'], [UP_, None], [ND, 'chin']], entrance='none'),
    head("Time's Up?", CL, 'paper', 96, until=UP_ - 0.005), head("Volcanoes Don't Have a Clock", UP_, 'paper', 80, until=ND - 0.005), head('3 Are Far Too Few for a Pattern', ND, size=76),
], **OUT)
a = A('S27')
BT = a('Would you bet', -0.1); D_ = [a('Monday', -0.1), a('Wednesday', -0.1), a('Friday', -0.1)]
scene('S27', [
    home('lamp'),
    X('week', 960, 430, k=[[0, 0], [D_[0], 0], [a('Monday', 0.3), 1], [D_[1], 1], [a('Wednesday', 0.3), 2], [D_[2], 2], [a('Friday', 0.3), 3]], q=ramp(a('on Sunday', -0.3), a('on Sunday', 0.2)), at=0.03, morphKey='week', sfx=[[D_[0], 'zap', 3], [D_[1], 'zap', 3], [D_[2], 'zap', 3], [a('on Sunday', -0.2), 'reveal', 3]]),
    ch('ollie', 420, G, 320, [[0, 'happy'], [D_[0], 'shocked'], [D_[1], 'confused'], [D_[2], 'amazed'], [BT, 'worried']], pose=[[0, None], [D_[0], 'reach'], [BT, 'shrug']], entrance='none'),
    ch('stella', 1500, G, 340, [[0, 'happy'], [BT, 'confused']], pose=[[0, 'wave'], [BT, 'chin']], at=a('Would you bet', -0.4)),
    head('Your Phone Rings...', a('Imagine', -0.1), 'paper', 84, until=BT - 0.005), head('Would You Bet Your House?', BT, size=84),
], morph=True, **OUT)
a = A('S28')
AST = a("it's about the same", -0.1)
scene('S28', [
    place('orbit', haze=0),
    X('asteroid', [[AST, -160], [1, 700]], [[AST, 860], [1, 430]], s=100, at=AST, sfx=[[AST, 'glide_down', 4]]),
    head('A Super Eruption? Tiny Chance!', a('The real chance', -0.1), 'paper', 78, until=AST - 0.005), head('Like a Giant Asteroid Hitting Us', AST, 'paper', 76), source('US Geological Survey', AST),
], **OUT)
a = A('S29')
VD, BT2 = a('In 2014', -0.1), a('But the bison', -0.1)
scene('S29', [
    place('park', 'pines', 'sun'),
    X('sign', 1460, 640, s=150, label='Deeper Into the Park', at=BT2, sfx=[[BT2, 'reveal', 4]]),
    *[X('bison2', [[0, -260 - 330 * i], [min(BT2, a('In 2014', 0.8)), 760 - 330 * i], [BT2, 1060 - 330 * i], [1, 1640 - 300 * i]], 960 + 14 * (i % 2), s=130 - 6 * i, ph=i * 1.3, at=0.0, enter='none', ident=f'bis{i}', **({'sfx': [[VD, 'rumble', 3]]} if not i else {})) for i in range(3)],
    head('Myth 2: "The Animals Are Running!"', a('Myth number', -0.1), size=72, until=VD - 0.005), head('One Video, All Around the World', VD, 'paper', 76, until=BT2 - 0.005), head('They Ran Deeper Into the Park!', BT2, size=80),
], **OUT)
a = A('S30')
FT, SN = a('But the park only', -0.1), a('And in the video', -0.1); JU = a('In July', -0.1)
scene('S30', [
    place('park', 'pines', 'sun', snow=1, ident='place-snowpark'),
    *[X('lion', [[0, -200 - 260 * i], [1, 1380 - 270 * i]], 950 + 16 * (i % 2), s=120, ph=i * 1.1, at=0.0, enter='none', ident=f'lion{i}') for i in range(5)],
    ch('ollie', 1660, G, 300, [[0, 'scared'], [FT, 'confused'], [SN, 'thinking'], [JU, 'shocked']], pose=[[0, 'hug'], [FT, 'shrug'], [SN, 'chin'], [JU, 'armsUp']], at=a(0.1)),
    head('Hundreds of Mountain Lions?', a('hundreds of', -0.1), 'paper', 80, until=FT - 0.005), head('The Park Only Has About 40!', FT, 'paper', 80, until=SN - 0.005), head('Walking Through Snow...', SN, 'paper', 84, until=JU - 0.005), head('...in July!', JU, size=120, sfx=[[JU, 'impact', 4]]),
], **OUT)
a = A('S31')
TR, UPD, ALW = a('And that one is', -0.1), a('But it goes up', -0.1), a('It has always', -0.1)
scene('S31', [
    place('under', swell=[[0, 0], [TR, 0.8], [UPD, 0], [a('it goes up', 0.4), 1.8], [a('it goes down', 0.3), -0.8], [a('goes up again', 0.3), 1.8], [ALW, 0], [a('breathing', 0), 1.6], [1, 0]], sfx=[[a('it goes up'), 'glide_up', 3], [a('it goes down'), 'glide_down', 3]]),
    dict(t='x010_arrow', x=1500, y=300, dir=[[0, 0], [UPD, 0], [a('it goes up', 0.4), 1], [a('it goes down', 0.3), -1], [a('goes up again', 0.3), 1], [ALW, 0.4], [1, 0.4]], at=UPD, enter='fade'),
    ch('reggie', 400, [[0, 306], [UPD, 306], [a('it goes up', 0.4), 284], [a('it goes down', 0.3), 318], [a('goes up again', 0.3), 284], [1, 306]], 150, [[0, 'happy'], [TR, 'amazed'], [ALW, 'happy']], pose=[[0, 'shrug'], [TR, 'armsUp'], [ALW, 'wave']], at=a(0.05), **RANGER),
    head('Myth 3: "The Ground Is Swelling!"', a('Myth number', -0.1), size=72, until=TR - 0.005), head('That One Is True!', TR, 'paper', 92, until=UPD - 0.005), head('Up, Down, and Up Again', UPD, 'paper', 88, until=ALW - 0.005), head("It's Just Breathing", ALW, 'lemon', 92),
], **OUT)
a = A('S32')
TT, NM = a('There are around', -0.1), a("That's completely", -0.1)
scene('S32', [
    place('watch', sfx=[[TT, 'tick', 3]]),
    ch('bo', 420, G, 320, [[0, 'happy'], [TT, 'thinking'], [NM, 'proud']], pose=[[0, 'wave'], [TT, 'point'], [NM, 'armsUp']], at=a(0.05), **SCI),
    head('And the Earthquakes?', a('And the earth', -0.1), 'paper', 88, until=TT - 0.005), head('About 2,000 in a Normal Year', TT, 'paper', 80, until=NM - 0.005), head('Completely Normal Here!', NM, 'lemon', 88),
], **OUT)

# ================================================================ 6. What If It Woke Up?
a = A('S33')
PL, WK = a("But let's play", -0.1), a('Yellowstone wakes up', -0.2)
scene('S33', [
    place('erupt', day=0.95, k=ramp(WK, 1, 0, 0.6), sfx=[[WK, 'rumble', 4]], cx=1180),
    *[small(s, 520, y, a(p, -0.1), 56, 'paper', until=PL) for s, y, p in [('Not Overdue', 300, "it's not overdue"), ('Animals: Fine', 400, 'The animals'), ('Just Breathing', 500, 'And the ground')]],
    ch('kiki', 400, G, 330, [[0, 'happy'], [PL, 'excited'], [WK, 'shocked']], pose=[[0, 'wave'], [PL, 'armsUp'], [WK, 'hug']], at=a(0.1), **TOUR),
    head("But Let's Play the Game!", PL, 'paper', 84, until=WK - 0.005), head('What If It Wakes Up?', WK, size=92),
], **OUT)
a = A('S34')
QK, IN, LV = a('There would be strong', -0.1), a('And hundreds', -0.1), a('So people would', -0.1)
scene('S34', [
    place('park', 'pines', 'walk', 'sun', swell=ramp(a('the ground would'), a('for weeks', 0.5)), until=IN + 0.12), place('watch', at=IN),
    X('shake', 1240, 860, r=700, f=0.2, at=QK, until=IN, sfx=[[QK, 'rumble', 4]]),
    ch('reggie', 480, G, 320, [[0, 'neutral'], [QK, 'worried'], [IN, 'thinking'], [LV, 'proud']], pose=[[0, 'wave'], [QK, 'point'], [IN, 'reach'], [LV, 'armsUp']], at=a(0.1), **RANGER),
    head("It Wouldn't Be a Surprise", a("it wouldn't be", -0.1), 'paper', 80, until=QK - 0.005), head('Strong Earthquakes, Moving Ground', QK, 'paper', 72, until=IN - 0.005), head('Hundreds of Instruments Watching', IN, 'paper', 74, until=LV - 0.005), head('Time to Leave!', LV, 'lemon', 100),
], **OUT)
a = A('S35')
LA, SO = a('In the old ash', -0.1), a('So there were', -0.1)
scene('S35', [
    lab('-'),
    X('layers', 1160, 560, w=760, n=6, at=LA, sfx=[[LA, 'stretch', 3]]),
    ch('bo', 420, G, 320, [[0, 'happy'], [LA, 'thinking'], [SO, 'amazed']], pose=[[0, 'shrug'], [LA, 'point'], [SO, 'armsUp']], at=a(0.1), **SCI),
    head('Maybe Not One Big Bang', a('it might not', -0.1), 'paper', 84, until=LA - 0.005), head('Signs of Rain, Snow and Hail', LA, 'paper', 80, until=SO - 0.005), head('So There Were Breaks!', SO, size=92),
], **OUT)
a = A('S36')
B1, B2, B3, B4 = a('A blast', -0.1), a('Then a break', -0.1), a('Then another', -0.1), a('And then, maybe', -0.1)
scene('S36', [
    place('erupt', cx=700, day=[[0, 0.7], [B2, 0.7], [a('or months'), 0.95], [B3, 0.7], [B4, 0.7], [1, 1]], k=[[0, 0], [B1, 0.05], [a('A blast', 0.7), 1], [B2 + 0.03, 1], [a('of weeks', 0.6), 0.03], [B3, 0.03], [a('another blast', 0.6), 1], [B4, 1], [a('a break of many', 0.6), 0], [1, 0]], sfx=[[B1, 'big', 5], [B3, 'big', 5]]),
    head('A Blast!', B1, 'paper', 100, until=B2 - 0.005), head('Then Weeks or Months of Quiet', B2, 'paper', 80, until=B3 - 0.005), head('Another Blast!', B3, 'paper', 100, until=B4 - 0.005), head('Then Maybe Many Quiet Years', B4, 'paper', 80),
], **OUT)
a = A('S37')
TS, LF = a('and more like', -0.1), a('Or even', -0.1)
scene('S37', [
    place('erupt', day=ramp(0, TS, 1, 0.7), k=[[0, 0], [TS, 0.9], [1, 0.8]], wind=ramp(TS, 1), rain=ramp(TS, a('terrible season', 0.4)), cx=700),
    ch('stella', 330, G, 330, [[0, 'worried'], [TS, 'scared'], [LF, 'sad']], pose=[[0, 'shrug'], [TS, 'hug'], [LF, None]], at=a(0.1)),
    head('Less Like One Explosion...', a('less like', -0.1), 'paper', 84, until=TS - 0.005), head('...More Like a Terrible Season', TS, 'paper', 80, until=LF - 0.005), head('Or a Terrible Lifetime', LF, size=88),
], **OUT)

# ================================================================ 7. The Ash
a = A('S38')
CLD, RC, FS = a("It's a cloud", -0.1), a('So it races', -0.1), a('faster than a car', -0.1)
scene('S38', [
    place('erupt', day=0.75, k=ramp(CLD, a('ash and rock')), flow=ramp(RC, a('in the city', 0.3)), cx=560, sfx=[[CLD, 'big', 3], [RC, 'rumble', 5]]),
    dict(t='x009_ico', k='carsmall', x=[[FS, 1300], [1, 2150]], y=930, s=170, color='aqua', at=FS, enter='fade', sfx=[[FS, 'fast', 4]]),
    head("The Deadliest Part Isn't the Lava", a('the deadliest part', -0.1), 'paper', 72, until=CLD - 0.005), head('Hot Gas, Ash and Rock', CLD, 'paper', 88, until=RC - 0.005), head('Faster Than a Car in the City!', RC, size=80), source('US Geological Survey', FS),
], **OUT)
a = A('S39')
WN, CS, AS_ = a("That's why", -0.1), a('But this part', -0.1), a('The big story', -0.1)
scene('S39', [
    lab('-'),
    X('usmap', 960, 580, s=1.02, zone=ramp(0.03, a('would survive')), ash=ramp(AS_, 1, 0, 0.55), at=0.03, morphKey='usmap', ident='us', sfx=[[a('that zone', -0.2), 'fear', 3], [AS_, 'rise', 3]]),
    head('Nobody Inside Would Survive', a('Nobody', -0.1), 'paper', 80, until=WN - 0.005), head("That's Why the Warning Matters", WN, 'paper', 76, until=CS - 0.005), head('But This Stays Close to the Park', CS, 'paper', 74, until=AS_ - 0.005), head('The Big Story Is the Ash', AS_, size=88),
], morph=True, **OUT)
a = A('S40')
SU, UMB = a('But a super', -0.1), a('The cloud opens', -0.1)
scene('S40', [
    place('erupt', day=0.8, k=ramp(0, a('the wind blows', 0.4), 0.3, 1), wind=[[0, 0], [a('the wind blows', -0.1), 0], [a('one long fan'), 0.9], [SU, 0.9], [a('its own wind'), 0]], umb=ramp(UMB, a('giant umbrella', 0.3)), cx=960, sfx=[[a('the wind blows'), 'fast', 3], [UMB, 'stretch', 5]]),
    ch('bo', 300, G, 300, [[0, 'happy'], [SU, 'amazed'], [UMB, 'shocked']], pose=[[0, 'point'], [SU, None], [UMB, 'armsUp']], at=a(0.1), **SCI),
    head('Normally: One Long Fan', a('Normally', -0.1), 'paper', 84, until=SU - 0.005), head('It Makes Its Own Wind!', SU, 'paper', 88, until=UMB - 0.005), head('Like a Giant Umbrella!', UMB, size=92),
], **OUT)
a = A('S41')
TG = a('And it looks', -0.1)
scene('S41', [
    lab('-'),
    X('usmap', 960, 580, s=1.02, ash=ramp(TG, a('in the middle')), at=0.03, morphKey='usmap', ident='us', sfx=[[TG, 'reveal', 5]]),
    head('Where Would the Ash Fall?', a('let a computer', -0.1), 'paper', 84, until=TG - 0.005), head('It Looks Like a Target!', TG, size=92), source('Mastin et al. (2014), computer model', TG),
], morph=True, **OUT)
a = A('S42')
PK, SE, NY = a('Close to the park', -0.1), a('In Seattle', -0.1), a('And in New York', -0.1)
scene('S42', [
    lab('-'),
    X('usmap', 960, 580, s=1.02, ash=1, pins=[[0, []], [SE, ['seattle']], [NY, ['seattle', 'newyork']]], at=0.0, ident='us', sfx=[[SE, 'appear', 4], [NY, 'tick', 4]]),
    small('More Than a Metre', 700, 500, PK, 50, 'lemon'), small('Seattle', 450, 300, SE, 50), small('New York', 1530, 370, NY, 50),
    head('Near the Park: Over a Metre Deep', PK, 'paper', 74, until=SE - 0.005), head('Seattle: a Few Centimetres', SE, 'paper', 80, until=NY - 0.005), head('New York: a Layer of Dust', NY, 'paper', 80),
], **OUT)
a = A('S43')
NSF, GLS, WET = a('But volcanic ash', -0.1), a("It's made of", -0.1), a('And when it gets wet', -0.1)
scene('S43', [
    place('town', lib='x008_'), X('ashfall', 960, 540, k=[[0, 0.2], [1, 0.6]], at=0.02),
    X('grit', 1260, 560, s=150, at=GLS, sfx=[[GLS, 'reveal', 4]]),
    ch('ollie', 480, G, 330, [[0, 'happy'], [NSF, 'confused'], [GLS, 'shocked'], [WET, 'tired']], pose=[[0, 'shrug'], [NSF, None], [GLS, 'point'], [WET, 'hug']], at=a(0.1)),
    head("Doesn't Sound So Bad?", a("that doesn't", -0.1), 'paper', 84, until=NSF - 0.005), head("But It Isn't Soft!", NSF, 'paper', 92, until=GLS - 0.005), head('Tiny Pieces of Rock and Glass', GLS, size=80, until=WET - 0.005), head('Wet Ash Gets Really Heavy', WET, 'paper', 80),
], **OUT)
a = A('S44')
RF, PW, RD, AP = a('It can break', -0.1), a('It can cut', -0.1), a('And it can close', -0.1), a('and airports', -0.1)
scene('S44', [
    place('town', lib='x008_'), X('ashfall', 960, 540, k=[[0, 0.6], [1, 0.8]], at=0.0),
    *[X('hit', x, 580, k=k, s=104, on=ramp(q + 0.03, min(1, q + 0.03 + 0.7 / a.sec)), at=q, sfx=[[q, sf, 4]]) for x, k, q, sf in [(330, 'roof', RF, 'impact'), (750, 'power', PW, 'zap'), (1170, 'road', RD, 'step'), (1590, 'plane', AP, 'glide_down')]],
    head('It Can Break Roofs', RF, 'paper', 92, until=PW - 0.005), head('It Can Cut the Power', PW, 'paper', 92, until=RD - 0.005), head('It Can Close Roads and Airports', RD, 'paper', 76), source('USGS Volcanic Ash Impacts', RD),
], **OUT)
a = A('S45')
GB = a('Under a grey', -0.1)
scene('S45', [
    place('farm', ash=ramp(GB, min(1, a('blanket', 0.8)))),
    ch('reggie', 1000, G, 320, [[0, 'happy'], [GB, 'shocked'], [a('maybe for years'), 'sad']], pose=[[0, 'wave'], [GB, 'armsUp'], [a('maybe for years'), 'hug']], at=a(0.1)),
    head("America's Most Important Farms", a('are some of', -0.1), 'paper', 78, until=GB - 0.005), head('Under a Grey Blanket', GB, 'paper', 92),
], **OUT)

# ================================================================ 8. The Cold Years
a = A('S46')
HZ, TH, CD = a('gas from the volcano', -0.1), a('It throws', -0.1), a('And the whole world', -0.1)
scene('S46', [
    place('orbit', volcano=ramp(0, a('gas from'), 0, 1), haze=ramp(HZ, a('bright haze', 0.4)), cold=ramp(CD, 1), sfx=[[HZ, 'glide_up', 4], [TH, 'zap', 3]]),
    head('The Disaster Leaves America', a('the disaster', -0.1), 'paper', 80, until=HZ - 0.005), head('A Thin, Bright Haze', HZ, 'paper', 88, until=TH - 0.005), head('Sunlight Bounces Back', TH, 'paper', 88, until=CD - 0.005), head('The Whole World Gets Colder!', CD, 'lemon', 80),
], **OUT)
a = A('S47')
PN, TI, ST = a('a volcano called', -0.1), a('It was tiny', -0.1), a('And still', -0.1)
scene('S47', [
    place('erupt', day=0.95, k=ramp(PN, a('erupted in', 0.4), 0, 0.75), cx=1200, until=ST + 0.12, sfx=[[PN, 'big', 3]]), place('orbit', at=ST, haze=ramp(ST, a('cooled down')), cold=ramp(ST, 1, 0, 0.5)),
    ch('stella', 420, G, 330, [[0, 'happy'], [PN, 'shocked'], [TI, 'amazed']], pose=[[0, 'wave'], [PN, 'armsUp'], [TI, 'reach']], at=a(0.1), until=ST),
    head('1991: Pinatubo, the Philippines', PN, 'paper', 76, until=TI - 0.005), head('Tiny, Next to Yellowstone!', TI, 'paper', 84, until=ST - 0.005), head('Still, the Whole World Cooled', ST, 'lemon', 80), source('USGS', TI),
], **OUT)
a = A('S48')
TB, NY_, FJ, HV = a('Tambora', -0.1), a('The next year', -0.1), a('There was frost', -0.1), a('And harvests', -0.1)
scene('S48', [
    place('erupt', day=0.8, k=ramp(TB, a('Indonesia', 0.4), 0.05, 1), cx=1200, until=NY_ + 0.12, sfx=[[TB, 'big', 4]]), place('farm', at=NY_, frost=ramp(a('without a summer'), a('frost in June', 0.3)), wilt=ramp(HV, a('harvests failed', 0.8))),
    ch('stella', 1000, G, 330, [[0, 'worried'], [NY_, 'confused'], [FJ, 'shocked'], [HV, 'sad']], pose=[[0, 'chin'], [NY_, 'shrug'], [FJ, 'hug'], [HV, None]], entrance='none'),
    head('1815: Tambora, Indonesia', a('And in 1815', -0.1), 'paper', 84, until=NY_ - 0.005), head('The Year Without a Summer!', NY_, size=84, until=FJ - 0.005), head('Frost in June', FJ, 'lemon', 100, until=HV - 0.005), head('Failed Harvests, America to China', HV, 'paper', 74),
], **OUT)
a = A('S49')
NB, OD = a('Honestly', -0.1), a('Some old', -0.1)
scene('S49', [
    place('orbit', haze=ramp(OD, a('terribly cold')), cold=ramp(OD, 1)),
    ch('tess', 560, 940, 300, [[0, 'thinking'], [NB, 'confused'], [OD, 'worried']], pose=[[0, 'chin'], [NB, 'shrug'], [OD, 'hug']], at=a(0.1), motion='float', entrance='float'),
    head('What Would Yellowstone Do?', a('what would', -0.1), 'paper', 80, until=NB - 0.005), head('Nobody Knows for Sure', NB, size=88, until=OD - 0.005), head('Old Studies: Terribly Cold', OD, 'paper', 80),
], **OUT)
a = A('S50')
SK_, BD, MY = a('the tiny drops', -0.1), a('And big drops', -0.1), a('So maybe', -0.1)
scene('S50', [
    place('air2', '-', lib='x009_', day=1, v=40, m=0.3, n=6),
    X('drops', 960, 560, k=ramp(SK_, a('stick together', 0.7)), at=a(0.4), sfx=[[SK_, 'move', 3], [BD, 'reveal', 4]]),
    ch('tess', 220, 950, 270, [[0, 'thinking'], [SK_, 'amazed'], [BD, 'happy']], pose=[[0, 'chin'], [SK_, 'point'], [BD, 'armsUp']], at=a(0.2), motion='float', entrance='float'),
    head('A New Study, From 2024', a('But a new one', -0.1), 'paper', 84, until=SK_ - 0.005), head('Tiny Drops Stick Together', SK_, 'paper', 84, until=BD - 0.005), head('Big Drops Let the Sun Through!', BD, size=80, until=MY - 0.005), head('Maybe 2 or 3 Times Worse', MY, 'paper', 84), source('McGraw et al. (2024)', SK_), badge(1560, 210, at=MY),
], **OUT)
a = A('S51')
FH, EX, RH, HY = a('There would be failed', -0.1), a('expensive food', -0.1), a('and real hunger', -0.1), a('For the whole world', -0.1)
scene('S51', [
    place('town', lib='x008_'),
    X('bread', 1180, 560, s=160, k=ramp(EX, a('real hunger')), at=FH, sfx=[[FH, 'appear', 3], [EX, 'rise', 4]]),
    ch('bo', 420, G, 320, [[0, 'worried'], [EX, 'shocked'], [RH, 'sad']], pose=[[0, None], [EX, 'armsUp'], [RH, 'hug']], at=a(0.1)), ch('stella', 720, G, 330, [[0, 'worried'], [EX, 'scared'], [RH, 'sad']], pose=[[0, 'chin'], [EX, 'point'], [RH, 'hug']], at=a(0.3)),
    head("That's Still Really Bad", a("And that's", -0.1), 'paper', 84, until=FH - 0.005), head('Failed Harvests, Expensive Food', FH, 'paper', 76, until=RH - 0.005), head('Real Hunger', RH, 'flamingo', 100, until=HY - 0.005), head('Some Very Hard Years', HY, 'paper', 88),
], **OUT)

# ================================================================ 9. Is It the End of Us?
a = A('S52')
RT, WO = a('Remember Toba', -0.1), a('that it almost', -0.1)
CR5 = [('ollie', 300), ('stella', 630), ('bo', 960), ('tess', 1290), ('reggie', 1620)]
scene('S52', [
    place('savanna', lib='x008_'),
    X('blast', 960, 430, r=170, k=ramp(RT, a('Remember Toba', 0.6)), c='red', at=RT, until=WO, ident='toba', sfx=[[RT, 'big', 4]]),
    *[ch(w, x, G, 300, [[0, 'happy'], [RT, 'scared'], [WO, 'worried']], pose=[[0, 'wave'], [RT, 'armsUp'], [WO, 'hug']], at=0.02 + 0.02 * i, opacity=1 if i == 2 else [[0, 1], [WO, 1], [min(1, a('wiped out', 0.3)), 0.25]]) for i, (w, x) in enumerate(CR5)],
    head('But Would It Be the End of Us?', a('But would', -0.1), 'paper', 78, until=RT - 0.005), head('Remember Toba!', RT, size=100, until=a('For years', -0.1)), head('Did It Almost Wipe Us Out?', a('For years'), 'paper', 80),
], **OUT)
a = A('S53')
GL, OC = a('And they found', -0.1), a('From a volcano', -0.1)
scene('S53', [
    place('shore', glass=ramp(GL, a('pieces of glass', 0.6)), sfx=[[GL, 'reveal', 4]]),
    ch('bo', 1000, 404, 170, [[0, 'happy'], [GL, 'amazed'], [OC, 'excited']], pose=[[0, 'reach'], [GL, 'armsUp'], [OC, 'pointL']], at=a(0.1), **SCI),
    head('South Africa, Beside the Sea', a('in South Africa', -0.1), 'paper', 80, until=GL - 0.005), head('Tiny Glass From Toba!', GL, size=88, until=OC - 0.005), head('From Across an Ocean!', OC, 'paper', 88), source('Smith et al., Nature (2018)', GL, color='ink'),
], **OUT)
a = A('S54')
BE, IN_, AB = a('Below it', -0.1), a('Inside it', -0.1), a('And above it', -0.1)
scene('S54', [
    place('shore', glass=1, tools=[[0, 0], [BE, 0.02], [min(IN_, a('Below it', 0.5)), 0.47], [IN_, 0.48], [min(AB, a('Inside it', 0.5)), 0.8], [AB, 0.81], [min(1, a('above it', 0.6)), 1]], sfx=[[BE, 'tick', 5], [IN_, 'appear', 4], [AB, 'reveal', 4]]),
    ch('bo', 1000, 404, 170, [[0, 'thinking'], [BE, 'amazed'], [AB, 'excited']], pose=[[0, 'chin'], [BE, 'point'], [AB, 'armsUp']], entrance='none', **SCI),
    head('And Stone Tools!', a('there were stone', -0.1), 'paper', 92, until=BE - 0.005), head('Below It', BE, 'paper', 100, until=IN_ - 0.005), head('Inside It', IN_, 'paper', 100, until=AB - 0.005), head('And Above It!', AB, size=108),
], **OUT)
a = A('S55')
KG, NT = a('They kept going', -0.1), a('They even invented', -0.1)
scene('S55', [
    place('savanna', lib='x008_'),
    *[ch(w, x, G, 300, [[0, 'happy'], [KG, 'excited'], [NT, 'proud']], pose=[[0, 'wave'], [KG, 'armsUp'], [NT, 'reach' if i % 2 else 'point']], at=0.02 + 0.02 * i) for i, (w, x) in enumerate(CR5)],
    *[X('tool', x, 470 + 40 * (i % 2), s=150, r=20 * i, at=a('new tools', -0.6 + 0.2 * i), sfx=[[a('new tools', -0.6 + 0.2 * i), ['tick', 'appear', 'reveal'][i], 3]]) for i, x in enumerate([630, 960, 1290])],
    head("They Didn't Die Out", a("the people there", -0.1), 'paper', 88, until=KG - 0.005), head('They Kept Going!', KG, size=100, until=NT - 0.005), head('They Even Invented New Tools', NT, 'paper', 80),
], **OUT)
a = A('S56')
LD, AM, WD, HU = a('For the land', -0.1), a('For America', -0.1), a('For the world', -0.1), a('But the end', -0.1)
scene('S56', [
    place('erupt', day=0.8, k=ramp(0, LD, 0.3, 1), umb=ramp(LD, AM), until=WD + 0.1), place('orbit', at=WD, haze=0.8, cold=0.6, until=HU + 0.1), place('park', at=HU),
    *[ch(w, x, G, 310, [[0, 'excited']], pose='armsUp', at=HU + 0.08 + 0.02 * i, **k) for i, (w, x, k) in enumerate([('ollie', 330, {}), ('kiki', 640, TOUR), ('reggie', 1560, RANGER)])],
    head('So, How Bad?', a('how bad', -0.1), 'paper', 100, until=LD - 0.005), head('The Park: a Catastrophe', LD, 'flamingo', 84, until=AM - 0.005), head('America: Years of Disaster', AM, 'paper', 80, until=WD - 0.005), head('The World: Very Hard Years', WD, 'paper', 80, until=HU - 0.005), head('The End of Humanity? No!', HU, size=88, sfx=[[HU, 'reveal', 5]]),
], **OUT)

# ================================================================ 10. What Is Really Coming
a = A('S57')
SM = a('Smaller things', -0.1)
scene('S57', [
    place('park', 'geyser', 'walk', 'pines', 'sun', gx=1240),
    ch('reggie', 520, G, 330, [[0, 'happy'], [SM, 'excited']], pose=[[0, 'wave'], [a('really expect'), 'chin'], [SM, 'point']], at=a(0.05), **RANGER),
    head('So What Should You Expect?', a('what should', -0.1), 'paper', 80, until=SM - 0.005), head('Smaller Things, More Often!', SM, size=82),
], **OUT)
a = A('S58')
LV_, LT = a('And most of them', -0.1), a('The last one', -0.1)
scene('S58', [
    place('park', 'pines', 'sun', ident='place-plateau'),
    X('crawl', -20, 1000, w=1250, k=[[0, 0], [LV_, 0.1], [1, 1]], at=0.02, sfx=[[LV_, 'stretch', 4]]),
    ch('kiki', [[0, 1300], [LV_, 1300], [1, 1660]], G, 330, [[0, 'happy'], [LV_, 'amazed'], [a('just crawls'), 'happy'], [LT, 'happy']], pose=[[0, 'wave'], [LV_, 'armsUp'], [a('just crawls'), 'shrug'], [LT, 'wave']], at=a(0.1), **TOUR),
    head('Dozens of Smaller Eruptions', a('there have been', -0.1), 'paper', 80, until=LV_ - 0.005), head('Slow, Thick Lava That Crawls', LV_, 'paper', 80, until=LT - 0.005), head('The Last: 70,000 Years Ago', LT, size=80), source('US Geological Survey', a(0.3), until=LV_),
], **OUT)
a = A('S59')
QU, SL, LK_, NMQ = a('In 1959', -0.1), a('The side of a mountain', -0.1), a('And that made', -0.1), a('They call it', -0.1)
scene('S59', [
    place('valley', day=[[0, 0.1], [LK_, 0.1], [a("It's still there"), 1]], quake=[[0, 0], [QU, 0], [a('a strong one'), 1], [SL, 1], [a('blocked a river'), 0]], slide=ramp(SL, a('blocked a river')), lake=ramp(LK_, a('brand new lake', 0.6)), sfx=[[QU, 'rumble', 5], [SL, 'glide_down', 5], [LK_, 'glide_up', 3]]),
    head('1959: a Strong Earthquake', QU, 'paper', 84, until=SL - 0.005), head('A Mountainside Slid Down', SL, 'paper', 84, until=LK_ - 0.005), head('A Brand New Lake!', LK_, size=96, until=NMQ - 0.005), head('Quake Lake', NMQ, 'paper', 110),
], **OUT)
a = A('S60')
STM, EXP, HI, OKK = a('Steam', -0.1), a('suddenly exploded', -0.1), a('Rocks and hot', -0.1), a('And luckily', -0.1)
scene('S60', [
    place('park', 'pool', 'walk', 'pines', 'sun', burst=ramp(EXP, min(1, a('building', 0.6))), sfx=[[EXP, 'impact', 5], [HI, 'rumble', 4]]),
    X('tower', 1720, 930, n=30, h=640, w=170, k=ramp(HI, a('thirty storey')), at=HI, sfx=[[a('higher than', 0), 'rise', 3]]),
    *[ch(w, [[0, x], [EXP, x], [min(1, a('suddenly exploded', 1.2)), x - d]], G, 310, [[0, 'happy'], [STM, 'confused'], [EXP, 'shocked'], [HI, 'scared'], [OKK, 'happy']], pose=[[0, 'wave'], [STM, None], [EXP, 'armsUp'], [OKK, 'wave']], at=0.03 + 0.02 * i, **k) for i, (w, x, d, k) in enumerate([('ollie', 420, 160, {}), ('kiki', 760, 160, TOUR)])],
    head('The Closest Danger? Steam!', a('And the closest', -0.1), 'paper', 80, until=a('In July 2024', -0.1)), head('July 2024: Boom!', a('In July 2024'), size=92, until=HI - 0.005), head('Higher Than 30 Storeys!', HI, 'paper', 84, until=OKK - 0.005), head('Luckily, Nobody Was Hurt', OKK, 'lemon', 84), source('USGS, Biscuit Basin', a('In July 2024')),
], **OUT)
a = A('S61')
HWT, BO_ = a('Hot water gets', -0.1), a('Boom', -0.1)
scene('S61', [
    place('kitchen', lib='x008_', ident='place-potkitchen'),
    X('pot', 1060, 770, s=125, heat=ramp(HWT, a('And then, suddenly')), pop=ramp(BO_, min(1, a('Boom', 1.3))), at=a('a pot', -0.3), sfx=[[a('a pot', -0.3), 'appear', 3], [BO_, 'big', 5]]),
    ch('ollie', 400, G, 320, [[0, 'happy'], [HWT, 'worried'], [BO_, 'shocked'], [a('Small ones'), 'amazed']], pose=[[0, 'point'], [HWT, 'hug'], [BO_, 'armsUp'], [a('Small ones'), 'shrug']], at=a(0.05)),
    head('A Pot With a Tight Lid', a('It works like', -0.1), 'paper', 88, until=HWT - 0.005), head('Hot Water Gets Trapped...', HWT, 'paper', 84, until=BO_ - 0.005), head('Boom!', BO_, size=130, until=a('Small ones', -0.1)), head('Small Ones Happen Every Year', a('Small ones'), 'paper', 80),
], **OUT)
a = A('S62')
SY = a('Stay on', -0.1)
scene('S62', [
    place('park'),
    ch('reggie', 400, G, 330, [[0, 'happy'], [a('really boring'), 'tired'], [SY, 'excited']], pose=[[0, 'wave'], [a('really boring'), 'shrug'], [SY, 'point']], at=a(0.05), **RANGER), ch('kiki', 740, G, 320, [[0, 'confused'], [SY, 'proud']], pose=[[0, None], [SY, 'armsUp']], at=a(0.2), **TOUR),
    head('The Best Advice Is Boring', a('the best advice', -0.1), 'paper', 84, until=SY - 0.005), head('Stay on the Boardwalk!', SY, size=96),
], **OUT)

# ================================================================ 11. Can We Switch It Off?
a = A('S63')
DR, HT, EL = a('Drill deep', -0.1), a('and take the heat', -0.1), a('You could even', -0.1)
scene('S63', [
    place('under', 'pines', 'sun', cool=[[0, 0], [HT, 0], [1, 0.35]]),
    *[X('well', x, 332, d=300, k=ramp(DR + 0.01 * i, a('deep holes', 0.7)), flow=ramp(a('pump in'), a('cold water', 0.3)), at=DR - 0.02, sfx=[[DR, 'stretch', 4]] if not i else None) for i, x in enumerate([780, 1140])],
    ch('bo', 420, TOP, 170, [[0, 'thinking'], [DR, 'excited'], [EL, 'proud']], pose=[[0, 'chin'], [DR, 'point'], [EL, 'armsUp']], at=a(0.1), **SCI),
    dict(t='x009_ico', k='bulb', x=1430, y=480, s=170, enter='fade', at=EL, sfx=[[EL, 'reveal', 4]]),
    head('Can We Just Cool It Down?', a('can we just', -0.1), 'paper', 84, until=DR - 0.005), head('Drill, and Pump In Cold Water', DR, 'paper', 80, until=EL - 0.005), head('You Could Make Electricity!', EL, size=82), source('Brian Wilcox, NASA JPL', a('A NASA')),
], **OUT)
a = A('S64')
TH_, WRG = a('It would take', -0.1), a('And if you drill', -0.1)
scene('S64', [
    place('under', 'pines', 'sun', cool=[[0, 0.35], [WRG, 0.35], [a('start the very'), 0]], swell=[[0, 0], [WRG, 0], [1, 1.8]], gas=ramp(a('start the very', -0.2), 1)),
    *[X('well', x, 332, d=300, k=1, flow=[[0, 1], [WRG, 1], [WRG + 0.04, 0]], at=0.0, ident=f'w{i}') for i, x in enumerate([780, 1140])],
    dict(t='clock', x=1560, y=520, r=130, speed=9, color='lemon', at=TH_, until=WRG, sfx=[[TH_, 'tick', 4]]), X('shake', 960, 480, r=620, f=0.3, c='flamingo', at=a('you might start', -0.1), sfx=[[a('you might start'), 'fear', 5]]),
    ch('bo', 420, TOP, 170, [[0, 'worried'], [WRG, 'scared']], pose=[[0, 'shrug'], [WRG, 'armsUp']], entrance='none', **SCI),
    head("But There's a Catch", a("there's a catch", -0.1), 'paper', 88, until=TH_ - 0.005), head('Thousands of Years!', TH_, size=96, until=WRG - 0.005), head('You Might Wake It Up!', WRG, 'lemon', 92),
], **OUT)
a = A('S65')
WT = a('We watch it', -0.1)
scene('S65', [
    place('watch', on=ramp(0.02, WT)),
    ch('bo', 420, G, 320, [[0, 'happy'], [WT, 'proud']], pose=[[0, 'shrug'], [WT, 'point']], at=a(0.05), **SCI), ch('tess', 760, G, 320, [[0, 'happy'], [WT, 'excited']], pose=[[0, None], [WT, 'armsUp']], at=a(0.3)),
    head('The Smartest Thing...', a('we do the', -0.1), 'paper', 88, until=WT - 0.005), head('We Watch It, Every Day!', WT, size=92),
], **OUT)

# ================================================================ 12. Asleep, and Breathing
a = A('S66')
NN, OV, SO_, BR = a('No!', -0.1), a("It isn't overdue", -0.1), a("It's mostly solid", -0.1), a("And it's slowly", -0.1)
scene('S66', [
    place('under', lid=1, gas=ramp(BR, a('breathing out', 0.3), 0.3, 1), swell=[[0, 0], [BR, 0], [a('breathing'), 1.6], [1, 0]]), X('zzz', 1180, 660, at=OV),
    ch('kiki', 400, 306, 150, [[0, 'worried'], [NN, 'happy'], [BR, 'love']], pose=[[0, 'hug'], [NN, 'armsUp'], [SO_, None], [BR, 'wave']], at=a(0.05), **TOUR),
    head('Is It About to Blow?', a('is Yellowstone', -0.1), 'paper', 88, until=NN - 0.005), head("No! It Isn't Overdue", NN, size=96, until=SO_ - 0.005), head('Mostly Solid', SO_, 'paper', 100, until=BR - 0.005), head('Slowly Breathing Out', BR, 'lemon', 92),
], **OUT)
a = A('S67')
SEE, LIV = a('But we would', -0.1), a('And people have', -0.1)
scene('S67', [
    place('erupt', day=0.85, k=ramp(0, SEE, 0.1, 0.8), until=SEE + 0.12), place('watch', at=SEE, until=LIV + 0.12), place('savanna', lib='x008_', at=LIV),
    ch('stella', 480, G, 330, [[0, 'worried'], [SEE, 'thinking'], [LIV, 'proud']], pose=[[0, 'hug'], [SEE, 'point'], [LIV, 'armsUp']], at=a(0.1)), ch('ollie', 900, G, 310, [[LIV, 'proud']], pose='armsUp', at=LIV + 0.1), ch('bo', 1300, G, 310, [[LIV, 'proud']], pose='armsUp', at=LIV + 0.12),
    head('It Would Be Awful', a('it would be awful', -0.1), 'paper', 96, until=SEE - 0.005), head('But We Would See It Coming', SEE, 'paper', 82, until=LIV - 0.005), head('We Lived Through a Bigger One!', LIV, size=78),
], **OUT)
a = A('S68')
BW_, OF, KS = a("It's the boiling", -0.1), a('one step off', -0.1), a('Kiki, stay', -0.1)
scene('S68', [
    place('park'),
    ch('kiki', [[0, 560], [BW_, 700], [OF, 820], [KS, 860], [min(1, a('Kiki, stay', 0.7)), 660], [1, 660]], G, 320, [[0, 'happy'], [OF, 'excited'], [KS, 'shocked'], [a('the path'), 'proud']], pose=[[0, None], [BW_, 'reach'], [KS, 'armsUp'], [a('the path'), 'wave']], at=a(0.05), **TOUR),
    ch('reggie', 330, G, 330, [[0, 'happy'], [OF, 'worried'], [KS, 'shocked'], [a('the path'), 'happy']], pose=[[0, 'wave'], [OF, None], [KS, 'reach']], at=a(0.2), **RANGER),
    head('The Real Danger Today?', a('So the most', -0.1), 'paper', 84, until=BW_ - 0.005), head('The Boiling Water!', BW_, 'flamingo', 100, until=KS - 0.005), head('Kiki, Stay on the Path!', KS, size=92),
], **OUT)
end_screen('S69', who=('kiki', 'reggie'))
for e in sk.S[-1]['els']:                             # the hats of the walk come off smoothly, no party hats pop on
    if e['t'] == 'char': e['hat'] = False
end_sky()

# ---------------------------------------------------------------- write
settle(('S19', 'lava'), ('S20', 'waves'))
finish_places()
for prev, cur in zip(sk.S, sk.S[1:]):                    # the clouds under an opening circle go on from where they were
    o, q = cur['els'][0], next((e for e in reversed(prev['els']) if e and e['t'] == 'x009_air2'), None)
    if q: q['sec'] = round(sk.secs(prev['id']), 2)
    if q and o['t'] == 'x009_air2' and o.get('until'): o.update(o0=round(q.get('v', 300) * sk.secs(prev['id']) * q.get('m', 1)), t0=round(sk.secs(prev['id']), 2))
fit_captions()
finish_checked(expect=[f'S{i:02d}' for i in range(1, 70)])
