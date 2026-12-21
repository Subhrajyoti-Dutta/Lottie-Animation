"""Writes scenes.json for video 007 (What happens to your body if you stop sleeping?).

Run: python3 videos/007-stop-sleeping/make_scenes.py
Follows screenplay.md (S01..S75). Every action is timed with W('phrase'): the scene fraction at
which the narrator says that phrase (estimated inside its sentence from narration/timing.json),
so a re-recorded narration only changes timing.json.

Standing devices (screenplay.md): Ollie is the volunteer; the Awake Clock (top right) counts his
hours and carries over between scenes; while a study is on screen Ollie watches from the corner;
real people are played by cast with lemon name tags; animals are faceless props.
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools', 'scenekit'))
from scenekit import *
import scenekit as SK

init(__file__)
P = {p['scene']: p for p in SK.TIMING['paragraphs']}


def wt(sid, phrase, after=False, k=0):
    """Seconds after scene `sid`'s speech starts at which `phrase` is said (k-th time; after=True: its end)."""
    p = P[sid]
    low = phrase.lower()
    hits = []
    for s in p['sentences']:
        txt = s['text'].lower()
        i = txt.find(low)
        while i >= 0:
            hits.append((s, i))
            i = txt.find(low, i + 1)
    if len(hits) <= k:
        raise KeyError(f'{sid}: phrase not found: {phrase!r}')
    s, i = hits[k]
    j = i + (len(low) if after else 0)
    return s['start'] + (s['end'] - s['start']) * j / max(1, len(s['text'])) - p['start']


def S_(sid):
    """c(sec), W(phrase, d, after, k) and E(d) (end of the narration) for one scene, all as scene fractions."""
    c = cue(sid)
    def W(phrase, d=0.0, after=False, k=0):
        return c(wt(sid, phrase, after, k) + d)
    def E(d=0.0):
        return c(P[sid]['end'] - P[sid]['start'] + d)
    return c, W, E


OFF_L, OFF_R = -260, 2180
GROUND = 900


def walk(sid, x, arrive=None, frm=None, leave=None, to=None):
    """x keyframes for a cast member: walks in from `frm` ('L'/'R' or an x) to arrive at fraction `arrive`,
    and/or walks off to `to` ('L'/'R' or an x) starting at fraction `leave`. Speed about 520 px/s."""
    sec = secs(sid)
    k = []
    if arrive is not None:
        x0 = OFF_L if frm == 'L' else OFF_R if frm == 'R' else frm
        d = min(2.4, max(1.1, abs(x - x0) / 520)) / sec
        a0 = max(0.0, arrive - d)
        k += [[round(a0, 4), x0], [round(arrive, 4), x]]
    else:
        k += [[0, x]]
    if leave is not None:
        x1 = OFF_L if to == 'L' else OFF_R if to == 'R' else to
        d = min(2.4, max(1.1, abs(x - x1) / 520)) / sec
        k += [[round(leave, 4), x], [round(min(1.0, leave + d), 4), x1]]
    return k


def ollie(x, y=GROUND, h=340, expr='neutral', **k):
    return ch('ollie', x, y, h, expr, **k)


CX, CY, CH = 1730, GROUND, 250
OLLIE_CAR_Y = 748  # Ollie's feet when he sits in the S17 car (head shows in the window)  # Ollie's corner seat while a study is on screen


def corner(expr='neutral', **k):
    return ch('ollie', CX, CY, CH, expr, **k)


def clock(v, **k):
    """The Awake Clock, top right. v = hours (number or keyframes, read in straight lines)."""
    return dict(t='x007_awake', x=k.pop('x', 1650), y=k.pop('y', 170), v=v, ident='awake', **k)


def card(year, who, lines=(), x=480, y=300, at=0, w=520, h=None, **k):
    """Lab card for a study."""
    h = h or (210 + 50 * len(lines))
    return dict(t='x007_card', year=str(year), who=who, lines=list(lines), x=x, y=y, w=w, h=h, at=at, **k)


def strike_x(x, y, s, at):
    return dict(t='strike', x=x, y=y, s=s, at=at, sfx=[[at, 'tick', 3]])


# =====================================================================================
# 1. Hook
# =====================================================================================
c, W, E = S_('S01')
scene('S01', [
    dict(t='flip', x=430, y=470, s=300, head='1963', pages=[[0, 'Dec 28']], color='flamingo'),
    tx('Stay Awake Longer Than Anyone?', 960, 140, 70, 'lemon', at=W('decided')),
    ch('reggie', walk('S01', 1100, arrive=W('in San Diego'), frm='L'), GROUND, 380, [[0, 'happy'], [W('decided'), 'excited']], hat=False,
       pose=[[0, None], [W('stay awake'), 'armsUp'], [W('on record'), None]], at=W('a seventeen')),
    name_tag('Randy Gardner, 17', 1100, 960, at=W('in San Diego', 0.4)),
    dict(t='sign', x=1560, y=GROUND, s='San Diego', color='cobalt', w=300, h=96, pole=170, at=W('San Diego')),
], bg='space')

c, W, E = S_('S02')
NUMS = [('100', 'one hundred'), ('93', 'Ninety-three'), ('86', 'Eighty-six'), ('79', 'Seventy-nine'), ('72', 'Seventy-two'), ('65', 'Sixty-five')]
NX = [700, 880, 1060, 1240, 1420, 1600]
scene('S02', [
    dict(t='flip', x=430, y=470, s=300, head='1963', pages=[[0, 'Dec 28'], [W('Eleven days'), 'Day 11']], color='flamingo'),
    ch('reggie', 1100, GROUND, 380, [[0, 'happy'], [W('Eleven days', 0.6), 'tired'], [W('Start at'), 'thinking']], hat=False,
       lid=[[0, 0], [W('later'), 0.35]]),
    name_tag('Randy Gardner, 17', 1100, 960),
    tx('Count Back in Sevens', 960, 140, 64, 'paper', at=W('count backwards')),
    *[tx(n, x, 330, 84, 'lemon' if i else 'paper', at=W(ph)) for i, ((n, ph), x) in enumerate(zip(NUMS, NX))],
], bg='space')

c, W, E = S_('S03')
scene('S03', [
    dict(t='flip', x=430, y=470, s=300, head='1963', pages=[[0, 'Day 11']], color='flamingo'),
    ch('reggie', 1100, GROUND, 380, [[0, 'thinking'], [W('stopped'), 'tired'], [W('forgotten'), 'confused']], hat=False,
       lid=[[0, 0.35], [W('stopped'), 0.45]]),
    name_tag('Randy Gardner, 17', 1100, 960),
    tx('Count Back in Sevens', 960, 140, 64, 'paper', until=W('forgotten', -0.2)),
    *[tx(n, x, 330, 84, 'lemon' if i else 'paper') for i, ((n, ph), x) in enumerate(zip(NUMS, NX))],
    dict(t='x007_cursor', x=1690, y=330, at=W('stopped')),
    tx('Forgot What He Was Doing', 960, 140, 64, 'flamingo', at=W('forgotten')),
], bg='space')

c, W, E = S_('S04')
scene('S04', [
    tx('He Survived', 960, 140, 76, 'aqua', at=c(-0.3), until=W('kept rats', 0.4)),
    ch('reggie', walk('S04', 1100, leave=W('He survived', 1.0), to='R'), GROUND, 380, [[0, 'confused'], [W('He survived'), 'happy']], hat=False, lid=0.45),
    dict(name_tag('Randy Gardner, 17', 1100, 960), until=W('He survived', 0.9)),
    dict(t='x007_disc', x=620, y=640, r=260, at=W('kept rats'), spin=[[W('kept rats'), 0], [1, 120]]),
    dict(t='x007_rat', x=620, y=585, s=200, walk=[[0, 1]], dim=[[W('did not'), 0], [W('did not', 1.2), 1]], at=W('rats awake')),
    tx('The Rats Did Not', 620, 880, 52, 'paper', at=W('did not')),
    dict(t='x007_brain', x=1330, y=500, s=480, thal=[[W('slowly lose'), 0], [W('slowly lose', 1.2), 1]], at=W('real disease')),
    tx('A Disease With No Cure', 1330, 880, 52, 'tangerine', at=W('no cure')),
    cap('Rechtschaffen and Bergmann; Cortelli', at=W('kept rats')),
], bg='space')

c, W, E = S_('S05')
scene('S05', [
    tx('What Happens If You\nStop Sleeping?', 960, 250, 100, 'paper'),
    clock([[W('Hour by hour'), 0], [W('Hour by hour', 1.2), 6], [W('day by day'), 24], [W("let's find out", 1.0), 264]], x=960, y=560, at=W('Hour by hour', -0.3)),
    dict(t='warn', x=1440, y=560, s=110, at=W('scariest part')),
    dict(t='flip', x=430, y=640, s=240, head='1963', pages=[[0, 'Day 11']], color='flamingo', at=W('eleven days', -0.6), until=W('It might be you')),
    dict(t='x007_crowd', x=960, y=880, n=9, gap=130, dim=[[W('six hours'), 0], [W('six hours', 1.6), 9]], at=W('It might be you')),
    dict(t='sign', x=1720, y=GROUND, s='6 Hours\na Night', color='grape', w=260, h=130, pole=150, size=36, at=W('six hours')),
], bg='space')

# =====================================================================================
# 2. Meet the Volunteer
# =====================================================================================
c, W, E = S_('S06')
TX6 = walk('S06', 330, arrive=W('Please do not'), frm='L')
scene('S06', [
    tx('Our Volunteer', 960, 150, 76, 'lemon', at=W('volunteer')),
    ollie(walk('S06', 960, arrive=W('Meet Ollie', 0.6), frm='R'), GROUND, 380, [[0, 'happy'], [W('bravely'), 'excited'], [W('cartoon'), 'happy']],
          pose=[[0, None], [W('Meet Ollie', 0.7), 'wave'], [W('agreed'), None], [W('bravely', 1.0), 'armsUp'], [W('cartoon'), None]], at=W('Meet')),
    name_tag('A Cartoon. Thought Experiment Only.', 960, 990, at=W('cartoon')),
    ch('tess', TX6, GROUND, 300, [[0, 'worried']], at=TX6[0][0]),
])

c, W, E = S_('S07')
scene('S07', [
    ollie(960, GROUND, 380, [[0, 'happy'], [W('Awake Clock'), 'amazed'], [W('Everybody'), 'thinking'], [W('But the order'), 'happy']], look=[5, -4]),
    clock(0, at=W('Awake Clock'), sfx=[[W('Awake Clock'), 'reveal', 4]]),
    ch('tess', walk('S07', 330, leave=c(-1.9), to='L'), GROUND, 300, [[0, 'worried'], [c(-1.9), 'happy']]),
    badge(1650, 300, at=W('rough')),
    tx('Times: Rough', 520, 380, 56, 'paper', at=W('rough')),
    tx('Order: From Real Experiments', 520, 470, 52, 'lemon', at=W('the order')),
])

c, W, E = S_('S08')
scene('S08', [
    tx('Two Forces', 960, 140, 76, 'paper', until=W('The first')),
    dict(t='chips', x=760, y=420, items=['Pressure', 'Body Clock'], colors=['lemon', 'aqua'], gap=380, size=48, on=[[W('two forces'), 0], [W('two forces', 0.8), 2]], until=W('The first')),
    tx('1. Pressure', 520, 160, 64, 'lemon', at=W('pressure')),
    dict(t='x007_hourglass', x=520, y=540, s=300, at=W('pressure', -0.2), enter='fade',
         sand=[[W('Every second'), 0], [W('sleepier you feel', 0.6), 0.97]],
         flow=[[W('Every second'), 0], [W('Every second', 0.4), 1], [W('tips the hourglass'), 1], [W('tips the hourglass', 0.2), 0], [W('tips the hourglass', 1.3), 0], [W('tips the hourglass', 1.8), 1]],
         flip=[[W('tips the hourglass'), 0], [W('tips the hourglass', 1.2), 1]],
         sfx=[[W('tips the hourglass'), 'glide_down', 4]]),
    tx('Adenosine', 520, 860, 50, 'lemon', at=W('adenosine')),
    ollie(1300, GROUND, 340, [[0, 'neutral'], [W('piles up'), 'thinking'], [W('The more sand'), 'tired'], [W('Sleep tips'), 'asleep'], [W('resets it', 0.9), 'happy']],
          lid=[[0, 0], [W('The more sand'), 0.2], [W('Sleep tips'), 0], [W('resets it', 0.9), 0]],
          rot=[[W('Sleep tips', -0.2), 0], [W('Sleep tips', 0.8), -84], [W('resets it', 0.2), -84], [W('resets it', 1.2), 0]],
          motion=[[0, 'idle'], [W('Sleep tips', -0.2), 'still'], [W('resets it', 1.2), 'hop'], [W('resets it', 2.0), 'idle']]),
    clock(0),
    cap('Sleep Foundation; Borbely', at=W('adenosine')),
])

c, W, E = S_('S09')
BX9 = walk('S09', 1680, arrive=W('coffee', 0.4), frm='R', leave=W('just can'), to='R')
scene('S09', [
    tx('Coffee Gives You Energy?', 960, 150, 64, 'paper', at=c(-0.2)),
    dict(stamp('Myth', 960, 270, at=W("It doesn't"), size=90), until=W('Caffeine', 0.8)),
    dict(t='x007_hourglass', x=520, y=540, s=300, flip=1,
         sand=[[0, 0.97], [1, 0.55]], flow=1, cover=[[W('Caffeine'), 0], [W('Caffeine', 1.0), 1]]),
    dict(t='x007_sockets', x=1000, y=480, at=W('Caffeine'),
         cap=[[W('blocks'), 0], [W('blocks', 1.4), 1]], plug=[[W('adenosine'), 0], [W('plug in'), 1]]),
    tx('Caffeine Blocks the Signal', 1000, 640, 44, 'paper', at=W('blocks', 0.6)),
    tx('Sand Still Piling Up', 520, 860, 46, 'lemon', at=W('still piling')),
    ollie(1300, GROUND, 340, [[0, 'happy'], [W('Caffeine'), 'thinking'], [W('still piling'), 'worried'], [W('just can'), 'happy']]),
    ch('bo', BX9, GROUND, 300, [[0, 'happy'], [W("It doesn't"), 'confused']], at=BX9[0][0],
       wear=[dict(t='x007_food', kind='mug', at='body', dx=95, dy=-5, scale=0.55)]),
    clock(0),
    cap('Sleep Foundation', at=W('Caffeine')),
])

c, W, E = S_('S10')
scene('S10', [
    tx('2. Body Clock', 1120, 160, 64, 'aqua', at=W('body clock')),
    dict(t='x007_hourglass', x=520, y=540, s=300, flip=1, sand=[[0, 0.55], [1, 0.42]], flow=1, cover=[[0, 1], [c(-0.6), 0]]),
    dict(t='x007_wheel', x=1460, y=650, r=210, at=W('body clock', -0.3), enter='fade',
         a=[[W('body clock'), 150], [W('twenty-four'), 210], [W('When morning'), 270], [W('more alert'), 360]]),
    tx('About 24 Hours', 1460, 760, 46, 'paper', at=W('twenty-four')),
    ollie(960, GROUND, 340, [[0, 'happy'], [W('skipped bed'), 'tired'], [W('more alert'), 'happy']],
          lid=[[0, 0], [W('skipped bed'), 0.35], [W('more alert', -0.4), 0.35], [W('more alert', 0.6), 0]]),
    clock(0),
    cap('Sleep Foundation', at=W('roughly')),
])

c, W, E = S_('S11')
scene('S11', [
    dict(t='x007_chart', x=820, y=520, w=900, h=380, show='pressure', k=[[c(-0.8), 0], [W('goes up', 0.6), 1]]),
    dict(t='x007_chart', x=820, y=520, w=900, h=380, show='clock', nobg=True, k=[[W('The clock'), 0], [W('up and down', 0.8), 1]], at=W('The clock', -0.1)),
    tx('Two Forces, One Story', 820, 140, 64, 'paper', at=W('Together')),
    ollie(1640, GROUND, 320, [[0, 'thinking'], [W('Together'), 'happy'], [W('start the clock'), 'excited']],
          pose=[[0, None], [W("Let's start"), 'armsUp']]),
    clock(0, sfx=[[W('start the clock'), 'tick', 4]]),
    dict(t='ring', x=1650, y=176, r=190, n=30, secs=0.8, color='lemon', at=W('start the clock'), pulse=[[W('start the clock'), 0], [W('start the clock', 0.6), 1], [1, 0.3]]),
])

# =====================================================================================
# 3. Drunk Without a Drink
# =====================================================================================
c, W, E = S_('S12')
KX = [[W('normal day', -1.4), OFF_L], [W('evening', 1.2), OFF_R]]
scene('S12', [
    dict(t='x007_wheel', x=960, y=640, r=330,
         a=[[0, -75], [W('evening'), 120], [W('Midnight'), 180], [W('One in'), 195], [W('Two.'), 210]]),
    ollie(960, GROUND, 340, [[0, 'happy'], [W('Midnight'), 'neutral'], [W('a bit tired'), 'tired'], [W('basically fine'), 'happy']],
          lid=[[0, 0], [W('Midnight'), 0.1], [W('a bit tired'), 0.25]],
          pose=[[0, None], [W('normal day', -0.2), 'wave'], [W('evening'), None]]),
    ch('kiki', KX, GROUND, 300, [[0, 'happy']], pose=[[0, 'waveL']], at=KX[0][0], entrance='none'),
    dict(t='x007_food', kind='donut', x=[[W('evening'), 1150], [W('Midnight'), 1150]], y=640, s=90, at=W('evening'), until=W('Midnight', 0.4), motion='drift'),
    dict(t='text', s='7 AM', x=400, y=160, size=56, color='paper', at=c(0), until=W('evening')),
    tx('Midnight', 400, 160, 56, 'paper', at=W('Midnight'), until=W('One in', -0.1)),
    dict(t='text', s='1 AM', x=400, y=160, size=56, color='paper', at=W('One in'), until=W('Two.', -0.1)),
    dict(t='text', s='2 AM', x=400, y=160, size=56, color='lemon', at=W('Two.')),
    tx('Basically Fine?', 960, 450, 60, 'paper', at=W('basically fine')),
    clock([[0, 0], [W('evening'), 12], [W('Midnight'), 17], [W('One in'), 18], [W('Two.'), 19]]),
], bg='space')

c, W, E = S_('S13')
scene('S13', [
    dict(t='x007_wheel', x=960, y=640, r=330, a=210),
    ollie(960, GROUND, [[0, 340], [1, 380]], [[0, 'happy'], [W('not fine'), 'neutral']], lid=0.25),
    tx('Ollie Is Not Fine', 960, 460, 76, 'flamingo', at=W('not fine')),
    clock(19),
    dict(t='ring', x=1650, y=176, r=190, n=30, secs=0.8, color='flamingo', at=W('not fine'), pulse=[[W('not fine'), 0], [W('not fine', 0.6), 1], [1, 0.2]]),
], bg='space')

c, W, E = S_('S14')
scene('S14', [
    card(2000, 'Australia: 39 People', ['Transport Workers, Soldiers'], x=500, y=300, at=c(-0.2)),
    dict(t='x007_crowd', x=500, y=590, n=39, cols=13, gap=60, s=0.8, at=W('thirty-nine', -0.2), until=W('compared', -0.2)),
    icon('moon', 1000, 380, 110, at=W('awake through')),
    dict(t='x007_crowd', x=1290, y=470, n=4, gap=90, dim=[[W('awake through'), 0], [W('the night', 0.8), 4]], at=W('awake through', -0.2)),
    dict(t='x007_food', kind='glass', x=1000, y=700, s=110, at=W('alcohol')),
    dict(t='x007_crowd', x=1290, y=770, n=4, gap=90, rot=[[W('alcohol'), 0], [W('alcohol', 1.0), 6]], at=W('alcohol', -0.2)),
    tx('No Sleep', 1290, 560, 40, 'paper', at=W('awake through', 0.6)),
    tx('Alcohol', 1290, 860, 40, 'paper', at=W('alcohol', 0.4)),
    dict(t='scale', x=500, y=720, at=W('compared')),
    tx('Compare the Scores', 500, 930, 46, 'lemon', at=W('compared', 0.3)),
    corner('thinking', lid=0.25),
    clock(19),
    cap('Williamson and Feyer, 2000', at=W('researchers')),
])

c, W, E = S_('S15')
scene('S15', [
    tx('17 to 19 Hours Awake', 960, 140, 64, 'paper', at=c(-0.2)),
    dict(t='x007_gauge', x=900, y=600, r=230, ident='gauge', v=[[W('blood alcohol'), 0], [W('0.05', 0.8), 0.05]], at=c(-1.6), sfx=[[W('0.05'), 'reveal', 4]]),
    tx('As Bad As', 1330, 560, 50, 'lemon', at=W('as bad as')),
    name_tag('EU Recommended Limit for Drivers', 900, 880, at=W('European')),
    corner([[0, 'thinking'], [W('as bad as'), 'shocked']], lid=0.25),
    clock(19),
    cap('Williamson and Feyer, 2000; European Commission', at=W('blood alcohol')),
])

c, W, E = S_('S16')
L16, L16b, P16a, P16b = W('reactions'), W('reactions', 0.2), W('reactions', 0.35), W('fifty percent', -0.2)
LAMP16 = [[L16, 0], [L16b, 1], [W('kept up', -0.5), 1], [W('kept up', -0.2), 0]]
scene('S16', [
    dict(t='x007_gauge', x=[[0, 900], [W('reactions', -0.6), 900], [W('reactions', 0.6), 1260]], y=600, r=230, ident='gauge',
         v=[[0, 0.05], [W('kept up even longer'), 0.05], [W('0.1', 0.8), 0.1]], sfx=[[W('0.1'), 'reveal', 3]]),
    dict(t='x007_buzzer', x=360, y=820, light=LAMP16,
         press=[[P16a, 0], [P16a + 0.02, 1], [W('kept up'), 1], [W('kept up', 0.3), 0]], at=W('reactions', -0.6)),
    dict(t='x007_buzzer', x=700, y=820, light=LAMP16,
         press=[[P16b, 0], [P16b + 0.02, 1], [W('kept up'), 1], [W('kept up', 0.3), 0]], at=W('reactions', -0.6), sfx=[[P16b, 'tick', 3]]),
    tx('Rested', 360, 940, 40, 'paper', at=W('reactions', -0.4)),
    tx('19 h Awake', 700, 940, 40, 'paper', at=W('reactions', -0.4)),
    tx('Up to 50% Slower', 530, 420, 56, 'flamingo', at=W('fifty percent')),
    corner([[0, 'worried']], lid=0.25),
    clock(19),
    cap('Williamson and Feyer, 2000', at=W('reactions')),
])

c, W, E = S_('S17')
CAR17 = [[c(-2.0), -300], [W('driven home'), 860]]
OL17 = [[a, x + 40] for a, x in CAR17]
scene('S17', [
    dict(t='x007_road', x=960, y=830, speed=300, wobble=[[W('driving like'), 0], [W('driving like', 1.0), 1]]),
    ollie(OL17, OLLIE_CAR_Y, 230, [[0, 'tired'], [W('driving like'), 'worried']], lid=0.3, motion=[[0, 'still']], entrance='none'),
    dict(t='x007_car', x=CAR17, y=716, s=1.2, roll=CAR17, color='tangerine', sfx=[[c(-0.8), 'move', 3]]),
    tx('Late Night, Then Driving Home', 960, 150, 60, 'paper', at=W('stayed up')),
    tx('No Drink Needed', 960, 300, 72, 'lemon', at=W('Without a single'), enter='stamp'),
    clock(19),
])

# =====================================================================================
# 4. Your Brain Naps Without You
# =====================================================================================
c, W, E = S_('S18')
scene('S18', [
    ollie(620, GROUND, 380, [[0, 'tired'], [W('all-nighter'), 'tired'], [W('something strange'), 'confused'], [W('fall asleep'), 'tired']], lid=[[0, 0.3], [W('twenty-four'), 0.4]]),
    dict(t='text', s='7 AM, Day Two', x=620, y=150, size=60, color='paper', at=c(-0.2)),
    tx('The All-Nighter', 620, 230, 50, 'lemon', at=W('all-nighter')),
    dict(t='bubble', x=1270, y=470, w=640, h=480, tail=-1, at=W('Parts of')),
    dict(t='x007_brain', x=1270, y=470, s=440, dots=1, off=[[W('fall asleep'), 0], [W('fall asleep', 1.0), 0.35]], at=W('Parts of', 0.3)),
    clock([[0, 19], [W('Seven'), 19], [W('twenty-four'), 24]], sfx=[[W('twenty-four'), 'tick', 4]]),
])

c, W, E = S_('S19')
RAT19 = [[W('rats', -0.6), 1500], [W('Eyes open', 0.6), 820]]
scene('S19', [
    card(2011, 'Rats Kept Awake', ['Single Brain Cells Recorded'], x=470, y=290, at=c(-0.2)),
    dict(t='x007_brain', x=1100, y=440, s=440, dots=1, off=[[0, 0.35], [W('switching off'), 0.35], [W('switching off', 1.0), 0.6]]),
    dict(t='x007_rat', x=RAT19, y=790, s=160, flip=True, walk=[[W('rats', -0.6), 1], [W('Eyes open', 0.6), 1], [W('Eyes open', 1.0), 0.15]], at=W('rats', -0.6)),
    dict(t='circle', x=560, y=820, r=16, fill='lemon', at=W('doing a task')),
    tx('Tiny Naps Inside', 1100, 150, 50, 'lemon', at=W('tiny naps')),
    corner('tired', lid=0.4),
    clock(24),
    cap('Vyazovskiy et al., 2011', at=W('scientists')),
])

c, W, E = S_('S20')
RA = W('miss', -0.6)
scene('S20', [
    dict(t='x007_brain', x=1100, y=440, s=440, dots=1, off=[[0, 0.6], [W('more often'), 0.8]]),
    dict(t='x007_rat', x=820, y=790, s=160, flip=True, walk=0.15, reach=[[RA, 0], [RA + 0.05, 1], [RA + 0.12, 0], [RA + 0.2, 1], [RA + 0.27, 0]]),
    dict(t='circle', x=560, y=820, r=16, fill='lemon'),
    tx('More Often', 1100, 150, 50, 'lemon', at=W('more often')),
    tx('Miss!', 600, 680, 60, 'flamingo', at=W('miss'), enter='stamp'),
    corner('tired', lid=0.4),
    clock(24),
])

c, W, E = S_('S21')
TESS21 = [[W('tired driver', -0.4), OFF_R], [W('seeing'), 1300]]
SW = W('tired driver', -0.6)
scene('S21', [
    card(2017, 'Los Angeles: 12 Patients', ['Electrodes Already in Place'], x=470, y=290, at=c(-0.2), until=SW),
    dict(t='x007_crowd', x=470, y=620, n=12, cols=6, gap=72, at=W('Twelve', -0.2), until=SW,
         dim=[[W('stayed up all night'), 0], [W('stayed up all night', 1.6), 12]]),
    dict(t='x007_brain', x=1100, y=440, s=440, dots=1, waves=[[W('more slowly'), 0], [W('more slowly', 1.2), 1]], until=SW),
    tx('Slower, Weaker Signals', 1100, 760, 50, 'lemon', at=W('more slowly'), until=SW),
    dict(t='x007_road', x=960, y=860, speed=0, at=SW),
    *[dict(t='rect', x=1300 + dx, y=930, w=40, h=120, rx=6, fill='paper', o=0.8, at=SW) for dx in (-120, -40, 40, 120)],
    dict(t='x007_car', x=[[SW, -300], [W('very act'), 380]], y=748, roll=[[SW, -300], [W('very act'), 380]], at=SW),
    dict(t='x007_cone', x=590, y=660, L=700, fill=[[W('seeing'), 0], [E(-0.2), 1]], at=W('seeing', -0.3)),
    ch('tess', TESS21, 870, 260, [[0, 'neutral'], [W('slows down'), 'shocked']], at=TESS21[0][0]),
    tx('Seeing Slows Down', 960, 150, 64, 'lemon', at=W('slows down')),
    corner('tired', lid=0.4),
    clock(24),
    cap('Nir et al., 2017 (UCLA)', at=W('team')),
])

c, W, E = S_('S22')
G0, G1 = W('simply gone'), W('simply gone', 2.4)
scene('S22', [
    ollie(960, GROUND, 400, [[0, 'tired'], [W('microsleep'), 'tired'], [W("don't notice"), 'neutral']], lid=[[0, 0.45], [G0, 0.0], [G1, 0.0], [G1 + 0.05, 0.45]], look=[0, 0]),
    tx('Microsleep', 960, 150, 80, 'lemon', at=W('microsleep')),
    dict(t='rect', x=960, y=540, w=2100, h=1300, rx=0, fill='deep', opacity=[[G0, 0], [G0 + 0.04, 0.88], [G1, 0.88], [G1 + 0.04, 0]], at=G0 - 0.01, enter='fade'),
    tx('A Few Seconds, Gone', 960, 420, 64, 'paper', at=W('lose a few')),
    clock(25),
    cap('Sleep Foundation', at=W('microsleep')),
])

c, W, E = S_('S23')
RUN = [[W('almost thirty'), 380], [W('almost thirty', 1.0), 1280], [W('almost thirty', 1.01), 380], [W('almost thirty', 2.0), 1280]]
scene('S23', [
    dict(t='x007_road', x=960, y=760, speed=0),
    dict(t='x007_car', x=[[0, 380], [W('almost thirty'), 380], [W('almost thirty', 1.6), 1300]], y=648, roll=[[0, 0], [W('almost thirty'), 0], [W('almost thirty', 1.6), 920]], color='cobalt'),
    dict(t='ruler', x=1020, y=920, w=900, label='About 28 m Every Second', size=44, at=W('almost thirty')),
    tx('100 km/h', 960, 160, 76, 'lemon', at=W('hundred kilometres')),
    badge(960, 250, at=W('almost thirty', 0.6), s='our calculation'),
    ollie(1730, GROUND, 250, 'worried', lid=0.45),
    clock(25),
])

c, W, E = S_('S24')
scene('S24', [
    card(2018, 'Video of 700+ Real Crashes', ['AAA Foundation, USA'], x=960, y=210, w=640, at=c(-1.6)),
    dict(t='x007_cars100', x=960, y=640, gap=66, hot=[[W('nine and a half'), 0], [W('nine and a half', 1.6), 9.5]], out=[[W('Official figures'), 0], [W('one to two', 0.2), 2]], at=W('seven hundred', -0.3)),
    tx('Drowsiness: 9.5%', 620, 900, 54, 'tangerine', at=W('nine and a half', 0.6)),
    tx('Official Figures: 1 to 2%', 1240, 900, 54, 'paper', at=W('Official figures', 0.3)),
    corner('tired', lid=0.45),
    clock(26),
    cap('AAA Foundation for Traffic Safety, 2018', at=W('road safety')),
])

c, W, E = S_('S25')
SL = W('In the lab', -0.6)
scene('S25', [
    dict(t='x007_wheel', x=960, y=640, r=330, a=[[0, -110], [W('mid-morning'), -40]], until=SL + 0.06),
    ollie([[0, 960], [SL, 960], [SL + 0.12, 420]], GROUND, 360, [[0, 'tired'], [W('feels better'), 'happy']],
          lid=[[0, 0.45], [W('feels better'), 0.15]], pose=[[0, None], [W('feels better'), 'armsUp'], [W("body clock"), None]]),
    tx('Mid-Morning', 960, 150, 60, 'paper', at=W('mid-morning'), until=SL),
    tx('Ollie Feels Better', 960, 230, 56, 'lemon', at=W('feels better'), until=SL),
    dict(t='x007_chart', x=[[SL, 2500], [SL + 0.12, 1220]], y=520, w=860, h=380, k=1, now=[[SL, 4], [W('next day'), 27]], at=SL),
    tx('Worst Before Dawn, Then Partly Better', 1000, 140, 46, 'paper', at=W('worst')),
    clock(27),
    cap('Sleep Foundation; Van Dongen and Dinges', at=W('In the lab')),
])

c, W, E = S_('S26')
scene('S26', [
    ollie(420, GROUND, 360, [[0, 'happy'], [W("You haven't"), 'worried']], lid=0.15),
    dict(t='x007_chart', x=1220, y=520, w=860, h=380, k=1, now=27, felt=[[W('second wind'), 0], [W('beaten tiredness', 0.6), 1]], dash=[[W('still piling'), 0], [W('still piling', 1.2), 1]]),
    tx('The Second Wind', 1220, 140, 60, 'lemon', at=W('second wind')),
    stamp('Not Recovered', 1220, 920, at=W("You haven't"), size=80),
    tx('The Clock Is Covering for It', 420, 300, 44, 'aqua', at=W('covering')),
    clock(28),
])

# =====================================================================================
# 5. The Alarm Without Brakes
# =====================================================================================
c, W, E = S_('S27')
scene('S27', [
    tx('Day Two, Afternoon', 960, 140, 64, 'paper', at=c(-0.2)),
    dict(t='x007_desk', x=760, y=700),
    dict(t='x007_laptop', x=700, y=700, s=320, spin=[[W('slow web'), 0], [W('slow web', 0.4), 1]]),
    ollie(1250, GROUND, 360, [[0, 'tired'], [W('annoying'), 'confused'], [W('personal attack'), 'angry']], lid=0.3,
          motion=[[0, 'idle'], [W('personal attack'), 'shake'], [W('personal attack', 1.2), 'idle']]),
    tx('A Personal Attack!', 1250, 420, 56, 'red', at=W('personal attack', 0.2), enter='stamp'),
    clock([[0, 28], [W('thirty hours'), 30]]),
])

c, W, E = S_('S28')
scene('S28', [
    dict(t='x007_brain', x=960, y=520, s=640, amy=[[W('amygdala'), 0], [W('amygdala', 0.8), 1]], ring=[[W('alarm'), 0], [W('alarm', 0.4), 1], [W('Normally'), 0.15]],
         front=[[W('front of your brain'), 0], [W('front of your brain', 0.8), 1]], link=[[W('under control'), 0], [W('under control', 0.6), 1]],
         sfx=[[W('alarm'), 'zap', 3]]),
    tx('Amygdala: Emotional Alarm', 600, 860, 50, 'flamingo', at=W('emotional alarm')),
    tx('Front: The Calm Manager', 1330, 170, 50, 'cobalt', at=W('calm manager')),
    corner('tired', lid=0.35),
    clock(30),
])

c, W, E = S_('S29')
scene('S29', [
    card(2007, '35 Hours Awake', ['Upsetting Pictures, Brain Scans'], x=960, y=200, w=600, at=c(-1.6)),
    dict(t='x007_brain', x=620, y=590, s=400, amy=1, front=1, link=1, bell=0.9, at=W('Compared', -0.4)),
    dict(t='x007_brain', x=1240, y=590, s=400, amy=1, front=1, bell=[[W('sixty percent'), 0.9], [W('sixty percent', 1.0), 1.5]], ring=[[W('sixty percent'), 0], [W('sixty percent', 0.5), 1]],
         link=[[W('weakened'), 1], [W('weakened', 1.2), 0.15]], at=W('awake for', -0.2)),
    tx('Slept', 620, 880, 50, 'aqua', at=W('people who had slept')),
    tx('No Sleep: Alarm 60% Stronger', 1240, 880, 50, 'flamingo', at=W('sixty percent', 0.4)),
    tx('Weaker Link', 1450, 360, 44, 'paper', at=W('weakened', 0.4)),
    corner('tired', lid=0.35),
    clock(30),
    cap('Yoo et al., 2007', at=W('researchers')),
])

c, W, E = S_('S30')
TESS30 = walk('S30', 1360, arrive=W('manager', -0.8), frm='R')
scene('S30', [
    dict(t='x007_brain', x=620, y=590, s=400, amy=1, front=0.4, bell=1.5, ring=[[0, 1]], link=0.15),
    tx('Alarm Louder', 620, 880, 50, 'flamingo', at=c(0)),
    ch('tess', TESS30, 860, 300, [[0, 'tired'], [W('stopped picking'), 'asleep']], at=TESS30[0][0],
       rot=[[W('stopped picking'), 0], [W('stopped picking', 0.8), -12]]),
    dict(t='x007_desk', x=1360, y=720, ring=[[W('the phone', -0.6), 0], [W('the phone', -0.3), 1]]),
    name_tag('The Calm Manager', 1360, 960, at=W('manager')),
    corner('tired', lid=0.35),
    clock(30),
])

c, W, E = S_('S31')
SAL = [[W('And not', -0.5), 1260], [W('salad', 0.1), 2200]]
scene('S31', [
    ollie(860, GROUND, 380, [[0, 'tired'], [W('hungry'), 'excited'], [W('salad'), 'confused']], lid=0.3),
    dict(t='x007_food', kind='crisps', x=600, y=430, s=130, motion='float', at=W('hungry')),
    dict(t='x007_food', kind='cake', x=1110, y=380, s=130, motion='float', at=W('Very hungry')),
    dict(t='x007_food', kind='donut', x=560, y=640, s=110, motion='float', at=W('Very hungry', 0.4)),
    dict(t='x007_food', kind='salad', x=SAL, y=620, s=130, at=W('hungry', 0.2)),
    tx('Not for Salad', 860, 150, 64, 'lemon', at=W('salad')),
    clock(31),
])

c, W, E = S_('S32')
scene('S32', [
    card(2004, '12 Young Men', ['4 Hours a Night, 2 Nights'], x=960, y=210, w=560, at=W('In one study', -0.3)),
    tx('Two Hunger Hormones', 960, 150, 60, 'paper', at=c(-0.4), until=W('In one study', -0.6)),
    ch('kiki', walk('S32', 420, arrive=W('two hormones'), frm='L'), GROUND, 340, [[0, 'happy'], [W('Not even'), 'neutral']], at=c(-1.8)),
    dict(t='sign', x=660, y=GROUND, s="Leptin:\nI'm Full", color='aqua', w=280, h=130, pole=200, size=36, at=W('Leptin', 0.3)),
    ch('bo', walk('S32', 1500, arrive=W('Ghrelin'), frm='R'), GROUND, 340, [[0, 'happy'], [W('feed me'), 'excited']], at=W('Ghrelin', -1.5)),
    dict(t='sign', x=1260, y=GROUND, s='Ghrelin:\nFeed Me', color='flamingo', w=280, h=130, pole=200, size=36, at=W('Ghrelin', 0.3)),
    corner('tired', lid=0.35),
    clock(31),
    cap('Spiegel et al., 2004', at=W('In one study')),
])

c, W, E = S_('S33')
scene('S33', [
    ch('kiki', 420, GROUND, [[W('eighteen'), 340], [W('eighteen', 1.0), 280]], [[0, 'neutral'], [W('eighteen'), 'sad']]),
    dict(t='sign', x=660, y=GROUND, s="Leptin:\nI'm Full", color='aqua', w=280, h=130, pole=200, size=36),
    tx('-18%', 420, 420, 72, 'aqua', at=W('eighteen', 0.4)),
    ch('bo', 1500, GROUND, [[W('twenty-eight'), 340], [W('twenty-eight', 1.0), 435]], [[0, 'excited'], [W('twenty-eight'), 'happy'], [W('voted'), 'excited']]),
    dict(t='sign', x=1260, y=GROUND, s='Ghrelin:\nFeed Me', color='flamingo', w=280, h=130, pole=200, size=36),
    tx('+28%', 1500, 330, 72, 'flamingo', at=W('twenty-eight', 0.4)),
    tx('Hunger +24%', 960, 200, 60, 'lemon', at=W('a quarter')),
    dict(t='x007_food', kind='cake', x=830, y=420, s=100, motion='float', at=W('sweets')),
    dict(t='x007_food', kind='crisps', x=960, y=400, s=100, motion='float', at=W('salty')),
    dict(t='x007_food', kind='donut', x=1090, y=420, s=90, motion='float', at=W('starchy')),
    dict(t='x007_ballot', x=960, y=700, at=W('bag of crisps'), k=[[W('voted'), 0], [W('voted', 1.0), 1]], s='Crisps', sfx=[[W('voted', 0.9), 'impact', 3]]),
    corner('tired', lid=0.35),
    clock(31),
    cap('Spiegel et al., 2004', at=W('dropped')),
])

c, W, E = S_('S34')
scene('S34', [
    tx("Something Ollie Can't Feel", 960, 140, 64, 'paper', at=c(-0.2)),
    ch('kiki', walk('S34', 420, leave=c(-2.0), to='L'), GROUND, 280, 'sad'),
    ch('bo', walk('S34', 1500, leave=c(-2.0), to='R'), GROUND, 435, 'excited'),
    card(2018, 'US National Institutes of Health', ['20 People, 1 Sleepless Night'], x=480, y=420, w=600, whoSize=40, at=W('In 2018')),
    dict(t='x007_brain', x=1200, y=520, s=520, at=W("Ollie's brain", -0.3)),
    corner('tired', lid=0.35),
    clock(32),
    cap('Shokri-Kojori et al., 2018', at=W('In 2018')),
])

c, W, E = S_('S35')
scene('S35', [
    tx("Something Ollie Can't Feel", 960, 140, 64, 'paper'),
    dict(t='x007_brain', x=1200, y=520, s=520, hippo=[[W('important for memory', -0.4), 0], [W('important for memory', 0.6), 0.8]],
         amyloid=[[W('beta-amyloid'), 0], [W('five percent', 0.8), 1]]),
    tx('Beta-Amyloid: About +5%', 480, 420, 56, 'grape', at=W('five percent')),
    tx('Near a Memory Area', 480, 510, 44, 'paper', at=W('important for memory')),
    corner('tired', lid=0.35),
    clock(33),
    cap('Shokri-Kojori et al., 2018', at=W('beta-amyloid')),
])

c, W, E = S_('S36')
scene('S36', [
    dict(t='x007_brain', x=1200, y=520, s=520, hippo=0.8, amyloid=1, opacity=[[0, 1], [W('So does'), 0.6]]),
    tx("Clumps in Alzheimer's Disease", 960, 140, 58, 'grape', at=c(-1.4), until=W('So does', -0.5)),
    tx("One All-Nighter Gives You Alzheimer's?", 960, 140, 58, 'paper', at=W('So does')),
    stamp('Myth', 1200, 860, at=W("That's a myth"), size=110),
    ch('stella', walk('S36', 420, arrive=W('So does', 0.4), frm='L'), GROUND, 340, [[0, 'thinking'], [W('No.'), 'worried'], [W('small study'), 'neutral']],
       pose=[[0, None], [W('small study'), 'point'], [W('both ways', 0.6), None]], at=W('Beta-amyloid')),
    dict(t='chips', x=700, y=440, items=['Small Study', 'Cause Not Clear', 'May Run Both Ways'], vertical=True, gap=110, size=40,
         on=[[W('small study'), 0], [W('small study', 0.4), 1], [W('cause'), 1], [W('cause', 0.4), 2], [W('both ways', -0.6), 2], [W('both ways', -0.2), 3]]),
    corner('tired', lid=0.35),
    clock(33),
])

c, W, E = S_('S37')
scene('S37', [
    tx('How Does Sleep Clean the Brain?', 960, 150, 60, 'paper', at=c(-1.6), until=W('In 2013', -0.6)),
    card(2013, 'Mice', ['During Sleep'], x=620, y=210, w=460, at=W('In 2013', -0.3)),
    dict(t='x007_cells', x=620, y=600, w=560, h=330, gap=[[W('opened up'), 0], [W('sixty percent', 0.6), 1]], flow=[[W('flushed'), 0], [W('flushed', 0.6), 1.6]], at=W('famous study')),
    dict(t='x007_mouse', x=980, y=230, s=110, at=W('in mice')),
    tx('Gaps +60%', 620, 830, 48, 'lemon', at=W('sixty percent', 0.4)),
    tx('Waste Out 2x Faster', 620, 900, 48, 'aqua', at=W('twice as fast')),
    ch('stella', walk('S37', 240, arrive=W('arguing'), frm='L'), GROUND, 300, [[0, 'neutral'], [W('flushed'), 'happy']], at=c(-1.4)),
    corner('tired', lid=0.35),
    clock(34),
    cap('Xie et al., 2013', at=W('In 2013')),
])

c, W, E = S_('S38')
TESS38 = walk('S38', 1650, arrive=W('fought over', -0.6), frm='R')
scene('S38', [
    card(2013, 'Mice', ['During Sleep'], x=620, y=210, w=460),
    dict(t='x007_cells', x=620, y=600, w=560, h=330, gap=1, flow=1.6),
    tx('Gaps +60%', 620, 830, 48, 'lemon'),
    tx('Waste Out 2x Faster', 620, 900, 48, 'aqua'),
    dict(t='text', s='VS', x=960, y=600, size=80, color='paper', at=W('in 2024'), enter='stamp'),
    card(2024, 'Mice, Another Method', ['During Sleep'], x=1200, y=210, w=400, whoSize=34, at=W('in 2024')),
    dict(t='x007_cells', x=1300, y=600, w=560, h=330, gap=0.25, flow=[[W('opposite'), 0], [W('more slowly'), 0.6]], at=W('measured')),
    tx('Clearing 30% Slower', 1300, 830, 48, 'flamingo', at=W('thirty percent')),
    ch('stella', 240, GROUND, 300, [[0, 'happy'], [W('the opposite'), 'confused']]),
    ch('tess', TESS38, GROUND, 300, [[0, 'confused']], at=TESS38[0][0]),
    tx('?', 960, 860, 120, 'lemon', at=W('fought over')),
    clock(34),
    cap('Miao et al., 2024', at=W('in 2024')),
])

c, W, E = S_('S39')
scene('S39', [
    ollie(walk('S39', 960, arrive=W('remember', 0.6), frm=CX), GROUND, [[0, CH], [W('remember', 0.6), 360]], [[0, 'tired'], [W('one night'), 'worried']], lid=0.35),
    clock(35, x=[[0, 1650], [W('remember'), 1650], [W('missed', -0.2), 960]], y=[[0, 170], [W('remember'), 170], [W('missed', -0.2), 380]],
          scale=[[W('remember'), 1], [W('missed', -0.2), 1.35]]),
    name_tag('Nights Missed: 1', 960, 560, at=W('one night')),
])

# =====================================================================================
# 6. The Walls Start Breathing
# =====================================================================================
c, W, E = S_('S40')
scene('S40', [
    tx('Night Two', 960, 140, 70, 'paper', at=c(-0.2)),
    dict(t='x007_hourglass', x=440, y=540, s=280, sand=0.97, flow=1, at=W('pressure is huge', -0.2)),
    tx('Pressure: Huge', 440, 830, 46, 'lemon', at=W('pressure is huge')),
    dict(t='x007_wheel', x=1440, y=650, r=210, a=[[W('body clock', -0.6), 120], [W('lowest point'), 180]], at=W('body clock', -0.6), enter='fade'),
    tx('Body Clock: Lowest', 1440, 830, 46, 'aqua', at=W('lowest point')),
    ollie(940, GROUND, 360, [[0, 'tired'], [W('much harder'), 'tired']], lid=[[0, 0.4], [W('much harder'), 0.6]]),
    clock([[0, 35], [W('forty hours'), 40]], sfx=[[W('forty hours'), 'tick', 3]]),
], bg='space')

c, W, E = S_('S41')
scene('S41', [
    card(2018, '21 Studies, 760 People', ['A Review of Sleep Loss'], x=760, y=520, w=640, at=c(-0.2)),
    dict(t='x007_hours', x=860, y=230, w=1120, marker=0, at=W('pattern', -0.8)),
    tx('A Pattern, Again and Again', 760, 800, 50, 'lemon', at=W('pattern')),
    corner('tired', lid=0.6),
    clock(40),
    cap('Waters et al., 2018', at=W('reviewed')),
], bg='space')

c, W, E = S_('S42')
scene('S42', [
    dict(t='x007_hours', x=860, y=230, w=1120, marker=[[0, 0], [W('Within one'), 24], [W('two days'), 48]], b0=24, b1=[[W('Within one'), 24], [W('two days'), 48]]),
    *[dict(t='circle', x=x, y=y, r=r, fill='none', stroke='paper', w=4, o=0.6, motion='float', at=W('seem to move', -0.2)) for x, y, r in ((380, 520, 50), (1560, 470, 40), (300, 760, 30))],
    dict(t='rect', x=1610, y=760, w=90, h=90, rx=10, fill='none', stroke='paper', sw=4, o=0.6, motion='float', at=W('seem to move')),
    ollie(960, GROUND, 360, [[0, 'tired'], [W('seem to move'), 'confused'], [W('anxious'), 'worried'], [W('outside'), 'confused']], lid=0.55),
    ch('ollie', [[W('outside', -0.6), 960], [1, 1060]], [[W('outside', -0.6), GROUND], [1, GROUND - 40]], 360, 'neutral', lid=0.55,
       opacity=[[W('outside', -0.6), 0], [W('outside', 0.4), 0.3]], at=W('outside', -0.6), entrance='none', motion=[[0, 'float']]),
    dict(t='chips', x=960, y=400, items=['Shapes Move', 'Time Confusing', 'Anxious'], gap=420, size=40,
         on=[[W('Shapes'), 0], [W('Shapes', 0.4), 1], [W('Time gets'), 1], [W('Time gets', 0.4), 2], [W('anxious'), 2], [W('anxious', 0.4), 3]]),
    clock([[0, 40], [W('two days'), 48]]),
    cap('Waters et al., 2018', at=W('Within')),
], bg='space')

c, W, E = S_('S43')
scene('S43', [
    dict(t='x007_hours', x=860, y=230, w=1120, marker=[[0, 48], [W('four days'), 72]], b0=[[0, 24], [W('Between'), 48]], b1=[[0, 48], [W('four days'), 96]]),
    ollie(960, GROUND, 360, [[0, 'confused'], [W('hallucinations'), 'shocked'], [W('delusions'), 'worried'], [W('sight'), 'scared']], lid=0.55),
    dict(t='chips', x=520, y=420, items=['Hallucinations', 'Muddled Thinking', 'Delusions'], vertical=True, gap=110, size=40,
         on=[[W('full hallucinations'), 0], [W('full hallucinations', 0.4), 1], [W('muddled'), 1], [W('muddled', 0.4), 2], [W('delusions'), 2], [W('delusions', 0.4), 3]]),
    dict(t='x007_sense', kind='eye', x=1360, y=430, s=130, lit=[[W('sight'), 0], [W('sight', 0.2), 1]], at=W('By the third', -0.2)),
    dict(t='x007_sense', kind='ear', x=1530, y=560, s=130, lit=[[W('sound'), 0], [W('sound', 0.2), 1]], at=W('By the third')),
    dict(t='x007_sense', kind='hand', x=1360, y=690, s=130, lit=[[W('touch'), 0], [W('touch', 0.2), 1]], at=W('By the third', 0.2)),
    clock([[0, 48], [W('After about three'), 72]]),
    cap('Waters et al., 2018', at=W('Between')),
], bg='space')

c, W, E = S_('S44')
scene('S44', [
    dict(t='x007_hours', x=860, y=230, w=1120, marker=[[0, 72], [1, 76]], b0=48, b1=96),
    dict(t='x007_breathe', x=960, y=540, k=[[W('breathing', -0.6), 0], [W('breathing', 1.0), 1]]),
    ollie(960, GROUND, 360, [[0, 'worried'], [W('hat'), 'confused'], [W('call his name'), 'scared'], [W('psychosis'), 'tired']], lid=0.5,
          pose=[[0, None], [W('hat', 0.3), 'armsUp'], [W("isn't there"), None]],
          wear=[dict(t='x007_hat', at='head', dy=-38, scale=1.15, flicker=[[W('hat', -0.4), 0], [W('hat'), 1], [W('Might hear'), 1], [W('Might hear', 0.6), 0]])]),
    dict(t='bubble', x=1500, y=470, w=300, h=150, tail=-1, at=W('call his name')),
    tx('Ollie?', 1500, 470, 52, 'paper', at=W('call his name', 0.2)),
    tx('A Slide Toward Something Like Psychosis', 960, 990, 46, 'lemon', at=W('gradual slide')),
    clock(76),
], bg='space')

# =====================================================================================
# 7. The Boy Who Stayed Awake
# =====================================================================================
c, W, E = S_('S45')
scene('S45', [
    ch('reggie', walk('S45', 700, arrive=c(0.4), frm='L'), GROUND, 380, [[0, 'happy'], [W('break the record'), 'excited'], [W('science fair'), 'proud']], hat=False),
    name_tag('Randy Gardner, 1963', 700, 960, at=W('Randy Gardner')),
    dict(t='x007_map', x=1380, y=520, s=0.95, pin=[[W('San Diego'), 0], [W('San Diego', 0.6), 1]], at=W('family'), until=W('as a project')),
    dict(t='x007_board', x=1380, y=560, at=W('science fair', -0.6)),
    tx('Science Fair Project', 1380, 860, 48, 'lemon', at=W('science fair')),
    cap('NPR; Ross, 1965', at=W('His name')),
])

c, W, E = S_('S46')
BO46 = walk('S46', 380, arrive=W('Bruce'), frm='L')
TS46 = walk('S46', 1540, arrive=W('Joe Marciano'), frm='R')
scene('S46', [
    ch('reggie', 960, GROUND, 380, [[0, 'happy'], [W('keeping him awake'), 'tired']], hat=False, lid=[[0, 0], [W('keeping'), 0.2]]),
    dict(name_tag('Randy Gardner', 960, 960), until=W('Bruce')),
    ch('bo', BO46, GROUND, 320, [[0, 'happy'], [W('timing'), 'thinking']], pose=[[0, None], [W('timing'), 'point'], [W('keeping'), None]], at=BO46[0][0]),
    name_tag('Bruce McAllister', 380, 960, at=W('Bruce', 0.3)),
    ch('tess', TS46, GROUND, 300, [[0, 'happy'], [W('reporters'), 'excited']], at=TS46[0][0]),
    name_tag('Joe Marciano', 1540, 960, at=W('Joe Marciano', 0.3)),
    dict(t='x007_news', x=620, y=330, s='Boy Stays Awake', tilt=-6, seed=1, at=W('reporters'), sfx=[[W('reporters'), 'appear', 3]]),
    dict(t='x007_news', x=1300, y=300, s='Day 4 and Counting', tilt=5, seed=2, at=W('picked up')),
    cap('NPR', at=W('Two friends')),
])

c, W, E = S_('S47')
ST47 = walk('S47', 1680, arrive=W('William Dement', 0.6), frm='R')
KK47 = walk('S47', 320, arrive=W('John Ross'), frm='L')
scene('S47', [
    dict(t='x007_map', x=1240, y=500, s=0.9, stanford=[[W('Stanford'), 0], [W('Stanford', 0.6), 1]], k=[[W('drove down'), 0], [W('San Diego to watch'), 1]], at=W('Stanford', -0.4), until=W('A Navy', -0.1)),
    ch('reggie', 760, GROUND, 380, [[0, 'tired'], [W('checked'), 'neutral']], hat=False, lid=0.25),
    ch('bo', walk('S47', 380, leave=c(-2.0), to='L'), GROUND, 320, 'happy'),
    ch('tess', walk('S47', 1540, leave=c(-2.0), to='R'), GROUND, 300, 'excited'),
    ch('stella', ST47, GROUND, 320, [[0, 'excited'], [W('curious'), 'amazed']], at=ST47[0][0]),
    name_tag('William Dement', 1680, 960, at=W('William Dement', 0.8)),
    ch('kiki', KK47, GROUND, 310, [[0, 'neutral'], [W("Randy's health"), 'thinking']], at=KK47[0][0]),
    dict(t='circle', x=320, y=470, r=46, fill='paper', at=W('John Ross', 0.2)),
    dict(t='rect', x=320, y=470, w=56, h=16, rx=4, fill='red', at=W('John Ross', 0.2)),
    dict(t='rect', x=320, y=470, w=16, h=56, rx=4, fill='red', at=W('John Ross', 0.2)),
    name_tag('John Ross, Navy Doctor', 320, 960, at=W('John Ross', 0.3)),
    cap('NPR; Ross, 1965', at=W('Stanford')),
])

c, W, E = S_('S48')
scene('S48', [
    dict(t='flip', x=1380, y=300, s=260, head='Day', pages=[[0, 'Day 3'], [W('As the days'), 'Day 5'], [W('paranoia'), 'Day 7'], [W('hallucinations'), 'Day 9']], color='flamingo', at=c(-0.2)),
    ch('reggie', 820, GROUND, 380, [[0, 'sad'], [W('trouble remembering'), 'confused'], [W('mood swings'), 'angry'], [W('concentrating'), 'confused'], [W('paranoia'), 'scared'], [W('hallucinations'), 'shocked']],
       hat=False, lid=[[0, 0.25], [W('As the days'), 0.4]]),
    ch('stella', walk('S48', 1680, leave=c(-2.0), to='R'), GROUND, 320, 'amazed'),
    ch('kiki', 320, GROUND, 310, [[0, 'thinking'], [W('Ross noted'), 'worried']], pose=[[0, None], [W('Ross noted'), 'point'], [W('paranoia'), None]]),
    name_tag('John Ross', 320, 960),
    dict(t='chips', x=1380, y=560, items=['Mood Swings', 'Trouble Concentrating', 'Paranoia', 'Hallucinations'], vertical=True, gap=95, size=38,
         on=[[W('mood swings'), 0], [W('mood swings', 0.3), 1], [W('concentrating'), 1], [W('concentrating', 0.3), 2], [W('paranoia'), 2], [W('paranoia', 0.3), 3], [W('hallucinations'), 3], [W('hallucinations', 0.3), 4]]),
    tx('Felt Sick, Hard to Remember', 820, 160, 52, 'paper', at=W('felt sick')),
    cap('Ross, 1965; Gulevich et al., 1966', at=W('Ross noted')),
])

c, W, E = S_('S49')
BALL = [[W('basketball', -0.4), 0], [W('basketball', 1.0), 1]]
scene('S49', [
    ch('reggie', 960, GROUND, 380, [[0, 'tired'], [W('seemed fine'), 'happy'], [W('basketball'), 'excited']], hat=False, lid=0.4,
       pose=[[0, None], [W('basketball', -0.6), 'armsUp'], [W('pinball'), None]]),
    tx('Physically Fine', 960, 160, 64, 'aqua', at=W('seemed fine')),
    dict(t='x007_hoop', x=1520, y=700, k=BALL, miss=True, at=W('Dement', -0.3), sfx=[[W('basketball', 0.9), 'impact', 3]]),
    ch('stella', walk('S49', 560, arrive=W('Dement', 0.4), frm='L'), GROUND, 320, [[0, 'happy'], [W('pinball'), 'excited']], at=W('Dement', -0.8)),
    dict(name_tag('William Dement', 560, 960, at=W('Dement', 0.5))),
    dict(t='x007_pinball', x=250, y=860, at=W('pinball', -0.3)),
    cap('Ross, 1965', at=W('Dement')),
])

c, W, E = S_('S50')
NUM50 = [('100', 'One hundred'), ('93', 'ninety-three'), ('86', 'eighty-six'), ('79', 'seventy-nine'), ('72', 'seventy-two'), ('65', 'sixty-five')]
scene('S50', [
    dict(t='flip', x=430, y=470, s=300, head='1964', pages=[[0, 'Day 11']], color='flamingo', at=c(-0.2)),
    ch('reggie', 1100, GROUND, 380, [[0, 'tired'], [W('counting test'), 'thinking'], [W('Stop.'), 'confused']], hat=False, lid=0.45),
    tx('The Counting Test', 960, 140, 64, 'paper', at=W('counting test')),
    *[tx(n, x, 330, 84, 'lemon' if i else 'paper', at=W(ph)) for i, ((n, ph), x) in enumerate(zip(NUM50, NX))],
    dict(t='x007_cursor', x=1690, y=330, at=W('Stop.')),
    stamp('Stop', 1100, 520, at=W('Stop.'), size=100),
])

c, W, E = S_('S51')
LIE = W('went to sleep', -0.4)
scene('S51', [
    dict(t='flip', x=380, y=360, s=260, head='1964', pages=[[0, 'Jan 8']], color='flamingo', at=c(-0.2)),
    counter(0, 264, 960, 170, suffix=' Hours', size=96, at=W('two hundred'), secs=2.2),
    dict(t='x007_pillow', x=760, y=820, s=300, at=W('went to sleep', -1.2)),
    ch('reggie', [[0, 1100], [LIE, 1100], [LIE + 0.08, 1140]], [[0, GROUND], [LIE, GROUND], [LIE + 0.08, 860]], 380, [[0, 'tired'], [W('went to sleep'), 'asleep']],
       hat=False, lid=[[0, 0.45]], rot=[[LIE, 0], [LIE + 0.08, -86]], motion=[[0, 'idle'], [LIE, 'still']], entrance='none'),
    dict(t='x007_zzz', x=720, y=700, on=[[W('went to sleep'), 0], [W('went to sleep', 1.0), 1]], at=W('went to sleep')),
    dict(t='digital', x=1440, y=420, v=[[W('fourteen'), 0], [W('forty-six', 0.8), 886]], fmt='hm', w=420, label='Slept For', at=W('fourteen', -0.3)),
    tx('No Major Lasting Differences Found', 960, 980, 46, 'aqua', at=W('no major')),
    cap('Gulevich et al., 1966', at=W('Tests in the weeks')),
])

c, W, E = S_('S52')
scene('S52', [
    dict(t='x007_trophy', x=760, y=600, s=320, at=c(-0.2)),
    ch('reggie', walk('S52', 380, arrive=c(0.6), frm='L'), GROUND, 360, [[0, 'proud'], [W('stopped accepting'), 'neutral']], hat=False,
       pose=[[0, 'armsUp'], [c(2.0), None]], at=c(-1.6)),
    tx('Record Holder', 760, 820, 48, 'lemon', at=c(0.2)),
    tx('Same Year: Longer Claims', 1340, 330, 50, 'paper', at=W('Others claimed')),
    dict(t='sign', x=1100, y=GROUND, s='Closed', color='red', w=260, h=100, pole=180, size=44, at=W('stopped accepting')),
    tx('Late 1990s: No More Attempts', 1340, 450, 50, 'flamingo', at=W('late 1990s')),
    tx('Because of the Risk to Health', 1340, 530, 40, 'paper', at=W('risk to health')),
    cap('NPR; Guinness World Records', at=W('Guinness')),
])

c, W, E = S_('S53')
scene('S53', [
    ch('reggie', 1150, 860, 300, [[0, 'tired'], [W('Nobody can say'), 'thinking'], [W('karmic'), 'happy'], [W('So Randy survived'), 'tired']], hat=True, lid=0.3,
       entrance='peek', at=W('Decades', -0.2)),
    dict(t='x007_bed', x=960, y=860, q=[[W('kept going', -0.8), 0], [W('kept going', 0.2), 1]], at=c(-0.2)),
    tx('Decades Later: Insomnia', 960, 150, 60, 'paper', at=W('insomnia')),
    tx('Cause Unknown', 420, 600, 48, 'aqua', at=W('Nobody can say')),
    tx('"Karmic Payback"', 1500, 420, 52, 'lemon', at=W('karmic')),
    tx('What If He Had Kept Going?', 960, 990, 54, 'flamingo', at=W('What if')),
    cap('NPR', at=W('Decades')),
])

# =====================================================================================
# 8. Can No Sleep Kill You?
# =====================================================================================
c, W, E = S_('S54')
SP = W('disc turned')
scene('S54', [
    tx("We Can't Test This on People", 960, 140, 64, 'paper', at=c(-0.2)),
    card('1980s', 'Chicago: Rats', ['Kept Awake for Weeks'], x=470, y=420, w=500, at=W('In the 1980s')),
    dict(t='x007_disc', x=1260, y=660, r=260, spin=[[SP, 0], [SP + 0.12, 140]], at=W('small disc')),
    dict(t='x007_rat', x=[[0, 1260], [SP, 1260], [SP + 0.12, 1180]], y=610, s=150, walk=[[SP, 0], [SP + 0.02, 1], [SP + 0.14, 1], [SP + 0.16, 0.2]], at=W('kept rats')),
    tx('Turn, or Get Wet', 1260, 900, 46, 'aqua', at=W('walk or get wet')),
    corner([[0, 'worried']], lid=0.3, at=c(-1.6)),
    cap('Rechtschaffen and Bergmann, 2002', at=W('In the 1980s')),
])

c, W, E = S_('S55')
scene('S55', [
    dict(t='x007_disc', x=1260, y=660, r=260, spin=[[0, 140], [1, 180]]),
    dict(t='x007_rat', x=1180, y=610, s=150, walk=0.2, dim=[[0, 0], [W('temperature'), 0.15]]),
    dict(t='bar', x=200, y=260, w=480, h=36, label='Food Eaten', f=[[W('ate more'), 0.45], [W('ate more', 1.0), 0.8]], val=[[W('ate more', 0.6), 'More']], color='aqua', at=W('ate more', -0.3)),
    dict(t='bar', x=200, y=400, w=480, h=36, label='Body Weight', f=[[W('lost weight'), 0.7], [W('lost weight', 1.0), 0.42]], val=[[W('lost weight', 0.6), 'Less']], color='flamingo', at=W('but still', -0.2)),
    icon('flame', 440, 590, [[W('twice'), 90], [W('twice', 0.8), 170]], at=W('burned energy')),
    tx('Energy Burned: 2x', 440, 720, 44, 'tangerine', at=W('twice')),
    dict(t='x007_thermo', x=760, y=900, h=260, v=[[W('temperature dropped'), 0.45], [W('temperature dropped', 0.8), 0.25], [W('very hot'), 0.25], [W('fifty degrees'), 0.95]], label='', at=W('temperature', -0.4)),
    tx('Over 50 °C', 860, 520, 44, 'red', at=W('fifty degrees')),
    corner('worried', lid=0.3),
    cap('Rechtschaffen and Bergmann, 2002', at=W('ate more')),
])

c, W, E = S_('S56')
ST56 = walk('S56', 380, arrive=W('creepiest', 0.4), frm='L')
scene('S56', [
    dict(t='x007_disc', x=1260, y=660, r=260, spin=180),
    dict(t='x007_rat', x=1180, y=610, s=150, walk=[[0, 0.2], [W('they died'), 0]], dim=[[0, 0.15], [W('they died'), 0.15], [W('close to it'), 1]]),
    dict(t='x007_days', x=480, y=380, cell=56, a=14, b=[[W('two to three'), 14], [W('three weeks', 0.6), 21]], at=W('Within', -0.4)),
    tx('About 2 to 3 Weeks', 480, 600, 44, 'paper', at=W('three weeks')),
    ch('stella', ST56, GROUND, 320, [[0, 'thinking'], [W('never found'), 'confused']], at=ST56[0][0]),
    dict(t='x007_glass', x=540, y=760, s=130, at=W('never found', -0.2)),
    tx('Cause of Death: ?', 1260, 300, 56, 'lemon', at=W('clear cause')),
    tx('Kept Warm', 1100, 940, 40, 'paper', at=W('Keeping the rats')), strike_x(1100, 940, 50, W("didn't save")),
    tx('Antibiotics', 1420, 940, 40, 'paper', at=W('antibiotics')), strike_x(1420, 940, 50, W('antibiotics', 0.6)),
    corner('worried', lid=0.3),
    cap('Rechtschaffen and Bergmann, 2002', at=W('Within')),
])

c, W, E = S_('S57')
scene('S57', [
    card(2020, 'Harvard: Fruit Flies', ['Kept Awake'], x=430, y=290, w=480, at=c(-1.6)),
    corner('thinking', lid=0.3),
    dict(t='x007_fly', x=430, y=640, s=170, at=W('fruit flies')),
    dict(t='x007_survival', x=1200, y=520, w=800, h=360, kT=[[W('started dying'), 0], [W('day twenty', 0.6), 0.5]], kN=[[W('Normal flies'), 0], [W('twice as long'), 1]], at=W('Flies kept awake', -0.3)),
    tx('No Sleep', 900, 800, 40, 'tangerine', at=W('day twenty')),
    tx('Normal', 1450, 800, 40, 'aqua', at=W('twice as long')),
    cap('Vaccaro et al., 2020', at=W('Harvard')),
])

c, W, E = S_('S58')
SAVE = W('antioxidants')
scene('S58', [
    dict(t='x007_survival', x=1200, y=520, w=800, h=360, kT=0.5, kN=1, save=[[SAVE, 0], [SAVE + 0.08, 1]]),
    dict(t='x007_fly', x=[[0, 430], [W('It was in the gut', -0.4), 380]], y=[[0, 640], [W('It was in the gut', -0.4), 520]], s=[[0, 170], [W('It was in the gut', -0.4), 300]],
         sparks=[[W('in the gut'), 0], [W('intestines'), 1], [SAVE, 1], [SAVE + 0.06, 0.1]]),
    tx('Gut', 380, 800, 52, 'lemon', at=W('in the gut')),
    tx('Antioxidants', 1200, 140, 56, 'aqua', at=SAVE),
    dict(t='x007_mouse', x=380, y=900, s=130, sparks=[[W('Mice'), 0], [W('build-up'), 1]], at=W('Mice', -0.3)),
    tx('Mice Too', 600, 900, 44, 'paper', at=W('build-up')),
    corner('thinking', lid=0.3),
    cap('Vaccaro et al., 2020', at=W('gut')),
])

c, W, E = S_('S59')
BO59 = walk('S59', 640, arrive=c(0.6), frm='L')
TS59 = walk('S59', 1300, arrive=c(1.4), frm='R')
scene('S59', [
    ch('bo', BO59, GROUND, 330, [[0, 'excited'], [W('this was in flies'), 'confused']], at=BO59[0][0],
       wear=[dict(t='x007_basket', at='body', dx=110, dy=20, scale=0.7)]),
    ch('tess', TS59, GROUND, 320, [[0, 'neutral'], [W('Nobody'), 'thinking']], pose=[[0, None], [c(1.6), 'point'], [W('Nobody', 0.8), None]], at=TS59[0][0]),
    dict(t='sign', x=1560, y=GROUND, s='Stop', color='red', w=200, h=110, pole=200, size=48, at=c(1.6)),
    tx('Flies and Mice Only', 960, 200, 64, 'lemon', at=W('flies and mice')),
    tx('Not Shown in Humans', 960, 300, 50, 'paper', at=W('Nobody has shown')),
])

c, W, E = S_('S60')
scene('S60', [
    tx('Fatal Familial Insomnia', 960, 140, 70, 'lemon', at=W('fatal familial')),
    dict(t='x007_brain', x=1180, y=480, s=540, thal=[[W('thalamus'), 0], [W('thalamus', 0.8), 1]], at=c(-1.6)),
    corner('worried', lid=0.3, at=c(-1.4)),
    tx('Thalamus', 1180, 780, 48, 'tangerine', at=W('thalamus', 0.3)),
    tx('Rare, Inherited', 460, 380, 50, 'paper', at=W('rare inherited')),
    tx('Usually Starts Around 40', 460, 470, 46, 'paper', at=W('age forty')),
    dict(t='x007_moons', x=960, y=900, n=5, gap=200, on=[[W('First it gets'), 0], [W('hard to sleep'), 1], [W('Then harder'), 2], [W('Then harder', 0.6), 3], [W('the person'), 4], [W('at all'), 5]]),
    cap('MSD Manual; Cortelli', at=W('fatal')),
])

c, W, E = S_('S61')
scene('S61', [
    tx('Fatal Familial Insomnia', 960, 140, 70, 'lemon'),
    dict(t='x007_brain', x=1180, y=480, s=540, thal=1, front=[[W('many ways'), 0], [W('many ways', 0.6), 0.8]], hippo=[[W('many ways', 0.3), 0], [W('many ways', 0.9), 0.8]],
         amy=[[W('many ways', 0.5), 0], [W('many ways', 1.1), 0.7]], bell=0.6),
    stamp('No Treatment', 460, 380, at=W('no treatment'), size=72),
    tx('Under 1 Year to About 6 Years', 460, 520, 44, 'paper', at=W('anywhere')),
    tx('Damages the Brain in Many Ways', 960, 860, 50, 'tangerine', at=W('many ways')),
    tx('Sleep Loss Alone? Not Proven', 960, 950, 46, 'aqua', at=W('alone')),
    corner('worried', lid=0.3),
    cap('MSD Manual', at=W('no treatment')),
])

c, W, E = S_('S62')
scene('S62', [
    tx('How Long Could a Human Last?', 960, 150, 64, 'paper', at=c(-0.2)),
    clock(264, x=960, y=420, q=[[W("we don't know"), 0], [W("we don't know", 0.5), 1]], scale=1.3, at=c(-1.6)),
    ollie(walk('S62', 960, arrive=c(1.2), frm=CX), GROUND, [[0, CH], [c(1.2), 340]], [[0, 'thinking'], [W("we don't know"), 'confused']]),
    tx('No Ethical Way to Find Out', 960, 990, 50, 'lemon', at=W('no ethical')),
])

# =====================================================================================
# 9. The Slow Version
# =====================================================================================
c, W, E = S_('S63')
scene('S63', [
    dict(counter(264, 264, 960, 300, suffix=' Hours', size=80, at=c(-0.2), secs=0.1), until=W('But here')),
    ollie(960, GROUND, 380, [[0, 'neutral'], [W('promised'), 'happy']], pose=[[0, None], [W('promised'), 'point']]),
    tx('The Part I Promised You', 960, 160, 70, 'lemon', at=W('promised')),
])

c, W, E = S_('S64')
GX = [330, 690, 1050, 1410]
SIGNS = [('8 Hours', 'eight hours', 'aqua'), ('6 Hours', 'One got six', 'lemon'), ('4 Hours', 'One got four', 'tangerine'), ('3 Nights Awake', 'stayed awake', 'flamingo')]
scene('S64', [
    card(2003, 'Pennsylvania: 48 Adults', ['2 Weeks'], x=960, y=190, w=600, at=c(-1.6)),
    corner([[0, 'happy'], [W('stayed awake'), 'worried']], at=0),
    *[dict(t='sign', x=x, y=720, s=s, color=col, w=300 if len(s) < 10 else 340, h=90, pole=150, size=38, at=W(ph)) for x, (s, ph, col) in zip(GX, SIGNS)],
    *[dict(t='x007_crowd', x=[[W(ph, -0.8), x + (-900 if x < 960 else 900)], [W(ph, 0.4), x]], y=GROUND, n=3, gap=70, color=col, at=W(ph, -0.8),
           dim=[[0, 0], [W('stayed awake', 1.0), 0], [W('stayed awake', 2.0), 3 if i == 3 else 0]]) for i, (x, (s, ph, col)) in enumerate(zip(GX, SIGNS))],
    cap('Van Dongen et al., 2003', at=W('In 2003')),
])

c, W, E = S_('S65')
scene('S65', [
    dict(t='x007_lapses', x=900, y=540, w=900, h=420, at=c(-1.6), k=[[c(0), 0], [W('as bad as'), 1]], hi='6h', level=[[W('two full nights'), 0], [W('two full nights', 1.0), 1]]),
    tx('6 Hours a Night, 2 Weeks', 900, 120, 60, 'lemon', at=c(-1.2)),
    corner([[0, 'worried']], lid=0.3),
    tx('As Bad As 2 Nights With No Sleep', 900, 960, 50, 'flamingo', at=W('two full nights')),
    cap('Van Dongen et al., 2003', at=c(0.4)),
])

c, W, E = S_('S66')
scene('S66', [
    tx("Here's the Scary Part", 960, 130, 64, 'flamingo', at=c(-0.2)),
    dict(t='x007_trap', x=960, y=560, w=1000, h=420, kFelt=[[W('Their sleepiness'), 0], [W('barely changed', 0.6), 1]], kScore=[[W('Their scores'), 0], [W('worse', 0.6), 1]],
         gap=[[W("didn't notice"), 0], [W("didn't notice", 1.0), 1]], at=c(-1.4)),
    corner([[0, 'worried']], lid=0.3),
    cap('Van Dongen et al., 2003', at=W('six-hour')),
])

c, W, E = S_('S67')
scene('S67', [
    tx("That's the Trap", 960, 130, 76, 'lemon', at=c(-0.2)),
    ollie(walk('S67', 960, arrive=c(0.3), frm='R'), GROUND, [[0, 360], [1, 420]], [[0, 'happy']], lid=0.5, pose=[[0, None], [W('used to feeling'), 'wave'], [W('Your brain'), None]]),
    tx('You Get Used to Feeling Tired', 480, 450, 46, 'aqua', at=W('used to feeling')),
    tx("Your Brain Doesn't Get Used to Being Tired", 1440, 450, 46, 'flamingo', at=W("brain doesn't"), w=700),
])

c, W, E = S_('S68')
SN = W('cold', -1.5)
scene('S68', [
    tx("It's Not Just Your Brain", 960, 130, 64, 'paper', at=c(-1.4)),
    corner('neutral', lid=0.4),
    dict(t='x007_sugar', x=520, y=520, w=640, h=320, k=[[W('six nights'), 0], [W('forty percent', 0.6), 1]], at=W('young men', -0.6)),
    tx('40% Longer to Recover', 520, 800, 46, 'tangerine', at=W('forty percent')),
    dict(t='x007_crowd', x=1380, y=470, n=8, cols=8, gap=72, color='aqua', sneeze=[[SN, 0], [SN + 0.05, 1]], at=W('people who slept', -0.3)),
    tx('Slept 7+ Hours', 1380, 520, 36, 'aqua', at=W('people who slept')),
    dict(t='x007_crowd', x=1380, y=720, n=8, cols=8, gap=72, color='tangerine', sneeze=[[SN, 0], [SN + 0.05, 4.2]], at=W('less than six', -0.3)),
    tx('Under 6 Hours', 1380, 770, 36, 'tangerine', at=W('less than six')),
    tx('Over 4x More Colds', 1380, 880, 50, 'lemon', at=W('four times')),
    cap('Spiegel et al., 1999; Prather et al., 2015', at=W('young men')),
])

c, W, E = S_('S69')
SF = W('spring forward')
scene('S69', [
    dict(t='x007_dial', x=430, y=500, r=150, h=[[0, 2], [SF, 2], [SF + 0.04, 3]], at=c(-0.2), sfx=[[SF, 'tick', 4]]),
    tx('Clocks Spring Forward', 430, 720, 46, 'paper', at=SF),
    dict(t='x007_week', x=1250, y=760, k=[[W('hospitals'), 0], [W('twenty-five', -0.2), 1]], hi=[[W('Monday', -0.2), 0], [W('Monday', 0.7), 1]], flat=[[W('total for the week'), 0], [W("didn't change"), 1]], at=W('hospitals', -0.3)),
    tx('Monday: +25% Heart Attacks', 1250, 380, 50, 'red', at=W('twenty-five')),
    tx('Same Total for the Week', 1250, 900, 44, 'lemon', at=W("didn't change")),
    tx('One Hour', 960, 150, 70, 'flamingo', at=W('One hour', k=0)),
    cap('Sandhu et al., 2014 (Michigan)', at=W('Michigan')),
    corner('worried', lid=0.4),
])

c, W, E = S_('S70')
scene('S70', [
    tx('Adults Need at Least 7 Hours', 960, 150, 64, 'aqua', at=W('seven hours')),
    dict(t='x007_crowd', x=960, y=700, n=10, gap=120, s=1.4, dim=[[W('three in ten'), 0], [W('three in ten', 1.2), 3]], at=W('Health experts')),
    tx('2024: About 3 in 10 US Adults Got Less', 960, 900, 50, 'lemon', at=W('three in ten')),
    cap('CDC NCHS Data Brief 559 (2024 data)', at=W('In 2024')),
])

# =====================================================================================
# 10. Sleep Is Maintenance
# =====================================================================================
c, W, E = S_('S71')
RC = ['Thinks Like He Is Drunk', 'Brain Naps in Pieces', 'Emotions Lose Their Brakes', 'Appetite Goes Wild', 'Reality Bends', 'In Animals: Fatal']
RW = ['drunk', 'napping in pieces', 'lose their brakes', 'appetite', 'reality itself', 'in animals']
scene('S71', [
    ollie(480, GROUND, 360, [[0, 'tired'], [W('drunk'), 'confused'], [W('napping'), 'tired'], [W('brakes'), 'angry'], [W('appetite'), 'excited'], [W('reality'), 'scared'], [W('in animals'), 'worried']],
          lid=[[0, 0.35], [W('reality'), 0.55]]),
    dict(t='chips', x=1180, y=270, items=RC, vertical=True, gap=100, size=40,
         on=[[0, 0]] + [kv for i, ph in enumerate(RW) for kv in ([W(ph), i], [W(ph, 0.4), i + 1])]),
    clock([[0, 0], [W('drunk'), 19], [W('napping'), 24], [W('brakes'), 30], [W('appetite'), 31], [W('reality'), 72]]),
])

c, W, E = S_('S72')
UP = W('bounced back', -0.6)
scene('S72', [
    dict(t='x007_wheel', x=960, y=680, r=330, a=[[0, -100], [UP, -30]]),
    dict(t='x007_pillow', x=760, y=820, s=300, until=UP + 0.1),
    ch('reggie', [[0, 1140], [UP, 1140], [UP + 0.06, 1100]], [[0, 860], [UP, 860], [UP + 0.06, GROUND]], 380, [[0, 'asleep'], [UP, 'happy']], hat=False,
       rot=[[0, -86], [UP, -86], [UP + 0.06, 0]], pose=[[0, None], [UP + 0.07, 'armsUp'], [W('The men'), None]], motion=[[0, 'still'], [UP + 0.07, 'cheer'], [UP + 0.2, 'idle']], entrance='none'),
    dict(t='x007_zzz', x=720, y=700, on=[[0, 1], [UP, 0]]),
    tx('Good News', 960, 140, 70, 'aqua', at=c(-0.2)),
    tx('Randy Bounced Back', 960, 230, 50, 'paper', at=W('bounced back')),
    tx('Blood Sugar Recovered Too', 1440, 450, 46, 'lemon', at=W('recovered')),
    tx('A Few Bad Nights: Repairable', 960, 990, 50, 'aqua', at=W('repair')),
    cap('Ross, 1965; Spiegel et al., 1999', at=W('recovered')),
])

c, W, E = S_('S73')
DOWN = W('go to bed', -0.2)
scene('S73', [
    dict(t='x007_hourglass', x=1400, y=520, s=260, sand=0.97,
         flip=[[W('maintenance'), 0], [W('maintenance', 1.2), 1]], flow=[[0, 1], [W('maintenance'), 1], [W('maintenance', 0.2), 0], [W('maintenance', 1.3), 0], [W('maintenance', 1.8), 1]], at=c(-0.2)),
    tx("Sleep Isn't Wasted Time", 960, 140, 64, 'paper', at=c(0)),
    tx('Maintenance', 1400, 820, 56, 'lemon', at=W('maintenance')),
    dict(t='x007_pillow', x=420, y=830, s=280, at=W('So, Ollie')),
    ollie([[0, 760], [DOWN, 760], [DOWN + 0.1, 760]], [[0, GROUND], [DOWN, GROUND], [DOWN + 0.1, 860]], 360, [[0, 'tired'], [W('So, Ollie'), 'happy'], [DOWN, 'asleep']],
          lid=0.5, rot=[[DOWN, 0], [DOWN + 0.1, -86]], motion=[[0, 'idle'], [DOWN, 'still']], entrance='none'),
    dict(t='x007_blanket', x=620, y=850, w=420, k=[[DOWN + 0.1, 0], [DOWN + 0.2, 1]], at=DOWN + 0.08),
    clock([[0, 72], [DOWN, 72], [DOWN + 0.1, 0]], x=[[0, 1650], [DOWN + 0.1, 1650], [1, 2300]]),
])

# =====================================================================================
# 11. Outro
# =====================================================================================
c, W, E = S_('S74')
scene('S74', [
    dict(t='x007_pillow', x=420, y=830, s=280),
    ollie(760, 860, 360, 'asleep', rot=-86, motion=[[0, 'still']], entrance='none'),
    dict(t='x007_blanket', x=620, y=850, w=420, k=1),
    dict(t='x007_zzz', x=380, y=700),
    dict(t='x007_phone', x=1380, y=520, s=320, dim=[[W('go to sleep'), 0], [W('go to sleep', 0.8), 1]], at=c(-0.2)),
    dict(t='text', s='Watching at 2 AM?', x=1380, y=160, size=60, color='paper', at=c(0)),
    tx('Go to Sleep', 1380, 820, 64, 'lemon', at=W('go to sleep')),
])

c, W, E = S_('S75')
CAST = [('stella', 1040, 'happy'), ('bo', 1250, 'excited'), ('reggie', 1460, 'happy'), ('kiki', 1660, 'happy'), ('tess', 1840, 'excited')]
scene('S75', [
    dict(t='x007_pillow', x=420, y=830, s=280),
    ollie(760, 860, 360, 'asleep', rot=-86, motion=[[0, 'still']], entrance='none'),
    dict(t='x007_blanket', x=620, y=850, w=420, k=1),
    dict(t='x007_zzz', x=380, y=700),
    dict(t='rect', x=1380, y=380, w=620, h=340, rx=24, fill='grid', stroke='paper', at=c(-0.2)),
    dict(t='x007_worm', x=1380, y=380, at=W('parasites')),
    tx('Next: Mind-Control Parasites', 1380, 140, 56, 'lemon', at=W('next time')),
    dict(t='circle', x=520, y=330, r=110, fill='grid', stroke='lemon', w=6, at=W('Subscribe', -0.3)),
    tx('Subscribe', 520, 330, 40, 'lemon', at=W('Subscribe')),
    dict(t='ring', x=520, y=330, r=126, n=22, secs=0.8, color='lemon', pulse=[[W('Subscribe'), 0], [W('Subscribe', 0.6), 1], [1, 0.4]], at=W('Subscribe')),
    *[ch(w, walk('S75', x, arrive=W('Subscribe', 0.2 * i), frm='R'), GROUND, 220, [[0, e], [W('keep asking'), 'excited']],
         pose=[[0, None], [W('keep asking', 0.1 * i), 'wave']], at=W('Subscribe', -1.6 + 0.2 * i)) for i, (w, x, e) in enumerate(CAST)],
    tx('Keep Asking the Big Questions', 960, 1000, 50, 'lemon', at=W('keep asking')),
])



def _monotonic(v):
    """Keyframe times must rise strictly (Remotion's interpolate): nudge ties forward by 1e-4."""
    if isinstance(v, list) and v and all(isinstance(k, list) and len(k) == 2 and isinstance(k[0], (int, float)) and not isinstance(k[0], bool) for k in v):
        last = None
        for k in v:
            if last is not None and k[0] <= last:
                k[0] = round(last + 1e-4, 5)
            last = k[0]
    elif isinstance(v, list):
        for x in v: _monotonic(x)
    elif isinstance(v, dict):
        for x in v.values(): _monotonic(x)


def _hold_carried(scenes):
    """A prop that carries over into the next scene (same type, same words, same place) keeps its look:
    some shared props (signs) grow in from their own clock, which restarts in the new scene, so the
    new scene's copy gets at=-1 (already grown). Only inside a chapter; cast and text are left alone."""
    chap = {p['scene']: p['chapter'] for p in SK.TIMING['paragraphs']}
    first = lambda v: v[0][1] if isinstance(v, list) and v and isinstance(v[0], list) else v
    last = lambda v: v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) else v
    key = lambda e, f: (e['t'], str(e.get('who', e.get('k', e.get('s', '')))), round(f(e.get('x', 960)) or 0), round(f(e.get('y', 540)) or 0))
    skip = {'char', 'text', 'icon', 'badge', 'counter', 'cap'}
    n = 0
    for a, b in zip(scenes, scenes[1:]):
        if chap.get(a['id']) != chap.get(b['id']):
            continue
        live = [key(e, last) for e in a['els'] if e.get('until', 1) >= 1]
        for e in b['els']:
            if e['t'] in skip or e.get('at', 0) > 0.01:
                continue
            k = key(e, first)
            if k in live:
                live.remove(k)
                e['at'] = -1
                n += 1
    return n


out = finish()
_monotonic(out)
print('carried props held:', _hold_carried(out))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.json'), 'w'), indent=1)
