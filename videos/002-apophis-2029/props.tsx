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
import { S, c01, ez, rnd, mix, label } from '../../shared/engine/props';

/** Warm grey for the asteroid: Paper mixed 55% toward Deep (derived, no new palette entry). */
export const ROCK = mix(C.paper, C.deep, 0.55);
const ROCK_SHADE = mix(ROCK, C.deep, 0.3);
const ROCK_LIT = mix(ROCK, C.paper, 0.18);

/** Lumpy outline: an ellipse with seeded bumps (same seed = same rock every frame). */
const lumpy = (rx: number, ry: number, seed = 2, n = 22, bump = 0.09) => {
  const pts = Array.from({ length: n }, (_, i) => {
    const a = (i / n) * Math.PI * 2;
    const k = 1 + bump * (rnd(i, seed) - 0.5) * 2;
    return [Math.cos(a) * rx * k, Math.sin(a) * ry * k] as [number, number];
  });
  // closed smooth path through the points (quadratic midpoints)
  const mid = (a: [number, number], b: [number, number]) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
  let d = '';
  for (let i = 0; i < n; i++) {
    const p0 = pts[i];
    const p1 = pts[(i + 1) % n];
    const m = mid(p0, p1);
    d += i === 0 ? `M${m[0].toFixed(1)},${m[1].toFixed(1)}` : '';
    const m2 = mid(p1, pts[(i + 2) % n]);
    d += ` Q${p1[0].toFixed(1)},${p1[1].toFixed(1)} ${m2[0].toFixed(1)},${m2[1].toFixed(1)}`;
  }
  return d + 'Z';
};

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
      const body = lumpy(r, ry, el.seed ?? 2);
      const shade = lumpy(r * 0.97, ry * 0.95, el.seed ?? 2);
      const cut = c01(K(el.cut, 0));
      const fresh = c01(K(el.fresh, 0));
      const slide = c01(K(el.slide, 0));
      const craters = Array.from({ length: 7 }, (_, i) => ({
        x: (rnd(i, 7) - 0.5) * r * 1.3, y: (rnd(i, 9) - 0.5) * ry * 1.1, rr: r * (0.05 + 0.06 * rnd(i, 11)),
      }));
      return S(
        <g transform={`rotate(${rot}) scale(${sx},${sy})`}>
          <path d={shade} fill={ROCK_SHADE} transform={`translate(${-r * 0.06},${ry * 0.08})`} />
          <path d={body} fill={ROCK} transform={`translate(${r * 0.03},${-ry * 0.04})`} />
          <path d={lumpy(r * 0.7, ry * 0.55, (el.seed ?? 2) + 5)} fill={ROCK_LIT} opacity={0.35} transform={`translate(${r * 0.22},${-ry * 0.22})`} />
          {craters.map((c, i) => (
            <g key={i}>
              <circle cx={c.x} cy={c.y} r={c.rr} fill={ROCK_SHADE} />
              <circle cx={c.x + c.rr * 0.25} cy={c.y - c.rr * 0.25} r={c.rr * 0.6} fill={ROCK} />
            </g>
          ))}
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
            const o = ez((p - (r.at ?? 0)) / 0.04);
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
          {el.broken && <path d={`M-24,${-H * 0.62} l48,-14 M-24,${-H * 0.62 + 16} l48,-14`} stroke={C.navy} strokeWidth={10} />}
          <g transform={`translate(0,${-ph})`}>
            <rect x={-80} y={-10} width={160} height={20} rx={10} fill={C.paper} />
            <rect x={-80} y={4} width={160} height={6} rx={3} fill={mix(C.paper, C.deep, 0.3)} />
          </g>
        </g>,
      );
    }

    /** Radar dish on a stand. ping: list of start progress values; each sends a ring to (dx,dy) and back. */
    case 'x002_dish': {
      const dx = el.dx ?? 600;
      const dy = el.dy ?? -500;
      const pings: number[] = el.ping ?? [];
      const dur = el.dur ?? 0.12; // progress units per round trip
      const ang = (Math.atan2(dy, dx) * 180) / Math.PI;
      return S(
        <g>
          <path d="M-30,60 L0,0 L30,60Z" fill={mix(C.paper, C.deep, 0.35)} />
          <g transform={`rotate(${ang + 90})`}>
            <path d="M-80,-6 A80,46 0 0 0 80,-6Z" fill={C.paper} />
            <path d="M-80,-6 A80,46 0 0 0 80,-6 L70,-6 A70,34 0 0 1 -70,-6Z" fill={mix(C.paper, C.deep, 0.3)} transform="translate(-4,4)" />
            <line x1={-40} y1={-6} x2={0} y2={-58} stroke={C.paper} strokeWidth={4} />
            <line x1={40} y1={-6} x2={0} y2={-58} stroke={C.paper} strokeWidth={4} />
            <circle cy={-60} r={8} fill={C.lemon} />
          </g>
          {pings.map((s, i) => {
            const k = (p - s) / dur;
            if (k <= 0 || k >= 1) return null;
            const out = k < 0.5;
            const u = out ? k * 2 : 2 - k * 2;
            return <circle key={i} cx={dx * u} cy={dy * u} r={18 + 10 * Math.sin(k * Math.PI)} fill="none" stroke={out ? C.paper : C.lemon} strokeWidth={5} opacity={0.9} />;
          })}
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
            {i === n - 1 && <text x={0} y={100} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={26} fill={C.paper}>{el.date ?? '15 March 2004'}</text>}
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

    /** Putting green with one sloping patch. ball 0..1 = position along the putt path (miss, then curl back). */
    case 'x002_golf': {
      const b = c01(K(el.ball, 0));
      // path: start (-420,60) -> past the hole (300,-10) -> over the patch (330,-110) -> curls toward hole (240,-40)
      const P: [number, number][] = [[-420, 60], [0, 20], [300, -10], [360, -90], [280, -70]];
      const seg = b * (P.length - 1);
      const i = Math.min(P.length - 2, Math.floor(seg));
      const u = ez(seg - i);
      const bx = P[i][0] + (P[i + 1][0] - P[i][0]) * u;
      const by = P[i][1] + (P[i + 1][1] - P[i][1]) * u;
      return S(
        <g>
          <ellipse rx={620} ry={210} fill={mix(C.aqua, C.deep, 0.45)} />
          <ellipse rx={600} ry={196} fill={mix(C.aqua, C.deep, 0.3)} />
          <ellipse cx={340} cy={-90} rx={120} ry={50} fill={mix(C.aqua, C.deep, 0.15)} />
          {[0, 1, 2].map((k) => <path key={k} d={`M${300 + k * 24},-120 q20,20 -10,48`} stroke={C.paper} strokeWidth={3} fill="none" opacity={0.35} />)}
          <ellipse cx={230} cy={-50} rx={22} ry={10} fill={C.deep} />
          <line x1={230} y1={-50} x2={230} y2={-170} stroke={C.paper} strokeWidth={5} />
          <path d="M230,-170 l60,16 l-60,16Z" fill={C.flamingo} />
          <circle cx={bx} cy={by} r={13} fill={C.paper} />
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

    /** Apep the serpent: flat Ink curve that coils (k 0..1) around a small Sun; straighten 0..1. */
    case 'x002_serpent': {
      // Apep, the serpent of chaos, and the Sun god (S04). k 0..1: the serpent slithers in from the left along a wavy path
      // and coils round the Sun (follow-the-leader: every body point follows the head's path, so it really slithers).
      // bite 0..1: the head turns to the Sun, the jaws open and the Sun dims. st 0..1: serpent and Sun shrink into the
      // centre and fade (the asteroid named after Apep appears there). egypt 0..1: two pyramids fade in at the bottom left.
      // No eyes or face: props never get faces.
      const k = ez(c01(K(el.k, 1)));
      const bite = ez(c01(K(el.bite, 0)));
      const st = ez(c01(K(el.straighten, 0)));
      const eg = ez(c01(K(el.egypt, 0)));
      const R = 190, TILT = 0.62, A = 900, L = 1150;
      const SEND = A + Math.PI * 2 * R * 1.12;
      const P = (q: number): [number, number] => {
        if (q < A) {
          const f = q / A;
          return [-1100 + 1100 * f, R * TILT + 55 * Math.sin(q / 70 + t * 2.2) * (1 - f ** 3)];
        }
        const th = Math.PI / 2 - (q - A) / R;
        const rr = R - 18 * c01((q - A) / 1100);
        return [Math.cos(th) * rr, Math.sin(th) * rr * TILT];
      };
      const head = k * SEND;
      const N = 70;
      const pts = Array.from({ length: N + 1 }, (_, i) => P(head - L * (1 - i / N))).map(([x, y]) => [x * (1 - st), y * (1 - st)] as [number, number]);
      const [hx, hy] = pts[N];
      const [px, py] = pts[N - 2];
      let ang = Math.atan2(hy - py, hx - px);
      const toSun = Math.atan2(-hy, -hx);
      let dA = toSun - ang; while (dA > Math.PI) dA -= 2 * Math.PI; while (dA < -Math.PI) dA += 2 * Math.PI;
      ang += dA * bite;
      const jaw = 0.5 * bite + 0.06 * Math.sin(t * 5) * (1 - bite);
      const tongue = (Math.sin(t * 7) > 0.3 ? 1 : 0) * (1 - bite);
      const sunR = 70 * (1 - 0.22 * bite) * (1 - st);
      const sunO = (1 - 0.5 * bite) * (1 - st);
      const fade = 1 - st;
      const segs: React.ReactNode[] = [];
      for (let i = 0; i < N; i++) {
        const w = (10 + 34 * (i / N) ** 0.7) * (1 - 0.5 * st);
        const [x1, y1] = pts[i], [x2, y2] = pts[i + 1];
        segs.push(<line key={'o' + i} x1={x1} y1={y1} x2={x2} y2={y2} stroke={C.ink} strokeWidth={w + 8} strokeLinecap="round" />);
      }
      for (let i = 0; i < N; i++) {
        const w = (10 + 34 * (i / N) ** 0.7) * (1 - 0.5 * st);
        const [x1, y1] = pts[i], [x2, y2] = pts[i + 1];
        const band = i % 6 === 0;
        segs.push(<line key={'b' + i} x1={x1} y1={y1} x2={x2} y2={y2} stroke={band ? C.tangerine : mix(C.grape, C.paper, 0.12 * (i / N))} strokeWidth={w} strokeLinecap="round" />);
      }
      const rays = Array.from({ length: 12 }, (_, i) => {
        const a = (i / 12) * Math.PI * 2 + t * 0.15;
        return <line key={i} x1={Math.cos(a) * sunR * 1.25} y1={Math.sin(a) * sunR * 1.25} x2={Math.cos(a) * sunR * 1.6} y2={Math.sin(a) * sunR * 1.6}
          stroke={C.lemon} strokeWidth={8} strokeLinecap="round" opacity={0.8 * sunO} />;
      });
      const pyr = (x: number, h: number) => <path d={`M${x - h},360 L${x},${360 - h} L${x + h},360 Z`} fill={mix(C.tangerine, C.deep, 0.55)} opacity={0.85 * eg} />;
      return S(
        <g>
          {pyr(-640, 120)}{pyr(-470, 80)}
          <defs><radialGradient id="x002sunglow"><stop offset="0.35" stopColor={C.lemon} stopOpacity={0.35} /><stop offset="1" stopColor={C.lemon} stopOpacity={0} /></radialGradient></defs>
          <circle r={sunR * 2.4} fill="url(#x002sunglow)" opacity={sunO} />
          {rays}
          <circle r={sunR} fill={mix(C.lemon, C.tangerine, 0.4 * bite)} opacity={Math.min(1, sunO + 0.25 * (1 - st))} />
          <g opacity={fade}>
            {segs}
            <g transform={`translate(${hx},${hy}) rotate(${(ang * 180) / Math.PI}) scale(${1 - 0.5 * st})`}>
              {tongue > 0 && <path d="M40,0 L70,0 L80,-8 M70,0 L80,8" stroke={C.red} strokeWidth={4} fill="none" strokeLinecap="round" />}
              <g transform={`rotate(${-jaw * 40})`}><path d="M-22,-4 Q10,-30 46,-6 L46,0 L-22,0 Z" fill={C.grape} stroke={C.ink} strokeWidth={5} strokeLinejoin="round" /></g>
              <g transform={`rotate(${jaw * 40})`}><path d="M-22,4 Q10,26 42,6 L42,0 L-22,0 Z" fill={mix(C.grape, C.deep, 0.25)} stroke={C.ink} strokeWidth={5} strokeLinejoin="round" /></g>
            </g>
          </g>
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

for (const type of ["x002_rock", "x002_tube", "x002_keyhole", "x002_torino", "x002_elevator", "x002_dish", "x002_plates", "x002_golf", "x002_craft", "x002_serpent", "x002_dots"])
  registerElement(type, drawX002);

// ---------------------------------------------------------------- more video 002 props (draft 4 scenes)

const deg = (a: number) => (a * Math.PI) / 180;
const txt = (s: string, x: number, y: number, size = 34, fill: string = C.paper, anchor: 'middle' | 'start' | 'end' = 'middle', o = 1) => (
  <text x={x} y={y} textAnchor={anchor} fontFamily="Inter" fontWeight={600} fontSize={size} fill={fill} opacity={o}>{s}</text>
);

/** Rough flat world map (equirectangular). Continents are simplified on purpose ("approximate" caption in the scene). */
const LAND: [number, number][][] = [
  [[-168, 66], [-140, 70], [-95, 72], [-80, 63], [-60, 55], [-52, 47], [-66, 44], [-75, 35], [-81, 25], [-97, 26], [-97, 18], [-87, 15], [-83, 9], [-79, 8], [-92, 15], [-105, 20], [-117, 32], [-124, 40], [-125, 49], [-135, 58], [-150, 60], [-165, 60]],
  [[-55, 60], [-45, 60], [-20, 70], [-25, 82], [-60, 82], [-72, 77]],
  [[-80, 9], [-72, 12], [-60, 10], [-50, 0], [-35, -6], [-39, -14], [-48, -26], [-58, -38], [-66, -55], [-74, -50], [-72, -30], [-71, -18], [-81, -5]],
  [[-10, 36], [-9, 43], [-2, 44], [-5, 48], [2, 51], [8, 54], [10, 58], [5, 62], [15, 69], [28, 71], [40, 66], [30, 60], [30, 46], [40, 42], [28, 41], [23, 36], [15, 40], [12, 44], [8, 44], [3, 42], [-5, 36]],
  [[-17, 21], [-16, 12], [-8, 4], [5, 5], [9, 3], [12, -6], [13, -17], [18, -34], [26, -34], [33, -26], [40, -15], [40, -5], [51, 11], [43, 12], [32, 30], [20, 32], [10, 37], [-5, 36], [-10, 30]],
  [[28, 41], [36, 36], [35, 30], [43, 13], [55, 17], [58, 23], [50, 30], [57, 26], [67, 24], [73, 20], [77, 8], [80, 15], [88, 22], [94, 16], [98, 8], [104, 1], [103, 10], [109, 12], [108, 21], [118, 24], [122, 31], [120, 40], [129, 35], [130, 43], [142, 47], [141, 53], [156, 51], [163, 60], [180, 66], [180, 72], [140, 73], [110, 77], [80, 73], [68, 69], [60, 68], [50, 68], [40, 66], [30, 60], [30, 46], [40, 42]],
  [[114, -22], [122, -18], [130, -12], [137, -12], [142, -11], [146, -19], [153, -27], [150, -37], [140, -38], [131, -31], [115, -34]],
  [[95, 5], [106, -6], [120, -9], [141, -3], [150, -6], [140, -8], [118, -4], [104, 2]],
  [[130, 31], [136, 34], [141, 41], [140, 36], [133, 33]],
];

/** Elongated Earth-orbit-style ellipse with the Sun at one focus. a, e in px / ratio; returns point at true anomaly v. */
const conic = (a: number, e: number, v: number) => {
  const r = (a * (1 - e * e)) / (1 + e * Math.cos(v));
  return [r * Math.cos(v), -r * Math.sin(v)] as [number, number];
};

export function drawX002b(el: El, p: number, t: number, lt: number, sceneSec: number): React.ReactNode | undefined {
  const K = (v: any, fb = 0) => kf(v, p, fb);
  switch (el.t) {
    /** Generic lattice tower (no logo, no real building): h = height in px, base at (0,0). grow 0..1 draws it up. */
    case 'x002_tower': {
      const h = el.h ?? 330;
      const g = el.grow === undefined ? ez(lt / 0.9) : c01(K(el.grow, 1));
      const b = h * 0.36;
      const leg = (sx: number) => `M${sx * b / 2},0 Q${sx * b * 0.16},${-h * 0.45} ${sx * 6},${-h}`;
      const braces = Array.from({ length: 7 }, (_, i) => {
        const y = -h * (0.1 + i * 0.12);
        const u = -y / h;
        const half = (b / 2) * Math.pow(1 - u, 1.6) + 6;
        return <line key={i} x1={-half} y1={y} x2={half} y2={y} stroke={C.paper} strokeWidth={3} opacity={0.7} />;
      });
      return S(
        <g transform={`scale(1,${g})`} opacity={0.4 + 0.6 * g}>
          <path d={leg(-1)} fill="none" stroke={C.paper} strokeWidth={7} strokeLinecap="round" />
          <path d={leg(1)} fill="none" stroke={C.paper} strokeWidth={7} strokeLinecap="round" />
          <path d={`M${-b * 0.36},${-h * 0.1} Q0,${-h * 0.2} ${b * 0.36},${-h * 0.1}`} fill="none" stroke={C.paper} strokeWidth={5} />
          {braces}
          <line x1={0} y1={-h} x2={0} y2={-h - 24} stroke={C.paper} strokeWidth={4} />
        </g>,
      );
    }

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

    /** Observatory on a hill: dome with a slit (opens with `open` 0..1), base, hill. */
    case 'x002_dome': {
      const s = (el.s ?? 100) / 100;
      const op = c01(K(el.open, 1));
      return S(
        <g transform={`scale(${s})`}>
          <ellipse cx={0} cy={130} rx={420} ry={110} fill={mix(C.grid, C.deep, 0.3)} />
          <rect x={-110} y={-10} width={220} height={120} fill={C.paper} />
          <rect x={-110} y={60} width={220} height={50} fill={mix(C.paper, C.deep, 0.25)} />
          <path d="M-120,-10 A120,120 0 0 1 120,-10Z" fill={C.paper} />
          <path d="M-120,-10 A120,120 0 0 1 -20,-128 L-20,-10Z" fill={mix(C.paper, C.deep, 0.15)} />
          <rect x={-14} y={-128} width={28 * op + 2} height={118} fill={C.navy} />
          <rect x={-40} y={40} width={30} height={70} rx={4} fill={C.grid} />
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
      const a = el.dir ?? 200;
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

    /**
     * Drift chart: how far sunlight moves the rock, year by year (2020 -> 2068), against the keyhole width.
     * k 0..1 draws the curve; the dashed line marks "keyhole: less than 1 km". w, h: plot size.
     */
    case 'x002_drift': {
      const w = el.w ?? 900;
      const h = el.h ?? 460;
      const k = c01(K(el.k, 0));
      const g = ez(lt / 0.7);
      const yKey = -h * 0.42;
      const pts: string[] = [];
      for (let i = 0; i <= 60 * k; i++) {
        const u = i / 60;
        pts.push(`${(-w / 2 + u * w).toFixed(1)},${(h / 2 - u * u * h * 0.95).toFixed(1)}`);
      }
      return S(
        <g opacity={g}>
          <line x1={-w / 2} y1={h / 2} x2={w / 2} y2={h / 2} stroke={C.paper} strokeWidth={4} />
          <line x1={-w / 2} y1={h / 2} x2={-w / 2} y2={-h / 2} stroke={C.paper} strokeWidth={4} />
          <line x1={-w / 2} y1={yKey} x2={w / 2} y2={yKey} stroke={C.lemon} strokeWidth={4} strokeDasharray="14 12" />
          {txt('Keyhole: Less Than 1 km', w / 2, yKey - 16, 30, C.lemon, 'end')}
          {txt('2020', -w / 2, h / 2 + 42, 30)}
          {txt('2068', w / 2, h / 2 + 42, 30)}
          {txt('Drift', -w / 2 - 20, -h / 2 + 10, 30, C.paper, 'end')}
          {pts.length > 1 && <polyline points={pts.join(' ')} fill="none" stroke={C.flamingo} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" />}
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

    /**
     * Flat world map, w px wide. zones: [{lon, lat, rx, ry, color, on}] glowing patches, `on` = keyframes 0..1.
     * marks: [{lon, lat, label, on}] pins. dim: [{lon, lat, rx, ry, on}] darkened areas.
     */
    case 'x002_map': {
      const w = el.w ?? 1200;
      const sx = w / 360;
      const P = (lon: number, lat: number) => [lon * sx, -lat * sx] as [number, number];
      const g = ez(lt / 0.8);
      const zone = (z: any, i: number, dark = false) => {
        const o = c01(kf(z.on ?? 1, p, 1));
        if (o <= 0) return null;
        const [x, y] = P(z.lon, z.lat);
        return <ellipse key={(dark ? 'd' : 'z') + i} cx={x} cy={y} rx={z.rx * sx} ry={z.ry * sx} fill={dark ? C.deep : col(z.color ?? 'lemon')} opacity={(dark ? 0.6 : 0.42 + 0.06 * Math.sin(t * 2 + i)) * o} />;
      };
      return S(
        <g opacity={g}>
          <rect x={-w / 2} y={-w / 4} width={w} height={w / 2} rx={24} fill={mix(C.cobalt, C.deep, 0.55)} />
          {LAND.map((poly, i) => <polygon key={i} points={poly.map(([lo, la]) => P(lo, la).map((v) => v.toFixed(1)).join(',')).join(' ')} fill={mix(C.aqua, C.deep, 0.2)} />)}
          {(el.zones ?? []).map((z: any, i: number) => zone(z, i))}
          {(el.dim ?? []).map((z: any, i: number) => zone(z, i, true))}
          {(el.marks ?? []).map((m: any, i: number) => {
            const o = c01(kf(m.on ?? 1, p, 1));
            if (o <= 0) return null;
            const [x, y] = P(m.lon, m.lat);
            return (
              <g key={'m' + i} opacity={o} transform={`translate(${x},${y - (1 - ez(o)) * 30})`}>
                <circle r={11} fill={C.flamingo} stroke={C.paper} strokeWidth={4} />
                {m.label && txt(m.label, m.dx ?? 0, m.dy ?? -26, 30, C.paper)}
              </g>
            );
          })}
        </g>,
      );
    }

    /**
     * Odds chart (S58): the 2024 YR4 impact odds rising to 3.1% then falling near 0; ghost = the Apophis 2004 curve shape.
     * k 0..1 draws the YR4 line; ghost 0..1.
     */
    case 'x002_odds': {
      const w = el.w ?? 900;
      const h = el.h ?? 420;
      const k = c01(K(el.k, 0));
      const ghost = c01(K(el.ghost, 0));
      const g = ez(lt / 0.7);
      const curve = (peak: number, n: number) => {
        const out: string[] = [];
        for (let i = 0; i <= 60 * n; i++) {
          const u = i / 60;
          const v = u < 0.62 ? Math.pow(u / 0.62, 1.8) : Math.max(0.02, 1 - Math.pow((u - 0.62) / 0.2, 0.8));
          out.push(`${(-w / 2 + u * w).toFixed(1)},${(h / 2 - v * peak * h).toFixed(1)}`);
        }
        return out.join(' ');
      };
      const yPeak = h / 2 - 0.9 * h;
      return S(
        <g opacity={g}>
          <line x1={-w / 2} y1={h / 2} x2={w / 2} y2={h / 2} stroke={C.paper} strokeWidth={4} />
          <line x1={-w / 2} y1={h / 2} x2={-w / 2} y2={-h / 2} stroke={C.paper} strokeWidth={4} />
          {txt('Chance of Impact', -w / 2, -h / 2 - 22, 30, C.paper, 'start')}
          {txt('Time', w / 2, h / 2 + 42, 30, C.paper, 'end')}
          {ghost > 0 && <polyline points={curve(0.75, 1)} fill="none" stroke={C.paper} strokeWidth={6} strokeDasharray="10 12" opacity={0.45 * ghost} />}
          {ghost > 0 && txt('Apophis, 2004', w * 0.19, h / 2 - 0.75 * h + 6, 28, C.paper, 'start', 0.7 * ghost)}
          {k > 0 && <polyline points={curve(0.9, k)} fill="none" stroke={C.flamingo} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" />}
          {k > 0.58 && txt('3.1%', -w / 2 + 0.62 * w, yPeak - 20, 40, C.flamingo, 'middle', ez((k - 0.58) / 0.04))}
        </g>,
      );
    }

    /**
     * Asteroid with a small moon (S59): the moon circles at R; hit (progress) sends a craft into it,
     * after which the orbit is drawn a little smaller. s = scale.
     */
    case 'x002_moonlet': {
      const s = (el.s ?? 100) / 100;
      const hitAt = el.hitAt ?? 0.5;
      const hit = p >= hitAt;
      const R0 = 230;
      const R1 = 205;
      const shrink = ez((p - hitAt) / 0.08);
      const R = R0 + (R1 - R0) * (hit ? shrink : 0);
      const a = t * 0.9;
      const mx = Math.cos(a) * R;
      const my = Math.sin(a) * R * 0.4;
      // craft flies in from the right during the 0.1 before hitAt, aimed at where the moon will be
      const fa = hitAt * sceneSec;
      const tHit = (t - (p * sceneSec - fa));
      const hx = Math.cos(tHit * 0.9) * R0;
      const hy = Math.sin(tHit * 0.9) * R0 * 0.4;
      const u = c01((p - (hitAt - 0.1)) / 0.1);
      const cx = hx + (1 - u) * 900;
      const cy = hy - (1 - u) * 380;
      const flash = hit ? 1 - c01((p - hitAt) / 0.05) : 0;
      const body = (
        <g key="body">
          <path d={lumpy(120, 100, 8)} fill={ROCK_SHADE} transform="translate(-6,6)" />
          <path d={lumpy(118, 98, 8)} fill={ROCK} />
        </g>
      );
      const moon = <circle key="moon" cx={mx} cy={my} r={32} fill={ROCK_LIT} />;
      return S(
        <g transform={`scale(${s})`}>
          <ellipse rx={R0} ry={R0 * 0.4} fill="none" stroke={C.paper} strokeWidth={3} strokeDasharray="8 10" opacity={hit ? 0.25 * (1 - shrink) : 0.4} />
          {hit && <ellipse rx={R1} ry={R1 * 0.4} fill="none" stroke={C.aqua} strokeWidth={4} strokeDasharray="8 10" opacity={0.7 * shrink} />}
          {my < 0 ? [moon, body] : [body, moon]}
          {u > 0 && u < 1 && (
            <g transform={`translate(${cx},${cy})`}>
              <rect x={-14} y={-10} width={28} height={20} fill={C.paper} />
              <rect x={-44} y={-5} width={28} height={10} fill={C.cobalt} />
              <rect x={16} y={-5} width={28} height={10} fill={C.cobalt} />
            </g>
          )}
          {flash > 0 && <circle cx={hx} cy={hy} r={30 + 90 * (1 - flash)} fill={C.lemon} opacity={flash} />}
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

for (const type of ['x002_tower', 'x002_system', 'x002_ball', 'x002_dome', 'x002_field', 'x002_fan', 'x002_plane', 'x002_heat', 'x002_drift', 'x002_dipper', 'x002_map', 'x002_odds', 'x002_moonlet', 'x002_list', 'x002_star', 'x002_meter', 'x002_hurricane', 'x002_cloud'])
  registerElement(type, drawX002b);
