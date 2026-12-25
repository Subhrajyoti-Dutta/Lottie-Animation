// Video 009: the full-frame places the story happens in. Drawn in screen coordinates (0..1920 x 0..1080, with 110 px
// spare on every side for the slow camera), placed at x=960, y=540. `items` picks the furniture, so headings always get
// an empty sky or wall. No faces on props, no shadows under the cast; the cast stands at y 960.
// The town, meadow, micro world and museum hall of video 008 are used too (imported below).
import React from 'react';
import { kf } from '../../shared/engine/kf';
import { C } from '../../shared/brand/palette';
import { c01, ez, rnd, mix } from '../../shared/engine/props';
import { P, regPlace as reg, sh, has, Glow, Wall, Win, Plant, Shelf } from '../../shared/engine/placekit';
import { Grad, Stars, Moon, Sun, Cloud, drift, Blades, Pine, Round, skyAt } from '../../shared/engine/outdoors';
import '../006-brain-deletes-your-life/places';
import '../008-mind-control-parasites/places';

const ST = '#E9DFCF';
const N = (v: any, p: number, d = 0) => kf(v, p, d) as number;
/** Distance fallen so far (px) for a speed that may change over the scene: v px/s times the keyframed multiplier m. */
const fallen = (v: number, m: any, p: number, t: number, sec: number) => {
  if (m === undefined || typeof m === 'number') return v * (m ?? 1) * t;
  let s = 0; for (let i = 0; i < 40; i++) s += N(m, ((i + 0.5) / 40) * p, 1);
  return v * (t - p * sec) + (v * p * sec * s) / 40;
};

// ------------------------------------------------------------------ high in the sky. Clouds stream up past whoever falls.
// day 0 night .. 1 day; v = cloud speed in px/s, m = its multiplier over the scene; land = 0..1, the ground comes up
// from below (kind: 'fields' | 'snow' | 'jungle' | 'valley'); items: mountain (Everest's height), sun
reg('x009_air2', (el, p, t, lt) => {
  const d = c01(N(el.day, p, 1)), [a, b] = skyAt(d), h = has(el, ['sun']), L = c01(N(el.land, p, 0)), sec = el.sec ?? 8;
  const now = (lt >= 60 ? lt - 60 : lt) + (el.at ?? 0) * sec, off = (el.o0 ?? 0) + fallen(el.v ?? 300, el.m, p, now, sec), tc = now + (el.t0 ?? 0), ly = 1320 - 560 * ez(L), k = el.kind ?? 'fields';
  const W = 2500, H = 1700;
  const near = [mix('#2C3E7C', '#79C06F', d), mix('#34508C', '#A6D27A', d), mix('#2A4A80', '#E8D27C', d), mix('#355A8C', '#5FB070', d)];
  return P(el, lt, <g>
    <defs><linearGradient id="a9s" x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor={mix(a, '#0E3E86', d * 0.45)} /><stop offset={1} stopColor={b} /></linearGradient></defs>
    <rect x={-120} y={-120} width={2160} height={1330} fill="url(#a9s)" /><Stars t={t} o={c01(1 - d * 1.6)} n={110} h={900} />
    {h('sun') && <g opacity={c01(d * 4)}><Sun x={el.sx ?? 1680} y={210} t={t} /></g>}{h('moon') && <Moon x={el.sx ?? 1680} y={220} t={t} />}
    {h('mountain') && <g transform={`translate(${el.px ?? 1560},${1120 - 600 * ez(c01(N(el.peak, p, 1)))})`}><path d="M-620,720 L-300,230 L-210,290 L0,0 L190,250 L270,200 L640,720Z" fill={mix('#3F4F96', '#7C9CC4', d)} /><path d="M0,0 L190,250 L270,200 L640,720 H60 L-40,300Z" fill={mix('#35448A', '#6888B4', d)} /><path d="M0,0 L-118,166 L-66,150 L-30,206 L14,150 L62,196 L118,156Z" fill={C.paper} /><path d="M-300,230 L-362,326 L-318,312 L-290,344 L-248,262Z M270,200 L226,232 L262,262 L300,246 L330,284Z" fill={C.paper} opacity={0.9} /></g>}
    {L > 0.001 && <g>
      {k === 'fields' && <g><path d={`M-120,${ly} Q500,${ly - 50} 1000,${ly - 10} T2040,${ly - 24} V1300 H-120Z`} fill={near[0]} />
        {Array.from({ length: 22 }, (_, i) => { const r = Math.floor(i / 8), x = -140 + (i % 8) * 300 + r * 90, y = ly + 26 + r * 96, w = 270, hh = 74 + r * 10; return <path key={i} d={`M${x},${y} L${x + w},${y - 14} L${x + w - 26},${y + hh - 14} L${x - 26},${y + hh}Z`} fill={near[(i * 5 + r) % 4]} />; })}</g>}
      {k === 'snow' && <g><path d={`M-120,${ly} Q400,${ly - 80} 900,${ly - 20} T2040,${ly - 60} V1300 H-120Z`} fill={mix('#9DB2DC', '#EAF3FA', d)} />{Array.from({ length: 26 }, (_, i) => <Pine key={i} x={-90 + i * 82 + 30 * rnd(i, 41)} y={ly + 40 + 120 * rnd(i, 42)} s={0.42 + 0.3 * rnd(i, 43)} c={mix('#24506E', '#3E8A78', d)} snow={mix('#C6D4F0', '#FFFFFF', d)} t={t} />)}</g>}
      {k === 'jungle' && <g><rect x={-120} y={ly + 20} width={2160} height={700} fill={mix('#1E5A54', '#2F8A58', d)} />{Array.from({ length: 34 }, (_, i) => { const r = Math.floor(i / 12), x = -120 + (i % 12) * 190 + r * 80 + 40 * rnd(i, 44), y = ly + 30 + r * 100; return <g key={i}><circle cx={x + 3 * Math.sin(t + i)} cy={y} r={96 + 30 * rnd(i, 45)} fill={mix(['#2F8A58', '#3FA060', '#4DB46C'][(i + r) % 3], '#1C3A5C', (1 - d) * 0.5)} /><circle cx={x + 26} cy={y - 34} r={34} fill="#A8E08A" opacity={0.25} /></g>; })}</g>}
      {k === 'valley' && <g><path d={`M-120,${ly - 90} L240,${ly - 230} L520,${ly - 70} L880,${ly - 260} L1240,${ly - 80} L1620,${ly - 240} L2040,${ly - 60} V1300 H-120Z`} fill={mix('#3F4F96', '#8CB4D0', d)} /><path d={`M-120,${ly} Q500,${ly - 70} 1000,${ly - 10} T2040,${ly - 30} V1300 H-120Z`} fill={mix('#316E86', '#6FBE74', d)} /><path d={`M900,${ly - 10} Q1080,${ly + 60} 960,${ly + 130} T1140,1300 H1010 Q880,${ly + 230} 900,${ly + 140} T860,${ly}Z`} fill={mix('#3C6FB4', '#6CC4EA', d)} /></g>}
    </g>}
    {Array.from({ length: 11 }, (_, i) => {
      const z = rnd(i, 46), s = 0.8 + 1.7 * z, sp = 0.45 + 0.9 * z; const y = H - 260 - ((((off * sp + rnd(i, 47) * H) % H) + H) % H);
      return <Cloud key={i} x={((((-200 + (i / 11) * W + 130 * rnd(i, 48) + 6 * tc * z) % W) + W) % W) - 300} y={y} s={s} o={(0.34 + 0.4 * z) * (0.35 + 0.65 * d) * (0.5 + 0.5 * c01((y - 170) / 260))} />;
    })}
  </g>);
});

// ------------------------------------------------------------------ a snowy pine wood. day 0..1; slope 1 = a steep hill side; items: moon | sun, wreck
reg('x009_wood', (el, p, t, lt) => {
  const d = c01(N(el.day, p, 0)), [a, b] = skyAt(d), h = has(el, []), q = el.slope ? 1 : 0;
  const g = (x: string, y: string) => mix(x, y, d); const Y = (x: number) => 840 + (q ? (x - 960) * 0.2 : 0);
  return P(el, lt, <g>
    <defs><linearGradient id="w9s" x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor={a} /><stop offset={1} stopColor={b} /></linearGradient></defs>
    <rect x={-120} y={-120} width={2160} height={1100} fill="url(#w9s)" /><Stars t={t} o={c01(1 - d * 1.6)} />{d < 0.5 ? <Moon x={el.sx ?? 1660} y={220} t={t} /> : <Sun x={el.sx ?? 1660} y={220} t={t} />}
    <path d="M-120,640 L160,470 L400,610 L700,420 L980,620 L1300,450 L1600,610 L1860,480 L2040,600 V1000 H-120Z" fill={g('#3F4F96', '#A4C2DE')} /><path d="M700,420 L622,470 L668,492 L708,466 L748,498 L786,476Z M1300,450 L1228,494 L1280,514 L1318,490 L1364,510 L1380,500Z" fill={C.paper} opacity={0.85} />
    {Array.from({ length: 19 }, (_, i) => { const x = -100 + i * 118 + 40 * rnd(i, 51); return <Pine key={i} x={x} y={Y(x) - 60 + 20 * rnd(i, 52)} s={0.62 + 0.4 * rnd(i, 53)} c={g('#2A4E80', '#5C9C98')} snow={g('#A9BCE6', '#FFFFFF')} t={t} />; })}
    <path d={`M-120,${Y(-120) - 30} Q480,${Y(480) - 74} 960,${Y(960) - 24} T2040,${Y(2040) - 40} V1210 H-120Z`} fill={g('#8FA6D8', '#DCEAF6')} />
    {[[60, 1.5], [330, 1.1], [1610, 1.2], [1860, 1.6]].map(([x, s], i) => <Pine key={i} x={x} y={Y(x) + 40} s={s} c={g('#24527A', '#3E8A78')} snow={g('#C6D4F0', '#FFFFFF')} t={t} />)}
    <path d={`M-120,${Y(-120) + 40} Q520,${Y(520) + 10} 1000,${Y(1000) + 44} T2040,${Y(2040) + 30} V1210 H-120Z`} fill={g('#B4C6EC', '#F2F8FC')} /><path d={`M-120,${Y(-120) + 40} Q520,${Y(520) + 10} 1000,${Y(1000) + 44} T2040,${Y(2040) + 30}`} fill="none" stroke="#FFFFFF" strokeWidth={8} opacity={0.8} />
    {h('wreck') && <g transform={`translate(${el.wx ?? 1380},${Y(el.wx ?? 1380) + 40})`}><path d="M-190,10 Q-200,-110 -60,-120 L150,-96 L176,10Z" fill={g('#5A6890', '#8E9AB4')} /><path d="M150,-96 L250,-190 L262,-60 L176,10Z" fill={g('#4A5880', '#7886A4')} /><path d="M-190,10 Q-196,-60 -150,-94 L-120,-60 L-136,-30 L-104,10Z" fill={g('#2C3660', '#4A5674')} />{[0, 1, 2].map((i) => <rect key={i} x={-40 + i * 58} y={-78} width={30} height={26} rx={7} fill={g('#2C3660', '#4A5674')} />)}{[0, 1, 2].map((i) => { const u = (t * 0.22 + i / 3) % 1; return <circle key={'s' + i} cx={-150 + 60 * u} cy={-100 - 210 * u} r={14 + 40 * u} fill="#6A7290" opacity={0.45 * (1 - u)} />; })}</g>}
    {Array.from({ length: 34 }, (_, i) => { const y = ((rnd(i, 54) * 1200 + t * (46 + 40 * rnd(i, 55))) % 1200) - 80; return <circle key={i} cx={(rnd(i, 56) * 2100 - 90 + 26 * Math.sin(t * 0.7 + i))} cy={y} r={3 + 3.4 * rnd(i, 57)} fill="#FFFFFF" opacity={0.7} />; })}
  </g>);
});

// ------------------------------------------------------------------ the living room. day 0..1; items: sofa, window, lamp, shelf, plant, picture, tv
reg('x009_home', (el, p, t, lt) => {
  const h = has(el, ['sofa', 'window', 'lamp', 'picture']); const n = 1 - c01(N(el.day, p, 1));
  return P(el, lt, <g>
    <Wall id="h9w" a={mix('#4F9C98', '#2F4E7A', n)} b={mix('#9CD2BE', '#5A7CA0', n)} floor={mix('#C08A5E', '#8A6460', n)} />
    {Array.from({ length: 13 }, (_, i) => <rect key={i} x={-90 + i * 168} y={-120} width={70} height={982} fill="#FFFFFF" opacity={0.05} />)}
    {h('window') && <Win x={el.wx ?? 330} y={380} w={330} h={280} n={n} t={t} />}
    {h('picture') && <g transform={`translate(${el.px ?? 1290},380)`}><rect x={-120} y={-92} width={240} height={184} rx={8} fill="#A8693E" /><rect x={-102} y={-74} width={204} height={148} fill="#CDE8F2" /><path d="M-102,40 L-40,-20 L10,30 L50,-6 L102,44 V74 H-102Z" fill="#6FB08E" /><circle cx={54} cy={-40} r={15} fill={C.lemon} /></g>}
    {h('shelf') && <Shelf x={el.bx ?? 1660} y={630} w={330} h={500} rows={4} wood="#A8693E" />}
    {h('sofa') && <g transform={`translate(${el.sx ?? 330},880)`}><rect x={-250} y={-236} width={500} height={150} rx={46} fill="#7E5BD6" /><rect x={-250} y={-130} width={500} height={104} rx={24} fill="#9474E4" /><path d="M0,-126 V-34" stroke="#7E5BD6" strokeWidth={6} /><rect x={-292} y={-178} width={76} height={156} rx={32} fill="#8A66DE" /><rect x={216} y={-178} width={76} height={156} rx={32} fill="#8A66DE" />{[-220, 206].map((x) => <rect key={x} x={x} y={-26} width={20} height={34} rx={6} fill="#7A4836" />)}<rect x={-196} y={-182} width={92} height={78} rx={18} fill={C.lemon} transform="rotate(-10 -150 -143)" /></g>}
    {h('lamp') && <g transform={`translate(${el.lx ?? 1770},884)`}><Glow id="h9l" x={0} y={-430} r={330} c="#FFE9A8" o={0.24 + 0.3 * n} /><rect x={-7} y={-400} width={14} height={396} rx={6} fill="#7A4836" /><rect x={-62} y={-14} width={124} height={16} rx={8} fill="#7A4836" /><path d="M-92,-390 L-54,-510 H54 L92,-390Z" fill={C.lemon} /></g>}
    {h('plant') && <Plant x={el.fx ?? 1500} y={884} t={t} s={1.15} />}
    {h('tv') && <g transform={`translate(${el.tx ?? 1300},884)`}><rect x={-250} y={-90} width={500} height={90} rx={12} fill="#A8693E" /><rect x={-230} y={-430} width={460} height={300} rx={18} fill="#26315E" /><rect x={-212} y={-412} width={424} height={264} rx={8} fill="#5AA9DA" /><rect x={-24} y={-132} width={48} height={44} fill="#26315E" /></g>}
  </g>);
});

// ------------------------------------------------------------------ the railway station with the glass roof. crack 0..1; day; items: train, clock
reg('x009_gare', (el, p, t, lt) => {
  const k = c01(N(el.crack, p, 0)), h = has(el, ['clock', 'train']), cx = el.cx ?? 960;
  const roof = (x: number) => 500 - 210 * Math.cos(((x - 960) / 1160) * 1.35);
  return P(el, lt, <g>
    <Grad id="g9s" c={['#2A78C6', '#8CCBEA', '#EAF6F4']} /><Sun x={1640} y={70} t={t} />{[0, 1, 2].map((i) => <Cloud key={i} x={drift(t, i, 12)} y={50 + 40 * i} s={0.9} />)}
    <path d={`M-120,${roof(-120)} ${Array.from({ length: 41 }, (_, i) => `L${-120 + i * 54},${roof(-120 + i * 54)}`).join(' ')} V1210 H-120Z`} fill="#BFD9DE" opacity={0.55} />
    <rect x={-120} y={610} width={2160} height={290} fill="#E6CFA8" /><rect x={-120} y={596} width={2160} height={22} fill="#B98A5E" />
    {Array.from({ length: 7 }, (_, i) => <g key={i} transform={`translate(${110 + i * 284},0)`}><path d="M-88,884 V730 A88,88 0 0 1 88,730 V884Z" fill="#6A5A62" /><path d="M-72,884 V732 A72,72 0 0 1 72,732 V884Z" fill={i % 2 ? '#8FB8C6' : '#A8CBD2'} /><path d="M0,660 V884 M-72,760 H72" stroke="#6A5A62" strokeWidth={8} /></g>)}
    {Array.from({ length: 20 }, (_, i) => { const x0 = -120 + i * 108, x1 = x0 + 108, y0 = roof(x0), y1 = roof(x1), gone = Math.abs((x0 + x1) / 2 - cx) < 170, q = c01(k * 1.5 - Math.abs((x0 + x1) / 2 - cx) / 600); return <g key={i}>{!(gone && q > 0) && <path d={`M${x0},${y0} L${x1},${y1} V${y1 + 104} L${x0},${y0 + 104}Z`} fill={i % 2 ? '#C9F0F4' : '#A8E0EA'} opacity={0.75} />}<path d={`M${x0},${y0} V${y0 + 104}`} stroke="#4E6474" strokeWidth={8} /></g>; })}
    {[0, 104].map((o) => <path key={o} d={`M-120,${roof(-120) + o} ${Array.from({ length: 41 }, (_, i) => `L${-120 + i * 54},${roof(-120 + i * 54) + o}`).join(' ')}`} fill="none" stroke="#4E6474" strokeWidth={o ? 12 : 18} />)}
    {[-30, 520, 1400, 1950].map((x) => <g key={x}><rect x={x - 13} y={roof(x) + 100} width={26} height={790 - roof(x)} fill="#4E6474" /><path d={`M${x - 13},${roof(x) + 210} Q${x - 80},${roof(x) + 150} ${x - 120},${roof(x - 120) + 106} M${x + 13},${roof(x) + 210} Q${x + 80},${roof(x) + 150} ${x + 120},${roof(x + 120) + 106}`} fill="none" stroke="#4E6474" strokeWidth={12} /></g>)}
    {h('clock') && <g transform={`translate(${el.kx ?? 1400},650) scale(0.8)`}><circle r={62} fill="#4E6474" /><circle r={50} fill={C.paper} /><path d="M0,0 V-34" stroke={C.ink} strokeWidth={8} strokeLinecap="round" transform="rotate(40)" /><path d="M0,0 V-42" stroke={C.ink} strokeWidth={5} strokeLinecap="round" transform={`rotate(${t * 6})`} /></g>}
    <rect x={-120} y={880} width={2160} height={330} fill="#B9AFA6" />{Array.from({ length: 12 }, (_, i) => <path key={i} d={`M${960 + (i - 5.5) * 190},880 L${960 + (i - 5.5) * 300},1210`} stroke="#9A9088" strokeWidth={4} />)}<rect x={-120} y={880} width={2160} height={14} fill={C.lemon} opacity={0.8} />
    {h('train') && <g transform={`translate(${el.rx ?? 250},884)`}><rect x={-480} y={-300} width={620} height={250} rx={34} fill="#B8455C" /><rect x={-480} y={-150} width={620} height={24} fill="#F0B27A" />{[-400, -260, -120, 20].map((x) => <rect key={x} x={x - 44} y={-262} width={88} height={86} rx={12} fill="#CDE8F2" />)}{[-420, -300, -40, 80].map((x) => <circle key={x} cx={x} cy={-34} r={36} fill="#4E4858" />)}</g>}
    {k > 0 && k < 1 && Array.from({ length: 18 }, (_, i) => { const u = c01(k * 1.35 - 0.28 * rnd(i, 61)); return u > 0 && <path key={i} transform={`translate(${cx + (rnd(i, 62) - 0.5) * (260 + 460 * u)},${400 + 540 * u * u}) rotate(${360 * u * (rnd(i, 63) - 0.5) * 3})`} d="M0,-34 L26,14 L-20,26Z" fill="#D8F8FC" stroke="#FFFFFF" strokeWidth={3} opacity={0.95 * c01(4 - 4 * u)} />; })}
  </g>);
});

// ------------------------------------------------------------------ the floor of the rainforest. items: river, hut, seats
reg('x009_jungle', (el, p, t, lt) => {
  const h = has(el, []); const Leaf: React.FC<{ x: number; y: number; r: number; s: number; c: string }> = ({ x, y, r, s, c }) => <g transform={`translate(${x},${y}) rotate(${r + 2.4 * Math.sin(t * 0.9 + x)}) scale(${s})`}><path d="M0,0 Q-70,-120 0,-300 Q70,-120 0,0Z" fill={c} /><path d="M0,-6 V-270" stroke="#FFFFFF" strokeOpacity={0.25} strokeWidth={5} /></g>;
  return P(el, lt, <g>
    <Grad id="j9s" c={['#1E6E6A', '#4FAE84', '#C8E8A0']} h={1000} />
    {Array.from({ length: 6 }, (_, i) => <path key={i} d={`M${120 + i * 330},-120 L${40 + i * 330 + 20 * Math.sin(t * 0.3 + i)},900 H${150 + i * 330} L${190 + i * 330},-120Z`} fill="#FFFBD0" opacity={0.1 + 0.04 * Math.sin(t * 0.6 + i)} />)}
    {[60, 420, 760, 1180, 1520, 1860].map((x, i) => <g key={i}><path d={`M${x - 34},-120 Q${x - 20},400 ${x - 70},900 H${x + 70} Q${x + 20},400 ${x + 34},-120Z`} fill={i % 2 ? '#3F6E60' : '#356056'} /><path d={`M${x + 40},-120 Q${x + 90},300 ${x + 30 + 10 * Math.sin(t * 0.7 + i)},560`} fill="none" stroke="#5FAE74" strokeWidth={9} strokeLinecap="round" /></g>)}
    {Array.from({ length: 12 }, (_, i) => <Leaf key={i} x={-60 + i * 185} y={-130} r={180 + (i % 3 - 1) * 24} s={0.72 + 0.25 * rnd(i, 71)} c={['#2F8A58', '#3FA060', '#2A7A5A'][i % 3]} />)}
    <path d="M-120,850 Q480,806 980,842 T2040,832 V1210 H-120Z" fill="#4C9A54" /><path d="M-120,850 Q480,806 980,842 T2040,832" fill="none" stroke="#8ED07A" strokeWidth={6} />
    {h('river') && <g><path d="M1120,846 Q1500,900 1340,980 T1240,1210 H2040 V880 Q1760,860 1640,838Z" fill="#3E9CC8" /><path d="M1200,858 Q1540,910 1400,990 T1310,1210" fill="none" stroke="#A8E0F0" strokeWidth={8} />{Array.from({ length: 12 }, (_, i) => { const u = (t * 0.16 + i / 12) % 1; return <rect key={i} x={1480 + 330 * rnd(i, 72) - 60 * u} y={880 + 250 * u} width={60 + 50 * u} height={7} rx={3} fill="#D8F4FA" opacity={0.75 * Math.sin(u * Math.PI)} />; })}</g>}
    {h('hut') && <g transform={`translate(${el.hx ?? 1560},846)`}><Glow id="j9h" x={0} y={-90} r={260} c="#FFE9A8" o={0.45} /><rect x={-130} y={-150} width={260} height={154} fill="#A8693E" />{[0, 1, 2].map((i) => <rect key={i} x={-130} y={-114 + i * 38} width={260} height={5} fill="#8A5642" />)}<path d="M-180,-140 L0,-270 L180,-140Z" fill="#E3B45C" /><rect x={-34} y={-104} width={68} height={108} fill="#FFE9A8" /></g>}
    {[[-10, 930, 14, 0.8], [110, 960, -20, 0.6], [1820, 950, -12, 0.85], [1930, 940, 16, 0.7]].map(([x, y, r, s], i) => <Leaf key={'f' + i} x={x} y={y} r={r} s={s} c={i % 2 ? '#3FA060' : '#2F8A58'} />)}
    <Blades t={t} y={1064} n={80} a="#5FB462" b="#8ED07A" h={54} seed={9} />
    {Array.from({ length: 16 }, (_, i) => <circle key={i} cx={1900 * rnd(i, 73) + 30 * Math.sin(t * 0.4 + i)} cy={200 + 560 * rnd(i, 74) + 24 * Math.cos(t * 0.5 + i)} r={4} fill="#FFFBD0" opacity={0.7} />)}
  </g>);
});

// ------------------------------------------------------------------ the earth cut open: a meadow on top, a deep shaft with straw at the bottom (surface y 330, bottom y 985)
reg('x009_deep', (el, p, t, lt) => P(el, lt, <g>
  <Grad id="d9s" c={['#2A78C6', '#BFE4F4']} h={470} /><Sun x={1700} y={170} t={t} />{[0, 1].map((i) => <Cloud key={i} x={drift(t, i)} y={210 + 40 * i} s={0.7} />)}
  <rect x={-120} y={330} width={2160} height={880} fill="#7A5240" />
  {[[430, '#6A4638'], [620, '#8A6048'], [800, '#5E4038'], [950, '#70505A']].map(([y, c], i) => <path key={i} d={`M-120,${y} Q500,${Number(y) - 40} 1000,${y} T2040,${Number(y) - 16} V1210 H-120Z`} fill={c as string} />)}
  {Array.from({ length: 46 }, (_, i) => { const x = -80 + 2080 * rnd(i, 81), y = 400 + 640 * rnd(i, 82); return Math.abs(x - (el.hx ?? 1240)) > 210 && <ellipse key={i} cx={x} cy={y} rx={12 + 22 * rnd(i, 83)} ry={9 + 12 * rnd(i, 84)} fill={i % 2 ? '#A07A62' : '#4E3632'} opacity={0.8} />; })}
  <g transform={`translate(${el.hx ?? 1240},0)`}><rect x={-170} y={330} width={340} height={690} fill="#F0D9B4" /><rect x={-170} y={330} width={340} height={690} fill="#3E6A9C" opacity={0.72} />{[-170, 152].map((x) => <rect key={x} x={x} y={330} width={18} height={690} fill="#B98A5E" />)}{Array.from({ length: 6 }, (_, i) => <rect key={i} x={-170} y={400 + i * 104} width={340} height={8} fill="#B98A5E" opacity={0.5} />)}<path d="M-170,1020 V960 Q-90,930 0,952 T170,948 V1020Z" fill={C.lemon} />{Array.from({ length: 22 }, (_, i) => <path key={i} d={`M${-150 + i * 14},${962 + 10 * rnd(i, 85)} l${20 * (rnd(i, 86) - 0.5)},${-26 - 14 * rnd(i, 87)}`} stroke="#E8B84C" strokeWidth={6} strokeLinecap="round" />)}</g>
  <path d={`M-120,300 Q400,280 ${(el.hx ?? 1240) - 176},318 V350 H-120Z M${(el.hx ?? 1240) + 176},318 Q1700,290 2040,306 V350 H${(el.hx ?? 1240) + 176}Z`} fill="#5BB868" />
  <Blades t={t} y={322} n={46} a="#7CCB74" b="#A0DD80" h={34} x1={(el.hx ?? 1240) - 180} seed={12} /><Blades t={t} y={320} n={26} a="#7CCB74" b="#A0DD80" h={34} x0={(el.hx ?? 1240) + 180} seed={13} />
</g>));

// ------------------------------------------------------------------ the drop-test hall: a bright wall with a measuring grid. items: ruler, bench, window
reg('x009_test', (el, p, t, lt) => {
  const h = has(el, ['ruler']);
  return P(el, lt, <g>
    <Wall id="t9w" a={el.warm ? '#7E5AA8' : '#2E6FA6'} b={el.warm ? '#C48CC0' : '#6FB4CC'} floor={el.warm ? '#8E6A9E' : '#5E88A6'} planks={false} />
    {Array.from({ length: 23 }, (_, i) => <line key={i} x1={-60 + i * 96} x2={-60 + i * 96} y1={-120} y2={862} stroke="#FFFFFF" strokeWidth={i % 5 ? 2 : 5} opacity={0.14} />)}{Array.from({ length: 11 }, (_, i) => <line key={i} x1={-120} x2={2040} y1={-88 + i * 96} y2={-88 + i * 96} stroke="#FFFFFF" strokeWidth={i % 5 ? 2 : 5} opacity={0.14} />)}
    {Array.from({ length: 11 }, (_, i) => <line key={i} x1={960 + (i - 5) * 210} y1={882} x2={960 + (i - 5) * 340} y2={1210} stroke="#FFFFFF" strokeWidth={4} opacity={0.16} />)}
    {h('ruler') && <g transform={`translate(${el.rx ?? 90},0)`}><rect x={-34} y={200} width={68} height={682} rx={8} fill={C.lemon} />{Array.from({ length: 27 }, (_, i) => <line key={i} x1={34} x2={i % 5 ? 14 : -4} y1={222 + i * 25} y2={222 + i * 25} stroke="#7A4836" strokeWidth={5} />)}</g>}
    {h('window') && <Win x={el.wx ?? 1560} y={360} w={330} h={270} n={0} t={t} />}
    {h('bench') && <g transform={`translate(${el.hx ?? 960},0)`}><rect x={-520} y={736} width={1040} height={30} rx={10} fill="#E8F6FF" /><rect x={-490} y={766} width={980} height={118} fill="#3F6E94" />{[0, 1, 2, 3].map((i) => <g key={i}><rect x={-470 + i * 240} y={780} width={220} height={90} rx={8} fill="#5486AC" /><rect x={-390 + i * 240} y={796} width={60} height={9} rx={4} fill="#E8F6FF" /></g>)}</g>}
  </g>);
});

// ------------------------------------------------------------------ the desert with the rocket track. v = how fast the land runs past (px/s), m = multiplier
reg('x009_desert', (el, p, t, lt) => {
  const off = (el.o0 ?? 0) + fallen(el.v ?? 0, el.m, p, (lt >= 60 ? lt - 60 : lt) + (el.at ?? 0) * (el.sec ?? 8), el.sec ?? 8);
  const wrap = (x: number, w: number) => (((x % w) + w) % w) - 260;
  return P(el, lt, <g>
    <Grad id="e9s" c={['#2A72B4', '#8CC8E4', '#FFE9C0']} h={860} /><Sun x={1660} y={200} t={t} />{[0, 1, 2].map((i) => <Cloud key={i} x={wrap(i * 800 - off * 0.05 + t * 8, 2500)} y={260 + 50 * i} s={0.9} />)}
    {[0, 1, 2, 3].map((i) => <path key={i} transform={`translate(${wrap(i * 720 - off * 0.1, 2880)},0)`} d="M0,740 L60,560 H300 L340,620 H430 L500,740Z" fill={i % 2 ? '#D9835A' : '#C8704E'} />)}
    <rect x={-120} y={732} width={2160} height={480} fill="#EBBE7C" />
    {Array.from({ length: 9 }, (_, i) => { const x = wrap(i * 310 - off * 0.45, 2790), s = 0.8 + 0.5 * rnd(i, 91); return <g key={i} transform={`translate(${x},${790 + 20 * rnd(i, 92)}) scale(${s})`}><rect x={-15} y={-130} width={30} height={134} rx={15} fill="#4C9A6E" /><path d="M-15,-50 H-46 V-96 M15,-36 H44 V-80" fill="none" stroke="#4C9A6E" strokeWidth={22} strokeLinecap="round" strokeLinejoin="round" /></g>; })}
    <rect x={-120} y={900} width={2160} height={18} fill="#8E8A98" /><rect x={-120} y={918} width={2160} height={10} fill="#6A6678" />{Array.from({ length: 24 }, (_, i) => <rect key={i} x={wrap(i * 110 - off, 2640)} y={926} width={50} height={26} rx={4} fill="#8A5642" />)}
    {Array.from({ length: 20 }, (_, i) => <ellipse key={i} cx={wrap(i * 140 - off * 1.2, 2800)} cy={1000 + 60 * rnd(i, 93)} rx={26} ry={7} fill="#D8A462" />)}
  </g>);
});

// ------------------------------------------------------------------ a country road seen from beside the car. v px/s, m multiplier
reg('x009_road', (el, p, t, lt) => {
  const off = (el.o0 ?? 0) + fallen(el.v ?? 500, el.m, p, (lt >= 60 ? lt - 60 : lt) + (el.at ?? 0) * (el.sec ?? 8), el.sec ?? 8); const wrap = (x: number, w: number) => (((x % w) + w) % w) - 260;
  return P(el, lt, <g>
    <Grad id="r9s" c={['#2A78C6', '#8CCBEA', '#EAF6E0']} h={880} /><Sun x={1660} y={200} t={t} />{[0, 1, 2].map((i) => <Cloud key={i} x={wrap(i * 800 - off * 0.04, 2500)} y={270 + 50 * i} s={1} />)}
    <path d="M-120,640 Q260,540 660,630 T1420,600 T2040,630 V900 H-120Z" fill="#8CCB8A" />
    {Array.from({ length: 10 }, (_, i) => <Round key={i} x={wrap(i * 290 - off * 0.4, 2900)} y={760} s={0.7 + 0.35 * rnd(i, 95)} c="#4FA765" t={t} />)}
    <rect x={-120} y={740} width={2160} height={140} fill="#6FBE74" />{Array.from({ length: 16 }, (_, i) => <g key={i} transform={`translate(${wrap(i * 170 - off * 0.8, 2720)},0)`}><rect x={0} y={770} width={18} height={96} rx={5} fill="#F4F0E4" /><rect x={0} y={786} width={172} height={14} fill="#F4F0E4" /></g>)}
    <rect x={-120} y={862} width={2160} height={350} fill="#6E7690" /><rect x={-120} y={862} width={2160} height={14} fill="#D9DCE8" />{Array.from({ length: 12 }, (_, i) => <rect key={i} x={wrap(i * 230 - off, 2760)} y={1010} width={130} height={16} rx={6} fill={C.lemon} />)}
  </g>);
});

// ------------------------------------------------------------------ the doctor's room. items: bed, lightbox, window, plant
reg('x009_clinic', (el, p, t, lt) => {
  const h = has(el, ['window', 'bed']);
  return P(el, lt, <g>
    <Wall id="c9w" a="#3E8AA8" b="#A4DCD8" floor="#7FB0C0" planks={false} />
    <rect x={-120} y={560} width={2160} height={16} fill="#FFFFFF" opacity={0.5} /><rect x={-120} y={576} width={2160} height={288} fill="#6FBFC4" opacity={0.6} />
    {Array.from({ length: 11 }, (_, i) => <line key={i} x1={960 + (i - 5) * 210} y1={882} x2={960 + (i - 5) * 340} y2={1210} stroke="#5E90A6" strokeWidth={4} opacity={0.6} />)}
    {h('window') && <Win x={el.wx ?? 300} y={360} w={330} h={270} n={0} t={t} frame="#F2F8FC" />}
    {h('lightbox') && <g transform={`translate(${el.bx ?? 1250},470)`}><rect x={-400} y={-250} width={800} height={500} rx={26} fill="#F2F8FC" /><rect x={-376} y={-226} width={752} height={452} rx={14} fill="#1F3F78" /><Glow id="c9g" x={0} y={0} r={420} c="#8FD0FF" o={0.25} /></g>}
    {h('bed') && <g transform={`translate(${el.dx ?? 1480},884)`}><rect x={-330} y={-250} width={26} height={250} rx={10} fill="#F2F8FC" /><rect x={300} y={-170} width={22} height={170} rx={10} fill="#F2F8FC" /><rect x={-310} y={-130} width={620} height={74} rx={20} fill="#FFFFFF" /><rect x={-290} y={-178} width={150} height={62} rx={26} fill="#EAF3FA" /><path d="M-130,-150 Q90,-172 306,-140 V-70 H-130Z" fill="#5B8DE0" />{[-280, 280].map((x) => <circle key={x} cx={x} cy={-10} r={18} fill="#5E7890" />)}</g>}
    {h('plant') && <Plant x={el.fx ?? 1780} y={884} t={t} s={1.05} />}
  </g>);
});

// ------------------------------------------------------------------ the bathroom. items: tub, mirror, bar (the handle, with shine 0..1)
reg('x009_bath', (el, p, t, lt) => {
  const h = has(el, ['tub', 'mirror']), bar = c01(N(el.bar, p, 0)), sh9 = c01(N(el.shine, p, 0)), bx = el.bx ?? 1330;
  return P(el, lt, <g>
    <rect x={-120} y={-120} width={2160} height={1010} fill="#4FA6B4" />{Array.from({ length: 21 }, (_, i) => Array.from({ length: 9 }, (_, j) => <rect key={i + '-' + j} x={-116 + i * 108} y={-110 + j * 108} width={100} height={100} rx={8} fill={(i + j) % 5 ? '#62B8C2' : '#7CCBCF'} />))}
    <rect x={-120} y={870} width={2160} height={340} fill="#E6D8C4" />{Array.from({ length: 12 }, (_, i) => <line key={i} x1={960 + (i - 5.5) * 190} y1={880} x2={960 + (i - 5.5) * 320} y2={1210} stroke="#C9B498" strokeWidth={5} />)}<rect x={-120} y={862} width={2160} height={20} fill="#F2F8FC" />
    {h('mirror') && <g transform={`translate(${el.mx ?? 380},430)`}><rect x={-130} y={-160} width={260} height={320} rx={120} fill="#F2F8FC" /><rect x={-108} y={-138} width={216} height={276} rx={100} fill="#BFE6F0" /><path d="M-60,40 L30,-90 M-30,80 L70,-60" stroke="#FFFFFF" strokeWidth={12} strokeLinecap="round" opacity={0.7} /></g>}
    {h('tub') && <g transform={`translate(${el.tx ?? 1420},884)`}><path d="M300,-560 V-640 H150 V-600" fill="none" stroke="#E8F2F8" strokeWidth={18} strokeLinecap="round" /><path d="M110,-600 H190 L206,-566 H94Z" fill="#E8F2F8" />{Array.from({ length: 12 }, (_, i) => { const u = (t * 0.9 + rnd(i, 96)) % 1; return <rect key={i} x={104 + 92 * rnd(i, 97)} y={-556 + 330 * u} width={5} height={24} rx={2} fill="#D8F4FA" opacity={0.8 * (1 - u * 0.5)} />; })}<path d="M-330,-230 H330 L300,-40 Q290,0 240,0 H-240 Q-290,0 -300,-40Z" fill="#FFFFFF" /><rect x={-350} y={-250} width={700} height={34} rx={17} fill="#F2F8FC" /><path d="M-290,-70 Q0,-40 290,-70 L286,-30 Q276,0 240,0 H-240 Q-276,0 -286,-30Z" fill="#DCE8F0" /></g>}
    {bar > 0 && <g transform={`translate(${bx},560) scale(${ez(bar)})`}>{sh9 > 0 && <Glow id="b9g" x={0} y={0} r={300} c="#FFF3C8" o={0.8 * sh9} />}<rect x={-170} y={-14} width={340} height={28} rx={14} fill={C.lemon} /><circle cx={-160} r={34} fill="#FFFFFF" /><circle cx={160} r={34} fill="#FFFFFF" /><rect x={-130} y={-8} width={200} height={7} rx={3} fill="#FFFFFF" opacity={0.7} /></g>}
  </g>);
});

// ------------------------------------------------------------------ the hallway with the stairs. rails 0..1; light 0..1 (the lamp goes on)
reg('x009_stairway', (el, p, t, lt) => {
  const r = c01(N(el.rails, p, 0)), L = c01(N(el.light, p, 0)), dk = (1 - L) * 0.45; const m = (c: string) => mix(c, '#2B3A70', dk);
  return P(el, lt, <g>
    <Wall id="s9w" a={m('#C98A6A')} b={m('#F0C79A')} floor={m('#A8693E')} />
    {Array.from({ length: 9 }, (_, i) => <g key={i}><rect x={900 + i * 128} y={820 - i * 82} width={1200} height={90 + i * 82} fill={m(i % 2 ? '#B97C50' : '#C58A5C')} /><rect x={892 + i * 128} y={808 - i * 82} width={1200} height={18} rx={5} fill={m('#F4E2C4')} /></g>)}
    {r > 0 && <g><path d="M870,650 L1930,-30" stroke={m('#FFD36A')} strokeWidth={24} strokeLinecap="round" pathLength={1} strokeDasharray={`${ez(r)} 2`} />{Array.from({ length: 8 }, (_, i) => r > (i + 0.6) / 8 && <line key={i} x1={960 + i * 128} x2={960 + i * 128} y1={816 - i * 82} y2={594 - i * 82} stroke={m('#FFF3DC')} strokeWidth={13} />)}</g>}
    <g transform={`translate(${el.lx ?? 520},0)`}><path d="M0,-120 V210" stroke={m('#7A4836')} strokeWidth={8} /><Glow id="s9g" x={0} y={270} r={620} c="#FFF0B8" o={0.75 * L} /><path d="M-100,280 Q0,120 100,280Z" fill={m(C.lemon)} /><circle cy={288} r={26} fill={mix('#8E94AC', '#FFFDF0', L)} /></g>
    <rect x={170} y={430} width={210} height={450} rx={10} fill={m('#8A5642')} /><rect x={196} y={456} width={158} height={180} rx={6} fill={m('#A8693E')} /><rect x={196} y={660} width={158} height={196} rx={6} fill={m('#A8693E')} /><circle cx={352} cy={660} r={12} fill={C.lemon} />
  </g>);
});
