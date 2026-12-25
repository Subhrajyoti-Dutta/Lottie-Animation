// Video 006: the full-frame places the story happens in, and the bigger props that act ideas out.
// Places are drawn in screen coordinates (0..1920 x 0..1080, with 110 px spare on every side for the slow
// camera) and are placed at x=960, y=540. `items` picks the furniture, so text always gets an empty wall.
// Rules: palette colours, light from the top right, no faces on props, no shadows under the cast, and every
// value that acts out an idea is keyframed (kf) so it lands on the narrator's word.
import React from 'react';
import { registerElement } from '../../shared/engine/registry';
import { kf } from '../../shared/engine/kf';
import { C, col } from '../../shared/brand/palette';
import { S, c01, ez, rnd, mix } from '../../shared/engine/props';

/** A place opens like an iris, out of `from` (the post-processor in make_scenes.py puts it on the cast member who
 *  carries over), so the next place grows out of one shape instead of dissolving. A carried place has lt >= 60. */
const IRIS = 1.15;
const P = (el: any, lt: number, kids: React.ReactNode) => {
  if (lt >= IRIS) return S(<g transform="translate(-960,-540)">{kids}</g>);
  const [fx, fy] = el.from ?? [960, 520]; const r = 1500 * ez(c01(lt / IRIS)) ** 1.25; const id = `iris6${el.t}`;
  return S(<g transform="translate(-960,-540)"><defs><clipPath id={id}><circle cx={fx} cy={fy} r={Math.max(0.1, r)} /></clipPath></defs><g clipPath={`url(#${id})`}>{kids}</g><circle cx={fx} cy={fy} r={r} fill="none" stroke={C.lemon} strokeWidth={14 * (1 - lt / IRIS)} opacity={0.7} /></g>);
};
/** Registers a place. When the same place carries over with other furniture (`was` = the old items, `swap` 0..1), the
 *  furniture blends from one set to the other instead of popping. */
const regPlace = (name: string, fn: (el: any, p: number, t: number, lt: number) => React.ReactNode) => registerElement(name, (el, p, t, lt) => {
  const k = el.was ? c01(kf(el.swap, p, 1)) : 1;
  return k >= 1 ? fn(el, p, t, lt) : S(<g><g>{fn({ ...el, items: el.was }, p, t, lt)}</g><g opacity={ez(k)}>{fn(el, p, t, lt)}</g></g>);
});
const sh = (c: string, m = 0.3) => mix(c, C.deep, m);
const T: React.FC<{ x: number; y: number; s: number; c?: string; a?: any; f?: string; o?: number; children: React.ReactNode }> = ({ x, y, s, c = C.paper, a = 'middle', f = 'Fredoka', o = 1, children }) => (
  <text x={x} y={y} textAnchor={a} fontFamily={f} fontWeight={600} fontSize={s} fill={c} opacity={o}>{children}</text>
);
const has = (el: any, dflt: string[]) => { const it: string[] = el.items ?? dflt; return (k: string) => it.includes(k); };
const Glow: React.FC<{ id: string; x: number; y: number; r: number; c: string; o?: number }> = ({ id, x, y, r, c, o = 0.35 }) => (
  <g><defs><radialGradient id={id}><stop offset={0} stopColor={c} stopOpacity={1} /><stop offset={1} stopColor={c} stopOpacity={0} /></radialGradient></defs><circle cx={x} cy={y} r={r} fill={`url(#${id})`} opacity={o} /></g>
);
const Wall: React.FC<{ id: string; a: string; b: string; floor: string; y?: number; planks?: boolean }> = ({ id, a, b, floor, y = 880, planks = true }) => (
  <g>
    <defs><linearGradient id={id} x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor={a} /><stop offset={1} stopColor={b} /></linearGradient></defs>
    <rect x={-120} y={-120} width={2160} height={y + 122} fill={`url(#${id})`} />
    <rect x={-120} y={y} width={2160} height={330} fill={floor} />
    {planks && Array.from({ length: 5 }, (_, i) => <line key={i} x1={-120} x2={2040} y1={y + 42 + i * 40} y2={y + 42 + i * 40} stroke={sh(floor, 0.25)} strokeWidth={4} />)}
    <rect x={-120} y={y - 18} width={2160} height={20} fill={sh(b, 0.35)} />
  </g>
);
const Win: React.FC<{ x: number; y: number; w?: number; h?: number; n: number; t: number; frame?: string }> = ({ x, y, w = 300, h = 270, n, t, frame = '#E9DFCF' }) => (
  <g transform={`translate(${x},${y})`}>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={8} fill={mix('#8CCBEA', '#131B4A', n)} />
    <circle cx={w * 0.22} cy={-h * 0.2} r={26} fill={mix(C.lemon, '#F3EFE4', n)} />
    {n > 0.05 && Array.from({ length: 14 }, (_, i) => <circle key={i} cx={-w / 2 + 14 + (w - 28) * rnd(i, 3)} cy={-h / 2 + 12 + (h - 90) * rnd(i, 4)} r={1.6 + 1.6 * rnd(i, 5)} fill={C.paper} opacity={n * (0.4 + 0.5 * Math.abs(Math.sin(t + i)))} />)}
    {n < 0.95 && [0, 1].map((i) => <ellipse key={i} cx={-w / 2 + 50 + ((t * 7 + i * 130) % (w - 100))} cy={-h * 0.18 + i * 44} rx={34} ry={11} fill={C.paper} opacity={0.8 * (1 - n)} />)}
    <path d={`M${-w / 2},${h / 2} L${-w / 2},${h * 0.24} Q${-w * 0.2},${h * 0.06} 0,${h * 0.24} T${w / 2},${h * 0.2} L${w / 2},${h / 2}Z`} fill={mix('#4FA98C', '#1C3A5C', n)} />
    <path d={`M${-w / 2},0 H${w / 2} M0,${-h / 2} V${h / 2}`} stroke={frame} strokeWidth={9} />
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={8} fill="none" stroke={frame} strokeWidth={16} />
  </g>
);
const Plant: React.FC<{ x: number; y: number; t: number; s?: number }> = ({ x, y, t, s = 1 }) => (
  <g transform={`translate(${x},${y}) scale(${s})`}>
    {[-52, -28, -6, 18, 42].map((a, i) => <path key={i} d="M0,0 Q-26,-90 0,-170 Q26,-90 0,0Z" fill={i % 2 ? '#3FAE8E' : '#2F8F78'} transform={`translate(0,-70) rotate(${a + 2.5 * Math.sin(t * 1.1 + i)})`} />)}
    <path d="M-46,-80 H46 L34,0 H-34Z" fill={C.tangerine} /><rect x={-52} y={-88} width={104} height={20} rx={6} fill={sh(C.tangerine, 0.2)} />
  </g>
);
const Shelf: React.FC<{ x: number; y: number; w: number; h: number; rows: number; wood: string }> = ({ x, y, w, h, rows, wood }) => {
  const rh = h / rows; const out: React.ReactNode[] = [];
  const cs = [C.flamingo, C.cobalt, C.aqua, C.lemon, C.tangerine, C.grape];
  for (let r = 0; r < rows; r++) {
    let bx = -w / 2 + 16, i = 0;
    while (bx < w / 2 - 40) {
      const bw = 18 + 16 * rnd(r * 31 + i, 6), bh = rh * (0.55 + 0.28 * rnd(r * 31 + i, 7));
      if (rnd(r * 31 + i, 8) > 0.12) out.push(<rect key={r + '-' + i} x={bx} y={-h / 2 + (r + 1) * rh - 8 - bh} width={bw} height={bh} rx={3} fill={mix(cs[(r * 5 + i) % 6], '#3A2C4E', 0.42)} />);
      bx += bw + 4; i++;
    }
    out.push(<rect key={'s' + r} x={-w / 2} y={-h / 2 + (r + 1) * rh - 8} width={w} height={12} fill={wood} />);
  }
  return <g transform={`translate(${x},${y})`}><rect x={-w / 2} y={-h / 2} width={w} height={h} fill={sh(wood, 0.55)} />{out}<rect x={-w / 2} y={-h / 2} width={w} height={h} rx={6} fill="none" stroke={wood} strokeWidth={16} /></g>;
};

// ------------------------------------------------------------------ Ollie's living room (night 0..1)
regPlace('x006_home', (el, p, t, lt) => {
  const n = c01(kf(el.night, p, 0)); const h = has(el, ['window', 'sofa', 'plant', 'frames']);
  return P(el, lt, <g>
    <Wall id={`h6w${Math.round(n * 50)}`} a={mix('#2C4778', '#191E44', n)} b={mix('#40699A', '#2B2F62', n)} floor={mix('#8A5E48', '#4A3446', n)} />
    {h('window') && <Win x={330} y={400} n={n} t={t} />}
    {h('frames') && [[1420, 300, 130, 100, C.flamingo], [1590, 270, 110, 140, C.aqua], [1590, 440, 130, 90, C.lemon]].map(([x, y, w, hh, c]: any, i) => (
      <g key={i} transform={`translate(${x},${y})`}><rect x={-w / 2} y={-hh / 2} width={w} height={hh} rx={5} fill="#E9DFCF" /><rect x={-w / 2 + 10} y={-hh / 2 + 10} width={w - 20} height={hh - 20} fill={mix(c, '#2B2F62', 0.35 + 0.3 * n)} /><path d={`M${-w / 2 + 10},${hh / 2 - 10} L${-w * 0.1},${-hh * 0.05} L${w * 0.12},${hh * 0.2} L${w * 0.28},${hh * 0.02} L${w / 2 - 10},${hh / 2 - 10}Z`} fill="#E9DFCF" opacity={0.7} /></g>))}
    {h('lamp') && <g transform="translate(95,0)">{n > 0.02 && <Glow id="h6lamp" x={1700} y={470} r={330} c={C.lemon} o={0.3 * n} />}<rect x={1694} y={480} width={12} height={400} fill="#D9C9A8" /><path d="M1640,500 L1664,410 H1736 L1760,500Z" fill={mix('#D8B25A', C.lemon, n)} /><ellipse cx={1700} cy={884} rx={54} ry={10} fill="#B9A888" /></g>}
    {h('sofa') && <g transform="translate(1440,0)"><rect x={-230} y={640} width={460} height={190} rx={40} fill={mix('#8357C9', '#4B3A86', n)} /><rect x={-262} y={715} width={76} height={175} rx={34} fill={mix('#6D45B0', '#3E3072', n)} /><rect x={186} y={715} width={76} height={175} rx={34} fill={mix('#6D45B0', '#3E3072', n)} /><rect x={-190} y={775} width={186} height={85} rx={20} fill={mix('#9A70DC', '#58469A', n)} /><rect x={4} y={775} width={186} height={85} rx={20} fill={mix('#9A70DC', '#58469A', n)} /><rect x={-186} y={850} width={372} height={34} fill={mix('#6D45B0', '#3E3072', n)} /></g>}
    {h('bed') && <g><rect x={1080} y={560} width={34} height={330} rx={12} fill="#8E6A54" /><rect x={1690} y={660} width={30} height={230} rx={12} fill="#8E6A54" /><rect x={1100} y={760} width={600} height={90} rx={14} fill="#E9DFCF" /><rect x={1120} y={700} width={150} height={80} rx={32} fill={C.paper} /></g>}
    {h('plant') && <Plant x={150} y={886} t={t} />}
  </g>);
});

/** The blanket in front of whoever sleeps in the bed of x006_home. breathes. */
registerElement('x006_blanket', (el, p, t) => { const b = 7 * Math.sin(t * 1.4); return S(<g><path d={`M-150,60 L-150,${-20 - b} Q-60,${-70 - b} 60,${-40 - b} Q180,${-30} 280,-14 L280,60Z`} fill={C.cobalt} /><path d={`M-150,${-20 - b} Q-60,${-70 - b} 60,${-40 - b}`} stroke="#8FB4FF" strokeWidth={14} fill="none" strokeLinecap="round" />{[0, 1, 2, 3].map((i) => <circle key={i} cx={-70 + i * 90} cy={20 - b * 0.4} r={13} fill="#8FB4FF" opacity={0.6} />)}</g>); });

// ------------------------------------------------------------------ an old study (1880s, 1920s)
regPlace('x006_study', (el, p, t, lt) => {
  const h = has(el, ['window', 'shelf', 'desk', 'lamp']); const f = 0.85 + 0.15 * Math.sin(t * 7) * Math.sin(t * 3.1);
  return P(el, lt, <g>
    <Wall id="s6w" a="#2B3A4C" b="#3F5558" floor="#6B4736" />
    {Array.from({ length: 24 }, (_, i) => <line key={i} x1={-100 + i * 90} x2={-100 + i * 90} y1={-120} y2={690} stroke="#4A6364" strokeWidth={3} opacity={0.35} />)}
    {el.items?.length !== 0 && <g><rect x={-120} y={690} width={2160} height={172} fill="#4C352E" />{Array.from({ length: 14 }, (_, i) => <rect key={i} x={-90 + i * 154} y={712} width={128} height={126} rx={5} fill="none" stroke="#6B4C3D" strokeWidth={6} />)}</g>}
    {h('window') && <Win x={280} y={390} w={250} h={330} n={0.25} t={t} frame="#8A6A50" />}
    {h('shelf') && <Shelf x={1660} y={500} w={330} h={740} rows={5} wood="#7A5640" />}
    {h('desk') && <g transform={`translate(${el.deskX ?? 1240},0)`}><rect x={-230} y={742} width={460} height={28} rx={6} fill="#A87350" /><rect x={-212} y={770} width={150} height={150} fill="#8A5B40" /><rect x={-198} y={786} width={122} height={52} rx={4} fill="#9C694A" /><rect x={-198} y={850} width={122} height={52} rx={4} fill="#9C694A" /><circle cx={-137} cy={812} r={6} fill={C.lemon} /><circle cx={-137} cy={876} r={6} fill={C.lemon} /><rect x={186} y={770} width={24} height={150} fill="#8A5B40" />
      {h('lamp') && <g transform="translate(160,0)"><Glow id="s6lamp" x={0} y={640} r={230} c={C.lemon} o={0.34 * f} /><path d="M-30,742 Q-34,712 0,706 Q34,712 30,742Z" fill="#C79A4A" /><path d="M-20,706 V636 Q0,606 20,636 V706Z" fill="#F5EBCB" opacity={0.5} /><path d={`M0,${690} Q-13,672 0,${646 - 6 * f} Q13,672 0,690Z`} fill={C.tangerine} /><path d="M0,690 Q-6,680 0,666 Q6,680 0,690Z" fill={C.lemon} /></g>}
      {h('papers') && <g><rect x={-150} y={728} width={150} height={14} fill={C.paper} /><rect x={-140} y={716} width={140} height={12} fill="#E3D9C6" /></g>}</g>}
  </g>);
});

// ------------------------------------------------------------------ a modern lab
regPlace('x006_lab', (el, p, t, lt) => {
  const h = has(el, ['screens', 'bench', 'window']);
  const wave = (x0: number, w: number, y: number, k: number) => Array.from({ length: 25 }, (_, i) => `${i ? 'L' : 'M'}${x0 + (w * i) / 24},${y + 16 * Math.sin(i * 0.9 + t * 2.4 + k) * Math.sin(i * 0.31 + t + k)}`).join(' ');
  return P(el, lt, <g>
    <Wall id="l6w" a="#1F3160" b="#31508A" floor="#3B4B78" planks={false} />
    {Array.from({ length: 9 }, (_, i) => <line key={i} x1={960 + (i - 4) * 260} y1={880} x2={960 + (i - 4) * 420} y2={1200} stroke="#2E3C66" strokeWidth={4} />)}
    <line x1={-120} x2={2040} y1={975} y2={975} stroke="#2E3C66" strokeWidth={4} />
    {[260, 960, 1660].map((x) => <g key={x}><rect x={x - 130} y={-16} width={260} height={22} rx={8} fill="#DCE8FF" opacity={0.85} /></g>)}
    {h('window') && <Win x={300} y={400} w={280} h={250} n={0.1} t={t} frame="#C9D6F2" />}
    {h('screens') && <g>{[[1480, 330], [1700, 330]].map(([x, y], i) => <g key={i}><rect x={x - 100} y={y - 75} width={200} height={150} rx={10} fill="#0F1838" stroke="#8FA6D8" strokeWidth={8} /><path d={wave(x - 82, 164, y - 20, i)} stroke={i ? C.lemon : C.aqua} strokeWidth={5} fill="none" /><path d={wave(x - 82, 164, y + 30, i + 2)} stroke={i ? C.flamingo : C.cobalt} strokeWidth={5} fill="none" /></g>)}</g>}
    {h('bench') && <g><rect x={1330} y={735} width={520} height={24} rx={6} fill="#DCE8FF" /><rect x={1350} y={759} width={480} height={130} fill="#6E86C0" />{[0, 1, 2].map((i) => <rect key={i} x={1366 + i * 156} y={776} width={136} height={96} rx={6} fill="#5E76B0" />)}
      {[[1420, C.aqua], [1510, C.flamingo], [1770, C.lemon]].map(([x, c]: any, i) => <g key={i} transform={`translate(${x},735)`}><path d="M-10,-86 V-52 L-34,-6 Q-36,0 -28,0 H28 Q36,0 34,-6 L10,-52 V-86Z" fill="#DCE8FF" opacity={0.35} /><path d="M-24,-26 L-34,-6 Q-36,0 -28,0 H28 Q36,0 34,-6 L24,-26Z" fill={c} opacity={0.85} />{[0, 1, 2].map((j) => <circle key={j} cx={-8 + 8 * j} cy={-14 - ((t * 22 + j * 17 + i * 9) % 46)} r={3.4} fill={C.paper} opacity={0.7} />)}</g>)}
      <g transform="translate(1640,735)"><rect x={-44} y={-12} width={88} height={12} rx={5} fill="#40507E" /><path d="M20,-12 Q46,-60 4,-92" stroke="#C9D6F2" strokeWidth={13} fill="none" /><rect x={-26} y={-112} width={26} height={74} rx={8} fill="#C9D6F2" transform="rotate(24,-10,-80)" /></g></g>}
  </g>);
});

// ------------------------------------------------------------------ a hospital room, then an old age: Henry's quiet room
regPlace('x006_ward', (el, p, t, lt) => {
  const h = has(el, ['window', 'bed']);
  return P(el, lt, <g>
    <Wall id="w6w" a="#2C5468" b="#46828A" floor="#54707E" planks={false} />
    <rect x={-120} y={650} width={2160} height={14} fill="#6FB0B0" opacity={0.6} />
    {Array.from({ length: 12 }, (_, i) => <line key={i} x1={i * 190 - 60} x2={i * 230 - 260} y1={880} y2={1200} stroke="#486270" strokeWidth={4} />)}
    {h('window') && <Win x={300} y={400} n={c01(kf(el.night, p, 0))} t={t} />}
    {h('bed') && <g><rect x={1330} y={560} width={24} height={320} rx={10} fill="#D5E4EA" /><rect x={1790} y={660} width={22} height={220} rx={10} fill="#D5E4EA" /><rect x={1340} y={740} width={460} height={76} rx={16} fill={C.paper} /><rect x={1500} y={728} width={300} height={92} rx={16} fill="#7FB8D8" /><rect x={1360} y={692} width={120} height={58} rx={24} fill="#F7FBFC" /></g>}
  </g>);
});

// ------------------------------------------------------------------ a nursery (first memories)
regPlace('x006_nursery', (el, p, t, lt) => {
  const h = has(el, ['window', 'crib', 'mobile', 'stars']);
  return P(el, lt, <g>
    <Wall id="n6w" a="#3A3570" b="#5B559C" floor="#8A6470" />
    {h('stars') && Array.from({ length: 34 }, (_, i) => { const x = -60 + 2040 * rnd(i, 41), y = 30 + 780 * rnd(i, 42); return <path key={i} d="M0,-9 L2.6,-2.6 L9,0 L2.6,2.6 L0,9 L-2.6,2.6 L-9,0 L-2.6,-2.6Z" fill="#9C95DC" opacity={0.45} transform={`translate(${x},${y})`} />; })}
    {h('window') && <Win x={290} y={400} n={0.85} t={t} frame="#CFC6F2" />}
    {h('mobile') && <g transform="translate(1640,-10)"><line x1={0} x2={0} y1={-110} y2={150} stroke="#CFC6F2" strokeWidth={5} />{[0, 1, 2, 3].map((i) => { const a = t * 0.5 + (i * Math.PI) / 2; const x = 150 * Math.cos(a), d = Math.sin(a); return <g key={i} opacity={0.8 + 0.2 * d}><path d={`M0,150 Q${x * 0.6},140 ${x},168 V${238 + 6 * Math.sin(t + i)}`} stroke="#CFC6F2" strokeWidth={4} fill="none" /><g transform={`translate(${x},${268 + 6 * Math.sin(t + i)}) scale(${1 + 0.15 * d})`}>{i % 2 ? <path d="M0,-32 L9,-10 L32,-8 L14,8 L20,30 L0,18 L-20,30 L-14,8 L-32,-8 L-9,-10Z" fill={C.lemon} /> : <circle r={27} fill={i ? C.aqua : C.flamingo} />}</g></g>; })}</g>}
    {h('crib') && <g><rect x={1320} y={700} width={480} height={150} rx={10} fill="#4B4585" /><rect x={1330} y={792} width={460} height={52} rx={14} fill={C.paper} />{Array.from({ length: 11 }, (_, i) => <rect key={i} x={1326 + i * 46} y={640} width={12} height={224} rx={6} fill="#E9DFCF" />)}<rect x={1306} y={626} width={508} height={24} rx={12} fill="#E9DFCF" /><rect x={1306} y={852} width={508} height={24} rx={12} fill="#E9DFCF" /><rect x={1312} y={626} width={18} height={270} rx={8} fill="#D6C9B4" /><rect x={1790} y={626} width={18} height={270} rx={8} fill="#D6C9B4" /></g>}
    {h('blocks') && [['A', 1420, 838, C.flamingo], ['B', 1500, 838, C.aqua], ['C', 1460, 760, C.lemon]].map(([s, x, y, c]: any) => <g key={s} transform={`translate(${x},${y})`}><rect x={-38} y={-38} width={76} height={76} rx={10} fill={c} /><T x={0} y={18} s={50} c={C.ink}>{s}</T></g>)}
  </g>);
});

// ------------------------------------------------------------------ inside the brain: a glowing archive (calm 0..1 = asleep)
regPlace('x006_mind', (el, p, t, lt) => {
  const q = c01(kf(el.calm, p, 0)); const h = has(el, ['cells', 'shelves']);
  const cell = (x: number, y: number, s: number, k: number) => {
    const c = [C.flamingo, C.aqua, C.lemon, '#9FA8FF'][k % 4]; const arms = [0, 58, 118, 175, 232, 300];
    return <g key={k} transform={`translate(${x},${y}) scale(${s})`} opacity={0.55}>
      {arms.map((a, i) => <path key={i} d={`M0,0 Q${40},${-12 + 10 * Math.sin(t * 0.8 + i + k)} ${78 + 26 * rnd(k * 7 + i, 9)},${8 * Math.sin(t * 0.6 + i)}`} stroke="#8D6BD0" strokeWidth={9} fill="none" strokeLinecap="round" transform={`rotate(${a + 20 * rnd(k, i)})`} />)}
      <circle r={30} fill="#A886E8" /><circle r={13} fill={c} opacity={(1 - 0.6 * q) * (0.5 + 0.5 * Math.abs(Math.sin(t * (1.4 - 0.9 * q) + k * 1.7)))} />
    </g>;
  };
  return P(el, lt, <g>
    <defs><radialGradient id={`m6b${Math.round(q * 40)}`} cx="50%" cy="42%" r="75%"><stop offset={0} stopColor={mix('#5B3A9C', '#2C2A6E', q)} /><stop offset={0.65} stopColor={mix('#3A2570', '#1B1C4C', q)} /><stop offset={1} stopColor={mix('#221650', '#10112F', q)} /></radialGradient></defs>
    <rect x={-120} y={-120} width={2160} height={1320} fill={`url(#m6b${Math.round(q * 40)})`} />
    {[0, 1, 2, 3].map((i) => <path key={i} d={`M-120,${60 + i * 26} C300,${-90 + i * 70} 640,${150 + i * 10} 980,${10 + i * 34} S1700,${-60 + i * 66} 2040,${70 + i * 20}`} stroke="#7A56C4" strokeWidth={26} fill="none" opacity={0.12} strokeLinecap="round" />)}
    {h('cells') && [[150, 330, 1.1], [1790, 300, 1.2], [90, 640, 0.8], [1850, 640, 0.9], [430, 200, 0.6], [1480, 210, 0.6]].map(([x, y, s], k) => cell(x, y, s, k))}
    {h('shelves') && [[330, 5], [1590, 5]].map(([x, r], s) => <g key={s} transform={`translate(${x},0)`}><rect x={-190} y={330} width={380} height={552} rx={16} fill="#2B1C58" />{Array.from({ length: (r as number) * 4 }, (_, i) => { const g = 0.45 + 0.4 * Math.abs(Math.sin(t * 0.9 + i * 2.1 + s)); return <rect key={i} x={-172 + (i % 4) * 88} y={352 + Math.floor(i / 4) * 106} width={78} height={76} rx={10} fill={[C.flamingo, C.aqua, C.lemon, C.tangerine, '#9FA8FF'][(i * 3 + s) % 5]} opacity={g * (0.55 - 0.15 * q)} />; })}{[0, 1, 2, 3, 4].map((i) => <rect key={i} x={-190} y={434 + i * 106} width={380} height={12} fill="#7A56C4" />)}<rect x={-190} y={330} width={380} height={552} rx={16} fill="none" stroke="#7A56C4" strokeWidth={14} /></g>)}
    <path d="M-120,884 Q480,856 960,880 T2040,872 V1200 H-120Z" fill={mix('#4A2F8C', '#262659', q)} />
    <path d="M-120,1000 Q500,970 1000,1004 T2040,990 V1200 H-120Z" fill={mix('#3D2676', '#1E1E4A', q)} />
    {Array.from({ length: 9 }, (_, i) => { const u = (t * (0.05 - 0.025 * q) + i / 9) % 1; return <circle key={i} cx={-60 + 2040 * u} cy={760 - 470 * rnd(i, 31) + 24 * Math.sin(t + i * 2)} r={5} fill={C.lemon} opacity={0.5 * Math.sin(u * Math.PI)} />; })}
  </g>);
});

// ------------------------------------------------------------------ the beach (old idea: footprints wear away). n: steps so far; wash 0..1
regPlace('x006_beach', (el, p, t, lt) => {
  const n = kf(el.n, p, 0), w = c01(kf(el.wash, p, 0));
  const edge = 850 + 14 * Math.sin(t * 0.9) + 190 * Math.sin(Math.PI * c01(w * 1.0)) * 1;
  return P(el, lt, <g>
    <defs><linearGradient id="b6s" x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor="#3A3F86" /><stop offset={0.6} stopColor="#B0628E" /><stop offset={1} stopColor="#F39A6B" /></linearGradient></defs>
    <rect x={-120} y={-120} width={2160} height={800} fill="url(#b6s)" />
    <circle cx={1450} cy={560} r={92} fill={C.lemon} /><Glow id="b6g" x={1450} y={560} r={330} c={C.lemon} o={0.35} />
    <rect x={-120} y={640} width={2160} height={560} fill="#E2B27E" />
    {Array.from({ length: 80 }, (_, i) => <circle key={i} cx={-60 + 2040 * rnd(i, 21)} cy={860 + 260 * rnd(i, 22)} r={2.4} fill="#B98A5C" />)}
    {Array.from({ length: 11 }, (_, i) => { const k = ez(c01(n - i)) * (1 - ez(c01(w * 2.2 - 0.5 - rnd(i, 23) * 0.4))); return k > 0 ? <g key={i} transform={`translate(${190 + i * 142},${i % 2 ? 1002 : 958}) rotate(84)`} opacity={k}><ellipse rx={13} ry={25} fill="#A97748" /><ellipse cy={34} rx={10} ry={11} fill="#A97748" /></g> : null; })}
    <path d={`M-120,640 H2040 V${edge} ${Array.from({ length: 19 }, (_, i) => `Q${2040 - i * 120 + 0 - 60},${edge + (i % 2 ? 24 : -18) + 8 * Math.sin(t * 1.6 + i)} ${2040 - (i + 1) * 120},${edge}`).join(' ')}Z`} fill="#3F86B8" />
    <path d={`M2040,${edge} ${Array.from({ length: 19 }, (_, i) => `Q${2040 - i * 120 - 60},${edge + (i % 2 ? 24 : -18) + 8 * Math.sin(t * 1.6 + i)} ${2040 - (i + 1) * 120},${edge}`).join(' ')}`} stroke={C.paper} strokeWidth={14} fill="none" opacity={0.85} strokeLinecap="round" />
    {[0, 1, 2, 3, 4, 5].map((i) => <path key={i} d={`M${120 + i * 320 + 30 * Math.sin(t * 0.5 + i)},${686 + (i % 3) * 40} q40,-14 80,0 t80,0`} stroke="#8CC4E4" strokeWidth={6} fill="none" opacity={0.6} strokeLinecap="round" />)}
    {[0, 1].map((i) => <path key={i} d={`M${-60 + ((t * 60 + i * 900) % 2100)},${250 + i * 70} q22,${-20 - 8 * Math.sin(t * 5 + i)} 40,0 q18,${-20 - 8 * Math.sin(t * 5 + i)} 40,0`} stroke={C.paper} strokeWidth={6} fill="none" strokeLinecap="round" />)}
  </g>);
});

// ------------------------------------------------------------------ the park (dogs)
regPlace('x006_park', (el, p, t, lt) => P(el, lt, <g>
  <defs><linearGradient id="p6s" x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor="#2F5FA8" /><stop offset={1} stopColor="#7FBFE0" /></linearGradient></defs>
  <rect x={-120} y={-120} width={2160} height={1000} fill="url(#p6s)" />
  {[0, 1, 2].map((i) => { const x = -200 + ((t * 9 + i * 760) % 2300); return <g key={i} transform={`translate(${x},${330 + i * 40})`} opacity={0.5}><ellipse rx={90} ry={24} fill={C.paper} /><ellipse cx={-24} cy={-18} rx={46} ry={28} fill={C.paper} /></g>; })}
  <path d="M-120,760 Q300,600 760,740 T1500,700 T2040,740 V1200 H-120Z" fill="#3E8F7C" />
  {[[130, 1.1], [1800, 1.2], [1600, 0.8]].map(([x, s], i) => <g key={i} transform={`translate(${x},880) scale(${s}) rotate(${0.7 * Math.sin(t * 0.8 + i)})`}><rect x={-14} y={-190} width={28} height={200} fill="#7A5640" /><circle cy={-250} r={92} fill="#2F7A66" /><circle cx={-58} cy={-200} r={62} fill="#2F7A66" /><circle cx={58} cy={-206} r={66} fill="#37907A" /></g>)}
  <path d="M-120,872 Q600,850 1200,874 T2040,866 V1200 H-120Z" fill="#4BA587" /><path d="M-120,1010 Q700,960 2040,1016 V1200 H-120Z" fill="#D9BD8C" />
  {Array.from({ length: 26 }, (_, i) => <path key={i} d={`M0,0 q${-4 + 3 * Math.sin(t * 1.5 + i)},-16 -7,-22 M0,0 q2,-18 ${3 + 3 * Math.sin(t * 1.5 + i)},-26 M0,0 q8,-12 12,-18`} stroke="#2F7A66" strokeWidth={4} fill="none" transform={`translate(${-40 + 80 * i},${900 + 50 * rnd(i, 51)})`} />)}
</g>));

// ------------------------------------------------------------------ two rooms with a doorway between them (living room | kitchen)
regPlace('x006_flat', (el, p, t, lt) => {
  const dim = c01(kf(el.shut, p, 0)); // 0..1: the first room is "filed away" (its colours go quiet, never black)
  return P(el, lt, <g>
    <Wall id="f6a" a="#34548A" b="#4B78A8" floor="#8A5E48" />
    <Win x={330} y={400} n={0} t={t} />
    <g><rect x={160} y={720} width={330} height={120} rx={34} fill="#8357C9" /><rect x={130} y={760} width={60} height={122} rx={26} fill="#6D45B0" /><rect x={460} y={760} width={60} height={122} rx={26} fill="#6D45B0" /><rect x={190} y={790} width={270} height={70} rx={18} fill="#9A70DC" /></g>
    {dim > 0 && <rect x={-120} y={-120} width={1072} height={1320} fill="#6C78A8" opacity={0.45 * dim} />}
    {/* the kitchen */}
    <defs><linearGradient id="f6b" x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor="#2C6A66" /><stop offset={1} stopColor="#46988A" /></linearGradient></defs>
    <rect x={960} y={-120} width={1080} height={1000} fill="url(#f6b)" /><rect x={960} y={880} width={1080} height={320} fill="#B9A78E" />
    {Array.from({ length: 6 }, (_, i) => <line key={i} x1={960 + i * 190} x2={960 + i * 230} y1={880} y2={1200} stroke="#A39178" strokeWidth={4} />)}<line x1={960} x2={2040} y1={980} y2={980} stroke="#A39178" strokeWidth={4} />
    <rect x={1400} y={620} width={460} height={22} rx={5} fill="#F1E8D8" /><rect x={1410} y={642} width={440} height={240} fill="#D9774F" />{[0, 1, 2].map((i) => <g key={i}><rect x={1424 + i * 144} y={664} width={128} height={196} rx={6} fill="#E88A60" /><circle cx={1536 + i * 144} cy={760} r={7} fill={C.paper} /></g>)}
    {[0, 1].map((i) => <rect key={i} x={1410 + i * 226} y={330} width={214} height={130} rx={6} fill="#E88A60" stroke="#D9774F" strokeWidth={6} />)}
    <g transform="translate(1770,620)"><path d="M-46,0 Q-54,-70 0,-74 Q54,-70 46,0Z" fill={C.cobalt} /><path d="M-46,-40 Q-84,-46 -78,-78" stroke={C.cobalt} strokeWidth={14} fill="none" strokeLinecap="round" /><path d="M-26,-76 Q0,-120 26,-76" stroke={C.ink} strokeWidth={9} fill="none" />{[0, 1, 2].map((i) => { const u = (t * 0.35 + i / 3) % 1; return <circle key={i} cx={-80 - 14 * Math.sin(u * 5 + i)} cy={-88 - 90 * u} r={8 + 12 * u} fill={C.paper} opacity={0.5 * (1 - u)} />; })}</g>
    {el.spoon && <g transform="translate(1530,612)"><ellipse cx={-40} rx={24} ry={12} fill="#E9EEF8" /><rect x={-20} y={-4} width={86} height={8} rx={4} fill="#E9EEF8" /></g>}
    {/* the wall between, with the doorway */}
    <rect x={830} y={-120} width={260} height={440} fill="#E9DFCF" /><rect x={806} y={300} width={308} height={34} rx={8} fill="#CDB99A" />
    <rect x={806} y={300} width={34} height={584} rx={6} fill="#CDB99A" /><rect x={1080} y={300} width={34} height={584} rx={6} fill="#CDB99A" />
  </g>);
});

// ------------------------------------------------------------------ a small cinema (Loftus and Palmer's films). show 0..1 lights the screen
regPlace('x006_cinema', (el, p, t, lt) => {
  const on = c01(kf(el.show, p, 1)); const x = el.sx ?? 960, y = el.sy ?? 450, w = el.sw ?? 940, h = el.sh ?? 500;
  return P(el, lt, <g>
    <Wall id="c6w" a="#2A2145" b="#43326A" floor="#5C2F4A" planks={false} />
    {[0, 1, 2, 3, 4].map((i) => <g key={i}><rect x={-130 + i * 38} y={-120} width={40} height={984} fill={i % 2 ? '#8C2F4E' : '#A63A5C'} /><rect x={2012 - i * 38} y={-120} width={40} height={984} fill={i % 2 ? '#8C2F4E' : '#A63A5C'} /></g>)}
    <rect x={x - w / 2 - 18} y={y - h / 2 - 18} width={w + 36} height={h + 36} rx={14} fill="#1C1636" />
    <rect x={x - w / 2} y={y - h / 2} width={w} height={h} rx={6} fill={mix('#6B6590', '#8CC6E2', on)} />
    {on > 0 && <g opacity={on}><rect x={x - w / 2} y={y + h * 0.06} width={w} height={h * 0.18} fill="#5FAE8C" /><rect x={x - w / 2} y={y + h * 0.18} width={w} height={h * 0.32} fill="#59607C" />{Array.from({ length: 7 }, (_, i) => <rect key={i} x={x - w / 2 + 26 + i * (w / 7)} y={y + h * 0.42} width={w / 14} height={8} rx={3} fill={C.paper} opacity={0.8} />)}{[0.12, 0.84].map((u, i) => <g key={i} transform={`translate(${x - w / 2 + w * u},${y + h * 0.1})`}><rect x={-7} y={-60} width={14} height={62} fill="#7A5640" /><circle cy={-84} r={44} fill="#3E8F7C" /></g>)}</g>}
  </g>);
});

// ------------------------------------------------------------------ a shopping mall (the "lost in the mall" study)
regPlace('x006_mall', (el, p, t, lt) => P(el, lt, <g>
  <Wall id="a6w" a="#33406E" b="#5A6CA4" floor="#A9A3B8" planks={false} />
  {Array.from({ length: 12 }, (_, i) => <line key={i} x1={i * 190 - 60} x2={i * 250 - 380} y1={880} y2={1200} stroke="#918BA2" strokeWidth={4} />)}
  {[['Toys', 250, C.flamingo], ['Shoes', 720, C.aqua], ['Cake', 1190, C.tangerine], ['Books', 1660, C.lemon]].map(([s, x, c]: any, i) => <g key={s} transform={`translate(${x},0)`}>
    <rect x={-200} y={430} width={400} height={452} fill="#26305A" /><rect x={-176} y={560} width={240} height={250} rx={6} fill={mix('#F6D98A', '#26305A', 0.35)} /><rect x={86} y={560} width={92} height={322} fill="#8FA6D8" opacity={0.6} />
    {Array.from({ length: 5 }, (_, k) => <path key={k} d={`M${-210 + k * 84},470 h84 v44 a42,26 0 0 1 -84,0Z`} fill={k % 2 ? C.paper : c} />)}
    <rect x={-120} y={384} width={240} height={66} rx={12} fill={c} /><T x={0} y={432} s={44} c={C.ink}>{s}</T>
    {[0, 1, 2].map((k) => <rect key={k} x={-150 + k * 72} y={760 - 40 * rnd(i * 3 + k, 2)} width={50} height={50 + 40 * rnd(i * 3 + k, 2)} rx={8} fill={[C.cobalt, C.flamingo, C.aqua, C.grape][(i + k) % 4]} />)}</g>)}
</g>));

// ================================================================== bigger props

/** The delete button on its pedestal. press 0..1. */
registerElement('x006_button', (el, p, t) => {
  const s = kf(el.s, p, 100) / 100, k = ez(c01(kf(el.press, p, 0))), dy = 26 * Math.sin(Math.PI * k);
  return S(<g transform={`scale(${s})`}>
    <defs><radialGradient id="bt6g" cx="60%" cy="25%" r="90%"><stop offset={0} stopColor="#FF8A7E" /><stop offset={0.6} stopColor={C.red} /><stop offset={1} stopColor={sh(C.red, 0.35)} /></radialGradient></defs>
    {k > 0 && k < 1 && [0, 0.18].map((d) => { const u = c01((k - 0.4 - d) / 0.42); return u > 0 && u < 1 ? <ellipse key={d} cy={-150} rx={120 + 230 * u} ry={44 + 90 * u} fill="none" stroke={C.lemon} strokeWidth={10 * (1 - u)} opacity={1 - u} /> : null; })}
    <path d="M-120,0 L-86,-120 H86 L120,0Z" fill="#5A4694" /><path d="M20,0 L30,-120 H86 L120,0Z" fill="#6E57AE" /><rect x={-134} y={-12} width={268} height={24} rx={10} fill="#46357A" />
    <ellipse cy={-122} rx={112} ry={34} fill="#D7CDEB" /><path d={`M-88,${-128 + dy} V${-170 + dy} H88 V${-128 + dy} Q0,-96 -88,${-128 + dy}Z`} fill={sh(C.red, 0.3)} /><ellipse cy={-170 + dy} rx={88} ry={30} fill="url(#bt6g)" />
    <T x={0} y={-160 + dy} s={32}>Delete</T><rect x={-74} y={-86} width={148} height={46} rx={10} fill="#2B1C58" />
    <circle cx={-44} cy={-63} r={8} fill={C.aqua} opacity={0.5 + 0.5 * Math.sin(t * 3)} /><rect x={-20} y={-68} width={70} height={10} rx={5} fill={C.lemon} opacity={0.8} />
  </g>);
});

/** A little cleaning machine from the mind: rolls and sweeps with a turning brush. drive: 0..1 how fast it works. */
registerElement('x006_sweeper', (el, p, t) => {
  const s = kf(el.s, p, 100) / 100 * 1, d = kf(el.drive, p, 1), f = el.flip ? -1 : 1;
  return S(<g transform={`scale(${s * f},${s}) translate(0,${2.5 * Math.sin(t * 14) * d})`}>
    <rect x={-60} y={-92} width={120} height={70} rx={22} fill={C.aqua} /><rect x={-60} y={-58} width={120} height={36} rx={16} fill={sh(C.aqua, 0.25)} /><rect x={-34} y={-80} width={52} height={26} rx={8} fill="#1D2A56" /><rect x={-28} y={-72} width={(20 + 18 * Math.abs(Math.sin(t * 4)))} height={8} rx={4} fill={C.lemon} />
    <path d="M-10,-92 V-118" stroke={C.paper} strokeWidth={6} /><circle cx={-10} cy={-122} r={9} fill={C.red} opacity={0.6 + 0.4 * Math.sin(t * 6)} />
    {[-34, 24].map((x) => <g key={x} transform={`translate(${x},-14) rotate(${t * 260 * d * 1})`}><circle r={16} fill={C.ink} /><rect x={-3} y={-12} width={6} height={24} fill="#8FA6D8" /></g>)}
    <g transform="translate(84,-26)"><path d="M-30,-22 L0,-6" stroke={C.paper} strokeWidth={9} strokeLinecap="round" /><g transform={`rotate(${t * 420 * d})`}>{Array.from({ length: 10 }, (_, i) => <line key={i} x1={0} y1={0} x2={24} y2={0} stroke={i % 2 ? C.lemon : C.tangerine} strokeWidth={7} strokeLinecap="round" transform={`rotate(${i * 36})`} />)}</g></g>
  </g>);
});

/** Ages 0..10 as a path of stones: the first ones are lost in fog. blank 0..1: the fog rolls in; mark 0..1: age three lights up. */
registerElement('x006_ages', (el, p, t) => {
  const b = ez(c01(kf(el.blank, p, 0))), m = ez(c01(kf(el.mark, p, 0)));
  return S(<g>{Array.from({ length: 9 }, (_, i) => { const x = -720 + i * 180, y = 14 * Math.sin(i * 1.3); const lit = i === 3 ? m : 0;
    return <g key={i} transform={`translate(${x},${y}) scale(${1 + 0.16 * lit})`}><ellipse rx={74} ry={30} cy={10} fill="#3A3470" /><ellipse rx={74} ry={30} fill={mix(i < 3 ? '#8D86C8' : '#B9B2EC', C.lemon, lit)} /><T x={0} y={15} s={42} c={C.ink}>{i}</T></g>; })}
    {b > 0 && Array.from({ length: 12 }, (_, i) => <ellipse key={i} cx={-820 + 44 * i + 16 * Math.sin(t * 0.7 + i)} cy={-44 + 90 * rnd(i, 61)} rx={92} ry={38} fill="#D9D4F2" opacity={0.55 * b} />)}
  </g>);
});

/** A smell drifting out of a flask, with an electric spark. shock 0..1. */
registerElement('x006_smell', (el, p, t) => {
  const g = ez(c01(kf(el.grow, p, 1))), k = c01(kf(el.shock, p, 0));
  return S(<g>
    <path d="M-14,-10 V46 L-56,130 Q-60,142 -46,142 H46 Q60,142 56,130 L14,46 V-10Z" fill="#DCE8FF" opacity={0.35} /><path d="M-36,92 L-56,130 Q-60,142 -46,142 H46 Q60,142 56,130 L36,92Z" fill="#8BD450" /><rect x={-20} y={-18} width={40} height={12} rx={5} fill="#DCE8FF" />
    {Array.from({ length: 12 }, (_, i) => { const u = (t * 0.16 + i / 12) % 1; return <circle key={i} cx={(26 + 120 * u) * Math.sin(u * 5 + i * 1.9)} cy={-20 - 250 * u * g} r={(14 + 40 * u) * g} fill="#8BD450" opacity={0.34 * Math.sin(Math.PI * u)} />; })}
    {k > 0 && k < 1 && <g opacity={Math.sin(Math.PI * k) > 0.05 ? 1 : 0}>{[-90, 0, 90].map((a, i) => <path key={i} d="M0,-190 L-22,-140 L6,-146 L-14,-86" stroke={C.lemon} strokeWidth={11} fill="none" strokeLinecap="round" strokeLinejoin="round" transform={`rotate(${a * 0.5},0,-60) translate(${3 * Math.sin(t * 50 + i)},0)`} opacity={Math.sin(Math.PI * k)} />)}</g>}
  </g>);
});

/** A town map: the old route (lemon) from home to the memory; new = 0..1 more and more new roads cover it, so the route breaks. */
registerElement('x006_map', (el, p, t) => {
  const n = c01(kf(el.new, p, 0)), lost = c01(kf(el.lost, p, 0)), w = 1240, h = 560;
  const road = (x1: number, y1: number, x2: number, y2: number, k: number, key: string, c: string, sw: number) => k > 0 ? <line key={key} x1={x1} y1={y1} x2={x1 + (x2 - x1) * k} y2={y1 + (y2 - y1) * k} stroke={c} strokeWidth={sw} strokeLinecap="round" /> : null;
  const NEW = [[-560, -190, 560, 40], [-470, 240, 250, -250], [-200, -250, 330, 250], [120, -250, -330, 250], [420, -250, 520, 250], [-580, 60, 580, -150], [-380, -250, -120, 250], [-560, 200, 580, 130]];
  const u = 1 - lost * 0.45;
  return S(<g>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={26} fill="#2F7A66" /><rect x={-w / 2} y={-h / 2} width={w} height={h} rx={26} fill="none" stroke={C.paper} strokeWidth={8} />
    {Array.from({ length: 22 }, (_, i) => { const x = -540 + 1080 * rnd(i, 81), y = -220 + 440 * rnd(i, 82); return <g key={i} transform={`translate(${x},${y})`}>{i % 3 ? <circle r={17} fill="#3FAE8E" /> : <g><rect x={-18} y={-10} width={36} height={26} fill="#E9DFCF" /><path d="M-24,-10 L0,-32 L24,-10Z" fill={C.tangerine} /></g>}</g>; })}
    {road(-480, 110, -150, 110, 1, 'a', '#59607C', 34)}{road(-150, 110, -150, -100, 1, 'b', '#59607C', 34)}{road(-150, -100, 210, -100, 1, 'c', '#59607C', 34)}{road(210, -100, 210, 120, 1, 'd', '#59607C', 34)}{road(210, 120, 480, 120, 1, 'e', '#59607C', 34)}
    <path d="M-480,110 H-150 V-100 H210 V120 H480" fill="none" stroke={C.lemon} strokeWidth={9} strokeDasharray="22 16" strokeDashoffset={-t * 26} opacity={1 - 0.0 * u} />
    {NEW.map(([a, b, c, d], i) => road(a, b, c, d, ez(c01(n * NEW.length - i)), 'n' + i, '#A9A3C8', 30))}
    <g transform="translate(-480,86)"><path d="M0,24 C-40,-26 -34,-70 0,-70 C34,-70 40,-26 0,24Z" fill={C.aqua} /><circle cy={-38} r={13} fill={C.paper} /></g>
    <g transform={`translate(480,96) translate(0,${-6 * Math.abs(Math.sin(t * 2))})`} opacity={1 - 0.75 * lost}><path d="M0,24 C-40,-26 -34,-70 0,-70 C34,-70 40,-26 0,24Z" fill={C.flamingo} /><circle cy={-38} r={13} fill={C.paper} /></g>
    {lost > 0 && <g opacity={ez(lost)}><T x={480} y={110} s={150} c={C.lemon}>?</T></g>}
  </g>);
});

/** A brain next to the web: page windows orbiting a globe. grow 0..1. */
registerElement('x006_web', (el, p, t) => {
  const s = kf(el.s, p, 100) / 100, g = c01(kf(el.grow, p, 1));
  const pages = Array.from({ length: 16 }, (_, i) => { const a = t * 0.22 + i * 2.4, r = 205 + 60 * rnd(i, 91), z = Math.sin(a); return { i, x: r * Math.cos(a), y: -90 + 180 * rnd(i, 92) + 26 * z, z }; });
  const page = (q: any) => { const k = ez(c01(g * 16 - q.i)); return k > 0 ? <g key={q.i} transform={`translate(${q.x},${q.y}) scale(${(0.8 + 0.2 * q.z) * k})`}><rect x={-36} y={-27} width={72} height={54} rx={7} fill={C.paper} /><rect x={-36} y={-27} width={72} height={13} rx={6} fill={[C.flamingo, C.aqua, C.tangerine, C.grape][q.i % 4]} /><rect x={-27} y={-6} width={36} height={6} fill="#B7B1C8" /><rect x={-27} y={6} width={52} height={6} fill="#B7B1C8" /></g> : null; };
  return S(<g transform={`scale(${s})`}>
    {pages.filter((q) => q.z < 0).map(page)}
    <circle r={150} fill={C.cobalt} /><path d="M150,0 A150,150 0 0 1 -40,144 A170,170 0 0 0 96,-116 A150,150 0 0 1 150,0Z" fill="#5C8BFF" opacity={0.5} />
    {[0, 1, 2].map((i) => <ellipse key={i} rx={150 * Math.abs(Math.sin(t * 0.3 + (i * Math.PI) / 3))} ry={150} fill="none" stroke="#BBD0FF" strokeWidth={5} opacity={0.8} />)}{[-80, 0, 80].map((y) => <line key={y} x1={-Math.sqrt(22500 - y * y)} x2={Math.sqrt(22500 - y * y)} y1={y} y2={y} stroke="#BBD0FF" strokeWidth={5} opacity={0.8} />)}
    {pages.filter((q) => q.z >= 0).map(page)}
  </g>);
});

/** Speedometer. k 0..1: needle. */
registerElement('x006_speedo', (el, p, t) => {
  const s = kf(el.s, p, 100) / 100, k = kf(el.k, p, 0) + 0.004 * Math.sin(t * 9), c = col(el.color ?? 'aqua'); const a = (u: number) => Math.PI * (1 - u);
  return S(<g transform={`scale(${s})`}><path d="M-190,30 A192,192 0 1 1 190,30Z" fill="#1C2550" stroke={C.paper} strokeWidth={12} />
    {Array.from({ length: 11 }, (_, i) => <line key={i} x1={160 * Math.cos(a(i / 10))} y1={-160 * Math.sin(a(i / 10))} x2={(i % 5 ? 144 : 130) * Math.cos(a(i / 10))} y2={-(i % 5 ? 144 : 130) * Math.sin(a(i / 10))} stroke={i / 10 <= k ? c : '#8FA6D8'} strokeWidth={9} strokeLinecap="round" />)}
    <line x1={0} y1={0} x2={122 * Math.cos(a(k))} y2={-122 * Math.sin(a(k))} stroke={c} strokeWidth={13} strokeLinecap="round" /><circle r={19} fill={C.paper} /></g>);
});

/** Glass shards that appear on the road (k 0..1) and glitter. */
registerElement('x006_shards', (el, p, t) => { const k = c01(kf(el.k, p, 0)); return S(<g>{Array.from({ length: 18 }, (_, i) => { const u = ez(c01(k * 1.7 - 0.7 * rnd(i, 5))); return u > 0 ? <path key={i} d={`M0,${-15 - 12 * rnd(i, 6)} L${11 + 9 * rnd(i, 7)},8 L-11,${7 + 6 * rnd(i, 8)}Z`} fill={i % 3 ? '#DDF3FF' : '#A8DCF5'} opacity={u * (0.7 + 0.3 * Math.sin(t * 4 + i * 2))} transform={`translate(${(rnd(i, 2) - 0.5) * (el.w ?? 420)},${(rnd(i, 3) - 0.5) * 60 - 130 * (1 - u)}) rotate(${360 * rnd(i, 4)})`} /> : null; })}</g>); });

/** A filing cabinet: open 0..1 pulls the middle drawer out. */
registerElement('x006_cabinet', (el, p, t) => { const s = kf(el.s, p, 100) / 100, o = ez(c01(kf(el.open, p, 0))); return S(<g transform={`scale(${s})`}><rect x={-120} y={-400} width={240} height={400} rx={12} fill="#7A56C4" /><rect x={80} y={-400} width={40} height={400} rx={12} fill="#8F6AD8" />{[0, 1, 2].map((i) => i === 1 && o > 0 ? null : <g key={i}><rect x={-104} y={-384 + i * 126} width={196} height={112} rx={8} fill="#9D7CE4" /><rect x={-36} y={-344 + i * 126} width={60} height={14} rx={7} fill={C.lemon} /></g>)}{o > 0 && <g><rect x={-104} y={-258} width={196} height={112} fill="#2B1C58" /><g transform={`translate(${-14 * o},${26 * o}) scale(${1 + 0.1 * o})`}>{[0, 1, 2, 3].map((i) => <rect key={i} x={-90 + i * 8} y={-258 - 24 * o + i * 5} width={150} height={70} rx={6} fill={[C.paper, C.flamingo, C.paper, C.aqua][i]} opacity={o} />)}<rect x={-104} y={-238} width={196} height={100} rx={8} fill="#B094F0" /><rect x={-36} y={-200} width={60} height={14} rx={7} fill={C.lemon} /></g></g>}</g>); });

/** Learning by heart against learning the pattern: dots, a wild line through every dot (heart 0..1), a calm line (calm 0..1), a new dot (fresh 0..1). */
registerElement('x006_fit', (el, p, t) => {
  const a = c01(kf(el.heart, p, 0)), b = c01(kf(el.calm, p, 0)), f = ez(c01(kf(el.fresh, p, 0))), fade = c01(kf(el.fade, p, 0));
  const pts = Array.from({ length: 11 }, (_, i) => [-500 + i * 100, 90 * -Math.sin((i / 10) * Math.PI) * 1.4 + 60 + (rnd(i, 14) - 0.5) * 150] as [number, number]);
  const cr = (u: number): [number, number] => { const q = c01(u) * 10, i = Math.min(9, Math.floor(q)), x = q - i; const g = (j: number) => pts[Math.max(0, Math.min(10, j))]; const h = (n: 0 | 1) => 0.5 * (2 * g(i)[n] + (g(i + 1)[n] - g(i - 1)[n]) * x + (2 * g(i - 1)[n] - 5 * g(i)[n] + 4 * g(i + 1)[n] - g(i + 2)[n]) * x * x + (3 * g(i)[n] - g(i - 1)[n] - 3 * g(i + 1)[n] + g(i + 2)[n]) * x * x * x); return [h(0), h(1)]; };
  const path = (fn: (u: number) => [number, number], k: number) => Array.from({ length: Math.round(160 * k) + 1 }, (_, i) => fn(i / 160)).map((q, i) => `${i ? 'L' : 'M'}${q[0].toFixed(1)},${q[1].toFixed(1)}`).join(' ');
  return S(<g><rect x={-600} y={-250} width={1200} height={500} rx={26} fill="#1C2550" stroke="#8FA6D8" strokeWidth={6} />
    {a > 0 && <path d={path(cr, a)} fill="none" stroke={C.flamingo} strokeWidth={9} strokeLinejoin="round" strokeLinecap="round" opacity={1 - 0.75 * fade} />}
    {b > 0 && <path d={path((u) => [-500 + 1000 * u, -126 * Math.sin(u * Math.PI) + 60], b)} fill="none" stroke={C.aqua} strokeWidth={13} strokeLinecap="round" />}
    {pts.map(([x, y], i) => <circle key={i} cx={x} cy={y} r={14} fill={C.paper} />)}
    {f > 0 && <g transform={`translate(150,${-126 * Math.sin(0.65 * Math.PI) + 60})`} opacity={f}><circle r={20 + 4 * Math.sin(t * 5)} fill={C.lemon} /><circle r={36} fill="none" stroke={C.lemon} strokeWidth={5} /></g>}
  </g>);
});

/** Two path arrows, a signpost: past and future. k 0..1 swings the future arm to light up. */
registerElement('x006_signpost', (el, p, t) => { const k = ez(c01(kf(el.k, p, 0))); const arm = (y: number, f: number, s: string, c: string, o: number) => <g transform={`translate(0,${y}) rotate(${f * 1.2 * Math.sin(t * 1.3)})`} opacity={o}><path d={f > 0 ? 'M-30,-46 H230 L290,0 L230,46 H-30Z' : 'M30,-46 H-230 L-290,0 L-230,46 H30Z'} fill={c} /><T x={f * 118} y={18} s={52} c={C.ink}>{s}</T></g>; return S(<g><rect x={-15} y={-420} width={30} height={420} rx={8} fill="#A87350" />{arm(-330, -1, 'Past', '#C9C3DC', 1)}{arm(-210, 1, 'Future', mix('#C9C3DC', C.lemon, k), 1)}</g>); });

/** Brain cells in a row that let drops of dopamine fall (flow 0..1). */
registerElement('x006_cells', (el, p, t) => { const f = c01(kf(el.flow, p, 0)); const n = el.n ?? 4; return S(<g>{Array.from({ length: n }, (_, k) => { const x = (k - (n - 1) / 2) * 130; return <g key={k} transform={`translate(${x},${8 * Math.sin(t * 1.3 + k)})`}>
  {f > 0 && [0, 1, 2].map((i) => { const u = (t * 0.55 + i / 3 + k * 0.21) % 1; return <circle key={i} cx={8 * Math.sin(u * 6 + k)} cy={40 + 190 * u} r={12 * Math.min(1, u * 5)} fill={C.aqua} opacity={f * (1 - u ** 4)} />; })}
  {[200, 250, 300, 345, 30, 90].map((a, i) => <path key={i} d={`M0,0 Q32,${-10 + 8 * Math.sin(t + i + k)} ${58 + 8 * (i % 2)},${6 * Math.sin(t * 0.8 + i)}`} stroke="#D9774F" strokeWidth={9} fill="none" strokeLinecap="round" transform={`rotate(${a})`} />)}<circle r={34} fill={C.tangerine} /><circle cx={9} cy={-10} r={18} fill={C.lemon} opacity={0.3} /><circle r={11} fill={C.lemon} /></g>; })}</g>); });
