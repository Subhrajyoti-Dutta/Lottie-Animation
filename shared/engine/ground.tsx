// The ground the cast stands on, shared by every video made with makeVideo().
//
// Creator's note (25 Dec 2026, video 002): characters must stand on something, both feet on it, and a shadow
// lies on that surface right under them, never in the air. So:
//  - the background draws one solid ground across the whole frame (GroundPlane). Everyone whose feet are
//    between its edge and the bottom of the frame stands on it;
//  - on a round surface (a giant Earth) give the character on={cx, cy, r}: their feet follow the curve, also
//    while walking, and they lean with it so both feet touch;
//  - the shadow is drawn on the surface (GroundShadow), not on the body: it stays put when the body jumps,
//    leans or squashes. Feet above the ground = no shadow;
//    shadow: true on a character who stands on something drawn by the scene (a table, a roof).
// Per scene: floor: false hides the ground (a scene that brings its own, like the giant Earth).
// Videos that do not use makeVideo (001) keep their approved look: the context is off by default.
import React from 'react';
import { C } from '../brand/palette';
import { W, H } from './primitives';

export type Ground = { floor: boolean };
/** null: old behaviour (shadow painted into the character). */
export const GroundContext = React.createContext<Ground | null>(null);

/** Height of the ground's far edge at x (design pixels): a very gentle, still landscape. */
export const floorEdge = (x: number) => 902 + Math.sin(x * 0.0021 + 0.6) * 9 + Math.sin(x * 0.0057 + 2) * 4;

/** Feet this close above the edge still count as standing on it (y=900 is common in the scene files). */
export const EDGE_SLACK = 16;

export type Round = { cx: number; cy: number; r: number };
/** Feet height and slope (degrees) on a round surface; SINK keeps the soles just inside the edge. */
const SINK = 8;
export const onRound = (x: number, g: Round) => {
  const u = Math.max(-0.95, Math.min(0.95, (x - g.cx) / g.r));
  return { y: g.cy - Math.sqrt(1 - u * u) * g.r + SINK, tilt: (Math.asin(u) * 180) / Math.PI };
};

const CRATERS: [number, number, number][] = [[250, 1010, 46], [610, 958, 26], [905, 1035, 58], [1240, 966, 30], [1475, 1040, 40], [1770, 975, 34], [60, 950, 22]];
export const GroundPlane: React.FC = () => {
  let d = '';
  for (let x = -120; x <= W + 120; x += 40) d += `${d ? ' L' : 'M'}${x},${floorEdge(x).toFixed(1)}`;
  return (
    <svg width={W} height={H} style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }}>
      <path d={`${d} L${W + 120},${H + 80} L-120,${H + 80}Z`} fill="#232D59" />
      <path d={d} fill="none" stroke="#3A477F" strokeWidth={5} strokeLinecap="round" />
      {CRATERS.map(([x, y, r], i) => (
        <g key={i}>
          <ellipse cx={x} cy={y} rx={r} ry={r * 0.2} fill="#1B2449" />
          <path d={`M${x - r},${y} A${r},${r * 0.2} 0 0 0 ${x + r},${y}`} fill="none" stroke="#34407A" strokeWidth={3} />
        </g>
      ))}
    </svg>
  );
};

/** Flat contact shadow on the surface. h = character height, lift = how far the feet are off the ground (px). */
export const GroundShadow: React.FC<{ h: number; dx: number; lift: number }> = ({ h, dx, lift }) => {
  const k = 1 / (1 + Math.max(0, lift) / 70); // higher feet: smaller, lighter shadow
  const s = h / 338;
  return (
    <svg width={2} height={2} style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }}>
      <ellipse cx={dx * s} cy={0} rx={74 * s * k} ry={9 * s * k} fill={C.deep} opacity={0.22 * k} />
      <ellipse cx={dx * s} cy={0} rx={54 * s * k} ry={6 * s * k} fill={C.deep} opacity={0.5 * k} />
    </svg>
  );
};
