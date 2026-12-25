// Video 002 (Apophis): the bigger acted-out drawings, redone after the creator watched the whole first draft
// (25 Dec 2026): the serpent, the danger curve, the Eiffel Tower, the ground and air under the lift, the observatory,
// the world map, the golf putt, the graphs, the radio dishes, the cloud of positions, the town under the blast, the
// swing past Earth and the DART hit. Same rules as props.tsx: drawn around (0,0), keyframed by the scene data.
import React from 'react';
import { C, col } from '../../shared/brand/palette';
import type { El } from '../../shared/engine/Engine';
import { GraphLine, OrbitRing, curvePath, onHalf } from '../../shared/engine/curve';
import type { Fn, Half } from '../../shared/engine/curve';
import { kf } from '../../shared/engine/kf';
import { registerElement } from '../../shared/engine/registry';
import { S, c01, ez, rnd, mix } from '../../shared/engine/props';
import { Asteroid, ROCK } from './rock';
import { LAND, ICE, WATER } from './land';

type V = [number, number];
const rad = (a: number) => (a * Math.PI) / 180;
const deg = (a: number) => (a * 180) / Math.PI;
const L2 = (a: V, b: V, k: number): V => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k];
const txt = (s: string, x: number, y: number, size = 30, fill: string = C.paper, anchor: 'start' | 'middle' | 'end' = 'middle', o = 1) => (
  <text x={x} y={y} textAnchor={anchor} fontFamily="Inter" fontWeight={600} fontSize={size} fill={fill} opacity={o}>{s}</text>
);
const poly = (pts: V[]) => pts.map(([x, y], i) => `${i ? 'L' : 'M'}${x.toFixed(1)},${y.toFixed(1)}`).join('') + 'Z';

/** Smooth curve through points (Catmull-Rom), as a function of 0..1 at even speed along its length. */
const spline = (P: V[]): Fn => {
  const at = (u: number): V => {
    const q = c01(u) * (P.length - 1);
    const i = Math.min(P.length - 2, Math.floor(q));
    const f = q - i;
    const [a, b, c, d] = [P[Math.max(0, i - 1)], P[i], P[i + 1], P[Math.min(P.length - 1, i + 2)]];
    const h = (k: 0 | 1) => 0.5 * (2 * b[k] + (c[k] - a[k]) * f + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * f * f + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * f ** 3);
    return [h(0), h(1)];
  };
  const N = 200;
  const len = [0];
  for (let i = 1; i <= N; i++) { const a = at((i - 1) / N), b = at(i / N); len.push(len[i - 1] + Math.hypot(b[0] - a[0], b[1] - a[1])); }
  return (u) => {
    const s = c01(u) * len[N];
    let lo = 0, hi = N;
    while (hi - lo > 1) { const m = (lo + hi) >> 1; if (len[m] <= s) lo = m; else hi = m; }
    return at((lo + (s - len[lo]) / Math.max(1e-6, len[hi] - len[lo])) / N);
  };
};

/** A smooth rise and fall with a round top at `peak` (0..1): two bell halves of different width. No corners anywhere. */
const bell = (peak: number, left: number, right: number, base = 0.012) => (u: number) => base + (1 - base) * Math.exp(-(((u - peak) / (u < peak ? left : right)) ** 2));

/** Soft cloud: a few round puffs on a flat base. */
const Puff: React.FC<{ x: number; y: number; k: number; fill: string; o?: number }> = ({ x, y, k, fill, o = 1 }) => (
  <g transform={`translate(${x},${y}) scale(${k})`} fill={fill} opacity={o}>
    <circle cx={-34} cy={0} r={20} /><circle cx={-6} cy={-13} r={28} /><circle cx={28} cy={-3} r={22} /><rect x={-54} y={-2} width={104} height={22} rx={11} />
  </g>
);
const Tree: React.FC<{ x: number; y: number; k: number; t: number; dark?: number; snow?: boolean }> = ({ x, y, k, t, dark = 0.45, snow }) => {
  const c = mix(C.aqua, C.deep, dark);
  return (
    <g transform={`translate(${x},${y}) scale(${k}) rotate(${Math.sin(t * 1.3 + x) * 1.6})`}>
      <rect x={-4} y={-22} width={8} height={24} fill={mix(C.tangerine, C.deep, 0.6)} />
      {[0, 1, 2].map((i) => <path key={i} d={`M${-30 + i * 6},${-16 - i * 24} L0,${-62 - i * 22} L${30 - i * 6},${-16 - i * 24}Z`} fill={mix(c, C.paper, i * 0.05)} />)}
      {snow && [0, 1, 2].map((i) => <path key={i} d={`M${-13 + i * 2.6},${-42 - i * 22.6} L0,${-62 - i * 22} L${13 - i * 2.6},${-42 - i * 22.6} Q0,${-48 - i * 22} ${-13 + i * 2.6},${-42 - i * 22.6}Z`} fill={C.paper} opacity={0.85} />)}
    </g>
  );
};

// ---------------------------------------------------------------- 1. the serpent
const SCALE = mix(C.grape, C.paper, 0.1);
const SCALE_D = mix(C.grape, C.deep, 0.42);
const BELLY = mix(C.lemon, C.paper, 0.35);
const GOLD = C.tangerine;

/** Side view of the serpent's head looking along +x; the neck joins at (0,0). open 0..1, tongue 0..1. */
const SnakeHead: React.FC<{ open: number; tongue: number; t: number }> = ({ open, tongue, t }) => (
  <g strokeLinejoin="round">
    {/* the inside of the mouth, seen between the jaws */}
    {open > 0.02 && <path d={`M18,2 L${Math.cos(rad(26 * open)) * 128},${-Math.sin(rad(26 * open)) * 118} L${Math.cos(rad(30 * open)) * 118},${Math.sin(rad(30 * open)) * 112}Z`} fill={mix(C.red, C.deep, 0.45)} />}
    {tongue > 0 && <path d={`M60,4 Q${100},${4 + Math.sin(t * 9) * 5} ${120 + 42 * tongue},${2 + Math.sin(t * 9) * 9} l18,-10 m-18,10 l19,8`} stroke={C.red} strokeWidth={5} fill="none" strokeLinecap="round" opacity={c01(tongue * 3)} />}
    <g transform={`rotate(${30 * open} 14 6)`}>
      <path d="M-14,8 Q0,34 40,34 Q100,34 134,17 Q142,11 136,5 L14,3Z" fill={BELLY} stroke={C.ink} strokeWidth={5} />
      <path d="M-14,8 Q0,34 40,34 Q100,34 134,17 Q90,24 40,22 Q6,20 -14,8Z" fill={mix(BELLY, C.deep, 0.25)} />
      {open > 0.2 && <path d="M112,6 L118,-14 L124,6Z" fill={C.paper} />}
    </g>
    <g transform={`rotate(${-26 * open} 14 0)`}>
      {open > 0.12 && <><path d="M112,0 Q118,16 111,34 Q104,16 100,0Z" fill={C.paper} /><path d="M84,0 L79,20 L73,0Z" fill={C.paper} /></>}
      <path d="M-18,-22 Q4,-52 44,-50 Q74,-48 100,-34 Q140,-26 150,-10 Q152,2 136,4 L14,5 Q-10,6 -18,-22Z" fill={SCALE} stroke={C.ink} strokeWidth={5} />
      <path d="M-14,-8 Q40,-14 146,-6 Q150,2 136,4 L14,5 Q-6,6 -14,-8Z" fill={SCALE_D} opacity={0.55} />
      {/* gold crest, eye with a slit pupil, nostril */}
      <path d="M-10,-30 Q14,-50 44,-47 Q30,-40 18,-28 Q4,-26 -10,-30Z" fill={GOLD} />
      <ellipse cx={74} cy={-25} rx={13} ry={10} fill={C.lemon} stroke={C.ink} strokeWidth={3} />
      <ellipse cx={76} cy={-25} rx={3.2} ry={8.5} fill={C.ink} />
      <path d="M54,-37 Q76,-43 94,-29" stroke={C.ink} strokeWidth={6} fill="none" strokeLinecap="round" />
      <ellipse cx={134} cy={-13} rx={4} ry={2.6} fill={C.ink} />
    </g>
  </g>
);

const serpent = (el: El, p: number, t: number) => {
  // Apep and the Sun god (S04). k 0..1: he slithers in from the left and winds round the Sun, every part of the body
  // following the path of the head; the far side of each coil passes behind the Sun, the near side in front.
  // bite 0..1: he rears over the Sun, opens his jaws and the light goes dim between them.
  // straighten 0..1: all of it draws together into the asteroid that carries his name. egypt 0..1: pyramids.
  const K = (v: any, fb = 0) => kf(v, p, fb);
  const k = c01(K(el.k, 1));
  const bite = ez(c01(K(el.bite, 0)));
  const st = ez(c01(K(el.straighten, 0)));
  const eg = ez(c01(K(el.egypt, 0)));
  const R = 235, FLAT = 0.4, TURNS = 1.0, IN = 1150, CLIMB = 74;
  const LOOP = Math.PI * 2 * R * 0.76 * TURNS; // px of path given to the coil
  const sway = Math.sin(t * 1.1) * (0.5 + 0.5 * k);
  // the reared neck: from the front of the last coil up the right side and over, to where the head sits
  const N0: V = [0, R * FLAT + 46 - CLIMB];
  const lunge = Math.sin(t * 0.9) * 6;
  const HEAD: V = L2([150 + sway * 10, -262 + lunge], [104 + sway * 4, -196 + lunge * 0.4], bite);
  const neck = spline([N0, [150, R * FLAT * 0.72 + 30 - CLIMB], [262, -18], [292 + sway * 6, -140], [246 + sway * 9, -248 + lunge], HEAD]);
  const NECK = 520;
  const TOTAL = IN + LOOP + NECK;
  const at = (q: number): { x: number; y: number; z: number } => {
    if (q < IN) {
      const f = q / IN;
      return { x: -IN + q, y: R * FLAT + 46 + 48 * Math.sin(q / 78 - t * 1.6) * (1 - f ** 4) + 30 * (1 - f), z: 1 };
    }
    if (q < IN + LOOP) {
      const f = (q - IN) / LOOP;
      const a = Math.PI / 2 - f * TURNS * Math.PI * 2;
      return { x: Math.cos(a) * R, y: Math.sin(a) * R * FLAT + 46 - CLIMB * f, z: Math.sin(a) >= -0.02 ? 1 : -1 };
    }
    const [x, y] = neck((q - IN - LOOP) / NECK);
    return { x, y, z: 1 };
  };
  const LEN = 2150;
  const head = k * TOTAL;
  const n = 150;
  const width = (f: number) => (f < 0.8 ? 8 + 50 * Math.sin((f / 0.8) * (Math.PI / 2)) ** 0.8 : 58 - 16 * ((f - 0.8) / 0.2)); // thin tail, strong body, neck
  const pts = Array.from({ length: n + 1 }, (_, i) => ({ ...at(head - LEN * (1 - i / n)), w: width(i / n) }));
  const nrm = pts.map((_, i) => {
    const a = pts[Math.max(0, i - 1)], b = pts[Math.min(n, i + 1)];
    const d = Math.hypot(b.x - a.x, b.y - a.y) || 1;
    return [-(b.y - a.y) / d, (b.x - a.x) / d] as V;
  });
  const seg = (i: number) => {
    const a = pts[i], b = pts[i + 1];
    if (a.x < -1140 && b.x < -1140) return null;
    const [n0, n1] = [nrm[i], nrm[i + 1]];
    const e = (q: typeof a, m: V, s: number): V => [q.x + m[0] * q.w * 0.5 * s, q.y + m[1] * q.w * 0.5 * s];
    // each piece reaches a little into the next, so no seams show
    const ov = 0.35;
    const c2 = i + 2 <= n ? { ...b, x: b.x + (pts[i + 2].x - b.x) * ov, y: b.y + (pts[i + 2].y - b.y) * ov } : b;
    const quad = (s0: number, s1: number) => poly([e(a, n0, s0), e(c2, n1, s0), e(c2, n1, s1), e(a, n0, s1)]);
    const band = i % 10 < 2;
    const far = a.z < 0;
    // the pale belly is always the lower side: where he turns over, it rolls round the edge
    const dn = Math.max(-1, Math.min(1, n0[1] * 2.5)), sd = dn < 0 ? -1 : 1, bw = 0.58 * Math.abs(dn);
    const body = band ? GOLD : SCALE;
    const edge = (s: number) => { const [u, v] = [e(a, n0, s), e(c2, n1, s)]; return <line x1={u[0]} y1={u[1]} x2={v[0]} y2={v[1]} stroke={C.ink} strokeWidth={5} strokeLinecap="round" />; };
    return (
      <g key={i}>
        <path d={quad(1, -1)} fill={far ? mix(body, C.deep, 0.35) : body} />
        {/* lit back, pale belly on the lower side */}
        <path d={quad(sd, sd * (1 - bw))} fill={far ? mix(BELLY, C.deep, 0.5) : BELLY} />
        <path d={quad(-0.55 * sd, -0.82 * sd)} fill={C.paper} opacity={far ? 0.08 : 0.25} />
        {!band && i % 10 === 6 && <path d={quad(0.1 * sd, -0.4 * sd)} fill={SCALE_D} opacity={0.6} />}
        {edge(1)}{edge(-1)}
      </g>
    );
  };
  const back: React.ReactNode[] = [], front: React.ReactNode[] = [];
  for (let i = 0; i < n; i++) (pts[i].z < 0 ? back : front).push(seg(i));
  const h = pts[n], g = pts[n - 3];
  let ang = Math.atan2(h.y - g.y, h.x - g.x);
  // reared up, the head turns to face the Sun
  const reared = ez((k - 0.9) / 0.1);
  let dA = Math.atan2(20 - h.y, -6 - h.x) - ang;
  while (dA > Math.PI) dA -= 2 * Math.PI;
  while (dA < -Math.PI) dA += 2 * Math.PI;
  ang += dA * (0.55 + 0.45 * bite) * reared;
  const flip = Math.max(-1, Math.min(1, Math.cos(ang) * 5)); // never upside down: the head rolls over where it turns back
  const lick = Math.max(0, Math.sin(t * 2.1)) ** 3 * (1 - bite);
  const sun = 104 * (1 - 0.14 * bite);
  const light = 1 - 0.5 * bite;
  const rays = Array.from({ length: 14 }, (_, i) => {
    const a = (i / 14) * Math.PI * 2 + t * 0.12;
    const r1 = sun * 1.22, r2 = sun * (1.42 + 0.1 * Math.sin(t * 2 + i * 2)) * (0.8 + 0.2 * light);
    return <line key={i} x1={Math.cos(a) * r1} y1={Math.sin(a) * r1} x2={Math.cos(a) * r2} y2={Math.sin(a) * r2} stroke={C.lemon} strokeWidth={9} strokeLinecap="round" opacity={0.85 * light} />;
  });
  const pyr = (x: number, w: number, hh: number) => (
    <g key={x}>
      <path d={`M${x - w},346 L${x},${346 - hh} L${x + w * 0.35},346Z`} fill={mix(C.tangerine, C.deep, 0.62)} />
      <path d={`M${x + w * 0.35},346 L${x},${346 - hh} L${x + w},346Z`} fill={mix(C.tangerine, C.deep, 0.4)} />
      {[0.3, 0.55, 0.78].map((q) => <path key={q} d={`M${x - w * q},${346 - hh * (1 - q)} L${x + w * 0.35 * q},${346 - hh * (1 - q)} L${x + w * q},${346 - hh * (1 - q)}`} stroke={C.deep} strokeWidth={2} fill="none" opacity={0.3} />)}
    </g>
  );
  return S(
    <g>
      <defs><radialGradient id="x002sunglow"><stop offset="0.3" stopColor={C.lemon} stopOpacity={0.45} /><stop offset="1" stopColor={C.lemon} stopOpacity={0} /></radialGradient></defs>
      {eg > 0 && <g opacity={eg} transform={`translate(0,${(1 - eg) * 30})`}>
        <path d="M-900,352 Q-760,322 -600,338 T-300,350 L-300,362 L-900,362Z" fill={mix(C.tangerine, C.deep, 0.7)} />
        {pyr(-700, 120, 140)}{pyr(-545, 86, 98)}{pyr(-435, 54, 60)}
      </g>}
      <g transform={`scale(${1 - 0.94 * st})`} opacity={1 - ez((st - 0.55) / 0.45)}>
        <circle r={sun * 2.6} fill="url(#x002sunglow)" opacity={light} />
        {back}
        {rays}
        <circle r={sun} fill={mix(C.lemon, C.tangerine, 0.5 * bite)} />
        <circle r={sun * 0.8} cx={sun * 0.08} cy={-sun * 0.08} fill={C.paper} opacity={0.22 * light} />
        {front}
        <g transform={`translate(${h.x},${h.y}) rotate(${deg(ang)}) scale(${1 + 0.16 * bite},${(1 + 0.16 * bite) * flip})`}>
          <SnakeHead open={0.95 * bite + 0.05 * (1 + Math.sin(t * 2)) * (1 - bite)} tongue={lick} t={t} />
        </g>
      </g>
    </g>,
  );
};

// ---------------------------------------------------------------- 2. up before down
const danger = bell(0.6, 0.27, 0.17, 0.03);
/** Small danger graph: the line climbs, tops out and drops; an arrowhead leads it. k 0..1 draws it. */
const updown = (el: El, p: number, t: number) => {
  const k = c01(kf(el.k, p, 1));
  const w = el.w ?? 300, h = el.h ?? 170;
  const f: Fn = (u) => [-w / 2 + 14 + u * (w - 28), h / 2 - 8 - danger(u) * (h - 26)];
  const PEAK = 0.6;
  const [x, y] = f(k);
  const [x0, y0] = f(Math.max(0, k - 0.02));
  const a = k < 0.02 ? -20 : deg(Math.atan2(y - y0, x - x0));
  const c = mix(C.flamingo, C.aqua, ez((k - PEAK) / 0.3));
  return S(
    <g>
      <path d={`M${-w / 2},${-h / 2} V${h / 2} H${w / 2}`} fill="none" stroke={C.paper} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" opacity={0.8} />
      <path d={curvePath(f, Math.min(k, PEAK))} fill="none" stroke={C.flamingo} strokeWidth={12} strokeLinecap="round" />
      {k > PEAK && <path d={curvePath(f, k, PEAK)} fill="none" stroke={C.aqua} strokeWidth={12} strokeLinecap="round" />}
      <g transform={`translate(${x},${y}) rotate(${a}) scale(${1 + 0.05 * Math.sin(t * 4)})`}><path d="M26,0 L-10,-22 L-2,0 L-10,22Z" fill={c} stroke={c} strokeWidth={4} strokeLinejoin="round" /></g>
    </g>,
  );
};

// ---------------------------------------------------------------- 3. Eiffel Tower
const eiffel = (el: El, p: number, t: number, lt: number) => {
  const h = el.h ?? 330;
  const g = el.grow === undefined ? ez(lt / 1.8) : c01(kf(el.grow, p, 1));
  const iron = mix(C.tangerine, C.paper, 0.5), dark = mix(iron, C.deep, 0.42), lit = mix(iron, C.paper, 0.5);
  const W = (u: number) => h * (0.19 * Math.exp(-3.35 * u) + 0.004); // half width at height u (0..1), like the real curve
  const Y = (u: number) => -u * h;
  const F1 = 0.18, F2 = 0.36, TOP = 0.86;
  const inner = (u: number) => W(u) * (u < F1 ? 0.55 : 0.42); // gap between the legs
  const leg = (s: number, u0: number, u1: number) => {
    const o: V[] = [], i: V[] = [];
    for (let q = 0; q <= 10; q++) { const u = u0 + ((u1 - u0) * q) / 10; o.push([s * W(u), Y(u)]); i.unshift([s * inner(u), Y(u)]); }
    return poly([...o, ...i]);
  };
  const cross = (x0: (u: number) => number, x1: (u: number) => number, u0: number, u1: number, bays: number, key: string) =>
    Array.from({ length: bays }, (_, i) => {
      // bays get shorter towards the top
      const e = (q: number) => u0 + (u1 - u0) * (1 - (1 - q) ** 1.25);
      const [a, b] = [e(i / bays), e((i + 1) / bays)];
      return <path key={key + i} d={`M${x0(a)},${Y(a)} L${x1(b)},${Y(b)} M${x1(a)},${Y(a)} L${x0(b)},${Y(b)} M${x0(b)},${Y(b)} L${x1(b)},${Y(b)}`} />;
    });
  const shaft: V[] = [];
  for (let q = 0; q <= 14; q++) { const u = F2 + ((TOP - F2) * q) / 14; shaft.push([W(u), Y(u)]); }
  for (let q = 14; q >= 0; q--) { const u = F2 + ((TOP - F2) * q) / 14; shaft.push([-W(u), Y(u)]); }
  const deck = (u: number, over: number, th: number) => (
    <g>
      <rect x={-W(u) - over} y={Y(u) - th} width={2 * (W(u) + over)} height={th} rx={2} fill={lit} />
      <rect x={-W(u) - over} y={Y(u)} width={2 * (W(u) + over)} height={th * 0.7} fill={dark} />
    </g>
  );
  const on = ez((g - 0.96) / 0.04);
  const beam = Math.cos(t * 0.9);
  const archR = inner(0.02) * 0.98;
  const id = 'x002eiffel';
  return S(
    <g>
      <defs><clipPath id={id}><rect x={-h} y={-h * 1.1 * g} width={h * 2} height={h * 1.1 * g + 40} /></clipPath>
        <linearGradient id={id + 'b'} x1="0" x2="1"><stop offset="0" stopColor={C.lemon} stopOpacity={0.55} /><stop offset="1" stopColor={C.lemon} stopOpacity={0} /></linearGradient></defs>
      {/* the searchlight turns once the tower stands: wide when it sweeps past, thin when it points at us */}
      {on > 0 && [1, -1].map((s) => <path key={s} d={`M0,${Y(0.93)} L${h * 0.62},${Y(0.93) - 22} L${h * 0.62},${Y(0.93) + 22}Z`} fill={`url(#${id}b)`} transform={`scale(${s * beam},1)`} opacity={on * 0.75} />)}
      <g clipPath={`url(#${id})`}>
        {[-1, 1].map((s) => <g key={s}>
          <path d={`M${s * W(0) * 1.12},6 L${s * W(0) * 1.06},-8 L${s * inner(0) * 0.9},-8 L${s * inner(0) * 0.84},6Z`} fill={mix(C.paper, C.deep, 0.35)} />
          <path d={leg(s, 0, F1)} fill={s > 0 ? iron : dark} opacity={0.55} />
          <path d={leg(s, F1, F2)} fill={s > 0 ? iron : dark} opacity={0.55} />
        </g>)}
        <path d={poly(shaft)} fill={iron} opacity={0.5} />
        <g stroke={lit} strokeWidth={h * 0.0065} fill="none" strokeLinecap="round">
          {[-1, 1].flatMap((s) => [
            ...cross((u) => s * inner(u), (u) => s * W(u), 0.02, F1, 4, 'a' + s),
            ...cross((u) => s * inner(u), (u) => s * W(u), F1 + 0.02, F2, 4, 'b' + s),
          ])}
          {cross((u) => -W(u), (u) => W(u), F2 + 0.02, TOP, 11, 'c')}
        </g>
        <g stroke={lit} strokeWidth={h * 0.012} fill="none" strokeLinecap="round" strokeLinejoin="round">
          {[-1, 1].map((s) => <g key={s}><path d={leg(s, 0, F1)} /><path d={leg(s, F1, F2)} /></g>)}
          <path d={poly(shaft)} />
          {/* the great arch between the feet */}
          <path d={`M${-archR},${Y(0.02)} A${archR},${h * 0.13} 0 0 1 ${archR},${Y(0.02)}`} />
          <path d={`M${-archR * 0.88},${Y(0.02)} A${archR * 0.88},${h * 0.115} 0 0 1 ${archR * 0.88},${Y(0.02)}`} strokeWidth={h * 0.006} />
        </g>
        {deck(F1, h * 0.022, h * 0.02)}{deck(F2, h * 0.018, h * 0.017)}{deck(TOP, h * 0.016, h * 0.014)}
        <path d={`M${-h * 0.018},${Y(TOP) - h * 0.012} L${-h * 0.013},${Y(0.91)} A${h * 0.013},${h * 0.013} 0 0 1 ${h * 0.013},${Y(0.91)} L${h * 0.018},${Y(TOP) - h * 0.012}Z`} fill={lit} />
        <line x1={0} y1={Y(0.92)} x2={0} y2={Y(1.02)} stroke={lit} strokeWidth={h * 0.011} strokeLinecap="round" />
      </g>
      {/* the building edge glows while it goes up */}
      {g > 0.02 && g < 1 && <ellipse cx={0} cy={-h * 1.02 * g} rx={W(Math.min(1, g)) + 10} ry={5} fill={C.lemon} opacity={0.8} />}
      {/* the evening sparkle */}
      {on > 0 && Array.from({ length: 34 }, (_, i) => {
        const u = 0.03 + 0.86 * rnd(i, 61);
        const s = rnd(i, 63) < 0.5 ? -1 : 1;
        const x = s * (u < F2 ? inner(u) + (W(u) - inner(u)) * rnd(i, 65) : W(u) * rnd(i, 65));
        const tw = Math.max(0, Math.sin(t * 3.4 + i * 2.4)) ** 4;
        return <circle key={i} cx={x} cy={Y(u)} r={1.6 + 3 * tw} fill={C.lemon} opacity={on * (0.25 + 0.75 * tw)} />;
      })}
      <circle cx={0} cy={Y(0.93)} r={5} fill={C.lemon} opacity={on} />
    </g>,
  );
};

// ---------------------------------------------------------------- 4. ground and air under the lift
/** A slice of Earth: gently curved ground with grass, trees and a small town, a blue layer of air that thins into space, drifting clouds and an airliner. (0,0) = the ground at the lift. */
const ground = (el: El, _p: number, t: number, lt: number) => {
  const R = 12000;
  const g = ez(lt / 1.2);
  const y = (x: number) => R - Math.sqrt(R * R - x * x);
  const x0 = -(el.left ?? 900), x1 = el.right ?? 1300;
  const arc = (dy: number) => { let d = ''; for (let x = x0; x <= x1; x += 50) d += `${d ? 'L' : 'M'}${x},${(y(x) + dy).toFixed(1)}`; return d; };
  const slab = (up: number) => `${arc(-up)} L${x1},260 L${x0},260Z`;
  const wrap = (x: number) => x0 + ((((x - x0) % (x1 - x0)) + (x1 - x0)) % (x1 - x0));
  const grass = mix(C.aqua, C.deep, 0.5);
  const clouds: [number, number, number, number][] = [[-640, 72, 0.62, 7], [-250, 48, 0.46, 9], [250, 66, 0.55, 6], [640, 44, 0.42, 8], [1010, 74, 0.6, 7]];
  const px = wrap(-700 + t * 34);
  return S(
    <g>
      <defs><linearGradient id="x002air" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stopColor={C.cobalt} stopOpacity={0.75} /><stop offset="0.3" stopColor={C.cobalt} stopOpacity={0.42} /><stop offset="0.65" stopColor={mix(C.cobalt, C.aqua, 0.4)} stopOpacity={0.16} /><stop offset="1" stopColor={C.aqua} stopOpacity={0} /></linearGradient></defs>
      {/* the air: two thin shells slide against each other so it shimmers */}
      <g opacity={g}>
        <path d={`${arc(-118 - 3 * Math.sin(t * 0.7))} L${x1},40 L${x0},40Z`} fill="url(#x002air)" />
        <path d={`${arc(-84 + 3 * Math.sin(t * 0.7))} L${x1},40 L${x0},40Z`} fill="url(#x002air)" opacity={0.7} />
        <path d={arc(-117)} fill="none" stroke={C.aqua} strokeWidth={2} opacity={0.35 + 0.1 * Math.sin(t * 0.9)} />
      </g>
      {clouds.map(([cx, up, k, v], i) => {
        const x = wrap(cx + t * v);
        const e = Math.min(1, (x - x0) / 90, (x1 - x) / 90); // clouds fade at the ends of the slice
        return <Puff key={i} x={x} y={y(x) - up} k={k} fill={C.paper} o={0.55 * g * e} />;
      })}
      <g transform={`translate(${px},${y(px) - 92}) rotate(-3)`} opacity={g * Math.min(1, (px - x0) / 90, (x1 - px) / 90)}>
        <path d="M-150,5 L-20,1" stroke={C.paper} strokeWidth={3} opacity={0.3} strokeLinecap="round" />
        <path d="M-18,0 Q-18,-4 -10,-4 L12,-4 Q20,-2 20,0 Q18,4 10,4 L-12,4Z M-2,0 L-10,12 L-4,12 L6,0Z M-16,-2 L-20,-12 L-14,-12 L-10,-2Z" fill={C.paper} />
      </g>
      <g transform={`translate(0,${(1 - g) * 90})`}>
        <path d={slab(0)} fill={mix(C.tangerine, C.deep, 0.72)} />
        <path d={`${arc(0)} L${x1},46 L${x0},46Z`} fill={grass} />
        <path d={arc(0)} fill="none" stroke={mix(C.aqua, C.paper, 0.1)} strokeWidth={6} strokeLinecap="round" />
        {/* small life on it: trees, two houses, grass moving in the wind */}
        {([[-700, 0.5], [-655, 0.38], [-420, 0.44], [520, 0.5], [566, 0.36], [890, 0.46], [935, 0.6], [1080, 0.4]] as V[]).map(([x, k], i) => <Tree key={i} x={x} y={y(x) + 3} k={k} t={t} dark={0.3} />)}
        {([[-560, 40], [700, 46], [770, 34]] as V[]).map(([x, w], i) => (
          <g key={i} transform={`translate(${x},${y(x)})`}>
            <rect x={-w / 2} y={-w * 0.62} width={w} height={w * 0.66} fill={mix(C.paper, C.deep, 0.3)} />
            <path d={`M${-w * 0.62},${-w * 0.6} L0,${-w * 1.05} L${w * 0.62},${-w * 0.6}Z`} fill={mix(C.red, C.deep, 0.25)} />
            <rect x={-w * 0.12} y={-w * 0.42} width={w * 0.24} height={w * 0.22} fill={C.lemon} />
          </g>
        ))}
        {Array.from({ length: 46 }, (_, i) => {
          const x = x0 + 30 + ((x1 - x0 - 60) * (i + rnd(i, 71))) / 46;
          const s = Math.sin(t * 1.8 + x * 0.01) * 4;
          return <path key={i} d={`M${x - 4},${y(x)} q${s * 0.4},-8 ${s},-14 M${x + 3},${y(x)} q${s * 0.4},-6 ${s + 4},-11`} stroke={mix(C.aqua, C.deep, 0.15)} strokeWidth={3} fill="none" strokeLinecap="round" />;
        })}
      </g>
    </g>,
  );
};

// ---------------------------------------------------------------- 5. observatory
/** Observatory: the shutters part (open 0..1), the telescope swings up through the gap and follows the sky.
 *  view 0..1 with to=[x0,y0,x1,y1]: the patch of sky it looks at (two faint sight lines to a panel). */
const observatory = (el: El, p: number, t: number) => {
  const s = (el.s ?? 100) / 100;
  const op = c01(kf(el.open, p, 1));
  const view = c01(kf(el.view, p, 0));
  const aim = -52 + 14 * ez(op) + 2.2 * Math.sin(t * 0.35); // degrees; it lifts out as the dome opens, then tracks slowly
  const gap = 3 + 17 * ez(op);
  const R = 122;
  const wall = mix(C.paper, C.deep, 0.12), shade = mix(C.paper, C.deep, 0.32), dk = mix(C.paper, C.deep, 0.55);
  const A = (a: number, r = R): V => [Math.cos(rad(a)) * r, Math.sin(rad(a)) * r];
  const sector = (a0: number, a1: number) => { const [x0, y0] = A(a0); const [x1, y1] = A(a1); return `M0,0 L${x0},${y0} A${R},${R} 0 0 1 ${x1},${y1}Z`; };
  const out = 26 + 62 * ez(op); // how far the tube reaches past the dome
  const tip = A(aim, R + out);
  const T: V = [tip[0], tip[1] - 14];
  return S(
    <g transform={`scale(${s})`}>
      {view > 0 && el.to && (() => {
        const [ax, ay, bx, by] = (el.to as number[]).map((v) => v / s);
        const c0 = L2(T, [ax, ay], view), c1 = L2(T, [bx, by], view);
        return <><path d={poly([T, c0, c1])} fill={C.aqua} opacity={0.1 * view} />
          <path d={`M${T[0]},${T[1]} L${c0[0]},${c0[1]} M${T[0]},${T[1]} L${c1[0]},${c1[1]}`} stroke={C.aqua} strokeWidth={2.5} strokeDasharray="4 9" strokeDashoffset={-t * 14} opacity={0.6 * view} /></>;
      })()}
      <g transform="translate(0,-14)">
        {/* the dark inside of the dome shows through the gap */}
        <path d={`M${-R},0 A${R},${R} 0 0 1 ${R},0Z`} fill={C.deep} />
        <path d={`M${-R},0 A${R},${R} 0 0 1 ${R},0Z`} fill={C.lemon} opacity={0.1} />
        {/* telescope: white tube, open truss, dark front ring, finder on top */}
        <g transform={`rotate(${aim})`}>
          <rect x={-10} y={-24} width={R * 0.62} height={48} rx={8} fill={shade} />
          <rect x={R * 0.5} y={-20} width={R * 0.5 + out - 12} height={40} rx={4} fill={wall} />
          <rect x={R * 0.5} y={4} width={R * 0.5 + out - 12} height={16} fill={shade} />
          {[0.62, 0.86, 1.1].map((q) => <rect key={q} x={R * q} y={-22} width={7} height={44} rx={2} fill={C.tangerine} opacity={R * q < R + out - 20 ? 1 : 0} />)}
          <rect x={R + out - 16} y={-25} width={16} height={50} rx={5} fill={C.cobalt} />
          <ellipse cx={R + out} cy={0} rx={6} ry={22} fill={mix(C.aqua, C.paper, 0.4)} opacity={0.65 + 0.25 * Math.sin(t * 1.6)} />
          <rect x={R * 0.75} y={-36} width={58} height={11} rx={5} fill={dk} />
          <rect x={R * 0.8} y={-28} width={6} height={9} fill={dk} />
        </g>
        {/* the shell: two parts that slide away from the gap, with ribs and a round shadow side */}
        <path d={sector(-180, aim - gap)} fill={wall} />
        <path d={sector(aim + gap, 0)} fill={C.paper} />
        <path d={`M${-R},0 A${R},${R} 0 0 1 ${A(aim - gap)[0]},${A(aim - gap)[1]} L${A(aim - gap, R * 0.7)[0]},${A(aim - gap, R * 0.7)[1]} A${R * 0.98},${R * 0.98} 0 0 0 ${-R * 0.55},0Z`} fill={shade} opacity={0.45} />
        {[-160, -138, -114, -90].filter((a) => a < aim - gap - 6).map((a) => { const [x, y] = A(a); return <path key={a} d={`M${x * 0.12},0 Q${x * 0.95},${y * 0.55} ${x},${y}`} stroke={dk} strokeWidth={2.5} fill="none" opacity={0.4} />; })}
        {[aim - gap, aim + gap].map((a, i) => { const [x, y] = A(a, R + 5); const [x2, y2] = A(a, 34); return <line key={i} x1={x2} y1={y2} x2={x} y2={y} stroke={dk} strokeWidth={8} strokeLinecap="round" />; })}
      </g>
      {/* ring the dome turns on, walls, windows, door, steps */}
      <rect x={-134} y={-16} width={268} height={16} rx={6} fill={dk} />
      {Array.from({ length: 9 }, (_, i) => { const x = -118 + ((i * 29.5 + t * 5) % 265); return <circle key={i} cx={Math.min(118, x)} cy={-8} r={3} fill={C.paper} opacity={x < 118 ? 0.6 : 0} />; })}
      <path d="M-122,0 H122 L126,124 H-126Z" fill={wall} />
      <path d="M-122,0 H-40 L-46,124 H-126Z" fill={shade} opacity={0.6} />
      <rect x={-126} y={112} width={252} height={12} fill={dk} />
      <path d="M-24,124 V66 A24,24 0 0 1 24,66 V124Z" fill={mix(C.cobalt, C.deep, 0.45)} />
      <circle cx={14} cy={92} r={3.5} fill={C.lemon} />
      {[-84, 84].map((x) => <g key={x}><rect x={x - 20} y={34} width={40} height={42} rx={6} fill={mix(C.lemon, C.tangerine, 0.12)} opacity={0.85 + 0.1 * Math.sin(t * 1.1 + x)} /><path d={`M${x},34 V76 M${x - 20},55 H${x + 20}`} stroke={dk} strokeWidth={4} /></g>)}
      <path d="M-24,42 Q0,28 24,42" fill="none" stroke={dk} strokeWidth={5} strokeLinecap="round" />
    </g>,
  );
};

// ---------------------------------------------------------------- 6. world map
/** Flat world map, w px wide. zones: [{lon, lat, rx, ry, color, on}] glowing patches (on = keyframes 0..1),
 *  marks: [{lon, lat, label, dx, dy, on}] pins, dim: darkened areas. */
const worldMap = (el: El, p: number, t: number, lt: number) => {
  const w = el.w ?? 1200, k = w / 360;
  const P = (lon: number, lat: number): V => [lon * k, -lat * k];
  const path = (q: V[]) => poly(q.map(([a, b]) => P(a, b)));
  const land = LAND.map(path).join('');
  const zone = (z: any, i: number, dark = false) => {
    const o = c01(kf(z.on ?? 1, p, 1));
    if (o <= 0) return null;
    const [x, y] = P(z.lon, z.lat);
    return <g key={(dark ? 'd' : 'z') + i} opacity={o}>
      <ellipse cx={x} cy={y} rx={z.rx * k} ry={z.ry * k} fill={dark ? C.deep : col(z.color ?? 'lemon')} opacity={dark ? 0.62 : 0.36 + 0.05 * Math.sin(t * 2 + i)} />
      {!dark && <ellipse cx={x} cy={y} rx={z.rx * k * (0.9 + 0.1 * Math.sin(t * 1.6))} ry={z.ry * k * (0.9 + 0.1 * Math.sin(t * 1.6))} fill="none" stroke={col(z.color ?? 'lemon')} strokeWidth={4} strokeDasharray="14 10" opacity={0.8} />}
    </g>;
  };
  const sea = mix(C.cobalt, C.deep, 0.6), green = mix(C.aqua, C.deep, 0.28);
  const id = 'x002map' + Math.round(w);
  return S(
    <g opacity={ez(lt / 0.8)}>
      <defs>
        <clipPath id={id}><rect x={-w / 2} y={-w / 4} width={w} height={w / 2} rx={24} /></clipPath>
        <clipPath id={id + 'l'}><path d={land} /></clipPath>
        <linearGradient id={id + 's'} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={mix(sea, C.paper, 0.1)} /><stop offset="0.5" stopColor={mix(sea, C.cobalt, 0.35)} /><stop offset="1" stopColor={mix(sea, C.deep, 0.15)} /></linearGradient>
      </defs>
      <g clipPath={`url(#${id})`}>
        <rect x={-w / 2} y={-w / 4} width={w} height={w / 2} fill={`url(#${id}s)`} />
        {/* grid of latitude and longitude */}
        <g stroke={C.paper} strokeWidth={1.5} opacity={0.13}>
          {[-150, -120, -90, -60, -30, 0, 30, 60, 90, 120, 150].map((a) => <line key={a} x1={a * k} x2={a * k} y1={-w / 4} y2={w / 4} />)}
          {[-60, -30, 0, 30, 60].map((a) => <line key={a} x1={-w / 2} x2={w / 2} y1={a * k} y2={a * k} strokeDasharray={a ? undefined : '10 8'} />)}
        </g>
        {/* shallow water round the coasts, then land, then the greener and drier belts */}
        <path d={land} fill={C.aqua} stroke={C.aqua} strokeWidth={k * 3.6} strokeLinejoin="round" opacity={0.16} />
        <path d={land} fill={green} stroke={mix(green, C.paper, 0.35)} strokeWidth={Math.max(1.5, k * 0.45)} strokeLinejoin="round" />
        <g clipPath={`url(#${id}l)`}>
          {([[8, 23, 38, 9, C.lemon, 0.3], [46, 23, 14, 8, C.lemon, 0.28], [92, 41, 20, 6, C.lemon, 0.2], [133, -25, 14, 8, C.tangerine, 0.24], [-110, 34, 10, 7, C.lemon, 0.2], [-69, -24, 5, 12, C.lemon, 0.2],
            [-61, -5, 13, 9, C.deep, 0.24], [21, 0, 11, 7, C.deep, 0.24], [112, 1, 22, 7, C.deep, 0.2], [70, 74, 130, 9, C.paper, 0.3], [-95, 75, 60, 10, C.paper, 0.35], [-42, 74, 26, 14, C.paper, 0.8]] as [number, number, number, number, string, number][])
            .map(([lo, la, rx, ry, c, o], i) => { const [x, y] = P(lo, la); return <g key={i} opacity={Math.min(1, o * 1.7)}><radialGradient id={id + 'b' + i}><stop offset="0.25" stopColor={c} /><stop offset="1" stopColor={c} stopOpacity={0} /></radialGradient><ellipse cx={x} cy={y} rx={rx * k * 1.25} ry={ry * k * 1.25} fill={`url(#${id}b${i})`} /></g>; })}
          {/* mountain chains */}
          <g stroke={C.paper} strokeWidth={k * 1.1} strokeLinecap="round" strokeDasharray={`${k * 0.2} ${k * 2}`} opacity={0.4} fill="none">
            {([[[-150, 63], [-128, 56], [-115, 46], [-107, 36], [-100, 22]], [[-76, 6], [-79, -4], [-70, -18], [-70, -35], [-73, -50]], [[70, 35], [82, 30], [95, 28], [102, 32]], [[6, 45], [14, 47], [25, 45]], [[60, 66], [59, 52]]] as V[][])
              .map((q, i) => <path key={i} d={q.map(([a, b], j) => { const [x, y] = P(a, b); return `${j ? 'L' : 'M'}${x},${y}`; }).join('')} />)}
          </g>
        </g>
        {WATER.map((q, i) => <path key={i} d={path(q)} fill={mix(sea, C.cobalt, 0.35)} />)}
        {ICE.map((q, i) => <path key={i} d={path(q)} fill={mix(C.paper, C.cobalt, 0.2)} opacity={0.85} />)}
        {(el.zones ?? []).map((z: any, i: number) => zone(z, i))}
        {(el.dim ?? []).map((z: any, i: number) => zone(z, i, true))}
      </g>
      <rect x={-w / 2} y={-w / 4} width={w} height={w / 2} rx={24} fill="none" stroke={C.paper} strokeWidth={4} opacity={0.35} />
      {(el.marks ?? []).map((m: any, i: number) => {
        const o = c01(kf(m.on ?? 1, p, 1));
        if (o <= 0) return null;
        const [x, y] = P(m.lon, m.lat);
        const ring = (t * 0.55 + i * 0.4) % 1;
        return (
          <g key={'m' + i} opacity={o} transform={`translate(${x},${y})`}>
            <circle r={12 + 34 * ring} fill="none" stroke={C.flamingo} strokeWidth={4} opacity={1 - ring} />
            <g transform={`translate(0,${-(1 - ez(o)) * 40})`}>
              <path d="M0,0 C-6,-14 -19,-22 -19,-37 A19,19 0 0 1 19,-37 C19,-22 6,-14 0,0Z" fill={C.flamingo} stroke={C.paper} strokeWidth={4} />
              <circle cy={-37} r={7} fill={C.paper} />
              {m.label && txt(m.label, m.dx ?? 0, m.dy ?? -70, 30, C.paper)}
            </g>
          </g>
        );
      })}
    </g>,
  );
};

// ---------------------------------------------------------------- 8. golf
/** The putt on a sloping green. (0,0) = middle of the green. swing 0..1: the putter comes through (hits at 0.6);
 *  hit: [contact, end] rolls the ball to 0.56 first; ball 0..1: along the putt (0.56 = it has slid past the hole, 0.72 = on the patch, 1 = in the hole); patch 0..1. */
const HOLE: V = [150, -34];
const PUTT = spline([[-470, 96], [-250, 70], [-20, 22], [120, -14], [262, -38], [372, -62], [430, -84], [420, -112], [348, -112], [250, -78], HOLE]);
const golf = (el: El, p: number, t: number) => {
  const K = (v: any, fb = 0) => kf(v, p, fb);
  const h = el.hit as V | undefined; // [contact, first stop]: struck, so it leaves fast and rolls out slowly
  const b = h && p < h[1] ? 0.56 * (1 - (1 - c01((p - h[0]) / (h[1] - h[0]))) ** 2.2) : c01(K(el.ball, 0)), sw = K(el.swing, 0), patch = ez(c01(K(el.patch, 0)));
  const [bx, by] = PUTT(b);
  const drop = ez((b - 0.975) / 0.025);
  const G = mix(C.aqua, C.deep, 0.42), F = mix(C.aqua, C.deep, 0.62), RO = mix(C.aqua, C.deep, 0.74);
  const green = 'M-600,70 C-560,-20 -300,-60 -80,-110 C140,-160 420,-220 590,-130 C700,-70 640,60 460,110 C240,170 -120,190 -360,180 C-520,172 -620,130 -600,70Z';
  const wave = (q: number) => Math.sin(t * 3.2 - q * 3.4) * 9 * q;
  const swing = sw <= 0 ? 0 : sw < 0.4 ? -ez(sw / 0.4) * 0.8 : -0.8 + 1.5 * ez((sw - 0.4) / 0.4) - 0.7 * ez((sw - 0.8) / 0.2);
  const PX = 402, PY = -98;
  return S(
    <g>
      {/* the hill the green lies on, far trees behind it */}
      <path d="M-1500,250 C-1100,240 -800,190 -560,60 C-300,-70 60,-250 520,-262 C800,-268 960,-200 1100,-150 L1100,560 L-1500,560Z" fill={mix(RO, C.cobalt, 0.12)} />
      {([[330, -262, 0.8], [395, -266, 1.05], [470, -262, 0.75], [700, -246, 1.1], [770, -236, 0.85], [-330, -32, 0.6], [-285, -50, 0.75]] as [number, number, number][]).map(([x, y, k], i) => <Tree key={i} x={x} y={y + 8} k={k} t={t} dark={0.55} />)}
      <path d="M-1500,330 C-1000,300 -760,230 -520,120 C-240,-10 120,-206 540,-214 C800,-218 960,-160 1100,-110 L1100,560 L-1500,560Z" fill={F} />
      <defs><clipPath id="x002green"><path d={green} /></clipPath></defs>
      <path d={green} fill={mix(G, C.deep, 0.35)} transform="translate(-6,14)" />
      <path d={green} fill={G} />
      <g clipPath="url(#x002green)">
        {/* mown stripes that follow the slope */}
        {Array.from({ length: 9 }, (_, i) => <path key={i} d={`M${-760 + i * 170},240 C${-640 + i * 170},100 ${-520 + i * 170},-60 ${-380 + i * 170},-260 L${-295 + i * 170},-260 C${-435 + i * 170},-60 ${-555 + i * 170},100 ${-675 + i * 170},240Z`} fill={C.paper} opacity={0.045} />)}
        {/* contour lines and little chevrons running downhill: this is why the ball turns */}
        {[0, 1, 2].map((i) => <path key={i} d={`M${230 + i * 74},-240 C${250 + i * 90},-150 ${330 + i * 84},-60 ${300 + i * 100},60`} stroke={C.paper} strokeWidth={3} fill="none" opacity={0.16} />)}
        {Array.from({ length: 6 }, (_, i) => {
          const q = (t * 0.28 + i / 6) % 1;
          const x = 520 - q * 260, y = -160 + (i % 3) * 34 + q * 44;
          return <path key={i} d={`M${x + 9},${y - 11} L${x - 6},${y} L${x + 9},${y + 8}`} stroke={C.paper} strokeWidth={4} fill="none" strokeLinecap="round" strokeLinejoin="round" opacity={0.5 * Math.sin(Math.PI * q)} />;
        })}
      </g>
      {/* the one exact patch */}
      {patch > 0 && <g transform={`translate(${PX},${PY})`} opacity={patch}>
        <ellipse rx={66 * patch} ry={29 * patch} fill={C.lemon} opacity={0.3 + 0.1 * Math.sin(t * 4)} />
        <ellipse rx={66 * patch} ry={29 * patch} fill="none" stroke={C.lemon} strokeWidth={5} strokeDasharray="14 9" strokeDashoffset={-t * 16} />
      </g>}
      {/* the ball's track, the hole, the flag in the wind */}
      {b > 0.005 && <path d={curvePath(PUTT, Math.min(b, 0.985))} fill="none" stroke={C.paper} strokeWidth={4} strokeDasharray="2 13" strokeLinecap="round" opacity={0.7} />}
      <ellipse cx={HOLE[0]} cy={HOLE[1]} rx={30} ry={13} fill={C.deep} />
      <path d={`M${HOLE[0] - 30},${HOLE[1]} A30,13 0 0 0 ${HOLE[0] + 30},${HOLE[1]}`} fill="none" stroke={C.paper} strokeWidth={4} opacity={0.8} />
      <line x1={HOLE[0]} y1={HOLE[1]} x2={HOLE[0]} y2={HOLE[1] - 210} stroke={C.paper} strokeWidth={7} strokeLinecap="round" />
      <path d={`M${HOLE[0]},${HOLE[1] - 208} ${[0.25, 0.5, 0.75, 1].map((q) => `L${HOLE[0] + 100 * q},${HOLE[1] - 208 + 26 * q + wave(q)}`).join(' ')} ${[0.75, 0.5, 0.25, 0].map((q) => `L${HOLE[0] + 100 * q},${HOLE[1] - 142 - 22 * q + wave(q)}`).join(' ')}Z`} fill={C.flamingo} strokeLinejoin="round" stroke={C.flamingo} strokeWidth={4} />
      {drop < 1 && <g transform={`translate(${bx},${by - 13 + drop * 20}) scale(${1 - 0.25 * drop})`} opacity={1 - ez((drop - 0.6) / 0.4)}>
        <circle r={16} fill={C.paper} />
        <g transform={`rotate(${b * 2600})`} fill={mix(C.paper, C.deep, 0.3)}><circle cx={6} cy={-5} r={2.4} /><circle cx={-6} cy={-3} r={2.4} /><circle cx={1} cy={7} r={2.4} /><circle cx={-3} cy={-10} r={2} /></g>
      </g>}
      {drop > 0 && drop < 1 && <ellipse cx={HOLE[0]} cy={HOLE[1]} rx={30 + 40 * drop} ry={13 + 18 * drop} fill="none" stroke={C.lemon} strokeWidth={5} opacity={1 - drop} />}
      {/* the putter: draws back, comes through, rests */}
      {el.putter !== false && <g transform={`translate(-520,-150) rotate(${-swing * 26})`}>
        <line x1={0} y1={0} x2={24} y2={236} stroke={mix(C.paper, C.deep, 0.2)} strokeWidth={8} strokeLinecap="round" />
        <line x1={0} y1={0} x2={6} y2={62} stroke={C.tangerine} strokeWidth={14} strokeLinecap="round" />
        <path d="M14,232 H52 Q58,232 58,240 V250 H12Z" fill={C.paper} />
      </g>}
    </g>,
  );
};

// ---------------------------------------------------------------- 9 and 15. graphs
const Axes: React.FC<{ w: number; h: number }> = ({ w, h }) => <>
  {[0.25, 0.5, 0.75].map((q) => <line key={q} x1={-w / 2} x2={w / 2} y1={h / 2 - q * h} y2={h / 2 - q * h} stroke={C.paper} strokeWidth={2} opacity={0.1} />)}
  <path d={`M${-w / 2},${-h / 2} V${h / 2} H${w / 2}`} stroke={C.paper} strokeWidth={5} fill="none" strokeLinecap="round" strokeLinejoin="round" />
</>;
const drift = (el: El, p: number, _t: number, lt: number) => {
  const w = el.w ?? 900, h = el.h ?? 460;
  const k = c01(kf(el.k, p, 0));
  const yKey = -h * 0.42;
  const f: Fn = (u) => [-w / 2 + u * w, h / 2 - u ** 2 * h * 0.95];
  const area = k > 0 ? `${curvePath(f, k)} L${f(k)[0]},${h / 2} L${-w / 2},${h / 2}Z` : '';
  return S(
    <g opacity={ez(lt / 0.7)}>
      <defs><linearGradient id="x002drift" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={C.flamingo} stopOpacity={0.35} /><stop offset="1" stopColor={C.flamingo} stopOpacity={0.03} /></linearGradient></defs>
      <Axes w={w} h={h} />
      <line x1={-w / 2} y1={yKey} x2={w / 2} y2={yKey} stroke={C.lemon} strokeWidth={4} strokeDasharray="14 12" />
      {txt('Width of the Keyhole', -w / 2 + 24, yKey - 18, 30, C.lemon, 'start')}
      {txt('2020', -w / 2, h / 2 + 42, 30)}
      {txt('2068', w / 2, h / 2 + 42, 30)}
      {txt('Drift', -w / 2 - 20, -h / 2 + 10, 30, C.paper, 'end')}
      <path d={area} fill="url(#x002drift)" />
      <GraphLine f={f} k={k} color={C.flamingo} width={9} />
    </g>,
  );
};
const YR4 = bell(0.62, 0.21, 0.115);
const OLD = bell(0.38, 0.14, 0.1);
/** Impact odds of 2024 YR4 rising to about 1 in 30 and falling to almost zero (k); ghost: Apophis did the same in 2004. */
const odds = (el: El, p: number, _t: number, lt: number) => {
  const w = el.w ?? 900, h = el.h ?? 420;
  const k = c01(kf(el.k, p, 0)), gh = c01(kf(el.ghost, p, 0));
  const f = (g: (u: number) => number, peak: number): Fn => (u) => [-w / 2 + u * w, h / 2 - g(u) * peak * h];
  return S(
    <g opacity={ez(lt / 0.7)}>
      <Axes w={w} h={h} />
      {txt('Chance of Impact', -w / 2, -h / 2 - 22, 30, C.paper, 'start')}
      {txt('Time', w / 2, h / 2 + 42, 30, C.paper, 'end')}
      {/* the older curve peaks further left, so its label has clear space above its own peak */}
      <GraphLine f={f(OLD, 0.78)} k={gh} color={C.lemon} width={6} dash="4 13" opacity={0.9} tip={false} />
      {gh > 0.42 && txt('Apophis, 2004', -w / 2 + 0.36 * w, h / 2 - 0.78 * h - 24, 30, C.lemon, 'middle', ez((gh - 0.42) / 0.12))}
      <GraphLine f={f(YR4, 0.92)} k={k} color={C.flamingo} width={9} />
      {k > 0.55 && txt('About 1 in 30', -w / 2 + 0.62 * w, h / 2 - 0.92 * h - 26, 44, C.flamingo, 'middle', ez((k - 0.55) / 0.07))}
    </g>,
  );
};

// ---------------------------------------------------------------- 10. radio dishes
/**
 * Radio dish. wave: [[start, end], ...] (scene progress): while it sends, curved wave fronts leave the dish one after
 * another, spread along the beam to (dx, dy), and lemon echoes come back from there. trip: seconds one way.
 * listen: true = this dish only hears the echo (its light comes on when the echo arrives). echo: false = sends only.
 */
const dish = (el: El, p: number, t: number, _lt: number, sceneSec: number) => {
  const dx = el.dx ?? 600, dy = el.dy ?? -500, k = el.s ?? 1;
  const D = Math.hypot(dx, dy), a = deg(Math.atan2(dy, dx));
  const now = p * sceneSec, trip = el.trip ?? 1.2, STEP = el.step ?? 0.15, beam = el.beam ?? 7;
  const HORN = 74 * k;
  const wins: V[] = (el.wave ?? []).map(([s, e]: V) => [s * sceneSec, e * sceneSec]);
  const births = wins.flatMap(([s, e]) => { const o: number[] = []; for (let b = s; b <= e; b += STEP) o.push(b); return o; });
  const front = (R: number, half: number) => `M${(Math.cos(rad(-half)) * R).toFixed(1)},${(Math.sin(rad(-half)) * R).toFixed(1)} A${R.toFixed(1)},${R.toFixed(1)} 0 0 1 ${(Math.cos(rad(half)) * R).toFixed(1)},${(Math.sin(rad(half)) * R).toFixed(1)}`;
  const live = (off: number, len: number) => births.reduce((m, b) => Math.max(m, Math.sin(Math.PI * c01((now - b - off) / len))), 0);
  const sending = el.listen ? 0 : live(-0.1, 0.5);
  const hearing = el.echo === false ? 0 : live(trip * 2 - 0.15, 0.6);
  const hit = live(trip - 0.1, 0.5);
  const metal = C.paper, mid = mix(C.paper, C.deep, 0.25), low = mix(C.paper, C.deep, 0.5);
  return S(
    <g>
      <defs><clipPath id={`x002air${Math.round(el.dx ?? 0)}`}><rect x={-2400} y={-2400} width={4800} height={2400 + 22} /></clipPath></defs>
      <g clipPath={`url(#x002air${Math.round(el.dx ?? 0)})`}>{!el.listen && births.map((b, i) => {
        const u = (now - b) / trip;
        if (u <= 0 || u >= 2) return null;
        if (u < 1) {
          const R = HORN + (D - HORN) * u;
          return <path key={i} d={front(R, beam)} transform={`rotate(${a})`} fill="none" stroke={C.aqua} strokeWidth={9 - 3 * u} strokeLinecap="round" opacity={0.95 * Math.min(1, u * 8) * (1 - 0.35 * u)} />;
        }
        if (el.echo === false) return null;
        const v = u - 1;
        return <path key={'e' + i} d={front(30 + (D - 60) * v, el.spread ?? beam + 2)} transform={`translate(${dx},${dy}) rotate(${a + 180 + (el.turn ?? 0)})`} fill="none" stroke={C.lemon} strokeWidth={7.5 - 2.5 * v} strokeLinecap="round" opacity={0.95 * Math.min(1, v * 8) * (1 - 0.45 * v)} />;
      })}</g>
      {!el.listen && el.echo !== false && hit > 0 && <circle cx={dx} cy={dy} r={46 + 10 * hit} fill="none" stroke={C.lemon} strokeWidth={5} opacity={hit * 0.8} />}
      <g transform={`scale(${k})`}>
        {/* mount: legs, cabin, turning yoke */}
        <path d="M-54,62 L-16,-2 M54,62 L16,-2 M-38,34 H38 M-36,34 L22,8 M36,34 L-22,8" stroke={low} strokeWidth={8} strokeLinecap="round" fill="none" />
        <rect x={-66} y={54} width={132} height={12} rx={5} fill={low} />
        <circle r={20} fill={mid} /><circle r={9} fill={low} />
        <g transform={`rotate(${a + 90 + Math.sin(t * 0.5) * 0.6})`}>
          {/* back ribs, bowl, rim, struts to the receiver */}
          <path d="M-52,-26 L0,-2 L52,-26 M-26,-14 V-24 M26,-14 V-24" stroke={low} strokeWidth={6} fill="none" strokeLinecap="round" />
          <path d="M-106,-62 Q0,26 106,-62 Q0,-40 -106,-62Z" fill={mid} />
          <path d="M-106,-62 Q0,26 106,-62 Q40,-8 0,-8 Q-56,-8 -106,-62Z" fill={low} opacity={0.7} />
          <ellipse cy={-62} rx={106} ry={20} fill={metal} />
          <ellipse cy={-60} rx={92} ry={14} fill={mix(C.paper, C.deep, 0.14)} />
          <path d="M-60,-58 L0,-132 M60,-58 L0,-132 M0,-48 V-132" stroke={metal} strokeWidth={5} strokeLinecap="round" />
          <rect x={-11} y={-146} width={22} height={20} rx={5} fill={mid} />
          <circle cy={-138} r={10 + 14 * Math.max(sending, hearing)} fill={hearing > sending ? C.lemon : C.aqua} opacity={0.35 * Math.max(sending, hearing)} />
          <circle cy={-138} r={7} fill={hearing > sending ? C.lemon : sending > 0.05 ? C.aqua : C.tangerine} />
        </g>
      </g>
    </g>,
  );
};

// ---------------------------------------------------------------- 11. where could it be
/** The cloud of positions Apophis could be in: many faint rocks spread along its path. f 1 = the full cloud, 0 = one point.
 *  path: [x0, x1] draws the dashed way it flies. */
const swarm = (el: El, p: number, t: number, lt: number) => {
  const f = Math.max(0.018, kf(el.f, p, 1));
  const rx = el.rx ?? 360, ry = el.ry ?? 120, n = el.n ?? 120;
  const g = ez(lt / 0.9);
  const gauss = (i: number, s: number) => (rnd(i, s) + rnd(i, s + 1) + rnd(i, s + 2) - 1.5) / 1.5;
  return S(
    <g opacity={g}>
      <defs><radialGradient id="x002fuzz"><stop offset="0" stopColor={C.flamingo} stopOpacity={0.5} /><stop offset="0.6" stopColor={C.flamingo} stopOpacity={0.2} /><stop offset="1" stopColor={C.flamingo} stopOpacity={0} /></radialGradient></defs>
      {el.path && <line x1={el.path[0]} x2={el.path[1]} y1={0} y2={0} stroke={C.paper} strokeWidth={4} strokeDasharray="4 16" strokeLinecap="round" strokeDashoffset={-t * 26} opacity={0.5} />}
      <ellipse rx={rx * (0.08 + 0.98 * f)} ry={ry * (0.2 + 0.95 * f)} fill="url(#x002fuzz)" />
      {Array.from({ length: n }, (_, i) => {
        const x = gauss(i, 11) * rx * f + Math.sin(t * 0.7 + i) * 7 * f, y = gauss(i, 21) * ry * f + Math.cos(t * 0.9 + i * 1.7) * 6 * f;
        const r = 6 + 8 * rnd(i, 31);
        return <ellipse key={i} cx={x} cy={y} rx={r} ry={r * 0.68} fill={mix(ROCK, C.paper, 0.25 * rnd(i, 33))} opacity={(0.28 + 0.4 * rnd(i, 35)) * c01(0.25 + f * 2)} transform={`rotate(${(i * 47) % 180} ${x} ${y})`} />;
      })}
    </g>,
  );
};

// ---------------------------------------------------------------- 12. the town under the blast
const HOUSES: { x: number; w: number; h: number; c: string; cols: number; rows: number; roof: 'flat' | 'gable' | 'tower' }[] = [
  { x: -470, w: 150, h: 210, c: mix(C.cobalt, C.deep, 0.45), cols: 3, rows: 4, roof: 'flat' },
  { x: -325, w: 118, h: 300, c: mix(C.grape, C.deep, 0.5), cols: 2, rows: 6, roof: 'flat' },
  { x: -180, w: 160, h: 170, c: mix(C.tangerine, C.deep, 0.55), cols: 3, rows: 3, roof: 'gable' },
  { x: -18, w: 140, h: 262, c: mix(C.cobalt, C.deep, 0.58), cols: 3, rows: 5, roof: 'flat' },
  { x: 135, w: 146, h: 190, c: mix(C.flamingo, C.deep, 0.6), cols: 3, rows: 3, roof: 'gable' },
  { x: 285, w: 126, h: 330, c: mix(C.grape, C.deep, 0.42), cols: 2, rows: 6, roof: 'tower' },
  { x: 440, w: 156, h: 220, c: mix(C.cobalt, C.deep, 0.4), cols: 3, rows: 4, roof: 'flat' },
];
/** A small Russian town in winter. fall 0..1: the fireball comes down; at 1 it bursts at (bx, by) above the roofs;
 *  shock 0..1: the pressure wave spreads; each house shakes and its windows crack as the wave reaches it. */
const town = (el: El, p: number, t: number, lt: number, sceneSec: number) => {
  const K = (v: any, fb = 0) => kf(v, p, fb);
  const [bx, by] = [el.bx ?? 60, el.by ?? -560];
  const boomAt = el.boom ?? 0.3, s0 = el.shock?.[0] ?? 0.4, s1 = el.shock?.[1] ?? 0.5; // progress
  const sec = (a: number) => (p - a) * sceneSec;
  const fall = 1 - c01(-sec(boomAt) / 1.7);
  const since = sec(boomAt);
  const q = c01((p - s0) / (s1 - s0));
  const WR = 1050 * (1 - (1 - q) ** 1.4); // radius of the pressure wave
  const start: V = [bx + 760, by - 420];
  const F = L2(start, [bx, by], fall ** 1.25);
  const glow = since > 0 ? Math.exp(-since * 1.5) : 0;
  const g = ez(lt / 0.8);
  return S(
    <g opacity={g}>
      <defs><radialGradient id="x002flash"><stop offset="0" stopColor={C.paper} stopOpacity={0.95} /><stop offset="0.25" stopColor={C.lemon} stopOpacity={0.7} /><stop offset="1" stopColor={C.tangerine} stopOpacity={0} /></radialGradient>
        <linearGradient id="x002snow" gradientUnits="userSpaceOnUse" x1={0} y1={-6} x2={0} y2={62}><stop offset="0" stopColor={mix(C.paper, C.cobalt, 0.22)} /><stop offset="0.3" stopColor={mix(mix(C.paper, C.cobalt, 0.45), C.deep, 0.35)} /><stop offset="1" stopColor={mix(mix(C.paper, C.cobalt, 0.6), C.deep, 0.72)} /></linearGradient>
        <radialGradient id="x002smoke"><stop offset="0" stopColor={mix(C.paper, C.deep, 0.22)} stopOpacity={0.62} /><stop offset="0.55" stopColor={mix(C.paper, C.deep, 0.3)} stopOpacity={0.34} /><stop offset="1" stopColor={mix(C.paper, C.deep, 0.35)} stopOpacity={0} /></radialGradient>
        <linearGradient id="x002trail" gradientUnits="userSpaceOnUse" x1={start[0]} y1={start[1]} x2={bx} y2={by}><stop offset="0" stopColor={C.paper} stopOpacity={0} /><stop offset="1" stopColor={C.paper} stopOpacity={0.55} /></linearGradient></defs>
      {/* the smoke trail it leaves, drifting apart */}
      {fall > 0 && [-1, 1].map((s) => <line key={s} x1={start[0]} y1={start[1] + s * 5} x2={F[0]} y2={F[1] + s * (6 + Math.max(0, since) * 2.2)} stroke="url(#x002trail)" strokeWidth={12 + Math.max(0, since) * 1.6} strokeLinecap="round" opacity={Math.max(0.25, 1 - Math.max(0, since) * 0.05)} />)}
      {since > 0 && Array.from({ length: 13 }, (_, i) => { const a = i * 2.4, r = (14 + 8.5 * i) * (1 - Math.exp(-since * 0.9)); return <circle key={i} cx={bx + Math.cos(a) * r * 1.25 + since * 1.2} cy={by + Math.sin(a + since * 0.03) * r * 0.62} r={(58 + 26 * rnd(i, 87)) * (1 - Math.exp(-since * 1.6)) + since * 1.5} fill="url(#x002smoke)" opacity={Math.max(0.55, 1 - since * 0.03)} />; })}
      {/* the falling rock: a burning head with flames streaming back */}
      {fall > 0 && since <= 0 && (() => {
        const an = deg(Math.atan2(start[1] - by, start[0] - bx));
        return <g transform={`translate(${F[0]},${F[1]}) rotate(${an})`} opacity={c01(fall * 5)}>
          {[0, 1, 2].map((i) => <path key={i} d={`M-26,0 Q-6,${-30 + i * 8} ${120 - i * 26 + 16 * Math.sin(t * 22 + i * 2)},${Math.sin(t * 17 + i) * 5} Q-6,${30 - i * 8} -26,0Z`} fill={[C.red, C.tangerine, C.lemon][i]} opacity={0.9} />)}
          <g transform="translate(-6,0)"><Asteroid r={21} seed={5} /></g>
        </g>;
      })()}
      {/* the burst high above the roofs */}
      {since > 0 && since < 3 && <>
        <circle cx={bx} cy={by} r={150 + 330 * (1 - Math.exp(-since * 4))} fill="url(#x002flash)" opacity={glow} />
        {Array.from({ length: 16 }, (_, i) => { const a = (i / 16) * Math.PI * 2 + rnd(i, 81), r = (120 + 130 * rnd(i, 83)) * (1 - Math.exp(-since * 2.6)); return <circle key={i} cx={bx + Math.cos(a) * r} cy={by + Math.sin(a) * r + since * since * 22} r={(9 - 4 * rnd(i, 85)) * c01(1.6 - since * 0.7)} fill={i % 3 ? C.tangerine : ROCK} opacity={c01(2 - since * 0.8)} />; })}
      </>}
      {/* the pressure wave rolling down over the town */}
      {q > 0 && q < 1 && [0, 34, 68].map((o, i) => WR > o && <circle key={i} cx={bx} cy={by} r={WR - o} fill="none" stroke={C.paper} strokeWidth={14 - i * 4} opacity={(0.6 - i * 0.17) * (1 - q ** 3)} />)}
      <path d="M-800,12 Q-300,-8 60,2 T1000,-6 T1300,6 L1300,170 L-800,170Z" fill="url(#x002snow)" />
      {([[-600, 0.8], [-560, 0.6], [575, 0.75], [622, 0.95], [-92, 0.5], [368, 0.5]] as V[]).map(([x, k], i) => <Tree key={i} x={x} y={8} k={k} t={t} dark={0.5} snow />)}
      {HOUSES.map((H, hi) => {
        const dist = Math.hypot(H.x - bx, -H.h / 2 - by);
        const hitS = WR >= dist ? (() => { const u = 1 - (1 - Math.min(1, dist / 1050)) ** (1 / 1.4); return sec(s0 + (s1 - s0) * u); })() : -1; // seconds since the wave reached this house
        const sh = hitS > 0 ? Math.exp(-hitS * 2.4) : 0;
        const roofC = mix(H.c, C.deep, 0.35);
        const cw = H.w / (H.cols + 0.6), rh = Math.min(48, (H.h - 34) / H.rows);
        return (
          <g key={hi} transform={`translate(${H.x + Math.sin(t * 46 + hi) * 6 * sh},4) rotate(${Math.sin(t * 38 + hi * 2) * 0.9 * sh})`}>
            <rect x={-H.w / 2} y={-H.h} width={H.w} height={H.h} fill={H.c} />
            <rect x={-H.w / 2} y={-H.h} width={H.w * 0.24} height={H.h} fill={C.deep} opacity={0.2} />
            {H.roof === 'gable' ? <><path d={`M${-H.w / 2 - 12},${-H.h} L0,${-H.h - 62} L${H.w / 2 + 12},${-H.h}Z`} fill={roofC} /><path d={`M${-H.w / 2 - 14},${-H.h + 2} L0,${-H.h - 68} L${H.w / 2 + 14},${-H.h + 2} L${H.w / 2 - 12},${-H.h - 2} L0,${-H.h - 46} L${-H.w / 2 + 12},${-H.h - 2}Z`} fill={C.paper} /></>
              : <><rect x={-H.w / 2 - 7} y={-H.h - 12} width={H.w + 14} height={16} rx={4} fill={roofC} /><path d={`M${-H.w / 2 - 9},${-H.h - 8} Q${-H.w / 4},${-H.h - 24} 0,${-H.h - 17} T${H.w / 2 + 9},${-H.h - 8}Z`} fill={C.paper} /></>}
            {H.roof === 'tower' && <><rect x={-3} y={-H.h - 74} width={6} height={60} fill={mix(C.paper, C.deep, 0.4)} /><circle cy={-H.h - 76} r={6} fill={C.red} opacity={0.5 + 0.5 * Math.sin(t * 3)} /></>}
            {H.roof === 'flat' && <><rect x={H.w * 0.16} y={-H.h - 40} width={18} height={30} fill={roofC} />{[0, 1, 2].map((i) => { const u = (t * 0.3 + i / 3) % 1; return <circle key={i} cx={H.w * 0.16 + 9 + u * 26} cy={-H.h - 46 - u * 52} r={6 + 11 * u} fill={C.paper} opacity={0.22 * (1 - u)} />; })}</>}
            {Array.from({ length: H.rows * H.cols }, (_, i) => {
              const cx = (i % H.cols - (H.cols - 1) / 2) * cw, cy = -H.h + 34 + Math.floor(i / H.cols) * rh;
              const id = hi * 40 + i;
              const lit = rnd(id, 91) < 0.72;
              const broken = rnd(id, 93) < 0.72;
              const cs = hitS - rnd(id, 95) * 0.35; // each pane goes a moment after the next
              const ck = broken ? ez(cs / 0.12) : 0;
              const [ww, wh] = [cw * 0.62, rh * 0.62];
              return (
                <g key={i} transform={`translate(${cx},${cy})`}>
                  <rect x={-ww / 2 - 3} y={-wh / 2 - 3} width={ww + 6} height={wh + 6} rx={3} fill={roofC} />
                  <rect x={-ww / 2} y={-wh / 2} width={ww} height={wh} fill={lit ? C.lemon : mix(C.cobalt, C.deep, 0.35)} />
                  {ck > 0 && <g opacity={ck}>
                    {(() => {
                      // a jagged hole with cracks running out to the frame, different in every pane
                      const n = 7, o = rnd(id, 101) * 6.3, ox = (rnd(id, 103) - 0.5) * ww * 0.3, oy = (rnd(id, 105) - 0.5) * wh * 0.3;
                      const pt = (k: number, r: number): V => { const a = o + (k / n) * Math.PI * 2; return [Math.max(-ww / 2, Math.min(ww / 2, ox + Math.cos(a) * ww * r)), Math.max(-wh / 2, Math.min(wh / 2, oy + Math.sin(a) * wh * r))]; };
                      const R = Array.from({ length: n }, (_, k) => pt(k, (k % 2 ? 0.14 : 0.3) + 0.08 * rnd(id * 9 + k, 107)));
                      return <><path d={poly(R)} fill={C.deep} /><path d={R.map((q0, k) => (k % 2 ? '' : `M${q0[0]},${q0[1]} L${pt(k + 0.25 * (rnd(id * 9 + k, 109) - 0.5), 0.9)}`)).join(' ')} stroke={C.deep} strokeWidth={2.4} fill="none" /></>;
                    })()}
                  </g>}
                  {broken && cs > 0 && cs < 1.1 && [0, 1, 2].map((s) => {
                    const vx = (rnd(id * 3 + s, 97) - 0.5) * 90, y = cs * 20 + cs * cs * 330;
                    return cy + y < 6 && <path key={s} d="M-5,-6 L6,-2 L-1,7Z" fill={mix(C.aqua, C.paper, 0.6)} transform={`translate(${vx * cs},${y}) rotate(${cs * 500 * (s - 1)})`} opacity={1 - cs * 0.6} />;
                  })}
                </g>
              );
            })}
          </g>
        );
      })}
    </g>,
  );
};

// ---------------------------------------------------------------- 14. the swing past Earth
/** Gravity swing-by round a planet at (0,0): a true hyperbola (e = 1.4, closest point rp straight below), so the craft is
 *  fastest where it is closest. f 0..1 = time along it. ghost 0..1: the straight way it would have gone without Earth. */
const SWING_E = 1.4;
export const swingAt = (u: number, rp: number, wide = 103): { x: number; y: number; a: number } => {
  const nuMax = rad(wide);
  const H = (nu: number) => 2 * Math.atanh(Math.sqrt((SWING_E - 1) / (SWING_E + 1)) * Math.tan(nu / 2));
  const M = (h: number) => SWING_E * Math.sinh(h) - h;
  const m = (2 * u - 1) * M(H(nuMax));
  let h = Math.asinh(m / SWING_E) || 0;
  for (let i = 0; i < 12; i++) h -= (M(h) - m) / (SWING_E * Math.cosh(h) - 1);
  const nu = 2 * Math.atan(Math.sqrt((SWING_E + 1) / (SWING_E - 1)) * Math.tanh(h / 2));
  const r = (rp * (1 + SWING_E)) / (1 + SWING_E * Math.cos(nu));
  return { x: r * Math.sin(nu), y: r * Math.cos(nu), a: 0 };
};
const swing = (el: El, p: number, t: number) => {
  const rp = el.rp ?? 200;
  const f = c01(kf(el.f, p, 0)), gh = ez(c01(kf(el.ghost, p, 0)));
  const at: Fn = (u) => { const q = swingAt(u, rp); return [q.x, q.y]; };
  const [x, y] = at(f);
  const [x1, y1] = at(Math.min(1, f + 0.004)), [x0, y0] = at(Math.max(0, f - 0.004));
  const a = deg(Math.atan2(y1 - y0, x1 - x0));
  const d = Math.hypot(x, y);
  const near = c01((2.3 * rp - d) / (1.3 * rp)); // 1 at the closest point
  const [sx, sy] = at(0), [s2x, s2y] = at(0.12);
  const dir = Math.atan2(s2y - sy, s2x - sx);
  const seen = ez((f - 0.02) / 0.06);
  return S(
    <g>
      {gh > 0 && <line x1={sx} y1={sy} x2={sx + Math.cos(dir) * 1010 * gh} y2={sy + Math.sin(dir) * 1010 * gh} stroke={C.paper} strokeWidth={4} strokeDasharray="3 15" strokeLinecap="round" opacity={0.5} />}
      {/* Earth's pull: rings closing in while the craft is near, and a line of pull to it */}
      {near > 0 && [0, 1, 2].map((i) => { const u = 1 - ((t * 0.7 + i / 3) % 1); return <circle key={i} r={rp * (0.72 + 0.62 * u)} fill="none" stroke={C.aqua} strokeWidth={4} opacity={0.5 * near * Math.sin(Math.PI * u)} />; })}
      {near > 0 && <line x1={x * 0.93} y1={y * 0.93} x2={(x / d) * rp * 0.66} y2={(y / d) * rp * 0.66} stroke={C.aqua} strokeWidth={6} strokeDasharray="10 10" strokeDashoffset={-t * 60} strokeLinecap="round" opacity={near} />}
      {f > 0 && <GraphLine f={at} k={f} color={C.lemon} width={7} opacity={0.95 * seen} tip={false} />}
      <g transform={`translate(${x},${y}) rotate(${a})`}>
        {/* speed streaks: longest at the closest point */}
        {f > 0.02 && [-16, 0, 16].map((o, i) => <line key={i} x1={-58} x2={-70 - (26 + 90 * near) * (0.8 + 0.2 * Math.sin(t * 20 + i * 2))} y1={o} y2={o} stroke={C.paper} strokeWidth={5} strokeLinecap="round" opacity={0.25 + 0.55 * near} />)}
        <g transform={`scale(${el.s ?? 0.62})`}>
          <rect x={-22} y={-118} width={44} height={74} rx={4} fill={C.cobalt} /><rect x={-22} y={44} width={44} height={74} rx={4} fill={C.cobalt} />
          {[-98, -74, 68, 92].map((v) => <line key={v} x1={-22} x2={22} y1={v} y2={v} stroke={C.navy} strokeWidth={3} />)}
          <rect x={-46} y={-44} width={92} height={88} rx={9} fill={C.lemon} /><rect x={-46} y={8} width={92} height={36} rx={9} fill={mix(C.lemon, C.deep, 0.25)} />
          <path d="M46,-22 Q74,0 46,22Z" fill={C.paper} /><line x1={58} x2={80} y1={0} y2={0} stroke={C.paper} strokeWidth={5} strokeLinecap="round" />
          <path d="M-30,-44 L-54,-78 L-40,-84" stroke={C.paper} strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round" />
        </g>
      </g>
    </g>,
  );
};

// ---------------------------------------------------------------- 16. DART
/** An asteroid with a small moon. The orbit goes round it: far half behind, near half in front. At hitAt a craft hits
 *  the moon; dust flies off and the orbit settles a little closer in. */
const moonlet = (el: El, p: number, t: number, _lt: number, sceneSec: number) => {
  const s = (el.s ?? 100) / 100;
  const FL = 0.36, W0 = 0.9, R0 = 236, R1 = 206;
  const hitAt = el.hitAt ?? 0.5;
  const since = (p - hitAt) * sceneSec;
  const shrink = ez(since / 2.4);
  const R = R0 + (R1 - R0) * shrink;
  // the angle is set so that the moon is on the near side, a little to the right, when the craft arrives
  const A0 = rad(38);
  const a = A0 + since * W0 * (1 + 0.1 * shrink);
  const at = (q: number, r: number): V => [Math.cos(q) * r, Math.sin(q) * r * FL];
  const [mx, my] = at(a, R), near = 1 + 0.14 * Math.sin(a);
  const H = at(A0, R0);
  const u = c01(1 + since / 1.5);
  const from: V = [H[0] + 560, H[1] - 330];
  const c = L2(from, H, u);
  const an = deg(Math.atan2(H[1] - from[1], H[0] - from[0]));
  const Ring = ({ half }: { half: Half }) => <>
    <OrbitRing rx={R0} ry={R0 * FL} half={half} stroke={C.paper} width={half === 'front' ? 4 : 3} dash="8 10" opacity={(half === 'front' ? 0.75 : 0.4) * (1 - 0.65 * shrink)} />
    {shrink > 0 && <OrbitRing rx={R1} ry={R1 * FL} half={half} stroke={C.aqua} width={half === 'front' ? 5 : 4} opacity={(half === 'front' ? 1 : 0.55) * shrink} />}
  </>;
  const moon = <g transform={`translate(${mx},${my}) scale(${near})`}><g transform={`rotate(${deg(a) * 0.6})`}><Asteroid r={35} ratio={0.88} seed={4} turn={deg(a) * 0.6} /></g></g>;
  return S(
    <g transform={`scale(${s})`}>
      <Ring half="back" />
      {onHalf(a, 'back') && moon}
      <g transform={`rotate(${t * 3})`}><Asteroid r={122} ratio={0.84} seed={8} turn={t * 3} /></g>
      <Ring half="front" />
      {!onHalf(a, 'back') && moon}
      {since < 0 && u > 0 && <g opacity={c01(u * 6)}>
        <line x1={from[0]} y1={from[1]} x2={c[0]} y2={c[1]} stroke={C.lemon} strokeWidth={3} strokeDasharray="3 11" strokeLinecap="round" opacity={0.6} />
        <g transform={`translate(${c[0]},${c[1]}) rotate(${an})`}>
          <path d={`M-20,-7 L${-46 - 8 * Math.sin(t * 25)},0 L-20,7Z`} fill={C.aqua} />
          <rect x={-18} y={-14} width={32} height={28} rx={4} fill={C.paper} /><rect x={-18} y={3} width={32} height={11} rx={4} fill={mix(C.paper, C.deep, 0.3)} />
          <rect x={-9} y={-52} width={15} height={36} fill={C.cobalt} /><rect x={-9} y={16} width={15} height={36} fill={C.cobalt} /><circle cx={17} r={6} fill={C.lemon} />
        </g>
      </g>}
      {since >= 0 && since < 3.2 && (() => {
        const e = 1 - Math.exp(-since * 1.8), o = c01(1.25 - since * 0.42);
        const back = rad(an + 180);
        return <g transform={`translate(${mx},${my})`}>
          <circle r={24 + 120 * (1 - Math.exp(-since * 5))} fill={C.lemon} opacity={0.85 * Math.exp(-since * 3.4)} />
          <circle r={20 + 150 * e} fill="none" stroke={C.paper} strokeWidth={5} opacity={0.6 * Math.exp(-since * 2)} />
          {Array.from({ length: 34 }, (_, i) => {
            const d = back + (rnd(i, 111) - 0.5) * 2.1, r = (50 + 170 * rnd(i, 113)) * e;
            return <circle key={i} cx={Math.cos(d) * r} cy={Math.sin(d) * r} r={2 + 5 * rnd(i, 115)} fill={i % 3 ? mix(ROCK, C.paper, 0.4) : C.lemon} opacity={o} />;
          })}
        </g>;
      })()}
    </g>,
  );
};

/** The asteroid that ended the dinosaurs: huge, cratered, slowly turning, with grit drifting round it. r keyframed. */
const giant = (el: El, p: number, t: number) => {
  const r = kf(el.r, p, 300);
  const turn = t * 2.2;
  return S(
    <g>
      {Array.from({ length: 12 }, (_, i) => { const a = i * 0.83 + t * 0.05 * (1 + rnd(i, 121)), d = r * (1.1 + 0.28 * rnd(i, 123)); return <circle key={i} cx={Math.cos(a) * d} cy={Math.sin(a) * d * 0.86} r={r * (0.008 + 0.016 * rnd(i, 125))} fill={ROCK} opacity={0.8} />; })}
      <g transform={`rotate(${turn})`}><Asteroid r={r} ratio={0.86} seed={12} turn={turn} tint={mix(ROCK, C.tangerine, 0.16)} detail={2} /></g>
    </g>,
  );
};

const DRAW: Record<string, (el: El, p: number, t: number, lt: number, sceneSec: number) => React.ReactNode> = {
  x002_serpent: serpent, x002_updown: updown, x002_tower: eiffel, x002_ground: ground, x002_dome: observatory, x002_map: worldMap,
  x002_golf: golf, x002_drift: drift, x002_odds: odds, x002_dish: dish, x002_swarm: swarm, x002_town: town, x002_swing: swing,
  x002_moonlet: moonlet, x002_giant: giant,
};
for (const [type, draw] of Object.entries(DRAW)) registerElement(type, draw);
