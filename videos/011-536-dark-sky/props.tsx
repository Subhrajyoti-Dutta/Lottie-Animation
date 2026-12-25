// Video 011's own props (536 AD: The Year the Sun Went Dim).
// Every prop is drawn around (0, 0), flat shapes in the channel palette, light from the top right,
// no faces, no blur. Keyframed values use kf(value, p, default); p = scene progress 0..1.
import React from 'react';
import { registerElement } from '../../shared/engine/registry';
import { kf } from '../../shared/engine/kf';
import { C, col } from '../../shared/brand/palette';
import { S, c01, ez, rnd, mix } from '../../shared/engine/props';
import './places';
import '../010-yellowstone-supervolcano/props';
import { LAND } from './mapdata';

type Any = Record<string, any>;
const K = (v: any, p: number, d: number) => kf(v, p, d) as number;
const LIMB = '#2A3566';
const LANDC = '#34406E';
const WOOD = mix(C.tangerine, C.deep, 0.45);
const WOOD2 = mix(C.tangerine, C.deep, 0.6);
const GOLD = C.lemon;
const SILVER = '#C9CCDA';
const T = (s: string, x: number, y: number, size = 34, color: string = C.paper, o = 1, font = 'Fredoka', anchor = 'middle', weight = 600) => (
  <text x={x} y={y} textAnchor={anchor as any} fontFamily={font} fontWeight={weight} fontSize={size} fill={color} opacity={o}>{s}</text>
);
/** fraction-of-scene timer -> eased 0..1 over `secs` seconds starting at fraction `at` */
const since = (p: number, at: number, sceneSec: number, secs = 0.6) => ez(((p - at) * sceneSec) / secs);
const reg = (name: string, f: (el: Any, p: number, t: number, lt: number, sceneSec: number) => React.ReactNode) =>
  registerElement('x011_' + name, f as any);

// ------------------------------------------------------------------ world and sky

/** Full-frame dim veil (Deep) over the background. o = strength 0..1 (0.35 = the "536 look"). */
reg('dim', (el, p) => S(<rect x={-1200} y={-760} width={2400} height={1520} fill={C.deep} opacity={K(el.o, p, 0.35)} />));

/** The Sun. dim 0 = normal lemon Sun with turning rays; 1 = pale bluish disc with no rays (536). */
reg('sun', (el, p, t) => {
  const r = K(el.r, p, 120);
  const d = c01(K(el.dim, p, 1));
  const disc = mix(C.lemon, mix(C.paper, C.cobalt, 0.28), d);
  const b = 1 + 0.015 * Math.sin(t * 1.05);
  return S(
    <g transform={`scale(${b})`}>
      <circle r={r * 1.5} fill={disc} opacity={0.07 + 0.1 * (1 - d)} />
      <circle r={r * 1.22} fill={disc} opacity={0.1 + 0.08 * (1 - d)} />
      <g transform={`rotate(${t * 8})`} opacity={1 - d}>
        {Array.from({ length: 12 }, (_, i) => (
          <path key={i} d={`M${-r * 0.1},${-r * 1.08} L0,${-r * (1.32 + 0.05 * Math.sin(t * 2.4 + i))} L${r * 0.1},${-r * 1.08}Z`} fill={C.tangerine} transform={`rotate(${i * 30})`} />
        ))}
      </g>
      <circle r={r} fill={disc} />
      <circle cx={-r * 0.28} cy={r * 0.26} r={r * 0.7} fill={d > 0.5 ? C.cobalt : C.tangerine} opacity={0.14} />
    </g>,
  );
});

/** A plain Moon disc (for side-by-side comparisons). */
reg('moon', (el, p) => {
  const r = K(el.r, p, 110);
  return S(<g><circle r={r} fill={mix(C.paper, C.cobalt, 0.22)} />
    {[[-0.3, -0.2, 0.18], [0.25, 0.3, 0.13], [0.2, -0.35, 0.09]].map(([x, y, s], i) => <circle key={i} cx={x * r} cy={y * r} r={s * r} fill={C.deep} opacity={0.12} />)}
  </g>);
});

/** Flat smoke bands drifting across (no blur). k 0..1 = how much of the screen they cover. */
reg('smoke', (el, p, t) => {
  const k = c01(K(el.k, p, 1));
  const w = K(el.w, p, 1400);
  return S(<g>{Array.from({ length: 5 }, (_, i) => {
    const x = ((t * (14 + i * 4) + i * 300) % (w + 600)) - (w + 600) / 2;
    return <rect key={i} x={x - 400} y={-180 + i * 80} width={800} height={46} rx={23} fill={mix(C.paper, C.grid, 0.55)} opacity={0.35 * k} />;
  })}</g>);
});

/** Ground strip / horizon. w, color. */
reg('ground', (el, p) => {
  const w = K(el.w, p, 2200);
  const c = col(el.color ?? '#1E2A55');
  return S(<g><rect x={-w / 2} y={0} width={w} height={400} fill={c} /><rect x={-w / 2} y={0} width={w} height={10} fill={C.paper} opacity={0.08} /></g>);
});

/** A soft ground shadow (an ellipse). o keyframed so it can fade away ("no shadow"). */
reg('shadow', (el, p) => S(<ellipse rx={el.rx ?? 150} ry={el.ry ?? 20} fill={C.deep} opacity={K(el.o, p, 0.6)} />));

/** Snow ground with a gentle mound. */
reg('snow', (el, p) => {
  const w = K(el.w, p, 2200);
  return S(<g><path d={`M${-w / 2},40 Q${-w / 4},-30 0,10 T${w / 2},0 L${w / 2},400 L${-w / 2},400Z`} fill={mix(C.paper, C.cobalt, 0.12)} />
    <path d={`M${-w / 2},40 Q${-w / 4},-30 0,10 T${w / 2},0`} fill="none" stroke={C.paper} strokeWidth={6} opacity={0.6} /></g>);
});

// ------------------------------------------------------------------ small world props

/** A door in its frame. open 0..1 swings it open. */
reg('door', (el, p) => {
  const o = c01(K(el.open, p, 0));
  return S(<g>
    <rect x={-100} y={-320} width={200} height={320} rx={10} fill={C.deep} />
    <rect x={-90} y={-310} width={180} height={310} fill={mix(C.lemon, C.navy, 0.55)} opacity={0.5 * o} />
    <g transform={`translate(-90,0) scale(${1 - 0.85 * ez(o)},1)`}>
      <rect x={0} y={-310} width={180} height={310} rx={6} fill={WOOD} />
      <rect x={20} y={-280} width={140} height={110} rx={8} fill={WOOD2} />
      <rect x={20} y={-150} width={140} height={120} rx={8} fill={WOOD2} />
      <circle cx={155} cy={-150} r={9} fill={C.lemon} />
    </g>
    <rect x={-112} y={-332} width={224} height={22} rx={8} fill={WOOD2} />
  </g>);
});

/** A small hut with a door and a window. */
reg('hut', (el, p, t) => {
  const s = (K(el.s, p, 1));
  const smoke = K(el.smoke, p, 1);
  return S(<g transform={`scale(${s})`}>
    {smoke > 0 && Array.from({ length: 4 }, (_, i) => {
      const k = ((t * 0.35 + i / 4) % 1);
      return <circle key={i} cx={95 + Math.sin(t + i) * 8 + k * 30} cy={-300 - k * 160} r={14 + k * 22} fill={C.paper} opacity={Math.min(1, k * 6) * (1 - k) * 0.25 * smoke} />;
    })}
    <rect x={80} y={-300} width={34} height={70} fill={WOOD2} />
    <rect x={-170} y={-170} width={340} height={170} fill={mix(C.tangerine, C.navy, 0.55)} />
    <rect x={-170} y={-170} width={100} height={170} fill={C.deep} opacity={0.18} />
    <path d="M-200,-160 L0,-300 L200,-160Z" fill={mix(C.lemon, C.deep, 0.45)} />
    <path d="M-200,-160 L0,-300 L0,-160Z" fill={C.deep} opacity={0.15} />
    <rect x={-40} y={-120} width={80} height={120} rx={6} fill={WOOD2} />
    <rect x={70} y={-130} width={64} height={54} rx={6} fill={C.deep} /><rect x={76} y={-124} width={52} height={42} fill={C.lemon} opacity={0.35} />
  </g>);
});

/** A window frame looking out at the sky (sun inside is a separate element). */
reg('window', (el, p) => {
  const w = K(el.w, p, 300), h = K(el.h, p, 240);
  return S(<g>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={12} fill="none" stroke={WOOD} strokeWidth={18} />
    <line x1={0} y1={-h / 2} x2={0} y2={h / 2} stroke={WOOD} strokeWidth={10} />
    <line x1={-w / 2} y1={0} x2={w / 2} y2={0} stroke={WOOD} strokeWidth={10} />
    <rect x={-w / 2 - 20} y={h / 2} width={w + 40} height={18} rx={6} fill={WOOD2} />
  </g>);
});

/** A writing desk with a letter and a quill. write 0..1 draws the lines on the letter. */
reg('desk', (el, p, t) => {
  const wr = c01(K(el.write, p, 0));
  return S(<g>
    <rect x={-170} y={-20} width={340} height={26} rx={8} fill={WOOD} />
    <rect x={-150} y={6} width={22} height={120} fill={WOOD2} /><rect x={128} y={6} width={22} height={120} fill={WOOD2} />
    <rect x={-90} y={-40} width={150} height={22} rx={4} fill={C.paper} transform="rotate(-3)" />
    {Array.from({ length: 3 }, (_, i) => <rect key={i} x={-80} y={-36 + i * 6} width={130 * c01(wr * 3 - i)} height={2.5} fill={C.ink} opacity={0.5} transform="rotate(-3)" />)}
    <g transform={`translate(${70},-60) rotate(${-30 + Math.sin(t * 6) * 6 * (wr > 0 && wr < 1 ? 1 : 0)})`}><path d="M0,0 C10,-30 30,-60 40,-80 C30,-50 18,-25 4,4Z" fill={C.paper} /></g>
  </g>);
});

/** A line of small flags on poles (an army on the march, shown as flags). march: x offset in px (keyframed). */
reg('flags', (el, p, t) => {
  const n = el.n ?? 7;
  const off = K(el.march, p, 0);
  return S(<g transform={`translate(${off},0)`}>{Array.from({ length: n }, (_, i) => {
    const x = (i - (n - 1) / 2) * 120;
    const bob = Math.sin(t * 6 + i * 1.3) * 5;
    const wave = Math.sin(t * 4 + i) * 6;
    return <g key={i} transform={`translate(${x},${bob})`}>
      <rect x={-3} y={-140} width={6} height={140} rx={3} fill={SILVER} />
      <path d={`M3,-140 Q30,${-132 + wave} 56,-128 Q30,${-118 + wave} 3,-112Z`} fill={i % 2 ? C.grape : C.flamingo} />
    </g>;
  })}</g>);
});

/** A scroll that unrolls. open 0..1; lines: text lines shown as it opens; w: open width. */
reg('scroll', (el, p) => {
  const o = ez(K(el.open, p, 1));
  const w = (K(el.w, p, 560)) * Math.max(0.04, o);
  const h = K(el.h, p, 300);
  const lines: string[] = el.lines ?? [];
  const id = 'sc' + Math.round((K(el.w, p, 560)) + h);
  return S(<g>
    <defs><clipPath id={id}><rect x={-w / 2} y={-h / 2} width={w} height={h} /></clipPath></defs>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} fill={mix(C.paper, C.lemon, 0.18)} />
    <g clipPath={`url(#${id})`}>
      {lines.length ? lines.map((s, i) => T(s, 0, ((el.size ?? 34) > 60 ? (i - (lines.length - 1) / 2) * el.size * 1.2 + el.size * 0.34 : -h / 2 + 62 + i * (el.size ?? 34) * 1.25), el.size ?? 34, C.ink, 1, 'Inter'))
        : Array.from({ length: 6 }, (_, i) => <rect key={i} x={-(K(el.w, p, 560)) / 2 + 50} y={-h / 2 + 40 + i * 38} width={(K(el.w, p, 560)) - 100 - (i % 3) * 60} height={8} rx={4} fill={C.ink} opacity={0.35} />)}
    </g>
    {[-1, 1].map((sd) => <g key={sd}><rect x={sd * w / 2 - 22} y={-h / 2 - 20} width={44} height={h + 40} rx={22} fill={mix(C.lemon, C.deep, 0.3)} />
      <rect x={sd * w / 2 - 8} y={-h / 2 - 34} width={16} height={h + 68} rx={8} fill={WOOD2} /></g>)}
  </g>);
});

/** An old book. open 0..1; title on the cover; lines on the open page (short phrases). */
reg('book', (el, p, t) => {
  const o = ez(K(el.open, p, 1));
  const c = col(el.color ?? 'grape');
  const s = (K(el.s, p, 1));
  const lines: string[] = el.lines ?? [];
  return S(<g transform={`scale(${s})`}>
    <rect x={-230} y={-150} width={460} height={300} rx={14} fill={mix(c, C.deep, 0.35)} opacity={o} />
    <g transform={`scale(${1 - 0.5 * (1 - o)},1)`}>
      <rect x={-220} y={-140} width={220} height={280} rx={8} fill={C.paper} opacity={o} />
      <rect x={0} y={-140} width={220} height={280} rx={8} fill={mix(C.paper, C.lemon, 0.12)} opacity={o} />
      <line x1={0} y1={-140} x2={0} y2={140} stroke={C.deep} strokeWidth={3} opacity={0.3 * o} />
      {o > 0.6 && lines.map((s2, i) => T(s2, i < 2 ? -110 : 110, -40 + (i % 2) * 70, el.size ?? 30, i === (el.hot ?? -1) ? C.red : C.ink, ez((o - 0.6) / 0.4), 'Inter'))}
      {o > 0.6 && !lines.length && Array.from({ length: 10 }, (_, i) => <rect key={i} x={(i < 5 ? -190 : 30)} y={-100 + (i % 5) * 42} width={150} height={7} rx={3} fill={C.ink} opacity={0.3} />)}
    </g>
    {o < 1 && <g opacity={1 - o}>
      <rect x={-150} y={-190} width={300} height={380} rx={14} fill={c} />
      <rect x={-150} y={-190} width={40} height={380} rx={10} fill={C.deep} opacity={0.25} />
      {el.title && String(el.title).split('\n').map((l: string, i: number) => T(l, 15, -20 + i * 44, 38, C.paper))}
    </g>}
  </g>);
});

/** An empty bread basket that tips over. tip 0..1. */
reg('basket', (el, p) => {
  const tp = ez(K(el.tip, p, 0));
  return S(<g transform={`rotate(${-35 * tp})`}>
    <path d="M-110,-40 L110,-40 L85,50 L-85,50Z" fill={mix(C.tangerine, C.deep, 0.35)} />
    {[-60, -20, 20, 60].map((x) => <line key={x} x1={x} y1={-40} x2={x * 0.8} y2={50} stroke={C.deep} strokeWidth={4} opacity={0.25} />)}
    <path d="M-80,-40 Q0,-150 80,-40" fill="none" stroke={mix(C.tangerine, C.deep, 0.5)} strokeWidth={12} />
    <ellipse cx={0} cy={-40} rx={110} ry={14} fill={C.deep} opacity={0.5} />
  </g>);
});

/** Three small season panels: winter, spring, summer. on: how many are shown (keyframed, eased). */
reg('seasons', (el, p, t) => {
  const on = K(el.on, p, 3);
  const P = (i: number, child: React.ReactNode, name: string) => {
    const k = ez(c01(on - i));
    return <g key={i} transform={`translate(${(i - 1) * 300},${(1 - k) * 30})`} opacity={k}>
      <rect x={-130} y={-120} width={260} height={240} rx={22} fill={C.grid} stroke={C.paper} strokeWidth={4} />
      {child}
      {T(name, 0, 100, 34, C.paper)}
    </g>;
  };
  return S(<g>
    {P(0, <g>{Array.from({ length: 6 }, (_, i) => <circle key={i} cx={-80 + i * 32} cy={-70 + ((t * 30 + i * 40) % 120)} r={5} fill={C.paper} opacity={Math.min(1, ((t * 30 + i * 40) % 120) / 15, (120 - ((t * 30 + i * 40) % 120)) / 15)} />)}
      <path d="M-60,40 Q-30,0 0,40 Q30,0 60,40" fill="none" stroke={C.paper} strokeWidth={4} opacity={0.25} /></g>, 'Winter')}
    {P(1, <g><rect x={-4} y={-40} width={8} height={90} fill={C.aqua} /><ellipse cx={0} cy={-48} rx={18} ry={26} fill={C.aqua} /><path d="M0,10 Q30,-10 40,10" fill="none" stroke={C.aqua} strokeWidth={6} /></g>, 'Spring')}
    {P(2, <g><circle cx={-30} cy={-40} r={34} fill={mix(C.paper, C.cobalt, 0.28)} />
      <rect x={44} y={-80} width={22} height={120} rx={11} fill={C.paper} /><circle cx={55} cy={46} r={20} fill={C.red} /><rect x={50} y={-6} width={10} height={50} fill={C.red} /></g>, 'Summer')}
  </g>);
});

/** A field of wheat. grow 0..1, ripe 0..1 (green to gold), frost 0..1 (white tips), fail 0..1 (grey). */
reg('wheat', (el, p, t) => {
  const n = el.n ?? 9;
  const sp = el.gap ?? 46;
  const g = ez(K(el.grow, p, 1));
  const ripe = c01(K(el.ripe, p, 1));
  const fr = c01(K(el.frost, p, 0));
  const fail = c01(K(el.fail, p, 0));
  const stalk = mix(mix(C.aqua, GOLD, ripe), '#6B7393', fail);
  return S(<g>{Array.from({ length: n }, (_, i) => {
    const x = (i - (n - 1) / 2) * sp;
    const h = (110 + 30 * rnd(i, 3)) * g;
    const sw = Math.sin(t * 1.4 + i * 0.7) * 6 * (1 - fail * 0.7);
    const droop = fail * 25;
    return <g key={i} transform={`translate(${x},0) rotate(${sw + droop * (i % 2 ? 1 : -1) * 0.3})`}>
      <rect x={-3} y={-h} width={6} height={h} rx={3} fill={stalk} />
      {g > 0.4 && Array.from({ length: 5 }, (_, j) => <ellipse key={j} cx={(j % 2 ? 7 : -7)} cy={-h - j * 12 + 6} rx={7} ry={11} fill={stalk} transform={`rotate(${j % 2 ? 25 : -25},${j % 2 ? 7 : -7},${-h - j * 12 + 6})`} />)}
      {fr > 0 && <ellipse cx={0} cy={-h - 26} rx={13} ry={34} fill={C.paper} opacity={0.75 * fr} />}
    </g>;
  })}</g>);
});

/** A grain jar. level 0..1 (keyframed), lid 0..1 (lifted). */
reg('jar', (el, p) => {
  const lv = c01(K(el.level, p, 0.8));
  const lid = ez(K(el.lid, p, 0));
  const s = K(el.s, p, 1);
  return S(<g transform={`scale(${s})`}>
    <path d="M-80,-120 Q-110,-60 -100,40 Q-90,100 0,100 Q90,100 100,40 Q110,-60 80,-120Z" fill={mix(C.tangerine, C.deep, 0.25)} />
    <clipPath id="x011jar"><path d="M-80,-120 Q-110,-60 -100,40 Q-90,100 0,100 Q90,100 100,40 Q110,-60 80,-120Z" /></clipPath>
    <g clipPath="url(#x011jar)"><rect x={-120} y={100 - 220 * lv} width={240} height={240} fill={GOLD} opacity={0.85} />
      {Array.from({ length: 14 }, (_, i) => <circle key={i} cx={-90 + rnd(i, 4) * 180} cy={100 - 220 * lv + 8 + rnd(i, 5) * 20} r={4} fill={C.tangerine} opacity={lv > 0.02 ? 0.6 : 0} />)}</g>
    <path d="M-100,-20 Q-105,40 -90,80" fill="none" stroke={C.deep} strokeWidth={14} opacity={0.15} />
    <rect x={-86} y={-136} width={172} height={24} rx={10} fill={mix(C.tangerine, C.deep, 0.45)} />
    <g transform={`translate(${lid * 70},${-lid * 70}) rotate(${lid * 30})`}><rect x={-94} y={-156} width={188} height={24} rx={12} fill={WOOD} /><rect x={-20} y={-176} width={40} height={24} rx={8} fill={WOOD2} /></g>
  </g>);
});

/** A thermometer. v 0..1 (keyframed) is the red level. */
reg('thermo', (el, p) => {
  const v = c01(K(el.v, p, 0.7));
  const h = K(el.h, p, 360);
  return S(<g>
    <rect x={-26} y={-h} width={52} height={h} rx={26} fill={C.paper} />
    <circle cx={0} cy={16} r={46} fill={C.paper} />
    <circle cx={0} cy={16} r={34} fill={C.red} />
    <rect x={-13} y={-h + 20 + (h - 40) * (1 - v)} width={26} height={(h - 40) * v + 20} rx={13} fill={C.red} />
    {Array.from({ length: 7 }, (_, i) => <rect key={i} x={14} y={-h + 40 + i * ((h - 80) / 6)} width={12} height={4} fill={C.ink} opacity={0.5} />)}
  </g>);
});

/** A shop icon (for "no supermarket"). */
reg('shop', () => S(<g>
  <rect x={-80} y={-40} width={160} height={110} fill={C.paper} opacity={0.9} />
  <path d="M-95,-40 L95,-40 L80,-90 L-80,-90Z" fill={C.flamingo} />
  {[-60, -20, 20, 60].map((x, i) => <path key={i} d={`M${x - 20},-40 L${x + 20},-40 L${x + 16},-90 L${x - 16},-90Z`} fill={C.paper} opacity={i % 2 ? 0 : 0.6} />)}
  <rect x={-24} y={10} width={48} height={60} fill={C.grid} />
</g>));

/** A puffy jacket (held / worn). puff 0..1 from light jacket to puffy. */
reg('jacket', (el, p) => {
  const pf = c01(K(el.puff, p, 1));
  const c = mix(C.aqua, C.tangerine, pf);
  const s = 1 + 0.25 * pf;
  return S(<g transform={`scale(${s},${1 + 0.1 * pf})`} opacity={K(el.o, p, 1)}>
    <path d="M-60,-70 L60,-70 L95,-30 L80,80 L-80,80 L-95,-30Z" fill={c} />
    {pf > 0.2 && [-40, 0, 40].map((y) => <line key={y} x1={-80} y1={y} x2={80} y2={y} stroke={C.deep} strokeWidth={4} opacity={0.2 * pf} />)}
    <line x1={0} y1={-70} x2={0} y2={80} stroke={C.deep} strokeWidth={5} opacity={0.3} />
  </g>);
});

/** A grid of small day squares that cool from lemon to cobalt one by one. cool 0..1. */
reg('days', (el, p) => {
  const n = el.n ?? 90;
  const cols = el.cols ?? 15;
  const cool = K(el.cool, p, 0);
  const sp = el.sp ?? 40;
  const volc = K(el.volc, p, 0); // how many squares show a small volcano (fractional = fading in)
  return S(<g>{Array.from({ length: n }, (_, i) => {
    const k = ez(c01(cool * n * 1.2 - i * 1.0));
    const x = (i % cols - (cols - 1) / 2) * sp;
    const y = (Math.floor(i / cols) - (Math.ceil(n / cols) - 1) / 2) * sp;
    const v = ez(c01(volc - i));
    const q = sp * 0.4;
    return <g key={i}><rect x={x - q} y={y - q} width={q * 2} height={q * 2} rx={q * 0.22} fill={mix(C.lemon, C.cobalt, k)} />
      {v > 0 && <path d={`M${x - q * 0.62},${y + q * 0.55} L${x - q * 0.18},${y - q * 0.25} L${x + q * 0.18},${y - q * 0.25} L${x + q * 0.62},${y + q * 0.55}Z`} fill={C.tangerine} opacity={v} transform={`translate(0,${(1 - v) * 10})`} />}</g>;
  })}</g>);
});

/** A bar chart of decades; one bar (`low`) drops far below the rest. drop 0..1. */
reg('decades', (el, p, t) => {
  const n = el.n ?? 24;
  const lowI = el.low ?? 17;
  const dr = ez(K(el.drop, p, 0));
  const grow = ez(K(el.grow, p, 1));
  return S(<g>
    <line x1={-n * 28} y1={0} x2={n * 28} y2={0} stroke={C.paper} strokeWidth={4} opacity={0.6} />
    {Array.from({ length: n }, (_, i) => {
      const base = (20 + 40 * rnd(i, 9)) * (rnd(i, 10) > 0.5 ? 1 : -1);
      const v = (i === lowI ? base + (-260 - base) * dr : base) * grow;
      const x = (i - (n - 1) / 2) * 56;
      return <rect key={i} x={x - 20} y={Math.min(0, -v)} width={40} height={Math.abs(v)} rx={6} fill={i === lowI && dr > 0.1 ? C.cobalt : v > 0 ? C.tangerine : mix(C.cobalt, C.paper, 0.35)} />;
    })}
  </g>);
});

// ------------------------------------------------------------------ trees and rings

/** An oak tree. grow 0..1. */
reg('oak', (el, p, t) => {
  const g = ez(K(el.grow, p, 1));
  const s = K(el.s, p, 1);
  const sw = Math.sin(t * 0.9) * 2;
  return S(<g transform={`scale(${s * (0.2 + 0.8 * g)}) rotate(${sw})`}>
    <path d="M-34,0 L-24,-260 L24,-260 L34,0Z" fill={WOOD} />
    <path d="M-34,0 L-24,-260 L-4,-260 L-8,0Z" fill={C.deep} opacity={0.2} />
    <path d="M-10,-190 L-90,-260 L-80,-270 L0,-220Z" fill={WOOD} />
    {[[-90, -330, 110], [60, -350, 120], [-10, -430, 130], [110, -270, 80], [-140, -270, 70]].map(([x, y, r], i) => (
      <circle key={i} cx={x} cy={y} r={r * g} fill={i % 2 ? mix(C.aqua, C.deep, 0.35) : mix(C.aqua, C.deep, 0.2)} />
    ))}
    <circle cx={-80} cy={-310} r={60 * g} fill={C.deep} opacity={0.12} />
  </g>);
});

/** A tree-ring slice. n: rings drawn (keyframed, eased); thin: ring indices that are thin; hot: ring index highlighted red. */
reg('rings', (el, p, t) => {
  const N = el.N ?? 26;
  const shown = K(el.n, p, N);
  const thin: number[] = el.thin ?? [];
  const hot = el.hot ?? -1;
  const R = el.r ?? 260;
  let acc = 18;
  const widths = Array.from({ length: N }, (_, i) => (thin.includes(i) ? 2.5 : 7 + 6 * rnd(i, 21)));
  // the slice always fills R: as rings are added the older ones squeeze inward (smooth, no jump)
  const tot = widths.reduce((a, b, i) => a + b * c01(shown - i), 18) || 18;
  const sc = R / tot;
  const out: React.ReactNode[] = [];
  widths.forEach((w, i) => {
    const k = c01(shown - i);
    acc += w;
    if (k <= 0) return;
    const r = acc * sc;
    out.push(<circle key={i} r={r} fill="none" stroke={i === hot ? C.red : mix(WOOD, C.paper, i % 2 ? 0.15 : 0.3)} strokeWidth={i === hot ? 5 : 3} opacity={k} />);
  });
  const g = ez(K(el.grow, p, 1));
  return S(<g transform={`scale(${g})`}>
    <circle r={R + 14} fill={mix(C.tangerine, C.deep, 0.55)} />
    <circle r={R} fill={mix(C.lemon, C.tangerine, 0.55)} />
    {out}
    <circle r={14} fill={WOOD} />
  </g>);
});

// ------------------------------------------------------------------ ice

/** Ice drill rig. depth 0..1 lowers the bit; spin animates the bit. */
reg('drill', (el, p, t) => {
  const d = ez(K(el.depth, p, 0));
  return S(<g>
    <path d="M-120,0 L0,-360 L120,0" fill="none" stroke={SILVER} strokeWidth={14} strokeLinejoin="round" />
    <line x1={-60} y1={-180} x2={60} y2={-180} stroke={SILVER} strokeWidth={10} />
    <rect x={-40} y={-400} width={80} height={60} rx={12} fill={C.tangerine} />
    <rect x={-8} y={-340} width={16} height={340 + d * 220} fill={SILVER} />
    <g transform={`translate(0,${d * 220})`}>
      <path d={`M-20,0 L20,0 L0,40Z`} fill={C.paper} transform={`scale(${Math.cos(t * 12)},1)`} />
    </g>
  </g>);
});

/** Stacked snow layers that press into ice. k 0..1 stacks them; squash 0..1 turns them into thin ice bands. */
reg('layers', (el, p, t) => {
  const n = el.n ?? 10;
  const k = K(el.k, p, 1);
  const sq = ez(K(el.squash, p, 0));
  const w = K(el.w, p, 700);
  const out: React.ReactNode[] = [];
  let y = 0;
  for (let i = 0; i < n; i++) {
    const kk = ez(c01(k * n - i));
    if (kk <= 0) break;
    const age = (n - 1 - i) / Math.max(1, n - 1);
    const h = 60 * (1 - sq * 0.65 * (0.4 + age));
    out.push(<rect key={i} x={-w / 2} y={y - h} width={w} height={h} fill={mix(C.paper, C.cobalt, 0.12 + 0.3 * sq * age)} stroke={C.navy} strokeWidth={2} opacity={kk} transform={`translate(0,${(1 - kk) * -60})`} />);
    if (el.labels) out.push(<text key={'l' + i} x={w / 2 + 20} y={y - h / 2 + 10} fontFamily="Inter" fontWeight={600} fontSize={24} fill={C.paper} opacity={0.7 * kk}>{`Year ${i + 1}`}</text>);
    y -= h;
  }
  return S(<g>{out}</g>);
});

/** A long ice core lying sideways. w; bands: [{x: fraction, c: colour, at, glow}]; slide: px offset; marks: [{x, at, label, c}]. */
reg('core', (el, p, t, lt, sec) => {
  const w = K(el.w, p, 1200);
  const h = K(el.h, p, 90);
  const sl = K(el.slide, p, 0);
  const bands: Any[] = el.bands ?? [];
  const marks: Any[] = el.marks ?? [];
  return S(<g transform={`translate(${sl},0)`}>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h / 2} fill={mix(C.paper, C.cobalt, 0.2)} />
    {Array.from({ length: Math.floor(w / 22) }, (_, i) => <line key={i} x1={-w / 2 + 30 + i * 22} y1={-h / 2 + 6} x2={-w / 2 + 30 + i * 22} y2={h / 2 - 6} stroke={C.cobalt} strokeWidth={2} opacity={0.25} />)}
    <rect x={-w / 2} y={-h / 2} width={w} height={h * 0.28} rx={h * 0.14} fill={C.paper} opacity={0.35} />
    {bands.map((b, i) => {
      const k = since(p, b.at ?? 0, sec, 0.5);
      const glow = b.glow ? 0.25 + 0.15 * Math.sin(t * 4) : 0;
      return <g key={i} opacity={k}>
        {glow > 0 && <rect x={-w / 2 + b.x * w - 30} y={-h / 2 - 14} width={60} height={h + 28} rx={20} fill={col(b.c ?? 'lemon')} opacity={glow} />}
        <rect x={-w / 2 + b.x * w - 9} y={-h / 2} width={18} height={h} fill={col(b.c ?? 'lemon')} />
        {b.icon && T(b.icon, -w / 2 + b.x * w, -h / 2 - 24, 34, col(b.c ?? 'lemon'))}
      </g>;
    })}
    {marks.map((m, i) => {
      const k = since(p, m.at ?? 0, sec, 0.5);
      return <g key={'m' + i} opacity={k}>
        <line x1={-w / 2 + m.x * w} y1={-h / 2 - 10} x2={-w / 2 + m.x * w} y2={h / 2 + 10} stroke={col(m.c ?? 'flamingo')} strokeWidth={6} strokeDasharray="10 8" />
        {m.label && T(m.label, -w / 2 + m.x * w, h / 2 + 50, 34, col(m.c ?? 'flamingo'))}
      </g>;
    })}
  </g>);
});

/** Volcano. erupt 0..1 (plume grows), s size, island: draw sea around. No face. */
reg('volcano', (el, p, t) => {
  const s = K(el.s, p, 1);
  const e = c01(K(el.erupt, p, 0));
  const ph = K(el.plume, p, 380) * e;
  const plume: React.ReactNode[] = [];
  for (let i = 0; i < 9; i++) {
    const k = (i / 9 + t * 0.12) % 1;
    const y = -150 - k * ph;
    const r = 30 + k * 70;
    plume.push(<circle key={i} cx={Math.sin(t * 0.8 + i) * 18 * k} cy={y} r={r * Math.min(1, e * 2)} fill={mix(SILVER, C.deep, 0.35 + 0.2 * (i % 2))} opacity={Math.min(1, k * 8) * Math.min(1, (1 - k) * 2.2) * Math.min(1, e * 3)} />);
  }
  return S(<g transform={`scale(${s})`}>
    {el.island && <ellipse cx={0} cy={6} rx={330} ry={34} fill={C.cobalt} opacity={0.55} />}
    {plume}
    <path d="M-260,0 L-60,-160 L60,-160 L260,0Z" fill={mix(C.tangerine, C.deep, 0.6)} />
    <path d="M-260,0 L-60,-160 L-10,-160 L-90,0Z" fill={C.deep} opacity={0.2} />
    <path d="M-60,-160 L60,-160 L50,-150 L-50,-150Z" fill={e > 0 ? C.tangerine : C.deep} />
    {e > 0 && <path d="M-30,-155 Q-40,-90 -70,-40 L-55,-40 Q-25,-90 -10,-155Z" fill={C.tangerine} opacity={0.9 * Math.min(1, e * 2)} />}
  </g>);
});

/** Haze of droplets high in the sky with sunbeams that bounce off it. k: droplets 0..1; beams 0..1; bounce 0..1; fall 0..1 */
reg('haze', (el, p, t) => {
  const w = K(el.w, p, 1500);
  const k = c01(K(el.k, p, 1));
  const bm = c01(K(el.beams, p, 0));
  const bo = c01(K(el.bounce, p, 0));
  const fall = ez(K(el.fall, p, 0));
  const dots = Array.from({ length: 90 }, (_, i) => {
    const x = (rnd(i, 31) - 0.5) * w + Math.sin(t * 0.5 + i) * 8;
    const y = (rnd(i, 32) - 0.5) * 70 + fall * (380 + 120 * rnd(i, 33));
    return <circle key={i} cx={x} cy={y} r={5 + 3 * rnd(i, 34)} fill={mix(C.paper, C.lemon, 0.3)} opacity={k * c01(i / 90 < k ? 1 : 0) * 0.85 * (1 - fall * 0.2)} />;
  });
  const beams = Array.from({ length: 6 }, (_, i) => {
    const x0 = 500 - i * 90;
    const hit = -300 + i * 160;
    const through = i === 2 || i === 5;
    const u = (t * 0.6 + i * 0.17) % 1;
    const down = through || bo < 0.5;
    return <g key={'b' + i} opacity={bm}>
      <line x1={x0 + 260} y1={-420} x2={hit} y2={-10} stroke={C.lemon} strokeWidth={8} strokeLinecap="round" opacity={0.75} />
      {down ? <line x1={hit} y1={-10} x2={hit - 140} y2={230} stroke={C.lemon} strokeWidth={8} strokeLinecap="round" opacity={through ? 0.75 : 0.75 * (1 - bo * 2)} />
        : <line x1={hit} y1={-10} x2={hit + 90 + 160 * u} y2={-260 - 120 * u} stroke={C.lemon} strokeWidth={8} strokeLinecap="round" opacity={0.75 * (bo - 0.4) * 1.6} />}
    </g>;
  });
  return S(<g>{beams}{dots}</g>);
});

/** Little shards of volcanic glass. sort 0..1 moves them into three coloured piles. spread: px. */
reg('shards', (el, p, t) => {
  const n = 27;
  const so = ez(K(el.sort, p, 0));
  const tint = ez(K(el.tint, p, so));
  const cs = [C.cobalt, C.aqua, C.tangerine];
  return S(<g>{Array.from({ length: n }, (_, i) => {
    const g = i % 3;
    const x0 = (rnd(i, 41) - 0.5) * 520, y0 = (rnd(i, 42) - 0.5) * 220;
    const x1 = (g - 1) * 260 + (rnd(i, 43) - 0.5) * 90, y1 = 40 + (rnd(i, 44) - 0.5) * 40 - (i % 9) * 4;
    const x = x0 + (x1 - x0) * so + Math.sin(t + i) * 4 * (1 - so);
    const y = y0 + (y1 - y0) * so + Math.cos(t * 1.2 + i) * 4 * (1 - so);
    const r = rnd(i, 45) * 360;
    return <path key={i} d="M0,-16 L10,4 L-2,14 L-11,0Z" transform={`translate(${x},${y}) rotate(${r})`} fill={mix(C.paper, cs[g], tint * 0.9)} opacity={0.95} />;
  })}</g>);
});

/** Magnifying glass (can be worn as a held prop). */
reg('magnifier', (el, p, t) => {
  const s = K(el.s, p, 1);
  return S(<g transform={`scale(${s}) rotate(${el.r ?? -20})`}>
    <rect x={-8} y={30} width={16} height={70} rx={8} fill={WOOD} />
    <circle r={38} fill={C.cobalt} opacity={0.25} /><circle r={38} fill="none" stroke={SILVER} strokeWidth={10} />
    <path d="M-20,-14 Q-10,-26 6,-26" fill="none" stroke={C.paper} strokeWidth={6} strokeLinecap="round" opacity={0.8} />
  </g>);
});

/** Wearables (drawn in the character's view box): goggles, clipboard, strawhat, sash, toga. */
reg('wear', (el, p) => {
  const f = c01(K(el.fade, p, 1));
  const r = wearShape(el);
  return f >= 1 ? r : <div style={{ opacity: f }}>{r}</div>;
});
const wearShape = (el: Any): React.ReactNode => {
  switch (el.k) {
    case 'goggles': return S(<g><rect x={-62} y={-12} width={124} height={10} rx={5} fill={C.ink} />
      {[-30, 30].map((x) => <g key={x}><circle cx={x} cy={-7} r={24} fill={C.aqua} opacity={0.5} /><circle cx={x} cy={-7} r={24} fill="none" stroke={SILVER} strokeWidth={7} /></g>)}</g>);
    case 'clipboard': return S(<g transform="rotate(-8)"><rect x={-34} y={-46} width={68} height={92} rx={8} fill={WOOD} />
      <rect x={-26} y={-34} width={52} height={72} rx={4} fill={C.paper} /><rect x={-14} y={-52} width={28} height={14} rx={4} fill={SILVER} />
      {[0, 1, 2, 3].map((i) => <rect key={i} x={-18} y={-22 + i * 14} width={36 - (i % 2) * 10} height={4} rx={2} fill={C.ink} opacity={0.5} />)}</g>);
    case 'strawhat': return S(<g><ellipse cx={0} cy={0} rx={120} ry={26} fill={C.lemon} /><path d="M-60,0 Q-55,-70 0,-72 Q55,-70 60,0Z" fill={C.lemon} />
      <path d="M-60,-6 Q0,6 60,-6 L58,-22 Q0,-10 -58,-22Z" fill={C.red} /><ellipse cx={0} cy={0} rx={120} ry={26} fill={C.deep} opacity={0.1} /></g>);
    case 'sash': return S(<g><path d="M-70,-60 L-40,-80 L80,60 L50,80Z" fill={C.lemon} /><circle cx={60} cy={60} r={14} fill={C.tangerine} /></g>);
    case 'toga': return S(<g><path d="M-80,-50 Q0,-70 60,-60 L90,80 Q-10,60 -80,40Z" fill={C.paper} opacity={0.92} />
      <path d="M-60,-40 Q0,0 70,60" fill="none" stroke={C.deep} strokeWidth={5} opacity={0.15} /></g>);
    case 'scroll': return S(<g transform="rotate(-20)"><rect x={-14} y={-50} width={28} height={100} rx={8} fill={mix(C.paper, C.lemon, 0.2)} />
      <rect x={-20} y={-56} width={40} height={14} rx={6} fill={WOOD2} /><rect x={-20} y={42} width={40} height={14} rx={6} fill={WOOD2} /></g>);
    case 'book': return S(<g transform="rotate(-10)"><rect x={-40} y={-30} width={80} height={60} rx={6} fill={C.grape} /><rect x={-36} y={-26} width={10} height={52} fill={C.deep} opacity={0.3} /></g>);
    case 'bread': return S(<g><ellipse rx={40} ry={24} fill={mix(C.tangerine, C.lemon, 0.4)} />{[-16, 0, 16].map((x) => <path key={x} d={`M${x - 6},-14 Q${x},-6 ${x + 6},-14`} fill="none" stroke={C.deep} strokeWidth={3} opacity={0.4} />)}</g>);
    case 'candle': return S(<g><rect x={-12} y={-50} width={24} height={60} rx={6} fill={C.paper} /><ellipse cx={0} cy={-62} rx={8} ry={14} fill={C.lemon} /></g>);
    case 'woollyhat': return S(<g><path d="M-55,0 Q-55,-60 0,-62 Q55,-60 55,0Z" fill={C.flamingo} /><rect x={-60} y={-12} width={120} height={22} rx={10} fill={C.paper} /><circle cx={0} cy={-66} r={16} fill={C.paper} /></g>);
    case 'notebook': return S(<g><rect x={-36} y={-46} width={72} height={92} rx={6} fill={C.aqua} /><rect x={-36} y={-46} width={12} height={92} fill={C.deep} opacity={0.25} /></g>);
    case 'map': return S(<g><path d="M-50,-36 L-16,-44 L16,-36 L50,-44 L50,36 L16,44 L-16,36 L-50,44Z" fill={C.paper} /><path d="M-16,-44 L-16,36 M16,-36 L16,44" stroke={C.deep} strokeWidth={3} opacity={0.3} /><circle cx={6} cy={-4} r={8} fill={C.red} /></g>);
    case 'jar': return S(<g transform="scale(0.4)"><path d="M-80,-120 Q-110,-60 -100,40 Q-90,100 0,100 Q90,100 100,40 Q110,-60 80,-120Z" fill={mix(C.tangerine, C.deep, 0.25)} /><rect x={-94} y={-150} width={188} height={24} rx={12} fill={WOOD} /></g>);
    default: return null;
  }
};

// ------------------------------------------------------------------ maps, boards, timelines

const proj = (lon: number, lat: number) => [(lon + 180) * 10, (90 - lat) * 10];
/**
 * Flat map. cx, cy: centre (lon, lat, keyframed); z: zoom (1 = 10 px per degree); w, h: window.
 * pins: [{lon, lat, at, label, c, dashed}], strings: [{a: [i, j, ...], at, c}], blobs: [{lon, lat, rx, ry, at, c}],
 * dots: [{lon, lat, at}] (plague dots), ships: [{from:[lon,lat], to:[lon,lat], at, secs}], glow: [{lon, lat, at, c, r}].
 */
reg('map', (el, p, t, lt, sec) => {
  const w = K(el.w, p, 1560), h = K(el.h, p, 800);
  const z = K(el.z, p, 1);
  const [cx, cy] = proj(K(el.cx, p, 40), K(el.cy, p, 42));
  const P = (lon: number, lat: number) => { const [x, y] = proj(lon, lat); return [(x - cx) * z, (y - cy) * z]; };
  const id = 'x011map' + Math.round(w + h);
  const pins: Any[] = el.pins ?? [];
  const shake = K(el.shake, p, 0);
  return S(<g>
    <defs><clipPath id={id}><rect x={-w / 2} y={-h / 2} width={w} height={h} rx={34} /></clipPath></defs>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={34} fill={el.bright ? '#5FA4D6' : mix(C.navy, C.cobalt, 0.18)} />
    <g clipPath={`url(#${id})`}>
      <g transform={`scale(${z}) translate(${-cx},${-cy})`}>
        <path d={LAND} fill={el.bright ? '#E9E3C4' : LANDC} stroke={mix(LANDC, C.paper, 0.25)} strokeWidth={2 / z} />
      </g>
      {(el.tints ?? []).map((b: Any, i: number) => {
        const k = since(p, b.at ?? 0, sec, 0.8);
        const ya = P(0, b.lat1)[1], yb = P(0, b.lat0)[1];
        return <rect key={'t' + i} x={-w / 2} y={ya} width={w} height={yb - ya} fill={col(b.c ?? 'cobalt')} opacity={0.4 * k} />;
      })}
      {(el.blobs ?? []).map((b: Any, i: number) => {
        const k = since(p, b.at ?? 0, sec, 0.7);
        const [x, y] = P(b.lon, b.lat);
        const sh = shake * Math.sin(t * 9 + i * 2) * 4;
        return <ellipse key={'b' + i} cx={x + sh} cy={y} rx={(b.rx ?? 8) * 10 * z} ry={(b.ry ?? 5) * 10 * z} fill={col(b.c ?? 'grape')} opacity={0.45 * k + (b.hot !== undefined ? 0.35 * since(p, b.hot, sec, 0.5) * (b.hotEnd !== undefined ? 1 - since(p, b.hotEnd, sec, 0.5) : 1) : 0)} />;
      })}
      {(el.dots ?? []).map((d: Any, i: number) => {
        const k = since(p, d.at ?? 0, sec, 0.5);
        const [x, y] = P(d.lon, d.lat);
        return k > 0 && <g key={'d' + i}><circle cx={x} cy={y} r={(16 + 10 * Math.sin(t * 3 + i)) * k} fill={C.red} opacity={0.25} /><circle cx={x} cy={y} r={9 * k} fill={C.red} /></g>;
      })}
      {(el.ships ?? []).map((s: Any, i: number) => {
        const u = c01(((p - (s.at ?? 0)) * sec) / (s.secs ?? 3));
        if (u <= 0 || u >= 1) return null;
        const [x0, y0] = P(s.from[0], s.from[1]); const [x1, y1] = P(s.to[0], s.to[1]);
        const x = x0 + (x1 - x0) * ez(u), y = y0 + (y1 - y0) * ez(u) - Math.sin(u * Math.PI) * 30;
        return <g key={'s' + i} transform={`translate(${x},${y})`} opacity={Math.min(1, u * 5, (1 - u) * 5)}>
          <path d="M-22,0 L22,0 L14,12 L-14,12Z" fill={C.paper} /><path d="M0,-26 L0,0 L16,-4Z" fill={C.paper} /><circle cx={0} cy={-30} r={7} fill={C.red} />
        </g>;
      })}
      {(el.strings ?? []).map((s: Any, i: number) => {
        const k = since(p, s.at ?? 0, sec, 1.2);
        const pts = (s.a as number[]).map((j) => P(pins[j].lon, pins[j].lat));
        let L = 0; for (let j = 1; j < pts.length; j++) L += Math.hypot(pts[j][0] - pts[j - 1][0], pts[j][1] - pts[j - 1][1]);
        const d = pts.map((q, j) => `${j ? 'L' : 'M'}${q[0].toFixed(1)},${q[1].toFixed(1)}`).join(' ');
        return <path key={'s' + i} d={d} fill="none" stroke={col(s.c ?? 'flamingo')} strokeWidth={6} strokeLinecap="round" strokeDasharray={`${L * k} ${L + 10}`} />;
      })}
      {pins.map((q, i) => {
        const k = since(p, q.at ?? 0, sec, 0.55);
        if (k <= 0) return null;
        const off = q.until !== undefined ? 1 - since(p, q.until, sec, 0.5) : 1;
        const [x, y] = P(q.lon, q.lat);
        const c = col(q.c ?? 'flamingo');
        return <g key={i} transform={`translate(${x},${y - (1 - k) * 60})`} opacity={k * off}>
          <ellipse cx={0} cy={4} rx={14 * k} ry={5 * k} fill={C.deep} opacity={0.5} />
          {q.dashed ? <circle cx={0} cy={-30} r={22} fill="none" stroke={c} strokeWidth={5} strokeDasharray="8 6" />
            : <path d="M0,0 C-8,-14 -22,-24 -22,-38 A22,22 0 1 1 22,-38 C22,-24 8,-14 0,0Z" fill={c} />}
          {!q.dashed && <circle cx={0} cy={-38} r={8} fill={C.paper} />}
          {q.label && <g transform={`translate(${q.lx ?? 0},${q.ly ?? 36})`}>
            <rect x={-q.label.length * 9.5 - 14} y={0} width={q.label.length * 19 + 28} height={42} rx={21} fill={C.deep} opacity={0.75} />
            {T(q.label, 0, 31, 30, C.paper)}</g>}
        </g>;
      })}
    </g>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={34} fill="none" stroke={C.paper} strokeWidth={4} opacity={0.25} />
  </g>);
});

/** Evidence board. cards: [{s, at, x, y, c, until}], strings: [{a: [i, j], at}], q: big "?" (keyframed opacity). */
reg('board', (el, p, t, lt, sec) => {
  const w = K(el.w, p, 1100), h = K(el.h, p, 640);
  const cards: Any[] = el.cards ?? [];
  const pos = (cd: Any) => [cd.x ?? 0, cd.y ?? 0];
  const q = K(el.q, p, 0);
  return S(<g>
    <rect x={-w / 2 - 18} y={-h / 2 - 18} width={w + 36} height={h + 36} rx={26} fill={WOOD2} />
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={16} fill={mix(C.tangerine, C.navy, 0.72)} />
    {Array.from({ length: 40 }, (_, i) => <circle key={i} cx={(rnd(i, 51) - 0.5) * (w - 40)} cy={(rnd(i, 52) - 0.5) * (h - 40)} r={3} fill={C.deep} opacity={0.18} />)}
    {q > 0 && T('?', 0, 90, 300, C.flamingo, q * 0.9)}
    {(el.strings ?? []).map((s: Any, i: number) => {
      const k = since(p, s.at ?? 0, sec, 0.9);
      const [x0, y0] = pos(cards[s.a[0]]), [x1, y1] = pos(cards[s.a[1]]);
      const L = Math.hypot(x1 - x0, y1 - y0);
      return <path key={'s' + i} d={`M${x0},${y0 - 52} Q${(x0 + x1) / 2},${(y0 + y1) / 2 + 30 - 52} ${x1},${y1 - 52}`} fill="none" stroke={C.flamingo} strokeWidth={5} strokeDasharray={`${L * 1.1 * k} ${L * 2}`} />;
    })}
    {cards.map((cd, i) => {
      const k = since(p, cd.at ?? 0, sec, 0.55);
      if (k <= 0) return null;
      const off = cd.until !== undefined ? 1 - since(p, cd.until, sec, 0.5) : 1;
      const [x, y] = pos(cd);
      const hi = cd.hot !== undefined ? since(p, cd.hot, sec, 0.4) * (cd.hotEnd !== undefined ? 1 - since(p, cd.hotEnd, sec, 0.4) : 1) : 0;
      const cw = cd.w ?? 250, ch = cd.h ?? 120;
      const lines = String(cd.s).split('\n');
      return <g key={i} transform={`translate(${x},${y - (1 - k) * 40}) rotate(${(rnd(i, 53) - 0.5) * 6}) scale(${1 + 0.08 * hi})`} opacity={k * off}>
        {hi > 0 && <rect x={-cw / 2 - 12} y={-ch / 2 - 12} width={cw + 24} height={ch + 24} rx={18} fill={C.lemon} opacity={0.45 * hi} />}
        <rect x={-cw / 2 + 6} y={-ch / 2 + 8} width={cw} height={ch} rx={10} fill={C.deep} opacity={0.35} />
        <rect x={-cw / 2} y={-ch / 2} width={cw} height={ch} rx={10} fill={cd.dark ? C.ink : C.paper} />
        {lines.map((l, j) => T(l, 0, (j - (lines.length - 1) / 2) * (cd.size ?? 34) * 1.1 + (cd.size ?? 34) * 0.36, cd.size ?? 34, cd.dark ? C.lemon : col(cd.c ?? 'ink')))}
        <circle cx={0} cy={-ch / 2 + 4} r={11} fill={C.flamingo} /><circle cx={-3} cy={-ch / 2 + 1} r={4} fill={C.paper} opacity={0.7} />
      </g>;
    })}
  </g>);
});

/**
 * Timeline ribbon for any span of years. y0, y1: visible years (keyframed, so it can zoom); w: width.
 * marks: [{year, at, label, c, k: 'dot' | 'volcano' | 'drop' | 'star', up: label above}],
 * brackets: [{from, to, at, label, c}], curve: {pts: [[year, value]], at, secs, c} (value: 0 = baseline, negative = colder),
 * waves: {from, to, at, n} (plague waves), slide: [{from, to, at, secs, c, label}] (a marker that glides).
 */
reg('ribbon', (el, p, t, lt, sec) => {
  const w = K(el.w, p, 1500);
  const y0 = K(el.y0, p, 500), y1 = K(el.y1, p, 700);
  const X = (y: number) => -w / 2 + ((y - y0) / Math.max(1, y1 - y0)) * w;
  const g = el.drawn === false ? ez(lt / 1.0) : 1;
  const ticks: React.ReactNode[] = [];
  const span = y1 - y0;
  const step = span > 900 ? 200 : span > 400 ? 100 : span > 150 ? 50 : span > 40 ? 10 : span > 12 ? 5 : 1;
  for (let y = Math.ceil(y0 / step) * step; y <= y1; y += step) {
    ticks.push(<g key={'t' + y}><line x1={X(y)} y1={-10} x2={X(y)} y2={10} stroke={C.paper} strokeWidth={3} opacity={0.4} />
      {!el.noTicks && T(String(y), X(y), 46, 26, C.paper, 0.45, 'Inter')}</g>);
  }
  const icon = (k: string, c: string) => k === 'volcano' ? <g transform="translate(0,-28) scale(0.16)"><path d="M-260,0 L-60,-160 L60,-160 L260,0Z" fill={mix(C.tangerine, C.deep, 0.4)} /><circle cx={0} cy={-230} r={60} fill={SILVER} /></g>
    : k === 'drop' ? <path d="M0,-44 C-8,-30 -14,-22 -14,-14 A14,14 0 0 0 14,-14 C14,-22 8,-30 0,-44Z" fill={c} />
      : k === 'star' ? <path d="M0,-50 L7,-34 L24,-34 L10,-24 L16,-8 L0,-18 L-16,-8 L-10,-24 L-24,-34 L-7,-34Z" fill={c} />
        : <circle r={12} fill={c} />;
  const cv = el.curve as Any | undefined;
  let curvePath = '';
  if (cv) {
    const u = c01(((p - (cv.at ?? 0)) * sec) / (cv.secs ?? 3));
    const pts: number[][] = cv.pts;
    const last = pts[0][0] + (pts[pts.length - 1][0] - pts[0][0]) * u;
    const pp: string[] = [];
    for (let i = 0; i < pts.length; i++) {
      if (pts[i][0] > last) {
        if (i > 0) { const a = pts[i - 1], b = pts[i], f = (last - a[0]) / (b[0] - a[0]); pp.push(`L${X(last).toFixed(1)},${(-(a[1] + (b[1] - a[1]) * f) * 120 - 140).toFixed(1)}`); }
        break;
      }
      pp.push(`${i ? 'L' : 'M'}${X(pts[i][0]).toFixed(1)},${(-pts[i][1] * 120 - 140).toFixed(1)}`);
    }
    curvePath = pp.join(' ');
  }
  return S(<g>
    <line x1={-w / 2} y1={0} x2={-w / 2 + w * g} y2={0} stroke={C.paper} strokeWidth={6} strokeLinecap="round" />
    {ticks}
    {cv && <g><line x1={-w / 2} y1={-140} x2={w / 2} y2={-140} stroke={C.paper} strokeWidth={2} strokeDasharray="8 10" opacity={0.35} />
      <path d={curvePath} fill="none" stroke={col(cv.c ?? 'cobalt')} strokeWidth={8} strokeLinejoin="round" strokeLinecap="round" /></g>}
    {(el.waves ? [el.waves] : []).map((wv: Any, i: number) => {
      const u = c01(((p - (wv.at ?? 0)) * sec) / 2.5);
      const n = wv.n ?? 8;
      return <g key={'w' + i}>{Array.from({ length: n }, (_, j) => {
        const yr = wv.from + ((wv.to - wv.from) * j) / (n - 1);
        const k = ez(c01(u * n - j));
        return <path key={j} d={`M${X(yr) - 40},0 Q${X(yr)},${-90 * k} ${X(yr) + 40},0`} fill={C.red} opacity={0.75 * k} />;
      })}</g>;
    })}
    {(el.brackets ?? []).map((b: Any, i: number) => {
      const k = since(p, b.at ?? 0, sec, 0.7);
      const xa = X(b.from), xb = xa + (X(b.to) - xa) * k;
      const c = col(b.c ?? 'aqua');
      const L = b.lift ?? 0; // raise a bracket so two labels do not overlap
      return <g key={'br' + i} opacity={Math.min(1, k * 3)}>
        <path d={`M${xa},${-70 - L} L${xa},${-86 - L} L${xb},${-86 - L} L${xb},${-70 - L}`} fill="none" stroke={c} strokeWidth={6} strokeLinejoin="round" />
        {b.label && T(b.label, (xa + xb) / 2, -104 - L, 32, c, k)}
      </g>;
    })}
    {(el.marks ?? []).map((m: Any, i: number) => {
      const k = since(p, m.at ?? 0, sec, 0.55);
      if (k <= 0) return null;
      const off = m.until !== undefined ? 1 - since(p, m.until, sec, 0.5) : 1;
      const c = col(m.c ?? 'lemon');
      const up = m.up ?? true;
      return <g key={'m' + i} transform={`translate(${X(m.year)},${(1 - k) * -30})`} opacity={k * off}>
        {icon(m.k ?? 'dot', c)}
        {m.label !== '' && T(m.label ?? String(m.year), 0, up ? (m.k && m.k !== 'dot' ? -66 : -30) : 84, 34, c)}
      </g>;
    })}
    {(el.slide ?? []).map((s: Any, i: number) => {
      const u = c01(((p - (s.at ?? 0)) * sec) / (s.secs ?? 1.4));
      const yr = s.from + (s.to - s.from) * ez(u);
      const c = col(s.c ?? 'lemon');
      const k = since(p, s.show ?? 0, sec, 0.5);
      return <g key={'sl' + i} transform={`translate(${X(yr)},0)`} opacity={k}>
        <path d="M0,-44 C-8,-30 -14,-22 -14,-14 A14,14 0 0 0 14,-14 C14,-22 8,-30 0,-44Z" fill={c} />
        {T((s.label ?? '') + (s.showYear === false ? '' : (s.label ? ' ' : '') + Math.round(yr)), 0, -64, 34, c)}
      </g>;
    })}
  </g>);
});

/** Police lineup wall: height lines and three numbered spots. */
reg('lineup', (el, p) => {
  const w = K(el.w, p, 1500), h = K(el.h, p, 520);
  return S(<g>
    <rect x={-w / 2} y={-h} width={w} height={h} rx={10} fill={C.grid} />
    {Array.from({ length: 8 }, (_, i) => <g key={i}><line x1={-w / 2} y1={-i * 64} x2={w / 2} y2={-i * 64} stroke={C.paper} strokeWidth={2} opacity={0.18} />
      {T(String(i), -w / 2 + 30, -i * 64 - 8, 22, C.paper, 0.4, 'Inter')}</g>)}
    {[0, 1, 2].map((i) => <g key={'s' + i}><rect x={(i - 1) * 460 - 50} y={-h + 20} width={100} height={64} rx={12} fill={C.deep} />{T(String(i + 1), (i - 1) * 460, -h + 72, 50, C.lemon)}</g>)}
  </g>);
});

/** Balance scale. tip -1..1 (positive: the right pan goes down). */
reg('balance', (el, p, t) => {
  const tp = K(el.tip, p, 0) + Math.sin(t * 1.5) * 0.02;
  const a = tp * 16;
  const r = (a * Math.PI) / 180;
  const L = 260;
  const pan = (sd: number) => {
    const x = sd * L * Math.cos(r), y = sd * L * Math.sin(r);
    return <g key={sd} transform={`translate(${x},${y})`}>
      <line x1={0} y1={0} x2={-60} y2={110} stroke={SILVER} strokeWidth={4} /><line x1={0} y1={0} x2={60} y2={110} stroke={SILVER} strokeWidth={4} />
      <path d="M-90,110 L90,110 Q70,150 0,150 Q-70,150 -90,110Z" fill={SILVER} />
    </g>;
  };
  return S(<g>
    <rect x={-12} y={0} width={24} height={300} fill={SILVER} /><rect x={-100} y={290} width={200} height={24} rx={10} fill={SILVER} />
    <g transform="translate(0,0)"><line x1={-L * Math.cos(r)} y1={-L * Math.sin(r)} x2={L * Math.cos(r)} y2={L * Math.sin(r)} stroke={SILVER} strokeWidth={14} strokeLinecap="round" />
      {pan(-1)}{pan(1)}</g>
    <circle r={20} fill={C.lemon} />
  </g>);
});

/** A comet (no face). */
reg('comet', (el, p, t) => S(<g transform={`rotate(${el.r ?? -20})`}>
  {Array.from({ length: 6 }, (_, i) => <ellipse key={i} cx={60 + i * 50} cy={Math.sin(t * 3 + i) * 4} rx={60 - i * 6} ry={26 - i * 3} fill={i % 2 ? C.aqua : C.paper} opacity={0.5 - i * 0.07} />)}
  <circle r={44} fill={SILVER} /><circle cx={-12} cy={10} r={14} fill={C.deep} opacity={0.25} /><circle cx={14} cy={-10} r={8} fill={C.deep} opacity={0.2} />
</g>));

/** The plague germ (rod-shaped bacterium, no face). */
reg('germ', (el, p, t) => {
  const s = K(el.s, p, 1);
  return S(<g transform={`scale(${s}) rotate(${Math.sin(t * 1.2) * 6})`}>
    {Array.from({ length: 8 }, (_, i) => { const a = (i / 8) * Math.PI * 2; return <line key={i} x1={Math.cos(a) * 80} y1={Math.sin(a) * 40} x2={Math.cos(a) * (100 + 8 * Math.sin(t * 4 + i))} y2={Math.sin(a) * (60 + 8 * Math.sin(t * 4 + i))} stroke={mix(C.red, C.paper, 0.2)} strokeWidth={5} strokeLinecap="round" />; })}
    <rect x={-90} y={-42} width={180} height={84} rx={42} fill={C.red} />
    <rect x={-90} y={-42} width={180} height={30} rx={15} fill={C.paper} opacity={0.18} />
    <ellipse cx={-30} cy={6} rx={22} ry={14} fill={C.deep} opacity={0.2} /><ellipse cx={34} cy={-4} rx={16} ry={10} fill={C.deep} opacity={0.2} />
  </g>);
});

/** DNA helix that turns slowly. */
reg('dna', (el, p, t) => {
  const n = 16; const hh = K(el.h, p, 420);
  return S(<g>{Array.from({ length: n }, (_, i) => {
    const y = -hh / 2 + (i / (n - 1)) * hh;
    const a = t * 1.6 + i * 0.55;
    const x1 = Math.sin(a) * 70, x2 = -x1;
    const front = Math.cos(a) > 0;
    return <g key={i}><line x1={x1} y1={y} x2={x2} y2={y} stroke={C.paper} strokeWidth={4} opacity={0.45} />
      <circle cx={x1} cy={y} r={11} fill={front ? C.flamingo : mix(C.flamingo, C.deep, 0.4)} /><circle cx={x2} cy={y} r={11} fill={front ? mix(C.aqua, C.deep, 0.4) : C.aqua} /></g>;
  })}</g>);
});

/** A coin that flips from gold to silver. flip 0..1; mult: number of coins (keyframed, for "more coins"). */
reg('coin', (el, p, t) => {
  const f = c01(K(el.flip, p, 0));
  const m = Math.max(1, K(el.mult, p, 1));
  const n = Math.ceil(m - 1e-6);
  const coin = (i: number, x: number, y: number) => {
    const sx = Math.abs(Math.cos(f * Math.PI)) * (i ? 1 : 1);
    const silver = f > 0.5;
    const c = silver ? SILVER : GOLD;
    return <g key={i} transform={`translate(${x},${y}) scale(${i ? 1 : Math.max(0.06, sx)},1)`}>
      <circle r={70} fill={mix(c, C.deep, 0.2)} /><circle r={58} fill={c} /><circle r={42} fill="none" stroke={mix(c, C.deep, 0.25)} strokeWidth={5} />
      {T(silver ? 'Ag' : 'Au', 0, 14, 40, mix(c, C.deep, 0.45))}
    </g>;
  };
  // each extra coin grows in as the count passes it (no coin pops in at full size)
  return S(<g>{Array.from({ length: n }, (_, i) => {
    const g = i ? ez(c01(m - i)) : 1;
    return <g key={i} transform={`translate(${i ? (rnd(i, 61) - 0.5) * 500 : 0},${i ? (rnd(i, 62) - 0.5) * 160 + 120 : 0}) scale(${g})`} opacity={g}>{coin(i, 0, 0)}</g>;
  })}</g>);
});

/** A small furnace that turns ore into a silver bar with a grey puff (lead). k 0..1 runs it once. */
reg('furnace', (el, p, t) => {
  const k = c01(K(el.k, p, 0));
  return S(<g>
    <path d="M-110,0 L-90,-200 L90,-200 L110,0Z" fill={mix(C.tangerine, C.deep, 0.55)} />
    <rect x={-40} y={-260} width={80} height={70} fill={mix(C.tangerine, C.deep, 0.65)} />
    <rect x={-50} y={-110} width={100} height={80} rx={40} fill={C.deep} />
    <ellipse cx={0} cy={-62} rx={30 + 4 * Math.sin(t * 9)} ry={24} fill={C.tangerine} opacity={0.9} />
    {k > 0 && k < 1 && <circle cx={-200 + 200 * ez(c01(k * 2))} cy={-60} r={26} fill={'#6B7393'} opacity={1 - c01(k * 2 - 0.9) * 10} />}
    {k > 0.5 && <g transform={`translate(${200 * ez(c01(k * 2 - 1))},-30)`}><rect x={-40} y={-16} width={80} height={32} rx={6} fill={SILVER} /></g>}
    {k > 0.5 && Array.from({ length: 3 }, (_, i) => { const u = ((t * 0.5 + i / 3) % 1); return <circle key={i} cx={Math.sin(t + i) * 10} cy={-270 - u * 150} r={20 + 26 * u} fill={'#6B7393'} opacity={Math.min(1, u * 6) * (1 - u) * 0.6} />; })}
  </g>);
});

/** A six-sided die (dots only). roll 0..1: tumbles in and settles showing one lit face. */
reg('die', (el, p, t) => {
  const r = c01(K(el.roll, p, 1));
  const spin = (1 - ez(r)) * 720;
  const dots = [[-38, -38], [38, -38], [-38, 0], [38, 0], [-38, 38], [38, 38]];
  return S(<g transform={`translate(${(1 - ez(r)) * -400},${-Math.abs(Math.sin(ez(r) * Math.PI * 2)) * 60 * (1 - r)}) rotate(${spin})`}>
    <rect x={-90} y={-90} width={180} height={180} rx={34} fill={C.paper} />
    <rect x={-90} y={-90} width={180} height={180} rx={34} fill={C.deep} opacity={0.1} transform="translate(-8,8)" />
    {r > 0.95 ? <circle r={24} fill={C.red} /> : dots.map(([x, y], i) => <circle key={i} cx={x} cy={y} r={14} fill={C.ink} />)}
  </g>);
});

/** Wooden gate with a small "Full" sign (no graves, nothing grim). */
reg('gate', () => S(<g>
  {[-160, 160].map((x) => <rect key={x} x={x - 18} y={-240} width={36} height={240} fill={'#6B7393'} />)}
  {Array.from({ length: 7 }, (_, i) => <rect key={i} x={-130 + i * 40} y={-200} width={10} height={200} fill={SILVER} opacity={0.8} />)}
  <rect x={-150} y={-210} width={300} height={14} fill={SILVER} />
  <g transform="translate(0,-110) rotate(-4)"><rect x={-80} y={-34} width={160} height={68} rx={10} fill={C.paper} />{T('Full', 0, 14, 40, C.red)}</g>
</g>));

/** A barn (for 1816 New England). frost 0..1 whitens the roof and ground. */
reg('barn', (el, p) => {
  const fr = c01(K(el.frost, p, 0));
  return S(<g>
    <rect x={-170} y={-200} width={340} height={200} fill={mix(C.red, C.deep, 0.25)} />
    <path d="M-200,-190 L0,-320 L200,-190Z" fill={mix(mix(C.red, C.deep, 0.45), C.paper, fr * 0.8)} />
    <rect x={-60} y={-140} width={120} height={140} fill={mix(C.red, C.deep, 0.5)} />
    <path d="M-60,-140 L60,0 M60,-140 L-60,0" stroke={C.paper} strokeWidth={6} opacity={0.6} />
    <rect x={-240} y={0} width={480} height={20} rx={8} fill={mix(C.aqua, C.paper, fr)} />
  </g>);
});

/** Footprints in snow leading away. k 0..1 draws them one by one. */
reg('steps', (el, p) => {
  const k = K(el.k, p, 1);
  const n = 10;
  return S(<g>{Array.from({ length: n }, (_, i) => {
    const kk = ez(c01(k * n - i));
    return <ellipse key={i} cx={i * 70} cy={(i % 2 ? 14 : -14) - i * 6} rx={18} ry={10} fill={C.navy} opacity={0.45 * kk} />;
  })}</g>);
});

/** Market stall (for the busier economy). */
reg('stall', (el, p, t) => S(<g>
  <rect x={-170} y={-60} width={340} height={60} rx={8} fill={WOOD} />
  {[-150, 150].map((x) => <rect key={x} x={x - 8} y={-240} width={16} height={240} fill={WOOD2} />)}
  <path d="M-200,-230 L200,-230 L180,-280 L-180,-280Z" fill={C.aqua} />
  {Array.from({ length: 5 }, (_, i) => <path key={i} d={`M${-200 + i * 80},-230 Q${-160 + i * 80},${-200 + Math.sin(t * 2 + i) * 3} ${-120 + i * 80},-230`} fill={i % 2 ? C.paper : C.aqua} />)}
  {[-90, 0, 90].map((x, i) => <circle key={i} cx={x} cy={-80} r={22} fill={[C.tangerine, C.lemon, C.flamingo][i]} />)}
</g>));

/** A phone showing a generic headline (no real outlet). */
reg('phone', (el) => {
  const lines = String(el.s ?? '').split('\n');
  return S(<g>
    <rect x={-210} y={-330} width={420} height={660} rx={44} fill={C.ink} stroke={SILVER} strokeWidth={8} />
    <rect x={-180} y={-270} width={360} height={540} rx={16} fill={C.paper} />
    <rect x={-180} y={-270} width={360} height={60} fill={C.grape} />{T('News', -150, -230, 30, C.paper, 1, 'Fredoka', 'start')}
    {lines.map((l, i) => T(l, 0, -140 + i * 54, 44, C.ink))}
    <rect x={-150} y={80} width={300} height={140} rx={12} fill={C.deep} />
    <circle cx={60} cy={130} r={30} fill={C.paper} opacity={0.2} />
    {[0, 1].map((i) => <rect key={i} x={-150} y={236 + i * 18} width={300 - i * 80} height={8} rx={4} fill={C.ink} opacity={0.3} />)}
  </g>);
});

/** Storybook with three snowy panels. open 0..1. */
reg('story', (el, p, t) => {
  const o = ez(K(el.open, p, 1));
  const on = K(el.on, p, 3);
  return S(<g>
    <rect x={-480} y={-230} width={960} height={460} rx={18} fill={C.grape} />
    <g transform={`scale(${0.3 + 0.7 * o},1)`}>
      <rect x={-460} y={-210} width={920} height={420} rx={12} fill={C.paper} />
      {[0, 1, 2].map((i) => {
        const k = ez(c01(on - i));
        return <g key={i} transform={`translate(${(i - 1) * 300},0)`} opacity={k * o}>
          <rect x={-130} y={-170} width={260} height={280} rx={14} fill={mix(C.cobalt, C.navy, 0.4)} />
          <path d="M-130,40 Q-60,0 0,30 T130,20 L130,110 L-130,110Z" fill={C.paper} />
          {Array.from({ length: 6 }, (_, j) => <circle key={j} cx={-100 + j * 40} cy={-150 + ((t * 25 + j * 37 + i * 11) % 200)} r={5} fill={C.paper} />)}
          {T('Winter', 0, 160, 36, C.ink)}
        </g>;
      })}
    </g>
  </g>);
});

/** Two sky panels side by side: left pitch black (myth), right the dim Sun (what they saw). cross: 0..1 crosses the left. */
reg('skies', (el, p) => {
  const cr = ez(K(el.cross, p, 0));
  const lo = 1 - 0.6 * ez(K(el.fold, p, 0));
  return S(<g>
    <g opacity={lo}><rect x={-560} y={-210} width={480} height={360} rx={24} fill={'#000000'} stroke={C.paper} strokeWidth={4} />
      {T('Pitch Black', -320, 210, 40, C.paper)}
      <path d={`M-520,-170 L${-520 + 400 * cr},${-170 + 280 * cr}`} stroke={C.red} strokeWidth={16} strokeLinecap="round" opacity={cr > 0 ? 1 : 0} />
      <path d={`M-120,-170 L${-120 - 400 * c01(cr * 2 - 1)},${-170 + 280 * c01(cr * 2 - 1)}`} stroke={C.red} strokeWidth={16} strokeLinecap="round" opacity={cr > 0.5 ? 1 : 0} /></g>
    <rect x={80} y={-210} width={480} height={360} rx={24} fill={mix(C.navy, C.cobalt, 0.3)} stroke={C.paper} strokeWidth={4} />
    <circle cx={400} cy={-110} r={58} fill={mix(C.paper, C.cobalt, 0.28)} /><circle cx={400} cy={-110} r={80} fill={C.paper} opacity={0.08} />
    <rect x={80} y={60} width={480} height={90} rx={0} fill={'#1E2A55'} />
    {T('Dimmed', 320, 210, 40, C.lemon)}
  </g>);
});

/** Two bars for the plague death toll. a, b: 0..1 growth. */
reg('toll', (el, p) => {
  const a = ez(K(el.a, p, 1)), b = ez(K(el.b, p, 0));
  return S(<g>
    <rect x={-420} y={-80} width={840} height={40} rx={20} fill={C.grid} />
    <rect x={-420} y={-80} width={840 * 0.42 * a} height={40} rx={20} fill={C.red} />
    {T('Older Books: 1/3 to 1/2', -420, -100, 36, C.paper, a, 'Fredoka', 'start')}
    <rect x={-420} y={80} width={840} height={40} rx={20} fill={C.grid} />
    <rect x={-420} y={80} width={840 * 0.12 * b} height={40} rx={20} fill={C.aqua} />
    {T('2019 Study: Much Less Damage Found', -420, 60, 36, C.paper, b, 'Fredoka', 'start')}
  </g>);
});

/** A satellite that drifts in a slow arc. */
reg('satellite', (el, p, t) => S(<g transform={`rotate(${Math.sin(t * 0.6) * 10})`}>
  <rect x={-24} y={-20} width={48} height={40} rx={8} fill={SILVER} />
  {[-1, 1].map((s) => <rect key={s} x={s > 0 ? 30 : -110} y={-16} width={80} height={32} fill={C.cobalt} stroke={SILVER} strokeWidth={3} />)}
  <line x1={0} y1={20} x2={0} y2={44} stroke={SILVER} strokeWidth={4} /><circle cx={0} cy={48} r={7} fill={C.red} />
</g>));

/** A cargo ship. */
reg('cargo', (el, p, t) => S(<g transform={`translate(0,${Math.sin(t * 1.5) * 4})`}>
  <path d="M-150,0 L150,0 L120,50 L-130,50Z" fill={C.red} />
  {[-90, -30, 30, 90].map((x, i) => <rect key={x} x={x - 26} y={-44} width={52} height={44} fill={[C.aqua, C.lemon, C.cobalt, C.tangerine][i]} />)}
  <rect x={100} y={-80} width={30} height={80} fill={C.paper} />
</g>));

/** Simple chain arrow (→) drawn between two items. k 0..1 draws it. dotted for "not proven". */
reg('arrow', (el, p) => {
  const k = ez(K(el.k, p, 1));
  const L = el.L ?? 200;
  return S(<g>
    <line x1={0} y1={0} x2={L * k} y2={0} stroke={col(el.c ?? 'paper')} strokeWidth={10} strokeLinecap="round" strokeDasharray={el.dotted ? '4 22' : undefined} />
    {k > 0.9 && <path d={`M${L + 10},0 L${L - 26},-24 L${L - 26},24Z`} fill={col(el.c ?? 'paper')} />}
  </g>);
});

/** Speech bubble with text (for "Hold on!"). */
reg('say', (el, p, t, lt) => {
  const g = ez(lt / 0.45);
  const s = String(el.s ?? 'Hold on!');
  const w = s.length * 28 + 70;
  return S(<g transform={`scale(${0.85 + 0.15 * g})`} opacity={g}>
    <rect x={-w / 2} y={-50} width={w} height={100} rx={50} fill={C.paper} />
    <path d={`M${(el.tail ?? -1) * w * 0.2},44 L${(el.tail ?? -1) * w * 0.32},92 L${(el.tail ?? -1) * w * 0.05},46Z`} fill={C.paper} />
    {T(s, 0, 18, 52, C.ink)}
  </g>);
});

/** A big stamp mark (rounded rectangle outline with text), settles softly. */
reg('stamp', (el, p, t, lt) => {
  const g = ez(lt / 0.35);
  const s = String(el.s ?? 'Checked');
  const c = col(el.c ?? 'red');
  const w = s.length * 46 + 80;
  return S(<g transform={`rotate(${el.r ?? -8}) scale(${1.25 - 0.25 * g})`} opacity={g * 0.95}>
    <rect x={-w / 2} y={-62} width={w} height={124} rx={22} fill="none" stroke={c} strokeWidth={12} />
    {T(s, 0, 28, 80, c)}
  </g>);
});
