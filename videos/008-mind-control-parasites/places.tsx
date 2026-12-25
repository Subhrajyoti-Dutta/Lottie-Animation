// Video 008: the full-frame places the story happens in. Drawn in screen coordinates (0..1920 x 0..1080, with 110 px
// spare on every side for the slow camera), placed at x=960, y=540. `items` picks the furniture, so headings always get
// an empty sky or wall. No faces on props, no shadows under the cast; the cast stands at y 960.
import React from 'react';
import { kf } from '../../shared/engine/kf';
import { C } from '../../shared/brand/palette';
import { c01, ez, rnd, mix } from '../../shared/engine/props';
import { P, regPlace, sh, T, has, Glow, Wall, Win, Plant, Shelf } from '../../shared/engine/placekit';

const ST = '#E9DFCF';
const Grad: React.FC<{ id: string; c: string[]; h?: number; y?: number }> = ({ id, c, h = 1330, y = -120 }) => (
  <g><defs><linearGradient id={id} x1={0} y1={0} x2={0} y2={1}>{c.map((k, i) => <stop key={i} offset={i / (c.length - 1)} stopColor={k} />)}</linearGradient></defs><rect x={-120} y={y} width={2160} height={h} fill={`url(#${id})`} /></g>
);
const Stars: React.FC<{ t: number; n?: number; h?: number; o?: number }> = ({ t, n = 80, h = 560, o = 1 }) => (
  <g opacity={o}>{Array.from({ length: n }, (_, i) => <circle key={i} cx={-110 + 2140 * rnd(i, 3)} cy={-110 + h * rnd(i, 4)} r={1.4 + 2.2 * rnd(i, 5)} fill={C.paper} opacity={0.4 + 0.5 * Math.abs(Math.sin(t * 0.8 + i))} />)}</g>
);
const Moon: React.FC<{ x: number; y: number; r?: number; t: number }> = ({ x, y, r = 72, t }) => (
  <g transform={`translate(${x},${y})`}>{[2.3, 1.75, 1.35].map((k, i) => <circle key={i} r={r * k} fill="#FFEFC0" opacity={0.05 + i * 0.03 + 0.01 * Math.sin(t + i)} />)}<circle r={r} fill="#F6EFD8" /><circle cx={-r * 0.3} cy={r * 0.2} r={r * 0.17} fill="#DDD3B6" /><circle cx={r * 0.3} cy={-r * 0.3} r={r * 0.12} fill="#DDD3B6" /><circle cx={r * 0.2} cy={r * 0.45} r={r * 0.09} fill="#DDD3B6" /></g>
);
const Sun: React.FC<{ x: number; y: number; r?: number; t: number }> = ({ x, y, r = 58, t }) => (
  <g transform={`translate(${x},${y})`}><circle r={r * 2} fill="#FFE08A" opacity={0.18} />{Array.from({ length: 12 }, (_, i) => <line key={i} y1={-r * 1.25} y2={-r * 1.6} stroke="#FFD36A" strokeWidth={9} strokeLinecap="round" transform={`rotate(${i * 30 + t * 8})`} />)}<circle r={r} fill="#FFD36A" /></g>
);
const Cloud: React.FC<{ x: number; y: number; s: number; o?: number }> = ({ x, y, s, o = 0.85 }) => (
  <g transform={`translate(${x},${y}) scale(${s})`} opacity={o} fill="#FFFFFF"><ellipse rx={90} ry={26} /><circle cx={-34} cy={-20} r={32} /><circle cx={16} cy={-30} r={42} /><circle cx={58} cy={-12} r={26} /></g>
);
const drift = (t: number, i: number, v = 9) => ((((i * 760 + t * v) % 2500) + 2500) % 2500) - 300;
/** A strip of grass blades that sway; y = the ground they grow from. */
const Blades: React.FC<{ t: number; y: number; n?: number; h?: number; a: string; b: string; x0?: number; x1?: number; seed?: number }> = ({ t, y, n = 90, h = 46, a, b, x0 = -120, x1 = 2040, seed = 0 }) => (
  <g>{Array.from({ length: n }, (_, i) => { const x = x0 + (i + rnd(i, 31 + seed)) * ((x1 - x0) / n), H = h * (0.55 + 0.7 * rnd(i, 32 + seed)), s = 7 * Math.sin(t * 1.2 + x * 0.01); return <path key={i} d={`M${x - 6},${y + 4} Q${x + s * 0.4},${y - H * 0.5} ${x + s},${y - H} Q${x + 3},${y - H * 0.5} ${x + 6},${y + 4}Z`} fill={i % 3 ? a : b} />; })}</g>
);
const Pine: React.FC<{ x: number; y: number; s: number; c: string; snow?: string; t: number }> = ({ x, y, s, c, snow, t }) => (
  <g transform={`translate(${x},${y}) scale(${s}) rotate(${0.6 * Math.sin(t * 0.7 + x)})`}><rect x={-12} y={-40} width={24} height={44} fill="#5A3E3A" />{[0, 1, 2, 3].map((i) => <g key={i}><path d={`M${-104 + i * 20},${-30 - i * 74} L0,${-160 - i * 74} L${104 - i * 20},${-30 - i * 74}Z`} fill={mix(c, C.paper, i * 0.05)} />{snow && <path d={`M${-42 + i * 6},${-108 - i * 74} L0,${-160 - i * 74} L${42 - i * 6},${-108 - i * 74} Q0,${-92 - i * 74} ${-42 + i * 6},${-108 - i * 74}Z`} fill={snow} />}</g>)}</g>
);
const Round: React.FC<{ x: number; y: number; s: number; c: string; t: number }> = ({ x, y, s, c, t }) => (
  <g transform={`translate(${x},${y}) scale(${s})`}><path d="M-16,4 L-9,-170 L9,-170 L16,4Z" fill="#6B4A3C" />{[[-62, -190, 62], [58, -200, 66], [0, -256, 80], [-20, -170, 54], [34, -160, 48]].map(([a, b, r], i) => <circle key={i} cx={a + 3 * Math.sin(t * 0.9 + i + x)} cy={b} r={r} fill={mix(c, C.paper, (i % 3) * 0.06)} />)}</g>
);

// ------------------------------------------------------------------ the pond in the forest at night. ripple 0..1 at (ripX, ripY), glint 0..1.5
regPlace('x008_pondside', (el, p, t, lt) => {
  const rip = kf(el.ripple, p, 0) as number, gl = kf(el.glint, p, 1) as number, rx = el.ripX ?? 1000, ry = el.ripY ?? 850; const mx = el.mx ?? 1660;
  return P(el, lt, <g>
    <Grad id="p8s" c={['#1B1F5E', '#33398A', '#5E62B4']} h={900} /><Stars t={t} /><Moon x={mx} y={210} t={t} />
    <path d="M-120,650 Q200,560 520,640 T1100,610 T1700,630 T2040,600 V900 H-120Z" fill="#37509A" />
    {Array.from({ length: 17 }, (_, i) => <Pine key={i} x={-90 + i * 130 + 50 * rnd(i, 8)} y={724 + 14 * rnd(i, 9)} s={0.52 + 0.34 * rnd(i, 7)} c="#2C5A86" t={t} />)}
    <path d="M-120,716 Q500,692 1000,712 T2040,704 V1210 H-120Z" fill="#2F7A78" /><path d="M-120,716 Q500,692 1000,712 T2040,704" fill="none" stroke="#62B8A2" strokeWidth={6} />
    <ellipse cx={1240} cy={850} rx={650} ry={122} fill="#1F5F74" /><ellipse cx={1240} cy={846} rx={632} ry={110} fill="#3C7FC4" /><ellipse cx={1260} cy={838} rx={560} ry={84} fill="#5596D8" />
    {Array.from({ length: 13 }, (_, i) => { const y = 766 + i * 12, w = (150 - Math.abs(i - 6) * 14) * (0.75 + 0.25 * Math.sin(t * 2 + i)) * (0.7 + 0.4 * gl); return <rect key={i} x={mx - w / 2 + 12 * Math.sin(t * 1.3 + i * 0.9)} y={y} width={w} height={6} rx={3} fill="#FFF3C8" opacity={Math.min(1, 0.68 * gl)} />; })}
    {Array.from({ length: 16 }, (_, i) => { const u = Math.sin(t * 1.6 + i * 1.3); return <rect key={i} x={690 + 1080 * rnd(i, 12)} y={770 + 140 * rnd(i, 13)} width={30 + 30 * rnd(i, 14)} height={4} rx={2} fill="#D8ECFF" opacity={c01(0.35 + 0.35 * u) * Math.min(1.4, gl)} />; })}
    {gl > 1.05 && <Glow id="p8g" x={mx} y={830} r={420} c="#FFF3C8" o={0.5 * (gl - 1)} />}
    {rip > 0 && rip < 1 && [0, 1, 2, 3].map((i) => { const q = c01(rip * 1.6 - i * 0.2); return q > 0 && q < 1 ? <ellipse key={i} cx={rx} cy={ry} rx={24 + 210 * q} ry={6 + 46 * q} fill="none" stroke={C.paper} strokeWidth={5} opacity={0.8 * (1 - q)} /> : null; })}
    {[[760, 960], [1690, 940], [1790, 900]].map(([x, y], i) => <g key={i}>{[-24, 0, 22].map((d, j) => <g key={j} transform={`translate(${x + d},${y}) rotate(${d * 0.3 + 2 * Math.sin(t + i + j)})`}><path d="M0,0 V-150" stroke="#4FA98C" strokeWidth={7} /><rect x={-8} y={-190} width={16} height={56} rx={8} fill="#A8693E" /></g>)}</g>)}
    <path d="M-120,930 Q260,902 620,944 T1300,994 T2040,970 V1210 H-120Z" fill="#3B9482" /><path d="M-120,930 Q260,902 620,944 T1300,994 T2040,970" fill="none" stroke="#7FD0B0" strokeWidth={6} />
    <Blades t={t} y={1010} n={70} a="#4FA98C" b="#6CC0A0" h={56} seed={2} />
    {Array.from({ length: 12 }, (_, i) => <circle key={i} cx={100 + 1700 * rnd(i, 15) + 40 * Math.sin(t * 0.5 + i)} cy={560 + 260 * rnd(i, 16) + 26 * Math.cos(t * 0.6 + i * 2)} r={5} fill="#F4FF9A" opacity={0.35 + 0.6 * Math.abs(Math.sin(t * 1.3 + i))} />)}
  </g>);
});

// ------------------------------------------------------------------ the museum hall where Stella keeps the Control Ladder
regPlace('x008_hall', (el, p, t, lt) => {
  const h = has(el, ['frames', 'bones']);
  return P(el, lt, <g>
    <Wall id="h8w" a="#2F6276" b="#4C9088" floor="#A9704C" />
    {Array.from({ length: 10 }, (_, i) => <rect key={i} x={-80 + i * 224} y={-120} width={8} height={760} fill="#7CC4B0" opacity={0.18} />)}
    <rect x={-120} y={640} width={2160} height={224} fill="#8A5642" />{Array.from({ length: 12 }, (_, i) => <rect key={i} x={-100 + i * 180} y={664} width={150} height={176} rx={8} fill="#9C664C" stroke="#7A4836" strokeWidth={5} />)}<rect x={-120} y={628} width={2160} height={20} fill="#C88E62" />
    {[330, 960, 1590].map((x, i) => <g key={i}><path d={`M${x - 40},-120 V20 M${x + 40},-120 V20`} stroke="#C9B07A" strokeWidth={5} /><path d={`M${x - 80},52 Q${x},-10 ${x + 80},52Z`} fill="#C9B07A" /><Glow id={`h8g${i}`} x={x} y={80} r={300} c="#FFE9A8" o={0.24} /></g>)}
    {h('frames') && [[190, 330, C.flamingo, 0], [420, 400, C.lemon, 1]].map(([x, y, c, k]: any, i) => <g key={i} transform={`translate(${x},${y})`}><rect x={-88} y={-104} width={176} height={208} rx={8} fill="#C88E62" /><rect x={-72} y={-88} width={144} height={176} fill={ST} />{k ? <g><path d={`M0,0 Q-58,${-64 + 5 * Math.sin(t * 2)} -52,0 Q-46,42 0,14 Q46,42 52,0 Q58,${-64 + 5 * Math.sin(t * 2)} 0,0Z`} fill={c} /><rect x={-4} y={-22} width={8} height={56} rx={4} fill="#4A3042" /></g> : <g><ellipse cy={6} rx={34} ry={46} fill={c} /><circle cy={-46} r={18} fill="#4A3042" /><path d="M0,-34 V50 M-34,-6 H-54 M34,-6 H54 M-32,24 L-54,38 M32,24 L54,38" stroke="#4A3042" strokeWidth={6} /></g>}</g>)}
    {h('bones') && <g transform={`translate(${el.bx ?? 1600},640)`}><rect x={-210} y={150} width={420} height={96} rx={8} fill="#7A4836" /><rect x={-190} y={132} width={380} height={22} rx={6} fill="#C88E62" /><path d="M-150,40 Q0,-90 150,44" fill="none" stroke={ST} strokeWidth={16} strokeLinecap="round" />{[-100, -60, -20, 20, 60, 100].map((x, i) => <path key={i} d={`M${x},${-6 - 34 * Math.cos(x / 100)} q-10,54 6,${84 - Math.abs(x) * 0.2}`} fill="none" stroke={ST} strokeWidth={10} strokeLinecap="round" />)}<path d="M-150,40 q-44,-18 -58,12 q14,30 58,8Z M150,44 q50,10 62,62" fill={ST} stroke={ST} strokeWidth={8} strokeLinejoin="round" /><path d="M-96,60 V132 M92,60 V132" stroke={ST} strokeWidth={14} strokeLinecap="round" /></g>}
    <path d="M620,1210 L760,884 H1160 L1300,1210Z" fill="#B8455C" /><path d="M650,1210 L784,884 M1270,1210 L1136,884" stroke="#F0B27A" strokeWidth={9} />
  </g>);
});

// ------------------------------------------------------------------ the cow pasture. day 0 night, 0.5 dusk, 1 full day; sx sun x
const skyAt = (d: number) => (d < 0.5 ? [mix('#1A2160', '#5A4596', d * 2), mix('#3D4794', '#F29A6A', d * 2)] : [mix('#5A4596', '#2A78C6', d * 2 - 1), mix('#F29A6A', '#BFE4F4', d * 2 - 1)]);
regPlace('x008_meadow', (el, p, t, lt) => {
  const d = c01(kf(el.day, p, 1) as number); const [a, b] = skyAt(d); const h = has(el, ['fence', 'barn']); const g = (n: string, m: string) => mix(n, m, d);
  const sy = 780 - 560 * d;
  return P(el, lt, <g>
    <defs><linearGradient id="m8s" x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor={a} /><stop offset={1} stopColor={b} /></linearGradient></defs>
    <rect x={-120} y={-120} width={2160} height={960} fill="url(#m8s)" /><Stars t={t} o={c01(1 - d * 2)} />
    <g opacity={c01(1 - d * 2)}><Moon x={el.sx ?? 300} y={230} t={t} r={60} /></g><g opacity={c01(d * 5)}><Sun x={el.sx ?? 300} y={sy} t={t} /></g>
    {[0, 1, 2].map((i) => <Cloud key={i} x={drift(t, i)} y={270 + i * 70} s={0.9 + 0.25 * i} o={0.25 + 0.6 * d} />)}
    {h('peaks') && <g><path d="M-120,720 L160,470 L330,600 L560,380 L820,650 L1090,430 L1330,620 L1600,400 L2040,700 V900 H-120Z" fill={g('#3F4F96', '#8CB4D0')} /><path d="M560,380 L498,452 L540,470 L572,446 L604,478 L636,460Z M1090,430 L1026,488 L1080,500 L1120,478 L1160,498Z M1600,400 L1528,478 L1580,492 L1620,468 L1680,486Z" fill={C.paper} opacity={0.9} /></g>}
    <path d="M-120,690 Q240,570 640,670 T1400,640 T2040,660 V900 H-120Z" fill={g('#355A8C', '#8CCB8A')} /><path d="M-120,760 Q400,680 960,740 T2040,720 V920 H-120Z" fill={g('#316E86', '#6FBE74')} />
    {[[90, 742, 0.8], [1240, 716, 0.55], [1830, 736, 0.95]].map(([x, y, s], i) => <Round key={i} x={x} y={y} s={s} c={g('#2E6A80', '#4FA765')} t={t} />)}
    {h('barn') && <g transform="translate(1540,752)"><rect x={-90} y={-110} width={180} height={114} fill={g('#7A3658', '#D4564E')} /><path d="M-106,-106 L-60,-168 H60 L106,-106Z" fill={g('#4A3560', '#8A4A44')} /><rect x={-30} y={-66} width={60} height={70} fill={ST} /><path d="M-30,-66 L30,4 M30,-66 L-30,4" stroke={g('#7A3658', '#D4564E')} strokeWidth={6} /></g>}
    <path d="M-120,850 Q500,812 1000,846 T2040,836 V1210 H-120Z" fill={g('#358C84', '#5BB868')} /><path d="M-120,850 Q500,812 1000,846 T2040,836" fill="none" stroke={g('#7FD0B0', '#A8E08A')} strokeWidth={6} />
    {h('fence') && <g>{Array.from({ length: 13 }, (_, i) => <rect key={i} x={-80 + i * 172} y={764} width={16} height={96} rx={5} fill={g('#8A7A96', '#E3CDA4')} />)}<rect x={-120} y={784} width={2160} height={12} rx={4} fill={g('#8A7A96', '#E3CDA4')} /><rect x={-120} y={820} width={2160} height={12} rx={4} fill={g('#8A7A96', '#E3CDA4')} /></g>}
    <Blades t={t} y={905} n={70} a={g('#46A08E', '#7CCB74')} b={g('#62B8A2', '#A0DD80')} h={36} seed={5} /><Blades t={t} y={1062} n={80} a={g('#46A08E', '#7CCB74')} b={g('#62B8A2', '#A0DD80')} h={54} seed={6} />
    {Array.from({ length: 14 }, (_, i) => <g key={i} transform={`translate(${60 + 1800 * rnd(i, 21)},${1000 + 70 * rnd(i, 22)})`}>{[0, 1, 2, 3, 4].map((j) => <circle key={j} cx={8 * Math.cos(j * 1.26)} cy={8 * Math.sin(j * 1.26)} r={6} fill={[C.paper, C.flamingo, C.lemon][i % 3]} />)}<circle r={5} fill={C.tangerine} /></g>)}
  </g>);
});

// ------------------------------------------------------------------ the salt marsh, cut open: sky on top, water below. The surface is at y 470
regPlace('x008_marsh', (el, p, t, lt) => {
  const sf = (x: number, k = 0) => 470 + 7 * Math.sin(x * 0.011 + t * 1.6 + k) + 4 * Math.sin(x * 0.023 - t * 1.1);
  const surf = Array.from({ length: 55 }, (_, i) => `${i ? 'L' : 'M'}${-120 + i * 40},${sf(-120 + i * 40).toFixed(1)}`).join(' ');
  return P(el, lt, <g>
    <Grad id="r8s" c={['#2474BE', '#6FBEE4', '#FFE9C4']} h={620} /><Sun x={el.sx ?? 1660} y={170} t={t} />{[0, 1].map((i) => <Cloud key={i} x={drift(t, i, 11)} y={260 + 60 * i} s={0.9} />)}
    <path d="M-120,410 Q300,370 760,402 T1500,388 T2040,404 V520 H-120Z" fill="#8FBF7A" />{Array.from({ length: 40 }, (_, i) => { const x = -110 + i * 55, H = 50 + 60 * rnd(i, 3); return <path key={i} d={`M${x},470 Q${x + 4 * Math.sin(t + i)},${470 - H * 0.6} ${x + 9 * Math.sin(t * 0.9 + i)},${470 - H}`} stroke={i % 2 ? '#6FA85E' : '#A3CC74'} strokeWidth={8} strokeLinecap="round" fill="none" />; })}
    <defs><linearGradient id="r8w" x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor="#4FC4C8" /><stop offset={1} stopColor="#2A7FA8" /></linearGradient></defs>
    <path d={`${surf} V1210 H-120Z`} fill="url(#r8w)" /><path d={surf} fill="none" stroke="#E6FBFF" strokeWidth={8} opacity={0.9} />
    {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M${240 + i * 370 + 30 * Math.sin(t * 0.3 + i)},480 L${60 + i * 370},960 H${250 + i * 370} L${330 + i * 370 + 30 * Math.sin(t * 0.3 + i)},480Z`} fill="#E6FBFF" opacity={0.1 + 0.04 * Math.sin(t * 0.7 + i)} />)}
    {[[70, 1], [180, 0.7], [1740, 0.85], [1850, 1.1]].map(([x, s], i) => <g key={i} transform={`translate(${x},990) scale(${s})`}>{[-30, 0, 28].map((d, j) => <path key={j} d={`M${d},0 Q${d + 40 * Math.sin(t * 0.9 + i + j)},-130 ${d + 14 * Math.sin(t * 0.7 + j)},-270`} fill="none" stroke={j % 2 ? '#3FA37C' : '#58BF86'} strokeWidth={16} strokeLinecap="round" />)}</g>)}
    <path d="M-120,968 Q300,936 760,966 T1500,956 T2040,970 V1210 H-120Z" fill="#D9B27A" /><path d="M-120,968 Q300,936 760,966 T1500,956 T2040,970" fill="none" stroke="#F2D8A4" strokeWidth={6} />
    {Array.from({ length: 12 }, (_, i) => <ellipse key={i} cx={40 + 1840 * rnd(i, 6)} cy={1000 + 60 * rnd(i, 7)} rx={14 + 16 * rnd(i, 8)} ry={9} fill={i % 2 ? '#C4966A' : '#EFE0C0'} />)}
    {Array.from({ length: 18 }, (_, i) => { const u = (t * (0.07 + 0.05 * rnd(i, 9)) + rnd(i, 10)) % 1; return <circle key={i} cx={60 + 1800 * rnd(i, 11) + 14 * Math.sin(t + i)} cy={980 - 490 * u} r={4 + 6 * rnd(i, 12)} fill="none" stroke="#E6FBFF" strokeWidth={3} opacity={0.6 * Math.sin(u * Math.PI)} />; })}
  </g>);
});

// ------------------------------------------------------------------ a bright laboratory. items: window, shelf, bench, screen, lamp
regPlace('x008_lab', (el, p, t, lt) => {
  const h = has(el, ['window', 'shelf']);
  return P(el, lt, <g>
    <Wall id="l8w" a="#5C78B8" b="#8FB4D6" floor="#6E7FB0" planks={false} />
    {Array.from({ length: 13 }, (_, r) => <line key={r} y1={-120} y2={862} x1={-60 + r * 170} x2={-60 + r * 170} stroke="#C6E0F2" strokeWidth={3} opacity={0.2} />)}<rect x={-120} y={650} width={2160} height={212} fill="#7C9CCB" /><rect x={-120} y={642} width={2160} height={14} fill="#D3E6F0" />
    {Array.from({ length: 11 }, (_, i) => <line key={i} x1={960 + (i - 5) * 210} y1={882} x2={960 + (i - 5) * 340} y2={1210} stroke="#5A6A9C" strokeWidth={4} opacity={0.6} />)}
    {h('window') && <Win x={300} y={390} w={320} h={280} n={0} t={t} frame="#E8F2F8" />}
    {h('shelf') && <g transform="translate(1640,0)">{[330, 500].map((y, r) => <g key={r}><rect x={-190} y={y} width={380} height={16} rx={5} fill="#E8F2F8" />{[0, 1, 2, 3].map((i) => { const c = [C.flamingo, C.aqua, C.lemon, C.grape][(i + r) % 4]; return <g key={i} transform={`translate(${-140 + i * 92},${y})`}>{i % 2 ? <g><rect x={-22} y={-84} width={44} height={84} rx={8} fill="#E8F6FF" opacity={0.55} /><rect x={-22} y={-50 - 4 * Math.sin(t + i)} width={44} height={50 + 4 * Math.sin(t + i)} rx={6} fill={c} /></g> : <g><path d="M-12,-88 V-54 L-36,0 H36 L12,-54 V-88Z" fill="#E8F6FF" opacity={0.55} /><path d="M-24,-28 L-36,0 H36 L24,-28Z" fill={c} />{[0, 1].map((j) => { const u = (t * 0.5 + j / 2 + i * 0.3) % 1; return <circle key={j} cx={-6 + j * 12} cy={-14 - 60 * u} r={5 * (1 - u * 0.5)} fill={c} opacity={0.8 * (1 - u)} />; })}</g>}</g>; })}</g>)}</g>}
    {h('bench') && <g transform={`translate(${el.hx ?? 960},0)`}><rect x={-(el.hw ?? 470)} y={740} width={2 * (el.hw ?? 470)} height={28} rx={8} fill="#F2F8FC" /><rect x={-(el.hw ?? 470) + 20} y={768} width={2 * (el.hw ?? 470) - 40} height={122} fill="#A9C4DE" />{[-1, 0, 1].map((i) => <rect key={i} x={i * ((el.hw ?? 470) * 0.62) - (el.hw ?? 470) * 0.28} y={784} width={(el.hw ?? 470) * 0.56} height={90} rx={8} fill="#93B2D2" />)}</g>}
    {h('board') && <g transform={`translate(${el.bx ?? 960},420)`}><rect x={-500} y={-230} width={1000} height={460} rx={16} fill="#F2F8FC" stroke="#C6D8E8" strokeWidth={16} /></g>}
  </g>);
});

// ------------------------------------------------------------------ the rainforest: light shafts, giant leaves, a mossy floor
regPlace('x008_rainforest', (el, p, t, lt) => {
  const h = has(el, ['big']);
  const leaf = (x: number, y: number, s: number, r: number, c: string, i: number) => <g key={i} transform={`translate(${x},${y}) rotate(${r + 2.5 * Math.sin(t * 0.7 + i)}) scale(${s})`}><path d="M0,0 Q90,-140 0,-330 Q-90,-140 0,0Z" fill={c} /><path d="M0,0 V-300 M0,-90 L40,-140 M0,-90 L-40,-140 M0,-160 L40,-212 M0,-160 L-40,-212" stroke={mix(c, C.paper, 0.25)} strokeWidth={5} fill="none" /></g>;
  return P(el, lt, <g>
    <Grad id="j8s" c={['#1E6E6A', '#3E9C7C', '#9CCB80']} h={1020} />
    {[[150, 60], [420, 44], [700, 34], [1230, 36], [1500, 56], [1800, 70]].map(([x, w], i) => <g key={i}><path d={`M${x - w},900 Q${x - w * 0.6},400 ${x - w * 0.7},-120 H${x + w * 0.7} Q${x + w * 0.6},400 ${x + w},900Z`} fill={mix('#2F7A62', '#6B5A44', 0.45)} opacity={0.75} />{i % 2 === 0 && <path d={`M${x + w * 0.5},-120 Q${x + 90 + 10 * Math.sin(t * 0.5 + i)},240 ${x + w},560`} fill="none" stroke="#5FB06A" strokeWidth={9} opacity={0.8} />}</g>)}
    {[0, 1, 2, 3].map((i) => <path key={i} d={`M${330 + i * 400 + 20 * Math.sin(t * 0.25 + i)},-120 L${130 + i * 400},940 H${330 + i * 400} L${450 + i * 400 + 20 * Math.sin(t * 0.25 + i)},-120Z`} fill="#F6FFC8" opacity={0.12 + 0.04 * Math.sin(t * 0.5 + i)} />)}
    {Array.from({ length: 16 }, (_, i) => leaf(-60 + i * 134, 20 + 30 * rnd(i, 3), 0.7 + 0.4 * rnd(i, 4), 180 + (rnd(i, 5) - 0.5) * 50, ['#2C8A6A', '#3FA672', '#257A62'][i % 3], i))}
    <path d="M-120,850 Q400,806 960,846 T2040,830 V1210 H-120Z" fill="#4F9A54" /><path d="M-120,850 Q400,806 960,846 T2040,830" fill="none" stroke="#9AD678" strokeWidth={7} />
    {h('big') && <g>{[[40, 1000, 1.1, -26], [150, 1010, 0.9, 4], [1780, 1000, 1, -8], [1900, 1010, 1.2, 20]].map(([x, y, s, r], i) => leaf(x, y, s, r, ['#3FA672', '#2C8A6A'][i % 2], i + 20))}</g>}
    {[[330, 940, 0.8], [1560, 930, 1], [1650, 950, 0.7]].map(([x, y, s], i) => <g key={i} transform={`translate(${x},${y}) scale(${s})`}><path d="M-9,0 Q-4,-40 -8,-60 H8 Q4,-40 9,0Z" fill={ST} /><path d="M-44,-56 Q0,-122 44,-56Z" fill={C.tangerine} /><circle cx={-14} cy={-76} r={6} fill={ST} /><circle cx={14} cy={-72} r={5} fill={ST} /></g>)}
    <Blades t={t} y={1064} n={70} a="#5FB85E" b="#8AD070" h={48} seed={9} />
    {Array.from({ length: 22 }, (_, i) => { const u = (t * 0.03 + rnd(i, 14)) % 1; return <circle key={i} cx={-60 + 2040 * rnd(i, 15) + 30 * Math.sin(t * 0.4 + i)} cy={900 - 800 * u} r={3 + 2 * rnd(i, 16)} fill="#F6FFC8" opacity={0.7 * Math.sin(u * Math.PI)} />; })}
  </g>);
});

// ------------------------------------------------------------------ a warm garden corner: old wall, clay pots, and the wasp's burrow
regPlace('x008_garden', (el, p, t, lt) => {
  const h = has(el, ['pots']);
  return P(el, lt, <g>
    <Grad id="g8s" c={['#2A72B4', '#86C4E0', '#FFE6B8']} h={820} /><Sun x={1690} y={200} t={t} r={64} />
    <path d="M-120,560 Q300,470 760,540 T1500,500 T2040,540 V760 H-120Z" fill="#D98A64" />{[[180, 640, 0.9], [980, 620, 0.66], [1500, 640, 0.8]].map(([x, y, s], i) => <Round key={i} x={x} y={y} s={s} c="#8FA85A" t={t} />)}
    <rect x={-120} y={600} width={2160} height={280} fill="#C2705A" />{Array.from({ length: 5 }, (_, r) => Array.from({ length: 15 }, (_, i) => <rect key={r + '-' + i} x={-170 + i * 156 + (r % 2) * 78} y={612 + r * 52} width={146} height={44} rx={6} fill={mix('#D4826A', '#B8604E', rnd(r * 20 + i, 3))} />))}<rect x={-120} y={584} width={2160} height={24} rx={6} fill="#F0B890" />
    {Array.from({ length: 11 }, (_, i) => <path key={i} d={`M${i * 190 + 30},590 q${-24 + 5 * Math.sin(t + i)},70 ${10 * rnd(i, 5)},${90 + 90 * rnd(i, 6)}`} fill="none" stroke="#7FA85A" strokeWidth={8} strokeLinecap="round" />)}
    <path d="M-120,866 Q500,842 1000,866 T2040,858 V1210 H-120Z" fill="#E2B27C" /><path d="M-120,866 Q500,842 1000,866 T2040,858" fill="none" stroke="#FBDDA8" strokeWidth={7} />
    {h('pots') && [[120, 1.1, C.cobalt], [1800, 1.3, C.aqua]].map(([x, s, c]: any, i) => <g key={i}><Plant x={x} y={900} t={t + i} s={s} /></g>)}
    {h('burrow') && <g transform={`translate(${el.ux ?? 1480},960) scale(1.5)`}><path d="M-330,10 Q-210,-250 0,-262 Q210,-250 330,10Z" fill="#B87A54" /><path d="M-330,10 Q-210,-250 0,-262 Q210,-250 330,10" fill="none" stroke="#EBC290" strokeWidth={8} /><path d="M-124,10 Q-130,-168 0,-172 Q130,-168 124,10Z" fill="#6A3E44" /><path d="M-96,10 Q-100,-140 0,-144 Q100,-140 96,10Z" fill="#55323E" />{[[-240, -40, 20], [230, -60, 26], [170, -150, 16], [-150, -170, 18]].map(([x, y, r], i) => <ellipse key={i} cx={x} cy={y} rx={r} ry={r * 0.7} fill="#D9A87A" />)}</g>}
    {Array.from({ length: 16 }, (_, i) => <ellipse key={i} cx={20 + 1880 * rnd(i, 11)} cy={990 + 80 * rnd(i, 12)} rx={8 + 12 * rnd(i, 13)} ry={6} fill={i % 2 ? '#C89664' : '#F6D8A8'} />)}
  </g>);
});

// ------------------------------------------------------------------ high in an oak: the trunk on the right (x 1180), sky, crown
regPlace('x008_oak', (el, p, t, lt) => P(el, lt, <g>
  <Grad id="o8s" c={['#2A78C6', '#7CC2EA', '#E8F6D8']} /><Sun x={1690} y={250} t={t} />{[0, 1, 2].map((i) => <Cloud key={i} x={drift(t, i, 10)} y={260 + i * 130} s={1} />)}
  <path d="M-120,900 Q300,800 760,870 T1500,850 T2040,880 V1210 H-120Z" fill="#8CCB8A" />{[[60, 900, 0.7], [330, 880, 0.55], [600, 890, 0.62], [1760, 890, 0.7]].map(([x, y, s], i) => <Round key={i} x={x} y={y} s={s} c="#5FB070" t={t} />)}
  <path d="M1040,1210 Q1090,760 1100,420 Q1104,200 1090,-120 H1290 Q1270,200 1280,420 Q1300,780 1370,1210Z" fill="#8A5E48" />{Array.from({ length: 9 }, (_, i) => <path key={i} d={`M${1130 + (i % 4) * 40},${60 + i * 120} q${10 - 20 * (i % 2)},44 0,86`} stroke="#6E4838" strokeWidth={8} fill="none" strokeLinecap="round" />)}
  <path d="M1110,560 Q940,520 760,560 L758,584 Q940,560 1108,620Z" fill="#8A5E48" /><path d="M1270,420 Q1460,360 1640,410 L1640,432 Q1460,404 1280,480Z" fill="#8A5E48" /><path d="M1100,300 Q960,210 820,236 L820,254 Q960,250 1098,350Z" fill="#8A5E48" />
  {Array.from({ length: 34 }, (_, i) => { const a = rnd(i, 3) * 6.28, r = 330 * Math.sqrt(rnd(i, 4)); return <circle key={i} cx={1190 + r * 1.75 * Math.cos(a) + 4 * Math.sin(t * 0.8 + i)} cy={-10 + r * 0.46 * Math.sin(a)} r={74 + 40 * rnd(i, 5)} fill={['#4FA765', '#68BC6E', '#3F9660', '#7CCB74'][i % 4]} />; })}
  {[[780, 560], [860, 548], [1600, 404], [1520, 396], [850, 238], [930, 240]].map(([x, y], i) => <g key={i} transform={`translate(${x},${y}) rotate(${(i % 2 ? 40 : -140) + 5 * Math.sin(t * 1.1 + i)})`}><path d="M0,0 Q26,-46 0,-104 Q-26,-46 0,0Z" fill={i % 2 ? '#68BC6E' : '#7CCB74'} /><path d="M0,0 V-90" stroke="#3F9660" strokeWidth={4} /></g>)}
  <path d="M-120,996 Q400,960 960,992 T2040,980 V1210 H-120Z" fill="#5BB868" /><path d="M-120,996 Q400,960 960,992 T2040,980" fill="none" stroke="#A8E08A" strokeWidth={6} /><Blades t={t} y={1070} n={70} a="#7CCB74" b="#A0DD80" h={48} seed={3} />
</g>));

// ------------------------------------------------------------------ inside a body: a soft flowing place with round cells. warm 0..1
regPlace('x008_micro', (el, p, t, lt) => {
  const w = c01(kf(el.warm, p, 0) as number); const h = has(el, ['cells']);
  return P(el, lt, <g>
    <defs><radialGradient id="c8b" cx="50%" cy="45%" r="75%"><stop offset={0} stopColor={mix('#2F9A9E', '#C05C86', w)} /><stop offset={1} stopColor={mix('#1E5488', '#6A3480', w)} /></radialGradient></defs><rect x={-120} y={-120} width={2160} height={1330} fill="url(#c8b)" />
    {[0, 1, 2, 3, 4, 5].map((i) => <path key={i} d={`M-120,${60 + i * 190} C400,${-30 + i * 190 + 40 * Math.sin(t * 0.3 + i)} 700,${180 + i * 190} 1100,${80 + i * 190} S1700,${i * 190} 2040,${110 + i * 190}`} fill="none" stroke={C.paper} strokeWidth={26} opacity={0.06} />)}
    {h('cells') && Array.from({ length: 13 }, (_, i) => { const e = i % 2 ? 1 : -1, x = 960 + e * (560 + 420 * rnd(i, 3)) + 24 * Math.sin(t * 0.4 + i), y = 80 + (i / 13) * 960 + 20 * Math.cos(t * 0.35 + i), r = 60 + 60 * rnd(i, 4), c = mix(['#7FE0CC', '#8FC8F4', '#C8A6F4'][i % 3], '#F6A6C4', w * 0.6); return <g key={i} transform={`translate(${x},${y})`}><ellipse rx={r + 4 * Math.sin(t + i)} ry={r - 4 * Math.sin(t + i)} fill={c} opacity={0.4} /><ellipse rx={r + 4 * Math.sin(t + i)} ry={r - 4 * Math.sin(t + i)} fill="none" stroke={c} strokeWidth={7} opacity={0.8} /><circle cx={r * 0.18} cy={-r * 0.1} r={r * 0.34} fill={c} opacity={0.9} /></g>; })}
    {Array.from({ length: 26 }, (_, i) => <circle key={i} cx={(((2000 * rnd(i, 6) + t * (14 + 20 * rnd(i, 7))) % 2100) + 2100) % 2100 - 90} cy={1060 * rnd(i, 8) + 16 * Math.sin(t * 0.8 + i)} r={4 + 7 * rnd(i, 9)} fill={C.paper} opacity={0.28} />)}
  </g>);
});

// ------------------------------------------------------------------ an old cellar at night: the rat's home
regPlace('x008_cellar', (el, p, t, lt) => {
  const h = has(el, ['crates', 'window']);
  return P(el, lt, <g>
    <Wall id="k8w" a="#4A4684" b="#7A6AA6" floor="#8A6A78" planks={false} />
    {Array.from({ length: 11 }, (_, r) => Array.from({ length: 13 }, (_, i) => rnd(r * 17 + i, 3) > 0.62 && <rect key={r + '-' + i} x={-160 + i * 180 + (r % 2) * 90} y={-60 + r * 84} width={164} height={70} rx={10} fill="#8E80BC" opacity={0.35} />))}
    {h('window') && <Win x={el.wx ?? 330} y={330} w={320} h={210} n={1} t={t} frame="#C9B0A4" />}
    <g transform={`translate(1590,-120) rotate(${1.6 * Math.sin(t * 0.9)})`}><rect x={-4} y={0} width={8} height={250} fill="#3C3560" /><path d="M-56,290 Q-50,244 0,240 Q50,244 56,290Z" fill="#F0B27A" /><circle cy={298} r={24} fill="#FFE9A8" /></g><Glow id="k8g" x={1590} y={200} r={520} c="#FFD98A" o={0.42} />
    {h('hole') && <g><path d="M1390,884 V800 a90,90 0 0 1 180,0 V884Z" fill="#3A2F5A" /><path d="M1390,884 V800 a90,90 0 0 1 180,0 V884" fill="none" stroke="#C9B0A4" strokeWidth={10} /></g>}
    {h('crates') && <g>{[[130, 0, 200], [330, 0, 170], [170, -200, 160]].map(([x, y, s], i) => <g key={i} transform={`translate(${x},${900 + y})`}><rect x={-s / 2} y={-s} width={s} height={s} rx={6} fill="#C58A5C" /><path d={`M${-s / 2 + 12},${-s + 12} L${s / 2 - 12},-12 M${s / 2 - 12},${-s + 12} L${-s / 2 + 12},-12`} stroke="#9A6440" strokeWidth={14} /><rect x={-s / 2} y={-s} width={s} height={s} rx={6} fill="none" stroke="#9A6440" strokeWidth={14} /></g>)}</g>}
  </g>);
});

// ------------------------------------------------------------------ the savanna at sunset (Kenya)
regPlace('x008_savanna', (el, p, t, lt) => P(el, lt, <g>
  <Grad id="v8s" c={['#7A4696', '#E8705C', '#FFC46A']} h={920} /><circle cx={960} cy={640} r={150} fill="#FFE08A" /><circle cx={960} cy={640} r={210} fill="#FFE08A" opacity={0.22} />
  <path d="M-120,720 Q400,680 960,716 T2040,700 V900 H-120Z" fill="#C2684C" />
  {[[230, 770, 1.15], [1690, 760, 1.3]].map(([x, y, s], i) => <g key={i} transform={`translate(${x},${y}) scale(${s})`}><path d="M-12,0 Q-2,-90 -50,-180 M0,0 Q4,-100 54,-184 M-4,-60 Q0,-140 4,-196" stroke="#5A3448" strokeWidth={17} fill="none" strokeLinecap="round" />{[[-90, -196, 90, 26], [70, -204, 110, 30], [0, -232, 120, 30]].map(([a, b, c, d], j) => <ellipse key={j} cx={a + 3 * Math.sin(t * 0.8 + j)} cy={b} rx={c} ry={d} fill={j % 2 ? '#7A6A44' : '#8E7E4C'} />)}</g>)}
  <path d="M-120,850 Q500,816 1000,848 T2040,836 V1210 H-120Z" fill="#E8A652" /><path d="M-120,850 Q500,816 1000,848 T2040,836" fill="none" stroke="#FFD890" strokeWidth={7} /><Blades t={t} y={890} n={90} a="#D4883C" b="#F6C468" h={50} seed={11} /><Blades t={t} y={1066} n={90} a="#D4883C" b="#F6C468" h={66} seed={12} />
</g>));

// ------------------------------------------------------------------ Yellowstone in winter: pines, snow, a steaming spring
regPlace('x008_snow', (el, p, t, lt) => P(el, lt, <g>
  <Grad id="n8s" c={['#2F6CB4', '#8FBFE6', '#F2F0F6']} h={900} /><path d="M-120,640 L220,360 L430,540 L700,300 L1010,600 L1330,340 L1640,560 L2040,380 V820 H-120Z" fill="#8FB0D4" /><path d="M700,300 L610,400 L668,424 L712,392 L760,430 L800,398Z M1330,340 L1240,418 L1306,440 L1350,404 L1410,434Z M220,360 L130,434 L200,452 L246,424 L300,450Z" fill={C.paper} />
  {Array.from({ length: 13 }, (_, i) => <Pine key={i} x={-60 + i * 172 + 60 * rnd(i, 3)} y={800 + 20 * rnd(i, 4)} s={0.7 + 0.45 * rnd(i, 5)} c="#4A8C8A" snow="#F6FAFF" t={t} />)}
  <path d="M-120,810 Q400,770 960,806 T2040,790 V1210 H-120Z" fill="#E6EFFA" /><path d="M-120,810 Q400,770 960,806 T2040,790" fill="none" stroke="#FFFFFF" strokeWidth={8} /><path d="M-120,1010 Q500,970 1100,1010 T2040,996 V1210 H-120Z" fill="#CFE0F4" />
  {Array.from({ length: 60 }, (_, i) => { const u = (t * (0.05 + 0.05 * rnd(i, 6)) + rnd(i, 7)) % 1; return <circle key={i} cx={-100 + 2120 * rnd(i, 8) + 30 * Math.sin(t * 0.7 + i)} cy={-100 + 1200 * u} r={4 + 5 * rnd(i, 9)} fill="#FFFFFF" opacity={0.85} />; })}
</g>));

// ------------------------------------------------------------------ a home kitchen
regPlace('x008_kitchen', (el, p, t, lt) => {
  const h = has(el, ['window', 'shelf']);
  return P(el, lt, <g>
    <Wall id="q8w" a="#F0A884" b="#F8CFA2" floor="#B87A64" />
    <rect x={-120} y={520} width={2160} height={150} fill="#8FD0C4" />{Array.from({ length: 28 }, (_, i) => <line key={i} x1={-110 + i * 78} x2={-110 + i * 78} y1={520} y2={670} stroke="#BCE8DC" strokeWidth={5} />)}<line x1={-120} x2={2040} y1={595} y2={595} stroke="#BCE8DC" strokeWidth={5} />
    <rect x={-120} y={662} width={2160} height={26} rx={6} fill="#FFF3E0" /><rect x={-120} y={688} width={2160} height={186} fill="#4F9A9E" />{Array.from({ length: 12 }, (_, i) => <g key={i}><rect x={-96 + i * 178} y={704} width={160} height={152} rx={10} fill="#5FB0B0" /><rect x={-46 + i * 178} y={722} width={60} height={9} rx={4} fill="#FFF3E0" /></g>)}
    {h('window') && <Win x={el.wx ?? 300} y={330} w={330} h={270} n={0} t={t} frame="#FFF3E0" />}
    {h('shelf') && <g transform="translate(1640,380)"><rect x={-190} y={0} width={380} height={18} rx={6} fill="#A8684C" />{[C.flamingo, C.lemon, C.aqua, C.cobalt].map((c, i) => <g key={i} transform={`translate(${-138 + i * 92},0)`}><rect x={-30} y={-80} width={60} height={80} rx={12} fill={c} /><rect x={-24} y={-94} width={48} height={18} rx={6} fill="#FFF3E0" /></g>)}</g>}
  </g>);
});

// ------------------------------------------------------------------ a sunny town square
regPlace('x008_town', (el, p, t, lt) => P(el, lt, <g>
  <Grad id="w8s" c={['#2A78C6', '#86CAEE', '#FFF0D0']} h={900} /><Sun x={el.sx ?? 1680} y={170} t={t} />{[0, 1, 2].map((i) => <Cloud key={i} x={drift(t, i, 10)} y={260 + 64 * i} s={0.85 + 0.2 * i} />)}
  <path d="M-120,700 Q300,610 800,680 T2040,650 V900 H-120Z" fill="#9AD0A0" />
  {Array.from({ length: 8 }, (_, i) => { const x = 60 + i * 258, H = 210 + 90 * rnd(i, 3), c = ['#F28A8A', '#7FC8C0', '#F6B86A', '#A89CE8', '#F0A0C0', '#8CB8F0', '#F2C878', '#90CC90'][i]; return <g key={i} transform={`translate(${x},878)`}><rect x={-122} y={-H} width={244} height={H} fill={c} /><path d={`M-134,${-H} L0,${-H - 80} L134,${-H}Z`} fill={sh(c, 0.28)} />{[-62, 0, 62].map((w, j) => [0, 1].map((r) => (r === 1 && j === 1 ? null : <g key={j + '-' + r}><rect x={w - 21} y={-H + 26 + r * 84} width={42} height={54} rx={6} fill="#FFF6DC" /><path d={`M${w},${-H + 26 + r * 84} v54`} stroke={sh(c, 0.28)} strokeWidth={4} /></g>)))}<rect x={-24} y={-76} width={48} height={76} rx={8} fill={sh(c, 0.4)} /></g>; })}
  <rect x={-120} y={874} width={2160} height={340} fill="#E6CFA8" /><rect x={-120} y={874} width={2160} height={14} fill="#FFF3DC" />{Array.from({ length: 5 }, (_, r) => Array.from({ length: 14 }, (_, i) => <rect key={r + '-' + i} x={-150 + i * 160 + (r % 2) * 80} y={904 + r * 48} width={146} height={38} rx={10} fill={rnd(r * 20 + i, 4) > 0.5 ? '#DDC298' : '#EEDAB6'} />))}
</g>));
void T; void Shelf;
