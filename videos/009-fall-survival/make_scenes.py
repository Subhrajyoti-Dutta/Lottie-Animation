"""Writes scenes.json for video 009 (surviving the worst fall, dying from a tiny one). Times are fractions of each scene.

Run: python3 videos/009-fall-survival/make_scenes.py
Every action is timed to the narrator's word with a('phrase') (from narration/timing.json, so a re-recorded narration
re-times everything). Every scene happens in a drawn place (places.tsx). The cast plays the survivors, with name tags.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
import scenekit as sk
from channel import end_screen, finish_checked
from captions import fit_captions, merge_captions
from places import finish_places, end_sky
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
def wear(k, at_='head', **kw): return dict(t='x009_wear', k=k, at=at_, **kw)
HEAD = {'stella': (0, -6), 'bo': (0, 6), 'reggie': (0, 0), 'ollie': (0, 10), 'kiki': (0, -6), 'tess': (0, -10)}
EYES = {'stella': (0, 62), 'bo': (0, 62), 'reggie': (0, 52), 'ollie': (0, 60), 'kiki': (0, 58), 'tess': (0, 72)}
def hat(who, k, dx=0, dy=0, **kw):
    hx, hy = HEAD[who]; return wear(k, 'head', dx=hx + dx, dy=hy + dy, **kw)
def specs(who, **kw):
    dx, dy = EYES[who]; return wear('glasses', 'head', dx=dx, dy=dy, scale=0.9, **kw)
VESNA = dict(hat=False, wear=[hat('stella', 'flightcap', scale=0.8, dy=-2)])
NICK = dict(hat=False, wear=[hat('bo', 'aviator')])
ALAN = dict(hat=False, wear=[hat('reggie', 'softcap')])
JULI = dict(wear=[specs('kiki')])
GRANDPA = dict(wear=[hat('ollie', 'beanie'), specs('ollie'), wear('cane', 'body', dx=86, dy=20, behind=False)])
DOC = lambda who: dict(wear=[wear('stetho', 'body', dx=0, dy=0)] if who != 'stella' else [wear('stetho', 'body', dx=0, dy=0)])

# ---------------------------------------------------------------- helpers
OUT = dict(floor=False)     # every place brings its own ground
G = 960                     # where the cast stands


def X(name, x, y, **k): return dict(t='x009_' + name, x=x, y=y, enter=k.pop('enter', 'fade'), **k)
def place(name, *items, **k):
    """A full-frame place; items: the furniture to draw (none given = the place's usual furniture, '-' = none)."""
    if items: k['items'] = [i for i in items if i != '-']
    lib = k.pop('lib', 'x009_'); return dict(t=lib + name, x=960, y=540, ident=k.pop('ident', 'place-' + name), enter='iris', **k)
def sky(a, *items, **k): return place('air2', *items, sec=round(a.sec, 2), **k)
def small(s, x, y, at=0, size=46, color='paper', **k): return tx(s, x, y, size, color, at=at, **k)
def head(s, at=0, color='lemon', size=72, y=120, **k):
    """Heading, kept clear of the chapter label on the left."""
    if color == 'flamingo': color = 'lemon'      # pink is hard to read on skies and walls
    return tx(s, k.pop('x', 980), y, min(size, int(900 / (0.53 * max(map(len, s.split('\n')))))), color, at=at, **k)
def ramp(p, q, v0=0, v1=1): return [[p, v0], [q, v1]]
def ico(k, x, y, s=100, **kw): return X('ico', x, y, k=k, s=s, **kw)
def source(s, at, **k): return dict(cap(s, at=at), **k)
def tag(s, x, at, y=1012): return name_tag(s, x, y, at=at)
FALL = dict(motion='tumble', entrance='none')
def gauge(v, a, x=1600, y=660, s=130, **k): return X('gauge', x, y, v=v, s=s, ident='gauge', **k)
CREW = [('ollie', 380), ('bo', 760), ('tess', 1160), ('kiki', 1540)]

# ================================================================ 1. The Woman Who Fell From the Sky
a = A('S01')
EV, NP = a("She's higher", -0.1), a('And she has', -0.1)
scene('S01', [
    sky(a, 'sun', 'mountain', v=520, peak=[[0, 0], [EV, 0], [a('Mount Everest', 0.5), 1]], px=1540, sx=1690),
    X('air', 760, 560, w=340, at=0),
    ch('stella', 760, [[0, -240], [a('falls', -0.3), -240], [a('falls', 1.0), 700], [1, 730]], 340, [[0, 'shocked'], [EV, 'amazed'], [NP, 'scared']], pose=[[0, 'wide'], [NP, 'armsUp']], sfx=[[a('falls', -0.2), 'glide_down', 3]], **FALL, **VESNA),
    ico('pack', 1240, 480, 150, at=NP + 0.01), dict(t='strike', x=1240, y=480, s=190, at=a('no parachute', 0.3), sfx=[[a('no parachute', 0.3), 'tick', 3]]),
    head('Falling Out of the Sky', a('A woman', -0.1), 'paper', 84, until=EV - 0.005), head('Higher Than Mount Everest!', EV, 'paper', until=NP - 0.005), head('No Parachute!', NP, 'flamingo', 96),
], **OUT)
a = A('S02')
scene('S02', [
    place('wood', '-', day=1, sx=1660),
    ch('stella', 960, [[0, -200], [a('she lives', -0.7), G], [1, G]], 360, [[0, 'scared'], [a('she lives', -0.7), 'shocked'], [a('she lives', 0.3), 'happy']], pose=[[0, 'armsUp'], [a('she lives', 0.2), 'armsUp']], motion=[[0, 'tumble'], [a('she lives', -0.7), 'still'], [a('she lives', -0.2), 'idle']], entrance='none', sfx=[[a('she lives', -0.7), 'impact', 3]], **VESNA),
    head('And She Lives!', a('she lives', -0.1), 'paper', 112),
], **OUT)
a = A('S03')
PL, RC = a('And in 1972', -0.1), a("It's still", -0.1)
scene('S03', [
    place('wood', '-', day=1, sx=1660),
    ch('stella', [[0, 960], [a('Her name'), 960], [a('Vesna', 0.5), 480]], G, 360, [[0, 'happy'], [a('her plane broke'), 'worried'], [RC, 'proud']], pose=[[0, None], [a('She was a flight', -0.1), 'wave'], [PL, None], [RC, 'armsUp']], entrance='none', **VESNA), dict(tag('Vesna Vulović', 480, a('Vesna', 0.4)), until=RC - 0.005),
    X('plane', [[PL, 1000], [a('her plane broke'), 1200], [a('high in the air', 0.5), 1260]], 420, s=110, split=ramp(a('her plane broke', 0.1), a('her plane broke', 1.2)), glow=[[a('her plane broke'), 0], [a('her plane broke', 0.3), 1], [a('high in the air', 0.3), 0]], at=PL, until=RC, sfx=[[a('her plane broke', 0.1), 'impact', 3]]),
    ico('ribbon', 1260, 480, 240, at=RC + 0.01, sfx=[[RC, 'reveal', 3]]),
    head('Vesna, a Flight Attendant', a('She was a flight', -0.1), 'paper', until=PL - 0.005), head('Her Plane Broke Apart', PL, 'paper', until=RC - 0.005), head('Still the World Record!', RC, 'paper', 80), source('Guinness World Records', RC, color='ink'),
], **OUT)
a = A('S04')
UP, TR, DN = a('Ollie gets up', -0.1), a('He trips', -0.1), a('And down he goes', -0.1)
RUG = 1180
scene('S04', [
    place('home', 'sofa', 'window', 'lamp', 'picture', sx=330, wx=330),
    X('rug', RUG, 975, w=520, lift=ramp(TR - 0.03, a('over the rug'))),
    ch('ollie', [[0, 330], [UP, 330], [a('Ollie gets up', 0.6), 640], [TR, 940], [DN, 980], [a('down he goes', 0.8), 1120]], [[0, 800], [UP, 800], [a('Ollie gets up', 0.6), G], [1, G]], 330, [[0, 'happy'], [TR, 'shocked'], [DN, 'scared']], pose=[[0, 'wave'], [UP, None], [TR, 'armsUp']], entrance='none',
       rot=[[0, 0], [TR + 0.01, 0], [DN, 24], [a('down he goes', 0.7), 86]], sfx=[[a('over the rug'), 'jump', 2], [a('down he goes', 0.7), 'step', 4]]),
    head('Meet Ollie', a('meet Ollie', -0.1), 'paper', 88, until=TR - 0.005), head('Oops...', TR, 'lemon', 96, until=DN - 0.005), head('Down He Goes!', DN, 'lemon', 96),
], **OUT)
a = A('S05')
NB, FL, KW = a('almost none', -0.1), a('Many of them', -0.1), a('Every year', -0.1)
scene('S05', [
    place('home', 'window', 'lamp', wx=330),
    ch('ollie', 330, G, 280, [[0, 'confused'], [KW, 'worried'], [NB, 'amazed'], [FL, 'worried']], pose=[[0, 'shrug'], [KW, None], [NB, 'point'], [FL, 'hug']], at=a(0.1)),
    dict(t='rect', x=1130, y=560, w=1180, h=520, rx=36, fill='paper', stroke='lemon', at=KW), X('dots', 1130, 560, cols=20, rows=8, gap=54, tilt=ramp(FL, a('on flat ground', 0.4)), lit=ramp(NB, a('fell out of a plane', 0.2), 0, 0.012), dim=[[0, 0], [NB, 0], [a('fell out of a plane'), 0.55], [FL - 0.02, 0.55], [FL, 0]], at=KW + 0.01, sfx=[[KW, 'rise', 3]]),
    head('Which Fall Is More Dangerous?', a('which fall', -0.2), 'paper', until=KW - 0.005), head('More Than 800,000 Deaths a Year', KW, 'paper', until=NB - 0.005), head('Almost None From a Plane!', NB, 'lemon', until=FL - 0.005), head('Many Just Tripped on Flat Ground', FL, 'lemon'), source('WHO, Falls (2023 data)', KW),
], **OUT)
a = A('S06')
LR, LK, RG = a('in your own living', -0.2), a("It isn't only", -0.1), a("you'll never", -0.1)
scene('S06', [
    place('home', 'window', 'lamp', wx=330),
    X('plane', [[0, 330], [LR, 620]], 470, s=80, at=0, until=RG), X('rug', 1240, 975, w=520, lift=[[0, 0], [RG, 0], [a('look at a rug'), 1]], at=LR, ident='rug'),
    ch('ollie', [[0, 330], [LR, 330], [a('living room', 0.4), 860]], G, 330, [[0, 'confused'], [LR, 'worried'], [a("It's physics"), 'excited'], [RG, 'shocked']], pose=[[0, 'chin'], [LR, 'shrug'], [a("It's physics"), 'armsUp'], [RG, 'pointL']], entrance='none'),
    head('How Can That Be?', a('how can you', -0.1), 'paper', 84, until=LK - 0.005), head("It Isn't Only Luck...", LK, 'paper', until=a("It's physics", -0.1)), head("It's Physics!", a("It's physics"), 'lemon', 104, until=RG - 0.005), head('You Will Never Trust a Rug Again', RG, 'lemon'),
], **OUT)

# ================================================================ 2. Falling Has a Speed Limit
a = A('S07')
ST_ = a('Step off', -0.1)
scene('S07', [
    sky(a, 'sun', kind='valley', land=0.55, v=0, n=7), X('cliff', 330, 760, w=760, h=640),
    ch('ollie', [[0, 330], [a('Ollie?', -0.1), 430], [ST_, 430], [a('the ledge', 0.5), 760]], [[0, 760], [a('the ledge', 0.1), 760], [a('the ledge', 0.6), 700], [min(1, a('please', 1.0)), 1400]], 320, [[0, 'happy'], [a('scary part'), 'scared'], [a('Ollie?'), 'shocked'], [ST_, 'scared']], pose=[[0, 'wave'], [a('scary part'), 'hug'], [a('Ollie?'), None], [ST_, 'armsUp']], entrance='none', sfx=[[a('the ledge', 0.6), 'glide_down', 3]]),
    head('The Scary Part', a('the scary part', -0.2), 'paper', 84, until=a('Ollie?', -0.1)), head('Step Off, Please!', a('Ollie?', 0.2), 'lemon', 92),
], **OUT)
a = A('S08')
T1, T2, T3 = a('After one second', -0.1), a('After two', -0.1), a('And after three', -0.1)
scene('S08', [
    sky(a, 'sun', v=520, m=[[0, 0.15], [T1, 0.4], [T2, 0.8], [1, 1.5]]), X('air', 560, 560, w=340, o=[[0, 0.1], [1, 1]], at=0),
    ch('ollie', 560, [[0, 620], [1, 720]], 340, [[0, 'worried'], [T1, 'shocked'], [T3, 'scared']], pose='wide', **FALL),
    gauge([[0, 0], [T1, 20], [a('racing bike'), 35], [T2, 50], [a('fast as a car'), 70], [T3, 90], [1, 106]], a, at=0, sfx=[[T1, 'tick', 2], [T2, 'tick', 2], [T3, 'tick', 3]]),
    ico('bike', 1120, 560, 190, at=T1, until=T2, color='lemon', sfx=[[T1, 'appear', 2]]), ico('carsmall', 1120, 560, 190, at=T2 + 0.005, until=T3, color='aqua', sfx=[[T2, 'jump', 2]]), ico('carsmall', [[T3, 1060], [1, 1180]], 560, 210, at=T3 + 0.005, color='flamingo', sfx=[[T3, 'fast', 3]]),
    head('Faster and Faster!', a('Gravity', -0.1), 'paper', until=T1 - 0.005), head('1 Second: a Racing Bike', T1, 'paper', until=T2 - 0.005), head('2 Seconds: a Car', T2, 'paper', until=T3 - 0.005), head('3 Seconds: a Car on the Motorway!', T3, 'lemon'),
], **OUT)
a = A('S09')
SS = a('faster than the speed', -0.2)
scene('S09', [
    sky(a, 'sun', v=520, m=[[0, 1.5], [SS, 3.2], [1, 3.8]]), X('air', 560, 560, w=340, at=0),
    ch('ollie', 560, 720, 340, [[0, 'scared'], [SS, 'shocked']], pose='wide', **FALL),
    gauge([[0, 106], [SS, 236], [1, 240]], a), *[dict(t='circle', x=560, y=560, r=[[SS + 0.02 * i, 60], [min(1, SS + 0.02 * i + 0.16), 620]], stroke='paper', w=8, at=SS + 0.02 * i, until=min(1, SS + 0.02 * i + 0.16), opacity=[[SS + 0.02 * i, 0.9], [min(1, SS + 0.02 * i + 0.15), 0]], nokey=True, **({'sfx': [[SS, 'big', 4]]} if not i else {})) for i in (0, 2, 4)],
    head('If That Just Kept Going...', a('And if that', -0.1), 'paper', until=SS - 0.005), head('Faster Than Sound!', SS, 'flamingo', 96),
], **OUT)
a = A('S10')
AIR = a("He's falling through air", -0.1)
scene('S10', [
    sky(a, 'sun', v=520, m=[[0, 2.6], [0.3, 1.2], [1, 1.2]]), X('air', 560, 560, w=[[0, 340], [AIR, 340], [1, 420]], o=[[0, 0], [AIR, 0], [a('through air', 0.3), 1]], at=0),
    ch('ollie', 560, 720, 340, [[0, 'shocked'], [a('Because Ollie'), 'confused'], [AIR, 'amazed']], pose='wide', **FALL),
    *[dict(t='arrow', x=1080 + 160 * i, y=[[AIR, 820], [1, 760]], dx=0, dy=-300, color='aqua', w=18, at=AIR + 0.02 * i, sfx=[[AIR, 'glide_up', 3]] if not i else []) for i in range(4)],
    head("But That Doesn't Happen", a('But that', -0.1), 'paper', until=a('Because Ollie', -0.1)), head("He Isn't Falling Through Nothing", a('Because Ollie'), 'paper', until=AIR - 0.005), head("He's Falling Through Air!", AIR, size=84),
], **OUT)
a = A('S11')
HND, FS = a('Put your hand', -0.2), a('And the faster', -0.1)
scene('S11', [
    place('road', v=700, m=[[0, 0.6], [FS, 0.6], [a('the harder it'), 1.7]], sec=round(a.sec, 2)),
    X('car', 880, 780, s=175, color='lemon', at=0, ident='car'), ch('kiki', 880, 850, 280, [[0, 'happy'], [HND, 'excited'], [FS, 'shocked']], pose=[[0, None], [HND, 'reach']], entrance='none', rot=[[0, 0], [FS, 0], [a('the harder it', 0.3), -9]], at=0.0), X('cardoor', 880, 780, s=175, color='lemon', at=0),
    *[dict(t='arrow', x=[[HND, 1640 + 40 * i], [1, 1600 + 40 * i]], y=560 + 80 * i, dx=[[HND, -160], [FS, -160], [a('the harder it', 0.2), -330]], dy=0, color='paper', w=14, at=a('the air pushes', 0.12 * i), sfx=[[a('the air pushes'), 'move', 3]] if not i else []) for i in range(3)],
    head('You Know This Feeling', a('You know', -0.1), 'paper', until=HND - 0.005), head('The Air Pushes Back', a('the air pushes', -0.1), 'paper', until=FS - 0.005), head('Faster = Harder Push!', FS, size=80),
], **OUT)
a = A('S12')
EQ, SP = a('Until the push', -0.1), a('And then, he stops', -0.1)
scene('S12', [
    sky(a, 'sun', v=520, m=1.3), X('air', 760, 560, w=420, at=0),
    ch('ollie', 760, 720, 340, [[0, 'worried'], [EQ, 'confused'], [SP, 'happy']], pose='wide', **FALL),
    dict(t='arrow', x=360, y=430, dx=0, dy=330, color='flamingo', w=26, at=a('pull of gravity', -4.0) if a('pull of gravity') * a.sec > 5 else 0.02, sfx=[[0.03, 'glide_down', 2]]), small('Gravity', 360, 860, 0.04, 54),
    dict(t='arrow', x=1160, y=760, dx=0, dy=[[0, -60], [EQ, -230], [a('just as strong'), -330]], color='aqua', w=26, at=a('the harder the air', -0.1), sfx=[[a('the harder the air'), 'glide_up', 3]]), small('Air', 1160, 860, a('the harder the air'), 54),
    gauge([[0, 110], [EQ, 185], [SP, 200]], a, y=660),
    head('The Air Pushes Harder...', a('the harder the air', -0.1), 'paper', until=EQ - 0.005), head('...Until It Is a Draw!', EQ, 'paper', 80, until=SP - 0.005), head('He Stops Getting Faster!', SP, size=80),
], **OUT)
a = A('S13')
LM, KM = a("It's the speed limit", -0.1), a('about two hundred', -0.1)
scene('S13', [
    sky(a, 'sun', v=520, m=1.3), X('air', 760, 560, w=420, at=0),
    ch('ollie', 760, 720, 340, [[0, 'happy'], [LM, 'proud'], [KM, 'excited']], pose='wide', **FALL),
    gauge(200, a, y=660, lock=ramp(LM, a("It's the speed limit", 0.5))),
    dict(t='circle', x=280, y=560, r=140, fill='paper', stroke='red', w=30, at=LM, sfx=[[LM, 'reveal', 4]]), small('200', 280, 562, KM, 104, 'ink'),
    head('Terminal Velocity', a('terminal velocity', -0.1), size=92, until=LM - 0.005), head('The Speed Limit for Falling!', LM, 'paper', until=KM - 0.005), head('About 200 km/h', KM, size=96), source('University of Illinois Physics Van', KM),
], **OUT)
a = A('S14')
MT, TH = a('So it hardly', -0.1), a('Ten just gives', -0.1)
scene('S14', [
    sky(a, 'sun', kind='fields', land=0.45, v=120, n=8),
    ch('bo', 620, [[0, 420], [MT, 420], [a('from ten', 0.2), 480], [1, 640]], 230, [[0, 'worried'], [a('from ten'), 'scared']], at=a('one kilometre', -0.3), pose='wide', **FALL), small('From 1 km', 620, 860, a('one kilometre'), 50, 'ink'),
    ch('ollie', 1240, [[0, 420], [a('from ten', 0.2), 480], [1, 640]], 230, [[0, 'scared'], [TH, 'thinking']], pose=[[0, 'wide'], [TH, 'chin']], **FALL), small('From 10 km', 1240, 860, a('from ten'), 50, 'ink'),
    ico('question', 1470, 400, 120, at=TH, sfx=[[TH, 'tick', 3]]),
    head('Only About 12 Seconds', a('only about twelve', -0.2), 'paper', until=MT - 0.005), dict(badge(980, 205, at=a('only about twelve')), until=MT - 0.005), head('Same Speed at the Ground!', a('You hit', -0.1), 'paper', until=TH - 0.005), head('More Time to Think About It', TH), source('Our estimate', a('only about twelve')),
], **OUT)
a = A('S15')
NOT, LAST = a('So the real', -0.1), a("It's what happens", -0.1)
scene('S15', [
    sky(a, 'sun', kind='fields', land=[[0, 0.45], [LAST, 0.5], [1, 1]], v=520, m=[[0, 1.2], [1, 1.2]], n=8), X('air', 760, 480, w=400, at=0),
    ch('ollie', 760, 640, 320, [[0, 'worried'], [a('Almost nobody'), 'scared'], [NOT, 'confused'], [LAST, 'shocked']], pose='wide', **FALL),
    gauge(200, a, y=660),
    head('Still Terrible!', a('is still terrible', -0.3), 'flamingo', 88, until=a('Almost nobody', -0.1)), head('Almost Nobody Survives That', a('Almost nobody'), 'paper', until=NOT - 0.005), head('Not "How High?"', NOT, 'paper', 84, until=LAST - 0.005), head('The Very Last Moment', LAST, size=88),
], **OUT)
a = A('S16')
DR, WK = a('you could drop a mouse', -0.1), a('it just walks', -0.1)
HX = 1240
scene('S16', [
    place('deep', hx=HX),
    X('animal', [[0, 980], [DR, 980], [a('drop a mouse', 0.6), HX], [WK, HX], [1, HX + 90]], [[0, 300], [a('drop a mouse', 0.3), 290], [a('drop a mouse', 0.7), 320], [a('something soft', 0.2), 935], [WK, 925], [1, 928]], kind='mouse', s=150, at=a('Size matters', 0.4), rot=[[a('drop a mouse', 0.6), 0], [a('something soft', 0.1), 360]], ident='mouse', sfx=[[a('drop a mouse', 0.6), 'glide_down', 3], [WK, 'step', 3]]),
    ch('tess', 420, 336, 250, [[0, 'happy'], [a('a scientist'), 'thinking'], [DR, 'shocked'], [WK, 'amazed']], pose=[[0, None], [DR, 'point'], [WK, 'armsUp']], at=a(0.1), wear=[wear('stetho', 'body', dx=0, dy=0)]),
    small('A Very Deep Hole', 560, 640, a('a very deep hole'), 64), small('...and It Walks Away!', 560, 760, WK, 64, 'lemon'),
    head('Size Matters, Too!', a('Size matters', -0.1), 'paper', 80, x=1000), source('J. B. S. Haldane (1926)', a('a scientist wrote')),
], **OUT)
a = A('S17')
BG = a("But we're big", -0.1)
scene('S17', [
    sky(a, 'sun', v=200, n=9),
    X('animal', [[0, HX + 90], [a(1.3), 620]], [[0, 928], [a(1.3), 560], [1, 600]], kind='mouse', s=330, scale=[[0, 0.455], [a(1.3), 1]], at=0, until=BG, ident='mouse'), X('chute', 620, 520, s=60, open=ramp(a('almost like a parachute', -0.2), a('almost like a parachute', 0.5)), at=a('almost like a parachute', -0.2), until=BG, sfx=[[a('almost like a parachute'), 'stretch', 3]]),
    *[dict(t='arrow', x=430 + 125 * i, y=830, dx=0, dy=-130, color='aqua', w=16, at=a('the air can hold', 0.1 * i), until=BG) for i in range(4)],
    ch('ollie', 1240, [[0, 700], [BG, 700], [a("and we're heavy"), 700], [1, 1010]], 420, [[0, 'neutral'], [BG, 'worried'], [a("and we're heavy"), 'scared'], [a('So we need'), 'thinking']], pose=[[0, None], [BG, 'wide'], [a('So we need'), 'chin']], motion='float', at=BG + 0.01, entrance='none', sfx=[[BG, 'fast', 3]]), dict(t='arrow', x=1560, y=420, dx=0, dy=330, color='flamingo', w=30, at=a("and we're heavy")),
    head('Lots of Skin, Little Weight', a('a small animal', -0.1), 'paper', until=a('So the air', -0.1)), head('Almost Its Own Parachute!', a('So the air'), 'paper', until=BG - 0.005), head('We Are Big and Heavy', BG, 'flamingo', 80, until=a('So we need', -0.1)), head('We Need Something Else!', a('So we need'), size=80),
], **OUT)
a = A('S18')
WT = a('And watch', -0.1)
SV = [('bo', 'Nicholas', NICK), ('reggie', 'Alan', ALAN), ('kiki', 'Juliane', JULI), ('stella', 'Vesna', VESNA)]
scene('S18', [
    sky(a, 'sun', v=420),
    *[ch(w, 330 + 420 * i, 700 + 40 * (i % 2), 280, [[0, 'happy'], [WT, 'excited'], [a("That's the clue"), 'thinking']], pose='wide', at=a('four people', 0.22 * i), sfx=[[a('four people', 0.22 * i), ['appear', 'jump', 'tick', 'step'][i], 2]], **{**FALL, 'entrance': 'float'}, **k) for i, (w, n, k) in enumerate(SV)],
    head('4 People Who Did It!', a('four people', -0.2), 'paper', 80, until=WT - 0.005), head('Watch How They Land...', WT, 'paper', 80, until=a("That's the clue", -0.1)), head("That's the Clue!", a("That's the clue"), size=96),
], **OUT)

# ================================================================ 3. The Trees and the Snow
a = A('S19')
FR, NI, PB = a('A plane is on fire', -0.1), a('In the back', -0.1), a('And his parachute', -0.1)
scene('S19', [
    sky(a, 'moon', day=0, v=0, n=8, sx=1690),
    X('plane', [[0, 500], [1, 900]], [[0, 470], [1, 500]], s=[[0, 150], [NI, 150], [a('In the back', 0.9), 250]], kind='bomber', glow=ramp(FR, a('on fire', 0.4)), at=0.0, sfx=[[FR, 'rumble', 3]], ident='bomber'),
    ch('bo', 1400, 940, 330, [[0, 'worried'], [PB, 'shocked']], pose=[[0, None], [PB, 'hug']], at=NI + 0.01, motion='float', entrance='float', **NICK), tag('Nicholas Alkemade', 1400, a('Nicholas'), 1000),
    ico('pack', 1660, 560, 150, at=PB, sfx=[[PB, 'fear', 3]]), dict(t='x009_flames', x=1660, y=600, s=150, at=a('is burning', -0.1)),
    head('1944, the Middle of the Night', a("It's 1944", -0.1), 'paper', until=FR - 0.005), head('A Plane on Fire!', FR, 'flamingo', 88, until=NI - 0.005), head('His Parachute Is Burning!', PB, 'flamingo', 80), source('RAF Museum', a('Nicholas')),
], **OUT)
a = A('S20')
JP = a('He jumps!', -0.15)
scene('S20', [
    sky(a, 'moon', day=0, v=0, m=1, n=8, sx=1690),
    X('plane', [[0, 760], [JP, 800], [1, 1500]], [[0, 460], [JP, 460], [1, 280]], s=[[0, 250], [JP, 250], [1, 130]], kind='bomber', glow=1, ident='bomber'),
    ch('bo', [[0, 480], [JP, 480], [a('He jumps!', 0.7), 760]], [[0, 640], [JP, 640], [a('He jumps!', 0.4), 600], [1, 860]], 280, [[0, 'scared'], [JP, 'shocked']], pose=[[0, 'hug'], [JP, 'armsUp']], motion=[[0, 'float'], [JP, 'float'], [a('He jumps!', 0.5), 'tumble']], entrance='none', sfx=[[JP, 'jump', 3]], **NICK),
    head('Stay in the Fire... or Jump?', a('He can stay', -0.1), 'paper', until=JP - 0.005), head('He Jumps!', JP, size=108, until=a('From more', -0.05)), head('From More Than 5 km Up', a('From more', 0.1), 'paper', 76),
], **OUT)
a = A('S21')
CR_, SN = a('he crashes', -0.15), a('and lands', -0.1)
scene('S21', [
    sky(a, 'moon', day=0, v=560, kind='snow', land=[[0, 0], [CR_ - 0.12, 0.1], [CR_, 1]], sx=1690, until=a('he crashes', 0.5)), place('wood', '-', day=0.05, at=CR_, sx=1690),
    ch('bo', 960, [[0, 640], [CR_, 660], [a('he crashes', 0.5), 300], [a('the branches'), 480], [a('a pine forest'), 700], [SN, 820], [a('deep snow'), 1000], [1, 1000]], 320, [[0, 'scared'], [CR_, 'shocked'], [a('deep snow'), 'asleep']], pose=[[0, 'wide'], [a('deep snow'), 'relaxed']], motion=[[0, 'tumble'], [a('deep snow'), 'still']], entrance='none', rot=[[0, 0], [SN, 0], [a('deep snow'), -78]], sfx=[[a('the branches'), 'tick', 4], [a('a pine forest'), 'jump', 3], [a('deep snow'), 'impact', 3]], **NICK),
    X('pines', 960, 1010, n=5, w=360, s=205, bend=[[0, 0], [a('he crashes', 0.5), 0], [a('the branches'), 0.4], [a('a pine forest', 0.3), 1], [1, 0.9]], snow=1, at=a('he crashes', 0.1), nokey=True), dict(t='x009_drift', x=960, y=1010, w=900, k=ramp(a('deep snow', -0.1), a('deep snow', 0.5)), at=a('he crashes', 0.1), nokey=True),
    head('Full Speed!', a('at full speed', -0.2), 'paper', 96, until=CR_ - 0.005), head('Through the Branches...', a('the branches', -0.3), 'paper', until=SN - 0.005), head('...Into Deep Snow!', SN, size=84),
], **OUT)
a = A('S22')
KN, BN, BT = a('He has a hurt', -0.1), a('But not a single', -0.1), a('He did lose', -0.1)
scene('S22', [
    place('wood', '-', day=[[0, 0.05], [a('wakes up', 0.8), 0.6]], sx=1690),
    ch('bo', 760, [[0, 925], [a('wakes up'), 925], [a('wakes up', 0.7), G]], 340, [[0, 'asleep'], [a('wakes up'), 'shocked'], [KN, 'worried'], [BN, 'excited'], [BT, 'confused']], pose=[[0, None], [KN, 'hug'], [BN, 'armsUp'], [BT, 'shrug']], rot=[[0, -78], [a('wakes up'), -78], [a('wakes up', 0.7), 0]], motion=[[0, 'still'], [a('wakes up', 0.7), 'idle']], entrance='none', sfx=[[a('wakes up'), 'reveal', 3]], **NICK),
    ico('bandage', 1260, 480, 190, at=KN, until=BN, sfx=[[KN, 'tick', 2]]), X('xray', 1260, 500, kind='leg', s=220, crack=0, at=BN + 0.005, until=BT, sfx=[[BN, 'reveal', 3]]), *[ico('boot', x, 560, 170, at=a('both of his boots', 0.2 * i), sfx=[[a('both of his boots', 0.2 * i), 'step', 3]]) for i, x in enumerate((1180, 1420))],
    head('He Wakes Up!', a('he wakes', -0.1), size=92, until=KN - 0.005), head('A Hurt Knee, Some Bruises', KN, 'paper', until=BN - 0.005), head('Not 1 Broken Bone!', BN, size=92, until=BT - 0.005), head('He Lost Both Boots, Though', BT, 'paper'), source('RAF Museum', KN, color='ink'),
], **OUT)
a = A('S23')
HD, CK = a('They thought', -0.1), a('So they checked', -0.1)
scene('S23', [
    place('wood', '-', day=[[0, 0.6], [round(1.6 / a.sec, 4), 0.8]], sx=1690),
    ch('bo', 420, G, 320, [[0, 'worried'], [HD, 'confused'], [CK, 'thinking'], [a('And there it was'), 'proud']], pose=[[0, 'armsUp'], [HD, 'shrug'], [CK, None], [a('And there it was'), 'hips']], entrance='none', **NICK),
    *[X('official', x, 965, s=150, shake=[[0, 0], [a("they didn't believe"), 1], [CK, 1], [CK + 0.03, 0]], at=a('When the Germans', 0.15 * i)) for i, x in enumerate((820, 1040))],
    ico('pack', 1480, 640, 220, at=a('And there it was', -0.1), sfx=[[a('And there it was'), 'reveal', 3]]), dict(t='x009_flames', x=1480, y=690, s=90, k=0.5, at=a('burnt', -0.1), until=a('burnt', 1.0)),
    head('"We Don\'t Believe You!"', a("they didn't believe", -0.2), 'paper', 80, until=HD - 0.005), head('Did He Hide His Parachute?', HD, 'paper', until=CK - 0.005), head('They Checked the Wreck...', CK, 'paper', until=a('And there it was', -0.1)), head('Burnt, and Never Opened!', a('And there it was'), size=80), source('RAF Museum', HD, color='ink'),
], **OUT)

# ================================================================ 4. The Glass Roof and the Jungle
a = A('S24')
FA, NO = a('In 1943', -0.1), a('And he had no', -0.1)
scene('S24', [
    sky(a, 'sun', v=420, m=[[0, 0.2], [FA, 0.2], [a('he fell', 0.4), 1]], n=11),
    X('plane', [[0, 300], [1, 1700]], [[0, 360], [1, 300]], s=130, kind='bomber', at=0.0, ident='bomber'),
    ch('reggie', 960, [[0, 560], [a('he fell'), 560], [1, 740]], 340, [[0, 'happy'], [a('he fell'), 'scared'], [NO, 'shocked']], pose=[[0, 'wave'], [a('he fell'), 'wide']], at=a('Alan Magee', -0.3), motion=[[0, 'float'], [a('he fell'), 'tumble']], entrance='float', **ALAN), dict(tag('Alan Magee', 960, a('Alan Magee'), 640), until=a('he fell', -0.2)),
    ico('pack', 1440, 560, 150, at=NO), dict(t='strike', x=1440, y=560, s=190, at=a('no parachute', 0.3), sfx=[[a('no parachute', 0.3), 'tick', 3]]),
    head('Number 2: Alan', a('Number two', -0.1), 'paper', 84, until=FA - 0.005), head('Falling Over France, 1943', FA, 'paper', until=NO - 0.005), head('No Parachute, Either!', NO, 'flamingo', 84),
], **OUT)
a = A('S25')
SX_, GL, SL = a('There was a railway', -0.1), a('He crashed right', -0.1), a('And the glass broke', -0.1)
scene('S25', [
    place('gare', 'clock', 'train', cx=960, crack=[[0, 0], [a('its glass roof', -0.2), 0], [min(1, a('its glass roof', 1.8)), 1]]),
    ch('reggie', 960, [[0, -260], [GL, -260], [a('its glass roof', -0.2), 420], [a('slowed him down', -0.4), 700], [a('slowed him down', 0.1), G]], 320, [[0, 'scared'], [a('its glass roof'), 'shocked'], [a('slowed him down'), 'worried']], pose='wide', motion=[[0, 'tumble'], [a('slowed him down', -0.2), 'idle']], entrance='none', at=GL, sfx=[[a('its glass roof', -0.2), 'impact', 4]], **ALAN),
    head('No Forest. No Snow.', a('There was no forest', -0.1), 'paper', 80, until=SX_ - 0.005), head('A Railway Station!', SX_, 'paper', 88, until=GL - 0.005), head('Through the Glass Roof!', a('its glass roof', 0.3), 'paper', 80, until=SL - 0.005), head('The Glass Slowed Him Down', SL, 'paper'),
], **OUT)
a = A('S26')
LV = a('But he lived', -0.1)
scene('S26', [
    place('clinic', 'window', 'bed', 'plant', wx=380, dx=1150),
    ch('reggie', [[0, 700], [LV, 700], [a('he went on', 0.6), 560]], G, 320, [[0, 'worried'], [LV, 'happy'], [a('he went on'), 'proud']], pose=[[0, 'hug'], [LV, 'armsUp'], [a('eighty-four'), 'wave']], entrance='none', **ALAN),
    ico('bandage', 960, 420, 170, at=a('very badly hurt', -0.1), until=LV), ico('heartframe', 1500, 420, 170, at=a('he went on')),
    head('Very Badly Hurt', a('very badly hurt', -0.3), 'paper', 84, until=LV - 0.005), head('But He Lived!', LV, 'paper', 100, until=a('And he went', -0.1)), head('Until He Was 84!', a('And he went'), size=92),
], **OUT)
a = A('S27')
CE, LG = a('On Christmas Eve', -0.1), a('And then, lightning', -0.1)
scene('S27', [
    sky(a, '-', day=[[0, 0.95], [LG, 0.9], [a('lightning', 0.4), 0.5]], kind='jungle', land=0.5, v=0, n=9),
    X('plane', [[0, 380], [1, 800]], [[0, 600], [1, 580]], s=170, split=ramp(a('hit the plane', 0.2), 1), glow=ramp(a('hit the plane'), a('hit the plane', 0.3)), at=0.0, ident='jet'),
    ico('lightning', 800, 360, 170, at=a('lightning', 0.2), sfx=[[a('lightning', 0.2), 'zap', 4]]),
    ch('kiki', 1500, 900, 330, [[0, 'happy'], [LG, 'shocked']], pose=[[0, 'wave'], [CE, None], [LG, 'hug']], motion='float', at=a('only seventeen', -0.3), entrance='float', **JULI), tag('Juliane Koepcke', 1500, a('Juliane'), 960),
    head('Number 3: Only 17 Years Old', a('Number three', -0.1), 'paper', until=CE - 0.005), head('Christmas Eve, 1971', CE, 'paper', 80, until=LG - 0.005), head('Lightning!', LG, size=108),
], **OUT)
a = A('S28')
SPN, CAT = a('It spun', -0.1), a('And then, the thick', -0.1)
scene('S28', [
    sky(a, '-', day=[[0, 0.5], [SPN, 0.9]], kind='jungle', land=[[0, 0.12], [CAT, 0.25], [a('the thick roof', 0.5), 1]], v=420, m=[[0, 1], [CAT, 1], [1, 0.15]], n=11),
    X('seats', 860, [[0, 560], [CAT, 560], [1, 640]], s=170, rot=[[0, 0], [SPN, 14], [CAT, 734], [1, 720]], at=0, ident='seats', sfx=[[SPN, 'fast', 3]]), ch('kiki', 860, [[0, 650], [CAT, 650], [1, 730]], 250, [[0, 'scared'], [SPN, 'shocked'], [CAT, 'worried']], pose='hug', motion='still', rot=[[0, 0], [SPN, 14], [CAT, 734], [1, 720]], entrance='none', **JULI),
    X('seed', 1500, [[SPN, 260], [CAT, 640]], s=230, rot=[[SPN, 0], [CAT, 720]], at=a('like the seed', -0.2), until=CAT),
    head('Still Strapped to Her Seat!', a('still strapped', -0.2), 'paper', until=SPN - 0.005), head('Like the Seed of a Maple Tree', SPN, 'paper', until=CAT - 0.005), head('Caught by the Jungle!', CAT, size=84),
], **OUT)
a = A('S29')
AL = a('And she was all alone', -0.1)
scene('S29', [
    place('jungle', '-'),
    ch('kiki', 860, [[0, 730], [a(0.7), 905], [a('on the ground', 0.4), 905], [a('on the ground', 1.2), G]], 340, [[0, 'asleep'], [a('on the ground', 0.2), 'confused'], [a('She had a broken'), 'worried'], [AL, 'scared']], pose=[[0, None], [a('She had a broken'), 'hug'], [AL, 'shrug']], rot=[[0, 0], [a(0.7), 80], [a('on the ground', 0.4), 80], [a('on the ground', 1.2), 0]], motion=[[0, 'still'], [a('on the ground', 1.3), 'idle']], entrance='none', wear=[specs('kiki', o=[[0, 1], [a("she'd lost"), 1], [a("lost her glasses", 0.5), 0]], drop=[[0, 0], [a("she'd lost"), 0], [a("lost her glasses", 0.5), 190]])]),
    ico('bandage', 1300, 470, 180, at=a('a broken bone', -0.1), until=AL, sfx=[[a('a broken bone'), 'tick', 2]]),
    head('She Woke Up!', a('She woke up', -0.1), 'paper', 92, until=a('She had', -0.1)), head('A Broken Bone, No Glasses', a('She had'), 'paper', until=AL - 0.005), head('All Alone in a Huge Forest', AL),
], **OUT)
a = A('S30')
FW, EL = a('follow the water', -0.2), a('And after eleven', -0.1)
scene('S30', [
    place('jungle', 'river'),
    ch('kiki', [[0, 700], [FW, 700], [a('Because sooner'), 960], [EL, 1040]], G, 330, [[0, 'thinking'], [FW, 'excited'], [EL, 'amazed'], [a('it did'), 'love']], pose=[[0, 'chin'], [FW, 'point'], [EL, 'armsUp']], entrance='none', sfx=[[FW, 'reveal', 3]]),
    X('hutlight', 1500, 846, at=EL, sfx=[[EL, 'appear', 3]]), ch('bo', 1620, 900, 260, [[0, 'shocked'], [a('it did'), 'happy']], pose=[[0, 'wave']], at=EL + 0.02),
    head('1 Simple Rule', a('one simple rule', -0.2), 'paper', 88, until=FW - 0.005), head('Follow the Water!', FW, size=96, until=a('Because sooner', -0.1)), head('Water Leads You to People', a('Because sooner'), 'paper', until=EL - 0.005), head('11 Days Later: Safe!', EL, size=84),
], **OUT)
a = A('S31')
SLD = a('And that piece', -0.1)
scene('S31', [
    place('wood', '-', day=1, slope=1, sx=1690),
    X('tube', [[0, 420], [SLD, 420], [1, 1290]], [[0, 690], [SLD, 690], [1, 864]], s=170, rot=[[0, 4], [1, 12]], at=0.0, ident='tube', sfx=[[SLD, 'move', 4]]),
    ch('stella', [[0, 420], [SLD, 420], [1, 1290]], [[0, 770], [SLD, 770], [1, 944]], 250, [[0, 'worried'], [a('trapped inside'), 'scared'], [SLD, 'shocked']], pose=[[0, None], [SLD, 'armsUp']], rot=[[0, 4], [1, 12]], motion='idle', entrance='none', **VESNA), dict(tag('Vesna Vulović', 420, a('Vesna'), 1000), until=SLD),
    X('trolley', [[0, 590], [SLD, 590], [1, 1460]], [[0, 740], [SLD, 740], [1, 934]], s=100, rot=[[0, 4], [1, 12]], at=a('trapped inside', -0.1)),
    head('Number 4: Vesna', a('And number four', -0.1), 'paper', 88, until=a('She was trapped', -0.1)), head('Trapped Inside a Piece', a('She was trapped'), 'paper', until=SLD - 0.005), head('It Slid Down a Snowy Mountain!', SLD),
], **OUT)
a = A('S32')
NP2, HM = a('Nobody could', -0.1), a('It hardly matters', -0.1)
scene('S32', [
    sky(a, 'sun', kind='snow', land=0.5, v=0, n=8, sx=1690),
    X('plane', 430, [[0, 330], [a('much lower', -0.2), 330], [a('much lower', 0.7), 560]], s=120, at=0.0), small('Higher?', 930, 330, a('some reporters say'), 52), small('Lower?', 930, 560, a('much lower', 0.3), 52),
    ch('tess', 1200, 940, 320, [[0, 'confused'], [NP2, 'neutral'], [HM, 'excited']], pose=[[0, 'chin'], [NP2, 'shrug'], [HM, 'armsUp']], at=a(0.1)),
    gauge([[a('Even from there', -0.2), 0], [a('almost full speed', 0.5), 190]], a, y=660, at=a('Even from there', -0.2), sfx=[[a('Even from there'), 'rise', 2]]),
    head('Was She Really That High?', a('some reporters', -0.1), 'paper', until=NP2 - 0.005), head('Nobody Could Prove It', NP2, 'paper', until=HM - 0.005), head('It Hardly Matters!', HM, size=88, until=a('Even from there', -0.1)), head('Almost Full Speed Anyway', a('Even from there'), 'paper'), source('Radio Prague International (2009)', NP2, color='ink'),
], **OUT)
a = A('S33')
NH, GW = a('Nobody hit', -0.1), a('Every time', -0.1)
C4 = [('Trees and snow', 'pine', 'Trees and Snow', 'bo', NICK), ('A glass roof', 'glass', 'A Glass Roof', 'reggie', ALAN), ('A thick jungle', 'leaf', 'A Thick Jungle', 'kiki', JULI), ('And a snowy slope', 'slope', 'A Snowy Slope', 'stella', VESNA)]
scene('S33', [
    sky(a, '-', ident='place-air2c', v=60, n=9),
    *[X('card', 330 + 420 * i, 470, k=k, s=170, give=[[0, 0], [GW, 0], [a('or gave way', 0.3), 1]], at=a(p, -0.1), sfx=[[a(p), ['appear', 'reveal', 'tick', 'jump'][i], 3]]) for i, (p, k, s, w, kk) in enumerate(C4)], *[small(s, 330 + 420 * i, 660, a(p), 44) for i, (p, k, s, w, kk) in enumerate(C4)],
    *[ch(w, 330 + 420 * i, 990, 250, [[0, 'happy'], [NH, 'thinking'], [GW, 'excited']], at=a(p, 0.1), motion='float', entrance='float', **kk) for i, (p, k, s, w, kk) in enumerate(C4)],
    head('Did You Spot the Clue?', a('did you spot', -0.2), 'paper', 80, until=NH - 0.005), head('Nobody Hit Hard, Flat Ground!', NH, 'paper', until=GW - 0.005), head('Something Always Gave Way!', GW, size=80),
], **OUT)

# ================================================================ 5. It's the Stop, Not the Fall
a = A('S34')
ND, RT = a("It's the sudden", -0.1), a("And it's exactly", -0.1)
scene('S34', [
    sky(a, 'sun', kind='fields', land=[[0, 0.3], [ND, 0.4], [a('at the end', 0.2), 1], [1, 1]], v=420, m=[[0, 1], [a('at the end'), 1], [a('at the end', 0.2), 0]], n=10),
    ch('ollie', 960, [[0, 640], [ND, 660], [a('at the end', 0.2), 940], [1, 940]], 330, [[0, 'happy'], [ND, 'shocked'], [RT, 'thinking']], pose=[[0, 'wave'], [ND, 'armsUp'], [RT, 'chin']], motion=[[0, 'float'], [ND, 'tumble'], [a('at the end', 0.2), 'idle']], entrance='none', sfx=[[a('at the end', 0.2), 'impact', 4]]),
    head("It's Not the Fall...", a("It's not the fall", -0.1), 'paper', 84, until=ND - 0.005), head("...It's the Sudden Stop!", ND, size=84, until=RT - 0.005), head('Exactly Right!', RT, 'lemon', 92),
], **OUT)
a = A('S35')
WH = a('What hurts', -0.1)
scene('S35', [
    sky(a, 'sun', ident='place-air2b', kind='fields', land=[[0, 0.3], [WH, 0.45], [a('not moving', -0.1), 0.6], [a('not moving', 0.2), 1], [1, 1]], v=300, m=[[0, 0.6], [WH, 2], [a('not moving'), 2], [a('not moving', 0.2), 0]], n=11),
    *[ch(w, x, [[0, 660 + d], [WH, 660 + d], [a('not moving', 0.2), 950]], 280, [[0, 'happy'], [a('Skydivers'), 'excited'], [WH, 'shocked']], pose=[[0, 'wide'], [a('Skydivers'), 'armsUp'], [WH, 'wide'], [a('not moving', 0.2), 'hug']], motion=[[0, 'float'], [a('not moving', 0.2), 'still']], entrance='none', at=a(0.02), rot=[[0, -10 + d / 6], [WH, 10], [a('not moving', 0.2), 0]]) for w, x, d in (('bo', 420, 0), ('tess', 800, 60), ('kiki', 1180, 20))],
    gauge([[0, 200], [a('not moving', -0.1), 200], [a('not moving', 0.2), 0]], a, y=660, sfx=[[a('not moving', 0.1), 'impact', 4]]),
    head("Falling Doesn't Hurt", a('Falling', -0.1), 'paper', 80, until=a('Skydivers', -0.1)), head('Some Do It for Fun!', a('Skydivers'), 'paper', 80, until=WH - 0.005), head('Very Fast... to Nothing', WH, size=84),
], **OUT)
a = A('S36')
HM_ = a('How much room', -0.1)
scene('S36', [
    place('test', 'ruler', rx=1800),
    ch('stella', 480, G, 360, [[0, 'happy'], [HM_, 'thinking']], pose=[[0, None], [HM_, 'point']], at=a(0.1)),
    X('spring', 1180, 880, s=230, squash=[[0, 0], [HM_, 0], [a('to stop', -0.1), 0.9], [a('to stop', 0.5), 0.15], [1, 0.3]], at=a('the big question', 0.2), sfx=[[HM_, 'stretch', 3]]), dict(t='arrow', x=1480, y=[[HM_, 420], [1, 470]], dx=0, dy=[[HM_, 60], [a('to stop'), 380]], color='lemon', w=24, at=HM_),
    head('The Big Question', a('the big question', -0.2), 'paper', 84, until=HM_ - 0.005), head('How Much Room to Stop?', HM_, size=84),
], **OUT)
a = A('S37')
O1, O2, ST, BB = a('One lands on stone', -0.1), a('And one lands', -0.1), a('The stone stops', -0.1), a('But the pillow', -0.1)
XA, XB = 620, 1300
scene('S37', [
    place('test', 'ruler', rx=1800),
    X('stone', XA, 900, w=420, at=0), X('pillow', XB, 860, w=520, sink=[[0, 0], [BB, 0], [a('bit by bit', 0.3), 1]], at=0),
    X('egg', XA, [[0, 230], [ST, 420], [a('at once'), 740]], s=125, crack=[[0, 0], [a('at once'), 0], [a('at once', 0.2), 1]], at=a('two eggs', -0.2), sfx=[[a('at once'), 'impact', 3]]), X('yolk', XA, 850, k=ramp(a('at once'), a('at once', 0.6)), at=a('at once')),
    X('egg', XB, [[0, 230], [ST, 420], [BB, 590], [a('bit by bit', 0.3), 720]], s=125, at=a('two eggs', 0.1), sfx=[[a('two eggs'), 'glide_down', 2], [BB, 'glide_down', 2]]),
    small('Stone', XA, 1010, O1, 54), small('Pillow', XB, 1010, O2, 54),
    head('2 Eggs, the Same Speed', a('two eggs', -0.2), 'paper', 80, until=ST - 0.005), head('Stopped at Once!', ST, 'flamingo', 84, until=BB - 0.005), head('Slowed Down, Bit by Bit', BB, size=80),
], **OUT)
a = A('S38')
HF, DB = a('Half the room', -0.1), a('means twice', -0.1)
scene('S38', [
    place('test', 'ruler', rx=1800),
    ch('stella', 380, G, 320, [[0, 'happy'], [HF, 'thinking'], [DB, 'excited']], pose=[[0, None], [HF, 'point'], [DB, 'armsUp']], at=a(0.1)),
    X('barrow', 820, 880, h=[[0, 460], [HF, 460], [a('to stop', 0.0), 230]], color='aqua', at=a('very simple', -0.3)), small('Room to Stop', 820, 960, a('very simple', -0.3), 48),
    X('barrow', 1380, 880, h=[[0, 230], [DB, 230], [a('twice the force', 0.4), 460]], color='flamingo', at=a('very simple', -0.1), sfx=[[DB, 'rise', 4]]), small('Force', 1380, 960, a('very simple', -0.1), 48),
    head('A Very Simple Rule', a('And the rule', -0.1), 'paper', 80, until=HF - 0.005), head('Half the Room = Twice the Force!', HF),
], **OUT)
a = A('S39')
TK, FZ = a('But a body', -0.1), a('The same fall', -0.1)
scene('S39', [
    place('wood', '-', day=1, sx=1690),
    ch('bo', 560, [[0, 700], [a('That\'s a terrible', 0.2), 1000], [TK, 1000], [a('can sometimes', 0.4), G]], 330, [[0, 'scared'], [a("That's a terrible"), 'shocked'], [TK, 'happy'], [FZ, 'worried']], pose=[[0, 'wide'], [TK, 'armsUp'], [FZ, None]], entrance='none', motion=[[0, 'float'], [a('That\'s a terrible', 0.2), 'idle']], **NICK),
    dict(t='x009_drift', x=560, y=1010, w=620, k=ramp(a("That's a terrible", 0.1), a("That's a terrible", 0.7)), at=0, nokey=True), small('Branches and Snow', 560, 340, a('A few metres') if 'a few metres' in _para('S39')['sentences'][0]['text'].lower() else a(0.4), 52),
    X('iceblock', 1360, 960, w=560, at=FZ, sfx=[[FZ, 'zap', 2]]), small('Frozen Ground', 1360, 340, FZ, 52), X('impact', 1360, 830, k=ramp(a('many, many times'), 1), at=a('many, many times', -0.1), sfx=[[a('many, many times'), 'impact', 4]]),
    head('A Terrible Hit...', a("That's a terrible", -0.1), 'paper', 84, until=TK - 0.005), head('...a Body Can Sometimes Take', TK, 'paper', until=FZ - 0.005), head('Many, Many Times Harder!', FZ, 'flamingo', 80), dict(badge(980, 205, at=FZ)), source('Our estimate', FZ, color='ink'),
], **OUT)
a = A('S40')
FT, STP = a('He raced along', -0.1), a('And then, he stopped', -0.1)
scene('S40', [
    place('desert', v=1500, m=[[0, 0], [FT, 0], [a('on a rocket sled', 0.5), 1], [STP, 1.5], [a('he stopped', 0.9), 0]], sec=round(a.sec, 2)),
    X('sled', [[0, 760], [STP, 860], [1, 960]], 850, s=230, fire=[[0, 0], [FT, 0], [a('He raced along', 0.3), 1], [STP, 1], [STP + 0.01, 0]], brake=[[0, 0], [STP, 0], [STP + 0.02, 1], [a('two seconds'), 0.2]], at=0, sfx=[[FT, 'rumble', 4], [STP, 'fast', 4]]),
    ch('reggie', [[0, 700], [STP, 800], [1, 900]], 845, 250, [[0, 'worried'], [FT, 'scared'], [STP, 'shocked']], pose=[[0, None], [FT, 'hug'], [STP, 'wide']], entrance='none', motion=[[0, 'idle'], [FT, 'shake'], [a('he stopped', 0.9), 'idle']], hat=False, wear=[wear('sledhelmet', 'head', dy=0)], rot=[[0, 0], [FT, -8], [STP, -8], [a('he stopped', 0.4), 16], [1, 0]]), tag('Dr John Stapp', 1500, a('an air force doctor', -0.1), 420),
    head('He Tried It on Himself!', a('In 1954', 0.2), 'paper', 80, until=FT - 0.005), head('Faster Than a Jet Airliner!', a('faster than a jet', -0.2), 'paper', until=STP - 0.005), head('Stopped in Under 2 Seconds!', STP), source('US Air Force', a('In 1954')),
], **OUT)
a = A('S41')
BE, SB = a('But he got', -0.1), a('And his work', -0.1)
scene('S41', [
    place('desert', v=0),
    ch('reggie', 620, G, 350, [[0, 'worried'], [a("he couldn't see"), 'confused'], [BE, 'excited'], [SB, 'proud']], pose=[[0, 'hug'], [a("he couldn't see", -0.2), 'shrug'], [BE, 'armsUp'], [SB, 'point']], lid=[[0, 0], [a("he couldn't see", -0.2), 0], [a("he couldn't see", 0.1), 1], [BE, 1], [BE + 0.02, 0]], hat=False, wear=[wear('sledhelmet', 'head', dy=0, o=[[0, 1], [BE, 1], [BE + 0.04, 0]])], entrance='none'),
    ico('bandage', 1240, 480, 190, at=a('He had bruises', 0.1), until=BE), ico('seatbelt', 1240, 520, 270, at=SB, sfx=[[SB, 'tick', 4]]),
    head('Bruises, and He Could Not See', a('He had bruises', -0.1), 'paper', until=BE - 0.005), head('But He Got Better!', BE, 'paper', 84, until=SB - 0.005), head('Hello, Seat Belts!', SB, size=92), source('US Air Force', SB),
], **OUT)
a = A('S42')
SM = a('They all do', -0.1); MK = a('They make the stop', -0.1)
F4 = [('A seat belt', 'belt', 'Seat Belt'), ('a pile of snow', 'pine', 'Snow'), ('a glass roof', 'glass', 'Glass'), ('a slope', 'slope', 'Slope')]
scene('S42', [
    place('test', '-'),
    *[X('card', 330 + 420 * i, 440, k=k, s=175, give=[[0, 0], [MK, 0], [a('the stop longer', 0.4), 1]], at=a(p, -0.1), sfx=[[a(p), ['appear', 'tick', 'jump', 'reveal'][i], 3]]) for i, (p, k, s) in enumerate(F4)], *[small(s, 330 + 420 * i, 640, a(p), 50) for i, (p, k, s) in enumerate(F4)],
    X('stretchbar', 960, 860, k=[[0, 0], [MK, 0], [a('the stop longer', 0.6), 1]], at=SM, sfx=[[MK, 'stretch', 4]]),
    head('All the Same Job', SM, 'paper', 84, until=MK - 0.005), head('They Make the Stop Longer!', MK),
], **OUT)
a = A('S43')
ND_, RL, FV = a("They don't land", -0.1), a('They roll!', -0.1), a('One hard hit', -0.1)
PLF = [('Feet', -0.1, 'aqua', 'Feet'), ('leg,', -0.1, 'cobalt', 'Calf'), ('leg,', 0.12, 'flamingo', 'Thigh'), ('hip,', -0.1, 'grape', 'Hip'), ('back.', -0.1, 'tangerine', 'Back')]
scene('S43', [
    place('meadow', 'peaks', lib='x008_', day=1, sx=1690),
    ch('bo', [[0, 520], [RL, 520], [a('back.', 0.2), 1180]], [[0, 740], [ND_, 830], [a('like a stick'), G], [1, G]], 320, [[0, 'happy'], [ND_, 'worried'], [RL, 'excited'], [FV, 'proud']], pose=[[0, 'armsUp'], [a('like a stick'), None], [RL, 'hug'], [FV, 'armsUp']], rot=[[0, 0], [RL, 0], [a('back.', 0.3), 360]], motion=[[0, 'float'], [a('like a stick'), 'idle']], entrance='none', hat=False, wear=[hat('bo', 'roundhelmet')], sfx=[[a('like a stick'), 'step', 3], [RL, 'jump', 3]]),
    X('chute', 520, [[0, 510], [ND_, 600], [a('like a stick'), 730]], s=60, open=[[0, 1], [a('like a stick'), 1], [RL, 0.1]], at=0, until=RL),
    *[dict(t='circle', x=420 + 150 * i, y=520, r=54, fill=c_, stroke='paper', w=7, at=a(p, d), sfx=[[a(p, d), 'tick', 2]]) for i, (p, d, c_, n_) in enumerate(PLF)], *[small(n_, 420 + 150 * i, 620, a(p, d), 44, 'ink') for i, (p, d, c_, n_) in enumerate(PLF)],
    head('Soldiers Train This Trick', a('Soldiers', -0.1), 'paper', until=ND_ - 0.005), head('Not Stiff Like a Stick...', ND_, 'paper', until=RL - 0.005), head('...They Roll!', RL, size=100, until=FV - 0.005), head('1 Hard Hit Becomes 5 Small Ones', FV),
], **OUT)
a = A('S44')
SH = a('But what happens', -0.1)
scene('S44', [
    sky(a, 'sun', v=[0][0], n=9, kind='snow', land=0.6, until=SH + 0.12), place('home', 'sofa', 'window', 'lamp', 'picture', sx=330, wx=330, at=SH),
    ch('ollie', [[0, 960], [1, 960]], [[0, 700], [a('can save you', -0.2), 930], [SH, 930], [SH + 0.05, G]], 330, [[0, 'worried'], [a('can save you'), 'happy'], [SH, 'thinking'], [a('very, very short'), 'scared']], pose=[[0, 'wide'], [a('can save you'), 'armsUp'], [SH, 'chin'], [a('very, very short'), 'hug']], motion=[[0, 'float'], [SH, 'idle']], entrance='none'),
    X('rug', RUG, 975, w=520, lift=0, at=SH + 0.05, ident='rug'),
    head('A Long, Soft Stop Can Save You', a('a long, soft', -0.1), 'paper', until=SH - 0.005), head('And a Very, Very Short One?', SH),
], **OUT)

# ================================================================ 6. The Tiny Fall
def trip(a, t0, t1, x0=640, x1=960, x2=1120):
    """Ollie walks to the rug, catches a foot and tips over like a tree: keys for x and rot."""
    return dict(x=[[0, x0], [max(0.01, t0 - 0.06), x0], [t0, x1], [t1, x2]], rot=[[0, 0], [t0, 0], [t1, 86]])
a = A('S45')
T0, T1 = a('And Ollie trips', -0.1), a('trips again', 0.8)
k = trip(a, T0, T1, x0=560)
scene('S45', [
    place('home', 'sofa', 'window', 'lamp', 'picture', sx=330, wx=330), X('rug', RUG, 975, w=520, lift=ramp(T0 - 0.05, T0), ident='rug'),
    ch('ollie', [[0, 560], [T0, 930], [T1, 1120]], G, 330, [[0, 'happy'], [T0, 'shocked'], [T1, 'scared']], pose=[[0, None], [T0, 'armsUp']], rot=k['rot'], entrance='none', sfx=[[T0, 'jump', 2], [T1, 'step', 4]]),
    head('Back to the Living Room', a('Back to', -0.1), 'paper', 80, until=T0 - 0.005), head('Not Again!', T0, size=104),
], **OUT)
a = A('S46')
TP, TT = a('But when you tip', -0.1), a('And the top moves', -0.1)
scene('S46', [
    place('home', 'window', 'lamp', wx=330),
    X('tree', 1360, 960, h=560, rot=0, at=TP, tilt=[[0, 0], [a('tip over', 0.1), 0], [a('like a tree', 0.9), 20], [TT, 30], [a('the fastest', 0.3), 84]], sfx=[[a('like a tree'), 'stretch', 2], [a('the fastest', 0.3), 'impact', 3]], nokey=True),
    ch('ollie', 600, G, 340, [[0, 'happy'], [TP, 'shocked'], [TT, 'scared']], pose=[[0, 'shrug'], [TP, 'armsUp']], rot=[[0, k['rot'][-1][1]], [a(0.8), 0], [a('tip over', 0.1), 0], [a('like a tree', 0.9), 20], [TT, 30], [a('the fastest', 0.3), 84]], motion=[[0, 'idle'], [TP, 'still']], entrance='none'),
    head('It Looks Like Nothing', a('It looks like', -0.1), 'paper', 80, until=TP - 0.005), head('You Tip Over Like a Tree', TP, 'paper', until=TT - 0.005), head('The Top Moves the Fastest!', TT),
], **OUT)
a = A('S47')
BI, NS, TS = a('at about the speed', -0.2), a("That's nothing", -0.1), a('But now, think', -0.1)
scene('S47', [
    place('home', 'window', wx=330),
    ch('ollie', [[0, 460], [1, 460]], G, 320, [[0, 'worried'], [NS, 'happy'], [TS, 'shocked']], pose=[[0, 'hug'], [NS, 'shrug'], [TS, 'point']], rot=[[0, 84], [0.0, 84], [a('his head', 0.6), 0]], entrance='none'),
    ico('bike', [[BI, 860], [1, 980]], 560, 240, at=BI, color='lemon', sfx=[[BI, 'move', 3]]), gauge([[BI, 0], [a('a bicycle', 0.3), 25]], a, y=660, at=BI),
    head('About the Speed of a Bicycle', BI, 'paper', until=NS - 0.005), dict(badge(980, 205, at=BI), until=NS - 0.005), head('Nothing, Next to the Sky!', NS, 'paper', until=TS - 0.005), head('But Think About the Stop!', TS), source('Our estimate', BI),
], **OUT)
a = A('S48')
FN, HU = a('So the head stops', -0.1), a('And that means', -0.1)
scene('S48', [
    place('test', '-', warm=1),
    X('stone', 960, 900, w=1100, at=0, hard=[[0, 0], [a('A hard floor'), 1]]), X('head', 960, [[0, 430], [a("It doesn't break"), 440], [FN, 470], [a('the head stops', 0.3), 706]], s=92, at=0.0, sfx=[[a('the head stops', 0.3), 'impact', 4]], ident='headx'),
    dict(t='line', x=1240, y=846, dx=0, dy=44, color='lemon', w=12, at=a('the width of a fingertip', -0.1)), small('A Fingertip!', 1430, 800, a('the width of a fingertip'), 58, 'lemon'), X('impact', 960, 860, k=ramp(HU, a('a huge force', 0.6)), at=HU, sfx=[[HU, 'big', 4]]),
    head("It Doesn't Bend or Break", a('A hard floor', -0.1), 'paper', until=FN - 0.005), head('It Stops in a Fingertip!', FN, 'paper', 80, until=HU - 0.005), head('A Huge Force, a Tiny Moment', HU), dict(badge(980, 205, at=HU)), source('Our estimate', FN),
], **OUT)
a = A('S49')
FO = a('than a whole forest', -0.2)
scene('S49', [
    place('home', 'window', 'lamp', wx=330, until=FO + 0.12), place('wood', '-', day=0.9, sx=1690, at=FO),
    ch('ollie', [[0, 560], [1, 560]], G, 320, [[0, 'worried'], [a('a harder stop'), 'shocked']], pose=[[0, 'hug'], [a('a harder stop'), 'wide']], entrance='none'), ch('bo', 1340, G, 330, [[0, 'happy'], [a('for Nicholas'), 'proud']], pose=[[0, 'wave']], at=FO + 0.03, **NICK),
    X('barrow', 860, 880, h=[[0, 0], [a('a harder stop', -0.2), 0], [a('a harder stop', 0.6), 440]], color='flamingo', at=a('a harder stop', -0.2), w=120, sfx=[[a('a harder stop'), 'rise', 4]]), X('barrow', 1060, 880, h=[[0, 0], [FO, 0], [a('a whole forest', 0.5), 150]], color='aqua', at=FO, w=120),
    head('A Harder Stop...', a('a harder stop', -0.2), 'paper', 88, until=FO - 0.005), head('...Than a Whole Forest!', FO, 'paper', 80), dict(badge(980, 205, at=a('a harder stop'))), source('Our estimate', a('a harder stop'), color='ink'),
], **OUT)
a = A('S50')
LS, SU = a('But the lesson', -0.1), a("It's how suddenly", -0.1)
scene('S50', [
    place('test', 'ruler', rx=1800),
    ch('stella', 480, G, 350, [[0, 'thinking'], [LS, 'happy'], [SU, 'excited']], pose=[[0, 'shrug'], [LS, None], [SU, 'armsUp']], at=a(0.1)),
    X('head', 960, 480, s=80, at=a('A head is not', -0.1), until=LS), ico('question', 1400, 480, 150, at=a('and a tiny moment', -0.1), until=LS),
    X('spring', 1240, 880, s=240, squash=[[0, 0], [SU, 0], [a('suddenly you stop', 0.2), 1]], at=LS + 0.01, flat=[[0, 0], [a('suddenly you stop', 0.2), 0], [a('suddenly you stop', 0.9), 1]], sfx=[[a('suddenly you stop', 0.3), 'impact', 4]]),
    head("It Isn't Quite the Same", a('Of course', -0.1), 'paper', until=LS - 0.005), head('Not How Far You Fall...', a("It's not how far", -0.1), 'paper', 80, until=SU - 0.005), head('...How Suddenly You Stop!', SU, size=80),
], **OUT)
a = A('S51')
BK, SX = a('falls are the biggest', -0.1), a('And about seven', -0.1)
scene('S51', [
    place('town', lib='x008_', sx=1720),
    X('barrow', 760, 900, h=[[0, 0], [a('After road'), 0], [a('After road', 0.8), 400]], color='cobalt', at=a('After road', -0.1), until=SX, w=220), small('Road Accidents', 760, 970, a('After road'), 46, 'ink', until=SX), X('barrow', 1200, 900, h=[[0, 0], [BK, 0], [a('the biggest', 0.8), 300]], color='flamingo', at=BK, until=SX, w=220, sfx=[[BK, 'rise', 3]]), small('Falls', 1200, 970, BK, 46, 'ink', until=SX),
    *[ch(['ollie', 'bo', 'tess', 'kiki', 'reggie', 'stella', 'ollie', 'bo', 'tess', 'kiki'][i], 240 + 160 * i, G, 210, [[0, 'happy'], [a('sixty or older'), 'thinking' if i < 7 else 'happy']], at=SX + 0.012 * i, **(dict(wear=[hat(['ollie', 'bo', 'tess', 'kiki', 'reggie', 'stella', 'ollie'][i], 'beanie', o=[[0, 0], [a('sixty or older', -0.2), 0], [a('sixty or older', 0.2), 1]]), wear('cane', 'body', dx=70, dy=20, o=[[0, 0], [a('sixty or older', -0.2), 0], [a('sixty or older', 0.2), 1]])]) if i < 7 else {})) for i in range(0)],
    X('elders', 960, 620, k=ramp(a('sixty or older', -0.6), a('sixty or older', 0.6)), at=SX, sfx=[[SX, 'appear', 3]]),
    head('You Can See It in the Numbers', a('you can see it', -0.1), 'paper', until=a('After road', -0.1)), head('No. 2 of All Deadly Accidents', BK, 'paper', until=SX - 0.005), head('7 in 10 Were 60 or Older', SX, 'paper', 80), source('WHO, Falls', BK),
], **OUT)

# ================================================================ 7. Three Reasons
a = A('S52')
W3, HG = a('There are three', -0.1), a('And Ollie is going', -0.1)
scene('S52', [
    place('home', 'sofa', 'window', 'lamp', sx=330, wx=330),
    ch('ollie', 700, G, 340, [[0, 'confused'], [W3, 'thinking'], [HG, 'shocked'], [a('Hello, Grandpa'), 'happy']], pose=[[0, 'shrug'], [W3, 'chin'], [HG, None], [a('Hello, Grandpa'), 'wave']], at=a(0.05),
       wear=[hat('ollie', 'beanie', o=[[0, 0], [HG + 0.03, 0], [HG + 0.07, 1]]), specs('ollie', o=[[0, 0], [HG + 0.08, 0], [HG + 0.12, 1]]), wear('cane', 'body', dx=86, dy=20, behind=False, o=[[0, 0], [HG + 0.13, 0], [HG + 0.17, 1]])], sfx=[[HG + 0.04, 'jump', 2], [HG + 0.1, 'tick', 2], [HG + 0.15, 'step', 2]]),
    *[X('num', 1140 + 240 * i, 560, n=i + 1, s=130, at=a('There are three', 0.3 * i), sfx=[[a('There are three', 0.3 * i), ['appear', 'tick', 'reveal'][i], 3]]) for i in range(3)],
    head('Why Are They So Dangerous?', a('But why', -0.1), 'paper', until=W3 - 0.005), head('3 Reasons', W3, 'paper', 92, until=a('Hello, Grandpa', -0.1)), head('Hello, Grandpa Ollie!', a('Hello, Grandpa'), size=88),
], **OUT)
a = A('S53')
TV, SC, FI = a('A hard knock', -0.1), a("And here's the scary", -0.1), a('At first, you can', -0.1)
scene('S53', [
    place('clinic', '-'),
    X('head', 640, 580, s=150, bleed=[[0, 0], [a('tear a tiny'), 0], [a('inside the skull'), 0.12], [1, 0.25]], rot=[[0, 0], [TV, 0], [a('A hard knock', 0.15), 10], [a('A hard knock', 0.4), -7], [a('A hard knock', 0.8), 0]], at=a('is the head', -0.3), sfx=[[a('A hard knock', 0.1), 'step', 4], [a('tear a tiny'), 'tick', 2]]),
    X('num', 1720, 300, n=1, s=80, at=a(0.1), sfx=[[a(0.1), 'appear', 2]]),
    ch('ollie', [[0, 1300], [a('You talk'), 1300], [a('you walk'), 1240], [a('and you make'), 1400], [1, 1400]], G, 330, [[0, 'worried'], [FI, 'happy'], [a('and you make'), 'excited']], pose=[[0, 'hug'], [FI, 'shrug'], [a('You talk'), 'wave'], [a('and you make'), 'armsUp']], at=a(0.2), **GRANDPA),
    head('1: The Head', a('Reason one', -0.1), 'paper', 88, until=TV - 0.005), head('A Tiny Blood Vessel Tears', TV, 'paper', until=SC - 0.005), head('The Scary Part...', SC, 'flamingo', 84, until=FI - 0.005), head('At First, You Feel Fine!', FI, size=80), source('NHS', TV),
], **OUT)
a = A('S54')
HL = a('And hours later', -0.1)
scene('S54', [
    place('clinic', '-'),
    X('head', 640, 580, s=150, bleed=[[0, 0.25], [1, 1]], at=0.0, sfx=[[0.1, 'rumble', 2]]),
    ch('ollie', 1400, G, 330, [[0, 'happy'], [a('and pressing'), 'worried'], [HL, 'tired'], [a('you collapse'), 'asleep']], pose=[[0, None], [a('and pressing'), 'hug']], rot=[[0, 0], [HL, 0], [a('you collapse'), 6], [min(1, a('you collapse', 0.7)), 84]], entrance='none', motion=[[0, 'idle'], [HL, 'still']], sfx=[[min(1, a('you collapse', 0.6)), 'step', 4]], **GRANDPA),
    head('Blood Presses on the Brain', a('blood is slowly', -0.2), 'paper', until=HL - 0.005), head('Hours Later: Collapse', HL, 'flamingo', 80), source('NHS', a('blood is slowly')),
], **OUT)
a = A('S55')
AF, GH = a('So after a knock', -0.1), a('Get help', -0.1); S5 = [('a bad headache', 'headache', 'Bad Headache'), ('or confusion', 'question', 'Confusion'), ('or feeling very', 'zzz', 'Very Sleepy')]
scene('S55', [
    place('clinic', '-'),
    ch('tess', 360, G, 320, [[0, 'happy'], [AF, 'thinking'], [GH, 'excited']], pose=[[0, 'armsUp'], [AF, None], [a('a bad headache'), 'point'], [GH, 'armsUp']], at=a(0.05), wear=[wear('stetho', 'body', dx=0, dy=0)]),
    ch('ollie', 1240, G, 320, [[0, 'happy']], pose=[[0, 'wave']], at=a('most people get', -0.3), until=AF, **GRANDPA), ico('heartframe', 1540, 480, 150, at=a('most people get'), until=AF, sfx=[[a('most people get'), 'reveal', 3]]),
    *[ico(k, 780 + 380 * i, 440, 170, at=a(p, -0.1), sfx=[[a(p), ['step', 'jump', 'appear'][i], 3]]) for i, (p, k, s) in enumerate(S5)], *[small(s, 780 + 380 * i, 620, a(p), 48) for i, (p, k, s) in enumerate(S5)],
    ico('phone', 1160, 820, 170, at=GH, rot=[[GH, 0], [a('Get help', 0.2), 14], [a('Get help', 0.45), -12], [a('Get help', 0.7), 12], [min(1, a('Get help', 0.95)), 0]], sfx=[[GH, 'tick', 4]]),
    head('Found Quickly? Most Get Better!', a('But if doctors', -0.1), 'paper', until=AF - 0.005), head('After a Knock on the Head...', AF, 'paper', until=GH - 0.005), head('Get Help, Right Away!', GH, size=88), source('NHS, Head injury', AF),
], **OUT)
a = A('S56')
RM, MD = a("So there's more room", -0.1), a('And many older', -0.1)
scene('S56', [
    place('clinic', '-'),
    X('head', 640, 580, s=150, gap=[[0, 0], [a('the brain shrinks', -0.1), 0], [RM, 1]], bleed=[[0, 0], [a('and for blood'), 0], [1, 0.7]], rot=[[0, 0], [RM, 0], [a('for it to move', 0.1), 9], [a('for it to move', 0.4), -8], [a('for it to move', 0.8), 0]], at=0.02, sfx=[[a('the brain shrinks'), 'glide_down', 3], [a('for it to move', 0.1), 'move', 2]]),
    ch('ollie', 1300, G, 330, [[0, 'neutral'], [RM, 'worried'], [MD, 'confused']], pose=[[0, None], [RM, 'hug'], [MD, 'reach']], at=a(0.1), **GRANDPA), ico('pill', 1560, 480, 160, at=a('take medicine', -0.1), sfx=[[a('take medicine'), 'tick', 3]]),
    head('The Brain Shrinks a Little', a('the brain shrinks', -0.3), 'paper', until=RM - 0.005), head('More Room to Move and Bleed', RM, 'paper', until=MD - 0.005), head('Some Pills Make You Bleed More', MD), source('NHS', RM),
], **OUT)
a = A('S57')
BR = a('And then, a fall', -0.1)
scene('S57', [
    place('clinic', '-'),
    X('honey', 620, 540, s=170, sparse=[[0, 0], [a('Over the years', 0.3), 0], [a('thin and weak', 0.3), 1]], at=a('is the bones', -0.2), until=BR, sfx=[[a('Over the years', 0.3), 'glide_down', 3]]), small('Inside a Bone', 620, 800, a('is the bones'), 52, until=BR),
    X('xray', 620, 520, kind='hip', s=250, crack=[[0, 0], [a('can break a hip', -0.1), 0], [a('can break a hip', 0.5), 1]], at=BR, sfx=[[a('can break a hip'), 'impact', 3]]),
    X('num', 1720, 300, n=2, s=80, at=a(0.1), sfx=[[a(0.1), 'appear', 2]]),
    ch('ollie', 1300, G, 330, [[0, 'worried'], [BR, 'scared']], pose=[[0, 'shrug'], [BR, 'hug']], at=a(0.2), **GRANDPA), ch('bo', 1590, G, 230, [[0, 'happy'], [a('would laugh'), 'excited']], pose=[[0, 'armsUp']], at=BR + 0.02),
    head('2: The Bones', a('Reason two', -0.1), 'paper', 88, until=a('Over the years', -0.1)), head('Bones Can Become Thin and Weak', a('Over the years'), 'paper', until=BR - 0.005), head('A Small Fall, a Broken Hip', BR, 'flamingo'), source('NIH, Osteoporosis', a('Over the years')),
], **OUT)
a = A('S58')
O5, OP = a('About one in five', -0.1), a("It's the operation", -0.1)
scene('S58', [
    place('clinic', 'bed', dx=1360),
    ch('ollie', 1240, [[0, 806], [1, 806]], 270, [[0, 'worried'], [O5, 'sad'], [OP, 'tired']], pose=[[0, 'hug'], [OP, None]], at=0.02, wear=[hat('ollie', 'beanie'), specs('ollie')]),
    X('fivepeople', 520, 620, k=ramp(a('who break a hip'), a('die within', 0.4)), s=100, at=O5, until=a('Often', -0.1), sfx=[[O5, 'appear', 3]]),
    ico('hospital', 420, 520, 160, at=OP, sfx=[[OP, 'tick', 3]]), X('calendar', 780, 520, s=140, n=[[0, 1], [a('the long weeks'), 1], [min(1, a('the long weeks', 1.6)), 30]], at=a('the long weeks', -0.1), sfx=[[a('the long weeks'), 'move', 3]]), small('The Operation', 420, 690, OP, 46), small('Weeks in Bed', 780, 690, a('the long weeks'), 46),
    head('Worse Than It Sounds', a('And a broken hip', -0.1), 'paper', 80, until=O5 - 0.005), head('About 1 in 5 Die Within a Year', O5, 'paper', until=a('Often', -0.1)), head("Often, It Isn't the Bone", a('Often'), 'paper'), source('Published hip fracture studies', O5),
], **OUT)
a = A('S59')
P4 = [('Weaker legs', 'legweak', 'Weaker Legs'), ('worse eyes', 'eyechart', 'Worse Eyes'), ('and pills', 'pill', 'Dizzy Pills')]
MF = a('And more falls', -0.1)
scene('S59', [
    place('clinic', '-', dx=1360),
    ch('ollie', 380, G, 320, [[0, 'worried'], [a('and pills'), 'confused'], [MF, 'scared']], pose=[[0, 'shrug'], [a('and pills'), 'hug'], [MF, 'armsUp']], rot=[[0, 0], [a('make you dizzy', -0.2), 0], [a('make you dizzy', 0.2), 9], [MF, -9], [a('And more falls', 0.6), 7], [1, 0]], at=a(0.1), **GRANDPA),
    *[ico(k, 800 + 380 * i, 480, 180, at=a(p, -0.1), sfx=[[a(p), ['step', 'tick', 'jump'][i], 3]]) for i, (p, k, s) in enumerate(P4)], *[small(s, 800 + 380 * i, 680, a(p), 48) for i, (p, k, s) in enumerate(P4)], X('num', 1720, 300, n=3, s=80, at=a(0.1), sfx=[[a(0.1), 'appear', 2]]),
    head('3: Falling Gets Easier', a('And reason three', -0.1), 'paper', 80, until=MF - 0.005), head('More Falls, More Bad Landings', MF), source('WHO', a('Weaker legs')),
], **OUT)
a = A('S60')
SKY, GP = a('The people who fell', -0.1), a('And Grandpa Ollie', -0.1)
scene('S60', [
    place('test', '-'),
    small('From the Sky', 420, 400, SKY, 54), X('stopbar', 640, 480, k=ramp(a('a long stop', -0.3), a('a long stop', 0.6)), w=1100, color='aqua', at=SKY, sfx=[[a('a long stop'), 'stretch', 4]]),
    small('In the Living Room', 420, 640, GP, 54), X('stopbar', 640, 720, k=ramp(a('a very short', -0.1), a('a very short', 0.15)), w=26, color='flamingo', at=GP, sfx=[[a('a very short'), 'step', 4]]),
    ch('ollie', 1500, G, 320, [[0, 'excited'], [GP, 'worried']], pose=[[0, 'armsUp'], [GP, 'shrug']], at=0.03, **GRANDPA), ch('stella', 1180, G, 320, [[0, 'happy'], [SKY, 'proud']], pose=[[0, None], [SKY, 'armsUp']], at=SKY, **VESNA),
    head('Mystery Solved!', a('mystery solved', -0.3), 'paper', 96, until=SKY - 0.005), head('A Long Stop...', SKY, 'paper', 88, until=GP - 0.005), head('...and a Very Short One', GP, size=80),
], **OUT)

# ================================================================ 8. The Falls We Don't Fear
a = A('S61')
PL_, BT_, FE = a('A fall from a plane', -0.1), a('A fall in the bath', -0.1), a('So we fear', -0.1)
scene('S61', [
    place('home', 'window', 'tv', wx=330, tx=1240),
    ch('ollie', 520, G, 320, [[0, 'worried'], [PL_, 'scared'], [BT_, 'confused'], [FE, 'thinking']], pose=[[0, 'hug'], [PL_, 'point'], [BT_, 'shrug'], [FE, 'chin']], at=a(0.05)),
    X('plane', [[PL_, 1130], [1, 1320]], 580, s=44, at=PL_, until=BT_, sfx=[[PL_, 'zap', 2]]), small('Breaking News!', 1240, 700, PL_, 36, 'ink', bg='lemon', until=BT_, hold=True), ico('bath', 1240, 604, 120, at=BT_, until=FE), dict(t='strike', x=1240, y=604, s=130, at=a("isn't.", -0.05), until=FE, sfx=[[a("isn't."), 'tick', 3]]), X('plane', 1240, 590, s=44, at=FE + 0.005),
    head('Scared of the Wrong Falls!', a("we're scared", -0.3), 'paper', 76, until=PL_ - 0.005), head('On Every News Channel', PL_, 'paper', 80, until=BT_ - 0.005), head('Never on the News', BT_, 'paper', 80, until=FE - 0.005), head('We Fear the Sky, Trust the Floor', FE),
], **OUT)
a = A('S62')
BO_ = a('And the tricks', -0.1)
scene('S62', [
    place('home', 'sofa', 'window', 'lamp', sx=330, wx=330),
    ch('ollie', 760, G, 340, [[0, 'worried'], [a('good news'), 'excited'], [BO_, 'tired'], [a('wonderfully boring', 0.4), 'happy']], pose=[[0, None], [a('good news'), 'armsUp'], [BO_, 'shrug']], entrance='none', **GRANDPA),
    *[X('num', 1140 + 240 * i, 560, n=i + 1, s=110, at=a('Many of those', 0.2 * i), until=a('never have', 0.12 * i), nokey=True) for i in range(0)], ico('tick', 1340, 540, 220, at=a('never have to', -0.1), sfx=[[a('never have to'), 'reveal', 4]]),
    head('The Good News!', a("But here's", -0.1), 'paper', 92, until=a('Many of those', -0.1)), head('Many Falls Never Have to Happen', a('Many of those'), 'paper', until=BO_ - 0.005), head('Wonderfully Boring Tricks', BO_), source('US National Institute on Aging', a('Many of those')),
], **OUT)
a = A('S63')
TC, EY, PI_ = a('Tai chi', -0.1), a('Get your eyes', -0.1), a('Ask a doctor', -0.1)
scene('S63', [
    place('meadow', 'peaks', lib='x008_', day=1, sx=1690),
    *[ch(w, x, G, 310, [[0, 'happy'], [TC, 'proud'], [EY, 'happy']], pose=[[0, 'armsUp'], [TC, 'reach'], [a('Tai chi', 0.8), 'wide'], [EY, 'point'], [PI_, 'reach']], at=0.02 + 0.03 * i, rot=[[0, 0], [TC, -5], [a('Tai chi', 0.8), 6], [EY, 0]], **k) for i, (w, x, k) in enumerate((('ollie', 380, dict(wear=[hat('ollie', 'beanie'), specs('ollie')])), ('stella', 720, dict(hat=False, wear=[specs('stella')])), ('reggie', 1060, dict(hat=False, wear=[hat('reggie', 'softcap')]))))],
    ico('taichi', 1440, 470, 180, at=TC, until=EY, sfx=[[TC, 'glide_up', 3]]), ico('eyechart', 1440, 470, 190, at=EY, until=PI_, sfx=[[EY, 'tick', 3]]), ico('pill', 1440, 470, 190, at=PI_, sfx=[[PI_, 'jump', 3]]),
    head('Train Your Legs and Balance', a('Train your legs', -0.1), 'paper', until=TC - 0.005), head('Tai Chi!', TC, size=92, until=EY - 0.005), head('Get Your Eyes Checked', EY, 'paper', 80, until=PI_ - 0.005), head('Ask About Dizzy Pills', PI_, 'paper', 80), source('US National Institute on Aging', a('Train your legs')),
], **OUT)
a = A('S64')
HN, RL_, LG_ = a('Put a handle', -0.1), a('Put rails', -0.1), a('And turn on', -0.1)
scene('S64', [
    place('home', 'window', 'lamp', 'sofa', sx=330, wx=330, until=HN + 0.1), X('rug', 1180, 975, w=520, roll=[[0, 0], [a('get rid of', 0.1), 0], [a('loose rugs', 0.5), 1]], at=0.0, until=HN, ident='rug', sfx=[[a('get rid of', 0.2), 'move', 3]]),
    place('bath', 'tub', bar=ramp(a('a handle', -0.1), a('a handle', 0.4)), shine=[[0, 0], [a('a handle', 0.2), 1], [1, 0.4]], tx=1460, bx=1200, at=HN, until=RL_ + 0.1),
    place('stairway', rails=ramp(a('Put rails', 0.3), a('on the stairs', 0.5)), light=ramp(a('turn on', 0.1), a('turn on', 0.4)), lx=560, at=RL_),
    ch('ollie', [[0, 700], [a('loose rugs'), 760], [HN, 820], [RL_, 820], [a('Put rails', 0.5), 760]], G, 330, [[0, 'worried'], [HN, 'amazed'], [RL_, 'happy'], [LG_, 'proud']], pose=[[0, 'point'], [HN, 'reach'], [LG_, 'armsUp']], entrance='none', sfx=[[a('a handle', 0.2), 'reveal', 3], [a('Put rails', 0.3), 'stretch', 3], [a('turn on', 0.1), 'tick', 4]], **GRANDPA),
    head('Bye-Bye, Loose Rugs!', a('get rid of', -0.2), 'paper', 84, until=HN - 0.005), head('A Handle in the Shower', HN, 'paper', 80, until=RL_ - 0.005), head('Rails on the Stairs', RL_, 'paper', 84, until=LG_ - 0.005), head('Lights On!', LG_, size=100), source('US National Institute on Aging', a('get rid of')),
], **OUT)
a = A('S65')
MV = a('But we think', -0.1)
scene('S65', [
    place('bath', 'tub', 'mirror', bar=1, shine=[[0, 0.2], [MV, 0.2], [a('have saved', 0.2), 1]], tx=1460, bx=1200),
    ch('ollie', 820, G, 340, [[0, 'happy'], [a('a movie'), 'thinking'], [MV, 'proud'], [a('have saved'), 'love']], pose=[[0, 'reach'], [a('a movie'), 'shrug'], [MV, 'reach']], entrance='none', **GRANDPA),
    X('clapper', 1200, 340, s=110, at=a('a movie', -0.1), until=MV, sfx=[[a('a movie'), 'tick', 4]]), ico('ribbon', 1200, 330, 120, at=a('have saved', -0.1), sfx=[[a('have saved'), 'reveal', 4]]),
    head('"The Shower Handle": the Movie?', a('a movie', -0.4), 'paper', until=MV - 0.005), head('The Quiet Hero!', MV, size=96),
], **OUT)

# ================================================================ 9. The Long Stop and the Short Stop
a = A('S66')
SO = a('If something gives', -0.1)
scene('S66', [
    sky(a, '-', v=80, n=9),
    *[ch(w, 330 + 420 * i, 850 + 20 * (i % 2), 300, [[0, 'happy'], [a('yes!', -0.1), 'excited'], [SO, 'proud']], pose=[[0, 'wide'], [a('yes!', -0.1), 'armsUp'], [SO, 'wave']], at=0.02 + 0.02 * i, motion='float', entrance='float', **k) for i, (w, n, k) in enumerate(SV)],
    *[X('card', 330 + 420 * i, 420, k=['pine', 'glass', 'leaf', 'slope'][i], s=150, give=ramp(SO, min(1, a('If something gives', 1.2))), at=a('Very, very', 0.18 * i), sfx=[[a('Very, very', 0.18 * i), ['appear', 'reveal', 'tick', 'jump'][i], 3]]) for i in range(4)],
    head('Survive the Worst Fall?', a('can you survive', -0.2), 'paper', 80, until=a('Very, very', -0.1)), head('Very Rarely, Yes!', a('Very, very'), size=88, until=SO - 0.005), head('With a Long, Soft Stop', SO, 'paper', 80),
], **OUT)
a = A('S67')
NOR = a('Because the floor', -0.1)
scene('S67', [
    place('home', 'window', 'lamp', 'sofa', sx=330, wx=330),
    ch('ollie', [[0, 760], [a('a tiny fall'), 900], [1, 960]], G, 330, [[0, 'happy'], [a('a tiny fall', -0.1), 'shocked'], [a('Sadly'), 'sad']], pose=[[0, None], [a('a tiny fall', -0.1), 'armsUp'], [NOR, 'shrug']], rot=[[0, 0], [a('a tiny fall', -0.1), 0], [a('a tiny fall', 0.3), 16], [a('Sadly'), 0]], entrance='none', **GRANDPA),
    X('rug', RUG, 975, w=520, lift=[[0, 0], [a('a tiny fall', -0.2), 0], [a('a tiny fall', 0.2), 1], [1, 0.8]], at=0, ident='rug'),
    head('And a Tiny Fall?', a('And can', -0.1), 'paper', 88, until=a('Sadly', -0.1)), head('Sadly, Yes', a('Sadly'), 'flamingo', 92, until=NOR - 0.005), head('The Floor Gives No Room', NOR, 'paper', 80),
], **OUT)
a = A('S68')
LV, RGQ = a('Tell them you love', -0.1), a('And then, ask', -0.1)
scene('S68', [
    place('home', 'window', 'lamp', wx=330),
    ch('bo', 520, G, 330, [[0, 'happy'], [LV, 'love'], [RGQ, 'thinking']], pose=[[0, 'wave'], [LV, 'hug'], [RGQ, 'point']], at=a(0.05)), ico('phone', 760, 600, 150, at=a('call your', -0.1), rot=[[a('call your'), 0], [a('call your', 0.25), 14], [a('call your', 0.5), -12], [a('call your', 0.8), 0]], sfx=[[a('call your'), 'tick', 4]]),
    ch('ollie', 1420, G, 330, [[0, 'happy'], [LV, 'love'], [RGQ, 'shocked'], [1, 'happy']], pose=[[0, 'wave'], [LV, 'armsUp'], [RGQ, 'shrug']], at=a('your grandparents'), **GRANDPA), X('hearts', 960, 640, at=LV, until=RGQ, sfx=[[LV, 'reveal', 3]]), X('rug', 1080, 975, w=420, lift=[[RGQ, 0], [a('about that rug'), 1]], at=RGQ, ident='rug', sfx=[[a('about that rug'), 'jump', 3]]),
    head('Call Your Grandparents!', a('call your', -0.2), 'paper', 84, until=LV - 0.005), head('Tell Them You Love Them', LV, 'paper', 80, until=RGQ - 0.005), head('...and Ask About That Rug', RGQ, size=80),
], **OUT)
end_screen('S69', who=('stella', 'ollie', 'bo'))
end_sky()

# ---------------------------------------------------------------- write
ENDS = {}     # where the clouds of each scene are when it ends


def sky_flows():
    """The clouds go on where the last scene left them, and the ground and the daylight move instead of jumping."""
    E = lambda q: 4 * q ** 3 if q < 0.5 else 1 - (-2 * q + 2) ** 3 / 2
    def kv(v, p):
        if not isinstance(v, list): return v
        if p <= v[0][0]: return v[0][1]
        for (a0, x), (b0, y) in zip(v, v[1:]):
            if p <= b0: return x + (y - x) * E((p - a0) / max(1e-6, b0 - a0))
        return v[-1][1]
    off = tim = 0; last = None; ENDS.clear()
    for sc in sk.S:
        airs = [e for e in sc['els'] if e and e['t'] in ('x009_air2', 'x009_desert', 'x009_road')]; sec = sk.secs(sc['id'])
        for e in airs:
            if last is not None and e['ident'] == last['ident'] and not sk.WIN[sc['id']]['first'] and not e.get('at'):
                e['o0'], e['t0'] = round(off), round(tim, 2)
                for k, d0 in (('land', 0), ('day', 1)):
                    a0, b0 = kv(last.get(k, d0), 1), kv(e.get(k, d0), 0)
                    if k == 'land' and a0 and 'land' not in e: e['kind'] = last.get('kind', 'fields')
                    if abs(a0 - b0) > 0.02 and (k != 'land' or not a0 or last.get('kind', 'fields') == e.get('kind', 'fields')):
                        q = 1.2 / sec; e[k] = [[0, a0], [round(q, 4), kv(e.get(k, d0), q)]] + ([z for z in e[k] if z[0] > q] if isinstance(e.get(k), list) else [])
            else: e['o0'], e['t0'] = 0, 0
        e = airs[-1] if airs else None
        if e:
            m = e.get('m', 1); mean = sum(kv(m, (i + 0.5) / 40) for i in range(40)) / 40
            off, tim = e['o0'] + e.get('v', 300) * sec * mean, e['t0'] + sec; ENDS[sc['id']] = dict(ident=e['ident'], o0=round(off), t0=round(tim, 2), m=kv(m, 1))
        last = e if e and (e.get('until') or 1) >= 1 else None


sky_flows()
finish_places()
for sc in sk.S:                                          # a start at or under 0.01 gets the engine's entrance delay, and the land would jump at the next scene
    for e in sc['els']:
        if e['t'] in ('x009_air2', 'x009_desert', 'x009_road') and 0 < (e.get('at') or 0) <= 0.01: e['at'] = 0.0101
for prev, cur in zip(sk.S, sk.S[1:]):                    # the old sky under an opening circle goes on from where it was
    o, q = cur['els'][0], ENDS.get(prev['id'])
    if q and o.get('ident') == q['ident'] and o.get('until'): o.update(o0=q['o0'], t0=q['t0'], m=q['m'])
merge_captions([
    ('S10', "But That", "He Isn't", "But He Isn't Falling\nThrough Nothing"),
    ('S22', 'He Wakes Up!', 'A Hurt Knee', 'Awake! A Hurt Knee, Some Bruises'),
    ('S35', "Falling Doesn't", 'Some Do It', "Falling Doesn't Hurt. It's Fun!"),
    ('S63', 'Train Your', 'Tai Chi', 'Train Your Balance: Tai Chi!'),
])
fit_captions()
finish_checked(expect=[f'S{i:02d}' for i in range(1, 70)])
