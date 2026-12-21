"""Writes scenes.json for video 006 (why your brain deletes most of your life).

Run: python3 videos/006-brain-deletes-your-life/make_scenes.py
Uses the shared scene kit (tools/scenekit/scenekit.py). The scene list follows screenplay.md
(S01..S70). Times inside a scene are fractions of the scene. Actions land on the narrator's
words: A('phrase') is the scene fraction at which that phrase is spoken (estimated inside its
sentence from the sentence timing), so timing follows the narration when it is regenerated.
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
import scenekit
from scenekit import *
init(__file__)
scenekit.KEEP.update({'AI': 'AI', 'AI:': 'AI:', 'MIT': 'MIT', 'AJ': 'AJ', 'TUESDAY': 'Tuesday', 'UC': 'UC'})


# ---------------- video 006 helpers ----------------
def plain(s, x=960, y=130, size=40, color='paper', **k): return dict(t='text', s=s, x=x, y=y, size=size, color=color, font='body', **k)
def card(x, y, ic='tuesday', s=100, **k):
    d = dict(t='x006_card', x=x, y=y, icon=ic, s=s); d.update(k); return d
def tag_year(s, at=0): return dict(t='text', s=s, x=1740, y=90, size=50, color='lemon', at=at)
def desk(x=1450, at=0, **k):
    return [dict(t='rect', x=x - 150, y=872, w=20, h=120, rx=6, fill='deep', at=at, ident='desk-legL', **k),
            dict(t='rect', x=x + 150, y=872, w=20, h=120, rx=6, fill='deep', at=at, ident='desk-legR', **k),
            dict(t='rect', x=x, y=806, w=420, h=28, rx=8, fill='tangerine', at=at, ident='desk-top', **k)]
def ramp(a, b, v0=0, v1=1): return [[a, v0], [b, v1]]
_stamp = stamp
def stamp(s, x=960, y=420, at=0.3, color='flamingo', size=110): return _stamp(s, x, y, at, color, size)

PARA = {p['scene']: p for p in scenekit.TIMING['paragraphs']}


def word_sec(sid, phrase, which=0):
    """Seconds after the scene's narration starts at which `phrase` is spoken (estimated by
    character position inside its sentence)."""
    p = PARA[sid]; hits = []
    for s in p['sentences']:
        txt = s['text']
        for m in re.finditer(re.escape(phrase), txt, re.I):
            f = m.start() / max(1, len(txt))
            hits.append(s['start'] + f * (s['end'] - s['start']) - p['start'])
    if not hits:
        raise KeyError(f'{sid}: phrase not found: {phrase!r}')
    return hits[min(which, len(hits) - 1)]


LATE = []


def at_words(sid):
    c = cue(sid)
    w = scenekit.WIN[sid]; n = max(1, w['len'] - w['start_at'])
    def A(phrase, d=0.0, which=0):
        sec = word_sec(sid, phrase, which) + d
        raw = (w['speech'] + sec * scenekit.FPS - w['start_at']) / n
        if raw > 1.0: LATE.append(f'{sid} {phrase!r}{d:+} is {(raw - 1) * n / scenekit.FPS:.2f} s after the scene ends')
        return c(sec)
    return c, A


OFF_L, OFF_R = -220, 2140   # just off stage
G = 930                     # ground line (feet)

# ======================= 1. Hook =======================
c, A = at_words('S01')
scene('S01', [
    tx('What Did You Do on a Tuesday,\n3 Years Ago?', 960, 220, 88, 'paper'),
    dict(t='x006_card', x=1350, y=[[0, -150], [A('Tuesday', 0.2), 560]], icon='calendar', icon2='', text='Tuesday', s=170, enter='fade'),
    tx('Not a Birthday', 520, 560, 50, 'lemon', at=A('Not a birthday')),
    tx('Not a Holiday', 520, 650, 50, 'lemon', at=A('Not a holiday')),
])

c, A = at_words('S02')
scene('S02', [
    dict(t='x006_card', x=1350, y=560, icon='calendar', text='Tuesday', s=170, soft=[[A('Nothing'), 0], [A('Nothing', 0.4), 0.6], [1, 0.2]]),
    ch('ollie', [[0, OFF_L], [A('Ollie', 1.6), 820]], G, 320, [[0, 'happy'], [A('trying'), 'thinking'], [A('Nothing'), 'confused']],
       pose=[[0, None], [A('really trying'), 'chin'], [A('Nothing'), 'shrug']], look=None),
])

c, A = at_words('S03')
vign = ['alarm', 'bowl', 'chat', 'laugh']
scene('S03', [
    dict(t='x006_card', x=1350, y=560, s=[[0, 170], [A('That day', -0.5), 260]],
         icon=[[0, 'calendar'], [A('woke up'), 'alarm'], [A('you ate'), 'bowl'], [A('talked'), 'chat'], [A('laughed'), 'laugh']],
         text='Tuesday', fade=ramp(A('just gone', -0.9), A('just gone', -0.2)), crumble=ramp(A('just gone', -0.2), 1.0)),
    ch('ollie', 820, G, 320, [[0, 'confused'], [A('Almost nobody'), 'neutral'], [A('strange part'), 'thinking'], [A('laughed'), 'happy'], [A('gone'), 'shocked']]),
])

c, A = at_words('S04')
scene('S04', [
    dict(t='x006_dots', x=1060, y=470, cols=70, rows=34, gap=19, r=5, grow=ramp(0, A('twenty-nine thousand', 1.2)),
         dim=ramp(A('tiny fraction'), A('tiny fraction', 1.5)), keep=0.025),
    counter(0, 29000, 1060, 110, suffix=' days', at=A('eighty', 0.2), secs=2.4, size=84),
    badge(1500, 110, at=A('twenty-nine thousand', 1.4)),
    tx('Illustration, Not Data', 1060, 860, 40, 'paper', at=A('tiny fraction')),
    ch('ollie', [[0, 820], [A('it\'s not one day', 0.4), 230]], G, 300, [[0, 'shocked'], [A('tiny fraction'), 'worried'], [A('disappeared'), 'sad']]),
])

c, A = at_words('S05')
scene('S05', [
    *[dict(t='rect', x=px, y=470, w=500, h=600, rx=36, fill='grid', stroke=sc, sw=5, o=0.9, at=A(ph, -0.5)) for px, sc, ph in
      [(380, 'grape', 'a man'), (960, 'lemon', 'a woman'), (1540, 'tangerine', 'fruit fly')]],
    tx("Couldn't Forget", 380, 225, 40, 'paper', at=A('a man', 0.3)),
    tx('Remembers Every Day', 960, 225, 40, 'paper', at=A('a woman', 0.3)),
    tx('Explains Why We Forget', 1540, 225, 40, 'paper', at=A('fruit fly', 0.3)),
    ch('bo', [[A('a man', -1.4), OFF_L], [A('a man', 0.2), 380]], G, 300, [[0, 'neutral'], [A("couldn't forget"), 'worried']]),
    *[dict(t='text', s=wd, x=380 + dx, y=dy, size=40, color='lemon', at=A("couldn't forget", 0.2 + i * 0.15), enter='fade')
      for i, (wd, dx, dy) in enumerate([('dog', -150, 320), ('red', -40, 300), ('42', 80, 320), ('sky', 160, 380), ('map', -120, 400), ('7', 30, 390)])],
    ch('kiki', [[A('a woman', -1.8), OFF_R], [A('a woman', 0.2), 960]], G, 300, [[0, 'happy'], [A('almost every day'), 'excited']]),
    dict(t='flip', x=960, y=370, pages=[[A('a woman'), 'Mon'], [A('almost every day'), 'Tue'], [A('almost every day', 0.6), 'Wed'], [A('of her life'), 'Thu']], at=A('a woman', 0.3)),
    dict(t='x006_fly', x=[[A('fruit fly', -0.4), 2000], [A('fruit fly', 1.2), 1540], [1, 1520]], y=[[A('fruit fly', -0.4), 200], [A('fruit fly', 1.2), 420], [1, 400]], s=200, at=A('fruit fly', -0.4), enter='fade'),
    dict(t='x006_brain', x=1540, y=640, s=55, button=ramp(A('explain'), A('explain', 0.6)), at=A('explain', -0.4), enter='fade'),
])

c, A = at_words('S06')
scene('S06', [
    dict(t='x006_brain', x=1000, y=560, s=[[0, 60], [A('broken brain'), 150]], button=ramp(A('delete button', -0.3), A('delete button', 0.6)),
         press=[[A('presses it', 0.6), 0], [A('presses it', 0.9), 1], [A('every single day', 0.6), 0]], hip=0.4),
    *[card([[A('on purpose', i * 0.3), 1000], [A('on purpose', 1.4 + i * 0.3), tx_]], [[A('on purpose', i * 0.3), 560], [A('on purpose', 1.4 + i * 0.3), ty_]], ic, 90,
           crumble=ramp(A('every single day', 0.1 + i * 0.25), A('every single day', 1.7 + i * 0.25)), at=A('on purpose', i * 0.3), enter='fade')
      for i, (tx_, ty_, ic) in enumerate([(560, 380, 'bowl'), (1450, 300, 'car'), (1480, 560, 'news')])],
    ch('ollie', [[0, 230], [A('presses it', -1.2), 640]], G, 300, [[0, 'neutral'], [A('on purpose'), 'thinking'], [A('presses it'), 'excited'], [A('a lot worse'), 'happy']],
       pose=[[0, None], [A('presses it', -0.1), 'reach'], [A('presses it', 1.2), None], [A('a lot worse'), 'wave']]),
])

# ======================= 2. The Great Vanishing =======================
c, A = at_words('S07')
scene('S07', [
    tx('How Fast Do We Forget?', 960, 140, 70, 'paper'),
    tag_year('1880s', at=A('1880s')),
    *desk(1450, at=A('decided', -0.4)),
    icon('notebook', 1450, 740, 110, at=A('find out')),
    ch('reggie', [[A('German', -1.2), OFF_L], [A('Hermann', 0.6), 1000]], G, 340, [[0, 'neutral'], [A('only test subject'), 'thinking'], [A('Himself'), 'proud']], hat=False,
       pose=[[0, None], [A('Himself'), 'hips'], [A('Reggie is playing'), None]]),
    tx('The Only Test Subject He Trusted:', 960, 330, 48, 'lemon', at=A('only test subject')),
    dict(t='arrow', x=1000, y=400, dx=0, dy=130, color='lemon', w=10, at=A('Himself', -0.1)),
    name_tag('as Hermann Ebbinghaus', 1000, 1010, at=A('Reggie is playing')),
])

c, A = at_words('S08')
SYL = ['Dax', 'Bok', 'Yat', 'Zof', 'Kip', 'Mib', 'Tep', 'Lun', 'Gax', 'Vor', 'Nid', 'Sul']
scene('S08', [
    tx('Nonsense Syllables', 960, 140, 64, 'paper'),
    *desk(1450),
    icon('notebook', 1450, 740, 110),
    dict(t='rect', x=520, y=600, w=520, h=600, rx=24, fill='paper', at=A('made up', -0.4), ident='list'),
    tx('List 1', 520, 350, 44, 'ink', at=A('made up')),
    *[dict(t='text', s=w_, x=400 + (i % 3) * 120, y=[[A(w_.lower(), -0.3), 300], [A(w_.lower(), 0.3), 440]], size=50, color='ink', at=A(w_.lower(), -0.3), enter='fade')
      for i, w_ in enumerate(SYL[:3])],
    *[dict(t='text', s=w_, x=400 + (i % 3) * 120, y=440 + (i // 3) * 80, size=50, color='ink', at=A('learned a list', 0.2 + (i - 3) * 0.18), enter='fade')
      for i, w_ in enumerate(SYL) if i >= 3],
    dict(t='circle', x=1300, y=400, r=60, fill='grid', at=A('nothing had any meaning', -0.2), until=A('help him', 0.8)),
    dict(t='icon', k='cross', x=1300, y=400, s=110, at=A('nothing had any meaning'), until=A('help him', 0.8)),
    stamp('Perfect!', 520, 760, at=A('perfectly'), color='aqua', size=80),
    ch('reggie', 1000, G, 340, [[0, 'thinking'], [A('learned a list'), 'neutral'], [A('perfectly'), 'happy']], hat=False,
       pose=[[0, None], [A('made up'), 'pointL'], [A('learned a list'), None], [A('perfectly'), 'armsUp']]),
])

c, A = at_words('S09')
scene('S09', [
    *desk(1450),
    icon('notebook', 1450, 740, 110),
    ch('reggie', 1000, G, 340, [[0, 'neutral'], [A('waited'), 'thinking'], [A('same list again'), 'neutral'], [A('saved'), 'happy']], hat=False),
    dict(t='clock', x=520, y=330, r=110, rate=[[0, 1], [A('waited'), 1], [A('waited', 0.3), 8], [A('later'), 8], [A('later', 0.4), 1]]),
    dict(t='bar', x=240, y=620, w=600, label='First Time', f=ramp(A('learned the same', -0.2), A('learned the same', 0.8))),
    dict(t='bar', x=240, y=740, w=600, label='Second Time', color='aqua', f=ramp(A('again'), A('again', 0.8), 0, 0.42), at=A('again', -0.2)),
    tx('Effort Saved', 540, 860, 44, 'lemon', at=A('saved')),
])

c, A = at_words('S10')
scene('S10', [
    dict(t='x006_curve', x=960, y=520, w=1100, h=480, n=[[0, 0], [A('twenty minutes'), 0], [A('fifty-eight', 0.3), 1], [A('one hour'), 1], [A('forty-four', 0.3), 2],
                                                          [A('a day'), 2], [A('a third', 0.3), 3], [A('a month'), 3], [A('twenty-one', 0.3), 4]], draw=0),
    tx('Effort Saved When Relearning', 960, 120, 56, 'paper'),
    cap('Ebbinghaus (1885), in Murre & Dros, PLOS ONE 2015', at=A('Here\'s what', 0.5)),
])

c, A = at_words('S11')
scene('S11', [
    dict(t='x006_curve', x=960, y=520, w=1100, h=480, n=4, draw=ramp(A('Put those'), A('graph', 0.8))),
    tx('The Forgetting Curve', 960, 120, 76, 'lemon', at=A('forgetting curve')),
    ch('reggie', 1700, G, 300, [[0, 'neutral'], [A('forgetting curve'), 'happy'], [A('drops like a cliff'), 'shocked'], [A('flattens'), 'thinking']], hat=False,
       pose=[[0, None], [A('forgetting curve'), 'pointL'], [A('drops like a cliff', 1.0), None]], entrance='walk'),
])

c, A = at_words('S12')
scene('S12', [
    dict(t='x006_curve', x=960, y=600, w=900, h=360, n=4, draw=1, glow=ramp(A('shape is real'), A('shape is real', 0.6))),
    tx('"You Forget Half of Everything in an Hour"', 960, 200, 54, 'paper', until=A('He measured', 1.8)),
    stamp('Myth', 1600, 330, at=A('not what he measured')),
    tx('Effort Saved When Relearning', 960, 200, 56, 'aqua', at=A('He measured', 2.0)),
    ch('reggie', 1700, G, 300, [[0, 'neutral'], [A('a myth'), 'confused'], [A('shape is real'), 'happy']], hat=False,
       pose=[[0, None], [A('a myth'), 'shrug'], [A('He measured'), None], [A('shape is real'), 'pointL']]),
])

c, A = at_words('S13')
scene('S13', [
    tx('Real Life', 960, 140, 76, 'paper'),
    ch('bo', [[0, OFF_L], [A('Meet Gert', 1.5), 480]], G, 340, [[0, 'happy'], [A('twenty-four years'), 'neutral'], [A('opened it'), 'amazed']]),
    name_tag('as Gert Storms', 480, 1010, at=A('played by Bo')),
    dict(t='x006_diary', x=[[0, OFF_L + 100], [A('Meet Gert', 1.5), 800]], y=730, s=160, text='Diary', riffle=ramp(A('twenty-four years'), A('twenty-four years', 1.4)),
         open=ramp(A('2021'), A('2021', 0.8))),
    counter(0, 24, 800, 500, suffix=' years', at=A('twenty-four years'), secs=1.6, size=70),
    dict(t='x006_dots', x=1330, y=500, cols=26, rows=18, gap=28, r=9, grow=ramp(A('two thousand'), A('events', 0.8, 1)), at=A('two thousand', -0.2)),
    cap('Storms, Journal of Cognition 2024', at=A('Meet Gert')),
])

c, A = at_words('S14')
scene('S14', [
    dict(t='x006_dots', x=1330, y=500, cols=26, rows=18, gap=28, r=9, lit=ramp(A('sixty-four'), A('sixty-four', 1.2), 0, 0.64)),
    tx('Remembered: 64%', 1330, 130, 64, 'lemon', at=A('sixty-four')),
    tx('Moments He Chose to Save', 520, 360, 44, 'paper', at=A('important enough')),
    ch('bo', 480, G, 340, [[0, 'neutral'], [A('sixty-four'), 'amazed']]),
    dict(t='x006_diary', x=800, y=730, s=160, open=1),
])

c, A = at_words('S15')
scene('S15', [
    dict(t='x006_dots', x=1330, y=500, cols=26, rows=18, gap=28, r=9, lit=0.64, dim=ramp(A('were gone', -0.6), A('were gone', 0.8)), keep='lit'),
    tx('Gone: More Than 1 in 3', 1330, 130, 60, 'flamingo', at=A('one in three')),
    dict(t='flip', x=820, y=430, pages=[[A('exact date'), '?'], [A('two percent'), '2%']], at=A('exact date', -0.3)),
    tx('Exact Date', 820, 300, 40, 'paper', at=A('exact date')),
    ch('bo', 480, G, 340, [[0, 'sad'], [A('exact date'), 'confused']]),
    dict(t='x006_diary', x=800, y=730, s=160, open=1),
])

c, A = at_words('S16')
scene('S16', [
    *[card(1180 + (i % 3) * 200, 380 + (i // 3) * 160, ic, 90, glow=ramp(A('talked about', 0.2 * i), A('talked about', 0.2 * i + 0.6)), at=0)
      for i, ic in enumerate(['speech', 'photo', 'cake', 'chat', 'bike', 'dog'])],
    dict(t='rect', x=460, y=420, w=420, h=300, rx=18, fill='tangerine', at=A('Keep that in mind', -0.4)),
    tx('Comes Back Later', 460, 250, 44, 'lemon', at=A('Keep that in mind', -0.2)),
    card([[A('Keep that'), 1180], [A('Keep that', 0.9), 460]], [[A('Keep that'), 380], [A('Keep that', 0.9), 420]], 'speech', 110, at=A('Keep that'), glow=1),
    tx('Best Predictor: Thinking or\nTalking About It Again', 1380, 760, 46, 'paper', at=A('thought about it')),
    ch('bo', [[0, 520], [A('Keep that', -0.6), 760]], G, 320, [[0, 'thinking'], [A('Not how'), 'neutral'], [A('thought about'), 'happy'], [A('comes back'), 'excited']],
       pose=[[0, None], [A('Keep that'), 'point'], [A('comes back'), None]]),
])

# ======================= 3. The Missing First Chapter =======================
c, A = at_words('S17')
scene('S17', [
    dict(t='rect', x=412, y=760, w=560, h=120, rx=40, fill='grid', o=0.85, at=A('earliest memory')),
    tx('Childhood Amnesia', 412, 560, 50, 'paper', at=A('childhood amnesia')),
    dict(t='circle', x=675, y=760, r=18, fill='lemon', at=A('three and a half', -0.6)),
    tx('Age 3 to 3.5: First Memories', 1180, 660, 44, 'lemon', at=A('three and a half')),
    *[tx(str(a), 0 + 150 + a * 150, 830, 36, 'paper', at=0) for a in range(0, 11)],
    dict(t='line', x=150, y=760, dx=1500, dy=0, color='paper', w=6),
    ch('ollie', [[0, 1700], [A('all the way back', 0.5), 1200], [A('basically blank', -0.3), 420]], 760,
       [[0, 300], [A('all the way back', 0.5), 220], [A('basically blank', -0.3), 150]], [[0, 'happy'], [A('earliest memory'), 'thinking'], [A('basically blank'), 'confused']], hat=False),
    cap('Akhtar et al., Psychological Science 2018', at=A('three, or')),
])

c, A = at_words('S18')
scene('S18', [
    ch('kiki', [[0, OFF_L], [A('remember being a baby', -0.4), 300]], G, 300, [[0, 'happy'], [A('remember being a baby'), 'excited'], [A('thirty-nine'), 'amazed']]),
    dict(t='bubble', x=360, y=430, w=460, h=230, at=A('remember being a baby')),
    tx('I Remember\nBeing a Baby!', 360, 410, 44, 'lemon', at=A('remember being a baby', 0.2)),
    tag_year('2018', at=A('2018')),
    dict(t='x006_dots', x=1180, y=560, cols=44, rows=20, gap=28, r=9, mixed=True, grow=ramp(A('six thousand', -0.6), A('six thousand', 1.5)),
         lit=ramp(A('thirty-nine'), A('thirty-nine', 1.2), 0, 0.39), at=A('six thousand', -0.6)),
    counter(0, 6641, 1180, 190, suffix=' People', at=A('six thousand', -0.4), secs=1.8, size=72),
    tx('39%: Age 2 or Younger', 1180, 900, 56, 'lemon', at=A('thirty-nine')),
    cap('Akhtar et al., Psychological Science 2018', at=A('2018')),
])

c, A = at_words('S19')
scene('S19', [
    tx('Probably Fictional', 960, 150, 72, 'flamingo', at=A('probably fictional')),
    dict(t='bubble', x=360, y=430, w=420, h=300, until=A('built later', -0.2)),
    card(360, 410, 'cake', 150, text='Age 1?', soft=[[0, 0], [A('probably fictional'), 0], [A('probably fictional', 0.5), 1]], until=A('built later', -0.2)),
    stamp('Real?', 560, 560, at=A('really believed'), color='lemon', size=60),
    card(960, 500, 'photo', [[0, 80], [A('stitched', 0.4), 240]], fade=[[0, 0.6], [A('feels real', -0.4), 0]], glow=ramp(A('feels real'), A('feels real', 0.6)), at=A('built later'), enter='fade'),
    card([[A('photos'), 520], [A('stitched'), 900]], [[A('photos'), 360], [A('stitched'), 470]], 'photo', 130, at=A('photos'), until=A('stitched', 0.5)),
    card([[A('family stories'), 1420], [A('stitched'), 1020]], [[A('family stories'), 360], [A('stitched'), 470]], 'speech', 130, at=A('family stories'), until=A('stitched', 0.5)),
    card([[A('fragments'), 960], [A('stitched'), 960]], [[A('fragments'), 800], [A('stitched'), 560]], 'puzzle', 130, at=A('fragments'), until=A('stitched', 0.5)),
    ch('kiki', 300, G, 300, [[0, 'confused'], [A('Not lies'), 'neutral'], [A('really believed'), 'happy'], [A('feels real'), 'amazed']], pose=[[0, None], [A('really believed'), 'hug'], [A('built later'), None]]),
    ch('stella', [[A('researchers', -1.4), OFF_R], [A('researchers', 0.2), 1620]], G, 320, [[0, 'neutral'], [A('probably fictional'), 'thinking'], [A('stitched'), 'happy']],
       pose=[[0, None], [A('stitched'), 'pointL'], [A('feels real'), None]]),
])

c, A = at_words('S20')
scene('S20', [
    tx('The Big Question', 960, 140, 66, 'paper'),
    dict(t='rect', x=500, y=500, w=500, h=420, rx=30, fill='grid', stroke='paper', sw=6, at=A('just not make', -0.4)),
    tx('Never Stored?', 500, 250, 52, 'paper', at=A('just not make')),
    card(500, 500, 'question', 170, fade=0.85, at=A('not make memories'), enter='fade'),
    dict(t='rect', x=1420, y=500, w=500, h=420, rx=30, fill='grid', stroke='lemon', sw=6, at=A('Or do they', -0.3)),
    tx('Stored, Then Lost?', 1420, 250, 52, 'lemon', at=A('Or do they')),
    card(1420, [[A('make them', -0.2), 300], [A('make them', 0.5), 500]], 'cake', 170, at=A('make them', -0.2), fade=ramp(A('lose them'), A('lose them', 0.8), 0, 0.85)),
    ch('ollie', [[0, OFF_L], [A('big question'), 960]], G, 300, [[0, 'thinking'], [A('Or do they'), 'confused']], hat=False,
       pose=[[0, None], [A('just not make'), 'pointL'], [A('Or do they'), 'point'], [A('lose them', 0.8), None]]),
])

c, A = at_words('S21')
scene('S21', [
    tag_year('2025', at=A('2025')),
    tx('Yale', 1250, 250, 60, 'paper', at=A('Yale')),
    dict(t='x006_scanner', x=1250, y=600, s=190, at=0),
    *[ch(w, [[A('twenty-six', -0.6 + i * 0.2), OFF_L], [A('twenty-six', 1.0 + i * 0.2), 150 + i * 130]], G, 190, 'happy', hat=False, at=A('twenty-six', -0.6 + i * 0.2))
      for i, w in enumerate(['kiki', 'bo', 'tess', 'reggie'])],
    ch('ollie', [[A('twenty-six', -0.6), OFF_L], [A('twenty-six', 1.2), 700], [A('brain scanner', -0.4), 700], [A('brain scanner', 0.8), 1080], [A('awake'), 1160]],
       [[0, G], [A('brain scanner', -0.4), G], [A('brain scanner', 0.8), 700], [A('awake'), 700]], 190,
       [[0, 'happy'], [A('awake'), 'amazed']], hat=False, at=A('twenty-six', -0.6)),
    counter(0, 26, 520, 330, suffix=' Babies', at=A('twenty-six'), secs=1.2, size=72),
    tx('4 Months to 2 Years, Awake', 520, 430, 42, 'paper', at=A('four months')),
    *[card(1690, 330 + i * 170, k, 110, at=A(wd)) for i, (k, wd) in enumerate([('chat', 'faces'), ('bike', 'objects'), ('photo', 'places')])],
    cap('Yates et al., Science 2025', at=A('Yale')),
])

c, A = at_words('S22')
scene('S22', [
    card(640, 420, 'bike', 230, text='Seen Before', at=0),
    card(1120, 420, 'cake', 230, text='New', at=A('next to a new one')),
    ch('ollie', 880, G, 240, [[0, 'neutral'], [A('look longer'), 'happy'], [A('old picture'), 'amazed']], hat=False),
    dict(t='arrow', x=820, y=700, dx=-120, dy=-150, color='lemon', w=10, at=A('look longer')),
    dict(t='x006_brain', x=1600, y=640, s=110, hip=ramp(A('hippocampus'), A('more active', 0.5), 0.35, 1), at=A('hippocampus', -0.4)),
    tx('Memory Hub', 1600, 430, 44, 'aqua', at=A('memory hub')),
    tx('Strongest After Age 1', 960, 140, 60, 'lemon', at=A('older than one')),
])

c, A = at_words('S23')
scene('S23', [
    tx('Babies Do Make Memories', 960, 140, 64, 'paper'),
    dict(t='rect', x=960, y=520, w=560, h=400, rx=30, fill='grid', stroke='lemon', sw=6),
    card(960, 540, 'cake', 170, soft=ramp(A('still be in there'), A('still be in there', 0.6)), glow=ramp(A('getting them back'), A('getting them back', 0.6))),
    tx('Still in There?', 960, 260, 52, 'lemon', at=A('still be in there')),
    tx('(Researchers Suspect)', 960, 780, 38, 'paper', at=A('suspect')),
    ch('ollie', [[0, 1080], [A('getting them back', -0.8), 1440]], G, 280, [[0, 'happy'], [A('getting them back'), 'thinking']], hat=False,
       pose=[[0, None], [A('getting them back'), 'reach']]),
])

c, A = at_words('S24')
scene('S24', [
    tx('A Clue From Animals', 960, 140, 64, 'paper'),
    tag_year('2014', at=A('2014')),
    tx('Toronto', 960, 230, 44, 'lemon', at=A('Toronto')),
    dict(t='x006_mouse', x=[[A('baby mice', -1.0), OFF_R], [A('baby mice', 0.4), 600]], y=820, s=170, flip=True, run=ramp(A('baby mice', 0.3), A('baby mice', 0.5), 1, 0), at=A('baby mice', -1.0)),
    dict(t='x006_mouse', x=[[A('adult mice', -1.0), OFF_R], [A('adult mice', 0.4), 1180]], y=800, s=260, flip=True, run=ramp(A('adult mice', 0.3), A('adult mice', 0.5), 1, 0), at=A('adult mice', -1.0)),
    card(600, 560, 'cake', 120, at=A('baby mice', 0.4), crumble=ramp(A('forget much faster', 0.4), A('forget much faster', 2.4))),
    card(1180, 500, 'cake', 150, at=A('adult mice', 0.4)),
    tx('Baby', 600, 960, 40, 'paper', at=A('baby mice', 0.4)),
    tx('Adult', 1180, 960, 40, 'paper', at=A('adult mice', 0.4)),
    dict(t='x006_brain', x=1640, y=520, s=100, hip=ramp(A('brand new'), A('brain cells', 0.6), 0.35, 1), at=A('brand new', -0.4)),
    tx('New Brain Cells', 1640, 330, 44, 'aqua', at=A('brand new')),
    cap('Akers et al., Science 2014', at=A('2014')),
])

c, A = at_words('S25')
scene('S25', [
    dict(t='x006_brain', x=960, y=300, s=70, hip=1),
    tx('Young Brains Grow New Neurons', 960, 130, 52, 'paper', at=A('new neurons')),
    dict(t='x006_mouse', x=520, y=820, s=170, flip=True),
    card(520, 600, 'cake', 120, glow=ramp(A('remembered for longer'), A('remembered for longer', 0.6))),
    tx('Growth Slowed:\nRemembers Longer', 520, 440, 44, 'aqua', at=A('slowed')),
    dict(t='x006_mouse', x=1400, y=700, s=210, flip=True, wheel=True, run=ramp(A('run on a wheel'), A('run on a wheel', 0.4)), at=A('adult mice', -0.6)),
    card(1400, 430, 'cake', 140, crumble=ramp(A('forgot faster', -0.5), 1.0), at=A('adult mice', -0.6)),
    tx('Growth Sped Up:\nForgets Faster', 1400, 290, 44, 'flamingo', at=A('sped it up')),
])

c, A = at_words('S26')
roads = [dict(t='line', x=560 + i * 160, y=280, dx=0, dy=480, color='grape', w=14, at=A('building new roads', i * 0.15)) for i in range(5)] + \
        [dict(t='line', x=480, y=340 + i * 110, dx=960, dy=0, color='grape', w=14, at=A('so fast', i * 0.15)) for i in range(4)]
scene('S26', [
    dict(t='rect', x=960, y=520, w=1000, h=560, rx=30, fill='grid'),
    dict(t='line', x=480, y=520, dx=960, dy=0, color='paper', w=16),
    dict(t='line', x=960, y=240, dx=0, dy=560, color='paper', w=16),
    *roads,
    dict(t='icon', k='calendar', x=[[0, 960], [A('old maps', -0.4), 960], [A('stop working', 0.6), 1240]], y=[[0, 520], [A('old maps', -0.4), 520], [A('stop working', 0.6), 700]], s=120, color='lemon'),
    tx('New Cells Rewire Old Circuits', 960, 150, 56, 'paper'),
    tx('Idea, Not Proven', 1540, 940, 36, 'lemon', at=A('idea')),
])

c, A = at_words('S27')
scene('S27', [
    dict(t='sign', x=820, y=880, w=760, h=190, s='In Mice and Other Rodents,\nNot in People', color='grape', size=46, at=A('warning', -0.3)),
    ch('tess', [[0, OFF_R], [A('not in people', -1.0), 1400]], G, 330, [[0, 'neutral'], [A('strong idea'), 'thinking'], [A('proven fact'), 'neutral']],
       pose=[[0, None], [A('not a proven fact', -0.3), 'pointL'], [A('not a proven fact', 1.2), None]]),
    tx('A Strong Idea, Not a Proven Fact', 960, 150, 56, 'lemon', at=A('strong idea')),
])

# ======================= 4. The Delete Button =======================
c, A = at_words('S28')
scene('S28', [
    dict(t='rect', x=960, y=860, w=1700, h=140, rx=60, fill='tangerine', o=0.3),
    *[dict(t='circle', x=300 + i * 150, y=860, r=22, fill='deep', o=0.6, at=A('footprints', -0.8 + i * 0.25), until=A('wear away', -0.5 + i * 0.1)) for i in range(9)],
    ch('ollie', [[0, OFF_L], [A('footprints', 1.6), 1700]], 840, 300, [[0, 'happy'], [A('wear away'), 'neutral']]),
    tx('Old Idea: Memories Wear Away', 960, 150, 60, 'paper', at=A('passive')),
])

c, A = at_words('S29')
scene('S29', [
    dict(t='rect', x=960, y=860, w=1700, h=140, rx=60, fill='tangerine', o=0.3),
    *[dict(t='circle', x=300 + i * 150, y=860, r=22, fill='deep', o=0.6, until=A('Part of it is active', 0.2 + i * 0.12)) for i in range(9)],
    dict(t='rect', x=[[A('Part of it', -0.2), 2100], [A('remove memories', 0.5), 160]], y=840, w=60, h=120, rx=14, fill='lemon', at=A('Part of it', -0.2)),
    tx('New Idea: Active Removal', 960, 150, 64, 'lemon', at=A('Part of it is active')),
    ch('ollie', 1700, 840, 300, [[0, 'neutral'], [A('active'), 'amazed']]),
    cap('Davis & Zhong, Neuron 2017', at=A('active')),
])

c, A = at_words('S30')
scene('S30', [
    dict(t='circle', x=1300, y=500, r=190, fill='grape', o=0.35, at=A('smell')),
    tx('Smell', 1300, 500, 50, 'paper', at=A('smell', 0.2)),
    dict(t='icon', k='light', x=1300, y=380, s=90, at=A('shock'), until=A('learns', 0.6)),
    dict(t='x006_fly', x=[[0, 700], [A('avoid'), 700], [A('avoid', 0.9), 520], [A('it forgets'), 520], [A('it forgets', 0.7), 1250]],
         y=[[0, 500], [A('avoid', 0.9), 420], [A('it forgets', 0.7), 500]], s=230),
    dict(t='clock', x=600, y=800, r=100, rate=[[0, 1], [A('over a few hours'), 1], [A('over a few hours', 0.3), 10]], at=A('over a few hours', -0.3)),
    tx('Smell + Shock', 1300, 230, 50, 'paper', at=A('shock')),
    tx('Then It Forgets', 960, 140, 60, 'lemon', at=A('it forgets')),
    ch('ollie', 240, G, 300, [[0, 'neutral'], [A('shock'), 'shocked'], [A('forgets'), 'confused']]),
])

c, A = at_words('S31')
scene('S31', [
    dict(t='circle', x=760, y=520, r=230, fill='grid', stroke='paper', w=6),
    dict(t='rect', x=760, y=620, w=260, h=90, rx=40, fill='aqua'),
    tx('Memory Centre', 760, 760, 34, 'paper', at=A('memory centre', -0.2)),
    *[dict(t='circle', x=700 + i * 60, y=[[A('releasing', i * 0.3), 420], [A('releasing', i * 0.3 + 1.2), 600]], r=14, fill='lemon', at=A('releasing', i * 0.3), until=A('blocked', 0.3)) for i in range(3)],
    dict(t='rect', x=[[A('blocked', -0.4), 1200], [A('blocked', 0.4), 760]], y=520, w=300, h=30, rx=12, fill='paper', at=A('blocked', -0.4)),
    dict(t='bar', x=1180, y=520, w=560, label='Normal', f=ramp(A('memory scores', -0.2), A('memory scores', 0.6), 0, 0.4), at=A('memory scores', -0.4)),
    dict(t='bar', x=1180, y=660, w=560, label='Blocked', color='aqua', f=ramp(A('doubled'), A('doubled', 0.8), 0, 0.8), at=A('memory scores', -0.2)),
    tx('Forgetting Signal Switched Off', 960, 140, 56, 'lemon', at=A('switched off')),
    cap('Davis lab, fruit flies (via Quanta Magazine 2018)', at=A('Ron Davis')),
])

c, A = at_words('S32')
scene('S32', [
    tx('Forgetting May Be the Default', 960, 140, 68, 'lemon', at=A('default state')),
    dict(t='x006_belt', x=740, y=520, s=140, run=ramp(0.02, 1, 0, 1), keep=[2, 6]),
    ch('ollie', 1790, G, 280, [[0, 'neutral'], [A('deletes by default'), 'amazed'], [A('earns its place'), 'happy']]),
])

c, A = at_words('S33')
scene('S33', [
    dict(t='x006_moon', x=[[0, 1700], [A('Tonight'), 1600]], y=[[0, 700], [A('Tonight', 0.5), 260]], s=150, at=0),
    dict(t='rect', x=960, y=540, w=1920, h=1080, rx=0, fill='deep', o=0.35, at=A('Tonight', -0.4), enter='fade'),
    ch('ollie', 900, G, 300, [[0, 'neutral'], [A('Tonight'), 'thinking']], hat=False),
    tx('Tonight', 960, 160, 80, 'lemon', at=A('Tonight')),
])

c, A = at_words('S34')
scene('S34', [
    dict(t='x006_mouse', x=[[A('brains of mice', -1.0), OFF_L], [A('brains of mice', 0.3), 300]], y=840, s=170, run=ramp(A('brains of mice', 0.2), A('brains of mice', 0.4), 1, 0), at=A('brains of mice', -1.0)),
    dict(t='x006_moon', x=300, y=560, s=110, at=A('sleep')),
    counter(0, 6920, 960, 260, suffix=' Synapses', at=A('seven thousand', -0.2), secs=1.6, size=56),
    dict(t='x006_synapse', x=1000, y=560, s=160, w=[[0, 8], [A('where memories live'), 8], [A('where memories live', 0.8), 20],
                                                     [A('After a few hours', 0), 20], [A('eighteen percent', 0.3), 13]]),
    tx('Synapses', 960, 140, 70, 'paper', at=A('synapses')),
    tag_year('2017', at=A('2017')),
    counter(0, -18, 1000, 880, suffix='% on Average', at=A('eighteen percent'), secs=1.4, size=72, color='flamingo'),
    tag_year('2017'),
    cap('de Vivo et al., Science 2017 (mice)', at=A('Wisconsin')),
])

c, A = at_words('S35')
scene('S35', [
    dict(t='x006_sliders', x=960, y=560, up=ramp(A('lots of connections'), A('stronger', 0.4)), jit=ramp(A('noisy', -0.2), A('noisy', 0.3)),
         down=ramp(A('turns everything down'), A('turns everything down', 1.2))),
    tx('Day: Connections Get Stronger', 960, 150, 56, 'paper', until=A('during sleep', -0.2)),
    tx('Sleep: Everything Turned Down', 960, 150, 56, 'aqua', at=A('during sleep')),
    tx('Strong Ones Still Stand Out', 960, 900, 50, 'lemon', at=A('strong ones')),
    ch('ollie', 1680, G, 300, [[0, 'neutral'], [A('noisy'), 'worried'], [A('turns everything down'), 'happy']], pose=[[0, None], [A('turns everything down'), 'pointL'], [A('strong ones'), None]]),
])

c, A = at_words('S36')
scene('S36', [
    dict(t='circle', x=600, y=640, r=200, fill='grid', o=0.8),
    ch('ollie', 600, 760, 260, [[0, 'neutral'], [A('protects'), 'happy']], blink=False),
    tag_year('1924', at=A('1924', -0.4)),
    dict(t='bar', x=1060, y=480, w=640, label='Forgotten After Sleep', color='aqua', f=ramp(A('forget less'), A('forget less', 0.8), 0, 0.35), at=A('forget less', -0.3)),
    dict(t='bar', x=1060, y=640, w=640, label='Forgotten After Being Awake', color='flamingo', f=ramp(A('same hours awake'), A('same hours awake', 0.8), 0, 0.7), at=A('same hours awake', -0.3)),
    tx('Delete the Noise.', 1380, 790, 60, 'paper', at=A('Delete the noise')),
    tx('Save the Signal.', 1380, 880, 60, 'lemon', at=A('Save the signal')),
    cap('Jenkins & Dallenbach, 1924', at=A('1924')),
])

# ======================= 5. Is Your Brain Full? =======================
c, A = at_words('S37')
scene('S37', [
    dict(t='x006_brain', x=960, y=480, s=150, full=[[0, 0], [A('runs out'), 0], [A('runs out', 0.6), 1], [A('almost certainly wrong'), 1], [A('almost certainly wrong', 0.8), 0]]),
    dict(t='icon', k='cross', x=960, y=630, s=160, at=A('almost certainly wrong')),
    ch('ollie', [[0, OFF_L], [A('out of space', 0.4), 420]], G, 300, [[0, 'thinking'], [A('nice idea'), 'worried'], [A('wrong'), 'shocked']],
       pose=[[0, None], [A('nice idea'), 'point'], [A('wrong'), None]]),
])

c, A = at_words('S38')
scene('S38', [
    tx('How Much Can a Brain Hold?', 960, 150, 64, 'paper', until=A('twenty-six', -0.3)),
    tag_year('2015'),
    tx('Salk Institute', 960, 260, 46, 'lemon', at=A('Salk'), until=A('twenty-six', -0.3)),
    dict(t='x006_brain', x=360, y=560, s=90, at=0),
    dict(t='circle', x=330, y=560, r=[[A('tiny piece'), 0], [A('tiny piece', 0.5), 40]], fill='lemon', o=0.6, at=A('tiny piece')),
    dict(t='x006_sizes', x=1120, y=720, n=26, grow=ramp(A('twenty-six', -0.2), A('twenty-six', 1.6)), at=A('twenty-six', -0.3)),
    tx('About 26 Synapse Sizes', 960, 150, 60, 'paper', at=A('twenty-six')),
    tx('≈ 4.7 Bits Each', 960, 260, 50, 'lemon', at=A('five bits')),
    tx('Rat Brain Tissue', 360, 800, 40, 'paper', at=A('rat brain')),
    cap('Bartol et al., eLife 2015 (Salk Institute)', at=A('Salk')),
])

c, A = at_words('S39')
scene('S39', [
    *[dict(t='rect', x=960, y=[[A('petabyte', -0.3 + i * 0.08), 900], [A('petabyte', 0.3 + i * 0.08), 880 - i * 46]], w=120, h=40, rx=10, fill='grape', at=A('petabyte', -0.3 + i * 0.08)) for i in range(15)],
    counter(0, 1000000, 1460, 420, suffix=' GB', at=A('million gigabytes'), secs=2, size=72),
    tx('At Least a Petabyte', 520, 300, 60, 'lemon', at=A('petabyte')),
    tx('About the Whole Web, Then', 520, 400, 40, 'paper', at=A('World Wide Web')),
    badge(1460, 520, at=A('rough estimate')),
    ch('ollie', 420, G, 280, [[0, 'neutral'], [A('petabyte'), 'amazed'], [A('pinch of salt'), 'happy']]),
])

c, A = at_words('S40')
icons = ['photo', 'bike', 'cake', 'dog', 'car', 'globe', 'news', 'bowl']
scene('S40', [
    dict(t='rect', x=1100, y=420, w=600, h=400, rx=24, fill='grid', stroke='paper'),
    *[card(1100, 420, ic, 110, at=A('pictures', i * 0.35), until=A('pictures', i * 0.35 + 0.45)) for i, ic in enumerate(icons)],
    counter(0, 3000, 1100, 140, suffix=' Pictures', at=A('three thousand'), secs=2.0, size=64),
    tx('3 Seconds Each', 1100, 700, 40, 'paper', at=A('three seconds')),
    card(940, 420, 'bowl', 120, at=A('a cup', -0.2), text='Full'),
    card(1260, 420, 'bowl', 120, at=A('half full', -0.2), text='Half full', fade=0.3),
    counter(0, 87, 1100, 820, suffix='% Right', at=A('eighty-seven'), secs=1.2, size=70),
    ch('ollie', 420, G, 300, [[0, 'thinking'], [A('tested'), 'neutral'], [A('picked the right one'), 'excited']], pose=[[0, None], [A('picked'), 'point']]),
    tag_year('2008'),
    cap('Brady et al., PNAS 2008 (MIT)', at=A('MIT')),
])

c, A = at_words('S41')
scene('S41', [
    card([[0, 2100], [A('deletes your Tuesdays', 0.4), 1300], [1, 1700]], [[0, 460], [1, 420]], 'tuesday', 140, fade=0.6),
    ch('ollie', [[0, 420], [A('meet some people'), 420], [1, 2000]], G, 300, [[0, 'thinking'], [A('real reason'), 'neutral'], [A('meet some people'), 'happy']]),
    tx('Space Is Not the Reason', 960, 150, 64, 'paper'),
])

# ======================= 6. The People Who Can't Forget =======================
c, A = at_words('S42')
words6 = ['House', 'Seven', 'Blue', 'Lamp', 'Forty', 'River']
scene('S42', [
    tag_year('1920s'),
    ch('stella', [[0, OFF_L], [A('Alexander Luria', 0.5), 460]], G, 300, [[0, 'neutral'], [A('repeat it perfectly'), 'amazed']], pose=[[0, None], [A('list of words'), 'point'], [A('perfectly'), None]]),
    name_tag('as Alexander Luria', 460, 1010, at=A('Luria', 0.6)),
    ch('bo', [[A('Bo is playing', -1.2), OFF_R], [A('Bo is playing', 0.4), 1460]], G, 320, [[0, 'neutral'], [A('perfectly'), 'happy'], [A('still do it'), 'excited']], at=A('Bo is playing', -1.2)),
    name_tag('as "S"', 1460, 1010, at=A('Bo is playing', 0.5)),
    *[tx(wd, [[A('list of words', i * 0.2), 620], [A('list of words', i * 0.2 + 0.9), 1400]], [[A('list of words', i * 0.2), 520 - i * 40], [A('list of words', i * 0.2 + 0.9), 560]], 40, 'lemon',
         at=A('list of words', i * 0.2), until=A('list of words', i * 0.2 + 0.95), enter='fade') for i, wd in enumerate(words6)],
    *[tx(wd, 960, 260 + i * 60, 40, 'lemon', at=A('repeat it perfectly', i * 0.15), until=A('fifteen years', -0.3)) for i, wd in enumerate(words6)],
    dict(t='flip', x=960, y=330, pages=[[A('fifteen years'), '15 Years Later']], at=A('fifteen years', -0.2)),
    cap('Luria, The Mind of a Mnemonist (1968)', at=A('1920s')),
])

c, A = at_words('S43')
splash = ['coral', 'blue', 'cold', 'sweet', 'loud', 'green', 'round', 'sour']
scene('S43', [
    ch('bo', 1300, G, 320, [[0, 'happy'], [A('catch'), 'neutral'], [A('crowded'), 'worried'], [A('hard to follow'), 'shocked']]),
    *[dict(t='circle', x=1300 + 220 * math.cos(i * 0.8), y=520 + 170 * math.sin(i * 0.8), r=[[A('vivid picture', i * 0.25), 0], [A('vivid picture', i * 0.25 + 0.6), 60]],
           fill=['flamingo', 'cobalt', 'aqua', 'lemon', 'tangerine', 'grape', 'flamingo', 'aqua'][i], o=0.8, at=A('vivid picture', i * 0.25)) for i in range(8)],
    *[tx(s, 1300 + 230 * math.cos(i * 0.8 + 0.3), 520 + 180 * math.sin(i * 0.8 + 0.3), 32, 'paper', at=A('crowded', i * 0.12)) for i, s in enumerate(splash)],
    tx('A Simple Sentence', 520, 760, 48, 'paper', opacity=[[0, 1], [A('hard to follow', -0.5), 1], [A('hard to follow', 0.5), 0.25]]),
    tx('Every Word: a Picture, a Colour, a Feeling', 960, 140, 52, 'lemon', at=A('vivid picture')),
])

c, A = at_words('S44')
scene('S44', [
    tag_year('2000'),
    dict(t='icon', k='laptop', x=820, y=760, s=240, at=0),
    ch('kiki', [[0, OFF_L], [A('woman', 1.0), 520]], G, 300, [[0, 'happy'], [A('nearly every day'), 'excited'], [A('out of her control'), 'worried']]),
    name_tag('as "AJ"', 520, 1010, at=A('Kiki is playing')),
    dict(t='x006_card', x=[[A('emailed'), 820], [A('emailed', 1.4), 1500]], y=[[A('emailed'), 640], [A('emailed', 1.4), 300]], icon='news', s=110, at=A('emailed'), until=A('Irvine', 0.6)),
    tx('UC Irvine', 1500, 220, 44, 'paper', at=A('Irvine')),
    dict(t='bubble', x=1320, y=560, w=700, h=420, at=A('nearly every day')),
    *[card([[A('nearly every day', 0.4 + i * 0.35), 1600], [A('nearly every day', 2.0 + i * 0.35), 1060]], 560, ic, 120, at=A('nearly every day', 0.4 + i * 0.35), until=A('nearly every day', 2.1 + i * 0.35))
      for i, ic in enumerate(['cake', 'dog', 'bike', 'news', 'car', 'bowl'])],
    cap('Parker, Cahill & McGaugh, Neurocase 2006', at=A('2000')),
])

c, A = at_words('S45')
scene('S45', [
    ch('kiki', 520, G, 300, [[0, 'neutral'], [A('day of the week'), 'excited'], [A('HSAM'), 'happy']]),
    dict(t='flip', x=1000, y=380, pages=[[0, '12 June'], [A('Give her a date', 0.5), '3 March']]),
    card(1240, 640, 'calendar', 110, at=A('day of the week')),
    card(1480, 640, 'foot', 110, at=A('what she did')),
    card(1720, 640, 'news', 110, at=A('in the news')),
    tx('Highly Superior Autobiographical Memory (HSAM)', 960, 140, 46, 'lemon', at=A('highly superior')),
])

c, A = at_words('S46')
scene('S46', [
    ch('kiki', 520, G, 300, [[0, 'excited'], [A('twist'), 'thinking'], [A('no better'), 'confused'], [A('own lives'), 'happy']], pose=[[0, 'armsUp'], [A('twist'), None]]),
    tx('A Superpower?', 960, 150, 72, 'lemon', until=A('own lives', -0.3)),
    stamp('Twist', 1500, 300, at=A("Here's the twist"), color='flamingo', size=90),
    dict(t='bar', x=980, y=460, w=620, label='HSAM (11 People)', f=ramp(A('lab memory tests'), A('lab memory tests', 1.0), 0, 0.55), at=A('lab memory tests', -0.3)),
    dict(t='bar', x=980, y=600, w=620, label='Everyone Else', color='aqua', f=ramp(A('lab memory tests', 0.2), A('lab memory tests', 1.2), 0, 0.55), at=A('lab memory tests', -0.1)),
    tx('Ordinary Lab Tests: About the Same', 1290, 760, 40, 'paper', at=A('no better')),
    tx('Their Gift: Their Own Lives', 960, 150, 58, 'lemon', at=A('own lives')),
    cap('LePort et al., Neurobiol. Learn. Mem. 2012', at=A('eleven')),
])

c, A = at_words('S47')
scene('S47', [
    ch('kiki', 520, G, 300, [[0, 'neutral'], [A('fell for them'), 'happy'], [A('rebuilt'), 'amazed']]),
    *[card(1000 + i * 170, 520, ic, 90) for i, ic in enumerate(['cake', 'dog', 'bike'])],
    card([[A('false memory', -0.2), 1500], [A('fell for them', 0.3), 1510]], [[A('false memory', -0.2), 900], [A('fell for them', 0.3), 520]], 'puzzle', 90, at=A('false memory', -0.2),
         glow=ramp(A('rebuilt'), A('rebuilt', 0.5))),
    tx('Rebuilt, Not Replayed', 960, 150, 66, 'lemon', at=A('rebuilt')),
    cap('Patihis et al., PNAS 2013', at=A('false memory')),
])

c, A = at_words('S48')
scene('S48', [
    tag_year('1953'),
    ch('reggie', [[0, OFF_L], [A('Henry Molaison', 0.5), 520]], G, 320, [[0, 'neutral']], hat=False),
    name_tag('as Henry Molaison', 520, 1010, at=A('Reggie is playing')),
    dict(t='x006_brain', x=1260, y=500, s=150, hipL=[[0, 0.9], [A('removed', 0.3), 0.9], [A('both sides'), 0.0]], hipR=[[0, 0.9], [A('both sides', -0.2), 0.9], [A('both sides', 0.6), 0.0]]),
    tx('Hippocampus, Both Sides', 1260, 760, 40, 'aqua', at=A('hippocampus')),
])

c, A = at_words('S49')
scene('S49', [
    dict(t='rect', x=520, y=880, w=380, h=36, rx=12, fill='tangerine'),
    ch('reggie', 520, G - 40, 320, [[0, 'neutral']], hat=False),
    dict(t='flip', x=1300, y=300, pages=[[0, '1953'], [A('rest of his life'), '1970'], [A('rest of his life', 0.8), '1990'], [A('until 2008'), '2008']]),
    *[card([[A('could no longer', i * 0.5), 1700], [A('could no longer', i * 0.5 + 1.2), 760], [A('could no longer', i * 0.5 + 2.2), 1500]], 560 + (i % 2) * 120, ic, 70,
           at=A('could no longer', i * 0.5), until=A('could no longer', i * 0.5 + 2.3)) for i, ic in enumerate(['cake', 'news', 'dog'])],
    tx('A Permanent Present', 1300, 560, 60, 'lemon', at=A('permanent present')),
    cap('Scoville & Milner 1957; MIT News 2013', at=A('After that')),
])

c, A = at_words('S50')
scene('S50', [
    ch('reggie', 460, G, 320, [[0, 'neutral'], [A('really hard'), 'thinking'], [A('got better'), 'happy'], [A('no memory'), 'confused']], hat=False,
       pose=[[0, None], [A('trace a star'), 'point'], [A('no memory'), 'shrug']]),
    dict(t='x006_mirror', x=1100, y=560, s=110, draw=ramp(A('trace a star'), A('Day after day')), wob=[[0, 1.2], [A('Day after day'), 1.2], [A('got better', 0.8), 0.2]]),
    dict(t='flip', x=1600, y=330, pages=[[A('Day after day', -0.3), 'Day 1'], [A('got better', -0.3), 'Day 2'], [A('every day'), 'Day 3']]),
    tx('?', 460, 520, 90, 'grape', at=A('no memory'), enter='fade'),
])

c, A = at_words('S51')
scene('S51', [
    dict(t='x006_brain', x=960, y=540, s=130, drawers=ramp(A('different systems', -0.4), A('different systems', 0.6)),
         lit=[ramp(A('events'), A('events', 0.4)), ramp(A('for facts'), A('for facts', 0.4)), ramp(A('skills'), A('skills', 0.4))]),
    tx('Memory Isn\'t One Thing', 960, 150, 66, 'lemon'),
    ch('reggie', [[0, 460], [A('which system', 0.4), 460], [1, OFF_L]], G, 320, [[0, 'neutral'], [A('different systems'), 'happy']], hat=False),
])

# ======================= 7. Memories That Lie =======================
c, A = at_words('S52')
scene('S52', [
    ch('ollie', 760, G, 320, [[0, 'happy'], [A('aren\'t safe'), 'worried']], pose=[[0, 'hug']]),
    *[card(1240 + i * 40, 520 - i * 30, ic, 100) for i, ic in enumerate(['cake', 'dog'])],
    card(1320, 460, 'bike', 100, icon=[[0, 'bike'], [A('aren\'t safe'), 'car']], soft=[[A('aren\'t safe', -0.2), 0], [A('aren\'t safe', 0.3), 1], [A('aren\'t safe', 0.9), 0]]),
    tx('The Ones You Keep Aren\'t Safe', 960, 150, 60, 'paper'),
])

c, A = at_words('S53')
scene('S53', [
    tag_year('1974'),
    dict(t='rect', x=960, y=480, w=860, h=480, rx=28, fill='grid', stroke='paper', sw=6),
    dict(t='x006_car', x=[[A('car accidents', -0.6), 680], [A('car accidents', 0.4), 890]], y=540, s=150, bump=ramp(A('car accidents', 0.3), A('car accidents', 0.8)), at=A('films')),
    dict(t='x006_car', x=[[A('car accidents', -0.6), 1240], [A('car accidents', 0.4), 1030]], y=540, s=150, flip=True, color='flamingo', at=A('films')),
    ch('tess', [[0, OFF_L], [A('Loftus', 0.6), 300]], G, 300, [[0, 'neutral'], [A('one question'), 'thinking']], pose=[[0, None], [A('how fast'), 'point']]),
    ch('stella', [[0, OFF_R], [A('Palmer', 0.6), 1620]], G, 300, [[0, 'neutral'], [A('films'), 'happy']]),
    name_tag('as Elizabeth Loftus', 300, 1010, at=A('played by')),
    name_tag('as John Palmer', 1620, 1010, at=A('played by', 0.3)),
    tx('How Fast Were the Cars Going?', 960, 140, 58, 'lemon', at=A('how fast')),
    cap('Loftus & Palmer, J. Verbal Learn. Verbal Behav. 1974', at=A('1974')),
])

c, A = at_words('S54')
scene('S54', [
    tx('"Hit"', 560, 300, 80, 'aqua', at=A('heard "hit"')),
    tx('"Smashed"', 1360, 300, 80, 'flamingo', at=A('heard "smashed"')),
    dict(t='bar', x=260, y=600, w=560, label='Guess', val=[[A('thirty-four'), '34 mph (55 km/h)']], color='aqua', f=ramp(A('thirty-four'), A('thirty-four', 0.8), 0, 0.68), at=A('heard "hit"')),
    dict(t='bar', x=1060, y=600, w=560, label='Guess', val=[[A('forty-one'), '41 mph (66 km/h)']], color='flamingo', f=ramp(A('forty-one'), A('forty-one', 0.8), 0, 0.82), at=A('heard "smashed"')),
    tx('Same Film. One Word.', 960, 860, 64, 'lemon', at=A('Same film')),
    ch('tess', 140, G, 220, [[0, 'neutral'], [A('One word'), 'happy']]),
    ch('stella', 1780, G, 220, [[0, 'neutral'], [A('smashed'), 'amazed']]),
])

c, A = at_words('S55')
scene('S55', [
    tx('A Week Later: Broken Glass?', 960, 140, 60, 'paper'),
    card(560, 460, 'car', 160, text='"Hit"'),
    card(1360, 460, 'car', 160, text='"Smashed"', icon2=[[0, ''], [A('said yes'), 'glass']]),
    dict(t='bar', x=260, y=720, w=560, color='aqua', val=[[A('fourteen'), '14% Said Yes']], f=ramp(A('fourteen'), A('fourteen', 0.7), 0, 0.14), at=A('thirty-two', -0.2)),
    dict(t='bar', x=1060, y=720, w=560, color='flamingo', val=[[A('thirty-two'), '32% Said Yes']], f=ramp(A('thirty-two'), A('thirty-two', 0.7), 0, 0.32), at=A('thirty-two', -0.4)),
    tx('There Was No Broken Glass', 960, 900, 56, 'lemon', at=A('no broken glass')),
])

c, A = at_words('S56')
scene('S56', [
    dict(t='rect', x=520, y=520, w=640, h=420, rx=30, fill='grid', stroke='paper'),
    tx('Shopping Mall', 520, 360, 40, 'paper', at=0),
    ch('ollie', 520, 700, 220, [[0, 'sad'], [A('families'), 'confused']], hat=False),
    card(860, 420, 'speech', 120, at=A('families described')),
    tx('1995: About 1 in 4', 520, 800, 44, 'lemon', at=A('about a quarter')),
    dict(t='scale', x=1400, y=520, at=A('reanalysis')),
    tx('Headlines', 1270, 760, 36, 'paper', at=A('reanalysis', 0.3)),
    tx('Harder Than Claimed', 1540, 760, 36, 'lemon', at=A('much harder')),
    card(1400, 300, 'shirt-blue', 110, icon=[[0, 'shirt-blue'], [A('bend easily'), 'shirt-red']], at=A('Small details', -0.3)),
    tx('Small Details Bend Easily', 960, 150, 58, 'lemon', at=A('Small details')),
    cap('Loftus & Pickrell 1995; Andrews & Brewin, Appl. Cogn. Psychol. 2025', at=A('1995')),
])

c, A = at_words('S57')
scene('S57', [
    dict(t='rect', x=1300, y=640, w=360, h=360, rx=20, fill='tangerine'),
    *[dict(t='rect', x=1300, y=520 + i * 120, w=300, h=90, rx=12, fill='deep', o=0.35) for i in range(3)],
    card([[0, 1300], [A('pulled up'), 900], [A('store it once more'), 1300]], [[0, 520], [A('pulled up'), 420], [A('store it once more'), 520]], 'cake', 120,
         icon=[[0, 'cake'], [A('store it once more', 0.3), 'clay']], soft=[[A('changeable'), 0], [A('changeable', 0.4), 1], [A('store it once more'), 1], [A('store it once more', 0.6), 0]]),
    ch('ollie', 560, G, 300, [[0, 'thinking'], [A('changeable'), 'amazed'], [A('slightly new copy'), 'worried']], pose=[[0, None], [A('pulled up'), 'reach'], [A('store it once more', 0.6), None]]),
    tx('Reconsolidation', 960, 150, 66, 'lemon', at=A('reconsolidation')),
    tx('Shown in Rats', 960, 240, 36, 'paper', at=A('rats')),
    cap('Nader, Schafe & LeDoux, Nature 2000', at=A('rats')),
])

# ======================= 8. The Doorway Effect =======================
c, A = at_words('S58')
scene('S58', [
    dict(t='x006_doorway', x=960, y=G, s=110, open=0.85),
    dict(t='rect', x=1640, y=840, w=420, h=36, rx=10, fill='paper', o=0.6),
    dict(t='rect', x=1640, y=900, w=380, h=90, rx=8, fill='grid'),
    tx('Kitchen', 1640, 600, 44, 'paper', at=A('kitchen')),
    ch('ollie', [[0, OFF_L], [A('walk into the kitchen'), 700], [A('and stop', -0.4), 1300]], G, 300, [[0, 'happy'], [A('stop'), 'confused']],
       pose=[[0, None], [A('Why did you'), 'shrug']]),
    tx('?', 1300, 520, 110, 'lemon', at=A('Why did you'), enter='fade'),
])

c, A = at_words('S59')
scene('S59', [
    tx('Why Did I Come In Here?', 960, 140, 64, 'paper', until=A('People carried', -0.3)),
    tag_year('2011', at=A('2011')),
    tx('University of Notre Dame', 960, 260, 44, 'lemon', at=A('Notre Dame'), until=A('People carried', -0.3)),
    ch('bo', [[0, OFF_R], [A('Radvansky', 0.6), 1660]], G, 280, [[0, 'neutral'], [A('forgot more'), 'happy']], pose=[[0, None], [A('forgot more'), 'pointL']]),
    name_tag('as Gabriel Radvansky', 1660, 1010, at=A('Radvansky', 0.4)),
    dict(t='rect', x=470, y=580, w=680, h=420, rx=24, fill='grid', stroke='paper', sw=6, at=A('People carried')),
    dict(t='rect', x=1180, y=580, w=680, h=420, rx=24, fill='grid', stroke='paper', sw=6, at=A('People carried', 0.3)),
    dict(t='x006_doorway', x=1180, y=780, s=70, open=0.9, at=A('doorway', -0.5)),
    card([[A('People carried'), 230], [A('same distance'), 710]], 640, 'bowl', 110, at=A('People carried'), fade=ramp(A('forgot more'), A('forgot more', 0.5), 0, 0.2)),
    card([[A('People carried', 0.3), 940], [A('doorway'), 1400]], 640, 'bowl', 110, at=A('People carried', 0.3), fade=ramp(A('forgot more'), A('forgot more', 0.5), 0, 0.7)),
    tx('One Room', 470, 320, 46, 'paper', at=A('inside one room')),
    tx('Through a Doorway', 1180, 320, 46, 'lemon', at=A('through a doorway')),
    cap('Radvansky et al., Q. J. Exp. Psychol. 2011', at=A('2011')),
])

c, A = at_words('S60')
scene('S60', [
    dict(t='x006_doorway', x=960, y=G, s=110, open=0.85),
    dict(t='icon', k='book', x=[[0, 760], [A('files it away'), 760], [A('files it away', 0.8), 400]], y=[[0, 460], [A('files it away', 0.8), 760]], s=120),
    dict(t='rect', x=400, y=840, w=240, h=100, rx=12, fill='grape', at=A('files it away', -0.4)),
    tx('Event Boundary', 960, 150, 70, 'lemon', at=A('event boundary')),
    dict(t='rect', x=1640, y=840, w=420, h=36, rx=10, fill='paper', o=0.6),
    dict(t='rect', x=1640, y=900, w=380, h=90, rx=8, fill='grid'),
    card(1640, 740, 'spoon', 110, at=A('the spoon', -0.3)),
    ch('ollie', [[0, 1300], [A('starts a new one'), 1300], [A('spoon', -0.8), 1420]], G, 300, [[0, 'neutral'], [A('organising'), 'happy'], [A('spoon'), 'excited']]),
])

# ======================= 9. Forgetting Is the Feature =======================
c, A = at_words('S61')
recap = [('tower', 'Plenty of space'), ('button', 'An active delete'), ('moon', 'A clean-up every'), ('clay', 'edited')]
scene('S61', [
    *[card(420 + i * 360, 500, ic, 140, at=A(w)) for i, (ic, w) in enumerate(recap)],
    *[tx(lab, 420 + i * 360, 650, 34, 'paper', at=A(w, 0.2)) for i, (lab, w) in enumerate([('Plenty of Space', 'Plenty of space'), ('Active Delete', 'An active delete'), ('Nightly Clean-Up', 'A clean-up every'), ('Edited on Use', 'edited')])],
    tx('Why Build a Brain Like That?', 960, 150, 66, 'lemon', at=A('Why build')),
    ch('ollie', 960, G, 220, [[0, 'neutral'], [A('Why build'), 'thinking']]),
])

c, A = at_words('S62')
scene('S62', [
    ch('tess', [[0, OFF_R], [A('Blake Richards', 0.5), 1300]], G, 300, [[0, 'neutral'], [A('bold argument'), 'happy']], pose=[[0, None], [A('in the future'), 'point']]),
    ch('stella', [[0, OFF_R], [A('Paul Frankland', 0.8), 1620]], G, 300, [[0, 'neutral'], [A('decisions'), 'happy']], at=A('Blake Richards', 0.2)),
    name_tag('as Blake Richards', 1300, 1010, at=A('Blake Richards', 0.6)),
    name_tag('as Paul Frankland', 1620, 1060, at=A('Frankland', 0.8)),
    tx('Memory Is for the Future', 760, 170, 70, 'lemon', at=A('help you make')),
    card(420, 520, 'photo', 130, text='Past', at=A('perfect record')),
    dict(t='arrow', x=520, y=520, dx=300, dy=0, color='lemon', at=A('decisions')),
    dict(t='sign', x=1000, y=720, w=300, h=110, s='Future', color='aqua', size=40, at=A('in the future', -0.3)),
    cap('Richards & Frankland, Neuron 2017', at=A('2017')),
])

c, A = at_words('S63')
dogs = [(i, 260 + (i % 5) * 160, 260 + (i // 5) * 160) for i in range(10)]
scene('S63', [
    *[card(x, y, 'dog', 70, at=A('every dog', i * 0.08), until=A('keeps the pattern', 0.4)) for i, x, y in dogs],
    card([[A('keeps the pattern'), 560], [A('keeps the pattern', 0.6), 960]], [[A('keeps the pattern'), 420], [A('keeps the pattern', 0.6), 420]], 'dog', 160, text='Dog pattern',
         at=A('keeps the pattern'), glow=ramp(A('keeps the pattern', 0.4), A('keeps the pattern', 1.0))),
    dict(t='x006_dog', x=[[A('new dog', -0.3), 2200], [A('Is it safe'), 1500]], y=880, s=90, flip=True, walk=[[A('new dog', -0.3), 1], [A('Is it safe'), 0]], at=A('new dog', -0.3)),
    ch('ollie', 960, G, 280, [[0, 'neutral'], [A('every dog'), 'amazed'], [A('stuck'), 'worried'], [A('Probably fine'), 'happy']],
       pose=[[0, None], [A('Probably fine'), 'wave']]),
    tx('Perfect Memory Gets Stuck', 960, 130, 56, 'flamingo', at=A('perfect memory'), until=A('keeps the pattern', -0.2)),
    tx('Useful Memory Keeps the Pattern', 960, 130, 56, 'lemon', at=A('keeps the pattern')),
])

c, A = at_words('S64')
pts = [(-420, 60), (-300, -40), (-180, 90), (-60, -20), (60, 70), (180, -60), (300, 40), (420, -30)]
scene('S64', [
    dict(t='rect', x=960, y=540, w=1100, h=520, rx=24, fill='grid'),
    *[dict(t='circle', x=960 + px, y=560 + py, r=14, fill='paper', at=0) for px, py in pts],
    *[dict(t='line', x=960 + a[0], y=560 + a[1], dx=b[0] - a[0], dy=b[1] - a[1], color='flamingo', w=6, at=A('by heart', i * 0.08)) for i, (a, b) in enumerate(zip(pts, pts[1:]))],
    dict(t='line', x=960 - 450, y=560 + 10, dx=900, dy=0, color='aqua', w=8, at=A('forget a little')),
    dict(t='circle', x=960 + 240, y=580, r=18, fill='lemon', at=A('anything new')),
    tx('Learns by Heart', 700, 350, 40, 'flamingo', at=A('by heart')),
    tx('Forgets a Little', 1220, 780, 40, 'aqua', at=A('forget a little')),
    tx('Like AI: Forget a Little to Learn Better', 960, 140, 56, 'lemon', at=A('artificial intelligence')),
])

c, A = at_words('S65')
scene('S65', [
    dict(t='rect', x=960, y=400, w=1300, h=190, rx=30, fill='grid', at=0),
    tx('"Forgetting Is Not Necessarily\na Failure of Memory."', 960, 400, 52, 'paper', at=A('In their words', 0.2)),
    plain('Richards & Frankland, 2017', 1400, 530, 28, at=A('failure of memory')),
    dict(t='rect', x=960, y=760, w=1300, h=170, rx=30, fill='grid', at=A('Oliver Hardt', -0.3)),
    tx('"Without Forgetting, We Would\nHave No Memory at All."', 960, 760, 52, 'lemon', at=A('Without forgetting')),
    plain('Oliver Hardt', 1450, 880, 28, at=A('no memory at all')),
])

c, A = at_words('S66')
scene('S66', [
    card([[0, 1700], [A('that Tuesday'), 1180]], [[0, 300], [A('that Tuesday'), 480]], 'tuesday', 150, fade=0.5, crumble=ramp(A('let it go'), A('let it go', 2.4))),
    ch('ollie', [[0, 600], [A('lose it', 0), 900]], G, 320, [[0, 'neutral'], [A('let it go'), 'happy']], pose=[[0, None], [A('let it go', -0.4), 'reach'], [A('let it go', 1.0), None]]),
    tx('So You Could Keep What Matters', 960, 150, 60, 'lemon', at=A('keep what matters')),
])

# ======================= 10. Keep What Matters =======================
c, A = at_words('S67')
scene('S67', [
    tx('1. Bring It Back', 960, 140, 66, 'lemon', at=A('One:')),
    ch('ollie', 960, G, 300, [[0, 'happy'], [A('Tell the story'), 'excited']], pose=[[0, None], [A('Tell the story'), 'wide'], [A('Look at the photo'), None]]),
    ch('bo', [[0, OFF_L], [A('Remember the diary', 0.4), 460]], G, 280, [[0, 'happy']], at=A('Remember the diary', -0.6)),
    ch('kiki', [[0, OFF_R], [A('Remember the diary', 0.6), 1460]], G, 280, [[0, 'happy']], at=A('Remember the diary', -0.4)),
    card(960, 430, 'speech', 180, glow=ramp(A('talked about'), A('talked about', 0.6)), at=A('back on purpose')),
    card(620, 430, 'photo', 150, at=A('Look at the photo')),
    card(1300, 430, 'exam', 150, at=A('Test yourself')),
])

c, A = at_words('S68')
scene('S68', [
    tx('2. Sleep', 560, 140, 66, 'aqua', at=A('Two')),
    dict(t='x006_moon', x=560, y=420, s=170, at=A('Two')),
    tx('Z', 700, 300, 60, 'paper', at=A('turns down the noise')),
    tx('z', 760, 240, 44, 'paper', at=A('turns down the noise', 0.4)),
    tx('3. Write It Down', 1360, 140, 66, 'lemon', at=A('Three')),
    dict(t='x006_diary', x=1360, y=480, s=170, open=ramp(A('write it down', -0.6), A('write it down', 0.2)), at=A('Three')),
    ch('ollie', [[0, 960], [A('Three', -0.5), 1360]], G, 280, [[0, 'happy'], [A('humble'), 'thinking'], [A('write it down'), 'happy']], pose=[[0, None], [A('write it down'), 'point']]),
])

# ======================= 11. Outro =======================
c, A = at_words('S69')
scene('S69', [
    dict(t='x006_film', x=960, y=440, n=9, snip=ramp(A('cutting room floor', -0.4), A('cutting room floor', 2.2))),
    tx('Not a Camera. A Film Editor.', 960, 150, 66, 'lemon', at=A('film editor')),
    ch('ollie', 960, G, 260, [[0, 'neutral'], [A('who you are'), 'happy'], [A('move forward'), 'excited']]),
])

c, A = at_words('S70')
scene('S70', [
    dict(t='rect', x=1340, y=360, w=680, h=300, rx=28, fill='grid', stroke='lemon', sw=6, at=A('next time', -0.3)),
    tx('Next: What If You\nStop Sleeping?', 1340, 360, 60, 'lemon', at=A('next time', 0.2)),
    dict(t='circle', x=1340, y=590, r=78, fill='flamingo', at=A('Subscribe')),
    tx('Subscribe', 1340, 590, 34, 'paper', at=A('Subscribe', 0.1)),
    tx("What's Your\nEarliest Memory?", 560, 330, 66, 'paper', at=A('earliest memory')),
    tx('Is It Real?', 560, 500, 50, 'lemon', at=A("think it's real")),
    *[ch(w, [[A('If you enjoyed', 0.15 * i), OFF_L if x < 960 else OFF_R], [A('If you enjoyed', 1.6 + 0.15 * i), x]], G, 260, 'happy', at=A('If you enjoyed', 0.15 * i),
         pose=[[0, None], [A('comments'), 'wave' if i % 2 else 'waveL']])
      for i, (w, x) in enumerate([('stella', 260), ('bo', 540), ('kiki', 820), ('reggie', 1100), ('tess', 1380), ('ollie', 1660)])],
])


# ---------------- Motion director (as in video 001) ----------------

# Hand-made entrances from off stage: the cast member is not drawn before the walk starts.
for s in S:
    for e in s['els']:
        if e.get('t') == 'char':
            xs = keys(e['x'])
            if len(xs) > 1 and (xs[0][1] <= -100 or xs[0][1] >= 2020) and 'at' not in e:
                e['at'] = xs[0][0]

# Motivated exits: a cast member who is not in the next scene of the same chapter walks off
# to the nearer side during the pause before the next scene's words (never just vanishes).
def last(v):
    return v[-1][1] if isinstance(v, list) else v


for prev, cur in zip(S, S[1:]):
    w = scenekit.WIN[cur['id']]
    if w['first']: continue
    here = {e['who'] for e in cur['els'] if e.get('t') == 'char'}
    n = max(1, w['len'] - w['start_at'])
    for e in prev['els']:
        if e.get('t') != 'char' or e['who'] in here: continue
        x0, y0, h0 = last(e['x']), last(e['y']), last(e.get('h', 320))
        if x0 < -100 or x0 > 2020: continue
        edge = OFF_L if x0 < 960 else OFF_R
        dur = min(2.2, max(1.0, abs(edge - x0) / 600))
        f1 = round(min(0.9, dur * scenekit.FPS / n), 4)
        ex = {k: e[k] for k in ('hat', 'helmet', 'wear') if k in e}
        cur['els'].append(dict(t='char', who=e['who'], x=[[0, x0], [f1, edge]], y=y0, h=h0, expr=last(e.get('expr', 'neutral')),
                               until=round(min(1.0, f1 + 0.01), 4), **ex))

# Keyframes must run forwards in time (a phrase matched in the wrong sentence shows up here).
for s_ in S:
    for e in s_['els']:
        for k, v in e.items():
            if isinstance(v, list) and v and isinstance(v[0], list) and len(v[0]) == 2 and isinstance(v[0][0], (int, float)):
                fs = [a for a, _ in v]
                assert all(b >= a for a, b in zip(fs, fs[1:])), (s_['id'], e['t'], e.get('who'), k, v)

if LATE: print('LATE (clamped to the scene end):\n  ' + '\n  '.join(LATE))
finish(expect=[f'S{i:02d}' for i in range(1, 71)])
