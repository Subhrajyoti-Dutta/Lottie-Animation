"""Writes scenes.json for video 005 (The Wow! signal). Times are fractions of each scene.

Run: python3 videos/005-wow-signal/make_scenes.py
Every action is timed to the narrator's word with a('phrase'): the moment that phrase is spoken (from
narration/timing.json, so a re-recorded narration re-times everything automatically).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
import scenekit as sk
from channel import end_screen, finish_checked
from captions import fit_captions
from places import finish_sky
init(__file__)
sk.KEEP.update({w: w for w in ('SETI', '6EQUJ5')})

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
    a.c = c
    a.s = lambda phrase, d=0.0, occ=0: (phrase + d) if isinstance(phrase, (int, float)) else wsec(sid, phrase, occ) + d
    a.end = c(last)
    a.sec = secs(sid)
    return a



# ---------------------------------------------------------------- helpers
G = 950  # where the cast stands


def X(name, x, y, **k): return dict(t='x005_' + name, x=x, y=y, enter=k.pop('enter', 'fade'), **k)
def night(**k): return X('night', 960, 540, ident='night', **k)
def room(**k): return X('room', 960, 540, ident='room', **k)
def city(**k): return X('city', 960, 540, ident='city', **k)
def lineup(**k): return X('lineup', 960, 540, ident='lineup', **k)
def ear(x, y, s, **k): return X('bigear', x, y, s=s, ident='bigear', **k)
def hb(): return [dict(t='x005_headband', at='head', dy=8)]


def quote(s, x, y, at, size=46, w=1100, color='lemon', **k):
    return dict(t='text', s='"' + s + '"', x=x, y=y, size=size, color=color, font='body', w=w, at=at, **k)


def small(s, x, y, at=0, size=42, color='paper', **k):
    return dict(t='text', s=s, x=x, y=y, size=size, color=color, at=at, **k)


OUT = dict(floor=False)            # scenes that bring their own ground
STRIP = dict(w=520, h=640, rows=14, sig=True, end=14, wrow=3, ident='strip')
SX, SY = 1010, 470                 # the paper strip above the printer


def strip(x=SX, y=SY, **k): return X('printout', x, y, **{**STRIP, **k})
def printer(x=SX, y=790, **k): return X('printer', x, y, ident='printer', **k)


# ================================================================ 1. One Word in Red
a = A('S01')
scene('S01', [
    room(),
    strip(scroll=[[0, 0], [a('stops', -0.5), 13.6], [a('stops', 0.6), 14]], sfx=[[a('Rows'), 'tick', 3], [a('stops'), 'appear', 3]]),
    printer(),
    tx('1977', 610, 500, 100, 'lemon', at=a('1977'), until=a('Ones', 0.6)),
    ch('ollie', 540, G, 320, [[0, 'neutral'], [a('boring'), 'tired'], [a('Blank'), 'tired'], [a('stops'), 'amazed']], look=[6, 0], entrance='none'),
], **OUT)
a = A('S02')
scene('S02', [
    room(),
    strip(scroll=14, reveal=[[a('turn into letters', -0.5), 0], [a('turn into letters', 1.1), 6]],
          circle=[[a('draws a circle'), 0], [a('around them', 0.7), 1]], wow=[[a('writes one', 0.3), 0], [a('Wow!', -0.1), 1]],
          sfx=[[a('turn into letters', -0.3), 'reveal', 2], [a('draws a circle', 0.1), 'stretch', 3], [a('writes one', 0.4), 'card', 2]]),
    printer(),
    ch('ollie', 540, G, 320, [[0, 'amazed'], [a('grabs'), 'excited'], [a('writes'), 'thinking'], [a('Wow!'), 'amazed']], look=[6, 0],
       pose=[[0, None], [a('grabs'), 'point'], [a('Wow!', 0.8), 'armsUp']]),
], **OUT)
a = A('S03')
scene('S03', [
    room(until=a(0.9)), night(at=a(0.0)),
    ear(880, 860, 92, at=a(0.2), wave=[[a('heard something', -0.6), 0], [a('thirty times', 0.4), 0.99], [a('And then'), 1], [a('And then', 0.05), 0]]),
    strip(x=[[0, SX], [a(0.2), SX], [a(1.5), 1175]], y=[[0, SY], [a(0.2), SY], [a(1.5), 800]], scale=[[0, 1], [a(0.2), 1], [a(1.5), 0.06]], scroll=14, reveal=6, circle=1, wow=1, until=a(1.5)),
    tx('This Really Happened!', 880, 150, 68, 'paper', at=a(0.2), until=a('heard something', -0.2)),
    tx('30 Times Louder Than the Hiss', 880, 150, 64, 'lemon', at=a('thirty times', -0.4), until=a('It lasted', -0.1)),
    tx('A Little Over a Minute', 880, 150, 64, 'paper', at=a('It lasted'), until=a('And then', -0.1)),
    tx('Gone. Never Heard Again.', 880, 150, 64, 'flamingo', at=a('it was gone', -0.2)),
    X('meter', 1690, 480, h=560, w=110, level=[[a('heard something'), 0], [a('thirty times', 0.3), 30], [a('it was gone', -0.2), 30], [a('it was gone', 0.8), 0]],
      at=a('A radio telescope'), sfx=[[a('thirty times'), 'rise', 2], [a('it was gone'), 'glide_down', 3]]),
    ch('kiki', 200, G, 240, [[0, 'happy'], [a('thirty times'), 'amazed'], [a('it was gone'), 'confused'], [a('Nobody'), 'sad']], at=a('heard something', -0.5)),
], **OUT)
a = A('S04')
scene('S04', [
    night(), ear([[0, 880], [a(0.1), 880], [a(1.6), 960]], [[0, 860], [a(1.6), 865]], [[0, 92], [a(0.1), 92], [a(1.6), 60]]),
    ch('stella', 1480, G, 320, [[0, 'happy'], [a('Aliens'), 'excited'], [a('nobody could prove'), 'proud']], pose=[[0, None], [a('Aliens'), 'armsUp'], [a('nobody could prove'), None]], at=a(0.4), wear=hb()),
    tx('Aliens!', 1480, 400, 96, 'lemon', at=a('Aliens'), until=a('nobody could prove', -0.1), sfx=[[a('Aliens'), 'appear', 2]]),
    ch('tess', 440, G, 310, [[0, 'neutral'], [a("isn't so sure"), 'thinking'], [a('nobody could prove'), 'confused']], at=a('Tess', -0.2)),
    tx('Hmm...', 440, 410, 84, 'paper', at=a("isn't so sure"), until=a('nobody could prove', -0.1)),
    tx('Almost 50 Years. No Proof.', 960, 170, 76, 'paper', at=a('fifty years')),
], **OUT)
a = A('S05')
END5 = a('So, did aliens', -0.3)
scene('S05', [
    night(), ear(960, 865, 60, until=a('But in December', 0.9)),
    dict(t='paper', x=960, y=270, w=500, h=280, title='The Astrophysical Journal', lines=4, at=a('a team of'), until=END5, sfx=[[a('published'), 'card', 2]]),
    X('magnetar', 560, 620, r=44, at=a('a dead star', -0.2), until=END5), small('A Dead Star', 560, 800, at=a('a dead star'), until=END5),
    X('cloud', 960, 620, n=26, r=110, at=a('a cloud of', -0.1), until=END5), small('Cold Gas', 960, 800, at=a('cold gas', -0.1), until=END5),
    X('box', 1360, 715, w=250, h=160, s='OLD DATA', size=30, open=[[a('a box of', 0.3), 0], [a('nobody had opened'), 1]], at=a('a box of', -0.2), until=END5), small('Old Data', 1360, 800, at=a('old data', -0.1), until=END5),
    tx('Did Aliens Message Us\nin 1977?', 960, 420, 108, 'lemon', at=a('So, did aliens'), sfx=[[a('So, did aliens', 0.1), 'big', 2]]),
    ch('stella', [[0, 1480], [a(0.2), 1480], [a(1.8), 1680]], G, [[0, 320], [a(1.8), 280]], [[0, 'happy'], [a('a dead star'), 'amazed'], [a('a box of'), 'thinking'], [a('So, did aliens'), 'excited']], wear=hb()),
    ch('tess', [[0, 440], [a(0.2), 440], [a(1.8), 240]], G, [[0, 310], [a(1.8), 280]], [[0, 'confused'], [a('new answer'), 'amazed'], [a('a dead star'), 'thinking'], [a('So, did aliens'), 'happy']]),
], **OUT)

# ================================================================ 2. The Ear in the Field
a = A('S06')
scene('S06', [
    night(),
    ear(930, 870, 112, at=a('meet the machine', -0.6), sfx=[[a('meet the machine'), 'rise', 2]]),
    tx('Big Ear', 930, 150, 120, 'lemon', at=a('Big Ear')),
    small('Ohio State University', 930, 260, at=a('Ohio State'), size=50),
    small('Near Delaware, Ohio', 930, 330, at=a('Delaware, Ohio'), size=42, color='aqua'),
    ch('kiki', 190, G + 20, 230, [[0, 'happy'], [a('Big Ear'), 'amazed'], [a('Delaware'), 'happy']], pose=[[0, 'wave'], [a('meet the machine', 0.8), 'point'], [a('Ohio State'), None]], at=a(0.3)),
], **OUT)
a = A('S07')
scene('S07', [
    night(),
    ear(930, 870, 112, wave=[[a('Radio waves'), 0], [a('into a receiver', 0.7), 1]], sfx=[[a('Radio waves', 0.1), 'glide_down', 2], [a('into a receiver', 0.6), 'reveal', 3]]),
    X('dish', 930, 560, s=210, at=a('giant round dish', -0.3), until=a('looked more like', 0.2)),
    dict(t='strike', x=930, y=430, s=230, at=a("you're imagining"), until=a('looked more like', 0.2), sfx=[[a("you're imagining"), 'tick', 3]]),
    tx('Like a Huge Metal Parking Lot', 930, 150, 68, 'lemon', at=a('huge metal'), until=a('Radio waves', -0.2)),
    small('Flat Reflector', 1560, 400, at=a('flat metal reflector'), size=40), small('Curved Wall', 320, 410, at=a('curved metal wall'), size=40), small('Receiver', 1290, 940, at=a('a receiver', -0.2), size=40),
    ch('kiki', [[0, 190], [a('looked more like', -0.6), 190], [a('huge metal', 0.4), 520], [a('Radio waves', -0.8), 760], [a('Radio waves', 0.8), 700]], [[0, G + 20], [a('looked more like', -0.6), G + 20], [a('huge metal', 0.4), 830]],
       [[0, 230], [a('looked more like', -0.6), 230], [a('huge metal', 0.4), 150]], [[0, 'happy'], [a('huge metal'), 'excited'], [a('Radio waves'), 'amazed'], [a('a receiver'), 'excited']]),
], **OUT)
a = A('S08')
WX, WY, WW, WH = 1270, 420, 800, 420
beamline = dict(t='line', x=690, y=790, dx=180, dy=-150, color='lemon', w=5, dashed=True)
scene('S08', [
    night(),
    ear([[0, 930], [a("couldn't swing", -0.5), 930], [a("couldn't swing", 1.0), 520]], [[0, 870], [a("couldn't swing", 1.0), 900]], [[0, 112], [a("couldn't swing", -0.5), 112], [a("couldn't swing", 1.0), 64]]),
    dict(t='globe', x=330, y=390, r=125, at=a('let the Earth', -0.2), sfx=[[a('let the Earth'), 'appear', 2]]), small('Earth Turns', 330, 575, at=a('our planet turns', -0.1)),
    X('sky', WX, WY, w=WW, h=WH, drift=-60, at=a('the sky slowly', -0.3), cid=1, ident='win'),
    small('Like a Train Window', WX, 130, at=a('train window', -0.3), size=56, color='lemon', until=a('Big Ear just stared', 0.4)),
    dict(beamline, at=a('stared at')),
    ch('kiki', [[0, 700], [a(0.2), 700], [a("couldn't swing", 0.4), 1180]], [[0, 830], [a(0.2), 830], [a("couldn't swing", 0.4), G]], [[0, 150], [a("couldn't swing", 0.4), 230]],
       [[0, 'excited'], [a("couldn't swing"), 'confused'], [a('let the Earth'), 'happy'], [a('train window'), 'love'], [a('waited'), 'neutral']]),
], **OUT)
a = A('S09')
CR0, CR1 = a('Any single point', -0.1), a('Seventy-two seconds!', 0.3)
scene('S09', [
    night(), ear(520, 900, 64), dict(t='globe', x=330, y=390, r=125), small('Earth Turns', 330, 575),
    X('sky', WX, WY, w=WW, h=WH, drift=-60, cid=1, ident='win', src=[[0, -470], [CR0, -470], [CR1, 470]]),
    dict(beamline),
    dict(scale=[[0, 1], [a('Remember', -0.1), 1], [a('Remember', 0.7), 1.7]], **counter(0, 72, x=WX, y=[[0, 130], [a('Remember', -0.1), 130], [a('Remember', 0.7), 420]], suffix=' s', size=100, at=CR0,
            secs=round((CR1 - CR0) * a.sec, 2), color='lemon')),
    ch('kiki', 1180, G, 230, [[0, 'neutral'], [CR0, 'amazed'], [a('Remember'), 'excited']], pose=[[0, None], [a('Remember'), 'point']]),
], **OUT)
a = A('S10')
scene('S10', [
    night(), ear([[0, 520], [a(0.2), 520], [a(1.6), 545]], 900, [[0, 64], [a(0.2), 64], [a(1.6), 70]]),
    ch('kiki', [[0, 1180], [a(0.0), 1180], [a(2.2), 2120]], G, 230, 'happy', until=a(2.3)),
    tx('1973', 600, 180, 100, 'lemon', at=a('In 1973'), until=a('This is called', -0.1)),
    small('First to Listen for Aliens, Full Time', 600, 290, at=a('to listen for aliens'), size=46, until=a('This is called', -0.1)),
    tx('SETI', 600, 180, 120, 'lemon', at=a('This is called', 0.4), until=a('the printouts', -0.2)),
    small('The Search for Extraterrestrial Intelligence', 600, 300, at=a('the Search for'), size=42, until=a('the printouts', -0.2)),
    strip(1360, 540, w=440, h=500, rows=11, sig=False, scroll=[[a('Night after night', -0.3), 0], [1, 26]], at=a('Night after night', -0.5), ident='strip'), printer(1360, 790, at=a('Night after night', -0.5)),
    ch('ollie', 1770, G, 240, [[0, 'happy'], [a('Night after night', 1.0), 'neutral'], [a('Nothing.'), 'tired']], at=a('Night after night', 0.2)),
    stamp('Nothing', 600, 260, at=a('Nothing.'), color='red', size=120),
], **OUT)

# ================================================================ 3. Six Letters on a Printout
a = A('S11')
scene('S11', [
    night(), ear(545, 900, 72, wave=[[a('running all on its own', -0.4), 0], [a('Nobody', 1.2), 1]], sfx=[[a('running all on its own'), 'glide_down', 3]]),
    tx('August 15, 1977', 600, 205, 92, 'lemon', at=a('August')),
    small('Nobody Was Listening', 600, 310, at=a('Nobody'), size=50),
    strip(1360, 540, w=440, h=500, rows=11, sig=False, scroll=[[a('Just a computer', -0.4), 0], [1, 9]], ident='strip', at=0, sfx=[[a('quietly printing'), 'tick', 3]]), printer(1360, 790),
    dict(t='icon', k='moon', x=1700, y=200, s=130),
], **OUT)
a = A('S12')
L6 = ['Six.', 'E.', 'Q.', 'U.', 'J.', 'Five']
scene('S12', [
    room(),
    strip(rows=[[0, 11], [0.09, 14]], w=[[0, 440], [0.09, 520]], h=[[0, 500], [0.09, 640]], scroll=[[0, 9], [a('Until he found', -0.6), 13.5], [a('Until he found', 0.4), 14]], reveal=[k for i, s in enumerate(L6) for k in ([a(s), i], [a(s, 0.3), i + 1])],
          circle=[[a('Five', -0.2), 0], [a('Five', 0.6), 1]], sfx=[[a('Until he found', 0.2), 'reveal', 2]] + [[a(s), 'tick', 3] for s in L6[1:5:2]]),
    printer(),
    ch('ollie', 540, G, 320, [[0, 'happy'], [a('boring job'), 'tired'], [a('Until he found'), 'amazed'], [a('Five'), 'shocked']], look=[6, 0], at=a('Jerry Ehman', -0.4)),
    name_tag('Jerry Ehman', 540, 1010, at=a('Jerry Ehman')),
], **OUT)
a = A('S13')
scene('S13', [
    tx('6EQUJ5', 820, 330, 190, 'lemon', ident='code', at=a(0.1), enter='fade', sfx=[[a(0.2), 'appear', 3]]),
    badge(820, 170, at=a('a myth'), s='myth'),
    tx('A Secret Code?', 820, 540, 76, 'paper', at=a('a secret code', -0.5), until=a("It's a volume", -0.2)),
    dict(t='strike', x=820, y=540, s=180, at=a('a secret code', 0.4), until=a("It's a volume", -0.2), sfx=[[a('a secret code', 0.4), 'tick', 3]]),
    tx('A Volume Meter!', 820, 540, 84, 'aqua', at=a("It's a volume")),
    X('meter', 1330, 420, h=600, w=130, level=[[a("It's a volume"), 0]] + [[a("It's a volume", 0.3 * i), v] for i, v in enumerate([0, 9, 4, 17, 11, 25, 14, 30, 6, 12], 0) if i], at=a("It's a volume", -0.2), sfx=[[a("It's a volume", 0.2), 'rise', 3]]),
    ch('ollie', 440, G, 280, [[0, 'happy'], [a('not a secret'), 'neutral'], [a("It's a volume"), 'proud']]),
    ch('stella', 1660, G, 280, [[0, 'excited'], [a('not a secret'), 'shocked'], [a("It isn't something"), 'sad'], [a("It's a volume"), 'thinking']], at=a('a myth'), wear=hb()),
], morph=True)
a = A('S14')
scene('S14', [
    tx('How Loud Was the Sky?', 960, 130, 68, 'paper', at=a('how loud', -0.2), until=a('it ran out', -0.2)),
    tx('Out of Numbers? Use Letters!', 960, 130, 68, 'lemon', at=a('it ran out')),
    X('scale', 960, 690, w=1600, h=440, n=[[a('A blank space'), 0], [a('A blank space', 0.4), 1], [a('one, two', -0.1), 1], [a('to nine', 0.3), 10], [a('A is louder', -0.1), 10], [a('A is louder', 0.4), 11], [a('B is louder', -0.1), 11], [a('B is louder', 0.3), 12],
      [a('And so on', -0.7), 12], [a('And so on', 0.5), 31]], at=0.03, sfx=[[a('one, two'), 'rise', 3], [a('And so on'), 'rise', 2]]),
    ch('ollie', 300, G, 200, [[0, 'happy'], [a('ran out of numbers'), 'amazed'], [a('And so on'), 'excited']]),
    ch('stella', 1640, G, 200, [[0, 'thinking'], [a('switched to letters'), 'amazed'], [a('And so on'), 'happy']], wear=hb()),
], morph=True)
a = A('S15')
VALS = [6, 14, 26, 30, 19, 5]
CH = dict(w=1100, h=580, vals=VALS, ident='chart')
KN = [k for i, s in enumerate(['Six.', 'Then E', 'Q, louder', 'And U', 'Then J', 'And five']) for k in ([a(s, -0.1), i], [a(s, 0.8), i + 1])]
scene('S15', [
    X('chart', 1040, 510, n=[[0, 0]] + KN, at=a(0.0), sfx=[[a('And U', 0.3), 'rise', 2], [a('And five', 0.4), 'glide_down', 3]], **CH),
    tx('The Peak!', 1040, 120, 68, 'lemon', at=a("That's the peak"), until=a('The signal climbed', -0.1)),
    tx('Climbed, Peaked, Faded', 1040, 120, 64, 'paper', at=a('climbed')),
    ch('ollie', 270, G, 290, [[0, 'happy'], [a('Q, louder'), 'amazed'], [a("That's the peak"), 'excited'], [a('faded'), 'neutral']], pose=[[0, None], [a('Six.'), 'point'], [a("That's the peak"), 'armsUp'], [a('Then J'), None]]),
], morph=True)
a = A('S16')
scene('S16', [
    X('chart', 1040, 510, n=6, beam=[[a("That's exactly"), 0], [a('one point in the sky', 1.0), 1]], sfx=[[a("That's exactly"), 'reveal', 2]], **CH),
    tx('72 Seconds?', 1040, 120, 68, 'lemon', at=a('Seventy-two'), until=a("That's exactly", -0.1)),
    tx('A Perfect Match!', 1040, 120, 68, 'aqua', at=a("That's exactly"), until=a('A plane would', -0.2)),
    X('plane', 1040, 230, span=1300, s=130, fly=[[a('A plane would'), -0.1], [a('A transmitter', -0.2), 1.1]], at=a('A plane would'), until=a('A transmitter'), sfx=[[a('A plane would', 0.1), 'fast', 3]]),
    tx('A Plane? Too Fast', 1040, 120, 60, 'paper', at=a('A plane would'), until=a('A transmitter', -0.1)),
    tx("On the Ground? Wouldn't Drift", 1040, 120, 60, 'paper', at=a('A transmitter'), until=a('But this rose', -0.1)),
    tx('Far Out in Space!', 1040, 120, 72, 'lemon', at=a('far out in space', -0.2)),
    ch('ollie', 270, G, 290, [[0, 'confused'], [a("That's exactly"), 'amazed'], [a('A plane would'), 'thinking'], [a('But this rose'), 'happy'], [a('far out'), 'excited']], pose=[[0, None], [a('far out'), 'armsUp']]),
])
a = A('S17')
scene('S17', [
    X('chart', [[0, 1040], [a(0.0), 1040], [a(1.1), 560]], [[0, 510], [a(0.0), 510], [a(1.1), 450]], n=6, beam=1, scale=[[0, 1], [a(0.0), 1], [a(1.1), 0.56]], **CH),
    tx('Clue 1: 72 Seconds', 560, 700, 58, 'lemon', at=a('first clue')),
    dict(t='rect', x=1360, y=450, w=560, h=340, rx=30, fill='grid', stroke='paper', at=a('The second one', -0.2)),
    tx('?', 1360, 450, 220, 'paper', at=a('The second one'), sfx=[[a('The second one'), 'card', 2]]), tx('Clue 2', 1360, 700, 58, 'aqua', at=a('even bigger', -0.3)),
    ch('ollie', [[0, 270], [a(0.2), 270], [a(1.6), 960]], G, [[0, 290], [a(1.6), 260]], [[0, 'happy'], [a('even bigger'), 'amazed']]),
])

# ================================================================ 4. The Magic Number
DIAL = dict(w=1500, ident='dial')
a = A('S18')
scene('S18', [
    tx('1959', 960, 170, 110, 'lemon', at=a('1959', -0.2), until=a('If aliens', -0.1)),
    tx('Which Channel Would Aliens Use?', 960, 170, 66, 'lemon', at=a('If aliens', 0.2)),
    X('dial', 960, 430, spin=[[a('asked a simple'), 0], [1, 900]], at=a('asked a simple', -0.2), sfx=[[a('which channel'), 'appear', 2]], **DIAL),
    ch('bo', 560, G, 290, [[0, 'happy'], [a('asked a simple'), 'thinking'], [a('which channel'), 'confused']], at=a('Two physicists', -0.2)), name_tag('Giuseppe Cocconi', 560, 1010, at=a('Giuseppe')),
    ch('reggie', 1360, G, 310, [[0, 'happy'], [a('asked a simple'), 'neutral'], [a('which channel'), 'thinking']], at=a('Two physicists', 0.2)), name_tag('Philip Morrison', 1360, 1010, at=a('Philip Morrison')),
])
a = A('S19')
CT = a("It's like Kiki", -0.5)
scene('S19', [
    city(at=CT),
    X('dial', 960, 430, spin=[[0, 900], [a("It's like Kiki"), 3600]], until=a("It's like Kiki", 0.2), **DIAL),
    tx('Billions of Channels', 960, 170, 72, 'paper', at=a('billions'), until=CT),
    ch('bo', 560, G, 290, 'confused', until=CT), ch('reggie', 1360, G, 310, 'thinking', until=CT),
    ch('kiki', [[0, 700], [a('huge city'), 700], [a('no address'), 960], [a('and no time'), 1160], [a('Where would'), 960]], G, 270, [[0, 'happy'], [a('huge city'), 'worried'], [a('Where would'), 'confused']], at=a("It's like Kiki", 0.1)),
    tx('No Address. No Time.', 960, 150, 68, 'paper', at=a('no address'), until=a('Where would', -0.1)),
    tx('Where Would You Go?', 960, 150, 76, 'lemon', at=a('Where would')),
])
a = A('S20')
scene('S20', [
    X('dial', 960, 250, spin=[[0, 0], [a('gives off', -0.5), 700], [a('same spot', 0.2), 1040]], band=[[a('same spot', -0.2), 0], [a('same spot', 0.8), 1]], sfx=[[a('same spot', 0.2), 'reveal', 2]], at=a('Their answer', -0.2), **DIAL),
    X('atom', 960, 640, scale=1.45, flip=[[a('gives off', -0.1), 0], [a('radio whisper', 1.6), 1]], at=a('hydrogen', -0.3), sfx=[[a('radio whisper'), 'glide_up', 3]]),
    small('Hydrogen', 520, 610, at=a('hydrogen'), size=64, color='aqua', until=a('gives off', -0.1)), small('The Most Common Element', 460, 690, at=a('most common'), size=42, until=a('gives off', -0.1)),
    small('A Tiny Radio Whisper', 460, 650, at=a('gives off', 0.1), size=48),
    ch('kiki', 1440, G, 260, [[0, 'confused'], [a('hydrogen'), 'happy'], [a('radio whisper'), 'amazed'], [a('Anyone who'), 'excited']]),
    ch('stella', 1700, G, 260, [[0, 'excited']], pose=[[0, 'armsUp']], at=a('Even aliens', -0.3), wear=hb()),
], morph=True)
a = A('S21')
TW = a('the tallest tower', -0.3)
scene('S21', [
    city(tower=[[0, 0], [TW, 0], [a('the tallest tower', 1.4), 1]], at=0),
    tx('A Natural Meeting Point', 960, 130, 68, 'paper', at=a('meeting point', -0.3), until=a('the hydrogen line', -0.2)),
    tx('The Hydrogen Line', 960, 130, 76, 'lemon', at=a('the hydrogen line'), sfx=[[a('the hydrogen line'), 'reveal', 2]]),
    ch('kiki', [[0, 1440], [a('would both head', -0.2), 1440], [a('the tallest tower', 1.4), 1130]], G, 260, [[0, 'worried'], [a('would both head'), 'happy'], [a('And for'), 'excited']], pose=[[0, None], [a('the tallest tower', 1.4), 'wave']]),
    ch('stella', [[0, 420], [a('would both head', -0.2), 420], [a('the tallest tower', 1.4), 790]], G, 260, [[0, 'confused'], [a('would both head'), 'happy'], [a('And for'), 'love']], pose=[[0, None], [a('the tallest tower', 1.4), 'waveL']], wear=hb(), at=a('Lost in a', -0.3)),
], morph=True)
a = A('S22')
scene('S22', [
    night(),
    X('dish', 560, 940, s=300, tilt=[[0, 20], [a('two nearby stars', -0.4), 20], [a('two nearby stars', 0.8), 42]], glow=[[a('strong signal', -0.2), 0], [a('strong signal', 0.4), 1], [a('a plane'), 1], [a('a plane', 0.6), 0]], sfx=[[a('strong signal'), 'zap', 2]]),
    tx('1960', 560, 170, 100, 'lemon', at=a(0.0)),
    ch('ollie', 980, G, 280, [[0, 'neutral'], [a('strong signal'), 'excited'], [a('a plane', 0.2), 'sad'], [a('Lesson one'), 'proud']], at=a('Frank Drake', -0.3)), name_tag('Frank Drake', 980, 1010, at=a('Frank Drake')),
    *[e for i, (x, y) in enumerate([(1240, 300), (1560, 210)]) for e in (dict(t='circle', x=x, y=y, r=42, fill='lemon', o=0.2, at=a('two nearby stars', i * 0.2)), dict(t='circle', x=x, y=y, r=17, fill='lemon', at=a('two nearby stars', i * 0.2)))],
    X('plane', 1300, 480, span=1400, s=170, fly=[[a('It turned out'), -0.1], [a('Lesson one', 0.6), 1.1]], at=a('It turned out'), until=a('Lesson one', 0.6), sfx=[[a('a plane', -0.3), 'fast', 3]]),
    tx("Lesson 1:\nIt's Usually Us", 1400, 520, 76, 'lemon', at=a('Lesson one', 0.5)),
], **OUT)
a = A('S23')
scene('S23', [
    X('dial', 960, 420, spin=1040, band=1, mark=[[a('landed right next', -0.4), 640], [a('right next to', 0.7), 66]], markO=[[a('landed right next', -0.4), 0], [a('landed right next', 0.1), 1]],
      fence=[[a('protected'), 0], [a('protected', 0.8), 1]], sfx=[[a('right next to', 0.3), 'impact', 2], [a('protected', 0.2), 'step', 3]], **DIAL),
    small('Wow!', 1026, 250, at=a('right next to', 0.7), size=56, color='lemon'),
    tx('Protected: No Broadcasting', 960, 660, 60, 'tangerine', at=a('protected', 0.3), until=a('A strong signal', -0.1)),
    tx("Not One of Ours?", 960, 660, 76, 'paper', at=a("wasn't supposed", -0.2)),
    ch('tess', 330, G, 290, [[0, 'neutral'], [a('right next to'), 'amazed'], [a('protected'), 'thinking'], [a("wasn't supposed"), 'confused']], at=a('Now, back', 0.2)),
    ch('kiki', 1600, G, 270, [[0, 'happy'], [a('tallest tower'), 'excited'], [a('Nobody is'), 'neutral'], [a("wasn't supposed"), 'amazed']], at=a('The Wow')),
])
a = A('S24')
scene('S24', [
    X('channels', 960, 660, w=1400, h=420, hot=31, lit=[[a('just one of', -0.3), 0], [a('just one of', 0.4), 1], [a('Natural radio', -0.2), 1], [a('Natural radio', 0.4), 0], [a('one person whistling', -0.2), 0], [a('one person whistling', 0.5), 1]],
      smear=[[a('spread across', -0.2), 0], [a('spread across', 0.9), 1], [a('A narrow signal', -0.1), 1], [a('A narrow signal', 0.6), 0]], at=0.03, sfx=[[a('just one of'), 'zap', 2], [a('spread across'), 'rise', 3], [a('one person whistling'), 'glide_up', 3]]),
    small('50 Channels', 960, 730, at=a('fifty channels'), size=44, until=a('Natural radio', 0.4)),
    tx('Just One Channel!', 960, 140, 72, 'lemon', at=a('just one of'), until=a('Natural radio', -0.1)),
    tx('Natural: Like a Crowd', 960, 140, 72, 'aqua', at=a('Natural radio', 0.2), until=a('A narrow signal', -0.1)),
    tx('Narrow: One Clear Whistle', 960, 140, 72, 'lemon', at=a('A narrow signal', 0.1), until=a('on Earth, the things', -0.1)),
    tx('Usually a Machine', 960, 140, 76, 'paper', at=a('on Earth, the things')),
    ch('tess', 330, G, 250, [[0, 'neutral'], [a('just one of'), 'amazed'], [a('one person'), 'happy'], [a('usually machines'), 'thinking']]),
    ch('kiki', 1600, G, 250, [[0, 'happy'], [a('like a crowd'), 'amazed'], [a('one person'), 'love'], [a('usually machines'), 'confused']]),
], morph=True)
a = A('S25')
IT = [('Strong', 'Strong'), ('Narrow', 'Narrow'), ('On the hydrogen', 'On the Hydrogen Line'), ("In a band where", 'In a Quiet Band'), ('And moving', 'Moving With the Stars')]
scene('S25', [
    dict(t='chips', x=960, y=200, vertical=True, gap=112, size=52, items=[s for _, s in IT], on=[k for i, (p, _) in enumerate(IT) for k in ([a(p, -0.1), i], [a(p, 0.3), i + 1])], colors=['aqua'] * 5, at=a('So put'), sfx=[[a(IT[i][0]), 'tick', 3] for i in (0, 2, 4)]),
    ch('stella', 1560, G, 310, [[0, 'happy'], [a('already celebrating'), 'excited']], pose=[[0, None], [a('already celebrating', -0.3), 'armsUp']], motion=[[0, 'idle'], [a('already celebrating'), 'bounce']], wear=hb(), at=a('Strong', -0.4)),
    ch('tess', 340, G, 300, [[0, 'neutral'], [a('one finger'), 'thinking'], [a('there was'), 'worried']], pose=[[0, None], [a('one finger'), 'point']]),
    tx('One Problem...', 960, 820, 72, 'flamingo', at=a('there was a problem', -0.3), sfx=[[a('there was a problem', -0.2), 'impact', 3]]),
], morph=True)

# ================================================================ 5. The Signal That Switched Off
W2 = dict(w=600, h=380, gap=100, horns=2, drift=-45, cid=2, ident='two')
a = A('S26')
F, L2 = a('past the first ear', -0.6), a('past the second one', 0.4)
scene('S26', [
    X('sky', 960, 470, src=[[0, -420], [F, -420], [L2, 700]], on1=[[F, 0], [a('past the first ear', 0.4), 1], [a('a few minutes later', 0.4), 1], [a('a few minutes later', 1.0), 0]], on2=[[a('past the second one', -0.3), 0], [a('past the second one', 0.4), 1], [0.95, 1], [0.99, 0]], srcO=[[0, 1], [0.95, 1], [0.99, 0]],
      at=a('It had two', -0.6), sfx=[[a('past the first ear'), 'reveal', 3], [a('past the second one'), 'reveal', 3]], **W2),
    tx('Two Ears, Side by Side', 960, 130, 68, 'lemon', at=a('It had two')),
    small('Something Real: First One, Then the Other', 960, 795, at=a('anything real'), size=48),
    ch('kiki', 1700, G, 240, [[0, 'happy'], [a('side by side'), 'amazed'], [a('past the first ear'), 'excited']]),
])
a = A('S27')
scene('S27', [
    X('sky', 960, 470, src=[[0, -420], [a(0.0), -420], [a('in one ear', 0.6), 0], [a('And then', 0.8), 230]], srcO=[[0, 0], [a(0.4), 0], [a('The Wow', 0.6), 1], [a('And then', -0.2), 1], [a('And then', 0.6), 0]], on1=[[a('showed up in one', -0.2), 0], [a('in one ear', 0.2), 1], [a('And then', 0.2), 1], [a('And then', 1.0), 0]], on2=0,
      sfx=[[a('in one ear'), 'reveal', 2], [a('And then'), 'glide_down', 3]], **W2),
    tx('Heard in One...', 650, 160, 56, 'lemon', at=a('in one ear')), tx('...But Not the Other', 1310, 160, 56, 'paper', at=a('never showed up')),
    tx('Switched Off?', 960, 800, 84, 'flamingo', at=a('switched off', -0.2), sfx=[[a('switched off'), 'impact', 3]]),
    ch('kiki', 1700, G, 240, [[0, 'excited'], [a('never showed up'), 'confused'], [a('switched off'), 'shocked']]),
])
a = A('S28')
SO = a('So nobody is sure', -0.1)
CHART5 = dict(s=135, ident='stars5')
scene('S28', [
    X('sky', 960, 470, on1=0, on2=0, until=SO, **W2),
    tx('Which Ear?', 960, 800, 84, 'lemon', at=a("didn't write"), until=SO),
    *[tx('?', x, 470, 190, 'lemon', at=a('which ear', d), until=SO, sfx=[[a('which ear', d), 'tick', 3]] if d == 0 else None) for x, d in ((610, 0), (1310, 0.25))],
    X('starchart', 880, 400, lines=[[SO, 0], [a('Sagittarius', 0.2), 1]], boxes=[[a('two small patches'), 0], [a('side by side', 0.3), 1]], at=SO, sfx=[[a('two small patches'), 'reveal', 2]], **CHART5),
    tx('Somewhere in Here', 960, 120, 64, 'lemon', at=a('The best guess')),
    ch('kiki', 1700, G, 240, [[0, 'shocked'], [a('Worse'), 'worried'], [SO, 'confused'], [a('The best guess'), 'thinking'], [a('Sagittarius'), 'amazed']]),
])
a = A('S29')
scene('S29', [
    X('starchart', 880, 400, boxes=1, **CHART5),
    tx('A Nightmare for Science!', 960, 120, 68, 'flamingo', at=a('nightmare', -0.2), until=a('So people went', -0.1)),
    tx("Can't Hear It Again? Can't Test It.", 960, 810, 54, 'paper', at=a("If you can't"), until=a('So people went', -0.1)),
    tx('So People Went Looking', 960, 120, 68, 'lemon', at=a('So people went')),
    ch('kiki', 1700, G, 240, [[0, 'amazed'], [a('nightmare'), 'scared'], [a('So people went'), 'excited']]),
    ch('tess', 260, G, 270, [[0, 'worried'], [a('Science works'), 'neutral'], [a("If you can't"), 'sad'], [a('So people went'), 'proud']], at=a('For a scientist')),
])

# ================================================================ 6. The Hunt
a = A('S30')
scene('S30', [
    night(), ear(880, 870, 100, wave=[[a('again and again', -0.6), 0], [a('And they heard', -0.4), 1]], at=a(0.0)),
    counter(0, 100, x=880, y=160, prefix='About ', suffix=' Tries', size=96, at=a('Around a hundred', -0.3), secs=1.6, color='lemon'),
    stamp('Nothing', 880, 330, at=a('nothing'), color='red', size=130),
    ch('ollie', 1690, G, 270, [[0, 'happy'], [a('again and again'), 'neutral'], [a('Around a hundred'), 'tired'], [a('nothing'), 'sad']]),
], **OUT)
a = A('S31')
scene('S31', [
    night(),
    ch('reggie', 860, G, 330, [[0, 'happy'], [a("wasn't a professional"), 'neutral'], [a("couldn't let this go"), 'proud']], at=a('Then came', 0.3), pose=[[0, None], [a('Reggie is playing'), 'wave'], [a("wasn't a professional"), None]]),
    name_tag('Robert Gray', 860, 1010, at=a('Robert Gray')),
    X('dish', 1300, 940, s=210, tilt=[[a('He was a data'), -5], [a("couldn't let this go", 0.6), -38]], at=a('He was a data', -0.3)),
    small('Not an Astronomer', 860, 190, at=a("wasn't a professional"), size=60, until=a('He was a data', -0.1)), small('A Data Analyst From Chicago', 860, 190, at=a('He was a data'), size=60, until=a('who simply', -0.1)),
    tx("He Couldn't Let It Go", 860, 190, 80, 'lemon', at=a('who simply')),
], **OUT)
a = A('S32')
N1, N2, VL = a('Nothing.', 0, 0), a('Nothing.', 0, 1), a('Then he got time')
scene('S32', [
    night(),
    tx('Gray Kept Looking', 960, 140, 72, 'lemon', at=a(0.0)),
    X('dish', 330, 940, s=190, tilt=-30, at=a('his own little', -0.2), sfx=[[a('swap meet'), 'appear', 2]]), small('Swap-Meet Dish', 330, 1000, at=a('swap meet', -0.2), size=38), stamp('Nothing', 330, 520, at=N1, size=76),
    X('dish', 840, 940, s=290, tilt=-34, color='aqua', at=a('He borrowed', -0.1)), small('Harvard', 840, 1000, at=a('Harvard'), size=38), stamp('Nothing', 840, 420, at=N2, size=76),
    *[X('dish', x, 940 - 8 * abs(i - 1), s=150, tilt=-38, at=round(VL + i * 0.02, 4)) for i, x in enumerate([1240, 1430, 1620])], small('Very Large Array', 1410, 1000, at=a('Very Large Array'), size=38), stamp('Nothing', 1430, 560, at=a('Still, nothing'), size=76),
    ch('reggie', [[0, 860], [a(0.1), 860], [a('his own little', 0.6), 530], [a('He borrowed', -0.1), 530], [a('He borrowed', 1.1), 1060], [VL, 1060], [a('Then he got time', 1.4), 1790]], G, [[0, 330], [a('his own little', 0.6), 230]],
       [[0, 'proud'], [N1, 'sad'], [a('He borrowed'), 'happy'], [N2, 'sad'], [VL, 'excited'], [a('Still, nothing'), 'tired']]),
], **OUT)
a = A('S33')
scene('S33', [
    dict(t='globe', x=520, y=470, r=230, at=a('the other side', -0.3), sfx=[[a('the other side'), 'move', 3]]),
    tx('Tasmania, Australia', 520, 150, 64, 'lemon', at=a('Tasmania', -0.2)),
    X('sky', 1300, 380, w=680, h=380, drift=-25, cid=3, at=a('that patch of sky', -0.2)),
    dict(t='clock', x=1160, y=720, r=90, rate=3.0, at=a('for hours', -0.4)),
    tx('It Never Came Back', 1300, 120, 60, 'flamingo', at=a('never came back', -0.2)),
    ch('reggie', 880, G, 260, [[0, 'happy'], [a('stays up'), 'excited'], [a('for hours'), 'neutral'], [a('never came back'), 'sad']], at=a(0.0)),
    ch('ollie', 1470, G, 240, [[0, 'happy'], [a('for hours'), 'tired'], [a('never came back'), 'sad']], at=a('Simon', -0.4)), name_tag('Simon Ellingsen', 1470, 1010, at=a('Simon')),
])
a = A('S34')
BIT = a('But the fish')
scene('S34', [
    night(),
    X('fish', 560, 805, tug=[[a('a pretty strong tug', -0.2), 0], [a('a pretty strong tug', 0.3), 1], [BIT, 0.8], [a('But the fish', 0.5), 0]], gone=[[a('But the fish', 0.2), 0], [a('never bit', 1.4), 1]], sfx=[[a('a pretty strong tug'), 'stretch', 2], [a('But the fish', 0.4), 'glide_up', 3]], at=0.03),
    tx('More Than 20 Years', 960, 130, 76, 'lemon', at=a('more than twenty', -0.2), until=a('He called', -0.1)),
    quote('a pretty strong tug on the cosmic fishing line', 1250, 760, a('a pretty strong tug', -0.2), size=48, w=860),
    ch('reggie', 470, G, 320, [[0, 'neutral'], [a('a pretty strong tug'), 'excited'], [a('But the fish'), 'shocked'], [a('never bit'), 'sad']], pose=[[0, 'point']]),
], morph=True, **OUT)
a = A('S35')
scene('S35', [
    X('starchart', 880, 370, boxes=1, pick=[[a('one good candidate', -0.2), 0], [a('one good candidate', 0.5), 1]], sfx=[[a('one good candidate'), 'reveal', 2]], at=0, **CHART5),
    tx('A Star Like Our Sun', 960, 110, 66, 'lemon', at=a('stars like our Sun', -0.2), until=a('No aliens', -0.2)),
    ch('kiki', 1540, G, 260, [[0, 'happy'], [a('looked for'), 'thinking'], [a('one good candidate'), 'excited'], [a('No aliens'), 'sad']], at=a('In 2020')), name_tag('Alberto Caballero', 1440, 1010, at=a('Alberto Caballero')),
    X('dish', 230, 940, s=135, tilt=30, glow=[[a('two big'), 0], [a('listened'), 1], [a('No aliens'), 0]], at=a('two big', -0.2)), X('dish', 480, 940, s=135, tilt=24, glow=[[a('two big'), 0], [a('listened'), 1], [a('No aliens'), 0]], at=a('two big', 0.1)),
    tx('No Aliens There, Either', 960, 110, 66, 'flamingo', at=a('No aliens')),
])
a = A('S36')
scene('S36', [
    night(),
    X('lighthouse', 1420, 945, s=430, at=0.03, sfx=[[a('like a lighthouse'), 'glide_up', 3]]),
    tx('What If It Repeats at Random?', 760, 140, 64, 'lemon', at=a('What if'), until=a('All that', -0.1)),
    tx("Still Not Ruled Out!", 700, 140, 72, 'paper', at=a("still wasn't"), until=a('Someone would', -0.1)),
    tx('About 2 More Months', 700, 140, 76, 'lemon', at=a('two more months', -0.6)), badge(700, 240, at=a('two more months', 0.1)),
    ch('reggie', 420, G, 300, [[0, 'thinking'], [a('Gray and'), 'neutral'], [a("still wasn't"), 'amazed'], [a('Someone would'), 'happy']]),
    ch('ollie', 1000, G, 270, [[0, 'neutral'], [a('worked it out'), 'thinking'], [a("still wasn't"), 'amazed'], [a('Someone would'), 'excited']], at=a('David Kipping', -0.4)), name_tag('David Kipping', 1000, 1010, at=a('David Kipping')),
], morph=True, **OUT)
a = A('S37')
scene('S37', [
    night(), X('lighthouse', 1420, 945, s=430),
    ch('ollie', 860, G, 270, [[0, 'happy'], [a('died'), 'sad']]),
    ch('reggie', [[0, 420], [a('died', -0.2), 420], [a('He never found', 1.4), -220]], G, 300, [[0, 'neutral'], [a('died'), 'happy']], until=a('He never found', 1.5), motion='slow'),
    dict(t='circle', x=640, y=330, r=[[0, 0], [a('He never found'), 4], [a('He never found', 1.6), 64]], fill='lemon', o=0.16, at=a('died')), dict(t='circle', x=640, y=330, r=[[0, 0], [a('He never found'), 3], [a('He never found', 1.6), 15]], fill='lemon', at=a('died')),
    tx('Robert Gray', 640, 170, 80, 'lemon', at=a('Robert Gray')), small('He Searched for Decades', 640, 470, at=a('before that', 0.2), size=46),
], **OUT)

# ================================================================ 7. The Suspects
SUS = [('planet', 'A Planet', 'None There', 'red'), ('plane', 'A Plane', 'Too Fast', 'red'), ('satellite', 'A Satellite', 'None Known', 'red'), ('us', 'Us', 'Likely', 'aqua'), ('comet', 'Comets', 'Rejected', 'red'), ('alien', 'Aliens', 'Not Likely', 'lemon')]
SXX = [285 + 270 * i for i in range(6)]


def sus(i, on=0, v=0, **k):
    kk, title, verdict, col_ = SUS[i]
    return X('suspect', SXX[i], 430, k=kk, title=title, verdict=verdict, vcol=col_, on=on, v=v, ph=i * 1.3, ident='sus' + kk, **k)


a = A('S38')
lit = lambda p0, p1: [[a(p0, -0.3), 0], [a(p0, 0.2), 1], [a(p1, -0.4), 1], [a(p1, 0.1), 0]]
scene('S38', [
    lineup(),
    sus(0, lit('A planet?', 'A plane?'), [[a('None near'), 0], [a('None near', 0.4), 1]], sfx=[[a('None near'), 'card', 3]]), sus(1, lit('A plane?', 'A satellite?'), [[a('zoom across', 0.3), 0], [a('zoom across', 0.7), 1]]),
    sus(2, [[a('A satellite?', -0.3), 0], [a('A satellite?', 0.2), 1]], [[a('None that we'), 0], [a('None that we', 0.4), 1]], sfx=[[a('None that we'), 'card', 3]]), sus(3), sus(4), sus(5),
    ch('tess', [[0, 960], [a('A planet?', -0.8), 960], [a('A planet?', 0.3), 420], [a('A plane?', -0.3), 420], [a('A plane?', 0.5), 690], [a('A satellite?', -0.3), 690], [a('A satellite?', 0.5), 960]], 985, 230,
       [[0, 'happy'], [a('A planet?'), 'thinking'], [a('A plane?'), 'confused'], [a('A satellite?'), 'thinking'], [a("shouldn't use"), 'proud']], at=a('Tess has', -0.2)),
    tx('The Suspects', 960, 90, 70, 'paper', at=a('the suspects', -0.4)),
], **OUT)
a = A('S39')
ST = a('Still, many', -0.2)
scene('S39', [
    X('bounce', 960, 480, out=[[a('A radio signal from Earth'), 0], [a('bouncing back', 0.1), 1]], back=[[a('bouncing back'), 0], [a('space junk', 0.8), 1]], at=a('A radio signal', -0.4), until=ST, sfx=[[a('bouncing back'), 'zap', 3]]),
    dict(t='globe', x=490, y=540, r=160, at=a('A radio signal', -0.5), until=ST),
    small('Space Junk', 1480, 480, at=a('space junk', -0.1), size=48, until=ST), tx('An Echo of Ourselves?', 960, 120, 68, 'lemon', at=a('bouncing back'), until=ST),
    lineup(until=a('A radio signal', 0.3)), *[sus(i, 1 if i == 2 else 0, 1 if i < 3 else 0, until=a('A radio signal', -0.2)) if i != 3 else sus(3, [[a('Next suspect'), 0], [a('Next suspect', 0.4), 1]], 0, until=a('A radio signal', -0.2)) for i in range(6)],
    X('lineup', 960, 540, at=ST, ident='lineup2'), *[dict(sus(i, 1 if i == 3 else 0, [[a('probably something', -0.2), 0], [a('probably something', 0.3), 1]] if i == 3 else 1 if i < 3 else 0, at=ST), ident=f'susb{i}') for i in range(6)],
    ch('ollie', 520, 985, 230, [[0, 'worried'], [a('Boring answers', 0.4), 'happy']], pose=[[0, 'shrug'], [a('Boring answers', 0.4), 'wave']], at=a('probably something', 0.2), entrance='walk'),
    ch('tess', [[0, 960], [a('Next suspect'), 960], [a('Next suspect', 1.2), 1230]], 985, 230, [[0, 'proud'], [a('A radio signal'), 'thinking'], [a('much less'), 'confused'], [a('probably something'), 'neutral'], [a('Boring answers'), 'proud']]),
], bg='space', ground=True, **OUT)
a = A('S40')
scene('S40', [
    lineup(at=0), *[sus(i, [[a(0.0), 1], [a(0.5), 0]] if i == 3 else [[a(0.0), 0], [a(0.4), 1]] if i == 4 else 0, 1 if i < 4 else [[a('another myth', -0.1), 0], [a('another myth', 0.4), 1]] if i == 4 else 0, at=0, sfx=[[a('another myth'), 'impact', 3]] if i == 4 else None) for i in range(6)],
    dict(t='paper', x=700, y=850, w=300, h=220, title='Mystery Solved!', lines=3, at=a('Some headlines'), until=a('The comets'), sfx=[[a('Some headlines'), 'card', 3]]), dict(badge(700, 720, at=a('another myth'), s='myth'), until=a('The comets')),
    tx('Wrong Place, Wrong Time', 820, 770, 52, 'paper', at=a('The comets')), tx("And It Can't Switch Off", 820, 840, 52, 'paper', at=a('And a huge')),
    ch('tess', [[0, 1230], [a(0.0), 1230], [a(1.0), 1520]], 985, 230, [[0, 'proud'], [a('mystery was solved'), 'amazed'], [a('another myth'), 'confused'], [a("can't just"), 'proud']]),
], **OUT)
a = A('S41')
scene('S41', [
    lineup(), *[sus(i, [[0, 1], [a(0.4), 0]] if i == 4 else [[a('the last suspect'), 0], [a('aliens'), 1]] if i == 5 else 0, 1 if i < 5 else [[a('But one signal', -0.2), 0], [a('But one signal', 0.3), 1]]) for i in range(6)],
    tx('Heard Once. Never Again.', 760, 765, 58, 'paper', at=a('heard once')), tx('Very Weak Evidence', 760, 840, 58, 'lemon', at=a('the weakest')),
    ch('stella', 1610, 985, 250, [[0, 'excited'], [a("It's not impossible"), 'happy'], [a('But one signal'), 'worried'], [a('the weakest'), 'sad']], at=a('aliens', -0.2), wear=hb()),
    ch('tess', [[0, 1520], [a(0.0), 1520], [a(1.0), 1290]], 985, 230, [[0, 'proud'], [a('But one signal'), 'thinking']]),
], **OUT)
a = A('S42')
BX = a('Until someone', -0.3)
scene('S42', [
    lineup(), *[sus(i, 0, 1, until=BX) for i in range(6)],
    tx('Almost 50 Years Later...', 960, 90, 66, 'lemon', at=a('fifty years', -0.2)),
    ch('stella', [[0, 1610], [BX, 1610], [a('Until someone', 0.8), 1640]], 985, 250, [[0, 'sad'], [BX, 'amazed']], wear=hb()), ch('tess', [[0, 1290], [a(0.1), 1290], [a('Until someone', -0.5), 330]], 985, 230, [[0, 'thinking'], [BX, 'amazed']]),
    X('box', 960, 940, w=560, h=340, s='OLD DATA', size=60, open=[[a('opened a box'), 0], [a('old data', 0.6), 1]], at=BX, ident='box', sfx=[[a('opened a box'), 'rise', 2]]),
], **OUT)

# ================================================================ 8. The Twist
a = A('S43')
scene('S43', [
    X('box', 560, 950, w=460, h=280, s='ARECIBO DATA', size=44, ident='boxa', open=[[a('Bo is playing'), 0], [a('Bo is playing', 0.9), 1]], at=a(0.0)),
    ch('bo', 1260, G, 320, [[0, 'happy'], [a('Bo is playing'), 'excited'], [a('which planets'), 'proud']], pose=[[0, None], [a('Bo is playing'), 'wave'], [a('runs a lab'), None]], at=a('Meet', -0.3)),
    name_tag('Abel Méndez', 1260, 1010, at=a('Abel')),
    tx('Which Planets Could Have Life?', 1160, 170, 58, 'lemon', at=a('which planets', -0.2)),
    X('worlds', 1260, 400, at=a('runs a lab', -0.2), sfx=[[a('runs a lab'), 'appear', 3]]),
])
a = A('S44')
CD = a('crashed down', -0.5)
scene('S44', [
    X('arecibo', 960, 640, s=108, ident='arecibo', at=a(-0.2), fall=[[CD, 0], [a('crashed down', 0.7), 1], [a('But just a few', 0.1), 1], [a('But just a few', 1.3), 0]], scan=[[a('scanning', -0.5), 0], [a('scanning', 0.4), 1]], sfx=[[a('crashed down', 0.5), 'rumble', 1], [a('But just a few', 0.1), 'rise', 3]]),
    tx('Arecibo', 960, 110, 84, 'lemon', at=a('Arecibo'), until=a('In December', -0.1)), tx('December 2020', 960, 110, 76, 'flamingo', at=a('In December'), until=a('But just a few', -0.1)), tx('A Few Months Earlier', 960, 110, 68, 'lemon', at=a('But just a few')),
    ch('bo', 1640, 1000, 250, [[0, 'proud'], [CD, 'shocked'], [a('was gone'), 'sad'], [a('But just a few'), 'thinking'], [a('scanning'), 'excited']]),
], morph=True, bg='space', **OUT)
a = A('S45')
SP = [(760, 330), (1010, 480), (1230, 300), (1450, 470), (1640, 300)]
scene('S45', [
    X('box', 400, 950, w=440, h=270, s='ARECIBO DATA', size=42, ident='boxa', open=[[a('went back'), 0], [a('that data'), 1]], at=0),
    *[e for i, (x, y) in enumerate(SP) for e in (
        dict(t='circle', x=[[a('they found', 0.12 * i), 400], [a('narrow signals', 0.5 + 0.12 * i), x]], y=[[a('they found', 0.12 * i), 660], [a('narrow signals', 0.5 + 0.12 * i), y]], r=15, fill='lemon', at=a('they found', 0.12 * i), enter='fade', until=a('They came from', 0.5 + 0.1 * i)),
        X('cloud', x, y, n=16, r=92, cid=i, at=a('They came from', 0.1 * i)))],
    tx('Just Like the Wow!', 1130, 120, 66, 'lemon', at=a('a lot like'), until=a('Just about', -0.1)), tx('But 100 Times Fainter', 1130, 120, 66, 'paper', at=a('Just about'), until=a("But they weren't", -0.1)),
    tx('Cold Hydrogen Clouds!', 1130, 120, 72, 'aqua', at=a('They came from')),
    ch('bo', 1000, G, 270, [[0, 'happy'], [a('they found'), 'amazed'], [a("weren't aliens"), 'neutral'], [a('They came from'), 'love']]),
], morph=True)
a = A('S46')
scene('S46', [
    X('cloud', 960, 440, r=[[0, 92], [a('one of these clouds', -0.4), 92], [a('one of these clouds', 0.9), 240]], bright=[[a('suddenly got', -0.1), 0], [a('hundred times brighter', 0.8), 1]], ident='cloud', at=0, sfx=[[a('hundred times brighter', -0.2), 'big', 2]]),
    tx('A Wild Question!', 960, 120, 68, 'paper', at=a('wild question', -0.2), until=a('for a few minutes', -0.2)), tx('100 Times Brighter?', 960, 120, 76, 'lemon', at=a('suddenly got')),
    ch('bo', [[0, 1000], [a(0.0), 1000], [a(1.3), 1560]], G, 270, [[0, 'happy'], [a('What if'), 'thinking'], [a('brighter'), 'amazed']]), ch('kiki', 360, G, 260, [[0, 'neutral'], [a('What if'), 'thinking'], [a('brighter'), 'shocked']], at=a(0.2)),
])
a = A('S47')
ER = a('magnetars erupt', 0.3)
scene('S47', [
    X('cloud', [[0, 960], [a('What could', 0.3), 960], [a('is a magnetar', -0.2), 380]], [[0, 440], [a('is a magnetar', -0.2), 400]], r=[[0, 240], [a('What could', 0.3), 240], [a('is a magnetar', -0.2), 130]], bright=[[0, 1], [a('What could', 0.8), 0]], ident='cloud'),
    X('magnetar', 1100, 460, r=[[a('is a magnetar', -0.4), 20], [a('is a magnetar', 0.8), 86]], burst=[[ER, 0], [a('magnetars erupt', 1.9), 1], [a('one burst'), 1], [a('one burst', 2.2), 2]], at=a('is a magnetar', -0.4), ident='mag', sfx=[[a('is a magnetar'), 'appear', 2], [ER, 'big', 1]]),
    tx('A Magnetar', 1100, 120, 84, 'lemon', at=a('is a magnetar'), until=a('And every so', -0.1)), small('Small, Dead, and Incredibly Magnetic', 1100, 790, at=a('one of the strongest', -0.3), size=46, until=a('And every so', -0.1)),
    tx('1 Burst = 1,000 Years of Sunlight', 1000, 120, 62, 'lemon', at=a('one burst')),
    ch('kiki', 360, G, 260, [[0, 'shocked'], [a('is a magnetar'), 'confused'], [a('one of the strongest'), 'amazed'], [ER, 'scared'], [a('one burst'), 'amazed']]),
    ch('bo', 1660, G, 260, [[0, 'amazed'], [a('What could'), 'thinking'], [ER, 'shocked']], at=0),
])
a = A('S48')
FL = a('a flash from', 0.4); CO = a('Like a whole choir', -0.5)
CAST = [('reggie', 210), ('bo', 510), ('ollie', 810), ('kiki', 1110), ('tess', 1410), ('stella', 1710)]
scene('S48', [
    X('cloud', [[0, 380], [a(0.0), 380], [a('Picture', 0.6), 800]], [[0, 400], [a('Picture', 0.6), 420]], r=[[0, 130], [a('Picture', 0.6), 235]], flash=[[FL, 0], [a('hits the cloud', 0.9), 1]], sync=[[a('pushes the atoms'), 0], [a('into step', 0.6), 1]], bright=[[a('all let go', -0.2), 0], [a('all let go', 0.8), 0.9]], ident='cloud',
      sfx=[[a('hits the cloud', -0.2), 'zap', 2], [a('all let go'), 'big', 2]]),
    X('magnetar', [[0, 1100], [a(0.0), 1100], [a('Picture', 0.6), 1580]], [[0, 460], [a('Picture', 0.6), 320]], r=[[0, 86], [a('Picture', 0.6), 46]], burst=[[a('a flash from', -0.1), 0], [a('hits the cloud', 0.6), 1]], ident='mag'),
    tx('Each Atom Hums Alone', 800, 110, 62, 'paper', at=a('each atom'), until=a('a flash from', -0.2)), tx('Then... a Flash!', 800, 110, 72, 'lemon', at=a('a flash from'), until=a('pushes the atoms', -0.1)), tx('All in Step', 800, 110, 72, 'aqua', at=a('pushes the atoms'), until=CO),
    tx('One Choir, One Note!', 800, 110, 72, 'lemon', at=a('Like a whole choir')),
    ch('kiki', 360, G, 240, [[0, 'happy'], [a('a flash from'), 'shocked'], [a('all let go'), 'amazed']], until=CO),
    ch('bo', 1660, G, 240, [[0, 'neutral'], [a('a flash from'), 'amazed']], until=CO),
    *[ch(who, x, 960, 215, 'excited', at=round(CO + 0.012 * i, 4), motion='bounce', entrance='none', enter='rise', wear=hb() if who == 'stella' else None) for i, (who, x) in enumerate(CAST)],
    X('notes', 960, 760, w=1500, at=a('suddenly singing', -0.2), sfx=[[a('suddenly singing'), 'glide_up', 2]]),
])
a = A('S49')
IT = [('Narrow.', 'Narrow'), ('On the hydrogen', 'On the Hydrogen Line'), ('Very bright', 'Bright, but Brief'), ('And no repeat', 'No Repeat')]
scene('S49', [
    dict(t='chips', x=640, y=230, vertical=True, gap=118, size=54, items=[s for _, s in IT], on=[k for i, (p, _) in enumerate(IT) for k in ([a(p, -0.1), i], [a(p, 0.3), i + 1])], colors=['aqua'] * 4, at=0, sfx=[[a(IT[i][0]), 'tick', 3] for i in (0, 2)]),
    tx('Sounds a Lot Like the Wow!', 640, 740, 58, 'lemon', at=a('That sounds')),
    dict(t='paper', x=1390, y=380, w=500, h=340, title='The Astrophysical Journal', lines=5, k=[[a('Other scientists'), 0], [a('it was finally', 0.4), 1]], at=a('Other scientists', -0.3), sfx=[[a('Other scientists'), 'card', 3]]),
    tx('Published!', 1390, 640, 60, 'lemon', at=a('it was finally')), small('December 2026', 1390, 715, at=a('December 2026', -0.1), size=44),
    ch('bo', 1680, G, 240, [[0, 'happy'], [a('That sounds'), 'excited'], [a('Other scientists'), 'neutral'], [a('it was finally'), 'proud']], at=a(0.1)),
], morph=True)
a = A('S50')
scene('S50', [
    X('box', 330, 950, w=400, h=250, s='OHIO DATA', size=44, open=[[a('rescued'), 0], [a('original data', 0.4), 1]], at=a(0.0)),
    X('chart', 1130, 470, w=1050, h=560, vals=VALS, n=[[a('looked at it again', -0.4), 0], [a('modern tools', 0.4), 6]], ys=[[0, 0.24], [a('the Wow! changed', 0.2), 0.24], [a('four times stronger', 0.6), 1]], ghost=[[a('the Wow! changed'), 0], [a('the Wow! changed', 0.5), 1]], ylab='Stronger',
      at=a('looked at it again', -0.6), sfx=[[a('four times stronger', -0.4), 'rise', 1]]),
    tx('Over 4 Times Stronger!', 1130, 110, 68, 'lemon', at=a('four times stronger'), until=a('And its spot', -0.1)), tx('And in a New Spot', 1130, 110, 68, 'aqua', at=a('And its spot')),
    ch('bo', 760, G, 250, [[0, 'happy'], [a('looked at it again'), 'thinking'], [a('the Wow! changed'), 'shocked'], [a('And its spot'), 'amazed']]),
], morph=True)
a = A('S51')
scene('S51', [
    X('starchart', 800, 390, boxes=1, shift=[[a('nobody found it'), 0], [a('nobody found it', 1.0), 1]], miss=[[a('Some searches', -0.2), 0], [a('Some searches', 0.6), 1]], at=0, sfx=[[a('Some searches', 0.3), 'reveal', 3]], **CHART5),
    tx('Missed by a Little?', 960, 110, 72, 'lemon', at=a('slightly to the side', -0.4), until=a('But careful', -0.1)), tx('Still Being Checked', 960, 110, 72, 'paper', at=a('But careful')), badge(960, 205, at=a("haven't finished"), s='not final'),
    ch('bo', 1600, G, 270, [[0, 'happy'], [a('Some searches'), 'thinking'], [a('But careful'), 'worried']], pose=[[0, None], [a('But careful'), 'point']]),
], morph=True)
a = A('S52')
scene('S52', [
    X('box', 480, 950, w=460, h=280, s='OHIO DATA', size=48, open=[[a('In that same'), 0], [a('In that same', 0.9), 1]], at=0),
    tx('1980', 480, 210, 110, 'lemon', at=a('from 1980', -0.2), sfx=[[a('from 1980'), 'card', 3]]),
    X('cloud', [[a('another signal'), 480], [a('turned out', 0.4), 1060]], [[a('another signal'), 640], [a('turned out', 0.4), 420]], r=[[a('another signal'), 60], [a('turned out', 0.4), 210]], bright=[[a('another signal'), 1], [a('a hydrogen cloud'), 0.3]], at=a('another signal')),
    tx('A Hydrogen Cloud!', 1060, 120, 68, 'aqua', at=a('a hydrogen cloud')),
    ch('bo', 1600, G, 270, [[0, 'neutral'], [a('from 1980'), 'thinking'], [a('a hydrogen cloud'), 'shocked'], [a('So Big Ear'), 'excited']]), ch('ollie', 940, G, 250, [[0, 'amazed']], at=a('So Big Ear', -0.2)),
], morph=True)

# ================================================================ 9. Case Closed?
a = A('S53')
scene('S53', [
    tx('Mystery Solved?', 960, 140, 76, 'paper', at=a('mystery solved', -0.2), until=a('Not so fast', -0.1)), tx('Not So Fast!', 960, 140, 92, 'flamingo', at=a('Not so fast'), sfx=[[a('Not so fast'), 'impact', 2]]),
    X('cloud', 560, 430, r=170, n=36, cid=1, bright=[[a('First, nobody', 0.6), 0], [a('burst like this'), 1], [a('And second'), 1], [a('And second', 0.6), 0]], at=a('First, nobody', -0.2)), tx('Never Seen Doing This', 560, 700, 52, 'lemon', at=a('ever seen')),
    X('magnetar', 1360, 430, r=62, burst=[[a('And second', 0.2), 0], [a('of any flash', 0.8), 1]], at=a('And second', -0.2)), tx('No Flash on Record', 1360, 700, 52, 'lemon', at=a('no record')),
    ch('tess', 960, G, 270, [[0, 'happy'], [a('Not so fast'), 'neutral'], [a('First, nobody'), 'thinking'], [a('And second'), 'confused']], pose=[[0, None], [a('Not so fast'), 'point'], [a('First, nobody'), None]], at=a(0.0)),
])
a = A('S54')
scene('S54', [
    tx('Other Astronomers Are Careful', 960, 140, 66, 'paper', at=a(0.1)),
    X('cloud', 940, 640, r=125, n=26, cid=3, at=a(0.1)), X('magnetar', 940, 330, r=26, at=a(0.3)),
    ch('reggie', 480, G, 310, [[0, 'neutral'], [a('feels a bit'), 'confused'], [a('several unlikely'), 'thinking']], at=a('Michael', -0.3)), name_tag('Michael Garrett', 480, 1010, at=a('Michael')), quote('feels a bit contrived', 480, 420, a('feels a bit'), w=700, size=60), small('Too Many Unlikely Things', 480, 510, at=a('several unlikely'), size=42),
    ch('kiki', 1400, G, 290, [[0, 'happy'], [a('has promise'), 'excited'], [a('but she still'), 'neutral']], at=a('And Yvette', -0.3)), name_tag('Yvette Cendes', 1400, 1010, at=a('Yvette')), quote('has promise', 1400, 420, a('has promise'), w=700, size=60), small('But a Human Signal Is More Likely', 1400, 510, at=a('a human signal'), size=42),
])
a = A('S55')
scene('S55', [
    tx('Two Doors Still Open', 740, 330, 72, 'lemon', at=a("don't rule out")),
    X('door', 520, 905, scale=1.4, s='A Human Signal', open=[[a('a human signal'), 0], [a('a human signal', 1.0), 0.75]], at=a('And the team', 0.3), sfx=[[a('a human signal'), 'stretch', 3]]), X('door', 960, 905, scale=1.4, s='An Alien Signal', open=[[a('an alien one'), 0], [a('an alien one', 1.0), 0.45]], at=a('And the team', 0.6)),
    quote("No, I don't think so", 1500, 540, a('No, I', -0.1), size=56), 
    ch('bo', 1520, G, 310, [[0, 'neutral'], [a('an alien one'), 'happy'], [a('When Méndez'), 'thinking'], [a('No, I'), 'neutral'], [a('Just, he'), 'happy']], pose=[[0, None], [a('Just, he'), 'wave']]), name_tag('Abel Méndez', 1440, 1010, at=a('When Méndez')),
])

# ================================================================ 10. So, Was It Aliens?
a = A('S56')
PN = a('Probably not!')
scene('S56', [
    tx('Did Aliens Message Us?', 960, 110, 72, 'paper', at=a('did aliens')),
    X('gauge', 960, 740, r=400, k=[[a("Here's the honest"), 0.62], [PN, 0.62], [a('Probably not!', 0.9), 0.36], [a('most likely', 0.5), 0.36], [a("isn't", -0.3), 0.36], [a("isn't", 0.3), 0.27], [a('Nobody can prove', -0.2), 0.35]], at=a('did aliens', 0.6), sfx=[[a('Probably not!', 0.2), 'card', 1]]),
    ch('tess', 260, G, 270, [[0, 'neutral'], [PN, 'proud'], [a("isn't"), 'thinking'], [a('Nobody can prove'), 'confused']]),
    ch('stella', 1660, G, 270, [[0, 'excited'], [PN, 'sad'], [a("isn't"), 'happy'], [a('Nobody can prove'), 'neutral']], wear=hb()),
])
a = A('S57')
scene('S57', [
    tx('The Twist in the Twist!', 960, 110, 72, 'lemon', at=a('the twist in the twist', -0.2), until=a("That's how science", -0.1)),
    strip(660, 510, w=440, h=620, scroll=14, reveal=6, circle=[[a('red pen', -0.2), 0], [a('red pen', 0.8), 1]], at=0.03, ident='stripc', sfx=[[a('red pen'), 'stretch', 3]]),
    X('cloud', 1240, 450, r=[[a('a cold cloud can', -0.3), 60], [a('a cold cloud can', 0.6), 210]], bright=[[a('fake an'), 0], [a('fake an', 0.8), 1], [a('is there'), 0]], at=a('a cold cloud can', -0.3), sfx=[[a('fake an'), 'appear', 3]]),
    tx('Is It Just a Cloud?', 1240, 760, 60, 'aqua', at=a('is there a cold')),
    tx('Science Learns From Its Mistakes', 960, 110, 64, 'paper', at=a("That's how science")),
    ch('tess', 260, G, 250, [[0, 'happy'], [a('a cold cloud can'), 'thinking'], [a("That's how science"), 'proud']]), ch('stella', 1660, G, 260, [[0, 'neutral'], [a('may help us'), 'excited'], [a('a cold cloud can'), 'thinking'], [a("That's how science"), 'love']], wear=hb()),
], morph=True)
a = A('S58')
AR = a('But the data')
scene('S58', [
    night(),
    X('flag', 480, 930, scale=1.5, at=a('Its field', -0.2), until=AR), small('Big Ear', 480, 520, at=a('Big Ear is gone'), size=60, until=AR), small('Arecibo', 960, 520, at=a('Arecibo is gone', -0.1), size=60, until=AR), small('Robert Gray', 1440, 520, at=a('Robert Gray is', -0.1), size=60, until=AR),
    *[dict(t='circle', x=x, y=400, r=r, fill='lemon', o=o, at=a(p, 0.3), until=AR) for x, p in ((480, 'Big Ear is gone'), (960, 'Arecibo is gone'), (1440, 'Robert Gray is')) for r, o in ((44, 0.2), (15, 1))],
    *[strip(330 + 420 * i, 500, w=360, h=640, rows=14, scroll=[[AR, 0], [1, 30 + 7 * i]] if i != 2 else [[AR, 0], [a('Maybe, somewhere', 0.2), 14]], reveal=[[a('another Wow', -0.6), 0], [a('another Wow', 0.4), 6]] if i == 2 else 0, circle=[[a('to circle it', -0.2), 0], [a('to circle it', 0.8), 1]] if i == 2 else 0, wow=0, sig=(i == 2), ident=f'arch{i}',
            at=round(AR + 0.012 * i, 4), wid=i, sfx=[[AR, 'move', 3], [a('to circle it'), 'stretch', 2]] if i == 2 else None) for i in range(4)],
    tx('Tens of Thousands of Signals', 960, 110, 66, 'lemon', at=a('tens of thousands'), until=a('Maybe, somewhere', -0.1)), tx('Another Wow!?', 960, 110, 80, 'lemon', at=a('another Wow')),
    ch('kiki', 960, 990, 220, [[0, 'happy'], [a('never been explored'), 'amazed'], [a('Maybe, somewhere'), 'thinking'], [a('another Wow'), 'excited']], at=a('is still talking')),
], **OUT)
a = A('S59')
scene('S59', [
    night(),
    dict(t='icon', k='moon', x=1560, y=300, s=190, at=0),
    ch('stella', 1100, G, 380, [[0, 'happy'], [a('antenna headband'), 'proud'], [a('Just in case'), 'excited']], pose=[[0, None], [a('Just in case'), 'armsUp']], wear=hb(), at=a(-0.2)), ch('tess', 640, G, 320, [[0, 'neutral'], [a('Just in case'), 'happy']], at=a(0.0)),
    tx('Just in Case!', 870, 200, 100, 'lemon', at=a('Just in case')),
], morph=True, **OUT)
end_screen('S60', who=('tess', 'stella'))
for e in sk.S[-1]['els']:
    if e.get('who') == 'stella': e['wear'] = hb()

for s in sk.S:
    for e in s['els']:
        for k in ('sfx', 'wear'):
            if k in e and e[k] is None: e.pop(k)
finish_sky({1: 'blue', 2: 'violet', 3: 'teal', 4: 'blue', 5: 'violet', 6: 'teal', 7: 'blue', 8: 'red', 9: 'violet', 10: 'blue'}, own=('night', 'room', 'city'))
fit_captions()
finish_checked()
