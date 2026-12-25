// Pieces of outdoor places that several videos share: skies, stars, moon, sun, clouds, grass and trees.
// Screen coordinates, light from the top, no faces, no shadows.
import React from 'react';
import { C } from '../brand/palette';
import { rnd, mix } from './props';

export const Grad: React.FC<{ id: string; c: string[]; h?: number; y?: number }> = ({ id, c, h = 1330, y = -120 }) => (
  <g><defs><linearGradient id={id} x1={0} y1={0} x2={0} y2={1}>{c.map((k, i) => <stop key={i} offset={i / (c.length - 1)} stopColor={k} />)}</linearGradient></defs><rect x={-120} y={y} width={2160} height={h} fill={`url(#${id})`} /></g>
);
export const Stars: React.FC<{ t: number; n?: number; h?: number; o?: number }> = ({ t, n = 80, h = 560, o = 1 }) => (
  <g opacity={o}>{Array.from({ length: n }, (_, i) => <circle key={i} cx={-110 + 2140 * rnd(i, 3)} cy={-110 + h * rnd(i, 4)} r={1.4 + 2.2 * rnd(i, 5)} fill={C.paper} opacity={0.4 + 0.5 * Math.abs(Math.sin(t * 0.8 + i))} />)}</g>
);
export const Moon: React.FC<{ x: number; y: number; r?: number; t: number }> = ({ x, y, r = 72, t }) => (
  <g transform={`translate(${x},${y})`}>{[2.3, 1.75, 1.35].map((k, i) => <circle key={i} r={r * k} fill="#FFEFC0" opacity={0.05 + i * 0.03 + 0.01 * Math.sin(t + i)} />)}<circle r={r} fill="#F6EFD8" /><circle cx={-r * 0.3} cy={r * 0.2} r={r * 0.17} fill="#DDD3B6" /><circle cx={r * 0.3} cy={-r * 0.3} r={r * 0.12} fill="#DDD3B6" /><circle cx={r * 0.2} cy={r * 0.45} r={r * 0.09} fill="#DDD3B6" /></g>
);
export const Sun: React.FC<{ x: number; y: number; r?: number; t: number }> = ({ x, y, r = 58, t }) => (
  <g transform={`translate(${x},${y})`}><circle r={r * 2} fill="#FFE08A" opacity={0.18} />{Array.from({ length: 12 }, (_, i) => <line key={i} y1={-r * 1.25} y2={-r * 1.6} stroke="#FFD36A" strokeWidth={9} strokeLinecap="round" transform={`rotate(${i * 30 + t * 8})`} />)}<circle r={r} fill="#FFD36A" /></g>
);
export const Cloud: React.FC<{ x: number; y: number; s: number; o?: number }> = ({ x, y, s, o = 0.85 }) => (
  <g transform={`translate(${x},${y}) scale(${s})`} opacity={o} fill="#FFFFFF"><ellipse rx={90} ry={26} /><circle cx={-34} cy={-20} r={32} /><circle cx={16} cy={-30} r={42} /><circle cx={58} cy={-12} r={26} /></g>
);
export const drift = (t: number, i: number, v = 9) => ((((i * 760 + t * v) % 2500) + 2500) % 2500) - 300;
/** A strip of grass blades that sway; y = the ground they grow from. */
export const Blades: React.FC<{ t: number; y: number; n?: number; h?: number; a: string; b: string; x0?: number; x1?: number; seed?: number }> = ({ t, y, n = 90, h = 46, a, b, x0 = -120, x1 = 2040, seed = 0 }) => (
  <g>{Array.from({ length: n }, (_, i) => { const x = x0 + (i + rnd(i, 31 + seed)) * ((x1 - x0) / n), H = h * (0.55 + 0.7 * rnd(i, 32 + seed)), s = 7 * Math.sin(t * 1.2 + x * 0.01); return <path key={i} d={`M${x - 6},${y + 4} Q${x + s * 0.4},${y - H * 0.5} ${x + s},${y - H} Q${x + 3},${y - H * 0.5} ${x + 6},${y + 4}Z`} fill={i % 3 ? a : b} />; })}</g>
);
export const Pine: React.FC<{ x: number; y: number; s: number; c: string; snow?: string; t: number }> = ({ x, y, s, c, snow, t }) => (
  <g transform={`translate(${x},${y}) scale(${s}) rotate(${0.6 * Math.sin(t * 0.7 + x)})`}><rect x={-12} y={-40} width={24} height={44} fill="#5A3E3A" />{[0, 1, 2, 3].map((i) => <g key={i}><path d={`M${-104 + i * 20},${-30 - i * 74} L0,${-160 - i * 74} L${104 - i * 20},${-30 - i * 74}Z`} fill={mix(c, C.paper, i * 0.05)} />{snow && <path d={`M${-42 + i * 6},${-108 - i * 74} L0,${-160 - i * 74} L${42 - i * 6},${-108 - i * 74} Q0,${-92 - i * 74} ${-42 + i * 6},${-108 - i * 74}Z`} fill={snow} />}</g>)}</g>
);
export const Round: React.FC<{ x: number; y: number; s: number; c: string; t: number }> = ({ x, y, s, c, t }) => (
  <g transform={`translate(${x},${y}) scale(${s})`}><path d="M-16,4 L-9,-170 L9,-170 L16,4Z" fill="#6B4A3C" />{[[-62, -190, 62], [58, -200, 66], [0, -256, 80], [-20, -170, 54], [34, -160, 48]].map(([a, b, r], i) => <circle key={i} cx={a + 3 * Math.sin(t * 0.9 + i + x)} cy={b} r={r} fill={mix(c, C.paper, (i % 3) * 0.06)} />)}</g>
);
/** Sky colours for the time of day: 0 night, 0.5 dusk, 1 full day. */
export const skyAt = (d: number) => (d < 0.5 ? [mix('#1A2160', '#5A4596', d * 2), mix('#3D4794', '#F29A6A', d * 2)] : [mix('#5A4596', '#2A78C6', d * 2 - 1), mix('#F29A6A', '#BFE4F4', d * 2 - 1)]);
