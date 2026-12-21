// Keyframe helpers shared by the scene engine and its props.
import { Easing, interpolate } from 'remotion';

export const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
export const ease = Easing.inOut(Easing.cubic);

/** Value of a keyframed property: number, or list of [fraction, value]. */
export const kf = (v: any, p: number, fallback = 0): number => {
  if (v === undefined) return fallback;
  if (typeof v === 'number') return v;
  const xs = v.map((k: number[]) => k[0]);
  const ys = v.map((k: number[]) => k[1]);
  if (xs.length === 1) return ys[0];
  return interpolate(p, xs, ys, { ...clamp, easing: ease });
};
/** Discrete keyframes: [[fraction, value], ...] -> value active at p. */
export const step = <T,>(v: any, p: number, fallback: T): T => {
  if (v === undefined) return fallback;
  if (!Array.isArray(v)) return v;
  let cur = fallback;
  for (const [at, val] of v) if (p >= at) cur = val;
  return cur;
};
