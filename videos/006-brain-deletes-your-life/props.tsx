// Video 006 props (why your brain deletes most of your life).
// Same rules as shared/engine/props.tsx: flat channel palette, drawn around (0,0),
// light from the top-right, no faces on props, every action driven by keyframed
// values so the scene data lands it on the narrator's word. Element types use the
// x006_ prefix so they never clash with shared props or other videos.
import React from 'react';
import { C, col } from '../../shared/brand/palette';
import type { El } from '../../shared/engine/Engine';
import { kf, step } from '../../shared/engine/kf';
import { GraphLine } from '../../shared/engine/curve';
import { registerElement } from '../../shared/engine/registry';
import { S, c01, ez, rnd, mix, label } from '../../shared/engine/props';
import './places';

const shade = (c: string, m = 0.3) => mix(c, C.deep, m);

/** Tiny flat icons used inside memory cards (no faces). Drawn in a 100-unit box. */
const el_bike = '#4A5A8C';
const cardIcon = (k: string, t: number, o = 1): React.ReactNode => {
  const p = C.ink;
  switch (k) {
    case 'alarm':
      return <g opacity={o}><circle r={30} fill={C.flamingo} /><circle r={22} fill={C.paper} /><path d="M0,-14 L0,0 L10,6" stroke={p} strokeWidth={5} fill="none" strokeLinecap="round" /><circle cx={-24} cy={-26} r={9} fill={C.flamingo} /><circle cx={24} cy={-26} r={9} fill={C.flamingo} /></g>;
    case 'bowl':
      return <g opacity={o}><path d="M-34,-4 L34,-4 A34,30 0 0 1 -34,-4Z" fill={C.cobalt} /><path d="M-10,-12 Q-6,-26 -12,-36 M6,-12 Q10,-26 4,-36" stroke={C.paper} strokeWidth={4} fill="none" strokeLinecap="round" opacity={0.6 + 0.3 * Math.sin(t * 3)} /></g>;
    case 'chat':
      return <g opacity={o}><rect x={-38} y={-30} width={44} height={30} rx={10} fill={C.aqua} /><rect x={-4} y={-4} width={44} height={30} rx={10} fill={C.lemon} /><circle cx={-24} cy={-15} r={3} fill={p} /><circle cx={-16} cy={-15} r={3} fill={p} /><circle cx={10} cy={11} r={3} fill={p} /><circle cx={18} cy={11} r={3} fill={p} /></g>;
    case 'laugh':
      return <g opacity={o}>{[0, 1, 2].map((i) => <text key={i} x={-30 + i * 22} y={8 - 6 * Math.abs(Math.sin(t * 6 + i))} fontFamily="Fredoka" fontWeight={600} fontSize={30} fill={C.tangerine}>ha</text>)}</g>;
    case 'dog':
      return <g opacity={o}><ellipse cx={0} cy={6} rx={30} ry={16} fill={C.tangerine} /><circle cx={30} cy={-10} r={14} fill={C.tangerine} /><path d={`M-28,2 Q-44,${-16 + 6 * Math.sin(t * 10)} -40,-26`} stroke={C.tangerine} strokeWidth={7} fill="none" strokeLinecap="round" /><rect x={-22} y={16} width={7} height={18} fill={shade(C.tangerine)} /><rect x={14} y={16} width={7} height={18} fill={shade(C.tangerine)} /></g>;
    case 'cake':
      return <g opacity={o}><rect x={-30} y={-6} width={60} height={34} rx={6} fill={C.flamingo} /><rect x={-30} y={-6} width={60} height={10} fill={C.paper} /><rect x={-3} y={-28} width={6} height={20} fill={C.lemon} /><path d={`M0,-30 q${4 * Math.sin(t * 8)},-8 0,-14`} fill={C.tangerine} /></g>;
    case 'globe':
      return <g opacity={o}><circle r={30} fill={C.cobalt} /><path d="M-14,-18 q10,6 4,16 q-10,6 -6,18 M10,-24 q12,10 6,22" stroke={C.aqua} strokeWidth={8} fill="none" strokeLinecap="round" /></g>;
    case 'bike':
      return <g opacity={o}><circle cx={-20} cy={12} r={15} fill="none" stroke={C.aqua} strokeWidth={5} /><circle cx={20} cy={12} r={15} fill="none" stroke={C.aqua} strokeWidth={5} /><path d="M-20,12 L-8,-10 L12,-10 L20,12 M-8,-10 L2,12 L-20,12 M2,12 L12,-10 L9,-20 L18,-22 M-8,-10 L-11,-18 M-17,-18 H-5" stroke={el_bike} strokeWidth={4.5} fill="none" strokeLinecap="round" strokeLinejoin="round" /></g>;
    case 'photo':
      return <g opacity={o}><rect x={-32} y={-26} width={64} height={52} rx={4} fill={C.paper} stroke={C.grid} strokeWidth={3} /><path d="M-26,18 L-8,-2 L4,10 L14,0 L26,18Z" fill={C.aqua} /><circle cx={16} cy={-12} r={6} fill={C.lemon} /></g>;
    case 'speech':
      return <g opacity={o}><rect x={-32} y={-24} width={64} height={38} rx={12} fill={C.lemon} /><path d="M-12,14 L-20,28 L2,14Z" fill={C.lemon} />{[-14, 0, 14].map((x) => <circle key={x} cx={x} cy={-5} r={4} fill={p} />)}</g>;
    case 'puzzle':
      return <g opacity={o}><path d="M-26,-26 L-6,-26 A8,8 0 1 1 6,-26 L26,-26 L26,-6 A8,8 0 1 1 26,6 L26,26 L-26,26Z" fill={C.grape} /></g>;
    case 'news':
      return <g opacity={o}><rect x={-30} y={-30} width={60} height={60} rx={4} fill={C.paper} /><rect x={-22} y={-22} width={44} height={10} fill={p} />{[0, 10, 20].map((y) => <rect key={y} x={-22} y={-4 + y} width={44} height={4} fill={C.grid} />)}</g>;
    case 'foot':
      return <g opacity={o}><ellipse cx={-8} cy={6} rx={10} ry={16} fill={C.tangerine} /><ellipse cx={12} cy={-10} rx={10} ry={16} fill={C.tangerine} /></g>;
    case 'calendar':
      return <g opacity={o}><rect x={-30} y={-28} width={60} height={56} rx={6} fill={C.paper} /><rect x={-30} y={-28} width={60} height={16} rx={6} fill={C.flamingo} /><text x={0} y={20} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={26} fill={p}>12</text></g>;
    case 'car':
      return <g opacity={o}><rect x={-34} y={-8} width={68} height={22} rx={8} fill={C.cobalt} /><path d="M-18,-8 L-10,-24 L14,-24 L22,-8Z" fill={C.cobalt} /><circle cx={-18} cy={16} r={8} fill={p} /><circle cx={18} cy={16} r={8} fill={p} /></g>;
    case 'glass':
      return <g opacity={o}>{[[-18, -10, 20], [8, -16, -30], [16, 10, 40], [-6, 14, 70]].map(([x, y, r], i) => <path key={i} d="M0,-18 L13,10 L-10,13Z" fill="#7FB8D8" opacity={0.85} transform={`translate(${x},${y}) rotate(${r})`} />)}</g>;
    case 'shirt-blue':
    case 'shirt-red':
      return <g opacity={o}><path d="M-18,-26 L-34,-14 L-26,0 L-18,-6 L-18,28 L18,28 L18,-6 L26,0 L34,-14 L18,-26 Q0,-16 -18,-26Z" fill={k === 'shirt-red' ? C.red : C.cobalt} /></g>;
    case 'tuesday':
      return <g opacity={o}><text x={0} y={10} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={26} fill={p}>TUESDAY</text></g>;
    case 'question':
      return <g opacity={o}><text x={0} y={16} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={52} fill={C.grape}>?</text></g>;
    case 'spoon':
      return <g opacity={o}><g transform="rotate(-35)"><ellipse cx={-20} cy={0} rx={17} ry={12} fill="#8E9BBF" /><ellipse cx={-21} cy={-1} rx={11} ry={7} fill="#B7C2DE" /><rect x={-6} y={-4} width={46} height={8} rx={4} fill="#8E9BBF" /></g></g>;
    case 'gift':
      return <g opacity={o}><rect x={-26} y={-8} width={52} height={38} rx={4} fill={C.aqua} /><rect x={-31} y={-20} width={62} height={15} rx={4} fill={mix(C.aqua, C.deep, 0.15)} /><rect x={-5} y={-20} width={10} height={50} fill={C.flamingo} /><path d="M0,-20 C-26,-44 -30,-20 0,-20 C30,-20 26,-44 0,-20Z" fill="none" stroke={C.flamingo} strokeWidth={6} /></g>;
    case 'letter':
      return <g opacity={o}><rect x={-34} y={-22} width={68} height={46} rx={5} fill="#DCE6FA" stroke={C.cobalt} strokeWidth={4} /><path d="M-32,-20 L0,6 L32,-20" fill="none" stroke={C.cobalt} strokeWidth={4} strokeLinejoin="round" /></g>;
    case 'star':
      return <g opacity={o}><path d="M0,-34 L10,-11 L34,-9 L16,8 L21,32 L0,19 L-21,32 L-16,8 L-34,-9 L-10,-11Z" fill={C.lemon} stroke={mix(C.lemon, C.tangerine, 0.5)} strokeWidth={3} /></g>;
    case 'face':
      return <g opacity={o}><circle r={30} fill={C.lemon} /><circle cx={-11} cy={-6} r={4} fill={p} /><circle cx={11} cy={-6} r={4} fill={p} /><path d="M-14,8 Q0,22 14,8" stroke={p} strokeWidth={4} fill="none" strokeLinecap="round" /></g>;
    case 'cupfull':
    case 'cuphalf':
      return <g opacity={o}><path d="M-24,-30 L-19,30 H19 L24,-30Z" fill="#CFE6F5" /><path d={k === 'cupfull' ? 'M-22.6,-22 L-18,28 H18 L22.6,-22Z' : 'M-20.6,4 L-18,28 H18 L20.6,4Z'} fill={C.cobalt} /><ellipse cy={k === 'cupfull' ? -22 : 4} rx={k === 'cupfull' ? 22 : 20} ry={4} fill="#7FA8FF" /></g>;
    case 'smell':
      return <g opacity={o}>{[-18, 0, 18].map((x, i) => <path key={x} d={`M${x},26 Q${x - 14 + 5 * Math.sin(t * 2 + i)},8 ${x},-6 T${x},-34`} stroke="#5FAE3A" strokeWidth={8} fill="none" strokeLinecap="round" />)}</g>;
    case 'exam':
      return <g opacity={o}><rect x={-28} y={-34} width={56} height={68} rx={5} fill="#DCE6FA" stroke="#8FA6D8" strokeWidth={3} /><path d="M-16,-16 l6,6 l10,-12 M-16,6 l6,6 l10,-12" stroke={C.aqua} strokeWidth={5} fill="none" strokeLinecap="round" /></g>;
    case 'moon':
      return <g opacity={o}><path d="M10,-30 A30,30 0 1 0 10,30 A38,38 0 0 1 10,-30Z" fill={C.lemon} /></g>;
    case 'tower':
      return <g opacity={o}>{[0, 1, 2, 3].map((i) => <rect key={i} x={-12} y={20 - i * 14} width={24} height={12} rx={3} fill={C.grape} />)}</g>;
    case 'button':
      return <g opacity={o}><ellipse cy={10} rx={30} ry={12} fill={shade(C.red)} /><ellipse cy={2} rx={30} ry={12} fill={C.red} /></g>;
    case 'clay':
      return <g opacity={o}><path d={`M-28,10 Q${-30 + 4 * Math.sin(t * 4)},-20 0,-24 Q30,-20 28,10 Q0,24 -28,10Z`} fill={C.flamingo} /></g>;
    default:
      return null;
  }
};

/** A memory card: a small Paper card with an icon. fade: icon fades (0..1); crumble: the card
 *  breaks into squares that drift up and fade (0..1); glow: soft lemon ring; soft: clay wobble;
 *  icon may be keyframed with step() to swap pictures (an edited memory). */
/** A stepped value that cross-fades: [previous, current, blend 0..1] where blend runs over `dur` seconds
 *  after the key, so a change of picture never pops. */
const mix01 = (a: number, b: number, k: number) => a + (b - a) * k;

const blendStep = (v: any, p: number, fb: string, sec: number, dur = 0.4): [string, string, number] => {
  if (!Array.isArray(v)) return [v ?? fb, v ?? fb, 1];
  let i = -1;
  for (let k = 0; k < v.length; k++) if (v[k][0] <= p) i = k;
  if (i < 0) return [v[0][1], v[0][1], 1];
  const prev = i > 0 ? v[i - 1][1] : v[i][1];
  const b = i > 0 ? c01(((p - v[i][0]) * Math.max(1, sec)) / dur) : 1;
  return [prev, v[i][1], b];
};

const Card: React.FC<{ el: El; p: number; t: number; sec: number }> = ({ el, p, t, sec }) => {
  const K = (v: any, fb = 0) => kf(v, p, fb);
  const s = K(el.s, 100) / 100;
  const fade = c01(K(el.fade, 0));
  const crumble = c01(K(el.crumble, 0));
  const glow = c01(K(el.glow, 0));
  const soft = c01(K(el.soft, 0));
  const [iconA, icon, ib] = blendStep(el.icon, p, 'tuesday', sec);
  const icon2 = step(el.icon2, p, '') as string;
  const w = 150, h = 120;
  const wob = soft * 6 * Math.sin(t * 5);
  if (crumble >= 1) return null;
  const pieces = 24;
  return (
    <g transform={`translate(${(el.vx ?? 0) * Math.max(0, p - (el.at ?? 0)) * sec},0) scale(${s})`}>
      {glow > 0 && crumble < 0.3 && <rect x={-w / 2 - 14} y={-h / 2 - 14} width={w + 28} height={h + 28} rx={26} fill="none" stroke={C.lemon} strokeWidth={6} opacity={glow * (1 - crumble / 0.3) * (0.6 + 0.2 * Math.sin(t * 3))} />}
      {crumble <= 0 ? (
        <g transform={`skewX(${wob}) scale(${1 + soft * 0.04 * Math.sin(t * 7)},${1 - soft * 0.04 * Math.sin(t * 7)})`}>
                    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={16} fill={mix(C.paper, C.grid, fade * 0.55)} />
          <rect x={-w / 2} y={-h / 2} width={w * 0.18} height={h} rx={16} fill={C.deep} opacity={0.06} />
          <g transform={`translate(0,${el.text ? -8 : 4})`}>
            {ib < 1 && <g transform={`scale(${1 - 0.25 * ez(ib)})`}>{cardIcon(iconA, t, (1 - fade) * (1 - ez(ib)))}</g>}
            <g transform={`scale(${0.75 + 0.25 * ez(ib)})`}>{cardIcon(icon, t, (1 - fade) * ez(ib))}</g>
          </g>
          {icon2 && <g transform="translate(34,26) scale(0.45)">{cardIcon(icon2, t, 1 - fade)}</g>}
          {el.text && <text x={0} y={h / 2 - 12} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={17} fill={C.ink} opacity={0.7 * (1 - fade)}>{el.text}</text>}
        </g>
      ) : (
        <g>
          {Array.from({ length: pieces }, (_, i) => {
            const cx = -w / 2 + ((i % 6) + 0.5) * (w / 6);
            const cy = -h / 2 + (Math.floor(i / 6) + 0.5) * (h / 4);
            const d = c01((crumble - rnd(i, 2) * 0.35) / 0.65);
            const e = ez(d);
            return <rect key={i} x={cx - w / 12 + (rnd(i, 5) - 0.5) * 60 * e} y={cy - h / 8 - (el.rise ?? 110) * e * (0.6 + rnd(i, 7))} width={w / 6 + 1 - 3 * c01(crumble / 0.2)} height={h / 4 + 1 - 3 * c01(crumble / 0.2)} rx={4} fill={mix(C.paper, C.grid, mix01(fade * 0.55, 0.55, c01(crumble / 0.25)))} opacity={(1 - e) * 0.95} transform={`rotate(${(rnd(i, 9) - 0.5) * 90 * e},${cx},${cy})`} />;
          })}
          {crumble < 0.25 && <g opacity={1 - ez(crumble / 0.25)}><g transform={`translate(0,${el.text ? -8 : 4})`}>{cardIcon(icon, t, 1 - fade)}</g></g>}
        </g>
      )}
    </g>
  );
};

// Side view, facing right: cerebrum, cerebellum at the back, brain stem.
const BRAIN = 'M-160,10 C-175,-60 -120,-128 -30,-134 C50,-140 140,-108 165,-40 C182,8 160,58 118,72 C86,82 52,72 20,80 C-10,88 -40,96 -80,92 C-130,88 -155,52 -160,10Z';
const CEREB = 'M-140,62 C-150,96 -112,124 -70,120 C-40,117 -30,98 -40,82 C-70,92 -110,90 -140,62Z';
const STEM = 'M-48,84 C-40,110 -36,140 -30,168 L-2,168 C-6,140 -6,108 4,80Z';
const GYRI = [
  'M-120,-60 C-100,-90 -60,-96 -40,-70',
  'M-130,-10 C-110,-40 -80,-36 -70,-10 C-62,10 -40,6 -30,-20',
  'M-20,-110 C-10,-80 -30,-60 -10,-40 C6,-24 0,0 -12,20',
  'M20,-118 C40,-96 30,-70 50,-56 C70,-44 96,-60 110,-84',
  'M60,-20 C86,-10 120,-24 140,-50',
  'M-60,40 C-20,20 30,24 70,10 C98,0 120,14 150,10',
  'M90,40 C110,56 130,50 150,36',
];

export function draw006(el: El, p: number, t: number, lt: number, sceneSec: number): React.ReactNode | undefined {
  const K = (v: any, fb = 0) => kf(v, p, fb);
  switch (el.t) {
    case 'x006_card':
      return S(<Card el={el} p={p} t={t} sec={sceneSec} />);

    /** Flat brain. hip: hippocampus glow 0..1 (two seahorse glows; hipL/hipR override each);
     *  button: delete button rises 0..1, press 0..1; full: "Storage full" bar 0..1;
     *  drawers: opens into three labelled drawers 0..1. */
    case 'x006_brain': {
      const s = K(el.s, 100) / 100;
      const hipL = c01(K(el.hipL ?? el.hip, 0.35));
      const hipR = c01(K(el.hipR ?? el.hip, 0.35));
      const btn = c01(K(el.button, 0));
      const press = c01(K(el.press, 0));
      const full = c01(K(el.full, 0));
      const dr = ez(K(el.drawers, 0));
      const breathe = 1 + 0.012 * Math.sin(t * 1.7);
      const sea = (x: number, k: number, flip = 1) => (
        <g transform={`translate(${x},34) scale(${flip * 0.8},0.8)`}>
          <path d="M0,-30 C16,-30 18,-10 6,-4 C-4,2 4,16 14,18 C6,30 -14,26 -10,10 C-8,0 -18,-8 -10,-20 C-8,-26 -4,-30 0,-30Z" fill={C.aqua} opacity={0.25 + 0.75 * k} />
          {k > 0.5 && <circle r={40} fill={C.aqua} opacity={(k - 0.5) * 0.35 * (0.8 + 0.2 * Math.sin(t * 3))} />}
        </g>
      );
      const btnY = -120 - 60 * ez(btn) + 12 * ez(press) * (1 - ez((press - 0.6) / 0.4));
      return S(
        <g transform={`scale(${s * breathe})`}>
          {btn > 0 && (
            <g opacity={ez(btn / 0.3)} transform={`translate(0,${btnY})`}>
              <rect x={-14} y={10} width={28} height={60} fill={shade(C.grape, 0.45)} />
              <ellipse cy={14} rx={56} ry={20} fill={shade(C.red)} />
              <ellipse cy={4 + 8 * ez(press)} rx={56} ry={20} fill={C.red} />
              <text x={0} y={12 + 8 * ez(press)} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={22} fill={C.paper}>Delete</text>
            </g>
          )}
          <g opacity={1 - dr}>
            <path d={STEM} fill={shade(C.grape, 0.45)} />
            <path d={CEREB} fill={shade(C.grape, 0.2)} />
            {[0, 1, 2].map((i) => <path key={i} d={`M${-132 + i * 8},${74 + i * 12} C${-110},${92 + i * 10} ${-70},${94 + i * 8} ${-44},${86 + i * 6}`} stroke={shade(C.grape, 0.45)} strokeWidth={4} fill="none" strokeLinecap="round" />)}
            <path d={BRAIN} fill={shade(C.grape, 0.3)} transform="translate(-8,8)" />
            <path d={BRAIN} fill={C.grape} />
            <path d="M-30,-126 C40,-134 120,-104 150,-50" stroke={mix(C.grape, C.paper, 0.35)} strokeWidth={10} fill="none" strokeLinecap="round" opacity={0.55} />
            {GYRI.map((d, i) => <path key={i} d={d} stroke={shade(C.grape, 0.32)} strokeWidth={7} fill="none" strokeLinecap="round" />)}
            {sea(-40, hipL, -1)}
            {sea(8, hipR)}
          </g>
          {dr > 0 && (['Events', 'Facts', 'Skills'] as const).map((n, i) => {
            const x = (i - 1) * 190 * dr;
            const lit = c01(K(el.lit?.[i], 0));
            return (
              <g key={n} transform={`translate(${x},0)`} opacity={dr}>
                <rect x={-80} y={-70} width={160} height={150} rx={18} fill={C.grape} />
                <rect x={-60} y={-50} width={120} height={70} rx={10} fill={mix(C.grid, C.lemon, lit * 0.25)} />
                <g transform="translate(0,-15) scale(0.9)">{cardIcon(['cake', 'globe', 'bike'][i], t, 0.4 + 0.6 * lit)}</g>
                <text x={0} y={58} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={30} fill={C.paper}>{n}</text>
              </g>
            );
          })}
          {full > 0 && (
            <g opacity={full} transform="translate(0,150)">
              <rect x={-150} y={-20} width={300} height={40} rx={20} fill={C.grid} />
              <rect x={-150} y={-20} width={300 * (0.6 + 0.4 * full)} height={40} rx={20} fill={C.red} />
              <text x={0} y={10} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={24} fill={C.paper}>Storage full?</text>
            </g>
          )}
        </g>,
      );
    }

    /** The forgetting curve. pts: [[xLabel, value%]...] drawn on axes w x h.
     *  n: how many points are shown (keyframed, fractional fades the next one in);
     *  draw: the joining line draws 0..1; glow 0..1. */
    case 'x006_curve': {
      const w = el.w ?? 900, h = el.h ?? 460;
      const pts: [string, number][] = el.pts ?? [['20 min', 58], ['1 hour', 44], ['1 day', 34], ['1 month', 21]];
      const xs = el.xs ?? [0.12, 0.3, 0.55, 0.95];
      const n = K(el.n, pts.length);
      const draw = c01(K(el.draw, 0));
      const glow = c01(K(el.glow, 0));
      const P = pts.map(([, v], i) => [-w / 2 + xs[i] * w, h / 2 - (v / 100) * h] as [number, number]);
      const start: [number, number] = [-w / 2, -h / 2];
      const all = [start, ...P];
      // smooth decay through the points, sampled densely
      const curve: [number, number][] = [];
      for (let i = 0; i <= 120; i++) {
        const u = i / 120;
        const xx = -w / 2 + u * w;
        let j = 0; while (j < all.length - 2 && all[j + 1][0] < xx) j++;
        const [a, b] = [all[j], all[j + 1]];
        const f = c01((xx - a[0]) / Math.max(1, b[0] - a[0]));
        const g = 1 - Math.pow(1 - f, 1.8);
        curve.push([xx, a[1] + (b[1] - a[1]) * g]);
      }
      const at = (u: number): [number, number] => {
        const q = c01(u) * (curve.length - 1);
        const j = Math.min(curve.length - 2, Math.floor(q));
        return [curve[j][0] + (curve[j + 1][0] - curve[j][0]) * (q - j), curve[j][1] + (curve[j + 1][1] - curve[j][1]) * (q - j)];
      };
      return S(
        <g>
          <path d={`M${-w / 2},${-h / 2 - 20} L${-w / 2},${h / 2} L${w / 2 + 20},${h / 2}`} stroke={C.paper} strokeWidth={5} fill="none" opacity={0.7} strokeLinecap="round" />
          {el.start ? <g><circle cx={-w / 2} cy={-h / 2} r={16} fill={C.lemon} /><text x={-w / 2 + 30} y={-h / 2 - 12} fontFamily="Fredoka" fontWeight={600} fontSize={34} fill={C.lemon}>{el.start}</text></g> : <text x={-w / 2 - 20} y={-h / 2} textAnchor="end" fontFamily="Inter" fontWeight={600} fontSize={22} fill={C.paper} opacity={0.7}>{el.yLabel ?? '100%'}</text>}
          <text x={w / 2} y={h / 2 + 70} textAnchor="end" fontFamily="Inter" fontWeight={600} fontSize={22} fill={C.paper} opacity={0.7}>{el.xLabel ?? 'time'}</text>
          {draw > 0 && <GraphLine f={at} k={draw} color={C.aqua} width={10 + 6 * glow} opacity={0.9} tip={draw < 1} />}
          {P.map(([x, y], i) => {
            const k = ez(n - i);
            if (k <= 0) return null;
            return (
              <g key={i} transform={`translate(${x},${y}) scale(${0.6 + 0.4 * k})`} opacity={k}>
                <circle r={16} fill={C.lemon} />
                <text x={22} y={-26} textAnchor="start" fontFamily="Fredoka" fontWeight={600} fontSize={34} fill={C.lemon}>{el.says?.[i] ?? `${pts[i][1]}%`}</text>
                <text x={0} y={h / 2 - y + 40} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={30} fill={C.paper}>{pts[i][0]}</text>
              </g>
            );
          })}
        </g>,
      );
    }

    /** A thick diary. open 0..1 opens the cover; riffle 0..1 flips pages. */
    case 'x006_diary': {
      const s = K(el.s, 100) / 100;
      const open = c01(K(el.open, 0));
      const rif = K(el.riffle, 0);
      const cx = Math.cos(Math.PI * ez(open)); // 1 = closed on the right, -1 = lying open on the left
      const lines = (x: number, o = 1) => [-38, -18, 2, 22, 42].map((y, i) => <rect key={y} x={x} y={y - 3} width={110 - 26 * rnd(i, 3)} height={5} rx={2} fill="#A9A3BE" opacity={o} />);
      return S(
        <g transform={`scale(${s})`}>
          <rect x={-94} y={-66} width={190} height={138} rx={9} fill={shade(C.flamingo, 0.2)} />
          <rect x={-90} y={-60} width={178} height={126} rx={5} fill={C.paper} />{lines(-66)}
          {Array.from({ length: 7 }, (_, i) => {
            const a = c01(rif * 7 - i); if (a <= 0 || a >= 1) return null;
            return <rect key={i} x={0} y={-59} width={176} height={124} rx={4} fill={mix(C.paper, '#C9C3DC', 0.35)} stroke="#C9C3DC" strokeWidth={1.5} transform={`translate(-90,0) scale(${Math.cos(a * Math.PI)},1)`} />;
          })}
          <g transform={`translate(-90,0) scale(${Math.abs(cx) < 0.02 ? 0.02 : cx},1)`}>
            <rect x={-2} y={-66} width={188} height={138} rx={9} fill={C.flamingo} />
            {cx > 0 ? <g><rect x={34} y={-38} width={122} height={38} rx={7} fill={C.paper} />{el.text && <text x={95} y={-10} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={27} fill={C.ink}>{el.text}</text>}<rect x={150} y={-66} width={10} height={138} fill={C.lemon} /></g>
              : <g><rect x={0} y={-60} width={180} height={126} rx={5} fill={C.paper} />{lines(36)}</g>}
          </g>
        </g>,
      );
    }

    /** Ring scanner with a sliding bed. slide 0..1 moves the bed (and what rides on it) in. */
    case 'x006_scanner': {
      const s = K(el.s, 100) / 100;
      return S(
        <g transform={`scale(${s})`}>
          <defs><linearGradient id="sc6" x1={0} y1={0} x2={1} y2={0}><stop offset={0} stopColor="#AFC1EA" /><stop offset={0.7} stopColor="#E9EFFB" /><stop offset={1} stopColor="#C6D4F2" /></linearGradient><radialGradient id="sc6h"><stop offset={0.2} stopColor="#24407E" /><stop offset={1} stopColor="#131B40" /></radialGradient></defs>
          <path d="M-20,128 H240 L226,96 H-6Z" fill="#8FA6D8" />
          <ellipse cx={110} cy={0} rx={134} ry={132} fill="url(#sc6)" /><ellipse cx={110} cy={0} rx={92} ry={92} fill="#8FA6D8" /><ellipse cx={110} cy={0} rx={84} ry={84} fill="url(#sc6h)" />
          {[0, 1, 2].map((i) => { const u = (t * 0.45 + i / 3) % 1; return <ellipse key={i} cx={110} cy={0} rx={84 - 70 * u} ry={84 - 70 * u} fill="none" stroke={C.aqua} strokeWidth={3} opacity={0.5 * Math.sin(u * Math.PI)} />; })}
          {Array.from({ length: 10 }, (_, i) => <circle key={i} cx={110 + 113 * Math.cos(i * 0.628 + t * 0.5)} cy={112 * Math.sin(i * 0.628 + t * 0.5)} r={5} fill={i % 3 ? C.cobalt : C.lemon} />)}
          <rect x={-228} y={76} width={52} height={54} fill="#8FA6D8" /><rect x={-260} y={60} width={420} height={20} rx={10} fill="#F2F6FE" /><rect x={-260} y={72} width={420} height={10} rx={5} fill="#AFC1EA" />
        </g>,
      );
    }

    /** A mouse silhouette (dot eye, no mouth). run 0..1 bobs it; wheel: draws a running wheel behind. */
    case 'x006_mouse': {
      const s = K(el.s, 100) / 100;
      const run = c01(K(el.run, 0));
      const c = col(el.color ?? '#B9B4C9');
      const bob = run * 4 * Math.sin(t * 18);
      const spin = t * 400 * run;
      return S(
        <g transform={`scale(${s * (el.flip ? -1 : 1)},${s})`}>
          {el.wheel && <g transform="translate(0,-10)"><circle r={90} fill="none" stroke={C.paper} strokeWidth={8} opacity={0.8} />{Array.from({ length: 8 }, (_, i) => <line key={i} x1={0} y1={0} x2={0} y2={-90} stroke={C.paper} strokeWidth={4} opacity={0.5} transform={`rotate(${i * 45 + spin})`} />)}<rect x={-6} y={0} width={12} height={110} fill={C.paper} opacity={0.6} /></g>}
          <g transform={`translate(0,${40 + bob})`}>
            <ellipse cx={0} cy={0} rx={46} ry={28} fill={c} />
            <ellipse cx={-6} cy={6} rx={40} ry={20} fill={shade(c, 0.12)} opacity={0.5} />
            <circle cx={40} cy={-12} r={22} fill={c} />
            <circle cx={30} cy={-34} r={14} fill={c} /><circle cx={30} cy={-34} r={8} fill={C.flamingo} opacity={0.7} />
            <circle cx={50} cy={-16} r={4} fill={C.ink} />
            <circle cx={62} cy={-8} r={4} fill={C.flamingo} />
            <path d={`M-44,4 Q-80,${-10 + 10 * Math.sin(t * 4)} -96,10`} stroke={c} strokeWidth={5} fill="none" strokeLinecap="round" />
          </g>
        </g>,
      );
    }

    /** A fruit fly (dot eyes only). Wings flap. */
    case 'x006_fly': {
      const s = K(el.s, 100) / 100;
      const flap = Math.sin(t * 40);
      return S(
        <g transform={`scale(${s * (el.flip ? -1 : 1)},${s}) rotate(${4 * Math.sin(t * 3)})`}>
          <ellipse cx={-10} cy={-22} rx={30} ry={12} fill={C.paper} opacity={0.55} transform={`rotate(${-25 + 20 * flap},0,-10)`} />
          <ellipse cx={10} cy={-22} rx={30} ry={12} fill={C.paper} opacity={0.45} transform={`rotate(${25 - 20 * flap},0,-10)`} />
          <ellipse cx={-6} cy={0} rx={26} ry={14} fill={C.tangerine} />
          {[-18, -8, 2].map((x) => <rect key={x} x={x} y={-12} width={4} height={24} fill={shade(C.tangerine, 0.3)} />)}
          <circle cx={24} cy={-4} r={12} fill={shade(C.tangerine, 0.1)} />
          <circle cx={30} cy={-8} r={6} fill={C.red} />
        </g>,
      );
    }

    /** Two brain cells joined by n bridges (synapses). w: bridge thickness (keyframed). */
    case 'x006_synapse': {
      const s = K(el.s, 100) / 100;
      const bw = K(el.w, 14);
      const n = el.n ?? 7;
      return S(
        <g transform={`scale(${s})`}>
          {Array.from({ length: n }, (_, i) => {
            const y = -150 + (i / (n - 1)) * 300;
            const thick = bw * (0.7 + 0.6 * rnd(i, 4));
            return <path key={i} d={`M-170,${y * 0.6} C-60,${y - 30 + 10 * Math.sin(t + i)} 60,${y + 30} 170,${y * 0.6}`} stroke={C.lemon} strokeWidth={thick} fill="none" strokeLinecap="round" opacity={0.85} />;
          })}
          <circle cx={-260} cy={0} r={130} fill={shade(C.cobalt, 0.25)} transform="translate(-8,8)" />
          <circle cx={-260} cy={0} r={130} fill={C.cobalt} /><circle cx={-226} cy={-38} r={74} fill={mix(C.cobalt, C.paper, 0.3)} opacity={0.45} /><circle cx={-260} cy={0} r={44} fill={shade(C.cobalt, 0.35)} opacity={0.7} /><circle cx={-260} cy={0} r={18} fill={C.lemon} opacity={0.5 + 0.4 * Math.sin(t * 2 + -260)} />
          <circle cx={260} cy={0} r={130} fill={shade(C.flamingo, 0.25)} transform="translate(-8,8)" />
          <circle cx={260} cy={0} r={130} fill={C.flamingo} /><circle cx={294} cy={-38} r={74} fill={mix(C.flamingo, C.paper, 0.3)} opacity={0.45} /><circle cx={260} cy={0} r={44} fill={shade(C.flamingo, 0.35)} opacity={0.7} /><circle cx={260} cy={0} r={18} fill={C.lemon} opacity={0.5 + 0.4 * Math.sin(t * 2 + 260)} />
        </g>,
      );
    }

    /** A mixer board. lv: list of base levels (0..1); up: day boost 0..1 (sliders rise in turn);
     *  down: everything lowered by the same amount 0..1; jit: jitter 0..1. */
    case 'x006_sliders': {
      const lv: number[] = el.lv ?? [0.35, 0.8, 0.45, 0.3, 0.9, 0.5, 0.4, 0.7];
      const up = K(el.up, 0);
      const down = K(el.down, 0);
      const jit = K(el.jit, 0);
      const w = 90, H = 320;
      return S(
        <g>
          <rect x={-lv.length * w / 2 - 30} y={-H / 2 - 40} width={lv.length * w + 60} height={H + 80} rx={24} fill={C.grid} />
          {lv.map((v, i) => {
            const x = -lv.length * w / 2 + (i + 0.5) * w;
            const boost = 0.15 * ez(up * lv.length - i);
            const lvl = c01(v * 0.75 + boost - 0.3 * down + jit * 0.03 * Math.sin(t * 13 + i * 2));
            const y = H / 2 - lvl * H;
            const strong = v >= 0.7;
            return (
              <g key={i}>
                <rect x={x - 5} y={-H / 2} width={10} height={H} rx={5} fill={C.deep} />
                <rect x={x - 5} y={y} width={10} height={H / 2 - y} rx={5} fill={strong ? C.aqua : C.grape} opacity={0.6} />
                <rect x={x - 28} y={y - 14} width={56} height={28} rx={8} fill={strong ? C.aqua : C.paper} />
              </g>
            );
          })}
        </g>,
      );
    }

    /** A door frame with a door that swings open (open 0..1). */
    case 'x006_doorway': {
      const s = K(el.s, 100) / 100;
      const open = ez(K(el.open, 0.8));
      return S(
        <g transform={`scale(${s})`}>
          <rect x={-110} y={-300} width={220} height={300} fill={C.deep} opacity={0.7} />
          <path d={`M-110,0 L-110,-300 L${-110 + 220 * (1 - open * 0.75)},${-300 + 30 * open} L${-110 + 220 * (1 - open * 0.75)},${0 - 10 * open}Z`} fill={C.tangerine} />
          <circle cx={-110 + 200 * (1 - open * 0.75)} cy={-150} r={8} fill={C.lemon} />
          <path d="M-130,0 L-130,-320 L130,-320 L130,0" stroke={C.paper} strokeWidth={22} fill="none" strokeLinejoin="round" />
        </g>,
      );
    }

    /** A flat car (no face). colour, flip, bump 0..1 rocks it. */
    case 'x006_car': {
      const s = K(el.s, 100) / 100;
      const c = col(el.color ?? 'cobalt');
      const bump = K(el.bump, 0);
      return S(
        <g transform={`scale(${s * (el.flip ? -1 : 1)},${s}) rotate(${-6 * Math.sin(bump * Math.PI)})`}>
          <rect x={-80} y={-20} width={160} height={46} rx={16} fill={c} />
          <path d="M-46,-20 L-26,-56 L30,-56 L52,-20Z" fill={c} />
          <path d="M-34,-24 L-20,-48 L0,-48 L0,-24Z M8,-24 L8,-48 L26,-48 L40,-24Z" fill={C.paper} opacity={0.7} />
          <rect x={-80} y={4} width={160} height={22} rx={10} fill={shade(c)} />
          <circle cx={-46} cy={28} r={18} fill={C.ink} /><circle cx={46} cy={28} r={18} fill={C.ink} />
          <circle cx={74} cy={-6} r={6} fill={C.lemon} />
        </g>,
      );
    }

    /** Star seen in a mirror, with the traced line. draw 0..1; wob: how wobbly the line is. */
    case 'x006_mirror': {
      const s = K(el.s, 100) / 100;
      const draw = c01(K(el.draw, 0));
      const wob = K(el.wob, 1);
      const pts = Array.from({ length: 11 }, (_, i) => {
        const a = (i / 10) * Math.PI * 2 - Math.PI / 2;
        const r = i % 2 ? 50 : 120;
        return [Math.cos(a) * r, Math.sin(a) * r];
      });
      const line: string[] = [];
      const N = 100;
      for (let j = 0; j <= Math.round(N * draw); j++) {
        const u = (j / N) * 10;
        const i = Math.min(9, Math.floor(u));
        const f = u - i;
        const x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f + wob * 14 * Math.sin(j * 1.7) * rnd(j, 3);
        const y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f + wob * 14 * Math.cos(j * 2.3) * rnd(j, 6);
        line.push(`${x.toFixed(1)},${y.toFixed(1)}`);
      }
      return S(
        <g transform={`scale(${s})`}>
          <rect x={-170} y={-170} width={340} height={340} rx={20} fill={C.grid} />
          <polygon points={pts.map((q) => q.join(',')).join(' ')} fill="none" stroke={C.paper} strokeWidth={26} strokeLinejoin="round" opacity={0.25} />
          {draw > 0 && <polyline points={line.join(' ')} fill="none" stroke={C.flamingo} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" />}
          <rect x={-170} y={-230} width={340} height={44} rx={10} fill={mix(C.cobalt, C.paper, 0.5)} opacity={0.6} />
        </g>,
      );
    }

    /** A friendly dog silhouette (dot eye, no mouth). wag: tail speed 0..1. */
    case 'x006_dog': {
      const s = K(el.s, 100) / 100;
      const wag = K(el.wag, 1);
      const c = col(el.color ?? 'tangerine');
      const walk = K(el.walk, 0);
      const leg = (x: number, ph: number) => <rect x={x} y={30} width={14} height={50} rx={6} fill={shade(c, 0.25)} transform={`rotate(${walk * 18 * Math.sin(t * 9 + ph)},${x + 7},30)`} />;
      return S(
        <g transform={`scale(${s * (el.flip ? -1 : 1)},${s})`}>
          {leg(-60, 0)}{leg(-36, Math.PI)}{leg(30, Math.PI)}{leg(54, 0)}
          <ellipse cx={0} cy={10} rx={90} ry={44} fill={c} />
          <circle cx={92} cy={-36} r={40} fill={c} />
          <ellipse cx={74} cy={-66} rx={16} ry={28} fill={shade(c, 0.25)} transform="rotate(-20,74,-66)" />
          <ellipse cx={128} cy={-26} rx={18} ry={14} fill={shade(c, 0.15)} />
          <circle cx={136} cy={-30} r={7} fill={C.ink} />
          <circle cx={104} cy={-46} r={6} fill={C.ink} />
          <path d={`M-86,0 Q-130,${-40 + 30 * Math.sin(t * 14 * wag)} -120,-80`} stroke={c} strokeWidth={14} fill="none" strokeLinecap="round" />
        </g>,
      );
    }

    /** A film strip of n frames. snip 0..1: frames (except `keep` indexes) drop and fade. */
    case 'x006_film': {
      const n = el.n ?? 9;
      const keep: number[] = el.keep ?? [2, 5, 7];
      const snip = K(el.snip, 0);
      const fw = 150, fh = 110;
      return S(
        <g>
          {Array.from({ length: n }, (_, i) => {
            const kept = keep.includes(i);
            const d = kept ? 0 : ez(snip * 1.6 - rnd(i, 4) * 0.6);
            const x = (i - (n - 1) / 2) * (fw + 12);
            return (
              <g key={i} transform={`translate(${x},${300 * d * d}) rotate(${(rnd(i, 8) - 0.5) * 50 * d})`} opacity={1 - d * 0.85}>
                <rect x={-fw / 2 - 6} y={-fh / 2 - 26} width={fw + 12} height={fh + 52} fill={C.ink} />
                {[-1, 1].map((sd) => [0, 1, 2, 3].map((j) => <rect key={sd + '-' + j} x={-fw / 2 + 6 + j * 38} y={sd * (fh / 2 + 13) - 6} width={18} height={12} rx={3} fill={C.navy} />))}
                <rect x={-fw / 2} y={-fh / 2} width={fw} height={fh} fill={kept ? mix(C.lemon, C.paper, 0.5) : mix(C.paper, C.grid, 0.4)} />
                <g transform="translate(0,4) scale(0.9)">{cardIcon(['alarm', 'bowl', 'cake', 'chat', 'car', 'dog', 'news', 'bike', 'photo'][i % 9], t, kept ? 1 : 0.5)}</g>
              </g>
            );
          })}
        </g>,
      );
    }

    /** A grid of dots (days, or people). n dots in cols columns; lit: fraction lit (lemon);
     *  dim: 0..1 dims every dot not in the kept set (keep fraction stays bright). */
    case 'x006_dots': {
      const cols = el.cols ?? 60;
      const rows = el.rows ?? 30;
      const gap = el.gap ?? 22;
      const r = el.r ?? 6;
      const grow = c01(K(el.grow, 1));
      const lit = c01(K(el.lit, 0));
      const dim = c01(K(el.dim, 0));
      const keep = typeof el.keep === 'number' ? el.keep : 0.03;
      const pal = [C.flamingo, C.tangerine, C.grape, C.aqua, C.lemon, C.cobalt];
      const out: React.ReactNode[] = [];
      const total = cols * rows;
      for (let i = 0; i < total; i++) {
        const cx = (i % cols - (cols - 1) / 2) * gap;
        const cy = (Math.floor(i / cols) - (rows - 1) / 2) * gap;
        const order = rnd(i, 11);
        const g = c01((grow - order * 0.8) / 0.2);
        if (g <= 0) continue;
        const isLit = rnd(i, 17) < lit;
        const kept = el.keep === 'lit' ? isLit : rnd(i, 13) < keep;
        const base = el.mixed ? pal[i % 6] : C.paper;
        const o = (kept ? 1 : 1 - 0.8 * dim) * g;
        if (el.person) { out.push(<g key={i} transform={`translate(${cx},${cy}) scale(${(r / 10) * (0.6 + 0.4 * g)})`} opacity={o} fill={isLit ? C.lemon : '#8D86C8'}><circle cy={-22} r={11} /><path d="M-17,22 V6 Q-17,-8 0,-8 Q17,-8 17,6 V22Z" /></g>); continue; }
        out.push(<circle key={i} cx={cx} cy={cy} r={r * (kept && dim > 0 ? 1 + 0.4 * dim : 1)} fill={isLit ? C.lemon : base} opacity={o * (el.mixed && !isLit ? 0.55 : 0.85)} />);
      }
      return S(<g>{out}</g>);
    }

    /** A flat crescent moon (lemon), gently bobbing. s: size. */
    case 'x006_moon': {
      const R = (K(el.s, 100) / 100) * 70;
      return S(
        <g transform={`translate(0,${4 * Math.sin(t * 1.3)}) rotate(-20)`}>
          <path d={`M0,${-R} A${R},${R} 0 1 0 0,${R} A${R * 0.72},${R} 0 1 1 0,${-R}Z`} fill={C.lemon} />
        </g>,
      );
    }

    /** n synapse sizes as bars, smallest to largest, growing in one after another. grow: 0..1 (keyframed). */
    case 'x006_sizes': {
      const n = el.n ?? 26;
      const grow = c01(K(el.grow, 1));
      const gap = 46, bw = 34;
      return S(
        <g>
          <rect x={-(n * gap) / 2 - 30} y={6} width={n * gap + 60} height={10} rx={5} fill={C.paper} opacity={0.5} />
          {Array.from({ length: n }, (_, i) => {
            const g = ez(c01((grow - (i / n) * 0.75) / 0.25));
            const h = (24 + i * 12) * g;
            const x = (i - (n - 1) / 2) * gap - bw / 2;
            return <rect key={i} x={x} y={-h} width={bw} height={h} rx={8} fill={i % 5 === 0 ? C.lemon : C.aqua} opacity={0.35 + 0.65 * g} />;
          })}
          <text x={-(n * gap) / 2} y={56} fontFamily="Inter" fontWeight={600} fontSize={28} fill={C.paper} opacity={grow}>Small</text>
          <text x={(n * gap) / 2} y={56} textAnchor="end" fontFamily="Inter" fontWeight={600} fontSize={28} fill={C.paper} opacity={grow}>Large</text>
        </g>,
      );
    }

    /** A conveyor belt carrying cards; most fall off the end, kept ones get a gold KEEP stamp.
     *  run: belt progress 0..1. */
    case 'x006_belt': {
      const run = K(el.run, 0);
      const keepIdx: number[] = el.keep ?? [2, 6];
      const n = 9;
      const L = 900;
      return S(
        <g transform={`scale(${(el.s ?? 100) / 100})`}>
          <rect x={-L / 2} y={70} width={L} height={34} rx={17} fill={C.grid} />
          {Array.from({ length: 12 }, (_, i) => <circle key={i} cx={-L / 2 + 20 + i * 78} cy={87} r={10} fill={C.navy} transform={`rotate(${t * 200},${-L / 2 + 20 + i * 78},87)`} />)}
          <path d={`M${L / 2 + 40},140 L${L / 2 + 40},230 L${L / 2 + 200},230 L${L / 2 + 200},140`} stroke={C.paper} strokeWidth={10} fill={C.deep} opacity={0.8} />
          {Array.from({ length: n }, (_, i) => {
            const pos = run * (n + 3) - i; // cards enter one by one from the left
            if (pos <= 0) return null;
            const x = -L / 2 - 80 + pos * 140;
            const kept = keepIdx.includes(i);
            const over = Math.max(0, x - L / 2);
            const fall = kept ? 0 : over;
            const fx = kept ? Math.min(x, L / 2 - 80 - (keepIdx.indexOf(i)) * 170) : x;
            const y = kept && x > fx ? 20 - 160 * ez((x - fx) / 200) : 20 + Math.min(180, fall * fall * 0.01) - 40 * (1 - ez(c01(pos / 0.6)));
            const o = (kept ? 1 : 1 - c01((over - 60) / 160)) * ez(c01(pos / 0.6));
            if (o <= 0) return null;
            return (
              <g key={i} transform={`translate(${fx},${y})`} opacity={o}>
                <Card el={{ t: 'x006_card', icon: ['bowl', 'alarm', 'cake', 'chat', 'car', 'news', 'dog', 'foot', 'photo'][i], s: 70 }} p={p} t={t} sec={sceneSec} />
                {kept && x > fx + 60 && <text x={0} y={-50} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={30} fill={C.lemon} transform="rotate(-8)" opacity={ez(c01((x - fx - 60) / 80))}>Keep</text>}
              </g>
            );
          })}
        </g>,
      );
    }
  }
  return undefined;
}

for (const name of ['x006_moon', 'x006_sizes', 'x006_card', 'x006_brain', 'x006_curve', 'x006_diary', 'x006_scanner', 'x006_mouse', 'x006_fly', 'x006_synapse',
  'x006_sliders', 'x006_doorway', 'x006_car', 'x006_mirror', 'x006_dog', 'x006_film', 'x006_dots', 'x006_belt']) {
  registerElement(name, draw006);
}
