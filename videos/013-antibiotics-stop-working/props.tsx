// Video 013 (antibiotics): its own props and costumes. Every prop acts out one idea and takes
// keyframed values (k, dead, capped, fill...) so make_scenes.py can land each action on the
// narrator's word. Flat palette shapes, light from the top right, no faces on props, no blur.
//
// Visual rules of this video:
//   - a germ is a faceless blob; a germ wearing a small tangerine cap is RESISTANT;
//   - a pill that turns grey and cracks is an antibiotic that no longer works;
//   - x013_memory is the "memory frame" for the 1900-1945 scenes (thin film frame, year tag).
import React from 'react';
import { registerElement } from '../../shared/engine/registry';
import { kf, step } from '../../shared/engine/kf';
import { C, col } from '../../shared/brand/palette';
import { S, c01, ez, rnd, mix, label } from '../../shared/engine/props';

const GREY = '#6B7090';
const LIGHT = '#C9CCDA';
const K = (v: any, p: number, fb = 0) => kf(v, p, fb);

// ---------------------------------------------------------------- germs

/** The small tangerine cap that marks a resistant germ, sitting on top of a germ of radius r. */
const germCap = (r: number, k: number, wob: number) => k > 0 && (
  <g transform={`translate(${r * 0.15},${-r * 0.78}) rotate(${-8 + wob * 4}) scale(${ez(k) * (1 + 0.15 * Math.sin(Math.PI * c01(k)))})`}>
    <path d={`M${-r * 0.62},0 A${r * 0.62},${r * 0.55} 0 0 1 ${r * 0.62},0 Z`} fill={C.tangerine} />
    <path d={`M${r * 0.3},0 L${r * 1.15},${r * 0.04} Q${r * 1.2},${r * 0.2} ${r * 1.0},${r * 0.2} L${r * 0.3},${r * 0.14}Z`} fill={C.tangerine} />
    <circle cx={0} cy={-r * 0.55} r={r * 0.1} fill={C.paper} />
    <path d={`M${r * 0.05},${-r * 0.48} A${r * 0.5},${r * 0.42} 0 0 1 ${r * 0.52},${-r * 0.06}`} fill="none" stroke={C.paper} strokeOpacity={0.45} strokeWidth={r * 0.07} strokeLinecap="round" />
  </g>
);

/**
 * One faceless germ centred on (0,0). shape: 'rod' (E. coli, Klebsiella), 'ball' (staph: a grape cluster)
 * or 'comma'. capped 0..1 grows the resistance cap. dead 0..1 shrinks, greys and fades it with a small pop.
 */
export const germ = (r: number, color: string, shape: string, capped: number, dead: number, t: number, i: number) => {
  const c = mix(col(color), GREY, dead);
  const hi = mix(c, '#FFFFFF', 0.35);
  const wob = Math.sin(t * 3.1 + i * 1.7);
  const sq = 1 + 0.05 * Math.sin(t * 4.3 + i);
  const sc = (1 - 0.45 * ez(dead)) * (1 + 0.25 * Math.sin(Math.PI * c01(dead / 0.35)) * (dead < 0.35 ? 1 : 0));
  const o = 1 - 0.75 * ez((dead - 0.3) / 0.7);
  const pop = dead > 0.05 && dead < 0.6 ? Math.sin(Math.PI * (dead - 0.05) / 0.55) : 0;
  const body = shape === 'ball'
    ? <>
        {[[-0.45, 0.25], [0.45, 0.25], [0, -0.3], [-0.05, 0.62], [0.55, -0.35]].map(([x, y], j) => (
          <circle key={j} cx={x * r} cy={y * r} r={r * 0.5} fill={c} stroke={mix(c, C.ink, 0.25)} strokeWidth={r * 0.05} />
        ))}
        {[[0.45, 0.25], [0, -0.3], [0.55, -0.35]].map(([x, y], j) => (
          <circle key={'h' + j} cx={x * r + r * 0.14} cy={y * r - r * 0.16} r={r * 0.13} fill={hi} opacity={0.7} />
        ))}
      </>
    : <>
        {/* flagella behind the body */}
        {[-1, 0, 1].map((j) => (
          <path key={j} d={`M${-r * 1.0},${j * r * 0.25} q${-r * 0.3},${-r * 0.3 * Math.sin(t * 6 + j + i)} ${-r * 0.6},0 t${-r * 0.6},0`}
            fill="none" stroke={mix(c, C.ink, 0.2)} strokeWidth={r * 0.08} strokeLinecap="round" opacity={0.85} />
        ))}
        <rect x={-r * 1.1} y={-r * 0.55} width={r * 2.2} height={r * 1.1} rx={r * 0.55} fill={c}
          transform={shape === 'comma' ? `rotate(${-12 + wob * 3})` : undefined} />
        <rect x={-r * 0.5} y={-r * 0.38} width={r * 1.3} height={r * 0.2} rx={r * 0.1} fill={hi} opacity={0.75} />
        <circle cx={-r * 0.35} cy={r * 0.12} r={r * 0.12} fill={mix(c, C.ink, 0.3)} opacity={0.5} />
        <circle cx={r * 0.25} cy={r * 0.2} r={r * 0.08} fill={mix(c, C.ink, 0.3)} opacity={0.5} />
      </>;
  return (
    <g transform={`rotate(${wob * 4}) scale(${sc * sq},${sc / sq})`} opacity={o}>
      {body}
      {germCap(r, capped * (1 - dead), wob)}
      {pop > 0 && [0, 1, 2, 3, 4, 5].map((j) => {
        const a = (j / 6) * Math.PI * 2 + i;
        return <line key={'p' + j} x1={Math.cos(a) * r * 1.3} y1={Math.sin(a) * r * 1.3} x2={Math.cos(a) * r * (1.3 + 0.5 * pop)} y2={Math.sin(a) * r * (1.3 + 0.5 * pop)}
          stroke={C.paper} strokeWidth={r * 0.08} strokeLinecap="round" opacity={pop} />;
      })}
    </g>
  );
};

/** One germ. r, color, shape, capped, dead (keyframed). */
registerElement('x013_germ', (el, p, t) => S(
  germ(K(el.r, p, 60), el.color ?? 'aqua', el.shape ?? 'rod', K(el.capped, p, 0), K(el.dead, p, 0), t, el.seed ?? 0),
));

/**
 * A crowd of germs inside an ellipse (w x h). kill 0..1: the antibiotic sweeps through and kills them one by one,
 * except `nsurv` survivors (which get caps as `capped` rises). grow 0..1: the survivors multiply until the
 * crowd is full again, every newcomer wearing the cap. pills 0..1: small capsules rain through while kill runs.
 */
registerElement('x013_crowd', (el, p, t) => {
  const n = el.n ?? 60;
  const w = el.w ?? 700;
  const h = el.h ?? 400;
  const r = el.r ?? 20;
  const kill = K(el.kill, p, 0);
  const grow = K(el.grow, p, 0);
  const capped = K(el.capped, p, 0);
  const nsurv = el.nsurv ?? 3;
  const color = el.color ?? 'aqua';
  const shape = el.shape ?? 'rod';
  const pos = (i: number, k = 0) => {
    const a = rnd(i, 11 + k) * Math.PI * 2;
    const d = Math.sqrt(rnd(i, 12 + k));
    return [Math.cos(a) * d * (w / 2 - r * 1.4), Math.sin(a) * d * (h / 2 - r * 1.4)];
  };
  // survivors: the first nsurv indexes; everyone else dies at a random moment of the sweep
  const items: React.ReactNode[] = [];
  for (let i = 0; i < n; i++) {
    const surv = i < nsurv;
    const when = 0.05 + rnd(i, 13) * 0.85;
    const dead = surv ? 0 : c01((kill - when) / 0.12);
    const [x, y] = pos(i);
    const dx = Math.sin(t * 0.9 + i * 2.3) * r * 0.35;
    const dy = Math.cos(t * 0.7 + i * 1.3) * r * 0.3;
    if (dead >= 1) continue;
    items.push(<g key={i} transform={`translate(${x + dx},${y + dy}) rotate(${rnd(i, 14) * 360})`}>{germ(r, color, shape, surv ? capped : 0, dead, t, i)}</g>);
  }
  // the children of the survivors: they bud off a survivor and drift to an empty spot
  const born = Math.floor(grow * (n - nsurv));
  for (let j = 0; j < born + 1 && grow > 0; j++) {
    const i = nsurv + j;
    const k = c01(grow * (n - nsurv) - j);
    if (k <= 0) continue;
    const parent = pos(j % nsurv);
    const [x, y] = pos(i);
    const e = ez(k / 1);
    const px = parent[0] + (x - parent[0]) * e + Math.sin(t * 0.9 + i * 2.3) * r * 0.35;
    const py = parent[1] + (y - parent[1]) * e + Math.cos(t * 0.7 + i * 1.3) * r * 0.3;
    items.push(<g key={'b' + j} transform={`translate(${px},${py}) rotate(${rnd(i, 14) * 360}) scale(${0.5 + 0.5 * e})`}>{germ(r, color, shape, 1, 0, t, i)}</g>);
  }
  const pills = K(el.pills, p, 0);
  return S(
    <g>
      {el.frame !== false && <ellipse rx={w / 2} ry={h / 2} fill={C.grid} stroke={C.paper} strokeOpacity={0.35} strokeWidth={4} />}
      {items}
      {pills > 0 && pills < 1 && Array.from({ length: 7 }, (_, j) => {
        const y = -h / 2 - 60 + ((pills * 1.6 - j * 0.09) % 1.2) * (h + 120);
        const x = (j / 6 - 0.5) * w * 0.8;
        const o = c01(Math.min(pills / 0.08, (1 - pills) / 0.1));
        return <g key={'pl' + j} transform={`translate(${x},${y}) rotate(${30 + j * 40})`} opacity={o}>{pillShape(18, 0, 'flamingo')}</g>;
      })}
    </g>,
  );
});

// ---------------------------------------------------------------- pills, vials, dishes

/** A capsule of half-length s (two colours). dead 0..1 greys it out and cracks it. */
export const pillShape = (s: number, dead: number, color = 'flamingo') => {
  const a = mix(col(color), GREY, dead);
  const b = mix(C.paper, LIGHT, dead);
  const crack = ez((dead - 0.4) / 0.4);
  return (
    <g>
      <rect x={-s} y={-s * 0.45} width={s * 2} height={s * 0.9} rx={s * 0.45} fill={b} />
      <path d={`M0,${-s * 0.45} L${-s + s * 0.45},${-s * 0.45} A${s * 0.45},${s * 0.45} 0 0 0 ${-s + s * 0.45},${s * 0.45} L0,${s * 0.45}Z`} fill={a} />
      <rect x={s * 0.1} y={-s * 0.3} width={s * 0.6} height={s * 0.12} rx={s * 0.06} fill="#FFFFFF" opacity={0.55 * (1 - dead)} />
      {crack > 0 && <path d={`M${-s * 0.25},${-s * 0.45} l${s * 0.12},${s * 0.3} l${-s * 0.14},${s * 0.2} l${s * 0.14},${s * 0.4}`}
        fill="none" stroke={C.ink} strokeWidth={Math.max(2, s * 0.06)} strokeLinecap="round" strokeDasharray={`${s * 1.2 * crack} ${s * 2}`} />}
    </g>
  );
};

/** An antibiotic capsule. s = half-length, dead 0..1 = stops working (grey + crack), spin = idle turn. */
registerElement('x013_pill', (el, p, t) => S(
  <g transform={`rotate(${(el.rot0 ?? -25) + Math.sin(t * 1.3 + (el.seed ?? 0)) * 4})`}>{pillShape(K(el.s, p, 60), K(el.dead, p, 0), el.color ?? 'flamingo')}</g>,
));

/** A small glass vial of penicillin; fill 0..1 is the liquid level (keyframed so it drains). */
registerElement('x013_vial', (el, p, t) => {
  const s = K(el.s, p, 200) / 200;
  const f = c01(K(el.fill, p, 0.8));
  const top = 70 - 150 * f;
  return S(
    <g transform={`scale(${s})`}>
      <rect x={-34} y={-118} width={68} height={26} rx={8} fill={C.cobalt} />
      <path d="M-44,-92 L44,-92 L44,74 Q44,96 22,96 L-22,96 Q-44,96 -44,74Z" fill={C.paper} opacity={0.18} />
      {f > 0.01 && <path d={`M-40,${top + Math.sin(t * 3) * 2} Q0,${top - 6 + Math.sin(t * 3 + 1) * 3} 40,${top + Math.sin(t * 3 + 2) * 2} L40,72 Q40,92 20,92 L-20,92 Q-40,92 -40,72Z`} fill={C.lemon} />}
      <path d="M-44,-92 L44,-92 L44,74 Q44,96 22,96 L-22,96 Q-44,96 -44,74Z" fill="none" stroke={C.paper} strokeWidth={6} />
      <rect x={18} y={-80} width={10} height={130} rx={5} fill="#FFFFFF" opacity={0.5} />
      {el.label && <g transform="translate(0,24)"><rect x={-40} y={-18} width={80} height={36} fill={C.paper} /><text y={8} textAnchor="middle" fontFamily="Inter" fontWeight={700} fontSize={18} fill={C.ink}>{el.label}</text></g>}
    </g>,
  );
});

/**
 * A Petri dish seen from above. colonies 0..1 makes the bacteria spots appear; mould 0..1 grows a fuzzy patch
 * at (mx, my); ring 0..1 opens the clear zone around the mould where the bacteria die.
 */
registerElement('x013_dish', (el, p, t) => {
  const R = K(el.r, p, 260);
  const colonies = K(el.colonies, p, 1);
  const mould = K(el.mould, p, 0);
  const ring = K(el.ring, p, 0);
  const mx = (el.mx ?? -0.25) * R;
  const my = (el.my ?? -0.2) * R;
  const mr = R * 0.2 * ez(mould);
  const zone = mr + R * 0.28 * ez(ring);
  const spots = Array.from({ length: 46 }, (_, i) => {
    const a = rnd(i, 21) * Math.PI * 2;
    const d = Math.sqrt(rnd(i, 22)) * R * 0.86;
    const x = Math.cos(a) * d; const y = Math.sin(a) * d;
    const dist = Math.hypot(x - mx, y - my);
    const gone = ring > 0 ? c01((zone - dist) / (R * 0.06)) : 0;
    const show = c01(colonies * 46 - i * 0.6);
    const sz = (6 + rnd(i, 23) * 10) * show * (1 - 0.8 * gone);
    return sz > 0.5 && <circle key={i} cx={x} cy={y} r={sz} fill={mix(C.lemon, C.paper, 0.3)} opacity={0.9 * (1 - gone * 0.85)} />;
  });
  return S(
    <g>
      <circle r={R + 14} fill={C.paper} opacity={0.12} />
      <circle r={R} fill={mix(C.lemon, C.navy, 0.75)} stroke={C.paper} strokeWidth={8} />
      {spots}
      {ring > 0.01 && <circle cx={mx} cy={my} r={zone} fill="none" stroke={C.paper} strokeWidth={4} strokeDasharray="10 10" opacity={0.6 * ez(ring)} />}
      {mould > 0.01 && <g transform={`translate(${mx},${my})`}>
        {Array.from({ length: 12 }, (_, i) => {
          const a = (i / 12) * Math.PI * 2 + Math.sin(t * 0.8 + i) * 0.05;
          return <circle key={i} cx={Math.cos(a) * mr * 0.6} cy={Math.sin(a) * mr * 0.6} r={mr * 0.5} fill={i % 3 ? C.aqua : mix(C.aqua, C.paper, 0.4)} />;
        })}
        <circle r={mr * 0.75} fill={mix(C.aqua, C.navy, 0.25)} />
        <circle r={mr * 0.3} fill={mix(C.aqua, C.paper, 0.5)} />
      </g>}
      <path d={`M${R * 0.35},${-R * 0.8} A${R * 0.9},${R * 0.9} 0 0 1 ${R * 0.82},${-R * 0.3}`} fill="none" stroke="#FFFFFF" strokeOpacity={0.5} strokeWidth={10} strokeLinecap="round" />
    </g>,
  );
});

/** A plasmid: a small two-tone loop of DNA. f 0..1 carries it from (0,0) to (dx,dy) on an arc. */
registerElement('x013_plasmid', (el, p, t) => {
  const f = ez(K(el.f, p, 0));
  const r = el.r ?? 28;
  const x = (el.dx ?? 0) * f;
  const y = (el.dy ?? 0) * f - Math.sin(Math.PI * f) * (el.arc ?? 80);
  const spin = t * 60;
  return S(
    <g transform={`translate(${x},${y}) rotate(${spin})`}>
      <circle r={r} fill="none" stroke={C.flamingo} strokeWidth={r * 0.32} />
      <circle r={r} fill="none" stroke={C.lemon} strokeWidth={r * 0.32} strokeDasharray={`${r * 0.9} ${r * 0.7}`} />
    </g>,
  );
});

/** A phage (a virus that hunts bacteria): six-sided head, tail and legs. land 0..1 bends the legs to grab;
 *  inject 0..1 sends its DNA down the tail. s = size. */
registerElement('x013_phage', (el, p, t) => {
  const s = (el.s ?? 100) / 100;
  const land = K(el.land, p, 0);
  const inj = K(el.inject, p, 0);
  const bob = Math.sin(t * 2.4 + (el.seed ?? 0)) * 4 * (1 - land);
  const hex = Array.from({ length: 6 }, (_, i) => { const a = (i / 6) * Math.PI * 2 + Math.PI / 6; return `${Math.cos(a) * 46},${Math.sin(a) * 46 - 70}`; }).join(' ');
  const legs = [-1, 1].flatMap((side) => [0.5, 1].map((w) => {
    const spread = 34 + 26 * w + 10 * land;
    const knee = 52 + 8 * (1 - land);
    return <path key={side + '' + w} d={`M0,40 L${side * spread * 0.6},${knee} L${side * spread},${78 + 14 * land}`} fill="none" stroke={LIGHT} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" />;
  }));
  return S(
    <g transform={`translate(0,${bob}) scale(${s}) rotate(${el.rot ?? 0})`}>
      {legs}
      <rect x={-9} y={-26} width={18} height={70} rx={6} fill={LIGHT} />
      {[-14, 0, 14, 28].map((y) => <rect key={y} x={-14} y={y - 4} width={28} height={8} rx={4} fill={C.paper} />)}
      <polygon points={hex} fill={C.grape} stroke={C.paper} strokeWidth={5} />
      <polygon points={hex} fill={C.paper} opacity={0.18} transform="translate(8,-6) scale(0.6) translate(0,-46)" />
      {inj > 0 && <line x1={0} y1={-60} x2={0} y2={-60 + 150 * ez(inj)} stroke={C.lemon} strokeWidth={6} strokeLinecap="round" strokeDasharray="10 8" />}
    </g>,
  );
});

// ---------------------------------------------------------------- the human world

/** A sneaker seen from the side; blister 0..1 grows a red spot on the heel; glow pulses it (infection). */
registerElement('x013_shoe', (el, p, t) => {
  const s = (el.s ?? 300) / 300;
  const b = K(el.blister, p, 0);
  const inf = K(el.infect, p, 0);
  return S(
    <g transform={`scale(${s})`}>
      <path d="M-150,40 Q-160,-30 -110,-60 L-40,-70 Q0,-40 40,-30 L130,0 Q165,15 160,45Z" fill={C.paper} />
      <path d="M-160,40 L165,40 Q168,62 150,66 L-150,66 Q-166,62 -160,40Z" fill={LIGHT} />
      <path d="M-110,-60 L-40,-70 Q-30,-56 -60,-44 L-104,-40Z" fill={C.cobalt} />
      {[0, 1, 2].map((i) => <line key={i} x1={-10 + i * 30} y1={-38 + i * 8} x2={10 + i * 30} y2={-52 + i * 8} stroke={C.ink} strokeWidth={6} strokeLinecap="round" />)}
      <path d="M-150,10 Q-120,0 -100,24" fill="none" stroke={C.ink} strokeOpacity={0.25} strokeWidth={5} />
      {b > 0 && <g transform="translate(-122,-18)">
        {inf > 0 && <circle r={34 + 10 * Math.sin(t * 5)} fill={C.red} opacity={0.25 * inf} />}
        <circle r={16 * ez(b)} fill={mix(C.blush, C.red, inf)} />
        <circle cx={4} cy={-5} r={5 * ez(b)} fill="#FFFFFF" opacity={0.6} />
      </g>}
    </g>,
  );
});

/** A tennis court in perspective with its net; a ball bounces across while `ball` is 1. w = width. */
registerElement('x013_court', (el, p, t) => {
  const w = el.w ?? 1100;
  const ball = K(el.ball, p, 1);
  const bx = Math.sin(t * 1.4) * w * 0.32;
  const by = -Math.abs(Math.sin(t * 2.8)) * 120 + 30;
  return S(
    <g>
      <path d={`M${-w * 0.36},-150 L${w * 0.36},-150 L${w / 2},150 L${-w / 2},150Z`} fill={mix(C.aqua, C.navy, 0.45)} stroke={C.paper} strokeWidth={6} />
      <path d={`M${-w * 0.3},-150 L${-w * 0.42},150 M${w * 0.3},-150 L${w * 0.42},150 M${-w * 0.33},-70 L${w * 0.33},-70 M${-w * 0.45},75 L${w * 0.45},75 M0,-70 L0,75`} stroke={C.paper} strokeWidth={4} opacity={0.8} />
      <rect x={-w * 0.45} y={-36} width={w * 0.9} height={46} fill={C.ink} opacity={0.45} />
      {Array.from({ length: 30 }, (_, i) => <line key={i} x1={-w * 0.45 + (i * w * 0.9) / 29} y1={-36} x2={-w * 0.45 + (i * w * 0.9) / 29} y2={10} stroke={C.paper} strokeOpacity={0.35} strokeWidth={2} />)}
      <rect x={-w * 0.45} y={-42} width={w * 0.9} height={10} rx={4} fill={C.paper} />
      {ball > 0.01 && <g opacity={ball}><ellipse cx={bx} cy={95} rx={18} ry={6} fill={C.ink} opacity={0.3} /><circle cx={bx} cy={by - 30} r={16} fill={C.lemon} /></g>}
    </g>,
  );
});

/** A hospital building; lights 0..1 turns the windows on; cross pulses. closed 0..1 shows a CLOSED band. */
registerElement('x013_hospital', (el, p, t) => {
  const s = (el.s ?? 1);
  const lights = K(el.lights, p, 1);
  const cols = 5; const rows = 3;
  return S(
    <g transform={`scale(${s})`}>
      <rect x={-260} y={-210} width={520} height={330} rx={10} fill={C.grid} stroke={C.paper} strokeWidth={5} />
      <rect x={-110} y={-290} width={220} height={90} rx={10} fill={C.grid} stroke={C.paper} strokeWidth={5} />
      <g transform={`translate(0,-245) scale(${1 + 0.05 * Math.sin(t * 2.2)})`}>
        <rect x={-14} y={-36} width={28} height={72} rx={6} fill={C.red} /><rect x={-36} y={-14} width={72} height={28} rx={6} fill={C.red} />
      </g>
      {Array.from({ length: cols * rows }, (_, i) => {
        const cx = -200 + (i % cols) * 100; const cy = -170 + Math.floor(i / cols) * 90;
        const on = c01(lights * cols * rows - ((i * 7) % (cols * rows)));
        return <rect key={i} x={cx - 28} y={cy} width={56} height={50} rx={6} fill={mix(C.navy, C.lemon, on * 0.85)} />;
      })}
      <rect x={-50} y={40} width={100} height={80} rx={8} fill={C.cobalt} />
      <line x1={0} y1={40} x2={0} y2={120} stroke={C.navy} strokeWidth={4} />
    </g>,
  );
});

/** A hospital bed seen from the side; the blanket rises and falls a little (someone is in it, unseen). */
registerElement('x013_bed', (el, p, t) => {
  const s = (el.s ?? 1);
  const breath = Math.sin(t * 1.4) * 3 * (el.still ? 0 : 1);
  return S(
    <g transform={`scale(${s})`}>
      <rect x={-260} y={-120} width={22} height={220} rx={8} fill={LIGHT} />
      <rect x={238} y={-50} width={22} height={150} rx={8} fill={LIGHT} />
      <rect x={-250} y={-20} width={500} height={40} rx={10} fill={LIGHT} />
      <rect x={-236} y={-70} width={120} height={50} rx={22} fill={C.paper} />
      <path d={`M-120,-30 Q-40,${-72 - breath} 60,${-58 - breath} Q160,-48 236,-36 L236,-14 L-120,-14Z`} fill={C.cobalt} />
      {[-220, 220].map((x) => <circle key={x} cx={x} cy={110} r={16} fill={C.ink} stroke={LIGHT} strokeWidth={5} />)}
    </g>,
  );
});

/** Cross-section of skin (three bands). cut 0..1 opens a gap in the middle; germs 0..1 walks bacteria into it. */
registerElement('x013_skin', (el, p, t) => {
  const w = el.w ?? 1100;
  const cut = K(el.cut, p, 0);
  const g = K(el.germs, p, 0);
  const gap = 70 * ez(cut);
  const band = (y: number, h: number, c: string) => <>
    <rect x={-w / 2} y={y} width={w / 2 - gap / 2} height={h} fill={c} />
    <rect x={gap / 2} y={y} width={w / 2 - gap / 2} height={h} fill={c} />
  </>;
  return S(
    <g>
      {band(-80, 50, mix(C.tangerine, C.paper, 0.55))}
      {band(-30, 90, mix(C.flamingo, C.paper, 0.35))}
      {band(60, 70, mix(C.lemon, C.paper, 0.45))}
      {cut > 0 && <path d={`M${-gap / 2},-80 L0,${-80 + 150 * ez(cut)} L${gap / 2},-80`} fill={C.navy} />}
      {g > 0 && Array.from({ length: 7 }, (_, i) => {
        const k = c01(g * 1.6 - i * 0.09);
        const x = -w * 0.42 + i * 70 + (w * 0.42 - i * 70) * ez(k) + Math.sin(t * 3 + i) * 4;
        const y = -150 + 160 * ez((k - 0.6) / 0.4);
        return <g key={i} opacity={ez(k / 0.12)} transform={`translate(${x},${y}) rotate(${80 * ez((k - 0.6) / 0.4)}) scale(${0.4 + 0.6 * ez(k / 0.12)})`}>{germ(28, i % 2 ? 'aqua' : 'lemon', 'rod', 0, 0, t, i)}</g>;
      })}
    </g>,
  );
});

/** A trapeze with its safety net. swing = how far the bar swings; net 1 = there, 0 = taken away (drops off). */
registerElement('x013_trapeze', (el, p, t) => {
  const net = K(el.net, p, 1);
  const a = Math.sin(t * 1.6) * K(el.swing, p, 22);
  const acro = K(el.acro, p, 1);
  const fall = c01(K(el.fall, p, 0));
  const w = K(el.w, p, 900);
  const ny = 260 + (1 - net) * 420;
  return S(
    <g>
      <rect x={-w / 2 - 14} y={-340} width={20} height={620} rx={6} fill={LIGHT} />
      <rect x={w / 2 - 6} y={-340} width={20} height={620} rx={6} fill={LIGHT} />
      <rect x={-w / 2 - 14} y={-352} width={w + 28} height={18} rx={6} fill={LIGHT} />
      <g transform={`translate(0,-340) rotate(${a})`}>
        <line x1={-70} y1={0} x2={-70} y2={250} stroke={C.paper} strokeWidth={5} />
        <line x1={70} y1={0} x2={70} y2={250} stroke={C.paper} strokeWidth={5} />
        <rect x={-84} y={246} width={168} height={14} rx={7} fill={C.tangerine} />
        {acro > 0 && fall < 1 && <g opacity={acro * (1 - ez((fall - 0.6) / 0.4))} transform={`translate(0,${253 + 520 * fall * fall}) rotate(${-a * 0.6 * (1 - fall) + 25 * fall})`}>
          {/* a faceless acrobat hanging by the hands: arms up to the bar, body, legs swinging a little behind */}
          <path d="M-26,0 L-18,70 M26,0 L18,70" stroke={C.paper} strokeWidth={9} strokeLinecap="round" />
          <rect x={-30} y={64} width={60} height={96} rx={28} fill={C.flamingo} />
          <circle cx={0} cy={44} r={24} fill={C.paper} />
          <path d={`M-14,156 Q${-18 + Math.sin(t * 1.6) * 8},210 ${-12 + Math.sin(t * 1.6) * 14},250 M14,156 Q${18 + Math.sin(t * 1.6) * 8},210 ${12 + Math.sin(t * 1.6) * 14},250`}
            fill="none" stroke={C.flamingo} strokeWidth={14} strokeLinecap="round" />
        </g>}
      </g>
      <g opacity={c01(net * 2.2)} transform={`translate(0,${ny})`}>
        <path d={`M${-w / 2},0 Q0,${60 + Math.sin(t * 2) * 6} ${w / 2},0`} fill="none" stroke={C.paper} strokeWidth={6} />
        {Array.from({ length: 13 }, (_, i) => {
          const x = -w / 2 + (i * w) / 12;
          const sag = 60 * (1 - Math.pow((2 * i) / 12 - 1, 2));
          return <line key={i} x1={x} y1={sag * 0.95} x2={x + (i < 6 ? 18 : -18)} y2={sag * 0.95 - 40} stroke={C.paper} strokeOpacity={0.6} strokeWidth={3} />;
        })}
        <path d={`M${-w / 2},-40 Q0,${20 + Math.sin(t * 2) * 6} ${w / 2},-40`} fill="none" stroke={C.paper} strokeOpacity={0.6} strokeWidth={3} />
      </g>
    </g>,
  );
});

/** A grid of simple people (no faces). n, cols, gap, size; hl = how many are highlighted (keyframed, fills in
 *  reading order); color = highlight colour; dim = colour of the rest. */
registerElement('x013_people', (el, p, t) => {
  const n = el.n ?? 10;
  const cols = el.cols ?? n;
  const gap = el.gap ?? 90;
  const sz = el.size ?? 70;
  const hl = K(el.hl, p, 0);
  const rows = Math.ceil(n / cols);
  const order: number[] = el.order ?? Array.from({ length: n }, (_, i) => i);
  return S(
    <g>
      {Array.from({ length: n }, (_, i) => {
        const x = ((i % cols) - (cols - 1) / 2) * gap;
        const y = (Math.floor(i / cols) - (rows - 1) / 2) * gap * 1.25;
        const rank = order.indexOf(i);
        const on = c01(hl - rank);
        const c = mix(col(el.dim ?? '#4A5384'), col(el.color ?? 'red'), on);
        const jump = Math.sin(Math.PI * c01(on)) * 10;
        return (
          <g key={i} transform={`translate(${x},${y - jump + Math.sin(t * 2 + i) * 1.5})`}>
            <circle cy={-sz * 0.42} r={sz * 0.2} fill={c} stroke={C.paper} strokeOpacity={0.35} strokeWidth={2} />
            <rect x={-sz * 0.26} y={-sz * 0.18} width={sz * 0.52} height={sz * 0.6} rx={sz * 0.24} fill={c} stroke={C.paper} strokeOpacity={0.35} strokeWidth={2} />
          </g>
        );
      })}
    </g>,
  );
});

/** A thermometer: level 0..1 (keyframed); colour runs from aqua (normal) to red (fever). */
registerElement('x013_thermo', (el, p) => {
  const s = (el.s ?? 300) / 300;
  const v = c01(K(el.level, p, 0.3));
  const c = mix(C.aqua, C.red, c01((v - 0.35) / 0.4));
  return S(
    <g transform={`scale(${s})`}>
      <rect x={-26} y={-150} width={52} height={250} rx={26} fill={C.paper} />
      <circle cy={110} r={44} fill={C.paper} />
      <circle cy={110} r={32} fill={c} />
      <rect x={-12} y={-130 + 220 * (1 - v)} width={24} height={240 - 220 * (1 - v)} rx={12} fill={c} />
      {[0, 1, 2, 3, 4].map((i) => <line key={i} x1={14} y1={-110 + i * 44} x2={26} y2={-110 + i * 44} stroke={C.ink} strokeWidth={4} />)}
    </g>,
  );
});

/** A block of permafrost with a strand of DNA inside; glow 0..1 lights the strand up (found!). */
registerElement('x013_ice', (el, p, t) => {
  const s = (el.s ?? 1);
  const glow = K(el.glow, p, 0);
  const helix = Array.from({ length: 11 }, (_, i) => {
    const y = -120 + i * 24;
    const a = Math.sin(i * 0.8 + t * 1.2) * 60;
    return <g key={i}>
      <line x1={-a} y1={y} x2={a} y2={y} stroke={mix(C.paper, C.lemon, glow)} strokeWidth={5} opacity={0.6 + 0.4 * glow} />
      <circle cx={-a} cy={y} r={8} fill={mix(C.cobalt, C.flamingo, glow)} /><circle cx={a} cy={y} r={8} fill={mix(C.cobalt, C.lemon, glow)} />
    </g>;
  });
  return S(
    <g transform={`scale(${s})`}>
      <path d="M-230,-150 L190,-180 L250,140 L-200,180Z" fill={mix(C.cobalt, C.paper, 0.55)} />
      <path d="M-230,-150 L190,-180 L150,-120 L-190,-100Z" fill={mix(C.cobalt, C.paper, 0.75)} />
      <path d="M190,-180 L250,140 L200,150 L150,-120Z" fill={mix(C.cobalt, C.paper, 0.4)} />
      {glow > 0 && <circle r={170} fill={C.lemon} opacity={0.15 * glow} />}
      {helix}
      <path d="M-180,-60 L-120,-20 M100,60 L160,110 M-60,120 L0,150" stroke="#FFFFFF" strokeOpacity={0.5} strokeWidth={5} strokeLinecap="round" />
    </g>,
  );
});

/** A big fermentation tank with a window: the mould broth churns, bubbles rise. level 0..1, s scale. */
registerElement('x013_tank', (el, p, t) => {
  const s = el.s ?? 1;
  const lv = K(el.level, p, 0.8);
  return S(
    <g transform={`scale(${s})`}>
      <rect x={-120} y={-260} width={240} height={480} rx={110} fill={LIGHT} />
      <rect x={-104} y={-240} width={208} height={440} rx={96} fill={C.grid} />
      <rect x={-104} y={200 - 440 * lv} width={208} height={440 * lv} rx={lv > 0.9 ? 96 : 30} fill={mix(C.lemon, C.tangerine, 0.3)} opacity={0.9} />
      {Array.from({ length: 9 }, (_, i) => {
        const yy = 180 - ((t * 60 + i * 53) % (440 * lv));
        return <circle key={i} cx={-60 + (i * 37) % 120 + Math.sin(t * 2 + i) * 6} cy={yy} r={6 + (i % 3) * 3} fill={C.paper} opacity={0.6} />;
      })}
      <rect x={-40} y={-300} width={80} height={50} rx={12} fill={LIGHT} />
      <rect x={-150} y={200} width={40} height={90} rx={10} fill={LIGHT} /><rect x={110} y={200} width={40} height={90} rx={10} fill={LIGHT} />
      <rect x={-104} y={-240} width={36} height={440} rx={18} fill="#FFFFFF" opacity={0.12} transform="translate(150,0)" />
    </g>,
  );
});

/** A cantaloupe melon; mould 0..1 grows a blue-green patch on it (the Peoria melon). */
registerElement('x013_melon', (el, p, t) => {
  const s = (el.s ?? 1);
  const m = K(el.mould, p, 0);
  return S(
    <g transform={`scale(${s})`}>
      <ellipse rx={130} ry={110} fill={mix(C.tangerine, C.lemon, 0.35)} />
      {Array.from({ length: 7 }, (_, i) => <path key={i} d={`M${-110 + i * 36},-80 Q${-100 + i * 36},0 ${-110 + i * 36},80`} fill="none" stroke={C.paper} strokeOpacity={0.35} strokeWidth={4} />)}
      <ellipse cx={50} cy={-50} rx={30} ry={18} fill="#FFFFFF" opacity={0.3} />
      {m > 0 && <g transform="translate(-40,10)">
        {Array.from({ length: 9 }, (_, i) => { const a = (i / 9) * Math.PI * 2; return <circle key={i} cx={Math.cos(a) * 26 * m} cy={Math.sin(a) * 22 * m} r={22 * ez(m)} fill={i % 2 ? C.aqua : mix(C.aqua, C.cobalt, 0.4)} />; })}
        <circle r={20 * ez(m)} fill={mix(C.aqua, C.paper, 0.4)} />
      </g>}
    </g>,
  );
});

/** A stack of coins; k 0..1 = how much money is left (the stack shrinks from the top). */
registerElement('x013_coins', (el, p, t) => {
  const n = el.n ?? 12;
  const k = K(el.k, p, 1);
  return S(
    <g>
      {Array.from({ length: n }, (_, i) => {
        const on = c01(k * n - i);
        return on > 0 && <g key={i} transform={`translate(${Math.sin(i * 2.1) * 6},${-i * 22 - (1 - on) * 30})`} opacity={on}>
          <ellipse rx={70} ry={20} cy={8} fill={mix(C.lemon, C.tangerine, 0.5)} />
          <ellipse rx={70} ry={20} fill={C.lemon} />
          <ellipse rx={44} ry={11} fill="none" stroke={mix(C.lemon, C.tangerine, 0.5)} strokeWidth={4} />
        </g>;
      })}
    </g>,
  );
});

/** A grid of molecule hexagons with a scan line (k 0..1 sweeps it); hit 0..1 lights one molecule. */
registerElement('x013_scan', (el, p, t) => {
  const cols = el.cols ?? 12; const rows = el.rows ?? 6; const gap = el.gap ?? 70;
  const k = K(el.k, p, 0);
  const hit = K(el.hit, p, 0);
  const hx = el.hx ?? 8; const hy = el.hy ?? 3;
  const W = (cols - 1) * gap; const H = (rows - 1) * gap;
  const sx = -W / 2 - 40 + (W + 80) * (k % 1 === 0 && k > 0 ? 1 : k % 1);
  const hexp = (r: number) => Array.from({ length: 6 }, (_, i) => { const a = (i / 6) * Math.PI * 2; return `${Math.cos(a) * r},${Math.sin(a) * r}`; }).join(' ');
  return S(
    <g>
      {Array.from({ length: cols * rows }, (_, i) => {
        const cx = (i % cols) * gap - W / 2; const cy = Math.floor(i / cols) * gap - H / 2;
        const seen = c01((sx - cx) / 40);
        const isHit = (i % cols) === hx && Math.floor(i / cols) === hy;
        const c = isHit && hit > 0 ? mix(C.cobalt, C.lemon, hit) : mix('#4A5384', C.aqua, seen * 0.7);
        return <g key={i} transform={`translate(${cx},${cy}) rotate(${(i * 17) % 60}) scale(${isHit ? 1 + 0.5 * ez(hit) : 1})`}>
          <polygon points={hexp(18)} fill="none" stroke={c} strokeWidth={5} />
          <line x1={18} y1={0} x2={30} y2={0} stroke={c} strokeWidth={4} />
        </g>;
      })}
      {k > 0 && k < 1 && <rect x={sx - 4} y={-H / 2 - 50} width={8} height={H + 100} rx={4} fill={C.aqua} opacity={0.8} />}
      {hit > 0 && <circle cx={hx * gap - W / 2} cy={hy * gap - H / 2} r={40 + 8 * Math.sin(t * 5)} fill="none" stroke={C.lemon} strokeWidth={5} opacity={hit} />}
    </g>,
  );
});

/** Small everyday things, k: 'soap', 'tap', 'syringe', 'tissue', 'barn', 'lungs', 'factory', 'cat', 'bandage'.
 *  Each has its own tiny idle motion (bubbles, drips). act 0..1 plays its action (tap runs, syringe presses). */
registerElement('x013_thing', (el, p, t) => {
  const s = (el.s ?? 200) / 200;
  const act = K(el.act, p, 0);
  const k = el.k;
  let g: React.ReactNode = null;
  if (k === 'soap') g = <>
    <rect x={-80} y={-46} width={160} height={92} rx={36} fill={C.flamingo} />
    <rect x={-50} y={-30} width={70} height={14} rx={7} fill="#FFFFFF" opacity={0.5} />
    {Array.from({ length: 6 }, (_, i) => { const yy = -60 - ((t * 40 + i * 30) % 160); return <circle key={i} cx={-60 + i * 24 + Math.sin(t * 2 + i) * 8} cy={yy} r={8 + (i % 3) * 5} fill="none" stroke={C.paper} strokeWidth={3} opacity={1 - ((t * 40 + i * 30) % 160) / 160} />; })}
  </>;
  if (k === 'tap') g = <>
    <rect x={-100} y={-90} width={140} height={40} rx={16} fill={LIGHT} />
    <rect x={20} y={-90} width={40} height={90} rx={14} fill={LIGHT} />
    <rect x={-60} y={-120} width={20} height={34} rx={6} fill={LIGHT} />
    {act > 0 && <rect x={28} y={0} width={24} height={150 * ez(act)} rx={12} fill={C.aqua} opacity={0.85} />}
    {act > 0.5 && [0, 1, 2].map((i) => <circle key={i} cx={40 + Math.sin(t * 9 + i * 2) * 30} cy={150 - ((t * 120 + i * 20) % 40)} r={6} fill={C.aqua} />)}
  </>;
  if (k === 'syringe') g = <g transform="rotate(-30)">
    <rect x={-120} y={-26} width={180} height={52} rx={10} fill={C.paper} opacity={0.9} />
    <rect x={-120 + 140 * ez(act)} y={-22} width={Math.max(4, 176 - 140 * ez(act))} height={44} rx={8} fill={C.aqua} />
    <rect x={-180 + 140 * ez(act)} y={-8} width={70} height={16} rx={6} fill={LIGHT} />
    <rect x={-200 + 140 * ez(act)} y={-34} width={20} height={68} rx={6} fill={LIGHT} />
    <rect x={60} y={-6} width={90} height={12} rx={4} fill={LIGHT} />
    {[0, 1, 2, 3].map((i) => <line key={i} x1={-90 + i * 36} y1={-26} x2={-90 + i * 36} y2={-10} stroke={C.ink} strokeWidth={4} />)}
  </g>;
  if (k === 'tissue') g = <>
    <rect x={-90} y={-30} width={180} height={100} rx={14} fill={C.cobalt} />
    <path d={`M-30,-30 Q${-10 + Math.sin(t * 2) * 6},-110 10,-80 Q30,-120 ${40 + Math.sin(t * 2 + 1) * 6},-30Z`} fill={C.paper} />
  </>;
  if (k === 'barn') g = <>
    <path d="M-170,0 L0,-150 L170,0Z" fill={C.red} />
    <rect x={-140} y={0} width={280} height={170} fill={mix(C.red, C.ink, 0.15)} />
    <rect x={-50} y={60} width={100} height={110} fill={C.paper} /><path d="M-50,60 L50,170 M50,60 L-50,170" stroke={C.red} strokeWidth={8} />
  </>;
  if (k === 'lungs') g = <g transform={`scale(${1 + 0.04 * Math.sin(t * 1.6)})`}>
    <rect x={-10} y={-150} width={20} height={90} rx={10} fill={C.paper} />
    <path d="M-12,-70 Q-40,-70 -50,-50 M12,-70 Q40,-70 50,-50" stroke={C.paper} strokeWidth={14} fill="none" strokeLinecap="round" />
    <path d="M-30,-80 Q-130,-80 -130,40 Q-130,130 -60,130 Q-24,130 -24,90 L-24,-40Z" fill={C.flamingo} />
    <path d="M30,-80 Q130,-80 130,40 Q130,130 60,130 Q24,130 24,90 L24,-40Z" fill={C.flamingo} />
    <ellipse cx={80} cy={-20} rx={22} ry={36} fill="#FFFFFF" opacity={0.3} />
    {act > 0 && [[-80, 20], [-60, 80], [70, 50]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={14 * ez(act)} fill={mix(C.flamingo, C.ink, 0.45)} />)}
  </g>;
  if (k === 'factory') g = <>
    <rect x={-200} y={-60} width={400} height={200} fill={C.grid} stroke={C.paper} strokeWidth={5} />
    <path d="M-200,-60 L-130,-120 L-130,-60 L-60,-120 L-60,-60 L10,-120 L10,-60Z" fill={C.grid} stroke={C.paper} strokeWidth={5} strokeLinejoin="round" />
    <rect x={100} y={-200} width={50} height={140} fill={LIGHT} />
    {[0, 1, 2].map((i) => { const u = ((t * 0.5 + i / 3) % 1); return <circle key={i} cx={125 + u * 50} cy={-210 - u * 120} r={20 + u * 30} fill={C.paper} opacity={0.5 * (1 - u)} />; })}
    {[0, 1, 2, 3].map((i) => <rect key={i} x={-170 + i * 80} y={0} width={50} height={44} rx={6} fill={mix(C.navy, C.lemon, 0.8)} />)}
  </>;
  if (k === 'bandage') g = <g transform="rotate(-20)">
    <rect x={-120} y={-34} width={240} height={68} rx={34} fill={mix(C.tangerine, C.paper, 0.5)} />
    <rect x={-44} y={-28} width={88} height={56} rx={10} fill={C.paper} />
    {[[-80, -10], [-80, 10], [80, -10], [80, 10]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={4} fill={C.tangerine} />)}
  </g>;
  if (k === 'cat') g = <>
    {/* a scratch: three red lines that draw on with act */}
    {[0, 1, 2].map((i) => <line key={i} x1={-80 + i * 40} y1={-80} x2={-80 + i * 40 + 100 * ez(act)} y2={-80 + 160 * ez(act)} stroke={C.red} strokeWidth={10} strokeLinecap="round" />)}
  </>;
  if (k === 'pipe') g = <>
    <rect x={-200} y={-40} width={260} height={80} fill={LIGHT} />
    <rect x={50} y={-56} width={40} height={112} rx={10} fill={LIGHT} />
    <rect x={56} y={-30} width={30} height={60} fill={C.grid} />
    {Array.from({ length: 5 }, (_, i) => { const u = (t * 0.9 + i / 5) % 1; return <circle key={i} cx={94 + u * 40} cy={-10 + u * u * 220} r={10 - u * 3} fill={mix(C.aqua, C.tangerine, 0.45)} opacity={1 - u * 0.6} />; })}
    <path d="M-200,-24 L40,-24" stroke="#FFFFFF" strokeOpacity={0.4} strokeWidth={8} strokeLinecap="round" />
  </>;
  if (k === 'mask') g = <>
    <rect x={-70} y={-40} width={140} height={80} rx={24} fill={mix(C.aqua, C.paper, 0.55)} />
    {[-12, 6, 24].map((y) => <line key={y} x1={-56} y1={y - 10} x2={56} y2={y - 10} stroke={C.aqua} strokeWidth={4} />)}
  </>;
  if (k === 'scale') g = <g transform={`rotate(${(el.tilt ?? 0) * ez(act)})`}>
    <rect x={-220} y={-8} width={440} height={16} rx={8} fill={LIGHT} />
    {[-1, 1].map((d) => <g key={d} transform={`translate(${d * 200},0) rotate(${-(el.tilt ?? 0) * ez(act)})`}>
      <line x1={-40} y1={70} x2={0} y2={0} stroke={LIGHT} strokeWidth={4} /><line x1={40} y1={70} x2={0} y2={0} stroke={LIGHT} strokeWidth={4} />
      <path d="M-70,70 L70,70 Q60,100 0,100 Q-60,100 -70,70Z" fill={LIGHT} />
    </g>)}
  </g>;
  if (k === 'mic') g = <>
    <rect x={-30} y={-90} width={60} height={110} rx={30} fill={LIGHT} />
    <path d="M-50,0 Q-50,60 0,60 Q50,60 50,0" fill="none" stroke={LIGHT} strokeWidth={8} />
    <rect x={-5} y={60} width={10} height={80} fill={LIGHT} /><rect x={-50} y={136} width={100} height={14} rx={7} fill={LIGHT} />
  </>;
  if (k === 'podium') g = <>
    <path d="M-150,-90 L150,-90 L120,180 L-120,180Z" fill={C.grid} stroke={C.paper} strokeWidth={5} />
    <rect x={-170} y={-110} width={340} height={30} rx={8} fill={LIGHT} />
    <circle cy={30} r={50} fill="none" stroke={C.lemon} strokeWidth={6} />
    <path d="M0,-12 L12,22 L48,22 L18,42 L30,76 L0,56 L-30,76 L-18,42 L-48,22 L-12,22Z" fill={C.lemon} transform="translate(0,6) scale(0.6)" />
  </>;
  return S(<g transform={`scale(${s})`}>{g}</g>);
});

/**
 * The memory frame for the history scenes (1900-1945): a thin film frame round the whole picture with
 * sprocket holes and a year tag in the top-left corner. Place at (960, 540). year = the words on the tag.
 */
registerElement('x013_memory', (el, p) => {
  const g = 1; // the engine fades it in once; carried across scenes it must not fade again
  const yr = step<string>(el.year, p, '');
  const tag = ez(c01(K(el.tag, p, 1)));
  return S(
    <g opacity={g}>
      <rect x={-960} y={-540} width={1920} height={1080} fill={C.lemon} opacity={0.035} />
      <rect x={-910} y={-500} width={1820} height={1000} rx={28} fill="none" stroke={C.paper} strokeOpacity={0.3} strokeWidth={5} />
      {Array.from({ length: 24 }, (_, i) => (
        <g key={i}>
          <rect x={-880 + i * 76.5} y={-530} width={34} height={18} rx={5} fill={C.paper} opacity={0.18} />
          <rect x={-880 + i * 76.5} y={512} width={34} height={18} rx={5} fill={C.paper} opacity={0.18} />
        </g>
      ))}
      {yr && tag > 0 && <g opacity={tag} transform={`translate(${830 - (30 + yr.length * 26)},-440)`}>
        <rect x={0} y={-34} width={30 + yr.length * 26} height={68} rx={34} fill={C.paper} opacity={0.92} />
        <text x={15 + yr.length * 13} y={14} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={42} fill={C.ink}>{yr}</text>
      </g>}
    </g>,
  );
});

/** A big gauge with a needle: v 0..1 (keyframed); labels lo / hi under the ends. */
registerElement('x013_gauge', (el, p, t) => {
  const v = c01(K(el.v, p, 0));
  const r = el.r ?? 220;
  const a = Math.PI * (1 - v);
  const arc = (a0: number, a1: number, c: string) => <path d={`M${Math.cos(a0) * r},${-Math.sin(a0) * r} A${r},${r} 0 0 1 ${Math.cos(a1) * r},${-Math.sin(a1) * r}`} fill="none" stroke={c} strokeWidth={34} />;
  return S(
    <g>
      {arc(Math.PI, Math.PI * 0.66, C.aqua)}{arc(Math.PI * 0.66, Math.PI * 0.33, C.lemon)}{arc(Math.PI * 0.33, 0.001, C.red)}
      <line x1={0} y1={0} x2={Math.cos(a) * r * 0.85} y2={-Math.sin(a) * r * 0.85 + Math.sin(t * 9) * 2 * v} stroke={C.paper} strokeWidth={12} strokeLinecap="round" />
      <circle r={22} fill={C.paper} />
      {el.lo && label(el.lo, 60, 34, C.paper, 0.8)}
    </g>,
  );
});

// ---------------------------------------------------------------- costumes (wear)
// Drawn in the character's view box (260 x 338). Hats: brim centred on (0,0), half-width 50 (scale to fit).

/** A white tennis visor cap with a peak to the right. */
registerElement('x013_tcap', () => S(
  <g>
    <path d="M-50,0 Q-50,-48 0,-50 Q50,-48 50,0Z" fill={C.paper} />
    <path d="M30,-4 Q80,-8 96,4 Q80,12 30,8Z" fill={C.paper} />
    <path d="M-50,0 L50,0" stroke={C.cobalt} strokeWidth={8} />
    <circle cy={-50} r={6} fill={C.cobalt} />
  </g>,
));

/** A wooden tennis racket held at the side (draw at body; dx moves it to a hand). */
registerElement('x013_racket', () => S(
  <g transform="rotate(25)">
    <rect x={-6} y={0} width={12} height={80} rx={5} fill={mix(C.tangerine, C.ink, 0.25)} />
    <ellipse cy={-44} rx={36} ry={48} fill="none" stroke={mix(C.tangerine, C.ink, 0.2)} strokeWidth={10} />
    {[-20, -6, 8, 22].map((x) => <line key={x} x1={x} y1={-86} x2={x} y2={-2} stroke={C.paper} strokeOpacity={0.6} strokeWidth={2} />)}
    {[-70, -52, -34, -16].map((y) => <line key={y} x1={-32} y1={y} x2={32} y2={y} stroke={C.paper} strokeOpacity={0.6} strokeWidth={2} />)}
  </g>,
));

/** A British police helmet (custodian helmet), dark blue with a badge. */
registerElement('x013_bobby', () => S(
  <g>
    <path d="M-56,0 L56,0 Q60,8 50,10 L-50,10 Q-60,8 -56,0Z" fill={mix(C.ink, C.cobalt, 0.25)} />
    <path d="M-42,2 Q-46,-60 -18,-86 Q0,-100 18,-86 Q46,-60 42,2Z" fill={mix(C.ink, C.cobalt, 0.3)} />
    <circle cy={-100} r={10} fill={LIGHT} />
    <path d="M0,-56 L12,-40 L0,-24 L-12,-40Z" fill={LIGHT} />
    <path d="M14,-80 Q32,-60 34,-20" fill="none" stroke={C.paper} strokeOpacity={0.25} strokeWidth={6} strokeLinecap="round" />
  </g>,
));

/** A surgical cap (soft, aqua-green with a tie at the back). */
registerElement('x013_surg', () => S(
  <g>
    <path d="M-54,4 Q-58,-56 0,-58 Q58,-56 54,4 Q0,-6 -54,4Z" fill={mix(C.aqua, C.paper, 0.25)} />
    <path d="M-54,4 Q0,-6 54,4" fill="none" stroke={C.aqua} strokeWidth={6} />
    <path d="M-50,-10 Q-74,0 -72,22 M-50,-10 Q-80,-14 -86,4" fill="none" stroke={mix(C.aqua, C.paper, 0.25)} strokeWidth={6} strokeLinecap="round" />
    <path d="M10,-46 Q36,-40 44,-16" fill="none" stroke="#FFFFFF" strokeOpacity={0.4} strokeWidth={6} strokeLinecap="round" />
  </g>,
));

/** Round wire glasses (centre between the eyes; gap = distance between lens centres). */
registerElement('x013_specs', (el) => {
  const g = el.gap ?? 56;
  const r = el.r ?? 24;
  return S(
    <g fill="none" stroke={C.ink} strokeWidth={5}>
      <circle cx={-g / 2} r={r} fill={C.paper} fillOpacity={0.12} /><circle cx={g / 2} r={r} fill={C.paper} fillOpacity={0.12} />
      <path d={`M${-g / 2 + r},-4 Q0,-12 ${g / 2 - r},-4`} />
      <line x1={-g / 2 - r} y1={-4} x2={-g / 2 - r - 16} y2={-10} /><line x1={g / 2 + r} y1={-4} x2={g / 2 + r + 16} y2={-10} />
    </g>,
  );
});

/** A bow tie (Fleming) or a long tie (the President): kind 'bow' | 'long'. */
registerElement('x013_tie', (el) => S(
  el.kind === 'long'
    ? <g><path d="M-10,0 L10,0 L14,14 L0,22 L-14,14Z" fill={C.red} /><path d="M-8,20 L8,20 L16,92 L0,110 L-16,92Z" fill={C.red} /><path d="M2,30 L8,30 L12,80" stroke="#FFFFFF" strokeOpacity={0.3} strokeWidth={4} fill="none" /></g>
    : <g><path d="M0,0 L-34,-18 L-34,18Z" fill={el.color ? col(el.color) : C.cobalt} /><path d="M0,0 L34,-18 L34,18Z" fill={el.color ? col(el.color) : C.cobalt} /><circle r={9} fill={mix(el.color ? col(el.color) : C.cobalt, C.ink, 0.2)} /></g>,
));

/** A wide straw sun hat with a band. */
registerElement('x013_sunhat', () => S(
  <g>
    <ellipse cx={0} cy={0} rx={92} ry={16} fill={mix(C.lemon, C.paper, 0.45)} />
    <path d="M-46,0 Q-46,-56 0,-58 Q46,-56 46,0Z" fill={mix(C.lemon, C.paper, 0.45)} />
    <path d="M-46,-12 Q0,-22 46,-12 L46,-2 Q0,-12 -46,-2Z" fill={C.flamingo} />
    <path d="M14,-48 Q34,-38 38,-16" fill="none" stroke="#FFFFFF" strokeOpacity={0.4} strokeWidth={6} strokeLinecap="round" />
  </g>,
));

/** A knitted grey beanie with a fold. */
registerElement('x013_beanie', () => S(
  <g>
    <path d="M-50,0 Q-52,-62 0,-64 Q52,-62 50,0Z" fill="#8A8FA8" />
    <rect x={-54} y={-18} width={108} height={24} rx={10} fill="#9DA2BA" />
    {[-36, -18, 0, 18, 36].map((x) => <line key={x} x1={x} y1={-14} x2={x} y2={2} stroke="#7A7F98" strokeWidth={4} />)}
    <circle cy={-66} r={12} fill="#9DA2BA" />
  </g>,
));

/** A woolly scarf round the neck, with one end hanging down (a red stripe pattern). */
registerElement('x013_scarf', (el, p, t) => S(
  <g>
    <path d="M-60,-10 Q0,14 60,-10 L60,12 Q0,36 -60,12Z" fill={C.red} />
    <g transform={`translate(30,14) rotate(${-6 + Math.sin(t * 2) * 4})`}>
      <rect x={-12} y={0} width={30} height={80} rx={8} fill={C.red} />
      {[20, 44].map((y) => <rect key={y} x={-12} y={y} width={30} height={8} fill={C.paper} />)}
    </g>
    {[-40, -10, 20].map((x) => <rect key={x} x={x} y={-2} width={10} height={18} fill={C.paper} opacity={0.8} transform={`rotate(${x / 4},${x},0)`} />)}
  </g>,
));

/** A doctor's stethoscope round the neck. */
registerElement('x013_stetho', () => S(
  <g fill="none" stroke={C.ink} strokeWidth={6} strokeLinecap="round">
    <path d="M-40,-10 Q-46,40 -10,54 Q20,60 26,30" />
    <path d="M40,-10 Q44,20 26,30" />
    <circle cx={26} cy={44} r={12} fill={LIGHT} stroke={C.ink} />
  </g>,
));

/** A plain hospital gown panel over the body (light blue with dots). */
registerElement('x013_gown', () => S(
  <g>
    <path d="M-60,-40 L60,-40 L70,70 L-70,70Z" fill={mix(C.cobalt, C.paper, 0.6)} />
    {Array.from({ length: 12 }, (_, i) => <circle key={i} cx={-48 + (i % 4) * 32} cy={-20 + Math.floor(i / 4) * 30} r={4} fill={C.cobalt} opacity={0.6} />)}
  </g>,
));

/** A white lab coat collar (two lapels) worn over the body. */
registerElement('x013_coat', () => S(
  <g>
    <path d="M-72,-34 L-34,-34 L0,22 L34,-34 L72,-34 Q80,16 82,66 Q0,76 -82,66 Q-80,16 -72,-34Z" fill={C.paper} />
    <path d="M-34,-34 L0,22 L-26,16 L-50,-12Z M34,-34 L0,22 L26,16 L50,-12Z" fill={mix(C.paper, LIGHT, 0.55)} />
    <path d="M0,22 V70" stroke={LIGHT} strokeWidth={4} />
    <circle cx={10} cy={38} r={4} fill={C.cobalt} /><circle cx={10} cy={56} r={4} fill={C.cobalt} />
    <path d="M-62,34 h30 v20 q-15,6 -30,0Z" fill="none" stroke={LIGHT} strokeWidth={4} strokeLinejoin="round" />
  </g>,
));

/** A flu or cold virus: a round grape ball with knobbed spikes (much smaller than a germ in real life). */
registerElement('x013_virus', (el, p, t) => {
  const r = K(el.r, p, 50);
  const spin = t * 12 + (el.seed ?? 0) * 40;
  return S(
    <g transform={`rotate(${spin})`}>
      {Array.from({ length: 12 }, (_, i) => {
        const a = (i / 12) * Math.PI * 2;
        return <g key={i}>
          <line x1={Math.cos(a) * r * 0.9} y1={Math.sin(a) * r * 0.9} x2={Math.cos(a) * r * 1.3} y2={Math.sin(a) * r * 1.3} stroke={C.grape} strokeWidth={r * 0.1} strokeLinecap="round" />
          <circle cx={Math.cos(a) * r * 1.35} cy={Math.sin(a) * r * 1.35} r={r * 0.12} fill={C.flamingo} />
        </g>;
      })}
      <circle r={r} fill={C.grape} />
      <circle cx={r * 0.3} cy={-r * 0.3} r={r * 0.25} fill="#FFFFFF" opacity={0.25} />
    </g>,
  );
});

/** A bar of a column chart growing up from its baseline at (0,0): h (keyframed px), w, color. */
registerElement('x013_col', (el, p) => {
  const h = Math.max(0, K(el.h, p, 0));
  const w = el.w ?? 200;
  const c = col(el.color ?? 'red');
  return S(
    <g>
      <rect x={-w / 2} y={-h} width={w} height={h} rx={Math.min(14, h / 2)} fill={c} />
      {h > 20 && <rect x={w / 2 - 30} y={-h + 10} width={14} height={Math.max(0, h - 20)} rx={7} fill="#FFFFFF" opacity={0.18} />}
    </g>,
  );
});
