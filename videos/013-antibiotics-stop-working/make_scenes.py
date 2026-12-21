"""Writes scenes.json for video 013, "What if antibiotics stopped working tomorrow?".

Run: python3 videos/013-antibiotics-stop-working/make_scenes.py
Scene ids follow narration/script.md (S01..S70; S52 and S56 were cut from draft 4).

Every idea is acted out and timed to the narrator: at('word') is the scene fraction at which that
word is spoken (estimated inside its sentence from timing.json), c(sec) the fraction `sec` seconds in.
Visual rules: a germ is a faceless blob; a germ wearing a small tangerine cap is resistant; a pill that
turns grey and cracks no longer works; the thin film frame (x013_memory) marks the history scenes.
Casting: Stella guide, Ollie "you" (scarf), Kiki surgeon and Steffanie Strathdee, Bo Calvin Jr. and
Albert Alexander, Reggie President Coolidge, Fleming and Tom Patterson, Tess the Nevada patient and Chain,
Ollie also plays Florey. Real people are played by the cast with name tags.
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
import scenekit as SK

init(__file__)

# ---------------------------------------------------------------- word timing
SENTS = {p['scene']: p.get('sentences', []) for p in SK.TIMING['paragraphs']}


def _spoken_len(s):
    # digits are read as words, so they take longer than their characters suggest
    return len(re.sub(r'\d', 'xxxx', s))


def wsec(sid, phrase, off=0.0, nth=0):
    """Seconds after scene `sid`'s speech starts at which `phrase` begins (estimated within its sentence)."""
    w = SK.WIN[sid]
    base = (w['frm'] + w['speech']) / FPS
    hits = []
    for s in SENTS[sid]:
        low = s['text'].lower()
        i = low.find(phrase.lower())
        while i >= 0:
            frac = _spoken_len(s['text'][:i]) / max(1, _spoken_len(s['text']))
            hits.append(s['start'] + (s['end'] - s['start']) * frac)
            i = low.find(phrase.lower(), i + 1)
    if len(hits) <= nth:
        raise KeyError(f'{phrase!r} not found in {sid}')
    return round(hits[nth] - base + off, 3)


def cw(sid):
    """(c, at): c(sec) = fraction at `sec` s into the narration; at(phrase, off=0) = fraction when `phrase` is spoken."""
    c = cue(sid)
    return c, (lambda phrase, off=0.0, nth=0: c(wsec(sid, phrase, off, nth)))


# ---------------------------------------------------------------- costumes
HAT = {'stella': (96, 30), 'bo': (72, 70), 'reggie': (54, 50), 'ollie': (80, 54), 'kiki': (70, 26), 'tess': (104, 34)}
FACE = {'stella': 144, 'bo': 122, 'reggie': 108, 'ollie': 128, 'kiki': 130, 'tess': 158}


def hat(who, t, extra=1.0, dy=0):
    b, hw = HAT[who]
    return dict(t=t, at='head', dy=b - 70 + dy, scale=round(max(hw, 34) / 50 * 1.15 * extra, 3))


def specs(who): return dict(t='x013_specs', at='face', dy=FACE[who] - 126)
def neck(who, t, dy=20, **k): return dict(t=t, at='face', dy=FACE[who] - 120 + 52 + dy, **k)


CALVIN = lambda: [hat('bo', 'x013_tcap'), dict(t='x013_racket', at='body', dx=118, dy=30, scale=0.9)]
ALBERT = lambda: [hat('bo', 'x013_bobby', 0.9)]
PRES = lambda: [neck('reggie', 'x013_tie', 10, kind='long')]
FLEMING = lambda: [specs('reggie'), neck('reggie', 'x013_tie', 6, color='flamingo'), dict(t='x013_coat', at='body', dy=8, scale=0.9)]
TOM = lambda: [hat('reggie', 'x013_sunhat')]
TOM_ILL = lambda: [dict(t='x013_gown', at='body', dy=6, scale=0.85)]
SURGEON = lambda: [hat('kiki', 'x013_surg', 1.25), neck('kiki', 'x013_stetho', 14)]
STEFF = lambda: [specs('kiki')]
NEVADA = lambda: [hat('tess', 'x013_beanie', 1.1)]
YOU = lambda: [neck('ollie', 'x013_scarf', 26)]
FLOREY = lambda: [dict(t='x013_coat', at='body', dy=8, scale=1.05)]
CHAIN = lambda: [dict(t='x013_coat', at='body', dy=14, scale=0.9), specs('tess')]


# ---------------------------------------------------------------- small builders
def scene(id, els, bg='grid', **k):
    """Every scene asks for a shape morph between its key pieces, even when something carries over."""
    SK.scene(id, els, bg, **{'morph': True, **k})


def key(shape, colour, w, h=None): return dict(shape=shape, colour=colour, w=w, h=h or w)


def mem(year, at=0, until=None, **k):
    """The history frame (thin film frame + year tag), behind everything; carried across scenes."""
    e = dict(t='x013_memory', x=960, y=540, year=year, at=at, ident='memory', nokey=True, **k)
    if until is not None: e['until'] = until
    return e


def germ(x, y, r=80, color='aqua', shape='rod', **k):
    k.setdefault('morphKey', key('pill', color, r * 2.2, r * 1.1))
    return dict(t='x013_germ', x=x, y=y, r=r, color=color, shape=shape, **k)


def pill(x, y, s=80, **k):
    k.setdefault('morphKey', key('pill', k.get('color', 'flamingo'), s * 2, s * 0.9))
    return dict(t='x013_pill', x=x, y=y, s=s, **k)


def thing(k, x, y, s=220, **kw):
    kw.setdefault('morphKey', key('circle', 'paper', s * 0.8))
    return dict(t='x013_thing', k=k, x=x, y=y, s=s, **kw)


def chips(items, x, y, on, **k): return dict(t='chips', items=items, x=x, y=y, on=on, **k)


def bar(x, y, f, label, val=None, color='lemon', w=760, **k):
    e = dict(t='bar', x=x, y=y, f=f, label=label, color=color, w=w, h=48, lsize=42, **k)
    if val is not None: e['val'] = val
    return e


def on_at(fracs):
    """chips `on` keyframes: item i appears at fracs[i]."""
    out = [[0, 0]]
    for i, f in enumerate(fracs):
        out += [[max(out[-1][0] + 0.001, f - 0.001), i], [f + 0.02, i + 1]]
    return [[round(a, 4), b] for a, b in out]


def people(x, y, n, hl, cols=None, **k):
    k.setdefault('morphKey', key('square', 'grid', (cols or n) * k.get('gap', 110), 160))
    return dict(t='x013_people', x=x, y=y, n=n, cols=cols or n, hl=hl, gap=k.pop('gap', 110), size=k.pop('size', 90), **k)


GUIDE = dict(x=250, y=950, h=330)
COLS = ['flamingo', 'aqua', 'lemon', 'cobalt', 'grape', 'tangerine']

# ================================================================ 1. Hook
# S01: 1924. Calvin Coolidge Jr. plays tennis at the White House; no socks; a blister.
c, at = cw('S01')
COURT = dict(t='x013_court', x=820, y=760, w=1300, ident='court', morphKey=key('square', 'aqua', 1000, 300))
scene('S01', [
    mem('1924', at=0),
    {**COURT, 'ball': [[0, 1], [at('He wore'), 1], [at('He wore', 0.6), 0]]},
    tx('The White House, 1924', 820, 150, 76, 'paper', at=at('White House', -0.3)),
    ch('bo', 820, 930, 340, [[0, 'happy'], [at('blister'), 'worried']], hat=False, wear=CALVIN(), at=at('sixteen'),
       motion=[[0, 'idle'], [at('played tennis'), 'jump'], [at('played tennis', 1.6), 'idle']]),
    name_tag('Calvin Coolidge Jr., 16', 820, 1010, at=at('boy', 0.2), until=at('He wore', 0.4)),
    dict(t='x013_shoe', x=1500, y=520, s=440, blister=[[at('blister', -0.2), 0], [at('blister', 0.6), 1]],
         at=at('tennis shoes'), ident='shoe', morphKey=key('pill', 'paper', 440, 160), sfx=[[at('blister'), 'appear', 2]]),
    tx('No Socks', 1500, 340, 60, 'lemon', at=at('without socks'), until=at('blister', 0.8)),
])

# S02: "Seven days later, he was dead." The calendar runs out the week; Calvin fades like a memory.
c, at = cw('S02')
days = ['30 June', '1 July', '2 July', '3 July', '4 July', '5 July', '6 July', '7 July']
scene('S02', [
    mem('1924'),
    {**COURT, 'ball': 0},
    ch('bo', 820, 930, 340, [[0, 'worried'], [c(0.8), 'sad']], hat=False, wear=CALVIN(), motion='still',
       opacity=[[0, 1], [at('dead', -0.4), 1], [at('dead', 1.4), 0]]),
    dict(t='x013_shoe', x=1500, y=520, s=440, blister=1, infect=[[0, 0], [c(1.5), 1]], ident='shoe', morphKey=key('pill', 'paper', 440, 160)),
    dict(t='flip', x=1500, y=210, s=230, head='1924', color='red',
         pages=[[0, days[0]]] + [[round(c(0.25 + i * 0.22), 4), d] for i, d in enumerate(days[1:])]),
])

# S03: His name; his father the President; the most powerful man, who could not save his son from a blister.
c, at = cw('S03')
scene('S03', [
    mem('1924'),
    dict(t='rect', x=560, y=580, w=440, h=580, rx=24, fill='grid', stroke='lemon', sw=8, ident='frame'),
    ch('bo', 560, 800, 320, 'happy', hat=False, wear=CALVIN(), entrance='none', motion='still', opacity=[[0, 0], [c(0.8), 0.9]]),
    name_tag('Calvin Coolidge Jr.', 560, 930, at=at('Calvin')),
    ch('reggie', 1360, 950, 380, [[0, 'neutral'], [at('could not save'), 'sad']], hat=False, wear=PRES(), at=at('His father'),
       pose=[[0, None], [at('most powerful'), 'armsUp'], [at('most powerful', 1.6), None]]),
    name_tag('President Calvin Coolidge', 1360, 1010, at=at('President', 0.2)),
    tx('The Most Powerful Man\nin the Country', 1360, 190, 64, 'lemon', at=at('most powerful'), until=at('could not save')),
    tx('Could Not Save His Son', 1360, 170, 64, 'paper', at=at('could not save', 0.1)),
    dict(t='circle', x=960, y=600, r=[[at('blister', -0.2), 0], [at('blister', 0.5), 30]], fill='red', at=at('blister', -0.2),
         ident='blisterdot', sfx=[[at('blister'), 'tick', 2]]),
])

# S04: the blister gets infected; staph gets into his blood; today, antibiotics would very likely save him.
c, at = cw('S04')
s1 = sent('S04', 2)
scene('S04', [
    mem('1924', until=c(s1 - 0.2), opacity=[[0, 1], [c(s1 - 1.2), 1], [c(s1 - 0.2), 0]]),
    dict(t='circle', x=960, y=[[0, 600], [c(0.9), 470]], r=[[0, 30], [c(0.9), 60]], fill='red', opacity=[[0, 1], [c(1.0), 1], [c(1.6), 0]], until=c(1.7), ident='blisterdot'),
    dict(t='x013_skin', x=960, y=560, w=1400, cut=[[0, 0], [at('infected'), 1]], germs=[[at('Bacteria', -0.5), 0], [at('into his blood'), 1]],
         morphKey=key('pill', 'flamingo', 1400, 260), until=c(s1 - 0.1)),
    germ(1500, 260, 90, 'lemon', 'ball', at=at('Staphylococcus', -0.4), ident='staph', until=c(s1 - 0.1)),
    tx('Staphylococcus Aureus', 1500, 120, 54, 'lemon', at=at('Staphylococcus'), until=c(s1)),
    tx('Into the Blood', 960, 860, 60, 'red', at=at('into his blood'), until=c(s1 + 0.2)),
    tx('Today: Antibiotics', 1100, 150, 76, 'aqua', at=c(s1 + 0.3)),
    pill(1100, 480, 110, at=at('antibiotics', -0.3), ident='bigpill', motion='float', sfx=[[at('antibiotics'), 'reveal', 2]]),
    germ(1500, 520, 90, 'lemon', 'ball', at=at('antibiotics', -0.3), dead=[[at('very likely', -0.3), 0], [at('fine'), 1]]),
    ch('stella', **GUIDE, expr=[[0, 'happy'], [at('fine'), 'proud']], at=c(s1 + 0.2)),
])

# S05: today's question. Every pill everywhere goes grey at the same time.
c, at = cw('S05')
scene('S05', [
    {**pill(1100, 480, 110, ident='bigpill', motion='float', dead=[[at('stopped working', -0.2), 0], [at('stopped working', 0.8), 1]]),
     'y': [[0, 480], [at('All of them', -0.5), 480], [at('All of them', 0.3), 420]]},
    tx("Today's Question", 1100, 150, 70, 'paper', until=at('What if', -0.1)),
    tx('What If Antibiotics\nStopped Working Tomorrow?', 1100, 190, 84, 'lemon', at=at('What if')),
    *[pill(620 + i * 190, 640, 64, color=COLS[i], at=at('All of them', -0.2 + i * 0.08), rot0=-25 + i * 10,
           dead=[[at('Everywhere', -0.1 + i * 0.12), 0], [at('Everywhere', 0.5 + i * 0.12), 1]]) for i in range(6)],
    dict(t='globe', x=1100, y=850, r=[[at('Everywhere', -0.2), 0], [at('Everywhere', 0.6), 120]], dark=[[at('same time'), 0], [at('same time', 1.0), 0.6]],
         at=at('Everywhere', -0.2)),
    ch('stella', **GUIDE, expr=[[0, 'proud'], [at('stopped working'), 'shocked'], [at('same time'), 'worried']]),
])

# ================================================================ 2. The Rules of the Game
# S06: honest from the start: not overnight, not on a Tuesday morning.
c, at = cw('S06')
scene('S06', [
    ch('stella', 560, 950, 360, [[0, 'neutral'], [at('honest'), 'happy']], pose=[[0, None], [at('not happen'), 'point'], [at('Tuesday', 1.0), None]]),
    dict(t='flip', x=1300, y=560, s=420, head='This Week', color='cobalt', pages=[[0, 'Monday'], [at('Tuesday', -0.3), 'Tuesday']]),
    dict(t='strike', x=1300, y=600, s=380, at=at('Tuesday', 0.3), sfx=[[at('Tuesday', 0.3), 'tick', 2]]),
    tx('Not Overnight', 1300, 160, 80, 'lemon', at=at('not happen')),
])

# S07: a thought experiment; the slow real version is already happening; a man saved by viruses from sewage.
c, at = cw('S07')
s1, s2 = sent('S07', 1), sent('S07', 2)
scene('S07', [
    ch('stella', 560, 950, 360, [[0, 'thinking'], [c(s1), 'happy'], [at('Really'), 'excited']], pose=[[0, 'chin'], [at('useful'), None]]),
    dict(t='bubble', x=1300, y=430, w=640, h=420, until=c(s1 - 0.1), morphKey=key('pill', 'grid', 640, 420)),
    pill(1300, 430, 110, dead=1, at=c(0.4), until=c(s1 - 0.1), motion='float'),
    tx('A Thought Experiment', 1300, 140, 66, 'paper', at=at('thought'), until=c(s1 - 0.1)),
    bar(920, 820, [[at('slow', -0.2), 0], [c(s1 - 0.2), 0.3]], 'Already Happening, Slowly', color='tangerine', at=at('slow', -0.3), until=c(s1)),
    tx('Stay to the End', 1300, 150, 76, 'lemon', at=c(s1 + 0.1)),
    ch('reggie', 1000, 950, 330, [[0, 'happy'], [at('saved'), 'excited']], hat=False, wear=TOM(), at=at('one man', -0.2), entrance='peek'),
    dict(t='x013_phage', x=[[at('viruses', -0.6), 2100], [at('viruses', 0.8), 1420]], y=[[at('viruses', -0.6), 560], [at('viruses', 0.8), 470]], s=190, at=at('viruses', -0.6), sfx=[[at('viruses'), 'glide_down', 2]]),
    thing('pipe', 1600, 700, 240, at=at('sewage', -0.3)),
    tx('Viruses From Sewage?!', 1420, 880, 60, 'aqua', at=at('sewage')),
])

# S08: the rules: antibiotics fight bacteria, never viruses; vaccines, soap and clean water still work.
c, at = cw('S08')
s = [sent('S08', k) for k in range(8)]
scene('S08', [
    ch('stella', 250, 950, 330, [[0, 'happy'], [at('never worked'), 'neutral'], [at('Vaccines'), 'happy'], [at('Remember'), 'proud']],
       pose=[[0, None], [at('Remember'), 'point'], [c(s[7] + 1.5), None]]),
    tx('The Rules', 1060, 140, 84, 'lemon', until=c(s[3] - 0.2)),
    dict(t='x013_pill', x=[[at('fight', -0.4), 700], [at('bacteria', 0.2), 1010]], y=480, s=90, until=c(s[2] + 0.1),
         morphKey=key('pill', 'flamingo', 180, 80)),
    germ(1200, 480, 90, 'aqua', dead=[[at('bacteria', 0.1), 0], [at('bacteria', 1.0), 1]], until=c(s[2] + 0.2),
         sfx=[[at('bacteria', 0.2), 'impact', 2]]),
    dict(t='x013_virus', x=1380, y=480, r=80, at=at('viruses', -0.3), until=c(s[3] - 0.2)),
    pill(820, 480, 90, at=at('viruses', -0.3), until=c(s[3] - 0.2)),
    dict(t='strike', x=1100, y=480, s=360, at=at('viruses', 0.4), until=c(s[3] - 0.2)),
    tx('Flu and Colds: No Change', 1100, 760, 60, 'paper', at=at('flu'), until=c(s[3] - 0.2)),
    thing('syringe', 640, 480, 230, at=at('Vaccines', -0.1), act=[[at('Vaccines'), 0], [at('still work'), 1]]),
    thing('soap', 1100, 500, 230, at=at('Soap', -0.1)),
    thing('tap', 1560, 450, 230, at=at('Clean water', -0.1), act=[[at('Clean water'), 0], [at('Clean water', 0.8), 1]]),
    chips(['Vaccines', 'Soap', 'Clean Water'], 1100, 760, on_at([at('Vaccines'), at('Soap'), at('Clean water')]), gap=460, color='aqua', size=50),
    tx('Remember This', 1100, 150, 80, 'lemon', at=at('Remember')),
])

# S09: "Now, let's switch them off." Every pill on the shelf turns grey at once.
c, at = cw('S09')
scene('S09', [
    ch('stella', 250, 950, 330, [[0, 'proud'], [at('off'), 'worried']], pose=[[0, None], [at('switch'), 'point']]),
    *[pill(620 + i * 210, 560, 76, color=COLS[i], at=0, rot0=-30 + i * 12,
           dead=[[at('switch', 0.1 + 0.05 * i), 0], [at('switch', 0.6 + 0.05 * i), 1]]) for i in range(6)],
    tx('Switched Off', 1150, 180, 90, 'red', at=at('off'), sfx=[[at('off'), 'zap', 3]]),
])

# ================================================================ 3. Day One: The Hospital
HOSP = dict(t='x013_hospital', x=1280, y=560, s=1.25, ident='hospital', morphKey=key('square', 'grid', 650, 520))
# S10: day one, six in the morning; the hospital; a surgeon gets ready for a hip replacement.
c, at = cw('S10')
scene('S10', [
    dict(t='flip', x=480, y=330, s=300, head='Day One', color='red', pages=[[0, '6:00 AM']]),
    {**HOSP, 'lights': [[0, 0], [at('hospital', -0.2), 0], [at('hospital', 1.2), 1]]},
    ch('kiki', 560, 950, 330, [[0, 'neutral'], [at('getting ready'), 'happy']], hat=False, wear=SURGEON(), at=at('surgeon')),
    tx('Surgeon', 560, 1010, 40, 'paper', at=at('surgeon', 0.3), until=at('hip', -0.2)),
    tx('Hip Replacement', 1280, 150, 70, 'lemon', at=at('hip')),
])

# S11: prophylaxis: a preventive dose before the first cut. Today it does nothing; the germs stay.
c, at = cw('S11')
s3 = sent('S11', 3)
scene('S11', [
    dict(t='x013_bed', x=1240, y=760, s=1.3, ident='bed', morphKey=key('pill', 'cobalt', 650, 200)),
    ch('kiki', 560, 950, 330, [[0, 'happy'], [c(s3), 'worried']], hat=False, wear=SURGEON(), pose=[[0, None], [at('dose'), 'point'], [at('prophylaxis', 1.0), None]]),
    dict(t='x013_pill', x=[[at('dose', -0.3), 900], [at('dose', 0.8), 1160]], y=[[at('dose', -0.3), 300], [at('dose', 0.8), 640]], s=70,
         at=at('dose', -0.3), until=c(s3 + 3.0), dead=[[c(s3 + 0.6), 0], [c(s3 + 1.6), 1]], morphKey=key('pill', 'flamingo', 140, 60)),
    tx('Prophylaxis', 1240, 150, 80, 'lemon', at=at('prophylaxis', -0.1), until=at('prevention', -0.2)),
    tx('= Prevention', 1240, 150, 80, 'aqua', at=at('prevention')),
    dict(t='x013_crowd', x=1240, y=420, w=820, h=300, n=14, r=26, frame=False, nsurv=0, color='lemon',
         kill=[[at('kill the bacteria', -0.2), 0], [at('infection'), 1]], at=c(sent('S11', 2) - 0.5), until=c(s3)),
    dict(t='x013_crowd', x=1240, y=420, w=820, h=300, n=14, r=26, frame=False, nsurv=14, color='lemon',
         at=c(s3 + 0.4), capped=0),
    tx('Today: Nothing', 1240, 620, 64, 'red', at=at('does nothing')),
])

# S12: the operation goes perfectly; the danger comes after: every cut is an open door; bacteria are everywhere.
c, at = cw('S12')
s2 = sent('S12', 2)
scene('S12', [
    ch('kiki', 400, 950, 330, [[0, 'proud'], [c(sent('S12', 1)), 'worried']], hat=False, wear=SURGEON(), pose=[[0, 'armsUp'], [c(1.6), None]]),
    tx('Operation: Perfect', 1150, 150, 76, 'aqua', until=c(sent('S12', 1) - 0.1)),
    tx('The Danger Comes After', 1150, 150, 76, 'red', at=c(sent('S12', 1))),
    dict(t='x013_skin', x=1150, y=520, w=1300, cut=[[at('cut', -0.3), 0], [at('cut', 0.6), 1]], germs=[[at('open door'), 0], [at('everywhere', 0.5), 1]],
         at=c(1.0), morphKey=key('pill', 'flamingo', 1300, 260)),
    tx('An Open Door', 1150, 330, 56, 'paper', at=at('open door')),
    chips(['On Our Skin', 'In Our Noses', 'In Our Guts'], 1150, 860, on_at([at('on our skin'), at('in our noses'), at('in our guts')]), gap=400, color='lemon', size=46),
])

# S13: the 2015 model: lose just 30% of the preventive power: about 120,000 extra infections and 6,300 deaths a year (US).
c, at = cw('S13')
s1 = sent('S13', 1)
scene('S13', [
    ch('stella', **GUIDE, expr=[[0, 'thinking'], [at('120,000'), 'shocked'], [at('6,300'), 'sad']], pose=[[0, 'chin'], [c(s1), None]]),
    dict(t='paper', x=760, y=520, w=380, h=480, title='2015 Study', lines=5, tilt=-4, at=c(0.2), morphKey=key('tall', 'paper', 380, 480)),
    bar(1050, 330, [[0, 1], [at('thirty percent', -0.1), 1], [at('thirty percent', 1.0), 0.7]], 'Preventive Antibiotics: Power',
        val=[[0, '100%'], [at('thirty percent', 0.5), '70%']], color='aqua', w=720),
    tx('United States', 1410, 160, 54, 'paper', at=at('United States')),
    chips(['Surgery', 'Cancer Care'], 1410, 450, on_at([at('surgery'), at('cancer care')]), gap=330, color='aqua', size=44, until=c(s1 - 0.2)),
    counter(0, 120000, x=1410, y=560, size=110, at=at('120,000', -0.2), secs=1.6, color='lemon'),
    tx('Extra Infections a Year', 1410, 650, 46, 'paper', at=at('120,000', 0.4)),
    counter(0, 6300, x=1410, y=800, size=110, at=at('6,300', -0.2), secs=1.4, color='red'),
    tx('Extra Deaths a Year', 1410, 890, 46, 'paper', at=at('6,300', 0.4)),
    badge(1700, 470, at=at('every year')),
    cap('Teillant et al., Lancet Infectious Diseases 2015 (model)', at=c(s1)),
])
S13_KEEP = [dict(t='paper', x=760, y=520, w=380, h=480, title='2015 Study', lines=5, tilt=-4, morphKey=key('tall', 'paper', 380, 480)),
            tx('United States', 1410, 160, 54, 'paper')]

# S14: that was thirty percent; in our world it is one hundred.
c, at = cw('S14')
scene('S14', [
    ch('stella', **GUIDE, expr=[[0, 'sad'], [at('one hundred'), 'scared']]),
    {**S13_KEEP[0], 'opacity': [[0, 1], [at('In our world', -0.3), 1], [at('In our world', 0.5), 0.35]]},
    S13_KEEP[1],
    bar(1050, 330, [[0, 0.7], [at('one hundred', -0.2), 0.7], [at('one hundred', 1.0), 0.0]], 'Preventive Antibiotics: Power',
        val=[[0, '70%'], [at('one hundred', 0.5), '0%']], color='aqua', w=720),
    tx('30%', 1410, 620, 150, 'lemon', at=c(0.6), until=at('In our world')),
    stamp('100%', 1410, 640, at=at('one hundred'), size=190),
])

# S15: hospitals cancel: hip replacements on hold, knee surgery on hold, anything that can wait, waits.
c, at = cw('S15')
rows = [('Hip Replacements', 'Hip replacements', 'on hold'), ('Knee Surgery', 'Knee surgery', 'on hold'), ('Anything That Can Wait', 'Anything', 'waits')]
els = [{**HOSP, 'x': 620, 'y': 600, 's': 0.9, 'lights': [[0, 1], [at('cancel'), 1], [at('cancel', 1.5), 0.3]]},
       ch('kiki', 250, 950, 300, [[0, 'neutral'], [at('cancel'), 'sad']], hat=False, wear=SURGEON()),
       tx('They Cancel', 1300, 140, 80, 'red', at=at('cancel'), sfx=[[at('cancel'), 'impact', 2]])]
for i, (label, word, hold) in enumerate(rows):
    y = 360 + i * 190
    els += [dict(t='rect', x=1350, y=y, w=820, h=140, rx=28, fill='grid', stroke='paper', sw=4, at=at(word, -0.2)),
            tx(label, 1250, y, 50, 'paper', at=at(word)),
            stamp('On Hold' if hold == 'on hold' else 'Waits', 1600, y, at=at(hold, 0, nth=0 if i == 0 else (1 if i == 1 else 0)) if hold == 'on hold' else at('waits'), size=54)]
scene('S15', els)

# S16: chemo knocks down the body's defences; antibiotics are the safety net; 1 in 4 infections after chemo for blood cancers already resists.
c, at = cw('S16')
s3, s4 = sent('S16', 3), sent('S16', 4)
TRAP = dict(t='x013_trapeze', x=1250, y=560, w=900, ident='trapeze', morphKey=key('square', 'paper', 900, 620))
scene('S16', [
    ch('ollie', 450, 950, 330, [[0, 'neutral'], [at('drop very low'), 'worried'], [c(s4), 'shocked']], hat=False, wear=YOU()),
    tx('Chemotherapy', 1250, 140, 80, 'lemon', until=c(s3 - 0.2)),
    dict(t='x013_crowd', x=1000, y=480, w=560, h=360, n=16, r=22, shape='ball', color='grape', nsurv=0,
         kill=[[at('kills cells', 0.2), 0], [at('Cancer cells', 0.2), 0.7]], at=c(0.8), until=c(s3 - 0.2)),
    tx('Cancer Cells', 1000, 720, 46, 'grape', at=at('Cancer cells'), until=c(s3 - 0.2)),
    dict(t='x013_crowd', x=1550, y=480, w=480, h=360, n=12, r=22, shape='ball', color='aqua', nsurv=0,
         kill=[[at('so do', 0), 0], [at('immune system', 0.8), 0.6]], at=at('so do', -0.5), until=c(s3 - 0.2)),
    tx('Immune Cells', 1550, 720, 46, 'aqua', at=at('immune system'), until=c(s3 - 0.2)),
    bar(870, 300, [[c(s3 - 0.1), 1], [at('drop very low', 0.6), 0.15]], "The Body's Defences", color='aqua', w=760, at=c(s3 - 0.2), until=c(s4 - 0.2)),
    {**TRAP, 'at': at('safety net', -0.6), 'until': c(s4 - 0.2), 'net': 1},
    tx('Antibiotics = The Safety Net', 1250, 140, 70, 'lemon', at=at('safety net'), until=c(s4 - 0.2)),
    people(1250, 520, 4, [[at('one in four', 0.3), 0], [at('one in four', 1.0), 1]], gap=170, size=150, color='red', at=c(s4)),
    tx('1 in 4 Already Resists', 1250, 780, 64, 'red', at=at('already resists')),
    tx('Infections After Chemo for Blood Cancers', 1250, 160, 54, 'paper', at=at('after chemo')),
    cap('Teillant et al., Lancet Infectious Diseases 2015', at=c(s4)),
])

# S17: without the net, every round of chemo becomes a gamble.
c, at = cw('S17')
scene('S17', [
    ch('ollie', 450, 950, 330, [[0, 'worried'], [at('gamble'), 'scared']], hat=False, wear=YOU()),
    {**TRAP, 'net': [[0, 1], [at('Without that net', 0.2), 1], [at('net', 1.2), 0]], 'sfx': [[at('net', 0.4), 'glide_down', 2]]},
    tx('A Gamble', 1250, 140, 84, 'red', at=at('gamble')),
])

# S18: organ transplants have the same problem; so do caesarean sections.
c, at = cw('S18')
scene('S18', [
    ch('ollie', 450, 950, 330, 'worried', hat=False, wear=YOU()),
    {**TRAP, 'net': 0, 'x': [[0, 1250], [c(1.6), 1500]], 'y': [[0, 560], [c(1.6), 600]], 'w': [[0, 900], [c(1.6), 600]], 'swing': [[0, 22], [c(2.0), 14]]},
    dict(t='rect', x=1000, y=380, w=640, h=170, rx=36, fill='grid', stroke='aqua', sw=5, at=at('Organ', -0.2)),
    tx('Organ Transplants', 1000, 380, 58, 'aqua', at=at('Organ')),
    dict(t='rect', x=1000, y=640, w=640, h=170, rx=36, fill='grid', stroke='lemon', sw=5, at=at('caesarean', -0.2)),
    tx('Caesarean Sections', 1000, 640, 58, 'lemon', at=at('caesarean')),
    tx('Same Problem', 1000, 150, 76, 'paper', at=at('same problem')),
    cap('Teillant et al., Lancet Infectious Diseases 2015', at=c(sent('S18', 1))),
])

# S19: the pattern: the operation is not the problem, the infection afterwards is. A trapeze act with the net taken away.
c, at = cw('S19')
s3 = sent('S19', 3)
scene('S19', [
    ch('kiki', 250, 950, 320, [[0, 'thinking'], [at('Until one goes wrong'), 'scared']], hat=False, wear=SURGEON(), pose=[[0, 'chin'], [c(4.0), None]]),
    tx('The Pattern', 1150, 140, 80, 'lemon', until=c(s3 - 0.2)),
    dict(t='rect', x=900, y=480, w=620, h=170, rx=36, fill='grid', stroke='aqua', sw=5, at=at('operation', -0.2), until=c(s3 - 0.2)),
    tx('The Operation', 900, 480, 56, 'aqua', at=at('operation'), until=c(s3 - 0.2)),
    dict(t='strike', x=900, y=480, s=180, at=at('not the problem'), until=c(s3 - 0.2)),
    dict(t='rect', x=1550, y=480, w=620, h=170, rx=36, fill='grid', stroke='red', sw=5, at=at('infection afterwards', -0.2), until=c(s3 - 0.2)),
    tx('The Infection After', 1550, 480, 56, 'red', at=at('infection afterwards'), until=c(s3 - 0.2)),
    {**TRAP, 'x': 1200, 'at': c(s3 - 0.3), 'net': [[0, 1], [at('taken away', -0.2), 1], [at('taken away', 1.8), 0]], 'swing': [[0, 22], [at('trapeze'), 30]], 'fall': [[at('Until one', 0.3), 0], [at('goes wrong', 0.6), 1]],
     'sfx': [[at('taken away', 0.2), 'glide_down', 2]]},
    tx('Modern Medicine', 1200, 140, 76, 'paper', at=c(s3)),
    tx('The Tricks Still Work...', 1200, 900, 56, 'aqua', at=at('tricks'), until=at('Until one', -0.1)),
    tx('Until One Goes Wrong', 1200, 900, 60, 'red', at=at('Until one')),
])

# ================================================================ 4. Week One: Ordinary Life
# S20: outside the hospital things feel normal, for a few days.
c, at = cw('S20')
scene('S20', [
    dict(t='town', x=1150, y=700, w=1500, morphKey=key('square', 'grid', 1200, 300)),
    ch('ollie', [[0, 420], [c(2.4), 700]], 950, 340, [[0, 'happy']], hat=False, wear=YOU(), motion=[[0, 'idle'], [c(0.2), 'walk'], [c(2.4), 'idle']], at=0),
    dict(t='flip', x=1500, y=300, s=260, head='Week One', color='cobalt', pages=[[0, 'Monday'], [at('few days', -0.2), 'Tuesday'], [at('few days', 0.6), 'Wednesday']]),
    tx('Feels Normal', 1000, 150, 76, 'aqua', at=at('normal')),
])

# S21: a child's sore throat; strep; untreated it can lead to rheumatic fever, which can damage the heart valves.
c, at = cw('S21')
scene('S21', [
    ch('kiki', 350, 950, 260, [[0, 'sad'], [at('heart'), 'worried']], hat=False, wear=[neck('kiki', 'x013_scarf', 26)]),
    tx('Sore Throat', 650, 230, 56, 'paper', at=at('sore throat', -0.1)),
    thing('tissue', 650, 480, 200, at=at('sore throat', -0.2), until=at('caused by', -0.1)),
    dict(t='x013_crowd', x=650, y=480, w=380, h=260, n=9, r=26, shape='ball', color='flamingo', frame=True, nsurv=0, at=at('caused by'),
         morphKey=key('circle', 'grid', 380, 260)),
    tx('Strep', 650, 680, 60, 'flamingo', at=at('strep')),
    dict(t='arrow', x=880, y=480, dx=180, dy=0, color='paper', w=8, at=at('can lead to')),
    dict(t='x013_thermo', x=1240, y=480, s=320, level=[[at('rheumatic', -0.3), 0.3], [at('fever', 0.8), 0.95]], at=at('rheumatic', -0.4)),
    tx('Rheumatic Fever', 1240, 230, 56, 'red', at=at('rheumatic')),
    dict(t='arrow', x=1400, y=480, dx=160, dy=0, color='paper', w=8, at=at('damage')),
    dict(t='icon', k='heart', x=1720, y=480, s=[[at('valves', -0.2), 200], [at('valves', 0.6), 220]], color='red', at=at('damage', 0.2)),
    tx('Heart Valves', 1720, 680, 56, 'paper', at=at('valves')),
    cap('CDC, About Rheumatic Fever', at=c(sent('S21', 2))),
])

# S22: a urinary tract infection; infections of the urinary tract, lungs, skin and gut most often lead to sepsis.
c, at = cw('S22')
parts = [('Urinary Tract', 'urinary tract', 1), ('Lungs', 'lungs', 0), ('Skin', 'skin', 0), ('Gut', 'gut', 0)]
pos = [(800, 360), (800, 560), (800, 760), (800, 960)]
els = [ch('tess', 300, 950, 320, [[0, 'worried'], [at('sepsis'), 'scared']], hat=False),
       germ(470, 560, 60, 'lemon', 'rod', until=c(sent('S22', 1) + 1.0)),
       tx('Urinary Tract Infection', 1100, 140, 66, 'lemon', until=c(sent('S22', 1) - 0.1))]
for i, (label, word, nth) in enumerate(parts):
    x, y = 850, 330 + i * 170
    els += [chips([label], x, y, [[0, 0], [at(word, -0.1, nth=nth), 0], [at(word, 0.2, nth=nth), 1]], color='aqua', size=50),
            dict(t='line', x=x + 200, y=y, dx=1450 - (x + 200), dy=580 - y, color='paper', w=5, at=at(word, 0.1, nth=nth), secs=0.8)]
els += [dict(t='circle', x=1580, y=580, r=[[at('sepsis', -0.3), 0], [at('sepsis', 0.5), 150]], fill='red', at=at('sepsis', -0.3),
             morphKey=key('circle', 'red', 300), sfx=[[at('sepsis'), 'big', 3]]),
        tx('Sepsis', 1580, 580, 72, 'paper', at=at('sepsis', 0.1)),
        tx("The Body's Reaction Damages Its Own Organs", 1150, 140, 54, 'paper', at=at("body's reaction")),
        cap('CDC, About Sepsis', at=c(sent('S22', 1)))]
scene('S22', els)

# S23: a scraped knee, a cat scratch, a blister from new shoes: every small wound is a small bet. Back with Calvin.
c, at = cw('S23')
s4 = sent('S23', 4)
scene('S23', [
    ch('ollie', 300, 950, 320, [[0, 'neutral'], [at('small bet'), 'worried']], hat=False, wear=YOU()),
    thing('bandage', 760, 420, 260, at=at('scraped knee', -0.2), until=c(s4)),
    thing('cat', 1180, 430, 240, act=[[at('cat scratch'), 0], [at('cat scratch', 0.6), 1]], at=at('cat scratch', -0.2), until=c(s4)),
    dict(t='x013_shoe', x=1600, y=440, s=300, blister=[[at('blister'), 0], [at('blister', 0.6), 1]], at=at('blister', -0.3), until=c(s4),
         ident='shoe', morphKey=key('pill', 'paper', 300, 110)),
    chips(['Scraped Knee', 'Cat Scratch', 'Blister'], 1180, 650, on_at([at('scraped knee'), at('cat scratch'), at('blister')]), gap=420, color='paper', size=44, until=c(s4)),
    tx('Every Small Wound = A Small Bet', 1180, 150, 66, 'lemon', at=at('every small wound')),
    mem('1924', at=c(s4 - 0.2)),
    {**COURT, 'x': 1180, 'y': 760, 'w': 1100, 'at': c(s4), 'ball': 1},
    ch('bo', 1180, 930, 300, 'happy', hat=False, wear=CALVIN(), at=c(s4 + 0.3), entrance='none', opacity=[[0, 0], [c(s4 + 0.3), 0], [c(s4 + 1.3), 0.85]]),
])

# S24: the old killers: TB killed about 1.25 million in 2023 with working drugs; about 400,000 had drug-resistant TB.
c, at = cw('S24')
s1, s2, s3 = sent('S24', 1), sent('S24', 2), sent('S24', 3)
scene('S24', [
    ch('stella', **GUIDE, expr=[[0, 'neutral'], [at('1.25'), 'sad'], [c(s3), 'scared']]),
    tx('The Old Killers', 1150, 140, 80, 'paper', until=c(s1)),
    dict(t='x013_thing', k='lungs', x=760, y=540, s=380, act=[[c(s1), 0], [at('1.25'), 1]], morphKey=key('circle', 'flamingo', 300)),
    tx('Tuberculosis', 1350, 300, 70, 'lemon', at=at('Tuberculosis')),
    counter(0, 1.25, x=1350, y=460, suffix=' Million', dec=2, size=100, at=at('1.25', -0.2), secs=1.5, color='red'),
    tx('Died in 2023, With Working Drugs', 1350, 560, 46, 'paper', at=at('in a world')),
    dict(t='x013_crowd', x=1350, y=760, w=600, h=220, n=10, r=22, color='aqua', frame=False, nsurv=10,
         capped=[[at('resists', -0.4), 0], [at('resists', 0.6), 1]], at=c(s2 - 0.3)),
    counter(0, 400000, x=1350, y=660, size=70, at=at('400,000', -0.2), secs=1.3, color='tangerine'),
    tx('Drug-Resistant TB', 1350, 930, 50, 'tangerine', at=at('resists')),
    stamp('Worse', 760, 260, at=at('worse'), size=110),
    cap('WHO Global TB Report, Oct 2024', at=c(s1)),
])

# S25: farms: in 2020 farm animals were given an estimated 99,500 tonnes of antimicrobial drugs.
c, at = cw('S25')
scene('S25', [
    ch('stella', **GUIDE, expr=[[0, 'neutral'], [at('99,500'), 'shocked']]),
    thing('barn', 760, 600, 320, morphKey=key('triangle', 'red', 340, 320)),
    tx('Even Farms', 1150, 140, 80, 'paper', until=c(sent('S25', 1))),
    counter(0, 99500, x=1380, y=450, suffix=' Tonnes', size=110, at=at('99,500', -0.3), secs=2.0, color='lemon'),
    tx('Antimicrobials Given to Farm Animals, 2020', 1380, 570, 46, 'paper', at=at('antimicrobial')),
    *[{**pill(1100 + (i % 6) * 110, 760 + (i // 6) * 70, 40, color=COLS[i % 6], rot0=(i * 37) % 90 - 45, at=at('given', -0.3 + 0.08 * i)),
       'y': [[at('given', -0.3 + 0.08 * i), 640], [at('given', 0.4 + 0.08 * i), 760 + (i // 6) * 70]]} for i in range(12)],
    badge(1680, 360, at=at('estimated')),
    cap('Mulchandani et al., PLOS Global Public Health 2023 (estimate)', at=c(sent('S25', 1))),
])

# ================================================================ 5. We Have Been Here Before
# S26: how bad would it get? We don't have to guess; we have to remember. Time runs back to 1900.
c, at = cw('S26')
TL = dict(t='timeline', x=960, y=560, ident='timeline', morphKey=key('pill', 'paper', 1520, 12))
scene('S26', [
    ch('stella', **GUIDE, expr=[[0, 'thinking'], [at('remember'), 'happy']], pose=[[0, 'chin'], [at('remember'), None]]),
    {**TL, 'sweep': [[at('remember', -0.6), 2026], [c(secs('S26') - 0.2), 1900]]},
    tx('We Just Have to Remember', 1080, 160, 76, 'lemon', at=at('remember')),
    mem('1900', at=at('remember', 0.3), tag=[[0, 0], [c(secs('S26') - 1.0), 0], [c(secs('S26') - 0.2), 1]]),
])

# S27: 1900: pneumonia, TB, diarrhoea; with diphtheria, one in every three deaths; 40% of those deaths were children under five.
c, at = cw('S27')
s1, s2 = sent('S27', 1), sent('S27', 2)
scene('S27', [
    mem('1900'),
    tx('United States, 1900: Biggest Killers', 1000, 140, 64, 'paper'),
    chips(['Pneumonia', 'Tuberculosis', 'Diarrhoea', 'Diphtheria'], 700, 330, on_at([at('pneumonia'), at('tuberculosis'), at('diarrhoea'), at('diphtheria')]),
          vertical=True, gap=130, color='lemon', size=50, colors=['lemon', 'lemon', 'lemon', 'tangerine'], morphKey=key('pill', 'lemon', 400, 120)),
    people(1350, 430, 3, [[at('one in every three', 0.2), 0], [at('one in every three', 1.0), 1]], gap=200, size=170, color='red'),
    tx('1 in 3 Deaths', 1350, 650, 66, 'red', at=at('one in every three', 0.4)),
    people(1350, 820, 10, [[at('forty percent', 0.1), 0], [at('children under five', 0.5), 4]], gap=80, size=62, color='tangerine', at=c(s2 - 0.2)),
    tx('40% Were Children Under 5', 1350, 950, 50, 'tangerine', at=at('children under five')),
    cap('CDC MMWR 1999, Achievements in Public Health', at=c(s1)),
])

# S28: to be fair, clean water, better food and vaccines did a huge amount too; but some infections only became beatable with these drugs.
c, at = cw('S28')
s2 = sent('S28', 2)
scene('S28', [
    mem('1900'),
    ch('stella', **GUIDE, expr=[[0, 'thinking'], [c(s2), 'proud']]),
    tx('To Be Fair', 1150, 140, 80, 'paper', until=c(s2 - 0.1)),
    thing('tap', 760, 480, 220, act=[[at('Clean water'), 0], [at('Clean water', 0.8), 1]], at=at('Clean water', -0.2)),
    thing('barn', 1150, 500, 220, at=at('better food', -0.2)),
    thing('syringe', 1540, 480, 220, act=[[at('vaccines'), 0], [at('vaccines', 0.8), 1]], at=at('vaccines', -0.2)),
    chips(['Clean Water', 'Better Food', 'Vaccines'], 1150, 720, on_at([at('Clean water'), at('better food'), at('vaccines')]), gap=390, color='aqua', size=46),
    {**pill(1150, 860, 70, motion='float', sfx=[[at('drugs arrived'), 'reveal', 2]]),
     'y': [[0, 480], [at('Clean water', -0.6), 480], [at('Clean water', 0.2), 860]], 's': [[0, 110], [at('Clean water', -0.6), 110], [at('Clean water', 0.2), 70]]},
    tx('Not the Only Reason', 1150, 330, 56, 'paper', until=at('Clean water', -0.3)),
    tx('Some Infections Needed the Drugs', 1150, 140, 66, 'lemon', at=at('only really')),
    cap('CDC MMWR 1999', at=c(0.5)),
])

# S29: puerperal fever killed huge numbers of new mothers; mid-1930s London starts the first antibacterial drugs; by the 1950s it is rare.
c, at = cw('S29')
s2, s3 = sent('S29', 2), sent('S29', 3)
scene('S29', [
    mem([[0, '1920s'], [at('mid-1930s', -0.2), '1930s'], [at('1950s', -0.2), '1950s']]),
    tx('Childbirth', 1100, 140, 76, 'paper', until=at('puerperal', -0.1)),
    tx('Puerperal Fever', 1100, 140, 76, 'red', at=at('puerperal')),
    dict(t='x013_thermo', x=520, y=560, s=420, level=[[0, 0.3], [at('fever', 0.5), 0.92], [at('fell sharply', -0.3), 0.92], [at('fell sharply', 1.0), 0.35]],
         morphKey=key('tall', 'paper', 120, 400)),
    bar(820, 400, [[at('killed', -0.2), 0], [at('new mothers'), 0.9], [at('fell sharply', -0.3), 0.9], [at('fell sharply', 1.0), 0.3], [at('rare', 0), 0.05]],
        'Deaths of New Mothers', color='red', w=900),
    tx('No Real Treatment', 1270, 520, 54, 'paper', at=at('no real treatment'), until=c(s2)),
    tx('London Hospital: First Antibacterial Drugs', 1270, 600, 50, 'aqua', at=at('London')),
    pill(1270, 760, 70, at=at('antibacterial', -0.3), motion='float', color='aqua'),
    tx('Rare by the 1950s', 1270, 900, 60, 'lemon', at=at('rare')),
    cap('Embryo Project Encyclopedia, Arizona State University', at=c(s2)),
])

# S30: the drug most people know arrived around the same time. By accident.
c, at = cw('S30')
VIAL = dict(t='x013_vial', label='Penicillin', ident='vial', morphKey=key('tall', 'paper', 100, 230))
scene('S30', [
    mem('1920s'),
    ch('stella', **GUIDE, expr=[[0, 'happy'], [at('accident'), 'amazed']]),
    {**VIAL, 'x': 1100, 'y': 520, 's': 280, 'fill': 0.8},
    tx('The Drug Most People Know', 1100, 150, 70, 'paper', until=at('By accident', -0.1)),
    stamp('By Accident!', 1100, 860, at=at('accident'), color='lemon', size=96),
])

# S31: 3 September 1928, Fleming back from holiday; old dishes; in one, a patch of mould and a clear ring where bacteria died.
c, at = cw('S31')
s1 = sent('S31', 1)
DISH = dict(t='x013_dish', ident='dish', morphKey=key('circle', 'lemon', 560))
scene('S31', [
    mem('1928'),
    ch('reggie', 400, 950, 360, [[0, 'happy'], [at('saw something odd'), 'thinking'], [at('clear ring'), 'amazed']], hat=False, wear=FLEMING()),
    name_tag('Alexander Fleming', 400, 1010, at=at('Alexander Fleming', 0.3)),
    dict(t='flip', x=1150, y=330, s=280, head='1928', color='red', pages=[[0, '3 Sept']], until=at('old dishes', -0.2)),
    tx('Back From Holiday', 1150, 140, 66, 'paper', at=at('holiday'), until=at('old dishes', -0.2)),
    *[{**DISH, 'ident': f'dish{i}', 'x': 1000 + i * 260, 'y': 760, 'r': 110, 'colonies': 1, 'at': at('old dishes', -0.2 + 0.15 * i), 'until': at('in one of them', 0.6)} for i in range(3)],
    {**DISH, 'x': [[at('in one of them'), 1260], [at('in one of them', 0.9), 1200]], 'y': [[at('in one of them'), 760], [at('in one of them', 0.9), 560]],
     'r': [[at('in one of them'), 110], [at('in one of them', 0.9), 300]], 'colonies': 1,
     'mould': [[at('patch of mould', -0.2), 0], [at('patch of mould', 1.2), 1]], 'ring': [[at('clear ring', -0.1), 0], [at('bacteria had died', 0.6), 1]],
     'at': at('in one of them', -0.1), 'sfx': [[at('clear ring'), 'reveal', 3]]},
    tx('Mould', 1200, 140, 70, 'aqua', at=at('patch of mould')),
    cap('American Chemical Society, Discovery of Penicillin', at=c(s1)),
])

# S32: that mould made penicillin, but for ten years nobody could make enough; from 1939 Florey and Chain in Oxford purified it.
c, at = cw('S32')
s1, s2 = sent('S32', 1), sent('S32', 2)
scene('S32', [
    mem([[0, '1928'], [at('1939', -0.2), '1939']]),
    ch('reggie', 300, 950, 330, [[0, 'happy'], [c(s1), 'sad']], hat=False, wear=FLEMING()),
    {**DISH, 'x': [[0, 1200], [c(1.4), 700]], 'y': [[0, 560], [c(1.4), 420]], 'r': [[0, 300], [c(1.4), 170]], 'colonies': 1, 'mould': 1, 'ring': 1},
    tx('Penicillin', 1100, 140, 80, 'lemon', at=at('penicillin')),
    {**VIAL, 'x': 1100, 'y': 500, 's': 260, 'fill': [[0, 0.04], [at('purified', 0.2), 0.04], [at('purified', 1.6), 0.3]], 'at': at('penicillin', 0.3)},
    tx('Not Enough to Treat Anyone', 1100, 760, 54, 'red', at=at('nobody could make'), until=c(s2 - 0.2)),
    ch('ollie', 1500, 950, 320, [[0, 'thinking'], [at('purified'), 'excited']], hat=False, wear=FLOREY(), at=at('Howard Florey', -0.3)),
    name_tag('Howard Florey', 1500, 1010, at=at('Howard Florey', 0.2)),
    ch('tess', 1780, 950, 300, [[0, 'thinking'], [at('purified'), 'excited']], hat=False, wear=CHAIN(), at=at('Ernst Chain', -0.3)),
    name_tag('Ernst Chain', 1780, 1010, at=at('Ernst Chain', 0.2)),
    tx('Oxford, 1939', 1100, 760, 60, 'aqua', at=at('Oxford')),
    cap('American Chemical Society', at=c(s2)),
])

# S33: the first patient, policeman Albert Alexander; the popular rose-thorn story; historians think a bombing raid is more likely.
c, at = cw('S33')
scene('S33', [
    mem('1940'),
    ch('bo', 560, 950, 360, [[0, 'happy'], [at('bombing raid'), 'worried']], hat=False, wear=ALBERT(), at=at('policeman', -0.4)),
    name_tag('Albert Alexander, Police Officer', 560, 1010, at=at('Albert Alexander', 0.2)),
    tx('The First Patient', 1300, 150, 76, 'lemon', until=at('rose thorn', -0.3)),
    dict(t='rect', x=1300, y=430, w=680, h=180, rx=36, fill='grid', stroke='paper', sw=5, at=at('rose thorn', -0.3)),
    tx('Popular Story: A Rose Thorn', 1300, 430, 50, 'paper', at=at('rose thorn')),
    dict(t='strike', x=1300, y=430, s=200, at=at('Historians')),
    dict(t='rect', x=1300, y=720, w=680, h=180, rx=36, fill='grid', stroke='lemon', sw=5, at=at('Historians', 0.2)),
    tx('More Likely: A Bombing Raid', 1300, 720, 50, 'lemon', at=at('bombing raid')),
    cap('Albert Alexander (police officer), Wikipedia, with sources', at=c(sent('S33', 1))),
])

# S34: early 1941, dangerously ill; 12 February first dose; within a day the fever drops and he eats again.
c, at = cw('S34')
scene('S34', [
    mem('1941'),
    dict(t='x013_bed', x=1250, y=780, s=1.2, ident='bed', morphKey=key('pill', 'cobalt', 620, 190), still=False),
    ch('bo', 560, 950, 340, [[0, 'sad'], [at('fever dropped'), 'neutral'], [at('eat again'), 'happy']], hat=False, wear=ALBERT()),
    dict(t='x013_thermo', x=1700, y=440, s=360, level=[[0, 0.9], [at('fever dropped', -0.2), 0.9], [at('fever dropped', 1.2), 0.4]]),
    dict(t='flip', x=1050, y=320, s=260, head='1941', color='red', pages=[[0, 'Feb'], [at('twelfth', -0.2), '12 Feb'], [at('Within a day', 0), '13 Feb']]),
    {**VIAL, 'x': 1350, 'y': 380, 's': 200, 'fill': [[0, 0.3], [at('first dose'), 0.3], [at('first dose', 1.2), 0.22]], 'at': at('first dose', -0.4)},
    tx('First Dose of Penicillin', 1200, 140, 66, 'lemon', at=at('first dose')),
    tx('Fever Down', 1760, 690, 54, 'aqua', at=at('fever dropped')),
    cap('Albert Alexander (police officer), Wikipedia', at=c(1.0)),
])

# S35: so little penicillin they recycled it from his urine; after five days it was gone; the infection came back; he died 15 March 1941.
c, at = cw('S35')
s1, s2 = sent('S35', 1), sent('S35', 2)
scene('S35', [
    mem('1941'),
    dict(t='x013_bed', x=1250, y=780, s=1.2, ident='bed', morphKey=key('pill', 'cobalt', 620, 190)),
    ch('bo', 560, 950, 340, [[0, 'happy'], [c(s2), 'sad']], hat=False, wear=ALBERT(),
       opacity=[[0, 1], [at('died', -0.3), 1], [at('died', 1.6), 0]], motion='still'),
    {**VIAL, 'x': 1350, 'y': 380, 's': 200, 'fill': [[0, 0.22], [c(s1), 0.12], [at('it was gone', 0.6), 0.0]]},
    tx('So Little Penicillin', 1200, 140, 66, 'paper', until=c(s1 - 0.1)),
    dict(t='arrow', x=1500, y=300, dx=-90, dy=-60, color='aqua', w=8, at=at('use it again', -0.2), until=c(s1)),
    dict(t='arrow', x=1200, y=470, dx=90, dy=60, color='aqua', w=8, at=at('use it again'), until=c(s1)),
    tx('Recycled From His Urine', 1350, 600, 50, 'aqua', at=at('urine'), until=c(s1)),
    dict(t='flip', x=1620, y=380, s=240, head='Doses', color='cobalt',
         pages=[[0, 'Day 1']] + [[round(c(s1 + 0.4 * k), 4), f'Day {k + 1}'] for k in range(1, 5)] + [[at('gone'), 'Gone']]),
    tx('After Five Days: Gone', 1200, 140, 66, 'red', at=at('five days')),
    tx('15 March 1941', 560, 1010, 40, 'paper', at=at('fifteenth', 0.2)),
])

# S36: he did not die because penicillin failed; he died because there was not enough.
c, at = cw('S36')
scene('S36', [
    mem('1941'),
    {**VIAL, 'x': [[0, 1350], [c(1.2), 960]], 'y': [[0, 380], [c(1.2), 520]], 's': [[0, 200], [c(1.2), 340]], 'fill': 0},
    tx('Penicillin Failed', 960, 200, 70, 'paper', until=c(sent('S36', 1))),
    dict(t='strike', x=960, y=200, s=160, at=at('failed', 0.2), until=c(sent('S36', 1))),
    stamp('Not Enough', 960, 860, at=at('not enough'), size=110),
])

# S37: three years later, the story flipped: huge tanks, a strain from a mouldy melon in Peoria, 2.3 million doses before D-Day.
c, at = cw('S37')
s1, s2 = sent('S37', 1), sent('S37', 2)
scene('S37', [
    mem([[0, '1941'], [c(0.6), '1944']]),
    ch('stella', **GUIDE, expr=[[0, 'happy'], [at('2.3'), 'excited']]),
    tx('Three Years Later', 1100, 140, 76, 'lemon', until=c(s1)),
    thing('factory', 1100, 520, 300, at=at('American factories', -0.2), until=at('growing the mould', 0.2)),
    *[dict(t='x013_tank', x=760 + i * 280, y=[[at('growing the mould', -0.1 + 0.2 * i), 1300], [at('growing the mould', 0.8 + 0.2 * i), 560]], s=0.8,
           at=at('growing the mould', -0.1 + 0.2 * i), until=c(s2 - 0.2), morphKey=key('tall', 'paper', 190, 380)) for i in range(3)],
    dict(t='x013_melon', x=1600, y=560, s=1.3, mould=[[at('mouldy melon'), 0], [at('Peoria', 0.5), 1]], at=at('mouldy melon', -0.4), until=c(s2 - 0.2)),
    tx('Peoria, Illinois', 1600, 330, 50, 'paper', at=at('Peoria'), until=c(s2 - 0.2)),
    counter(0, 2.3, x=1100, y=420, suffix=' Million Doses', dec=1, size=96, at=at('2.3', -0.2), secs=1.5, color='lemon'),
    tx('Ready Before D-Day, 1944', 1100, 540, 54, 'paper', at=at('D-Day')),
    *[{**VIAL, 'ident': f'v{i}', 'x': 700 + i * 140, 'y': 790, 's': 120, 'fill': [[at('2.3'), 0], [at('2.3', 0.8 + 0.08 * i), 0.85]], 'at': at('2.3', -0.2 + 0.06 * i)} for i in range(7)],
    cap('National Geographic, How WWII Put Penicillin Into Every Pharmacy', at=c(s1)),
])

# ================================================================ 6. How Bacteria Fight Back
# S38: could antibiotics really stop working? The man who discovered penicillin saw it coming.
c, at = cw('S38')
scene('S38', [
    ch('stella', **GUIDE, expr=[[0, 'thinking'], [at('saw it coming'), 'amazed']], pose=[[0, 'chin'], [c(3.0), None]]),
    pill(1000, 480, 100, motion='float', dead=[[at('stop working', -0.2), 0], [at('stop working', 0.8), 0.5]]),
    tx('Could They Really Stop Working?', 1150, 150, 70, 'paper', until=c(sent('S38', 1))),
    ch('reggie', 1450, 950, 360, [[0, 'neutral'], [at('very early'), 'thinking']], hat=False, wear=FLEMING(), at=at('The man', -0.2)),
    name_tag('Alexander Fleming', 1450, 1010, at=at('discovered', 0.2)),
])

# S39: December 1945, the Nobel Prize: his warning about people underdosing themselves and making their microbes resistant.
c, at = cw('S39')
s1, s2 = sent('S39', 1), sent('S39', 2)
scene('S39', [
    mem('1945', at=0),
    thing('mic', 600, 780, 170, until=c(s2 - 0.3)),
    dict(t='circle', x=1150, y=470, r=[[at('Nobel', -0.2), 0], [at('Nobel', 0.6), 110]], fill='lemon', at=at('Nobel', -0.2), until=c(s1),
         morphKey=key('circle', 'lemon', 220), sfx=[[at('Nobel'), 'reveal', 2]]),
    dict(t='circle', x=1150, y=470, r=[[at('Nobel', 0.2), 0], [at('Nobel', 0.9), 78]], fill='none', stroke='paper', w=6, at=at('Nobel', 0.2), until=c(s1)),
    ch('reggie', 420, 950, 360, [[0, 'proud'], [c(s1), 'thinking'], [at('resistant'), 'worried']], hat=False, wear=FLEMING(),
       pose=[[0, None], [c(s2), 'point'], [c(s2 + 3.0), None]]),
    tx('Nobel Prize, December 1945', 1150, 140, 70, 'lemon', until=c(s2 - 0.3)),
    dict(t='x013_pill', x=1150, y=430, s=80, at=c(s1 + 0.2), until=c(s2 - 0.3), motion='float', morphKey=key('pill', 'flamingo', 160, 72)),
    tx('Sold to Anyone in the Shops', 1150, 600, 60, 'paper', at=at('shops'), until=c(s2 - 0.3)),
    dict(t='rect', x=1220, y=520, w=1160, h=460, rx=40, fill='grid', stroke='lemon', sw=5, at=c(s2 - 0.1)),
    tx('"The ignorant man may easily\nunderdose himself, and by exposing\nhis microbes to non-lethal quantities\nof the drug, make them resistant."', 1220, 520, 52, 'paper',
       at=at('the ignorant man', -0.2), font='body', w=1200),
    tx('Alexander Fleming, Nobel Lecture', 1220, 820, 38, 'lemon', at=at('the ignorant man', 1.0), font='body'),
    cap('Fleming, Nobel Lecture, 11 Dec 1945 (NobelPrize.org)', at=c(s2)),
])

# S40: a crowd of a billion bacteria; the antibiotic kills almost all; a few mutants survive; they multiply and pass on the protection.
c, at = cw('S40')
s = [sent('S40', k) for k in range(7)]
scene('S40', [
    ch('ollie', 250, 950, 320, [[0, 'neutral'], [at('kills almost all'), 'happy'], [at('mutation'), 'worried'], [at('They multiply'), 'scared']], hat=False, wear=YOU()),
    tx('A Billion Bacteria', 1150, 140, 76, 'paper', until=c(s[2] - 0.2)),
    dict(t='x013_crowd', x=1150, y=560, w=1200, h=640, n=80, r=26, color='aqua', nsurv=4, ident='crowd',
         kill=[[at('kills almost all', -0.3), 0], [at('But a few', -0.2), 1]], pills=[[at('take an antibiotic', -0.2), 0], [at('But a few', -0.2), 1]],
         capped=[[at('mutation', -0.4), 0], [at('mutation', 0.6), 1]], grow=[[at('They multiply', -0.1), 0], [c(s[6] + 1.5), 1]],
         morphKey=key('circle', 'grid', 1200, 640), sfx=[[at('kills almost all'), 'zap', 2]]),
    tx('Mutation', 1150, 140, 76, 'tangerine', at=at('mutation'), until=c(s[4] - 0.2)),
    tx('The Whole Place to Themselves', 1150, 140, 70, 'lemon', at=c(s[4]), until=c(s[5] - 0.2)),
    tx('They Multiply', 1150, 140, 76, 'tangerine', at=c(s[5])),
])

# S41: evolution, fast: E. coli can double every 20 minutes in the lab; a human generation takes decades.
c, at = cw('S41')
s1, s2 = sent('S41', 1), sent('S41', 2)
scene('S41', [
    ch('ollie', 250, 950, 320, [[0, 'thinking'], [at('twenty minutes'), 'amazed'], [c(s2), 'confused']], hat=False, wear=YOU()),
    tx('Evolution, Fast', 1150, 140, 76, 'lemon', until=c(s1)),
    dict(t='x013_crowd', x=1000, y=480, w=760, h=480, n=32, r=24, color='aqua', nsurv=1, frame=True, capped=1, kill=2,
         grow=[[at('E. coli', 0), 0], [c(s2 - 0.3), 1]], morphKey=key('circle', 'grid', 760, 480)),
    tx('E. Coli', 1000, 770, 56, 'aqua', at=at('E. coli')),
    dict(t='clock', x=1600, y=420, r=140, rate=3, label='20 min', at=at('twenty minutes', -0.4)),
    tx('Doubles Every 20 Minutes', 1600, 650, 50, 'paper', at=at('twenty minutes')),
    tx('Humans: Decades Per Generation', 1150, 880, 52, 'tangerine', at=at('decades')),
    cap('BioNumbers, Harvard (E. coli doubling time, ideal lab conditions)', at=c(s1)),
])

# S42: bacteria share: resistance genes on plasmids pass by direct contact, even to another species. Like learning by a handshake.
c, at = cw('S42')
s1, s3, s4 = sent('S42', 1), sent('S42', 3), sent('S42', 4)
scene('S42', [
    tx('Another Trick: Sharing', 1150, 140, 76, 'lemon', until=c(s4 - 0.2)),
    germ(820, 520, 110, 'aqua', capped=1, until=c(s4 - 0.2), ident='donor'),
    germ(1450, 520, 110, 'lemon', 'ball', capped=[[at('different species', 0.2), 0], [at('different species', 1.0), 1]], until=c(s4 - 0.2), ident='taker'),
    dict(t='x013_plasmid', x=820, y=520, r=34, dx=630, dy=0, f=[[at('pass these loops'), 0], [at('direct contact', 0.6), 1]], at=at('plasmids', -0.3),
         until=c(s4 - 0.2), sfx=[[at('pass these loops'), 'glide_up', 2]]),
    tx('Plasmid', 820, 330, 54, 'flamingo', at=at('plasmids'), until=c(s4 - 0.2)),
    tx('Direct Contact', 1130, 760, 54, 'paper', at=at('direct contact'), until=c(s4 - 0.2)),
    tx('Even a Different Species', 1450, 330, 50, 'lemon', at=at('different species'), until=c(s4 - 0.2)),
    ch('ollie', [[c(s4 - 0.5), 560], [at('shaking', 0.3), 860]], 950, 330, [[0, 'happy'], [at('shaking'), 'amazed']], hat=False, wear=YOU(), at=c(s4 - 0.5),
       pose=[[0, None], [at('shaking'), 'point']]),
    ch('tess', [[c(s4 - 0.5), 1400], [at('shaking', 0.3), 1100]], 950, 310, [[0, 'happy'], [at('learn a skill', 0.5), 'excited']], hat=False, at=c(s4 - 0.5),
       pose=[[0, None], [at('shaking'), 'waveL']]),
    tx('Learn a Skill by Shaking Hands', 980, 160, 70, 'aqua', at=at('learn a skill')),
    cap('American Society for Microbiology; Liu et al. 2016', at=c(s1)),
])

# S43: resistance is ancient: 30,000-year-old permafrost DNA had working resistance genes. Most antibiotics come from nature. We just joined the war.
c, at = cw('S43')
s = [sent('S43', k) for k in range(7)]
scene('S43', [
    ch('stella', **GUIDE, expr=[[0, 'thinking'], [at('working genes'), 'amazed'], [c(s[5]), 'proud']]),
    tx('Resistance Is Not New', 1150, 140, 76, 'lemon', until=c(s[2])),
    dict(t='x013_ice', x=1100, y=560, s=1.3, glow=[[at('working genes', -0.2), 0], [at('working genes', 1.0), 1]], at=c(s[1]),
         until=c(s[4] - 0.2), morphKey=key('square', 'cobalt', 560, 440)),
    tx('Canadian Permafrost', 1100, 140, 70, 'paper', at=at('Canadian permafrost'), until=c(s[4] - 0.2)),
    counter(0, 30000, x=1560, y=380, suffix=' Years', size=80, at=at('30,000', -0.2), secs=1.4, color='aqua'),
    tx('Working Resistance Genes', 1100, 900, 56, 'lemon', at=at('working genes'), until=c(s[4] - 0.2)),
    {**DISH, 'x': 1100, 'y': 520, 'r': 280, 'colonies': 1, 'mould': [[c(s[4]), 0.2], [at('moulds and bacteria'), 1]], 'ring': [[at('fight each other'), 0], [c(s[5] - 0.2), 1]],
     'at': c(s[4] - 0.1)},
    tx('Made by Nature: Moulds vs Bacteria', 1100, 140, 64, 'aqua', at=at('come from nature')),
    tx('We Just Joined the War', 1100, 920, 64, 'tangerine', at=at('We just joined')),
    cap("D'Costa et al., Nature 2011", at=c(s[1])),
])

# S44: methicillin 1959; resistant staph within a year (MRSA); the gene appeared in the mid-1940s, before the drug existed.
c, at = cw('S44')
s1, s2, s3, s4 = (sent('S44', k) for k in range(1, 5))
scene('S44', [
    ch('stella', **GUIDE, expr=[[0, 'neutral'], [at('MRSA'), 'worried'], [at('mid-1940s'), 'shocked']]),
    tx('Bacteria Learn Fast', 1150, 140, 76, 'lemon', until=c(s1)),
    {**TL, 'x': 1100, 'y': 640, 'drawn': True, 'marks': [dict(year=1959, label='Methicillin', at=at('1959'), off=at('mid-1940s', -0.9)),
                                                      dict(year=1945, label='Gene Already There', at=at('mid-1940s'))],
     'sweep': [[at('mid-1940s', -0.8), 1961], [at('mid-1940s', 0.6), 1945]]},
    pill(1100, 400, 80, color='aqua', at=at('methicillin', -0.2), dead=[[at('within about a year'), 0], [at('within about a year', 1.0), 1]]),
    germ(1450, 400, 80, 'lemon', 'ball', capped=[[at('within about a year'), 0], [at('within about a year', 1.0), 1]], at=at('within about a year', -0.3)),
    stamp('MRSA', 1450, 220, at=at('MRSA'), color='tangerine', size=100),
    cap('Wellcome Sanger Institute (Harkins et al., Genome Biology 2017)', at=c(s3)),
])

# S45: colistin, the last resort; 2015 China: a gene against it, on a plasmid; in 1 in 5 farm animals tested, in raw meat, in patients.
c, at = cw('S45')
s1, s2, s3 = sent('S45', 1), sent('S45', 2), sent('S45', 3)
scene('S45', [
    ch('stella', **GUIDE, expr=[[0, 'neutral'], [at('protects'), 'worried'], [at('hospital patients'), 'scared']]),
    dict(t='sign', x=760, y=720, s='Last Resort', color='red', w=360, h=110, at=at('last resort', -0.3), morphKey=key('square', 'red', 360, 110)),
    pill(760, 360, 90, color='lemon', dead=[[at('protects'), 0], [at('protects', 1.2), 0.6]]),
    tx('Colistin', 760, 220, 66, 'lemon', at=0),
    tx('China, 2015', 1300, 140, 70, 'paper', at=at('China')),
    germ(1300, 380, 80, 'aqua', capped=[[at('protects'), 0], [at('protects', 1.0), 1]], at=at('found a gene', -0.2)),
    dict(t='x013_plasmid', x=1460, y=330, r=28, f=0, at=at('plasmid', -0.2)),
    tx('On a Plasmid: It Can Spread', 1300, 540, 50, 'flamingo', at=at('so it could spread')),
    people(1300, 760, 5, [[at('one in five', 0.2), 0], [at('one in five', 1.0), 1]], gap=120, size=100, color='tangerine', at=at('one in five', -0.3)),
    tx('1 in 5 Farm Animals Tested', 1300, 870, 48, 'tangerine', at=at('farm animals')),
    chips(['Raw Meat', 'Hospital Patients'], 1660, 560, on_at([at('raw meat'), at('hospital patients')]), gap=420, color='red', size=40),
    cap('Liu et al., Lancet Infectious Diseases 2016', at=c(s2)),
])

# S46: every use gives the survivors a chance; misuse and overuse give them more; WHO calls it a main driver of resistance.
c, at = cw('S46')
s1, s2 = sent('S46', 1), sent('S46', 2)
scene('S46', [
    ch('stella', **GUIDE, expr=[[0, 'neutral'], [c(s1), 'worried'], [c(s2), 'thinking']]),
    dict(t='x013_gauge', x=1150, y=620, r=280, v=[[0, 0.1], [at('give the survivors'), 0.3], [at('not needed'), 0.5], [at('wrong way'), 0.7], [at('main driver'), 0.85]],
         morphKey=key('circle', 'lemon', 560, 300)),
    tx('Resistance', 1150, 720, 56, 'paper', at=c(0.3)),
    *[dict(t='x013_pill', x=900 + i * 120, y=[[at(w, -0.4), -100], [at(w, 0.4), 260]], s=44, at=at(w, -0.4), rot0=30 * i,
           morphKey=key('pill', 'flamingo', 88, 40)) for i, w in enumerate(['Every time', 'not needed', 'wrong way', 'more chances'])],
    tx('Misuse and Overuse', 1150, 140, 76, 'red', at=at('misuse')),
    cap('WHO fact sheet, Antimicrobial Resistance', at=c(s2)),
])

# ================================================================ 7. It Is Already Happening
# S47: back to our question: for one woman in Nevada, they already had.
c, at = cw('S47')
scene('S47', [
    ch('stella', **GUIDE, expr=[[0, 'thinking'], [at('Nevada'), 'sad']]),
    tx('What If They Stopped Working Tomorrow?', 1150, 150, 64, 'paper', until=c(sent('S47', 2))),
    pill(1150, 480, 100, motion='float', dead=[[at('already had', -0.3), 0], [at('already had', 0.8), 1]]),
    ch('tess', 1500, 950, 320, 'neutral', hat=False, wear=NEVADA(), at=at('one woman')),
    tx('Nevada', 1150, 150, 76, 'lemon', at=at('Nevada')),
])

# S48: August 2016, Reno: a woman in her seventies; Klebsiella pneumoniae resistant to 26 antibiotics, including colistin; she died in September.
c, at = cw('S48')
s = [sent('S48', k) for k in range(7)]
grid = []
for i in range(26):
    x = 820 + (i % 13) * 80
    y = 640 + (i // 13) * 110
    a = at('26 different', -0.2) + (at('antibiotics', 0.6) - at('26 different', -0.2)) * i / 26
    grid.append(dict(t='x013_pill', x=x, y=y, s=32, color=COLS[i % 6], rot0=-40, at=c(s[3] - 0.4),
                     dead=[[a, 0], [a + 0.012, 1]], morphKey=key('pill', 'flamingo', 64, 30)))
scene('S48', [
    ch('tess', 360, 950, 320, [[0, 'neutral'], [at('hospitals in India'), 'thinking'], [at('Klebsiella'), 'worried'], [at('colistin'), 'sad']], hat=False, wear=NEVADA(),
       opacity=[[0, 1], [at('She died', -0.3), 1], [at('She died', 1.8), 0]], motion=[[0, 'idle'], [at('She died', -0.5), 'still']]),
    tx('Patient, in Her 70s', 360, 560, 44, 'paper', at=at('seventies'), until=at('She died')),
    tx('Reno, Nevada', 1300, 140, 66, 'paper', at=at('Reno', -0.3), until=at('Klebsiella', -0.3)),
    {**HOSP, 'x': 1150, 'y': 560, 's': 0.9, 'at': at('hospital', -0.3), 'until': at('Klebsiella', -0.4),
     'lights': [[at('hospital', -0.3), 0.3], [at('hospital', 0.8), 1]]},
    dict(t='flip', x=1650, y=420, s=240, head='2016', color='red', pages=[[0, 'Aug']], until=at('Klebsiella', -0.4)),
    tx('Recently Treated in India', 1650, 880, 46, 'paper', at=at('India'), until=at('Klebsiella', -0.4)),
    germ(1300, 420, 100, 'aqua', capped=[[at('resistant', -0.2), 0], [at('resistant', 0.8), 1]], at=at('Klebsiella', -0.4)),
    tx('Klebsiella Pneumoniae', 1300, 140, 66, 'lemon', at=at('Klebsiella'), until=at('Reports')),
    counter(0, 26, x=1660, y=420, size=120, at=at('26 different', -0.2), secs=2.4, color='red'),
    *grid,
    dict(t='circle', x=820 + 12 * 80, y=750, r=52, fill='none', stroke='lemon', w=6, at=at('colistin'), until=at('Reports')),
    tx('Including Colistin, the Last Resort', 1300, 860, 46, 'lemon', at=at('colistin'), until=at('Reports')),
    tx('Every Antibiotic Available in the US', 1300, 140, 60, 'red', at=at('Reports')),
    cap('CDC MMWR 2017; PBS NewsHour 2017', at=c(s[3])),
])

# S49: her case was rare; but it was a preview.
c, at = cw('S49')
scene('S49', [
    ch('stella', **GUIDE, expr=[[0, 'sad'], [at('preview'), 'worried']]),
    tx('Rare', 900, 400, 110, 'paper', until=at('preview', -0.2)),
    dict(t='rect', x=1150, y=520, w=900, h=520, rx=30, fill='deep', stroke='paper', sw=6, at=at('preview', -0.3), morphKey=key('square', 'deep', 900, 520)),
    tx('A Preview', 1150, 520, 110, 'lemon', at=at('preview')),
])

# S50: 2019: resistant infections directly caused an estimated 1.27 million deaths, more than HIV/AIDS (860,000) or malaria (640,000).
c, at = cw('S50')
s1, s2 = sent('S50', 1), sent('S50', 2)
scene('S50', [
    ch('stella', **GUIDE, expr=[[0, 'thinking'], [at('1.27'), 'shocked']]),
    tx('Counting the Cost: 2019', 1150, 140, 76, 'paper'),
    bar(620, 380, [[at('1.27', -0.2), 0], [at('1.27', 1.2), 1.0]], 'Resistant Infections', val=[[at('1.27', 0.4), '1.27 million']], color='red', w=1060),
    bar(620, 580, [[at('HIV', -0.1), 0], [at('860,000', 0.6), 0.677]], 'HIV and AIDS', val=[[at('860,000', 0.2), '860,000']], color='grape', w=1060),
    bar(620, 780, [[at('malaria', -0.1), 0], [at('640,000', 0.6), 0.504]], 'Malaria', val=[[at('640,000', 0.2), '640,000']], color='cobalt', w=1060),
    tx('Deaths Directly Caused, Same Year', 1150, 920, 46, 'paper', at=at('directly caused')),
    badge(1650, 140, at=at('estimated')),
    cap('GRAM, The Lancet 2022 (estimate)', at=c(s1)),
])

# S51: if nothing changes: 1.14 million in 2021 to almost 2 million a year by 2050; about 39 million deaths 2025-2050.
c, at = cw('S51')
s1, s2 = sent('S51', 1), sent('S51', 2)
scene('S51', [
    ch('stella', **GUIDE, expr=[[0, 'thinking'], [at('almost 2 million'), 'worried'], [at('39 million'), 'sad']]),
    tx('A Newer Study Looked Ahead', 1150, 140, 76, 'paper', until=c(s1 - 0.1)),
    tx('If Nothing Changes', 1150, 140, 76, 'lemon', at=c(s1)),
    dict(t='paper', x=1150, y=520, w=380, h=480, title='Forecast to 2050', lines=5, tilt=3, at=c(0.2), until=at('1.14', -0.5),
         morphKey=key('tall', 'paper', 380, 480)),
    dict(t='line', x=700, y=760, dx=900, dy=0, color='paper', w=5, at=at('1.14', -0.6), secs=0.8),
    dict(t='x013_col', x=900, y=760, w=200, h=[[at('1.14', -0.2), 0], [at('1.14', 0.8), 200]], color='tangerine', at=at('1.14', -0.2), morphKey=key('tall', 'tangerine', 200, 200)),
    tx('2021: 1.14 Million', 900, 840, 46, 'paper', at=at('1.14')),
    dict(t='x013_col', x=1400, y=760, w=200, h=[[at('almost 2 million', -0.2), 0], [at('almost 2 million', 0.9), 340]], color='red', at=at('almost 2 million', -0.2), morphKey=key('tall', 'red', 200, 340)),
    tx('2050: Almost 2 Million a Year', 1400, 840, 46, 'paper', at=at('almost 2 million')),
    dict(t='arrow', x=1020, y=520, dx=250, dy=-80, color='paper', w=8, at=at('to almost')),
    counter(0, 39, x=1150, y=330, suffix=' Million Deaths', size=90, at=at('39 million', -0.2), secs=1.8, color='red'),
    tx('2025 to 2050', 1150, 420, 50, 'paper', at=at('between 2025')),
    badge(1700, 260, at=at('could rise')),
    cap('GRAM, The Lancet 2024 (forecast)', at=c(s1)),
])

# S53: WHO 2025: about one in six lab-confirmed bacterial infections in 2023 was resistant.
c, at = cw('S53')
scene('S53', [
    ch('stella', **GUIDE, expr=[[0, 'neutral'], [at('one in six'), 'worried']]),
    tx('World Health Organization, 2025', 1150, 140, 66, 'paper'),
    people(1150, 520, 6, [[at('one in six', 0.2), 0], [at('one in six', 1.0), 1]], gap=190, size=180, color='tangerine'),
    tx('1 in 6 Infections Resisted Antibiotics', 1150, 820, 64, 'tangerine', at=at('one in six', 0.4)),
    tx('Lab-Confirmed Bacterial Infections, 2023', 1150, 920, 44, 'paper', at=at('lab-confirmed')),
    cap('WHO GLASS report, October 2025', at=c(0.5)),
])

# S54: the real answer: not tomorrow; one bug, one drug, one hospital at a time; the slow-motion version, already here.
c, at = cw('S54')
s = [sent('S54', k) for k in range(5)]
scene('S54', [
    ch('stella', **GUIDE, expr=[[0, 'proud'], [c(s[2]), 'thinking'], [c(s[4]), 'worried']]),
    tx('The Real Answer', 1150, 140, 80, 'lemon', until=c(s[2] - 0.2)),
    tx('Not Tomorrow...', 1150, 300, 70, 'paper', at=at('not going to stop'), until=c(s[2] - 0.2)),
    *[pill(620 + i * 180, 560, 64, color=COLS[i % 6], rot0=-30 + i * 9,
           dead=[[c(s[2]) + 0.06 * i * (1 - c(s[2])), 0], [c(s[2]) + 0.06 * i * (1 - c(s[2])) + 0.03, 1]]) for i in range(7)],
    chips(['One Bug', 'One Drug', 'One Hospital'], 1150, 800, on_at([at('One bug'), at('one drug'), at('one hospital')]), gap=420, color='tangerine', size=50),
    tx('One at a Time', 1150, 140, 80, 'tangerine', at=c(s[2])),
    tx("We're Already Living in It", 1150, 900, 60, 'paper', at=at('already living')),
])

# ================================================================ 8. Why Not Just Make New Ones?
# S55: new antibiotic families kept coming from the 1940s to the 1980s; then the discoveries dried up: no new class since 1987.
c, at = cw('S55')
s1, s2, s3 = sent('S55', 1), sent('S55', 2), sent('S55', 3)
yrs = [1944, 1948, 1950, 1952, 1955, 1957, 1959, 1962, 1968, 1972, 1980, 1987]
scene('S55', [
    ch('kiki', 250, 950, 320, [[0, 'thinking'], [at('dried up'), 'sad']], hat=False, wear=SURGEON()),
    tx('Why Not Make New Ones?', 1150, 140, 76, 'lemon', until=c(s1)),
    {**TL, 'x': 1100, 'y': 600, 'marks': [dict(year=y, at=at('1940s') + (at('again and again', 0.8) - at('1940s')) * i / len(yrs), quiet=True) for i, y in enumerate(yrs)]
     + [dict(year=1987, label='Last New Class', at=at('1987'))],
     'sweep': [[at('dried up', -0.3), 1987], [at('1987', -0.4), 2025]]},
    tx('New Families of Antibiotics', 1100, 400, 56, 'aqua', at=at('new families')),
    stamp('Dried Up', 1500, 820, at=at('dried up'), size=90),
    cap('Silver, Clinical Microbiology Reviews 2011', at=c(s3)),
])

# S57: the money problem: a great new antibiotic should be saved for the worst cases. Good medicine, terrible business.
c, at = cw('S57')
s1, s2, s3 = sent('S57', 1), sent('S57', 2), sent('S57', 3)
scene('S57', [
    ch('kiki', 250, 950, 320, [[0, 'neutral'], [at('as little as possible'), 'thinking'], [at('good medicine'), 'proud'], [at('terrible business'), 'sad']], hat=False, wear=SURGEON()),
    tx('The Bigger Problem: Money', 1150, 140, 76, 'lemon', until=c(s2 - 0.2)),
    pill(900, 480, 100, color='aqua', motion='float', at=at('great new antibiotic', -0.3)),
    dict(t='rect', x=900, y=480, w=360, h=260, rx=30, fill='none', stroke='paper', sw=6, at=at('save it', -0.2)),
    tx('Saved for the Worst Cases', 900, 680, 48, 'aqua', at=at('save it')),
    dict(t='x013_coins', x=1500, y=640, n=12, k=[[at('as little', 0), 1], [at('terrible', 0.8), 0.15]], at=c(0.8), morphKey=key('circle', 'lemon', 160)),
    tx('Sales', 1500, 720, 50, 'lemon', at=c(1.0)),
    tx('Good Medicine', 900, 140, 70, 'aqua', at=at('good medicine')),
    tx('Terrible Business', 1500, 140, 70, 'red', at=at('terrible business')),
])

# S58: June 2018, Achaogen's plazomicin approved; April 2019, the company filed for bankruptcy.
c, at = cw('S58')
s1 = sent('S58', 1)
scene('S58', [
    ch('kiki', 250, 950, 320, [[0, 'happy'], [c(s1), 'shocked']], hat=False, wear=SURGEON()),
    thing('factory', 650, 560, 300, morphKey=key('square', 'grid', 400, 260)),
    tx('Achaogen', 650, 330, 60, 'paper', at=at('Achaogen')),
    pill(1350, 440, 90, color='grape', at=at('plazomicin', -0.3)),
    tx('Plazomicin: Approved June 2018', 1350, 620, 52, 'aqua', at=at('approval')),
    dict(t='x013_coins', x=1350, y=900, n=10, k=[[c(s1), 1], [at('bankruptcy', 0.6), 0]], at=at('approval', 0.3)),
    stamp('Bankrupt: April 2019', 1150, 180, at=at('April 2019'), size=84),
    cap('CIDRAP, Achaogen Bankruptcy', at=c(s1)),
])

# ================================================================ 9. The Fightback
# S59: is it hopeless? No. This is where the story gets strange.
c, at = cw('S59')
scene('S59', [
    ch('stella', 600, 950, 360, [[0, 'sad'], [at('No'), 'excited'], [at('strange'), 'amazed']], pose=[[0, None], [at('No'), 'armsUp'], [at('strange'), None]]),
    tx('Hopeless?', 1300, 400, 100, 'paper', until=at('No', 0.4)),
    stamp('No!', 1300, 420, at=at('No'), color='aqua', size=180),
    tx('Where the Story Gets Strange', 1300, 160, 66, 'lemon', at=at('strange')),
])

# S60: late 2015, Tom Patterson falls ill in Egypt: Acinetobacter baumannii, resistant to almost every drug; in a coma for most of two months.
c, at = cw('S60')
s1, s2 = sent('S60', 1), sent('S60', 2)
scene('S60', [
    ch('reggie', 560, 950, 360, [[0, 'happy'], [at('fell ill'), 'worried'], [c(s2), 'sad']], hat=False, wear=TOM(),
       opacity=[[0, 1], [c(s2 - 0.2), 1], [c(s2 + 1.2), 0]]),
    name_tag('Tom Patterson, Professor', 560, 1010, at=at('Tom Patterson', 0.3), until=c(s2)),
    tx('Egypt, Late 2015', 1300, 140, 70, 'paper', at=at('Egypt'), until=c(s1)),
    germ(1300, 440, 100, 'tangerine', capped=[[at('resisted', -0.3), 0], [at('resisted', 0.8), 1]], at=at('Acinetobacter', -0.4), ident='acin'),
    tx('Acinetobacter Baumannii', 1300, 140, 66, 'lemon', at=at('Acinetobacter')),
    *[pill(1000 + i * 150, 680, 44, color=COLS[i], dead=[[at('almost every drug', 0.1 * i), 0], [at('almost every drug', 0.1 * i + 0.5), 1]], at=at('resisted', -0.2), until=at('coma', -0.3)) for i in range(5)],
    dict(t='x013_bed', x=760, y=780, s=1.2, ident='bed', at=c(s2 + 0.3), morphKey=key('pill', 'cobalt', 620, 190)),
    tx('In a Coma for Most of Two Months', 1300, 700, 56, 'red', at=c(s2 + 0.2)),
    cap('UC San Diego Health; Strathdee and Patterson, The Perfect Predator', at=c(s1)),
])

# S61: his wife Steffanie Strathdee pushed for phages, viruses that infect only bacteria; labs incl. a US Navy lab hunted for matches; some from sewage.
c, at = cw('S61')
s = [sent('S61', k) for k in range(5)]
scene('S61', [
    dict(t='x013_bed', x=760, y=780, s=1.2, ident='bed', morphKey=key('pill', 'cobalt', 620, 190)),
    ch('kiki', 300, 950, 330, [[0, 'worried'], [at('pushed'), 'proud'], [c(s[4]), 'excited']], hat=False, wear=STEFF(), at=at('Steffanie', -0.4)),
    name_tag('Steffanie Strathdee, His Wife', 300, 1010, at=at('Steffanie', 0.3)),
    tx('An Experimental Idea: Phages', 1250, 140, 66, 'lemon', at=at('phages')),
    germ(1350, 560, 110, 'tangerine', capped=1, dead=[[c(s[3]), 0], [c(s[3] + 2.5), 1]], ident='acin'),
    dict(t='x013_phage', x=[[at('Phages are', -0.3), 1800], [c(s[3]), 1500]], y=[[at('Phages are', -0.3), 250], [c(s[3]), 380]], s=150,
         land=[[c(s[3]), 0], [c(s[3] + 0.8), 1]], inject=[[c(s[3] + 0.8), 0], [c(s[3] + 2.0), 1]], rot=-30, at=at('Phages are', -0.3)),
    tx('Viruses That Infect Only Bacteria', 1100, 260, 54, 'aqua', at=at('only bacteria'), until=c(s[3])),
    chips(['US Navy Lab', 'Universities', 'A Company'], 1640, 560, on_at([at('Navy'), at('Navy', 0.6), at('hunted')]), vertical=True, gap=95, color='paper', size=42, at=c(s[3]), until=at('sewage', -0.4)),
    thing('pipe', 1500, 700, 220, at=at('sewage', -0.3)),
    tx('Some From Sewage', 1500, 880, 50, 'aqua', at=at('sewage')),
    cap('UC San Diego Health; Schooley et al. 2017', at=c(s[1])),
])

# S62: within three days of the phages he woke up; home in August 2016. Phage therapy is still experimental, but shows another way.
c, at = cw('S62')
s1, s2 = sent('S62', 1), sent('S62', 2)
scene('S62', [
    dict(t='x013_bed', x=760, y=780, s=1.2, ident='bed', morphKey=key('pill', 'cobalt', 620, 190)),
    ch('kiki', 300, 950, 330, [[0, 'worried'], [at('woke up'), 'love']], hat=False, wear=STEFF()),
    ch('reggie', 1180, 950, 360, [[0, 'neutral'], [at('woke up', 0.3), 'happy'], [c(s1), 'excited']], hat=False, wear=TOM(), at=at('woke up', -0.4), entrance='peek',
       sfx=[[at('woke up'), 'rise', 3]]),
    dict(t='flip', x=1500, y=400, s=280, head='With Phages', color='aqua', pages=[[0, 'Day 1'], [at('three days', -0.6), 'Day 2'], [at('three days'), 'Day 3']]),
    tx('He Woke Up', 1350, 140, 80, 'aqua', at=at('woke up'), until=at('more than one way', -0.2)),
    dict(t='sign', x=1700, y=860, s='Home: August 2016', color='aqua', w=380, h=110, at=at('went home', -0.4)),
    badge(1180, 420, at=at('experimental'), s='experimental'),
    tx('More Than One Way to Kill a Bacterium', 1150, 140, 60, 'lemon', at=at('more than one way')),
])

# S63: AI: in 2020 MIT trained a model to spot molecules that might kill bacteria; 100 million molecules in 3 days; halicin; not approved.
c, at = cw('S63')
s = [sent('S63', k) for k in range(5)]
scene('S63', [
    ch('ollie', 250, 950, 320, [[0, 'neutral'], [at('100 million'), 'amazed'], [at('halicin'), 'excited'], [at('not approved'), 'thinking']], hat=False, wear=YOU()),
    tx('Artificial Intelligence', 1150, 140, 76, 'lemon', until=c(s[2])),
    icon('laptop', 650, 420, 220, at=at('computer model', -0.3)),
    tx('MIT, 2020', 650, 600, 50, 'paper', at=at('MIT')),
    dict(t='x013_scan', x=1250, y=520, cols=12, rows=6, gap=72, k=[[at('searched', -0.2), 0], [at('three days', 0.5), 1]], hit=[[at('One of its finds'), 0], [at('One of its finds', 1.0), 1]],
         morphKey=key('square', 'cobalt', 860, 420)),
    counter(0, 100, x=1250, y=150, suffix=' Million Molecules', size=72, at=at('100 million', -0.2), secs=2.0, color='aqua'),
    dict(t='clock', x=1720, y=860, r=80, rate=8, label='3 days', at=at('three days', -0.3)),
    tx('Halicin', 1250, 830, 80, 'lemon', at=at('halicin')),
    tx('Named After HAL, the Computer in the Film 2001', 1250, 910, 40, 'paper', at=at('HAL')),
    badge(1600, 770, at=at('not approved'), s='not approved yet'),
    cap('MIT News, Feb 2020 (Stokes et al., Cell)', at=c(s[1])),
])

# S64: new drugs: 2024 zosurabalpin (new class vs resistant Acinetobacter, in trials); 2025 gepotidacin approved, the first new class of bladder-infection tablet in ~30 years.
c, at = cw('S64')
s1, s2, s3 = sent('S64', 1), sent('S64', 2), sent('S64', 3)
scene('S64', [
    ch('stella', **GUIDE, expr=[[0, 'happy'], [at('new way'), 'amazed'], [c(s3), 'excited']]),
    tx('Genuinely New Drugs', 1150, 140, 76, 'lemon', until=c(s1)),
    germ(1450, 460, 100, 'tangerine', capped=1, dead=[[at('new way', 0.2), 0], [at('new way', 1.4), 1]], until=c(s3 - 0.2)),
    dict(t='x013_pill', x=[[at('zosurabalpin', -0.2), 800], [at('new way', 0.2), 1300]], y=460, s=90, color='aqua', until=c(s3 - 0.2),
         morphKey=key('pill', 'aqua', 180, 80)),
    tx('Zosurabalpin, 2024', 1150, 140, 70, 'aqua', at=at('zosurabalpin'), until=c(s3 - 0.2)),
    tx('A New Class Against Resistant Acinetobacter', 1150, 700, 50, 'paper', at=at('new class'), until=c(s3 - 0.2)),
    badge(1150, 800, at=at('trials'), s='in trials'),
    pill(1150, 500, 100, color='lemon', at=c(s3), motion='float'),
    tx('Gepotidacin: Approved in the US, 2025', 1150, 140, 66, 'lemon', at=at('gepotidacin')),
    tx('First New Class of Tablet for Bladder Infections in Nearly 30 Years', 1150, 720, 46, 'paper', at=at('first new class')),
    cap('Zampaloni et al., Nature 2024; AJMC, March 2025', at=c(s1)),
])

# S65: fixing the money: England pays a fixed yearly fee for certain new antibiotics, however much is used. The "Netflix model".
c, at = cw('S65')
s1, s2, s3 = sent('S65', 1), sent('S65', 2), sent('S65', 3)
scene('S65', [
    ch('kiki', 250, 950, 320, [[0, 'thinking'], [at('Netflix'), 'happy'], [at('subscription'), 'excited']], hat=False, wear=SURGEON()),
    tx('Fixing the Money Problem', 1150, 140, 76, 'lemon', until=c(s1)),
    tx('England', 1150, 140, 76, 'paper', at=c(s1)),
    dict(t='flip', x=800, y=500, s=280, head='Every Year', color='cobalt', pages=[[0, '2024'], [at('fixed yearly fee', 0.4), '2025'], [at('no matter'), '2026']]),
    dict(t='x013_coins', x=1250, y=680, n=8, k=1, at=at('fixed yearly fee', -0.3), morphKey=key('circle', 'lemon', 160)),
    tx('A Fixed Yearly Fee', 1250, 360, 56, 'lemon', at=at('fixed yearly fee')),
    pill(1650, 520, 70, color='aqua', at=at('certain new antibiotics', -0.2)),
    tx('Used a Little or a Lot', 1650, 680, 46, 'paper', at=at('no matter')),
    tx('A Subscription, Not Pay-per-Pill', 1150, 890, 60, 'aqua', at=at('subscription')),
    cap('NICE (England), subscription model for antimicrobials', at=c(s1)),
])

# S66: September 2024, the UN: cut deaths linked to resistant bacteria by 10% by 2030.
c, at = cw('S66')
scene('S66', [
    ch('stella', **GUIDE, expr=[[0, 'happy'], [at('ten percent'), 'proud']]),
    dict(t='globe', x=800, y=520, r=200, morphKey=key('circle', 'cobalt', 400)),
    tx('United Nations, September 2024', 1300, 140, 66, 'paper', at=at('United Nations', -0.2)),
    bar(1050, 520, [[at('target', 0), 1], [at('ten percent', 0.8), 0.9]], 'Deaths Linked to Resistance', val=[[at('ten percent', 0.6), '-10%']], color='aqua', w=700),
    stamp('Target: -10% by 2030', 1400, 760, at=at('2030'), color='aqua', size=72),
    cap('WHO, World Leaders Commit to Action on AMR, Sept 2024', at=c(0.5)),
])

# ================================================================ 10. What You Can Do
# S67: remember the rules? Vaccines, soap and clean water still work; every infection prevented needs no antibiotic.
c, at = cw('S67')
s1, s2 = sent('S67', 1), sent('S67', 2)
scene('S67', [
    ch('ollie', 300, 950, 330, [[0, 'happy'], [c(s2), 'proud']], hat=False, wear=YOU()),
    tx('Remember the Rules?', 1150, 140, 76, 'lemon', until=c(s2)),
    thing('syringe', 760, 470, 220, act=[[at('Vaccines'), 0], [at('Vaccines', 0.8), 1]]),
    thing('soap', 1150, 490, 220),
    thing('tap', 1540, 450, 220, act=[[at('clean water'), 0], [at('clean water', 0.8), 1]]),
    chips(['Vaccines', 'Soap', 'Clean Water'], 1150, 700, on_at([at('Vaccines'), at('soap'), at('clean water')]), gap=390, color='aqua', size=46),
    tx('Prevented Infection = No Antibiotic Needed', 1150, 140, 60, 'aqua', at=c(s2)),
    tx('One Less Chance for Bacteria to Learn', 1150, 900, 54, 'lemon', at=at('one less chance')),
])

# S68: the simple version: take them exactly as prescribed; not for colds or flu; no leftovers or sharing; vaccines; wash your hands.
c, at = cw('S68')
items = [('Take Them Exactly as Prescribed', 'exactly'), ('Not for a Cold or the Flu', 'cold or the flu'), ("Don't Save or Share Leftovers", 'leftovers'),
         ('Keep Up With Your Vaccines', 'vaccines'), ('Wash Your Hands', 'wash your hands')]
els = [ch('ollie', 300, 950, 330, [[0, 'happy'], [at('boring'), 'confused'], [at('It works'), 'proud']], hat=False, wear=YOU(),
          motion=[[0, 'idle'], [at('wash your hands'), 'excite'], [at('wash your hands', 2.0), 'idle']]),
       tx('The Simple Version', 1150, 130, 76, 'lemon')]
for i, (label, word) in enumerate(items):
    y = 270 + i * 125
    els += [dict(t='rect', x=1150, y=y, w=1080, h=110, rx=55, fill='grid', stroke='aqua', sw=4, at=at(word, -0.3)),
            dict(t='circle', x=680, y=y, r=34, fill='aqua', at=at(word, -0.1)),
            tx(label, 1190, y, 48, 'paper', at=at(word))]
els += [thing('soap', 1800, 770, 140, at=at('wash your hands', -0.2)),
        tx('It Works', 1150, 890, 60, 'aqua', at=at('It works')),
        cap('WHO fact sheet, Antimicrobial Resistance', at=c(0.5))]
scene('S68', els)

# S69: 1924, a blister; 1941, not enough penicillin; we live between those stories; it depends on what we do today.
c, at = cw('S69')
s = [sent('S69', k) for k in range(5)]
scene('S69', [
    ch('stella', 250, 950, 320, [[0, 'sad'], [c(s[2]), 'happy'], [c(s[4]), 'proud']]),
    {**TL, 'x': 1100, 'y': 520, 'marks': [dict(year=1924, label='Blister', at=at('1924')), dict(year=1941, label='Penicillin', at=at('1941')),
                                          dict(year=2026, label='Us', at=at('lucky generations'))],
     'sweep': [[at('1924', -0.4), 1924], [at('1941'), 1941], [at('lucky'), 2026]]},
    ch('bo', 720, 950, 260, 'happy', hat=False, wear=CALVIN(), at=at('1924'), entrance='none', opacity=[[0, 0], [at('1924'), 0], [at('1924', 1.0), 0.7], [c(s[2]), 0.7], [c(s[2] + 1.0), 0]]),
    ch('bo', 940, 950, 260, 'neutral', hat=False, wear=ALBERT(), at=at('1941'), entrance='none', ident='bo2', opacity=[[0, 0], [at('1941'), 0], [at('1941', 1.0), 0.7], [c(s[2]), 0.7], [c(s[2] + 1.0), 0]]),
    ch('ollie', 1350, 950, 320, [[0, 'happy'], [at('grandchildren'), 'love']], hat=False, wear=YOU(), at=c(s[2])),
    ch('ollie', 1580, 950, 200, 'happy', hat=False, at=at('grandchildren'), ident='mini_ollie', entrance='peek'),
    tx('The Lucky Generations', 1100, 150, 76, 'lemon', at=c(s[2]), until=c(s[3])),
    tx('Not Tomorrow...', 1100, 150, 76, 'paper', at=c(s[3]), until=c(s[4])),
    tx('...but It Depends on What We Do Today', 1100, 150, 70, 'aqua', at=c(s[4])),
])

# ================================================================ 11. Outro
c, at = cw('S70')
scene('S70', [
    ch('stella', 300, 950, 320, 'happy', pose=[[0, 'wave'], [c(3.0), None]]),
    ch('ollie', 560, 950, 320, 'happy', hat=False, wear=YOU()),
    ch('kiki', 1360, 950, 300, 'excited', hat=False),
    ch('tess', 1620, 950, 300, 'happy', hat=False, pose=[[0, None], [at('Subscribe'), 'wave']]),
    tx('Next Time', 960, 150, 70, 'paper'),
    tx('Can We Bring Back\nthe Woolly Mammoth?', 960, 330, 80, 'lemon', at=at('woolly mammoth', -0.4)),
    dict(t='sign', x=960, y=860, s='Subscribe', color='red', w=360, h=110, at=at('Subscribe', -0.2), sfx=[[at('Subscribe'), 'appear', 2]],
         morphKey=key('square', 'red', 360, 110)),
    tx('Keep Asking the Big Questions', 960, 490, 60, 'aqua', at=at('keep asking')),
], bg='grid')


def _span(a, u):
    return (a, u if u is not None else 1.0)


def caps_clear_of_name_tags():
    """The source caption sits bottom left at y 1000, where the name tags of cast on the left also sit.
    Slide each caption right until it clears every name tag on screen at the same time."""
    for sc in SK.S:
        tags = [e for e in sc['els'] if e.get('t') == 'text' and e.get('bg') == 'lemon']
        for cp in [e for e in sc['els'] if e.get('t') == 'cap']:
            ca, cu = _span(cp.get('at', 0), cp.get('until'))
            live = [e for e in tags if e.get('at', 0) < cu and (e.get('until') or 1.0) > ca]
            spans = [(e['x'] - len(e['s']) * 10 - 30, e['x'] + len(e['s']) * 10 + 30) for e in live]
            wid = len(cp['s']) * 13
            for x in [60] + list(range(100, 1900, 40)):
                if x + wid > 1860: break
                if all(x + wid < a or x > b for a, b in spans):
                    cp['x'] = x
                    break
            else:
                print('caption could not clear name tags in', sc['id'])


caps_clear_of_name_tags()
finish()
