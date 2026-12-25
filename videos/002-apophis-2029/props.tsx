// Video 002 (Apophis) props. Element types are prefixed x002_ so they never clash with
// shared props or other videos. Same rules as shared/engine/props*.tsx: flat shapes in the
// channel palette, drawn around (0,0), keyframed values so the scene data lands each action
// on the narrator's word. Light comes from the top-right, so inner shade sits bottom-left.
// Props never get faces.
import React from 'react';
import { C, col } from '../../shared/brand/palette';
import type { El } from '../../shared/engine/Engine';
import { kf, step } from '../../shared/engine/kf';
import { registerElement } from '../../shared/engine/registry';
import { S, c01, ez, rnd, mix } from '../../shared/engine/props';
import { Asteroid, ROCK, lumpy } from './rock';
import './drawings';

const ROCK_SHADE = mix(ROCK, C.deep, 0.3);
const ROCK_LIT = mix(ROCK, C.paper, 0.18);

export function drawX002(el: El, p: number, t: number, lt: number, sceneSec: number): React.ReactNode | undefined {
  const K = (v: any, fb = 0) => kf(v, p, fb);
  switch (el.t) {
    /**
     * The asteroid. r = half length. tumble: degrees per second of end-over-end turn (0 = still),
     * rot: fixed angle, wobble: extra slow rocking (deg). tidal 0..1 = tidal stretch (S50; not `stretch`, which the engine uses for every element).
     * slide 0..1 = pebbles sliding and dust (S51). fresh 0..1 = lighter patches appear (S51).
     * cut 0..1 = cut-away slice showing stone and metal flecks (S07). blur 0..1 = faint copies (S16).
     */
    case 'x002_rock': {
      const r = K(el.r, 140);
      const ry = r * 0.62;
      // el.rot is applied by the engine to every element, so only the tumble and wobble are added here
      const rot = (el.tumble ?? 0) * t + (el.wobble ?? 0) * Math.sin(t * 0.6); // video clock: no jump when the rock carries into the next scene
      const st = c01(K(el.tidal, 0));
      const sx = 1 + 0.08 * st;
      const sy = 1 - 0.05 * st;
      const cut = c01(K(el.cut, 0));
      const fresh = c01(K(el.fresh, 0));
      const slide = c01(K(el.slide, 0));
      return S(
        <g transform={`rotate(${rot}) scale(${sx},${sy})`}>
          <Asteroid r={r} seed={el.seed ?? 2} turn={rot + K(el.rot, 0)} />
          {fresh > 0 && [0, 1, 2].map((i) => (
            <ellipse key={i} cx={(rnd(i, 21) - 0.5) * r} cy={(rnd(i, 23) - 0.5) * ry} rx={r * 0.16 * fresh} ry={ry * 0.12 * fresh} fill={ROCK_LIT} opacity={0.8} />
          ))}
          {slide > 0 && Array.from({ length: 8 }, (_, i) => {
            const k = c01(slide * 1.4 - rnd(i, 31) * 0.4);
            const x0 = (rnd(i, 33) - 0.3) * r;
            return (
              <g key={i} opacity={1 - k * 0.6}>
                <circle cx={x0 - k * r * 0.35} cy={-ry * 0.5 + k * ry * 0.9} r={6 + 4 * rnd(i, 35)} fill={ROCK_SHADE} />
                <circle cx={x0 - k * r * 0.35 - 14} cy={-ry * 0.5 + k * ry * 0.9 + 6} r={18 * k} fill={C.paper} opacity={0.18 * (1 - k)} />
              </g>
            );
          })}
          {cut > 0 && (
            <g opacity={ez(cut)}>
              <path d={lumpy(r * 0.78, ry * 0.7, (el.seed ?? 2) + 1)} fill={mix(ROCK, C.ink, 0.25)} />
              {Array.from({ length: 16 }, (_, i) => (
                <circle key={i} cx={(rnd(i, 41) - 0.5) * r * 1.3} cy={(rnd(i, 43) - 0.5) * ry * 1.1} r={4 + 5 * rnd(i, 45)} fill={C.lemon} opacity={ez(cut * 1.5 - rnd(i, 47) * 0.5)} />
              ))}
            </g>
          )}
        </g>,
      );
    }

    /**
     * The uncertainty tube: a soft band of possible paths from (x0,y0)=(0,0) to (L,0), bent by
     * `bend` (px at the middle). w = width at the far end (px), animatable. copies = faint rocks.
     */
    case 'x002_tube': {
      const L = K(el.L, 1400);
      const w = Math.max(2, K(el.w, 260));
      const w0 = el.w0 ?? 30;
      const bend = K(el.bend, 0);
      const off = K(el.off, 0); // sideways shift of the far end (tube shrinking away from Earth)
      const n = 40;
      const top: string[] = [];
      const bot: string[] = [];
      for (let i = 0; i <= n; i++) {
        const u = i / n;
        const x = u * L;
        const y = Math.sin(u * Math.PI) * bend + off * u * u;
        const hw = (w0 + (w - w0) * u) / 2;
        top.push(`${x.toFixed(1)},${(y - hw).toFixed(1)}`);
        bot.unshift(`${x.toFixed(1)},${(y + hw).toFixed(1)}`);
      }
      const copies = el.copies ?? 0;
      const o = K(el.o, 1);
      return S(
        <g opacity={o}>
          <polygon points={[...top, ...bot].join(' ')} fill={C.flamingo} opacity={0.22} />
          <polygon points={[...top, ...bot].join(' ')} fill="none" stroke={C.flamingo} strokeWidth={3} strokeDasharray="10 10" opacity={0.6} />
          {Array.from({ length: copies }, (_, i) => {
            const u = 0.35 + 0.6 * ((i + 0.5) / copies);
            const hw = (w0 + (w - w0) * u) / 2;
            const y = Math.sin(u * Math.PI) * bend + off * u * u + (rnd(i, 3) - 0.5) * hw * 1.4;
            return <ellipse key={i} cx={u * L + Math.sin(t * 0.8 + i) * 6} cy={y} rx={16} ry={10} fill={ROCK} opacity={0.35} />;
          })}
        </g>,
      );
    }

    /** A gravitational keyhole: a small glowing Lemon ring that breathes. r px, glow 0..1. */
    case 'x002_keyhole': {
      const r = K(el.r, 34);
      const g = c01(K(el.glow, 1));
      const breathe = 1 + 0.06 * Math.sin(t * 2.4);
      return S(
        <g>
          <circle r={r * 2.2 * breathe} fill={C.lemon} opacity={0.1 * g} />
          <circle r={r * 1.5 * breathe} fill={C.lemon} opacity={0.16 * g} />
          <circle r={r} fill="none" stroke={C.lemon} strokeWidth={6} />
          <circle r={r * 0.55} fill={C.navy} />
        </g>,
      );
    }

    /** Torino scale 0..10 with zone colours and a pointer. v = value (keyframed, eased). */
    case 'x002_torino': {
      const W = el.w ?? 1100;
      const H = el.h ?? 70;
      const v = K(el.v, 0);
      const zone = (i: number) => (i === 0 ? C.paper : i === 1 ? C.aqua : i <= 4 ? C.lemon : i <= 7 ? C.tangerine : C.flamingo);
      const cw = W / 11;
      const px = -W / 2 + cw * (v + 0.5);
      return S(
        <g>
          {Array.from({ length: 11 }, (_, i) => (
            <g key={i}>
              <rect x={-W / 2 + i * cw + 3} y={-H / 2} width={cw - 6} height={H} rx={12} fill={zone(i)} opacity={0.35 + 0.65 * c01(v - i + 0.5)} />
              <text x={-W / 2 + i * cw + cw / 2} y={14} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={38} fill={C.ink}>{i}</text>
            </g>
          ))}
          <path d={`M${px},${-H / 2 - 14} l-22,-34 l44,0Z`} fill={C.paper} />
        </g>,
      );
    }

    /**
     * The distance elevator: a vertical ladder seen in a log-like, clearly broken scale. The
     * camera follows the platform. h = platform height on screen (px above the base, keyframed).
     * rungs: [{y, label, at}] drawn as horizontal ticks with labels (y = screen offset from base).
     */
    case 'x002_elevator': {
      const H = el.H ?? 820;
      const ph = K(el.h, 0);
      const rungs = el.rungs ?? [];
      return S(
        <g>
          <rect x={-10} y={-H} width={20} height={H} rx={10} fill={C.grid} />
          <rect x={-6} y={-H} width={12} height={H} rx={6} fill={mix(C.grid, C.paper, 0.15)} />
          {rungs.map((r: any, i: number) => {
            const o = r.at === undefined ? 1 : ez((p - r.at) / 0.04); // no `at` = already there when the scene starts
            if (o <= 0) return null;
            return (
              <g key={i} opacity={o} transform={`translate(0,${-r.y})`}>
                <line x1={-60} x2={60} y1={0} y2={0} stroke={col(r.color ?? 'paper')} strokeWidth={5} strokeLinecap="round" />
                {/* label sits clear of the platform and the satellite ring (r 170), joined to its rung by a dotted leader */}
                <line x1={96} x2={(el.lx ?? 215) - 16} y1={0} y2={0} stroke={col(r.color ?? 'paper')} strokeWidth={3} strokeDasharray="2 9" strokeLinecap="round" opacity={0.7} />
                <text x={el.lx ?? 215} y={12} fontFamily="Inter" fontWeight={600} fontSize={34} fill={col(r.color ?? 'paper')}>{r.label}</text>
              </g>
            );
          })}
          {el.broken !== undefined && <path opacity={el.broken === true ? 1 : ez((p - el.broken) / 0.04)} d={`M-24,${-H * 0.62} l48,-14 M-24,${-H * 0.62 + 16} l48,-14`} stroke={C.navy} strokeWidth={10} />}
          <g transform={`translate(0,${-ph})`}>
            <rect x={-80} y={-10} width={160} height={20} rx={10} fill={C.paper} />
            <rect x={-80} y={4} width={160} height={6} rx={3} fill={mix(C.paper, C.deep, 0.3)} />
          </g>
        </g>,
      );
    }

    /**
     * The photo archive: a steel filing cabinet with eight drawers, each with a year card and a handle. (0,0) = floor
     * under its middle. open 0..1 pulls out one drawer, full of photo plates.
     */
    case 'x002_cabinet': {
      const open = ez(c01(K(el.open, 0)));
      const W = 460, H = 540, dw = 206, dh = 112;
      const body = mix(C.cobalt, C.deep, 0.35), face = mix(C.cobalt, C.paper, 0.12), edge = mix(C.cobalt, C.deep, 0.6);
      const years = ['1998', '2002', '1999', '2003', '2000', '2004', '2001', '2005'];
      const front = (i: number) => (
        <>
          <rect x={-dw / 2} y={-dh / 2} width={dw} height={dh} rx={10} fill={face} />
          <path d={`M${-dw / 2},${dh / 2 - 16} h${dw} v6 a10,10 0 0 1 -10,10 h${-(dw - 20)} a10,10 0 0 1 -10,-10z`} fill={edge} opacity={0.45} />
          <rect x={-46} y={-42} width={92} height={38} rx={5} fill={C.paper} />
          <text x={0} y={-14} textAnchor="middle" fontFamily="Inter" fontWeight={700} fontSize={26} fill={C.ink}>{years[i]}</text>
          <path d="M-36,14 v8 q0,12 12,12 h48 q12,0 12,-12 v-8" fill="none" stroke={C.paper} strokeWidth={8} strokeLinecap="round" />
        </>
      );
      const at = (i: number): [number, number] => [(i % 2 ? 1 : -1) * 109, -H + 76 + Math.floor(i / 2) * 124];
      const OPEN = 5; // the 2004 drawer
      const [ox, oy] = at(OPEN);
      return S(
        <g>
          {[-1, 1].map((q) => <rect key={q} x={q * 185 - 22} y={-14} width={44} height={16} rx={4} fill={edge} />)}
          <rect x={-W / 2} y={-H} width={W} height={H - 10} rx={18} fill={body} />
          <rect x={-W / 2 - 8} y={-H - 10} width={W + 16} height={24} rx={10} fill={edge} />
          {years.map((_, i) => i === OPEN && open > 0 ? null : <g key={i} transform={`translate(${at(i).join(',')})`}>{front(i)}</g>)}
          {open > 0 && (
            <g transform={`translate(${ox},${oy})`}>
              <rect x={-dw / 2} y={-dh / 2} width={dw} height={dh} rx={10} fill={C.deep} />
              {/* photo plates standing in the drawer, seen over its front as it slides out towards us */}
              {[0, 1, 2, 3].map((j) => (
                <g key={j} transform={`translate(${(j - 1.5) * 10},${open * (8 + j * 12)}) rotate(${(j - 1.5) * 2 + Math.sin(t * 1.4 + j) * 0.8})`} opacity={open}>
                  <rect x={-80} y={-62} width={160} height={84} rx={6} fill={mix(C.ink, C.paper, 0.08)} stroke={C.paper} strokeWidth={3} />
                  {[0, 1, 2, 3, 4, 5].map((q) => <circle key={q} cx={(rnd(q, j + 91) - 0.5) * 130} cy={-50 + rnd(q, j + 95) * 22} r={2.2} fill={C.paper} />)}
                </g>
              ))}
              <path d={`M${-dw / 2},${-dh / 2} L${-dw / 2 * (1 + 0.14 * open)},${-dh / 2 + 62 * open} V${dh / 2 + 62 * open} H${dw / 2 * (1 + 0.14 * open)} V${-dh / 2 + 62 * open} L${dw / 2},${-dh / 2} V${dh / 2} H${-dw / 2}Z`} fill={edge} />
              <g transform={`translate(0,${62 * open}) scale(${1 + 0.14 * open})`}>{front(OPEN)}</g>
            </g>
          )}
        </g>,
      );
    }

    /** Stack of old photo plates. flip 0..n flips through them; the last shows a faint dot. mag 0..1 = magnifier. */
    case 'x002_plates': {
      const n = el.n ?? 5;
      const f = K(el.flip, 0);
      const mag = c01(K(el.mag, 0));
      const plate = (i: number) => {
        const k = c01(f - i);
        const flipped = ez(k);
        if (flipped >= 1 && i < n - 1) return null;
        return (
          <g key={i} transform={`translate(${-i * 4},${i * 4}) rotate(${-flipped * 25}) translate(${-flipped * 380},${-flipped * 40})`} opacity={1 - flipped * 0.9}>
            <rect x={-170} y={-120} width={340} height={240} rx={10} fill={mix(C.ink, C.paper, 0.08)} stroke={C.paper} strokeWidth={4} />
            {Array.from({ length: 14 }, (_, j) => <circle key={j} cx={(rnd(j, i + 50) - 0.5) * 300} cy={(rnd(j, i + 60) - 0.5) * 200} r={1.5 + 2 * rnd(j, i + 70)} fill={C.paper} opacity={0.7} />)}
            {i === n - 1 && <text x={0} y={100} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={26} fill={C.paper}>{el.date ?? 'March 2004'}</text>}
          </g>
        );
      };
      return S(
        <g>
          {Array.from({ length: n }, (_, i) => n - 1 - i).map((i) => plate(i))}
          <circle cx={40} cy={-20} r={4 + 3 * Math.sin(t * 3)} fill={C.lemon} opacity={c01(f - (n - 1.5))} />
          {mag > 0 && (
            <g transform={`translate(${40 + (1 - ez(mag)) * 220},${-20 + (1 - ez(mag)) * 160}) scale(${0.6 + 0.4 * ez(mag)})`}>
              <circle r={70} fill="none" stroke={C.paper} strokeWidth={10} />
              <circle r={64} fill={C.paper} opacity={0.08} />
              <circle r={9} fill={C.lemon} opacity={ez(mag)} />
              <rect x={46} y={46} width={22} height={90} rx={10} fill={C.tangerine} transform="rotate(-45 57 91)" />
            </g>
          )}
        </g>,
      );
    }

    /** Spacecraft. kind 'ramses' (box, two cubes riding along) or 'apex' (box with arm). thrust 0..1. */
    case 'x002_craft': {
      const s = el.s ?? 1;
      const thrust = c01(K(el.thrust, 0));
      const cubes = el.kind === 'ramses' ? c01(K(el.cubes, 1)) : 0;
      return S(
        <g transform={`scale(${s})`}>
          <rect x={-120} y={-14} width={70} height={28} fill={C.cobalt} />
          <rect x={50} y={-14} width={70} height={28} fill={C.cobalt} />
          {[-110, -90, -70, 60, 80, 100].map((x) => <line key={x} x1={x} y1={-14} x2={x} y2={14} stroke={C.navy} strokeWidth={3} />)}
          <rect x={-50} y={-44} width={100} height={88} rx={8} fill={el.kind === 'ramses' ? C.paper : C.lemon} />
          <rect x={-50} y={10} width={100} height={34} rx={8} fill={mix(el.kind === 'ramses' ? C.paper : C.lemon, C.deep, 0.25)} />
          <circle cy={-60} r={18} fill={C.paper} opacity={0.9} />
          {el.kind === 'apex' && <path d="M30,40 L70,90 L60,98" stroke={C.paper} strokeWidth={8} fill="none" strokeLinecap="round" />}
          {thrust > 0 && [0, 1, 2, 3].map((i) => <circle key={i} cx={(i - 1.5) * 16} cy={60 + ((t * 120 + i * 17) % 50)} r={(10 - i) * thrust} fill={C.paper} opacity={0.6 * thrust} />)}
          {cubes > 0 && [0, 1].map((i) => <rect key={i} x={-170 + i * 340 - 14 + Math.sin(t + i) * 6} y={70 + Math.cos(t * 0.8 + i) * 6} width={28} height={28} rx={4} fill={C.aqua} opacity={cubes} />)}
        </g>,
      );
    }

    /** Dot grid of n dots, `hot` of them in Flamingo (pulsing). cols per row. */
    case 'x002_dots': {
      const n = el.n ?? 37;
      const cols = el.cols ?? 10;
      const hot = el.hot ?? 1;
      const gap = el.gap ?? 56;
      const shown = Math.round(K(el.k, 1) * n);
      return S(
        <g>
          {Array.from({ length: Math.min(n, shown) }, (_, i) => {
            const x = ((i % cols) - (cols - 1) / 2) * gap;
            const y = (Math.floor(i / cols) - (Math.ceil(n / cols) - 1) / 2) * gap;
            const isHot = i >= n - hot;
            return <circle key={i} cx={x} cy={y} r={isHot ? 18 + 4 * Math.sin(t * 4) : 18} fill={isHot ? C.flamingo : C.aqua} />;
          })}
        </g>,
      );
    }
  }
  return undefined;
}

export default drawX002;

for (const type of ["x002_rock", "x002_tube", "x002_keyhole", "x002_torino", "x002_elevator", "x002_plates", "x002_cabinet", "x002_craft", "x002_dots"])
  registerElement(type, drawX002);

// ---------------------------------------------------------------- more video 002 props (draft 4 scenes)

const deg = (a: number) => (a * Math.PI) / 180;
const txt = (s: string, x: number, y: number, size = 34, fill: string = C.paper, anchor: 'middle' | 'start' | 'end' = 'middle', o = 1) => (
  <text x={x} y={y} textAnchor={anchor} fontFamily="Inter" fontWeight={600} fontSize={size} fill={fill} opacity={o}>{s}</text>
);

/** Elongated Earth-orbit-style ellipse with the Sun at one focus. a, e in px / ratio; returns point at true anomaly v. */
const conic = (a: number, e: number, v: number) => {
  const r = (a * (1 - e * e)) / (1 + e * Math.cos(v));
  return [r * Math.cos(v), -r * Math.sin(v)] as [number, number];
};

export function drawX002b(el: El, p: number, t: number, lt: number, sceneSec: number): React.ReactNode | undefined {
  const K = (v: any, fb = 0) => kf(v, p, fb);
  switch (el.t) {
    /**
     * Mini solar system. s = px per AU. Planet orbits: Earth (1), Mars (1.52), Jupiter (5.2, drawn at `jr` px if set).
     * belt 0..1: asteroid belt dots. a, e: Apophis orbit (AU, keyframed a); show 0..1. dot: 'belt' 0 -> orbit 1 (keyframed).
     * labels: true to name the planets.
     */
    case 'x002_system': {
      const s = el.s ?? 150;
      const belt = c01(K(el.belt, 0));
      const show = c01(K(el.show, 0));
      const a = K(el.a, 0.922) * s;
      const e = el.e ?? 0.191;
      const go = ez(c01(K(el.go, 1)));
      const planets: [number, string, string][] = [[1, 'Earth', C.cobalt], [1.52, 'Mars', C.red]];
      if (el.jupiter) planets.push([el.jr ?? 3.1, 'Jupiter', C.tangerine]);
      const pts: string[] = [];
      for (let i = 0; i <= 90; i++) { const [x, y] = conic(a, e, (i / 90) * Math.PI * 2); pts.push(`${x.toFixed(1)},${y.toFixed(1)}`); }
      const speed = el.speed ?? 0.9;
      const v = t * speed;
      const [ox, oy] = conic(a, e, v);
      const bA = deg(140) + t * 0.08;
      const bR = s * 2.4;
      const bx = Math.cos(bA) * bR;
      const by = Math.sin(bA) * bR;
      const earthA = t * speed * 0.92 + 0.4;
      return S(
        <g>
          <circle r={26} fill={C.lemon} />
          <circle r={38} fill={C.lemon} opacity={0.15} />
          {planets.map(([au, name, c], i) => {
            const R = au * s;
            const ang = (i === 0 ? earthA : t * 0.3 / Math.sqrt(au) + i * 2);
            return (
              <g key={name}>
                <circle r={R} fill="none" stroke={C.paper} strokeWidth={2.5} opacity={0.4} />
                <circle cx={Math.cos(ang) * R} cy={Math.sin(ang) * R} r={i === 0 ? 13 : 10} fill={c} />
                {el.labels && txt(name, Math.cos(ang) * R, Math.sin(ang) * R - 24, 28, C.paper)}
              </g>
            );
          })}
          {belt > 0 && (
            <g opacity={belt}>
              {Array.from({ length: 90 }, (_, i) => {
                const A = (i / 90) * Math.PI * 2 + t * 0.05 + rnd(i, 3);
                const R = s * (2.15 + 0.6 * rnd(i, 5));
                return <circle key={i} cx={Math.cos(A) * R} cy={Math.sin(A) * R} r={2 + 2 * rnd(i, 7)} fill={ROCK} />;
              })}
              {el.labels && txt('Asteroid Belt', s * 1.95, -s * 1.7, 28, C.paper)}
            </g>
          )}
          {show > 0 && <polyline points={pts.join(' ')} fill="none" stroke={C.flamingo} strokeWidth={4} strokeDasharray="10 10" opacity={show} />}
          <circle cx={bx + (ox - bx) * go} cy={by + (oy - by) * go} r={el.dotR ?? 9} fill={C.flamingo} stroke={C.paper} strokeWidth={3} />
        </g>,
      );
    }

    /** Oval rugby-style ball (no markings of any real league). */
    case 'x002_ball': {
      const s = (el.s ?? 100) / 100;
      return S(
        <g transform={`scale(${s}) rotate(${(el.spin ?? 0) * lt})`}>
          <ellipse rx={54} ry={32} fill={C.tangerine} />
          <ellipse rx={50} ry={28} cx={-4} cy={4} fill={mix(C.tangerine, C.deep, 0.25)} opacity={0.5} />
          <line x1={-18} y1={-2} x2={18} y2={-2} stroke={C.paper} strokeWidth={4} />
          {[-12, -4, 4, 12].map((x) => <line key={x} x1={x} y1={-8} x2={x} y2={4} stroke={C.paper} strokeWidth={3} />)}
        </g>,
      );
    }

    /** Star-field panel. dot 0..1: the moving dot along its track; lost 0..1: glare swallows it; nights: labels. */
    case 'x002_field': {
      const w = el.w ?? 620;
      const h = el.h ?? 360;
      const d = c01(K(el.dot, 0));
      const lost = c01(K(el.lost, 0));
      const g = ez(lt / 0.6);
      const dx = -w * 0.36 + d * w * 0.62;
      const dy = h * 0.18 - d * h * 0.34;
      return S(
        <g opacity={g}>
          <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={20} fill={C.deep} stroke={C.paper} strokeWidth={5} />
          {Array.from({ length: 34 }, (_, i) => <circle key={i} cx={(rnd(i, 81) - 0.5) * (w - 40)} cy={(rnd(i, 83) - 0.5) * (h - 40)} r={1.5 + 2.5 * rnd(i, 85)} fill={C.paper} opacity={0.5 + 0.4 * rnd(i, 87)} />)}
          {d > 0 && [0.25, 0.5].map((q, i) => d > q && <circle key={i} cx={-w * 0.36 + q * w * 0.62} cy={h * 0.18 - q * h * 0.34} r={7} fill={C.lemon} opacity={0.35} />)}
          {d > 0 && <circle cx={dx} cy={dy} r={9} fill={C.lemon} opacity={1 - lost} />}
          {/* lost: the dot fades and a dashed ring where it should be next pulses once (no grey blob over the text) */}
          {lost > 0 && <circle cx={dx + w * 0.12} cy={dy - h * 0.06} r={14 + 26 * ez(lost)} fill="none" stroke={C.flamingo} strokeWidth={3} strokeDasharray="6 8" opacity={0.8 * Math.sin(Math.PI * Math.min(1, lost * 1.2)) + 0.25 * lost} />}
        </g>,
      );
    }

    /** A fan of possible orbits from one point, opening with k 0..1 (n lines, spread in degrees). */
    case 'x002_fan': {
      const k = ez(c01(K(el.k, 1)));
      const n = el.n ?? 9;
      const L = el.L ?? 700;
      const spread = el.spread ?? 40;
      return S(
        <g>
          {Array.from({ length: n }, (_, i) => {
            const a = deg((i / (n - 1) - 0.5) * spread * k);
            const ex = Math.cos(a) * L;
            const ey = Math.sin(a) * L;
            return <path key={i} d={`M0,0 Q${L * 0.5},${ey * 0.2} ${ex},${ey}`} fill="none" stroke={C.flamingo} strokeWidth={4} strokeDasharray="12 10" opacity={0.25 + 0.5 * k} />;
          })}
          <circle r={10} fill={C.lemon} />
        </g>,
      );
    }

    /** Flat airliner silhouette (generic). s = length in px. */
    case 'x002_plane': {
      const s = (el.s ?? 220) / 220;
      return S(
        <g transform={`scale(${s})`}>
          <path d="M-110,0 Q-110,-14 -90,-14 L80,-14 Q110,-10 112,0 Q110,10 80,12 L-90,12 Q-110,12 -110,0Z" fill={C.paper} />
          <path d="M-10,-12 L-50,-70 L-28,-70 L30,-12Z" fill={mix(C.paper, C.deep, 0.2)} />
          <path d="M-10,10 L-40,52 L-22,52 L30,10Z" fill={mix(C.paper, C.deep, 0.3)} />
          <path d="M-100,-12 L-112,-44 L-96,-44 L-74,-12Z" fill={C.flamingo} />
          {[0, 1, 2, 3, 4, 5].map((i) => <circle key={i} cx={-60 + i * 22} cy={-3} r={4} fill={C.cobalt} />)}
        </g>,
      );
    }

    /**
     * Yarkovsky heat: warm patch on the evening side and heat waves leaving it, plus the push arrow.
     * r = rock size the effect sits around. warm 0..1, waves 0..1, push 0..1. dir = angle (deg) the heat leaves.
     */
    case 'x002_heat': {
      const r = K(el.r, 200);
      const warm = c01(K(el.warm, 0));
      const waves = c01(K(el.waves, 0));
      const push = ez(c01(K(el.push, 0)));
      const a = K(el.dir, 200);
      const ca = Math.cos(deg(a));
      const sa = Math.sin(deg(a));
      return S(
        <g>
          {warm > 0 && <ellipse cx={ca * r * 0.45} cy={sa * r * 0.3} rx={r * 0.55} ry={r * 0.38} fill={C.tangerine} opacity={0.35 * warm} />}
          {waves > 0 && [0, 1, 2, 3].map((i) => {
            const u = ((lt * 0.55 + i * 0.25) % 1);
            const R = r * (0.9 + 1.1 * u);
            return <path key={i} d={`M${Math.cos(deg(a - 28)) * R},${Math.sin(deg(a - 28)) * R} A${R},${R} 0 0 1 ${Math.cos(deg(a + 28)) * R},${Math.sin(deg(a + 28)) * R}`}
              fill="none" stroke={C.flamingo} strokeWidth={6} strokeDasharray="12 12" opacity={waves * (1 - u)} />;
          })}
          {push > 0 && (
            <g opacity={push} transform={`rotate(${a + 180})`}>
              <line x1={r * 1.05} y1={0} x2={r * 1.05 + 150 * push} y2={0} stroke={C.lemon} strokeWidth={14} strokeLinecap="round" />
              <path d={`M${r * 1.05 + 150 * push + 30},0 l-40,-26 l0,52Z`} fill={C.lemon} />
            </g>
          )}
        </g>,
      );
    }

    /** Seven-star dipper shape (a common star pattern) with faint joining lines; on 0..1. */
    case 'x002_dipper': {
      const on = c01(K(el.on, 1));
      const s = (el.s ?? 100) / 100;
      const P: [number, number][] = [[-260, -40], [-170, -70], [-90, -50], [-10, -10], [20, 70], [130, 80], [150, -10]];
      return S(
        <g transform={`scale(${s})`}>
          <polyline points={[...P, P[3]].map((q) => q.join(',')).join(' ')} fill="none" stroke={C.paper} strokeWidth={2} opacity={0.25 * on} />
          {P.map(([x, y], i) => (
            <g key={i} opacity={c01(on * 7 - i)}>
              <circle cx={x} cy={y} r={16 + 2 * Math.sin(t * 2 + i)} fill={C.paper} opacity={0.15} />
              <circle cx={x} cy={y} r={7} fill={C.paper} />
            </g>
          ))}
        </g>,
      );
    }

    /** A moving point of light with no trail (Apophis seen by eye): x/y keyframed by the engine. r, glow. */
    case 'x002_star': {
      const r = el.r ?? 7;
      const tw = 1 + 0.12 * Math.sin(t * 5);
      return S(
        <g>
          <circle r={r * 3.2 * tw} fill={col(el.color ?? 'paper')} opacity={0.14} />
          <circle r={r * 1.8} fill={col(el.color ?? 'paper')} opacity={0.25} />
          <circle r={r} fill={col(el.color ?? 'paper')} />
        </g>,
      );
    }

    /** Like the shared bar, but with no fade-in of its own, so it can carry from scene to scene without blinking. */
    case 'x002_meter': {
      const w = el.w ?? 700;
      const h = el.h ?? 40;
      const f = c01(K(el.f, 0));
      const c = col(el.color ?? 'lemon');
      return S(
        <g>
          <rect x={0} y={-h / 2} width={w} height={h} rx={h / 2} fill={C.grid} stroke={C.paper} strokeWidth={3} strokeOpacity={0.4} />
          <rect x={0} y={-h / 2} width={Math.max(h, w * f)} height={h} rx={h / 2} fill={c} />
          {el.label && <text x={0} y={-h / 2 - 16} fontFamily="Fredoka" fontWeight={600} fontSize={el.lsize ?? 38} fill={C.paper}>{el.label}</text>}
        </g>,
      );
    }

    /**
     * A hurricane seen from space (S17): soft white cloud bands that spiral into a clear eye, turning slowly
     * anticlockwise (northern hemisphere) on the video clock, with small cloud streaks drifting inwards along the
     * bands. r = outer radius. Grows in over 1 s.
     */
    /** A soft night cloud: overlapping puffs on a flat base, lit from the top-right, gently breathing. */
    case 'x002_cloud': {
      const w = el.w ?? 260;
      const k = w / 260;
      const br = 1 + 0.015 * Math.sin(t * 1.3 + (el.seed ?? 0));
      const base = mix(C.paper, C.deep, 0.62);
      const lit = mix(C.paper, C.deep, 0.42);
      const puffs: [number, number, number][] = [[-80, 0, 52], [-28, -34, 66], [40, -22, 58], [92, 4, 44], [0, 8, 56]];
      return S(
        <g transform={`scale(${k * br},${k})`} opacity={el.o ?? 0.9}>
          {puffs.map(([x, y, r], i) => <circle key={`b${i}`} cx={x} cy={y} r={r} fill={base} />)}
          <rect x={-124} y={0} width={260} height={50} rx={25} fill={base} />
          {puffs.map(([x, y, r], i) => <circle key={`l${i}`} cx={x + r * 0.18} cy={y - r * 0.2} r={r * 0.7} fill={lit} />)}
        </g>,
      );
    }

    case 'x002_hurricane': {
      const R = K(el.r, 120);
      const g = ez(lt / 1.0);
      const spin = -t * 0.35;
      const arm = (a0: number, q0: number, q1: number) => {
        let d = '';
        for (let j = 0; j <= 40; j++) {
          const q = q0 + (q1 - q0) * (j / 40);
          const rr = R * (0.14 + 0.86 * q);
          const aa = a0 + spin - q * Math.PI * 2.1;
          d += `${j ? 'L' : 'M'}${(Math.cos(aa) * rr).toFixed(1)},${(Math.sin(aa) * rr).toFixed(1)}`;
        }
        return d;
      };
      const arms = [0, 1, 2].map((i) => (i / 3) * Math.PI * 2);
      const streaks: React.ReactNode[] = [];
      arms.forEach((a0, i) => {
        for (let k = 0; k < 5; k++) {
          const life = (t / 4 + k / 5 + i * 0.21) % 1;
          const q = 1 - life;
          const fade = Math.sin(Math.PI * life);
          streaks.push(<path key={i * 10 + k} d={arm(a0 + 0.25, Math.max(0, q - 0.12), q)} fill="none" stroke={C.paper}
            strokeWidth={R * 0.035 + 2} strokeLinecap="round" opacity={0.75 * fade * g} />);
        }
      });
      return S(
        <g transform={`scale(${0.6 + 0.4 * g})`} opacity={g}>
          <circle r={R * 1.05} fill={C.paper} opacity={0.05} />
          {arms.map((a0, i) => <path key={'w' + i} d={arm(a0, 0, 1)} fill="none" stroke={C.paper} strokeWidth={R * 0.3} strokeLinecap="round" opacity={0.1} />)}
          {arms.map((a0, i) => <path key={'m' + i} d={arm(a0, 0.02, 0.92)} fill="none" stroke={C.paper} strokeWidth={R * 0.16} strokeLinecap="round" opacity={0.22} />)}
          {arms.map((a0, i) => <path key={'c' + i} d={arm(a0, 0.04, 0.75)} fill="none" stroke={C.paper} strokeWidth={R * 0.07} strokeLinecap="round" opacity={0.5} />)}
          <circle r={R * 0.24} fill={C.paper} opacity={0.35} />
          {streaks}
          <circle r={R * 0.09} fill={C.deep} stroke={C.paper} strokeWidth={3} opacity={0.95} />
        </g>,
      );
    }

    /** Thick list card (S40): title + rows; `strike` = row index to strike out at progress `at2`. */
    case 'x002_list': {
      const rows: string[] = el.rows ?? [];
      const w = el.w ?? 460;
      const rh = 58;
      const h = 100 + rows.length * rh;
      const sk = el.strike !== undefined ? ez((p - (el.at2 ?? 1)) * sceneSec / 0.6) : 0;
      return S(
        <g opacity={ez(lt / 0.5)}>
          <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={20} fill={C.paper} />
          <text x={0} y={-h / 2 + 62} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={44} fill={C.ink}>{el.title ?? 'Risk List'}</text>
          {rows.map((r, i) => {
            const y = -h / 2 + 100 + i * rh + 38;
            return (
              <g key={i}>
                <text x={-w / 2 + 40} y={y} fontFamily="Inter" fontWeight={600} fontSize={34} fill={i === el.strike ? C.red : mix(C.ink, C.paper, 0.35)}>{r}</text>
                {i === el.strike && sk > 0 && <line x1={-w / 2 + 30} y1={y - 12} x2={-w / 2 + 30 + (w - 60) * sk} y2={y - 12} stroke={C.red} strokeWidth={8} strokeLinecap="round" />}
              </g>
            );
          })}
        </g>,
      );
    }
  }
  return undefined;
}

for (const type of ['x002_system', 'x002_ball', 'x002_field', 'x002_fan', 'x002_plane', 'x002_heat', 'x002_dipper', 'x002_list', 'x002_star', 'x002_meter', 'x002_hurricane', 'x002_cloud'])
  registerElement(type, drawX002b);
