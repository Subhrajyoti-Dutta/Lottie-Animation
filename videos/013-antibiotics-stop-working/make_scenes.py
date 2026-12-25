"""Writes scenes.json for video 013 (what if antibiotics stopped working). Times are fractions of each scene.

Run: python3 videos/013-antibiotics-stop-working/make_scenes.py
Every action is timed to the narrator's word with a('phrase') (from narration/timing.json, so a re-recorded narration
re-times everything). Every scene happens in a drawn place (places.tsx). Real people are played by the cast, with name tags.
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

# ---------------------------------------------------------------- costumes
HAT = {'stella': (96, 30), 'bo': (72, 70), 'reggie': (54, 50), 'ollie': (80, 54), 'kiki': (70, 26), 'tess': (104, 34)}
FACE = {'stella': 144, 'bo': 122, 'reggie': 108, 'ollie': 128, 'kiki': 130, 'tess': 158}


def hat(who, t, extra=1.0, dy=0):
    b, hw = HAT[who]
    return dict(t='x013_' + t, at='head', dy=b - 70 + dy, scale=round(max(hw, 34) / 50 * 1.15 * extra, 3))


def specs(who): return dict(t='x013_specs', at='face', dy=FACE[who] - 126)
def neck(who, t, dy=20, **k): return dict(t='x013_' + t, at='face', dy=FACE[who] - 120 + 52 + dy, **k)


TENNIS = dict(hat=False, wear=[hat('kiki', 'tcap'), dict(t='x013_racket', at='body', dx=118, dy=30, scale=0.9)])   # Kiki; Calvin is Kiki too
PRES = dict(hat=False, wear=[neck('reggie', 'tie', 10, kind='long')])
GUARD = dict(hat=False, wear=[hat('ollie', 'bobby', 0.9)])
ALBERT = dict(hat=False, wear=[hat('bo', 'bobby', 0.9)])
GOWN = lambda who: dict(hat=False, wear=[dict(t='x013_gown', at='body', dy=6, scale=0.9)])
SURGEON = dict(hat=False, wear=[hat('kiki', 'surg', 1.25), neck('kiki', 'stetho', 14)])
DOC = dict(wear=[neck('tess', 'stetho', 14)])                                       # Tess is the doctor
SCARF = dict(wear=[neck('stella', 'scarf', 26)])                                    # Stella's sore throat
FLEMING = dict(hat=False, wear=[specs('reggie'), neck('reggie', 'tie', 6, color='flamingo'), dict(t='x013_coat', at='body', dy=8, scale=0.9)])
COAT = lambda who, sc=0.9: dict(hat=False, wear=[dict(t='x013_coat', at='body', dy=10, scale=sc)])
TOM = dict(hat=False, wear=[hat('reggie', 'sunhat')])
STEFF = dict(hat=False, wear=[specs('kiki')])
COLD = dict(hat=False, wear=[hat('tess', 'beanie', 1.1)])

# ---------------------------------------------------------------- helpers
OUT = dict(floor=False)     # every place brings its own ground
G = 960                     # where the cast stands


def X(name, x, y, **k): return dict(t=k.pop('lib', 'x013_') + name, x=x, y=y, enter=k.pop('enter', 'fade'), **k)
def pic(which, x, y, **k): return X('pic', x, y, pic=which, **k)
def place(name, *items, **k):
    """A full-frame place; items: the furniture to draw (none given = the place's usual furniture, '-' = none)."""
    if items: k['items'] = [i for i in items if i != '-']
    lib = k.pop('lib', 'x013_'); return dict(t=lib + name, x=960, y=540, ident=k.pop('ident', 'place-' + name), enter='iris', **k)
def home(*items, **k): return place('home', *(items or ('window', 'lamp')), lib='x009_', **dict(dict(wx=330), **k))
def lab(*items, **k): return place('lab', *(items or ('window', 'shelf')), lib='x008_', **k)
def small(s, x, y, at=0, size=46, color='paper', **k): return tx(s, x, y, size, color, at=at, **k)
def head(s, at=0, color='lemon', size=76, y=120, **k):
    """Heading, kept clear of the chapter label on the left."""
    return tx(s, k.pop('x', 980), y, min(size, int(980 / (0.53 * max(map(len, s.split('\n')))))), color, at=at, **k)
def name(s, x, at, y=1022, **k): return name_tag(s, x, y, at=at, **k)
def thing(k, x, y, s=200, **q): return X('thing', x, y, k=k, s=s, **q)
def strike(x, y, s, at, **k): return dict(t='strike', x=x, y=y, s=s, at=at, sfx=[[at, 'tick', 3]], **k)
def ramp(p, q, v0=0, v1=1): return [[p, v0], [q, v1]]
def source(s, at, **k): return dict(cap(s, at=at), **k)
def bed(who, x, y, exprs, h=300, color='cobalt', at=None, wear=None, until=None, blanket=True, **k):
    """Somebody sitting up in a hospital bed: bed, person, blanket on top."""
    t = {**({'at': at} if at is not None else {}), **({'until': until} if until is not None else {})}
    return [pic('cot', x, y, **t), ch(who, x - 130, y + 66, h, exprs, entrance='none', **{**t, **(wear or {}), **k}), pic('blanket', x + 20, y + 34, color=color, **t)]


# ================================================================ 1. The Blister
a = A('S01')
OU = a('ouch', -0.1)
scene('S01', [
    place('courtyard', ball=[[0, 1], [a('no socks'), 1], [OU, 0], [1, 0]]),
    X('shoe', 1230, 560, s=520, blister=ramp(OU, a('ouch', 0.5)), at=a('New shoes', -0.1), sfx=[[a('New shoes'), 'appear', 4], [OU, 'jump', 5]]),
    ch('kiki', 620, G, 330, [[0, 'happy'], [a('New shoes'), 'proud'], [OU, 'shocked'], [a('No big deal'), 'happy']], pose=[[0, 'wave'], [a("She's playing"), 'armsUp'], [a('New shoes'), 'point'], [OU, 'armsUp'], [a('No big deal'), 'shrug']], entrance='none', **TENNIS),
    head('New Shoes, No Socks...', a('New shoes', -0.1), 'paper', 88, until=OU - 0.005), head('Ouch! A Blister', OU, size=110),
], **OUT)
a = A('S02')
WK = a('And one week', -0.1)
scene('S02', [
    place('courtyard', ball=[[0, 0], [a('He was playing', -0.2), 0], [a('He was playing', 0.3), 1], [WK, 1], [a('And one week', 0.4), 0]]),
    ch('kiki', 620, G, 330, [[0, 'happy'], [a('just like that'), 'confused'], [a('He was playing'), 'excited'], [WK, 'sad']], pose=[[0, None], [a('He was playing'), 'armsUp'], [WK, None]], entrance='none', **TENNIS),
    name('Calvin, 16', 620, a('Calvin', -0.1)),
    X('shoe', 1230, 560, s=520, blister=1, infect=ramp(WK, a('he was dead')), sfx=[[WK, 'fear', 4]]),
    head('A Hundred Years Ago', a(0.2), 'paper', 92, until=WK - 0.005), head('One Week Later, He Was Dead', WK, 'flamingo', 84),
], **OUT)
a = A('S03')
CO = a("And he couldn't", -0.1)
scene('S03', [
    place('white', eve=ramp(CO, min(1, a('from a blister', 0.3)))),
    ch('reggie', 620, G, 340, [[0, 'proud'], [CO, 'sad']], pose=[[0, 'hips'], [CO, None]], at=a(0.15), **PRES), name('The President', 620, a('the President', -0.1)),
    head('The Most Powerful Man', a('The most powerful', -0.1), 'paper', 88, until=CO - 0.005), head("Couldn't Save His Son", CO, 'flamingo', 96),
], **OUT)
a = A('S04')
AB = a('Today, a doctor', -0.1)
scene('S04', [
    place('blood', germs=ramp(a('because bacteria'), a('blood', 0.5)), kill=ramp(a('antibiotics'), min(1, a('very likely', 0.8))), sfx=[[a('because bacteria'), 'fear', 4], [a('antibiotics'), 'reveal', 4]]),
    *[X('pill', [[a('antibiotics', -0.3 + 0.12 * i), -120], [min(1, a('antibiotics', 1.6 + 0.12 * i)), 1100 + 170 * (i % 4)]], 380 + 105 * i, s=54, seed=i, color=('lemon', 'aqua', 'grape', 'tangerine')[i % 4], at=a('antibiotics', -0.3 + 0.12 * i)) for i in range(5)],
    ch('tess', 420, G, 330, [[0, 'thinking'], [a('because bacteria'), 'worried'], [AB, 'happy'], [a('And he would'), 'proud']], pose=[[0, None], [a('because bacteria'), 'point'], [AB, 'reach'], [a('And he would'), 'armsUp']], at=a(0.2), **DOC),
    head('Bacteria in His Blood', a('because bacteria', -0.1), 'paper', 88, until=AB - 0.005, y=215), head("Today, He'd Be Fine!", a('And he would', -0.1), size=100, y=215),
], **OUT)
a = A('S05')
ST = a('stopped working', -0.1)
scene('S05', [
    home('window'),
    *[X('pill', 840 + 210 * (i % 5), 420 + 210 * (i // 5), s=74, seed=i, color=('flamingo', 'aqua', 'grape', 'lemon', 'tangerine')[(i * 2) % 5], dead=ramp(ST + 0.012 * ((i * 7) % 15), min(1, ST + 0.012 * ((i * 7) % 15) + 0.09)), at=a('antibiotics', -0.5) + 0.006 * i, sfx=[[a('antibiotics', -0.4), 'appear', 4], [ST, 'glide_down', 4]] if i == 0 else None) for i in range(15)],
    ch('ollie', 480, G, 330, [[0, 'confused'], [a('What if'), 'thinking'], [ST, 'shocked'], [a('Everywhere'), 'scared']], pose=[[0, None], [a('What if'), 'chin'], [ST, 'armsUp'], [a('Everywhere'), 'hug']], at=a(0.15)),
    head('What If Antibiotics...', a('What if', -0.1), 'paper', 92, until=ST - 0.005), head('...Stopped Working Tomorrow?', ST, 'flamingo', 84),
], **OUT)

# ================================================================ 2. The Rules of the Game
a = A('S06')
HA = a('And most of them', -0.1)
scene('S06', [
    place('germland'),
    *[X('germ', x, y, r=[[0, 0], [a(0.6 + 0.15 * j), rr_]], color=c, seed=j, shape=sh_, at=a(0.1 + 0.15 * j), until=a('On your phone', -0.5)) for j, (x, y, rr_, c, sh_) in enumerate(((980, 420, 90, 'aqua', 'rod'), (1400, 560, 110, 'flamingo', 'rod'), (1010, 720, 70, 'lemon', 'ball'), (1700, 380, 60, 'grape', 'comma'), (1640, 760, 72, 'tangerine', 'rod')))],
    pic('phone', 960, 560, s=120, at=a('On your phone', -0.2), sfx=[[a('On your phone', -0.2), 'appear', 4]]), pic('nose', 1430, 560, s=120, at=a('In your nose', -0.2), sfx=[[a('In your nose', -0.2), 'move', 4]]),
    *[X('germ', x, y, r=[[a(w, 0.1 + 0.1 * j), 0], [a(w, 0.6 + 0.1 * j), 40]], color=c, seed=j, shape=s, at=a(w, 0.1 + 0.1 * j)) for w, x0 in (('On your phone', 960), ('In your nose', 1430)) for j, (x, y, c, s) in enumerate(((x0 - 60, 480, 'aqua', 'rod'), (x0 + 50, 590, 'flamingo', 'rod'), (x0 - 40, 690, 'lemon', 'ball')))],
    ch('ollie', 480, G, 330, [[0, 'thinking'], [a("They're tiny"), 'amazed'], [a('On your phone'), 'shocked'], [HA, 'happy'], [a('Hello'), 'excited']], pose=[[0, 'chin'], [a('On your phone'), 'armsUp'], [HA, None], [a('Hello'), 'wave']], at=a(0.1)),
    head('Bacteria!', a('Bacteria', -0.1), 'paper', 120, until=HA - 0.005), head('Most of Them Are Harmless', HA, size=84),
], **OUT)
a = A('S07')
AN = a('And antibiotics', -0.1)
scene('S07', [
    place('germland'),
    X('crowd', 1180, 660, n=16, w=1000, h=430, r=44, nsurv=0, color='red', frame=False, kill=ramp(a('And antibiotics', 0.5), a('stop them', 0.5)), pills=ramp(a('And antibiotics', 0.2), min(1, a('stop them', 0.9))), at=a(0.05), sfx=[[a(0.3), 'fear', 4], [a('stop them'), 'reveal', 5]]),
    X('pill', 1180, 600, s=[[a('stop them', 0.5), 0], [min(1, a('stop them', 1.0)), 150]], at=a('stop them', 0.5)),
    ch('ollie', 480, G, 330, [[0, 'worried'], [AN, 'amazed'], [a('stop them'), 'excited']], pose=[[0, 'hug'], [AN, 'point'], [a('stop them'), 'armsUp']], entrance='none'),
    head('Some Are Trouble', a(0.2), 'flamingo', 100, until=AN - 0.005), head('Antibiotics Stop Them', AN, size=92),
], **OUT)
a = A('S08')
CD = a('So a cold', -0.1)
scene('S08', [
    home('window'), *[X('virus', 1010 + 210 * i, 480 + 130 * (i % 2), r=74, seed=i, at=a('viruses', -0.4 + 0.12 * i), sfx=[[a('viruses'), 'appear', 3]] if i == 0 else None) for i in range(4)],
    X('pill', [[a('viruses', 0.2), 700], [a('viruses', 0.9), 1190], [a('viruses', 1.5), 1080]], [[a('viruses', 0.9), 540], [a('viruses', 1.5), 800], [CD, 840]], s=70, dead=ramp(a('viruses', 0.9), a('viruses', 1.4)), at=a('viruses', 0.2), sfx=[[a('viruses', 0.9), 'jump', 5]]),
    ch('stella', 560, G, 330, [[0, 'neutral'], [a('viruses'), 'confused'], [CD, 'tired'], [a('Nothing changes'), 'neutral']], pose=[[0, None], [CD, 'hug'], [a('Nothing changes'), 'shrug']], at=a(0.15), **SCARF), thing('tissue', 800, 900, 150, at=CD),
    head('They Never Worked on Viruses', a(0.2), 'paper', 80, until=CD - 0.005), head('Colds and Flu: No Change', CD, size=88),
], **OUT)
SHELF3 = (('soap', 700, 'Soap', 'aqua'), ('syringe', 1080, 'Vaccines', 'grape'), ('tap', 1460, 'Clean Water', 'cobalt'))
a = A('S09')
MT = a('Remember that', -0.1)
scene('S09', [
    home('window'),
    *[thing(k, x, 470, 300, act=1, at=a(w, -0.2), sfx=[[a(w, -0.2), s, 4]]) for (k, x, _, _), w, s in zip(SHELF3, ('soap still', 'Vaccines', 'Clean water'), ('appear', 'reveal', 'glide_down'))],
    *[small(s, x, 775, a(w, -0.1), 56) for (_, x, s, _), w in zip(SHELF3, ('soap still', 'Vaccines', 'Clean water'))],
    ch('tess', 400, G, 320, [[0, 'happy'], [MT, 'excited']], pose=[[0, None], [a('soap still'), 'point'], [MT, 'armsUp']], at=a(0.1), **DOC),
    head('These Still Work', a('soap still', -0.1), 'paper', 100, until=MT - 0.005), head('Remember These 3!', MT, size=100),
], **OUT)
a = A('S10')
CK = a('Click', -0.1)
scene('S10', [
    home(), pic('switch', 1100, 540, s=165, k=ramp(CK, min(1, a('Click', 0.35)), 1, 0), at=a(0.1), sfx=[[CK, 'impact', 6]]),
    X('pill', 1460, 540, s=120, dead=ramp(CK, min(1, a('Click', 0.7))), at=a("let's switch", -0.1)),
    ch('ollie', [[0, 480], [a("let's switch"), 480], [CK, 760]], G, 330, [[0, 'neutral'], [a("let's switch"), 'worried'], [CK, 'shocked']], pose=[[0, None], [a("let's switch"), 'reach'], [min(1, a('Click', 0.4)), 'armsUp']], at=a(0.1)),
    head('Ready?', a(0.1), 'paper', 130, until=a("let's switch", -0.1) - 0.005), head('Antibiotics Off', a("let's switch", -0.1), 'flamingo', 110),
], **OUT)

# ================================================================ 3. Day 1: The Hospital
a = A('S11')
NO = a("It's a normal", -0.1)
scene('S11', [
    place('theatre', 'table', 'monitor'),
    ch('bo', 460, G, 320, [[0, 'happy'], [a('needs a new'), 'worried'], [NO, 'happy']], pose=[[0, 'wave'], [a('needs a new'), 'hug'], [NO, None]], at=a('Bo', -0.4), **GOWN('bo')),
    pic('hip', 1180, 450, s=105, k=ramp(NO, a('Doctors', 0.2)), at=a('needs a new', -0.1), sfx=[[a('needs a new'), 'appear', 4], [NO, 'reveal', 4]]),
    ch('kiki', 780, G, 320, [[0, 'happy'], [a('Doctors do'), 'proud']], pose=[[0, 'wave'], [a('Doctors do'), 'hips']], at=NO, entrance='peek', **SURGEON),
    head('Day 1', a(0.1), size=130, until=a('needs a new', -0.1) - 0.005), head('A New Hip', a('needs a new', -0.1), 'paper', 110, until=a('Doctors', -0.1) - 0.005), head('A Normal Operation', a('Doctors', -0.1), size=92),
], **OUT)
a = A('S12')
BF, GU = a('So before', -0.1), a("They're like", -0.1)
scene('S12', [
    place('gate', germs=ramp(a('open door', -0.8), a('So before', 1.2)), stop=1, open=[[0, 0], [a('open door', -0.4), 0], [a('open door', 0.4), 1], [GU, 1], [a('a guard', 0.4), 0]], back=ramp(GU, min(1, a('at the door', 0.6)), 0, 4.8), sfx=[[a('open door'), 'move', 4], [GU, 'impact', 4]]),
    X('pill', [[BF, 760], [GU, 960]], [[BF, 330], [a('antibiotics'), 440], [GU, 560]], s=70, color='cobalt', at=BF, until=GU + 0.02),
    ch('ollie', 960, G, 330, [[GU, 'proud'], [min(1, a('at the door')), 'happy']], pose=[[GU, 'hips'], [a('at the door', -0.2), 'pointL']], at=GU, entrance='peek', **GUARD),
    head('Every Cut Is an Open Door', a('every cut', -0.1), 'paper', 64, x=700, y=215, until=GU - 0.005), head('Antibiotics: the Guard', GU, size=72, x=700, y=215),
], **OUT)
a = A('S13')
GD = a('The operation', -0.1); SI = a('And Bo can', -0.1)
scene('S13', [
    place('gate', germs=ramp(a('is asleep', -0.2), a('And Bo can', 0.6)), open=ramp(a('is asleep'), a('is asleep', 0.7)), sfx=[[a('is asleep'), 'glide_down', 4], [SI, 'fear', 5]]),
    ch('ollie', 960, G, 330, [[0, 'tired'], [a('is asleep', -0.2), 'asleep']], turn=ramp(a('is asleep'), a('is asleep', 0.8), 0, -10), entrance='none', **GUARD),
    ch('bo', 420, G, 320, [[GD, 'happy'], [SI, 'worried']], pose=[[GD, 'armsUp'], [SI, 'hug']], at=GD, **GOWN('bo')),
    head('Today, the Guard Is Asleep', a(0.2), 'paper', 64, x=700, y=215, until=SI - 0.005), head('Bo Can Still Get Very Sick', SI, 'flamingo', 64, x=700, y=215),
], **OUT)
a = A('S14')
scene('S14', [
    place('theatre', 'doors', dx=1650),
    pic('board', 960, 520, s=108, rows=['New Hip', 'New Knee', 'Can Wait'], v=[[a('Cancelled', 0, 0), 0], [a('Cancelled', 0.4, 0), 1], [a('Cancelled', 0, 1), 1], [a('Cancelled', 0.4, 1), 2], [a('has to wait', -0.1), 2], [min(1, a('has to wait', 0.3)), 3]], at=a('sensible', -0.3), sfx=[[a('Cancelled', 0, 0), 'impact', 4], [a('Cancelled', 0, 1), 'impact', 4], [a('has to wait', -0.1), 'impact', 5]]),
    ch('tess', 330, G, 320, [[0, 'worried'], [a('It cancels'), 'sad']], pose=[[0, None], [a('It cancels'), 'point']], at=a(0.1), **DOC),
    ch('bo', 1500, G, 300, [[0, 'happy'], [a('New hips'), 'sad']], pose=[[0, None], [a('New hips'), 'shrug']], at=a('sensible'), **GOWN('bo')),
    head('It Cancels!', a('It cancels', -0.1), 'flamingo', 110, until=a('Anything', -0.1) - 0.005), head('Everything That Can Wait, Waits', a('Anything', -0.1), size=76),
], **OUT)
a = A('S15')
BU, HT = a('Antibiotics are', -0.1), a('And if you get', -0.1)
scene('S15', [
    place('theatre', 'monitor'),
    pic('shield', 960, 540, s=135, k=ramp(a('defences', -0.3), a('weak', 0.4), 1, 0), at=a('Some cancer', -0.1), until=HT, sfx=[[a('weak'), 'glide_down', 4]]),
    X('pill', 1330, 540, s=110, dead=ramp(a('the backup', 0.2), a('the backup', 0.9)), at=BU, until=HT, sfx=[[BU, 'appear', 4]]),
    pic('heart', 1120, 590, s=145, at=HT, sfx=[[HT, 'reveal', 4]]),
    ch('tess', 440, G, 330, [[0, 'worried'], [BU, 'thinking'], [HT, 'happy'], [a('Same story'), 'sad']], pose=[[0, None], [a('weak'), 'point'], [BU, 'chin'], [HT, 'point'], [a('Same story'), 'shrug']], at=a(0.1), **DOC),
    head('Weak Defences', a('defences', -0.1), 'paper', 96, until=BU - 0.005), head('The Backup Is Gone', BU, 'flamingo', 96, until=HT - 0.005), head('A New Heart? Same Story', HT, size=88),
], **OUT)
a = A('S16')
NE, WR = a('took away', -0.1), a('Until one', -0.1)
scene('S16', [
    place('bigtop'), X('trapeze', 1180, 560, w=900, net=ramp(NE, a('the net', 0.7), 1, 0), swing=[[0, 16], [WR, 18], [1, 34]], at=0, sfx=[[NE, 'glide_down', 5], [WR, 'fear', 5]]),
    ch('ollie', 440, G, 330, [[0, 'excited'], [NE, 'shocked'], [a('The tricks'), 'worried'], [WR, 'scared']], pose=[[0, 'armsUp'], [NE, 'point'], [a('The tricks'), None], [WR, 'hug']], at=a(0.2)),
    head('High Up in the Air...', a(0.2), 'paper', 92, until=NE - 0.005), head('...With No Net', NE, 'lemon', 110, until=a('The tricks', -0.1) - 0.005), head('Fine, Until One Goes Wrong', a('The tricks', -0.1), size=84),
], **OUT)

# ================================================================ 4. Week 1: At Home
a = A('S17')
scene('S17', [
    place('courtyard', ball=1),
    ch('kiki', 480, G, 320, [[0, 'happy'], [a('feels normal'), 'excited']], pose=[[0, None], [a('feels normal'), 'armsUp']], at=a(0.1), **TENNIS), ch('ollie', 1340, G, 320, [[0, 'happy'], [min(1, a('For a few')), 'worried']], pose=[[0, 'wave'], [a('For a few'), None]], at=a(0.3)),
    X('calendar', 920, 560, lib='x009_', s=190, n=[[a('everything', -0.4), 1], [min(1, a('few days', 0.3)), 5]], at=a('everything', -0.6), sfx=[[a('For a few'), 'tick', 4]]),
    head('Everything Feels Normal', a('everything', -0.1), 'paper', 92, until=a('For a few', -0.1) - 0.005), head('For a Few Days', a('For a few', -0.1), size=100),
], **OUT)
a = A('S18')
NT, BT = a('Most of the time', -0.1), a('But some sore', -0.1)
scene('S18', [
    home(),
    X('thermo', 1000, 540, s=420, level=[[a('sore throat'), 0.3], [a('sore throat', 0.8), 0.6], [NT, 0.6], [BT, 0.35]], at=a('sore throat', -0.3), until=BT, sfx=[[a('sore throat'), 'rise', 3]]),
    pic('heart', 1200, 590, s=145, k=ramp(a('hurt your heart', -0.2), min(1, a('hurt your heart', 0.5)), 1, 0), at=a('if nobody', -0.2), sfx=[[a('hurt your heart'), 'zap', 5]]),
    ch('stella', 560, G, 340, [[0, 'neutral'], [a('gets a sore'), 'sad'], [NT, 'happy'], [BT, 'worried'], [a('hurt your'), 'scared']], pose=[[0, None], [a('gets a sore'), 'hug'], [NT, 'shrug'], [BT, None], [a('hurt your'), 'hug']], at=a(0.1), **SCARF),
    head('A Sore Throat', a('gets a sore', -0.1), 'paper', 100, until=NT - 0.005), head("Usually, That's Nothing", NT, 'paper', 88, until=BT - 0.005), head('But It Can Hurt Your Heart', BT, 'flamingo', 84),
], **OUT)
a = A('S19')
GB = a('Suddenly', -0.1)
scene('S19', [
    place('courtyard', '-'),
    thing('bandage', 720, 470, 270, at=a(0.1), sfx=[[a(0.1), 'appear', 4]]), pic('paw', 1120, 470, s=100, k=ramp(a('A cat', 0.2), a('A cat', 0.8)), at=a('A cat', -0.1), sfx=[[a('A cat'), 'jump', 4]]), X('shoe', 1540, 470, s=300, blister=1, infect=1, at=a('A blister', -0.1), sfx=[[a('A blister'), 'appear', 4]]),
    name('Scraped Knee', 720, a(0.2), y=672), name('Cat Scratch', 1120, a('A cat', 0.1), y=672), name('Blister', 1540, a('A blister', 0.1), y=672),
    pic('dice', 1120, 900, s=80, k=ramp(GB, a('little gamble', 0.1)), at=GB, sfx=[[GB, 'tick', 5], [a('little gamble', 0.1), 'impact', 3]]),
    ch('ollie', 440, G, 320, [[0, 'worried'], [GB, 'scared']], pose=[[0, None], [a('A cat'), 'point'], [GB, 'armsUp']], at=a(0.05)),
    head('Every Little Cut...', a(0.2), 'paper', 100, until=GB - 0.005), head('...Is a Little Gamble', GB, size=100),
], **OUT)
a = A('S20')
TB, MI = a('Tuberculosis', -0.1), a('It still kills', -0.1); WT = a("And that's with", -0.1)
scene('S20', [
    place('theatre', '-'), thing('lungs', 1180, 590, 440, at=a(0.1), sfx=[[TB, 'fear', 5]]),
    *[X('germ', 1180 + 0.82 * dx, 590 + 0.82 * dy, r=[[a('gets stronger', 0.12 * i), 0], [a('gets stronger', 0.6 + 0.12 * i), 26], [TB, 26], [MI, 40]], color='grape', shape='comma', seed=i, at=a('gets stronger', 0.12 * i)) for i, (dx, dy) in enumerate(((-150, -40), (-120, 90), (140, -60), (170, 70), (110, 140), (-180, 30)))],
    ch('tess', 480, G, 330, [[0, 'worried'], [TB, 'shocked'], [MI, 'sad'], [WT, 'worried']], pose=[[0, None], [TB, 'point'], [MI, None], [WT, 'shrug']], at=a(0.1), **DOC),
    head('An Old Monster', a('an old', -0.1), 'paper', 110, until=TB - 0.005), head('Tuberculosis', TB, 'flamingo', 120, until=MI - 0.005), head('Over 1 Million Deaths a Year', MI, size=84, until=WT - 0.005), head('Even With Medicine!', WT, 'paper', 96), source('WHO, 2023', MI),
], **OUT)
a = A('S21')
MO = a('Every year, farms', -0.1)
scene('S21', [
    place('farm', lib='x010_'), pic('pillhill', [[MO, 1180], [1, 1180]], 940, s=125, k=ramp(MO, min(1, a('of these drugs', 0.3))), at=MO, sfx=[[MO, 'rise', 5]]),
    pic('cow', 1180, 940, s=130, k=ramp(a('Animals get', 0.2), a('Animals get', 1)), at=a('Animals get', -0.3), until=MO, sfx=[[a('Animals get'), 'appear', 4]]),
    ch('bo', 460, G, 330, [[0, 'thinking'], [a('Yes, them'), 'worried'], [MO, 'shocked']], pose=[[0, 'chin'], [a('Yes, them'), 'shrug'], [MO, 'point']], at=a(0.1), hat=False, wear=[dict(t='x011_wear', k='strawhat', at='head', dy=6)]),
    head('What About Farms?', a('what about', -0.1), 'paper', 100, until=MO - 0.005), head('A Mountain of Medicine', MO, size=92),
], **OUT)

# ================================================================ 5. We've Been Here Before
a = A('S22')
LB = a('We just have', -0.1)
scene('S22', [
    home(), pic('rewind', 1160, 550, s=130, k=ramp(LB, 1, 0, 1), at=a('We don', -0.1), sfx=[[LB, 'zap', 4]]),
    ch('ollie', 540, G, 340, [[0, 'worried'], [a('We don'), 'thinking'], [LB, 'excited']], pose=[[0, 'shrug'], [a('We don'), 'chin'], [LB, 'point']], at=a(0.1)),
    head('How Bad Would It Get?', a('how bad', -0.1), 'paper', 92, until=LB - 0.005), head('Just Look Back!', LB, size=110),
], **OUT)
a = A('S23')
IN, CH = a('They were infections', -0.1), a('And a lot of', -0.1)
scene('S23', [
    place('oldtown', '-'),
    pic('bars', 1160, 880, bars=[['Heart', 130, 'aqua'], ['Cancer', 64, 'grape'], ['Infections', 520, 'flamingo']], gap=330, ls=50, k=[[a("weren't heart", -0.2), 0], [a('or cancer', 0.4), 0.62], [IN, 0.62], [a('They were infections', 0.8), 1]], at=a("weren't heart", -0.3), sfx=[[a("weren't heart"), 'step', 3], [IN, 'rise', 5]]),
    ch('ollie', 460, G, 320, [[0, 'neutral'], [a("weren't heart"), 'confused'], [IN, 'shocked'], [CH, 'sad']], pose=[[0, None], [a("weren't heart"), 'point'], [IN, 'armsUp'], [CH, None]], at=a(0.2)),
    head('America, 1900', a(0.2), 'paper', 110, until=IN - 0.005), head('Infections Were the Biggest Killers', IN, 'flamingo', 76, until=CH - 0.005), head('Many Were Little Children', CH, 'paper', 84), source('CDC. Biggest groups compared, rounded', IN),
], **OUT)
a = A('S24')
SW, WA = a('But some infections', -0.1), a('And doctors', -0.1)
scene('S24', [
    place('oldtown', 'pump', clean=ramp(0, a('better food'))),
    X('bread', 900, 600, lib='x010_', s=95, at=a('better food', -0.1), until=SW, sfx=[[a('better food'), 'appear', 4]]), thing('syringe', 1300, 500, 280, act=1, at=a('vaccines', -0.1), until=SW, sfx=[[a('vaccines'), 'reveal', 4]]),
    *[X('germ', 880 + 210 * i, 560 - 60 * (i % 2), r=[[SW, 0], [SW + 0.05 + 0.02 * i, 62]], color='red', seed=i, at=SW, sfx=[[SW, 'fear', 5]] if i == 0 else None) for i in range(4)],
    ch('tess', 520, G, 330, [[0, 'happy'], [SW, 'worried'], [WA, 'sad']], pose=[[0, 'wave'], [a('better food'), 'point'], [SW, 'armsUp'], [WA, None]], at=a(0.1), **DOC),
    head('Water, Food and Vaccines Helped', a(0.2), 'paper', 74, until=SW - 0.005), head('But Doctors Could Only Watch', WA, 'flamingo', 80), head('Some Infections Still Won', SW, 'flamingo', 84, until=WA - 0.005),
], **OUT)
a = A('S25')
RG, AF, ME = a('Reggie is', -0.1), a('This is Alexander', -0.1), a('And his lab', -0.1)
scene('S25', [
    place('fleming'),
    ch('reggie', [[0, 160], [a('came back', 0.4), 660], [1, 660]], G, 350, [[0, 'happy'], [RG, 'proud'], [ME, 'shocked']], pose=[[0, None], [RG, 'wave'], [ME, 'armsUp']], motion=[[0, 'walk'], [a('came back', 0.4), 'idle']], entrance='none', **FLEMING),
    name('Alexander Fleming', 660, AF),
    head('1928', a('nineteen twenty', -0.1), 'paper', 150, until=RG - 0.005), head('Played by Reggie', RG, 'paper', 92, until=ME - 0.005), head('What a Mess!', ME, size=120),
], **OUT)
a = A('S26')
MO, LK, AL = a('Mould', -0.1), a('But look closer', -0.1), a('All around', -0.1)
scene('S26', [
    place('fleming', 'window'),
    X('dish', 1220, 560, r=[[0, 200], [LK, 200], [a('look closer', 0.8), 300]], colonies=1, mould=ramp(a(0.4), a('Yuck'), 0, 1), ring=ramp(AL, a('bacteria are dead', 0.5)), at=a(0.1), sfx=[[MO, 'appear', 4], [LK, 'move', 3], [AL, 'reveal', 5]]),
    ch('reggie', 560, G, 350, [[0, 'confused'], [MO, 'shocked'], [LK, 'thinking'], [AL, 'amazed']], pose=[[0, 'reach'], [MO, 'armsUp'], [LK, 'point'], [AL, 'armsUp']], entrance='none', **FLEMING),
    head('Mould! Yuck', MO, 'aqua', 120, until=AL - 0.005), head('The Bacteria Around It Are Dead', AL, size=76),
], **OUT)
a = A('S27')
PN, NY = a('He called it', -0.1), a('Just... not', -0.1)
scene('S27', [
    place('fleming', 'window'),
    X('dish', 1220, 560, r=300, colonies=1, mould=1, ring=1, until=PN), pic('mould', 1060, 560, s=120, k=1, shoot=1, at=PN, sfx=[[PN, 'reveal', 5]]),
    X('vial', 1520, 580, s=340, fill=ramp(PN, a('penicillin', 0.9), 0, 0.12), at=PN),
    ch('reggie', 560, G, 350, [[0, 'thinking'], [PN, 'proud'], [a('change the'), 'excited'], [NY, 'worried']], pose=[[0, 'chin'], [PN, 'point'], [a('change the'), 'armsUp'], [NY, 'shrug']], entrance='none', **FLEMING),
    head('Penicillin!', PN, size=130, until=NY - 0.005), head('...But Not Yet', NY, 'paper', 110),
], **OUT)

# ================================================================ 6. The First Patient
a = A('S28')
TM, TI = a('Then a team', -0.1), a('Well, a tiny', -0.1)
scene('S28', [
    lab('window', 'bench', hx=1180),
    X('vial', 1180, 628, s=230, fill=ramp(TM, a('finally', 0.6), 0, 0.14), at=a(0.1), sfx=[[a('finally'), 'reveal', 4]]),
    dict(t='ring', x=1180, y=640, r=170, color='lemon', w=10, at=TI),
    ch('stella', 480, G, 320, [[0, 'tired'], [TM, 'excited'], [TI, 'worried']], pose=[[0, 'chin'], [TM, 'point'], [TI, None]], at=a(0.1), entrance='none', **COAT('stella')), ch('tess', 770, G, 320, [[0, 'thinking'], [TM, 'proud'], [TI, 'happy']], pose=[[0, None], [TM, 'armsUp'], [TI, 'shrug']], at=a(0.2), entrance='none', **COAT('tess')),
    head('Nobody Could Make Enough', a('nobody', -0.1), 'paper', 84, until=TM - 0.005), head('Oxford Did It!', TM, size=110, until=TI - 0.005), head('A Tiny Bit', TI, 'paper', 110),
], **OUT)
a = A('S29')
SP = a('The infection was', -0.1)
scene('S29', [
    place('ward', '-'),
    *bed('bo', 1060, 850, [[0, 'neutral'], [SP, 'sad'], [a('and he was'), 'tired']], wear=ALBERT, at=0), name('Albert Alexander', 930, a('Albert', -0.1), y=985),
    X('thermo', 1560, 560, s=400, level=ramp(SP, a('and he was', 0.4), 0.45, 0.95), at=SP, sfx=[[SP, 'rise', 4]]),
    ch('tess', 480, G, 320, [[0, 'neutral'], [SP, 'worried']], pose=[[0, None], [a('Albert'), 'point'], [SP, None]], at=a(0.2), **COAT('tess')),
    head('The First Patient', a(0.2), 'paper', 100, until=a('Bo is', -0.1) - 0.005), head('Albert, Played by Bo', a('Bo is', -0.1), 'paper', 92, until=SP - 0.005), head('The Infection Was Spreading', SP, 'flamingo', 80),
], **OUT)
a = A('S30')
FV, EA = a('And within', -0.1), a('He was eating', -0.1)
scene('S30', [
    place('ward', '-'),
    *bed('bo', 1060, 850, [[0, 'tired'], [FV, 'happy'], [EA, 'excited']], wear=ALBERT, pose=[[0, None], [EA, 'armsUp']], at=0),
    X('vial', [[0, 480], [a('penicillin'), 480], [min(1, a('penicillin', 0.6)), 700]], [[0, 520], [1, 560]], s=230, fill=[[0, 0.6], [a('penicillin', 0.4), 0.6], [FV, 0.3]], at=a('They gave', -0.1), sfx=[[a('penicillin'), 'reveal', 4]]),
    X('thermo', 1560, 560, s=400, level=[[0, 0.95], [FV, 0.95], [a('his fever', 0.9), 0.32]], sfx=[[FV, 'glide_down', 4]]),
    X('bread', 1130, 740, lib='x010_', s=52, at=EA),
    ch('tess', 480, G, 320, [[0, 'happy'], [FV, 'excited']], pose=[[0, 'reach'], [FV, 'armsUp']], entrance='none', **COAT('tess')),
    head('Penicillin Goes In', a('They gave', -0.1), 'paper', 96, until=FV - 0.005), head('His Fever Dropped!', FV, size=100),
], **OUT)
a = A('S31')
RU, PE = a('They were running', -0.1), a('So they collected', -0.1)
scene('S31', [
    lab('window', '-'),
    X('vial', 1180, 540, s=360, fill=ramp(a(0.2), a('running out', 0.5), 0.3, 0.05), at=a('But there', -0.1), until=PE, sfx=[[RU, 'glide_down', 4]]),
    pic('filter', 1180, 560, s=175, k=ramp(a('they collected', 0.4), 1), at=PE, sfx=[[PE, 'move', 4], [a('penicillin back'), 'reveal', 4]]),
    small('Penicillin, Back Out!', 1330, 935, a('to get the', -0.1), 50),
    ch('tess', 480, G, 330, [[0, 'worried'], [PE, 'thinking'], [a('Really'), 'proud']], pose=[[0, 'armsUp'], [PE, 'point'], [a('Really'), 'shrug']], entrance='none', **COAT('tess')),
    head('Running Out!', RU, 'flamingo', 120, until=PE - 0.005), head('So They Recycled His Pee', PE, size=88, until=a('Really', -0.1) - 0.005), head('Really!', a('Really', -0.1), size=130),
], **OUT)
a = A('S32')
GN, CB, DI = a('After five', -0.1), a('The infection came', -0.1), a('And Albert', -0.1)
scene('S32', [
    place('ward', '-'),
    *bed('bo', 1060, 850, [[0, 'worried'], [CB, 'tired'], [DI, 'asleep']], wear=ALBERT, at=0),
    X('vial', 640, 560, s=260, fill=ramp(a(0.1), a('was gone', 0.1), 0.2, 0), at=0.02, until=DI, sfx=[[GN, 'glide_down', 4]]),
    X('thermo', 1560, 560, s=400, level=ramp(CB, a('came back', 0.5), 0.35, 0.97), until=DI, sfx=[[CB, 'fear', 5]]),
    ch('tess', 400, G, 320, [[0, 'worried'], [CB, 'shocked'], [DI, 'sad']], pose=[[0, None], [CB, 'armsUp'], [DI, None]], entrance='none', **COAT('tess')),
    head('5 Days, and It Was Gone', GN, 'paper', 88, until=CB - 0.005), head('The Infection Came Back', CB, 'flamingo', 88, until=DI - 0.005), head('Albert Died', DI, 'paper', 100),
], **OUT)
a = A('S33')
NW = a('There just', -0.1)
scene('S33', [
    lab('window', 'bench', hx=1180),
    X('vial', 1180, 628, s=230, fill=[[0, 0.75], [NW, 0.75], [a("wasn't enough", 0.4), 0.06]], at=0.03, sfx=[[a('medicine worked'), 'reveal', 4], [NW, 'glide_down', 4]]),
    pic('ok', 1420, 560, s=90, at=a('worked', -0.1), until=NW),
    ch('tess', 770, G, 320, [[0, 'proud'], [NW, 'sad']], pose=[[0, 'armsUp'], [NW, 'shrug']], at=a(0.1), **COAT('tess')), ch('stella', 480, G, 320, [[0, 'happy'], [NW, 'worried']], pose=[[0, None], [a('worked'), 'point'], [NW, None]], at=a(0.05), **COAT('stella')),
    head('The Medicine Worked!', a(0.1), size=96, until=NW - 0.005), head('There Was Just Too Little', NW, 'paper', 88),
], **OUT)
a = A('S34')
ML, MD = a('And one of the', -0.1), a('Just three', -0.1)
scene('S34', [
    place('tankhall', on=ramp(a('built giant'), a('full of mould', 0.5))),
    X('melon', 1190, 540, s=1.8, mould=ramp(a('best moulds'), a('a rotten', 0.5)), at=ML, until=MD, sfx=[[a('a rotten'), 'jump', 5]]),
    pic('crates', 1190, 950, n=ramp(MD, min(1, a('millions of', 0.6)), 0, 15), at=MD, sfx=[[MD, 'step', 4], [a('millions'), 'big', 4]]),
    ch('ollie', 480, G, 330, [[0, 'amazed'], [ML, 'thinking'], [a('a rotten'), 'shocked'], [MD, 'excited']], pose=[[0, 'armsUp'], [ML, 'chin'], [a('a rotten'), 'point'], [MD, 'armsUp']], at=a(0.1)),
    head('Giant Tanks of Mould', a('giant', -0.1), 'paper', 96, until=ML - 0.005), head('...From a Rotten Melon!', a('a rotten', -0.1), size=92, until=MD - 0.005), head('Millions of Doses', MD, size=110),
], **OUT)

# ================================================================ 7. How Bacteria Fight Back
a = A('S35')
WN = a('He warned', -0.1)
scene('S35', [
    place('office', 'window'), thing('mic', 1330, 760, 260, at=0.02), X('dish', 840, 600, r=135, mould=1, ring=1, at=a('The man', -0.1)),
    ch('reggie', 1130, G, 360, [[0, 'neutral'], [a('said yes'), 'worried'], [WN, 'angry']], pose=[[0, None], [a('said yes'), 'wide'], [WN, 'point']], at=0.03, **FLEMING), name('Alexander Fleming', 1130, a('The man', -0.1)),
    head('Can Bacteria Beat It?', a(0.3), 'paper', 92, until=a('said yes', -0.1) - 0.005), head('Yes!', a('said yes', -0.1), 'flamingo', 150, until=WN - 0.005), head('The Warning, 1945', WN, size=100),
], **OUT)
CROWD = dict(n=54, w=1080, h=470, r=30, color='aqua', frame=False, nsurv=1, ident='crowd')
a = A('S36')
AN, GO = a('In come', -0.1), a('And almost', -0.1)
scene('S36', [
    place('germland'),
    X('crowd', 1180, 640, **CROWD, kill=ramp(a('In come', 0.5), min(1, a('are gone', 0.2))), pills=ramp(AN, min(1, a('are gone', 0.6))), at=a('Imagine', -0.1), sfx=[[a('Imagine'), 'appear', 4], [AN, 'reveal', 5]]),
    ch('ollie', 420, G, 330, [[0, 'happy'], [a('Imagine'), 'worried'], [AN, 'excited']], pose=[[0, 'wave'], [a('Imagine'), 'hug'], [AN, 'armsUp']], at=a(0.1)),
    head('Imagine a Huge Crowd', a('Imagine', -0.1), 'paper', 96, until=AN - 0.005), head('In Come the Antibiotics!', AN, size=92, until=GO - 0.005), head('Almost All Gone', GO, size=100),
], **OUT)
a = A('S37')
OD, LU = a('One of them', -0.1), a('By pure', -0.1)
scene('S37', [
    place('germland'),
    X('crowd', 1180, 640, **CROWD, kill=1, capped=ramp(LU, a('it survives', 0.2)), pills=ramp(LU, 1), until=OD, sfx=[[OD, 'move', 4], [LU, 'reveal', 4]]),
    X('germ', ramp(OD, a('little bit different'), 1272, 1180), ramp(OD, a('little bit different'), 670, 640), r=[[OD, 46], [OD + 0.8 / a.sec, 120], [a('little bit different', 0.4), 170]], color='aqua', seed=0, capped=ramp(LU, a('it survives', 0.2)), ident='lucky', at=OD),
    *[X('pill', [[LU + 0.02 * i, 820 + 180 * i], [min(1, LU + 0.02 * i + 0.14), 960 + 110 * i], [1, 700 + 240 * i]], [[LU + 0.02 * i, 180], [min(1, LU + 0.02 * i + 0.14), 440], [1, 1130]], s=44, seed=i, dead=ramp(LU + 0.02 * i + 0.13, min(1, LU + 0.02 * i + 0.2)), at=LU + 0.02 * i) for i in range(5)],
    ch('ollie', 420, G, 330, [[0, 'excited'], [OD, 'confused'], [LU, 'shocked']], pose=[[0, 'armsUp'], [OD, 'point'], [LU, 'armsUp']], entrance='none'),
    head('Almost...', a(0.1), 'paper', 120, until=OD - 0.005), head('1 Is a Little Different', OD, 'flamingo', 92, until=LU - 0.005), head('By Luck, It Survives!', LU, 'flamingo', 96),
], **OUT)
a = A('S38')
C1, C2, C3, SA = a('it makes a copy'), a('And another'), a('And another!'), a('And every copy', -0.1)
scene('S38', [
    place('germland'),
    X('crowd', 1180, 640, **{**CROWD, 'n': 70}, kill=1, capped=1, grow=ramp(C3, min(1, a('same lucky', 0.6))), at=C3, sfx=[[SA, 'rise', 5]]),
    *[X('germ', [[t0, 1180], [t0 + 0.7 / a.sec, x], [C3, x], [min(1, C3 + 0.9 / a.sec), 1272]], [[t0, 640], [t0 + 0.7 / a.sec, y], [C3, y], [min(1, C3 + 0.9 / a.sec), 670]], r=[*([[0, 170], [C1, 110]] if i == 0 else [[t0, 60], [t0 + 0.7 / a.sec, 110]]), [C3, 110], [min(1, C3 + 0.9 / a.sec), 30]], color='aqua', seed=0, capped=1, ident='lucky' if i == 0 else f'copy{i}', at=t0, until=min(1, C3 + 1.0 / a.sec), sfx=[[t0, 'jump' if i % 2 else 'tick', 4]] if i else None) for i, (t0, x, y) in enumerate(((0, 1180, 640), (C1, 1600, 450), (C2, 790, 430), (C2 + 0.5 / a.sec, 1590, 800)))],
    ch('ollie', 420, G, 330, [[0, 'worried'], [C2, 'shocked'], [SA, 'scared']], pose=[[0, None], [C2, 'point'], [SA, 'hug']], entrance='none'),
    head('It Makes a Copy...', a('it makes a copy', -0.1), 'paper', 100, until=SA - 0.005), head('...With the Same Lucky Trick', SA, 'flamingo', 84),
], **OUT)
a = A('S39')
D2, BD = a('can double', -0.1), a('One at breakfast', -0.1)
scene('S39', [
    place('germland'),
    pic('double', 1240, 590, s=110, k=ramp(D2, 1), at=a('In a perfect', -0.1), sfx=[[D2, 'tick', 5], [BD, 'step', 3], [a('Millions'), 'big', 5]]),
    ch('ollie', 350, G, 320, [[0, 'worried'], [D2, 'amazed'], [a('Millions'), 'scared']], pose=[[0, None], [D2, 'point'], [a('Millions'), 'armsUp']], entrance='none'),
    head('Double Every 20 Minutes', D2, 'paper', 88, until=BD - 0.005), head('1 at Breakfast...', BD, 'paper', 100, until=a('Millions', -0.1) - 0.005), head('...Millions by Dinner!', a('Millions', -0.1), 'flamingo', 96),
], **OUT)
a = A('S40')
PL = a('Imagine you', -0.1); PI = a('and suddenly', -0.1)
scene('S40', [
    place('germland', until=min(1, PL + 1.7 / a.sec)),
    X('germ', 780, 660, r=110, color='aqua', capped=1, at=0.02, until=PL), X('germ', 1300, 660, r=110, color='grape', seed=3, capped=ramp(a('to each other', 0.3), a('to each other', 0.9)), at=0.02, until=PL),
    X('plasmid', 780, 600, dx=520, dy=0, arc=200, r=44, f=ramp(a('They can hand', 0.2), a('to each other', 0.3)), at=a('And they share', 0.2), until=PL, sfx=[[a('They can hand', 0.2), 'glide_up', 5]]),
    home(at=PL), pic('piano', 1300, 890, s=125, k=ramp(PI, a('play the piano', 0.2)), at=PL + 0.9 / a.sec, sfx=[[PI, 'reveal', 5]]),
    ch('ollie', 560, G, 330, [[PL, 'happy'], [PI, 'amazed']], pose=[[PL, 'reach'], [PI, 'armsUp']], at=PL + 0.9 / a.sec), ch('kiki', [[PL, 830], [PI, 830], [min(1, a('suddenly', 0.7)), 960]], G, 320, [[PL, 'happy'], [PI, 'excited']], pose=[[PL, 'reach'], [PI, 'reach']], at=PL + 0.9 / a.sec),
    head('They Share the Trick!', a(0.2), 'flamingo', 96, until=PL - 0.005), head('1 Handshake...', PL + 1.2 / a.sec, 'paper', 100, until=PI - 0.005), head('...and You Can Play the Piano!', PI, size=80),
], **OUT)
a = A('S41')
AC, TH = a('The trick is', -0.1), a('for thirty', -0.1)
scene('S41', [
    place('frozen', glow=ramp(AC, a('Scientists found', 0.6)), sfx=[[a('Scientists found'), 'reveal', 5]]),
    ch('tess', 420, G, 330, [[0, 'confused'], [AC, 'shocked'], [a('Scientists found'), 'amazed']], pose=[[0, 'shrug'], [AC, 'point'], [TH, 'armsUp']], at=a(0.1), **COLD),
    head('The Trick Is Ancient!', AC, size=96, until=TH - 0.005), head('Frozen for 30,000 Years', TH, 'paper', 88), source('Found in permafrost, 2011', TH),
], **OUT)
a = A('S42')
FV, WJ = a('Moulds and', -0.1), a('We just joined', -0.1)
scene('S42', [
    place('germland'),
    pic('mould', 780, 540, s=150, k=ramp(a(0.1), a('this war', 0.3)), shoot=1, reach=520, at=a(0.1)), *[X('germ', 1390 + 160 * (i % 3), 420 + 190 * (i // 3) + 30 * (i % 2), r=52, color=('aqua', 'grape')[i % 2], seed=i, dead=ramp(a('fighting each', 0.35 * i), a('fighting each', 0.35 * i + 0.4)) if i in (0, 3) else 0, capped=1 if i in (1, 5) else 0, at=a(0.2 + 0.08 * i)) for i in range(6)],
    ch('ollie', [[WJ, 180], [min(1, a('joined in', 0.4)), 480]], G, 320, [[WJ, 'excited']], pose=[[WJ, 'armsUp']], motion=[[WJ, 'walk'], [min(1, a('joined in', 0.4)), 'idle']], at=WJ),
    X('pill', ramp(WJ, min(1, a('joined in', 0.4)), 330, 630), 700, s=60, at=WJ, sfx=[[WJ, 'jump', 5]]),
    head("We Didn't Start This War", a(0.2), 'paper', 88, until=FV - 0.005), head('Moulds vs Bacteria', FV, size=100, until=WJ - 0.005), head('We Just Joined In!', WJ, size=100),
], **OUT)

# ================================================================ 8. It's Already Happening
a = A('S43')
WM = a('For one woman', -0.1)
scene('S43', [
    home(until=min(1, WM + 1.7 / a.sec)), pic('switch', 1100, 540, s=165, k=0, at=a(0.1), until=WM),
    ch('ollie', 560, G, 330, [[0, 'thinking']], pose=[[0, 'shrug']], at=a(0.05), until=WM + 0.02),
    place('theatre', 'monitor', mx=1660, at=WM), *bed('stella', 1060, 850, [[WM, 'tired'], [min(1, a('they already')), 'sad']], at=WM + 0.9 / a.sec, wear=GOWN('stella')),
    head('Stopped Working Tomorrow?', a('stopped', -0.1), 'paper', 84, until=WM - 0.005), head('For Her, They Already Had', WM + 1.2 / a.sec, 'flamingo', 88),
], **OUT)
a = A('S44')
NT = a('And not one', -0.1)
scene('S44', [
    place('theatre', '-'),
    pic('tray', 1200, 500, s=100, v=ramp(a('tested one', 0.2), a('Twenty-six', 0.9), 0, 26), at=a('tested one', -0.3), sfx=[[a('tested one', 0.2), 'tick', 5], [a('after another'), 'tick', 4], [NT, 'impact', 5]]),
    ch('tess', 440, G, 330, [[0, 'neutral'], [a('tested one'), 'thinking'], [a('Twenty-six'), 'shocked'], [NT, 'sad']], pose=[[0, None], [a('tested one'), 'point'], [a('Twenty-six'), 'armsUp'], [NT, None]], at=a(0.1), **DOC),
    head('Nevada, 2016', a('twenty sixteen', -0.1), 'paper', 110, until=a('Twenty-six', -0.1) - 0.005), head('26 Antibiotics...', a('Twenty-six', -0.1), 'paper', 110, until=NT - 0.005), head('...Not 1 Worked', NT, 'flamingo', 110), source('CDC, 2017', a('Twenty-six')),
], **OUT)
a = A('S45')
RA, WN = a('Cases like', -0.1), a('But it was', -0.1)
scene('S45', [
    place('theatre', '-'), pic('news', 1180, 540, s=135, lines=['Superbug!'], at=RA, sfx=[[RA, 'card', 4], [WN, 'fear', 5]]),
    pic('tray', 1200, 500, s=100, v=26, until=RA),
    ch('tess', 440, G, 330, [[0, 'sad'], [RA, 'neutral'], [WN, 'worried']], pose=[[0, None], [WN, 'point']], entrance='none', **DOC),
    head('Very Rare...', RA, 'paper', 110, until=WN - 0.005), head('...But a Warning', WN, 'flamingo', 110),
], **OUT)
a = A('S46')
EV, ML = a('Every year', -0.1), a("That's more", -0.1)
scene('S46', [
    place('theatre', '-'), pic('bars', 1180, 880, bars=[['Resistant Infections', 560, 'flamingo'], ['Malaria', 282, 'aqua']], gap=470, ls=46, k=[[EV, 0], [a('more than a million', 0.4), 0.78], [ML, 0.78], [a('malaria', 0.3), 1]], at=EV, sfx=[[EV, 'rise', 5], [ML, 'step', 4]]),
    ch('tess', 440, G, 330, [[0, 'worried'], [EV, 'shocked'], [ML, 'sad']], pose=[[0, 'shrug'], [EV, 'point'], [ML, None]], entrance='none', **DOC),
    head('Over 1 Million Deaths a Year', EV, 'flamingo', 84, until=ML - 0.005), head('More Than Malaria!', ML, 'flamingo', 100), source('Oxford and The Lancet, estimates for 2019', EV),
], **OUT)
a = A('S47')
NO, OB, LG = a("They won't all", -0.1), a("They're stopping", -0.1), a('Like the lights', -0.1)
scene('S47', [
    place('house', on=[[0, 9], [OB, 9], *[q for i, d in enumerate((0.2, 0.9, 1.6)) for q in ([a('one by one', d - 0.2), 9 - i], [a('one by one', d + 0.1), 8 - i])], *[q for i, d in enumerate((0.0, 0.5, 1.0)) for q in ([min(1, a('room by room', d - 0.15)), 6 - i], [min(1, a('room by room', d + 0.1)), 5 - i])]], sfx=[[a('one by one', 0.2), 'tick', 5], [a('room by room'), 'tick', 5]]),
    ch('ollie', 480, G, 330, [[0, 'neutral'], [NO, 'happy'], [OB, 'worried'], [LG, 'sad']], pose=[[0, None], [NO, 'shrug'], [OB, 'point'], [LG, None]], at=a(0.1)),
    head('Not All at Once...', NO, 'paper', 100, until=OB - 0.005), head('...One by One', OB, 'flamingo', 120, until=LG - 0.005), head('Room by Room', LG, 'flamingo', 110),
], **OUT)

# ================================================================ 9. Why Not Just Make New Ones?
a = A('S48')
FY, ST = a('For about forty', -0.1), a('And then they', -0.1)
scene('S48', [
    lab('-'), pic('finds', 1160, 700, s=94, v=ramp(FY, a('new kinds', 0.3), 0, 11), at=a('that used to', -0.1), sfx=[[FY, 'step', 5], [ST, 'glide_down', 5]]),
    ch('kiki', 330, G, 310, [[0, 'excited'], [a('that used'), 'happy'], [FY, 'proud'], [ST, 'confused']], pose=[[0, 'armsUp'], [a('that used'), None], [FY, 'point'], [ST, 'shrug']], at=a(0.1), **COAT('kiki')),
    head("Let's Make New Ones!", a("Let's just", -0.1), 'paper', 96, until=a('that used to', -0.1) - 0.005), head('It Used to Work', a('that used to', -0.1), size=100, until=ST - 0.005), head('Then the Finds Dried Up', ST, 'flamingo', 88), source('Kinds in use today, by decade found', FY),
], **OUT)
a = A('S49')
MN, IM = a('Money', -0.1), a('Imagine Reggie', -0.1)
scene('S49', [
    place('office', 'window', 'safe', pin=0),
    X('coins', 1000, 850, n=14, k=ramp(MN, a('Money', 0.8)), scale=1.4, at=MN, until=IM, sfx=[[MN, 'step', 5]]),
    X('pill', 960, 520, s=120, color='aqua', at=a('the best', -0.1), sfx=[[a('the best'), 'reveal', 5]]), dict(t='ring', x=960, y=520, r=170, color='lemon', w=10, at=a('the best', 0.1)),
    ch('reggie', 560, G, 350, [[0, 'thinking'], [IM, 'happy'], [a('Hooray'), 'excited']], pose=[[0, 'chin'], [a('the best'), 'point'], [a('Hooray'), 'armsUp']], at=a(0.1), **COAT('reggie')),
    head('A Strange Problem: Money', MN, 'paper', 84, until=IM - 0.005), head('The Best Antibiotic Ever!', a('the best', -0.1), size=88),
], **OUT)
a = A('S50')
SV, SM = a('They save', -0.1), a("That's smart", -0.1)
scene('S50', [
    place('office', 'window', 'safe', pin=ramp(a('lock it', 0.35), a('lock it', 0.6)), safe=ramp(a('lock it', 0.5), a('away', 0.9)), sfx=[[a('lock it', 0.5), 'impact', 6]]),
    X('pill', [[0, 960], [a('lock it', -0.3), 960], [a('lock it', 0.5), 1420]], [[0, 520], [a('lock it', -0.3), 520], [a('lock it', 0.5), 566]], s=[[0, 120], [a('lock it', -0.3), 120], [a('lock it', 0.5), 76]], color='aqua', until=a('lock it', 0.6)),
    ch('reggie', 560, G, 350, [[0, 'excited'], [a('lock it'), 'shocked'], [SM, 'thinking']], pose=[[0, 'armsUp'], [a('lock it'), 'reach'], [SM, 'chin']], entrance='none', **COAT('reggie')),
    ch('tess', 1010, G, 320, [[0, 'neutral'], [SV, 'proud'], [SM, 'happy']], pose=[[0, 'point'], [SV, None], [SM, 'armsUp']], at=a(0.1), **DOC),
    head('Locked Away', a('lock it', -0.1), 'paper', 120, until=SV - 0.005), head('Saved for Emergencies', SV, size=92),
], **OUT)
a = A('S51')
RC, BK = a('One real', -0.1), a('Less than a', -0.1)
scene('S51', [
    place('office', 'window', 'safe', safe=1),
    X('coins', 960, 850, n=14, scale=1.4, k=[[0, 0.4], [a('buying'), 0.4], [a('buying', 0.6), 0.12], [RC, 0.12], [a('approved'), 1], [BK, 1], [min(1, a('bankrupt', 0.1)), 0]], at=0.03, sfx=[[a('approved'), 'step', 4], [BK, 'glide_down', 5]]),
    X('stamp', 895, 560, lib='x011_', s='Bankrupt', c='red', r=-7, at=a('bankrupt', -0.1), sfx=[[a('bankrupt'), 'impact', 6]]),
    ch('reggie', 560, G, 350, [[0, 'sad'], [RC, 'proud'], [BK, 'shocked']], pose=[[0, 'shrug'], [RC, 'armsUp'], [BK, None]], entrance='none', **COAT('reggie')),
    head("Nobody's Buying It", a('nobody', -0.1), 'paper', 100, until=RC - 0.005), head('1 Real Company, 2018', RC, 'paper', 92, until=BK - 0.005), head('Less Than a Year Later...', BK, 'flamingo', 88),
], **OUT)

# ================================================================ 10. Saved by a Virus
a = A('S52')
NO, RS = a('No!', 0.15), a('And this is', -0.1)
scene('S52', [
    place('germland'), X('phage', [[RS, 1500], [1, 1180]], ramp(RS, 1, 330, 620), s=300, at=RS, sfx=[[RS, 'glide_up', 5]]),
    X('crowd', 1200, 660, n=12, w=1000, h=400, r=46, nsurv=0, color='red', frame=False, kill=ramp(NO, a('And this is', -0.2)), at=0.02),
    ch('ollie', 480, G, 330, [[0, 'sad'], [NO, 'excited'], [RS, 'confused']], pose=[[0, None], [NO, 'armsUp'], [RS, 'point']], at=a(0.1)),
    head('Hopeless?', a(0.1), 'paper', 120, until=NO - 0.6 / a.sec), head('No!', NO, size=150, until=RS - 0.5 / a.sec), head('Now It Gets Really Strange', RS, 'paper', 84),
], **OUT)
a = A('S53')
AL = a('Almost no drug', -0.1)
scene('S53', [
    place('egypt', until=min(1, AL + 1.7 / a.sec)),
    ch('reggie', 620, G, 340, [[0, 'happy'], [a('got sick'), 'sad']], pose=[[0, 'wave'], [a('got sick'), 'hug']], at=a(0.05), until=AL + 0.02, **TOM), name('Tom Patterson', 620, a(0.3), until=AL),
    place('theatre', 'monitor', mx=1660, at=AL), *bed('reggie', 1060, 850, [[AL, 'sad'], [a('And he fell'), 'asleep']], at=AL + 0.9 / a.sec, wear=GOWN('reggie')),
    *[X('pill', 520 + 130 * i, 470 + 60 * (i % 2), s=54, seed=i, color=('lemon', 'flamingo', 'grape')[i], dead=ramp(a('could stop', 0.25 * i), a('could stop', 0.25 * i + 0.4)), at=AL + (1.1 + 0.1 * i) / a.sec) for i in range(3)],
    head('Sick on Holiday', a('got sick', -0.1), 'paper', 100, until=AL - 0.005), head('Almost No Drug Worked', AL + 1.2 / a.sec, 'flamingo', 88, until=a('And he fell', -0.1) - 0.005), head('A Coma', a('And he fell', -0.1), 'flamingo', 120), source('UC San Diego', AL + 1.3 / a.sec),
], **OUT)
a = A('S54')
WI, VI = a('And she had', -0.1), a('What if we', -0.1)
scene('S54', [
    place('theatre', 'monitor', mx=1660), *bed('reggie', 1060, 850, [[0, 'asleep']], wear=GOWN('reggie')),
    ch('kiki', 480, G, 330, [[0, 'sad'], [WI, 'thinking'], [VI, 'excited']], pose=[[0, None], [WI, 'chin'], [VI, 'point']], at=a(0.1), **STEFF), name('Steffanie Strathdee', 480, a('Steffanie', -0.1)),
    X('virus', 740, 440, r=[[VI, 0], [a('a virus', 0.4), 78]], at=VI, sfx=[[a('a virus'), 'reveal', 5]]),
    head('She Studies Diseases', a('studies', -0.1), 'paper', 92, until=WI - 0.005), head('A Wild Idea...', WI, 'paper', 110, until=VI - 0.005), head('Send In a Virus?!', VI, size=110),
], **OUT)
a = A('S55')
PH, LL, OW = a("They're called", -0.1), a('They look like', -0.1), a('And they leave', -0.1)
scene('S55', [
    place('germland'), X('germ', 1060, 800, r=130, color='red', dead=ramp(OW, a('our own', 0.8)), at=a('only attack', -0.2)),
    X('phage', [[0, 1300], [a('only attack', 0.2), 1060]], [[a(0.1), 330], [a('only attack', 0.2), 350], [a('attack bacteria', 0.7), 640]], s=250, land=ramp(a('attack bacteria', 0.3), a('attack bacteria', 0.8)), inject=ramp(PH, a('phages', 0.8)), at=a(0.1), sfx=[[a('attack bacteria', 0.5), 'jump', 5], [PH, 'zap', 3]]),
    pic('lander', 1540, 640, s=150, at=LL, sfx=[[a('tiny moon'), 'glide_down', 4]]),
    ch('kiki', 460, G, 330, [[0, 'shocked'], [a('Yes'), 'happy'], [LL, 'amazed'], [OW, 'proud']], pose=[[0, 'armsUp'], [a('Yes'), 'point'], [LL, 'armsUp'], [OW, 'hug']], at=a(0.05), **STEFF),
    head('A Virus?!', a(0.1), 'paper', 130, until=PH - 0.005), head('Phages', PH, size=140, until=LL - 0.005), head('Tiny Moon Landers!', LL, size=100, until=OW - 0.005), head('Our Own Cells Are Safe', OW, 'paper', 88),
], **OUT)
a = A('S56')
WH, SW = a('And where', -0.1), a('In sewage', -0.1)
scene('S56', [
    lab('window', 'shelf', until=min(1, WH + 1.7 / a.sec)),
    place('sewer', at=WH), *[X('phage', 900 + 230 * i, [[0, 760 - 40 * (i % 2)], [1, 700 - 40 * (i % 2)]], s=130, seed=i, at=SW + 0.02 * i, sfx=[[SW, 'reveal', 4]] if i == 0 else None) for i in range(4)],
    ch('kiki', 480, G, 330, [[0, 'thinking'], [WH, 'confused'], [SW, 'shocked'], [a('But perfect'), 'excited']], pose=[[0, 'chin'], [WH, 'shrug'], [SW, 'armsUp'], [a('But perfect'), 'point']], at=a(0.1), **STEFF),
    head('Hunting for Phages', a('went hunting', -0.1), 'paper', 100, until=WH - 0.005), head('In Sewage!', SW, 'aqua', 120, until=a('But perfect', -0.1) - 0.005), head('Yuck, but Perfect', a('But perfect', -0.1), size=100),
], **OUT)
a = A('S57')
WK = a('And within', -0.1)
scene('S57', [
    place('theatre', 'monitor', mx=1660),
    *bed('reggie', 1060, 850, [[0, 'asleep'], [a('he woke'), 'happy'], [min(1, a('he woke', 0.7)), 'excited']], wear=GOWN('reggie'), pose=[[0, None], [a('he woke'), 'armsUp']]),
    *[X('phage', ramp(a('They gave', 0.2 * i), a('the phages', 0.5 + 0.2 * i), 560, 850 + 60 * i), ramp(a('They gave', 0.2 * i), a('the phages', 0.5 + 0.2 * i), 480, 640), s=90, seed=i, at=a('They gave', 0.2 * i), until=WK, sfx=[[a('They gave'), 'glide_down', 4]] if i == 0 else None) for i in range(4)],
    ch('kiki', 480, G, 330, [[0, 'worried'], [a('he woke'), 'love']], pose=[[0, 'reach'], [a('he woke'), 'armsUp']], at=a(0.05), **STEFF),
    head('In Go the Phages', a('They gave', -0.1), 'paper', 100, until=WK - 0.005), head('3 Days Later: Awake!', a('he woke', -0.3), size=100),
], **OUT)
a = A('S58')
BT = a('But it shows', -0.1)
scene('S58', [
    lab('window', 'shelf'), X('germ', 1100, 560, r=[[0, 120], [BT, 120], [min(1, a('beat a', 0.6)), 70]], color='red', dead=ramp(a('beat a'), min(1, a('beat a', 0.7))), at=a(0.1)),
    X('phage', ramp(BT, a('one way', 0.4), 840, 960), 520, s=170, rot=20, at=a('experiment', -0.3), sfx=[[a('experiment'), 'appear', 3]]), X('pill', ramp(BT, a('one way', 0.4), 1420, 1260), 540, s=100, at=a('one way', -0.4), sfx=[[a('beat a'), 'zap', 5]]),
    ch('kiki', 460, G, 320, [[0, 'neutral'], [BT, 'excited']], pose=[[0, 'shrug'], [BT, 'point']], at=a(0.05), **STEFF),
    head('Still an Experiment', a(0.2), 'paper', 96, until=BT - 0.005), head('More Than 1 Way to Win', BT, size=88),
], **OUT)

# ================================================================ 11. The Fightback
a = A('S59')
HM, FI = a('An AI looked', -0.1), a('And one of', -0.1)
scene('S59', [
    lab('board', bx=1200), X('scan', 1200, 420, cols=14, rows=6, gap=66, hx=9, hy=2, k=ramp(HM, FI), hit=ramp(FI, a('its finds', 0.4)), at=a(0.1), until=a('kills even', -0.1), sfx=[[HM, 'zap', 4], [FI, 'reveal', 5]]),
    pic('molecule', 1010, 390, s=95, glow=1, at=a('kills even', -0.1)), X('germ', 1480, 420, r=84, color='red', dead=ramp(a('tough bacteria', 0.1), a('tough bacteria', 0.8)), at=a('kills even'), sfx=[[a('tough bacteria', 0.2), 'jump', 4]]),
    ch('stella', 420, G, 320, [[0, 'happy'], [HM, 'amazed'], [FI, 'excited']], pose=[[0, None], [HM, 'point'], [FI, 'armsUp']], at=a(0.1), **COAT('stella')),
    head('AI Is Helping', a(0.2), 'paper', 110, until=HM - 0.005), head('100 Million in 3 Days!', HM, size=96, until=FI - 0.005), head('1 Beats Tough Bacteria', FI, size=88), source('MIT, 2020. In the lab, not yet a medicine', FI),
], **OUT)
a = A('S60')
FN = a('The first new', -0.1)
scene('S60', [
    lab('window', 'shelf'), X('pill', 1100, 540, s=[[a('a new kind'), 0], [a('a new kind', 0.7), 190]], color='aqua', at=a('a new kind', -0.05), sfx=[[a('a new kind'), 'reveal', 5]]), dict(t='ring', x=1100, y=540, r=270, color='lemon', w=12, at=FN),
    *[X('pill', 860 + 240 * i, [[a(0.15 + 0.2 * i), 300], [a(0.9 + 0.2 * i), 560]], s=70, seed=i, color=('flamingo', 'lemon', 'grape')[i], at=a(0.15 + 0.2 * i), until=a('a new kind', -0.2)) for i in range(3)],
    ch('stella', 480, G, 330, [[0, 'happy'], [a('a new kind'), 'amazed'], [FN, 'excited']], pose=[[0, None], [a('a new kind'), 'point'], [FN, 'armsUp']], at=a(0.1), **COAT('stella')),
    head('New Drugs Are Arriving', a(0.2), 'paper', 92, until=a('In twenty', -0.1) - 0.005), head('Approved in 2025', a('In twenty', -0.1), 'paper', 100, until=FN - 0.005), head('First in Almost 30 Years!', FN, size=88), small('For Simple Bladder Infections', 1100, 870, a('bladder'), 48),
], **OUT)
a = A('S61')
SB = a('Like a subs', -0.1)
scene('S61', [
    place('office', 'window'), pic('subs', 1230, 560, s=105, v=ramp(a('it pays'), SB, 0, 4), at=a('For some new', -0.1), sfx=[[a('it pays'), 'step', 5], [a('every year'), 'tick', 4]]),
    X('pill', 1230, 800, s=80, color='aqua', at=a('however little', -0.1)),
    X('coins', 1230, 850, n=12, k=ramp(a('money problem', -0.3), a('money problem', 0.5)), scale=1.4, at=a('money problem', -0.4), until=a('it pays', -0.2)),
    ch('reggie', 440, G, 340, [[0, 'thinking'], [a('it pays'), 'amazed'], [SB, 'excited']], pose=[[0, 'chin'], [a('it pays'), 'point'], [SB, 'armsUp']], at=a(0.1), **COAT('reggie')),
    head("England's Money Trick", a(0.2), 'paper', 92, until=a('it pays', -0.1) - 0.005), head('Paid Every Year', a('it pays', -0.1), size=100, until=SB - 0.005), head('Like a Subscription!', SB, size=96),
], **OUT)
a = A('S62')
TK, DA, NS = a('Take antibiotics', -0.1), a("Don't ask", -0.1), a('And never', -0.1)
scene('S62', [
    home('window'),
    X('pill', 760, 480, s=110, at=TK, sfx=[[TK, 'appear', 4]]), pic('ok', 850, 570, s=55, at=a('exactly')), X('virus', 1160, 480, r=84, at=DA, sfx=[[DA, 'appear', 3]]), strike(1160, 480, 130, a('when you have', 0.3)),
    X('pill', 1510, 480, s=70, color='grape', at=NS), X('pill', 1640, 480, s=70, color='grape', seed=2, at=a('share')), strike(1575, 480, 130, min(0.97, a('share', 0.3))),
    small("As the Doctor Says", 760, 740, TK, 44), small('Not for a Cold', 1160, 740, DA, 44), small('Never Share', 1575, 740, NS, 44),
    ch('tess', 400, G, 320, [[0, 'happy'], [TK, 'neutral'], [NS, 'proud']], pose=[[0, 'point'], [TK, None], [DA, 'shrug'], [NS, 'armsUp']], at=a(0.05), **DOC),
    head('What Can You Do?', a(0.1), size=100),
], **OUT)
a = A('S63')
EI = a('Every infection', -0.1)
scene('S63', [
    home('window'),
    *[thing(k, x, 470, 300, act=1, at=a(w, -0.2), sfx=[[a(w, -0.2), s, 4]]) for (k, x, _, _), w, s in zip(SHELF3, ('Soap', 'Vaccines', 'Clean water'), ('appear', 'reveal', 'glide_down'))],
    *[small(s, x, 775, a(w, -0.1), 56) for (_, x, s, _), w in zip(SHELF3, ('Soap', 'Vaccines', 'Clean water'))],
    *[X('germ', 720 + 185 * i, 850, r=46, color='red', seed=i, dead=ramp(min(1, EI + 0.02 + 0.06 * i), min(1, EI + 0.1 + 0.06 * i)), at=EI) for i in range(5)],
    ch('tess', 400, G, 320, [[0, 'happy'], [a('Soap'), 'excited'], [EI, 'proud']], pose=[[0, None], [a('Soap'), 'point'], [EI, 'armsUp']], entrance='none', **DOC),
    head('Remember Our List?', a(0.1), 'paper', 100, until=EI - 0.005), head('Fewer Chances to Learn!', EI, size=88),
], **OUT)

# ================================================================ 12. The Lucky Ones
a = A('S64')
OP, SO, BL = a('Operations', -0.1), a('A sore throat', -0.1), a('Even a blister', -0.1)
scene('S64', [
    place('courtyard'),
    ch('bo', 620, G, 320, [[OP, 'worried'], [a('be scary', 0, 0), 'scared']], pose=[[OP, None], [a('be scary', 0, 0), 'hug']], at=OP, **GOWN('bo')), ch('stella', 980, G, 320, [[SO, 'worried'], [a('be scary', 0, 1), 'scared']], pose=[[SO, 'hug']], at=SO, **SCARF), ch('kiki', 1340, G, 320, [[BL, 'worried'], [min(1, a('be scary', 0, 2)), 'scared']], pose=[[BL, None], [min(1, a('be scary', 0, 2)), 'armsUp']], at=BL, **TENNIS),
    name('An Operation', 620, OP), name('A Sore Throat', 980, SO), name('A Blister', 1340, BL),
    head('What If They Stopped?', a('stopped', -0.1), 'paper', 96, until=OP - 0.005), head('All of This Would Be Scary', OP, 'flamingo', 84),
], **OUT)
a = A('S65')
LU = a("We're the lucky", -0.1)
scene('S65', [
    place('white', eve=ramp(LU, a('who got', 0.4), 1, 0)),
    ch('kiki', 760, G, 320, [[0, 'sad'], [LU, 'happy']], pose=[[0, None], [LU, 'wave']], at=a(0.1), **TENNIS), name('Calvin', 760, a('Calvin', -0.1)),
    ch('ollie', 440, G, 320, [[LU, 'proud'], [min(1, a('leave it')), 'happy']], pose=[[LU, None], [a('who got'), 'wave']], at=LU),
    head("Calvin's World", a(0.2), 'paper', 110, until=LU - 0.005), head("We're the Lucky Ones", LU, size=96),
], **OUT)
a = A('S66')
SL, SA, EB = a('But we could lose', -0.1), a('Or we could', -0.1), a('And this time', -0.1)
scene('S66', [
    place('house', on=[[0, 9], [SL, 9], [a('slowly', 0.6), 3], [SA, 3], [a('save them', 0.7), 9]], sfx=[[SL, 'glide_down', 5], [SA, 'rise', 6]]),
    ch('ollie', 480, G, 320, [[0, 'neutral'], [SL, 'worried'], [SA, 'excited']], pose=[[0, 'shrug'], [SL, None], [SA, 'armsUp']], at=a(0.05)), ch('stella', 200, G, 300, [[EB, 'excited']], pose=[[EB, 'wave']], at=EB, entrance='peek'), ch('bo', 790, G, 300, [[EB, 'happy']], pose=[[EB, 'armsUp']], at=EB + 0.02, entrance='peek'),
    head('Not in 1 Night...', a(0.2), 'paper', 100, until=SL - 0.005), head('...But Slowly', SL, 'flamingo', 110, until=SA - 0.005), head('Or We Save Them!', SA, size=110, until=EB - 0.005), head('Everybody Can Help', EB, size=100),
], **OUT)
end_screen('S67', who=('ollie', 'kiki'), videos='many more videos', first=[(None, 'What Would\nWorry You Most?'), ('Tell us', 'Tell Us\nin the Comments!')])
end_sky()

# ---------------------------------------------------------------- write
finish_places()
fit_captions()
finish_checked(expect=[f'S{i:02d}' for i in range(1, 68)])
