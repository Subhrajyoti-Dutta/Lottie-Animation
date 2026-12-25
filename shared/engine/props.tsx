// Animated props shared by every video: each one acts out an idea (a squeeze, an escape
// attempt, a collision, a photo developing) instead of an icon that just sits there.
// All flat shapes in the channel palette. A prop is drawn around (0,0); the scene engine
// places, fades and moves it. Most props take a keyframed progress value (k, f, depth...)
// so the scene data decides exactly when the action lands on the narrator's words.
import React from 'react';
import { Img, staticFile } from 'remotion';
import { C, col } from '../brand/palette';
import type { El } from './Engine';
import { kf, step } from './kf';

export const S = (children: React.ReactNode) => (
  <svg style={{ position: 'absolute', overflow: 'visible', left: 0, top: 0 }} width={1} height={1}>{children}</svg>
);
export const c01 = (x: number) => Math.max(0, Math.min(1, x));
export const ez = (x: number) => { const v = c01(x); return v * v * (3 - 2 * v); };
export const rnd = (i: number, k = 1) => {
  const v = Math.sin(i * 127.1 + k * 311.7) * 43758.5453;
  return v - Math.floor(v);
};
export const mix = (a: string, b: string, m: number) => {
  const h = (s: string) => [1, 3, 5].map((i) => parseInt(s.slice(i, i + 2), 16));
  const [x, y] = [h(a), h(b)];
  return '#' + x.map((v, i) => Math.round(v + (y[i] - v) * c01(m)).toString(16).padStart(2, '0')).join('');
};
const LIMB = '#2A3566'; // dark noodle arm that still reads on the navy world
export const label = (s: string, y: number, size = 40, color: string = C.paper, o = 1) => (
  <text x={0} y={y} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={size} fill={color} opacity={o}>{s}</text>
);
export const star = (r: number) => Array.from({ length: 10 }, (_, i) => {
  const a = (i / 10) * Math.PI * 2 - Math.PI / 2;
  const rr = i % 2 ? r * 0.45 : r;
  return `${(Math.cos(a) * rr).toFixed(1)},${(Math.sin(a) * rr).toFixed(1)}`;
}).join(' ');

/** A length in metres as short words: 2 significant digits, in km, m or cm. */
const metres = (v: number, digits = 2) => {
  const sig = (x: number) => { const e = Math.pow(10, Math.floor(Math.log10(x)) - (digits - 1)); return Math.round(x / e) * e; };
  const fmt = (x: number) => (x >= 10 ? Math.round(sig(x)).toLocaleString('en-GB') : sig(x).toFixed(1).replace(/\.0$/, ''));
  if (v >= 1000) return fmt(v / 1000) + ' km';
  if (v >= 1) return fmt(v) + ' m';
  return fmt(v * 100) + ' cm';
};

/** Smooth path through points (Catmull-Rom), sampled densely. */
const smoothPath = (pts: [number, number][], n = 80): [number, number][] => {
  if (pts.length < 2) return pts;
  const P = [pts[0], ...pts, pts[pts.length - 1]];
  const out: [number, number][] = [];
  const segs = pts.length - 1;
  for (let i = 0; i <= n; i++) {
    const u = (i / n) * segs;
    const s = Math.min(segs - 1, Math.floor(u));
    const t = u - s;
    const [p0, p1, p2, p3] = [P[s], P[s + 1], P[s + 2], P[s + 3]];
    const c = (a: number, b: number, cc: number, d: number) =>
      0.5 * (2 * b + (-a + cc) * t + (2 * a - 5 * b + 4 * cc - d) * t * t + (-a + 3 * b - 3 * cc + d) * t * t * t);
    out.push([c(p0[0], p1[0], p2[0], p3[0]), c(p0[1], p1[1], p2[1], p3[1])]);
  }
  return out;
};

// ---------------------------------------------------------------- components (need ids)

export const Globe: React.FC<{ r: number; t: number; dark: number; spin?: number }> = ({ r, t, dark, spin = 1 }) => {
  const id = React.useId().replace(/:/g, '');
  const shift = (t * 0.04 * spin) % 1;
  const land = [
    'M-30,-22 Q-12,-36 6,-22 Q2,-2 -22,4 Q-36,-8 -30,-22Z',
    'M10,8 Q30,2 36,20 Q22,36 6,26 Q2,14 10,8Z',
    'M-8,-44 Q6,-48 14,-40 Q4,-34 -8,-44Z',
    'M-40,16 Q-28,12 -24,24 Q-34,32 -40,16Z',
  ];
  return S(
    <g>
      <defs><clipPath id={id}><circle r={r} /></clipPath></defs>
      <circle r={r} fill={C.cobalt} />
      <g clipPath={`url(#${id})`}>
        {[-1, 0, 1].map((k) => (
          <g key={k} transform={`translate(${(k + shift) * r * 2.6}, 0) scale(${r / 48})`}>
            {land.map((d, i) => <path key={i} d={d} fill={C.aqua} />)}
            <ellipse cx={-16} cy={-6} rx={16} ry={4} fill={C.paper} opacity={0.55} />
            <ellipse cx={22} cy={-20} rx={12} ry={3.5} fill={C.paper} opacity={0.55} />
          </g>
        ))}
        {/* shade away from the top-right light */}
        <circle cx={-r * 0.45} cy={r * 0.35} r={r * 1.1} fill={C.deep} opacity={0.18} />
      </g>
      <circle r={r} fill={C.deep} opacity={dark} />
      <circle r={r} fill="none" stroke={C.paper} strokeWidth={Math.max(2, r * 0.05)} opacity={dark * 0.9} />
    </g>,
  );
};

/**
 * A framed photo that develops from a blur. With `img` (a file under public/) it shows a real
 * picture, cropped to the frame; without it, a drawn ring of light. `credit` is printed under the frame.
 * s = frame width; ar = width / height of the frame (1 = square, 16/9 = a screen).
 */
const Photo: React.FC<{ s: number; k: number; kind: string; t: number; lt: number; img?: string; zoom?: number; ar?: number; credit?: string; stand?: boolean }> = ({ s, k, kind, t, img, zoom = 1, ar = 1, credit, stand }) => {
  const id = React.useId().replace(/:/g, '');
  const blur = (1 - ez(k)) * s * 0.09 + (img ? 0 : s * 0.012);
  const R = s * 0.2;
  const w = s * 0.1;
  const H = s / ar;
  const pad = s * 0.06;
  const iw = s - pad * 2;
  const ih = H - pad * 2;
  const scan = k > 0.02 && k < 0.98 ? -ih / 2 + k * ih : null;
  return (
    <>
      {S(
        <g>
          <defs>
            <filter id={id} x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation={blur} /></filter>
            <clipPath id={id + 'c'}><rect x={-iw / 2} y={-ih / 2} width={iw} height={ih} rx={10} /></clipPath>
          </defs>
          {stand && <><rect x={-s * 0.05} y={H / 2 - 4} width={s * 0.1} height={s * 0.09} fill={C.paper} opacity={0.85} /><rect x={-s * 0.17} y={H / 2 + s * 0.08} width={s * 0.34} height={s * 0.03} rx={s * 0.015} fill={C.paper} /></>}
          <rect x={-s / 2} y={-H / 2} width={s} height={H} rx={22} fill={C.paper} />
          <rect x={-iw / 2} y={-ih / 2} width={iw} height={ih} rx={10} fill="#05060D" />
          {!img && (
            <g clipPath={`url(#${id}c)`}>
              <g filter={`url(#${id})`} opacity={0.25 + 0.75 * ez(k * 1.4)}>
                <circle r={R} fill="none" stroke={C.tangerine} strokeWidth={w} />
                {kind === 'sgra'
                  ? [200, 320, 80].map((a, i) => (
                    <circle key={i} cx={Math.cos((a * Math.PI) / 180) * R} cy={Math.sin((a * Math.PI) / 180) * R} r={w * 0.62} fill={C.lemon} />
                  ))
                  : <path d={`M${-R * 0.94},${R * 0.34} A${R},${R} 0 0 0 ${R * 0.94},${R * 0.34}`} fill="none" stroke={C.lemon} strokeWidth={w * 0.9} strokeLinecap="round" />}
                <circle r={R - w * 0.75} fill="#05060D" />
              </g>
            </g>
          )}
        </g>,
      )}
      {img && (
        <div style={{ position: 'absolute', left: -iw / 2, top: -ih / 2, width: iw, height: ih, borderRadius: 10, overflow: 'hidden', background: '#05060D' }}>
          <Img src={staticFile(img)} style={{
            position: 'absolute', left: 0, top: 0, width: '100%', height: '100%', objectFit: 'cover',
            transform: `scale(${zoom * (1.06 - 0.06 * ez(k))})`, filter: blur > 0.3 ? `blur(${blur.toFixed(1)}px)` : undefined, opacity: 0.2 + 0.8 * ez(k * 1.4),
          }} />
        </div>
      )}
      {S(
        <g>
          {scan !== null && <rect x={-iw / 2} y={scan} width={iw} height={5} fill={C.aqua} opacity={0.7} />}
          {/* a little shine so a finished photo still feels alive */}
          <rect x={-iw / 2} y={-ih / 2} width={iw} height={ih} rx={10} fill={C.paper} opacity={k >= 0.98 ? 0.03 + 0.03 * Math.sin(t * 1.5) : 0} />
          {credit && <text x={0} y={H / 2 + 34} textAnchor="middle" fontFamily="Inter" fontWeight={500} fontSize={Math.min(30, Math.max(24, s * 0.06))} fill={C.paper} opacity={0.85 * ez(k * 3)}>{credit}</text>}
        </g>,
      )}
    </>
  );
};

// ---------------------------------------------------------------- the props

export function drawProp(el: El, p: number, t: number, lt: number, sceneSec: number): React.ReactNode | undefined {
  const K = (v: any, fb = 0) => kf(v, p, fb);
  switch (el.t) {
    /** Red cross drawn stroke by stroke. s = size. */
    case 'strike': {
      const s = el.s ?? 200;
      const a = ez(lt / 0.24);
      const b = ez((lt - 0.2) / 0.24);
      const pop = 1 + 0.12 * Math.sin(Math.PI * c01(lt / 0.6));
      const h = s / 2;
      return S(
        <g transform={`scale(${pop})`} stroke={C.red} strokeWidth={Math.max(8, s * 0.07)} strokeLinecap="round">
          {a > 0 && <line x1={-h} y1={-h} x2={-h + s * a} y2={-h + s * a} />}
          {b > 0 && <line x1={h} y1={-h} x2={h - s * b} y2={-h + s * b} />}
        </g>,
      );
    }

    /** Two big gloved hands pressing in from both sides. gap = space between the palms. */
    case 'hands': {
      const gap = K(el.gap, 600);
      const strain = K(el.strain, 0);
      const s = el.s ?? 1;
      const cuff = col(el.color ?? 'cobalt');
      const hand = (side: -1 | 1) => {
        const j = Math.sin(t * 38 + side) * 2.5 * strain;
        return (
          <g key={side} transform={`translate(${side * (gap / 2) + j}, ${Math.sin(t * 31 + side * 2) * 2 * strain}) scale(${side * s}, ${s})`}>
            <rect x={150} y={-17} width={2400} height={34} rx={17} fill={LIMB} />
            <rect x={112} y={-62} width={44} height={124} rx={18} fill={cuff} />
            <rect x={0} y={-82} width={124} height={164} rx={46} fill={C.paper} />
            <ellipse cx={74} cy={-88} rx={30} ry={24} fill={C.paper} />
            {/* finger lines */}
            {[-34, 0, 34].map((y) => <line key={y} x1={6} y1={y} x2={44} y2={y} stroke="#D9D3C4" strokeWidth={5} strokeLinecap="round" />)}
            {/* effort marks when pressing hard */}
            {strain > 0.3 && [-1, 1].map((d) => (
              <line key={d} x1={150} y1={d * 96} x2={186} y2={d * 116} stroke={C.lemon} strokeWidth={6} strokeLinecap="round" opacity={(strain - 0.3) * 1.4 * (0.6 + 0.4 * Math.sin(t * 12))} />
            ))}
          </g>
        );
      };
      return S(<>{hand(-1)}{hand(1)}</>);
    }

    /** A crowd of stars, planets, moons and rocks packed into radius R; becomes one dark ball when tiny. */
    case 'stuff': {
      const R = K(el.R, 260);
      const R0 = el.R0 ?? 260;
      const n = el.n ?? 30;
      const sc = 0.45 + 0.55 * c01(R / R0);
      const fade = c01((R - 30) / 40);
      const ball = 1 - fade;
      const br = Math.max(R * 0.9, el.ball ?? 26);
      return S(
        <g>
          {Array.from({ length: n }, (_, i) => {
            const a = rnd(i, 1) * Math.PI * 2 + Math.sin(t * 0.6 + i) * 0.15;
            const d = Math.sqrt(rnd(i, 2)) * R;
            const x = Math.cos(a) * d + Math.sin(t * 2.1 + i * 1.3) * 5 * sc;
            const y = Math.sin(a) * d + Math.cos(t * 1.7 + i * 2.1) * 5 * sc;
            const size = (14 + rnd(i, 3) * 16) * sc;
            const kind = i % 5;
            const rot = t * (20 + rnd(i, 4) * 40) * (i % 2 ? 1 : -1);
            return (
              <g key={i} transform={`translate(${x},${y}) rotate(${rot})`} opacity={fade}>
                {kind === 0 && <polygon points={star(size)} fill={C.lemon} />}
                {kind === 1 && <><circle r={size * 0.8} fill={C.cobalt} /><ellipse rx={size * 1.3} ry={size * 0.3} fill="none" stroke={C.aqua} strokeWidth={3} /></>}
                {kind === 2 && <path d={`M${-size},${-size * 0.2} L${-size * 0.4},${-size * 0.9} L${size * 0.6},${-size * 0.8} L${size},0 L${size * 0.5},${size * 0.8} L${-size * 0.6},${size * 0.7}Z`} fill="#8A8FA8" />}
                {kind === 3 && <circle r={size * 0.7} fill={C.tangerine} />}
                {kind === 4 && <circle r={size * 0.6} fill="#C9CCDA" />}
              </g>
            );
          })}
          <circle r={br} fill={C.deep} opacity={ball} />
          <circle r={br * (1.02 + 0.03 * Math.sin(t * 3))} fill="none" stroke={C.paper} strokeWidth={4} opacity={ball * 0.9} />
        </g>,
      );
    }

    /** The Sun as a costume: disc, rays and corona. r and dark (0 = shining, 1 = collapsed dark ball). */
    case 'sun': {
      const r = K(el.r, 260);
      const dark = K(el.dark, 0);
      const fill = mix(C.lemon, C.deep, dark);
      return S(
        <g>
          <circle r={r * (1.16 + 0.03 * Math.sin(t * 2))} fill={C.lemon} opacity={0.18 * (1 - dark)} />
          <g transform={`rotate(${t * 9})`} opacity={1 - dark}>
            {Array.from({ length: 12 }, (_, i) => (
              <path key={i} d={`M${-r * 0.1},${-r * 1.05} L0,${-r * (1.22 + 0.05 * Math.sin(t * 3 + i))} L${r * 0.1},${-r * 1.05}Z`} fill={C.tangerine} transform={`rotate(${i * 30})`} />
            ))}
          </g>
          <circle r={r} fill={fill} />
          <circle cx={-r * 0.3} cy={r * 0.25} r={r * 0.72} fill={C.tangerine} opacity={0.16 * (1 - dark)} />
          <circle r={r} fill="none" stroke={C.paper} strokeWidth={Math.max(3, r * 0.04)} opacity={dark * 0.9} />
        </g>,
      );
    }

    /** Earth with drifting continents and clouds. r and dark. */
    case 'globe':
      return <Globe r={K(el.r, 200)} t={t} dark={K(el.dark, 0)} spin={el.spin} />;

    /** A measuring line with end ticks and a label above. w = width in px. */
    case 'ruler': {
      const w = Math.max(6, K(el.w, 400));
      const c = col(el.color ?? 'paper');
      // label: fixed words; num: a keyframed length (natural log of metres) shown while label is ''
      const txt = step<string>(el.label, p, '') || (el.num ? metres(Math.exp(kf(el.num, p)), el.sig ?? 2) : '');
      const grow = ez(lt / 0.6);
      return S(
        <g opacity={grow}>
          <line x1={(-w / 2) * grow} y1={0} x2={(w / 2) * grow} y2={0} stroke={c} strokeWidth={5} strokeLinecap="round" />
          {[-1, 1].map((d) => <line key={d} x1={(d * w / 2) * grow} y1={-16} x2={(d * w / 2) * grow} y2={16} stroke={c} strokeWidth={5} strokeLinecap="round" />)}
          {txt && label(txt, el.below ? 66 : -34, el.size ?? 46, c)}
        </g>,
      );
    }

    /** Space drawn as a stretchy sheet that sinks into a funnel. depth 0 = flat, 1 = deep well. */
    case 'well': {
      const R = el.R ?? 600;
      const D = el.D ?? 230;
      const depth = K(el.depth, 0);
      const o = K(el.o, 1) * ez(lt / 0.8);
      const rings = 8;
      const ring = (i: number) => {
        const u = i / (rings - 1);
        const rx = R * (1 - u * 0.9);
        return { rx, ry: rx * 0.26 * (1 - 0.3 * depth * u), y: D * depth * Math.pow(u, 1.8) };
      };
      const mer = 14;
      return S(
        <g opacity={o} fill="none" strokeLinecap="round">
          {Array.from({ length: mer }, (_, m) => {
            const a = (m / mer) * Math.PI * 2 + t * 0.05;
            const pts = Array.from({ length: rings }, (_, i) => { const q = ring(i); return `${(Math.cos(a) * q.rx).toFixed(1)},${(q.y + Math.sin(a) * q.ry).toFixed(1)}`; });
            return <polyline key={m} points={pts.join(' ')} stroke={C.aqua} strokeWidth={3} opacity={Math.sin(a) < 0 ? 0.22 : 0.5} />;
          })}
          {Array.from({ length: rings }, (_, i) => {
            const q = ring(i);
            return <ellipse key={i} cy={q.y} rx={q.rx} ry={q.ry} stroke={C.aqua} strokeWidth={i === 0 ? 5 : 3} opacity={0.3 + 0.4 * (1 - i / rings)} />;
          })}
        </g>,
      );
    }

    /**
     * Something that tries to fly along a path: a rocket, a radio wave or a flash of light.
     * pts = path points around (0,0); f = keyframed progress 0..1; a fading trail follows it.
     */
    case 'flyer': {
      const path = smoothPath(el.pts as [number, number][]);
      const f = c01(K(el.f, 0));
      if (f <= 0.001 && !el.rest) return null;
      const n = path.length - 1;
      const u = f * n;
      const i = Math.min(n - 1, Math.floor(u));
      const fr = u - i;
      const x = path[i][0] + (path[i + 1][0] - path[i][0]) * fr;
      const y = path[i][1] + (path[i + 1][1] - path[i][1]) * fr;
      // face 'out': always point away from where the path ends (a rocket that keeps thrusting outward while it slides back)
      const ang = el.face === 'out'
        ? (Math.atan2(y - path[n][1], x - path[n][0]) * 180) / Math.PI
        : (Math.atan2(path[i + 1][1] - path[i][1], path[i + 1][0] - path[i][0]) * 180) / Math.PI;
      const c = col(el.color ?? 'paper');
      const s = (el.s ?? 100) / 100;
      const tail = Math.max(0, i - Math.round(n * 0.28));
      const gone = el.fadeEnd ? 1 - ez((f - 0.9) / 0.1) : 1;
      return S(
        <g opacity={gone}>
          {Array.from({ length: i - tail + 1 }, (_, k) => {
            const a = path[tail + k];
            const b = k === i - tail ? [x, y] : path[tail + k + 1];
            return <line key={k} x1={a[0]} y1={a[1]} x2={b[0]} y2={b[1]} stroke={c} strokeWidth={el.kind === 'photon' ? 7 : 6} strokeLinecap="round"
              strokeDasharray={el.kind === 'wave' ? '4 12' : undefined} opacity={0.08 + 0.6 * (k / Math.max(1, i - tail))} />;
          })}
          <g transform={`translate(${x},${y}) rotate(${ang + 90}) scale(${s})`}>
            {el.kind === 'rocket' && <>
              <path d={`M-9,32 L0,${52 + Math.sin(t * 26) * 9} L9,32Z`} fill={C.tangerine} />
              <path d={`M-5,32 L0,${42 + Math.sin(t * 31) * 5} L5,32Z`} fill={C.lemon} />
              <path d="M0,-50 C22,-30 22,10 14,30 L-14,30 C-22,10 -22,-30 0,-50Z" fill={C.paper} />
              <circle cy={-10} r={9} fill={C.cobalt} />
              <path d="M-14,10 L-28,36 L-12,30Z M14,10 L28,36 L12,30Z" fill={C.flamingo} />
            </>}
            {el.kind === 'wave' && [0, 1, 2].map((q) => (
              <path key={q} d={`M${-16 - q * 12},${q * 13} A${16 + q * 12},${16 + q * 12} 0 0 1 ${16 + q * 12},${q * 13}`} fill="none" stroke={C.aqua}
                strokeWidth={7} strokeLinecap="round" opacity={1 - q * 0.25} transform={`translate(0,${-26 + Math.sin(t * 8 + q) * 2})`} />
            ))}
            {el.kind === 'photon' && <>
              <circle r={22 + Math.sin(t * 10) * 3} fill={C.lemon} opacity={0.3} />
              <circle r={12} fill={C.lemon} />
            </>}
            {el.kind === 'rock' && (
              // a small tumbling asteroid: the shadow side stays put while the rock and its craters turn
              <g transform={`rotate(${-(ang + 90)})`}>
                <g transform={`rotate(${t * 40})`}>
                  <path d="M-25,-4 C-24,-15 -15,-18 -7,-17 C1,-20 13,-18 19,-11 C26,-5 25,5 19,10 C13,17 4,14 -3,17 C-13,19 -22,14 -23,6 C-27,3 -26,0 -25,-4Z" fill={mix(C.paper, C.deep, 0.5)} />
                  {[[-10, -5, 5.5], [8, 4, 6.5], [6, -9, 3], [-6, 9, 3.2], [17, -3, 2.4]].map(([cx, cy, r], k) => <g key={k}><circle cx={cx} cy={cy} r={r} fill={mix(C.paper, C.deep, 0.68)} /><path d={`M${cx - r},${cy} A${r},${r} 0 0 0 ${cx + r},${cy}`} fill="none" stroke={mix(C.paper, C.deep, 0.32)} strokeWidth={1.4} /></g>)}
                </g>
                <ellipse cx={-5} cy={5} rx={19} ry={13} fill={C.deep} opacity={0.18} />
              </g>
            )}
          </g>
        </g>,
      );
    }

    /** A dashed circle that draws itself on, then turns slowly. pulse (0..1) makes it glow. */
    case 'ring': {
      const r = K(el.r, 250);
      const n = el.n ?? 40;
      const shown = ez(lt / (el.secs ?? 1.4));
      const pulse = K(el.pulse, 0);
      const rot = t * 3;
      const c = col(el.color ?? 'paper');
      return S(
        <g transform={`rotate(${rot})`}>
          {pulse > 0 && <circle r={r} fill="none" stroke={c} strokeWidth={10 + pulse * 22} opacity={0.16 * pulse * (0.7 + 0.3 * Math.sin(t * 5))} />}
          {Array.from({ length: n }, (_, i) => {
            if (i / n > shown) return null;
            const a0 = (i / n) * Math.PI * 2 - Math.PI / 2;
            const a1 = a0 + (Math.PI * 2 / n) * 0.58;
            return <path key={i} d={`M${Math.cos(a0) * r},${Math.sin(a0) * r} A${r},${r} 0 0 1 ${Math.cos(a1) * r},${Math.sin(a1) * r}`}
              fill="none" stroke={c} strokeWidth={5 + pulse * 3} strokeLinecap="round" />;
          })}
        </g>,
      );
    }

    /** A brick wall along part of a circle: builds brick by brick, then crumbles. fall 0..1. */
    case 'wall': {
      const r = el.r ?? 250;
      const a0 = ((el.a0 ?? -38) * Math.PI) / 180;
      const a1 = ((el.a1 ?? 38) * Math.PI) / 180;
      const cols = el.cols ?? 9;
      const rows = 3;
      const fall = K(el.fall, 0);
      const built = lt / (el.secs ?? 0.9);
      const bw = (r * (a1 - a0)) / cols;
      const bh = 24;
      return S(
        <g>
          {Array.from({ length: cols * rows }, (_, i) => {
            const cI = i % cols;
            const rI = Math.floor(i / cols);
            const order = (cI + rI * 2) / (cols + rows * 2);
            const k = ez((built - order) / 0.25);
            if (k <= 0) return null;
            const a = a0 + ((cI + 0.5 + (rI % 2 ? 0.5 : 0)) / cols) * (a1 - a0);
            const rr = r - bh + rI * bh;
            const x = Math.cos(a) * rr;
            const y = Math.sin(a) * rr;
            const drop = ez(fall * 1.5 - rnd(i, 5) * 0.5);
            return (
              <g key={i} transform={`translate(${x + drop * (rnd(i, 6) - 0.3) * 160},${y + drop * drop * 420 - (1 - k) * 30}) rotate(${(a * 180) / Math.PI + 90 + drop * (rnd(i, 7) - 0.5) * 220})`} opacity={k * (1 - drop)}>
                <rect x={-bw / 2 + 2} y={-bh / 2 + 2} width={bw - 4} height={bh - 4} rx={4} fill={i % 3 ? C.tangerine : '#E0672A'} />
              </g>
            );
          })}
        </g>,
      );
    }

    /** A page that writes itself: title, a formula, working lines and a small sketch. k 0..1. */
    case 'paper': {
      const w = el.w ?? 420;
      const h = el.h ?? 520;
      const k = K(el.k, 1);
      const lines = el.lines ?? 5;
      const top = -h / 2 + (el.title ? 96 : 60);
      const squiggle = (y: number, len: number, seed: number) => {
        let d = `M${-w / 2 + 44},${y}`;
        const steps = 14;
        for (let i = 1; i <= steps; i++) d += ` L${(-w / 2 + 44 + (len * i) / steps).toFixed(1)},${(y + Math.sin(i * 1.9 + seed) * 7).toFixed(1)}`;
        return d;
      };
      const per = 1 / (lines + (el.formula ? 1.5 : 0) + (el.doodle ? 1.5 : 0));
      let slot = 0;
      const prog = () => c01((k - slot++ * per) / per);
      const fP = el.formula ? prog() : 0;
      if (el.formula) slot += 0.5;
      return S(
        <g transform={`rotate(${el.tilt ?? -3})`}>
          <rect x={-w / 2 + 10} y={-h / 2 + 12} width={w} height={h} rx={16} fill={C.deep} opacity={0.35} />
          <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={16} fill={C.paper} />
          {Array.from({ length: Math.floor((h - 90) / 44) }, (_, i) => (
            <line key={i} x1={-w / 2 + 30} y1={-h / 2 + 76 + i * 44} x2={w / 2 - 30} y2={-h / 2 + 76 + i * 44} stroke={C.cobalt} strokeWidth={2} opacity={0.25} />
          ))}
          {el.title && <text x={-w / 2 + 40} y={-h / 2 + 58} fontFamily="Inter" fontWeight={600} fontSize={Math.min(30, w * 0.075)} fill={C.ink}>{el.title}</text>}
          {el.formula && (
            <text x={-w / 2 + 44} y={top + 26} fontFamily="Fredoka" fontWeight={600} fontSize={Math.min(54, w * 0.13)} fill={C.grape} opacity={ez(fP * 1.5)}>
              {String(el.formula).slice(0, Math.ceil(String(el.formula).length * c01(fP * 1.2)))}
            </text>
          )}
          {Array.from({ length: lines }, (_, i) => {
            const q = prog();
            const y = top + (el.formula ? 78 : 10) + i * 44;
            return <path key={i} d={squiggle(y, (w - 110) * (0.55 + rnd(i, 8) * 0.45), i)} fill="none" stroke={C.ink} strokeWidth={4} strokeLinecap="round"
              pathLength={1} strokeDasharray={1} strokeDashoffset={1 - q} opacity={q > 0 ? 0.85 : 0} />;
          })}
          {el.doodle && (() => {
            const q = prog();
            const cy = h / 2 - 96;
            const cx = w / 2 - 110;
            return (
              <g opacity={q > 0 ? 1 : 0}>
                <circle cx={cx} cy={cy} r={54} fill="none" stroke={C.ink} strokeWidth={4} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - c01(q * 1.6)} />
                <circle cx={cx} cy={cy} r={8} fill={C.ink} opacity={c01(q * 3 - 1.6)} />
                <line x1={cx} y1={cy} x2={cx + 54 * c01(q * 3 - 2)} y2={cy} stroke={C.red} strokeWidth={4} strokeLinecap="round" />
                <text x={cx + 14} y={cy - 10} fontFamily="Fredoka" fontWeight={600} fontSize={26} fill={C.red} opacity={c01(q * 4 - 3)}>r</text>
              </g>
            );
          })()}
        </g>,
      );
    }

    /** A letter in its envelope. */
    case 'envelope': {
      const s = (el.s ?? 120) / 100;
      return S(
        <g transform={`scale(${s}) rotate(${Math.sin(t * 2.2) * 5})`}>
          <rect x={-50} y={-32} width={100} height={64} rx={8} fill={C.paper} />
          <path d="M-50,-28 L0,8 L50,-28" fill="none" stroke={C.cobalt} strokeWidth={5} strokeLinejoin="round" />
          <circle cx={30} cy={16} r={8} fill={C.flamingo} />
        </g>,
      );
    }

    /** The "chirp": a wobble that gets faster and bigger, then dies away. k draws it on. */
    case 'chirp': {
      const w = el.w ?? 420;
      const h = el.h ?? 80;
      const k = K(el.k, 1);
      let d = '';
      const N = 220;
      for (let i = 0; i <= N; i++) {
        const u = i / N;
        const env = u < 0.78 ? 0.12 + 0.88 * Math.pow(u / 0.78, 2.2) : Math.exp(-(u - 0.78) * 16);
        const ph = 60 * Math.pow(u, 2.4) + 10 * u;
        d += `${i ? 'L' : 'M'}${(-w / 2 + u * w).toFixed(1)},${(Math.sin(ph) * env * h * 0.5).toFixed(1)}`;
      }
      return S(
        <g>
          <line x1={-w / 2} y1={0} x2={w / 2} y2={0} stroke={C.paper} strokeWidth={2} opacity={0.3} />
          <path d={d} fill="none" stroke={col(el.color ?? 'aqua')} strokeWidth={5} strokeLinejoin="round" strokeLinecap="round"
            pathLength={1} strokeDasharray={1} strokeDashoffset={1 - c01(k)} />
        </g>,
      );
    }

    /** An L-shaped laser detector: two arms that stretch and squeeze in turn when space shivers. */
    case 'detector': {
      const a = el.a ?? 130;
      const shake = K(el.shake, 0);
      const w1 = a * (1 + 0.09 * shake * Math.sin(t * 22));
      const w2 = a * (1 - 0.09 * shake * Math.sin(t * 22));
      const beam = (t * 1.2) % 1;
      return S(
        <g strokeLinecap="round">
          <line x1={0} y1={0} x2={w1} y2={0} stroke={C.paper} strokeWidth={9} />
          <line x1={0} y1={0} x2={0} y2={-w2} stroke={C.paper} strokeWidth={9} />
          <line x1={0} y1={0} x2={w1} y2={0} stroke={C.red} strokeWidth={3} opacity={0.8} />
          <line x1={0} y1={0} x2={0} y2={-w2} stroke={C.red} strokeWidth={3} opacity={0.8} />
          <circle cx={w1 * beam} cy={0} r={6} fill={C.lemon} />
          <circle cx={0} cy={-w2 * beam} r={6} fill={C.lemon} />
          <rect x={w1 - 6} y={-14} width={12} height={28} rx={4} fill={C.aqua} />
          <rect x={-14} y={-w2 - 6} width={28} height={12} rx={4} fill={C.aqua} />
          <rect x={-16} y={-16} width={32} height={32} rx={8} fill={C.grape} />
        </g>,
      );
    }

    /** Two black holes circling in and merging. k 0..1 = the spiral; wave 0..1 = the ripple after. */
    case 'inspiral': {
      const k = c01(K(el.k, 0));
      const wave = c01(K(el.wave, 0));
      const d = (el.d ?? 170) * (1 - Math.pow(k, 1.6));
      const a = t * 1.3 + 34 * k * k;
      const merged = k >= 0.995;
      const r1 = el.r1 ?? 40;
      const r2 = el.r2 ?? 47;
      const hole = (x: number, y: number, r: number) => (
        <g transform={`translate(${x},${y})`}>
          <circle r={r * 1.5} fill={C.lemon} opacity={0.12} />
          <circle r={r} fill={C.deep} />
          <circle r={r} fill="none" stroke={C.lemon} strokeWidth={5} />
        </g>
      );
      const trail = (sign: number) => Array.from({ length: 10 }, (_, i) => {
        const aa = a - (i + 1) * 0.16;
        return <circle key={i} cx={sign * Math.cos(aa) * d} cy={sign * Math.sin(aa) * d * 0.62} r={5 - i * 0.4} fill={C.lemon} opacity={0.35 * (1 - i / 10) * (1 - k * 0.5)} />;
      });
      return S(
        <g>
          {wave > 0 && [0, 1, 2, 3, 4].map((i) => {
            const rr = Math.max(0, wave * (el.reach ?? 1500) - i * 110);
            if (rr <= 0) return null;
            return <circle key={i} r={rr} fill="none" stroke={C.aqua} strokeWidth={6 - i} opacity={Math.max(0, 0.75 - rr / (el.reach ?? 1500)) * (1 - i * 0.12)} />;
          })}
          {!merged && <>{trail(1)}{trail(-1)}{hole(Math.cos(a) * d, Math.sin(a) * d * 0.62, r1)}{hole(-Math.cos(a) * d, -Math.sin(a) * d * 0.62, r2)}</>}
          {merged && hole(0, 0, (el.rm ?? 64) * (1 + 0.1 * Math.max(0, 1 - wave * 5) * Math.sin(t * 30)))}
          {merged && wave < 0.2 && <circle r={90 + wave * 900} fill={C.paper} opacity={0.5 * (1 - wave * 5)} />}
        </g>,
      );
    }

    /** A framed photo that develops from a blur: the ring of light around a black hole. k 0..1. */
    case 'photo':
      return <Photo s={el.s ?? 400} k={c01(K(el.k, 1))} kind={el.kind ?? 'm87'} t={t} lt={lt} img={el.img} zoom={el.zoom} ar={el.ar} credit={el.credit} stand={el.stand} />;

    /** A flash of light travelling along a straight line. f 0..1. */
    case 'pulse': {
      const f = c01(K(el.f, 0));
      if (f <= 0 || f >= 1) return null;
      const dx = el.dx ?? 400;
      const dy = el.dy ?? 0;
      const c = col(el.color ?? 'lemon');
      return S(
        <g>
          {Array.from({ length: 8 }, (_, i) => {
            const ff = Math.max(0, f - i * 0.012);
            return <circle key={i} cx={dx * ff} cy={dy * ff} r={11 - i} fill={c} opacity={0.5 * (1 - i / 8)} />;
          })}
          <circle cx={dx * f} cy={dy * f} r={22 + Math.sin(t * 9) * 4} fill={c} opacity={0.25} />
          <circle cx={dx * f} cy={dy * f} r={12} fill={c} />
        </g>,
      );
    }

    /** A small town standing on the line y = 0. w = width in px. */
    case 'town': {
      const w = el.w ?? 260;
      const u = w / 260;
      const grow = (i: number) => ez((lt - i * 0.07) / 0.5);
      const houses = [
        [-118, 38, 46, 'cobalt'], [-76, 30, 62, 'grape'], [-42, 40, 40, 'aqua'], [2, 34, 76, 'flamingo'],
        [40, 36, 50, 'cobalt'], [80, 38, 58, 'tangerine'],
      ] as [number, number, number, string][];
      return S(
        <g transform={`scale(${u})`}>
          <line x1={-140} y1={0} x2={140} y2={0} stroke={C.paper} strokeWidth={4} strokeLinecap="round" opacity={0.6} />
          {houses.map(([x, bw, bh, c], i) => {
            const g = grow(i);
            return (
              <g key={i} transform={`translate(${x},0) scale(1,${g})`}>
                <rect x={0} y={-bh} width={bw} height={bh} fill={col(c)} />
                <path d={`M-4,${-bh} L${bw / 2},${-bh - 22} L${bw + 4},${-bh}Z`} fill={C.paper} />
                <rect x={bw / 2 - 6} y={-bh + 14} width={12} height={12} fill={C.lemon} opacity={0.6 + 0.4 * Math.sin(t * 2 + i)} />
              </g>
            );
          })}
        </g>,
      );
    }

    /** Small looping picture of a wrong idea: a hole in the ground, a tunnel, a vacuum cleaner. */
    case 'mini': {
      const s = (el.s ?? 220) / 220;
      const cyc = (lt % 1.8) / 1.8;
      if (el.k === 'hole') {
        const bx = -80 + ez(cyc / 0.55) * 80;
        const drop = ez((cyc - 0.55) / 0.35);
        return S(
          <g transform={`scale(${s})`}>
            <line x1={-100} y1={30} x2={100} y2={30} stroke={C.paper} strokeWidth={5} strokeLinecap="round" opacity={0.5} />
            <ellipse cy={30} rx={54} ry={17} fill={C.deep} stroke={C.paper} strokeWidth={4} />
            <circle cx={bx} cy={12 + drop * 34} r={15 * (1 - drop * 0.75)} fill={C.lemon} opacity={1 - drop * 0.9} />
          </g>,
        );
      }
      if (el.k === 'tunnel') {
        const x = -110 + cyc * 220;
        const hidden = Math.abs(x) < 44;
        return S(
          <g transform={`scale(${s})`}>
            <line x1={-110} y1={44} x2={110} y2={44} stroke={C.paper} strokeWidth={5} strokeLinecap="round" opacity={0.5} />
            <path d="M-62,44 L-62,-6 A62,62 0 0 1 62,-6 L62,44Z" fill={C.grape} />
            <path d="M-40,44 L-40,2 A40,40 0 0 1 40,2 L40,44Z" fill={C.deep} />
            {!hidden && <g transform={`translate(${x},30)`}><rect x={-18} y={-12} width={36} height={18} rx={7} fill={C.aqua} /><circle cx={-9} cy={9} r={5} fill={C.paper} /><circle cx={9} cy={9} r={5} fill={C.paper} /></g>}
          </g>,
        );
      }
      // vacuum cleaner pulling in little stars
      return S(
        <g transform={`scale(${s})`}>
          {Array.from({ length: 7 }, (_, i) => {
            const u = ((lt * 0.7 + i / 7) % 1);
            const sx = -100 - rnd(i, 1) * 20;
            const sy = -70 + rnd(i, 2) * 140;
            return <polygon key={i} points={star(9 * (1 - u * 0.7))} fill={C.lemon} opacity={Math.sin(Math.PI * u)}
              transform={`translate(${sx + (-30 - sx) * ez(u)},${sy + (26 - sy) * ez(u)}) rotate(${u * 300})`} />;
          })}
          <rect x={10} y={-10} width={74} height={54} rx={16} fill={C.tangerine} />
          <circle cx={30} cy={48} r={11} fill={C.ink} stroke={C.paper} strokeWidth={3} /><circle cx={66} cy={48} r={11} fill={C.ink} stroke={C.paper} strokeWidth={3} />
          <path d="M20,4 Q-10,-30 -18,10" fill="none" stroke={C.paper} strokeWidth={9} strokeLinecap="round" />
          <path d={`M-34,30 L-12,6 L-6,22Z`} fill={C.paper} transform={`rotate(${Math.sin(lt * 9) * 4} -18 14)`} />
        </g>,
      );
    }

    /** A balance scale that settles level: the two sides weigh the same. */
    case 'scale': {
      const tilt = 9 * Math.exp(-lt * 0.9) * Math.cos(lt * 4.2);
      const arm = 130;
      const rad = (tilt * Math.PI) / 180;
      const pan = (side: -1 | 1) => {
        const x = side * arm * Math.cos(rad);
        const y = side * arm * Math.sin(rad);
        return (
          <g key={side} transform={`translate(${x},${y})`}>
            <line x1={0} y1={0} x2={-34} y2={70} stroke={C.paper} strokeWidth={3} /><line x1={0} y1={0} x2={34} y2={70} stroke={C.paper} strokeWidth={3} />
            <path d="M-44,70 Q0,96 44,70Z" fill={C.paper} />
            {side === -1
              ? <g transform="translate(0,44)"><circle r={26} fill={C.lemon} /><g transform={`rotate(${t * 20})`}>{[0, 1, 2, 3, 4, 5, 6, 7].map((i) => <line key={i} x1={0} y1={-30} x2={0} y2={-37} stroke={C.tangerine} strokeWidth={5} strokeLinecap="round" transform={`rotate(${i * 45})`} />)}</g></g>
              : <g transform="translate(0,58)"><circle r={12} fill={C.deep} stroke={C.paper} strokeWidth={3} /></g>}
          </g>
        );
      };
      return S(
        <g opacity={ez(lt / 0.5)}>
          <path d="M-12,150 L0,0 L12,150Z" fill={C.grape} />
          <rect x={-60} y={146} width={120} height={14} rx={7} fill={C.grape} />
          <line x1={-arm * Math.cos(rad)} y1={-arm * Math.sin(rad)} x2={arm * Math.cos(rad)} y2={arm * Math.sin(rad)} stroke={C.paper} strokeWidth={8} strokeLinecap="round" />
          <circle r={9} fill={C.lemon} />
          {pan(-1)}{pan(1)}
        </g>,
      );
    }

    default:
      return undefined;
  }
}
