// Smooth graph lines and orbits, shared by every video (creator's review, 25 Dec 2026, video 002):
//  - a graph that draws itself must glide: the line always ends exactly at the drawn fraction (never whole
//    segments at a time) and is sampled finely enough to stay round at 8K. A glowing tip leads it.
//  - an orbit always goes around its body: the far half is drawn behind it, the near half in front.
import React from 'react';

export type Fn = (u: number) => [number, number];

/** SVG path of f(u) from u0 to u1 (0..1). It ends exactly at u1, so it grows a hair every frame. */
export const curvePath = (f: Fn, u1 = 1, u0 = 0, n = 320): string => {
  if (u1 <= u0) return '';
  // samples sit on a fixed grid (only the last one moves), so the part already drawn never shimmers
  const us: number[] = [u0];
  for (let i = Math.floor(u0 * n) + 1; i / n < u1; i++) us.push(i / n);
  us.push(u1);
  return us.map((u, i) => { const [x, y] = f(u); return `${i ? 'L' : 'M'}${x.toFixed(2)},${y.toFixed(2)}`; }).join('');
};

/** A graph line drawn up to fraction k, with a bright moving tip while it draws. */
export const GraphLine: React.FC<{ f: Fn; k: number; color: string; width?: number; dash?: string; opacity?: number; tip?: boolean; tipColor?: string }> =
  ({ f, k, color, width = 8, dash, opacity = 1, tip = true, tipColor }) => {
    if (k <= 0) return null;
    const [x, y] = f(Math.min(1, k));
    return (
      <g opacity={opacity}>
        <path d={curvePath(f, Math.min(1, k))} fill="none" stroke={color} strokeWidth={width} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={dash} />
        {tip && <>
          <circle cx={x} cy={y} r={width * 2.4} fill={color} opacity={0.25} />
          <circle cx={x} cy={y} r={width * 1.15} fill={tipColor ?? color} />
        </>}
      </g>
    );
  };

export type Half = 'back' | 'front' | undefined;
/** One half (or all) of a tilted orbit ring centred on 0,0. back = the far, upper half; front = the near, lower half. */
export const OrbitRing: React.FC<{ rx: number; ry: number; half?: Half; stroke: string; width?: number; dash?: string; opacity?: number }> =
  ({ rx, ry, half, stroke, width = 3, dash, opacity = 1 }) => {
    const p = { fill: 'none', stroke, strokeWidth: width, strokeDasharray: dash, opacity };
    if (!half) return <ellipse rx={rx} ry={ry} {...p} />;
    return <path d={`M${-rx},0 A${rx},${ry} 0 0 ${half === 'back' ? 1 : 0} ${rx},0`} {...p} />;
  };
/** Is a point at angle a (0 = right, clockwise on screen) on this half? */
export const onHalf = (a: number, half: Half) => !half || (half === 'back' ? Math.sin(a) < 0 : Math.sin(a) >= 0);
