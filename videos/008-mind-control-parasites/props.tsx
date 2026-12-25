// Video 008's own props (mind-control parasites). Every type is registered as x008_*.
// Flat shapes in the channel palette, light from the top right, no faces on props, no blur.
// el = element from scenes.json, p = scene progress 0..1 (kf for keyframed values),
// t = video seconds, lt = seconds since the element appeared.
import React from 'react';
import { registerElement } from '../../shared/engine/registry';
import './places';
import '../../shared/engine/skies';
import { kf } from '../../shared/engine/kf';
import { C, col } from '../../shared/brand/palette';
import { S, c01, ez, rnd, mix } from '../../shared/engine/props';

const F = 'Fredoka';
const LIMB = '#2A3566';
const lbl = (s: string, x: number, y: number, size = 34, color: string = C.paper, o = 1, anchor: 'middle' | 'start' | 'end' = 'middle') => (
  <text x={x} y={y} textAnchor={anchor} fontFamily={F} fontWeight={600} fontSize={size} fill={color} opacity={o}>{s}</text>
);
/** Grow-in for a prop's first appearance; a prop carried over from the last scene (el.carried) is already grown. */
const grow = (lt: number, d = 0.6, delay = 0, el?: any) => (el?.carried ? 1 : ez((lt - delay) / d));
const pathOf = (pts: [number, number][]) => pts.map(([x, y], i) => `${i ? 'L' : 'M'}${x.toFixed(1)},${y.toFixed(1)}`).join(' ');
const shade = (c: string, m = 0.3) => mix(col(c), C.deep, m);
const lighten = (c: string, m = 0.3) => mix(col(c), C.paper, m);

// ------------------------------------------------------------------ worm / fluke squiggle
/** A worm or fluke (no face): len, coil 0 (wavy line) .. 1 (tight coil), sw, color, glow 0..1. */
const squigglePts = (len: number, coil: number, t: number, speed = 3): [number, number][] => {
  const N = 60; const out: [number, number][] = [];
  const turns = 2.6; const r0 = len / (2 * Math.PI * turns * 0.75);
  for (let i = 0; i <= N; i++) {
    const s = i / N;
    const wx = (s - 0.5) * len, wy = (len * 0.05) * Math.sin(s * 11 - t * speed);
    const a = s * turns * 2 * Math.PI + t * 0.4, r = r0 * (0.35 + 0.65 * s) + 2 * Math.sin(s * 20 - t * speed);
    const cx = Math.cos(a) * r, cy = Math.sin(a) * r;
    out.push([wx + (cx - wx) * coil, wy + (cy - wy) * coil]);
  }
  return out;
};
/** A four-legged animal in profile (icon units, about -50 to 50): spots, mane, long tail, bushy tail or a long snout. */
const beast = (c: string, belly: string, t: number, o: { spots?: string; mane?: string; long?: number; bushy?: number; snout?: number } = {}) => {
  const w = 4 * Math.sin(t * 1.8), leg = (x: number, d: number, back: boolean) => <path key={`${x}${back}`} d={`M${x},8 L${x + d},38`} stroke={back ? mix(c, C.ink, 0.28) : c} strokeWidth={9} strokeLinecap="round" />;
  return <g>
    {o.long ? <path d={`M-38,-6 Q-58,${-10 + w} -56,${-32 + w} Q-54,${-42 + w} -46,${-40 + w}`} fill="none" stroke={c} strokeWidth={6} strokeLinecap="round" /> : <path d={`M-34,-8 Q-58,${-6 + w} -62,${16 + w} Q-46,${14 + w} -32,4Z`} fill={o.bushy ? mix(c, C.ink, 0.15) : c} />}
    {leg(-24, -3, true)}{leg(24, 3, true)}
    <path d="M-42,2 Q-42,-18 -20,-18 L20,-20 Q36,-20 34,2 Q30,16 8,14 L-24,16 Q-40,16 -42,2Z" fill={c} /><path d="M-26,14 Q0,4 24,12 L8,15 L-24,16Z" fill={belly} />
    {leg(-32, -1, false)}{leg(17, 1, false)}
    {o.spots && [[-32, -4], [-22, -11], [-14, 0], [-4, -11], [4, -1], [12, -13], [22, -4], [-26, 5]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={3} fill={o.spots} />)}
    {o.mane && <circle cx={38} cy={-24} r={24} fill={o.mane} />}
    <path d="M28,-36 L30,-50 L39,-40Z M42,-40 L51,-49 L52,-35Z" fill={mix(c, C.ink, o.mane ? 0 : 0.18)} />
    <circle cx={39} cy={-26} r={16} fill={c} />{o.snout ? <path d="M44,-34 L66,-23 Q68,-16 60,-15 L42,-13Z" fill={belly} /> : <ellipse cx={51} cy={-20} rx={9} ry={7} fill={belly} />}
    <circle cx={o.snout ? 65 : 57} cy={o.snout ? -21 : -23} r={3.4} fill={C.ink} /><circle cx={44} cy={-30} r={2.8} fill={C.ink} />
  </g>;
};

registerElement('x008_squiggle', (el, p, t, lt) => {
  const len = kf(el.len, p, 160); const coil = kf(el.coil, p, 0); const sw = el.sw ?? 7; const g = kf(el.glow, p, 0);
  const pts = squigglePts(len, coil, t + (el.seed ?? 0), el.speed ?? 3);
  const d = pathOf(pts);
  return S(<g transform={`rotate(${el.rot0 ?? 0})`}>
    {g > 0 && <path d={d} fill="none" stroke={C.lemon} strokeWidth={sw * 3.2} strokeLinecap="round" opacity={0.35 * g} />}
    <path d={d} fill="none" stroke={col(el.color ?? 'paper')} strokeWidth={sw} strokeLinecap="round" />
    <circle cx={pts[pts.length - 1][0]} cy={pts[pts.length - 1][1]} r={sw * 0.75} fill={col(el.color ?? 'paper')} />
  </g>);
});

// ------------------------------------------------------------------ pond, moon, grass
registerElement('x008_pond', (el, p, t) => {
  const w = el.w ?? 900, h = el.h ?? 200; const sh = kf(el.shimmer, p, 1); const rip = kf(el.ripple, p, 0);
  const rx = el.rx ?? w * 0.15;
  return S(<g>
    <ellipse cx={0} cy={0} rx={w / 2} ry={h / 2} fill={shade('cobalt', 0.62)} />
    <ellipse cx={w * 0.04} cy={-h * 0.04} rx={w / 2 - 22} ry={h / 2 - 16} fill={shade('cobalt', 0.48)} />
    {Array.from({ length: 9 }, (_, i) => {
      const yy = -h * 0.28 + i * h * 0.07; const ww = (70 - Math.abs(i - 4) * 9) * (0.8 + 0.2 * Math.sin(t * 2 + i));
      return <rect key={i} x={rx - ww / 2 + 8 * Math.sin(t * 1.3 + i * 0.9)} y={yy} width={ww} height={5} rx={2.5} fill={C.paper} opacity={0.55 * sh * (1 - Math.abs(i - 4) / 6)} />;
    })}
    {rip > 0 && [0, 1, 2].map((i) => {
      const q = c01(rip * 1.4 - i * 0.2);
      return q > 0 ? <ellipse key={i} cx={el.ripX ?? -w * 0.32} cy={el.ripY ?? -h * 0.1} rx={20 + 160 * q} ry={6 + 40 * q} fill="none" stroke={C.paper} strokeWidth={4} opacity={0.7 * (1 - q)} /> : null;
    })}
  </g>);
});
registerElement('x008_moon', (el, p, t) => {
  const r = el.r ?? 70;
  return S(<g>
    {[2.2, 1.7, 1.35].map((k, i) => <circle key={i} r={r * k} fill={C.lemon} opacity={0.04 + i * 0.03 + 0.01 * Math.sin(t + i)} />)}
    <circle r={r} fill={mix(C.paper, C.lemon, 0.25)} />
    <circle cx={-r * 0.3} cy={r * 0.2} r={r * 0.16} fill={C.lemon} opacity={0.35} />
    <circle cx={r * 0.25} cy={-r * 0.3} r={r * 0.1} fill={C.lemon} opacity={0.35} />
  </g>);
});
/** Grass along a bank: w wide, n blades, plus an optional tall blade (tall = height, at tx). */
registerElement('x008_grass', (el, p, t, lt) => {
  const w = el.w ?? 600, n = el.n ?? 26, hh = el.h ?? 70; const g = grow(lt, 0.8, 0, el);
  const tall = kf(el.tall, p, 0);
  const colr = col(el.color ?? '#1F6B5C');
  return S(<g>
    {Array.from({ length: n }, (_, i) => {
      const x = -w / 2 + (i + 0.5) * (w / n) + (rnd(i, 3) - 0.5) * 10; const H = hh * (0.6 + 0.6 * rnd(i, 7)) * g;
      const sway = 6 * Math.sin(t * 1.2 + i * 0.7);
      return <path key={i} d={`M${x - 6},0 Q${x + sway * 0.5},${-H * 0.5} ${x + sway},${-H} Q${x + 2},${-H * 0.5} ${x + 6},0Z`} fill={i % 3 ? colr : mix(colr, C.aqua, 0.35)} />;
    })}
    {tall > 0 && (() => {
      const x = el.tx ?? 0; const sway = (el.still ? 0 : 5) * Math.sin(t * 0.9);
      return <path d={`M${x - 11},0 Q${x - 4},${-tall * 0.55} ${x + sway},${-tall} Q${x + 7},${-tall * 0.55} ${x + 11},0Z`} fill={mix(colr, C.aqua, 0.5)} />;
    })()}
  </g>);
});

// ------------------------------------------------------------------ the Control Ladder
/** labels: 6 names; lit: how many rungs are named (fractional = writing in); wheel: rung the wheel sits on (0 = below). */
registerElement('x008_ladder', (el, p, t, lt) => {
  const n = 6, H = el.h ?? 660, W = el.w ?? 250; const lit = kf(el.lit, p, 0); const wheel = kf(el.wheel, p, 0);
  const g = grow(lt, 0.9, 0, el); const gap = H / (n + 0.4);
  const labels: string[] = el.labels ?? ['Nudge', 'Timetable', 'Leash', 'Puppet', 'Surgeon', 'One Gene'];
  const ry = (i: number) => H / 2 - gap * (i + 0.7);
  const wy = H / 2 - gap * (wheel - 0.3) - 10;
  return S(<g opacity={g}>
    <rect x={-W / 2 - 16} y={-H / 2} width={16} height={H} rx={8} fill={lighten('tangerine', 0.1)} />
    <rect x={W / 2} y={-H / 2} width={16} height={H} rx={8} fill={shade('tangerine', 0.15)} />
    {labels.map((s, i) => {
      const on = c01(lit - i);
      return <g key={i} transform={`translate(0,${ry(i)})`}>
        <rect x={-W / 2} y={-24} width={W} height={48} rx={14} fill={on > 0 ? mix(C.grid, C.lemon, 0.85 * on) : C.grid} stroke={C.paper} strokeOpacity={0.3} strokeWidth={2} />
        {on <= 0 ? lbl('?', 0, 12, 32, C.paper, 0.5) : lbl(s, 0, 12, 32, C.ink, on)}
        {lbl(String(i + 1), -W / 2 - 40, 12, 26, C.paper, 0.6)}
      </g>;
    })}
    {wheel > 0 && <g transform={`translate(${W / 2 + 62},${wy}) rotate(${t * 40})`}>
      <circle r={28} fill="none" stroke={C.lemon} strokeWidth={8} />
      {[0, 120, 240].map((a) => <line key={a} x1={0} y1={0} x2={28 * Math.cos(a * Math.PI / 180)} y2={28 * Math.sin(a * Math.PI / 180)} stroke={C.lemon} strokeWidth={6} />)}
      <circle r={8} fill={C.lemon} />
    </g>}
  </g>);
});

// ------------------------------------------------------------------ worn costume pieces (wear=[{t:..., at:...}])
// Units: the character's view box (260 x 338 at h 338). Anchor points: head (top of head), face, body, back, feet.
registerElement('x008_antennae', (el, p, t) => {
  const L = el.len ?? 90, sp = el.spread ?? 34; const c = col(el.color ?? LIMB); const k = el.wig ?? 1;
  const one = (s: number) => {
    const a = Math.sin(t * 2.2 + s) * 6 * k;
    const tip: [number, number] = [s * (sp + L * 0.45) + a, -L];
    return <g key={s}>
      <path d={`M${s * sp * 0.5},6 Q${s * sp},${-L * 0.55} ${tip[0]},${tip[1]}`} fill="none" stroke={c} strokeWidth={7} strokeLinecap="round" />
      {el.balls !== false && <circle cx={tip[0]} cy={tip[1]} r={9} fill={c} />}
    </g>;
  };
  return S(<g>{one(-1)}{one(1)}</g>);
});
registerElement('x008_hindlegs', (el) => {
  const c = col(el.color ?? LIMB);
  const leg = (s: number) => <path key={s} d={`M${s * 70},20 L${s * 125},-70 L${s * 150},70`} fill="none" stroke={c} strokeWidth={13} strokeLinejoin="round" strokeLinecap="round" />;
  return S(<g>{leg(-1)}{leg(1)}</g>);
});
registerElement('x008_fins', (el, p, t) => {
  const c = shade(el.color ?? 'cobalt', 0.2); const w = Math.sin(t * 5) * 8;
  return S(<g>
    <path d={`M80,10 L${150 + w},${-40} L${145 - w},${60}Z`} fill={c} />
    <path d={`M-30,-78 Q10,-125 45,-78Z`} fill={c} />
    <path d={`M-84,20 L${-120 - w * 0.5},${0} L${-112},${40}Z`} fill={c} opacity={0.9} />
  </g>);
});
registerElement('x008_shell', (el) => {
  const c = mix(C.tangerine, C.deep, 0.45);
  return S(<g>
    <ellipse cx={0} cy={10} rx={108} ry={98} fill={c} />
    <line x1={0} y1={-86} x2={0} y2={106} stroke={C.deep} strokeWidth={5} opacity={0.6} />
    {[-1, 1].map((s) => [0, 1, 2].map((i) => <line key={s + '' + i} x1={s * 96} y1={-20 + i * 40} x2={s * 150} y2={-40 + i * 52} stroke={LIMB} strokeWidth={8} strokeLinecap="round" />))}
  </g>);
});
registerElement('x008_segments', (el, p, t) => {
  const c = col(el.color ?? 'cobalt');
  return S(<g>{[0, 1, 2, 3].map((i) => {
    const r = 62 - i * 9; const x = 105 + i * 72; const y = 40 + 8 * Math.sin(t * 3 - i * 0.9);
    return <g key={i}><circle cx={x} cy={y} r={r} fill={shade(c, 0.12 + i * 0.05)} />
      <rect x={x - 8} y={y - r} width={16} height={r * 2} fill={C.lemon} opacity={0.8} /></g>;
  })}</g>);
});
registerElement('x008_stripes', () => S(<g opacity={0.85}>
  <path d="M-70,-50 Q0,-35 70,-50 L74,-30 Q0,-15 -74,-30Z" fill={C.lemon} />
  <path d="M-84,10 Q0,25 84,10 L84,30 Q0,45 -84,30Z" fill={C.lemon} />
</g>));
registerElement('x008_ears', (el) => {
  const k = el.k ?? 'rat'; const c = col(el.color ?? 'cobalt');
  if (k === 'rat') return S(<g>{[-1, 1].map((s) => <g key={s}><circle cx={s * 62} cy={4} r={34} fill={shade(c, 0.1)} /><circle cx={s * 62} cy={6} r={20} fill={C.flamingo} opacity={0.8} /></g>)}</g>);
  if (k === 'chimp') return S(<g>{[-1, 1].map((s) => <g key={s}><circle cx={s * 92} cy={62} r={28} fill={shade(c, 0.25)} /><circle cx={s * 92} cy={62} r={15} fill={lighten(c, 0.35)} /></g>)}</g>);
  if (k === 'hyena') return S(<g>{[-1, 1].map((s) => <g key={s}><ellipse cx={s * 55} cy={-6} rx={24} ry={32} fill={shade(c, 0.15)} /><ellipse cx={s * 55} cy={-2} rx={12} ry={18} fill={C.ink} opacity={0.5} /></g>)}</g>);
  if (k === 'cow') return S(<g>{[-1, 1].map((s) => <g key={s}>
    <path d={`M${s * 40},8 Q${s * 78},-6 ${s * 80},-44 Q${s * 62},-14 ${s * 30},-4Z`} fill={C.paper} />
    <ellipse cx={s * 92} cy={26} rx={30} ry={13} fill={shade(c, 0.15)} transform={`rotate(${s * 20} ${s * 92} 26)`} /></g>)}</g>);
  // pointed ears: wolf, cat, lion cub
  return S(<g>{[-1, 1].map((s) => <g key={s}>
    <path d={`M${s * 30},10 L${s * 58},-52 L${s * 84},14Z`} fill={shade(c, 0.12)} />
    <path d={`M${s * 44},6 L${s * 58},-30 L${s * 72},8Z`} fill={k === 'cat' ? C.flamingo : C.paper} opacity={0.75} /></g>)}</g>);
});
registerElement('x008_tail', (el, p, t) => {
  const k = el.k ?? 'rat'; const c = col(el.color ?? 'cobalt'); const w = Math.sin(t * 2.4) * 14;
  if (k === 'rat') return S(<path d={`M60,0 Q150,${30 + w} 180,${-40 - w} T230,${-70 + w}`} fill="none" stroke={C.flamingo} strokeWidth={9} strokeLinecap="round" />);
  if (k === 'wolf') return S(<path d={`M60,10 Q150,${-10 + w} 175,${-80 + w} Q140,${-30} 70,40Z`} fill={shade(c, 0.15)} />);
  return S(<path d={`M60,10 Q140,${0 + w} 150,${-70 + w}`} fill="none" stroke={shade(c, 0.15)} strokeWidth={14} strokeLinecap="round" />);
});
registerElement('x008_beak', () => S(<g>
  <path d="M-26,0 L26,0 L0,38Z" fill={C.tangerine} /><path d="M-26,0 L26,0 L0,14Z" fill={mix(C.tangerine, C.paper, 0.25)} />
</g>));
registerElement('x008_wings', (el, p, t) => {
  const c = shade(el.color ?? 'grape', 0.2); const f = Math.sin(t * (el.speed ?? 9)) * 22;
  return S(<g>{[-1, 1].map((s) => <path key={s} d={`M${s * 70},-10 Q${s * 170},${-60 - f} ${s * 190},${10 - f * 0.4} Q${s * 140},${30} ${s * 74},40Z`} fill={c} />)}</g>);
});
registerElement('x008_mane', (el, p, t) => S(<g>{Array.from({ length: 14 }, (_, i) => {
  const a = (i / 14) * Math.PI * 2; const r = 128 + 6 * Math.sin(t * 2 + i);
  return <circle key={i} cx={Math.cos(a) * r * 0.85} cy={Math.sin(a) * r * 0.85} r={48} fill={i % 2 ? C.tangerine : mix(C.tangerine, C.lemon, 0.5)} />;
})}</g>));
registerElement('x008_spots', (el) => {
  const k = el.k ?? 'leopard'; const fill = k === 'cow' ? C.paper : C.ink;
  const pts = k === 'cow' ? [[-40, -30, 26], [35, 20, 30], [-20, 45, 18]] : [[-50, -30, 10], [-10, -55, 8], [40, -35, 11], [55, 15, 9], [-45, 30, 10], [10, 40, 12], [-5, -5, 7]];
  return S(<g opacity={k === 'cow' ? 0.95 : 0.55}>{pts.map(([x, y, r], i) => <circle key={i} cx={x} cy={y} r={r} fill={fill} />)}</g>);
});
registerElement('x008_coat', () => S(<g>
  <path d="M-58,-10 L-18,40 L-40,110 L-74,110Z" fill={C.paper} /><path d="M58,-10 L18,40 L40,110 L74,110Z" fill={C.paper} />
  <rect x={36} y={52} width={26} height={30} rx={4} fill={mix(C.paper, C.ink, 0.12)} />
  <line x1={44} y1={46} x2={44} y2={60} stroke={C.cobalt} strokeWidth={4} /><line x1={52} y1={44} x2={52} y2={60} stroke={C.flamingo} strokeWidth={4} />
</g>));
registerElement('x008_glass', (el, p, t) => S(<g transform={`rotate(${-20 + 6 * Math.sin(t)})`}>
  <line x1={0} y1={0} x2={0} y2={70} stroke={mix(C.tangerine, C.deep, 0.4)} strokeWidth={12} strokeLinecap="round" />
  <circle cx={0} cy={-38} r={40} fill={C.aqua} opacity={0.25} /><circle cx={0} cy={-38} r={40} fill="none" stroke={C.paper} strokeWidth={9} />
  <path d="M-18,-58 Q-4,-66 10,-60" stroke={C.paper} strokeWidth={5} fill="none" opacity={0.8} />
</g>));
registerElement('x008_blindfold', () => S(<g>
  <path d="M-92,-14 Q0,-24 92,-14 L92,16 Q0,6 -92,16Z" fill={C.grape} /><path d="M88,0 L118,-16 L112,20Z" fill={C.grape} />
</g>));
registerElement('x008_crown', (el, p, t) => {
  const w = Math.sin(t * 3) * 6 * kf(el.wob, p, 1);
  return S(<g transform={`rotate(${w}) translate(0,-6)`}>
    <path d="M-40,0 L-40,-34 L-20,-14 L0,-42 L20,-14 L40,-34 L40,0Z" fill={C.lemon} />
    <circle cx={0} cy={-46} r={6} fill={C.flamingo} />
  </g>);
});
registerElement('x008_wet', (el, p, t) => S(<g>{[-50, -10, 35, 70].map((x, i) => {
  const q = ((t * 0.9 + i * 0.27) % 1); return <ellipse key={i} cx={x} cy={20 + q * 120} rx={6} ry={9} fill={C.aqua} opacity={0.8 * (1 - q) * kf(el.o2, p, 1)} />;
})}</g>));
/** Puppet strings worn on the head: they rise out of the top of the frame and sway with the body.
 *  s: strength 0..1 (dotted and faint below 0.5), snap: 0..1 (the strings break and fall away). */
registerElement('x008_strings', (el, p, t) => {
  const s = kf(el.s, p, 1); const snap = kf(el.snap, p, 0); const L = el.len ?? 1400;
  const pts: [number, number][] = el.pts ?? [[-110, 140], [0, 4], [110, 140]];
  if (s <= 0.001) return null;
  return S(<g opacity={Math.min(1, s * 1.6) * (1 - snap)}>{pts.map(([x, y], i) => {
    const sw = 2 * Math.sin(t * 0.8 + i);
    const cut = y - 60 - 200 * (1 - snap);
    return <g key={i}>
      <line x1={x} y1={y} x2={x * 0.6 + sw} y2={-L} stroke={C.paper} strokeWidth={3} strokeDasharray={s < 0.5 ? '8 10' : undefined} opacity={0.75} />
      {snap > 0 && <path d={`M${x},${y} Q${x + 20 * snap},${cut + 60} ${x - 10},${cut + 120 * snap}`} stroke={C.paper} strokeWidth={3} fill="none" />}
    </g>;
  })}<rect x={-140} y={-L - 40} width={280} height={24} rx={10} fill={mix(C.tangerine, C.deep, 0.3)} /></g>);
});
/** X-ray window over a body (worn at 'body'): mode worm | brain | flukes | fungus | chair; k: progress; o: opacity. */
registerElement('x008_xray', (el, p, t) => {
  const o = kf(el.o, p, 1); if (o <= 0.001) return null; const k = kf(el.k, p, 1); const r = el.r ?? 96; const mode = el.mode ?? 'worm';
  const brain = (cx: number, cy: number, s: number, glow = 0) => <g transform={`translate(${cx},${cy}) scale(${s})`}>
    {glow > 0 && <ellipse rx={58} ry={42} fill={C.lemon} opacity={0.25 * glow} />}
    <path d="M-44,10 Q-52,-30 -14,-34 Q0,-48 18,-34 Q52,-32 46,6 Q50,30 20,30 Q0,40 -20,30 Q-50,32 -44,10Z" fill={mix(C.flamingo, C.paper, 0.4)} opacity={0.9} />
    <path d="M-30,-6 Q-14,-18 0,-4 Q14,8 30,-8 M-26,14 Q-8,4 8,16" stroke={C.flamingo} strokeWidth={4} fill="none" />
  </g>;
  let inner: React.ReactNode = null;
  if (mode === 'worm') {
    inner = <path d={pathOf(squigglePts(420, 1, t * 0.6))} fill="none" stroke="#FFE6B8" strokeWidth={9} strokeLinecap="round" transform={`scale(${(0.3 + 0.7 * k) * r / 48})`} />;
  } else if (mode === 'brain') {
    inner = <g>{brain(0, -10, 1.3)}{Array.from({ length: 40 }, (_, i) => {
      const a = rnd(i, 2) * Math.PI * 2, rr = 50 * Math.sqrt(rnd(i, 5)); const on = c01(k * 1.3 - rnd(i, 9) * 0.3);
      return <circle key={i} cx={Math.cos(a) * rr * 1.1} cy={-10 + Math.sin(a) * rr * 0.7} r={4} fill={C.paper} opacity={on} />;
    })}</g>;
  } else if (mode === 'flukes') {
    inner = <g>{brain(0, -20, 1)}{[0, 1, 2].map((i) => {
      const main = i === 1; const tx2 = main ? -8 + 22 * k : -60 + i * 50; const ty = main ? 40 - 30 * k : 50;
      return <g key={i} transform={`translate(${tx2},${ty})`}><path d={pathOf(squigglePts(60, 0, t + i, 5))} fill="none" stroke={main ? C.lemon : C.paper} strokeWidth={5} strokeLinecap="round" opacity={main ? 1 : 0.7} /></g>;
    })}<line x1={-40} y1={30} x2={50} y2={30} stroke={C.red} strokeWidth={4} strokeDasharray="6 6" opacity={0.7 * k} /></g>;
  } else if (mode === 'fungus') {
    const clear = kf(el.clear, p, 0);
    inner = <g>{Array.from({ length: 26 }, (_, i) => {
      const a0 = rnd(i, 1) * Math.PI * 2, a1 = a0 + (rnd(i, 4) - 0.5) * 2; const r0 = 40 + 50 * rnd(i, 3), r1 = 30 + 55 * rnd(i, 8);
      const on = c01(k * 1.5 - rnd(i, 6) * 0.5);
      return <line key={i} x1={Math.cos(a0) * r0} y1={Math.sin(a0) * r0} x2={Math.cos(a1) * r1} y2={Math.sin(a1) * r1} stroke={C.paper} strokeWidth={3} opacity={0.85 * on} />;
    })}<circle r={36} fill={mix('#2F6FB4', C.lemon, 0.25 * clear)} />{brain(0, 0, 0.62, clear)}</g>;
  } else if (mode === 'chair') {
    inner = <g transform="translate(0,20)">
      <rect x={-30} y={-6} width={60} height={10} rx={4} fill={C.tangerine} /><rect x={-30} y={-56} width={10} height={56} rx={4} fill={C.tangerine} />
      <line x1={-24} y1={4} x2={-24} y2={34} stroke={C.tangerine} strokeWidth={7} /><line x1={24} y1={4} x2={24} y2={34} stroke={C.tangerine} strokeWidth={7} />
      <path d="M-4,-40 A26,26 0 1,0 22,-6 A20,20 0 1,1 -4,-40Z" fill={C.flamingo} transform={`translate(0,${-4 + 3 * Math.sin(t * 2)})`} />
    </g>;
  }
  // inset: a pointer from the window back to the spot on the body it shows (px, py in window units)
  const px = el.px, py = el.py; const pl = px !== undefined ? Math.hypot(px, py) : 0;
  return S(<g opacity={o}>
    {pl > r && <g><line x1={(px / pl) * r} y1={(py / pl) * r} x2={px} y2={py} stroke={C.lemon} strokeWidth={5} strokeDasharray="8 8" opacity={0.9} />
      <circle cx={px} cy={py} r={9} fill={C.lemon} /></g>}
    <circle r={r} fill="#2F6FB4" /><circle r={r} fill="none" stroke={C.lemon} strokeWidth={8} />
    <g transform={mode === 'worm' ? undefined : `scale(${r / 100})`}>{inner}</g>
  </g>);
});

// ------------------------------------------------------------------ small icons (no faces)
const icon = (k: string, t: number): React.ReactNode => {
  switch (k) {
    case 'leash': return <g><circle cx={-30} cy={-20} r={24} fill="none" stroke={C.flamingo} strokeWidth={10} /><path d="M-12,-4 Q20,30 50,10 Q70,-4 60,-30" fill="none" stroke={C.flamingo} strokeWidth={9} strokeLinecap="round" /><circle cx={60} cy={-34} r={9} fill={C.lemon} /></g>;
    case 'house': return <g><path d="M-44,0 L0,-40 L44,0Z" fill={C.flamingo} /><rect x={-34} y={0} width={68} height={46} fill={C.paper} /><rect x={-10} y={16} width={20} height={30} fill={C.grape} /></g>;
    case 'apple': return <g><circle cx={-12} cy={8} r={30} fill={C.red} /><circle cx={12} cy={8} r={30} fill={C.red} /><path d="M0,-20 Q6,-40 18,-44" stroke={LIMB} strokeWidth={6} fill="none" /><ellipse cx={14} cy={-30} rx={12} ry={6} fill={C.aqua} /></g>;
    case 'car': return <g><rect x={-50} y={-10} width={100} height={30} rx={10} fill={C.cobalt} /><path d="M-30,-10 L-18,-34 L22,-34 L34,-10Z" fill={lighten('cobalt', 0.2)} /><circle cx={-28} cy={22} r={12} fill={C.ink} /><circle cx={28} cy={22} r={12} fill={C.ink} /></g>;
    case 'map': return <g><path d="M-48,-30 L-16,-40 L16,-30 L48,-40 L48,36 L16,46 L-16,36 L-48,46Z" fill={C.paper} /><path d="M-16,-40 L-16,36 M16,-30 L16,46" stroke={C.ink} strokeWidth={3} opacity={0.3} /><path d="M-30,10 Q0,-20 30,8" stroke={C.red} strokeWidth={4} strokeDasharray="6 6" fill="none" /></g>;
    case 'bird': return <g><ellipse cx={0} cy={0} rx={40} ry={26} fill={C.grape} /><path d={`M-10,-6 Q-40,${-50 + 10 * Math.sin(t * 8)} -60,-20Z`} fill={shade('grape', 0.2)} /><path d="M38,-6 L60,0 L38,6Z" fill={C.tangerine} /></g>;
    case 'snail': return <g><path d="M-50,30 Q0,34 50,30 L56,20 Q0,16 -50,20Z" fill={mix(C.paper, C.aqua, 0.3)} /><circle cx={-4} cy={0} r={28} fill={C.tangerine} /><path d="M-4,0 m-16,0 a16,16 0 1,0 32,0 a10,10 0 1,0 -20,0" stroke={C.paper} strokeWidth={4} fill="none" /><line x1={44} y1={20} x2={54} y2={-4} stroke={mix(C.paper, C.aqua, 0.3)} strokeWidth={5} /></g>;
    case 'fish': return <g><ellipse cx={0} cy={0} rx={40} ry={22} fill={C.cobalt} /><path d="M34,0 L60,-20 L60,20Z" fill={shade('cobalt', 0.2)} /><circle cx={-22} cy={-4} r={4} fill={C.paper} /></g>;
    case 'ant': return <g fill={LIMB}><circle cx={-30} cy={0} r={13} /><ellipse cx={0} cy={0} rx={13} ry={10} /><ellipse cx={30} cy={2} rx={20} ry={14} />{[-1, 0, 1].map((i) => <path key={i} d={`M${i * 8},6 L${i * 16},26`} stroke={LIMB} strokeWidth={4} />)}<path d="M-36,-8 L-46,-26" stroke={LIMB} strokeWidth={4} /></g>;
    case 'cow': return <g><rect x={-46} y={-22} width={80} height={46} rx={18} fill={C.paper} /><circle cx={-20} cy={-4} r={10} fill={C.ink} /><circle cx={12} cy={8} r={8} fill={C.ink} /><rect x={30} y={-36} width={30} height={34} rx={12} fill={C.paper} /><path d="M34,-36 L28,-50 M56,-36 L62,-50" stroke={C.lemon} strokeWidth={5} />{[-34, -14, 10, 26].map((x) => <rect key={x} x={x} y={20} width={8} height={18} fill={C.paper} />)}</g>;
    case 'slime': return <g><path d="M-30,20 Q-40,-10 -14,-20 Q0,-36 16,-20 Q40,-12 30,20Z" fill={C.aqua} opacity={0.85} /><circle cx={-8} cy={-6} r={5} fill={C.paper} opacity={0.8} /></g>;
    case 'cat': return <g><ellipse cx={0} cy={10} rx={36} ry={30} fill={C.grape} /><path d="M-30,-6 L-24,-40 L-6,-16Z M30,-6 L24,-40 L6,-16Z" fill={C.grape} /><path d="M-40,10 L-60,4 M-40,18 L-60,20 M40,10 L60,4 M40,18 L60,20" stroke={C.paper} strokeWidth={3} /></g>;
    case 'rat': return <g><ellipse cx={0} cy={6} rx={36} ry={22} fill={mix(C.paper, C.ink, 0.4)} /><circle cx={-26} cy={-14} r={10} fill={C.flamingo} /><path d="M34,10 Q60,20 66,-6" stroke={C.flamingo} strokeWidth={4} fill="none" /></g>;
    case 'steak': return <g><path d="M-44,-8 Q-36,-38 8,-34 Q50,-30 46,6 Q40,38 -4,32 Q-30,30 -34,16 Q-50,10 -44,-8Z" fill="#F6D9C4" /><path d="M-34,-7 Q-28,-28 8,-25 Q40,-22 37,4 Q32,28 -3,23 Q-22,21 -26,10 Q-38,6 -34,-7Z" fill="#D9364B" /><path d="M-22,-6 Q-6,-18 10,-10 M-10,10 Q8,2 26,8" stroke="#F6B9B4" strokeWidth={4} fill="none" strokeLinecap="round" /><ellipse cx={18} cy={-8} rx={8} ry={6} fill="#F6E9DC" /></g>;
    case 'litter': return <g><path d="M-46,-6 L46,-6 L38,30 L-38,30Z" fill={C.aqua} /><rect x={-50} y={-14} width={100} height={10} rx={5} fill={lighten('aqua', 0.3)} />{[-20, 0, 18].map((x, i) => <circle key={i} cx={x} cy={-18} r={6} fill={C.paper} opacity={0.7} />)}</g>;
    case 'soil': return <g><path d="M-50,20 Q-30,-20 0,-16 Q30,-26 50,20Z" fill={mix(C.tangerine, C.deep, 0.55)} />{[-20, 4, 22].map((x, i) => <circle key={i} cx={x} cy={4 + i * 3} r={4} fill={C.paper} opacity={0.4} />)}</g>;
    case 'glass': return <g><path d="M-26,-40 L26,-40 L20,40 L-20,40Z" fill={C.paper} opacity={0.35} /><path d="M-23,-6 L23,-6 L20,40 L-20,40Z" fill={C.cobalt} opacity={0.8} /><path d="M-26,-40 L26,-40 L20,40 L-20,40Z" fill="none" stroke={C.paper} strokeWidth={4} /></g>;
    case 'lamp': return <g><path d="M-30,-10 L30,-10 L18,-46 L-18,-46Z" fill={C.lemon} /><line x1={0} y1={-10} x2={0} y2={40} stroke={C.paper} strokeWidth={6} /><rect x={-24} y={36} width={48} height={10} rx={5} fill={C.paper} />{[0, 1, 2].map((i) => <circle key={i} r={60 + i * 26} cy={-10} fill={C.lemon} opacity={0.08} />)}</g>;
    case 'leopard': return beast('#F2B53C', '#FCE3A6', t, { spots: '#4A2E14', long: 1 });
    case 'lion': return beast('#E9A63E', '#F8DDA0', t, { mane: '#B5541C', long: 1 });
    case 'tiger': return <g><ellipse cx={0} cy={0} rx={44} ry={28} fill={C.tangerine} />{[-24, -8, 8, 24].map((x) => <path key={x} d={`M${x},-26 L${x + 4},-4`} stroke={C.ink} strokeWidth={5} />)}</g>;
    case 'human': return <g><path d="M-26,44 Q-28,0 0,0 Q28,0 26,44Z" fill={C.tangerine} /><circle cx={0} cy={-22} r={20} fill="#C98B5E" /><path d="M-20,-22 Q-20,-46 2,-44 Q22,-42 20,-24 Q8,-26 2,-34 Q-6,-24 -20,-22Z" fill={C.ink} /></g>;
    case 'smell': return <g>{[-14, 0, 14].map((x, i) => <path key={i} d={`M${x},30 Q${x - 10 + 4 * Math.sin(t * 3 + i)},10 ${x},-6 T${x},-40`} stroke={C.paper} strokeWidth={4} fill="none" opacity={0.75} />)}</g>;
    case 'virus': return <g transform={`rotate(${-20 + 8 * Math.sin(t * 0.8)})`}><rect x={-46} y={-16} width={92} height={32} rx={16} fill={C.lemon} /><rect x={-34} y={-7} width={68} height={14} rx={7} fill={mix(C.lemon, C.tangerine, 0.5)} />{[-24, 0, 24].map((x) => <line key={x} x1={x} y1={-16} x2={x} y2={16} stroke={mix(C.lemon, C.deep, 0.35)} strokeWidth={3} />)}</g>;
    case 'crescent': return <path d="M-6,-34 A34,34 0 1,0 30,14 A26,26 0 1,1 -6,-34Z" fill={C.flamingo} />;
    case 'cell': return <g><circle r={36} fill={C.aqua} opacity={0.4} /><circle r={36} fill="none" stroke={C.aqua} strokeWidth={4} /><circle cx={8} cy={-6} r={12} fill={C.aqua} /></g>;
    case 'exit': return <g><rect x={-60} y={-26} width={120} height={52} rx={8} fill={mix(C.aqua, C.deep, 0.3)} /><text x={0} y={12} textAnchor="middle" fontFamily={F} fontWeight={600} fontSize={32} fill={C.paper}>EXIT</text></g>;
    case 'insect': return <g fill={LIMB}><ellipse rx={30} ry={14} /><circle cx={-32} r={10} /><path d="M-38,-6 L-50,-24 M-34,-8 L-40,-28" stroke={LIMB} strokeWidth={4} /></g>;
    case 'chimp': return <g><circle r={30} fill={mix(C.tangerine, C.deep, 0.55)} /><circle cx={-30} r={10} fill={mix(C.tangerine, C.deep, 0.55)} /><circle cx={30} r={10} fill={mix(C.tangerine, C.deep, 0.55)} /><ellipse cy={10} rx={18} ry={14} fill={mix(C.tangerine, C.paper, 0.5)} /></g>;
    case 'wolf': return beast('#7E8A9E', '#D5DCE6', t, { bushy: 1, snout: 1 });
    case 'gene': return <g>{Array.from({ length: 5 }, (_, i) => <rect key={i} x={-6} y={-40 + i * 16} width={12} height={12} rx={3} fill={[C.flamingo, C.aqua, C.lemon, C.grape, C.cobalt][i]} />)}</g>;
    case 'tree': return <g><rect x={-8} y={0} width={16} height={50} fill={mix(C.tangerine, C.deep, 0.5)} /><circle cy={-10} r={36} fill={mix(C.aqua, C.deep, 0.35)} /></g>;
    case 'leaf': return <g><path d="M-44,0 Q0,-36 44,0 Q0,36 -44,0Z" fill={mix(C.aqua, C.deep, 0.3)} /><line x1={-40} y1={0} x2={40} y2={0} stroke={C.paper} strokeWidth={3} opacity={0.5} /></g>;
    case 'roach': return <g><ellipse rx={36} ry={22} fill={mix(C.tangerine, C.deep, 0.45)} /><path d="M-30,-10 Q-50,-40 -70,-34 M-30,-6 Q-56,-20 -74,-8" stroke={LIMB} strokeWidth={3} fill="none" /></g>;
    case 'caterpillar': return <g>{[0, 1, 2, 3].map((i) => <circle key={i} cx={-30 + i * 20} cy={2 * Math.sin(t * 4 + i)} r={13} fill={i % 2 ? C.lemon : C.cobalt} />)}</g>;
    case 'cricket': return <g fill={LIMB}><ellipse rx={30} ry={14} fill={C.cobalt} /><path d="M-24,-8 Q-40,-40 -54,-44 M-20,-10 Q-30,-44 -40,-52" stroke={LIMB} strokeWidth={3} fill="none" /><path d="M10,6 L30,-20 L40,16" stroke={LIMB} strokeWidth={5} fill="none" /></g>;
    case 'hyena': return beast('#B08A54', '#E2C99A', t, { spots: '#5A4020', snout: 1 });
    default: return <circle r={30} fill={C.paper} />;
  }
};
registerElement('x008_icon', (el, p, t, lt) => {
  const s = kf(el.s, p, 120) / 120; const g = el.pop === false ? 1 : 0.7 + 0.3 * grow(lt, 0.5, 0, el);
  return S(<g transform={`scale(${s * g})`}>{icon(el.k ?? 'apple', t)}{el.label && lbl(el.label, 0, 92, el.lsize ?? 30, col(el.lcolor ?? 'paper'))}</g>);
});

// ------------------------------------------------------------------ life-cycle loop
/** items: icon kinds around a circle (clockwise from the top); k: how many are shown (fractional grows in);
 *  run: 0..1 travelling dot around the full loop; labels: optional names. */
registerElement('x008_loop', (el, p, t) => {
  const items: string[] = el.items ?? ['bird', 'snail', 'fish']; const n = items.length; const R = el.r ?? 230;
  const k = kf(el.k, p, n); const run = kf(el.run, p, 0); const labels: string[] = el.labels ?? [];
  const pos = (i: number) => { const a = -Math.PI / 2 + (i / n) * Math.PI * 2; return [Math.cos(a) * R, Math.sin(a) * R]; };
  return S(<g>
    {items.map((_, i) => {
      const a0 = -Math.PI / 2 + (i / n) * Math.PI * 2 + 0.38, a1 = -Math.PI / 2 + ((i + 1) / n) * Math.PI * 2 - 0.38;
      const qq = i < n - 1 ? c01(k - i - 1) : c01(k - n);
      if (qq <= 0) return null;
      const am = a0 + (a1 - a0) * qq;
      const d = `M${Math.cos(a0) * R},${Math.sin(a0) * R} A${R},${R} 0 0,1 ${Math.cos(am) * R},${Math.sin(am) * R}`;
      return <g key={'a' + i}><path d={d} fill="none" stroke={C.paper} strokeWidth={6} strokeLinecap="round" opacity={0.6} />
        {qq > 0.95 && <path d={`M0,-12 L16,0 L0,12Z`} fill={C.paper} opacity={0.8} transform={`translate(${Math.cos(a1) * R},${Math.sin(a1) * R}) rotate(${(a1 * 180) / Math.PI + 90})`} />}</g>;
    })}
    {items.map((it, i) => {
      const q = ez(c01(k - i)); if (q <= 0) return null; const [x, y] = pos(i);
      return <g key={i} transform={`translate(${x},${y}) scale(${0.6 + 0.4 * q})`} opacity={q}>
        <circle r={74} fill={C.grid} stroke={C.paper} strokeOpacity={0.35} strokeWidth={3} />
        <g transform="scale(0.9)">{icon(it, t)}</g>
        {labels[i] && lbl(labels[i], 0, 112, 30)}
      </g>;
    })}
    {run > 0 && run < 1 && (() => { const a = -Math.PI / 2 + run * Math.PI * 2; return <circle cx={Math.cos(a) * R} cy={Math.sin(a) * R} r={14} fill={C.lemon} />; })()}
  </g>);
});

// ------------------------------------------------------------------ dot grids, crowds
/** n dots in cols; gone: how many fade out (one by one, in a shuffled order); mark: how many turn markColor;
 *  kind: dot | fish | people; badge: how many people get a Toxoplasma crescent badge (row by row). */
registerElement('x008_dots', (el, p, t, lt) => {
  const n = el.n ?? 100, cols = el.cols ?? 10, gap = el.gap ?? 44, r = el.r ?? 14; const gone = kf(el.gone, p, 0); const mark = kf(el.mark, p, 0);
  const badge = kf(el.badge, p, 0); const kind = el.kind ?? 'dot'; const rows = Math.ceil(n / cols); const g = grow(lt, 0.8, 0, el);
  const order = Array.from({ length: n }, (_, i) => i).sort((a, b) => rnd(a, 11) - rnd(b, 11));
  const rank: number[] = []; order.forEach((d, i) => { rank[d] = i; });
  const palette = [C.flamingo, C.tangerine, C.grape, C.aqua, C.lemon, C.cobalt];
  return S(<g>{Array.from({ length: n }, (_, i) => {
    const cx = (i % cols - (cols - 1) / 2) * gap, cy = (Math.floor(i / cols) - (rows - 1) / 2) * gap;
    const appear = c01(g * 1.6 - (i / n) * 0.6);
    const fade = 1 - c01(gone - rank[i]); const m = c01(mark - rank[i]);
    const o = appear * (0.15 + 0.85 * fade);
    const fill = mix(col(el.color ?? 'paper'), col(el.markColor ?? 'lemon'), m);
    let body: React.ReactNode;
    if (kind === 'fish') body = <g><ellipse rx={r * 1.2} ry={r * 0.7} fill={fill} /><path d={`M${r},0 L${r * 1.8},${-r * 0.6} L${r * 1.8},${r * 0.6}Z`} fill={fill} /></g>;
    else if (kind === 'people') {
      const c = palette[Math.floor(rnd(i, 4) * 6)]; const sh = Math.floor(rnd(i, 13) * 4); const bob = 2 * Math.sin(t * 2 + i);
      body = <g transform={`translate(0,${bob})`}>
        {sh === 0 && <circle r={r} fill={c} />}{sh === 1 && <rect x={-r * 0.9} y={-r * 0.9} width={r * 1.8} height={r * 1.8} rx={4} fill={c} />}
        {sh === 2 && <path d={`M0,${-r * 1.1} L${r},${r * 0.8} L${-r},${r * 0.8}Z`} fill={c} />}{sh === 3 && <rect x={-r * 0.6} y={-r * 1.1} width={r * 1.2} height={r * 2.2} rx={6} fill={c} />}
        {c01(badge - i) > 0 && <path d="M-3,-11 A11,11 0 1,0 10,5 A8,8 0 1,1 -3,-11Z" fill={C.flamingo} stroke={C.paper} strokeWidth={2} transform={`translate(${r * 0.7},${-r * 0.9}) scale(${c01(badge - i)})`} />}
      </g>;
    } else body = <circle r={r} fill={fill} />;
    return <g key={i} transform={`translate(${cx},${cy})`} opacity={o}>{body}</g>;
  })}</g>);
});

// ------------------------------------------------------------------ simple charts
/** Bars: vals, labels, colors, f (grow 0..1), max, h (pixel height of max), bw. Value printed above. */
registerElement('x008_bars', (el, p) => {
  const vals: number[] = el.vals ?? [1, 2]; const labels: string[] = el.labels ?? []; const colors: string[] = el.colors ?? ['paper', 'lemon'];
  const f = kf(el.f, p, 1); const mx = el.max ?? Math.max(...vals); const H = el.h ?? 300; const bw = el.bw ?? 130; const gap = el.gap ?? 90;
  const W = vals.length * bw + (vals.length - 1) * gap;
  return S(<g>
    <line x1={-W / 2 - 30} y1={0} x2={W / 2 + 30} y2={0} stroke={C.paper} strokeWidth={4} opacity={0.6} />
    {vals.map((v, i) => {
      const q = ez(c01(f * 1.3 - i * 0.3)); const h = (v / mx) * H * q; const x = -W / 2 + i * (bw + gap);
      return <g key={i}>
        <rect x={x} y={-h} width={bw} height={h} rx={10} fill={col(colors[i] ?? 'paper')} />
        {q > 0.05 && lbl((el.fmt ? el.fmt[i] : (Math.round(v * q * 10) / 10).toString()), x + bw / 2, -h - 18, 44, C.paper, q)}
        {labels[i] && lbl(labels[i], x + bw / 2, 48, 32, C.paper)}
      </g>;
    })}
  </g>);
});
/** Line chart for the wasp study: pts [[x 0..1, y 0..1, label?]], f draw 0..1, w, h, ylabel, xlabels. */
registerElement('x008_line', (el, p) => {
  const w = el.w ?? 820, h = el.h ?? 380; const f = kf(el.f, p, 1); const pts: any[] = el.pts ?? [];
  const P = pts.map(([x, y]: number[]) => [-w / 2 + x * w, h / 2 - y * h] as [number, number]);
  const total = P.reduce((a, q, i) => (i ? a + Math.hypot(q[0] - P[i - 1][0], q[1] - P[i - 1][1]) : 0), 0);
  return S(<g>
    <line x1={-w / 2} y1={h / 2} x2={w / 2 + 20} y2={h / 2} stroke={C.paper} strokeWidth={4} opacity={0.6} />
    <line x1={-w / 2} y1={h / 2} x2={-w / 2} y2={-h / 2 - 20} stroke={C.paper} strokeWidth={4} opacity={0.6} />
    {el.ylabel && <text x={-w / 2 - 20} y={-h / 2 - 40} textAnchor="start" fontFamily="Inter" fontWeight={600} fontSize={36} fill={C.paper} opacity={0.8}>{el.ylabel}</text>}
    <path d={pathOf(P)} fill="none" stroke={C.lemon} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={`${total} ${total}`} strokeDashoffset={total * (1 - f)} />
    {pts.map((q: any[], i: number) => {
      const seg = P.slice(0, i + 1).reduce((a, r, j) => (j ? a + Math.hypot(r[0] - P[j - 1][0], r[1] - P[j - 1][1]) : 0), 0);
      const on = c01((f * total - seg) / 40 + 1); if (on <= 0) return null;
      return <g key={i} opacity={on}><circle cx={P[i][0]} cy={P[i][1]} r={11} fill={C.lemon} />
        {q[2] && lbl(q[2], P[i][0], P[i][1] - 28, 46, C.paper)}{q[3] && lbl(q[3], P[i][0], h / 2 + 50, 36, C.paper, 0.85)}</g>;
    })}
  </g>);
});

// ------------------------------------------------------------------ places, dials, weather
/** Location pin dropping onto a patch of land, with a place name. */
registerElement('x008_pin', (el, p, t, lt) => {
  const d = el.carried ? 1 : ez((lt - 0.2) / 0.7); const g = grow(lt, 0.6, 0, el); const w = el.w ?? 420;
  return S(<g opacity={g}>
    <path d={`M${-w / 2},20 Q${-w / 4},-40 0,-24 Q${w / 4},-50 ${w / 2},10 Q${w / 3},60 0,50 Q${-w / 3},70 ${-w / 2},20Z`} fill={mix(C.aqua, C.navy, 0.55)} />
    <ellipse cx={0} cy={8} rx={30 * d} ry={9 * d} fill={C.deep} opacity={0.6} />
    <g transform={`translate(0,${-140 * (1 - d)})`} opacity={c01(d * 3)}>
      <path d="M0,0 C-30,-40 -38,-56 -38,-76 A38,38 0 1,1 38,-76 C38,-56 30,-40 0,0Z" fill={C.red} />
      <circle cx={0} cy={-76} r={14} fill={C.paper} />
    </g>
    {el.label && lbl(el.label, 0, 110, el.size ?? 46, C.paper, el.carried ? 1 : c01((lt - 0.5) / 0.5))}
  </g>);
});
/** Dial: mode day (sun/moon halves, hand angle a degrees) or go (gauge, v 0..1). */
registerElement('x008_dial', (el, p, t) => {
  const r = el.r ?? 150;
  if (el.mode === 'go') {
    const v = kf(el.v, p, 1); const a = Math.PI + v * Math.PI;
    return S(<g>
      <path d={`M${-r},0 A${r},${r} 0 0,1 ${r},0`} fill="none" stroke={C.grid} strokeWidth={30} />
      <path d={`M${-r},0 A${r},${r} 0 0,1 ${r * Math.cos(a)},${r * Math.sin(a)}`} fill="none" stroke={C.aqua} strokeWidth={30} />
      <line x1={0} y1={0} x2={(r - 30) * Math.cos(a)} y2={(r - 30) * Math.sin(a)} stroke={C.paper} strokeWidth={10} strokeLinecap="round" />
      <circle r={16} fill={C.paper} />{lbl(el.label ?? 'Go', 0, 70, 44)}
    </g>);
  }
  const a = kf(el.a, p, 0);
  return S(<g>
    <circle r={r} fill={C.grid} stroke={C.paper} strokeWidth={6} strokeOpacity={0.5} />
    <path d={`M${-r + 10},0 A${r - 10},${r - 10} 0 0,1 ${r - 10},0Z`} fill={mix(C.lemon, C.navy, 0.55)} />
    <path d={`M${-r + 10},0 A${r - 10},${r - 10} 0 0,0 ${r - 10},0Z`} fill={mix(C.grape, C.navy, 0.55)} />
    <circle cx={0} cy={-r * 0.55} r={20} fill={C.lemon} /><path d={`M-8,${r * 0.42} A20,20 0 1,0 14,${r * 0.62} A15,15 0 1,1 -8,${r * 0.42}Z`} fill={C.paper} />
    <line x1={0} y1={0} x2={(r - 26) * Math.sin(a * Math.PI / 180)} y2={-(r - 26) * Math.cos(a * Math.PI / 180)} stroke={C.paper} strokeWidth={9} strokeLinecap="round" />
    <circle r={12} fill={C.paper} />
  </g>);
});
registerElement('x008_thermo', (el, p) => {
  const v = kf(el.v, p, 0.5); const H = el.h ?? 220; const c = mix(C.cobalt, C.tangerine, v);
  return S(<g>
    <rect x={-20} y={-H} width={40} height={H} rx={20} fill={C.grid} stroke={C.paper} strokeWidth={4} strokeOpacity={0.6} />
    <rect x={-10} y={-H * (0.15 + 0.75 * v)} width={20} height={H * (0.15 + 0.75 * v)} rx={10} fill={c} />
    <circle cy={14} r={32} fill={c} stroke={C.paper} strokeWidth={4} strokeOpacity={0.6} />
  </g>);
});
/** Sun on an arc (k 0 = rising on the left, 0.5 = top, 1 = setting). */
registerElement('x008_sun', (el, p, t) => {
  const k = kf(el.k, p, 0.5); const R = el.R ?? 520; const a = Math.PI + k * Math.PI;
  const x = R * Math.cos(a), y = R * 0.55 * Math.sin(a); const show = el.arc !== false;
  return S(<g>
    {show && <path d={`M${-R},0 A${R},${R * 0.55} 0 0,1 ${R},0`} fill="none" stroke={C.paper} strokeWidth={3} strokeDasharray="10 14" opacity={0.35} />}
    <g transform={`translate(${x},${y})`}>
      {Array.from({ length: 10 }, (_, i) => <line key={i} x1={0} y1={-62} x2={0} y2={-82} stroke={C.lemon} strokeWidth={8} strokeLinecap="round" transform={`rotate(${i * 36 + t * 12})`} />)}
      <circle r={52} fill={C.lemon} />
    </g>
  </g>);
});

// ------------------------------------------------------------------ settings and scenery
registerElement('x008_tree', (el, p, t, lt) => {
  const H = kf(el.h, p, 700); const g = grow(lt, 1.0, 0, el); const hh = H * g;
  return S(<g>
    <path d={`M-30,0 L-16,${-hh} L16,${-hh} L30,0Z`} fill={mix(C.tangerine, C.deep, 0.55)} />
    {[[-150, -0.62, 70], [140, -0.72, 64], [-90, -0.86, 90], [80, -0.95, 100], [0, -1.05, 110]].map(([x, y, r], i) => (
      <circle key={i} cx={x * g} cy={hh * y} r={r * g} fill={mix(C.aqua, C.deep, 0.25 + (i % 2) * 0.12)} />
    ))}
    {[-1, 1].map((s) => <path key={s} d={`M0,${-hh * 0.55} L${s * 120 * g},${-hh * 0.66}`} stroke={mix(C.tangerine, C.deep, 0.55)} strokeWidth={14} strokeLinecap="round" />)}
  </g>);
});
/** A leaf seen from the side with its main vein (stone: 0..1 turns it into a fossil; bites: marks along the vein). */
registerElement('x008_leaf', (el, p, t) => {
  const w = el.w ?? 520; const stone = kf(el.stone, p, 0); const bites = kf(el.bites, p, 0);
  const c = mix(mix(C.aqua, C.deep, 0.25), mix(C.paper, C.ink, 0.55), stone);
  const sw = (el.still ? 0 : 3) * Math.sin(t * 0.8);
  return S(<g transform={`rotate(${sw})`}>
    {stone > 0 && <rect x={-w * 0.62} y={-w * 0.32} width={w * 1.24} height={w * 0.64} rx={40} fill={mix(C.paper, C.ink, 0.7)} opacity={stone} />}
    <path d={`M${-w / 2},0 Q0,${-w * 0.36} ${w / 2},0 Q0,${w * 0.36} ${-w / 2},0Z`} fill={c} />
    <path d={`M${-w / 2 - 60},0 L${w / 2},0`} stroke={mix(c, C.paper, 0.4)} strokeWidth={8} />
    {[-0.3, -0.1, 0.1, 0.3].map((k) => <path key={k} d={`M${k * w},0 L${k * w + w * 0.12},${-w * 0.14} M${k * w},0 L${k * w + w * 0.12},${w * 0.14}`} stroke={mix(c, C.paper, 0.3)} strokeWidth={4} />)}
    {bites > 0 && [-0.05, 0.02, 0.09].map((k, i) => <g key={i} opacity={c01(bites * 3 - i)}><circle cx={k * w} cy={6} r={6} fill={C.deep} /><circle cx={k * w + 14} cy={6} r={6} fill={C.deep} /></g>)}
  </g>);
});
/** Plant stem for the zombie ant: a stem from the ground up to a leaf. */
registerElement('x008_stem', (el, p, t, lt) => {
  const H = el.h ?? 420; const g = grow(lt, 0.9, 0, el);
  return S(<path d={`M0,0 Q-20,${-H * 0.5 * g} 0,${-H * g}`} stroke={mix(C.aqua, C.deep, 0.4)} strokeWidth={14} fill="none" strokeLinecap="round" />);
});
registerElement('x008_jungle', (el, p, t) => {
  const layers = [[0.75, 0.15, 380], [0.6, 0.3, 300]];
  return S(<g>{layers.map(([d, o, size], L) => <g key={L} transform={`translate(${Math.sin(t * 0.05 * (L + 1)) * 30},0)`}>
    {Array.from({ length: 8 }, (_, i) => {
      const x = -1000 + i * 290 + L * 140; const y = 560 - L * 80; const rot = -30 + rnd(i, L + 2) * 60;
      return <path key={i} d={`M0,0 Q${size * 0.3},${-size * 0.5} 0,${-size} Q${-size * 0.3},${-size * 0.5} 0,0Z`} fill={mix(C.aqua, C.navy, d)} opacity={0.9} transform={`translate(${x},${y}) rotate(${rot + 3 * Math.sin(t * 0.6 + i)})`} />;
    })}
  </g>)}</g>);
});
/** Slices stacking into a 3D ant (k 0..1). */
registerElement('x008_slices', (el, p) => {
  const k = kf(el.k, p, 1); const n = 9;
  return S(<g>{Array.from({ length: n }, (_, i) => {
    const q = ez(c01(k * 1.6 - i / n)); const y = (i - n / 2) * 18 * q + (1 - q) * (i - n / 2) * 60; const x = (1 - q) * (i % 2 ? 240 : -240);
    const w = 260 * Math.sin(((i + 0.5) / n) * Math.PI) + 60;
    return <rect key={i} x={x - w / 2} y={y - 6} width={w} height={12} rx={6} fill={mix(C.aqua, C.paper, i / n * 0.5)} opacity={0.35 + 0.6 * q} />;
  })}</g>);
});
/** Ground mound with a burrow entrance; k: a pebble rolls over the entrance. */
registerElement('x008_burrow', (el, p) => {
  const k = kf(el.k, p, 0);
  return S(<g>
    <path d="M-280,0 Q-160,-150 0,-150 Q160,-150 280,0Z" fill={mix(C.tangerine, C.deep, 0.6)} />
    <path d="M-80,0 Q-80,-100 0,-100 Q80,-100 80,0Z" fill={C.deep} />
    <g transform={`translate(${200 - 200 * k},${-46}) rotate(${-k * 360})`}><circle r={52} fill={mix(C.paper, C.ink, 0.5)} /><circle cx={-14} cy={-16} r={12} fill={mix(C.paper, C.ink, 0.35)} /></g>
  </g>);
});
/** Glass jar with a twig; bug sits at pos (0 bottom .. 1 top); label underneath. */
registerElement('x008_jar', (el, p, t) => {
  const pos = kf(el.pos, p, 0); const H = 300, W = 190;
  const y = -20 - pos * (H - 70);
  return S(<g>
    <rect x={-W / 2} y={-H} width={W} height={H} rx={30} fill={C.paper} opacity={0.08} />
    <rect x={-W / 2} y={-H} width={W} height={H} rx={30} fill="none" stroke={C.paper} strokeWidth={5} opacity={0.7} />
    <rect x={-W / 2 + 10} y={-H - 22} width={W - 20} height={26} rx={8} fill={C.tangerine} />
    <line x1={-20} y1={-6} x2={30} y2={-H + 30} stroke={mix(C.tangerine, C.deep, 0.4)} strokeWidth={8} strokeLinecap="round" />
    <g transform={`translate(${4 + pos * 10},${y})`}>{[0, 1, 2, 3].map((i) => <circle key={i} cx={-24 + i * 16} cy={(el.still ? 0 : 2 * Math.sin(t * 4 + i))} r={11} fill={i % 2 ? C.lemon : C.cobalt} />)}</g>
    {el.label && lbl(el.label, 0, 50, 32)}
  </g>);
});
/** A row of gene bars; hi: highlighted index; out: 0..1 the gene lifts out of the row; glow: 0..1. */
registerElement('x008_genes', (el, p, t) => {
  const n = el.n ?? 9; const hi = el.hi ?? 4; const out = kf(el.out, p, 0); const glow = kf(el.glow, p, 0);
  const cs = [C.flamingo, C.aqua, C.grape, C.cobalt, C.tangerine];
  return S(<g>{Array.from({ length: n }, (_, i) => {
    const me = i === hi; const y = me ? -160 * out : 0; const x = (i - (n - 1) / 2) * 56;
    return <g key={i} transform={`translate(${x},${y})`}>
      {me && glow > 0 && <rect x={-30} y={-86} width={60} height={172} rx={20} fill={C.lemon} opacity={0.35 * glow} />}
      <rect x={-18} y={-74} width={36} height={148} rx={14} fill={me ? mix(cs[i % 5], C.lemon, glow) : cs[i % 5]} opacity={me ? 1 : 0.55} />
      {[-40, 0, 40].map((yy) => <rect key={yy} x={-18} y={yy - 4} width={36} height={8} fill={C.navy} opacity={0.35} />)}
    </g>;
  })}</g>);
});
registerElement('x008_switch', (el, p) => {
  const on = kf(el.on, p, 1);
  return S(<g>
    <rect x={-80} y={-36} width={160} height={72} rx={36} fill={mix(C.grid, C.aqua, on)} stroke={C.paper} strokeWidth={4} strokeOpacity={0.5} />
    <circle cx={-44 + 88 * on} cy={0} r={28} fill={C.paper} />
    {lbl(el.label ?? '', 0, 84, 34)}{lbl(on > 0.5 ? 'ON' : 'OFF', 0, -52, 30, on > 0.5 ? C.aqua : C.red)}
  </g>);
});
/** Fence with smell clouds: smells [{k, x, label}] (k: leopard, lion, tiger, human). */
registerElement('x008_fence', (el, p, t, lt) => {
  const w = el.w ?? 1300; const g = grow(lt, 0.7, 0, el);
  const sm: any[] = el.smells ?? [];
  return S(<g opacity={g}>
    {Array.from({ length: 14 }, (_, i) => <rect key={i} x={-w / 2 + i * (w / 13) - 8} y={-150} width={16} height={150} rx={6} fill={mix(C.tangerine, C.deep, 0.5)} />)}
    <rect x={-w / 2} y={-120} width={w} height={12} fill={mix(C.tangerine, C.deep, 0.4)} /><rect x={-w / 2} y={-60} width={w} height={12} fill={mix(C.tangerine, C.deep, 0.4)} />
    {sm.map((s, i) => { const q = c01(kf(el.k, p, 9) - i); return q > 0 ? <g key={i} transform={`translate(${s.x},-200)`} opacity={q}>
      <g transform="translate(0,-60)">{icon('smell', t + i)}</g><g transform="translate(0,20) scale(0.8)">{icon(s.k, t)}</g>
      {s.mark && <g transform="translate(0,-130)">{lbl(s.mark, 0, 0, 40, s.mark === '?' ? C.paper : C.lemon)}</g>}
    </g> : null; })}
  </g>);
});
/** Two overlapping home ranges (wolf pack, cougar). k: 0..1 overlap; pulse on the shared part. */
registerElement('x008_ranges', (el, p, t) => {
  const k = kf(el.k, p, 1); const R = 230; const d = 420 - 180 * k; const pulse = 0.25 + 0.15 * Math.sin(t * 3) * k;
  return S(<g>
    <circle cx={-d / 2} r={R} fill={C.cobalt} opacity={0.25} /><circle cx={-d / 2} r={R} fill="none" stroke={C.cobalt} strokeWidth={5} />
    <circle cx={d / 2} r={R} fill={C.tangerine} opacity={0.2} /><circle cx={d / 2} r={R} fill="none" stroke={C.tangerine} strokeWidth={5} />
    <clipPath id={`x008rg${Math.round(el.x ?? 0)}`}><circle cx={-d / 2} r={R} /></clipPath>
    <circle cx={d / 2} r={R} fill={C.lemon} opacity={pulse} clipPath={`url(#x008rg${Math.round(el.x ?? 0)})`} />
    {lbl(el.a ?? 'Wolves', -d / 2 - 80, -R - 24, 40, lighten('cobalt', 0.45))}{lbl(el.b ?? 'Cougars', d / 2 + 80, -R - 24, 40, lighten('tangerine', 0.2))}
  </g>);
});
registerElement('x008_spot', (el, p, t, lt) => {
  const g = grow(lt, 0.8, 0, el); const w = el.w ?? 300;
  return S(<g opacity={g * 0.9}>
    <path d={`M${-60},-1100 L60,-1100 L${w / 2},0 L${-w / 2},0Z`} fill={C.lemon} opacity={0.1} />
    <ellipse rx={w / 2} ry={36} fill={C.lemon} opacity={0.2} />
  </g>);
});
/** A rope hanging from the top, height h. */
registerElement('x008_rope', (el, p, t) => {
  const h = kf(el.h, p, 600);
  return S(<g>
    <path d={`M0,0 Q${10 * Math.sin(t)},${-h / 2} 0,${-h}`} stroke={mix(C.tangerine, C.paper, 0.4)} strokeWidth={14} fill="none" strokeLinecap="round" />
    {Array.from({ length: Math.floor(h / 40) }, (_, i) => <line key={i} x1={-7} y1={-i * 40 - 10} x2={7} y2={-i * 40 - 26} stroke={mix(C.tangerine, C.deep, 0.3)} strokeWidth={3} />)}
  </g>);
});
/** The jewel wasp: no face. flip mirrors it; s scale; flap speed. */
registerElement('x008_wasp', (el, p, t) => {
  const f = Math.sin(t * 30) * 0.5 + 0.5; const sc = el.s ?? 1; const fx = kf(el.fx, p, el.flip ? -1 : 1);
  return S(<g transform={`scale(${fx * sc},${sc})`}>
    <ellipse cx={-6} cy={-34} rx={46} ry={16 + 10 * f} fill={C.paper} opacity={0.45} transform="rotate(-24 -6 -34)" />
    <ellipse cx={22} cy={-30} rx={40} ry={14 + 8 * f} fill={C.paper} opacity={0.35} transform="rotate(-8 22 -30)" />
    <path d="M10,0 Q70,-34 110,4 Q70,38 10,0Z" fill={C.aqua} />
    {[44, 70].map((x) => <path key={x} d={`M${x},-16 Q${x + 6},0 ${x},18`} stroke={mix(C.aqua, C.deep, 0.5)} strokeWidth={7} fill="none" />)}
    <line x1={110} y1={4} x2={132} y2={10} stroke={C.ink} strokeWidth={4} strokeLinecap="round" />
    <ellipse cx={-12} cy={0} rx={28} ry={18} fill={mix(C.aqua, C.cobalt, 0.4)} />
    <circle cx={-48} cy={-6} r={18} fill={mix(C.aqua, C.cobalt, 0.5)} />
    <path d="M-58,-20 Q-70,-50 -88,-56 M-52,-22 Q-58,-52 -72,-64" stroke={LIMB} strokeWidth={4} fill="none" />
    {[-20, -6, 8].map((x, i) => <path key={i} d={`M${x},14 L${x - 8},${36 + 3 * Math.sin(t * 8 + i)}`} stroke={LIMB} strokeWidth={4} />)}
  </g>);
});
/** Numbered target marker that pulses (pulse 0..1). */
registerElement('x008_target', (el, p, t) => {
  const q = kf(el.pulse, p, 1);
  return S(<g>
    <circle r={36 + 14 * Math.sin(t * 6) * q} fill="none" stroke={C.red} strokeWidth={6} opacity={0.4 + 0.6 * q} />
    <circle r={24} fill={C.red} />{lbl(String(el.n ?? 1), 0, 12, 32, C.paper)}
  </g>);
});
/** Lab arena seen from above: crickets walk to a lamp on the right. mode light | wander; k: 0..1 progress; blind: one stays put. */
registerElement('x008_arena', (el, p, t, lt) => {
  const w = el.w ?? 560, h = el.h ?? 360; const k = kf(el.k, p, 1); const lamp = kf(el.lamp, p, 1);
  const mode = el.mode ?? 'light';
  const bugs = [0, 1, 2].map((i) => {
    const sx = -w / 2 + 70 + rnd(i, 3) * 80, sy = -h / 2 + 70 + i * (h - 140) / 2;
    if (mode === 'light' && !el.blind) { const q = ez(c01(k * 1.2 - i * 0.1)); return [sx + (w / 2 - 120 - sx) * q, sy * (1 - 0.7 * q)]; }
    const wx = sx + 60 * Math.sin(t * 0.7 + i * 2) + 40, wy = sy + 30 * Math.cos(t * 0.9 + i);
    return [wx, wy];
  });
  return S(<g>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={26} fill="#2C5590" stroke="#E8F2F8" strokeWidth={12} />
    <g transform={`translate(${w / 2 - 60},0)`} opacity={0.4 + 0.6 * lamp}>{[0, 1, 2].map((i) => <circle key={i} r={50 + i * 30} fill={C.lemon} opacity={0.1 * lamp} />)}<circle r={26} fill={C.lemon} /></g>
    {bugs.map(([x, y], i) => <g key={i} transform={`translate(${x},${y}) rotate(${mode === 'light' && !el.blind ? 0 : 40 * Math.sin(t + i)}) scale(1.6)`}>
      <ellipse rx={24} ry={13} fill="#7FB2FF" /><path d="M18,-6 Q34,-20 44,-22 M18,4 Q34,12 44,10" stroke={LIMB} strokeWidth={3} fill="none" />
      {el.blind && i === 1 && <rect x={6} y={-8} width={18} height={16} rx={4} fill={C.grape} />}
    </g>)}
    {el.label && lbl(el.label, 0, h / 2 + 52, 34)}
  </g>);
});
/** A simple timeline: marks [{x 0..1, label}], k reveals left to right. */
registerElement('x008_tl', (el, p) => {
  const w = el.w ?? 900; const k = kf(el.k, p, 1); const marks: any[] = el.marks ?? [];
  return S(<g>
    <line x1={-w / 2} y1={0} x2={-w / 2 + w * ez(k)} y2={0} stroke={C.paper} strokeWidth={6} strokeLinecap="round" opacity={0.7} />
    {marks.map((m, i) => { const q = c01((k - m.x) * 8 + 1); return q > 0 ? <g key={i} opacity={q} transform={`translate(${-w / 2 + m.x * w},0)`}>
      <circle r={12} fill={col(m.color ?? 'lemon')} />{lbl(m.label, 0, i % 2 && el.alt ? 60 : -30, el.size ?? 34)}</g> : null; })}
  </g>);
});

/** Spores raining down from a point (no faces): w spread, h fall height, n, k 0..1 strength. */
registerElement('x008_spores', (el, p, t) => {
  const k = kf(el.k, p, 1); const n = el.n ?? 26; const w = el.w ?? 260; const h = el.h ?? 420;
  if (k <= 0) return null;
  return S(<g>{Array.from({ length: n }, (_, i) => {
    const q = (t * (0.18 + 0.1 * rnd(i, 2)) + rnd(i, 5)) % 1;
    const x = (rnd(i, 1) - 0.5) * w * (0.3 + q) + 10 * Math.sin(t * 1.4 + i);
    return <circle key={i} cx={x} cy={q * h} r={4 + 3 * rnd(i, 7)} fill={C.paper} opacity={k * 0.8 * (1 - q)} />;
  })}</g>);
});

// ================================================================== props for draft 5
const N8 = (v: any, p: number, d: number) => kf(v, p, d) as number;
const Brain8 = (s: number, glow = 0) => <g transform={`scale(${s})`}>
  {glow > 0 && <ellipse rx={74} ry={58} fill={C.lemon} opacity={0.35 * glow} />}
  <path d="M-44,10 Q-52,-30 -14,-34 Q0,-48 18,-34 Q52,-32 46,6 Q50,30 20,30 Q0,40 -20,30 Q-50,32 -44,10Z" fill="#F7A8C8" /><path d="M-30,-6 Q-14,-18 0,-4 Q14,8 30,-8 M-26,14 Q-8,4 8,16 M-4,-30 Q4,-20 0,-8" stroke="#D9628F" strokeWidth={4} fill="none" strokeLinecap="round" />
</g>;
/** A brain (no face). s size in px, glow 0..1. */
registerElement('x008_brain', (el, p, t) => S(<g transform={`rotate(${2 * Math.sin(t)})`}>{Brain8(N8(el.s, p, 200) / 100, N8(el.glow, p, 0))}</g>));

/** An ant cut open from the side (no face). fluke 0..1 travels from the belly to the jaw nerves; bite 0..1 closes the
 *  jaws; fungus 0..1 grows a net around the muscles; clean 0..1 lights up the untouched brain. */
registerElement('x008_antinside', (el, p, t) => {
  const fl = N8(el.fluke, p, -1), bite = c01(N8(el.bite, p, 0)), fu = c01(N8(el.fungus, p, 0)), cl = c01(N8(el.clean, p, 0));
  const body = '#9A5A48', rim = '#C98A6A', inn = '#F0C9A4';
  const j = 16 - 16 * bite + 2 * Math.sin(t * 3) * (1 - bite);
  const way: [number, number][] = [[430, 40], [300, 20], [170, 24], [60, 10], [-60, 20], [-190, 40], [-250, 62]];
  const u = c01(fl) * (way.length - 1), i0 = Math.min(way.length - 2, Math.floor(u)), f = u - i0; const fx = way[i0][0] + (way[i0 + 1][0] - way[i0][0]) * f, fy = way[i0][1] + (way[i0 + 1][1] - way[i0][1]) * f;
  const blobs: [number, number, number, number][] = [[-190, -10, 190, 160], [120, 10, 130, 84], [420, 30, 200, 130]];
  const sp = c01(N8(el.split, p, 0)), ant = (<g>
    {[-1, 0, 1].map((i) => <path key={i} d={`M${120 + i * 60},70 L${130 + i * 110},190 L${120 + i * 150 + 4 * Math.sin(t * 2 + i)},270`} fill="none" stroke={body} strokeWidth={22} strokeLinecap="round" strokeLinejoin="round" />)}
    <path d={`M-270,-130 Q-330,-250 -${420 + 6 * Math.sin(t * 1.6)},-250 M-200,-160 Q-230,-290 -${310 + 6 * Math.sin(t * 1.4)},-320`} fill="none" stroke={body} strokeWidth={18} strokeLinecap="round" />
    <g transform={`rotate(${-j} -330 60)`}><path d="M-330,40 Q-440,40 -466,120 Q-410,96 -330,96Z" fill={rim} /></g><g transform={`rotate(${j} -310 100)`}><path d="M-310,90 Q-400,130 -448,132 Q-400,176 -290,150Z" fill={mix(rim, C.deep, 0.15)} /></g>
    {blobs.map(([x, y, a, b], i) => <g key={i}><ellipse cx={x} cy={y} rx={a} ry={b} fill={body} /><ellipse cx={x} cy={y} rx={a - 18} ry={b - 18} fill={inn} /></g>)}
    {[[-240, 60, 14], [-216, 82, 6], [-190, 96, -4], [70, 20, 0], [120, 20, 0], [170, 20, 0], [340, 30, 0], [400, 34, 0], [460, 34, 0], [520, 34, 0]].map(([x, y, r], i) => <rect key={i} x={x - 12} y={y - 34} width={24} height={i < 3 ? 60 : 72} rx={12} fill="#E0685E" transform={`rotate(${r + (i < 3 ? 40 : 0)} ${x} ${y})`} />)}
    <path d="M-160,-30 Q-210,20 -250,50" stroke={C.lemon} strokeWidth={8} fill="none" strokeLinecap="round" />
    <g transform="translate(-160,-60)">{Brain8(1.35, cl)}</g>{cl > 0 && <ellipse cx={-160} cy={-60} rx={92 + 3 * Math.sin(t * 3)} ry={76 + 3 * Math.sin(t * 3)} fill="none" stroke={C.lemon} strokeWidth={8} strokeDasharray="18 12" opacity={cl} />}
    {fu > 0 && Array.from({ length: 64 }, (_, i) => {
      const [x, y, a, b] = blobs[i % 3]; const A = rnd(i, 1) * 6.283, B = A + 0.5 + rnd(i, 2) * 1.2, r = 0.55 + 0.3 * rnd(i, 3), q = 0.5 + 0.35 * rnd(i, 4); const on = c01(fu * 1.6 - rnd(i, 5) * 0.6);
      const x0 = x + Math.cos(A) * (a - 18) * r, y0 = y + Math.sin(A) * (b - 18) * r, x1 = x + Math.cos(B) * (a - 18) * q, y1 = y + Math.sin(B) * (b - 18) * q;
      const near = (px: number, py: number) => i % 3 === 0 && Math.hypot((px + 160) / 84, (py + 60) / 68) < 1; if (on <= 0 || near(x0, y0) || near(x1, y1) || near((x0 + x1) / 2, (y0 + y1) / 2)) return null;
      return <g key={i}><path d={`M${x0},${y0} Q${(x0 + x1) / 2 + 12},${(y0 + y1) / 2 - 12} ${x0 + (x1 - x0) * on},${y0 + (y1 - y0) * on}`} stroke="#5FA84E" strokeWidth={7} fill="none" strokeLinecap="round" /><circle cx={x0} cy={y0} r={9 * on} fill="#86D060" /></g>;
    })}
    {fl >= 0 && <g transform={`translate(${fx},${fy})`}><circle r={44} fill={C.aqua} opacity={0.25 + 0.1 * Math.sin(t * 4)} /><path d={pathOf(squigglePts(76, 0, t, 6))} stroke="#168F8A" strokeWidth={17} fill="none" strokeLinecap="round" /></g>}
  </g>);
  if (sp < 0.002) return S(ant);
  const n = 11, x0 = -520, w = 1160 / n; // cut into slices that slide apart and come back together
  return S(<g>{Array.from({ length: n }, (_, i) => <g key={i} transform={`translate(${(i - (n - 1) / 2) * 34 * sp},${(i % 2 ? 1 : -1) * 34 * sp + 8 * sp * Math.sin(t * 1.4 + i)}) scale(${1 - 0.08 * sp})`}><clipPath id={`x008cut${i}`}><rect x={x0 + i * w} y={-360} width={w + 0.6} height={700} /></clipPath><g clipPath={`url(#x008cut${i})`}>{ant}</g></g>)}</g>);
});

/** A caterpillar (no face) on a trunk, drawn upright. melt 0..1: it sags and drips away; walk 0..1 wriggles it. */
registerElement('x008_cater', (el, p, t) => {
  const m = c01(N8(el.melt, p, 0)), w = N8(el.walk, p, 1), n = 7;
  return S(<g transform={`scale(${(el.s ?? 100) / 100})`}>
    {Array.from({ length: n }, (_, i) => { const y = i * 40 * (1 - 0.35 * m) + m * 60, x = 12 * Math.sin(t * 5 - i * 0.9) * w * (1 - m), r = (i ? 30 : 34) * (1 - 0.25 * m); return <g key={i}><line x1={x - r} y1={y} x2={x - r - 14} y2={y + 6} stroke="#3A5C3A" strokeWidth={7} strokeLinecap="round" /><line x1={x + r} y1={y} x2={x + r + 14} y2={y + 6} stroke="#3A5C3A" strokeWidth={7} strokeLinecap="round" /><ellipse cx={x} cy={y} rx={r * (1 + 0.35 * m)} ry={r * (1 - 0.2 * m)} fill={mix(i % 2 ? '#F6D04A' : '#4C7FE0', '#8A7A4A', m * 0.75)} /></g>; })}
    <path d={`M-12,-30 Q-24,-60 -40,-66 M12,-30 Q24,-60 40,-66`} stroke="#3A5C3A" strokeWidth={7} fill="none" strokeLinecap="round" opacity={1 - m} />
    {m > 0.15 && Array.from({ length: 9 }, (_, i) => { const u = (t * 0.55 + rnd(i, 3)) % 1; return <ellipse key={i} cx={(rnd(i, 4) - 0.5) * 80} cy={240 + (el.fall ?? 420) * u * u} rx={8 + 4 * rnd(i, 5)} ry={13 + 5 * rnd(i, 6)} fill="#A8914E" opacity={c01(m * 2 - 0.3) * (1 - u * 0.6)} />; })}
  </g>);
});

/** Toxoplasma: one crescent-shaped cell (no face). s size in px. */
registerElement('x008_toxo', (el, p, t) => { const s = N8(el.s, p, 200) / 200; return S(<g transform={`scale(${s}) rotate(${-24 + 8 * Math.sin(t * 1.1)})`}>
  <circle r={118} fill={C.flamingo} opacity={0.14} /><path d="M-92,34 Q-70,-74 34,-84 Q92,-84 98,-54 Q34,-54 4,0 Q-20,52 -60,72 Q-94,74 -92,34Z" fill="#FF86BC" /><path d="M-92,34 Q-70,-74 34,-84 Q92,-84 98,-54" fill="none" stroke="#FFD0E4" strokeWidth={9} strokeLinecap="round" />
  <circle cx={-34} cy={2} r={22} fill="#C23A7C" /><circle cx={16} cy={-44} r={9} fill="#FFD0E4" /><circle cx={-62} cy={40} r={7} fill="#FFD0E4" /><circle cx={44} cy={-62} r={7} fill="#C23A7C" />
</g>); });

/** Two nerve cells and the "go" signal that jumps between them. v 0..1 = how much gets across. */
registerElement('x008_nerve', (el, p, t) => {
  const v = c01(N8(el.v, p, 1));
  const arm = (x: number, s: number) => [-1, -0.4, 0.4, 1].map((a, i) => <path key={i} d={`M${x},0 Q${x - s * 120},${a * 60 + 8 * Math.sin(t + i)} ${x - s * 210},${a * 150 + 10 * Math.sin(t * 0.8 + i)}`} stroke="#B892F0" strokeWidth={22} fill="none" strokeLinecap="round" />);
  return S(<g>
    {arm(-430, 1)}{arm(430, -1)}<path d="M-430,0 H-130" stroke="#B892F0" strokeWidth={46} strokeLinecap="round" /><path d="M430,0 H150" stroke="#B892F0" strokeWidth={46} strokeLinecap="round" />
    <path d="M-150,-70 Q-90,-70 -86,0 Q-90,70 -150,70Z" fill="#CDB0F8" /><path d="M150,-70 Q90,-70 86,0 Q90,70 150,70Z" fill="#CDB0F8" />
    {[-430, 430].map((x) => <g key={x}><circle cx={x} r={92} fill="#CDB0F8" /><circle cx={x} r={40} fill="#8E5BD8" /></g>)}
    {Array.from({ length: 14 }, (_, i) => { const u = (t * 0.55 + rnd(i, 3)) % 1, on = c01(v * 14 - i); return <circle key={i} cx={-84 + 170 * u} cy={(rnd(i, 4) - 0.5) * 110 + 8 * Math.sin(t * 3 + i)} r={11} fill={C.lemon} opacity={on * Math.sin(u * Math.PI)} />; })}
    {(() => { const u = (t * 0.6) % 1; return <circle cx={-430 + 300 * u} r={20} fill={C.lemon} opacity={0.35 + 0.65 * v} />; })()}{v > 0.3 && (() => { const u = (t * 0.6 + 0.4) % 1; return <circle cx={150 + 280 * u} r={20} fill={C.lemon} opacity={v} />; })()}
  </g>);
});

/** Generations of worms: the lemon ones push their animals the right way and have more babies. k 0..5 rows. */
registerElement('x008_evolve', (el, p, t) => {
  const k = N8(el.k, p, 5), win = [1, 3, 6, 9, 11], n = 12;
  return S(<g>{win.map((w, r) => { const q = ez(c01(k - r)); if (q <= 0) return null; const y = (r - 2) * 112; return <g key={r}>{Array.from({ length: n }, (_, i) => { const good = (i * 5 + 5) % n < w; const u = ez(c01(q * 1.8 - (i / n) * 0.8)); return <g key={i} transform={`translate(${(i - (n - 1) / 2) * 104},${y - (1 - u) * 100})`} opacity={u}><path d={pathOf(squigglePts(74, 0, t * (good ? 1.6 : 1) + i + r, 4))} stroke={good ? C.lemon : '#CFE6F2'} strokeWidth={15} fill="none" strokeLinecap="round" /></g>; })}</g>; })}</g>);
});

/** Stones that roll in front of the burrow's door. k 0..1. */
registerElement('x008_stones', (el, p) => { const k = c01(N8(el.k, p, 0)); return S(<g>{[[-100, -44, 82], [92, -40, 86], [-4, -50, 92], [-62, -150, 78], [66, -154, 74], [2, -214, 62]].map(([x, y, r], i) => { const u = ez(c01(k * 3 - i * 0.36)); return u > 0 && <g key={i} transform={`translate(${x + (1 - u) * 420},${y - (1 - u) * 60}) rotate(${(1 - u) * 360})`} opacity={c01(u * 6)}><ellipse rx={r} ry={r * 0.82} fill={i % 2 ? '#CDB9A6' : '#B8A494'} /><path d={`M${-r * 0.5},${-r * 0.35} q${r * 0.4},${-r * 0.25} ${r * 0.8},0`} stroke={C.paper} strokeWidth={6} fill="none" opacity={0.6} strokeLinecap="round" /></g>; })}</g>); });

/** A tall blade of grass that a cast member can climb (h px). */
registerElement('x008_blade', (el, p, t) => { const h = N8(el.h, p, 560), s = 6 * Math.sin(t * 0.9); return S(<g><path d={`M-22,6 Q-12,${-h * 0.55} ${s},${-h} Q18,${-h * 0.55} 24,6Z`} fill="#8AD86E" /><path d={`M0,0 Q4,${-h * 0.5} ${s},${-h + 20}`} stroke="#5FB24E" strokeWidth={6} fill="none" /></g>); });

/** A long rope held by a cast member: k 0..1 pays it out in loops on the ground. */
registerElement('x008_longrope', (el, p, t) => { const k = c01(N8(el.k, p, 1)), w = el.w ?? 900; const d = Array.from({ length: 121 }, (_, i) => { const u = i / 120; return `${i ? 'L' : 'M'}${(-w / 2 + w * u).toFixed(1)},${(46 * Math.sin(u * 25 + 0.4 * Math.sin(t))).toFixed(1)}`; }).join(' '); return S(<g><path d={d} stroke="#C58A5C" strokeWidth={26} fill="none" strokeLinecap="round" pathLength={1} strokeDasharray={`${k} 2`} opacity={k > 0.01 ? 1 : 0} /><path d={d} stroke="#F0C894" strokeWidth={8} fill="none" pathLength={100} strokeDasharray="0.7 0.9" opacity={k >= 0.99 ? 0.9 : 0} /></g>); });

/** The stalk of the fungus growing out of the ant's head, with its ball of spores. k 0..1. */
registerElement('x008_stalk', (el, p, t) => { const k = c01(N8(el.k, p, 1)), b = c01(k * 2.4 - 1.4), s = 6 * Math.sin(t * 1.1); return S(<g><path d={`M0,0 Q-120,-110 ${-260 + s},-90`} fill="none" stroke="#F2D9A0" strokeWidth={22} strokeLinecap="round" pathLength={1} strokeDasharray={`${ez(k)} 2`} opacity={k > 0.01 ? 1 : 0} />{b > 0 && <g transform={`translate(${-262 + s},-90) scale(${b})`}><ellipse rx={50} ry={42} fill={C.tangerine} />{Array.from({ length: 9 }, (_, i) => <circle key={i} cx={34 * Math.cos(i * 2.4) * (i / 9)} cy={30 * Math.sin(i * 2.4) * (i / 9)} r={5} fill="#FFE2B0" />)}</g>}</g>); });
