"""Writes scenes.json for video 007 (what happens if you stop sleeping). Times are fractions of each scene.

Run: python3 videos/007-stop-sleeping/make_scenes.py
Every action is timed to the narrator's word with a('phrase'): the moment that phrase is spoken (from
narration/timing.json, so a re-recorded narration re-times everything automatically). Every scene happens in a
drawn place (places.tsx); the Awake Clock at the top right counts the hours.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
import scenekit as sk
from channel import end_screen, finish_checked
from captions import fit_captions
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


# ---------------------------------------------------------------- helpers
OUT = dict(floor=False)     # every place brings its own ground
G = 960                     # where the cast stands


def X(name, x, y, **k): return dict(t='x007_' + name, x=x, y=y, enter=k.pop('enter', 'fade'), **k)
def place(name, *items, **k):
    """A full-frame place; items: the furniture to draw (none given = the place's usual furniture, '-' = none)."""
    if items: k['items'] = [i for i in items if i != '-']
    return X(name, 960, 540, ident=k.pop('ident', 'place-' + name), enter='iris', **k)
def small(s, x, y, at=0, size=42, color='paper', **k): return tx(s, x, y, size, color, at=at, **k)
def head(s, at=0, color='lemon', size=64, y=120, **k):
    """Heading, kept clear of the chapter label on the left and the Awake Clock on the right."""
    return tx(s, k.pop('x', 960), y, min(size, int(885 / (0.53 * max(map(len, s.split('\n')))))), color, at=at, **k)
def ramp(p, q, v0=0, v1=1): return [[p, v0], [q, v1]]
def awake(v, **k): return X('awake', k.pop('x', 1640), k.pop('y', 180), v=v, ident='awake', **k)
def ollie(x, expr, **k): return ch('ollie', x, k.pop('y', G), k.pop('h', 320), expr, **k)
def sleeper(who, x, y, h=300, **k): return ch(who, x, y, h, 'asleep', rot=-86, pose='hug', motion=[[0, 'still']], entrance='none', **k)
def food(kind, x, y, s=100, **k): return X('food', x, y, kind=kind, s=s, **k)


# ================================================================ 1. Eleven Days Awake
a = A('S01')
scene('S01', [
    place('boyroom', 'window', 'pennant', 'radio', day=ramp(0, a.end, 0.75, 0.15)),
    head('San Diego, Winter of 1963', a('winter of', -0.1), until=a('He wants to', -0.1)), head('Stay Awake Longer Than Anyone!', a('He wants to')),
    ch('reggie', 960, G, 340, [[0, 'happy'], [a('has an idea'), 'thinking'], [a('He wants to'), 'excited']], pose=[[0, None], [a('has an idea', -0.3), 'chin'], [a('longer than'), 'armsUp']], entrance='none'),
    icon('bulb', 960, 480, 150, at=a('has an idea'), until=a('He wants to', 0.2), sfx=[[a('has an idea'), 'reveal', 2]]),
    X('trophy', 960, 500, s=150, at=a('longer than', -0.1), sfx=[[a('longer than'), 'glide_up', 3]]),
], **OUT)
a = A('S02')
NUM = [('100', 'one hundred'), ('93', 'Ninety-three'), ('86', 'Eighty-six'), ('79', 'Seventy-nine'), ('72', 'Seventy-two'), ('65', 'Sixty-five')]
scene('S02', [
    place('boyroom', 'radio', day=ramp(0, a('very simple', 0.4), 0.15, 0)),
    head('11 Days Later: a Simple Test', a('Eleven days', -0.1), until=a('taking away', -0.3)), head('Keep Taking Away 7', a('taking away', -0.1)),
    ch('reggie', 1150, G, 340, [[0, 'tired'], [a('Seventy-nine'), 'thinking'], [a('Sixty-five'), 'tired']], pose=[[0, None], [a('Ninety-three'), 'chin']], lid=0.4),
    ch('stella', 640, G, 300, [[0, 'happy'], [a('Start at'), 'neutral']], pose=[[0, None], [a('Start at'), 'point']], at=a(0.6)),
    *[tx(n, 300 + i * 232, 370 + (i % 2) * 40, 110, 'lemon' if i % 2 else 'paper', at=a(p, 0.0, 0), sfx=[[a(p), 'tick', 2]]) for i, (n, p) in enumerate(NUM)],
], **OUT)
a = A('S03')
scene('S03', [
    place('boyroom', 'radio', day=0),
    *[tx(n, 300 + i * 232, [[0, 370 + (i % 2) * 40], [a('he just stops', 0.3 + 0.12 * i), 370 + (i % 2) * 40], [a('he just stops', 1.7 + 0.12 * i), 290 + (i % 2) * 40]], 110, 'lemon' if i % 2 else 'paper', until=a('Not because', 0.1 * i)) for i, (n, p) in enumerate(NUM)],
    head('He Just Stops', a('he just stops'), until=a('Because he', -0.1)), head('He Forgot What He Was Doing!', a('Because he'), 'flamingo'),
    ch('reggie', 1150, G, 340, [[0, 'tired'], [a('he just stops'), 'confused'], [a('Not because'), 'neutral'], [a('Because he'), 'shocked']], pose=[[0, None], [a('Because he'), 'shrug']], lid=0.4),
    ch('stella', 640, G, 300, [[0, 'neutral'], [a('he just stops'), 'worried'], [a('Because he'), 'shocked']]),
    *[tx('?', 1150 + dx, y, z, 'lemon', at=a('Because he', 0.25 * i + 0.3)) for i, (dx, y, z) in enumerate(((-190, 560, 110), (0, 480, 160), (190, 560, 110)))],
], **OUT)
a = A('S04')
RL = a('real disease', -0.6)
scene('S04', [
    place('oldlab', 'clock', until=RL + 0.1), place('head', '-', at=RL),
    ch('reggie', 480, G, 320, [[0, 'happy']], until=a('But when', 0.5)), head('He Survived', a('He survived'), 'aqua', until=a('But when', -0.1)),
    X('disc', 960, 760, r=260, spin=ramp(a('kept rats', -0.4), RL, 0, 150), at=a('kept rats', -0.7), until=RL),
    X('rat', 960, 705, s=210, walk=[[a('kept rats', -0.7), 1], [a("the rats didn't", 0.4), 1], [a("the rats didn't", 1.0), 0]], dim=ramp(a("the rats didn't"), a("the rats didn't", 1.4)), at=a('kept rats', -0.7), until=RL),
    head("The Rats Didn't", a("the rats didn't"), 'flamingo', until=RL),
    X('brain', 960, 500, s=560, thal=ramp(a('slowly lose'), a('slowly lose', 1.4)), at=RL + 0.02, sfx=[[a('slowly lose'), 'glide_down', 2]]),
    head('A Disease That Takes Sleep Away', a('slowly lose', -0.2), until=a('It has no', -0.3)), head('No Cure', a('no cure', -0.8), 'flamingo', 84),
], **OUT)
a = A('S05')
scene('S05', [
    place('street', day=ramp(0, a('hour by hour'), 0, 0.12)),
    head('What Happens If You Stop Sleeping?', a('what really happens', -0.1), until=a('And stay', -0.1)),
    head('The Scariest Part?', a('the scariest', -0.1), until=a('It might be', -0.1)), head('You, on 6 Hours a Night!', a('It might be'), 'flamingo', 76),
    dict(t='clock', x=960, y=470, r=140, speed=2.4, color='lemon', at=a('hour by hour', -0.4), until=a('the scariest', 0.2)),
    X('crowd', 960, 1015, n=7, gap=125, s=1.8, dim=ramp(a('on six hours', -0.2), a.end, 0, 7), at=a('It might be you', -0.5), sfx=[[a('It might be you'), 'impact', 3]]),
    ollie(960, [[0, 'happy'], [a("Let's find"), 'excited'], [a('the scariest'), 'worried'], [a('It might be'), 'shocked']], until=a('It might be you', -0.2)),
], **OUT)

# ================================================================ 2. Meet the Volunteer
a = A('S06')
scene('S06', [
    place('flat', 'window', 'plant', 'poster', 'rug', day=1),
    head('Meet Ollie!', a('Meet Ollie', -0.1), size=88, until=a('never sleep again', -0.4)), head('Never Sleeping Again', a('never sleep again', -0.2), until=a('Now, Ollie', -0.1)),
    head('Ollie Is a Cartoon', a('Now, Ollie', 0.1), 'paper', until=a('Please', -0.1)), head('Do Not Be Ollie!', a('do not be', -0.4), 'flamingo', 84),
    ollie(960, [[0, 'happy'], [a('never sleep again'), 'proud'], [a('Now, Ollie'), 'happy'], [a('do not be'), 'shocked']], h=400, pose=[[0, 'wave'], [a('has very bravely'), 'hips'], [a('do not be', -0.3), 'shrug']], at=a('Meet Ollie', -0.3)),
    icon('cross', 960, 420, 150, at=a('do not be', 0.2), sfx=[[a('do not be'), 'impact', 2]]),
], **OUT)
a = A('S07')
scene('S07', [
    place('flat', 'window', 'plant', 'bed', day=1),
    awake([[0, 0], [a('It starts'), 0], [a('experiments'), 7], [a.end, 9]], x=[[a('Awake Clock', -0.4), 960], [a('It starts', -0.2), 960], [a('It starts', 1.0), 1640]], y=[[a('Awake Clock', -0.4), 470], [a('It starts', -0.2), 470], [a('It starts', 1.0), 180]], at=a('Awake Clock', -0.4), sfx=[[a('Awake Clock'), 'reveal', 3]]),
    ollie(760, [[0, 'excited'], [a('It starts'), 'happy'], [a('Everybody'), 'neutral'], [a('real people'), 'amazed']], pose=[[0, None], [a('Awake Clock', -0.2), 'point'], [a('It starts'), None]]),
    head('The Awake Clock', a('Awake Clock', 0.2), until=a('Everybody', -0.1)), head('Rough Times, Real Order', a('so the times', -0.2), 'paper'), badge(960, 210, at=a('are rough')),
], **OUT)
a = A('S08')
scene('S08', [
    place('head'),
    awake(9),
    X('hourglass', 960, 560, s=430, sand=[[a('is pressure'), 0], [a('The more sand', 1.2), 0.85], [a('And only sleep'), 0.9]], flow=[[a('piles up', -0.4), 0], [a('piles up'), 1], [a('And only sleep'), 1], [a('And only sleep', 0.3), 0], [a('hourglass over', 0.6), 0], [a('hourglass over', 1.0), 1]], flip=ramp(a('hourglass over', -0.7), a('hourglass over', 0.6)), at=a('is pressure', -0.3), sfx=[[a('hourglass over', -0.5), 'stretch', 3]]),
    head('Force 1: Pressure', a('is pressure', -0.2), until=a('called adenosine', -0.2)), head('Adenosine Piles Up', a('called adenosine'), until=a('The more sand', -0.1)), head('More Sand, Sleepier', a('The more sand'), until=a('And only sleep', -0.1)), head('Only Sleep Turns It Over', a('And only sleep'), 'aqua'),
    ollie(400, [[0, 'neutral'], [a('is pressure'), 'worried'], [a('sleepier you'), 'tired'], [a('hourglass over'), 'happy']], h=300),
    ch('bo', 1500, G, 290, [[0, 'happy'], [a('burns energy'), 'excited'], [a('The more sand'), 'thinking']], at=a('While you', -0.2)),
], **OUT)
a = A('S09')
CF = a('Caffeine just', -0.3)
scene('S09', [
    place('head'),
    awake(9),
    ollie(400, [[0, 'happy'], [a('gives you energy'), 'excited'], [a("It doesn't"), 'shocked'], [a("can't feel"), 'happy']], h=300, wear=[dict(t='x007_food', kind='mug', at='body', dx=95, dy=-5, scale=0.55)]),
    head('Coffee Gives You Energy?', a('coffee', -0.2), 'paper', until=CF), dict(badge(960, 210, at=a("It doesn't"), s='myth'), until=CF),
    food('mug', 1060, 520, 260, at=0.03, until=CF), icon('cross', 1060, 520, 230, at=a("It doesn't"), until=CF, sfx=[[a("It doesn't"), 'impact', 2]]),
    head('It Just Blocks the Sand', a('just blocks', -0.1), until=a('So the sand', -0.1)), head("Still Piling Up. You Can't Feel It!", a('still piling', -0.2), 'flamingo', size=56),
    X('sockets', 1060, 640, s=1, cap=ramp(a('just blocks', -0.2), a('would land')), plug=ramp(a('would land', -0.2), a("can't feel")), scale=1.35, at=CF + 0.01),
    small('Caffeine', 1060, 830, a('just blocks'), 44, 'tangerine', until=a('still piling', -0.1)), small('Sand', 1060, 390, a('still piling', 0.3), 44, 'lemon'),
], morph=True, **OUT)
a = A('S10')
scene('S10', [
    place('street', mx=1300, day=[[0, 0.9], [a('once a day'), 0.9], [a("doesn't care", 0.4), 0], [a('When morning'), 0], [a('a little', 0.2), 0.95]]),
    awake([[0, 9], [a('once a day'), 14], [a('When morning'), 23], [a('a little'), 25]]),
    ollie(960, [[0, 'happy'], [a("doesn't care"), 'tired'], [a('When morning'), 'tired'], [a('wakes you'), 'happy']], lid=[[a("doesn't care"), 0], [a("doesn't care", 0.6), 0.4], [a('wakes you'), 0.4], [a('wakes you', 0.5), 0]]),
    head('Force 2: Your Body Clock', a('second force', -0.1), size=60, until=a("doesn't care", -0.2)), head("It Doesn't Care You Skipped Bed", a("doesn't care"), 'paper', size=56, until=a('When morning', -0.1)), head('A Little Push, Every Morning', a('it wakes you', -0.2), size=60),
], **OUT)
a = A('S11')
scene('S11', [
    place('lab', '-'),
    awake([[0, 25], [a('So the', 0.4), 25], [a('Together', 0.2), 0]]),
    X('chart', 840, 500, w=920, h=390, show='pressure', k=ramp(a(0.0), a('only goes up', 0.7)), at=a(-0.2)),
    X('chart', 840, 500, w=920, h=390, show='clock', nobg=True, k=ramp(a('And the clock'), a('and down', 0.8)), at=a('And the clock', -0.1)),
    head('Pressure: Only Up', a('only goes up', -0.4), 'lemon', until=a('And the clock', -0.1)), head('Clock: Up and Down', a('And the clock', 0.1), 'aqua', until=a('Together', -0.1)), head("Start the Clock!", a("Let's start", -0.2), size=80),
    ollie(1560, [[0, 'neutral'], [a('Together'), 'thinking'], [a('Ready'), 'excited']], pose=[[0, None], [a("Let's start", -0.2), 'armsUp']]),
], **OUT)

# ================================================================ 3. Drunk Without a Drink
a = A('S12')
MN = a("it's midnight")
scene('S12', [
    place('flat', 'window', 'plant', 'lamp', 'rug', day=[[0, 0.75], [a('lovely'), 1], [a('normal day'), 0.9], [MN, 0]]),
    awake([[0, 0], [a('wakes up', 0.4), 0], [MN, 17], [a("One o'clock"), 18], [a("Two o'clock"), 19]]),
    ollie([[0, 760], [MN, 760], [a("Two o'clock"), 960]], [[0, 'happy'], [a('lovely'), 'excited'], [a("One o'clock"), 'neutral'], [a('a bit tired'), 'tired'], [a('feels fine'), 'happy']], pose=[[0, 'wave'], [a('lovely'), None], [a('feels fine', -0.2), 'hips']], lid=[[a('a bit tired', -0.3), 0], [a('a bit tired', 0.2), 0.35]]),
    *[tx(s, 1080, 420, 120, 'lemon', at=a(p), until=u, sfx=[[a(p), 'tick', 3]]) for s, p, u in (('7:00', 'at seven', a('lovely', 0.2)), ('Midnight', "it's midnight", a("One o'clock", -0.05)), ('1:00', "One o'clock", a("Two o'clock", -0.05)), ('2:00', "Two o'clock", a('nineteen hours', -0.2)))],
    head('Awake for About 19 Hours', a('nineteen hours', -0.6), size=60, until=a('feels fine', -0.3)), head('"I Feel Fine!"', a('feels fine', -0.1), size=80),
], **OUT)
a = A('S13')
scene('S13', [
    place('flat', 'window', 'plant', 'lamp', 'rug', day=0),
    awake(19),
    ollie(960, [[0, 'happy'], [a('not fine'), 'shocked']], h=[[0, 320], [a('not fine', 0.4), 400]], lid=0.35, rot=[[0, 0], [a('not fine', 0.2), -7], [a('not fine', 0.8), 7], [1, -4]]),
    head('Ollie Is Not Fine!', a('not fine', -0.3), 'flamingo', size=92, sfx=[[a('not fine'), 'impact', 3]]),
], **OUT)
a = A('S14')
AL = a('Another time', -0.1)
scene('S14', [
    place('lab', 'window', 'bench', hx=960),
    head('Australia, 2000', a('In the year', -0.1), until=a('One night', -0.1)), head('Night 1: No Sleep', a('One night'), 'aqua', until=AL), head('Night 2: Alcohol', AL, 'tangerine', until=a('they compared', -0.1)), head('Same People. Same Tests.', a('they compared')),
    *[ch(w, x, 745, 270, [[0, 'happy'], [a('awake', 0.2), 'tired'], [AL, 'happy'], [a('they compared'), 'thinking']], lid=[[a('awake'), 0], [a('awake', 0.6), 0.45], [AL, 0.45], [AL + 0.03, 0]], rot=[[AL, 0], [a('alcohol', 0.4), 9], [a('alcohol', 1.4), -9], [a('they compared'), 0]], entrance='none') for w, x in (('bo', 700), ('kiki', 960), ('tess', 1220))],
    *[food('glass', x, 700, 90, at=a('alcohol', -0.5 + 0.2 * i), until=a('they compared', 0.1)) for i, x in enumerate((830, 1090, 1350))],
    cap('Williamson & Feyer (2000)', a('researchers')),
], **OUT)
a = A('S15')
scene('S15', [
    place('lab', '-'),
    X('gauge', 960, 640, r=300, v=[[a('eighteen hours', -0.2), 0], [a('few drinks', 0.6), 0.05]], at=a(-0.2), ident='gauge', sfx=[[a('few drinks'), 'reveal', 2]]),
    head('About 18 Hours Awake...', a('about eighteen', -0.2), until=a('just as bad', -0.2)), head('...as Bad as After a Few Drinks!', a('just as bad'), 'flamingo', until=a('As bad as someone', -0.1)), head('The Legal Limit in Most of Europe', a('legal limit', -0.4), size=60),
    ollie(380, [[0, 'happy'], [a('just as bad'), 'shocked'], [a('legal limit'), 'worried']], h=300, lid=0.3), ch('stella', 1540, G, 300, [[0, 'neutral'], [a('just as bad'), 'amazed'], [a('legal limit'), 'worried']], at=a('about eighteen')),
], **OUT)
a = A('S16')
LP = [[0, 0], [a('people reacted'), 0], [a('people reacted', 0.15), 1], [a('half as fast', 0.8), 1], [a('half as fast', 1.0), 0], [a('stayed up'), 0], [a('stayed up', 0.15), 1], [a.end, 1]]
scene('S16', [
    place('lab', 'window'),
    head('Reactions: Half as Fast!', a('half as fast', -0.5), 'flamingo', 72),
    X('buzzer', 700, 900, light=LP, press=[[a('people reacted', 0.4), 0], [a('people reacted', 0.6), 1], [a('people reacted', 0.9), 0], [a('stayed up', 0.4), 0], [a('stayed up', 0.6), 1], [a('stayed up', 0.9), 0]], scale=1.3, at=a(-0.2), sfx=[[a('people reacted', 0.5), 'zap', 3]]),
    X('buzzer', 1220, 900, light=LP, press=[[a('people reacted', 1.4), 0], [a('people reacted', 1.8), 1], [a('people reacted', 2.2), 0], [a('stayed up', 1.7), 0], [a('stayed up', 2.1), 1], [a('stayed up', 2.5), 0]], scale=1.3, at=a(-0.1)),
    ch('stella', 400, G, 320, [[0, 'happy'], [a('people reacted', 0.4), 'excited']], pose=[[0, None], [a('people reacted', 0.3), 'point'], [a('half as fast', 0.6), None], [a('stayed up', 0.3), 'point']]), ollie(1540, [[0, 'tired'], [a('people reacted', 1.6), 'confused'], [a('worse it got'), 'tired']], lid=0.6, pose=[[0, None], [a('people reacted', 1.3), 'pointL'], [a('people reacted', 2.4), None], [a('stayed up', 1.6), 'pointL']]),
    small('Slept', 400, 560, a('people reacted', -0.4), 50, 'aqua'), small('Awake', 1540, 560, a('people reacted', -0.4), 50, 'tangerine'),
], **OUT)
a = A('S17')
CAR = [[0, 640], [a('driven home'), 760], [a('In some ways'), 900], [a.end, 1060]]
scene('S17', [
    place('motorway', dist=ramp(0, 1, 0, 5200)),
    head('Late Night. Then the Drive Home.', a('stayed up very', -0.2), 'paper', size=60, until=a('In some ways', -0.1)), head("Like You'd Been Drinking", a('like you', -0.2), 'flamingo', 72, until=a('Without', -0.1)), head('Without a Single Drink!', a('Without'), size=76),
    ollie(CAR, [[0, 'tired'], [a('In some ways'), 'worried'], [a('Without'), 'tired']], y=852, h=250, lid=[[0, 0.5], [a('driven home'), 0.7], [a('In some ways'), 0.2], [1, 0.8]], entrance='none'),
    X('car', CAR, [[0, 860], [a('In some ways'), 860], [a('drinking', 0.2), 885], [a('Without'), 840], [1, 868]], s=1.7, roll=ramp(0, 1, 0, 5200), color='tangerine', sfx=[[a('driven home'), 'move', 3]]),
], **OUT)

# ================================================================ 4. Your Brain Naps Without You
a = A('S18')
scene('S18', [
    place('flat', 'window', 'plant', 'rug', day=[[0, 0.25], [a('for a whole day'), 0.8], [a.end, 0.95]]),
    awake([[0, 22], [a('day two'), 24]]),
    head('Day 2, 7:00', a('Seven in', -0.1), until=a('And now', -0.1)), head('Parts of the Brain Fall Asleep!', a('Parts of'), 'flamingo', size=58),
    ollie(620, [[0, 'tired'], [a('And now'), 'worried'], [a('Parts of'), 'shocked'], [a('while Ollie'), 'tired']], lid=0.45),
    X('brain', 1250, 540, s=600, dots=1, off=ramp(a('fall asleep'), a('while Ollie', 0.8), 0, 0.5), at=a('really strange', -0.2), sfx=[[a('fall asleep'), 'glide_down', 2]]),
], **OUT)
a = A('S19')
scene('S19', [
    place('lab', 'bench', hx=640),
    X('rat', [[0, 520], [a('moving around'), 760], [a('But inside'), 640]], 690, s=250, walk=[[0, 1], [a('But inside'), 1], [a('But inside', 0.5), 0.1]], at=a('watched single', -0.6)),
    head('Rats Kept Awake, 2011', a('In 2011', -0.1), until=a('The rats looked', -0.1)), head('Eyes Open, Moving Around', a('Eyes open'), 'aqua', until=a('But inside', -0.1)), head('Tiny Naps, Inside!', a('Like tiny naps', -0.3), 'lemon', 80),
    X('brain', 1370, 520, s=560, dots=1, off=[[a('But inside'), 0], [a('switching off'), 0.55]], at=a('single brain', -0.2), sfx=[[a('switching off'), 'tick', 2]]),
    cap('Vyazovskiy et al., Nature (2011)', a('In 2011')),
], **OUT)
a = A('S20')
scene('S20', [
    place('lab', 'bench', hx=640),
    X('rat', 640, 690, s=250, walk=0.1, reach=[[a('miss the treat', -0.7), 0], [a('miss the treat', -0.2), 1], [a('miss the treat', 0.4), 0], [a('reaching for', -0.1), 0], [a('reaching for', 0.4), 1], [a('reaching for', 1.0), 0]]),
    food('donut', [[a('And when it did'), 960], [a('miss the treat', -0.2), 960], [a('miss the treat', 0.4), 1030]], 680, 125, at=a('And when it did', -0.2), sfx=[[a('miss the treat'), 'jump', 3]]),
    X('brain', 1370, 520, s=560, dots=1, off=[[0, 0.55], [a('more often', 0.5), 0.85]]),
    head('More Tiny Naps, Every Hour', a('the more often', -0.2), until=a('And when it did', -0.1)), head('Missed It!', a('miss the treat', 0.2), 'flamingo', 88),
], **OUT)
a = A('S21')
DR = a('For a tired', -0.3)
scene('S21', [
    place('lab', '-', until=DR + 0.12), place('motorway', at=DR, dist=ramp(DR, 1, 0, 2600)),
    head('The Same Thing in People', a('very similar', -0.2), until=a('answered more', -0.2)), head('Slower and Weaker Answers', a('answered more'), 'flamingo', until=DR), head('Even Seeing Takes Longer!', a('even seeing', -0.1), 'flamingo'),
    X('brain', 960, 560, s=640, dots=1, waves=ramp(a('answered more'), a('more weakly')), off=ramp(a('sleepier', -0.2), a('more weakly', 0.4), 0, 0.5), at=a('A few years', 0.2), until=DR),
    ch('kiki', 360, G, 300, [[0, 'happy'], [a('sleepier'), 'tired']], lid=0.3, until=DR, at=a('in people', -0.4)),
    ch('tess', 1480, 905, 230, [[0, 'happy'], [a('even seeing'), 'shocked']], at=a('someone step', -0.2)),
    X('cone', 760, 790, L=560, fill=ramp(a('even seeing'), a.end), at=a('even seeing', -0.3)),
    ollie(560, [[0, 'tired'], [a('takes longer'), 'shocked']], y=852, h=250, lid=0.5, at=DR + 0.02, entrance='none'),
    X('car', 560, 860, s=1.7, roll=ramp(DR, 1, 0, 2600), color='tangerine', ident='car', at=DR + 0.02),
], **OUT)
a = A('S22')
MS = a('your brain is', -0.2)
CX22 = [[0, 560], [min(0.4, a(1.6)), 960], [1, 960]]
scene('S22', [
    place('motorway', dist=ramp(0, 1, 2600, 8600)),
    head('A Microsleep', a('a microsleep', -0.2), size=80, until=MS), head('Brain: Gone', MS, 'flamingo', 88, until=a('Sometimes', -0.1)), head('Eyes Wide Open!', a('wide open', -0.5), size=80, until=a("don't even", -0.1)), head("You Don't Even Notice", a("don't even"), 'paper', 72),
    ollie(CX22, [[0, 'tired'], [MS, 'neutral'], [a('Sometimes'), 'amazed']], y=852, h=250, lid=[[0, 0.4], [MS, 0.9], [a('Sometimes'), 0.9], [a('wide open'), 0]], entrance='none'),
    X('car', CX22, [[0, 860], [MS, 860], [a('wide open'), 885], [1, 870]], s=1.7, roll=ramp(0, 1, 2600, 8600), color='tangerine', ident='car'),
    X('zzz', 1080, 500, on=[[MS, 0], [MS + 0.03, 1], [a("don't even"), 1], [a("don't even", 0.6), 0]], at=MS),
], **OUT)
a = A('S23')
D3 = a('in three seconds', -0.2)
scene('S23', [
    place('motorway', dist=[[0, 8600], [D3, 10100], [a('football pitch', 0.6), 13800], [1, 15100]]),
    head('A Few Seconds? Harmless!', a('sounds harmless', -0.6), 'paper', until=a('Until', -0.1)), head('3 Seconds = Almost a Football Pitch', D3, size=60, until=a('With nobody', -0.1)), head('With Nobody Driving!', a('With nobody'), 'flamingo', 80), badge(1560, 210, at=a('football', 0.3)),
    X('pitch', 940, 440, w=1080, h=260, k=ramp(D3, a('football pitch', 0.7)), at=a('At that speed', -0.2), sfx=[[D3, 'fast', 3]]),
    ollie([[0, 960], [D3, 520], [a('football pitch', 0.6), 1400], [1, 1440]], [[0, 'happy'], [a('Until'), 'asleep']], y=852, h=250, entrance='none'),
    X('car', [[0, 960], [D3, 520], [a('football pitch', 0.6), 1400], [1, 1440]], 860, s=1.7, roll=[[0, 8600], [D3, 9660], [a('football pitch', 0.6), 14240], [1, 15580]], color='tangerine', ident='car'),
], **OUT)
a = A('S24')
ES = a('Their estimate', -0.2)
scene('S24', [
    place('motorway', dist=ramp(0, 1, 15100, 18100)),
    head('Drivers on Camera, Before a Crash', a("drivers' faces", -0.4), 'paper', size=60, until=ES), head('Nearly 1 in 10 Crashes: Sleepy', a('one in ten', -0.4), 'flamingo', 66, until=a('Many times', -0.1)), head('Far More Than Officially Counted!', a('Many times'), size=60),
    ch('reggie', 1040, 862, 260, [[0, 'neutral'], [a("drivers' faces"), 'tired'], [a('real crashes'), 'asleep']], lid=0.5, until=ES, entrance='none', at=0), X('car', 1040, 860, s=1.7, roll=ramp(0, 1, 0, 3000), color='cobalt', until=ES, at=0),
    X('viewfinder', 1040, 700, w=760, h=560, at=a('studied videos', -0.2), until=ES, sfx=[[a('studied videos'), 'card', 2]]),
    X('cars100', 960, 520, gap=72, hot=ramp(a('one in ten', -0.2), a('sleepy driver'), 0, 9.5), out=ramp(a('official numbers', -0.5), a('official numbers', 0.4), 0, 2), at=ES + 0.02),
    small('Officially Counted: 1 or 2', 960, 800, a('official numbers', -0.2), 46),
    cap('AAA Foundation (2018)', a('In 2018')),
], **OUT)
a = A('S25')
scene('S25', [
    place('flat', 'window', 'plant', 'rug', day=[[0, 0.95], [1, 1]], at=0),
    awake([[0, 24], [a('something odd'), 28]]),
    ollie(960, [[0, 'tired'], [a('feels better'), 'excited'], [a('Did he'), 'proud']], h=360, lid=[[0, 0.45], [a('feels better'), 0]], pose=[[0, None], [a('feels better', -0.1), 'armsUp'], [a('Did he'), 'hips']]),
    head('Ollie Feels Better!', a('feels better', -0.3), 'aqua', size=76, until=a('Did he', -0.1)), head('Did He Beat It?', a('Did he'), size=80),
], **OUT)
a = A('S26')
scene('S26', [
    place('flat', '-', day=1),
    awake(28),
    X('chart', 860, 500, w=900, h=370, k=ramp(a('body clock', -0.6), a('second wind')), felt=ramp(a('giving him'), a('second wind', 0.8)), dash=ramp(a('But the sand'), a('piling up', 0.8)), at=a('body clock', -0.8)),
    head('Nope!', a('Nope', -0.05), 'flamingo', 110, until=a('body clock', -0.9)), head('A Second Wind', a('second wind', -0.3), 'aqua', until=a('But the sand', -0.1)), head('The Sand Is Still Piling Up!', a('But the sand'), size=60),
    ollie(1580, [[0, 'proud'], [a('Nope'), 'shocked'], [a('second wind'), 'happy'], [a('But the sand'), 'worried']], h=300),
], **OUT)

# ================================================================ 5. The Alarm Without Brakes
a = A('S27')
scene('S27', [
    place('flat', 'window', 'plant', 'desk', dx=1240, day=1),
    awake(30),
    head('Day 2, Afternoon', a('Day two', -0.1), until=a('and tiny things', -0.1)), head('Very, Very Annoying', a('very, very', -0.1), 'flamingo', size=76),
    X('laptop', 1240, 726, s=420, spin=1),
    ollie(760, [[0, 'tired'], [a('and tiny things'), 'worried'], [a('very, very'), 'angry']], lid=0.25, pose=[[0, None], [a('very, very'), 'hips'], [a('on purpose', -0.3), 'armsUp']]),
    small('Loading...', 1240, 385, a('This page', -0.2), 60, 'lemon'),
], **OUT)
a = A('S28')
scene('S28', [
    place('head'),
    X('brain', 1060, 540, s=720, amy=ramp(a('size of an almond', -0.4), a('size of an almond', 0.4)), front=ramp(a('front of your brain'), a('front of your brain', 0.8)), link=ramp(a('under control', -0.4), a('under control', 0.6), -1, 1), at=a(0.1), sfx=[[a('size of an almond'), 'appear', 3], [a('under control'), 'reveal', 2]]),
    head('The Amygdala: Your Alarm', a('the amygdala', -0.1), 'flamingo', until=a('Normally', -0.1)), head('The Front: a Calm Manager', a('front of your brain'), 'aqua'),
    ollie(330, [[0, 'neutral'], [a('the amygdala'), 'amazed'], [a('calm manager'), 'happy']], pose=[[0, None], [a('the amygdala'), 'point'], [a('Normally'), None]]),
], **OUT)
a = A('S29')
scene('S29', [
    place('lab', '-'),
    head('Awake for a Day and a Half', a('kept people awake', -0.2), until=a('showed them', -0.1)), head('Then: Upsetting Pictures', a('showed them'), 'paper', until=a('their alarm went', -0.2)), head('A Much, Much Stronger Alarm!', a('their alarm went'), 'flamingo', until=a('And the line', -0.1)), head('The Line to the Manager: Weak', a('And the line'), size=62),
    X('scan', 470, 560, on=ramp(a('showed them', -0.4), a('showed them')), at=a('In 2007', -0.2)), ch('kiki', 470, 632, 170, [[0, 'tired'], [a('upsetting'), 'worried'], [a('their alarm went'), 'scared']], lid=0.3, entrance='none', at=a('kept people awake', -0.2)),
    X('brain', 1250, 540, s=700, amy=1, front=1, bell=ramp(a('their alarm went'), a('much more strongly', 0.4), 0.8, 1.7), ring=ramp(a('their alarm went'), a('much more strongly')), link=ramp(a('And the line'), a('gone weak', 0.5), 1, 0.1), at=a('compared with', -0.3), sfx=[[a('their alarm went'), 'zap', 3], [a('gone weak'), 'glide_down', 3]]),
    cap('Yoo et al., Current Biology (2007)', a('In 2007')),
], **OUT)
a = A('S30')
scene('S30', [
    place('head', warm=ramp(0, a('got louder', 0.5))),
    head('The Alarm Got Louder', a('alarm got', -0.2), 'flamingo', size=72, until=a('And the manager', -0.1)), head("The Manager Isn't Picking Up!", a('stopped picking', -0.4)),
    X('brain', 520, 480, s=520, amy=1, front=ramp(a('And the manager'), a('stopped picking'), 1, 0.15), bell=ramp(0, a('got louder'), 1.4, 2.0), ring=1, link=0.05),
    X('desk', 1380, 770, ring=ramp(a('And the manager', 0.2), a('stopped picking')), scale=1.25, at=a('alarm got', 0.2), sfx=[[a('stopped picking'), 'tick', 3]]),
    ch('stella', 960, G, 290, [[0, 'worried'], [a('stopped picking'), 'shocked']], at=a('And the manager', -0.2)),
], **OUT)
a = A('S31')
scene('S31', [
    place('flat', 'window', 'kitchen', 'rug', day=1),
    awake(31),
    ollie(760, [[0, 'neutral'], [a('hungry'), 'excited'], [a('And not for'), 'confused']], pose=[[0, None], [a('Very hungry'), 'wide'], [a('And not for', 0.2), 'shrug']]),
    head('Very Hungry!', a('Very hungry', -0.1), size=84, until=a('And not for', -0.1)), head('Not for Salad', a('And not for'), 'flamingo', size=80),
    food('cake', 1100, 560, 160, at=a('Ollie is hungry')), food('crisps', 1290, 420, 160, at=a('Very hungry')), food('salad', 1090, 340, 150, at=a('not for salad', -0.3)), icon('cross', 1090, 340, 130, at=a('salad', 0.2), sfx=[[a('salad', 0.2), 'impact', 2]]),
], **OUT)
a = A('S32')
scene('S32', [
    place('flat', 'kitchen', 'rug', day=1),
    head('2 Hunger Messengers', a('two messengers', -0.2), until=a('In one study', -0.1)), head('2 Nights, Only 4 Hours of Sleep', a('four hours', -0.6), 'paper', size=60),
    ch('tess', 560, G, 320, [[0, 'happy'], [a("I'm full"), 'proud']], pose=[[0, None], [a("I'm full", -0.2), 'hips']], at=0), ch('bo', 1240, G, 320, [[0, 'happy'], [a('feed me'), 'excited']], pose=[[0, None], [a('feed me', -0.2), 'armsUp']], at=a('The other one', -0.3)),
    dict(t='sign', x=640, y=540, w=360, h=130, s="I'm Full!", color='aqua', at=a("I'm full", -0.2), sfx=[[a("I'm full"), 'appear', 2]]), dict(t='sign', x=1150, y=540, w=360, h=130, s='Feed Me!', color='tangerine', at=a('feed me', -0.2), sfx=[[a('feed me'), 'jump', 2]]),
    cap('Spiegel et al. (2004)', a('In one study')),
], **OUT)
a = A('S33')
QT = a('got quieter', -0.2)
scene('S33', [
    place('flat', 'kitchen', 'rug', day=1),
    dict(t='sign', x=640, y=540, w=360, h=130, s="I'm Full!", color='aqua', scale=[[0, 1], [QT, 1], [a('got quieter', 0.8), 0.62]], until=a('And what', 0.1)), dict(t='sign', x=1150, y=540, w=360, h=130, s='Feed Me!', color='tangerine', scale=[[0, 1], [a('got louder', -0.2), 1], [a('got louder', 0.6), 1.35]], until=a('And what', 0.1)),
    ch('tess', 560, G, [[0, 320], [QT, 320], [a('got quieter', 0.8), 210]], [[0, 'proud'], [QT, 'sad']]), ch('bo', 1240, G, [[0, 320], [a('got louder', -0.2), 320], [a('got louder', 0.6), 390]], [[0, 'happy'], [a('got louder', -0.2), 'excited']], pose=[[0, None], [a('got louder', -0.2), 'armsUp']], until=a('So if your', 0.1)),
    head('What Did They Want Most?', a('And what', -0.1), until=a('Sweets', -0.1)), head('Sweets, Salty Snacks and Bread!', a('Sweets'), size=62, until=a("don't blame", -0.2)), head('Blame the Messengers!', a('Blame the', -0.1), 'lemon', 80),
    food('donut', 740, 450, 150, at=a('Sweets')), food('cake', 900, 330, 150, at=a('Sweets', 0.2)), food('crisps', 1060, 450, 160, at=a('salty')),
    ollie(960, [[0, 'happy'], [a("don't blame"), 'worried'], [a('Blame the'), 'happy']], at=a('So if your'), entrance='peek'),
], **OUT)
a = A('S34')
scene('S34', [
    place('lab', '-'),
    awake(31),
    head("Something Ollie Can't Feel", a('something else', -0.2), 'paper', size=60, until=a('In 2018', -0.1)), head('One Normal Night. One Without Sleep.', a('after a normal'), size=52, until=a('And after just', -0.1)), head('A Sticky Protein Went Up', a('a sticky', -0.2), 'flamingo', size=62),
    X('scan', 470, 560, on=ramp(a('scientists scanned', -0.4), a('scientists scanned')), at=a('In 2018', -0.4)), ch('bo', 470, 630, 170, [[0, 'happy'], [a('with no sleep'), 'tired']], entrance='none', at=a('scientists scanned', -0.3)),
    X('brain', 1200, 590, s=600, at=a('scientists scanned', 0.2)), X('clump', 1190, 560, w=460, n=22, k=[[a('after a normal'), 0], [a('and again'), 0.35], [a('a sticky'), 0.35], [a('by a little', 0.4), 0.6]], at=a('after a normal', -0.2)),
    cap('Shokri-Kojori et al., PNAS (2018)', a('In 2018')),
], **OUT)
a = A('S35')
scene('S35', [
    place('head'),
    X('clump', 1060, 530, w=780, n=34, k=[[0, 0.3], [a('clumps together', 0.8), 1]], sfx=[[a('clumps together'), 'stretch', 2]]),
    head("It Clumps Together in Alzheimer's", a('clumps together', -0.3), size=60, until=a('So does one', -0.1)), head("1 All-Nighter = Alzheimer's?", a('So does one'), 'paper', until=a('No!', -0.1)), head('No!', a('No!'), 'flamingo', 110, until=a('It was a small', -0.1)), head('A Small Study. Nobody Knows Yet.', a('It was a small'), 'paper', size=60),
    badge(960, 220, at=a("a myth", -0.2), s='myth'),
    ch('stella', 380, G, 300, [[0, 'thinking'], [a('So does one'), 'worried'], [a('No!'), 'happy'], [a('nobody knows'), 'confused']], pose=[[0, None], [a('nobody knows'), 'shrug']], at=a(0.1)),
], **OUT)
a = A('S36')
scene('S36', [
    place('head'),
    head('Does Sleep Wash Your Brain?', a('does sleep', -0.1), until=a('In 2013', -0.1)), head('2013: Yes, Twice as Fast!', a('famous study', -0.2), 'aqua', until=a('But in 2024', -0.1)), head('2024: No, the Opposite!', a('another team', -0.2), 'tangerine', until=a('So sleep and', -0.1)), head('Linked. But How?', a('be linked', -0.4), size=76),
    X('cells', 520, 450, w=700, h=400, gap=ramp(a('While they slept'), a('rinsed out', 0.4)), flow=ramp(a('While they slept', 0.4), a('twice as fast'), 0.2, 1.8), at=0, sfx=[[a('rinsed out'), 'glide_up', 2]]),
    X('cells', 1400, 450, w=700, h=400, gap=0.3, flow=ramp(a('found the opposite', -0.4), a('found the opposite', 0.6), 0.9, 0.25), at=a('But in 2024', -0.2)),
    small('2013: Mice Asleep', 520, 215, a('In 2013'), 44, 'aqua'), small('2024: Another Method', 1400, 215, a('But in 2024'), 44, 'tangerine'),
    ch('tess', 640, G, 260, [[0, 'happy'], [a('still arguing'), 'angry']], at=a('still arguing', -1.2), entrance='peek'), ch('reggie', 1280, G, 260, [[0, 'happy'], [a('still arguing'), 'angry']], at=a('still arguing', -0.9), entrance='peek'),
    cap('Xie et al. (2013); Miao et al. (2024)', a('In 2013')),
], **OUT)
a = A('S37')
scene('S37', [
    place('flat', 'window', 'plant', 'lamp', 'rug', day=[[0, 0.9], [1, 0.5]]),
    awake([[0, 32], [1, 34]]),
    ollie(960, [[0, 'tired'], [a('only one night'), 'shocked']], h=360, lid=0.4, at=a(0.2)),
    head('So Far: Only 1 Night Missed!', a('only one', -0.6), size=62),
], **OUT)

# ================================================================ 6. The Walls Start Breathing
a = A('S38')
scene('S38', [
    place('flat', 'window', 'plant', 'lamp', 'rug', day=0, lamp=0.7),
    awake([[0, 36], [a('forty hours'), 40]], q=0),
    head('Night 2', a('Night two', -0.1), size=92, until=a('The pressure', -0.1)), head('Huge Pressure. Lowest Clock.', a('The pressure'), 'flamingo', size=60),
    ollie(760, [[0, 'tired'], [a('much harder'), 'worried'], [a('lowest point'), 'tired']], h=340, lid=[[0, 0.5], [a('lowest point'), 0.95]]),
    X('hourglass', 1180, 560, s=360, sand=ramp(a('The pressure', -0.2), a('is huge', 0.4), 0.7, 0.97), flow=1, at=a('The pressure', -0.4)),
], **OUT)
a = A('S39')
scene('S39', [
    place('lab', '-'),
    X('papers', 960, 490, n=21, cols=7, k=ramp(a('went through', -0.3), a('twenty-one', 1.0)), hi=ramp(a('the same pattern', -0.2), a.end), at=a('went through', -0.3), sfx=[[a('twenty-one'), 'card', 2], [a('the same pattern'), 'reveal', 2]]),
    head('21 Studies', a('twenty-one', -0.2), size=84, until=a('And they kept', -0.1)), head('The Same Pattern, Again and Again', a('the same pattern', -0.2), size=62),
    ch('kiki', 300, G, 290, [[0, 'thinking'], [a('the same pattern'), 'amazed']], at=a(0.1)), cap('Waters et al. (2018)', a('In 2018')),
], **OUT)
a = A('S40')
scene('S40', [
    place('flat', 'window', 'lamp', 'rug', day=0, lamp=0.7, breathe=ramp(a('Shapes seem'), a('Time feels'), 0, 0.35)),
    awake([[0, 40], [1, 46]]),
    X('warps', 840, 470, k=ramp(a('Shapes seem', -0.3), a('to move', 0.5)), at=a('small things', -0.2), until=a('Time feels', 0.1)),
    dict(t='clock', x=1240, y=520, r=130, speed=5, color='grape', at=a('Time feels', -0.1), until=a('And some people', 0.2)),
    head('Shapes Move', a('Shapes seem'), 'aqua', size=76, until=a('Time feels', -0.1)), head('Time Feels Strange', a('Time feels'), size=72, until=a('And some people', -0.1)), head('Watching Yourself From Outside', a('watching themselves', -0.4), 'flamingo', size=56),
    ollie(700, [[0, 'tired'], [a('Shapes seem'), 'confused'], [a('watching themselves'), 'scared']], lid=0.35),
    ch('ollie', [[a('watching themselves', -0.3), 700], [a('outside'), 1240]], [[a('watching themselves', -0.3), 960], [a('outside'), 820]], 320, 'neutral', opacity=0.45, at=a('watching themselves', -0.3), ident='ghost', entrance='none', motion='float'),
], **OUT)
a = A('S41')
scene('S41', [
    place('flat', 'lamp', 'rug', day=0, lamp=0.7, breathe=0.35),
    awake([[0, 46], [a('after two days'), 48], [a('after about three'), 72]]),
    *[X('sense', x, 440, kind=kd, s=190, lit=ramp(a(p), a(p, 0.3)), at=a('start to', -0.3 + 0.15 * i), sfx=[[a(p), 'appear', 2]]) for i, (kd, x, p) in enumerate((('eye', 460, 'to see'), ('ear', 800, 'hear and'), ('hand', 1140, 'feel things')))],
    head("Things That Aren't There", a("feel things", 0.1), 'flamingo', until=a('And after about', -0.1)), head("Beliefs That Aren't True", a('believe things', -0.1), 'flamingo', until=a('But to them', -0.1)), head('It Feels Completely Real', a('But to them')),
    ollie(800, [[0, 'tired'], [a('to see'), 'scared'], [a('believe things'), 'confused'], [a('But to them'), 'worried']], h=300, lid=0.3),
], **OUT)
a = A('S42')
BR = a('walls are breathing', -0.6)
scene('S42', [
    place('flat', 'window', 'lamp', 'rug', day=0, lamp=0.7, breathe=[[0, 0.35], [BR, 0.35], [a('are breathing', 0.4), 1]]),
    awake(72),
    ollie(960, [[0, 'tired'], [a('feel a hat'), 'confused'], [a('call his name'), 'scared'], [BR, 'shocked']], h=380, lid=0.25, wear=[dict(t='x007_hat', at='head', dy=-38, scale=1.15, flicker=[[a('feel a hat', -0.2), 0], [a('feel a hat', 0.3), 1], [a('He might hear'), 1], [a('He might hear', 0.6), 0]])]),
    head("A Hat That Isn't There", a('feel a hat', -0.2), until=a('He might hear', -0.1)), head('A Voice in an Empty Room', a('call his name', -0.4), 'aqua', until=a('And he might be', -0.1)), head('The Walls Are Breathing!', BR, 'flamingo', size=70, sfx=[[BR, 'fear', 4]]),
    *[dict(t='text', s='Ollie...', x=x, y=y, size=z, color='paper', opacity=0.75, at=a('call his name', d), until=a('And he might be'), enter='fade', motion='drift') for x, y, z, d in ((1420, 480, 70, 0), (460, 720, 56, 0.6), (1500, 700, 48, 1.1))],
], **OUT)

# ================================================================ 7. The Boy Who Stayed Awake
a = A('S43')
scene('S43', [
    place('fair'),
    ch('reggie', 720, G, 360, [[0, 'happy'], [a('Reggie is'), 'proud'], [a('A science fair'), 'excited']], pose=[[0, 'wave'], [a('Reggie is'), 'hips'], [a('A science fair', -0.2), 'pointL']]), name_tag('Randy Gardner', 720, 1015, at=a('Randy Gardner')),
    head('Randy Gardner, 17', a('Randy Gardner', -0.1), until=a('And the reason', -0.1)), head('A Science Fair Project!', a('A science fair'), size=80),
    X('board', 1280, 730, scale=1.3, at=a('And the reason', -0.2), sfx=[[a('A science fair'), 'reveal', 3]]),
], **OUT)
a = A('S44')
scene('S44', [
    place('boyroom', 'window', 'radio', day=[[0, 0.9], [a('took turns'), 0.9], [a('keep him awake'), 0]]),
    ch('reggie', 960, G, 340, [[0, 'happy'], [a('took turns'), 'tired'], [a('keep him awake'), 'shocked'], [a('And soon'), 'amazed']], lid=0.3), name_tag('Randy', 960, 1015),
    ch('ollie', 480, G, 300, [[0, 'happy'], [a('test him'), 'thinking'], [a('keep him awake'), 'excited']], pose=[[0, None], [a('keep him awake', -0.2), 'armsUp']], at=a('Bruce')), name_tag('Bruce', 480, 1015, at=a('Bruce', 0.2)),
    ch('bo', 1360, G, 300, [[0, 'happy'], [a('keep him awake'), 'excited']], pose=[[0, None], [a('keep him awake'), 'wide']], at=a('Joe')), name_tag('Joe', 1360, 1015, at=a('Joe', 0.2)),
    head('Watch Him. Test Him. Keep Him Awake!', a('to watch him', -0.1), size=58, until=a('And soon', -0.1)), head('In the Newspapers!', a('the newspapers', -0.2)),
    *[X('news', x, y, tilt=r, seed=i, s='Boy Stays Awake', at=a('the newspapers', 0.2 * i), sfx=[[a('the newspapers'), 'card', 3]] if i == 0 else None) for i, (x, y, r) in enumerate(((740, 420, -7), (1180, 400, 6)))],
], **OUT)
a = A('S45')
DV = a('drove down', -0.2)
scene('S45', [
    place('court'),
    X('map', 1260, 570, s=1.05, stanford=ramp(a('William Dement', -0.3), a('William Dement', 0.4)), k=ramp(DV, a('for himself')), pin=ramp(a('to San Diego', -0.3), a('to San Diego', 0.3)), at=a('a sleep scientist', -0.4), sfx=[[DV, 'move', 3]]),
    ch('stella', 560, G, 340, [[0, 'happy'], [a('so curious'), 'amazed'], [DV, 'excited']], pose=[[0, None], [DV, 'point']], at=a('a sleep scientist', -0.2)), name_tag('William Dement', 560, 1015, at=a('William Dement')),
    head('A Sleep Scientist Hears About It', a('a sleep scientist', -0.2), size=60, until=a('so curious', -0.2)), head('He Had to See It Himself!', a('so curious'), size=70),
], **OUT)
a = A('S46')
BB = a('basketball', -0.5)
scene('S46', [
    place('court'),
    ch('reggie', 720, G, 340, [[0, 'tired'], [a('felt sick'), 'sad'], [a('forget things'), 'confused'], [a('mood swings'), 'angry'], [a('he saw things'), 'scared'], [a('And yet'), 'happy'], [BB, 'excited']], lid=[[0, 0.4], [a('And yet'), 0.1]], pose=[[0, None], [BB, 'reach'], [BB + 0.06, 'armsUp']]), name_tag('Randy', 720, 1015),
    head('Day 3: Sick and Forgetful', a('By day three', -0.1), 'paper', until=a('Then came', -0.1)), head('Mood Swings', a('mood swings', -0.2), 'paper', 76, until=a('Then, he saw', -0.1)), head("Seeing Things That Aren't There", a('he saw things', -0.1), 'paper', until=a('And yet', -0.1)), head('But His Body Seemed Fine!', a('And yet', -0.1), 'lemon', until=a('Dement even', -0.1)), head('Basketball With a Scientist', a('played basketball', -0.2)),
    X('hoop', 1420, 765, k=ramp(BB, a('to keep him')), at=a('And yet', -0.4), sfx=[[BB, 'jump', 3]]),
    ch('stella', 340, G, 300, [[0, 'happy'], [a('to keep him'), 'excited']], at=a('Dement even', -0.4)), name_tag('Dement', 340, 1015, at=a('Dement even')),
], **OUT)
a = A('S47')
scene('S47', [
    place('boyroom', 'radio', day=0),
    head('Day 11', a('day eleven', -0.1), size=92, until=a('One hundred', -0.1)), head('...and Stop.', a('And stop', -0.1), 'flamingo', 88),
    ch('reggie', 1150, G, 340, [[0, 'tired'], [a('Sixty-five'), 'thinking'], [a('And stop'), 'confused']], lid=0.5),
    *[tx(n, 300 + i * 232, 370 + (i % 2) * 40, 110, 'lemon' if i % 2 else 'paper', at=a(p), sfx=[[a(p), 'tick', 2]]) for i, (n, p) in enumerate(NUM)],
], **OUT)
a = A('S48')
WK = a('almost fifteen', 0.9)
scene('S48', [
    place('boyroom', 'window', 'bed', bx=1080, day=[[0, 0], [a('almost fifteen', -0.4), 0], [WK, 0.9]]),
    sleeper('reggie', 1150, 690, 320, at=a(0.2), until=WK), X('blanket', 1200, 706, w=245, k=1, scale=1.35, at=a(0.3), until=WK), X('zzz', 860, 560, at=a('went to sleep', -0.2), until=WK),
    ch('reggie', 640, G, 340, [[0, 'happy'], [a('no big'), 'excited']], pose=[[0, None], [a('no big'), 'armsUp']], at=WK + 0.03, entrance='none', ident='randy2'), name_tag('Randy', 640, 1015, at=WK + 0.04),
    head('Finally: Sleep!', a('went to sleep', -0.4), until=a('He slept', -0.1)), head('Almost 15 Hours!', a('almost fifteen'), size=84, until=a('And in the weeks', -0.1)), head('No Big Lasting Damage', a('no big', -0.3), 'aqua'),
], **OUT)
a = A('S49')
scene('S49', [
    place('fair'),
    X('trophy', 960, 620, s=330, at=a('Others soon', -0.2)),
    ch('kiki', 480, G, 310, [[0, 'excited'], [a("won't accept"), 'sad'], [a('too dangerous'), 'worried']], at=a('Others soon')), ch('tess', 1440, G, 310, [[0, 'excited'], [a("won't accept"), 'shocked']], at=a('longer times')),
    head('Even Longer Times?', a('even longer', -0.2), 'paper', until=a('But today', -0.1)), head('Record Closed', a("won't accept", -0.1), 'flamingo', 84, until=a("It's simply", -0.1)), head('Too Dangerous!', a('too dangerous', -0.4), 'flamingo', 88),
    icon('cross', 960, 610, 300, at=a("won't accept", 0.1), sfx=[[a("won't accept"), 'impact', 3]]),
], **OUT)
a = A('S50')
scene('S50', [
    place('street', day=[[0, 0.35], [a('But what if'), 0], [1, 0]]),
    ch('reggie', 960, G, 360, [[0, 'neutral'], [a('serious trouble'), 'tired'], [a('Was it because'), 'thinking'], [a('Nobody knows'), 'confused'], [a('karma'), 'happy'], [a('But what if'), 'worried']], lid=[[0, 0], [a('serious trouble'), 0.5], [a('karma'), 0.2]], pose=[[0, None], [a('Nobody knows', -0.2), 'shrug'], [a('karma'), None]], at=a(0.1)), name_tag('Randy, Years Later', 960, 1015, at=a('Many years'), until=a('So, Randy')),
    head('Years Later: Trouble Sleeping', a('serious trouble', -0.2), 'paper', until=a('Was it', -0.1)), head('Because of the Experiment?', a('Was it'), until=a('Nobody knows', -0.1)), head('Nobody Knows', a('Nobody knows'), 'flamingo', until=a('But he called', -0.1)), head('"Karma"', a('karma', -0.2), size=92, until=a('So, Randy', -0.1)), head('What If He Had Kept Going?', a('But what if'), size=72),
], **OUT)

# ================================================================ 8. Can No Sleep Kill You?
a = A('S51')
SP = a('started to turn', -0.2)
scene('S51', [
    place('oldlab', 'clock'),
    X('disc', 960, 770, r=300, spin=[[0, 0], [SP, 0], [a.end, 260]], at=a('scientists in Chicago', -0.3), sfx=[[SP, 'stretch', 3]]),
    X('rat', 960, 700, s=320, walk=[[SP, 0], [SP + 0.02, 1], [1, 1]], at=a('tested it on rats', -0.3)),
    head("Can't Test That on People", a("can't test", -0.1), 'paper', until=a('But in', -0.1)), head('Chicago, 1980s: Rats', a('1980s', -0.1), until=a('Every time', -0.1)), head('Asleep? The Floor Turns.', a('fell asleep', -0.1), 'flamingo', until=a('and it had', -0.1)), head('Walk, or Get Wet', a('and it had'), 'aqua'),
    X('zzz', 1090, 560, on=[[a('fell asleep', -0.3), 0], [a('fell asleep'), 1], [SP, 1], [SP + 0.02, 0]], at=a('fell asleep', -0.3), until=SP + 0.05),
    cap('Rechtschaffen & Bergmann (1989)', a('scientists in Chicago')),
], **OUT)
a = A('S52')
scene('S52', [
    place('oldlab', 'bench', hx=960),
    X('rat', 740, [[0, 710], [a('ate more', 1.0), 710], [a('lost weight', 1.0), 726]], s=[[0, 320], [a('ate more', 1.0), 320], [a('lost weight', 1.0), 245]], walk=0.1, motion=[[0, 'still'], [a('always cold'), 'shake']]),
    *[food(kd, x, 720, 110, at=a('ate more', 0.3 * i), until=a('but they still', 0.2 * i)) for i, (kd, x) in enumerate((('cake', 1010), ('donut', 1160), ('crisps', 1310)))],
    dict(t='flame', x=1150, y=650, s=150, at=a('burned energy', -0.3), until=a('And they were', 0.1)), X('thermo', 1150, 770, h=330, v=ramp(a('always cold', -0.3), a('warm them up'), 0.6, 0.08), label='', at=a('And they were'), sfx=[[a('always cold'), 'glide_down', 3]]),
    head('Eating More, Losing Weight', a('ate more', -0.2), until=a('Their bodies', -0.1)), head('Burning Energy Twice as Fast', a('burned energy', -0.2), 'tangerine', until=a('And they were', -0.1)), head('Always Cold', a('always cold', -0.2), 'aqua', 84),
], **OUT)
a = A('S53')
scene('S53', [
    place('oldlab', 'clock', 'bench', hx=960),
    X('rat', 960, 726, s=245, walk=0, dim=ramp(a('they died', -0.2), a('very close'))),
    head('After 2 or 3 Weeks', a('two or three', -0.2), 'paper', until=a('they died', -0.1)), head('They Died, or Almost', a('they died'), 'flamingo', until=a('And the creepiest', -0.1)), head('Nobody Found Out Why', a('never found', -0.2), size=76),
    X('glass', 1010, 700, s=200, at=a('never found', -0.3), motion='drift'),
    ch('tess', 300, G, 300, [[0, 'thinking'], [a('exactly why'), 'confused']], at=a('The scientists', -0.4)),
    *[tx('?', x, y, 130, 'lemon', at=a('exactly why', 0.2 * i)) for i, (x, y) in enumerate(((700, 480), (960, 400), (1220, 480)))],
], **OUT)
a = A('S54')
scene('S54', [
    place('lab', 'window'),
    head('Harvard: Fruit Flies', a('at Harvard', -0.1), until=a('And without', -0.1)), head('Without Sleep: Half the Life', a('And without'), 'flamingo'),
    X('fly', [[a('fruit flies', -1.0), 2050], [a('fruit flies', 0.2), 480]], [[a('fruit flies', -1.0), 300], [a('fruit flies', -0.4), 640], [a('fruit flies', 0.2), 470]], s=230, at=a('fruit flies', -1.0), until=a('And without', 0.3), sfx=[[a('fruit flies', -0.6), 'move', 3]]),
    X('survival', 1150, 520, w=900, h=400, kN=ramp(a('And without', -0.4), a('the flies lived')), kT=ramp(a('the flies lived'), a('half as long', 0.5)), at=a('And without', -0.6)),
    small('Slept', 1450, 330, a('And without', 0.4), 40, 'aqua'), small('No Sleep', 890, 620, a('half as long', -0.2), 40, 'tangerine'),
    ch('stella', 400, G, 300, [[0, 'happy'], [a('half as long'), 'sad']], at=a('at Harvard')), cap('Vaccaro et al., Cell (2020)', a('at Harvard')),
], **OUT)
a = A('S55')
scene('S55', [
    place('lab', '-'),
    X('fly', 640, 480, s=430, sparks=[[a('Harmful molecules', -0.2), 0], [a('piled up there', 0.6), 1], [a('mops them up', -0.2), 1], [a('mops them up', 1.0), 0.05]], at=0, sfx=[[a('piled up there'), 'zap', 3], [a('mops them up'), 'glide_up', 3]]),
    X('brain', 1340, 500, s=420, at=a("wasn't in", -0.4), until=a('It was in', 0.1)), icon('cross', 1340, 500, 260, at=a('in the brain'), until=a('It was in', 0.1)),
    head('Not the Brain...', a("wasn't in", -0.2), 'paper', until=a('It was in', -0.1)), head('...the Gut!', a('It was in the gut', -0.1), 'flamingo', 92, until=a('Harmful', -0.1)), head('Harmful Molecules Pile Up', a('Harmful'), 'tangerine', until=a('And when', -0.1)), head('Mop Them Up: Almost Normal Lives', a('mops them up', -0.2), 'aqua', size=60),
    X('basket', 1280, 560, s=260, at=a('got something', -0.2)), ch('kiki', 1280, G, 300, [[0, 'happy'], [a('piled up there'), 'worried'], [a('almost normal'), 'amazed']], at=a('Harmful')),
], **OUT)
a = A('S56')
scene('S56', [
    place('lab', 'window'),
    ollie([[0, 420], [a('run off'), 420], [a('some pills', 0.2), 860]], [[0, 'excited'], [a('That was in'), 'shocked'], [a('Nobody has'), 'neutral']]), X('basket', 1280, 860, s=300),
    head('Before You Buy Any Pills...', a('before you', -0.1), until=a('That was', -0.1)), head('That Was in Flies!', a('That was'), 'flamingo', 84, until=a('Nobody has', -0.1)), head('Not Shown in People', a('Nobody has'), 'paper', 76),
    X('fly', 1280, 500, s=230, at=a('That was', -0.2), sfx=[[a('in flies'), 'jump', 3]]),
], **OUT)
a = A('S57')
TH = a('It damages', -0.3)
scene('S57', [
    place('street', '-', day=0.12, until=TH + 0.1), place('head', '-', at=TH, off=ramp(a('First, sleep'), a.end, 0, 0.85)),
    X('family', 960, 590, ill=ramp(a('a few families', -0.4), a('a few families', 0.8)), scale=1.2, at=a('very rare', -0.2), until=TH, sfx=[[a('a few families'), 'appear', 2]]),
    head('Very Rare, in a Few Families', a('very rare', -0.1), 'paper', until=a("It's called", -0.1)), head('Fatal Familial Insomnia', a("It's called"), 'flamingo', 72, until=TH),
    head('It Damages the Sleep Helper', TH + 0.02, 'tangerine', until=a('First, sleep', -0.1)), head('First: Difficult', a('First, sleep'), 'paper', 72, until=a('Then, it gets', -0.1)), head('Then: Harder and Harder', a('Then, it gets'), 'tangerine', 72, until=a('And in the end', -0.1)), head('In the End: No Sleep', a('And in the end'), 'flamingo', 76),
    X('brain', 960, 540, s=660, thal=ramp(a('a part of the brain', -0.3), a('a part of the brain', 0.6)), at=TH + 0.02),
], **OUT)
a = A('S58')
scene('S58', [
    place('head', '-', off=0.85),
    X('brain', 1160, 540, s=640, thal=1, hippo=ramp(a('in many ways', -0.6), a('in many ways')), front=ramp(a('in many ways', -0.3), a('in many ways', 0.3)), amy=ramp(a('in many ways'), a('in many ways', 0.5))),
    head('No Cure', a('no cure', -0.8), 'flamingo', 84, until=a('But this', -0.1)), head('It Harms the Brain in Many Ways', a('harms the brain', -0.2), 'paper', size=60, until=a("So we can't", -0.1)), head('Is It the Missing Sleep? Unclear.', a("So we can't"), size=60),
    ch('stella', 380, G, 310, [[0, 'sad'], [a('many ways'), 'thinking'], [a("can't say"), 'confused']], at=a(0.1)),
], **OUT)
a = A('S59')
scene('S59', [
    place('flat', 'window', 'plant', 'lamp', 'rug', day=0, lamp=0.6),
    awake(96, q=ramp(a('how long', -0.2), a('survive', 0.2))),
    ollie(960, [[0, 'tired'], [a('how long'), 'worried'], [a("we don't know"), 'confused']], h=360, lid=0.45, pose=[[0, None], [a("we don't know", -0.2), 'shrug'], [a('And there'), None]]),
    head('How Long Could You Survive?', a('could a healthy', -0.2), size=60, until=a('The honest', -0.1)), head("We Don't Know!", a("we don't know", -0.2), 'flamingo', size=88, until=a('And there', -0.1)), head('No Fair Way to Find Out', a('no fair way', -0.3), 'paper'),
], **OUT)

# ================================================================ 9. The Slow Version
a = A('S60')
scene('S60', [
    place('street', day=0.12),
    ollie(960, [[0, 'happy'], [a('But now'), 'thinking'], [a('I promised'), 'worried']], h=340), ch('kiki', 540, G, 310, [[0, 'happy'], [a('But now'), 'amazed']], at=a('But now', -0.4)), ch('bo', 1380, G, 310, [[0, 'tired'], [a('But now'), 'worried']], lid=0.3, at=a('But now', -0.2)),
    head('11 Days? Most of Us Never Will', a('eleven days', -0.6), 'paper', until=a('But now', -0.1)), head('But Now... the Part I Promised', a('But now'), size=62),
], **OUT)
a = A('S61')
GR = [('stella', 420, '8 Hours', 'aqua', 'eight hours'), ('bo', 960, '6 Hours', 'lemon', 'One group got six'), ('reggie', 1500, '0 Hours,\n3 Nights', 'flamingo', "didn't sleep")]
scene('S61', [
    place('lab', '-'),
    head('2 Weeks, 3 Groups', a('into groups', -0.3)), cap('Van Dongen et al., Sleep (2003)', a('In 2003')),
    *[ch(w, x, G, 310, [[0, 'happy'], [a(p), e]], lid=ld, at=a('into groups', -0.6 + 0.2 * i)) for i, ((w, x, s, c, p), e, ld) in enumerate(zip(GR, ('happy', 'neutral', 'tired'), (0, 0.15, 0.5)))],
    *[dict(t='rect', x=x, y=420, w=400, h=230, rx=30, fill='grid', stroke=c, sw=8, at=a(p, -0.2), sfx=[[a(p), 'card', 2]]) for w, x, s, c, p in GR],
    *[tx(s, x, 420, 76, c, at=a(p)) for w, x, s, c, p in GR], 
], **OUT)
a = A('S62')
scene('S62', [
    place('lab', '-'),
    X('lapses', 900, 500, w=880, h=400, k=ramp(a('after two weeks'), a('six hours', 0.6)), hi='6h', level=ramp(a('stayed up', -0.4), a('night or two')), at=0.03, sfx=[[a('night or two'), 'reveal', 2]]),
    head('6 Hours a Night, for 2 Weeks...', a('two weeks', -0.2), size=60, until=a('as people who', -0.1)), head('...as Bad as 1 or 2 Nights Awake!', a('as people who'), 'flamingo', size=60),
    ch('bo', 1640, G, 290, [[0, 'neutral'], [a('as badly'), 'worried'], [a('night or two'), 'shocked']], lid=0.25),
], morph=True, **OUT)
a = A('S63')
scene('S63', [
    place('lab', '-'),
    X('trap', 900, 500, w=980, h=400, kFelt=ramp(a('They felt'), a('got used to it', 0.4)), kScore=ramp(a('But their scores'), a.end), gap=ramp(a('and worse', 0, 0), a.end), at=0.03, sfx=[[a('But their scores'), 'glide_down', 3]]),
    head('"We\'re Fine!"', a('were fine', -0.3), 'aqua', 84, until=a('But their scores', -0.1)), head('Worse, and Worse, and Worse', a('getting worse', -0.1), 'flamingo'),
    ch('bo', 1660, G, 290, [[0, 'worried'], [a('were fine'), 'proud'], [a('They felt'), 'happy'], [a('getting worse'), 'happy']], lid=0.25),
], morph=True, **OUT)
a = A('S64')
scene('S64', [
    place('head', off=ramp(a('But your brain'), a.end, 0, 0.6)),
    ch('bo', 420, G, 320, [[0, 'happy'], [a('But your brain'), 'worried']], lid=0.2), X('brain', 1250, 540, s=640, dots=1, off=ramp(a('But your brain'), a.end, 0.1, 0.8), at=a(0.2)),
    head("That's the Trap!", a('the trap', -0.3), size=88, until=a('You get used', -0.1)), head('You Get Used to It...', a('You get used'), 'aqua', until=a('But your brain', -0.1)), head("...Your Brain Doesn't!", a('But your brain'), 'flamingo', 84),
], **OUT)
a = A('S65')
scene('S65', [
    place('lab', 'window'),
    head('Not Only Your Brain!', a("not only", -0.1), until=a('In one study', -0.1)), head('Less Than 6 Hours a Night...', a('people who slept', -0.1), 'paper', until=a('four times', -0.3)), head('...About 4 Times More Colds!', a('four times', -0.2), 'flamingo', 70),
    ch('kiki', 520, G, 330, [[0, 'happy'], [a('less than six'), 'tired'], [a('catch a cold'), 'sad']], lid=[[0, 0], [a('less than six'), 0.4]]),
    X('crowd', 1240, 945, n=6, cols=6, gap=95, s=1.8, sneeze=ramp(a('catch a cold', -0.2), a('catch a cold', 0.8), 0, 4), at=a('people who', -0.2)),
    *[X('virus', [[a('given the virus', -1.4 + 0.2 * i), 2060], [a('given the virus', 0.2 + 0.2 * i), x]], y, s=s, seed=i, at=a('given the virus', -1.4 + 0.2 * i), sfx=[[a('given the virus', -0.6), 'fast', 3]] if i == 0 else None) for i, (x, y, s) in enumerate(((900, 440, 90), (1240, 380, 120), (1560, 480, 80)))],
    cap('Prather et al. (2015)', a('In one study')),
], **OUT)
a = A('S66')
scene('S66', [
    place('street', '-', day=ramp(0, a('hospitals saw'), 0.12, 0.85)),
    X('dial', 480, 520, r=170, h=[[a('one lost hour'), 2], [a('show up', 0.5), 3]], at=a(-0.1), sfx=[[a('one lost hour'), 'tick', 3]]),
    X('week', 1260, 800, k=ramp(a('hospitals saw', -0.2), a('a quarter more')), hi=ramp(a('on the Monday', -0.2), a('on the Monday', 0.6)), flat=ramp(a('Those heart'), a('coming anyway')), at=a('hospitals saw', -0.4)),
    dict(t='heart', x=930, y=430, s=110, at=a('heart attacks', -0.2), sfx=[[a('heart attacks'), 'impact', 3]]),
    head('1 Lost Hour', a('one lost hour', -0.2), size=84, until=a('In the American', -0.1)), head('Heart Attacks: a Quarter More on Monday', a('a quarter more', -0.3), 'flamingo', size=56, until=a('Those heart', -0.1)), head('Probably Coming Anyway', a('Those heart'), 'paper', until=a('But still', -0.1)), head('But Still. 1 Hour!', a('But still'), size=88),
    cap('Sandhu et al., Open Heart (2014)', a('In the American')),
], **OUT)
a = A('S67')
scene('S67', [
    place('street', ident='place-street2', day=[[0, 0.85], [1, 0.95]]),
    head('How Much Do You Need?', a('how much', -0.1), until=a('Health experts', -0.1)), head('At Least 7 Hours', a('at least seven', -0.2), 'aqua', 92, until=a('And in the', -0.1)), head("3 in 10 Don't Get It", a('three in ten', -0.2), 'flamingo', 84),
    dict(t='clock', x=960, y=460, r=170, speed=0.8, color='aqua', at=a('how much'), until=a('And in the', 0.1)),
    X('crowd', 960, 1000, n=10, gap=96, s=1.7, dim=ramp(a('three in ten'), a.end, 0, 3), at=a('And in the', -0.2)), ollie(960, [[0, 'thinking'], [a('at least seven'), 'happy']], until=a('And in the', -0.1)),
], **OUT)

# ================================================================ 10. Sleep Is Maintenance
a = A('S68')
REC = [('First, you', 'Like You\'re Drunk', 'glass', 460), ('Then, your', 'Tiny Naps', 'brain', 790), ('Your feelings', 'No Brakes', 'bell', 1130), ('and you want', 'All the Snacks', 'crisps', 1460)]
scene('S68', [
    place('flat', '-', day=[[0, 0.8], [a('And after a few'), 0.1]], breathe=ramp(a('even the walls', -0.3), a.end)),
    head('What Happens if You Stop Sleeping?', a('what happens', -0.1), size=62, until=a('even the walls', -0.3)), head('Even the Walls Move!', a('even the walls', -0.1), 'flamingo', 80),
    *[dict(t='circle', x=x, y=430, r=140, fill='grid', stroke='lemon', at=a(p, -0.1), sfx=[[a(p), 'appear', 3]]) for p, s, k, x in REC],
    food('glass', 460, 440, 130, at=a('First, you')), X('brain', 790, 430, s=210, dots=1, off=0.6, at=a('Then, your')), X('brain', 1130, 430, s=210, amy=1, ring=1, bell=1.8, at=a('Your feelings')), food('crisps', 1460, 435, 130, at=a('and you want')),
    *[small(s, x, 620, a(p, 0.1), 42, 'lemon') for p, s, k, x in REC],
    ollie(960, [[0, 'tired'], [a('Your feelings'), 'angry'], [a('and you want'), 'excited'], [a('even the walls'), 'scared']], h=290, lid=0.4),
], **OUT)
a = A('S69')
scene('S69', [
    place('boyroom', 'window', 'pennant', 'radio', day=ramp(0, a('bounced back'), 0.2, 1)),
    ch('reggie', 960, G, 360, [[0, 'tired'], [a('good news'), 'happy'], [a('bounced back'), 'excited'], [a('sleep can fix'), 'proud']], lid=[[0, 0.5], [a('good news'), 0]], pose=[[0, None], [a('bounced back', -0.1), 'armsUp'], [a('For most'), None]]), name_tag('Randy', 960, 1015),
    head('Good News!', a('good news', -0.2), size=92, until=a('Randy slept', -0.1)), head('15 Hours, and He Bounced Back', a('fifteen hours', -0.2), 'aqua', until=a('For most', -0.1)), head('Sleep Can Fix a Few Bad Nights', a('sleep can fix', -0.8), size=62),
], **OUT)
a = A('S70')
BD = a('You can go', 0.4)
scene('S70', [
    place('flat', 'window', 'bed', 'lamp', bx=1180, day=[[0, 0.4], [a('So, Ollie'), 0]], lamp=[[0, 1], [BD, 1], [1, 0.4]]),
    X('hourglass', 1500, 430, s=280, sand=0.95, flip=ramp(a('does its repairs', -0.5), a('does its repairs', 0.9)), flow=[[0, 1], [a('does its repairs', -0.5), 0], [a('does its repairs', 1.0), 0], [a('So, Ollie'), 1]], at=a("isn't wasted", 0.2), until=a('So, Ollie', 0.6), sfx=[[a('does its repairs'), 'stretch', 3]]),
    head("Sleep Isn't Wasted Time", a("isn't wasted", -0.2), until=a("It's when", -0.1)), head("It's Repair Time!", a('does its repairs', -0.4), 'aqua', 80, until=a('So, Ollie', -0.1)), head('Bed, Ollie!', a('You can go', -0.2), size=88),
    ollie(700, [[0, 'tired'], [a('So, Ollie'), 'happy'], [a('You can go'), 'love']], h=300, lid=0.4, until=BD), sleeper('ollie', 1225, 690, 300, at=BD + 0.03, ident='sleeping'), X('blanket', 1255, 706, ident='blanket', w=215, scale=1.35, k=ramp(BD + 0.04, BD + 0.14), at=BD + 0.04),
], **OUT)
a = A('S71')
scene('S71', [
    place('flat', 'window', 'bed', 'lamp', bx=1180, day=0, lamp=[[0, 0.4], [a('Go to sleep'), 0.4], [a('Go to sleep', 0.8), 0]]),
    sleeper('ollie', 1225, 690, 300, ident='sleeping'), X('blanket', 1255, 706, ident='blanket', w=215, scale=1.35, k=1), X('zzz', 1090, 480),
    X('phone', 785, 560, s=300, dim=ramp(a('Go to sleep', 0.2), a('Go to sleep', 1.0)), at=a("watching this", -0.3)),
    head('Watching at 2 in the Morning?', a('at two in', -0.4), 'paper', until=a('Go to sleep', -0.1)), head('Go to Sleep!', a('Go to sleep'), size=92),
], **OUT)
end_screen('S72', who=('stella', 'reggie'))
sk.S[-1]['els'][-1]['entrance'] = 'peek'
end_sky()

finish_places()
fit_captions()
finish_checked(expect=[f'S{i:02d}' for i in range(1, 73)])
