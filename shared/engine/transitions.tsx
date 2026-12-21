// Scene-to-scene transitions, shared by every video.
//
// House rule (from the creator's transition guide): never hard-cut and never dissolve a whole
// scene. The eye always follows one shape:
//  1. Carry-over: the same cast member / black hole / ship / icon glides to its new place
//     (handled by continuity() in Engine.tsx).
//  2. Shape morph: otherwise the scene's key shape becomes a flat shape (a star for Stella,
//     a square for Bo, a circle for a black hole...) that morphs, moves and recolours into the
//     next scene's key shape, which then grows out of it.
//  3. Everything else leaves first, one by one (staggered), and the new scene's pieces arrive
//     one by one after the morph lands. All moves are eased in and out.
// The transition sits in the pause before the next paragraph, so big changes happen while
// the narrator is silent.
import React from 'react';
import { Easing, interpolate } from 'remotion';
import { useBaseFrame } from './time';
import { C, col } from '../brand/palette';
import type { El, SceneData } from './Engine';

/** Frame plan of one transition, counted from the first frame of the new scene. */
export const T_ANCHOR_OUT = 12; // old key shape melts into the flat shape
export const T_MORPH_START = 6;
export const T_MORPH_END = 32; // flat shape has become the new key shape
export const T_ANCHOR_IN = 26; // new key shape grows out of it
export const T_LEN = 44; // total; the old scene is drawn this long into the new one
export const EXIT_STAGGER = 3; // frames between one leaving piece and the next
export const EXIT_FRAMES_EACH = 14;
export const ENTER_STAGGER = 4;

const easeIO = Easing.inOut(Easing.cubic);
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

/** Last or first value of a keyframed property. */
const at = (v: any, p: number, fb: number): number => {
  if (v === undefined) return fb;
  if (typeof v === 'number') return v;
  if (Array.isArray(v) && Array.isArray(v[0])) return p >= 1 ? v[v.length - 1][1] : v[0][1];
  return fb;
};

export type Shape = 'circle' | 'star' | 'square' | 'tall' | 'kite' | 'triangle' | 'pill';
const CAST: Record<string, { shape: Shape; colour: string }> = {
  stella: { shape: 'star', colour: C.flamingo },
  bo: { shape: 'square', colour: C.grape },
  reggie: { shape: 'tall', colour: C.aqua },
  ollie: { shape: 'circle', colour: C.cobalt },
  kiki: { shape: 'kite', colour: C.lemon },
  tess: { shape: 'triangle', colour: C.tangerine },
};

export type Key = { shape: Shape; colour: string; cx: number; cy: number; w: number; h: number };

/** Rough on-screen box, shape and colour of an element at the start (p=0) or end (p=1) of its scene. */
export const keyOf = (el: El, p: 0 | 1): Key | null => {
  const k = rawKey(el, p);
  if (!k) return k;
  // a giant prop (a black hole filling the screen) morphs from a screen-sized version of itself
  const s = Math.min(1, 520 / Math.max(k.w, k.h));
  const w = k.w * s;
  const h = k.h * s;
  return { ...k, w, h, cx: Math.max(w / 2 + 40, Math.min(1880 - w / 2, k.cx)), cy: Math.max(h / 2 + 40, Math.min(1040 - h / 2, k.cy)) };
};
const rawKey = (el: El, p: 0 | 1): Key | null => {
  const x = at(el.x, p, 960);
  const y = at(el.y, p, 540);
  // Any element (video props x0NN_* above all) can name its own key shape for morphs:
  // morphKey: { shape: 'circle'|'square'|'pill'|'tall'|cast shape, colour: palette name, w, h, dx, dy }
  // ('key' with an object value works too, as 013 first proposed).
  const mk = el.morphKey ?? (el.key && typeof el.key === 'object' ? el.key : undefined);
  if (mk) {
    const w = mk.w ?? 200;
    return { shape: mk.shape ?? 'circle', colour: col(mk.colour ?? 'paper'), cx: x + (mk.dx ?? 0), cy: y + (mk.dy ?? 0), w, h: mk.h ?? w };
  }
  switch (el.t) {
    case 'char': {
      const h = at(el.h, p, 300);
      const c = CAST[el.who] ?? { shape: 'circle', colour: C.paper };
      const body = h * 0.62;
      return { shape: c.shape, colour: c.colour, cx: x, cy: y - h * 0.55, w: c.shape === 'tall' ? body * 0.6 : body, h: body };
    }
    case 'bh': {
      const r = at(el.r, p, 100);
      return { shape: 'circle', colour: C.deep, cx: x, cy: y, w: r * 2, h: r * 2 };
    }
    case 'circle': {
      const r = at(el.r, p, 50);
      return { shape: 'circle', colour: col(el.fill ?? 'grid'), cx: x, cy: y, w: r * 2, h: r * 2 };
    }
    case 'icon': {
      const s = at(el.s, p, 120);
      return { shape: 'circle', colour: col(el.color ?? 'paper'), cx: x, cy: y, w: s, h: s };
    }
    case 'sun': case 'globe': {
      const r = at(el.r, p, 200);
      const dark = at(el.dark, p, 0) > 0.5;
      return { shape: 'circle', colour: dark ? C.deep : el.t === 'sun' ? C.lemon : C.cobalt, cx: x, cy: y, w: r * 2, h: r * 2 };
    }
    case 'stuff': {
      const R = Math.max(30, at(el.R, p, 260));
      return { shape: 'circle', colour: C.deep, cx: x, cy: y, w: R * 2, h: R * 2 };
    }
    case 'photo': {
      const s = el.s ?? 400;
      return { shape: 'square', colour: el.img ? C.grid : C.paper, cx: x, cy: y, w: s, h: s / (el.ar ?? 1) };
    }
    case 'galaxy': case 'tide': case 'bigstar': case 'clock': case 'heartbeat': {
      const r = at(el.r, p, el.t === 'heartbeat' ? (el.s ?? 200) * 0.45 : 150);
      const colour = el.t === 'galaxy' ? C.grape : el.t === 'tide' ? C.cobalt : el.t === 'bigstar' ? C.lemon : el.t === 'heartbeat' ? C.flamingo : C.paper;
      return { shape: 'circle', colour, cx: x, cy: y, w: r * 2 * (el.t === 'galaxy' ? 0.8 : 1), h: r * 2 * (el.t === 'galaxy' ? 0.5 : 1) };
    }
    case 'digital': case 'bubble':
      return { shape: 'pill', colour: C.grid, cx: x, cy: y, w: el.w ?? 380, h: el.h ?? (el.t === 'bubble' ? 360 : 110) };
    case 'rack': case 'flip': {
      const s = el.s ?? 260;
      return { shape: 'square', colour: el.t === 'flip' ? C.paper : C.grid, cx: x, cy: y, w: s, h: s * 0.8 };
    }
    case 'rect':
      return el.fill === 'none' ? null : { shape: 'square', colour: col(el.fill ?? 'grid'), cx: x, cy: y, w: el.w ?? 100, h: el.h ?? 100 };
    case 'paper':
      return { shape: 'tall', colour: C.paper, cx: x, cy: y, w: el.w ?? 420, h: el.h ?? 520 };
    case 'ship': {
      const s = el.s ?? 1;
      return { shape: 'pill', colour: C.grape, cx: x, cy: y, w: 300 * s, h: 110 * s };
    }
    case 'text': {
      if (el.bg) return null; // name tags are small labels, not key shapes
      const lines = String(el.s).split('\n');
      const size = el.size ?? 72;
      const w = Math.min(1700, Math.max(...lines.map((l) => l.length)) * size * 0.5);
      // a heading's key shape is the underline it is about to be written on
      return { shape: 'pill', colour: col(el.color ?? 'paper'), cx: x, cy: y + size * 0.62 * lines.length, w, h: 10 };
    }
    default:
      return null;
  }
};

/** How strongly an element reads as "the" thing on screen. */
const weight = (el: El, k: Key) => {
  const bonus = el.t === 'char' ? 1.6 : el.t === 'bh' ? 1.5 : el.t === 'text' ? 0.5 : 1;
  return Math.sqrt(k.w * k.h) * bonus;
};

export type Plan = {
  anchorOut: number; // index in prev.els, or -1
  anchorIn: number; // index in cur.els, or -1
  from?: Key;
  to?: Key;
};

/**
 * Picks the key shape that leaves and the one that arrives. When something carries over
 * (carriedIn has a true), that carry-over is the match cut and no shape morph is needed.
 */
export const planTransition = (prev: SceneData | undefined, cur: SceneData, carriedIn: boolean[], carriedOut: boolean[]): Plan => {
  const none: Plan = { anchorOut: -1, anchorIn: -1 };
  if (!prev) return none;
  // a carry-over is the match cut; a scene can still ask for a shape morph between the pieces that don't carry (morph: true)
  if (carriedIn.some(Boolean) && !cur.morph) return none;
  const pick = (els: El[], ok: (e: El, i: number) => boolean, p: 0 | 1) => {
    let best = -1;
    let bw = 0;
    let key: Key | undefined;
    els.forEach((e, i) => {
      if (!ok(e, i)) return;
      const k = keyOf(e, p);
      if (!k) return;
      const w = weight(e, k);
      if (w > bw) { bw = w; best = i; key = k; }
    });
    return { best, key };
  };
  const o = pick(prev.els, (e, i) => (e.until ?? 1) >= 1 && !carriedOut[i] && !e.nokey && !(at(e.opacity, 1, 1) < 0.2), 1);
  const n = pick(cur.els, (e, i) => (e.at ?? 0) <= 0.05 && !carriedIn[i] && !e.nokey, 0);
  if (o.best < 0 || n.best < 0) return none;
  return { anchorOut: o.best, anchorIn: n.best, from: o.key, to: n.key };
};

// ---------- matched-vertex outlines ----------
// Every outline is N points, starting at the top (vertex 0 at 12 o'clock) and going clockwise,
// so a morph between any two of them never twists or spins.
const N = 96;
const polyAt = (corners: [number, number][], u: number): [number, number] => {
  // point at fraction u along a closed polygon's perimeter
  const segs = corners.map((c, i) => [c, corners[(i + 1) % corners.length]] as const);
  const lens = segs.map(([a, b]) => Math.hypot(b[0] - a[0], b[1] - a[1]));
  const total = lens.reduce((a, b) => a + b, 0);
  let d = u * total;
  for (let i = 0; i < segs.length; i++) {
    if (d <= lens[i] || i === segs.length - 1) {
      const f = lens[i] ? Math.min(1, d / lens[i]) : 0;
      const [a, b] = segs[i];
      return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f];
    }
    d -= lens[i];
  }
  return corners[0];
};
const unitOutline = (s: Shape): [number, number][] => {
  // unit shapes in a box from -0.5..0.5, first corner at the top centre, clockwise
  const pts: [number, number][] = [];
  if (s === 'circle' || s === 'pill') {
    for (let i = 0; i < N; i++) {
      const a = (i / N) * Math.PI * 2 - Math.PI / 2;
      let x = Math.cos(a) * 0.5;
      let y = Math.sin(a) * 0.5;
      if (s === 'pill') { x = Math.sign(x) * Math.min(0.5, Math.abs(x) * 1.6); y = Math.sign(y) * Math.min(0.5, Math.abs(y) * 1.15); }
      pts.push([x, y]);
    }
    return pts;
  }
  let corners: [number, number][];
  if (s === 'star') {
    corners = [];
    for (let i = 0; i < 12; i++) {
      const a = (i / 12) * Math.PI * 2 - Math.PI / 2;
      const r = i % 2 ? 0.3 : 0.5;
      corners.push([Math.cos(a) * r, Math.sin(a) * r]);
    }
  } else if (s === 'triangle') corners = [[0, -0.5], [0.5, 0.5], [-0.5, 0.5]];
  else if (s === 'kite') corners = [[0, -0.5], [0.42, -0.05], [0, 0.5], [-0.42, -0.05]];
  else corners = [[0, -0.5], [0.5, -0.5], [0.5, 0.5], [-0.5, 0.5], [-0.5, -0.5]]; // square / tall
  for (let i = 0; i < N; i++) pts.push(polyAt(corners, i / N));
  return pts;
};
const OUTLINES = new Map<Shape, [number, number][]>();
const outline = (s: Shape) => {
  if (!OUTLINES.has(s)) OUTLINES.set(s, unitOutline(s));
  return OUTLINES.get(s)!;
};
const mixHex = (a: string, b: string, m: number) => {
  const h = (s: string) => [1, 3, 5].map((i) => parseInt(s.slice(i, i + 2), 16));
  const [x, y] = [h(a), h(b)];
  return '#' + x.map((v, i) => Math.round(v + (y[i] - v) * m).toString(16).padStart(2, '0')).join('');
};

/** The flat key shape that carries the eye from one scene into the next. */
export const MorphBridge: React.FC<{ from: Key; to: Key }> = ({ from, to }) => {
  const f = useBaseFrame();
  const m = interpolate(f, [T_MORPH_START, T_MORPH_END], [0, 1], { ...clamp, easing: easeIO });
  const op = Math.min(
    interpolate(f, [0, T_ANCHOR_OUT], [0, 1], { ...clamp, easing: easeIO }),
    interpolate(f, [T_ANCHOR_IN, T_ANCHOR_IN + 14], [1, 0], { ...clamp, easing: easeIO }),
  );
  if (op <= 0) return null;
  // a gentle arc, not a straight slide
  const cx = from.cx + (to.cx - from.cx) * m;
  const cy = from.cy + (to.cy - from.cy) * m - Math.sin(m * Math.PI) * 40;
  const w = from.w + (to.w - from.w) * m;
  const h = from.h + (to.h - from.h) * m;
  // a quarter turn of wobble while it changes, back to upright when it lands
  const rot = Math.sin(m * Math.PI) * 6 * (to.cx >= from.cx ? 1 : -1);
  const A = outline(from.shape);
  const B = outline(to.shape);
  const cs = Math.cos((rot * Math.PI) / 180);
  const sn = Math.sin((rot * Math.PI) / 180);
  const d = A.map(([ax, ay], i) => {
    const [bx, by] = B[i];
    const x = (ax + (bx - ax) * m) * w;
    const y = (ay + (by - ay) * m) * h;
    return `${i ? 'L' : 'M'}${(cx + x * cs - y * sn).toFixed(1)},${(cy + x * sn + y * cs).toFixed(1)}`;
  }).join('') + 'Z';
  const fill = mixHex(from.colour, to.colour, m);
  return (
    <svg width={1920} height={1080} style={{ position: 'absolute', left: 0, top: 0, opacity: op }}>
      <path d={d} fill={fill} stroke={C.paper} strokeOpacity={0.35} strokeWidth={3} strokeLinejoin="round" />
    </svg>
  );
};
