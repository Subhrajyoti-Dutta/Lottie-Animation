"""Writes scenes.json for video 011 (536 AD: The Year the Sun Went Dim).

Run: python3 videos/011-536-dark-sky/make_scenes.py
Scene ids follow narration/script.md and screenplay.md (S01..S77).
Every action is timed to the narrator's words with A(sid)('phrase'): the moment that
phrase is spoken (from the sentence timing in narration/timing.json), so a re-recorded
narration only moves the actions, never breaks them.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
import scenekit as SK

init(__file__)


# ---------------------------------------------------------------- word timing
def A(sid):
    """f(phrase, dt=0, n=0): scene fraction when `phrase` (n-th occurrence) is spoken, plus dt seconds."""
    c = cue(sid)
    para = next(p for p in SK.TIMING['paragraphs'] if p['scene'] == sid)
    t0 = para['start']

    def f(phrase=None, dt=0.0, n=0):
        if phrase is None:
            return c(dt)
        k = 0
        for s in para['sentences']:
            low = s['text'].lower()
            i = low.find(phrase.lower())
            while i >= 0:
                if k == n:
                    frac = i / max(1, len(s['text']))
                    return c(s['start'] + frac * (s['end'] - s['start']) - t0 + dt)
                k += 1
                i = low.find(phrase.lower(), i + 1)
        raise KeyError(f'{sid}: "{phrase}" not in the narration')
    return f


def end_of(sid):
    """Scene fraction at which the narration of `sid` ends."""
    para = next(p for p in SK.TIMING['paragraphs'] if p['scene'] == sid)
    return cue(sid)(para['end'] - para['start'])


# ---------------------------------------------------------------- recurring pieces
GY = 905  # feet line
def DIM(o=0.35, at=0):
    """The 536 look: a flat Deep veil. Keyframe `o` to fade it in or out."""
    return dict(t='x011_dim', x=960, y=540, o=o, ident='dim', at=at, enter='fade')
def SUN(x=1600, y=220, r=95, dim=1, **k): return dict(t='x011_sun', x=x, y=y, r=r, dim=dim, ident='sun', enter='fade', **k)
def GROUND(y=GY + 8, color='#1E2A55', **k): return dict(t='x011_ground', x=960, y=y, color=color, ident='ground', enter='fade', **k)
def SNOW(y=GY + 8, **k): return dict(t='x011_snow', x=960, y=y, ident='snow', enter='fade', **k)
def MAP(cx, cy, z, x=960, y=520, w=1560, h=800, **k): return dict(t='x011_map', x=x, y=y, cx=cx, cy=cy, z=z, w=w, h=h, ident=k.pop('ident', 'map'), enter='fade', **k)
def RIB(y0, y1, x=960, y=820, w=1500, **k): return dict(t='x011_ribbon', x=x, y=y, y0=y0, y1=y1, w=w, ident='ribbon', enter='fade', **k)
def BOARD(cards, x=960, y=520, **k): return dict(t='x011_board', x=x, y=y, cards=cards, ident='board', enter='fade', **k)
def HOLD(x, y, at=0, s='Hold on!', tail=-1, **k): return dict(t='x011_say', x=x, y=y, s=s, tail=tail, at=at, enter='fade', **k)
def STAMP(s, x, y, at, c='red', r=-8, **k): return dict(t='x011_stamp', x=x, y=y, s=s, c=c, r=r, at=at, enter='fade', **k)
def P(t, x, y, at=0, **k): return dict(t='x011_' + t, x=x, y=y, at=at, enter=k.pop('enter', 'fade'), **k)
def wear(k, at='body', dx=0, dy=0, scale=1.0, wrot=0, behind=False, **x): return dict(t='x011_wear', k=k, at=at, dx=dx, dy=dy, scale=scale, wrot=wrot, behind=behind, **x)
MAGNIFIER = [dict(t='x011_magnifier', at='body', dx=95, dy=-10, scale=0.8, r=-25)]
GOGGLES = [wear('goggles', 'head', dy=-8, scale=0.9)]
CLIP = [wear('clipboard', 'body', dx=92, dy=10, scale=0.95)]
STRAW = [wear('strawhat', 'head', dy=-12, scale=0.9)]
TOGA = [wear('toga', 'body', dy=10, scale=0.9)]
SASH = [wear('sash', 'body', dy=0, scale=0.85)]
SCROLLW = [wear('scroll', 'body', dx=-88, dy=20, scale=1)]
def badge2(x, y, at, s): return badge(x, y, at, s)

# Board cards (board-local coordinates). at=-1 means "already pinned" (no animation).
CARD = {
    'wit': dict(s='Witnesses', x=-360, y=-170),
    'tree': dict(s='Trees', x=0, y=-170),
    'ice': dict(s='Ice', x=360, y=-170),
    'weap': dict(s='Weapon:\nVolcano', x=-360, y=60, h=140),
    'who': dict(s='Who Did It?', x=0, y=60, dark=True),
    'plague': dict(s='Then:\nPlague', x=360, y=60, h=140),
    'coin': dict(s='640:\nSilver Coins', x=0, y=240, h=130, w=280, size=30),
}
def card(key, at=-1, **k):
    d = dict(CARD[key]); d.update(at=at); d.update(k); return d


# ================================================================ 1. Hook
a = A('S01')
scene('S01', [
    GROUND(),
    DIM(o=[[0, 0], [a('Except'), 0], [a('one thing', 1.2), 0.35]]),
    SUN(1600, 220, 95, dim=[[0, 0.15], [a('Except'), 0.15], [a('one thing', 0.6), 1]]),
    P('door', 520, GY, at=0, open=[[a('steps'), 0], [a('steps', 0.8), 1]]),
    ch('ollie', [[0, 520], [a('steps', 0.4), 520], [a('normal'), 860]], GY, 300, [[0, 'happy'], [a('Except'), 'neutral'], [a('one thing'), 'confused']],
       opacity=[[0, 0], [a('steps', 0.3), 0], [a('steps', 0.8), 1]], entrance='none', pose=[[0, None], [a('morning'), 'armsUp'], [a('Except'), None]]),
])

a = A('S02')
scene('S02', [
    GROUND(), DIM(), SUN(1600, 220, 95, dim=1),
    P('door', 520, GY, open=1, until=a('The Sun', 0.5)),
    ch('ollie', 860, GY, 300, [[0, 'confused'], [a('wrong'), 'worried'], [a('stare'), 'amazed'], [a('shadow'), 'worried']],
       pose=[[0, None], [a('wrong'), 'point'], [a('stare', -0.5), None]], look=None),
    P('moon', 1320, 220, r=80, at=a('Moon', -0.6), until=a('noon', -0.2)),
    tx('Moon?', 1320, 360, 44, 'paper', at=a('Moon'), until=a('noon', -0.2)),
    dict(t='x011_shadow', x=860, y=GY + 10, rx=170, ry=22, o=[[0, 0.6], [a('shadow'), 0.6], [a('faint'), 0.12]], at=0, nokey=True),
    tx('Noon. No Shadow.', 960, 140, 64, 'paper', at=a('noon')),
])

a = A('S03')
scene('S03', [
    GROUND(), DIM(), SUN(1600, 220, 95, dim=1),
    ch('ollie', 860, GY, 300, [[0, 'thinking'], [a("It isn't"), 'confused'], [a('about a year'), 'sad']]),
    dict(t='flip', x=1300, y=560, s=260, pages=[[0, 'Day 1'], [a('tomorrow', 0, 1), 'Day 2'], [a('next month', -0.3), 'Month 2'], [a('next month', 0.5), 'Month 6'], [a('about a year'), 'Month 12']], head='536', color='grape', at=a('Weird', -0.3)),
    tx('Weird Clouds?', 860, 470, 60, 'paper', at=a('Weird'), until=a("It isn't")),
])

a = A('S04')
PIN4 = [
    dict(lon=12.2, lat=44.4, label='Italy', at=a('Italy'), c='flamingo'),
    dict(lon=28.97, lat=41.0, label='Constantinople', at=a('Eastern Roman'), c='grape', ly=-110),
    dict(lon=109, lat=34.3, label='China', at=a('In China'), c='aqua'),
    dict(lon=-8, lat=53.4, label='Ireland', at=a('in Ireland'), c='lemon', ly=-110),
]
scene('S04', [
    DIM(o=0.2),
    tx('AD 536', 960, 110, 96, 'lemon', at=0),
    MAP(50, 43, 0.72, y=560, w=1560, h=760, pins=PIN4),
    P('wheat', 1430, 560, at=a('snow', -0.5), n=4, gap=26, frost=[[a('snow'), 0], [a('snow', 1.0), 1]], ripe=0.3, scale=0.5, until=a('in Ireland', 0.5)),
    tx('Failure of Bread', 360, 640, 60, 'lemon', at=a('failure of bread')),
    P('basket', 360, 790, at=a('three words', -0.6), tip=[[a('failure'), 0], [a('failure', 1.2), 1]], scale=0.7),
    ch('ollie', 1740, GY + 60, 220, [[0, 'worried'], [a('failure'), 'sad']], at=a('in Ireland', -0.4), entrance='peek'),
])

a = A('S05')
scene('S05', [
    DIM(o=0.2),
    dict(t='rect', x=1170, y=430, w=1020, h=360, rx=36, fill='grid', stroke='paper', sw=4, at=a('like this', -0.6)),
    tx('"It Was the Beginning of One of\nthe Worst Periods to Be Alive,\nif Not the Worst Year."', 1170, 430, 54, 'paper', at=a('like this')),
    ch('ollie', 330, GY, 300, [[0, 'neutral'], [a('worst year'), 'sad']], pose=[[0, None], [a('Michael'), 'chin']], wear=[wear('book', 'body', dx=-80, dy=30, scale=1)]),
    name_tag('Michael McCormick, Harvard historian', 330, 545, at=a('Michael')),
    cap('Gibbons, Science 2018', at=a('like this')),
])

a = A('S06')
scene('S06', [
    DIM(o=0.2),
    BOARD([card('wit', at=a('old letters'), dark=True), card('tree', at=a('ancient trees'), dark=True), card('ice', at=a('ice that'), dark=True)],
          q=[[0, 0], [a('nobody'), 1], [a('detectives'), 1], [a('old letters', -0.4), 0.25]], x=1060, y=500, scale=0.92),
    ch('ollie', 300, GY, 300, [[0, 'thinking'], [a('detectives'), 'excited'], [a('secret'), 'thinking']], wear=MAGNIFIER),
    tx('The Case of 536', 1060, 110, 70, 'lemon', at=a('detectives')),
])

# ================================================================ 2. The Witnesses
a = A('S07')
scene('S07', [
    BOARD([card('wit', at=a('witnesses'), hot=a('witnesses')), card('tree', dark=True), card('ice', dark=True)], x=1060, y=500, scale=0.92),
    ch('ollie', 300, GY, 300, [[0, 'happy'], [a('actually there'), 'proud']], pose=[[0, None], [a('witnesses'), 'point'], [a('actually', 0.6), None]], wear=MAGNIFIER),
])

a = A('S08')
scene('S08', [
    DIM(), GROUND(), SUN(1600, 200, 85),
    P('flags', 960, GY, at=0, march=[[0, -1400], [a('army'), 0], [end_of('S08'), 260]], n=6),
    ch('reggie', [[0, -200], [a('Reggie', 1.2), 700], [end_of('S08'), 880]], GY, 340, [[0, 'neutral'], [a('Procopius'), 'happy']], wear=SASH + SCROLLW, entrance='none'),
    name_tag('Procopius, 6th-century historian', 760, 520, at=a('Procopius', 0.3)),
    MAP(32, 40, 1.6, x=1530, y=480, w=560, h=360, ident='inset', at=a('Eastern Roman'),
        blobs=[dict(lon=31, lat=39, rx=6, ry=3.2, at=a('Eastern Roman', 0.3), c='grape')],
        pins=[dict(lon=28.97, lat=41.0, label='Constantinople', at=a('Constantinople'), c='lemon')]),
])

a = A('S09')
scene('S09', [
    DIM(), GROUND(), SUN(1600, 200, 85),
    ch('reggie', 880, GY, 340, [[0, 'neutral'], [a('536'), 'amazed']], wear=SASH + SCROLLW, look=[0.3, -0.4]),
    name_tag('Procopius', 880, 520, at=0),
    counter(527, 536, x=880, y=260, size=120, at=a('tenth year'), secs=2.2, color='lemon'),
    tx("Justinian's 10th Year", 880, 140, 54, 'paper', at=a('tenth year')),
])

a = A('S10')
scene('S10', [
    DIM(o=[[0, 0.35], [a('without brightness'), 0.5]]), GROUND(),
    SUN(1600, 200, 85, dim=1),
    dict(t='circle', x=[[a('eclipse', -0.2), 1760], [a('eclipse', 1.4), 1620], [1, 1500]], y=205, r=78, fill='deep', o=0.7, w=0, at=a('eclipse', -0.2), until=0.98),
    ch('reggie', 300, GY, 330, [[0, 'neutral'], [a('without brightness'), 'worried']],
       wear=SASH + [wear('scroll', 'body', dx=-88, dy=20, scale=1, fade=[[0, 1], [0.08, 0]])]),
    P('scroll', 960, 420, open=[[0, 0], [a('The sun', 0), 0], [a('The sun', 1.0), 1]], w=880, h=300, size=40,
      lines=['"The sun gave forth its light', 'without brightness, like the moon,', 'during this whole year."']),
    cap('Procopius, Wars IV.14.5', at=a('The sun')),
])

a = A('S11')
scene('S11', [
    DIM(o=0.5), GROUND(), SUN(1600, 200, 85, dim=1),
    dict(t='rect', x=960, y=[[a('movie'), -80], [a('movie', 0.8), 60]], w=2000, h=140, fill='deep', at=a('movie'), nokey=True),
    dict(t='rect', x=960, y=[[a('movie'), 1160], [a('movie', 0.8), 1020]], w=2000, h=140, fill='deep', at=a('movie'), nokey=True),
    ch('reggie', 300, GY, 330, [[0, 'worried'], [a('free neither'), 'shocked']], wear=SASH),
    P('scroll', 960, 420, open=1, w=880, h=300, size=40, until=a('free neither', -0.4),
      lines=['"The sun gave forth its light', 'without brightness, like the moon,', 'during this whole year."']),
    tx('"Free Neither from War\nnor Pestilence..."', 1050, 430, 74, 'paper', at=a('free neither')),
    cap('Procopius, Wars IV.14.6', at=a('free neither')),
])

a = A('S12')
scene('S12', [
    DIM(), GROUND(),
    ch('tess', [[a('exaggerate', -1.0), 2080], [a('exaggerate'), 1760], [a('second witness', -0.4), 1760], [a('second witness', 0.8), 2100]], GY, 270,
       [[0, 'thinking'], [a('exaggerate', 0.3), 'confused']], entrance='none', at=a('exaggerate', -1.0)),
    P('desk', 1000, GY - 120, at=a('Meet Bo', -0.8)),
    ch('bo', 1260, GY, 300, [[0, 'neutral'], [a('Cassiodorus'), 'happy']], at=a('Meet Bo'), wear=TOGA),
    name_tag('Cassiodorus, Roman official in Italy', 1230, 540, at=a('Cassiodorus', 0.3)),
    tx('A Second Witness?', 420, 140, 50, 'lemon', at=a('second witness')),
    MAP(14, 43, 2.4, x=420, y=360, w=520, h=340, ident='inset', at=a('second witness', 0.3),
        pins=[dict(lon=12.2, lat=44.4, label='Ravenna, Italy', at=a('Italy'), c='flamingo')]),
])

a = A('S13')
scene('S13', [
    DIM(), GROUND(),
    P('window', 600, 360, w=420, h=320),
    SUN(660, 300, 70, dim=1),
    P('desk', 1000, GY - 120),
    ch('bo', 1260, GY, 300, [[0, 'neutral'], [a('bluish'), 'confused'], [a('no shadows'), 'worried']], wear=TOGA, look=[-0.6, -0.3]),
    dict(t='x011_shadow', x=1260, y=GY + 10, rx=150, ry=18, o=[[0, 0.6], [a('no shadows', -0.3), 0.6], [a('no shadows', 0.8), 0.1]], nokey=True),
    P('seasons', 960, 220, on=[[0, 0], [a('a winter'), 0.01], [a('a winter', 0.6), 1], [a('a spring'), 1], [a('a spring', 0.6), 2], [a('a summer'), 2], [a('a summer', 0.6), 3]], at=a('a winter', -0.2), scale=0.85),
    cap('Cassiodorus, Variae XII.25', at=a('In a letter')),
])

a = A('S14')
scene('S14', [
    DIM(), GROUND(),
    P('wheat', 600, GY + 5, n=6, ripe=1, frost=[[a('Frost'), 0], [a('Frost', 1.2), 1]], at=0, gap=40),
    P('jar', 980, GY - 100, level=[[a('stored food'), 0.85], [a('stored food', 1.6), 0.45]], lid=[[a('stored food', -0.3), 0], [a('stored food', 0.4), 1]], at=a('ordered', -0.5), scale=0.9),
    ch('bo', 1260, GY, 300, [[0, 'worried'], [a('ordered'), 'sad'], [a('same strange Sun'), 'worried']], wear=TOGA, pose=[[0, None], [a('ordered'), 'point'], [a('ordered', 1.5), None]]),
    ch('reggie', 300, GY, 330, [[0, 'worried']], at=a('Two witnesses', -0.3), wear=SASH, look=[0.5, -0.5]),
    SUN(1600, 200, 85, dim=1, at=a('same strange', -0.6)),
    tx('Two Witnesses, Same Strange Sun', 960, 120, 60, 'lemon', at=a('Two witnesses')),
])

a = A('S15')
scene('S15', [
    DIM(o=0.2),
    MAP([[0, 30], [a('China'), 85]], 40, 1.0, y=530, pins=[dict(lon=12.2, lat=44.4, label='Italy', at=-1, c='flamingo'), dict(lon=28.97, lat=41.0, label='Constantinople', at=-1, c='grape', ly=-110),
                                  dict(lon=109, lat=34.3, label='China', at=a('China'), c='aqua')]),
    P('wheat', 1420, 540, n=5, gap=24, ripe=0.4, frost=[[a('frost'), 0], [a('frost', 1), 1]], fail=[[a('famine'), 0], [a('famine', 1), 1]], at=a('frost', -0.4), scale=0.6),
    P('haze', 1400, 300, k=[[a('yellow dust', -0.2), 0], [a('yellow dust', 1), 0.8]], fall=[[a('falling'), 0], [1, 0.5]], w=400, at=a('yellow dust', -0.2)),
    cap('Book of Wei, Bei Shi, Nan Shi (via Wikipedia summary)', at=a('official histories')),
])

a = A('S16')
scene('S16', [
    DIM(o=0.2),
    MAP([[0, 60], [0.12, -5]], 52, 2.0, x=560, y=520, w=900, h=640, pins=[dict(lon=12.2, lat=44.4, label='Italy', at=-1, until=0, c='flamingo'), dict(lon=28.97, lat=41.0, label='Constantinople', at=-1, until=0, c='grape', ly=-110),
         dict(lon=109, lat=34.3, label='China', at=-1, until=0, c='aqua'), dict(lon=-8, lat=53.4, label='Ireland', at=-1, c='lemon')]),
    P('book', 1420, 400, open=[[a('Ireland', -0.4), 0], [a('failure', -0.2), 1]], title='Annals of\nUlster', color='aqua', lines=['536:', '', 'Failure', 'of Bread'], hot=2, size=34, s=0.9),
    P('book', 1420, 760, open=[[a('Another'), 0], [a('539'), 1]], title='Annals of\nInisfallen', color='grape', lines=['536 to 539:', '', 'Bread', 'Failing'], hot=2, size=30, s=0.7, at=a('Another', -0.3)),
])

a = A('S17')
scene('S17', [
    DIM(o=0.3),
    P('book', 760, 470, open=[[0, 0], [a('Michael', 0.4), 1]], title='Michael the\nSyrian, 1100s', color='tangerine', s=1.25, lines=['Sun dim:', '~18 months', 'A few hours', 'of light'], hot=1, size=28),
    dict(t='clock', x=1420, y=380, r=120, label='', rate=0.2, at=a('a few hours', -0.3)),
    dict(t='x011_wheat', x=1420, y=760, n=1, at=a('fruit', -0.4), enter='fade', ripe=0, scale=1.6),
    tx('Fruit Never Ripened', 1420, 880, 46, 'paper', at=a('fruit')),
])

a = A('S18')
PIN18 = [dict(lon=12.2, lat=44.4, label='Italy', at=-1, c='flamingo'), dict(lon=28.97, lat=41.0, label='Constantinople', at=-1, c='grape', ly=-110),
         dict(lon=-8, lat=53.4, label='Ireland', at=-1, c='lemon', ly=-110), dict(lon=109, lat=34.3, label='China', at=-1, c='aqua')]
scene('S18', [
    DIM(o=0.2),
    MAP(50, 43, [[0, 0.72], [a('pattern'), 0.72], [1, 0.66]], y=520, pins=PIN18,
        strings=[dict(a=[2, 0, 1, 3], at=a('Italy'), c='flamingo')]),
    tx("That's a Pattern", 960, 110, 76, 'lemon', at=a('pattern')),
    ch('ollie', 1700, GY + 40, 260, [[0, 'thinking'], [a('pattern'), 'amazed']], wear=MAGNIFIER, at=a('thousands', -0.2)),
])

# ================================================================ 3. Dimmed, Not Dark
a = A('S19')
scene('S19', [
    P('phone', 760, 520, s='Sky Went Black\nfor 18 Months!', at=0, scale=1.0),
    badge(760, 140, a('completely dark'), 'myth'),
    ch('tess', 1400, GY, 280, [[0, 'confused'], [a('Tess'), 'thinking']], at=a('Tess', -0.2), pose=[[0, None], [a('Tess'), 'armsUp'], [a('Tess', 1.5), None]]),
    HOLD(1430, 450, at=a('Tess', 0.3)),
])

a = A('S20')
scene('S20', [
    P('skies', 960, 470, cross=[[a('switch off'), 0], [a('switch off', 1.2), 1]], at=0),
    ch('tess', 1700, GY + 40, 230, [[0, 'thinking'], [a('dimmed'), 'happy']], pose=[[0, None], [a('switch off', -0.3), 'point'], [a('switch off', 1.6), None]]),
    tx('Dimmed, Not Dark', 960, 110, 76, 'lemon', at=a('dimmed')),
])

a = A('S21')
scene('S21', [
    DIM(o=0.25), GROUND(),
    SUN(960, 330, 110, dim=[[0, 0.2], [a('smoke'), 0.2], [a('smoke', 1.6), 1]]),
    P('smoke', 960, 340, k=[[a('smoke', -0.3), 0], [a('smoke', 1.2), 1]], at=0),
    ch('tess', 1500, GY, 270, [[0, 'thinking'], [a("doesn't blow away"), 'worried']], pose=[[0, None], [a('blow'), 'wave'], [a('blow', 1.6), None]]),
    tx('Like Wildfire Smoke That Stays', 960, 110, 60, 'paper', at=a('wildfire')),
])

a = A('S22')
scene('S22', [
    RIB(535, 539, y=600, w=1300, noTicks=False,
        brackets=[dict(**{'from': 536, 'to': 537}, at=a('this whole year'), label='1 Year (Eyewitness)', c='aqua'),
                  dict(**{'from': 536, 'to': 537.5}, at=a('eighteen months', 0, 1), label='18 Months (Written Centuries Later)', c='flamingo', lift=90)]),
    ch('tess', 1700, GY, 260, [[0, 'thinking'], [a('honest answer'), 'proud']]),
    STAMP('About 1 to 1.5 Years', 860, 330, a('honest answer'), c='aqua', r=-4),
    cap('Procopius; Michael the Syrian (12th c.)', at=a('Procopius')),
])

a = A('S23')
scene('S23', [
    DIM(o=0.2),
    tx('Not Pitch Black...', 960, 200, 60, 'paper', at=0.01, until=a('plants', -0.4)),
    tx('...But a Broken Sun for a Whole Year', 960, 300, 60, 'lemon', at=a('broken Sun', -0.3), until=a('plants', -0.4)),
    SUN([[0, 960], [a('plants', -0.6), 960], [a('plants', 0.2), 330]], [[0, 560], [a('plants', -0.6), 560], [a('plants', 0.2), 420]], 90,
        dim=[[0, 1], [a('plants', -0.6), 1], [a('sunlight'), 0.3]], at=0.01),
    P('arrow', 470, 420, k=[[a('plants', -0.3), 0], [a('plants'), 1]], L=170, at=a('plants', -0.3)),
    P('wheat', 830, 520, n=4, gap=34, at=a('plants'), scale=0.9),
    P('arrow', 990, 420, k=[[a('people', -0.3), 0], [a('people'), 1]], L=170, at=a('people', -0.3)),
    ch('ollie', 1380, GY - 260, 300, [[0, 'happy']], at=a('people'), wear=[wear('bread', 'body', dx=70, dy=10, scale=1)]),
    ch('tess', 1700, GY, 260, 'thinking', until=a('plants')),
    tx('Plants Run on Sunlight. People Run on Plants.', 960, 860, 52, 'lemon', at=a('people', 0.4)),
])


# ================================================================ 4. A Summer Without Heat
def span(sid, f0, f1): return max(0.3, (f1 - f0) * secs(sid))   # seconds between two scene fractions
def X_(y, y0, y1, x=960, w=1500): return x - w / 2 + (y - y0) / (y1 - y0) * w   # ribbon year -> screen x
def xmark(x, y, at, size=110, c='red'):  # a drawn red cross over something ("no ...")
    return [dict(t='line', x=x - size / 2, y=y - size / 2, dx=size, dy=size, color=c, w=12, at=at, nokey=True),
            dict(t='line', x=x + size / 2, y=y - size / 2, dx=-size, dy=size, color=c, w=12, at=at, secs=0.5, nokey=True)]
JACKET = lambda puff, o=1: dict(t='x011_jacket', at='body', dx=-150, dy=30, scale=0.62, puff=puff, o=o)

a = A('S24')
scene('S24', [
    GROUND(), DIM(), SUN(1600, 200, 85, dim=1),
    P('wheat', 520, GY + 5, n=5, gap=44, ripe=0.5),
    P('thermo', 980, GY - 60, h=420, v=[[0, 0.72], [a('colder', -0.3), 0.72], [a('colder', 1.2), 0.4]], at=a('less sunlight')),
    ch('ollie', 1420, GY, 300, [[0, 'neutral'], [a('colder'), 'worried']]),
])

a = A('S25')
scene('S25', [
    GROUND(), DIM(), SUN(1600, 200, 85, dim=1),
    P('wheat', 520, GY + 5, n=5, gap=44, ripe=0.5),
    P('thermo', 980, GY - 60, h=420, v=0.4),
    tx('1.5 to 2.5 °C Colder', 900, 130, 66, 'lemon', at=a('one and a half')),
    tx('Europe, Summer 536', 900, 215, 40, 'paper', at=a('one and a half', 0.8)),
    badge(900, 285, a('Celsius'), 'estimate'),
    ch('ollie', 1420, GY, 300, [[0, 'worried'], [a('might not'), 'confused'], [a('warm jacket'), 'thinking'], [a('light one', 0.4), 'confused']],
       wear=[JACKET([[0, 0], [a('warm jacket', -0.2), 0], [a('warm jacket', 0.7), 1], [a('light one', -0.1), 1], [a('light one', 0.7), 0]],
                    o=[[0, 0], [a('Two degrees', -0.6), 0], [a('Two degrees'), 1]])]),
    cap('Gibbons, Science 2018', at=a('Scientists')),
])

a = A('S26')
scene('S26', [
    GROUND(), DIM(o=[[0, 0.35], [a('harvest fails'), 0.35], [a('harvest fails', 1.2), 0.5]]),
    SUN(1600, 200, 85, dim=1),
    P('days', 900, 300, n=90, cols=18, cool=[[a('whole summer', -0.3), 0], [a('whole season', 1.5), 1]], at=a('average', -0.4)),
    tx('Every Day of Summer, a Bit Too Cold', 900, 120, 48, 'paper', at=a('whole summer')),
    P('wheat', 520, GY + 5, n=5, gap=44, ripe=[[0, 0.5], [a('ripen', -0.2), 0.5], [a('ripen', 0.8), 0.85], [a('Take that'), 0.85], [a('stays green', 0.3), 0.1]],
      fail=[[a('harvest fails'), 0], [a('harvest fails', 1.4), 1]]),
    tx('Grain Stays Green', 520, 540, 40, 'aqua', at=a('stays green')),
    tx('Fruit Stays Hard', 980, 540, 40, 'paper', at=a('stays hard')),
    tx('Harvest Fails', 980, 620, 52, 'red', at=a('harvest fails')),
    ch('ollie', 1420, GY, 300, [[0, 'confused'], [a('Crops'), 'thinking'], [a('Take that'), 'worried'], [a('harvest fails'), 'sad']], wear=[JACKET(0, o=[[0, 1], [0.06, 0]])]),
])

a = A('S27')
scene('S27', [
    DIM(o=0.2),
    MAP(10, 22, 0.36, x=760, y=400, w=1300, h=620, tints=[dict(lat0=0, lat1=90, at=a('Northern Hemisphere'), c='cobalt')], until=a('And researchers', -0.2)),
    tx('Northern Hemisphere:\nMore Than 2 °C Colder', 760, 260, 54, 'paper', at=a('more than two'), until=a('And researchers', -0.2)),
    dict(badge(760, 400, a('Computer models', 0.3), 'model estimate'), until=a('And researchers', -0.2)),
    P('decades', 860, 560, n=22, low=15, grow=[[a('And researchers', -0.4), 0], [a('And researchers', 0.6), 1]],
      drop=[[a('coldest decade'), 0], [a('two thousand three', 0.6), 1]], at=a('And researchers', -0.4)),
    tx('Coldest Decade in About 2,300 Years', 860, 160, 60, 'lemon', at=a('coldest decade')),
    tx('Each Bar = 10 Years', 860, 950, 34, 'paper', at=a('coldest decade', 0.6)),
    ch('stella', 1720, GY, 290, [[0, 'thinking'], [a('more than two'), 'worried'], [a('coldest decade'), 'shocked']], at=a('Computer models', 0.4),
       wear=[wear('notebook', 'body', dx=-80, dy=20, scale=0.9)]),
    cap('Toohey et al., Climatic Change 2016; Gibbons, Science 2018', at=a('Computer models')),
])

a = A('S28')
OUT = lambda t0, x1, phrase_f: [[t0, 520], [phrase_f, x1]]
scene('S28', [
    GROUND(), DIM(), SUN(1600, 200, 85, dim=1),
    P('hut', 520, GY, s=1.8, smoke=0.6, at=0),
    P('wheat', 1480, GY + 5, n=4, gap=40, ripe=0.5, at=a('You eat', -0.4)),
    ch('bo', [[a('Bo is', -0.6), 520], [a('Bo is', 1.2), 860]], GY, 280, [[0, 'neutral'], [a('farmer'), 'happy'], [a('You eat'), 'thinking']],
       opacity=[[a('Bo is', -0.6), 0], [a('Bo is', -0.1), 1]], at=a('Bo is', -0.6), entrance='none', wear=STRAW,
       pose=[[0, None], [a('You eat', 0.3), 'point'], [a('You eat', 1.8), None]]),
    ch('kiki', [[a('daughter', -0.9), 520], [a('daughter', 0.9), 1090]], GY, 230, [[0, 'happy'], [a('no supermarket'), 'confused']],
       opacity=[[a('daughter', -0.9), 0], [a('daughter', -0.4), 1]], at=a('daughter', -0.9), entrance='none'),
    P('shop', 1150, 400, at=a('supermarket', -0.4), until=a('You eat', -0.3), scale=0.8),
    *[dict(e, until=a('You eat', -0.3)) for e in xmark(1150, 390, a('supermarket', 0.2))],
    P('phone', 1420, 400, s='Forecast:\nSunny', at=a('weather forecast', -0.4), until=a('You eat', -0.3), scale=0.36),
    *[dict(e, until=a('You eat', -0.3)) for e in xmark(1420, 400, a('weather forecast', 0.3))],
    P('cargo', 1690, 420, at=a('no ships', -0.3), until=a('You eat', -0.3), scale=0.6),
    *[dict(e, until=a('You eat', -0.3)) for e in xmark(1690, 410, a('far away'))],
    tx('You Eat What You Grow', 1160, 160, 60, 'lemon', at=a('You eat')),
])

a = A('S29')
scene('S29', [
    GROUND(), DIM(o=[[0, 0.35], [a('not better', -0.3), 0.35], [a('not better', 1.0), 0.45]]),
    SUN(1600, 200, 85, dim=1),
    P('hut', 520, GY, s=1.8, smoke=[[0, 0.6], [a('not better'), 0.2]]),
    P('wheat', 1480, GY + 5, n=4, gap=40, ripe=0.5, fail=[[0, 0], [a('harvest fails', 0.6), 1]]),
    ch('bo', 860, GY, 280, [[0, 'sad'], [a('stored grain'), 'worried'], [a('hope'), 'thinking'], [a('not better'), 'sad']], wear=STRAW,
       pose=[[0, None], [a('stored grain', -0.2), 'point'], [a('stored grain', 1.6), None]]),
    ch('kiki', 1090, GY, 230, [[0, 'worried'], [a('not better'), 'sad']]),
    P('jar', 1270, GY - 100, s=0.7, at=a('open your', -0.5), lid=[[a('stored grain', -0.3), 0], [a('stored grain', 0.4), 1]],
      level=[[a('stored grain', 0.4), 0.8], [a('hope', 0.5), 0.25]]),
    dict(t='flip', x=1220, y=350, s=200, pages=[[0, '536'], [a('not better'), '537']], color='grape', at=a('next year', -0.4)),
])

a = A('S30')
scene('S30', [
    GROUND(), DIM(), SUN(1600, 200, 85, dim=1),
    P('hut', 520, GY, s=1.8, smoke=0.2),
    tx('?', [[0, 1270], [a('What could', -0.2), 1270], [a('dim the Sun', 0.6), 1420]], [[0, 700], [a('What could', -0.2), 700], [a('dim the Sun', 0.6), 300]], 160, 'flamingo', at=0),
    tx('What Could Dim the Sun\nfor a Whole Year?', 860, 180, 64, 'lemon', at=a('What could')),
    ch('ollie', 1120, GY, 300, [[0, 'thinking'], [a('What could'), 'confused']], at=a('big question'), wear=MAGNIFIER, look=[0.5, -0.6]),
])

# ================================================================ 5. The Trees Remember
a = A('S31')
scene('S31', [
    GROUND(), DIM(o=0.25),
    P('book', 760, 470, open=[[0, 1], [a('spooky omen'), 1], [a('The case went cold', -0.2), 0]], title='Old Book', color='grape', s=1.1,
      lines=['536:', 'The Sun', 'Was Dim...'], hot=2, size=34, until=a('Then an unlikely', 0.3)),
    tx('Just an Omen?', 760, 150, 54, 'paper', at=a('spooky omen'), until=a('The case went cold')),
    STAMP('Case Closed?', 760, 460, a('went cold'), c='paper', r=-6, until=a('Then an unlikely', 0.3)),
    P('oak', 1380, GY, s=1.05, grow=[[a('trees', -0.3), 0], [a('trees', 1.6), 1]], at=a('trees', -0.4)),
    ch('ollie', 300, GY, 300, [[0, 'sad'], [a('went cold'), 'thinking'], [a('trees'), 'amazed']], look=[0.7, -0.2]),
])

a = A('S32')
WARM_ON = a('wide', -0.3)
scene('S32', [
    GROUND(), DIM(o=0.25),
    ch('kiki', [[a('Kiki', -0.4), 1380], [a('Kiki', 1.2), 1720]], GY, 280, [[0, 'happy'], [a('wide'), 'happy'], [a('thin'), 'worried']],
       opacity=[[a('Kiki', -0.4), 0], [a('Kiki', 0.2), 1]], at=a('Kiki', -0.4), entrance='none', wear=CLIP),
    P('oak', 1380, GY, s=1.05),
    name_tag('Kiki: Tree Ring Scientist', 1600, 520, at=a('tree ring', 0.3), until=a('Every year')),
    P('rings', 700, 520, N=7, thin=[6], hot=6, r=280, at=a('Every year', -0.3), grow=[[a('Every year', -0.3), 0], [a('Every year', 0.6), 1]],
      n=[[0, 0], [a('Every year'), 0], [a('new ring', 0.8), 5], [a('wide', -0.2), 5], [a('wide', 0.6), 6], [a('thin', -0.2), 6], [a('thin', 0.6), 7]]),
    tx('1 Ring = 1 Year', 700, 140, 54, 'paper', at=a('new ring')),
    tx('Warm Year: Wide Ring', 700, 870, 42, 'tangerine', at=a('wide')),
    tx('Cold Year: Thin Ring', 700, 940, 42, 'aqua', at=a('thin')),
])

a = A('S33')
scene('S33', [
    GROUND(), DIM(o=0.25),
    P('rings', 700, 520, N=26, thin=[6, 19, 24], hot=19, r=280,
      n=[[0, 7], [a('year by year', -0.2), 7], [a('thousands', 1.2), 26]],
      scale=[[0, 1], [a('screaming', -0.2), 1], [a('screaming', 1.0), 1.25]]),
    tx('Thousands of Years, Ring by Ring', 700, 120, 50, 'paper', at=a('year by year'), until=a('screaming', -0.3)),
    tx('536: Barely Grew', 1360, 360, 52, 'red', at=a('barely grew')),
    tx('542: Another Hit', 1360, 450, 44, 'tangerine', at=a('542')),
    tx('Irish Oaks', 1360, 270, 38, 'paper', at=a('Oak trees')),
    ch('kiki', 1720, GY, 280, [[0, 'happy'], [a('screaming'), 'shocked'], [a('542'), 'worried']], wear=CLIP),
    cap('Irish oak records (Wikipedia summary of the literature)', at=a('Oak trees')),
])

a = A('S34')
scene('S34', [
    DIM(o=0.2),
    MAP(45, 46, 1.25, x=960, y=500, w=1500, h=760, until=a('People wrote', -0.1),
        pins=[dict(lon=-8, lat=53.4, label='Ireland', at=-1, c='aqua'),
              dict(lon=9, lat=46.5, label='Alps', at=a('Alps'), c='aqua', ly=-110),
              dict(lon=88, lat=50, label='Central Asia', at=a('Central Asia'), c='aqua')]),
    tx('Same Sudden Cold, From 536', 960, 120, 58, 'lemon', at=a('same sudden'), until=a('People wrote', -0.1)),
    BOARD([card('wit'), card('tree', at=a('own wood'), hot=a('own wood'), hotEnd=a("don't exaggerate", 1.0)), card('ice', dark=True),
           card('who', at=a('who did it'))], x=1060, y=500, scale=0.92, at=a('People wrote', -0.3)),
    tx("Trees Don't Exaggerate", 1060, 110, 60, 'lemon', at=a("don't exaggerate")),
    ch('kiki', 1760, GY + 40, 240, [[0, 'happy'], [a('own wood'), 'proud']], wear=CLIP, at=a('People wrote')),
    ch('ollie', 300, GY, 300, [[0, 'thinking'], [a('did it happen'), 'happy'], [a('who did it'), 'excited']], at=a("don't exaggerate", -0.3), wear=MAGNIFIER),
    cap('Büntgen et al. 2016 (Alps, Altai trees)', at=a('Alps')),
])

# ================================================================ 6. The Ice Remembers
a = A('S35')
scene('S35', [
    SNOW(), SUN(1650, 180, 80, dim=0),
    dict(t='clock', x=600, y=430, r=110, label='', rate=1.5, at=a('time machine', -0.3), until=a("made of ice", -0.2)),
    tx('A Time Machine', 600, 220, 56, 'paper', at=a('time machine'), until=a("made of ice", -0.2)),
    tx('Made of Ice', 960, 140, 70, 'aqua', at=a('made of ice')),
    dict(t='x011_drill', x=1050, y=GY, at=a('made of ice', -0.4), enter='rise'),
    ch('stella', 1400, GY, 300, [[0, 'happy'], [a('ice scientist'), 'proud']], at=a('Stella', 0.4), wear=[wear('woollyhat', 'head', dy=-10, scale=0.95)]),
    name_tag('Stella: Ice Scientist', 1400, 520, at=a('ice scientist')),
])

a = A('S36')
STELLA_HAT = [wear('woollyhat', 'head', dy=-10, scale=0.95)]
scene('S36', [
    SNOW(), SUN(1650, 180, 80, dim=0),
    dict(t='x011_drill', x=1050, y=GY, depth=[[a('Drill down', -0.2), 0], [a('Drill down', 1.2), 1], [a('frozen timeline', 0.5), 0]]),
    tx('Greenland and Antarctica', 540, 160, 50, 'paper', at=a('Greenland'), until=a('Each year')),
    P('layers', 520, 860, n=8, w=560, labels=True, k=[[a('snow falls', -0.3), 0.12], [a('buried', 0.6), 0.8], [a('squashed'), 1]],
      squash=[[a('squashed'), 0], [a('squashed', 1.4), 0.6]], at=a('snow falls', -0.3)),
    P('core', 880, 190, w=1180, h=80, ident='core', at=a('frozen timeline', -0.3)),
    tx('A Frozen Timeline', 880, 290, 46, 'aqua', at=a('frozen timeline', 0.4)),
    ch('stella', 1400, GY, 300, [[0, 'happy'], [a('squashed'), 'excited'], [a('Drill down'), 'proud']], wear=STELLA_HAT,
       pose=[[0, None], [a('Drill down', -0.2), 'point'], [a('Drill down', 1.6), None]]),
])

a = A('S37')
scene('S37', [
    SNOW(), SUN(1650, 180, 80, dim=0),
    P('core', 960, 420, w=1400, h=140, ident='core',
      bands=[dict(x=0.22, c='tangerine', at=a('dust'), icon='Dust'), dict(x=0.47, c='paper', at=a('pollution'), icon='Pollution'),
             dict(x=0.74, c='lemon', at=a('Sulfur'), glow=True, icon='Sulfur')]),
    tx('What Was in the Air', 960, 170, 56, 'paper', at=a('traps')),
    ch('stella', 1500, GY, 300, [[0, 'happy'], [a('very important'), 'excited'], [a('Sulfur'), 'amazed']], wear=STELLA_HAT),
])

a = A('S38')
scene('S38', [
    GROUND(), SUN(1700, 150, 70, dim=0),
    P('volcano', 760, GY, s=1.0, erupt=[[a('erupts', -0.2), 0], [a('erupts', 1.2), 1]], plume=[[0, 260], [a('high into'), 260], [a('far above', 0.8), 600]], at=0),
    dict(t='line', x=160, y=560, dx=1600, dy=0, color='paper', w=4, dashed=True, at=a('far above', -0.4), nokey=True),
    tx('Weather and Clouds', 1500, 600, 36, 'paper', at=a('far above', -0.2)),
    tx('Upper Atmosphere', 1500, 320, 40, 'aqua', at=a('far above', 0.4)),
    P('haze', 960, 230, w=1500, ident='haze', k=[[a('droplets', -0.6), 0], [a('droplets', 1.0), 1]], at=a('haze', -0.4)),
    tx('Tiny Droplets', 960, 360, 44, 'lemon', at=a('droplets')),
    ch('ollie', 1680, GY + 40, 240, [[0, 'neutral'], [a('erupts'), 'amazed'], [a('droplets'), 'thinking']], at=a('big volcano'), entrance='peek', look=[-0.6, -0.5]),
])

a = A('S39')
scene('S39', [
    GROUND(), SUN(1700, 150, 70, dim=[[0, 0], [a('pale', -0.3), 0], [a('pale', 1.0), 1]]),
    dict(t='rect', x=960, y=GY + 200, w=2400, h=400, fill='cobalt', opacity=[[0, 0], [a('cools', -0.3), 0], [a('cools', 1.2), 0.45]], at=0, nokey=True),
    P('volcano', 760, GY, s=1.0, erupt=1, plume=[[0, 600], [1, 420]]),
    dict(t='line', x=160, y=560, dx=1600, dy=0, color='paper', w=4, dashed=True, nokey=True),
    P('haze', 960, 230, w=1500, ident='haze', k=1, beams=[[0, 0], [a('bounces', -0.6), 0], [a('bounces', 0.2), 1]], bounce=[[a('bounces'), 0], [a('back into space'), 1]]),
    tx('Some Sunlight Bounces Back', 1380, 470, 46, 'lemon', at=a('bounces')),
    ch('ollie', 1680, GY + 40, 240, [[0, 'thinking'], [a('Less light'), 'confused'], [a('cools'), 'worried']]),
])

a = A('S40')
scene('S40', [
    P('haze', 960, 230, w=1500, ident='haze', k=1, beams=0, bounce=1, fall=[[a('fall out', -0.2), 0], [a('Some land', 0.6), 1]],
      opacity=[[0, 1], [a('fingerprint', -0.4), 1], [a('fingerprint', 0.6), 0]]),
    tx('After a Year or Two', 960, 120, 50, 'paper', at=a('After a year'), until=a('fingerprint', -0.3)),
    P('layers', 960, 980, n=6, w=1500, k=1, squash=0.4, at=a('After a year', 0.2)),
    dict(t='rect', x=960, y=[[0, 600], [a('Some land'), 600], [a('fingerprint', -0.3), 712]], w=1500, h=24, fill='lemon',
         opacity=[[0, 0], [a('Some land'), 0], [a('fingerprint', -0.3), 1]], at=a('Some land'), nokey=True),
    tx("A Chemical Fingerprint in That Year's Layer", 960, 120, 50, 'lemon', at=a('fingerprint')),
    tx('Ice Sheet', 260, 640, 40, 'paper', at=a('ice sheets')),
])

a = A('S41')
R41 = dict(y0=520, y1=545)
scene('S41', [
    RIB(520, 545, x=900, y=600, w=1400, marks=[dict(year=529, at=a('529'), label='Sulfur 529', c='lemon', k='drop'),
                                              dict(year=536, at=a('Close to 536'), label='Witnesses 536', c='flamingo', up=False)]),
    tx("Here's the Twist", 900, 140, 64, 'lemon', at=a('twist')),
    P('arrow', X_(529, 520, 545, 900, 1400) + 20, 760, L=X_(536, 520, 545, 900, 1400) - X_(529, 520, 545, 900, 1400) - 40, c='paper', dotted=True,
      k=[[a('Close to'), 0], [a('Close to', 0.8), 1]], at=a('Close to')),
    tx('Not a Match', 900, 380, 56, 'red', at=a('not a match')),
    ch('ollie', 1760, GY, 260, [[0, 'neutral'], [a('529'), 'thinking'], [a('not a match'), 'confused']], at=a('twist')),
])

a = A('S42')
scene('S42', [
    tx('2015: Checking the Ice Clock', 960, 120, 56, 'paper', at=0.01, until=a('burst of radiation', -0.4)),
    dict(t='burst', x=960, y=200, r=220, color='lemon', at=a('burst of radiation', -0.2)),
    tx('Year 774: A Burst From Space', 960, 120, 56, 'lemon', at=a('774')),
    P('rings', 640, 560, N=12, thin=[], hot=8, r=190, at=a('tree rings', -0.3), grow=[[a('tree rings', -0.3), 0], [a('tree rings', 0.4), 1]]),
    tx('Tree Rings', 640, 800, 40, 'paper', at=a('tree rings')),
    P('core', 1240, 560, w=560, h=100, ident='core', marks=[dict(x=0.5, at=a('in ice'), label='774', c='red')], at=a('in ice', -0.3)),
    tx('Ice', 1240, 700, 40, 'paper', at=a('in ice')),
    P('arrow', 860, 560, L=230, c='red', dotted=True, k=[[a('same time'), 0], [a('same time', 0.7), 1]], at=a('same time')),
    tx('Same Moment, Two Clocks', 960, 920, 46, 'aqua', at=a('same time', 0.3)),
    ch('stella', 300, GY, 290, [[0, 'happy'], [a('clever anchor'), 'excited'], [a('same time'), 'proud']], at=0.02, wear=STELLA_HAT),
    name_tag('Michael Sigl, ice scientist (team leader)', 470, 520, at=a('Michael Sigl', 0.3), until=a('clever anchor', 1.0)),
    ch('kiki', 1760, GY + 40, 240, [[0, 'happy'], [a('same time'), 'excited']], at=a('tree rings', -0.2), entrance='peek', wear=CLIP),
    cap('Sigl et al., Nature 2015', at=a('in 2015')),
])

a = A('S43')
scene('S43', [
    P('core', 960, 280, w=1100, h=100, ident='core', slide=[[0, 0], [a('drifted', -0.2), 0], [a('drifted', 1.4), -90], [1, -90]],
      marks=[dict(x=0.5, at=-1, label='774', c='red')], bands=[dict(x=0.32, c='lemon', at=-1, glow=True)]),
    tx('The Ice Clock Was a Few Years Off', 960, 120, 52, 'paper', at=a('drifted')),
    RIB(520, 545, x=900, y=700, w=1400, marks=[dict(year=536, at=-1, label='Witnesses 536', c='flamingo', up=False)],
        slide=[dict(**{'from': 529, 'to': 536}, at=a('sulfur layer moved', -0.2), secs=span('S43', a('sulfur layer moved'), a('landed right')), c='lemon', label='Sulfur', show=-1)]),
    STAMP('Match!', 1120, 470, a('fingerprint matched'), c='aqua', r=-6),
    ch('stella', 300, GY, 290, [[0, 'thinking'], [a('corrected it'), 'happy'], [a('landed right'), 'excited']], wear=STELLA_HAT),
    ch('kiki', 1760, GY + 40, 240, [[0, 'happy'], [a('landed right'), 'excited']], wear=CLIP),
])

a = A('S44')
scene('S44', [
    RIB(520, 545, x=900, y=330, w=1400, marks=[dict(year=536, at=-1, label='536', c='lemon', k='drop'),
                                               dict(year=540, at=a('around 540'), label='540', c='tangerine', k='volcano')]),
    tx('A Second Big Eruption', 900, 110, 56, 'tangerine', at=a('second big')),
    P('days', 900, 680, n=16, cols=8, sp=120, cool=[[a('coldest summers', -0.6), 0], [a('coldest summers', 1.6), 1]],
      volc=[[a('fifteen of', -0.2), 0], [a('came right after', 0.8), 15]], at=a('fifteen of', -0.8)),
    tx('16 Coldest Summers, 500 BC to AD 1000', 900, 520, 44, 'paper', at=a('fifteen of')),
    tx('15 Came Right After Big Eruptions', 900, 860, 48, 'lemon', at=a('came right after')),
    ch('stella', 1760, GY, 280, [[0, 'happy'], [a('second big'), 'amazed'], [a('fifteen'), 'excited']], wear=STELLA_HAT),
    cap('Sigl et al., Nature 2015', at=a('same study')),
])

a = A('S45')
scene('S45', [
    MAP(10, 47, 2.6, x=640, y=470, w=900, h=640, pins=[dict(lon=7.9, lat=45.9, label='Swiss Glacier', at=a('Swiss'), c='aqua')],
        until=a('So now', -0.1)),
    P('magnifier', 1360, 440, s=2.6, r=-20, at=a('tiny shards', -0.4), until=a('So now', -0.1)),
    P('shards', 1360, 430, sort=0, tint=0, at=a('tiny shards'), scale=0.4, until=a('So now', -0.1)),
    tx('Volcanic Glass From 536', 1360, 200, 48, 'paper', at=a('volcanic glass'), until=a('So now', -0.1)),
    BOARD([card('wit'), card('tree'), card('ice', at=a('So now', -0.2)), card('weap', at=a('volcanoes'), hot=a('volcanoes'), hotEnd=a('But which', 0.5)),
           card('who', at=-1)], q=[[0, 0], [a('which volcano'), 0], [a('which volcano', 0.6), 0.3]], x=1060, y=500, scale=0.92, at=a('So now', -0.3)),
    tx('The Weapon: Volcanoes', 1060, 110, 60, 'lemon', at=a('volcanoes')),
    ch('ollie', 300, GY, 300, [[0, 'thinking'], [a('volcanoes'), 'excited'], [a('which volcano'), 'thinking']], at=a('So now'), wear=MAGNIFIER),
    cap('Loveluck et al., Antiquity 2018', at=a('in 2018')),
])

# ================================================================ 7. The Suspects
LINE = lambda **k: dict(t='x011_lineup', x=960, y=880, w=1500, h=520, ident='lineup', enter='fade', **k)
SPOT = {1: 500, 2: 960, 3: 1420}
a = A('S46')
scene('S46', [
    LINE(at=0),
    tx('The Suspects', 960, 150, 72, 'lemon', at=0.05),
    ch('ollie', [[0, -150], [0.55, 760]], GY, 280, [[0, 'thinking'], [a('keeps changing'), 'confused']], wear=MAGNIFIER, entrance='none'),
])

a = A('S47')
scene('S47', [
    LINE(),
    P('volcano', [[a('Iceland', -0.8), -300], [a('Iceland', 0.6), SPOT[1]]], 870, s=0.55, erupt=0, ident='iceland', at=a('Iceland', -0.8)),
    tx('Suspect 1: Iceland (2018)', SPOT[1], 520, 40, 'lemon', at=a('Iceland', 0.4)),
    MAP(-5, 58, 2.3, x=1400, y=520, w=560, h=440, ident='inset', at=a('volcano in Iceland', -0.3), until=a('headlines', -0.4),
        pins=[dict(lon=-19, lat=64.9, label='Iceland', at=a('volcano in Iceland'), c='red')]),
    P('phone', 1400, 520, s='Iceland\nVolcano\nBlamed!', at=a('headlines', -0.2), scale=0.6),
    ch('ollie', 760, GY, 280, [[0, 'thinking'], [a('made sense'), 'happy'], [a('headlines'), 'thinking']], wear=MAGNIFIER),
    cap('Loveluck et al., Antiquity 2018', at=a('In 2018')),
])

a = A('S48')
scene('S48', [
    LINE(),
    P('volcano', [[0, SPOT[1]], [a('did not match', 1.0), SPOT[1]], [a('did not match', 2.8), -400]], 870, s=0.55, erupt=0, ident='iceland'),
    tx('Suspect 1: Iceland (2018)', SPOT[1], 520, 40, 'lemon', until=a('did not match', 1.0)),
    STAMP('Not a Match', SPOT[1], 640, a('did not match'), c='red'),
    P('phone', 1400, 520, s='Iceland\nVolcano\nBlamed!', scale=0.6, until=a('moved again', -0.3)),
    ch('ollie', [[0, 760], [a('moved again', -0.6), 760], [a('moved again', 1.6), -220]], GY, 280, 'thinking', wear=MAGNIFIER, entrance='none'),
    ch('tess', 1700, GY, 270, [[0, 'thinking'], [a('moved again'), 'confused'], [a('did not match'), 'proud']], at=a('moved again', -0.2)),
    HOLD(1730, 450, at=a('moved again', 0.2), until=a('In 2023')),
    ch('stella', 1400, GY, 280, [[0, 'happy'], [a('detailed chemical'), 'thinking'], [a('did not match'), 'amazed']], at=a('In 2023', 0.2), wear=STELLA_HAT),
    P('shards', 960, 250, sort=0, tint=[[a('chemical study'), 0], [a('chemical study', 1.5), 0.4]], at=a('volcanic glass', -0.3), scale=0.7, ident='shards'),
    cap('Plunkett et al., Quaternary Science Reviews 2023', at=a('In 2023')),
])

a = A('S49')
scene('S49', [
    P('shards', 960, 440, sort=[[a('three different', -0.3), 0], [a('chemical families', 0.5), 1]], tint=[[0, 0.4], [a('chemical families'), 1]],
      scale=1.0, ident='shards', until=a('closest matches', -0.2)),
    tx('At Least 3 Chemical Families', 960, 160, 56, 'lemon', at=a('three different'), until=a('closest matches', -0.2)),
    tx('So: At Least 3 Eruptions?', 900, 640, 50, 'paper', at=a('at least three eruptions'), until=a('closest matches', -0.2)),
    MAP(-135, 50, 1.6, x=900, y=500, w=1200, h=700, at=a('closest matches', -0.4),
        pins=[dict(lon=-158, lat=56.9, label='Alaska?', at=a('Alaska'), c='lemon', dashed=True),
              dict(lon=-119, lat=37.9, label='Eastern California?', at=a('eastern California'), c='lemon', dashed=True)]),
    badge(900, 140, a('not confirmed'), 'not confirmed'),
    ch('stella', 1400, GY, 280, [[0, 'thinking'], [a('Even stranger'), 'amazed'], [a('three eruptions'), 'excited'], [a('not confirmed'), 'thinking']], wear=STELLA_HAT,
       until=a('closest matches', -0.3)),
    ch('tess', 1700, GY, 270, [[0, 'confused'], [a('three different'), 'amazed'], [a('not confirmed'), 'thinking']]),
])

a = A('S50')
scene('S50', [
    LINE(),
    P('volcano', [[a('Ilopango', -0.9), -300], [a('Ilopango', 0.6), SPOT[2]], [a('dismissed', 0.8), SPOT[2]], [a('dismissed', 2.6), -500]], 870, s=0.55, erupt=0,
      ident='ilopango', at=a('Ilopango', -0.9)),
    tx('Suspect 2: Ilopango, El Salvador', SPOT[2], 520, 40, 'lemon', at=a('El Salvador'), until=a('dismissed', 0.8)),
    RIB(400, 560, x=960, y=200, w=1400, at=a('second blast', -0.4),
        marks=[dict(year=540, at=a('around 540'), label='Second Blast 540', c='tangerine', k='volcano')],
        slide=[dict(**{'from': 540, 'to': 431}, at=a('careful dating'), secs=span('S50', a('careful dating'), a('around the year 431')) + 0.6, c='red', label='Ilopango', show=a('careful dating', -0.3))]),
    tx('About a Century Too Early', 960, 315, 44, 'red', at=a('century too early')),
    STAMP('Case Dismissed', SPOT[2], 700, a('dismissed'), c='red'),
    ch('tess', 1700, GY, 270, [[0, 'thinking'], [a('careful dating'), 'thinking'], [a('dismissed'), 'proud']], pose=[[0, None], [a('dismissed', -0.3), 'point'], [a('dismissed', 1.5), None]]),
    cap('Dull et al. 2019; Smith et al. 2020 (date 431)', at=a('careful dating')),
])

a = A('S51')
scene('S51', [
    LINE(),
    dict(t='x011_comet', x=[[a('from space', -0.7), 2200], [a('from space', 0.9), SPOT[3]]], y=[[a('from space', -0.7), 120], [a('from space', 0.9), 700]], r=-25,
         at=a('from space', -0.7), enter='fade', scale=0.9),
    tx('Suspect 3: From Space?', SPOT[3], 520, 40, 'lemon', at=a('from space', 0.6)),
    P('balance', 960, 520, tip=[[0, 0], [a('much stronger', -0.2), 0], [a('much stronger', 1.4), -1]], at=a('fun idea', -0.4), scale=1.1),
    dict(t='x011_comet', x=1246, y=[[0, 640], [a('much stronger', -0.2), 640], [a('much stronger', 1.4), 561]], r=-15, scale=0.35, at=a('fun idea', -0.2), enter='fade', nokey=True),
    *[dict(t='x011_shards', x=674, y=[[0, 600], [a('much stronger', -0.2), 600], [a('much stronger', 1.4), 679]], scale=0.22, tint=1, sort=1,
           at=a('much stronger', -0.6), enter='fade', nokey=True)],
    tx('Ice + Glass + Trees', 674, 830, 38, 'paper', at=a('much stronger', -0.5)),
    tx('Comet', 1246, 830, 38, 'paper', at=a('fun idea')),
    tx('Volcanic Evidence Is Much Stronger', 960, 130, 56, 'lemon', at=a('much stronger')),
    ch('ollie', 260, GY, 270, [[0, 'thinking'], [a('fun idea'), 'happy'], [a('much stronger'), 'proud']], at=a('A few researchers'), wear=MAGNIFIER),
])

a = A('S52')
scene('S52', [
    DIM(o=0.15),
    MAP(30, 15, 0.42, x=960, y=470, w=1560, h=700, until=a('Still unknown', -0.4),
        tints=[dict(lat0=30, lat1=90, at=a('in the north'), c='aqua'), dict(lat0=-23, lat1=23, at=a('in the tropics'), c='tangerine')]),
    tx('536: Probably North, Maybe Several Eruptions', 960, 260, 46, 'paper', at=a('in the north'), until=a('Still unknown', -0.4)),
    tx('540: Probably Tropical', 960, 470, 46, 'paper', at=a('in the tropics'), until=a('Still unknown', -0.4)),
    tx('Volcanoes Did It', 960, 110, 64, 'lemon', at=a('confident'), until=a('Still unknown', -0.4)),
    BOARD([card('wit'), card('tree'), card('ice'), card('weap'), card('who', until=a('Still unknown')),
           dict(s='Unsolved', x=0, y=60, dark=True, at=a('Still unknown', 0.2), hot=a('Still unknown', 0.2), c='lemon')],
          x=1060, y=500, scale=0.92, at=a('Still unknown', -0.5)),
    tx('Science Is Still Working on It', 1060, 110, 56, 'lemon', at=a('still working')),
    ch('ollie', 300, GY, 300, [[0, 'thinking'], [a('Still unknown'), 'confused'], [a('best parts'), 'happy'], [a('still working'), 'excited']],
       at=a('Still unknown', -0.4), wear=MAGNIFIER),
])

# ================================================================ 8. The Second Punch
a = A('S53')
CURVE = [[530, 0], [535.8, 0], [536.4, -0.9], [539.8, -0.55], [540.4, -1.1], [546.8, -0.7], [547.4, -0.95], [556, -0.6], [560, -0.55]]
scene('S53', [
    tx('Just a Footnote?', 960, 200, 56, 'paper', at=a('footnote', -0.3), until=a('But the Earth')),
    RIB(530, 560, x=900, y=720, w=1400, at=a('But the Earth', -0.6),
        marks=[dict(year=536, at=a('But the Earth', -0.2), label='536', c='lemon', k='volcano'),
               dict(year=540, at=a('around 540'), label='540', c='tangerine', k='volcano'),
               dict(year=547, at=a('547'), label='547?', c='paper', k='volcano')],
        curve=dict(pts=CURVE, at=a('But the Earth'), secs=span('S53', a('But the Earth'), a('bounce back')), c='aqua')),
    badge(X_(547, 530, 560, 900, 1400), 520, a('possibly'), 'possibly'),
    tx('Temperature', 260, 560, 34, 'aqua', at=a('pushed temperatures')),
    tx('Knocked Down Again and Again', 900, 160, 56, 'lemon', at=a('pushed temperatures')),
    ch('ollie', 1760, GY, 260, [[0, 'thinking'], [a('second eruption'), 'worried'], [a('547'), 'shocked']], at=a('one bad year')),
])

a = A('S54')
CURVE2 = CURVE + [[600, -0.5], [640, -0.4], [660, -0.35], [680, -0.05]]
scene('S54', [
    RIB([[0, 530], [a('660', -0.4), 530], [a('660', 1.2), 520]], [[0, 560], [a('660', -0.4), 560], [a('660', 1.2), 690]], x=900, y=720, w=1400,
        marks=[dict(year=536, at=-1, label='536', c='lemon', k='volcano'), dict(year=540, at=-1, label='540', c='tangerine', k='volcano'),
               dict(year=547, at=-1, label='547?', c='paper', k='volcano', until=a('660', -0.4))],
        curve=dict(pts=CURVE2, at=-1, secs=0.1, c='aqua'),
        brackets=[dict(**{'from': 536, 'to': 551}, at=a('fifteen years'), label='About 15 Years', c='lemon'),
                  dict(**{'from': 536, 'to': 660}, at=a('Late Antique', -0.4), label='', c='aqua')]),
    tx('Late Antique Little Ice Age', 900, 140, 60, 'aqua', at=a('Late Antique')),
    tx('Oceans', 560, 280, 40, 'paper', at=a('the oceans')),
    tx('Sea Ice', 900, 280, 40, 'paper', at=a('sea ice')),
    tx('Quiet Sun', 1240, 280, 40, 'paper', at=a('quiet Sun')),
    badge(900, 380, a('not everyone'), 'debated'),
    ch('kiki', 1760, GY, 260, [[0, 'thinking'], [a('660'), 'amazed'], [a('not everyone'), 'thinking']], at=a('Some researchers')),
    cap('Büntgen et al., Nature Geoscience 2016', at=a('Some researchers')),
])

a = A('S55')
KID_H = [[0, 190], [a('childhood', -0.3), 190], [a('hungrier', 1.0), 250]]
scene('S55', [
    GROUND(), DIM(o=[[0, 0.35], [a('things got worse', -0.3), 0.35], [a('things got worse', 1.0), 0.6]]),
    SUN(1600, 200, 85, dim=1),
    ch('kiki', [[max(0, a('imagine', -1.8)), -120], [a('imagine', 0.2), 860]], GY, KID_H, [[0, 'neutral'], [a('colder'), 'worried'], [a('worse'), 'scared']],
       at=max(0, a('imagine', -1.8)), ident='kidkiki',
       wear=[wear('woollyhat', 'head', dy=-10, scale=0.95)]),
    ch('bo', [[a('a kid', -1.8), 2050], [a('a kid', 0.2), 1080]], GY, KID_H, [[0, 'neutral'], [a('hungrier'), 'sad'], [a('worse'), 'scared']], at=a('a kid', -1.8), wear=[wear('woollyhat', 'head', dy=-10, scale=0.95)]),
    tx('A Whole Childhood of Cold', 960, 150, 56, 'paper', at=a('childhood')),
])

# ================================================================ 9. Then Came the Plague
a = A('S56')
scene('S56', [
    DIM(o=0.2),
    MAP(31, 36, 3.0, x=960, y=540, w=1500, h=820,
        pins=[dict(lon=32.6, lat=31.0, label='Pelusium, Egypt', at=a('Pelusium', -0.2), c='red', ly=40),
              dict(lon=28.97, lat=41.0, label='Constantinople', at=a('Constantinople', -0.2), c='grape', ly=-110)],
        dots=[dict(lon=32.6, lat=31.0, at=a('deadly disease'))],
        ships=[dict(**{'from': [32.4, 31.7], 'to': [27.6, 35.6]}, at=a('next spring', -0.3), secs=2.4),
               dict(**{'from': [27.6, 35.6], 'to': [28.9, 40.8]}, at=a('next spring', 1.9), secs=2.2)]),
    tx('Around 541', 960, 110, 64, 'lemon', at=0.02),
    tx('One of the Biggest Cities in the World', 960, 960, 42, 'paper', at=a('biggest cities')),
])

a = A('S57')
scene('S57', [
    DIM(o=0.3), GROUND(),
    ch('reggie', 380, GY, 330, [[0, 'neutral'], [a('fever'), 'worried'], [a('ten thousand'), 'sad'], [a('exaggerated'), 'thinking']], wear=SASH + SCROLLW, at=a('Reggie')),
    name_tag('Procopius, there in 542', 420, 520, at=a('Procopius', 0.2)),
    P('thermo', 860, 640, h=260, v=[[a('fever', -0.2), 0.4], [a('fever', 0.8), 0.95]], at=a('fever', -0.3), scale=0.7),
    tx('Fever', 860, 330, 40, 'paper', at=a('fever')),
    P('gate', 1240, GY, at=a('running out', -0.2)),
    counter(0, 10000, x=1450, y=280, suffix='+ a Day', size=90, at=a('ten thousand', -0.1), secs=1.8, color='paper'),
    badge(1450, 380, a('his estimate'), 'his estimate'),
    cap('Procopius, Wars II.22-23', at=a('describes')),
])

a = A('S58')
scene('S58', [
    DIM(o=0.15),
    P('dna', 420, 480, h=420, at=0.01),
    tx('DNA', 420, 200, 50, 'aqua', at=a('DNA')),
    P('germ', 830, 440, s=1.1, at=a('plague germ', -0.3)),
    tx('Yersinia pestis', 830, 620, 46, 'lemon', at=a('Yersinia')),
    MAP(4, 46.5, 3.0, x=1300, y=540, w=560, h=560, ident='inset', at=a('in skeletons', -0.3),
        pins=[dict(lon=0.1, lat=52.1, label='Britain', at=a('Britain'), c='red'), dict(lon=-3.7, lat=40.4, label='Spain', at=a('to Spain'), c='red'),
              dict(lon=11, lat=49, label='Germany', at=a('Germany'), c='red')]),
    ch('stella', 1740, GY, 280, [[0, 'happy'], [a('genes'), 'excited'], [a('Germany'), 'proud']], at=a('thanks to DNA'), wear=GOGGLES),
    cap('Keller et al., PNAS 2019', at=a('Scientists have')),
])

a = A('S59')
scene('S59', [
    DIM(o=0.15),
    P('germ', 830, 440, s=1.1),
    tx('Yersinia pestis', 830, 620, 46, 'lemon'),
    P('arrow', 990, 420, L=230, c='paper', k=[[a('Black Death', -0.4), 0], [a('Black Death', 0.3), 1]], at=a('Black Death', -0.4)),
    tx('Later: the Black Death,\n1300s', 1500, 420, 46, 'paper', at=a('Black Death')),
    RIB(520, 780, x=900, y=820, w=1400, at=a('first recorded', -0.4),
        waves=dict(**{'from': 541, 'to': 750}, at=a('in waves'), n=9),
        marks=[dict(year=541, at=a('first recorded'), label='541', c='red'), dict(year=750, at=a('750'), label='~750', c='red')],
        brackets=[dict(**{'from': 541, 'to': 750}, at=a('two hundred years'), label='About 200 Years', c='red')]),
    ch('ollie', 1760, GY, 260, [[0, 'worried'], [a('waves'), 'shocked']], at=a('first recorded')),
])

a = A('S60')
CARDF = lambda s, x, at: [dict(t='rect', x=x, y=400, w=320, h=150, rx=16, fill='paper', at=at, enter='fade'), tx(s, x, 400, 56, 'ink', at=at)]
scene('S60', [
    DIM(o=0.15),
    *CARDF('Cold', 560, a('the cold cause')), *CARDF('Plague', 1200, a('the plague')),
    P('arrow', 735, 400, L=290, c='lemon', dotted=True, k=[[a('may have helped', -0.3), 0], [a('may have helped', 0.6), 1]], at=a('may have helped', -0.3)),
    tx('?', 880, 300, 80, 'lemon', at=a('cause the plague', 0.3)),
    P('jar', 880, 740, s=0.6, level=0.04, lid=1, at=a('hunger', -0.4)),
    tx('Hunger Makes People Weaker', 880, 880, 40, 'paper', at=a('weaker', -0.4)),
    STAMP('Not Proven', 880, 570, a('proven'), c='red'),
    ch('tess', 1650, GY, 280, [[0, 'thinking'], [a('slow down'), 'confused'], [a('may have helped'), 'thinking'], [a('nobody has'), 'proud']], at=a('slow down', -0.3)),
    HOLD(1680, 440, s='Slow Down!', at=a('slow down', 0.1), until=a('Some researchers', 0.5)),
])

a = A('S61')
scene('S61', [
    DIM(o=0.15),
    P('toll', 960, 420, a=[[a('Older books', -0.3), 0], [a('third to half', 0.8), 1]], b=[[a('2019 study'), 0], [a('much less', 0.8), 1]], at=a('Older books', -0.3)),
    tx('How Many Died?', 960, 140, 64, 'lemon', at=0.02),
    *[tx(s, 360 + i * 300, 700, 40, 'aqua', at=a(w)) for i, (s, w) in enumerate([('Pollen', 'pollen'), ('Coins', 'coins'), ('Graves', 'graves'), ('Old Documents', 'old documents')])],
    badge(960, 820, a('still arguing'), 'debated'),
    ch('kiki', 1720, GY, 270, [[0, 'thinking'], [a('much less'), 'amazed'], [a('arguing'), 'thinking']], at=a('Older books'), wear=CLIP),
    cap('Mordechai, Eisenberg et al., PNAS 2019', at=a('2019 study')),
])

# ================================================================ 10. Ripples Across the World
BLOBS = lambda at=-1, hot=None: [
    dict(lon=30, lat=39, rx=11, ry=5, at=at, c='grape', hot=(hot or {}).get('rome')),
    dict(lon=50, lat=33, rx=9, ry=6, at=at, c='tangerine', hot=(hot or {}).get('persia')),
    dict(lon=70, lat=47, rx=14, ry=5, at=at, c='lemon', hot=(hot or {}).get('steppe')),
    dict(lon=108, lat=32, rx=11, ry=8, at=at, c='aqua', hot=(hot or {}).get('china')),
]
def clean(d): return {k: v for k, v in d.items() if v is not None}
a = A('S62')
scene('S62', [
    DIM(o=0.15),
    MAP(65, 38, 0.95, x=860, y=540, w=1400, h=800, blobs=[clean(b) for b in BLOBS(at=0)],
        shake=[[0, 0], [a('shake', -0.1), 0], [a('shake', 0.3), 1], [a('shake', 1.6), 0]]),
    tx('Big Disasters Can Shake Societies', 860, 110, 56, 'lemon', at=a('shake')),
    P('arrow', 860, 230, L=150, c='paper', rot=90, k=[[a('one extra', -0.2), 0], [a('one extra', 0.6), 1]], at=a('one extra', -0.2)),
    tx('One Extra Pressure, Among Many', 860, 980, 46, 'paper', at=a('one extra')),
    cap('Büntgen et al., Nature Geoscience 2016', at=a('The scientists')),
])

a = A('S63')
HOT = dict(rome=a('Eastern Roman'), persia=a('Sasanian'), steppe=a('Asian steppe'), china=a('China'))
scene('S63', [
    DIM(o=0.15),
    MAP(65, 38, 0.95, x=860, y=540, w=1400, h=800, blobs=[clean(b) for b in BLOBS(hot=HOT)] + [dict(lon=45, lat=23, rx=8, ry=6, at=a('Arabia', -0.2), c='flamingo')],
        pins=[dict(lon=28.97, lat=41.0, label='Eastern Roman Empire', at=a('Eastern Roman'), c='grape', ly=-110),
              dict(lon=44.6, lat=33.1, label='Sasanian Empire', at=a('Sasanian'), c='tangerine'),
              dict(lon=70, lat=47, label='Asian Steppe', at=a('Asian steppe'), c='lemon', ly=-110),
              dict(lon=45, lat=24, label='Arabia', at=a('Arabia'), c='flamingo'),
              dict(lon=109, lat=34.3, label='China', at=a('China'), c='aqua')]),
    badge(860, 120, a('Possible links'), 'possible links, not proven'),
    ch('kiki', 1720, GY, 270, [[0, 'thinking'], [a('Their list'), 'happy'], [a('Possible links'), 'thinking']], at=a('Their list', -0.3),
       pose=[[0, None], [a('Eastern Roman'), 'point'], [a('China', 1.0), None]]),
])

a = A('S64')
scene('S64', [
    DIM(o=0.15),
    MAP(65, 38, 0.95, x=860, y=540, w=1400, h=800, blobs=[dict(clean(b), hot=-1, hotEnd=0) for b in BLOBS()] + [dict(lon=45, lat=23, rx=8, ry=6, at=-1, c='flamingo')],
        pins=[dict(lon=28.97, lat=41.0, label='Eastern Roman Empire', at=-1, until=0, c='grape', ly=-110),
              dict(lon=44.6, lat=33.1, label='Sasanian Empire', at=-1, until=0, c='tangerine'),
              dict(lon=70, lat=47, label='Asian Steppe', at=-1, until=0, c='lemon', ly=-110),
              dict(lon=45, lat=24, label='Arabia', at=-1, until=0, c='flamingo'),
              dict(lon=109, lat=34.3, label='China', at=-1, until=0, c='aqua')]),
    HOLD(560, 220, s='Not Only the Weather', tail=1, at=a('warn us', -0.2)),
    *[tx(s, 300 + i * 280, 960, 40, c, at=a('lots of reasons', 0.25 * i)) for i, (s, c) in
      enumerate([('Money', 'lemon'), ('War', 'red'), ('Politics', 'grape'), ('Disease', 'aqua'), ('Weather', 'paper')])],
    ch('tess', 1700, GY, 280, [[0, 'thinking'], [a('other causes'), 'proud']], at=a('Other scientists')),
])

a = A('S65')
scene('S65', [
    DIM(o=[[0, 0.15], [a('Scandinavia'), 0.15], [a('abandoned', 0.5), 0.35]]),
    MAP([[0, 65], [a('Scandinavia', -0.4), 65], [a('Scandinavia', 1.2), 15]], [[0, 38], [a('Scandinavia', -0.4), 38], [a('Scandinavia', 1.2), 61]],
        [[0, 0.95], [a('Scandinavia', -0.4), 0.95], [a('Scandinavia', 1.2), 3.0]], x=860, y=540, w=1400, h=800,
        blobs=[clean(b) for b in BLOBS()] + [dict(lon=45, lat=23, rx=8, ry=6, at=-1, c='flamingo')],
        pins=[dict(lon=15, lat=60, label='Scandinavia', at=a('Scandinavia', 0.6), c='aqua')], until=a('abandoned', -0.2)),
    SNOW(at=a('abandoned', -0.4)),
    P('hut', 640, GY, s=1.3, smoke=0, at=a('abandoned', -0.2)),
    tx('Abandoned Farms', 640, 380, 48, 'paper', at=a('abandoned')),
    P('steps', 800, GY + 50, k=[[a('on the move', -0.2), 0], [a('on the move', 1.6), 1]], at=a('on the move', -0.3)),
    ch('ollie', 1600, GY, 290, [[0, 'worried'], [a('on the move'), 'sad']], at=a('abandoned', 0.3), look=[-0.6, 0]),
    cap('Gräslund & Price, Antiquity 2012', at=a('archaeologists')),
])

a = A('S66')
scene('S66', [
    DIM(o=0.35), SNOW(),
    P('story', 960, 440, open=[[a('Norse myths', -0.2), 0], [a('Fimbulwinter', 0.2), 1]], on=[[a('three winters', -0.2), 0], [a('three winters', 1.8), 3]], at=a('Norse myths', -0.3)),
    tx('Fimbulwinter', 960, 130, 76, 'aqua', at=a('Fimbulwinter')),
    tx('No Summer in Between', 960, 760, 44, 'paper', at=a('no summer')),
    badge(960, 830, a('only an idea'), 'only an idea'),
    ch('reggie', 260, GY, 320, [[0, 'happy'], [a('Fimbulwinter'), 'excited'], [a('end of the world'), 'scared'], [a('only an idea'), 'happy']], at=a('Some even'),
       wear=[wear('book', 'body', dx=-80, dy=30, scale=1)]),
    ch('ollie', 1700, GY, 290, [[0, 'sad'], [a('three winters'), 'scared'], [a('spooky one'), 'happy']]),
    cap('Gräslund & Price, Antiquity 2012', at=a('Norse')),
])

a = A('S67')
scene('S67', [
    DIM(o=[[0, 0.25], [a('busier', -0.3), 0.25], [a('busier', 1.6), 0.08]]), GROUND(),
    P('core', 960, 220, w=1300, h=90, ident='core', at=a('Alpine ice', -0.3),
      marks=[dict(x=0.72, at=a('around 640'), label='Lead Rises ~640', c='paper')], bands=[dict(x=0.72, c='paper', at=a('lead pollution'), glow=True)]),
    tx('A Century Later', 960, 90, 46, 'lemon', at=a('a century later', -0.2)),
    P('furnace', 520, GY, k=[[a('silver ore', -0.2), 0], [a('is melted', 1.2), 1]], at=a('Lead comes out', -0.3)),
    tx('Silver Ore Melted: Lead Puff', 520, 560, 38, 'paper', at=a('is melted')),
    P('coin', 1000, 640, flip=[[a('gold to', -0.1), 0], [a('to silver', 0.4), 1]], mult=[[a('busier', -0.2), 1], [a('busier', 1.4), 7]], at=a('coins in', -0.3)),
    tx('Gold to Silver Coins', 1000, 480, 44, 'lemon', at=a('gold to')),
    P('stall', 1400, GY, at=a('busier', -0.2)),
    tx('A Busier Economy', 1400, 560, 48, 'aqua', at=a('busier')),
    ch('stella', 1750, GY, 280, [[0, 'happy'], [a('640'), 'excited'], [a('busier'), 'proud']], at=a('Alpine ice'), wear=GOGGLES),
    cap('Loveluck et al., Antiquity 2018', at=a('lead pollution')),
])

# ================================================================ 11. Could It Happen Again?
a = A('S68')
scene('S68', [
    dict(t='globe', x=860, y=520, r=260, at=0),
    P('satellite', [[0, 1180], [1, 1240]], [[0, 300], [1, 260]], at=0.05, scale=0.8),
    tx('Could This Happen Today?', 860, 120, 64, 'lemon', at=a('today', -0.4)),
    ch('ollie', 1650, GY, 290, [[0, 'thinking'], [a('Giant eruptions'), 'worried']], at=a('could this')),
])

a = A('S69')
scene('S69', [
    GROUND(),
    P('volcano', 760, GY - 30, s=0.9, island=True, erupt=[[a('erupted', -0.4), 0], [a('erupted', 1.0), 1]], plume=420, at=0),
    tx('Mount Tambora, Indonesia, 1815', 860, 120, 58, 'lemon', at=a('Mount Tambora')),
    counter(0, 70000, x=1350, y=420, suffix='+ Died Nearby', size=72, at=a('seventy thousand', -0.2), secs=1.6, color='paper'),
    ch('ollie', 1650, GY, 290, [[0, 'worried'], [a('seventy thousand'), 'sad']]),
    cap('USGS Hawaiian Volcano Observatory, Volcano Watch', at=a('In 1815')),
])

a = A('S70')
scene('S70', [
    GROUND(),
    dict(t='flip', x=520, y=320, s=220, pages=[[0, '1815'], [a('1816', -0.2), '1816']], color='grape', at=0),
    tx('The Year Without a Summer', 960, 120, 62, 'lemon', at=a('year without')),
    P('barn', 620, GY, frost=[[a('frosts', -0.2), 0], [a('frosts', 1.4), 1]], at=a('New England', -0.4)),
    tx('New England: Summer Frosts', 620, 960, 40, 'paper', at=a('New England')),
    MAP(-8, 53.4, 5.0, x=1380, y=480, w=640, h=520, ident='inset', at=a('Ireland', -0.4),
        pins=[dict(lon=-8, lat=53.4, label='Ireland', at=a('Ireland'), c='red')]),
    tx('Famine and Disease:\n40,000+ Died', 1380, 860, 44, 'paper', at=a('forty thousand')),
])

a = A('S71')
scene('S71', [
    P('die', 860, 520, roll=[[a('one in six', -1.4), 0], [a('one in six', 0.5), 1]], at=a('one in six', -1.4), scale=1.4),
    tx('About 1 in 6 Chance', 860, 180, 66, 'lemon', at=a('one in six')),
    tx('of a Tambora-Size Eruption in the Next 100 Years', 860, 820, 42, 'paper', at=a('next hundred', -0.3)),
    badge(860, 270, a('estimate', 0.2), 'estimate'),
    ch('tess', 1650, GY, 280, [[0, 'thinking'], [a('one in six'), 'shocked']], at=a('Scientists who')),
    cap('Cassidy & Mani, Nature 2022', at=a('Scientists who')),
])

a = A('S72')
scene('S72', [
    dict(t='line', x=960, y=200, dx=0, dy=620, color='paper', w=4, at=0, nokey=True, until=a('The bad news', -0.2)),
    tx('536', 480, 180, 64, 'paper', at=a('much better', -0.2), until=a('The bad news', -0.2)),
    tx('Today', 1440, 180, 64, 'aqua', at=a('much better', 0.2), until=a('The bad news', -0.2)),
    P('scroll', 480, 470, w=360, h=220, open=1, at=a('people of 536'), until=a('The bad news', -0.2)),
    P('jar', 480, 760, s=0.6, level=0.2, lid=0, at=a('people of 536', 0.4), until=a('The bad news', -0.2)),
    P('thermo', 1180, 600, h=280, v=0.6, scale=0.8, at=a('understand volcanic'), until=a('The bad news', -0.2)),
    P('satellite', 1440, 420, at=a('measure it'), until=a('The bad news', -0.2)),
    P('cargo', 1440, 720, scale=0.9, at=a('move food'), until=a('The bad news', -0.2)),
    tx('Good News', 960, 100, 50, 'lemon', at=a('good news'), until=a('The bad news', -0.2)),
    tx('The Bad News', 960, 100, 50, 'red', at=a('The bad news')),
    dict(t='rect', x=860, y=480, w=1300, h=360, rx=36, fill='grid', stroke='paper', sw=4, at=a('woefully', -0.6), enter='fade'),
    tx('"Woefully Underprepared"', 860, 450, 84, 'lemon', at=a('woefully')),
    tx('For a Really Big Eruption', 860, 560, 46, 'paper', at=a('really big')),
    ch('stella', 1740, GY, 280, [[0, 'happy'], [a('bad news'), 'worried']], at=a('We understand'), wear=GOGGLES),
    cap('Cassidy & Mani, Nature 2022', at=a('same scientists')),
])

a = A('S73')
scene('S73', [
    dict(t='rect', x=1000, y=480, w=520, h=360, rx=30, fill='paper', at=0, enter='fade'),
    tx('536', 1000, 480, 140, 'ink', at=0),
    dict(t='warn', x=1200, y=350, s=150, at=a('warning label', -0.2), enter='fade'),
    tx('A Warning Label From the Past', 1000, 150, 60, 'lemon', at=a('warning label')),
    ch('ollie', 400, GY, 300, [[0, 'thinking'], [a('warning label'), 'proud']], at=a("isn't just"), wear=MAGNIFIER),
])

# ================================================================ 12. The Case So Far
ALL = lambda **hot: [card('wit', hot=hot.get('wit')), card('tree', hot=hot.get('tree')), card('ice', hot=hot.get('ice')),
                     card('weap', hot=hot.get('weap')), dict(s='Unsolved', x=0, y=60, dark=True, at=-1, hot=hot.get('who')),
                     card('plague', hot=hot.get('plague'))]
def cleancards(cs): return [{k: v for k, v in c.items() if v is not None} for c in cs]
a = A('S74')
scene('S74', [
    DIM(o=0.15),
    BOARD(cleancards(ALL(wit=a('Witnesses'), tree=a('Trees'), ice=a('The ice'), weap=a('volcanic glass'), plague=a('plague'))), x=1000, y=450, scale=0.85, at=0),
    tx('The Case File', 1000, 80, 60, 'lemon', at=0.02),
    ch('ollie', [[0, 300], [a('Trees', -0.2), 300], [a('plague', 0.5), 1720]], GY, 250, [[0, 'thinking'], [a('Trees'), 'happy'], [a('plague'), 'worried']],
       wear=MAGNIFIER, at=0.02),
])

a = A('S75')
scene('S75', [
    DIM(o=0.15),
    BOARD([dict(c, hot=-1, hotEnd=0) if 'hot' not in c else c for c in cleancards(ALL(who=a('culprit')))], x=1000, y=450, scale=0.85),
    *[dict(t='x011_volcano', x=860 + i * 140, y=560, s=0.18, erupt=0, at=a('several volcanoes', 0.25 * i), enter='fade', opacity=0.55, nokey=True) for i in range(3)],
    tx('The Case Is Still Open', 1000, 80, 60, 'lemon', at=a('still open')),
    ch('ollie', 1720, GY, 250, [[0, 'thinking'], [a('several volcanoes'), 'confused'], [a('still open'), 'happy']], wear=MAGNIFIER)
])

# ================================================================ 13. Outro
ROW = [('ollie', 260, 'jar'), ('kiki', 560, 'woollyhat'), ('bo', 860, 'map'), ('stella', 1160, 'scroll'), ('reggie', 1460, 'candle'), ('tess', 1720, 'notebook')]
HOLDS = {'jar': wear('jar', 'body', dx=-90, dy=20, scale=0.8), 'woollyhat': wear('woollyhat', 'head', dy=-10, scale=0.95), 'map': wear('map', 'body', dx=-90, dy=20, scale=0.9),
         'scroll': wear('scroll', 'body', dx=-88, dy=20, scale=1), 'candle': wear('candle', 'body', dx=-85, dy=10, scale=0.9), 'notebook': wear('notebook', 'body', dx=-85, dy=20, scale=0.9)}
HTS = {'ollie': 250, 'kiki': 250, 'bo': 260, 'stella': 270, 'reggie': 300, 'tess': 250}
a = A('S76')
scene('S76', [
    GROUND(), DIM(), SUN(960, 190, 80, dim=1),
    *[ch(w, x, GY, HTS[w], [[0, 'thinking'], [a('what would you do', 0.3 + 0.15 * i), 'happy']], at=a('If you lived', 0.8 * i) if i else 0.02, wear=[HOLDS[k]])
      for i, (w, x, k) in enumerate(ROW)],
    tx('What Would You Do First?', 960, 380, 60, 'lemon', at=a('what would you do')),
    HOLD(960, 520, s='Tell Us in the Comments!', tail=0, at=a('comments', -0.2)),
])

a = A('S77')
scene('S77', [
    GROUND(), DIM(o=[[0, 0.35], [a('Next time'), 0.35], [a('salty', 1.6), 0]]), SUN(960, 190, 80, dim=[[0, 1], [a('Next time'), 1], [a('salty', 1.6), 0]]),
    *[ch(w, x, GY, HTS[w], [[0, 'happy'], [a('keep asking'), 'excited']], wear=[HOLDS[k]],
         pose=[[0, None], [a('keep asking', 0.1 * i), 'wave']]) for i, (w, x, k) in enumerate(ROW)],
    dict(t='rect', x=960, y=420, w=760, h=220, rx=30, fill='aqua', at=a('salty', -0.4), until=a('Subscribe', -0.2), enter='fade'),
    tx('Next: Why Is the Dead Sea Shrinking?', 960, 420, 44, 'ink', at=a('salty', -0.2), until=a('Subscribe', -0.2)),
    tx('Subscribe', 960, 420, 84, 'lemon', at=a('Subscribe')),
    tx('Keep Asking the Big Questions', 960, 540, 50, 'paper', at=a('keep asking')),
])


# ---------------------------------------------------------------- smooth hand-over of carried props
# The engine keeps a prop that stays in the same place across a scene change, but a setting that
# differs between the two scenes (the dim veil's strength, a map's zoom, a jar's level...) would
# jump on the first frame. Here every such number eases from the old value to the new one instead.
RAMP_KEYS = ['o', 'dim', 'v', 'level', 'z', 'cx', 'cy', 'r', 'scale', 'opacity', 'puff', 'smoke', 'ripe', 'frost', 'fail', 'cool', 'lid', 'grow',
             'n', 'tip', 'sort', 'tint', 'squash', 'depth', 'erupt', 'plume', 'fall', 'beams', 'bounce', 'slide', 'shake', 'open', 'y0', 'y1', 'volc', 'drop', 'q']
def _first(v): return v[0][1] if isinstance(v, list) and v and isinstance(v[0], list) else v
def _last(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) else v
def _sig(e, end):
    pick = _last if end else _first
    lab = e.get('who') or (e.get('k') if isinstance(e.get('k'), str) else '') or (e.get('s') if isinstance(e.get('s'), str) else '')
    return (e.get('t'), e.get('ident') or lab, round(pick(e.get('x', 960)) or 0), round(pick(e.get('y', 540)) or 0))
def smooth_carry():
    order = {p['scene']: i for i, p in enumerate(SK.TIMING['paragraphs'])}
    seq = sorted(SK.S, key=lambda sc: order[sc['id']])
    n = 0
    for prev, cur in zip(seq, seq[1:]):
        if SK.WIN[cur['id']]['first']: continue
        live = [e for e in prev['els'] if (e.get('until') if isinstance(e.get('until'), (int, float)) else 1) >= 1]
        ramp = min(0.3, 1.0 / secs(cur['id']))
        for e in cur['els']:
            at = e.get('at', 0)
            if (at[0][0] if isinstance(at, list) else at) > 0.01: continue
            m = next((p for p in live if _sig(p, True) == _sig(e, False)), None)
            keys, r = RAMP_KEYS, ramp
            if not m and str(e.get('t', '')).startswith('x011_'):
                # same prop gliding to a new spot: the engine eases x/y, we ease its own size settings
                m = next((p for p in live if _sig(p, True)[:2] == _sig(e, False)[:2]), None)
                keys, r = RAMP_KEYS + ['w', 'h', 's'], min(0.45, 0.9 / secs(cur['id']))
            if not m: continue
            ramp_ = ramp
            ramp = r
            for k in keys:
                if k == 'k' or k not in m and k not in e: continue
                a, b = _last(m.get(k)), _first(e.get(k))
                if not isinstance(a, (int, float)) or not isinstance(b, (int, float)) or isinstance(a, bool) or abs(a - b) < 1e-6: continue
                rest = [kv for kv in e[k] if kv[0] > ramp] if isinstance(e.get(k), list) and isinstance(e[k][0], list) else []
                e[k] = [[0, a], [round(ramp, 4), b]] + rest
                n += 1
            ramp = ramp_
    print('smoothed', n, 'carried settings')


def _is_kf(v):
    return isinstance(v, list) and len(v) >= 1 and all(isinstance(q, list) and len(q) == 2 and isinstance(q[0], (int, float)) and not isinstance(q[0], bool) for q in v)
def sanitize(node, path=''):
    """Keyframe times must rise strictly inside 0..1 (Remotion's interpolate refuses anything else)."""
    fixed = 0
    if isinstance(node, dict):
        for k, v in list(node.items()):
            if k in ('pages', 'pts') or not _is_kf(v):
                fixed += sanitize(v, path + '.' + k); continue
            out = []
            for t, val in sorted(([min(1.0, max(0.0, round(t, 4))), val] for t, val in v), key=lambda q: q[0]):
                if out and t <= out[-1][0]:
                    if out[-1][0] >= 1.0: out[-1] = [out[-1][0], val]; fixed += 1; continue
                    t = round(out[-1][0] + 0.0005, 4); fixed += 1
                out.append([t, val])
            node[k] = out
    elif isinstance(node, list):
        for q in node: fixed += sanitize(q, path)
    return fixed

HATLESS = {'strawhat', 'woollyhat', 'toga', 'sash', 'goggles'}
def hats():
    """The cast's own woolly hat comes off when a costume (period clothes, another hat, goggles) is worn."""
    for sc in SK.S:
        for e in sc['els']:
            if e.get('t') == 'char' and any(w.get('k') in HATLESS for w in e.get('wear', [])):
                e['hat'] = False

hats()
smooth_carry()
print('fixed', sanitize(SK.S), 'keyframe times')
finish()
