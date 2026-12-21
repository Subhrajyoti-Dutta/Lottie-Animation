// Video 014's own props (woolly mammoth). Every type is prefixed x014_.
// Flat shapes, palette colours or tones mixed from them, light from the top right,
// no faces on props, no blur. Keyframed values use kf(value, p, default).
import React from 'react';
import { registerElement } from '../../shared/engine/registry';
import { kf, step } from '../../shared/engine/kf';
import { C, col } from '../../shared/brand/palette';
import { S, c01, ez, rnd, mix, label } from '../../shared/engine/props';

// Derived tones (mixed from the palette, never picked by hand)
const FUR = mix(C.tangerine, C.deep, 0.55); // chocolate brown
const FUR_D = mix(C.tangerine, C.deep, 0.7);
const FUR_C = FUR;
const FUR_L = mix(C.tangerine, C.deep, 0.38);
const GREY = mix(C.paper, C.cobalt, 0.35);
const GREY_D = mix(GREY, C.deep, 0.3);
const ICE = mix(C.paper, C.cobalt, 0.25);
const SOIL = mix(C.tangerine, C.deep, 0.78);
const GREEN = mix(C.aqua, C.deep, 0.35);
const HAIR = C.lemon;
const shade = (c: string) => mix(c, C.deep, 0.3);
const TONES: Record<string, string> = { fur: FUR, furl: FUR_L, grey: GREY, ice: ICE };

const K = (el: any, k: string, p: number, fb = 0) => kf(el[k], p, fb);
/** zig-zag hem from x0 to x1 at height y, teeth of width tw and depth d */
const zig = (x0: number, x1: number, y: number, tw: number, d: number, seed = 0) => {
  let s = '';
  const n = Math.max(2, Math.round(Math.abs(x1 - x0) / tw));
  for (let i = 0; i <= n; i++) {
    const x = x0 + ((x1 - x0) * i) / n;
    s += ` L${x.toFixed(1)},${(y + (i % 2 ? d * (0.7 + 0.5 * rnd(i, seed)) : 0)).toFixed(1)}`;
  }
  return s;
};

// ------------------------------------------------------------------ costumes (worn with ch(..., wear=[...]))
// Drawn in the character's 260 x 338 view box, centred on the anchor point.

/** Mammoth fur poncho: anchor 'body'. Covers shoulders and belly, leaves the face clear. */
registerElement('x014_fur', (el, p, t) => {
  const f = c01(K(el, 'f', p, 1)); // 0 = no fur yet, 1 = full coat (grows in steps on the slider)
  const tone = c01(K(el, 'tone', p, 1)); // 0 = light brown sample, 1 = chocolate
  const FUR = mix(FUR_L, FUR_C, tone);
  const sway = Math.sin(t * 2.2) * 2;
  const w = 92 + 14 * f;
  const top = 4 - 4 * f;
  const len = 52 + 34 * f;
  if (f <= 0.01) return null;
  return S(
    <g opacity={ez(f / 0.25)}>
      <path d={`M${-w},${top + 10} Q0,${top - 20} ${w},${top + 10} L${w + 8 + sway},${len}` + zig(w + 8, -w - 8, len, 22, 22, 3).replace(/^ L[^ ]+/, '') + ` Z`}
        fill={FUR} />
      <path d={`M${-w},${top + 10} Q${-w * 0.5},${top - 6} ${-w * 0.2},${top + 2} L${-w * 0.35},${len} L${-w - 8},${len}Z`} fill={FUR_D} opacity={0.55} />
      {[0, 1, 2, 3, 4, 5].map((i) => (
        <path key={i} d={`M${-w * 0.8 + i * w * 0.32},${top + 30} q6,${16 + 6 * rnd(i, 2)} -2,${30 + 8 * rnd(i, 5)}`} stroke={FUR_L} strokeWidth={5} fill="none" strokeLinecap="round" opacity={0.7} />
      ))}
      {/* shaggy shoulder tufts */}
      {[-1, 1].map((s) => <path key={s} d={`M${s * (w - 6)},${top + 4} l${s * 26},${18 + sway * s} l${-s * 8},6 l${s * 22},14 l${-s * 30},8Z`} fill={FUR} />)}
    </g>,
  );
});

/** Tusks and a small fur tuft: anchor 'face'. */
registerElement('x014_tusks', (el, p) => {
  const g = c01(K(el, 'g', p, 1));
  if (g <= 0) return null;
  const tusk = (s: number) => (
    <path key={s} d={`M${s * 46},${44} C${s * 78},${96} ${s * 132},${88} ${s * 136},${40} C${s * 124},${70} ${s * 84},${74} ${s * 60},${38}Z`}
      fill={C.paper} stroke={mix(C.paper, C.deep, 0.15)} strokeWidth={2} />
  );
  return S(<g opacity={ez(g / 0.4)} transform={`scale(${0.6 + 0.4 * ez(g)})`}>{tusk(-1)}{tusk(1)}</g>);
});

/** Small round fur ears on top of the head: anchor 'head'. */
registerElement('x014_mamears', (el, p, t) => S(
  <g opacity={c01(K(el, 'g', p, 1))}>
    {[-1, 1].map((s) => <g key={s} transform={`rotate(${s * K(el, 'wig', p, 0) * Math.sin(t * 12) * 14},${s * 52},${44})`}><circle cx={s * 52} cy={30} r={20} fill={FUR} /><circle cx={s * 52 + 3} cy={32} r={9} fill={FUR_D} /></g>)}
    <path d="M-30,4 l10,-22 l8,18 l10,-24 l8,24 l10,-20 l6,24Z" fill={FUR} />
  </g>,
));

/** Big grey elephant ear flaps: anchor 'face', worn behind the body. */
registerElement('x014_eleears', (el, p, t) => {
  const flap = K(el, 'flap', p, 0) * Math.sin(t * 7) * 10;
  const ear = (s: number) => (
    <g key={s} transform={`translate(${s * 92},${-10}) rotate(${s * (8 + flap)})`}>
      <path d={`M0,-60 C${s * 110},-90 ${s * 130},40 ${s * 60},90 C${s * 30},110 0,60 0,30Z`} fill={GREY} />
      <path d={`M${s * 10},-34 C${s * 80},-56 ${s * 96},30 ${s * 50},66 C${s * 30},78 ${s * 14},50 ${s * 10},24Z`} fill={GREY_D} opacity={0.6} />
    </g>
  );
  return S(<g opacity={c01(K(el, 'o', p, 1))}>{ear(-1)}{ear(1)}</g>);
});

/** Round mouse ears and a long golden wig: anchor 'head'. */
registerElement('x014_mouse', (el, p, t) => {
  const sw = Math.sin(t * 3 + (el.seed ?? 0)) * 6 * K(el, 'shake', p, 0.4);
  return S(
    <g>
      {[-1, 1].map((s) => <g key={s}><circle cx={s * 62} cy={-6} r={34} fill={GREY} /><circle cx={s * 62} cy={-6} r={20} fill={C.flamingo} opacity={0.7} /></g>)}
      <path d={`M-90,10 Q0,-34 90,10 L${110 + sw},190` + zig(110, -110, 190, 20, 26, 7).replace(/^ L[^ ]+/, '') + 'Z'} fill={HAIR} opacity={0.92} />
      <path d={`M-70,40 q${8 + sw},60 -6,130 M-20,30 q${6 + sw},70 -4,150 M30,30 q${6 + sw},70 -4,150 M74,40 q${6 + sw},60 -6,130`} stroke={mix(HAIR, C.deep, 0.2)} strokeWidth={5} fill="none" strokeLinecap="round" />
    </g>,
  );
});

/** Pointed white wolf ears: anchor 'head'. */
registerElement('x014_wolfears', () => S(
  <g>{[-1, 1].map((s) => <g key={s}><path d={`M${s * 30},20 L${s * 58},-54 L${s * 86},24Z`} fill={C.paper} /><path d={`M${s * 46},14 L${s * 58},-26 L${s * 72},16Z`} fill={C.flamingo} opacity={0.6} /></g>)}</g>,
));

/** Bushy white tail: anchor 'back', worn behind. */
registerElement('x014_tail', (el, p, t) => S(
  <g transform={`rotate(${Math.sin(t * 4) * 8})`} opacity={c01(K(el, 'g', p, 1))}><path d="M60,60 C140,40 170,-20 150,-60 C130,-10 90,20 40,30Z" fill={el.color ? col(el.color) : C.paper} /></g>,
));

/** Curved ibex horns: anchor 'head'. */
registerElement('x014_horns', () => S(
  <g>{[-1, 1].map((s) => (
    <path key={s} d={`M${s * 20},20 C${s * 30},-60 ${s * 110},-90 ${s * 130},-30 C${s * 100},-60 ${s * 54},-40 ${s * 44},24Z`} fill={FUR_L} stroke={FUR_D} strokeWidth={3} />
  ))}</g>,
));

/** White lab coat, open at the front: anchor 'body'. */
registerElement('x014_coat', () => S(
  <g>
    {[-1, 1].map((s) => <path key={s} d={`M${s * 22},-52 L${s * 66},-46 L${s * 76},92 L${s * 30},98Z`} fill={C.paper} />)}
    <path d="M-66,-46 L-76,92 L-60,94 L-52,-44Z" fill={mix(C.paper, C.deep, 0.15)} />
    {[-1, 1].map((s) => <path key={'l' + s} d={`M${s * 22},-52 L${s * 40},-20 L${s * 30},-4Z`} fill={mix(C.paper, C.deep, 0.1)} />)}
    <rect x={40} y={20} width={24} height={7} rx={3} fill={C.cobalt} />
  </g>,
));

/** Fur hat (the Zimovs): anchor 'head'. */
registerElement('x014_furhat', () => S(
  <g>
    <rect x={-84} y={-30} width={168} height={52} rx={22} fill={FUR} />
    <path d={'M-86,20' + zig(-86, 86, 20, 16, 10, 4).replace(/^ L[^ ]+/, '') + ' L86,-10 L-86,-10Z'} fill={FUR_L} />
    {[-1, 1].map((s) => <rect key={s} x={s * 84 - 16} y={6} width={32} height={58} rx={14} fill={FUR} />)}
  </g>,
));

/** Chef's hat for the cooking-show joke: anchor 'head'. */
registerElement('x014_chef', (el, p) => S(
  <g opacity={ez(K(el, 'g', p, 1))} transform={`translate(0,${-30 * (1 - ez(K(el, 'g', p, 1)))})`}>
    <rect x={-56} y={-20} width={112} height={44} rx={8} fill={C.paper} />
    {[-40, 0, 40].map((x, i) => <circle key={i} cx={x} cy={-44 - (i === 1 ? 14 : 0)} r={38} fill={C.paper} />)}
    <rect x={-56} y={8} width={112} height={16} fill={mix(C.paper, C.deep, 0.12)} />
  </g>,
));

/** Safety goggles pushed up on the forehead: anchor 'head'. */
registerElement('x014_goggles', () => S(
  <g><rect x={-80} y={-6} width={160} height={10} rx={5} fill={C.ink} />{[-1, 1].map((s) => <rect key={s} x={s * 40 - 30} y={-20} width={60} height={38} rx={16} fill={ICE} stroke={C.ink} strokeWidth={6} opacity={0.95} />)}</g>,
));

/** Small bandage (Khaleesi): anchor 'body'. */
registerElement('x014_bandage', () => S(<g transform="rotate(-20)"><rect x={-30} y={-12} width={60} height={24} rx={8} fill={C.paper} /><rect x={-10} y={-12} width={20} height={24} fill={mix(C.paper, C.flamingo, 0.3)} /></g>));

// ------------------------------------------------------------------ scenery and diagrams

/** Snowy ground strip across the stage with soft drifting snowflakes. y is the ground line. */
registerElement('x014_snow', (el, p, t, lt) => {
  const w = el.w ?? 2200;
  const flakes = el.flakes ?? 26;
  return S(
    <g >
      <path d={`M${-w / 2},0 Q${-w / 4},-26 0,-6 T${w / 2},-10 L${w / 2},400 L${-w / 2},400Z`} fill={mix(C.paper, C.navy, 0.12)} />
      <path d={`M${-w / 2},40 Q${-w / 5},18 ${w / 8},44 T${w / 2},36 L${w / 2},400 L${-w / 2},400Z`} fill={mix(C.paper, C.navy, 0.25)} />
      {Array.from({ length: flakes }, (_, i) => {
        const x = (rnd(i, 1) - 0.5) * w;
        const y = -1000 + (((t * (30 + 20 * rnd(i, 2)) + rnd(i, 3) * 1100) % 1100));
        return <circle key={i} cx={x + Math.sin(t + i) * 14} cy={y} r={3 + 3 * rnd(i, 4)} fill={C.paper} opacity={0.5} />;
      })}
    </g>,
  );
});

/** A rolling hill with a moon. */
registerElement('x014_hill', (el, p, t, lt) => S(
  <g >
    <circle cx={el.mx ?? 520} cy={el.my ?? -420} r={70} fill={C.paper} opacity={0.9} />
    <circle cx={(el.mx ?? 520) - 22} cy={(el.my ?? -420) - 14} r={14} fill={mix(C.paper, C.navy, 0.15)} />
    <path d="M-1100,120 Q-500,-120 0,-60 T1100,80 L1100,500 L-1100,500Z" fill={mix(C.grid, C.grape, 0.25)} />
  </g>,
));

/** A lab bench with a beaker. */
registerElement('x014_bench', (el, p, t, lt) => {
  const w = el.w ?? 900;
  return S(
    <g >
      <rect x={-w / 2} y={0} width={w} height={34} rx={10} fill={C.cobalt} />
      <rect x={-w / 2 + 12} y={26} width={w - 24} height={14} rx={6} fill={shade(C.cobalt)} />
      {[-1, 1].map((s) => <rect key={s} x={s * (w / 2 - 50) - 12} y={36} width={24} height={180} rx={8} fill={shade(C.cobalt)} />)}
      {el.beaker !== false && <g transform={`translate(${el.bx ?? 260},0)`}>
        <path d="M-50,-150 L-50,-20 Q-50,0 -30,0 L30,0 Q50,0 50,-20 L50,-150Z" fill={ICE} opacity={0.35} stroke={C.paper} strokeWidth={5} />
        <path d="M-46,-70 L-46,-20 Q-46,-4 -30,-4 L30,-4 Q46,-4 46,-20 L46,-70Z" fill={C.aqua} opacity={0.6} />
        {[0, 1, 2].map((i) => <circle key={i} cx={-14 + i * 14} cy={-60 - ((t * 40 + i * 30) % 60)} r={5} fill={C.paper} opacity={0.6} />)}
      </g>}
      {el.lamp && <g transform={`translate(${-w / 2 + 120},0)`}><rect x={-6} y={-200} width={12} height={200} fill={GREY_D} /><path d="M-60,-200 L60,-200 L30,-250 L-30,-250Z" fill={C.lemon} /><path d="M-60,-200 L60,-200 L180,0 L-180,0Z" fill={C.lemon} opacity={0.07} /></g>}
    </g>,
  );
});

/** DNA ladder, horizontal. n rungs; colors per rung; flips = [[rungIndex, at, color]] change a rung's colour at scene fraction `at`. */
registerElement('x014_dna', (el, p, t, lt, sec) => {
  const n = el.n ?? 12;
  const w = el.w ?? 900;
  const amp = el.amp ?? 70;
  const grow = c01(lt / (el.secs ?? 1.2));
  const base: string[] = el.colors ?? ['aqua', 'grape', 'lemon', 'cobalt'];
  const flips: [number, number, string][] = el.flips ?? [];
  const glow: number[] = el.glow ?? [];
  const ph = t * 0.8;
  const xs = Array.from({ length: n }, (_, i) => -w / 2 + (w * i) / (n - 1));
  const rail = (k: number) => xs.map((x, i) => `${i ? 'L' : 'M'}${x.toFixed(1)},${(Math.sin(i * 0.7 + ph + k * Math.PI) * amp).toFixed(1)}`).join(' ');
  return S(
    <g>
      {xs.map((x, i) => {
        if (i / n > grow) return null;
        const y1 = Math.sin(i * 0.7 + ph) * amp;
        const y2 = Math.sin(i * 0.7 + ph + Math.PI) * amp;
        let c = col(base[i % base.length]);
        let pop = 1;
        for (const [ri, at, cc] of flips) if (ri === i && p >= at) { const k = c01(((p - at) * sec) / 0.5); c = mix(c, col(cc), ez(k)); pop = 1 + 0.25 * Math.sin(Math.PI * c01(k)); }
        const gl = glow.includes(i) ? 0.5 + 0.5 * Math.sin(t * 5) : 0;
        return <g key={i}>
          {gl > 0 && <line x1={x} y1={y1} x2={x} y2={y2} stroke={C.lemon} strokeWidth={26} opacity={0.25 * gl} strokeLinecap="round" />}
          <line x1={x} y1={y1} x2={x} y2={y2} stroke={c} strokeWidth={12 * pop} strokeLinecap="round" />
        </g>;
      })}
      <path d={rail(0)} stroke={C.paper} strokeWidth={8} fill="none" strokeDasharray={`${w * 1.4 * grow} 9999`} strokeLinecap="round" />
      <path d={rail(1)} stroke={C.paper} strokeWidth={8} fill="none" strokeDasharray={`${w * 1.4 * grow} 9999`} strokeLinecap="round" opacity={0.7} />
      {el.label && label(el.label, -amp - 40, 40, C.paper)}
    </g>,
  );
});

/** CRISPR scissors. snips = [fractions] when they close. */
registerElement('x014_scissors', (el, p, t, lt, sec) => {
  const s = (el.s ?? 160) / 160;
  let open = 1;
  for (const a of (el.snips ?? []) as number[]) { const d = (p - a) * sec; if (d > -0.25 && d < 0.35) open = Math.min(open, Math.abs(d < 0 ? d / 0.25 : d / 0.35)); }
  const ang = 8 + 22 * ez(open);
  const blade = (sg: number) => (
    <g transform={`rotate(${sg * ang})`}>
      <path d={`M0,0 L150,${-sg * 6} L150,${sg * 10} Z`} fill={mix(C.paper, C.cobalt, 0.2)} />
      <ellipse cx={-50} cy={sg * 22} rx={34} ry={24} fill="none" stroke={C.flamingo} strokeWidth={14} />
    </g>
  );
  return S(<g transform={`scale(${s}) rotate(${el.rot ?? 0})`}>{blade(1)}{blade(-1)}<circle r={9} fill={C.ink} />{el.label && <text x={40} y={-70} fontFamily="Fredoka" fontWeight={600} fontSize={34} fill={C.paper}>{el.label}</text>}</g>);
});

/** An egg (cell) with a nucleus; spark 0..1 shows sparks, spindle 0..1 grows a spindle, dim 0..1 fades the inside. */
registerElement('x014_egg', (el, p, t) => {
  const r = K(el, 'r', p, 170);
  const spark = K(el, 'spark', p, 0);
  const sp = K(el, 'spindle', p, 0);
  const dim = K(el, 'dim', p, 0);
  const nuc = K(el, 'nuc', p, 1);
  return S(
    <g>
      <circle r={r} fill={mix(C.lemon, C.paper, 0.6)} opacity={0.9} />
      <circle r={r} fill="none" stroke={C.paper} strokeWidth={10} opacity={0.8} />
      <circle cx={r * 0.25} cy={-r * 0.25} r={r * 0.75} fill={C.paper} opacity={0.12} />
      <g opacity={(1 - dim * 0.8) * nuc}>
        <circle r={r * 0.3} fill={C.grape} opacity={0.8} />
        {sp > 0 && <g opacity={ez(sp)}>
          {[-3, -2, -1, 0, 1, 2, 3].map((i) => <path key={i} d={`M${-r * 0.55 * sp},0 Q0,${i * r * 0.09} ${r * 0.55 * sp},0`} stroke={C.aqua} strokeWidth={4} fill="none" />)}
        </g>}
        {spark > 0 && Array.from({ length: 8 }, (_, i) => {
          const a = (i / 8) * Math.PI * 2 + t * 0.6;
          const k = (Math.sin(t * 6 + i * 1.7) + 1) / 2;
          return <circle key={i} cx={Math.cos(a) * r * 0.45} cy={Math.sin(a) * r * 0.45} r={6 + 6 * k} fill={C.lemon} opacity={spark * k} />;
        })}
      </g>
      {el.label && label(el.label, r + 60, 40, C.paper)}
    </g>,
  );
});

/** A book on a stand that tears into strips (tear 0..1) and then confetti (conf 0..1) that falls. */
registerElement('x014_book', (el, p, t) => {
  const tear = K(el, 'tear', p, 0);
  const conf = K(el, 'conf', p, 0);
  const strips = 6;
  const pieces: React.ReactNode[] = [];
  for (let i = 0; i < strips; i++) {
    const x = -150 + i * 50;
    const dx = (i - (strips - 1) / 2) * 30 * ez(tear);
    const rot = (rnd(i, 3) - 0.5) * 20 * ez(tear);
    if (conf < 1 && !(el.cover && tear < 0.02)) pieces.push(
      <g key={'s' + i} transform={`translate(${dx},${-20 * ez(tear) * rnd(i, 1)}) rotate(${rot},${x + 25},0)`} opacity={1 - ez(conf)}>
        <rect x={x} y={-110} width={50} height={220} fill={i % 2 ? C.paper : mix(C.paper, C.deep, 0.08)} />
        {[0, 1, 2, 3, 4].map((k) => <line key={k} x1={x + 8} y1={-80 + k * 36} x2={x + 42} y2={-80 + k * 36} stroke={GREY_D} strokeWidth={5} opacity={0.6} />)}
      </g>);
  }
  const conf_ = conf > 0 ? Array.from({ length: 70 }, (_, i) => {
    const x0 = (rnd(i, 1) - 0.5) * 320;
    const fall = conf * (260 + 380 * rnd(i, 2));
    const x = x0 + (rnd(i, 4) - 0.5) * 300 * conf + Math.sin(t * 2 + i) * 14 * conf;
    return <rect key={'c' + i} x={x} y={-100 + fall + (rnd(i, 3) - 0.5) * 180} width={12} height={9} fill={[C.paper, C.lemon, C.aqua, C.flamingo][i % 4]}
      transform={`rotate(${t * 90 * (rnd(i, 5) - 0.5) + i * 20},${x},${fall})`} opacity={ez(conf * 3) * (1 - c01((conf - 0.85) / 0.15) * 0.5)} />;
  }) : null;
  return S(<g>{tear < 0.02 && <rect x={-160} y={-118} width={320} height={236} rx={10} fill={el.cover ? FUR : C.flamingo} />}{pieces}{conf_}
    {el.cover && tear < 0.02 && <g transform="translate(0,10) scale(0.7)">{silhouette('mammoth', C.paper)}</g>}</g>);
});

/** Faceless animal silhouettes (no faces on props). kind: mammoth, elephant, horse, bison, reindeer, wolf, ibex, mouse, calf. */
function silhouette(kind: string, fill: string, step_ = 0): React.ReactNode {
  const leg = (x: number, ph: number, h = 70, w = 22) => <rect x={x - w / 2} y={0} width={w} height={h} rx={w / 2} fill={fill} transform={`rotate(${Math.sin(step_ + ph) * 10},${x},0)`} />;
  switch (kind) {
    case 'mammoth':
    case 'calf':
      return <g>
        {leg(-60, 0, 80, 30)}{leg(-20, Math.PI, 80, 30)}{leg(40, 0.5, 80, 30)}{leg(80, Math.PI + 0.5, 80, 30)}
        <path d="M-110,10 C-120,-90 -40,-130 30,-110 C70,-150 130,-120 130,-60 C130,-20 110,10 90,10Z" fill={fill} />
        <path d="M120,-60 C160,-40 150,30 130,60 L116,58 C128,30 128,-20 104,-40Z" fill={fill} />
        <path d="M108,-36 C124,24 200,24 194,-34" stroke={C.paper} strokeWidth={9} fill="none" strokeLinecap="round" opacity={kind === 'calf' ? 0 : 0.95} />
        <path d={'M-110,10' + zig(-110, 90, 10, 16, 18, 2).replace(/^ L[^ ]+/, '') + ' L90,0 L-110,0Z'} fill={fill} />
      </g>;
    case 'elephant':
      return <g>
        {leg(-60, 0, 80, 30)}{leg(-20, Math.PI, 80, 30)}{leg(40, 0.5, 80, 30)}{leg(80, Math.PI + 0.5, 80, 30)}
        <path d="M-110,10 C-120,-70 -40,-110 40,-100 C110,-100 130,-60 128,-20 C126,0 110,10 90,10Z" fill={fill} />
        <path d="M60,-90 C20,-80 20,-10 70,-10 C90,-30 90,-80 60,-90Z" fill={mix(fill, C.deep, 0.15)} />
        <path d="M120,-40 C160,-20 150,40 130,70 L116,68 C128,40 128,-10 104,-24Z" fill={fill} />
      </g>;
    case 'horse':
      return <g>{leg(-50, 0)}{leg(-20, Math.PI)}{leg(40, 0.5)}{leg(70, Math.PI + 0.5)}
        <path d="M-80,10 C-90,-50 -30,-60 40,-55 L80,-110 L110,-100 L90,-40 C95,0 85,10 70,10Z" fill={fill} /></g>;
    case 'bison':
      return <g>{leg(-50, 0, 60, 24)}{leg(-20, Math.PI, 60, 24)}{leg(40, 0.5, 60, 24)}{leg(70, Math.PI + 0.5, 60, 24)}
        <path d="M-90,10 C-100,-40 -40,-60 0,-50 C20,-100 90,-100 110,-50 C120,-20 110,10 90,10Z" fill={fill} /></g>;
    case 'reindeer':
      return <g>{leg(-50, 0)}{leg(-20, Math.PI)}{leg(40, 0.5)}{leg(70, Math.PI + 0.5)}
        <path d="M-80,10 C-90,-40 -30,-50 40,-45 L70,-90 L100,-80 L84,-30 C90,0 85,10 70,10Z" fill={fill} />
        <path d="M80,-88 l-10,-40 m10,40 l20,-36 m-26,0 l-14,-10 m28,0 l14,-14" stroke={fill} strokeWidth={7} fill="none" strokeLinecap="round" /></g>;
    case 'ibex':
      return <g>{leg(-40, 0, 60, 16)}{leg(-15, Math.PI, 60, 16)}{leg(30, 0.5, 60, 16)}{leg(55, Math.PI + 0.5, 60, 16)}
        <path d="M-60,10 C-70,-40 -20,-45 40,-40 L60,-80 L86,-70 L70,-25 C74,0 66,10 56,10Z" fill={fill} />
        <path d="M66,-80 C60,-140 20,-150 10,-110" stroke={fill} strokeWidth={9} fill="none" strokeLinecap="round" /></g>;
    default:
      return <circle r={40} fill={fill} />;
  }
}

/** A walking faceless animal. kind, s (scale), color, walk (0 = standing, 1 = walking), flip. */
registerElement('x014_animal', (el, p, t) => {
  const s = kf(el.s, p, 1);
  const walk = K(el, 'walk', p, 0);
  const st = t * 6 * walk + (el.seed ?? 0);
  const bob = Math.abs(Math.sin(st)) * 4 * walk;
  return S(<g transform={`translate(0,${-bob}) scale(${(el.flip ? -1 : 1) * s},${s})`}>{silhouette(el.kind ?? 'mammoth', TONES[el.color] ?? col(el.color ?? FUR), st)}</g>);
});

/** Simple map. view: 'north' (Europe, Asia, North America with a cold grassland band) or 'arctic' (Siberia with Wrangel Island) or 'pyrenees'.
 *  steppe 0..1 shrinks the pale grassland; forest 0..1 spreads green; pin [x, y] with a label. */
registerElement('x014_map', (el, p, t, lt) => {
  const view = el.view ?? 'north';
  const steppe = K(el, 'steppe', p, 1);
  const forest = K(el, 'forest', p, 0);
  const pin = K(el, 'pin', p, 0);
  const land = mix(C.grid, C.aqua, 0.18);
  const o = 1;
  const P = (d: string, f: string, op = 1) => <path d={d} fill={f} opacity={op} />;
  if (view === 'north') {
    const eurasia = 'M-200,-160 C-120,-260 300,-300 620,-220 C720,-180 700,-60 620,-20 C520,40 380,80 300,40 C200,120 80,60 40,0 C-20,60 -120,40 -160,-20 C-220,-60 -260,-110 -200,-160Z';
    const namer = 'M-760,-200 C-640,-280 -420,-260 -360,-180 C-320,-120 -380,-40 -440,0 C-500,60 -560,120 -600,80 C-660,20 -720,-40 -780,-100 C-800,-140 -790,-180 -760,-200Z';
    return S(<g opacity={o}>
      <rect x={-900} y={-380} width={1800} height={620} rx={40} fill={mix(C.navy, C.cobalt, 0.25)} />
      {P(eurasia, land)}{P(namer, land)}
      <g opacity={0.85 * steppe}>
        <ellipse cx={220} cy={-150} rx={420 * (0.3 + 0.7 * steppe)} ry={70 * (0.4 + 0.6 * steppe)} fill={mix(C.paper, C.lemon, 0.3)} />
        <ellipse cx={-560} cy={-150} rx={160 * (0.3 + 0.7 * steppe)} ry={50 * (0.4 + 0.6 * steppe)} fill={mix(C.paper, C.lemon, 0.3)} />
      </g>
      {forest > 0 && Array.from({ length: 40 }, (_, i) => {
        const x = -700 + rnd(i, 1) * 1300;
        const y = -60 + rnd(i, 2) * 120 - (i % 3) * 40 * forest;
        const k = c01(forest * 1.4 - rnd(i, 3) * 0.4);
        return k > 0 && <path key={i} d={`M${x},${y - 30 * k} L${x - 14 * k},${y} L${x + 14 * k},${y}Z`} fill={GREEN} />;
      })}
      {el.labels !== false && <>
        <text x={-560} y={-300} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={30} fill={C.paper} opacity={0.7}>North America</text>
        <text x={240} y={-290} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={30} fill={C.paper} opacity={0.7}>Europe and Asia</text>
      </>}
    </g>);
  }
  if (view === 'arctic') {
    return S(<g opacity={o}>
      <rect x={-900} y={-420} width={1800} height={760} rx={40} fill={mix(C.navy, C.cobalt, 0.3)} />
      {P('M-900,120 C-600,40 -300,90 0,60 C300,30 600,80 900,40 L900,340 L-900,340Z', land)}
      {P('M180,-160 C220,-200 320,-200 360,-170 C380,-140 330,-110 270,-112 C220,-114 160,-130 180,-160Z', mix(C.paper, C.navy, 0.15))}
      <text x={-500} y={240} fontFamily="Inter" fontWeight={600} fontSize={34} fill={C.paper} opacity={0.75}>Siberia</text>
      <text x={-560} y={-300} fontFamily="Inter" fontWeight={600} fontSize={34} fill={C.paper} opacity={0.6}>Arctic Ocean</text>
      {pin > 0 && <g transform={`translate(270,${-158 - 20 * (1 - ez(pin))})`} opacity={ez(pin)}>
        <path d="M0,0 C-26,-30 -30,-60 0,-74 C30,-60 26,-30 0,0Z" fill={C.flamingo} /><circle cy={-50} r={10} fill={C.paper} />
        <text x={0} y={-96} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={44} fill={C.paper}>Wrangel Island</text>
      </g>}
    </g>);
  }
  // pyrenees: Spain and France with a mountain line
  return S(<g opacity={o}>
    <rect x={-900} y={-420} width={1800} height={760} rx={40} fill={mix(C.navy, C.cobalt, 0.3)} />
    {P('M-700,-300 C-300,-380 300,-360 700,-300 L760,300 C300,340 -300,340 -760,300Z', land)}
    {Array.from({ length: 9 }, (_, i) => <path key={i} d={`M${-420 + i * 100},-40 l50,-80 l50,80Z`} fill={mix(C.paper, C.navy, 0.2 + 0.1 * (i % 2))} />)}
    <text x={0} y={-180} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={34} fill={C.paper} opacity={0.7}>France</text>
    <text x={0} y={140} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={34} fill={C.paper} opacity={0.7}>Spain</text>
    <text x={460} y={-60} fontFamily="Fredoka" fontWeight={600} fontSize={40} fill={C.lemon}>Pyrenees</text>
  </g>);
});

/** Two tubes with oxygen dots flowing; slow 0..1 slows the second tube. Snow falls when snow > 0. */
registerElement('x014_tubes', (el, p, t, lt) => {
  const slow = K(el, 'slow', p, 0);
  const tube = (y: number, name: string, speed: number, c: string) => (
    <g transform={`translate(0,${y})`}>
      <rect x={-420} y={-40} width={840} height={80} rx={40} fill={ICE} opacity={0.18} stroke={C.paper} strokeWidth={5} />
      {Array.from({ length: 12 }, (_, i) => {
        const x = -400 + (((i * 70 + t * 160 * speed) % 840) + 840) % 840;
        return <circle key={i} cx={x} cy={Math.sin(i * 2.1) * 14} r={14} fill={C.red} opacity={0.9} />;
      })}
      <text x={-450} y={14} textAnchor="end" fontFamily="Fredoka" fontWeight={600} fontSize={40} fill={c}>{name}</text>
    </g>
  );
  return S(<g >{tube(-90, 'Mammoth', 1, FUR_L)}{tube(90, 'Elephant', 1 - 0.8 * slow, GREY)}</g>);
});

/** Square grid of n cells (cols per row); `hi` cells from the end in a second colour; `fade` count of cells dimmed from the end. */
registerElement('x014_grid', (el, p, t, lt) => {
  const n = el.n ?? 100;
  const cols = el.cols ?? 10;
  const cell = el.cell ?? 40;
  const gap = el.gap ?? 6;
  const shown = Math.min(n, Math.floor(c01(lt / (el.secs ?? 1.2)) * n + 0.5));
  const hi = Math.round(K(el, 'hi', p, 0));
  const fade = K(el, 'fade', p, 0);
  const rows = Math.ceil(n / cols);
  const W = cols * (cell + gap) - gap;
  const Hh = rows * (cell + gap) - gap;
  const c0 = col(el.color ?? 'aqua');
  const c1 = col(el.hiColor ?? 'flamingo');
  return S(<g>{Array.from({ length: shown }, (_, i) => {
    const r = Math.floor(i / cols); const c = i % cols;
    const fromEnd = n - 1 - i;
    const isHi = fromEnd < hi;
    const dim = c01(fade - fromEnd);
    return el.round
      ? <circle key={i} cx={-W / 2 + c * (cell + gap) + cell / 2} cy={-Hh / 2 + r * (cell + gap) + cell / 2} r={cell / 2} fill={isHi ? c1 : c0} opacity={1 - 0.85 * ez(dim)} />
      : <rect key={i} x={-W / 2 + c * (cell + gap)} y={-Hh / 2 + r * (cell + gap)} width={cell} height={cell} rx={cell * 0.2} fill={isHi ? c1 : c0} opacity={1 - 0.85 * ez(dim)} />;
  })}</g>);
});

/** One square zoomed in: thousands of tiny dots, a few light up (lit 0..1). */
registerElement('x014_dots', (el, p, t, lt) => {
  const lit = K(el, 'lit', p, 0);
  const w = el.w ?? 560;
  const icons = ['hair', 'fat', 'ear', 'snow'];
  const spots = [[-150, -110], [140, -60], [-60, 120], [170, 140]];
  return S(<g >
    <rect x={-w / 2} y={-w / 2} width={w} height={w} rx={30} fill={C.flamingo} opacity={0.25} stroke={C.flamingo} strokeWidth={6} />
    {Array.from({ length: 420 }, (_, i) => <circle key={i} cx={(rnd(i, 1) - 0.5) * (w - 30)} cy={(rnd(i, 2) - 0.5) * (w - 30)} r={3} fill={C.paper} opacity={0.4} />)}
    {spots.map(([x, y], i) => {
      const k = c01(lit * 4 - i);
      return k > 0 && <g key={i} transform={`translate(${x},${y}) scale(${ez(k)})`}>
        <circle r={44} fill={C.lemon} opacity={0.25 + 0.1 * Math.sin(t * 4 + i)} /><circle r={30} fill={C.lemon} />
        <text y={10} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={22} fill={C.ink}>{icons[i]}</text>
      </g>;
    })}
  </g>);
});

/** Five-step track. active (keyframed number 0..5) lights steps; labels. */
registerElement('x014_steps', (el, p, t, lt) => {
  const items: string[] = el.items ?? ['Compare', 'Cells', 'Edit', 'Embryo', 'Pregnancy'];
  const act = K(el, 'active', p, 0);
  const gap = el.gap ?? 330;
  return S(<g >
    <line x1={-gap * 2} y1={0} x2={gap * 2} y2={0} stroke={C.grid} strokeWidth={10} strokeLinecap="round" />
    <line x1={-gap * 2} y1={0} x2={-gap * 2 + gap * Math.max(0, act - 1)} y2={0} stroke={C.lemon} strokeWidth={10} strokeLinecap="round" />
    {items.map((s, i) => {
      const k = c01(act - i);
      return <g key={i} transform={`translate(${(i - 2) * gap},0)`}>
        <circle r={36 + 6 * ez(k)} fill={mix(C.grid, C.lemon, ez(k))} stroke={C.paper} strokeWidth={4} />
        <text y={12} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={34} fill={mix(C.paper, C.ink, ez(k))}>{i + 1}</text>
        <text y={84} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={34} fill={mix(C.paper, C.lemon, ez(k))} opacity={0.6 + 0.4 * k}>{s}</text>
      </g>;
    })}
  </g>);
});

/** A cell that splits into many coloured shapes (split 0..1). Or a ball of cells (ball 0..1). */
registerElement('x014_cells', (el, p, t) => {
  const split = K(el, 'split', p, 0);
  const ball = K(el, 'ball', p, 0);
  if (ball > 0) {
    return S(<g transform={`scale(${0.3 + 0.7 * ez(ball)})`}>{Array.from({ length: 13 }, (_, i) => {
      const a = i * 2.4; const r = i === 0 ? 0 : 40 + 18 * (i % 3);
      return <circle key={i} cx={Math.cos(a) * r} cy={Math.sin(a) * r} r={34} fill={mix(C.flamingo, C.paper, 0.4)} stroke={C.paper} strokeWidth={3} />;
    })}</g>);
  }
  const kids = ['heart', 'skin', 'hair', 'bone', 'blood'];
  const cc = [C.red, C.tangerine, C.lemon, C.paper, C.flamingo];
  return S(<g>
    <circle r={90 * (1 - 0.6 * ez(split))} fill={C.aqua} opacity={0.9 - 0.5 * split} /><circle r={30 * (1 - 0.6 * ez(split))} fill={C.grape} />
    {split > 0 && kids.map((k, i) => {
      const a = (i / 5) * Math.PI * 2 - Math.PI / 2; const d = 190 * ez(split);
      return <g key={k} transform={`translate(${Math.cos(a) * d},${Math.sin(a) * d}) scale(${ez(split)})`}>
        <circle r={46} fill={cc[i]} /><text y={80} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={30} fill={C.paper}>{k}</text>
      </g>;
    })}
  </g>);
});

/** Glass tank outline (artificial womb) with a stamp. stamp 0..1. */
registerElement('x014_womb', (el, p, t, lt) => {
  const st = K(el, 'stamp', p, 0);
  return S(<g >
    <rect x={-160} y={-200} width={320} height={380} rx={60} fill={ICE} opacity={0.12} stroke={C.paper} strokeWidth={6} strokeDasharray="22 16" />
    <rect x={-180} y={170} width={360} height={40} rx={14} fill={GREY_D} />
    {[0, 1, 2].map((i) => <circle key={i} cx={-60 + i * 60} cy={120 - ((t * 30 + i * 40) % 260)} r={8} fill={C.paper} opacity={0.35} />)}
    {st > 0 && <g transform={`rotate(-10) scale(${1 + 0.4 * (1 - ez(st))})`} opacity={ez(st)}>
      <rect x={-170} y={-40} width={340} height={80} rx={14} fill="none" stroke={C.red} strokeWidth={8} />
      <text y={16} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={44} fill={C.red}>Not built yet</text>
    </g>}
  </g>);
});

/** Slider from Elephant to Mammoth. pos 0..1 (handle), ticks fade with tickFade 0..1. */
registerElement('x014_slider', (el, p, t, lt) => {
  const pos = K(el, 'pos', p, 0);
  const tf = K(el, 'tickFade', p, 0);
  const w = el.w ?? 1200;
  const ticks: [number, string][] = el.ticks ?? [[0.2, '20 edits'], [0.5, '100'], [0.85, '1,000']];
  return S(<g >
    <rect x={-w / 2} y={-14} width={w} height={28} rx={14} fill={C.grid} stroke={C.paper} strokeWidth={3} />
    <rect x={-w / 2} y={-14} width={Math.max(28, w * pos)} height={28} rx={14} fill={FUR_L} />
    {ticks.map(([f, s], i) => <g key={i} opacity={1 - ez(tf)}><line x1={-w / 2 + w * f} y1={-34} x2={-w / 2 + w * f} y2={34} stroke={C.paper} strokeWidth={4} /><text x={-w / 2 + w * f} y={76} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={30} fill={C.paper}>{s}</text></g>)}
    <circle cx={-w / 2 + w * pos} r={30} fill={C.lemon} stroke={C.paper} strokeWidth={5} />
    <text x={-w / 2 - 30} y={12} textAnchor="end" fontFamily="Fredoka" fontWeight={600} fontSize={44} fill={GREY}>Elephant</text>
    <text x={w / 2 + 30} y={12} fontFamily="Fredoka" fontWeight={600} fontSize={44} fill={FUR_L}>Mammoth</text>
  </g>);
});

/** Scorecard: rows [[tag, text]], built one by one: on (keyframed count). */
registerElement('x014_score', (el, p, t) => {
  const rows: [string, string][] = el.rows ?? [];
  const on = K(el, 'on', p, 0);
  const tagc: Record<string, string> = { FACT: C.aqua, ESTIMATE: C.lemon, UNKNOWN: C.grape, SPECULATION: C.flamingo };
  const gap = el.gap ?? 104;
  return S(<g>{rows.map(([tag, s], i) => {
    const k = c01(on - i);
    if (k <= 0) return null;
    const y = (i - (rows.length - 1) / 2) * gap;
    return <g key={i} transform={`translate(${(1 - ez(k)) * 40},${y})`} opacity={ez(k)}>
      <rect x={-760} y={-40} width={1520} height={80} rx={20} fill={C.grid} />
      <rect x={-740} y={-26} width={250} height={52} rx={26} fill={tagc[tag] ?? C.paper} />
      <text x={-615} y={11} textAnchor="middle" fontFamily="Inter" fontWeight={700} fontSize={26} fill={C.ink}>{tag}</text>
      <text x={-460} y={12} fontFamily="Inter" fontWeight={600} fontSize={34} fill={C.paper}>{s}</text>
    </g>;
  })}</g>);
});

/** Balance scale with labels; tilt keyframed degrees (+ = right side down). */
registerElement('x014_balance', (el, p, t, lt) => {
  const tilt = K(el, 'tilt', p, 0) + Math.sin(t * 1.3) * 0.8;
  const a = (tilt * Math.PI) / 180;
  const arm = el.arm ?? 300;
  const pan = (s: number, txt: string, c: string) => {
    const x = s * arm * Math.cos(a); const y = s * arm * Math.sin(a);
    return <g transform={`translate(${x},${y})`}>
      <line x1={0} y1={0} x2={-60} y2={110} stroke={C.paper} strokeWidth={4} /><line x1={0} y1={0} x2={60} y2={110} stroke={C.paper} strokeWidth={4} />
      <path d="M-90,110 Q0,150 90,110Z" fill={C.paper} />
      <text y={200} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={40} fill={c}>{txt}</text>
    </g>;
  };
  return S(<g >
    <rect x={-10} y={0} width={20} height={300} fill={GREY_D} /><rect x={-90} y={290} width={180} height={24} rx={10} fill={GREY_D} />
    <g transform={`rotate(${tilt})`}><rect x={-arm} y={-8} width={arm * 2} height={16} rx={8} fill={C.paper} /></g>
    <circle r={16} fill={C.lemon} />
    {pan(-1, el.left ?? '', col(el.lc ?? 'aqua'))}{pan(1, el.right ?? '', col(el.rc ?? 'flamingo'))}
  </g>);
});

/** Two-track BC timeline. tracks: [{label, from, to, color, at}], years BCE negative numbers, range -3500..-1500. glow 0..1 marks the overlap. */
registerElement('x014_bctime', (el, p, t, lt, sec) => {
  const a0 = el.from ?? -3500; const a1 = el.to ?? -1500;
  const w = el.w ?? 1500;
  const X = (y: number) => -w / 2 + ((y - a0) / (a1 - a0)) * w;
  const tracks: any[] = el.tracks ?? [];
  const glow = K(el, 'glow', p, 0);
  return S(<g >
    <line x1={-w / 2} y1={0} x2={w / 2} y2={0} stroke={C.paper} strokeWidth={5} opacity={0.5} />
    {Array.from({ length: Math.floor((a1 - a0) / 500) + 1 }, (_, i) => {
      const y = a0 + i * 500;
      return <g key={i}><line x1={X(y)} y1={-10} x2={X(y)} y2={10} stroke={C.paper} strokeWidth={3} opacity={0.5} />
        <text x={X(y)} y={46} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={26} fill={C.paper} opacity={0.6}>{`${-y} BC`}</text></g>;
    })}
    {tracks.map((tr, i) => {
      const k = c01(((p - (tr.at ?? 0)) * sec) / 1.0);
      if (k <= 0) return null;
      const y = -90 - i * 110;
      const x0 = X(Math.max(a0, tr.from)); const x1 = X(Math.min(a1, tr.to));
      return <g key={i}>
        <rect x={x0} y={y - 20} width={Math.max(40, (x1 - x0) * ez(k))} height={40} rx={20} fill={col(tr.color)} />
        <text x={x0} y={y - 36} fontFamily="Fredoka" fontWeight={600} fontSize={36} fill={col(tr.color)} opacity={ez(k)}>{tr.label}</text>
      </g>;
    })}
    {glow > 0 && <rect x={X(el.gx0 ?? -2600)} y={-260} width={X(el.gx1 ?? -2500) - X(el.gx0 ?? -2600)} height={280} rx={16} fill={C.lemon} opacity={0.22 * ez(glow) * (0.8 + 0.2 * Math.sin(t * 4))} />}
  </g>);
});

/** Gauge 0..100 % with a needle (v keyframed 0..1) and a label. */
registerElement('x014_gauge', (el, p, t, lt) => {
  const v = K(el, 'v', p, 0);
  const r = el.r ?? 260;
  const arc = (f: number) => { const a = Math.PI * (1 - f); return [Math.cos(a) * r, -Math.sin(a) * r]; };
  const [ex, ey] = arc(v);
  return S(<g >
    <path d={`M${-r},0 A${r},${r} 0 0 1 ${r},0`} fill="none" stroke={C.grid} strokeWidth={40} strokeLinecap="round" />
    <path d={`M${-r},0 A${r},${r} 0 0 1 ${ex},${ey}`} fill="none" stroke={C.aqua} strokeWidth={40} strokeLinecap="round" />
    <line x1={0} y1={0} x2={ex * 0.85} y2={ey * 0.85} stroke={C.paper} strokeWidth={10} strokeLinecap="round" /><circle r={18} fill={C.paper} />
    <text y={90} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={80} fill={C.aqua}>{`${Math.round(v * 100)}%`}</text>
    {el.label && <text y={150} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={32} fill={C.paper}>{el.label}</text>}
  </g>);
});

/** Ground cross-section: snow (1 fluffy .. 0 packed), cold 0..1 (soil turns colder), gas 0..1 (puffs rise), warm 0..1 (warm arrows). */
registerElement('x014_ground', (el, p, t, lt) => {
  const snow = K(el, 'snow', p, 1);
  const cold = K(el, 'cold', p, 0);
  const gas = K(el, 'gas', p, 0);
  const warm = K(el, 'warm', p, 0);
  const w = el.w ?? 1600;
  const sh = 40 + 90 * snow;
  const soil = mix(SOIL, mix(C.cobalt, C.deep, 0.4), cold);
  return S(<g >
    <rect x={-w / 2} y={0} width={w} height={340} rx={24} fill={soil} />
    <rect x={-w / 2} y={120} width={w} height={220} rx={24} fill={mix(soil, ICE, 0.25 + 0.2 * cold)} />
    <text x={-w / 2 + 30} y={320} fontFamily="Inter" fontWeight={600} fontSize={30} fill={C.paper} opacity={0.8}>Permafrost (frozen ground)</text>
    {Array.from({ length: 26 }, (_, i) => <ellipse key={i} cx={-w / 2 + 60 + rnd(i, 1) * (w - 120)} cy={150 + rnd(i, 2) * 140} rx={18} ry={9} fill={C.deep} opacity={0.6} />)}
    <path d={`M${-w / 2},0 L${-w / 2},${-sh} ` + Array.from({ length: 16 }, (_, i) => `Q${-w / 2 + i * (w / 16) + w / 32},${-sh - 22 * snow} ${-w / 2 + (i + 1) * (w / 16)},${-sh}`).join(' ') + ` L${w / 2},0Z`}
      fill={C.paper} opacity={0.95} />
    {snow > 0.5 && <text x={w / 2 - 30} y={-sh / 2 + 12} textAnchor="end" fontFamily="Inter" fontWeight={600} fontSize={30} fill={C.ink} opacity={ez((snow - 0.5) * 2)}>Fluffy snow: a warm blanket</text>}
    {snow < 0.5 && <text x={w / 2 - 30} y={-sh / 2 + 10} textAnchor="end" fontFamily="Inter" fontWeight={600} fontSize={26} fill={C.ink} opacity={ez((0.5 - snow) * 2)}>Packed snow: a worse blanket</text>}
    {warm > 0 && [-500, -150, 200, 550].map((x, i) => <g key={i} opacity={ez(warm)} transform={`translate(${x},${-260 + ((t * 40 + i * 30) % 60)})`}>
      <path d="M0,0 L0,90 M-20,70 L0,95 L20,70" stroke={C.tangerine} strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" /></g>)}
    {gas > 0 && Array.from({ length: 10 }, (_, i) => {
      const x = -w / 2 + 120 + rnd(i, 5) * (w - 240);
      const y = 120 - ((t * 50 + rnd(i, 6) * 400) % 420);
      return <circle key={i} cx={x + Math.sin(t + i) * 10} cy={y} r={20 + 10 * rnd(i, 7)} fill={GREY} opacity={0.55 * ez(gas) * c01((y + 300) / 300)} />;
    })}
  </g>);
});

/** Wooden park gate with a sign. */
registerElement('x014_gate', (el, p, t, lt) => S(
  <g >
    {[-1, 1].map((s) => <rect key={s} x={s * 300 - 16} y={-340} width={32} height={340} rx={8} fill={FUR_L} />)}
    <rect x={-340} y={-360} width={680} height={90} rx={16} fill={FUR} />
    <text y={-300} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={52} fill={C.paper}>Pleistocene Park</text>
  </g>,
));

/** Population line: below 10, up to ~300, flat, then down to zero. draw 0..1, marks 0..1 (red mutation marks). */
registerElement('x014_popline', (el, p, t, lt) => {
  const d = K(el, 'draw', p, 1);
  const mk = K(el, 'marks', p, 0);
  const w = el.w ?? 1300; const h = el.h ?? 420;
  const pts: [number, number][] = [[0, 0.03], [0.1, 0.3], [0.18, 0.9], [0.3, 1], [0.5, 0.97], [0.7, 1], [0.85, 0.95], [0.93, 0.6], [1, 0]];
  const P = pts.map(([x, y]) => [-w / 2 + x * w, h / 2 - y * h * 0.9] as [number, number]);
  const path = P.map(([x, y], i) => `${i ? 'L' : 'M'}${x.toFixed(1)},${y.toFixed(1)}`).join(' ');
  return S(<g >
    <line x1={-w / 2} y1={h / 2} x2={w / 2} y2={h / 2} stroke={C.paper} strokeWidth={4} opacity={0.5} />
    <path d={path} stroke={C.aqua} strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" strokeDasharray={`${w * 1.6 * d} 9999`} />
    {Array.from({ length: 16 }, (_, i) => {
      const f = 0.2 + (i / 16) * 0.72; const k = c01(mk * 16 - i);
      const x = -w / 2 + f * w; const y = h / 2 - h * 0.9 - 40 - (i % 3) * 22;
      return k > 0 && <g key={i} transform={`translate(${x},${y}) scale(${ez(k)})`}><path d="M-10,-10 L10,10 M10,-10 L-10,10" stroke={C.red} strokeWidth={6} strokeLinecap="round" /></g>;
    })}
    <text x={-w / 2} y={h / 2 + 50} fontFamily="Inter" fontWeight={600} fontSize={28} fill={C.paper} opacity={0.75}>fewer than 10</text>
    <text x={-w / 2 + 0.3 * w} y={h / 2 - h * 0.9 - 110} fontFamily="Inter" fontWeight={600} fontSize={28} fill={C.paper} opacity={0.75 * c01(d * 3)}>about 300</text>
    <text x={w / 2} y={h / 2 + 50} textAnchor="end" fontFamily="Inter" fontWeight={600} fontSize={28} fill={C.paper} opacity={0.75 * c01(d * 2 - 1)}>about 4,000 years ago: gone</text>
  </g>);
});

/** Generic screen frame (cinema), no film imagery. */
registerElement('x014_screen', (el, p, t, lt) => S(
  <g >
    <rect x={-560} y={-300} width={1120} height={560} rx={24} fill={C.deep} stroke={GREY_D} strokeWidth={14} />
    <rect x={-540} y={-280} width={1080} height={520} rx={14} fill={mix(C.navy, C.cobalt, 0.2)} />
  </g>,
));

/** A newspaper-style card (no masthead). */
registerElement('x014_news', (el, p, t, lt) => S(
  <g  transform={`rotate(${el.rot ?? -3})`}>
    <rect x={-330} y={-220} width={660} height={440} rx={14} fill={C.paper} />
    <text x={0} y={-150} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={46} fill={C.ink}>{el.head ?? 'Investigation'}</text>
    <text x={0} y={-100} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={28} fill={GREY_D}>{el.sub ?? ''}</text>
    {[0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={-280} y={-60 + i * 44} width={i % 3 === 2 ? 380 : 560} height={14} rx={7} fill={GREY} opacity={0.7} />)}
  </g>,
));

/** Shield over a young elephant (vaccine). */
registerElement('x014_shield', (el, p, t, lt) => S(
  <g opacity={(0.85 + 0.15 * Math.sin(t * 3))}>
    <path d="M0,-170 L150,-110 C150,40 80,130 0,170 C-80,130 -150,40 -150,-110Z" fill={C.aqua} opacity={0.2} stroke={C.aqua} strokeWidth={8} />
    <path d="M-40,0 L-10,30 L50,-40" stroke={C.aqua} strokeWidth={14} fill="none" strokeLinecap="round" strokeLinejoin="round" />
  </g>,
));

/** Spotlight cone from top. */
registerElement('x014_spot', (el, p, t, lt) => S(
  <g opacity={K(el, 'o', p, 1)}>
    <path d={`M-40,-700 L40,-700 L${el.w ?? 260},0 L${-(el.w ?? 260)},0Z`} fill={C.lemon} opacity={0.13} />
    <ellipse cx={0} cy={0} rx={el.w ?? 260} ry={40} fill={C.lemon} opacity={0.18} />
  </g>,
));

/** Vial of cells. */
registerElement('x014_vial', (el, p, t, lt) => S(
  <g >
    <rect x={-24} y={-90} width={48} height={110} rx={20} fill={ICE} opacity={0.3} stroke={C.paper} strokeWidth={4} />
    <rect x={-20} y={-30} width={40} height={46} rx={16} fill={C.aqua} opacity={0.7} />
    <rect x={-30} y={-108} width={60} height={24} rx={8} fill={C.flamingo} />
    {el.label && <text y={60} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={26} fill={C.paper}>{el.label}</text>}
  </g>,
));

/** Glossy glass tile that shows chromosome pairs (n keyframed 0..28). */
registerElement('x014_chromo', (el, p, t, lt) => {
  const n = Math.round(K(el, 'n', p, 0));
  const glass = K(el, 'glass', p, 1);
  return S(<g >
    <rect x={-330} y={-230} width={660} height={460} rx={30} fill={mix(FUR_L, ICE, glass)} opacity={0.35 + 0.25 * glass} stroke={C.paper} strokeWidth={5} />
    <path d="M-300,-200 L-120,-200 L-280,40Z" fill={C.paper} opacity={0.18 * glass} />
    {Array.from({ length: n }, (_, i) => {
      const r = Math.floor(i / 7); const c = i % 7;
      const x = -250 + c * 83; const y = -150 + r * 100;
      return <g key={i} transform={`translate(${x},${y})`}>
        <rect x={-18} y={-34} width={14} height={68} rx={7} fill={[C.flamingo, C.lemon, C.aqua, C.grape][i % 4]} />
        <rect x={4} y={-34} width={14} height={68} rx={7} fill={[C.flamingo, C.lemon, C.aqua, C.grape][i % 4]} />
      </g>;
    })}
  </g>);
});

/** Molar tooth. */
registerElement('x014_tooth', (el, p, t, lt) => S(
  <g  transform={`scale(${(el.s ?? 200) / 200})`}>
    <path d="M-90,-80 C-90,-130 -40,-120 0,-100 C40,-120 90,-130 90,-80 C95,-20 70,20 60,60 C50,110 40,130 25,120 C10,110 15,60 0,60 C-15,60 -10,110 -25,120 C-40,130 -50,110 -60,60 C-70,20 -95,-20 -90,-80Z" fill={mix(C.paper, C.tangerine, 0.15)} />
    <path d="M-60,-70 C-40,-90 -20,-80 -10,-70" stroke={mix(C.paper, C.deep, 0.2)} strokeWidth={6} fill="none" strokeLinecap="round" />
  </g>,
));

/** A soft red cross over something (not allowed / does not work). k 0..1. */
registerElement('x014_cross', (el, p) => {
  const k = K(el, 'k', p, 1); const s = el.s ?? 80;
  return S(<g opacity={ez(k)} transform={`scale(${0.8 + 0.2 * ez(k)})`}><path d={`M${-s},${-s} L${s},${s} M${s},${-s} L${-s},${s}`} stroke={C.red} strokeWidth={16} strokeLinecap="round" /></g>);
});

/** Tiny embryo icons that fade one by one (lost 0..n). */
registerElement('x014_embryos', (el, p, t, lt) => {
  const n = el.n ?? 8; const lost = K(el, 'lost', p, 0);
  return S(<g >{Array.from({ length: n }, (_, i) => {
    const f = c01(lost - (n - 1 - i));
    return <g key={i} transform={`translate(${(i - (n - 1) / 2) * 70},${Math.sin(t * 2 + i) * 4})`} opacity={1 - 0.85 * ez(f)}>
      <circle r={24} fill={mix(C.flamingo, C.paper, 0.4)} /><circle cx={-6} cy={-6} r={8} fill={C.paper} opacity={0.5} /></g>;
  })}</g>);
});

/** Small room outline (lab room) for the lonely calf. */
registerElement('x014_room', (el, p, t, lt) => S(
  <g >
    <rect x={-300} y={-360} width={600} height={400} rx={20} fill={mix(C.navy, C.grid, 0.6)} stroke={GREY_D} strokeWidth={10} />
    <rect x={120} y={-300} width={120} height={90} rx={10} fill={ICE} opacity={0.2} />
    <line x1={-300} y1={40} x2={300} y2={40} stroke={GREY_D} strokeWidth={10} />
  </g>,
));

/** A lab crate / nest box that small cast climb out of. */
registerElement('x014_box', (el, p, t, lt) => {
  const w = el.w ?? 300; const h = el.h ?? 170;
  return S(<g >
    <rect x={-w / 2} y={-h} width={w} height={h} rx={16} fill={mix(C.tangerine, C.paper, 0.35)} />
    <rect x={-w / 2} y={-h} width={w} height={26} rx={12} fill={mix(C.tangerine, C.deep, 0.25)} />
    {[0.25, 0.5, 0.75].map((f, i) => <circle key={i} cx={-w / 2 + w * f} cy={-h * 0.45} r={12} fill={mix(C.tangerine, C.deep, 0.45)} />)}
    {el.label && <text x={0} y={-h * 0.12} textAnchor="middle" fontFamily="Inter" fontWeight={700} fontSize={26} fill={C.ink}>{el.label}</text>}
  </g>);
});

/** Wavy heat lines rising from a point (k 0..1 strength). */
registerElement('x014_heat', (el, p, t) => {
  const k = K(el, 'k', p, 0);
  if (k <= 0) return null;
  return S(<g opacity={ez(k)}>{[0, 1, 2].map((i) => {
    const ph = ((t * 0.7 + i / 3) % 1);
    const y = -ph * 120;
    return <path key={i} d={`M${(i - 1) * 26},${y} q10,-14 0,-28 q-10,-14 0,-28`} stroke={C.tangerine} strokeWidth={7} fill="none" strokeLinecap="round" opacity={Math.sin(Math.PI * ph)} />;
  })}</g>);
});

/** Thermometer; v 0..1 is the level. */
registerElement('x014_thermo', (el, p, t, lt) => {
  const v = K(el, 'v', p, 0.3);
  return S(<g >
    <rect x={-26} y={-260} width={52} height={280} rx={26} fill={C.grid} stroke={C.paper} strokeWidth={6} />
    <circle cy={40} r={46} fill={C.aqua} stroke={C.paper} strokeWidth={6} />
    <rect x={-12} y={20 - 260 * v} width={24} height={260 * v} rx={12} fill={C.aqua} />
    {[0, 1, 2, 3].map((i) => <line key={i} x1={30} y1={-220 + i * 60} x2={50} y2={-220 + i * 60} stroke={C.paper} strokeWidth={4} opacity={0.6} />)}
  </g>);
});

/** Giant pencil with an eraser; rot keyframed degrees, rub 0..1 wiggles it. */
registerElement('x014_pencil', (el, p, t) => {
  const rot = K(el, 'rot', p, -30) + Math.sin(t * 14) * 6 * K(el, 'rub', p, 0);
  return S(<g transform={`rotate(${rot})`}>
    <rect x={-22} y={-200} width={44} height={300} fill={C.lemon} />
    <rect x={-22} y={-200} width={14} height={300} fill={mix(C.lemon, C.deep, 0.15)} />
    <path d="M-22,100 L22,100 L0,150Z" fill={mix(C.tangerine, C.paper, 0.5)} /><path d="M-7,128 L7,128 L0,150Z" fill={C.ink} />
    <rect x={-24} y={-236} width={48} height={40} fill={GREY} /><rect x={-22} y={-280} width={44} height={48} rx={14} fill={C.flamingo} />
  </g>);
});

/** Great Pyramid, flat. */
registerElement('x014_pyramid', (el, p, t, lt) => S(
  <g  transform={`scale(${(el.s ?? 100) / 100})`}>
    <path d="M-100,0 L0,-90 L100,0Z" fill={mix(C.lemon, C.tangerine, 0.4)} /><path d="M0,-90 L100,0 L30,0Z" fill={mix(C.lemon, C.deep, 0.3)} />
  </g>,
));

/** A span between two times: a line, two marks and a bracket that draws (d 0..1). */
registerElement('x014_span', (el, p, t, lt) => {
  const w = el.w ?? 1000; const d = K(el, 'd', p, 1);
  return S(<g >
    <line x1={-w / 2 - 80} y1={0} x2={w / 2 + 80} y2={0} stroke={C.paper} strokeWidth={5} opacity={0.5} />
    {[-1, 1].map((s) => <circle key={s} cx={s * w / 2} r={16} fill={s < 0 ? C.aqua : C.lemon} />)}
    <path d={`M${w / 2},-30 Q0,-${200} ${-w / 2},-30`} stroke={C.lemon} strokeWidth={8} fill="none" strokeDasharray={`${w * 1.25 * ez(d)} 9999`} strokeLinecap="round" />
    <text x={-w / 2} y={70} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={44} fill={C.aqua}>{el.left ?? ''}</text>
    <text x={w / 2} y={70} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={44} fill={C.lemon}>{el.right ?? ''}</text>
    <text x={0} y={-150} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={48} fill={C.paper} opacity={ez((d - 0.6) / 0.4)}>{el.mid ?? ''}</text>
  </g>);
});

/** Magnifying glass. */
registerElement('x014_glass', (el, p, t) => S(
  <g transform={`rotate(${K(el, 'rot', p, -30) + Math.sin(t * 1.5) * 4}) scale(${(el.s ?? 100) / 100})`}>
    <rect x={-10} y={40} width={20} height={90} rx={8} fill={FUR} />
    <circle r={50} fill={ICE} fillOpacity={0.25} stroke={(C as any)[el.rim ?? 'paper'] ?? C.paper} strokeWidth={10} />
    <path d="M-26,-20 Q-20,-34 -4,-38" stroke={C.paper} strokeWidth={6} fill="none" strokeLinecap="round" opacity={0.7} />
  </g>,
));

/** A soft basket / crib that a baby peeks out of. */
registerElement('x014_basket', (el, p, t, lt) => S(
  <g >
    <path d="M-150,-90 L150,-90 L120,0 L-120,0Z" fill={mix(C.tangerine, C.lemon, 0.5)} />
    {[-90, -30, 30, 90].map((x) => <line key={x} x1={x} y1={-86} x2={x * 0.85} y2={-4} stroke={mix(C.tangerine, C.deep, 0.3)} strokeWidth={6} />)}
    <rect x={-160} y={-104} width={320} height={22} rx={11} fill={mix(C.tangerine, C.deep, 0.2)} />
  </g>,
));

/** A card with a title and a line of text. */
registerElement('x014_card', (el, p, t, lt) => {
  const w = el.w ?? 620; const h = el.h ?? 240;
  return S(<g  >
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={24} fill={C.grid} stroke={col(el.color ?? 'paper')} strokeWidth={6} />
    <text y={-h / 2 + 70} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={el.size ?? 46} fill={col(el.color ?? 'paper')}>{el.head ?? ''}</text>
    {String(el.body ?? '').split('\n').map((l, i) => <text key={i} y={-h / 2 + 130 + i * 46} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={34} fill={C.paper}>{l}</text>)}
  </g>);
});

export const _unused = [React, step];
