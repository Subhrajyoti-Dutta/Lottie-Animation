"""Writes scenes.json for video 006 (why your brain deletes most of your life). Times are fractions of each scene.

Run: python3 videos/006-brain-deletes-your-life/make_scenes.py
Every action is timed to the narrator's word with a('phrase'): the moment that phrase is spoken (from
narration/timing.json, so a re-recorded narration re-times everything automatically).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
import scenekit as sk
from channel import end_screen, finish_checked
init(__file__)
sk.KEEP.update({'AI': 'AI', 'MIT': 'MIT', 'A.J.': 'A.J.'})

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
OUT = dict(floor=False)     # every place here brings its own ground
G = 960                      # where the cast stands
OFF_L, OFF_R = -220, 2140
PLACES = ('home', 'study', 'lab', 'ward', 'nursery', 'mind', 'beach', 'park', 'flat', 'cinema', 'mall')


def X(name, x, y, **k): return dict(t='x006_' + name, x=x, y=y, enter=k.pop('enter', 'fade'), **k)
def place(name, *items, **k):
    """A full-frame place; items: the furniture to draw (none given = the place's usual furniture)."""
    if items: k['items'] = [i for i in items if i != '-']
    return X(name, 960, 540, ident='place-' + name, enter='iris', **k)
def card(x, y, ic='tuesday', s=100, **k): return X('card', x, y, icon=ic, s=s, **k)
def small(s, x, y, at=0, size=42, color='paper', **k): return tx(s, x, y, size, color, at=at, **k)
def head(s, at=0, color='lemon', size=68, y=120, **k): return tx(s, k.pop('x', 960), y, size, color, at=at, **k)
def ramp(p, q, v0=0, v1=1): return [[p, v0], [q, v1]]
def quote(s, x, y, at, size=50, **k): return dict(t='text', s='"' + s + '"', x=x, y=y, size=size, color='lemon', at=at, **k)
def sn(*q): return [list(x) for x in q]


# ================================================================ 1. The Lost Tuesday
a = A('S01')
scene('S01', [
    place('home', 'window', 'frames', 'plant'),
    head('What Did You Do on a Tuesday,\n3 Years Ago?', a('What did', -0.2), y=170, size=76, until=a('Not a birthday', -0.1)),
    card(960, [[a('a Tuesday', -0.5), 700], [a('a Tuesday', 0.5), 560]], 'tuesday', [[a('a Tuesday', -0.5), 160], [a('a Tuesday', 0.5), 280]], at=a('a Tuesday', -0.5), rot=[[a('a Tuesday', -0.5), -8], [a('a Tuesday', 0.6), 0]], sfx=sn([a('a Tuesday'), 'card', 2])),
    card(560, 690, 'cake', 135, at=a('Not a birthday', -0.2)), icon('cross', 560, 690, 140, at=a('Not a birthday', 0.5)),
    card(1360, 690, 'gift', 135, at=a('Not a holiday', -0.2)), icon('cross', 1360, 690, 140, at=a('Not a holiday', 0.5)),
    head('Just a Normal Tuesday', a('Just a normal'), size=76),
], **OUT)
a = A('S02')
scene('S02', [
    place('home', 'window', 'frames', 'plant'),
    card([[0, 960], [a('Ollie', 1.2), 1200]], 560, 'tuesday', [[0, 280], [a('Ollie', 1.2), 220]], soft=[[a('Nothing', -0.6), 0], [a('Nothing', -0.2), 1]]),
    ch('ollie', 720, G, 340, [[0, 'happy'], [a('really, really'), 'thinking'], [a('Nothing', -0.1), 'confused']], pose=[[0, None], [a('really, really'), 'chin'], [a('Nothing', -0.1), 'shrug']], at=a('Ollie', 0.2)),
    *[dict(t='text', s='?', x=720 + dx, y=y, size=z, color='lemon', at=a('really, really', 0.25 * i), enter='fade') for i, (dx, y, z) in enumerate(((-150, 520, 80), (0, 440, 120), (150, 520, 80)))],
], **OUT)
a = A('S03')
scene('S03', [
    place('home', 'window', 'frames', 'plant'),
    card([[0, 1200], [a('That day', 0), 1200], [a('That day', 1.2), 1020]], 520, s=[[0, 220], [a('That day', 0), 220], [a('That day', 1.2), 330]],
         ic=[[0, 'tuesday'], [a('woke up'), 'alarm'], [a('You ate'), 'bowl'], [a('talked to'), 'chat'], [a('laughed'), 'laugh'], [a('And now', -0.3), 'tuesday']],
         glow=[[a('That day'), 0], [a('That day', 0.8), 1], [a('And now'), 1], [a('And now', 0.5), 0]], crumble=ramp(a('it\'s just gone', -0.4), a.end), sfx=sn([a('woke up'), 'tick', 2], [a('just gone'), 'glide_down', 2])),
    ch('ollie', [[0, 720], [a('That day', 0), 720], [a('That day', 1.2), 560]], G, 340, [[0, 'confused'], [a('Almost nobody'), 'happy'], [a('strange part'), 'thinking'], [a('laughed'), 'excited'], [a('it\'s just gone', -0.3), 'shocked']]),
    head('It Really Happened', a('really happened', -0.2), until=a('And now', -0.1)), head('Gone', a('just gone', -0.1), 'flamingo', 90),
], **OUT)
a = A('S04')
scene('S04', [
    place('mind', '-'),
    X('dots', 1060, 560, cols=66, rows=32, gap=21, r=6, grow=ramp(a(0.6), a('thirty thousand', 0.8)), dim=ramp(a('only a tiny'), a('real detail')), keep=0.012, at=a(0.3)),
    head('A Life: Almost 30,000 Days', a('eighty', 0.2), until=a('only a tiny', -0.2)), head('A Tiny Handful Left', a('tiny handful', -0.1)),
    ch('ollie', 210, G, 300, [[0, 'shocked'], [a('thirty thousand'), 'amazed'], [a('tiny handful'), 'worried'], [a('quietly disappeared'), 'sad']]),
    small('Illustration', 1060, 960, at=a('Try to'), size=34),
], **OUT)
a = A('S05')
words5 = [('dog', -110, 330), ('red', 40, 300), ('sky', 130, 380), ('map', -140, 420)]
scene('S05', [
    place('mind', '-'),
    *[dict(t='rect', x=px, y=560, w=480, h=640, rx=36, fill='grid', stroke=c, sw=6, at=a("you'll meet", 0.2 * k)) for k, (px, c, ph) in enumerate( ((400, 'grape', 'a man who'), (960, 'lemon', 'a woman who'), (1520, 'tangerine', 'a fruit fly')))],
    small("Couldn't Forget", 400, 190, a("couldn't forget", -0.2), 44), small('Remembers Almost Every Day', 960, 190, a('almost every', -0.2), 38), small('Shows Why We Forget', 1520, 190, a('fruit fly', 0.6), 42),
    ch('bo', 400, 850, 290, [[0, 'neutral'], [a("couldn't forget"), 'worried']], at=a('a man who', -0.1), entrance='none'),
    *[small(w, 400 + dx, y, a("couldn't forget", 0.1 + i * 0.15), 44, 'lemon') for i, (w, dx, y) in enumerate(words5)],
    ch('kiki', 960, 850, 290, [[0, 'happy'], [a('every day of'), 'excited']], at=a('a woman who', -0.1), entrance='none'),
    dict(t='flip', x=960, y=400, pages=[[0, 'Mon'], [a('almost every', 0.3), 'Tue'], [a('day of her'), 'Wed'], [a('of her life', 0.4), 'Thu']], at=a('a woman who', 0.2)),
    X('fly', [[a('a fruit fly', -0.4), 1980], [a('a fruit fly', 1.0), 1520]], [[a('a fruit fly', -0.4), 260], [a('a fruit fly', 0.3), 640], [a('a fruit fly', 1.0), 520]], s=290, at=a('a fruit fly', -0.4)),
    X('brain', 1520, 740, s=48, at=a('explain why', -0.1)),
], **OUT)
a = A('S06')
PR = a('it presses it', 0.35)
scene('S06', [
    place('mind'),
    X('button', 960, 900, s=[[a('delete button', -0.6), 60], [a('delete button', 0.3), 175]], press=[[PR, 0], [min(1, PR + 0.9 / a.sec), 1], [a('And if'), 1], [a('And if', 0.02), 0]], at=a('delete button', -0.6), sfx=sn([a('delete button', -0.2), 'rise', 3], [PR, 'big', 3])),
    X('brain', 960, 460, s=130, at=a('your brain', -0.3), until=a('delete button', 0.2)),
    head("Your Brain Isn't Broken", a("isn't broken", -0.2), until=a('delete button', -0.3)), head('It Has a Delete Button', a('delete button', 0.2), until=a('And if', -0.1)), head('No Forgetting? Life Would Be Worse!', a('And if', 0.4), size=60),
    *[card(x, y, ic, 110, rise=70, crumble=ramp(min(.97, PR + (0.5 + 0.2 * i) / a.sec), min(1, PR + (2.0 + 0.2 * i) / a.sec)), at=a('on purpose', 0.2 * i), until=a('And if')) for i, (x, y, ic) in enumerate(((640, 420, 'bowl'), (850, 370, 'car'), (1070, 370, 'news'), (1280, 420, 'tuesday')))],
    *[card(640 + (i % 5) * 160, 260 + (i // 5) * 125, ic, 92, at=a('stopped working', 0.08 * i)) for i, ic in enumerate(['bowl', 'car', 'news', 'alarm', 'dog', 'chat', 'photo', 'bike', 'gift', 'spoon'])],
    ch('ollie', 610, G, 320, [[0, 'neutral'], [a('on purpose'), 'amazed'], [a('it presses it'), 'excited'], [a('stopped working'), 'worried']], pose=[[0, None], [a('it presses it', -0.2), 'reach'], [a('And if'), None]]),
], **OUT)

# ================================================================ 2. The Great Vanishing
a = A('S07')
scene('S07', [
    place('study'),
    head('How Fast Do We Forget?', a('how fast', -0.2), until=a('In the 1880s', -0.1)), tx('1880s', 960, 130, 96, 'lemon', at=a('1880s'), until=a('He used', -0.1)),
    head('His Only Test Subject: Himself!', a('Himself', -0.2), size=62),
    ch('reggie', 800, G, 350, [[0, 'neutral'], [a('find out'), 'thinking'], [a('Himself'), 'proud']], hat=False, pose=[[0, None], [a('Himself'), 'hips'], [a('Reggie is'), 'wave']], at=a('a German', 0.4)),
    name_tag('Hermann Ebbinghaus', 800, 1015, at=a('Ebbinghaus')),
], **OUT)
a = A('S08')
SYL = ['Kip', 'Zof', 'Mib', 'Tep', 'Lun', 'Gax', 'Vor', 'Nid', 'Sul']
scene('S08', [
    place('study'),
    dict(t='rect', x=690, y=460, w=440, h=500, rx=18, fill='paper', at=a('made up', -0.4), ident='list'),
    *[dict(t='text', s=w, x=560 + i * 130, y=[[a(f'"{w.lower()}"', -0.4), 200], [a(f'"{w.lower()}"', 0.3), 290]], size=54, color='ink', at=a(f'"{w.lower()}"', -0.4), enter='fade') for i, w in enumerate(('Dax', 'Bok', 'Yat'))],
    *[dict(t='text', s=w, x=560 + (i % 3) * 130, y=400 + (i // 3) * 105, size=54, color='ink', at=a('learned a whole', -0.2 + i * 0.15), enter='fade') for i, w in enumerate(SYL)],
    head('Words With No Meaning', a('nothing had', -0.1), until=a('Then he learned', -0.1)), head('Learned by Heart!', a('by heart', -0.4)),
    ch('reggie', 1070, G, 350, [[0, 'thinking'], [a('Then he learned'), 'neutral'], [a('by heart', -0.4), 'excited']], hat=False, pose=[[0, None], [a('made up'), 'pointL'], [a('Then he learned'), 'chin'], [a('by heart', -0.5), 'armsUp']]),
], **OUT)
a = A('S09')
scene('S09', [
    place('study'),
    dict(t='clock', x=700, y=330, r=115, rate=[[0, 1], [a('he waited'), 1], [a('he waited', 0.3), 9], [a('he learned'), 9], [a('he learned', 0.4), 1]], at=a('he waited', -0.4)),
    dict(t='bar', x=480, y=540, w=440, label='First Time', f=ramp(a('the same list', -0.2), a('the same list', 0.6)), at=a('the same list', -0.4)),
    dict(t='bar', x=480, y=660, w=440, label='Second Time', color='aqua', f=ramp(a('how much easier'), a('how much easier', 0.8), 0, 0.42), at=a('how much easier', -0.3)),
    head('Easier the Second Time', a('how much easier', 0.3)),
    ch('reggie', 1070, G, 350, [[0, 'neutral'], [a('he waited'), 'tired'], [a('And later'), 'neutral'], [a('how much easier'), 'happy']], hat=False),
], **OUT)
CV = dict(pts=[['1 hour', 44], ['1 day', 34], ['1 month', 21]], xs=[0.21, 0.52, 0.81], says=['More Than Half Gone', 'Two Thirds Gone', 'A Small Slice Left'], w=1240, h=470, start='Right Away: Everything', xLabel='', ident='curve')
a = A('S10')
scene('S10', [
    place('study', '-'),
    X('curve', 860, 510, n=[[a('one hour', -0.1), 0], [a('was gone', 0.2), 1], [a('After a day'), 1], [a('two thirds', 0.4), 2], [a('After a month'), 2], [a('small slice', 0.4), 3]], at=a(0.2), **CV),
    head('What Is Left?', a(0.3)),
], **OUT)
a = A('S11')
scene('S11', [
    place('study', '-'),
    X('curve', 860, 510, n=3, draw=ramp(a('Draw that', 0.1), a('famous shapes', 0.8)), **CV),
    head('The Forgetting Curve', a('forgetting curve', -0.1), size=84),
    ch('reggie', 1670, G, 270, [[0, 'neutral'], [a('forgetting curve'), 'proud'], [a('like a cliff'), 'shocked'], [a('flattens out', -0.3), 'happy']], hat=False, pose=[[0, None], [a('forgetting curve'), 'pointL'], [a('like a cliff'), None]], at=a('one of the')),
], **OUT)
a = A('S12')
scene('S12', [
    place('study', '-'),
    X('curve', 860, 510, n=3, draw=1, glow=ramp(a('the shape is', -0.1), a('the shape is', 0.4)), **CV),
    head('"You Forget Half of Everything in an Hour"', a('forget half', -0.2), 'paper', 52, until=a('He measured', -0.1)),
    dict(stamp('Myth', 1450, 330, at=a("That's not what", 0.2), color='flamingo', size=120), until=a('But the shape')),
    head('He Measured Relearning', a('He measured', 0.2), 'aqua', until=a('But the shape', -0.1)), head('But the Shape Is Real', a('the shape is', -0.2)),
    ch('reggie', 1670, G, 270, [[0, 'neutral'], [a('forget half'), 'confused'], [a("That's not what"), 'angry'], [a('the shape is'), 'happy']], hat=False, pose=[[0, None], [a('forget half'), 'shrug'], [a('He measured'), None], [a('the shape is'), 'pointL']]),
], **OUT)
a = A('S13')
scene('S13', [
    place('home', 'window', 'plant'),
    head('What About Real Life?', a('real life', -0.4), until=a('For twenty-four', -0.1)),
    ch('bo', 640, G, 340, [[0, 'happy'], [a('wrote down'), 'thinking'], [a('he opened it'), 'amazed']], at=a('Meet Gert', 0.6), pose=[[0, None], [a('Bo is playing'), 'wave'], [a('wrote down'), None], [a('he opened it'), 'point']]), name_tag('Gert Storms', 640, 1015, at=a('Gert Storms')),
    X('diary', 1400, 640, s=200, text='Diary', open=ramp(a('he opened it'), a('he opened it', 0.8)), riffle=ramp(a('tested himself', -0.6), a.end), at=a('wrote down', -1.6), sfx=sn([a('he opened it'), 'card', 2])),
    counter(0, 24, 1310, 330, suffix=' Years', at=a('For twenty-four'), secs=1.6, size=96),
], **OUT)
MEM = ['cake', 'dog', 'bike', 'photo', 'car', 'chat', 'gift', 'globe', 'foot']
MP = [(930 + (i % 3) * 230, 290 + (i // 3) * 185) for i in range(9)]
GONE, KEPT = (1, 3, 8, 6), (0, 2, 4, 5, 7)
a = A('S14')
scene('S14', [
    place('home', 'window'),
    X('diary', [[0, 1400], [a(1.4), 400]], [[0, 640], [a(1.4), 790]], s=[[0, 200], [a(1.4), 115]], text='Diary', open=1),
    *[card([[a('These were moments', i * 0.16), 400], [a('These were moments', 0.9 + i * 0.16), x]], [[a('These were moments', i * 0.16), 760], [a('These were moments', 0.9 + i * 0.16), y]], ic, 130, at=a('These were moments', i * 0.16), ident=f'mem{i}', sfx=sn([a('These were moments', i * 0.16), 'card', 1]) if i % 4 == 0 else None) for i, (ic, (x, y)) in enumerate(zip(MEM, MP))],
    head('Moments Worth Writing Down', a('worth writing', -0.2)),
    ch('bo', 640, G, 340, [[0, 'neutral'], [a('boring Tuesdays'), 'tired'], [a('These were'), 'proud']]),
], **OUT)
a = A('S15')
scene('S15', [
    place('home', 'window'), X('diary', 400, 790, s=115, open=1),
    *[card(x, y, ic, 130, ident=f'mem{i}', crumble=ramp(a('were gone', -0.8 + 0.25 * GONE.index(i)), a('were gone', 0.8 + 0.25 * GONE.index(i))) if i in GONE else 0) for i, (ic, (x, y)) in enumerate(zip(MEM, MP))],
    head('More Than 1 in 3: Gone', a('one in three', -0.2), 'flamingo', until=a('And when he', -0.1)), head('But on Which Date?', a('almost never', -0.2)),
    dict(t='flip', x=640, y=400, pages=[[0, '?'], [a('which date', -0.2), 'May?'], [a('it happened', -0.1), 'June?']], at=a('almost never')),
    ch('bo', 640, G, 320, [[0, 'happy'], [a('were gone'), 'sad'], [a('almost never'), 'confused']], pose=[[0, None], [a('almost never'), 'shrug']]),
], **OUT)
a = A('S16')
scene('S16', [
    place('home', 'window'), X('diary', 400, 790, s=115, open=1),
    *[card(*MP[i], MEM[i], 130, ident=f'mem{i}', glow=ramp(a('It was the ones', 0.2 * k), a('It was the ones', 0.2 * k + 0.6))) for k, i in enumerate(KEPT)],
    head('Which Ones Survived?', a('which memories', -0.1), until=a('Not the most emotional', -0.1)),
    head('Not the Most Emotional', a('Not the most emotional'), 'paper', until=a('Not the most personal', -0.1)), head('Not the Most Personal', a('Not the most personal'), 'paper', until=a('It was the ones', -0.1)),
    head('The Ones He Thought About Again', a('thought about', -0.4), size=60),
    card(640, 440, 'star', 150, glow=1, at=a('Keep that', -0.1), text='Remember!'),
    ch('bo', 640, G, 320, [[0, 'thinking'], [a('Not the most emotional'), 'neutral'], [a('talked about'), 'excited'], [a('Keep that'), 'proud']], pose=[[0, None], [a('thought about'), 'chin'], [a('talked about'), 'wide'], [a('Keep that'), 'point']]),
], **OUT)

# ================================================================ 3. The Missing First Chapter
a = A('S17')
scene('S17', [
    place('nursery', 'stars', 'window', 'mobile'),
    X('ages', 960, 860, mark=ramp(a('age of three', -0.4), a('age of three', 0.4)), blank=ramp(a('Before that'), a('blank', 0.4)), at=a(0.1), ident='ages'),
    small('Age', 170, 770, a(0.3), 40, until=a('Before that')),
    ch('ollie', [[a(0.0), 1680], [a('earliest memory', 1.0), 780], [a('Before that'), 780], [a('blank', 0.3), 420]], [[0, 846], [1, 846]], [[a(0.0), 330], [a('earliest memory', 1.0), 230], [a('Before that'), 230], [a('blank', 0.3), 170]], [[0, 'happy'], [a('earliest memory'), 'thinking'], [a('age of three'), 'happy'], [a('Basically blank'), 'confused']], hat=False),
    head('What Is Your Earliest Memory?', a('What is your', -0.1), size=56, until=a('For most', -0.1)), head('Around Age 3', a('age of three', -0.2), until=a('Before that', -0.1)), head('Childhood Amnesia', a('childhood amnesia', -0.3), size=84),
], **OUT)
a = A('S18')
scene('S18', [
    place('nursery', 'stars', 'window'),
    dict(t='bubble', x=760, y=390, w=440, h=230, at=a('they remember', -0.3), until=a('In one big', -0.1)), small('I Was a Baby!', 760, 390, a('being a baby', -0.4), 52, 'lemon', until=a('In one big', -0.1)),
    X('dots', 1130, 560, cols=16, rows=7, gap=72, r=13, person=True, grow=ramp(a('In one big', -0.2), a('more than a third', -0.2)), lit=ramp(a('more than a third'), a('of people said', 0.4), 0, 0.39), at=a('In one big', -0.3)),
    head('More Than 1 in 3!', a('more than a third'), until=a('age two', -0.2)), head('"I Was 2, or Younger"', a('age two', -0.1)),
    ch('kiki', 340, G, 310, [[0, 'happy'], [a('they remember'), 'excited'], [a('more than a third'), 'amazed']], at=a('some people', 0.4), pose=[[0, None], [a('they remember'), 'wide'], [a('In one big'), None]]),
], **OUT)
a = A('S19')
ST = a('stitched together')
scene('S19', [
    place('nursery', 'stars', 'window'),
    card(960, 480, 'cake', 230, soft=ramp(a('never really', -0.2), a('never really', 0.4)), fade=ramp(a('never really'), a('really happened', 0.5), 0, 0.6), until=a('from photos', 0.1)),
    *[card([[a(ph, -0.2), x], [ST, x], [min(.98, ST + 0.8 / a.sec), 960]], [[a(ph, -0.2), y], [ST, y], [min(.98, ST + 0.8 / a.sec), 500]], ic, 150, at=a(ph, -0.2), until=min(1, ST + 1.0 / a.sec), sfx=sn([a(ph), 'card', 1])) for ph, x, y, ic in (('from photos', 640, 400, 'photo'), ('family stories', 1280, 400, 'speech'), ('little fragments', 960, 690, 'puzzle'))],
    card(960, 500, 'cake', [[ST, 100], [min(.99, ST + 1.0 / a.sec), 270]], glow=ramp(a('feels real', -0.6), a('feels real')), at=min(.97, ST + 0.5 / a.sec), sfx=sn([a('feels real', -0.3), 'reveal', 2])),
    head('Probably Never Happened', a('never really', -0.3), 'flamingo', until=a('And no', -0.1)), head('They Really Believe Them', a('They really', -0.1), until=a('But the memories', -0.1)), head('Built Later', a('built later', -0.1)),
    ch('kiki', 340, G, 310, [[0, 'happy'], [a('never really'), 'shocked'], [a("aren't lying"), 'neutral'], [a('really believe'), 'love'], [a('feels real'), 'amazed']], pose=[[0, None], [a('really believe'), 'hug'], [a('But the memories'), None]]),
    ch('stella', 1600, G, 320, [[0, 'neutral'], [a('never really'), 'thinking'], [ST, 'happy']], at=a('The researchers', 0.6), pose=[[0, None], [ST, 'pointL']]),
], **OUT)
a = A('S20')
scene('S20', [
    place('nursery', 'stars'),
    head('The Big Question', a('big question', -0.3), size=84, until=a('Do babies', -0.1)), head('Do Babies Make Memories?', a('Do babies', 0.1)),
    card(500, 520, 'question', 250, fade=0.6, at=a('not make', -0.3)), small('Never Made?', 500, 760, a('not make'), 56),
    card(1420, 520, 'cake', 250, rise=50, crumble=ramp(a('lose them', -0.3), a('lose them', 1.0)), at=a('they make them', -0.3), glow=ramp(a('they make them'), a('they make them', 0.5))), small('Made, Then Lost?', 1420, 760, a('they make them'), 56, 'lemon'),
    ch('ollie', 960, G, 300, [[0, 'thinking'], [a('they make them'), 'amazed'], [a('lose them', -0.2), 'worried']], hat=False, pose=[[0, None], [a('not make'), 'pointL'], [a('they make them'), 'point'], [a('lose them', -0.2), 'shrug']]),
], **OUT)
a = A('S21')
scene('S21', [
    place('lab', 'window'),
    head('Yale, 2025', a('In 2025', -0.1), until=a('They put', -0.1)), head('Babies in a Brain Scanner!', a('They put'), until=a('showed them', -0.1)), head('Faces. Objects. Places.', a('Faces', -0.1)),
    X('scanner', 930, 660, s=230, ident='scanner'),
    ch('ollie', [[a('babies into'), 480], [a('brain scanner', 0.6), 1183]], [[a('babies into'), 802], [1, 802]], 210, [[0, 'happy'], [a('awake'), 'amazed']], hat=False, at=a(0.2), entrance='none'),
    *[ch(w, 400 - i * 125, G + 14, 190, [[0, 'happy'], [a('impossible'), 'amazed']], hat=False, at=a(0.3 + 0.2 * i)) for i, w in enumerate(('kiki', 'bo', 'tess'))],
    *[card(1640, 290 + i * 200, k, 135, at=a('Faces', -0.1 + 0.4 * i), sfx=sn([a('Faces', 0.4 * i), 'card', 1])) for i, (k, w) in enumerate((('face', 'Faces'), ('bike', 'Objects'), ('globe', 'Places')))],
], **OUT)
a = A('S22')
scene('S22', [
    place('lab', '-'),
    card(560, 400, 'bike', 220, at=a('each picture', -0.3), glow=ramp(a('stares longer'), a('stares longer', 0.6))), small('Seen Before', 560, 614, a('each picture'), 44), card(1000, 400, 'cake', 220, at=a('a new one', -0.4)), small('New', 1000, 614, a('a new one', -0.2), 44),
    ch('ollie', 780, G, 270, [[0, 'neutral'], [a('stares longer'), 'happy'], [a('probably remembers'), 'excited']], hat=False, look=[-6, -6], pose=[[0, None], [a('stares longer'), 'pointL'], [a('And that happened'), None]]),
    X('brain', 1530, 560, s=160, hip=ramp(a('memory centre'), a('been busy', 0.4), 0.3, 1), at=a('And that happened', 0.2)),
    head('A Longer Look = A Memory', a('stares longer', 0.3), until=a('called the', -0.1)), head('The Hippocampus', a('called the', 0.1), 'aqua', 84),
], **OUT)
a = A('S23')
scene('S23', [
    place('mind'),
    head('Babies Do Make Memories!', a('make memories', -0.4), until=a('And those', -0.1)), head('Still in There?', a('still be in there', -0.2)),
    *[card(x, y, ic, 150, at=a('make memories', 0.2 * i), fade=ramp(a('And those'), a('still be in there'), 0, 0.55), glow=[[a('make memories'), 1], [a('And those'), 1], [a('And those', 0.8), 0.25]]) for i, (x, y, ic) in enumerate(((730, 360, 'bike'), (960, 300, 'cake'), (1190, 360, 'dog')))],
    ch('ollie', 960, G, 300, [[0, 'happy'], [a('make memories'), 'excited'], [a('still be in there'), 'thinking'], [a('The hard part'), 'sad']], hat=False, pose=[[0, None], [a('The hard part'), 'reach']]),
], **OUT)
a = A('S24')
scene('S24', [
    place('lab', 'window'),
    X('mouse', [[a('baby mice', -0.9), OFF_L], [a('baby mice', 0.5), 620]], 800, s=190, run=ramp(a('baby mice', 0.4), a('baby mice', 0.6), 1, 0), at=a('baby mice', -0.9), ident='babym'), small('Baby', 620, 1005, a('baby mice', 0.4), 44),
    X('mouse', [[a('adult mice', -1.4), OFF_R], [a('adult mice', 0.1), 1180]], 765, s=300, flip=True, run=ramp(a('adult mice'), a('adult mice', 0.2), 1, 0), at=a('adult mice', -1.4), ident='adultm'), small('Adult', 1180, 1005, a('adult mice'), 44),
    card(620, 560, 'cake', 140, at=a('baby mice', 0.4), crumble=ramp(a('much faster', -0.2), a('adult mice', 1.0))), card(1180, 460, 'cake', 170, at=a('adult mice', 0.1)),
    X('brain', 1600, 480, s=130, hip=ramp(a('Brand new', -0.2), a('Brand new', 0.5), 0.3, 1), at=a('something surprising', -0.4)),
    head('Babies Forget Faster', a('forget much', -0.1), until=a('And in 2014', -0.1)), head('Toronto, 2014', a('in 2014'), 'paper', until=a('Brand new', -0.2)), head('Brand New Brain Cells!', a('Brand new', -0.1), 'aqua'),
], **OUT)
a = A('S25')
scene('S25', [
    place('lab', '-'),
    X('mouse', 520, 800, s=190, ident='babym'), card(520, 590, 'cake', 150, glow=ramp(a('remembered for'), a('remembered for', 0.5)), at=a('slowed that', -0.2)),
    small('Growth Slowed Down', 520, 335, a('slowed that', -0.1), 50, 'aqua'), small('Remembers Longer!', 520, 405, a('remembered for'), 50, 'lemon'),
    X('mouse', 1330, 790, s=240, wheel=True, flip=True, run=ramp(a('sped it up', -0.2), a('sped it up', 0.4)), at=a('And when they', -0.1)), card(1700, 640, 'cake', 160, at=a('And when they', 0.1), crumble=ramp(a('the adults forgot', -0.4), a.end)),
    small('Growth Sped Up', 1420, 335, a('sped it up', -0.1), 50, 'aqua'), small('Forgets Faster!', 1420, 405, a('the adults', -0.3), 50, 'flamingo'),
    X('brain', 960, 500, s=[[0, 190], [a('slowed that', -1.2), 190], [a('slowed that'), 90]], hip=1, at=a(0.1)), head('Young Brains Grow Lots of New Cells', a('new cells', -0.4), size=58),
], **OUT)
a = A('S26')
scene('S26', [
    place('lab', '-'),
    X('map', 960, 550, new=ramp(a('building new', -0.2), a('old map', 0.2)), lost=ramp(a('stops working', -0.4), a('stops working', 0.2)), at=a('New cells', -0.5), sfx=sn([a('building new'), 'stretch', 2], [a('stops working'), 'glide_down', 2])),
    head('New Cells Join Old Memories', a('New cells', 0.1), until=a("It's like", -0.1)), head('New Roads, Useless Map', a("building new")),
], **OUT)
a = A('S27')
scene('S27', [
    place('lab', 'screens'),
    dict(t='sign', x=780, y=940, w=640, h=230, pole=330, s='In Mice,\nNot in People', color='grape', size=76, at=a('in mice', -0.4)),
    ch('tess', 1260, G, 340, [[0, 'neutral'], [a('Not in people'), 'proud'], [a('strong idea'), 'happy'], [a('not a proven'), 'thinking']], pose=[[0, None], [a('Not in people'), 'pointL'], [a('strong idea'), None]], at=a('One warning', 0.5)),
    head('A Strong Idea, Not a Proven Fact', a('strong idea', -0.2), size=62),
], **OUT)

# ================================================================ 4. The Delete Button
a = A('S28')
WALK = (a('footprints', -1.2), a('Leave them', 0.2))
scene('S28', [
    X('beach', 960, 540, ident='place-beach', enter='iris', n=ramp(WALK[0], WALK[1], 0, 11), wash=ramp(a('wear away', -1.8), a.end)),
    ch('ollie', [[WALK[0], 200], [WALK[1], 1690]], 960, 320, [[0, 'happy'], [a('wear away', -0.8), 'sad']], at=WALK[0], entrance='none'),
    head('Memories Wear Away?', a('like footprints', -0.3), 'paper', 76),
], **OUT)
a = A('S29')
scene('S29', [
    place('mind'),
    X('sweeper', [[a('little machines', -0.8), OFF_L], [a('little machines', 0.8), 640], [a.end, 900]], G, s=190, at=a('little machines', -0.8), sfx=sn([a('little machines'), 'move', 3])),
    X('sweeper', [[a('little machines', -0.2), OFF_R], [a('little machines', 1.4), 1420], [a.end, 1330]], G + 20, s=150, flip=True, at=a('little machines', -0.2)),
    *[card(x, 790, ic, 115, crumble=ramp(a('remove memories', -1.0 + 0.35 * i), a('remove memories', 0.5 + 0.2 * i)), at=a(0.2 + 0.25 * i)) for i, (x, ic) in enumerate(((750, 'tuesday'), (960, 'bowl'), (1170, 'car')))],
    head('Not Just Wear and Tear', a('wear and tear', -0.3), 'paper', until=a('Part of it', -0.1)), head('Active Deleting!', a('is active', -0.2), size=88),
], **OUT)
a = A('S30')
scene('S30', [
    place('lab', 'window'),
    X('smell', 1200, 700, s=1, scale=1.6, shock=[[a('electric shock', -0.2), 0], [a('electric shock', 0.9), 1], [a('electric shock', 0.92), 0]], at=a('a certain smell', -0.5), sfx=sn([a('electric shock'), 'appear', 3])),
    X('fly', [[a('a fruit fly', -0.8), OFF_L], [a('a fruit fly', 0.6), 700], [a('certain smell', 0.4), 960], [a('electric shock', 0.3), 960], [a('electric shock', 0.9), 620], [a('it forgets', -0.6), 600], [a.end, 940]],
      [[a('a fruit fly', -0.8), 300], [a('a fruit fly', 0.6), 480], [a('certain smell', 0.4), 430], [a('electric shock', 0.9), 400], [a('it forgets', -0.6), 430], [a.end, 400]], s=330, at=a('a fruit fly', -0.8)),
    dict(t='clock', x=520, y=740, r=105, rate=[[0, 1], [a('over a few'), 1], [a('over a few', 0.3), 10]], at=a('over a few', -0.3)),
    head('Meet the Fruit Fly', a('fruit fly', -0.2), until=a('You can teach', -0.1)), head('Bad Smell? Stay Away!', a('stay away', -0.4), until=a('And then', -0.1)), head('And Then It Forgets', a('it forgets', -0.4), 'flamingo'),
], **OUT)
a = A('S31')
BL = a('So they blocked')
scene('S31', [
    place('lab', '-'),
    card(700, 620, 'smell', 280, fade=[[a('slowly washes', -0.2), 0], [a('memory away', 0.4), 0.7], [BL, 0.7], [min(1, BL + 1.2 / a.sec), 0]], glow=ramp(min(.99, BL + 0.8 / a.sec), min(1, BL + 1.3 / a.sec)), at=a('A small group', -0.5)),
    X('cells', 700, 300, n=4, flow=[[a('sending out', -0.2), 0], [a('sending out', 0.5), 1], [BL, 1], [min(1, BL + 0.8 / a.sec), 0]], at=a('A small group', -0.2)),
    dict(t='rect', x=[[BL, 1500], [min(.99, BL + 0.7 / a.sec), 700]], y=420, w=560, h=34, rx=14, fill='lemon', at=BL, sfx=sn([BL, 'move', 2])),
    small('Dopamine', 1140, 400, a('dopamine', -0.2), 56, 'aqua', until=BL),
    head('A Forgetting Signal', a('found out why', -0.2), until=BL), head('Blocked!', BL, 'lemon', 84),
    dict(t='bar', x=1060, y=430, w=560, label='Normal Flies', f=ramp(a('remembered twice', -0.5), a('remembered twice', 0.2), 0, 0.42), at=a('And the flies', -0.3)), dict(t='bar', x=1060, y=560, w=560, label='Blocked: Twice as Well', color='aqua', f=ramp(a('remembered twice', -0.1), a('twice as well', 0.7), 0, 0.84), at=a('And the flies', -0.1)),
    ch('bo', 1500, G, 260, [[0, 'neutral'], [a('found out why'), 'happy'], [BL, 'excited']], at=a('Ron Davis', -0.4)), name_tag('Ron Davis', 1500, 1020, at=a('Ron Davis')),
], **OUT)
a = A('S32')
scene('S32', [
    place('mind', 'cells'),
    X('belt', 820, 560, s=145, run=ramp(a(0.3), a.end), keep=[2, 6], at=a(0.1)),
    head('Delete by Default', a('by default', -0.4), size=84, until=a('and keeps', -0.1)), head('Keep What Earns Its Place', a('and keeps', 0.1)),
    ch('ollie', 900, G + 40, 240, [[0, 'neutral'], [a('normal setting'), 'amazed'], [a('and keeps'), 'proud']], at=a('Davis')),
], **OUT)
a = A('S33')
scene('S33', [
    place('home', 'window', 'lamp', 'bed', 'plant', night=ramp(a(0.2), a('Tonight', 0.1))),
    ch('ollie', 760, G, 330, [[0, 'neutral'], [a('Tonight', -0.8), 'tired']], hat=False), head('Tonight!', a('Tonight', -0.1), size=110),
], **OUT)
a = A('S34')
scene('S34', [
    place('mind', 'cells', calm=ramp(a('hours of sleep', -0.8), a('hours of sleep', 0.4))),
    X('synapse', 960, 560, s=165, w=[[0, 20], [a('hours of sleep'), 20], [a('had shrunk', 0.8), 11]], at=a('tiny connections', -0.8)),
    head('Where Memories Live', a('Your memories', 0.1), until=a('In 2017', -0.1)), head('Measured in Mice, 2017', a('In 2017'), 'paper', until=a('they had shrunk', -0.2)), head('Shrunk by Almost a Fifth!', a('they had shrunk', -0.1), 'aqua'),
    X('moon', 1640, 230, s=100, at=a('hours of sleep', -0.5)),
], **OUT)
a = A('S35')
scene('S35', [
    place('mind', '-', calm=[[0, 1], [a('During the day', -0.6), 1], [a('During the day', 0.4), 0], [a('while you sleep', -0.3), 0], [a('while you sleep', 0.8), 1]]),
    X('sliders', 900, 560, scale=1.35, up=ramp(a('During the day', 0.2), a('get stronger', 0.5)), jit=[[a('get noisy', -0.6), 0], [a('get noisy', 0.2), 1], [a('while you sleep'), 1], [a('turns everything', 0.3), 0]], down=ramp(a('turns everything'), a('turns everything', 1.4)), at=a(0.1)),
    head('Day: Everything Gets Louder', a('During the day'), size=60, until=a('So while', -0.1)), head('Night: Turn It Down', a('turns everything', -0.2), 'aqua', until=a('And the strong', -0.1)), head('The Strong Ones Still Stand Out', a('And the strong', 0.1), size=62),
    ch('ollie', 1650, G, 290, [[0, 'neutral'], [a('get noisy'), 'worried'], [a('turns everything'), 'happy']], at=a('During the day'), pose=[[0, None], [a('get noisy'), 'hug'], [a('turns everything'), 'pointL']]),
], **OUT)
a = A('S36')
scene('S36', [
    place('home', 'window', 'lamp', 'bed', 'plant', night=[[0, 1], [1, 1]]),
    ch('ollie', 1215, 862, 270, 'asleep', hat=False, rot=[[0, 0], [1, 0]], entrance='none', motion='idle'), X('blanket', 1330, 800, at=0),
    *[dict(t='text', s='z', x=1330 + 50 * i, y=560 - 62 * i, size=46 + 14 * i, color='paper', at=a(0.5 + 0.4 * i), enter='fade') for i in range(3)],
    dict(t='bar', x=560, y=420, w=480, label='Forgotten Asleep', color='aqua', f=ramp(a('forget less', -0.1), a('forget less', 0.7), 0, 0.35), at=a('forget less', -0.4), until=a('So every', -0.1)), dict(t='bar', x=560, y=570, w=480, label='Forgotten Awake', color='flamingo', f=ramp(a('hours awake', -0.5), a('hours awake', 0.3), 0, 0.72), at=a('hours awake', -0.8), until=a('So every', -0.1)),
    head('Sleep Also Protects', a('It also protects', -0.1), until=a('So every', -0.1)), tx('Delete the Noise', 780, 390, 60, 'flamingo', at=a('Delete the', -0.1)), tx('Save What Matters', 780, 490, 60, 'lemon', at=a('Save what', -0.1)),
], **OUT)

# ================================================================ 5. Is Your Brain Full?
a = A('S37')
scene('S37', [
    place('mind', 'cells'),
    X('brain', 960, 500, s=205, full=[[a('runs out of', -0.2), 0], [a('runs out of', 0.8), 1]], at=a(0.1)), icon('cross', 1390, 808, 150, at=a('certainly wrong', -0.1), sfx=sn([a('certainly wrong'), 'appear', 3])),
    head('Out of Space?', a('out of space', -0.2)), ch('ollie', 420, G, 310, [[0, 'thinking'], [a('nice idea'), 'happy'], [a('certainly wrong'), 'shocked']], at=a('maybe', 0.3), pose=[[0, None], [a('nice idea'), 'point'], [a('certainly wrong'), None]]),
], **OUT)
a = A('S38')
scene('S38', [
    place('lab', '-'),
    X('brain', 390, 470, s=150, at=a(0.2)), dict(t='circle', x=470, y=450, r=30, fill='lemon', at=a('tiny piece', -0.2)),
    X('cells', 1230, 460, n=4, scale=1, at=a('tiny piece', 0.3), until=a('many more sizes', -0.7)),
    X('sizes', 1200, 800, n=20, grow=ramp(a('many more sizes', -0.6), a('anyone expected', 0.4)), at=a('many more sizes', -0.8)),
    head('A Tiny Piece of Rat Brain', a('tiny piece', -0.3), until=a('And the connections', -0.1)), head('So Many Different Sizes!', a('many more', -0.2), until=a('More sizes', -0.1)), head('More Sizes, More Information', a('More sizes', 0.1)),
], **OUT)
a = A('S39')
scene('S39', [
    place('mind', '-'),
    X('brain', 520, 510, s=165, hip=1, at=a(0.1)), X('web', 1390, 530, s=125, grow=ramp(a('World Wide Web', -0.8), a('World Wide Web', 1.0)), at=a('the entire', -0.4)), dict(t='text', s='≈', x=960, y=530, size=170, color='lemon', at=a('Their rough'), enter='fade'),
    small('One Brain', 520, 850, a('human brain'), 54), small('The Whole Web (2015)', 1390, 850, a('at the time', -0.3), 54), badge(960, 680, at=a('Their rough', 0.4)),
    head('How Much Could a Brain Hold?', a('how much could', -0.2), until=a("But it's a lot", -0.1)), head('A Lot of Space!', a("a lot of", -0.1), size=88),
], **OUT)
a = A('S40')
icons = ['photo', 'bike', 'cake', 'dog', 'car', 'globe', 'news', 'bowl', 'gift', 'alarm']
CUP = a('Was the cup', -0.4)
scene('S40', [
    place('lab', '-'),
    dict(t='rect', x=1080, y=520, w=900, h=480, rx=28, fill='grid', stroke='paper', sw=8, at=a(0.2)),
    *[card(1080, 520, ic, 260, at=a('three thousand', -0.9 + i * 0.45), until=min(CUP, a('three thousand', -0.9 + i * 0.45 + 0.6)), nokey=True) for i, ic in enumerate(icons * 3) if a('three thousand', -0.9 + i * 0.45) < CUP - 0.02],
    card(870, 510, 'cupfull', 210, at=CUP), small('Full?', 870, 695, CUP, 50), card(1290, 510, 'cuphalf', 210, at=a('half full', -0.3), glow=ramp(a('got it right', -0.5), a('got it right'))), small('Half Full?', 1290, 700, a('half full', -0.2), 50),
    head('3,000 Pictures, 3 Seconds Each', a('three thousand'), size=60, until=CUP), head('9 Out of 10 Right!', a('nine times', -0.1), size=84),
    ch('ollie', 380, G, 320, [[0, 'happy'], [a('three thousand'), 'amazed'], [a('hard part'), 'thinking'], [a('got it right', -0.5), 'excited']], pose=[[0, None], [a('Was the cup'), 'chin'], [a('got it right', -0.5), 'armsUp']], at=a('test it')),
], **OUT)
a = A('S41')
scene('S41', [
    place('mind'),
    card(960, 420, 'tuesday', 230, crumble=ramp(a('your Tuesdays', -0.2), a('your Tuesdays', 1.6))),
    head("Space Isn't the Reason", a("space isn't", -0.1), until=a('To find', -0.1)), head('Meet Some Very Special Memories', a("let's meet"), size=62),
    ch('ollie', 960, G, 310, [[0, 'neutral'], [a('To find'), 'thinking'], [a("let's meet"), 'excited']]), ch('bo', 680, G, 300, [[0, 'happy']], at=a("let's meet", 0.8)), ch('kiki', 1240, G, 300, [[0, 'happy']], at=a("let's meet", 1.0)),
], **OUT)

# ================================================================ 6. The People Who Can't Forget
W6 = ['house', 'seven', 'blue', 'lamp', 'forty', 'river']
a = A('S42')
scene('S42', [
    place('study', 'window', 'shelf'),
    tx('1920s', 960, 130, 96, 'lemon', at=a('1920s'), until=a('S could', -0.1)),
    ch('stella', 520, G, 330, [[0, 'neutral'], [a('long list'), 'thinking'], [a('repeat it'), 'amazed']], at=a('Alexander', -0.2), pose=[[0, None], [a('long list'), 'point'], [a('repeat it'), None]]), name_tag('Alexander Luria', 520, 1015, at=a('Alexander Luria')),
    ch('bo', 1260, G, 340, [[0, 'neutral'], [a('Bo is'), 'happy'], [a('repeat it'), 'proud']], at=a('met a man', 0.6), pose=[[0, None], [a('Bo is'), 'wave'], [a('repeat it'), 'wide']]), name_tag('"S"', 1260, 1015, at=a('called S')),
    *[dict(t='text', s=w, x=[[a('long list', 0.18 * i), 620], [a('long list', 0.18 * i + 1.0), 1200]], y=[[a('long list', 0.18 * i), 620], [a('long list', 0.18 * i + 0.5), 420], [a('long list', 0.18 * i + 1.0), 600]], size=46, color='paper', at=a('long list', 0.18 * i), until=a('long list', 0.18 * i + 1.05), enter='fade', nokey=True) for i, w in enumerate(W6)],
    *[small(w, 760 + (i % 3) * 200, 330 + (i // 3) * 90, a('repeat it', -0.1 + 0.18 * i), 54, 'lemon') for i, w in enumerate(W6)],
    head('15 Years Later: Still Perfect!', a('Even fifteen'), size=62),
], **OUT)
a = A('S43')
PIC = [('globe', 960, 300), ('moon', 1200, 250), ('spoon', 1440, 300), ('cake', 860, 500), ('dog', 1580, 490), ('foot', 800, 700), ('glass', 1640, 690)]
scene('S43', [
    place('study', 'window'),
    ch('bo', 1230, G, 340, [[0, 'proud'], [a('a catch'), 'neutral'], [a('A feeling'), 'love'], [a('crowded together'), 'worried'], [a('hard to follow', -0.6), 'confused']], pose=[[0, None], [a('crowded together'), 'hug']]),
    *[card([[a('Every word came', 0.4 + 0.3 * i), x], [a('crowded together'), x], [a('in his head', 0.4), round(1230 + (x - 1230) * 0.66)]], [[a('Every word came', 0.4 + 0.3 * i), y], [a('crowded together'), y], [a('in his head', 0.4), round(560 + (y - 560) * 0.62)]], ic, 145, at=a('Every word came', 0.4 + 0.3 * i), ident=f'pic{i}') for i, (ic, x, y) in enumerate(PIC)],
    small('A Picture', 610, 380, a('a picture'), 60), small('A Colour', 610, 480, a('A colour'), 60, 'aqua'), small('A Feeling!', 610, 580, a('A feeling'), 60, 'flamingo'),
    head('Too Crowded to Think', a('crowded together', -0.1)),
], **OUT)
a = A('S44')
DAY = ['cake', 'dog', 'bike', 'news', 'car', 'bowl', 'photo', 'gift']
scene('S44', [
    place('home', 'window', 'plant'),
    tx('2000', 960, 130, 96, 'lemon', at=a('year 2000'), until=a('She said', -0.1)), ch('kiki', 640, G, 330, [[0, 'happy'], [a('Kiki is'), 'excited'], [a('never stopped'), 'worried'], [a('turn them off'), 'tired']], at=a('A woman', -0.2), pose=[[0, None], [a('Kiki is'), 'wave'], [a('never stopped'), 'hug']]), name_tag('A.J.', 640, 1015, at=a('A.J.')),
    card([[a('wrote to', -0.2), 760], [a('wrote to', 1.6), 2100]], [[a('wrote to', -0.2), 700], [a('wrote to', 1.6), 300]], 'letter', 130, at=a('wrote to', -0.2), until=a('wrote to', 1.7), sfx=sn([a('wrote to'), 'move', 2])),
    *[card(2060, 300 + 185 * (i % 2), DAY[i % 8], 140, vx=-420, at=a('nearly every day', 0.5 * i), nokey=True) for i in range(16) if a('nearly every day', 0.5 * i) < 0.94],
    head('Nearly Every Day of Her Life', a('nearly every day', -0.1), until=a('She couldn', -0.1)), head('No Off Switch', a('She couldn', 0.1), 'flamingo', 84),
], **OUT)
a = A('S45')
scene('S45', [
    place('home', 'window', 'plant'),
    ch('kiki', 640, G, 330, [[0, 'neutral'], [a('what day of'), 'excited'], [a('And since'), 'happy']], pose=[[0, None], [a('what day of'), 'point'], [a('And since'), None]]),
    dict(t='flip', x=1290, y=345, s=290, pages=[[0, '3 March']], at=a('a date', -0.3)),
    *[card(1000 + 290 * i, 660, ic, 165, at=a(ph, -0.2), sfx=sn([a(ph), 'card', 1])) for i, (ic, ph) in enumerate((('calendar', 'what day of'), ('foot', 'what she did'), ('news', 'in the news')))],
    small('The Day', 1000, 800, a('what day of'), 42), small('What She Did', 1290, 800, a('what she did'), 42), small('The News', 1580, 800, a('in the news'), 42),
    head('And There Are More Like Her!', a('found more')),
], **OUT)
a = A('S46')
scene('S46', [
    place('lab', 'window'),
    head('A Superpower!', a('superpower', -0.3), size=84, until=a("here's the twist", -0.1)), head("Here's the Twist", a("here's the twist"), 'flamingo', until=a('most of them', -0.1)), head('No Better Than Anyone Else!', a('most of them', 0.1), size=62, until=a('Their gift', -0.1)), head('Only for Their Own Lives', a('Their gift', 0.2)),
    card(1320, 470, 'star', 260, glow=1, at=a('superpower', -0.2), until=a('When scientists', 0.2)),
    dict(t='bar', x=1000, y=400, w=640, label='People Like Her', f=ramp(a('no better', -0.4), a('no better', 0.5), 0, 0.56), at=a('ordinary memory', -0.2)), dict(t='bar', x=1000, y=560, w=640, label='Everyone Else', color='aqua', f=ramp(a('no better', -0.2), a('no better', 0.7), 0, 0.56), at=a('ordinary memory')),
    dict(t='rect', x=1320, y=770, w=640, h=130, rx=20, fill='paper', at=a('a list of words', -0.3)), *[dict(t='text', s=w, x=1100 + i * 146, y=770, size=44, color='ink', at=a('a list of words', 0.12 * i), enter='fade') for i, w in enumerate(W6[:4])],
    ch('kiki', 640, G, 330, [[0, 'excited'], [a("here's the twist"), 'confused'], [a('ordinary memory'), 'thinking'], [a('no better'), 'sad'], [a('own lives', -0.4), 'happy']], pose=[[0, 'armsUp'], [a("here's the twist"), None]]),
], **OUT)
a = A('S47')
scene('S47', [
    place('lab', 'window'),
    *[card(820 + i * 250, 400, ic, 135, soft=ramp(a("They're rebuilt", -0.5 + 0.2 * i), a("They're rebuilt", 0.1 + 0.2 * i))) for i, ic in enumerate(['cake', 'dog', 'bike'])],
    card([[a('fake memories', -0.4), OFF_R], [a('they fell for', 0.2), 1570]], 400, 'puzzle', 135, at=a('fake memories', -0.4), glow=ramp(a('they fell for'), a('they fell for', 0.5)), sfx=sn([a('fake memories'), 'move', 2])), small('Fake!', 1560, 540, a('fake memories', 0.3), 52, 'flamingo'),
    head('They Fell for It Too', a('they fell for'), 'flamingo', until=a('So even', -0.1)), head('Not Replayed. Rebuilt!', a("aren't replayed", -0.2), size=78),
    ch('kiki', 640, G, 330, [[0, 'neutral'], [a('they fell for'), 'happy'], [a('So even'), 'thinking'], [a("They're rebuilt"), 'amazed']]),
], **OUT)
a = A('S48')
scene('S48', [
    place('ward'),
    tx('1953', 960, 130, 96, 'lemon', at=a('In 1953'), until=a('The surgeon', -0.1)), head('The Memory Centre: Removed', a('memory centre', -0.4), 'aqua', 62),
    ch('reggie', 640, G, 350, [[0, 'neutral'], [a('dangerous seizures'), 'worried'], [a('Reggie is'), 'happy'], [a('The surgeon'), 'neutral']], hat=False, at=a('a young man'), pose=[[0, None], [a('Reggie is'), 'wave'], [a('The surgeon'), None]]), name_tag('Henry Molaison', 640, 1015, at=a('Henry Molaison')),
    X('brain', 1040, 410, s=160, hipL=[[0, 0.9], [a('memory centre', 0.2), 0.9], [a('both sides'), 0]], hipR=[[0, 0.9], [a('both sides', -0.3), 0.9], [a('both sides', 0.5), 0]], at=a('brain operation', -0.2)),
], **OUT)
a = A('S49')
scene('S49', [
    place('ward', night=[[a('Every single', -1.2), 0], [a('Every single', 0), 1], [a('Every single', 1.2), 0], [1, 0]]),
    ch('reggie', 640, G, 350, [[0, 'neutral'], [a("couldn't make"), 'confused'], [a('in the present'), 'happy'], [a('from zero', -0.4), 'thinking']], hat=False),
    *[card([[a("couldn't make", 0.7 * i), OFF_R], [a("couldn't make", 0.7 * i + 1.5), 900]], 420 + 130 * (i % 2), ic, 135, crumble=ramp(a("couldn't make", 0.7 * i + 1.3), a("couldn't make", 0.7 * i + 2.8)), at=a("couldn't make", 0.7 * i), until=a("couldn't make", 0.7 * i + 2.9), nokey=True) for i, ic in enumerate(('cake', 'news', 'dog', 'photo', 'gift', 'car')) if a("couldn't make", 0.7 * i + 2.9) < a('in the present', -0.2)],
    dict(t='flip', x=1120, y=420, s=320, pages=[[0, 'Today'], [a('Every single', -0.2), 'Day 1'], [a('started from', -0.2), 'Day 1'], [a('from zero'), 'Day 1']], at=a('in the present', -0.6)),
    head('No New Memories', a("couldn't make", 0.1), 'flamingo', until=a('For more', -0.1)), head('Always Now', a('in the present', -0.2), size=88),
], **OUT)
a = A('S50')
scene('S50', [
    place('ward', 'window'),
    X('mirror', 1230, 560, s=165, draw=[[a('trace a star'), 0], [a('But day after', -0.1), 1], [a('But day after'), 1], [a('But day after', 0.02), 0], [a('better at it', 0.6), 1]], wob=[[0, 1.4], [a('But day after'), 1.4], [a('But day after', 0.02), 0.15]], at=a('trace a star', -0.6)),
    dict(t='flip', x=780, y=330, s=220, pages=[[0, 'Day 1'], [a('But day after', 0.2), 'Day 2'], [a('he got better'), 'Day 3'], [a('And every single'), 'Day 4']], at=a("That's really", -0.2)),
    head('Trace It in a Mirror', a('in a mirror', -0.3), until=a('But day after', -0.1)), head('Better Every Day!', a('he got better', -0.1), 'aqua', until=a('And every single', -0.1)), head('"I\'ve Never Done This Before"', a('he was sure', 0.1), size=62),
    ch('reggie', 640, G, 350, [[0, 'neutral'], [a("That's really"), 'worried'], [a('he got better'), 'proud'], [a('he was sure'), 'confused']], hat=False, pose=[[0, None], [a('trace a star'), 'point'], [a('he was sure'), 'shrug']]),
], **OUT)
a = A('S51')
scene('S51', [
    place('mind', 'cells'),
    X('brain', 960, 500, s=205, drawers=ramp(a('one system', -0.8), a('one system', 0.3)), lit=[ramp(a('that happened', -0.4), a('that happened')), ramp(a('one for facts', 0.2), a('one for facts', 0.6)), ramp(a('for skills'), a('for skills', 0.4))], at=a(0.1)),
    head("Memory Isn't Just One Thing", a("isn't just", -0.3)), ch('reggie', 400, G, 320, [[0, 'neutral'], [a('one system'), 'thinking'], [a('for skills'), 'proud']], hat=False),
], **OUT)

# ================================================================ 7. Memories That Lie
a = A('S52')
scene('S52', [
    place('mind'),
    *[card(x, y, ic, 170, crumble=ramp(a('that disappear', -0.3), a('that disappear', 1.0)) if i == 0 else 0, soft=0 if i == 0 else [[a("aren't safe", -0.2), 0], [a("aren't safe", 0.2), 1]]) for i, (x, y, ic) in enumerate(((700, 380, 'tuesday'), (960, 320, [[0, 'cake'], [a("aren't safe"), 'gift']]), (1220, 380, [[0, 'bike'], [a("aren't safe", 0.2), 'car']])))],
    head("The Ones You Keep Aren't Safe!", a('the ones you'), 'flamingo', 62), ch('ollie', 960, G, 320, [[0, 'neutral'], [a('that disappear'), 'sad'], [a('the ones you'), 'love'], [a("aren't safe"), 'shocked']], pose=[[0, None], [a('the ones you'), 'hug']]),
], **OUT)
CR = 980
CARS = lambda **k: [X('car', [[k['t0'], 640], [k['t1'], 838]] if 't0' in k else 838, 640, s=150, bump=ramp(k['t1'], min(1, k['t1'] + 0.04)) if 't1' in k else 0, ident='carA'), X('car', [[k['t0'], 1280], [k['t1'], 1082]] if 't0' in k else 1082, 640, s=150, flip=True, color='flamingo', bump=ramp(k['t1'], min(1, k['t1'] + 0.04)) if 't1' in k else 0, ident='carB')]
a = A('S53')
scene('S53', [
    place('cinema'), *CARS(t0=a('short films', -0.4), t1=a('car crashes', 0.3)),
    ch('tess', 420, G + 20, 300, [[0, 'neutral'], [a('played by'), 'happy'], [a('one simple'), 'thinking']], at=a('Elizabeth', 0.2), pose=[[0, None], [a('played by'), 'wave'], [a('How fast'), 'point']]), name_tag('Elizabeth Loftus', 420, 1035, at=a('Elizabeth')),
    ch('stella', 1500, G + 20, 300, [[0, 'neutral'], [a('played by'), 'happy'], [a('car crashes'), 'shocked']], at=a('John Palmer', 0.2), pose=[[0, None], [a('played by', 0.3), 'waveL']]), name_tag('John Palmer', 1500, 1035, at=a('John Palmer')),
    head('How Fast Were the Cars Going?', a('How fast', -0.1), size=62),
], **OUT)
a = A('S54')
scene('S54', [
    place('cinema'),
    X('speedo', 720, 560, s=100, k=ramp(a('Not "hit"', -0.3), a('Not "hit"', 0.6), 0, 0.5), at=a('for some people', -0.2)), tx('"Hit"', 720, 290, 72, 'paper', at=a('Not "hit"', -0.1)),
    X('speedo', 1200, 560, s=100, color='flamingo', k=[[a('"Smashed"'), 0], [a('"Smashed"', 0.6), 0.5], [a('going faster', -0.4), 0.5], [a('going faster', 0.4), 0.84]], at=a('one word', 0.0)), tx('"Smashed"', 1200, 290, 72, 'flamingo', at=a('"Smashed"', -0.1), sfx=sn([a('"Smashed"'), 'big', 2])),
    head('Same Film. One Word.', a('Same film', -0.2), size=76, x=960), ch('tess', 420, G + 20, 300, [[0, 'neutral'], [a('one word'), 'thinking'], [a('Same film', -0.3), 'proud']]), ch('stella', 1500, G + 20, 300, [[0, 'neutral'], [a('"Smashed"'), 'shocked'], [a('going faster'), 'amazed']]),
], **OUT)
a = A('S55')
scene('S55', [
    place('cinema'), *[dict(e, at=0) for e in CARS()],
    X('shards', 960, 690, k=ramp(a('put glass', -0.3), a('their memory', 0.2)), w=640, at=a('put glass', -0.3), sfx=sn([a('put glass'), 'appear', 3])),
    head('Did You See Broken Glass?', a('Did you see', -0.1), until=a('There was no', -0.1)), head('There Was None!', a('There was no', 0.1), 'aqua', until=a('But people', -0.1)), head('"Smashed": Twice as Many Said Yes', a('more than twice', -0.1), 'flamingo', 58),
    ch('tess', 420, G + 20, 300, [[0, 'neutral'], [a('Did you see'), 'thinking'], [a('more than twice'), 'amazed']]), ch('stella', 1500, G + 20, 300, [[0, 'neutral'], [a('There was no'), 'confused'], [a('twice as likely'), 'amazed']]),
], **OUT)
a = A('S56')
scene('S56', [
    place('mall'),
    ch('ollie', 960, G, 260, [[0, 'happy'], [a('being lost', -0.4), 'sad'], [a('But newer'), 'confused'], [a('Small details'), 'amazed']], hat=False, at=a('plant a whole', 0.3)),
    head('Can You Plant a Fake Memory?', a('plant a whole', -0.1), size=62, until=a('A famous', -0.1)), head('"Lost in the Mall" (1995)', a('A famous', 0.1), size=62, until=a('But newer', -0.1)), head('Much Harder Than We Thought', a('much harder', -0.2), 'aqua', 62, until=a('Small details', -0.1)), head('But Small Details Bend Easily', a('Small details', 0.1), size=62),
    card(960, 275, [[0, 'shirt-blue'], [a('bend easily'), 'shirt-red']], 125, at=a('Small details', -0.2), soft=ramp(a('bend easily', -0.3), a('bend easily'))),
], **OUT)
a = A('S57')
scene('S57', [
    place('mind', 'cells'),
    X('cabinet', 1510, 890, s=135, open=[[a('pulled up', -0.8), 0], [a('pulled up'), 1], [a('save it again', 0.2), 1], [a('save it again', 0.9), 0]], at=a(0.2)),
    card([[a('pulled up', -0.4), 1500], [a('pulled up', 0.8), 900], [a('save it again', -0.3), 900], [a('save it again', 0.7), 1500]], [[a('pulled up', -0.4), 590], [a('pulled up', 0.8), 420], [a('save it again', -0.3), 420], [a('save it again', 0.7), 610]], [[0, 'cake'], [a('goes soft', 0.8), 'gift']], [[a('pulled up', -0.4), 90], [a('pulled up', 0.8), 240], [a('save it again', -0.3), 240], [a('save it again', 0.7), 80]],
         soft=[[a('goes soft', -0.2), 0], [a('goes soft', 0.5), 1], [a('save it again', -0.3), 1], [a('save it again', 0.2), 0]], at=a('pulled up', -0.4), until=a('save it again', 0.9), ident='mem'),
    card(770, 430, 'cake', 170, at=a('slightly new', -0.8)), dict(t='arrow', x=920, y=430, dx=70, dy=0, color='lemon', w=12, at=a('slightly new', -0.4)), card(1140, 430, 'gift', 170, at=a('slightly new', -0.1), glow=1),
    head("Not a File You Open and Close", a("isn't a file", -0.1), 'paper', 62, until=a('Experiments', -0.1)), head('It Goes Soft', a('goes soft', -0.2), 'flamingo', 84, until=a('So every', -0.1)), head('A Slightly New Copy, Every Time', a('slightly new', -0.2), size=62),
    ch('ollie', 560, G, 310, [[0, 'neutral'], [a('goes soft'), 'amazed'], [a('slightly new'), 'worried']], pose=[[0, None], [a('pulled up'), 'reach'], [a('save it again'), None]]),
], **OUT)

# ================================================================ 8. The Doorway Effect
a = A('S58')
scene('S58', [
    place('flat', spoon=True),
    ch('ollie', [[a('stand up', -0.4), 420], [a('stand up', 0.4), 520], [a('and stop', -0.2), 1240]], G, 330, [[0, 'happy'], [a('and stop'), 'confused']], pose=[[0, None], [a('Why did you'), 'shrug']], entrance='none'),
    dict(t='text', s='?', x=1240, y=500, size=130, color='lemon', at=a('and stop', 0.2), enter='fade'), tx('Why Did I Come In Here?', 1480, 200, 54, 'lemon', at=a('Why did you', -0.1)),
], **OUT)
a = A('S59')
WK = (a('People carried', 0.3), a('through real', 0.6))
scene('S59', [
    place('flat'),
    ch('bo', 1540, G + 10, 250, [[0, 'neutral'], [a('forgot more'), 'amazed']], at=a('Gabriel', -0.2)), name_tag('Gabriel Radvansky', 1470, 1030, at=a('Gabriel')),
    ch('ollie', [[WK[0], 720], [WK[1], 1235]], G - 20, 280, [[0, 'happy'], [a('forgot more', -0.2), 'confused']], pose=[[0, None], [WK[0], 'reach'], [a('forgot more', -0.2), 'shrug']], at=0, entrance='none'),
    ch('kiki', [[WK[0], 180], [WK[1], 640]], G + 40, 280, [[0, 'happy'], [a('just as far'), 'proud']], pose=[[0, None], [WK[0], 'reach']], at=a('tested exactly', -0.3), entrance='none'),
    card([[WK[0], 720], [WK[1], 1235]], 540, 'bowl', 110, crumble=ramp(a('forgot more', -0.6), a('forgot more', 0.8)), at=a('People carried', -0.4)), card([[WK[0], 180], [WK[1], 640]], 600, 'bowl', 110, at=a('People carried', -0.3), glow=ramp(a('just as far', -0.2), a('just as far', 0.4))),
    tx('Through a Doorway', 1480, 190, 56, 'lemon', at=a('through a doorway', -0.2)), tx('Inside One Room', 560, 190, 56, 'lemon', at=a('inside one room', -0.4)),
], **OUT)
a = A('S60')
scene('S60', [
    place('flat', spoon=True, shut=ramp(a('files it away', -0.4), a('files it away', 0.6))),
    ch('ollie', 1240, G - 20, 320, [[0, 'thinking'], [a('starts a new'), 'happy'], [a('Not so great'), 'confused'], [a('the spoon', -0.1), 'shocked']], pose=[[0, None], [a('Not so great'), 'shrug']]),
    card([[a('closes one', -0.2), 640], [a('files it away', 0.4), 330]], [[a('closes one', -0.2), 480], [a('files it away', 0.4), 660]], 'bowl', [[a('closes one', -0.2), 200], [a('files it away', 0.4), 110]], at=a('closes one', -0.2), sfx=sn([a('files it away'), 'card', 2])),
    tx('End of a Chapter', 540, 200, 54, 'lemon', at=a('end of a chapter', -0.2)), tx('A New Scene', 1480, 170, 60, 'lemon', at=a('starts a new', -0.1), until=a('Not so great', -0.1)), tx('The Spoon!', 1480, 170, 76, 'flamingo', at=a('the spoon', -0.2)),
], **OUT)

# ================================================================ 9. Forgetting Is the Feature
a = A('S61')
scene('S61', [
    place('mind', '-'),
    X('brain', 330, 460, s=105, at=a('Plenty of', -0.3)), X('button', 750, 590, s=115, at=a('A delete', -0.3)), X('moon', 1170, 450, s=230, at=a('A clean-up', -0.3)), card(1590, 460, [[0, 'cake'], [a('when you use', -0.2), 'gift']], 190, soft=1, at=a('And memories', -0.3)),
    *[small(s, x, 680, a(p), 42) for s, x, p in (('Lots of Space', 330, 'Plenty of'), ('A Delete Button', 750, 'A delete'), ('A Nightly Clean-Up', 1170, 'A clean-up'), ('Changing Memories', 1590, 'And memories'))],
    head('Why Build a Brain Like That?', a('Why would', -0.1), size=76), ch('ollie', 960, G, 250, [[0, 'neutral'], [a('Why would'), 'thinking']], pose=[[0, None], [a('Why would'), 'chin']]),
], **OUT)
a = A('S62')
scene('S62', [
    place('park'),
    ch('tess', 500, G, 310, [[0, 'neutral'], [a('bold answer'), 'excited'], [a('good decisions'), 'proud']], at=a('two brain', -0.2), pose=[[0, None], [a('good decisions'), 'point']]), name_tag('Blake Richards', 500, 1020, at=a('Blake')), ch('stella', 1420, G, 310, [[0, 'neutral'], [a('good decisions'), 'happy']], at=a('Paul', -0.1), pose=[[0, None], [a('perfect record'), 'waveL']]), name_tag('Paul Frankland', 1420, 1020, at=a('Paul')),
    X('signpost', 960, 930, scale=1.25, k=ramp(a('in the future', -0.3), a('in the future', 0.3)), at=a('gave a bold', -0.2)),
    head('Memory Is for the Future!', a('help you make', 0.1), size=76),
], **OUT)
a = A('S63')
DC = ['tangerine', 'paper', 'grape', 'lemon', 'flamingo', 'cobalt', 'aqua', 'tangerine']
scene('S63', [
    place('park'),
    ch('ollie', 560, G, 320, [[0, 'happy'], [a('every detail'), 'thinking'], [a('Is it safe'), 'worried'], [a('gets lost'), 'confused'], [a('keeps the pattern'), 'happy'], [a('Probably fine'), 'excited']], pose=[[0, None], [a('Probably fine'), 'wave']]),
    *[X('dog', 760 + (i % 4) * 270, 290 + (i // 4) * 170, s=66, color=c, at=a('every detail', 0.12 * i), until=a('A useful', 0.1), nokey=True) for i, c in enumerate(DC)],
    X('dog', [[a('a new dog', -0.6), 2160], [a('walks in', 0.7), 1240]], 860, s=150, flip=True, walk=[[a('a new dog', -0.6), 1], [a('walks in', 0.6), 1], [a('walks in', 0.9), 0]], wag=1, at=a('a new dog', -0.6)),
    small('Wagging Tail', 1500, 540, a('Wagging', -0.1), 54), small('Relaxed Body', 1040, 540, a('Relaxed', -0.1), 54), head('Too Many Details!', a('gets lost', -0.2), 'flamingo', until=a('A useful', -0.1)), head('Keep the Pattern', a('keeps the pattern', -0.2), until=a('Probably', -0.1)), head('Probably Fine!', a('Probably', -0.1), size=88),
], **OUT)
a = A('S64')
scene('S64', [
    place('lab', '-'),
    X('fit', 1040, 560, scale=1.08, heart=ramp(a('learns its', -0.2), a('by heart', 0.7)), fresh=ramp(a('anything new', -0.4), a('anything new', 0.2)), fade=ramp(a('So engineers', 0.3), a('forget a little')), calm=ramp(a('forget a little', -0.4), a('forget a little', 0.9)), at=a(0.2)),
    head('AI Has the Same Problem', a('Artificial', 0.2), until=a('A computer', -0.1)), head('Learned by Heart: Misses the New Dot', a('by heart', -0.1), 'flamingo', 56, until=a('So engineers', -0.1)), head('Forget a Little, Learn Better', a('forget a little', -0.2), 'aqua'),
    ch('ollie', 200, G, 250, [[0, 'neutral'], [a('gets bad'), 'confused'], [a('forget a little'), 'happy'], [a('And your brain'), 'amazed']], at=a('A computer')),
], **OUT)
a = A('S65')
scene('S65', [
    place('mind'),
    ch('bo', 960, G, 320, [[0, 'neutral'], [a('Without'), 'proud']], at=a('Oliver', -0.2), pose=[[0, None], [a('Without'), 'wide']]), name_tag('Oliver Hardt', 960, 1015, at=a('Oliver')),
    *[card(x, y, ic, 140, at=a(0.3 + 0.2 * i), until=a('Without', -0.1)) for i, (x, y, ic) in enumerate(((720, 380, 'cake'), (960, 320, 'photo'), (1200, 380, 'dog')))],
    dict(t='text', s='"Without Forgetting,\nWe Would Have\nNo Memory at All!"', x=960, y=350, size=72, color='lemon', at=a('Without', -0.2)),
], **OUT)
a = A('S66')
scene('S66', [
    place('home', 'window', 'frames', 'plant'),
    card(960, [[0, 480], [a('let it go'), 480], [a.end, 400]], 'tuesday', 260, crumble=ramp(a('let it go', -0.1), a('let it go', 2.6)), at=a('that Tuesday', -0.6)),
    ch('ollie', 620, G, 340, [[0, 'neutral'], [a("didn't lose"), 'thinking'], [a('let it go'), 'happy'], [a('what matters', -0.3), 'love']], at=a(0.1), pose=[[0, None], [a('let it go', -0.3), 'reach'], [a('what matters', -0.4), 'hug']]),
    head('It Let It Go', a('let it go', -0.1), until=a('so you could', -0.1)), head('So You Keep What Matters', a('so you could', 0.1)),
], **OUT)

# ================================================================ 10. Keep What Matters
a = A('S67')
scene('S67', [
    place('home', 'window', 'plant'),
    head('1. Bring Them Back', a('Number one', 0.1), size=80),
    ch('ollie', 960, G, 320, [[0, 'happy'], [a('tell the story'), 'excited'], [a('Test yourself'), 'thinking']], at=a(0.2), pose=[[0, None], [a('tell the story'), 'wide'], [a('Test yourself'), 'chin']]), ch('bo', 560, G, 300, [[0, 'happy'], [a('tell the story'), 'excited']], at=a('the diary')), ch('kiki', 1360, G, 300, [[0, 'happy'], [a('tell the story'), 'love']], at=a('talked about', -0.2)),
    X('diary', 1050, 430, s=170, open=ramp(a('the diary'), a('the diary', 0.8)), at=a('the diary', -0.3), until=a('So tell', -0.1)),
    *[card(690 + 270 * i, 420, ic, 150, at=a(p, -0.2), glow=ramp(a(p), a(p, 0.5)), sfx=sn([a(p), 'card', 1])) for i, (ic, p) in enumerate((('speech', 'tell the story'), ('photo', 'Look at the photo'), ('exam', 'Test yourself')))],
], **OUT)
a = A('S68')
TR = a('And number three', -0.2)
scene('S68', [
    place('home', 'window', 'plant', night=[[0, 0], [a('Number two'), 0], [a('sleep!', 0.8), 1], [TR, 1], [min(1, TR + 1.2 / a.sec), 0]]),
    head('2. Sleep', a('sleep!', -0.2), 'aqua', 88, until=TR), X('moon', 960, 430, s=260, at=a('sleep!', -0.1), until=TR),
    head("3. Don't Trust Every Detail", min(1, TR + 0.4 / a.sec), size=66, until=a('If something', -0.1)), head('Write It Down!', a('write it down', -0.3), size=88),
    card(1230, 430, [[0, 'shirt-blue'], [a('every little', 0.2), 'shirt-red']], 220, soft=1, at=a("don't trust"), until=a('If something')), X('diary', 1370, 560, s=225, open=ramp(a('write it down', -0.7), a.end), at=a('If something', 0.1)),
    ch('ollie', 700, G, 320, [[0, 'happy'], [a('sleep!', 0.4), 'tired'], [TR, 'neutral'], [a('every little'), 'confused'], [a('write it down', -0.3), 'happy']], pose=[[0, None], [a('write it down', -0.3), 'point']]),
], **OUT)
a = A('S69')
scene('S69', [
    place('cinema', sx=960, sy=470, sw=1500, sh=420, show=0),
    X('film', 960, 470, scale=0.98, n=9, snip=ramp(a('cutting thousands', 0.2), a('cutting room', 1.0)), at=a('film editor', -0.8), sfx=sn([a('cutting thousands'), 'stretch', 2])),
    head('Not a Camera. A Film Editor!', a('film editor', -0.2), size=66, until=a("And that's", -0.1)), head('Think. Learn. Move Forward.', a('think, learn', -0.1), size=72),
    ch('ollie', 960, G + 20, 290, [[0, 'neutral'], [a('about you', -0.4), 'proud'], [a('cutting room'), 'amazed'], [a('think, learn'), 'excited']]),
], **OUT)
end_screen('S70')

# ---------------------------------------------------------------- finishing
for i, s in enumerate(sk.S):
    s['els'] = [e for e in s['els'] if e]
    for e in s['els']:
        for k in ('sfx', 'from_', 'x_'):
            if k in e and not e[k]: e.pop(k)
FIRST = {s['id'] for s in sk.S if sk.WIN[s['id']]['first']}
for prev, cur in zip(sk.S, sk.S[1:]):                # a new place opens like an iris, on top of the old one, out of whoever carries over
    if cur['id'] in FIRST: continue
    po = next((e for e in prev['els'] if e.get('ident', '').startswith('place-')), None); pn = next((e for e in cur['els'] if e.get('ident', '').startswith('place-')), None)
    if not po or not pn: continue
    if po['ident'] == pn['ident']:
        if po.get('items') != pn.get('items') and 'items' in po and 'items' in pn: pn['was'] = po['items']; pn['swap'] = [[0, 0], [round(0.9 / sk.secs(cur['id']), 4), 1]]
        continue
    c = A(cur['id']).c
    who = {e.get('who') for e in prev['els'] if e['t'] == 'char'}
    m = next((e for e in cur['els'] if e['t'] == 'char' and e['who'] in who), None)
    if m: pn['from'] = [round(keys(m['x'])[0][1]), round(keys(m['y'])[0][1] - keys(m['h'])[0][1] * 0.5)]
    f = 1 / sk.secs(cur['id'])
    old = {k: (v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) and k != 'items' else v) for k, v in po.items() if k not in ('from', 'at')}
    old['until'] = round(1.9 * f, 4); pn['at'] = round(0.1 * f, 4)
    cur['els'].insert(0, old)
for s in sk.S:                                        # nothing may arrive on the last word, where nobody can see it
    last = 1 - 1.5 / sk.secs(s['id'])
    for e in s['els']:
        if e['t'] == 'text' and isinstance(e.get('at'), (int, float)) and e['at'] > last > 0.3: e['at'] = round(last, 4)
finish_checked(expect=[f'S{i:02d}' for i in range(1, 71)])
