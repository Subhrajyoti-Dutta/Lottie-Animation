"""Writes scenes.json for video 005 (The Wow! signal). Times are fractions of each scene.

Run: python3 videos/005-wow-signal/make_scenes.py
The scene list follows screenplay.md (S01..S60). Every action is timed to the narrator's
word with at('phrase'): the moment that phrase is spoken (from narration/timing.json, so a
re-recorded narration re-times everything automatically).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
import scenekit as sk
init(__file__)

FLOOR = 930  # where cast members stand (feet)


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
def X(name, x, y, **k): return dict(t='x005_' + name, x=x, y=y, **k)


def hb(on=None, dy=8):
    """Stella's toy antenna headband (costume). on = keyframes 0..1 when she puts it on."""
    d = dict(t='x005_headband', at='head', dy=dy)
    if on is not None: d['on'] = on
    return [d]


def walk_path(a, x, enter=None, side_in='R', leave=None, side_out='R', h=300, x0=None):
    """x keyframes for a cast member who walks on (arriving at fraction `enter`) and/or walks off
    (starting at fraction `leave`). Returns dict(x=..., at=..., until=...) to splice into ch()."""
    sec = a.sec
    edge = lambda side: -h * 0.6 if side == 'L' else 1920 + h * 0.6
    ks = []; at = 0; until = None
    if enter is not None:
        e = edge(side_in); dur = min(2.4, max(1.1, abs(x - e) / 520))
        a0 = max(0.0, enter - dur / sec); ks += [[round(a0, 4), round(e)], [enter, x]]; at = round(a0, 4)
    else:
        ks += [[0, x0 if x0 is not None else x]]
        if x0 is not None: ks += [[0.08, x]]
    if leave is not None:
        e = edge(side_out); dur = min(2.6, max(1.2, abs(x - e) / 480))
        a1 = min(0.995, leave + dur / sec); ks += [[leave, x], [a1, round(e)]]; until = min(1.0, a1 + 0.002)
    d = dict(x=ks, at=at)
    if until is not None: d['until'] = until
    return d


def quote(s, x, y, at, size=46, w=1100, until=None, color='paper'):
    d = dict(t='text', s='"' + s + '"', x=x, y=y, size=size, color=color, font='body', w=w, at=at)
    if until is not None: d['until'] = until
    return d


def small(s, x, y, at=0, size=40, color='paper', **k):
    return dict(t='text', s=s, x=x, y=y, size=size, color=color, font='body', at=at, **k)


def chip(s, x, y, at=0, color='lemon', size=56, **k):
    return tx(s, x, y, size, color, at=at, **k)


def tick(x, y, at, sfx=None):
    """A drawn Aqua check mark that draws itself (no font glyph)."""
    d = [dict(t='line', x=x - 22, y=y - 4, dx=14, dy=18, color='aqua', w=9, secs=0.15, at=at),
         dict(t='line', x=x - 8, y=y + 14, dx=30, dy=-36, color='aqua', w=9, secs=0.25, at=round(at + 0.004, 4))]
    if sfx: d[0]['sfx'] = sfx
    return d


def stars(n=1):
    """Soft twinkling stars over the navy studio (a living background) for night scenes."""
    return []


CHAR_ORDER = ['stella', 'bo', 'reggie', 'ollie', 'kiki', 'tess']


# =====================================================================================
# 1. Hook
# =====================================================================================
# The desk: Ollie (playing Jerry Ehman, named in S12) reads the long Big Ear printout.
PX, PY, PW, PH = 1210, 520, 520, 780
a = A('S01')
scene('S01', [
    dict(t='circle', x=420, y=170, r=230, fill='lemon', o=0.07, ident='lamp'),
    dict(t='rect', x=760, y=905, w=1240, h=34, rx=17, fill='grid', ident='desk'),
    X('printout', PX, PY, w=PW, h=PH, rows=16, scroll=[[0, 0], [a('Then he stops', -0.4), 15], [a('Then he stops', 0.5), 15.6]],
      sfx=[[a('Then he stops', 0.3), 'tick', 3]]),
    ch('ollie', 560, FLOOR, 340, [[0, 'neutral'], [a('boring'), 'thinking'], [a('Then he stops', 0.3), 'amazed']], hat=False,
       entrance='none', look=[6, 0]),
])
a = A('S02')
scene('S02', [
    dict(t='circle', x=420, y=170, r=230, fill='lemon', o=0.07, ident='lamp'),
    dict(t='rect', x=760, y=905, w=1240, h=34, rx=17, fill='grid', ident='desk'),
    X('printout', PX, PY, w=PW, h=PH, rows=16, scroll=15.6, built=True,
      reveal=[[a('letters', -0.6), 0], [a('letters', 1.0), 6]],
      circle=[[a('draws a circle'), 0], [a('around them', 0.7), 1]],
      wow=[[a('Wow!', -0.3), 0], [a('Wow!', 0.7), 1]],
      sfx=[[a('letters', -0.4), 'reveal', 2], [a('draws a circle', 0.1), 'stretch', 3], [a('Wow!', -0.2), 'card', 2]]),
    ch('ollie', 560, FLOOR, 340, [[0, 'amazed'], [a('grabs'), 'excited'], [a('Wow!', 0.8), 'amazed']], hat=False, look=[6, 0],
       pose=[[0, None], [a('grabs'), 'point'], [a('Wow!', 1.0), None]]),
])
a = A('S03')
scene('S03', [
    X('printout', [[0, PX], [a('This really happened', 0.4), 1210], [a('In 1977', 0.2), 560]], PY, w=PW, h=PH, rows=16, scroll=15.6, built=True,
      reveal=6, circle=1, wow=1),
    ch('ollie', **walk_path(a, 560, leave=a('This really happened', -0.3), side_out='L', h=340), y=FLOOR, h=340, expr='amazed', hat=False),
    chip('1977, Ohio', 1350, 170, at=a('In 1977'), size=64),
    X('meter', 1180, 560, h=560, w=120, level=[[a('heard something'), 0], [a('thirty times', 0.2), 30], [a('And then it was gone'), 30], [a('And then it was gone', 1.0), 0]],
      at=a('a radio telescope'), sfx=[[a('thirty times', 0.0), 'rise', 2]]),
    tx('30x Louder Than the Hiss', 1180, 920, 52, 'lemon', at=a('thirty times', 0.3), until=a('It lasted', 0.2)),
    counter(0, 72, x=1600, y=560, suffix=' s', size=120, at=a('seventy-two seconds', -0.2), secs=2.2, color='lemon'),
    tx('Never Heard Again', 1380, 920, 64, 'paper', at=a('Nobody has heard')),
])
a = A('S04')
scene('S04', [
    X('printout', 560, PY, w=PW, h=PH, rows=16, scroll=15.6, built=True, reveal=6, circle=1, wow=1, until=a('Aliens', -0.4)),
    ch('stella', 1380, FLOOR, 330, [[0, 'happy'], [a('Aliens'), 'excited']], pose=[[0, None], [a('Aliens'), 'armsUp']],
       at=a('Stella is sure', 0.6), wear=hb(on=[[a('Aliens', -0.2), 0], [a('Aliens', 0.5), 1]])),
    tx('Aliens!', 1380, 400, 90, 'lemon', at=a('Aliens'), until=a('nobody could prove', 0.4)),
    ch('tess', 540, FLOOR, 330, [[0, 'thinking'], [a('nobody could prove'), 'neutral']], pose=[[0, 'chin']], at=a("Tess isn't")),
    tx('Hmm...', 540, 400, 80, 'paper', at=a("isn't so sure"), until=a('nobody could prove', 0.4)),
    tx('Almost 50 Years. No Proof.', 960, 170, 76, 'paper', at=a('nobody could prove')),
])
a = A('S05')
scene('S05', [
    ch('stella', 1640, FLOOR, 300, [[0, 'excited'], [a('a box of old data'), 'amazed'], [a('So, did aliens'), 'excited']], wear=hb()),
    ch('tess', 280, FLOOR, 300, [[0, 'neutral'], [a('a dead star'), 'thinking'], [a('So, did aliens'), 'happy']]),
    dict(t='paper', x=960, y=330, w=560, h=330, title='The Astrophysical Journal', lines=5, at=a('a team of'), until=a('So, did aliens', 0.0),
         sfx=[[a('published'), 'card', 2]]),
    small('December 2026', 960, 560, at=a('December 2026', 0.3), until=a('So, did aliens', 0.0), color='lemon'),
    X('magnetar', 560, 780, r=36, at=a('a dead star'), until=a('So, did aliens', 0.0)),
    small('A Dead Star', 560, 940, at=a('a dead star', 0.3), until=a('So, did aliens', 0.0), size=36),
    X('cloud', 960, 780, n=26, r=110, at=a('a cloud of cold gas'), until=a('So, did aliens', 0.0)),
    small('Cold Gas', 960, 940, at=a('a cloud of cold gas', 0.3), until=a('So, did aliens', 0.0), size=36),
    X('box', 1360, 800, w=240, h=150, s='OLD DATA', size=28, at=a('a box of old data'), until=a('So, did aliens', 0.0)),
    small('Old Data', 1360, 940, at=a('a box of old data', 0.3), until=a('So, did aliens', 0.0), size=36),
    tx('Did Aliens Message Us\nin 1977?', 960, 420, 104, 'paper', at=a('So, did aliens', -0.2), sfx=[[a('So, did aliens', 0.1), 'big', 2]]),
])

# =====================================================================================
# 2. The Ear in the Field
# =====================================================================================
BX, BY = 960, 790
a = A('S06')
scene('S06', [
    X('bigear', BX, BY, s=100, ident='bigear', at=a('meet the machine'), sfx=[[a('meet the machine', 0.2), 'rise', 2]]),
    tx('Big Ear', 960, 170, 110, 'lemon', at=a('Big Ear')),
    name_tag('Ohio State University', 960, 900, at=a('Ohio State')),
    small('Near Delaware, Ohio', 960, 975, at=a('Delaware, Ohio'), size=36),
])
a = A('S07')
# Kiki walks up the flat reflector (its top edge runs from (480, 706) to (1520, 630)).
ky = lambda x: round(BY - 84 - (x - 480) * 0.073 - 4)
k0, k1 = a('A flat metal reflector', -0.2), a('tilted up', 0.4)
KEND = 800
scene('S07', [
    X('bigear', BX, BY, s=100, ident='bigear',
      wave=[[a('Radio waves bounced'), 0], [a('into a receiver', 0.6), 1]], sfx=[[a('Radio waves bounced', 0.1), 'glide_down', 2]]),
    X('dish', 1640, 420, s=150, at=a('Forget the giant'), until=a('more like', 0.3)),
    dict(t='strike', x=1640, y=330, s=200, at=a("you're imagining"), until=a('more like', 0.3), sfx=[[a("you're imagining"), 'tick', 3]]),
    tx('More Like a Metal Parking Lot', 960, 160, 72, 'paper', at=a('a huge metal parking lot'), until=a('All together', -0.2)),
    ch('kiki', [[round(k0 - 0.1, 4), 2020], [round(k0 - 0.03, 4), 1640], [k0, 1500], [k1, KEND]],
       [[0, BY + 10], [round(k0 - 0.03, 4), BY + 10], [k0, ky(1500)], [k1, ky(KEND)]],
       170, [[0, 'happy'], [a('tilted up'), 'amazed'], [a('more than eight'), 'excited']], at=round(k0 - 0.1, 4)),
    counter(0, 2200, x=960, y=160, suffix=' sq m', size=110, at=a('two thousand two hundred', -0.3), secs=2.0, color='lemon'),
    *[dict(t='rect', x=330 + i * 165, y=972, w=140, h=62, rx=8, fill='aqua', o=0.75, at=a('square metres', 0.2 + i * 0.25)) for i in range(8)],
    dict(t='rect', x=1650, y=972, w=40, h=62, rx=8, fill='aqua', o=0.75, at=a('square metres', 2.2)),
    small('More Than 8 Tennis Courts', 960, 250, at=a('eight tennis courts', -0.2), size=36, color='aqua'),
    badge(1290, 250, at=a('eight tennis courts', 0.6)),
])
a = A('S08')
SKX, SKY_ = 1300, 400
BX2, BY2, BS2 = 520, 960, 55          # Big Ear, small, bottom left
KX = 1080                              # where Kiki stands from now on
down0, down1 = a(0.2), a("couldn't swing", -0.7)
LINE = dict(t='line', x=round(BX2 - 430 * BS2 / 100), y=round(BY2 - 90 * BS2 / 100), color='lemon', w=4, dashed=True)
LINE.update(dx=SKX - 320 - LINE['x'], dy=SKY_ + 190 - LINE['y'])
scene('S08', [
    X('bigear', [[0, BX], [a("couldn't swing", -0.5), BX], [a("couldn't swing", 0.8), BX2]],
      [[0, BY], [a("couldn't swing", -0.5), BY], [a("couldn't swing", 0.8), BY2]], s=[[0, 100], [a("couldn't swing", -0.5), 100], [a("couldn't swing", 0.8), BS2]],
      ident='bigear'),
    ch('kiki', [[0, KEND], [down0, KEND], [down1, KX]], [[0, ky(KEND)], [down0, ky(KEND)], [down1, FLOOR]], 170,
       [[0, 'excited'], [a("couldn't swing"), 'confused'], [a('let the Earth'), 'happy'], [a('train window'), 'amazed']]),
    dict(t='globe', x=1700, y=820, r=110, at=a('let the Earth'), sfx=[[a('let the Earth', 0.1), 'appear', 2]]),
    dict(t='arrow', x=1560, y=675, dx=280, dy=0, color='aqua', w=6, at=a('As our planet turns')),
    X('sky', SKX, SKY_, w=640, h=380, drift=60, at=a('the sky slowly'), cid=1),
    small('Like Scenery Past a Train Window', SKX, 625, at=a('like scenery', 0.2), size=38),
    dict(LINE, at=a('stared at one strip')),
])
a = A('S09')
scene('S09', [
    X('bigear', BX2, BY2, s=BS2, ident='bigear'),
    ch('kiki', KX, FLOOR, 170, [[0, 'amazed'], [a('Remember'), 'excited']], pose=[[0, None], [a('Remember'), 'point']]),
    dict(t='globe', x=1700, y=820, r=110),
    X('sky', SKX, SKY_, w=640, h=380, drift=60, cid=1,
      src=[[a('Any single point', -0.2), -380], [a('Seventy-two seconds', 0.6), 380]], srcO=[[0, 0], [a('Any single point', -0.2), 1]]),
    dict(LINE),
    counter(0, 72, x=[[0, SKX], [a('Remember', -0.1), SKX], [a('Remember', 0.7), 1740]], y=[[0, 120], [a('Remember', -0.1), 120], [a('Remember', 0.7), 110]],
            suffix=' s', size=100, at=a('seventy-two seconds', -0.6), secs=a.s('Seventy-two seconds') - a.s('seventy-two seconds') + 0.2, color='lemon'),
])
a = A('S10')
CH72 = dict(ident='chip72')
scene('S10', [
    chip('72 s', 1740, 110, size=72, **CH72),
    ch('kiki', **walk_path(a, KX, leave=a(0.3), side_out='R', h=170), y=FLOOR, h=170, expr='happy', pose='wave'),
    X('bigear', [[0, BX2], [a('In 1973', -0.6), BX2], [a('In 1973', 0.6), 700]], [[0, BY2], [a('In 1973', -0.6), BY2], [a('In 1973', 0.6), 840]],
      s=[[0, BS2], [a('In 1973', -0.6), BS2], [a('In 1973', 0.6), 80]], ident='bigear'),
    chip('1973', 300, 140, at=a('In 1973'), size=72),
    tx('SETI', 760, 300, 120, 'lemon', at=a('This is called SETI', 0.3), until=a('Nothing.', -0.3)),
    small('Search for Extraterrestrial Intelligence', 760, 400, at=a('the Search for', 0.1), size=40, until=a('Nothing.', -0.3)),
    icon('moon', [[a('Night after night'), 180], [a('Night after night', 2.6), 1360]], [[a('Night after night'), 520], [a('Night after night', 1.3), 230], [a('Night after night', 2.6), 520]],
         s=90, at=a('Night after night'), until=a('Night after night', 2.7), opacity=[[a('Night after night'), 0], [a('Night after night', 0.4), 1], [a('Night after night', 2.3), 1], [a('Night after night', 2.7), 0]]),
    X('printout', 1420, 560, w=330, h=520, rows=11, cols=5, scroll=[[a('the printouts'), 0], [1, 18]], at=a('the printouts', -0.3)),
    ch('ollie', 1740, FLOOR, 280, [[0, 'neutral'], [a('Nothing.'), 'confused']], hat=False, at=a('And night after night', 0.6)),
    tx('Nothing. Just Noise.', 760, 300, 72, 'paper', at=a('Nothing.'), until=1.0),
])

# =====================================================================================
# 3. Six Letters on a Printout
# =====================================================================================
a = A('S11')
scene('S11', [
    X('bigear', 560, 830, s=60, ident='bigear', built=True),
    tx('August 15, 1977', 960, 170, 96, 'paper', at=a('August')),
    dict(t='clock', x=1430, y=420, r=130, label='11:16 pm', rate=0.2, at=a('11:16', -0.3), sfx=[[a('11:16'), 'tick', 2]]),
    small('Nobody There', 560, 960, at=a('Nobody heard', 0.2), size=38),
    X('printout', 1430, [[a('Just a computer', -0.2), 1080], [1, 820]], w=300, h=420, rows=9, cols=5, scroll=[[a('Just a computer'), 0], [1, 6]],
      at=a('Just a computer', -0.2), enter='fade'),
    dict(t='rect', x=1430, y=930, w=420, h=150, rx=24, fill='cobalt', at=a('Just a computer', -0.4), sfx=[[a('quietly printing'), 'tick', 3]]),
    dict(t='rect', x=1430, y=862, w=330, h=16, rx=8, fill='deep', at=a('Just a computer', -0.4)),
])
a = A('S12')
scene('S12', [
    dict(t='circle', x=420, y=170, r=230, fill='lemon', o=0.07, ident='lamp', at=0),
    dict(t='rect', x=760, y=905, w=1240, h=34, rx=17, fill='grid', ident='desk', at=0),
    X('printout', PX, PY, w=PW, h=PH, rows=16, scroll=[[0, 0], [a('Until he found this', -0.3), 15.6]],
      reveal=[[a('Six.', 0.0), 0], [a('Six.', 0.35), 1], [a('E. Q', 0.0), 1], [a('E. Q', 0.35), 2], [a('Q. U', 0.0), 2], [a('Q. U', 0.35), 3],
              [a('U. J', 0.0), 3], [a('U. J', 0.35), 4], [a('J. Five', 0.0), 4], [a('J. Five', 0.35), 5], [a('Five.', 0.0), 5], [a('Five.', 0.35), 6]],
      circle=[[a('Five.', 0.5), 0], [a('Five.', 1.6), 1]], at=0, sfx=[[a('Until he found this', 0.2), 'reveal', 2]]),
    ch('ollie', 560, FLOOR, 340, [[0, 'neutral'], [a('very boring job'), 'thinking'], [a('Until he found this'), 'amazed']], hat=False, look=[6, 0],
       at=a('sat down', -0.2)),
    name_tag('Jerry Ehman (played by Ollie)', 560, 968, at=a('Ollie is playing him')),
    small('Astronomer, Big Ear', 560, 1012, at=a('Ehman was an astronomer', 0.4), size=30),
])
a = A('S13')
scene('S13', [
    ch('ollie', 560, FLOOR, 340, [[0, 'amazed'], [a('volume meter'), 'happy']], hat=False),
    tx('6EQUJ5', 1180, 330, 150, 'lemon', ident='code', at=0, enter='fade', sfx=[[a('secret code'), 'tick', 3]]),
    badge(1180, 170, at=a('a myth'), s='myth'),
    tx('A Secret Code?', 1180, 520, 64, 'paper', at=a('secret code', -0.3), until=a("It's a volume meter", -0.2)),
    dict(t='strike', x=1180, y=520, s=260, at=a("It isn't something"), until=a("It's a volume meter", -0.2)),
    tx('A Volume Meter', 1180, 520, 76, 'aqua', at=a("It's a volume meter", 0.2), sfx=[[a('volume meter'), 'reveal', 2]]),
    ch('stella', 1620, FLOOR, 300, [[0, 'excited'], [a("It isn't something"), 'confused'], [a('volume meter'), 'amazed']], entrance='peek',
       at=a('secret code', -0.6), wear=hb()),
])
a = A('S14')
SYM = ['·', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'A', 'B', 'C', 'D', 'E']
VAL = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14']
RX0, RDX, RY = 200, 108, 440


def r_at(i):
    if i == 0: return a('A blank space')
    if i <= 9: return a('One to nine', -0.2 + 0.16 * i)
    if i == 10: return a('A meant ten')
    if i == 11: return a('B, eleven')
    return a('And so on', 0.15 * (i - 12))


scene('S14', [
    tx('How Loud, Compared to Normal', 960, 160, 68, 'paper', at=a('how loud', -0.2)),
    dict(t='rect', x=960, y=RY + 40, w=1640, h=230, rx=30, fill='grid', at=a('The computer wrote', -0.2)),
    *[tx(SYM[i], RX0 + i * RDX, RY, 76, 'lemon' if i >= 10 else 'paper', at=r_at(i)) for i in range(15)],
    *[small(VAL[i] + ('x' if i else ''), RX0 + i * RDX, RY + 100, at=r_at(i) + 0.005, size=34, color='aqua') for i in range(15)],
    small('...and so on', 1640, RY + 175, at=a('And so on', 0.6), size=34),
    ch('ollie', 400, FLOOR, 280, [[0, 'happy'], [a('ran out of numbers'), 'amazed']], hat=False),
    ch('stella', 1550, FLOOR, 280, [[0, 'confused'], [a('A meant ten'), 'thinking'], [a('And so on'), 'happy']], wear=hb()),
    tx('Ran Out of Numbers: Letters!', 960, 760, 56, 'lemon', at=a('switched to letters')),
])
a = A('S15')
VALS = [6, 14, 26, 30, 19, 5]
n_at = [a('Six.'), a('fourteen'), a('twenty-six'), a('thirty'), a('nineteen'), a('And five')]
chart_n = [[0, 0]]
for i, f in enumerate(n_at): chart_n += [[f, i], [round(f + 0.025, 4), i + 1]]
scene('S15', [
    chip('72 s', 1740, 110, size=72, at=a('So let', -0.2), **CH72),
    X('chart', 1060, 520, w=1000, h=560, vals=VALS, n=chart_n, at=a('So let', -0.2), ident='chart', sfx=[[a('thirty'), 'rise', 2]]),
    ch('stella', **walk_path(a, 1550, leave=a(0.2), side_out='R', h=280), y=FLOOR, h=280, expr='happy', pose='wave', wear=hb()),
    ch('ollie', 330, FLOOR, 300, [[0, 'happy'], [a("That's the peak"), 'excited'], [a('The signal climbed'), 'happy']], hat=False,
       pose=[[0, None], [a('Six.'), 'point'], [a('The signal climbed'), None]]),
    tx('The Peak: 30x', 1220, 150, 56, 'lemon', at=a("That's the peak"), until=a('The signal climbed', -0.1)),
    tx('Climbed, Peaked, Faded', 1060, 150, 64, 'paper', at=a('The signal climbed', 0.2)),
])
a = A('S16')
scene('S16', [
    chip('72 s', 1740, 110, size=72, **CH72, sfx=[[a('Seventy-two seconds'), 'tick', 3]]),
    X('chart', 1060, 520, w=1000, h=560, vals=VALS, n=6, built=True, ident='chart',
      beam=[[a('Exactly', -0.6), 0], [a('Exactly', 0.8), 1]], sfx=[[a('Exactly'), 'reveal', 2]]),
    tx('A Perfect Match', 1060, 150, 64, 'aqua', at=a('Exactly', 0.6), until=a('A plane would', -0.2)),
    X('plane', 1060, 200, span=1000, s=90, fly=[[a('A plane would'), 0], [a('crossed too fast', 0.1), 1]], at=a('A plane would'), until=a('A transmitter', 0.2),
      sfx=[[a('A plane would', 0.1), 'fast', 3]]),
    small('Too Fast', 1060, 150, at=a('crossed too fast'), until=a('A transmitter', 0.2), size=44, color='red'),
    icon('radio', 1720, 860, s=120, at=a('A transmitter'), until=a('This rose and fell', 0.3)),
    small("Doesn't Drift", 1720, 980, at=a("wouldn't drift"), until=a('This rose and fell', 0.3), size=36, color='red'),
    tx('Far Out in Space', 1060, 150, 64, 'lemon', at=a('far out in space')),
    ch('ollie', 330, FLOOR, 300, [[0, 'thinking'], [a('Exactly'), 'amazed'], [a('This rose and fell'), 'happy']], hat=False),
])
a = A('S17')
scene('S17', [
    chip('72 s', 1740, 110, size=72, **CH72),
    X('chart', 1060, 520, w=1000, h=560, vals=VALS, n=6, beam=1, built=True, ident='chart', opacity=[[0, 1], [a('first clue', 0.2), 0.15]]),
    ch('ollie', 330, FLOOR, 300, [[0, 'happy'], [a('even bigger'), 'amazed']], hat=False),
    tx('Clue 1: 72 Seconds', 1060, 420, 80, 'lemon', at=a('first clue'), enter='stamp', sfx=[[a('first clue'), 'card', 2]]),
    tx('Clue 2: ?', 1060, 580, 80, 'paper', at=a('The second one')),
    ch('kiki', 1650, FLOOR, 260, [[0, 'excited']], entrance='peek', at=a('The second one', -0.2)),
])

# =====================================================================================
# 4. The Magic Number
# =====================================================================================
a = A('S18')
scene('S18', [
    chip('1959', 960, 150, size=96, at=a('we go back')),
    ch('bo', 520, FLOOR, 300, [[0, 'neutral'], [a('If aliens wanted'), 'thinking']], at=a('Two physicists', 0.3)),
    name_tag('Giuseppe Cocconi', 520, 990, at=a('Giuseppe')),
    ch('reggie', 1400, FLOOR, 330, [[0, 'neutral'], [a('which channel'), 'thinking']], at=a('Two physicists', 0.6), pose=[[0, None], [a('which channel'), 'chin']]),
    name_tag('Philip Morrison', 1400, 990, at=a('Philip Morrison')),
    dict(t='paper', x=960, y=430, w=400, h=280, title='Nature, 1959', lines=4, at=a('the journal Nature', -0.3)),
    tx('Which Channel?', 960, 700, 72, 'lemon', at=a('which channel'), sfx=[[a('which channel'), 'appear', 2]]),
])
a = A('S19')
scene('S19', [
    X('dial', 960, 300, w=1600, spin=[[0, 0], [1, 1600]], ident='dial', at=0),
    ch('bo', **walk_path(a, 520, leave=0.01, side_out='L', h=300), y=FLOOR, h=300, expr='thinking'),
    ch('reggie', **walk_path(a, 1400, leave=0.03, side_out='R', h=330), y=FLOOR, h=330, expr='thinking'),
    tx('Billions of Channels', 960, 140, 72, 'paper', at=a('billions'), until=a("It's like Kiki", 0.2)),
    dict(t='city', x=960, y=1000, w=1800, at=a("It's like Kiki", -0.4), fill='grid'),
    ch('kiki', 960, FLOOR, 260, [[0, 'neutral'], [a('huge city'), 'worried'], [a('Where would you go'), 'confused']], at=a("It's like Kiki", 0.2)),
    small('No Address. No Time.', 960, 500, at=a('no address', 0.2), size=48),
    tx('Where Would You Go?', 960, 140, 72, 'lemon', at=a('Where would you go')),
])
a = A('S20')
scene('S20', [
    X('dial', 960, 300, w=1600, spin=[[0, 1600], [a('one thousand four hundred', -0.5), 1900], [a('megahertz', 0.4), 1900]], ident='dial',
      band=[[a('megahertz', -0.4), 0], [a('megahertz', 0.6), 1]], sfx=[[a('megahertz'), 'reveal', 2]]),
    X('atom', 700, 700, at=a('the natural radio frequency', -0.3), flip=[[a('drops into'), 0], [a('a slightly lower', 0.4), 1]], sfx=[[a('a tiny radio whisper'), 'glide_up', 3]]),
    small('Hydrogen', 700, 900, at=a('of hydrogen'), size=48, color='aqua'),
    small('The Most Common Element in the Universe', 1240, 620, at=a('the most common element'), size=40, w=700),
    dict(t='ripple', x=700, y=700, at=a('a tiny radio whisper')),
    ch('kiki', 1600, FLOOR, 260, [[0, 'confused'], [a('megahertz'), 'amazed'], [a('Anyone who studies'), 'happy']]),
])
a = A('S21')
scene('S21', [
    X('dial', 960, 300, w=1600, spin=1900, band=1, ident='dial', until=a('Lost in a huge city', 0.3)),
    dict(t='city', x=960, y=1000, w=1800, fill='grid', at=0),
    X('tower', 960, 1000, h=560, rise=[[a('the tallest tower', -0.5), 0], [a('the tallest tower', 1.0), 1]], at=a('the tallest tower', -0.5), sfx=[[a('the tallest tower'), 'rise', 2]]),
    small('1420 MHz', 960, 380, at=a('the hydrogen line'), size=56, color='aqua'),
    tx('A Natural Meeting Point', 960, 140, 72, 'paper', at=a('natural meeting point', -0.2)),
    ch('kiki', [[0, 1600], [a('Lost in a huge city', 0.2), 1600], [a('tallest tower', 0.5), 1140]], FLOOR, 240, [[0, 'happy'], [a('tallest tower', 0.5), 'excited']],
       pose=[[0, None], [a('tallest tower', 0.6), 'wave']]),
    ch('stella', **walk_path(a, 780, enter=a('tallest tower', 0.5), side_in='L', h=240), y=FLOOR, h=240, expr=[[0, 'happy'], [a('For radio astronomers'), 'excited']],
       pose=[[0, None], [a('tallest tower', 0.6), 'waveL']], wear=hb()),
])
a = A('S22')
scene('S22', [
    chip('1960', 960, 140, size=90, at=0),
    ch('kiki', **walk_path(a, 1140, leave=0.01, side_out='R', h=240), y=FLOOR, h=240, expr='happy'),
    ch('stella', **walk_path(a, 780, leave=0.02, side_out='L', h=240), y=FLOOR, h=240, expr='happy', wear=hb()),
    X('dish', 520, 920, s=200, tilt=35, glow=[[a('strong signal', -0.2), 0], [a('strong signal', 0.4), 1], [a('a plane'), 1], [a('a plane', 0.6), 0]], at=a('Frank Drake', -0.4),
      sfx=[[a('strong signal'), 'zap', 2]]),
    ch('ollie', 900, FLOOR, 280, [[0, 'neutral'], [a('strong signal'), 'excited'], [a('a plane', 0.3), 'sad'], [a('Lesson one'), 'happy']], hat=False, at=a('astronomer Frank', 0.2)),
    name_tag('Frank Drake', 900, 990, at=a('Frank Drake')),
    *[dict(t='circle', x=x, y=y, r=16, fill='lemon', at=a('two nearby stars')) for x, y in [(1260, 300), (1560, 400)]],
    small('Tau Ceti', 1260, 250, at=a('two nearby stars', 0.2), size=32), small('Epsilon Eridani', 1560, 350, at=a('two nearby stars', 0.3), size=32),
    X('plane', 1100, 520, span=1500, s=110, fly=[[a('turned out to be'), 0], [a('Lesson one', -0.3), 1]], at=a('turned out to be'), until=a('Lesson one'),
      sfx=[[a('a plane'), 'fast', 3]]),
    tx("Lesson 1: It's Usually Us", 1340, 640, 64, 'lemon', at=a('Lesson one')),
])
a = A('S23')
scene('S23', [
    chip('1977', 960, 140, size=90, at=0),
    X('dial', 960, 420, w=1600, spin=1900, band=1, ident='dial', mark=[[a('landed right next', -0.4), 600], [a('right next to', 0.5), 70]],
      markO=[[a('landed right next', -0.4), 0], [a('landed right next', 0.1), 1]], fence=[[a('protected'), 0], [a('protected', 0.8), 1]],
      sfx=[[a('right next to'), 'impact', 2], [a('protected', 0.2), 'step', 3]], at=0),
    small('Wow!', 1030, 250, at=a('right next to', 0.4), size=48, color='lemon'),
    tx('Protected Band', 960, 680, 72, 'tangerine', at=a('protected', 0.4)),
    small('No transmitters allowed', 960, 770, at=a("Transmitters aren't", 0.3), size=40),
    ch('tess', 300, FLOOR, 280, [[0, 'neutral'], [a('protected'), 'thinking'], [a("wasn't supposed to be"), 'amazed']], at=a('Now, back to 1977', 0.2)),
    ch('ollie', **walk_path(a, 900, leave=0.01, side_out='L', h=280), y=FLOOR, h=280, expr='happy', hat=False),
    ch('kiki', **walk_path(a, 1640, enter=a('Now, back to 1977', 0.5), side_in='R', h=260), y=FLOOR, h=260, expr=[[0, 'happy'], [a('tallest tower'), 'excited']]),
])
a = A('S24')
scene('S24', [
    X('channels', 960, 520, w=1200, h=300, hot=31,
      lit=[[a('just one of them', -0.3), 0], [a('just one of them', 0.4), 1], [a('Natural radio', -0.2), 1], [a('Natural radio', 0.4), 0], [a('one person whistling'), 0], [a('one person whistling', 0.5), 1]],
      smear=[[a('Natural radio'), 0], [a('like a crowd', 0.2), 1], [a('A narrow signal', -0.1), 1], [a('A narrow signal', 0.5), 0]], at=a('fifty channels', -0.3),
      sfx=[[a('just one of them'), 'zap', 2]]),
    small('50 Channels', 960, 600, at=a('fifty channels'), size=40),
    tx('Narrow: Just One Channel', 960, 160, 68, 'lemon', at=a('just one of them', 0.2), until=a('Natural radio', -0.2)),
    tx('Natural: Spread Out, Like a Crowd', 960, 160, 68, 'aqua', at=a('like a crowd'), until=a('A narrow signal', -0.2)),
    tx('Narrow: One Clear Whistle', 960, 160, 68, 'lemon', at=a('one person whistling', 0.2), until=a('usually machines', -0.2)),
    tx('Usually Machines', 960, 160, 76, 'paper', at=a('usually machines')),
    icon('radio', 1640, 820, s=130, at=a('usually machines', 0.2)),
    ch('tess', 300, FLOOR, 280, [[0, 'neutral'], [a('one person whistling'), 'happy'], [a('usually machines'), 'thinking']]),
    ch('kiki', 1640, FLOOR, 260, [[0, 'excited'], [a('like a crowd'), 'amazed'], [a('usually machines'), 'thinking']]),
])
a = A('S25')
CHECK = ['Strong', 'Narrow', 'On the Hydrogen Line', "In a Band Where We Don't Transmit", 'Moving With the Stars']
CHECK_AT = ['Strong', 'Narrow', 'On the hydrogen', "In a band where", 'And moving']
scene('S25', [
    dict(t='rect', x=900, y=470, w=1000, h=560, rx=30, fill='grid', ident='checkcard', at=0),
    *[tx(CHECK[i], 960, 260 + i * 100, 52, 'paper', at=a(CHECK_AT[i], -0.1)) for i in range(5)],
    *[e for i in range(5) for e in tick(470, 245 + i * 100, a(CHECK_AT[i], 0.3), sfx=[[a(CHECK_AT[i], 0.3), 'tick', 3]] if i in (0, 2, 4) else None)],
    ch('stella', 1640, FLOOR, 300, [[0, 'happy'], [a('already celebrating'), 'excited']], pose=[[0, None], [a('already celebrating'), 'armsUp']], wear=hb(), at=a('Stella is', -0.6)),
    ch('kiki', **walk_path(a, 1640, leave=a(0.2), side_out='R', h=260), y=FLOOR, h=260, expr='happy'),
    ch('tess', 260, FLOOR, 300, [[0, 'neutral'], [a('one finger up'), 'thinking'], [a('there was a problem'), 'worried']], pose=[[0, None], [a('one finger up'), 'point']]),
    tx('One Problem', 960, 960, 64, 'red', at=a('one finger up', 0.4), enter='stamp'),
])

# =====================================================================================
# 5. The Signal That Switched Off
# =====================================================================================
HX, HY, HW, HH = 960, 450, 520, 360   # two horn windows; window 1 centre = HX - 300, window 2 = HX + 300
a = A('S26')
scene('S26', [
    X('sky', HX, HY, w=HW, h=HH, horns=2, gap=80, drift=40, cid=2, at=0,
      src=[[a('As the Earth turned'), -560], [a('past the first horn', 0.3), 0], [a('shortly after', 0.2), 300], [a('the second one', 0.6), 600], [a('the second one', 2.4), 900]],
      srcO=[[0, 0], [a('As the Earth turned'), 1], [a('the second one', 1.6), 1], [a('the second one', 2.4), 0]],
      on1=[[a('past the first horn', -0.6), 0], [a('past the first horn', 0.2), 1], [a('shortly after'), 0]],
      on2=[[a('shortly after', 0.4), 0], [a('the second one', 0.4), 1], [a('the second one', 1.6), 1], [a('the second one', 2.4), 0]], sfx=[[a('past the first horn'), 'tick', 3], [a('the second one'), 'tick', 3]]),
    tx('Two Horns, Side by Side', 960, 140, 68, 'paper', at=a('It had two')),
    small('A real source in space: first one, then the other', 960, 900, at=a('any real source'), size=40),
    ch('kiki', 1720, FLOOR, 240, [[0, 'neutral'], [a('As the Earth turned'), 'thinking'], [a('the second one'), 'happy']], at=a("Big Ear didn't", 0.6)),
])
a = A('S27')
scene('S27', [
    X('sky', HX, HY, w=HW, h=HH, horns=2, gap=80, drift=40, cid=2, built=True,
      src=[[0, -560], [a('showed up in one horn', -0.6), -40], [a('never showed up'), 330], [a('switched off'), 600]],
      srcO=[[0, 0], [a('showed up in one horn', -1.2), 1], [a('never showed up', -0.6), 1], [a('never showed up', -0.1), 0]],
      on1=[[0, 0], [a('showed up in one horn', -0.3), 1], [a('never showed up', -0.6), 0]], on2=0,
      sfx=[[a('showed up in one horn'), 'zap', 2]]),
    tx('Heard Once...', 660, 140, 64, 'lemon', at=a('showed up in one horn')),
    tx('...Then Nothing', 1260, 140, 64, 'paper', at=a('never showed up')),
    tx('Switched Off?', 960, 900, 72, 'red', at=a('switched off'), enter='stamp'),
    ch('kiki', 1720, FLOOR, 240, [[0, 'happy'], [a('never showed up'), 'confused'], [a('switched off'), 'worried']]),
])
a = A('S28')
scene('S28', [
    X('sky', HX, HY, w=HW, h=HH, horns=2, gap=80, drift=40, cid=2, built=True, until=a('So nobody is sure', 0.4)),
    tx('Which Horn?', 960, 140, 72, 'lemon', at=a("didn't record"), until=a('So nobody is sure', 0.4)),
    dict(t='text', s='?', x=[[a("didn't record"), 660], [a('which of the two', 0.3), 1260], [a('heard it'), 660], [a('So nobody', -0.1), 1260]], y=450, size=140, color='lemon',
         at=a("didn't record"), until=a('So nobody is sure', 0.4)),
    X('starchart', 900, 520, s=120, lines=[[a('So nobody is sure', 0.6), 0], [a('Sagittarius', 0.8), 1]], boxes=[[a('two small patches'), 0], [a('side by side', 0.4), 1]],
      at=a('So nobody is sure', 0.3), sfx=[[a('two small patches'), 'reveal', 2]]),
    ch('kiki', 1720, FLOOR, 240, [[0, 'worried'], [a("didn't record"), 'confused'], [a('The best guess'), 'thinking'], [a('Chi Sagittarii'), 'amazed']]),
])
a = A('S29')
scene('S29', [
    X('starchart', 900, 520, s=120, boxes=1, built=True, opacity=[[0, 1], [a('nightmare'), 0.4]]),
    tx('A Nightmare for Science', 960, 140, 72, 'red', at=a('nightmare'), until=a('So people went looking', 0.0)),
    tx("Can't Hear It Again = Can't Test It", 960, 860, 56, 'paper', at=a("If you can't hear it")),
    ch('kiki', 1720, FLOOR, 240, [[0, 'amazed'], [a('nightmare'), 'worried'], [a('So people went'), 'thinking']]),
    ch('tess', 240, FLOOR, 280, [[0, 'worried'], [a('Science works'), 'thinking'], [a('So people went'), 'proud']], at=a('nightmare', 0.2)),
    tx('So People Went Looking', 960, 140, 72, 'lemon', at=a('So people went looking', 0.3)),
])

# =====================================================================================
# 6. The Hunt
# =====================================================================================
a = A('S30')
scene('S30', [
    X('bigear', 960, 760, s=80, ident='bigear', at=0, wave=0),
    counter(0, 50, x=960, y=180, suffix=' times', size=100, at=a('fifty times', -1.2), secs=1.4, color='lemon'),
    quote('We should have seen it again when we looked for it fifty times.', 960, 330, a('Ehman later said', 0.4), size=42, w=1400, until=a('A recent review')),
    small('Jerry Ehman', 960, 400, at=a('Ehman later said', 0.6), until=a('A recent review'), size=32, color='lemon'),
    counter(50, 100, x=960, y=340, prefix='About ', suffix=' follow-ups', size=80, at=a('around a hundred', -0.4), secs=1.2, color='paper'),
    stamp('Nothing', 960, 460, at=a('Nothing.', -0.1), color='red', size=110),
    cap('Ehman, Big Ear Radio Observatory (1997); Ohio SETI review (2026)', at=a('Ehman later said')),
])
a = A('S31')
WP31 = walk_path(a, 1180, enter=a('Then came Robert Gray', 0.6), h=320)
scene('S31', [
    ch('reggie', **WP31, y=FLOOR, h=320, expr=[[0, 'happy'], [a("couldn't let this go"), 'proud']]),
    X('dish', [[WP31['x'][0][0], WP31['x'][0][1] + 250], [WP31['x'][1][0], 1430]], 905, s=110, tilt=-30, at=WP31['at']),
    name_tag('Robert Gray (played by Reggie)', 1180, 990, at=a('Reggie is playing')),
    small('Data analyst from Chicago', 700, 460, at=a('a data analyst'), size=46),
    tx("Couldn't Let It Go", 700, 340, 72, 'lemon', at=a("couldn't let this go")),
])
a = A('S32')
GX = [360, 960, 1560]
scene('S32', [
    tx('Gray Kept Looking', 960, 150, 72, 'paper', at=0),
    X('dish', GX[0], 760, s=130, tilt=-30, at=a('his own little'), sfx=[[a('swap meet'), 'appear', 2]]),
    small('Swap-Meet Dish', GX[0], 900, at=a('swap meet'), size=36), small('3.7 m (12 ft)', GX[0], 950, at=a('twelve-foot'), size=32, color='aqua'),
    stamp('Nothing', GX[0], 560, at=a('Nothing.', 0.0, 0), size=70),
    X('dish', GX[1], 740, s=200, tilt=-35, at=a('He got a few days'), color='aqua'),
    small('Harvard Project, 25 m', GX[1], 900, at=a('twenty-five metre'), size=36), small('Massachusetts', GX[1], 950, at=a('Massachusetts'), size=32, color='aqua'),
    stamp('Nothing', GX[1], 450, at=a('Nothing.', 0.0, 1), size=70),
    *[X('dish', GX[2] + dx, 760 + abs(dx) * 0.1, s=90, tilt=-40, at=a('Very Large Array', -0.6 + i * 0.15)) for i, dx in enumerate([-170, 0, 170])],
    small('Very Large Array', GX[2], 900, at=a('Very Large Array'), size=36), small('New Mexico, 1995 to 1996', GX[2], 950, at=a('New Mexico'), size=32, color='aqua'),
    small('Only faint, natural sources', GX[2], 560, at=a('only faint', 0.2), size=36, color='paper'),
    ch('reggie', [[0, 1180], [a('his own little', -0.3), 1180], [a('his own little', 1.0), 560], [a('He got a few days', -0.3), 560], [a('He got a few days', 1.2), 1180],
                  [a('In 1995', -0.3), 1180], [a('In 1995', 0.9), 1215]], FLOOR, 240,
       [[0, 'happy'], [a('Nothing.', 0.0, 0), 'sad'], [a('He got a few days'), 'happy'], [a('Nothing.', 0.0, 1), 'sad'], [a('In 1995'), 'excited'], [a('only faint'), 'confused']]),
])
a = A('S33')
scene('S33', [
    tx('Tasmania, Australia', 960, 140, 72, 'paper', at=a('the other side')),
    dict(t='globe', x=340, y=450, r=150, at=a('the other side of the planet', -0.5)),
    X('sky', 1180, 420, w=620, h=360, drift=25, cid=3, at=a('that patch of sky'), src=200,
      srcO=[[0, 0], [a('not quite identical', -1.0), 0], [a('not quite identical', -0.4), 0.6], [a('It never came back', -0.4), 0.6], [a('It never came back', 0.4), 0]]),
    counter(0, 14, x=1180, y=790, suffix=' hours', size=80, at=a('fourteen hours', -1.2), secs=1.4, color='lemon'),
    quote('not quite identical', 1180, 670, a('not quite identical', 0.3), size=44, until=a('It never came back', 0.6), color='lemon'),
    ch('reggie', 700, FLOOR, 260, [[0, 'happy'], [a('not quite identical'), 'excited'], [a('It never came back'), 'sad']]),
    ch('ollie', 1600, FLOOR, 250, [[0, 'happy'], [a('It never came back'), 'sad']], hat=False, at=a('Simon Ellingsen', -0.6)),
    name_tag('Simon Ellingsen', 1600, 990, at=a('Simon Ellingsen')),
])
a = A('S34')
scene('S34', [
    tx('More Than 20 Years', 960, 140, 72, 'paper', at=a('more than twenty', -0.2)),
    ch('ollie', **walk_path(a, 1600, leave=a(0.1), side_out='R', h=250), y=FLOOR, h=250, expr='happy', hat=False),
    ch('reggie', 700, FLOOR, 300, [[0, 'happy'], [a('tug'), 'amazed'], [a('never came back'), 'sad']], pose=[[0, 'point'], [a('never came back'), None]]),
    dict(t='line', x=780, y=700, dx=520, dy=-345, color='paper', w=4, at=0, sfx=[[a('tug'), 'stretch', 2]]),
    dict(t='circle', x=1300, y=[[0, 340], [a('tug', -0.1), 340], [a('tug', 0.2), 400], [a('tug', 0.5), 340]], r=18, fill='lemon', opacity=[[0, 1], [a('never came back', -0.3), 1], [a('never came back', 0.6), 0.15]]),
    quote('a pretty strong tug on the cosmic fishing line', 1300, 800, a('He called', 0.3), size=40, w=900),
])
a = A('S35')
scene('S35', [
    chip('2020', 300, 140, size=72, at=0, until=a('In 2022', -0.2)),
    X('starchart', 900, 520, s=120, boxes=1, at=0, pick=[[a('one candidate'), 0], [a('one candidate', 0.6), 1]], sfx=[[a('one candidate'), 'reveal', 2]]),
    ch('kiki', 1650, FLOOR, 260, [[0, 'thinking'], [a('one candidate'), 'excited'], [a('No signs'), 'sad']], pose=[[0, None], [a('one candidate'), 'point'], [a('In 2022'), None]]),
    name_tag('Alberto Caballero', 1650, 990, at=a('Alberto Caballero')),
    small('Sun-like star, about 1,800 light-years', 1270, 330, at=a('one thousand eight hundred', -0.2), size=36, color='lemon', w=520),
    chip('2022', 300, 140, size=72, at=a('In 2022')),
    X('dish', 300, 960, s=150, tilt=30, at=a('two big telescopes'), glow=0), small('West Virginia', 300, 1010, at=a('West Virginia'), size=32),
    X('dish', 1360, 960, s=150, tilt=-30, at=a('two big telescopes', 0.3)), small('California', 1360, 1010, at=a('California'), size=32),
    tx('No Signs of Technology', 960, 160, 68, 'paper', at=a('No signs'), sfx=[[a('No signs'), 'tick', 3]]),
    cap('Caballero, Int. J. Astrobiology 2022; Breakthrough Listen', at=a('In 2022', 0.4)),
])
a = A('S36')
scene('S36', [
    X('lighthouse', 1340, 520, s=300, at=a('like a lighthouse', -0.6)),
    tx('Repeats, but at Random?', 960, 140, 72, 'lemon', at=a('What if the signal')),
    ch('reggie', 300, FLOOR, 280, [[0, 'thinking'], [a('ran the numbers'), 'neutral'], [a('sixty-two'), 'happy']]),
    ch('kiki', **walk_path(a, 1650, leave=0.01, side_out='R', h=260), y=FLOOR, h=260, expr='sad'),
    ch('ollie', 640, FLOOR, 260, [[0, 'neutral'], [a('ran the numbers'), 'thinking'], [a('sixty-two'), 'happy']], hat=False, at=a('David Kipping', -0.6)),
    name_tag('David Kipping', 640, 990, at=a('David Kipping')),
    tx("Can't Rule It Out", 560, 400, 60, 'paper', at=a('still wasn\'t enough')),
    counter(0, 62, x=560, y=560, suffix=' more days', size=80, at=a('sixty-two', -0.6), secs=1.3, color='lemon'),
    badge(560, 660, at=a('sixty-two', 0.6)),
    cap('Kipping & Gray, MNRAS 2022', at=a('In 2022')),
])
a = A('S37')
scene('S37', [
    X('lighthouse', 1340, 520, s=300, opacity=[[0, 1], [0.6, 0.4]]),
    ch('reggie', **walk_path(a, 300, leave=a('Robert Gray died', 0.4), side_out='L', h=280), y=FLOOR, h=280, expr='sad', motion='slow'),
    ch('ollie', **walk_path(a, 640, leave=0.01, side_out='R', h=260), y=FLOOR, h=260, expr='neutral', hat=False),
    small('Robert Gray, who searched for the Wow! for decades', 960, 900, at=a('Robert Gray', 0.6), size=38, color='paper'),
])

# =====================================================================================
# 7. The Suspects
# =====================================================================================
CW, CH_ = 230, 290
CXS = [220 + i * 247 for i in range(7)]
CY = 390
SUS = [('planet', 'Planet'), ('asteroid', 'Asteroid'), ('plane', 'Plane'), ('satellite', 'Satellite'), ('earth', 'Us'), ('comet', 'Comets'), ('alien', 'Aliens')]


def card(i, flip, stamp_kf, stext='Unlikely', scol='red', at=0, **k):
    kk, title = SUS[i]
    return X('card', CXS[i], CY, w=CW, h=CH_, k=kk, title=title, flip=flip, stamp=stamp_kf, stext=stext, scol=scol, size=34, ssize=30, at=at, **k)


a = A('S38')
s38 = [('A planet', 'None near'), ('An asteroid', 'Too small'), ('A plane?', 'It would move'), ('A satellite', 'None known')]
scene('S38', [
    tx('The Suspects', 960, 110, 72, 'paper', at=a('So what was it')),
    *[card(i, [[a(s38[i][0], -0.2), 0], [a(s38[i][0], 0.5), 1]], [[a(s38[i][1]), 0], [a(s38[i][1], 0.5), 1]], at=a('lined up the suspects', -0.3 + 0.1 * i),
           sfx=[[a(s38[i][0]), 'card', 3]] if i % 2 == 0 else None) for i in range(4)],
    *[card(i, 0, 0, at=a('lined up the suspects', -0.3 + 0.1 * i)) for i in range(4, 7)],
    ch('tess', 960, FLOOR, 300, [[0, 'neutral'], [a('A planet'), 'thinking'], [a('A satellite'), 'neutral']], at=a('Tess has', -0.3)),
])
a = A('S39')
scene('S39', [
    *[card(i, 1, 1, built=True) for i in range(4)],
    card(4, [[a('Next suspect: us', -0.2), 0], [a('Next suspect: us', 0.6), 1]], [[a('most likely'), 0], [a('most likely', 0.5), 1]], stext='Most Likely', scol='aqua', built=True,
         sfx=[[a('Next suspect'), 'card', 3]]),
    *[card(i, 0, 0, built=True) for i in range(5, 7)],
    icon('earth', 420, 780, s=150, at=a('A radio signal from Earth', -0.2)),
    X('junk', 1300, 700, s=90, at=a('a piece of space junk', -0.3)),
    dict(t='arrow', x=520, y=760, dx=680, dy=-50, color='lemon', w=6, at=a('A radio signal')),
    dict(t='arrow', x=1260, y=740, dx=-620, dy=60, color='lemon', w=6, at=a('bouncing back')),
    small('"much less likely" (Ehman, later)', 860, 950, at=a('much less likely'), until=a('Still,', 0.2), size=36),
    tx('Boring Answers Are Usually Right', 960, 950, 52, 'paper', at=a('Boring answers')),
    ch('tess', 1700, FLOOR, 260, [[0, 'neutral'], [a('most likely'), 'thinking'], [a('Boring answers'), 'proud']]),
])
a = A('S40')
scene('S40', [
    ch('tess', **walk_path(a, 1700, leave=0.01, side_out='L', h=260), y=FLOOR, h=260, expr='proud'),
    *[card(i, 1, 1, built=True) for i in range(4)],
    card(4, 1, 1, stext='Most Likely', scol='aqua', built=True),
    card(5, [[a('Next: comets', -0.2), 0], [a('Next: comets', 0.6), 1]], [[a('rejected it'), 0], [a('rejected it', 0.5), 1]], stext='Rejected', built=True,
         sfx=[[a('rejected it'), 'impact', 2]]),
    card(6, 0, 0, built=True),
    X('comet', 520, 760, s=80, at=a('two comets', -0.2)), X('comet', 760, 820, s=60, at=a('two comets', 0.1)),
    dict(t='paper', x=1220, y=790, w=360, h=230, title='Mystery Solved?', lines=3, at=a('Some headlines'), until=a('The comets'),
         sfx=[[a('Some headlines'), 'card', 3]]),
    small('Antonio Paris, 2017', 1220, 940, at=a('Antonio Paris'), until=a('The comets'), size=34, color='lemon'),
    dict(badge(1400, 690, at=a('another myth'), s='myth'), until=a('The comets')),
    small('Not in the beam at that time', 760, 960, at=a('in the beam'), size=34, color='paper'),
    small('Never seen this bright here', 1220, 960, at=a('had never been seen'), size=34, color='paper'),
    small("A huge cloud can't switch off that fast", 960, 1020, at=a('switch off'), size=34, color='paper'),
    ch('ollie', 1720, FLOOR, 260, [[0, 'neutral'], [a('mystery was solved'), 'amazed'], [a('rejected it'), 'confused']], hat=False, at=a('Next: comets')),
    cap('Paris & Davies 2017; Ehman and colleagues (reply); Space.com', at=a('rejected it', 0.2)),
])
a = A('S41')
scene('S41', [
    ch('ollie', **walk_path(a, 1720, leave=0.01, side_out='R', h=260), y=FLOOR, h=260, expr='confused', hat=False),
    *[card(i, 1, 1, built=True) for i in range(4)],
    card(4, 1, 1, stext='Most Likely', scol='aqua', built=True),
    card(5, 1, 1, stext='Rejected', built=True),
    card(6, [[a('the last suspect', -0.2), 0], [a('aliens', 0.4), 1]], [[a('Not impossible'), 0], [a('Not impossible', 0.5), 1]], stext='Not Ruled Out', scol='lemon', built=True,
         sfx=[[a('Not impossible'), 'reveal', 2]]),
    ch('stella', 1700, FLOOR, 280, [[0, 'excited'], [a('one burst'), 'worried'], [a('half-vast'), 'confused']], entrance='peek', at=a("Stella's favourite", -0.4), wear=hb()),
    small('One burst. Once. One telescope. Never again.', 860, 760, at=a('one burst'), size=44),
    tx('Weak Evidence', 860, 860, 60, 'paper', at=a('the weakest kind')),
    quote('draw vast conclusions from half-vast data', 860, 980, a('Ehman himself', 0.4), size=38, w=1200, color='lemon'),
])
a = A('S42')
scene('S42', [
    ch('stella', **walk_path(a, 1700, leave=0.01, side_out='R', h=280), y=FLOOR, h=280, expr='confused', wear=hb()),
    *[card(i, 1, 1, built=True, opacity=[[0, 1], [0.35, 0.25]]) for i in range(4)],
    card(4, 1, 1, stext='Most Likely', scol='aqua', built=True, opacity=[[0, 1], [0.35, 0.25]]),
    card(5, 1, 1, stext='Rejected', built=True, opacity=[[0, 1], [0.35, 0.25]]),
    card(6, 1, 1, stext='Not Ruled Out', scol='lemon', built=True, opacity=[[0, 1], [0.35, 0.25]]),
    tx('Almost 50 Years: Stuck', 960, 600, 64, 'paper', at=a('For almost fifty'), until=a('Until someone', -0.1)),
    X('box', [[a('For almost fifty', 1.6), 2200], [a('Until someone', 0.6), 960]], 800, w=420, h=260, s='ARECIBO 2020', at=a('For almost fifty', 1.6), enter='fade', ident='box',
      sfx=[[a('Until someone'), 'move', 2]]),
])

# =====================================================================================
# 8. The Twist
# =====================================================================================
a = A('S43')
scene('S43', [
    X('box', 960, 800, w=420, h=260, s='ARECIBO 2020', ident='box', built=True, open=[[a('Meet Abel', -0.6), 0], [a('Meet Abel', 0.3), 0.35]]),
    ch('bo', 1400, FLOOR, 300, [[0, 'happy'], [a('Bo is playing'), 'excited'], [a('Planetary'), 'proud']], at=a('Meet Abel', 0.4)),
    name_tag('Abel Méndez (played by Bo)', 1400, 990, at=a('Bo is playing')),
    small('Planetary Habitability Laboratory', 960, 300, at=a('Planetary Habitability'), size=48, color='lemon'),
    small('University of Puerto Rico at Arecibo', 960, 380, at=a('University of Puerto Rico'), size=40),
])
a = A('S44')
scene('S44', [
    X('dish', 960, 700, s=420, big=True, tilt=0, fall=[[a('crashed down', -0.4), 0], [a('crashed down', 1.0), 1], [a('But a few months', -0.2), 1], [a('But a few months', 0.8), 0]],
      glow=[[a('scanning the sky', -0.5), 0], [a('scanning the sky', 0.2), 1]], at=0, sfx=[[a('crashed down'), 'rumble', 1]]),
    tx('Arecibo: 305 m Wide', 960, 140, 72, 'paper', at=a('three hundred and five'), until=a('In December 2020', -0.2)),
    tx('December 2020', 960, 140, 72, 'red', at=a('In December 2020'), until=a('But a few months', -0.2)),
    tx('Earlier: February to May 2020', 960, 140, 68, 'lemon', at=a('between February', -0.2)),
    ch('bo', 1700, FLOOR, 260, [[0, 'proud'], [a('crashed down'), 'shocked'], [a('the telescope was gone'), 'sad'], [a('scanning the sky'), 'happy']]),
])
a = A('S45')
SPARKS = [(560, 520), (720, 380), (880, 460), (1040, 330), (1200, 450), (1350, 360)]
scene('S45', [
    X('box', 960, 800, w=420, h=260, s='ARECIBO 2020', ident='box', open=[[a('went back', -0.3), 0.35], [a('went back', 0.6), 1]], at=0),
    *[dict(t='circle', x=x, y=[[a('they found narrow', -0.2 + 0.1 * i), 820], [a('looked a lot like', 0.0 + 0.1 * i), y]], r=10, fill='lemon', o=0.85,
           at=a('they found narrow', -0.2 + 0.1 * i), enter='fade') for i, (x, y) in enumerate(SPARKS)],
    small('Wow-like, but about 100x fainter', 960, 210, at=a('a hundred times fainter', -0.4), size=48, color='lemon'),
    *[X('cloud', x, y, n=12, r=46, at=a('small, cold clouds', -0.1 + 0.08 * i)) for i, (x, y) in enumerate(SPARKS)],
    tx('Not Aliens: Cold Hydrogen Clouds', 960, 110, 64, 'aqua', at=a('small, cold clouds')),
    ch('bo', 1700, FLOOR, 260, [[0, 'happy'], [a('narrow signals'), 'amazed'], [a("They weren't aliens"), 'thinking'], [a('small, cold'), 'happy']]),
])
a = A('S46')
scene('S46', [
    X('cloud', 960, 520, n=46, r=230, bright=[[a('a hundred times brighter', -0.6), 0], [a('brighter', 0.6), 1]], scale=[[0, 0.3], [a('one of these clouds', 0.4), 1]], at=0,
      sfx=[[a('brighter'), 'glide_up', 2]]),
    tx('100x Brighter, for a Few Minutes?', 960, 140, 68, 'lemon', at=a('for a few minutes', -0.2)),
    ch('kiki', 300, FLOOR, 260, [[0, 'thinking'], [a('brighter'), 'amazed']], entrance='peek', at=a('Which raised', 0.2)),
    ch('bo', 1700, FLOOR, 260, [[0, 'happy'], [a('What if'), 'thinking']]),
])
a = A('S47')
scene('S47', [
    ch('bo', **walk_path(a, 1700, leave=0.01, side_out='R', h=260), y=FLOOR, h=260, expr='thinking'),
    X('cloud', 960, 520, n=46, r=230, bright=1, built=True, opacity=[[0, 1], [a('The team', -0.2), 0.3]], scale=1),
    X('magnetar', [[a('a magnetar', -0.8), 2200], [a('A magnetar is', 0.2), 1400]], 470, r=64, at=a('a magnetar', -0.8), enter='fade',
      burst=[[a('erupt', -0.2), 0], [a('erupt', 0.9), 1]], sfx=[[a('erupt'), 'big', 2]]),
    tx('Magnetar: A Dead Star', 1400, 140, 64, 'grape', at=a('A magnetar is')),
    small('Magnetic field: over a trillion times Earth\'s', 1400, 760, at=a('a trillion times'), size=38, color='paper', w=800),
    small('1979: one burst = 1,000 years of sunshine', 760, 900, at=a('One burst, in 1979'), size=40, color='lemon', w=900),
    ch('kiki', 300, FLOOR, 260, [[0, 'amazed'], [a('erupt'), 'shocked'], [a('a thousand years'), 'amazed']]),
    cap('NASA (magnetars); Méndez et al., ApJ 2026', at=a('magnetic field')),
])
a = A('S48')
scene('S48', [
    ch('kiki', **walk_path(a, 300, leave=0.01, side_out='L', h=260), y=FLOOR, h=260, expr='amazed'),
    X('cloud', 960, 470, n=46, r=260, bright=0.4, scale=1, built=True, opacity=[[0, 0.3], [a('Picture a cold', -0.3), 1]],
      sync=[[a('pushes the atoms'), 0], [a('into step', 0.5), 1]], flash=[[a('hits the cloud', -0.4), 0], [a('hits the cloud', 0.8), 1]],
      sfx=[[a('hits the cloud'), 'zap', 2], [a('one short, powerful'), 'big', 1]]),
    X('magnetar', 1700, 300, r=40, burst=[[a('A flash from', -0.3), 0], [a('hits the cloud', 0.4), 1]], at=a('A flash from', -0.6)),
    dict(t='pulse', x=960, y=470, dx=-900, dy=-200, color='lemon', f=[[a('one short, powerful', -0.2), 0], [a('powerful burst', 0.8), 1]], at=a('one short, powerful', -0.2)),
    small('Each atom humming on its own', 960, 140, at=a('each atom'), until=a('A flash from'), size=44),
    small('Pushed into step', 960, 140, at=a('pushes the atoms', 0.3), until=a('Like a whole choir'), size=44, color='lemon'),
    *[ch(w, 500 + i * 185, FLOOR, 170, [[0, 'neutral'], [a('the same note'), 'happy']], at=a('Like a whole choir', -0.6 + 0.1 * i),
         **({'wear': hb()} if w == 'stella' else {}), **({'hat': False} if w == 'ollie' else {})) for i, w in enumerate(CHAR_ORDER)],
    tx('Superradiance', 960, 140, 76, 'lemon', at=a('Physicists call')),
    badge(1290, 140, at=a('superradiance', 0.4), s='proposed'),
])
a = A('S49')
CHK2 = ['Narrow', 'On the Hydrogen Line', 'Very Bright, but Brief', 'No Repeat']
CHK2_AT = ['Narrow', 'On the hydrogen', 'Very bright', 'And no repeat']
scene('S49', [
    *[ch(w, **walk_path(a, 500 + i * 185, leave=0.01 + 0.012 * (i if i < 3 else 5 - i), side_out='L' if i < 3 else 'R', h=170), y=FLOOR, h=170, expr='happy',
         **({'wear': hb()} if w == 'stella' else {}), **({'hat': False} if w == 'ollie' else {})) for i, w in enumerate(CHAR_ORDER)],
    dict(t='rect', x=760, y=470, w=900, h=480, rx=30, fill='grid', at=0, ident='checkcard'),
    *[tx(CHK2[i], 820, 300 + i * 110, 52, 'paper', at=a(CHK2_AT[i], -0.1)) for i in range(4)],
    *[e for i in range(4) for e in tick(390, 285 + i * 110, a(CHK2_AT[i], 0.3), sfx=[[a(CHK2_AT[i], 0.3), 'tick', 3]] if i in (0, 3) else None)],
    tx('Sounds a Lot Like the Wow!', 760, 790, 56, 'lemon', at=a('That sounds a lot')),
    dict(t='paper', x=1500, y=500, w=560, h=300, title='The Astrophysical Journal', lines=4, at=a('First shared in 2024', -0.2)),
    small('Published 14 December 2026', 1520, 700, at=a('December the 14th', -0.6), size=34, color='lemon'),
    small('Checked by other scientists', 1520, 760, at=a('nearly two years'), size=32),
    cap('Méndez et al., The Astrophysical Journal 1013:187 (2026)', at=a('was published', -0.4)),
])
a = A('S50')
scene('S50', [
    X('box', 360, 860, w=300, h=190, s='OHIO DATA', size=28, open=[[a('rescued', -0.2), 0], [a('rescued', 0.6), 1]], at=0),
    small('Saved in the 1990s', 360, 1000, at=a('saved in the 1990s'), size=32),
    X('chart', 1100, 560, w=900, h=520, vals=VALS, n=6, max=140, ys=[[a('more than four times', -0.6), 1], [a('more than four times', 1.0), 4.3]],
      ghost=[[a('more than four times', -0.6), 0], [a('more than four times', 0.2), 1]], at=a('analysed it again', -0.6), ylab='Stronger',
      sfx=[[a('more than four times'), 'rise', 2]]),
    tx('More Than 4x Stronger', 1100, 140, 68, 'lemon', at=a('more than four times')),
    small('Old estimate (dotted)', 1380, 760, at=a('more than four times', 0.6), size=32),
    small('Frequency a little higher · position shifted slightly', 1100, 900, at=a('Its frequency'), size=38, w=1000),
    ch('bo', 1760, FLOOR, 240, [[0, 'happy'], [a('And the Wow! changed'), 'amazed'], [a('Its frequency'), 'thinking']]),
    cap('Wow! II, arXiv 2508.10657 (preprint)', at=a('The new analysis')),
])
a = A('S51')
scene('S51', [
    X('starchart', 900, 520, s=120, boxes=1, shift=[[a('looked slightly', -0.6), 0], [a('to the side', 0.4), 1]], miss=[[a('looked slightly'), 0], [a('to the side', 0.4), 1]], at=0,
      sfx=[[a('to the side'), 'glide_down', 3]]),
    small('Old search', 1150, 300, at=a('to the side'), size=34, color='paper'),
    tx('Missed by a Little?', 960, 140, 72, 'lemon', at=a('may help explain')),
    dict(t='paper', x=1600, y=720, w=330, h=220, title='Wow! II', lines=3, at=a('This second paper', -0.2)),
    badge(1600, 860, at=a('preprint'), s='preprint'),
    ch('bo', 300, FLOOR, 260, [[0, 'thinking'], [a('slightly different channel'), 'happy'], [a('still a preprint'), 'neutral']]),
])
a = A('S52')
scene('S52', [
    dict(t='rect', x=960, y=640, w=560, h=300, rx=24, fill='cobalt', at=0),
    dict(t='rect', x=960, y=[[a('from 1980', -0.4), 640], [a('from 1980', 0.6), 760]], w=480, h=120, rx=16, fill='grid', at=0),
    small('Ohio Archive', 960, 540, at=0, size=40),
    chip('1980', 960, 770, at=a('from 1980', 0.2), size=56),
    X('cloud', 960, [[a('identified as', -0.2), 720], [a('a hydrogen cloud', 0.8), 330]], n=18, r=90, at=a('identified as', -0.2), enter='fade'),
    small('A hydrogen cloud', 1250, 300, at=a('a hydrogen cloud', 0.4), size=40, color='aqua'),
    tx('Heard Before?', 960, 140, 72, 'lemon', at=a('Big Ear may have')),
    ch('bo', 1600, FLOOR, 260, [[0, 'neutral'], [a('a strange footnote'), 'thinking'], [a('Big Ear may'), 'amazed']]),
    ch('ollie', 1350, FLOOR, 240, [[0, 'amazed']], hat=False, entrance='peek', at=a('Big Ear may have', -0.5)),
])

# =====================================================================================
# 9. Case Closed?
# =====================================================================================
a = A('S53')
scene('S53', [
    tx('Mystery Solved?', 960, 300, 110, 'lemon', at=0, until=a('Not so fast', 0.3)),
    stamp('Not So Fast', 960, 450, at=a('Not so fast'), color='red', size=96),
    dict(t='rect', x=620, y=650, w=600, h=230, rx=26, fill='grid', at=a('First,')),
    tx('Never Confirmed in Space', 620, 620, 46, 'paper', at=a('never been confirmed', -0.6)),
    small("A possibility, not an observation", 620, 700, at=a("It's a possibility"), size=32, color='aqua'),
    dict(t='rect', x=1300, y=650, w=600, h=230, rx=26, fill='grid', at=a('Second,')),
    tx('No Flare Recorded', 1300, 620, 46, 'paper', at=a('no record of a flare', -0.4)),
    small('Magnetar involved? Unknown', 1300, 700, at=a('whether a magnetar'), size=32, color='aqua'),
    ch('tess', 220, FLOOR, 270, [[0, 'thinking'], [a('Not so fast'), 'proud'], [a('Second,'), 'thinking']], at=0, entrance='walk'),
])
a = A('S54')
scene('S54', [
    ch('tess', **walk_path(a, 220, leave=0.01, side_out='L', h=270), y=FLOOR, h=270, expr='thinking'),
    tx('Other Astronomers: Cautious', 960, 140, 68, 'paper', at=0, until=a('feels a bit', -0.4)),
    ch('reggie', 400, FLOOR, 280, [[0, 'neutral'], [a('feels a bit contrived'), 'thinking']], at=a('Michael Garrett', -0.6)),
    name_tag('Michael Garrett', 400, 990, at=a('Michael Garrett')),
    quote('feels a bit contrived', 600, 340, a('feels a bit', -0.2), size=52, w=760, color='lemon'),
    small('Several unlikely things at once', 600, 440, at=a('several unlikely'), size=34, w=760),
    ch('kiki', 1500, FLOOR, 280, [[0, 'neutral'], [a('has promise'), 'thinking'], [a('She still thinks'), 'neutral']], at=a('Yvette Cendes', -0.6)),
    name_tag('Yvette Cendes', 1500, 990, at=a('Yvette Cendes')),
    quote('has promise, but the details are still pretty scant', 1260, 540, a('has promise', -0.2), size=40, w=760, color='lemon'),
    small('Still thinks interference is more likely', 1260, 660, at=a('She still thinks'), size=34, w=760),
    cap('NPR / National Geographic interviews, 2026', at=a('Other astronomers', 0.3)),
])
DOORS = [('Interference', 'interference'), ('Other Natural Signal', 'other natural'), ('Alien Transmitter', 'alien transmitter')]
a = A('S55')
scene('S55', [
    ch('reggie', **walk_path(a, 400, leave=0.01, side_out='L', h=280), y=FLOOR, h=280, expr='neutral'),
    ch('kiki', **walk_path(a, 1500, leave=0.01, side_out='R', h=280), y=FLOOR, h=280, expr='neutral'),
    tx('The Authors Are Careful Too', 960, 140, 68, 'paper', at=0, until=a("doesn't rule out", -0.3)),
    *[X('door', 420 + i * 540, 520, s=label, open=[[a(ph, -0.3), 0], [a(ph, 0.5), 0.35]], at=a(ph, -0.4), sfx=[[a(ph), 'appear', 3]] if i == 0 else None)
      for i, (label, ph) in enumerate(DOORS)],
    tx('Not Ruled Out', 960, 140, 64, 'paper', at=a("doesn't rule out")),
    quote("No, I don't think so.", 960, 850, a('he said', 0.3), size=56, w=1000, color='lemon'),
    small('Abel Méndez', 960, 930, at=a('he said', 0.6), size=34),
    ch('bo', 1720, FLOOR, 240, [[0, 'neutral'], [a('could be aliens'), 'thinking'], [a('Not "definitely'), 'happy']], pose=[[0, None]]),
])

# =====================================================================================
# 10. So, Was It Aliens?
# =====================================================================================
a = A('S56')
scene('S56', [
    tx('Did Aliens Message Us?', 960, 140, 76, 'paper', at=0),
    X('verdict', 960, 450, w=1200, f=[[a('Probably not', -0.2), 0], [a('Probably not', 1.0), 1]], sliver=[[a('isn\'t "definitely not"', -0.3), 0], [a('isn\'t "definitely not"', 0.6), 1]],
      at=a("Here's the honest answer"), sfx=[[a('Probably not'), 'reveal', 2]]),
    small('Something natural, like a flaring hydrogen cloud, or human interference nobody caught', 960, 660, at=a('The best evidence'), size=38, w=1300),
    ch('stella', 1500, FLOOR, 290, [[0, 'happy'], [a('Probably not'), 'sad'], [a("isn't \"definitely not\""), 'thinking']], wear=hb()),
    ch('tess', 420, FLOOR, 290, [[0, 'neutral'], [a('Probably not'), 'proud'], [a('Nobody can prove'), 'thinking']]),
])
a = A('S57')
scene('S57', [
    tx('The Twist in the Twist', 960, 140, 72, 'lemon', at=a("here's the twist")),
    dict(t='rect', x=960, y=480, w=1100, h=300, rx=30, fill='grid', at=a('may help us find them')),
    small('Alien hunters\' checklist', 960, 380, at=a('may help us find them', 0.2), size=40, color='aqua'),
    tx('Check for Cold Hydrogen Clouds', 1000, 490, 56, 'paper', at=a('a new false alarm')),
    *tick(440, 475, a('a new false alarm', 0.6), sfx=[[a('a new false alarm', 0.6), 'tick', 3]]),
    small('Not right first time, but learning to spot our mistakes', 960, 720, at=a("That's how science"), size=40, w=1200),
    ch('stella', 1600, FLOOR, 290, [[0, 'thinking'], [a('may help us find them'), 'excited'], [a("That's how science"), 'happy']], wear=hb()),
    ch('tess', 320, FLOOR, 290, [[0, 'thinking'], [a("That's how science"), 'happy']]),
])
a = A('S58')
# One after another in the same spot: Big Ear becomes a golf green, Arecibo's broken dish, Gray's little dish.
# Then the archive: a long river of signal marks, and far down it, a circle with a question mark.
g0, g1 = a('taken apart', -0.3), a('golf course', 0.2)
r0, r1 = a('Arecibo is gone', -0.4), a('Robert Gray is gone', -0.3)
d0, d1 = a('Robert Gray is gone', -0.3), a('But the data', 0.2)
scene('S58', [
    ch('stella', **walk_path(a, 1600, leave=0.01, side_out='R', h=290), y=FLOOR, h=290, expr='happy', wear=hb()),
    ch('tess', **walk_path(a, 320, leave=0.01, side_out='L', h=290), y=FLOOR, h=290, expr='happy'),
    X('bigear', 960, 700, s=80, ident='bigear', at=0, opacity=[[0, 1], [g0, 1], [g1, 0]], until=g1 + 0.005),
    X('flag', 960, 700, at=g0, scale=1.6, opacity=[[g0, 0], [g1, 1], [r0, 1], [r0 + 0.03, 0]], until=r0 + 0.035),
    small('Big Ear: taken apart in 1998, now part of a golf course', 960, 860, at=a('taken apart'), until=r0, size=38),
    X('dish', 960, 720, s=320, big=True, fall=1, at=r0, enter='fade', until=r1 + 0.005, opacity=[[r0, 1], [r1 - 0.03, 1], [r1, 0]]),
    small('Arecibo: collapsed in 2020', 960, 860, at=a('Arecibo is gone', 0.2), until=r1, size=38),
    X('dish', 960, 760, s=200, tilt=-30, at=d0, enter='fade', until=d1 + 0.005, opacity=[[d0, 0.8], [d1 - 0.03, 0.8], [d1, 0]]),
    small('Robert Gray: hunted the Wow! for decades', 960, 860, at=a('Robert Gray is gone', 0.2), until=d1, size=38),
    X('river', 960, 520, w=1600, at=a('But the data', -0.2), ring=[[a('another Wow!', -0.3), 0], [a('waiting for someone', 0.6), 1]], sfx=[[a('another Wow!'), 'stretch', 3]]),
    tx('Tens of Thousands of Signals', 960, 160, 68, 'lemon', at=a('tens of thousands')),
    small('Most of it never explored', 960, 250, at=a('most of it'), size=40),
    ch('kiki', **walk_path(a, 520, enter=a('still talking', 0.4), side_in='L', h=240), y=FLOOR, h=240,
       expr=[[0, 'happy'], [a('Somewhere'), 'excited']], pose=[[0, None], [a('another Wow!'), 'point']]),
])

# =====================================================================================
# 11. Outro
# =====================================================================================
a = A('S59')
scene('S59', [
    ch('stella', 1000, FLOOR, 400, [[0, 'happy'], [a('Just in case'), 'excited']], pose=[[0, None], [a('Just in case'), 'armsUp']], wear=hb()),
    ch('tess', 520, FLOOR, 330, [[0, 'neutral'], [a('Just in case'), 'happy']], at=0.05),
    tx('Just in Case', 960, 160, 80, 'lemon', at=a('Just in case')),
])
a = A('S60')
scene('S60', [
    tx('Next Time: Why Your Brain\nDeletes Most of Your Life', 960, 150, 64, 'lemon', at=a('next time', -0.2)),
    dict(t='rect', x=1400, y=470, w=600, h=340, rx=24, fill='grid', stroke='paper', at=a('next time')), tx('Next Video', 1400, 470, 48, 'paper', at=a('next time', 0.2)),
    dict(t='circle', x=1160, y=820, r=96, fill='grid', stroke='lemon', w=6, at=a('Subscribe', -0.3)), tx('Subscribe', 1160, 820, 36, 'lemon', at=a('Subscribe', -0.2)),
    dict(t='ring', x=1160, y=820, r=112, n=20, secs=0.8, color='lemon', pulse=[[a('Subscribe'), 0], [a('Subscribe', 0.6), 1], [1, 0.4]], at=a('Subscribe', -0.2)),
    ch('stella', 560, FLOOR, 320, [[0, 'happy'], [a('big questions'), 'excited']], pose=[[0, 'wave']], wear=hb()),
    ch('tess', 260, FLOOR, 280, [[0, 'happy']], pose=[[0, None], [a('big questions'), 'wave']]),
    tx('Keep Asking the Big Questions', 1300, 1005, 46, 'lemon', at=a('big questions')),
])


# ---------------------------------------------------------------- tidy-ups, then the automatic direction
def _fix_kf(v):
    """Keyframe fractions must rise strictly (Remotion interpolate)."""
    if not (isinstance(v, list) and v and all(isinstance(k, list) and len(k) == 2 and isinstance(k[0], (int, float)) for k in v)):
        return v
    out = []
    for f, val in sorted(([round(float(f), 4), val] for f, val in v), key=lambda k: k[0]):
        f = min(1.0, max(0.0, f))
        if out and f <= out[-1][0]: f = round(out[-1][0] + 0.0006, 4)
        out.append([f, val])
    return out


def _first(v): return v[0][1] if isinstance(v, list) else v
def _sig(e): return (e.get('t'), str(e.get('who', e.get('k', e.get('s', '')))), round(_first(e.get('x', 960))), round(_first(e.get('y', 540))))
prev_live = set(); prev_idents = set()
for sc in sk.S:
    for e in sc['els']:
        if str(e.get('t', '')).startswith('x005_') and (e.get('at', 0) if not isinstance(e.get('at', 0), list) else 1) <= 0.01 and (_sig(e) in prev_live or (e.get('ident') and e['ident'] in prev_idents)):
            e['built'] = True
    live = [e for e in sc['els'] if (e.get('until', 1) or 1) >= 1]
    prev_live = {_sig(e) for e in live}
    prev_idents = {e.get('ident') for e in live if e.get('ident')}

for s in sk.S:
    els = []
    for e in s['els']:
        if e.get('sfx') is None: e.pop('sfx', None)
        for k, v in list(e.items()):
            if k in ('sfx', 'wear', 'vals', 'labs', 'look'): continue
            e[k] = _fix_kf(v)
        for w in e.get('wear', []) or []:
            for k, v in list(w.items()): w[k] = _fix_kf(v)
        els.append(e)
    s['els'] = els

finish()
