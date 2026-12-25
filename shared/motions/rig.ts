// Character rig and motion library (Phase 2 + 3, first version).
// Every motion is a pure function of time, so renders are deterministic.
// A rig state describes one frame of a character: arm and foot positions,
// gaze, blink, mouth and a body transform (bob, lean, squash and stretch).
// @ts-ignore - plain JS module from Phase 1
import { EXPRESSIONS } from '../characters/character.mjs';

export type V = [number, number];
export type Arm = { c: V; h: V; front?: boolean };
export type RigState = {
  arms: [Arm, Arm]; // [left, right], offsets from each shoulder (before arm scaling)
  feet: [V, V]; // [left, right] foot offsets
  gaze: V;
  blink: number; // 0 open .. 1 closed
  mouth?: string; // mouth override (talking)
  dx: number; // body offset in px of the character's height = 300 scale
  dy: number;
  rot: number; // degrees
  sx: number; // squash and stretch
  sy: number;
};

// ---------- arm poses (side s: -1 left, +1 right) ----------
type PoseFn = (s: number) => Arm;
export const ARM_POSES: Record<string, PoseFn> = {
  relaxed: (s) => ({ c: [s * 26, 10], h: [s * 22, 48] }),
  down: (s) => ({ c: [s * 16, 16], h: [s * 14, 52] }),
  wave: (s) => (s > 0 ? { c: [40, -6], h: [30, -58] } : { c: [-24, 12], h: [-20, 48] }),
  waveL: (s) => (s < 0 ? { c: [-40, -6], h: [-30, -58] } : { c: [24, 12], h: [20, 48] }),
  armsUp: (s) => ({ c: [s * 36, -8], h: [s * 28, -60] }),
  wide: (s) => ({ c: [s * 40, 0], h: [s * 62, -14] }),
  shrug: (s) => ({ c: [s * 22, 30], h: [s * 42, -10] }),
  shrugUp: (s) => ({ c: [s * 34, 8], h: [s * 40, -34] }),
  droop: (s) => ({ c: [s * 14, 14], h: [s * 10, 50] }),
  hug: (s) => ({ c: [s * 22, 26], h: [-s * 18, 34], front: true }),
  fists: (s) => ({ c: [s * 30, 2], h: [s * 18, 34] }),
  point: (s) => (s > 0 ? { c: [30, -2], h: [60, -16] } : { c: [-24, 12], h: [-20, 48] }),
  pointL: (s) => (s < 0 ? { c: [-30, -2], h: [-60, -16] } : { c: [24, 12], h: [20, 48] }),
  chin: (s) => (s > 0 ? { c: [26, 44], h: [-20, 18], front: true } : { c: [-24, 12], h: [-20, 48] }),
  hips: (s) => ({ c: [s * 36, 18], h: [s * 6, 40] }),
  reach: (s) => ({ c: [s * 30, -20], h: [s * 50, -50] }),
};

const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
const lv = (a: V, b: V, k: number): V => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];
export const ease = (k: number) => (k <= 0 ? 0 : k >= 1 ? 1 : k * k * (3 - 2 * k));
const arm = (pose: string, s: number): Arm => (ARM_POSES[pose] ?? ARM_POSES.relaxed)(s);
export const blendArms = (a: string, b: string, k: number): [Arm, Arm] =>
  [-1, 1].map((s) => {
    const A = arm(a, s);
    const B = arm(b, s);
    return { c: lv(A.c, B.c, k), h: lv(A.h, B.h, k), front: k < 0.5 ? A.front : B.front };
  }) as [Arm, Arm];

/** Blend two arm states (already-built arm pairs), e.g. a named pose into a face's default pose. */
export const mixArms = (A: [Arm, Arm], B: [Arm, Arm], k: number): [Arm, Arm] =>
  A.map((x, i) => ({ c: lv(x.c, B[i].c, k), h: lv(x.h, B[i].h, k), front: k < 0.5 ? x.front : B[i].front })) as [Arm, Arm];

/** Blend two expressions' numeric features (lids, brows, gaze, eye size). Mouth switches halfway. */
export const blendExpr = (a: string, b: string, k: number) => {
  const A = (EXPRESSIONS as any)[a] ?? (EXPRESSIONS as any).neutral;
  const B = (EXPRESSIONS as any)[b] ?? (EXPRESSIONS as any).neutral;
  const n = (x: any, d = 0) => (x === undefined ? d : x);
  return {
    lid: [lerp(A.lid[0], B.lid[0], k), lerp(A.lid[1], B.lid[1], k)],
    low: lerp(n(A.low), n(B.low), k),
    ang: lerp(n(A.ang), n(B.ang), k),
    eye: lerp(n(A.eye, 1), n(B.eye, 1), k),
    pupil: lerp(n(A.pupil, 1), n(B.pupil, 1), k),
    gaze: lv(A.gaze ?? [0, 0], B.gaze ?? [0, 0], k),
    brow: [0, 1].map((i) => [lerp(A.brow[i][0], B.brow[i][0], k), lerp(A.brow[i][1], B.brow[i][1], k)]),
    sparkle: k < 0.5 ? A.sparkle : B.sparkle,
    mouth: k < 0.5 ? A.mouth : B.mouth,
  };
};

/** Blend two already-blended expression states (used when a cast member carries into a new scene). */
export const blendExprState = (A: ReturnType<typeof blendExpr>, B: ReturnType<typeof blendExpr>, k: number): ReturnType<typeof blendExpr> => ({
  lid: [lerp(A.lid[0], B.lid[0], k), lerp(A.lid[1], B.lid[1], k)],
  low: lerp(A.low, B.low, k), ang: lerp(A.ang, B.ang, k), eye: lerp(A.eye, B.eye, k), pupil: lerp(A.pupil, B.pupil, k),
  gaze: lv(A.gaze as V, B.gaze as V, k),
  brow: [0, 1].map((i) => [lerp(A.brow[i][0], B.brow[i][0], k), lerp(A.brow[i][1], B.brow[i][1], k)]),
  sparkle: k < 0.5 ? A.sparkle : B.sparkle, mouth: k < 0.5 ? A.mouth : B.mouth,
});

const hash = (i: number, k = 1) => {
  const v = Math.sin(i * 127.1 + k * 311.7) * 43758.5453;
  return v - Math.floor(v);
};

/** Blink amount for frame f: automatic, random but deterministic timing. */
export const blinkAt = (t: number, seed: number) => {
  let start = 0.6 + hash(seed, 9) * 2;
  for (let i = 0; i < 400 && start <= t + 0.2; i++) {
    const d = t - start;
    if (d >= 0 && d < 0.18) return d < 0.09 ? d / 0.09 : 1 - (d - 0.09) / 0.09;
    start += 2.2 + hash(seed + i, 3) * 3;
  }
  return 0;
};

/** Gaze that looks around now and then, easing between targets. */
export const lookAround = (t: number, seed: number, amount = 6): V => {
  const seg = Math.floor(t / 1.6);
  const k = ease(Math.min(1, (t - seg * 1.6) / 0.25));
  const tgt = (i: number): V => (hash(seed + i, 4) < 0.45 ? [0, 0] : [(hash(seed + i, 5) * 2 - 1) * amount, 0]);
  return lv(tgt(seg - 1), tgt(seg), k);
};

export type MotionName =
  | 'idle' | 'float' | 'wave' | 'point' | 'shrug' | 'shake' | 'jump' | 'celebrate'
  | 'walk' | 'hop' | 'bounce' | 'talk' | 'think' | 'nod' | 'lean' | 'tumble' | 'slow' | 'still' | 'cheer';

/**
 * Body + limb motion layered over a base arm pose.
 * t = seconds since the motion started, T = absolute seconds (for idle layers).
 * go = travel for 'walk': +1 to the right, -1 to the left, smaller when slower, 0 standing (the lifted foot always
 * swings the way the body travels; before 25 Dec 2026 it always swung right, so walking left looked backwards).
 */
/** Smooth 0..1..0 pulse with the same rhythm as |sin(w t)| but no hard corner at the bottom. */
const pulse = (x: number) => (1 - Math.cos(2 * x)) / 2;
/** Eases a motion in over its first `d` seconds so limbs never start at full speed. */
const ramp = (t: number, d = 0.5) => ease(t / d);
export const motion = (name: string, t: number, T: number, seed: number, base: [Arm, Arm], go = 1): Partial<RigState> & { arms: [Arm, Arm] } => {
  const arms = base.map((a) => ({ ...a, c: [...a.c] as V, h: [...a.h] as V })) as [Arm, Arm];
  const breathe = Math.sin(T * 2.2 + seed);
  const out: Partial<RigState> & { arms: [Arm, Arm] } = { arms, dx: 0, dy: 0, rot: 0, sx: 1, sy: 1 + breathe * 0.012, feet: [[0, 0], [0, 0]] };
  // gentle idle sway on every arm that isn't doing something else
  const sway = (i: number, amt = 3) => {
    arms[i].h[0] += Math.sin(T * 1.7 + seed + i * 2) * amt;
    arms[i].h[1] += Math.cos(T * 1.3 + seed + i) * amt * 0.6;
  };
  switch (name) {
    case 'still':
      break;
    case 'idle':
    default:
      // alive but calm: arms drift, weight shifts side to side, small breathing bob
      sway(0, 5); sway(1, 5);
      out.dy = -Math.max(0, breathe) * 4;
      out.rot = Math.sin(T * 0.9 + seed) * 1.6;
      out.dx = Math.sin(T * 0.9 + seed) * 3;
      break;
    case 'float': {
      // weightless: limbs drift, body turns slowly
      sway(0, 9); sway(1, 9);
      out.feet = [[Math.sin(T * 1.1 + seed) * 8, -6 + Math.cos(T * 1.4) * 6], [Math.sin(T * 1.3 + seed + 1) * 8, -6 + Math.cos(T * 1.2 + 2) * 6]];
      out.rot = Math.sin(T * 0.7 + seed) * 7;
      out.dy = Math.sin(T * 1.2 + seed) * 10;
      break;
    }
    case 'wave': {
      // right hand waves side to side, body sways with it
      const w = Math.sin(t * 6) * ramp(t, 0.6);
      arms[1].h[0] += w * 16; arms[1].c[0] += w * 6; arms[1].h[1] += pulse(t * 3) * 4 * ramp(t, 0.6);
      sway(0);
      out.rot = w * 2.5;
      break;
    }
    case 'point': {
      const j = Math.sin(t * 3.5) * 3 * ramp(t);
      arms[1].h[0] += j; arms[1].h[1] += j * 0.5;
      sway(0);
      out.rot = 3;
      break;
    }
    case 'shrug': {
      const k = pulse(t * 1.8);
      arms[0].h[1] -= k * 12; arms[1].h[1] -= k * 12;
      out.dy = -k * 6;
      out.sy = 1 + k * 0.03;
      break;
    }
    case 'shake': {
      // fear: fast tremble
      const r = ramp(t, 0.4);
      out.dx = Math.sin(t * 30) * 2.5 * r;
      out.rot = Math.sin(t * 26) * 1.2 * r;
      arms[0].h[0] += Math.sin(t * 28) * 2 * r; arms[1].h[0] += Math.sin(t * 27 + 1) * 2 * r;
      break;
    }
    case 'jump':
    case 'celebrate':
    case 'cheer': {
      // crouch, leap, land with squash; repeats every 0.9 s
      const ph = (t % 1.1) / 1.1;
      let h = 0;
      let sq = 0;
      if (ph < 0.2) sq = Math.sin((ph / 0.2) * Math.PI) * 0.12; // crouch
      else if (ph < 0.8) h = Math.sin(((ph - 0.2) / 0.6) * Math.PI); // airborne
      else sq = Math.sin(((ph - 0.8) / 0.2) * Math.PI) * 0.1; // land
      out.dy = -h * (name === 'jump' ? 56 : 42) * ramp(t, 0.3);
      out.sy = 1 - sq + h * 0.06;
      out.sx = 1 + sq * 0.8 - h * 0.03;
      out.feet = [[-h * 6, -h * 10], [h * 6, -h * 10]];
      if (name !== 'jump') {
        const w = Math.sin(t * 7) * ramp(t);
        arms[0].h[0] += w * 8; arms[1].h[0] -= w * 8;
      }
      break;
    }
    case 'walk': {
      // the foot in the air swings forward, the foot on the ground slides back under the body; 8 rad/s matches the footstep sounds
      const ph = t * 8;
      const amt = Math.min(1, Math.abs(go)) * ramp(t, 0.3);
      const st = Math.sin(ph) * go * ramp(t, 0.3);
      out.feet = [[st * 20, -Math.max(0, Math.cos(ph)) * 14 * amt], [-st * 20, -Math.max(0, -Math.cos(ph)) * 14 * amt]];
      out.dy = -pulse(ph + Math.PI / 2) * 8 * amt;
      arms[0].h[0] -= st * 12; arms[1].h[0] += st * 12;
      out.rot = go * 3 * ramp(t, 0.3) + Math.sin(ph) * 1.2 * amt;
      break;
    }
    case 'hop': {
      // legs alternate on the spot, body bobs, arms swing
      const ph = t * 6;
      const st = Math.sin(ph) * ramp(t, 0.3);
      out.feet = [[st * 14, -Math.max(0, Math.cos(ph)) * 12], [-st * 14, -Math.max(0, -Math.cos(ph)) * 12]];
      out.dy = -pulse(ph + Math.PI / 2) * 22 * ramp(t, 0.3);
      arms[0].h[0] -= st * 10; arms[1].h[0] -= st * 10;
      out.rot = st * 2;
      break;
    }
    case 'bounce': {
      const b = pulse(t * 3) * ramp(t);
      out.dy = -b * 22;
      out.sy = 1 + (b - 0.5) * 0.06;
      sway(0, 5); sway(1, 5);
      break;
    }
    case 'talk': {
      sway(0, 5); sway(1, 7);
      out.rot = Math.sin(t * 2.5) * 2 * ramp(t);
      out.mouth = Math.sin(t * 17) > 0.1 ? 'dSmall' : Math.sin(t * 9) > 0 ? 'dSmile' : 'cuteClosed';
      break;
    }
    case 'think': {
      sway(0, 2);
      out.rot = -3 + Math.sin(t * 1.5) * 1.5;
      out.dy = Math.sin(t * 2) * 2;
      break;
    }
    case 'nod': {
      out.rot = Math.sin(t * 5) * 3 * ramp(t, 0.4);
      out.dy = pulse(t * 5) * 3 * ramp(t, 0.4);
      sway(0); sway(1);
      break;
    }
    case 'lean': {
      out.rot = -6;
      sway(0); sway(1);
      break;
    }
    case 'tumble': {
      sway(0, 12); sway(1, 12);
      out.rot = t * 40;
      out.feet = [[Math.sin(T * 3) * 10, -10], [Math.cos(T * 3) * 10, -10]];
      break;
    }
    case 'swim': {
      // floating in space: arms paddle in turn, legs kick, body rolls gently
      const ph = t * 3.2;
      const r = ramp(t, 0.8);
      arms[0].h[1] += Math.sin(ph) * 22 * r; arms[0].h[0] -= (Math.cos(ph) - 1) * 10 * r;
      arms[1].h[1] += Math.sin(ph + Math.PI) * 22 * r; arms[1].h[0] += (Math.cos(ph + Math.PI) + 1) * 10 * r;
      out.feet = [[Math.sin(ph * 1.3) * 10, -8 + Math.cos(ph * 1.3) * 8], [-Math.sin(ph * 1.3) * 10, -8 - Math.cos(ph * 1.3) * 8]];
      out.rot = Math.sin(t * 1.4 + seed) * 10;
      out.dy = Math.sin(t * 2.1 + seed) * 12;
      break;
    }
    case 'excite': {
      // quick happy wiggle on the spot: small bounces, arms flap, body rocks
      const r = ramp(t);
      const b = pulse(t * 4.5) * r;
      out.dy = -b * 14; out.sy = 1 + (b - 0.5 * r) * 0.05;
      // arms follow the body a beat later (follow-through), never snapping
      const fb = pulse(t * 4.5 - 0.5) * r;
      arms[0].h[1] -= fb * 14; arms[1].h[1] -= fb * 14;
      out.rot = Math.sin(t * 4.5) * 4 * r;
      break;
    }
    case 'slow': {
      // waving that slows to a stop (time dilation seen from outside)
      const tt = 3 * Math.log(1 + t);
      const w = Math.sin(tt * 6);
      arms[1].h[0] += w * 16; arms[1].c[0] += w * 6;
      out.rot = w * 2;
      break;
    }
  }
  return out;
};

const lerpV = (a: V, b: V, k: number): V => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];

/** Cross-blend two motion results so a change of motion never pops. k = 0 -> a, 1 -> b. */
export const blendMotion = (a: ReturnType<typeof motion>, b: ReturnType<typeof motion>, k: number): ReturnType<typeof motion> => {
  if (k >= 1) return b;
  const fa = a.feet ?? [[0, 0], [0, 0]];
  const fb = b.feet ?? [[0, 0], [0, 0]];
  return {
    arms: a.arms.map((x, i) => ({ c: lerpV(x.c, b.arms[i].c, k), h: lerpV(x.h, b.arms[i].h, k), front: k < 0.5 ? x.front : b.arms[i].front })) as [Arm, Arm],
    feet: [lerpV(fa[0], fb[0], k), lerpV(fa[1], fb[1], k)],
    dx: lerp(a.dx ?? 0, b.dx ?? 0, k), dy: lerp(a.dy ?? 0, b.dy ?? 0, k), rot: lerp(a.rot ?? 0, b.rot ?? 0, k),
    sx: lerp(a.sx ?? 1, b.sx ?? 1, k), sy: lerp(a.sy ?? 1, b.sy ?? 1, k),
    mouth: k < 0.5 ? a.mouth : b.mouth,
  };
};
