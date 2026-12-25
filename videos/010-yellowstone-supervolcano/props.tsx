// Video 010's own props (Yellowstone). Flat shapes in palette colours, light from the top right,
// no faces on props, no blur. Each prop acts out one idea; keyframed values (k, f, ...) let the
// scene data land the action on the narrator's words.
import React from 'react';
import './places';
import '../009-fall-survival/props';
import '../../shared/engine/skies';
import { registerElement } from '../../shared/engine/registry';
import { kf, step } from '../../shared/engine/kf';
import { C, col } from '../../shared/brand/palette';
import { S, c01, ez, rnd, mix, label } from '../../shared/engine/props';

const STEAM = '#DCE3F0';
const WATER = '#4FC3E8';
const ROCK1 = '#2A3566';
const ROCK2 = '#222B55';
const ROCK3 = '#1A2147';
const ASH = '#9AA0B5';
const txt = (s: string, x: number, y: number, size = 40, fill: string = C.paper, anchor: 'middle' | 'start' | 'end' = 'middle', o = 1) => (
  <text x={x} y={y} textAnchor={anchor} fontFamily="Fredoka" fontWeight={600} fontSize={size} fill={fill} opacity={o}>{s}</text>
);
const puff = (cx: number, cy: number, r: number, fill: string, o: number, key?: React.Key) => (
  <g key={key} opacity={o}>
    <circle cx={cx} cy={cy} r={r} fill={fill} />
    <circle cx={cx - r * 0.7} cy={cy + r * 0.25} r={r * 0.7} fill={fill} />
    <circle cx={cx + r * 0.75} cy={cy + r * 0.2} r={r * 0.65} fill={fill} />
  </g>
);

/** Wooden boardwalk seen from the side, standing on y = 0. w = width. */
/** Fade-in, fade-out envelope for looping particles (ph 0..1), so a new puff never pops in. */
const env = (ph: number) => ez(ph / 0.25) * (1 - ez((ph - 0.4) / 0.6));

registerElement('x010_boardwalk', (el, p, t, lt) => {
  const w = el.w ?? 1400;
  const n = Math.round(w / 70);
  return S(
    <g opacity={1}>
      {Array.from({ length: Math.round(w / 220) + 1 }, (_, i) => (
        <rect key={'p' + i} x={-w / 2 + i * 220 - 8} y={0} width={16} height={60} fill="#7A5A3C" />
      ))}
      <rect x={-w / 2} y={-22} width={w} height={26} rx={6} fill="#B98A5A" />
      {Array.from({ length: n }, (_, i) => (
        <line key={i} x1={-w / 2 + i * 70} y1={-22} x2={-w / 2 + i * 70} y2={4} stroke="#8A6542" strokeWidth={3} />
      ))}
      <rect x={-w / 2} y={-4} width={w} height={8} fill="#8A6542" />
    </g>,
  );
});

/** A hot pool with rising steam. burst 0..1 = hydrothermal explosion (column of water, mud and rocks). */
registerElement('x010_pool', (el, p, t, lt) => {
  const r = el.r ?? 240;
  const b = c01(kf(el.burst, p, 0));
  const steam = el.steam ?? 1;
  const colH = b <= 0 ? 0 : Math.sin(Math.min(1, b * 1.6) * Math.PI / 2) * (el.hmax ?? 620) * (1 - Math.max(0, b - 0.7) / 0.3 * 0.6);
  return S(
    <g opacity={1}>
      <ellipse rx={r * 1.08} ry={r * 0.3} fill="#E8D9A8" opacity={0.55} />
      <ellipse rx={r} ry={r * 0.25} fill={WATER} />
      <ellipse rx={r * 0.62} ry={r * 0.15} fill="#2E86C8" />
      <ellipse rx={r * 0.3} ry={r * 0.07} fill="#1C5FA8" />
      {Array.from({ length: 6 }, (_, i) => {
        const ph = (t * 0.22 + rnd(i, 2)) % 1;
        const x = (rnd(i, 5) - 0.5) * r * 1.4 + Math.sin(t * 0.7 + i) * 20;
        return puff(x, -ph * 300 * steam, 26 + ph * 40, STEAM, env(ph) * 0.45 * steam * (1 - b), i);
      })}
      {colH > 0 && (
        <g>
          <path d={`M${-r * 0.35},0 C${-r * 0.5},${-colH * 0.5} ${-r * 0.3},${-colH} 0,${-colH} C${r * 0.3},${-colH} ${r * 0.5},${-colH * 0.5} ${r * 0.35},0 Z`} fill={STEAM} opacity={0.9} />
          <path d={`M${-r * 0.2},0 C${-r * 0.25},${-colH * 0.4} ${-r * 0.15},${-colH * 0.8} 0,${-colH * 0.82} C${r * 0.15},${-colH * 0.8} ${r * 0.25},${-colH * 0.4} ${r * 0.2},0 Z`} fill={ASH} opacity={0.85} />
          {Array.from({ length: 14 }, (_, i) => {
            const a = (rnd(i, 7) - 0.5) * 2.2;
            const v = 0.5 + rnd(i, 9) * 0.6;
            const tt = c01(b * 1.4 - rnd(i, 3) * 0.2);
            const x = Math.sin(a) * v * r * 2.2 * tt;
            const y = -colH * 0.9 * v * Math.sin(tt * Math.PI) ;
            return <rect key={i} x={x - 9} y={y - 7} width={18 + rnd(i, 4) * 14} height={14} rx={4} fill={ROCK1} transform={`rotate(${t * 200 * (rnd(i, 1) - 0.5)},${x},${y})`} opacity={1 - c01((b - 0.8) / 0.2)} />;
          })}
        </g>
      )}
    </g>,
  );
});

/** Cut-away of the ground: rock layers from y = 0 (surface) down to `h`. */
registerElement('x010_ground', (el, p, t, lt) => {
  const w = el.w ?? 2200;
  const h = el.h ?? 1400;
  const cols = [ROCK1, ROCK2, ROCK3, '#141A3C', C.deep];
  const n = cols.length;
  const cracks = c01(kf(el.cracks, p, 0));
  return S(
    <g opacity={1 * (el.o ?? 1)}>
      {cols.map((c, i) => {
        const y0 = (i / n) * h;
        const wav = (x: number) => Math.sin(x / 180 + i * 1.7) * 14;
        const pts = Array.from({ length: 23 }, (_, j) => { const x = -w / 2 + (j / 22) * w; return `${x.toFixed(0)},${(y0 + (i ? wav(x) : 0)).toFixed(1)}`; });
        return <path key={i} d={`M${pts.join(' L')} L${w / 2},${h} L${-w / 2},${h} Z`} fill={c} />;
      })}
      {el.grass !== false && <rect x={-w / 2} y={-10} width={w} height={14} fill="#3C8C5A" />}
      {cracks > 0 && [-260, -40, 210].map((x, i) => (
        <path key={i} d={`M${x},${h * 0.55} l${18},${-60} l${-22},${-70} l${16},${-80} l${-10},${-70}`} fill="none" stroke={C.tangerine} strokeWidth={4} strokeLinecap="round"
          strokeDasharray={400} strokeDashoffset={400 * (1 - cracks)} opacity={0.7} />
      ))}
    </g>,
  );
});

/** The magma reservoir: a breathing Tangerine blob with Lemon melt dots. No face. swell = extra breath 0..1. */
registerElement('x010_magma', (el, p, t, lt) => {
  const r = kf(el.r, p, 300);
  const swell = kf(el.swell, p, 0);
  const br = 1 + 0.025 * Math.sin(t * 1.1) + 0.08 * swell;
  const melt = el.melt ?? 1;
  const blob = (R: number, ph: number) => Array.from({ length: 24 }, (_, i) => {
    const a = (i / 24) * Math.PI * 2;
    const rr = R * (1 + 0.06 * Math.sin(a * 3 + t * 0.6 + ph) + 0.04 * Math.sin(a * 5 - t * 0.4));
    return `${(Math.cos(a) * rr * 1.6).toFixed(1)},${(Math.sin(a) * rr * 0.62).toFixed(1)}`;
  }).join(' ');
  return S(
    <g transform={`scale(${br})`} opacity={1}>
      <polygon points={blob(r * 1.12, 1)} fill={C.tangerine} opacity={0.18} />
      <polygon points={blob(r, 0)} fill={mix(C.tangerine, C.deep, 0.25)} />
      <polygon points={blob(r * 0.82, 2)} fill={C.tangerine} transform={`translate(${r * 0.12},${-r * 0.06})`} />
      {Array.from({ length: Math.round(22 * melt) }, (_, i) => {
        const a = rnd(i, 1) * Math.PI * 2;
        const d = Math.sqrt(rnd(i, 2)) * r * 0.75;
        return <circle key={i} cx={Math.cos(a) * d * 1.5} cy={Math.sin(a) * d * 0.5} r={6 + rnd(i, 3) * 8} fill={C.lemon} opacity={0.5 + 0.4 * Math.sin(t * 1.5 + i)} />;
      })}
    </g>,
  );
});

/** A classic cone volcano (the wrong picture). sink 0..1 lowers it into the ground. */
registerElement('x010_cone', (el, p, t, lt) => {
  const s = (el.s ?? 1);
  const sink = ez(kf(el.sink, p, 0));
  const g = 1;
  return S(
    <g transform={`scale(${s}) translate(0,${sink * 420})`} opacity={1 - sink * 0.9}>
      <g transform={`scale(1,${g})`}>
        <path d="M-360,0 L-70,-330 L70,-330 L360,0 Z" fill={mix(C.tangerine, C.deep, 0.35)} />
        <path d="M-60,-330 L70,-330 L360,0 L40,0 Z" fill={C.tangerine} opacity={0.9} />
        <path d="M-70,-330 L70,-330 L50,-300 L-50,-300 Z" fill={C.lemon} />
      </g>
      {[0, 1, 2].map((i) => {
        const ph = (t * 0.3 + i / 3) % 1;
        return puff(Math.sin(t + i) * 30, -360 - ph * 260, 40 + ph * 40, ASH, g * env(ph) * 0.8 * (1 - sink), i);
      })}
    </g>,
  );
});

/** Collapse diagram (side view): a cone over a Tangerine chamber. drain 0..1 empties it, fall 0..1 drops the roof. */
registerElement('x010_collapse', (el, p, t, lt) => {
  const drain = ez(kf(el.drain, p, 0));
  const fall = ez(kf(el.fall, p, 0));
  return S(
    <g opacity={1}>
      <rect x={-560} y={0} width={1120} height={360} fill={ROCK2} />
      <ellipse cx={0} cy={170} rx={300} ry={120} fill={C.deep} />
      <ellipse cx={0} cy={170 + 120 * drain * 0.5} rx={300 * (1 - drain * 0.15)} ry={120 * (1 - drain * 0.85)} fill={C.tangerine} />
      <g transform={`translate(0,${fall * 210})`}>
        <path d={`M-330,0 L${-80 + fall * 40},${-260 * (1 - fall * 0.8)} L${80 - fall * 40},${-260 * (1 - fall * 0.8)} L330,0 L330,50 L-330,50 Z`} fill={ROCK1} />
      </g>
      {[0, 1, 2, 3].map((i) => {
        const ph = c01(drain * 1.3 - i * 0.1);
        return ph > 0 && ph < 1 ? puff((i - 1.5) * 50, -280 - ph * 300, 30 + ph * 50, ASH, env(ph) * 0.9, i) : null;
      })}
      {fall > 0 && <path d={`M-560,0 L-330,0 L-300,${fall * 120} L300,${fall * 120} L330,0 L560,0`} fill="none" stroke={C.lemon} strokeWidth={5} strokeDasharray="14 12" opacity={fall} />}
    </g>,
  );
});

/** Hotspot: a column of hot rock rising from below. k 0..1 = height; drawn upward from (0,0). */
registerElement('x010_hotspot', (el, p, t, lt) => {
  const k = ez(kf(el.k, p, 1));
  const H = (el.h ?? 700) * k;
  return S(
    <g opacity={1}>
      <path d={`M-90,0 C-80,${-H * 0.5} -50,${-H * 0.85} 0,${-H} C50,${-H * 0.85} 80,${-H * 0.5} 90,0 Z`} fill={C.tangerine} opacity={0.85} />
      <path d={`M-45,0 C-40,${-H * 0.5} -25,${-H * 0.8} 0,${-H * 0.92} C25,${-H * 0.8} 40,${-H * 0.5} 45,0 Z`} fill={C.lemon} opacity={0.6} />
      {Array.from({ length: 8 }, (_, i) => {
        const ph = (t * 0.25 + i / 8) % 1;
        return <circle key={i} cx={Math.sin(i * 2.3 + t) * 30} cy={-ph * H} r={8} fill={C.lemon} opacity={env(ph) * 0.8 * k} />;
      })}
    </g>,
  );
});

/** A sheet of paper sliding left over a candle flame: the scorch trail stays behind. slide = px moved. */
registerElement('x010_sheet', (el, p, t, lt) => {
  const w = el.w ?? 1300;
  const sl = kf(el.slide, p, 0);
  const marks = el.marks ?? 6;
  return S(
    <g opacity={1}>
      <g transform="translate(0,90)">
        <rect x={-14} y={0} width={28} height={110} rx={6} fill={C.paper} />
        <path d={`M0,-60 C${22 + Math.sin(t * 9) * 4},-30 20,-6 0,0 C-20,-6 ${-22 + Math.sin(t * 7) * 4},-30 0,-60 Z`} fill={C.tangerine} />
        <path d="M0,-34 C10,-20 9,-6 0,-2 C-9,-6 -10,-20 0,-34 Z" fill={C.lemon} />
      </g>
      <g transform={`translate(${-sl},0)`}>
        <rect x={-w / 2} y={-40} width={w} height={80} rx={6} fill={C.paper} transform="skewX(-20)" />
        {Array.from({ length: marks }, (_, i) => {
          const x = i * 210;
          if (x > sl) return null;
          const age = (sl - x) / Math.max(1, w);
          return <ellipse key={i} cx={x} cy={0} rx={52} ry={22} fill={mix('#6B4A2A', C.paper, age * 0.5)} opacity={0.85} />;
        })}
        {sl > 0 && <ellipse cx={sl} cy={0} rx={56} ry={24} fill="#4A2E1A" opacity={0.9} />}
      </g>
    </g>,
  );
});

/** Map strip of the hotspot track: old caldera rings light up one by one (k = how many), ending at Yellowstone. */
registerElement('x010_track', (el, p, t, lt) => {
  const k = kf(el.k, p, 8);
  const pts: [number, number][] = [[-640, 140], [-520, 110], [-400, 60], [-280, 30], [-160, 10], [-40, -20], [80, -60], [220, -110], [380, -170]];
  return S(
    <g opacity={1}>
      <path d="M-760,220 C-520,160 -200,80 120,-20 C260,-70 380,-140 480,-220 L520,-140 C400,-60 260,20 120,70 C-200,170 -520,260 -760,300 Z" fill={C.grid} />
      {pts.map(([x, y], i) => {
        const g = ez(k - i);
        if (g <= 0) return null;
        const last = i === pts.length - 1;
        return (
          <g key={i} opacity={g}>
            <ellipse cx={x} cy={y} rx={(last ? 64 : 48) * (0.7 + 0.3 * g)} ry={(last ? 40 : 30) * (0.7 + 0.3 * g)} fill={last ? C.tangerine : mix(C.tangerine, C.navy, 0.55 - i * 0.04)} opacity={last ? 1 : 0.85} />
            {last && <circle cx={x} cy={y} r={20 + 6 * Math.sin(t * 3)} fill={C.lemon} />}
          </g>
        );
      })}
    </g>,
  );
});

/** An isometric cube whose edge is `e` px (keyframed), with a label underneath. */
registerElement('x010_cube', (el, p, t, lt) => {
  const e = Math.max(0, kf(el.e, p, 200) * 1);
  const c = col(el.color ?? 'tangerine');
  const d = e * 0.45;
  const top = `0,${-e} ${d},${-e - d * 0.55} ${d + e},${-e - d * 0.55} ${e},${-e}`;
  const side = `${e},0 ${e + d},${-d * 0.55} ${e + d},${-e - d * 0.55} ${e},${-e}`;
  return S(
    <g transform={`translate(${-(e + d) / 2},${(e + d * 0.55) / 2})`}>
      <rect x={0} y={-e} width={e} height={e} fill={mix(c, C.deep, 0.2)} />
      <polygon points={side} fill={mix(c, C.deep, 0.35)} />
      <polygon points={top} fill={mix(c, C.paper, 0.15)} />
      <g opacity={c01((e - 4) / 60)}>
        {el.label && e > 4 && txt(el.label, (e + d) / 2, (el.below ?? 58), el.size ?? 44, C.paper)}
        {el.sub && e > 4 && txt(el.sub, (e + d) / 2, (el.below ?? 58) + (el.size ?? 44) * 1.05, (el.size ?? 44) * 0.7, C.paper, 'middle', 0.75)}
      </g>
    </g>,
  );
});

// Simplified state outlines, centred on (0,0), about 400 px wide.
const SHAPES: Record<string, string> = {
  ct: 'M-200,-110 L190,-130 L200,40 L120,70 L40,90 L-60,110 L-150,140 L-190,150 Z',
  de: 'M-40,-170 L10,-175 L30,-110 L70,-20 L110,70 L120,170 L-60,175 L-70,60 L-60,-60 Z',
};
/** A state outline (ct, de) that fills up with ash or flow. f 0..1, color, over = spill past the border 0..1. */
registerElement('x010_state', (el, p, t, lt) => {
  const f = c01(kf(el.f, p, 0));
  const over = c01(kf(el.over, p, 0));
  const s = el.s ?? 1;
  const c = col(el.color ?? 'paper');
  const id = 'clip010' + (el.k ?? 'ct') + (el.id ?? '');
  return S(
    <g transform={`scale(${s})`} opacity={1}>
      <defs><clipPath id={id}><path d={SHAPES[el.k ?? 'ct']} /></clipPath></defs>
      <path d={SHAPES[el.k ?? 'ct']} fill={C.grid} />
      <g clipPath={`url(#${id})`}>
        <rect x={-260} y={200 - 400 * f} width={520} height={400 * f} fill={c} opacity={0.9} />
        {f > 0 && Array.from({ length: 18 }, (_, i) => <circle key={i} cx={-220 + i * 26} cy={200 - 400 * f + Math.sin(t * 2 + i) * 5} r={10} fill={c} />)}
      </g>
      {over > 0 && <ellipse cx={0} cy={10} rx={240 + 90 * over} ry={150 + 60 * over} fill={c} opacity={0.35 * over} />}
      <path d={SHAPES[el.k ?? 'ct']} fill="none" stroke={C.paper} strokeWidth={5} />
      {el.label && txt(el.label, 0, -200, 44, C.paper)}
    </g>,
  );
});

// A simplified outline of the 48 states, about 1500 x 800 px, centred on (0,0).
const US = 'M-700,-300 L-560,-330 L-300,-320 L-40,-320 L160,-300 L300,-280 L380,-240 L460,-280 L560,-300 L640,-330 L700,-280 L640,-200 L600,-120 L560,-60 L500,0 L470,80 L420,140 L360,170 L330,240 L300,330 L250,300 L220,220 L120,200 L20,230 L-60,320 L-140,260 L-230,230 L-330,200 L-430,180 L-540,120 L-620,40 L-680,-60 L-720,-180 Z';
export const CITIES: Record<string, [number, number]> = {
  yellowstone: [-300, -150], billings: [-200, -190], casper: [-200, -60], minneapolis: [80, -170], desmoines: [90, -40],
  seattle: [-640, -280], portland: [-650, -200], california: [-620, 40], newyork: [560, -120], washington: [520, -30], denver: [-180, 20],
};
const LAND = '#5FA56C';
/** US map. ash 0..1 = bull's-eye of ash around Yellowstone; pins = keyframed list of city keys shown; zone = flow zone 0..1. */
registerElement('x010_usmap', (el, p, t, lt) => {
  const s = el.s ?? 1;
  const ash = c01(kf(el.ash, p, 0));
  const zone = c01(kf(el.zone, p, 0));
  const pins: string[] = step<string[]>(el.pins, p, []);
  const [yx, yy] = CITIES.yellowstone;
  const plains = c01(kf(el.plains, p, 0));
  return S(
    <g transform={`scale(${s})`} opacity={1}>
      <defs><clipPath id="clip010us"><path d={US} /></clipPath></defs>
      <path d={US} fill={LAND} stroke={C.paper} strokeWidth={4} strokeOpacity={0.5} />
      <g clipPath="url(#clip010us)">
        {ash > 0 && [1600, 1200, 850, 560, 320, 160].map((R, i) => (
          <circle key={i} cx={yx} cy={yy} r={R * ash} fill={['#E4E1EC', '#C9C4D6', '#A8A2BC', '#857E9E', '#625B7E', '#443D60'][i]} stroke={C.paper} strokeWidth={5} />
        ))}
        {plains > 0 && <path d="M-360,-300 L80,-300 L100,120 L-380,120 Z" fill={ASH} opacity={0.55 * plains} />}
      </g>
      {zone > 0 && <circle cx={yx} cy={yy} r={70 * zone} fill={C.tangerine} opacity={0.85} />}
      <circle cx={yx} cy={yy} r={14} fill={C.tangerine} />
      <circle cx={yx} cy={yy} r={22 + 5 * Math.sin(t * 3)} fill="none" stroke={C.lemon} strokeWidth={4} />
      {pins.map((k, i) => {
        const c = CITIES[k];
        if (!c) return null;
        return (
          <g key={k} transform={`translate(${c[0]},${c[1]})`}>
            <path d="M0,0 C-14,-18 -16,-30 0,-42 C16,-30 14,-18 0,0 Z" fill={C.flamingo} />
            <circle cx={0} cy={-28} r={6} fill={C.paper} />
          </g>
        );
      })}
    </g>,
  );
});

/** Side view of an ash plume. k 0..1 grows it; umbrella 0..1 turns a drifting fan into a wide umbrella cloud. wind arrows. */
registerElement('x010_plume', (el, p, t, lt) => {
  const k = ez(kf(el.k, p, 1));
  const u = ez(kf(el.umbrella, p, 0));
  const H = 520 * k;
  const reachR = 300 + 500 * u;
  const reachL = 120 + 680 * u;
  return S(
    <g opacity={1}>
      <path d={`M-60,0 C-70,${-H * 0.4} -40,${-H * 0.8} 0,${-H} C40,${-H * 0.8} 70,${-H * 0.4} 60,0 Z`} fill={ASH} />
      {Array.from({ length: 9 }, (_, i) => {
        const fx = -reachL + (i / 8) * (reachL + reachR);
        const drop = u > 0.5 ? 0 : (fx > 0 ? fx * 0.25 * (1 - u * 2) : 0);
        return puff(fx, -H - 30 + drop + Math.sin(t + i) * 6, 50 + 30 * k * (1 - Math.abs(fx) / 900), mix(ASH, C.paper, 0.2), k * 0.95 * (fx < -150 ? ez(u / 0.3) : 1), i);
      })}
      {(el.wind ?? true) && [0, 1, 2].map((i) => {
        const y = -H - 200 + i * 70;
        const wph = ((t * 60 + i * 90) % 200) / 200;
        const x0 = -700 + wph * 200;
        const push = u * 160;
        return <g key={'w' + i} opacity={0.6 * ez(wph / 0.2) * (1 - ez((wph - 0.8) / 0.2))}><line x1={x0 - push} y1={y} x2={x0 + 160 - push} y2={y} stroke={C.aqua} strokeWidth={5} strokeLinecap="round" /><path d={`M${x0 + 140 - push},${y - 14} L${x0 + 170 - push},${y} L${x0 + 140 - push},${y + 14}`} fill="none" stroke={C.aqua} strokeWidth={5} strokeLinecap="round" /></g>;
      })}
    </g>,
  );
});

/** An ash gauge: a glass tube that fills with grey ash. f 0..1 (1 = full tube = "1 m+"), label below. */
registerElement('x010_gauge', (el, p, t, lt) => {
  const f = c01(kf(el.f, p, 0));
  const h = el.h ?? 200;
  const w = el.w ?? 56;
  return S(
    <g opacity={1}>
      <rect x={-w / 2} y={-h} width={w} height={h} rx={w / 2} fill={C.deep} stroke={C.paper} strokeWidth={4} strokeOpacity={0.7} />
      <rect x={-w / 2 + 6} y={-6 - (h - 12) * f} width={w - 12} height={(h - 12) * f} rx={(w - 12) / 2} fill={ASH} />
      {el.label && txt(el.label, 0, 44, el.size ?? 32, C.paper)}
    </g>,
  );
});

/** A low rolling wall of hot ash (pyroclastic flow) crossing a strip of trees. k 0..1 = front position. */
registerElement('x010_flow', (el, p, t, lt) => {
  const k = kf(el.k, p, 0);
  const w = el.w ?? 1700;
  const front = -w / 2 + k * (w + 300);
  const trees = 12;
  return S(
    <g opacity={1}>
      <rect x={-w / 2} y={0} width={w} height={10} fill="#3C8C5A" />
      {Array.from({ length: trees }, (_, i) => {
        const x = -w / 2 + 60 + i * ((w - 120) / (trees - 1));
        const hit = c01((front - x) / 120);
        return (
          <g key={i} transform={`translate(${x},0) rotate(${hit * 70})`} opacity={1 - hit * 0.85}>
            <rect x={-6} y={-60} width={12} height={60} fill="#7A5A3C" />
            <path d="M0,-170 L48,-60 L-48,-60 Z" fill={mix('#3C8C5A', ASH, hit)} />
          </g>
        );
      })}
      <g transform={`translate(${front},0)`}>
        {Array.from({ length: 9 }, (_, i) => puff(-i * 90 - 40, -60 - Math.abs(Math.sin(t * 2 + i)) * 30 - (i % 3) * 30, 70 - i * 3, i % 2 ? ASH : mix(ASH, C.tangerine, 0.35), 0.95, i))}
        <rect x={-w * 2} y={-90} width={w * 2 - 60} height={100} fill={ASH} opacity={0.9} />
      </g>
    </g>,
  );
});

/** A thermometer bar going down from 0. v = degrees of cooling (keyframed), max = scale bottom. */
registerElement('x010_thermo', (el, p, t, lt) => {
  const v = kf(el.v, p, 0);
  const max = el.max ?? 8;
  const H = el.h ?? 460;
  const c = col(el.color ?? 'cobalt');
  const f = c01(v / max);
  return S(
    <g opacity={1}>
      <rect x={-36} y={-20} width={72} height={H + 40} rx={36} fill={C.grid} stroke={C.paper} strokeWidth={4} strokeOpacity={0.6} />
      <rect x={-22} y={0} width={44} height={H * f} rx={22} fill={c} />
      <line x1={-60} y1={0} x2={60} y2={0} stroke={C.paper} strokeWidth={4} />
      {txt('0 °C', -76, 12, 30, C.paper, 'end', 0.8)}
      {f > 0.02 && txt('−' + (Math.round(v * 10) / 10).toString() + ' °C', 0, H * f + 76, el.size ?? 44, c)}
      {el.label && txt(el.label, 0, -48, 34, C.paper)}
    </g>,
  );
});

/** Haze ring around a globe: sun arrows come in from the right; `bounce` 0..1 = how many bounce back. */
registerElement('x010_haze', (el, p, t, lt) => {
  const r = el.r ?? 230;
  const h = c01(kf(el.h, p, 1));
  const b = c01(kf(el.bounce, p, 0));
  return S(
    <g opacity={1}>
      <circle r={r + 26} fill="none" stroke={C.paper} strokeWidth={22 * h} opacity={0.35 * h} />
      {[0, 1, 2, 3].map((i) => {
        const y = -r * 0.6 + i * r * 0.4;
        const ph = (t * 0.5 + i * 0.25) % 1;
        const back = i < Math.round(b * 4);
        const xIn = 760 - ph * (760 - r - 30) * (back ? 2 : 1);
        const x = back && ph > 0.5 ? r + 30 + (ph - 0.5) * 2 * (760 - r) : Math.max(r + 30, xIn);
        const dir = back && ph > 0.5 ? 1 : -1;
        return (
          <g key={i} transform={`translate(${x},${y})`} opacity={0.9 * ez(ph / 0.12) * (1 - ez((ph - 0.88) / 0.12))}>
            <line x1={0} y1={0} x2={-dir * -70} y2={0} stroke={C.lemon} strokeWidth={8} strokeLinecap="round" />
            <path d={dir < 0 ? 'M0,-16 L-26,0 L0,16' : 'M70,-16 L96,0 L70,16'} fill="none" stroke={C.lemon} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" />
          </g>
        );
      })}
    </g>,
  );
});

/** A shaking survey truck (Grape) that drives; the body shakes gently. */
registerElement('x010_truck', (el, p, t, lt) => {
  const sh = Math.sin(t * 40) * 2.5;
  return S(
    <g transform={`scale(${el.s ?? 1})`} opacity={1}>
      <g transform={`translate(0,${sh})`}>
        <rect x={-170} y={-150} width={240} height={110} rx={14} fill={C.grape} />
        <rect x={70} y={-120} width={100} height={80} rx={14} fill={mix(C.grape, C.paper, 0.15)} />
        <rect x={100} y={-110} width={56} height={36} rx={8} fill={C.cobalt} opacity={0.6} />
        <rect x={-60} y={-40} width={80} height={30} rx={6} fill={C.paper} opacity={0.8} />
      </g>
      {[-120, 120].map((x) => (
        <g key={x} transform={`translate(${x},-24) rotate(${t * 180})`}>
          <circle r={34} fill={C.deep} />
          <circle r={14} fill={C.paper} />
          <rect x={-3} y={-30} width={6} height={18} fill={C.paper} opacity={0.4} />
        </g>
      ))}
      {[0, 1, 2].map((i) => {
        const ph = (t * 1.6 + i / 3) % 1;
        return <path key={'r' + i} d={`M${-40 - ph * 90},${10 + ph * 30} Q-20,${20 + ph * 50} ${0 + ph * 90},${10 + ph * 30}`} fill="none" stroke={C.aqua} strokeWidth={4} opacity={env(ph) * 0.8} />;
      })}
    </g>,
  );
});

/** A phone in a hand-held size with a short headline on its screen (keyframed words). */
registerElement('x010_phone', (el, p, t, lt) => {
  const s = step<string>(el.screen, p, '');
  const lines = s.split('\n');
  const sc = el.s ?? 1;
  return S(
    <g transform={`scale(${sc}) rotate(${Math.sin(t * 1.4) * 2})`} opacity={1}>
      <rect x={-70} y={-120} width={140} height={240} rx={22} fill={C.ink} stroke={C.paper} strokeWidth={4} />
      <rect x={-58} y={-100} width={116} height={196} rx={10} fill={el.bg ? col(el.bg) : C.flamingo} />
      {lines.map((l, i) => txt(l, 0, -20 + (i - (lines.length - 1) / 2) * 34 + 16, Math.min(28, 160 / Math.max(1, l.length)), C.paper))}
    </g>,
  );
});

/** A big field of dim dots where one lights up: odds of 1 in many. on 0..1 lights the chosen dot. */
registerElement('x010_odds', (el, p, t, lt) => {
  const cols = 60;
  const rows = 26;
  const on = c01(kf(el.on, p, 0));
  const g = 1;
  return S(
    <g opacity={g}>
      {Array.from({ length: rows }, (_, j) => Array.from({ length: cols }, (_, i) => {
        const x = (i - (cols - 1) / 2) * 24;
        const y = (j - (rows - 1) / 2) * 24;
        return <circle key={i + '_' + j} cx={x} cy={y} r={5} fill={C.paper} opacity={0.14 + 0.06 * Math.sin(t * 0.8 + i * 0.3 + j * 0.5)} />;
      }))}
      {on > 0 && <g transform="translate(228,-108)"><circle r={30 * on} fill={C.lemon} opacity={0.3} /><circle r={9 + 4 * on} fill={C.lemon} /></g>}
    </g>,
  );
});

/** A ground line that breathes up and down. amp in px; calm 0..1 slows it to a gentle breath. */
registerElement('x010_wave', (el, p, t, lt) => {
  const w = el.w ?? 1500;
  const amp = (el.amp ?? 60) * (1 - 0.6 * c01(kf(el.calm, p, 0)));
  const y = (x: number) => -amp * Math.sin(t * 0.9) * Math.exp(-Math.pow(x / (w * 0.32), 2));
  const pts = Array.from({ length: 41 }, (_, i) => { const x = -w / 2 + (i / 40) * w; return `${x.toFixed(0)},${y(x).toFixed(1)}`; });
  return S(
    <g opacity={1}>
      <path d={`M${pts.join(' L')} L${w / 2},300 L${-w / 2},300 Z`} fill={ROCK1} />
      <polyline points={pts.join(' ')} fill="none" stroke="#3C8C5A" strokeWidth={14} strokeLinecap="round" />
      <path d={`M${-w / 2},${-amp - 30} L${-w / 2 + 40},${-amp - 30}`} stroke={C.paper} strokeWidth={3} opacity={0.4} />
      {el.gps && (
        <g transform={`translate(0,${y(0)})`}>
          <rect x={-5} y={-110} width={10} height={110} fill={C.paper} />
          <ellipse cx={0} cy={-118} rx={34} ry={12} fill={C.lemon} />
          <circle cx={0} cy={-132} r={6} fill={C.flamingo} />
          <text x={44} y={-112} fontFamily="Fredoka" fontWeight={600} fontSize={30} fill={C.paper}>GPS</text>
        </g>
      )}
    </g>,
  );
});

/** A cliff of ash layers; tiny rain, snow and hail icons appear between them (n = how many shown). */
registerElement('x010_layers', (el, p, t, lt) => {
  const n = kf(el.n, p, 3);
  const w = el.w ?? 900;
  const cols = [mix(ASH, C.paper, 0.4), ASH, mix(ASH, C.deep, 0.35), mix(ASH, C.paper, 0.2), mix(ASH, C.deep, 0.5)];
  const icon = (k: number, x: number, y: number, o: number) => (
    <g key={'i' + k} transform={`translate(${x},${y + 5 * Math.sin(t * 1.6 + k * 2)}) scale(2.7)`} opacity={o}>
      {k === 0 && <path d="M0,-22 C12,-6 14,6 0,14 C-14,6 -12,-6 0,-22 Z" fill={WATER} />}
      {k === 1 && [0, 60, 120].map((a) => <line key={a} x1={-18} y1={0} x2={18} y2={0} stroke={C.paper} strokeWidth={5} strokeLinecap="round" transform={`rotate(${a})`} />)}
      {k === 2 && <circle r={14} fill={C.paper} />}
    </g>
  );
  return S(
    <g opacity={1}>
      {cols.map((c, i) => <rect key={i} x={-w / 2} y={-300 + i * 120} width={w} height={120} fill={c} />)}
      {[0, 1, 2].map((k) => icon(k, -w / 3 + k * (w / 3), -300 + (k + 1) * 120, ez(n - k)))}
    </g>,
  );
});

/** Crystal mush: a grid of crystals with thin melt between them. melt 0..1 shows the melt. */
registerElement('x010_mush', (el, p, t, lt) => {
  const melt = c01(kf(el.melt, p, 0));
  const n = 9;
  return S(
    <g opacity={1}>
      <rect x={-330} y={-230} width={660} height={460} rx={30} fill={mix(C.tangerine, C.deep, 0.4)} opacity={0.3 + 0.7 * melt} />
      {Array.from({ length: n * 6 }, (_, i) => {
        const cx = -300 + (i % n) * 75 + ((Math.floor(i / n) % 2) * 36);
        const cy = -190 + Math.floor(i / n) * 76;
        const s = 30 + rnd(i, 2) * 8;
        return <polygon key={i} points={`0,${-s} ${s * 0.86},${-s / 2} ${s * 0.86},${s / 2} 0,${s} ${-s * 0.86},${s / 2} ${-s * 0.86},${-s / 2}`} fill={i % 3 ? C.cobalt : C.aqua} opacity={0.85} transform={`translate(${cx},${cy}) rotate(${rnd(i, 4) * 60})`} />;
      })}
    </g>,
  );
});

/** A seismograph line; calm until `jump` (0..1 scene fraction), then it swings. */
registerElement('x010_seismo', (el, p, t, lt) => {
  const w = el.w ?? 600;
  const j = c01(kf(el.amp, p, 0.1));
  const pts = Array.from({ length: 121 }, (_, i) => {
    const x = -w / 2 + (i / 120) * w;
    const a = (6 + 70 * j * Math.max(0, i - 60) / 60) * Math.sin(i * 1.7 + t * 14) * (0.6 + 0.4 * Math.sin(i * 0.3));
    return `${x.toFixed(0)},${a.toFixed(1)}`;
  });
  return S(
    <g opacity={1}>
      <rect x={-w / 2 - 30} y={-140} width={w + 60} height={280} rx={20} fill={C.ink} stroke={C.paper} strokeWidth={4} strokeOpacity={0.5} />
      <polyline points={pts.join(' ')} fill="none" stroke={j > 0.4 ? C.flamingo : C.aqua} strokeWidth={4} />
    </g>,
  );
});

/** Close-up of ash: jagged glass and rock shards next to a soft round campfire-ash puff; spark = wet ash conducts. */
registerElement('x010_shards', (el, p, t, lt) => {
  const spark = c01(kf(el.spark, p, 0));
  return S(
    <g opacity={1}>
      {Array.from({ length: 9 }, (_, i) => {
        const x = -360 + (i % 3) * 90 + rnd(i, 1) * 30;
        const y = -80 + Math.floor(i / 3) * 80 + rnd(i, 2) * 20;
        return <polygon key={i} points="0,-34 22,-6 10,30 -16,22 -24,-10" fill={i % 2 ? '#C9D6E8' : ASH} opacity={0.95} transform={`translate(${x},${y}) rotate(${rnd(i, 5) * 180 + Math.sin(t + i) * 4})`} />;
      })}
      {puff(260, 0, 70, '#B8B2A8', 0.9)}
      {txt('Volcanic Ash', -270, 170, 38, C.paper)}
      {txt('Campfire Ash', 260, 170, 38, C.paper, 'middle', 0.8)}
      {spark > 0 && spark < 1 && <path d="M-280,-150 l30,40 l-24,8 l34,48" fill="none" stroke={C.lemon} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" opacity={Math.sin(spark * Math.PI)} />}
    </g>,
  );
});

/** A flat-roofed barn under a growing layer of ash. load 0..1; sag starts past `sagAt`. */
registerElement('x010_barn', (el, p, t, lt) => {
  const load = c01(kf(el.load, p, 0));
  const sag = c01((load - 0.6) / 0.4) * 40;
  return S(
    <g opacity={1}>
      <rect x={-200} y={-220} width={400} height={220} fill={C.red} />
      <rect x={-60} y={-130} width={120} height={130} fill={mix(C.red, C.deep, 0.4)} />
      <path d={`M-230,-220 Q0,${-220 + sag} 230,-220 L230,-240 Q0,${-240 + sag} -230,-240 Z`} fill={C.paper} />
      <path d={`M-230,-240 Q0,${-240 + sag} 230,-240 L230,${-240 - 90 * load} Q0,${-240 - 90 * load + sag} -230,${-240 - 90 * load} Z`} fill={ASH} />
    </g>,
  );
});

/** A slow lava flow oozing to the right across a plateau. k 0..1 = length. */
registerElement('x010_lava', (el, p, t, lt) => {
  const k = kf(el.k, p, 1);
  const L = 1300 * k;
  return S(
    <g opacity={1}>
      <rect x={-700} y={0} width={1400} height={60} fill={ROCK1} />
      <path d={`M-700,0 L${-700 + L},0 C${-700 + L + 60},0 ${-700 + L + 60},-70 ${-700 + L},-70 C${-700 + L * 0.6},${-90 + Math.sin(t) * 6} ${-700 + L * 0.3},-80 -700,-90 Z`} fill={C.tangerine} />
      {Array.from({ length: 10 }, (_, i) => <ellipse key={i} cx={-680 + (i / 10) * L} cy={-40 + Math.sin(t * 1.2 + i) * 6} rx={40} ry={10} fill={C.lemon} opacity={0.5} />)}
    </g>,
  );
});

/** Night valley: a mountainside slides down (k 0..1) and a river backs up into a lake (lake 0..1). Tents, no people. */
registerElement('x010_slide', (el, p, t, lt) => {
  const k = ez(kf(el.k, p, 0));
  const lake = ez(kf(el.lake, p, 0));
  return S(
    <g opacity={1}>
      <path d="M-800,0 L-400,-380 L-60,0 Z" fill={ROCK1} />
      <g transform={`translate(${k * 360},${k * 200}) rotate(${k * 14},-250,-180)`}>
        <path d="M-520,-260 L-330,-330 L-200,-120 L-380,-60 Z" fill={ROCK2} />
      </g>
      <path d="M200,0 L560,-300 L900,0 Z" fill={ROCK1} />
      <rect x={-800} y={0} width={1600} height={20} fill="#2D5E46" />
      {[-80, 40, 160].map((x, i) => <path key={i} d={`M${x},0 L${x + 40},-60 L${x + 80},0 Z`} fill={i % 2 ? C.lemon : C.flamingo} opacity={1 - k} />)}
      <path d={`M300,6 L800,6`} stroke={WATER} strokeWidth={10} opacity={1 - lake * 0.5} />
      {lake > 0 && <ellipse cx={500} cy={10} rx={260 * lake} ry={40 * lake} fill={WATER} opacity={0.9} />}
    </g>,
  );
});

/** Pressure cooker: water under a lid flashes to steam; pop 0..1 lifts the lid. */
registerElement('x010_cooker', (el, p, t, lt) => {
  const pop = ez(kf(el.pop, p, 0));
  const heat = c01(kf(el.heat, p, 1));
  return S(
    <g opacity={1}>
      <rect x={-180} y={-160} width={360} height={200} rx={30} fill="#C9CCDA" />
      <rect x={-160} y={-120} width={320} height={140} rx={20} fill={WATER} opacity={0.9 - pop * 0.5} />
      {Array.from({ length: 10 }, (_, i) => {
        const ph = (t * (0.8 + heat) + i / 10) % 1;
        return <circle key={i} cx={-130 + i * 28} cy={10 - ph * 120} r={6 + ph * 6} fill={C.paper} opacity={env(ph) * heat * 0.8} />;
      })}
      <g transform={`translate(0,${-170 - pop * 260}) rotate(${pop * 18})`}>
        <rect x={-200} y={-16} width={400} height={32} rx={14} fill="#9EA3B8" />
        <rect x={-30} y={-44} width={60} height={30} rx={10} fill={C.ink} />
      </g>
      {pop > 0 && [0, 1, 2, 3].map((i) => puff((i - 1.5) * 70, -200 - pop * 200 - i * 20, 50 * pop + 20, STEAM, 0.85 * pop, i))}
      {[-120, 0, 120].map((x, i) => (
        <path key={'f' + i} d={`M${x},${80} C${x + 20},${60} ${x + 14},${44 - Math.sin(t * 9 + i) * 8} ${x},${30} C${x - 14},${44} ${x - 20},${60} ${x},${80} Z`} fill={C.tangerine} opacity={heat} />
      ))}
    </g>,
  );
});

/** Drilling idea: rigs outside the park line with slanted wells to the hot zone; flow 0..1; seal 0..1 closes a well. */
registerElement('x010_drill', (el, p, t, lt) => {
  const k = ez(kf(el.k, p, 1));
  const flow = c01(kf(el.flow, p, 0));
  const seal = c01(kf(el.seal, p, 0));
  const bulb = c01(kf(el.bulb, p, 0));
  const well = (x0: number, x1: number, i: number) => {
    const L = Math.hypot(x1 - x0, 420);
    return (
      <g key={i}>
        <line x1={x0} y1={0} x2={x0 + (x1 - x0) * k} y2={420 * k} stroke={C.paper} strokeWidth={10} strokeLinecap="round" strokeDasharray={i === 0 && seal > 0 ? `${L * (1 - seal * 0.7)} 2000` : undefined} />
        {flow > 0 && Array.from({ length: 6 }, (_, j) => {
          const ph = (t * 0.4 + j / 6) % 1;
          const down = ph < 0.5;
          const f = down ? ph * 2 : (1 - ph) * 2;
          return <circle key={j} cx={x0 + (x1 - x0) * f * k} cy={420 * f * k} r={10} fill={down ? C.cobalt : C.tangerine} opacity={flow} />;
        })}
      </g>
    );
  };
  return S(
    <g opacity={1}>
      {[[-520, -180], [520, 180]].map(([a, b], i) => well(a, b, i))}
      {[-520, 520].map((x) => (
        <g key={'r' + x} transform={`translate(${x},0)`}>
          <path d="M-40,0 L0,-150 L40,0 Z" fill="none" stroke={C.paper} strokeWidth={8} strokeLinejoin="round" />
          <line x1={-26} y1={-50} x2={26} y2={-50} stroke={C.paper} strokeWidth={6} />
        </g>
      ))}
      <g transform="translate(-700,-20)" opacity={bulb > 0 ? 1 : 0.6}>
        <rect x={-60} y={-80} width={120} height={80} fill={C.grid} stroke={C.paper} strokeWidth={4} />
        <circle cx={0} cy={-120} r={26} fill={bulb > 0 ? C.lemon : C.grid} stroke={C.paper} strokeWidth={4} />
        {bulb > 0 && <circle cx={0} cy={-120} r={46} fill={C.lemon} opacity={0.25 * bulb} />}
      </g>
      <line x1={-400} y1={0} x2={-400} y2={-70} stroke={C.aqua} strokeWidth={5} strokeDasharray="10 10" />
      <line x1={400} y1={0} x2={400} y2={-70} stroke={C.aqua} strokeWidth={5} strokeDasharray="10 10" />
    </g>,
  );
});

/** A dig-site cutaway with a thin glittering ash line and stone tools below, in and above it. n = tools shown 0..9; newer 0..1 changes the top row. */
registerElement('x010_dig', (el, p, t, lt) => {
  const n = kf(el.n, p, 9);
  const newer = c01(kf(el.newer, p, 0));
  const tool = (i: number, x: number, y: number, nw: number) => (
    <g key={i} transform={`translate(${x},${y}) rotate(${rnd(i, 3) * 40 - 20})`} opacity={ez(n - i)}>
      {nw > 0.5
        ? <path d="M0,-34 L14,0 L6,34 L-6,34 L-14,0 Z" fill={C.paper} />
        : <path d="M0,-26 L22,4 L0,26 L-22,4 Z" fill="#C9CCDA" />}
    </g>
  );
  return S(
    <g opacity={1}>
      <rect x={-560} y={-240} width={1120} height={480} fill="#5B4636" />
      <rect x={-560} y={-240} width={1120} height={160} fill="#6E5642" />
      <rect x={-560} y={-8} width={1120} height={16} fill={C.paper} opacity={0.85} />
      {Array.from({ length: 20 }, (_, i) => <circle key={'g' + i} cx={-540 + i * 57} cy={0} r={3} fill={C.lemon} opacity={0.5 + 0.5 * Math.sin(t * 4 + i)} />)}
      {[0, 1, 2].map((i) => tool(i, -360 + i * 300, 130, 0))}
      {[3, 4, 5].map((i) => tool(i, -280 + (i - 3) * 300, 0, 0))}
      {[6, 7, 8].map((i) => tool(i, -360 + (i - 6) * 300, -150, newer))}
    </g>,
  );
});

/** Simple world map with an arc between two places (k 0..1 draws it). */
registerElement('x010_world', (el, p, t, lt) => {
  const k = c01(kf(el.k, p, 0));
  const A: [number, number] = [380, -20]; // Sumatra
  const B: [number, number] = [-60, 230]; // South Africa
  const mx = (A[0] + B[0]) / 2;
  const my = Math.min(A[1], B[1]) - 220;
  const n = 40;
  const pts = Array.from({ length: Math.max(2, Math.round(n * k)) }, (_, i) => {
    const u = (i / n);
    const x = (1 - u) * (1 - u) * A[0] + 2 * (1 - u) * u * mx + u * u * B[0];
    const y = (1 - u) * (1 - u) * A[1] + 2 * (1 - u) * u * my + u * u * B[1];
    return `${x.toFixed(0)},${y.toFixed(0)}`;
  });
  return S(
    <g opacity={1}>
      <path d="M-160,-260 C-60,-300 60,-260 120,-200 C160,-120 120,-40 60,0 C20,80 0,180 -40,260 C-90,240 -120,120 -150,40 C-220,-20 -240,-160 -160,-260 Z" fill={C.grid} stroke={C.paper} strokeOpacity={0.4} strokeWidth={3} />
      <path d="M160,-260 C320,-300 520,-280 600,-180 C620,-100 520,-60 420,-50 C360,-60 300,-120 240,-140 C200,-180 140,-220 160,-260 Z" fill={C.grid} stroke={C.paper} strokeOpacity={0.4} strokeWidth={3} />
      <path d="M340,-40 L420,0 L400,30 Z" fill={C.grid} stroke={C.paper} strokeOpacity={0.4} strokeWidth={3} />
      {k > 0 && <polyline points={pts.join(' ')} fill="none" stroke={C.lemon} strokeWidth={6} strokeDasharray="16 12" />}
      <circle cx={A[0]} cy={A[1]} r={14} fill={C.tangerine} />
      <circle cx={B[0]} cy={B[1]} r={14} fill={C.aqua} opacity={k > 0.95 ? 1 : 0.4} />
      {el.la && txt(el.la, A[0] + 30, A[1] + 60, 34, C.paper, 'start')}
      {el.lb && txt(el.lb, B[0] + 30, B[1] + 10, 34, C.paper, 'start', k > 0.95 ? 1 : 0)}
    </g>,
  );
});

/** A week strip (Mon..Sun); phones ring on the days in `ring` (indices) one by one (k = count), "?" on `q`. */
registerElement('x010_week', (el, p, t, lt) => {
  const days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
  const ring: number[] = el.ring ?? [0, 2, 4];
  const k = kf(el.k, p, 3);
  const q = c01(kf(el.q, p, 0));
  return S(
    <g opacity={1}>
      {days.map((d, i) => {
        const x = (i - 3) * 200;
        const r = ring.indexOf(i);
        const on = r >= 0 ? ez(k - r) : 0;
        return (
          <g key={d} transform={`translate(${x},0)`}>
            <rect x={-86} y={-110} width={172} height={220} rx={20} fill={C.grid} stroke={C.paper} strokeWidth={3} strokeOpacity={0.5} />
            {txt(d, 0, -64, 36, C.paper)}
            {on > 0 && <g opacity={on} transform={`rotate(${Math.sin(t * 30) * 8 * on * (k - r < 1.6 ? 1 : 0)})`}><rect x={-26} y={-10} width={52} height={90} rx={10} fill={C.flamingo} /><rect x={-18} y={0} width={36} height={60} rx={5} fill={C.paper} /></g>}
            {i === 6 && q > 0 && txt('?', 0, 70, 110, C.lemon, 'middle', q)}
          </g>
        );
      })}
    </g>,
  );
});

/** A small bison (side view, simple shapes, no face) running; flip = -1 to face left. */
registerElement('x010_bison', (el, p, t, lt) => {
  const f = el.flip ?? 1;
  const b = Math.sin(t * 12 + (el.ph ?? 0));
  return S(
    <g transform={`scale(${f * (el.s ?? 1)},${el.s ?? 1}) translate(0,${Math.abs(b) * -6})`} opacity={1}>
      <ellipse cx={0} cy={-60} rx={70} ry={40} fill="#6B4A2A" />
      <ellipse cx={50} cy={-70} rx={40} ry={44} fill="#4A3220" />
      <circle cx={84} cy={-58} r={20} fill="#4A3220" />
      {[-40, -10, 30, 54].map((x, i) => <rect key={i} x={x} y={-30} width={12} height={34} rx={4} fill="#3A2818" transform={`rotate(${(i % 2 ? 1 : -1) * b * 22},${x + 6},-30)`} />)}
    </g>,
  );
});

/** A big Lemon or Paper stamp-style card: "MYTH" (flamingo) or "FACT" (aqua). */
registerElement('x010_tag', (el, p, t, lt) => {
  const s = String(el.s ?? 'MYTH');
  const c = col(el.color ?? (s.startsWith('Fact') || s.startsWith('FACT') ? 'aqua' : 'flamingo'));
  const w = s.length * 34 + 90;
  const k = 1;
  return S(
    <g transform={`rotate(-8) scale(${1.2 - 0.2 * k})`} opacity={k}>
      <rect x={-w / 2} y={-50} width={w} height={100} rx={18} fill="none" stroke={c} strokeWidth={10} />
      {txt(s, 0, 22, 62, c)}
    </g>,
  );
});

/** A satellite that crosses the sky slowly (no face). */
registerElement('x010_sat', (el, p, t, lt) => S(
  <g transform={`rotate(${Math.sin(t) * 6})`} opacity={1}>
    <rect x={-30} y={-24} width={60} height={48} rx={8} fill="#C9CCDA" />
    <rect x={-130} y={-16} width={90} height={32} fill={C.cobalt} />
    <rect x={40} y={-16} width={90} height={32} fill={C.cobalt} />
    <circle cx={0} cy={36} r={10} fill={C.lemon} opacity={0.5 + 0.5 * Math.sin(t * 4)} />
  </g>,
));

/** A wilting crop row: plants droop as wilt 0..1 rises, each a little after the one before. */
registerElement('x010_crops', (el, p, t, lt) => {
  const wilt = kf(el.wilt, p, 0);
  const n = el.n ?? 9;
  return S(
    <g opacity={1}>
      <rect x={-n * 50} y={0} width={n * 100} height={24} fill="#5B4636" />
      {Array.from({ length: n }, (_, i) => {
        const w = c01(wilt * 1.6 - i * 0.07);
        const x = -n * 50 + 50 + i * 100;
        return (
          <g key={i} transform={`translate(${x},0)`}>
            <path d={`M0,0 Q${w * 30},-60 ${w * 50},${-110 + w * 60}`} fill="none" stroke={mix('#3C8C5A', ASH, w)} strokeWidth={8} strokeLinecap="round" />
            <ellipse cx={w * 50} cy={-110 + w * 60} rx={18} ry={30} fill={mix(C.lemon, ASH, w)} transform={`rotate(${w * 70},${w * 50},${-110 + w * 60})`} />
            {w > 0 && <rect x={-30} y={-8} width={60} height={8 + 10 * w} fill={ASH} opacity={w} />}
          </g>
        );
      })}
    </g>,
  );
});

/** A price tag whose number ticks up. v keyframed. */
registerElement('x010_price', (el, p, t, lt) => {
  const v = kf(el.v, p, 1);
  return S(
    <g transform={`rotate(${-6 + Math.sin(t * 1.3 + (el.ph ?? 0)) * 3})`} opacity={1}>
      <path d="M-70,-40 L60,-40 L90,0 L60,40 L-70,40 Z" fill={C.paper} />
      <circle cx={62} cy={0} r={8} fill={C.navy} />
      {txt('$' + v.toFixed(2), -8, 14, 36, C.ink)}
    </g>,
  );
});

/** A rectangle whose w and h can be keyframed. anchor: 'center' (default), 'bottom' (grows up from y), 'left' (grows right from x). */
registerElement('x010_rect', (el, p) => {
  const w = Math.max(0, kf(el.w, p, 100));
  const h = Math.max(0, kf(el.h, p, 100));
  const a = el.anchor ?? 'center';
  const x = a === 'left' ? 0 : -w / 2;
  const y = a === 'bottom' ? -h : -h / 2;
  return S(
    <rect x={x} y={y} width={w} height={h} rx={Math.min(el.rx ?? 12, w / 2, h / 2)} fill={col(el.fill ?? 'grid')} opacity={el.o ?? 1} />,
  );
});
