// Full-frame places (rooms, streets, labs) for a video's places.tsx: the iris opening, furniture that blends when a
// place carries over, and furniture several videos share. Placed at x=960, y=540 and drawn in screen coordinates
// (0..1920 x 0..1080, with 110 px spare on every side for the slow camera).
import React from 'react';
import { registerElement } from './registry';
import { kf } from './kf';
import { C } from '../brand/palette';
import { S, c01, ez, rnd, mix } from './props';

/** A place opens like an iris, out of `from` (the post-processor in tools/scenekit/places.py puts it on the cast member who
 *  carries over), so the next place grows out of one shape instead of dissolving. A carried place has lt >= 60. */
export const IRIS = 1.15;
/** How far the circle must grow to cover the farthest corner (else its last sliver would vanish in one frame). */
export const irisReach = (x: number, y: number) => Math.max(1200, Math.hypot(Math.max(x, 1920 - x), Math.max(y, 1080 - y)) + 60);
export const P = (el: any, lt: number, kids: React.ReactNode) => {
  if (lt >= IRIS) return S(<g transform="translate(-960,-540)">{kids}</g>);
  const [fx, fy] = el.from ?? [960, 520]; const r = irisReach(fx, fy) * ez(c01(lt / IRIS)) ** 1.25; const id = `iris6${el.t}`;
  return S(<g transform="translate(-960,-540)"><defs><clipPath id={id}><circle cx={fx} cy={fy} r={Math.max(0.1, r)} /></clipPath></defs><g clipPath={`url(#${id})`}>{kids}</g><circle cx={fx} cy={fy} r={r} fill="none" stroke={C.lemon} strokeWidth={14 * (1 - lt / IRIS)} opacity={0.7} /></g>);
};
/** Registers a place. When the same place carries over with other furniture (`was` = the old items, '*' = the usual ones, `swap` 0..1), the
 *  furniture blends from one set to the other instead of popping. */
// Two copies of the same place on screen at once (an old one leaving, a new one opening) must not share their colour
// blends: SVG looks an id up in the whole page, so the copy marked `dup` gets ids of its own.
const ownIds = (n: any): any => {
  if (Array.isArray(n)) return n.map(ownIds);
  if (!React.isValidElement(n)) return n;
  const q: any = {};
  for (const [k, v] of Object.entries(n.props as any)) q[k] = k === 'children' ? (typeof v === 'function' ? v : ownIds(v)) : k === 'id' ? `${v}-dup` : typeof v === 'string' && v.startsWith('url(#') ? v.replace(')', '-dup)') : v;
  return { ...(n as any), props: q };
};
export const regPlace = (name: string, draw: (el: any, p: number, t: number, lt: number) => React.ReactNode) => registerElement(name, (el, p, t, lt) => {
  const fn = (e: any, ...r: [number, number, number]) => (el.dup ? ownIds(draw(e, ...r)) : draw(e, ...r));
  const k = el.was ? c01(kf(el.swap, p, 1)) : 1;
  return k >= 1 ? fn(el, p, t, lt) : S(<g><g>{fn({ ...el, items: el.was === '*' ? undefined : el.was }, p, t, lt)}</g><g opacity={ez(k)}>{fn(el, p, t, lt)}</g></g>);
});
export const sh = (c: string, m = 0.3) => mix(c, C.deep, m);
export const T: React.FC<{ x: number; y: number; s: number; c?: string; a?: any; f?: string; o?: number; children: React.ReactNode }> = ({ x, y, s, c = C.paper, a = 'middle', f = 'Fredoka', o = 1, children }) => (
  <text x={x} y={y} textAnchor={a} fontFamily={f} fontWeight={600} fontSize={s} fill={c} opacity={o}>{children}</text>
);
export const has = (el: any, dflt: string[]) => { const it: string[] = el.items ?? dflt; return (k: string) => it.includes(k); };
export const Glow: React.FC<{ id: string; x: number; y: number; r: number; c: string; o?: number }> = ({ id, x, y, r, c, o = 0.35 }) => (
  <g><defs><radialGradient id={id}><stop offset={0} stopColor={c} stopOpacity={1} /><stop offset={1} stopColor={c} stopOpacity={0} /></radialGradient></defs><circle cx={x} cy={y} r={r} fill={`url(#${id})`} opacity={o} /></g>
);
export const Wall: React.FC<{ id: string; a: string; b: string; floor: string; y?: number; planks?: boolean }> = ({ id, a, b, floor, y = 880, planks = true }) => (
  <g>
    <defs><linearGradient id={id} x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor={a} /><stop offset={1} stopColor={b} /></linearGradient></defs>
    <rect x={-120} y={-120} width={2160} height={y + 122} fill={`url(#${id})`} />
    <rect x={-120} y={y} width={2160} height={330} fill={floor} />
    {planks && Array.from({ length: 5 }, (_, i) => <line key={i} x1={-120} x2={2040} y1={y + 42 + i * 40} y2={y + 42 + i * 40} stroke={sh(floor, 0.25)} strokeWidth={4} />)}
    <rect x={-120} y={y - 18} width={2160} height={20} fill={sh(b, 0.35)} />
  </g>
);
export const Win: React.FC<{ x: number; y: number; w?: number; h?: number; n: number; t: number; frame?: string }> = ({ x, y, w = 300, h = 270, n, t, frame = '#E9DFCF' }) => (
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
export const Plant: React.FC<{ x: number; y: number; t: number; s?: number }> = ({ x, y, t, s = 1 }) => (
  <g transform={`translate(${x},${y}) scale(${s})`}>
    {[-52, -28, -6, 18, 42].map((a, i) => <path key={i} d="M0,0 Q-26,-90 0,-170 Q26,-90 0,0Z" fill={i % 2 ? '#3FAE8E' : '#2F8F78'} transform={`translate(0,-70) rotate(${a + 2.5 * Math.sin(t * 1.1 + i)})`} />)}
    <path d="M-46,-80 H46 L34,0 H-34Z" fill={C.tangerine} /><rect x={-52} y={-88} width={104} height={20} rx={6} fill={sh(C.tangerine, 0.2)} />
  </g>
);
export const Shelf: React.FC<{ x: number; y: number; w: number; h: number; rows: number; wood: string }> = ({ x, y, w, h, rows, wood }) => {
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
