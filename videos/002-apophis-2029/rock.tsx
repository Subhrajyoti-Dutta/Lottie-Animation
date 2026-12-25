// The rocks of video 002: Apophis and the others. A lumpy outline with real relief: a lit side, a shadow side that
// stays on the side away from the light while the rock tumbles, craters with bright rims, ridges and boulders.
import React from 'react';
import { C } from '../../shared/brand/palette';
import { mix, rnd } from '../../shared/engine/props';

/** Warm grey for the asteroid: Paper mixed 55% toward Deep (derived, no new palette entry). */
export const ROCK = mix(C.paper, C.deep, 0.55);

/** Lumpy outline: an ellipse with seeded bumps (same seed = same rock every frame). */
export const lumpy = (rx: number, ry: number, seed = 2, n = 22, bump = 0.09) => {
  const pts = Array.from({ length: n }, (_, i) => {
    const a = (i / n) * Math.PI * 2;
    const k = 1 + bump * (rnd(i, seed) - 0.5) * 2;
    return [Math.cos(a) * rx * k, Math.sin(a) * ry * k] as [number, number];
  });
  // closed smooth path through the points (quadratic midpoints)
  const mid = (a: [number, number], b: [number, number]) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
  let d = '';
  for (let i = 0; i < n; i++) {
    const p1 = pts[(i + 1) % n];
    const m = mid(pts[i], p1);
    d += i === 0 ? `M${m[0].toFixed(1)},${m[1].toFixed(1)}` : '';
    const m2 = mid(p1, pts[(i + 2) % n]);
    d += ` Q${p1[0].toFixed(1)},${p1[1].toFixed(1)} ${m2[0].toFixed(1)},${m2[1].toFixed(1)}`;
  }
  return d + 'Z';
};

/** r = half length, ratio = height / length, turn = the rotation (deg) the caller applied, so the light can stay put
 *  (from the upper right). detail: 1 normal, 2 = more craters for a rock that fills the frame. */
export const Asteroid: React.FC<{ r: number; ratio?: number; seed?: number; turn?: number; tint?: string; detail?: number }> = ({ r, ratio = 0.62, seed = 2, turn = 0, tint = ROCK, detail = 1 }) => {
  const id = 'ast' + React.useId().replace(/:/g, '');
  const ry = r * ratio;
  const body = lumpy(r, ry, seed);
  const dark = mix(tint, C.deep, 0.42), mid = mix(tint, C.deep, 0.2), lit = mix(tint, C.paper, 0.28);
  // light direction in the rock's own frame
  const l = ((-48 - turn) * Math.PI) / 180;
  const lx = Math.cos(l), ly = Math.sin(l);
  const small = r < 34;
  const n = small ? 4 : detail > 1 ? 22 : 11;
  const craters = Array.from({ length: n }, (_, i) => {
    const a = rnd(i, seed * 7 + 7) * Math.PI * 2, d = Math.sqrt(rnd(i, seed * 7 + 9)) * 0.84;
    return { x: Math.cos(a) * d * r, y: Math.sin(a) * d * ry, k: r * (i < 3 ? 0.13 + 0.06 * rnd(i, 11) : 0.035 + 0.06 * rnd(i, 11)) };
  });
  return (
    <g>
      <defs>
        <clipPath id={id}><path d={body} /></clipPath>
        <linearGradient id={id + 'g'} gradientUnits="userSpaceOnUse" x1={lx * r} y1={ly * r} x2={-lx * r} y2={-ly * r}>
          <stop offset="0" stopColor={lit} /><stop offset="0.42" stopColor={tint} /><stop offset="0.72" stopColor={mid} /><stop offset="1" stopColor={dark} />
        </linearGradient>
      </defs>
      <path d={body} fill={`url(#${id}g)`} />
      <g clipPath={`url(#${id})`}>
        {/* broad facets */}
        {!small && [0, 1, 2, 3].map((i) => <path key={i} d={lumpy(r * (0.3 + 0.12 * rnd(i, 51)), ry * 0.32, seed + 3 + i, 9, 0.22)} fill={i % 2 ? lit : dark} opacity={0.16} transform={`translate(${(rnd(i, seed + 53) - 0.5) * r * 1.3},${(rnd(i, seed + 55) - 0.5) * ry * 1.2}) rotate(${i * 50})`} />)}
        {/* craters: a bowl shaded on the side facing the light, a bright far rim */}
        {craters.map((c, i) => (
          <g key={i} transform={`translate(${c.x.toFixed(1)},${c.y.toFixed(1)})`}>
            <circle r={c.k * 1.12} cx={-lx * c.k * 0.12} cy={-ly * c.k * 0.12} fill={lit} opacity={0.55} />
            <circle r={c.k} fill={dark} opacity={0.85} />
            <circle r={c.k * 0.78} cx={-lx * c.k * 0.2} cy={-ly * c.k * 0.2} fill={mid} />
          </g>
        ))}
        {/* cracks and boulders */}
        {!small && [0, 1, 2].map((i) => { const x = (rnd(i, seed + 61) - 0.5) * r * 1.3, y = (rnd(i, seed + 63) - 0.5) * ry * 1.2; return <path key={i} d={`M${x},${y} l${r * 0.14},${ry * 0.07} l${r * 0.09},${-ry * 0.12} l${r * 0.15},${ry * 0.05}`} stroke={dark} strokeWidth={Math.max(1.5, r * 0.012)} fill="none" strokeLinejoin="round" strokeLinecap="round" opacity={0.6} />; })}
        {!small && Array.from({ length: 16 * detail }, (_, i) => { const a = rnd(i, seed + 71) * Math.PI * 2, d = Math.sqrt(rnd(i, seed + 73)) * 0.92, k = r * (0.008 + 0.016 * rnd(i, 75)); return <g key={i} transform={`translate(${Math.cos(a) * d * r},${Math.sin(a) * d * ry})`}><circle r={k} cx={-lx * k * 0.6} cy={-ly * k * 0.6} fill={dark} opacity={0.7} /><circle r={k} fill={lit} opacity={0.8} /></g>; })}
      </g>
    </g>
  );
};
