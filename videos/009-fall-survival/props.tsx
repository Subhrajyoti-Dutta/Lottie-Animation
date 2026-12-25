// Video 009's own props ("Why You Could Survive the Worst Fall, but Die From a Tiny One").
// Each prop acts out one idea and takes keyframed values so make_scenes.py can land the action on
// the narrator's word. Flat shapes, palette colours, light from the top right, no faces on props, no blur.
//
// el = the element from scenes.json (x, y, opacity, at, until are handled by the engine),
// p = scene progress 0..1 (kf(value, p, default) for keyframed values), t = video seconds,
// lt = seconds since the element appeared, sceneSec = scene length in seconds. Drawn centred on (0, 0).
import React from 'react';
import './places';
import '../../shared/engine/skies';
import { registerElement } from '../../shared/engine/registry';
import { kf, step } from '../../shared/engine/kf';
import { C, col } from '../../shared/brand/palette';
import { S, c01, ez, rnd, mix } from '../../shared/engine/props';

const R = registerElement;
const K = (v: any, p: number, fb = 0) => kf(v, p, fb);
const STONE = '#C9CCDA';
const STONE_D = '#8F95B2';
const SNOW = '#EEF2FA';
const SNOW_D = '#C8D2E8';
const LEAF = '#2BB673';
const LEAF_D = '#1B8A55';
const WOOD = '#B9763C';
const WOOD_D = '#8A5428';
const LEATHER = '#8A5428';
const XRAY = '#2B3D7A';
const FONT = { fontFamily: 'Fredoka', fontWeight: 600 } as const;
const BODY = { fontFamily: 'Inter', fontWeight: 600 } as const;
const T = (s: string, x: number, y: number, size: number, fill: string = C.paper, anchor: 'middle' | 'start' | 'end' = 'middle', o = 1) => (
  <text x={x} y={y} textAnchor={anchor} fontSize={size} fill={fill} opacity={o} {...FONT}>{s}</text>
);

/** Integral of a keyframed speed multiplier over the scene so far, in seconds (for things that slow down smoothly). */
export const travelled = (m: any, p: number, sceneSec: number) => {
  if (m === undefined || typeof m === 'number') return (m ?? 1) * p * sceneSec;
  const n = 48; let s = 0;
  for (let i = 0; i < n; i++) s += kf(m, ((i + 0.5) / n) * p, 1);
  return (s / n) * p * sceneSec;
};

const cloudPath = (w: number) => {
  const h = w * 0.42;
  return `M${-w / 2},${h * 0.3} C${-w / 2},${-h * 0.1} ${-w * 0.32},${-h * 0.22} ${-w * 0.2},${-h * 0.12} C${-w * 0.16},${-h * 0.62} ${w * 0.18},${-h * 0.7} ${w * 0.2},${-h * 0.2}
    C${w * 0.36},${-h * 0.36} ${w / 2},${-h * 0.1} ${w / 2},${h * 0.3} Z`;
};

// ---------------------------------------------------------------- sky and ground

/** Clouds streaming up past a faller. v = px per second (video clock, so carried copies never jump);
 *  m = keyframed speed multiplier (1 = full speed, 0 = stopped), o = opacity, n = number of clouds. */
R('x009_clouds', (el, p, t, lt, sceneSec) => {
  const v = el.v ?? 900;
  const n = el.n ?? 7;
  const W = 2300; const H = 1500;
  const off = v * (t - p * sceneSec) + v * travelled(el.m, p, sceneSec);
  return S(
    <g opacity={K(el.o, p, 1)}>
      {Array.from({ length: n }, (_, i) => {
        const w = 260 + rnd(i, 2) * 320;
        const x = -W / 2 + ((i + 0.5) / n) * W + (rnd(i, 4) - 0.5) * 180;
        const sp = 0.7 + rnd(i, 5) * 0.6;
        const y = H / 2 - ((((off * sp + rnd(i, 6) * H) % H) + H) % H);
        const o = 0.25 + rnd(i, 7) * 0.35;
        return (
          <g key={i} transform={`translate(${x},${y})`} opacity={o}>
            <path d={cloudPath(w)} fill={C.paper} />
            <path d={cloudPath(w)} fill={SNOW_D} transform={`translate(${-w * 0.04},${w * 0.05}) scale(0.92)`} opacity={0.35} />
          </g>
        );
      })}
    </g>,
  );
});

/** A slope or snowy ground mound. w, h; kind 'snow' (default) or 'grass'; puff = 0..1 snow puff. tilt = degrees. */
R('x009_ground', (el, p, t, lt) => {
  const w = el.w ?? 1400; const h = el.h ?? 260;
  const snow = (el.kind ?? 'snow') === 'snow';
  const puff = K(el.puff, p, 0);
  return S(
    <g transform={`rotate(${K(el.tilt, p, 0)})`}>
      <path d={`M${-w / 2},${h} L${-w / 2},${h * 0.15} C${-w * 0.25},${-h * 0.15} ${w * 0.2},${-h * 0.12} ${w / 2},${h * 0.1} L${w / 2},${h} Z`} fill={snow ? SNOW : LEAF_D} />
      <path d={`M${-w / 2},${h * 0.15} C${-w * 0.25},${-h * 0.15} ${w * 0.2},${-h * 0.12} ${w / 2},${h * 0.1} L${w / 2},${h * 0.22} C${w * 0.2},${0} ${-w * 0.25},${-h * 0.02} ${-w / 2},${h * 0.27} Z`}
        fill={snow ? '#FFFFFF' : LEAF} opacity={0.8} />
      {puff > 0 && puff < 1 && [0, 1, 2, 3, 4].map((i) => (
        <circle key={i} cx={(i - 2) * 60 * (0.5 + puff)} cy={-20 - puff * 60 * (0.6 + rnd(i, 3))} r={40 * (1 - puff) + 10} fill={snow ? '#FFFFFF' : C.paper} opacity={0.8 * (1 - puff)} />
      ))}
    </g>,
  );
});

/** A rocky ledge (Ollie steps off it). w, h. */
R('x009_cliff', (el) => {
  const w = el.w ?? 560; const h = el.h ?? 900;
  return S(
    <g>
      <path d={`M${-w / 2},0 L${w / 2},0 L${w / 2 - 30},${h * 0.3} L${w / 2 + 10},${h * 0.55} L${w / 2 - 50},${h} L${-w / 2},${h} Z`} fill={STONE_D} />
      <path d={`M${-w / 2},0 L${w / 2},0 L${w / 2 - 30},${h * 0.3} L${w / 2 - 70},${h * 0.32} L${w / 2 - 50},${18} L${-w / 2},18 Z`} fill={STONE} />
      <path d={`M${-w / 2 + 80},${h * 0.45} l60,-30 M${w / 2 - 180},${h * 0.62} l-50,40`} stroke={C.navy} strokeWidth={6} strokeLinecap="round" opacity={0.35} />
    </g>,
  );
});

/** Pine trees in a row. n, w (spacing), s (size), bend = keyframed 0..1 (branches dip and snap in turn), snow caps. */
R('x009_pines', (el, p) => {
  const n = el.n ?? 5; const gap = el.gap ?? 260; const s = (el.s ?? 100) / 100;
  const bend = K(el.bend, p, 0);
  return S(
    <g>
      {Array.from({ length: n }, (_, i) => {
        const x = (i - (n - 1) / 2) * gap;
        const sc = s * (0.8 + rnd(i, 3) * 0.4);
        const b = c01(bend * n - i) * (i % 2 ? -1 : 1);
        return (
          <g key={i} transform={`translate(${x},0) scale(${sc})`}>
            <rect x={-12} y={-60} width={24} height={60} fill={WOOD_D} />
            {[0, 1, 2].map((k) => {
              const y = -60 - k * 70;
              const ww = 120 - k * 30;
              const dip = Math.abs(b) > 0 && k === 1 ? 18 * Math.sin(Math.min(1, Math.abs(b)) * Math.PI) : 0;
              return (
                <g key={k}>
                  <path d={`M${-ww},${y + dip} L0,${y - 120} L${ww},${y - dip * 0.3} Z`} fill={LEAF_D} />
                  <path d={`M0,${y - 120} L${ww},${y - dip * 0.3} L${ww * 0.3},${y}  Z`} fill={LEAF} />
                  <path d={`M${-ww * 0.45},${y - 66} L0,${y - 120} L${ww * 0.45},${y - 66} L${ww * 0.2},${y - 58} L0,${y - 72} L${-ww * 0.2},${y - 58} Z`} fill={SNOW} />
                </g>
              );
            })}
          </g>
        );
      })}
    </g>,
  );
});

/** Round treetops of a rainforest canopy, seen from the side. w, n, sink = 0..1 (a gap opens in the middle as she sinks in). */
R('x009_canopy', (el, p, t) => {
  const w = el.w ?? 2200; const n = el.n ?? 14;
  const sink = K(el.sink, p, 0);
  return S(
    <g>
      {el.base !== false && <rect x={-w / 2} y={60} width={w} height={700} fill={LEAF_D} />}
      {Array.from({ length: n }, (_, i) => {
        const x = -w / 2 + (i + 0.5) * (w / n);
        const r = 110 + rnd(i, 2) * 60;
        const mid = Math.abs(x) < 180 ? sink * 40 : 0;
        const sway = Math.sin(t * 0.8 + i) * 4;
        return (
          <g key={i} transform={`translate(${x + sway},${40 + rnd(i, 4) * 50 + mid})`}>
            <circle r={r} fill={LEAF_D} />
            <circle r={r * 0.82} cx={r * 0.12} cy={-r * 0.12} fill={LEAF} />
            <circle r={r * 0.3} cx={r * 0.35} cy={-r * 0.4} fill="#5CD69A" opacity={0.7} />
          </g>
        );
      })}
    </g>,
  );
});

// ---------------------------------------------------------------- the speed gauge (motif)

/** Speedometer. v = keyframed km/h, max (240), lock = show the red 200 mark, label under the number, s = size. ghost = a faint second needle at that speed. */
R('x009_gauge', (el, p, t) => {
  const s = (el.s ?? 100) / 100;
  const max = el.max ?? 240;
  const v = Math.max(0, K(el.v, p, 0));
  const jit = v > 1 ? Math.sin(t * 23) * 0.6 : 0;
  const ang = (x: number) => -210 + (Math.min(x, max) / max) * 240; // degrees, 0 at the bottom left
  const R0 = 150;
  const pt = (a: number, r: number) => [Math.cos((a * Math.PI) / 180) * r, Math.sin((a * Math.PI) / 180) * r];
  const arc = (a0: number, a1: number, r: number) => {
    const [x0, y0] = pt(a0, r); const [x1, y1] = pt(a1, r);
    return `M${x0},${y0} A${r},${r} 0 ${a1 - a0 > 180 ? 1 : 0} 1 ${x1},${y1}`;
  };
  const ghost = el.ghost;
  const [nx, ny] = pt(ang(v) + jit, R0 - 34);
  return S(
    <g transform={`scale(${s})`}>
      <circle r={R0 + 26} fill={C.ink} stroke={C.paper} strokeWidth={6} />
      <path d={arc(-210, 30, R0)} stroke={C.grid} strokeWidth={22} fill="none" strokeLinecap="round" />
      <path d={arc(-210, ang(v), R0)} stroke={v >= 195 ? C.red : C.aqua} strokeWidth={22} fill="none" strokeLinecap="round" />
      {el.lock !== false && <path d={arc(ang(200) - 1.5, ang(200) + 1.5, R0)} stroke={C.lemon} strokeWidth={40} fill="none" />}
      {Array.from({ length: 7 }, (_, i) => {
        const a = ang((i * max) / 6);
        const [x0, y0] = pt(a, R0 - 26); const [x1, y1] = pt(a, R0 - 40);
        return <line key={i} x1={x0} y1={y0} x2={x1} y2={y1} stroke={C.paper} strokeWidth={5} strokeLinecap="round" opacity={0.6} />;
      })}
      {ghost !== undefined && (() => { const [gx, gy] = pt(ang(ghost), R0 - 34); return <line x1={0} y1={0} x2={gx} y2={gy} stroke={C.paper} strokeWidth={10} strokeLinecap="round" opacity={0.25} />; })()}
      <line x1={0} y1={0} x2={nx} y2={ny} stroke={C.flamingo} strokeWidth={12} strokeLinecap="round" />
      <circle r={18} fill={C.paper} />
      {T(String(Math.round(v)), 0, 92, 64, C.paper)}
      {T(el.label ?? 'km/h', 0, 132, 30, C.paper, 'middle', 0.7)}
    </g>,
  );
});

/** Speed-against-time chart. w, h; draw = 0..1 (how much of the line is drawn); kind 'line' (no air), 'curve' (with air), 'both';
 *  bend = 0..1 morphs the straight line into the curve; marks = [{f: 0..1 along time, label, at: 0..1 progress}]; vline = {f, label, at}. */
R('x009_curve', (el, p) => {
  const w = el.w ?? 1100; const h = el.h ?? 560;
  const draw = c01(K(el.draw, p, 1));
  const bend = c01(K(el.bend, p, el.kind === 'line' ? 0 : 1));
  const term = 0.62; // terminal speed height (fraction of h)
  const N = 80;
  const f = (x: number) => {
    const straight = x * 1.6;
    const curved = term * Math.tanh(x * 3.2);
    return straight + (curved - straight) * bend;
  };
  const pts = Array.from({ length: N + 1 }, (_, i) => i / N).filter((x) => x <= draw + 1e-6);
  const path = pts.map((x, i) => `${i ? 'L' : 'M'}${-w / 2 + x * w},${h / 2 - Math.min(1.06, f(x)) * h}`).join(' ');
  const marks: any[] = el.marks ?? [];
  return S(
    <g>
      <line x1={-w / 2} y1={h / 2} x2={w / 2 + 30} y2={h / 2} stroke={C.paper} strokeWidth={5} strokeLinecap="round" />
      <line x1={-w / 2} y1={h / 2} x2={-w / 2} y2={-h / 2 - 30} stroke={C.paper} strokeWidth={5} strokeLinecap="round" />
      {T(el.ylabel ?? 'Speed', -w / 2 + 14, -h / 2 - 46, 34, C.paper, 'start', 0.8)}
      {T(el.xlabel ?? 'Time', w / 2 + 20, h / 2 + 52, 34, C.paper, 'end', 0.8)}
      {bend > 0.5 && el.termLabel !== false && (
        <g opacity={ez((bend - 0.5) / 0.4)}>
          <line x1={-w / 2} y1={h / 2 - term * h} x2={w / 2} y2={h / 2 - term * h} stroke={C.lemon} strokeWidth={4} strokeDasharray="14 12" />
          {T(el.termLabel ?? '200 km/h', w / 2, h / 2 - term * h - 18, 32, C.lemon, 'end')}
        </g>
      )}
      <path d={path} stroke={C.flamingo} strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" />
      {marks.map((m, i) => {
        const g = ez((p - (m.at ?? 0)) * 8);
        if (g <= 0) return null;
        const x = -w / 2 + m.f * w; const y = h / 2 - f(m.f) * h;
        return (
          <g key={i} opacity={g}>
            <circle cx={x} cy={y} r={14} fill={C.lemon} stroke={C.ink} strokeWidth={4} />
            <line x1={x} y1={y + 18} x2={x} y2={h / 2} stroke={C.lemon} strokeWidth={3} strokeDasharray="6 8" />
            {T(m.label, x + (m.dx ?? 0), y + (m.dy ?? -36), 32, C.paper)}
          </g>
        );
      })}
      {el.vline && (() => {
        const g = ez((p - (el.vline.at ?? 0)) * 6);
        const x = -w / 2 + el.vline.f * w;
        return (
          <g opacity={g}>
            <line x1={x} y1={h / 2} x2={x} y2={h / 2 - (h * 0.95) * g} stroke={C.aqua} strokeWidth={6} strokeDasharray="16 12" />
            {T(el.vline.label, x, -h / 2 - 20, 34, C.aqua)}
          </g>
        );
      })()}
    </g>,
  );
});

/** Wavy air lines streaming up past a faller (air pushing back). o = keyframed opacity, w = spread. */
R('x009_air', (el, p, t) => {
  const o = K(el.o, p, 1); const w = el.w ?? 360;
  return S(
    <g opacity={o}>
      {Array.from({ length: 6 }, (_, i) => {
        const x = (i - 2.5) * (w / 5);
        const ph = ((t * 1.6 + rnd(i, 2)) % 1);
        const y0 = 220 - ph * 520;
        let d = `M${x},${y0}`;
        for (let k = 1; k <= 8; k++) d += ` L${x + Math.sin(k * 1.3 + t * 6 + i) * 10},${y0 - k * 22}`;
        return <path key={i} d={d} stroke={C.paper} strokeWidth={5} fill="none" strokeLinecap="round" opacity={Math.sin(ph * Math.PI) * 0.7} />;
      })}
    </g>,
  );
});

// ---------------------------------------------------------------- rooms and things at home

/** Living room set: back wall skirting line, sofa (left), floor lamp (right) with warm glow, window. w; glow = 0..1. */
R('x009_room', (el, p, t) => {
  const w = el.w ?? 1800;
  const glow = K(el.glow, p, 0.6);
  return S(
    <g>
      <rect x={-w / 2} y={-560} width={w} height={560} fill={C.grid} opacity={0.55} rx={26} />
      <rect x={-w / 2} y={-18} width={w} height={18} fill={C.paper} opacity={0.25} />
      {/* window with night sky */}
      <rect x={-160} y={-470} width={320} height={230} rx={16} fill={C.deep} stroke={C.paper} strokeWidth={8} />
      <line x1={0} y1={-470} x2={0} y2={-240} stroke={C.paper} strokeWidth={6} />
      <circle cx={70} cy={-410} r={22} fill={C.lemon} opacity={0.9} />
      {/* sofa */}
      <g transform={`translate(${-w * 0.33},0)`}>
        <rect x={-210} y={-250} width={420} height={150} rx={40} fill={C.grape} />
        <rect x={-240} y={-150} width={480} height={110} rx={34} fill={mix(C.grape, C.navy, 0.25)} />
        <rect x={-240} y={-190} width={70} height={150} rx={30} fill={mix(C.grape, '#FFFFFF', 0.15)} />
        <rect x={170} y={-190} width={70} height={150} rx={30} fill={mix(C.grape, '#FFFFFF', 0.15)} />
        <rect x={-200} y={-40} width={20} height={40} fill={WOOD_D} /><rect x={180} y={-40} width={20} height={40} fill={WOOD_D} />
      </g>
      {/* lamp */}
      <g transform={`translate(${w * 0.38},0)`}>
        <circle cx={0} cy={-400} r={150 + 10 * Math.sin(t * 2)} fill={C.lemon} opacity={0.12 * glow} />
        <rect x={-6} y={-380} width={12} height={380} fill={STONE_D} />
        <ellipse cx={0} cy={-4} rx={70} ry={12} fill={STONE_D} />
        <path d="M-70,-380 L70,-380 L44,-480 L-44,-480 Z" fill={C.lemon} />
        <path d="M10,-380 L70,-380 L44,-480 L20,-480 Z" fill="#FFE27A" />
      </g>
    </g>,
  );
});

/** A rug on the floor. w; lift = 0..1 the near corner curls up (the trip hazard); roll = 0..1 rolls it away to the right. */
R('x009_rug', (el, p) => {
  const w = el.w ?? 520; const lift = K(el.lift, p, 0); const roll = K(el.roll, p, 0);
  const vis = w * (1 - roll);
  return S(
    <g>
      <rect x={-w / 2 + w * roll} y={-8} width={Math.max(0, vis)} height={18} rx={8} fill={C.flamingo} />
      <rect x={-w / 2 + w * roll + 20} y={-4} width={Math.max(0, vis - 40)} height={6} rx={3} fill={C.lemon} opacity={0.8} />
      {roll > 0.02 && <circle cx={w / 2 - 10} cy={-30 - roll * 10} r={22 + roll * 30} fill={C.flamingo} stroke={mix(C.flamingo, C.navy, 0.3)} strokeWidth={6} />}
      {roll <= 0.02 && <path d={`M${-w / 2},-8 Q${-w / 2 - 10},${-8 - 40 * lift} ${-w / 2 + 30},${-8 - 46 * lift} L${-w / 2 + 40},-8 Z`} fill={mix(C.flamingo, C.navy, 0.2)} />}
    </g>,
  );
});

/** A vertical height marker with end ticks and a label. h (px), label. */
R('x009_height', (el, p, t, lt) => {
  const h = el.h ?? 300; const g = ez(lt / 0.8);
  return S(
    <g opacity={g}>
      <line x1={0} y1={0} x2={0} y2={-h * g} stroke={C.lemon} strokeWidth={5} strokeDasharray="12 10" />
      <line x1={-20} y1={0} x2={20} y2={0} stroke={C.lemon} strokeWidth={6} strokeLinecap="round" />
      <line x1={-20} y1={-h * g} x2={20} y2={-h * g} stroke={C.lemon} strokeWidth={6} strokeLinecap="round" />
      {el.label && T(el.label, el.lx ?? 0, el.lx !== undefined ? -h / 2 : -h - 26, 36, C.lemon, el.lx !== undefined ? 'start' : 'middle')}
    </g>,
  );
});

/** A grid of tiny people dots. cols, rows, gap; hats = keyframed 0..1 share with grey hats (older);
 *  tilt = keyframed 0..1 those dots tip over like a trip; lit = keyframed share (from the left) lit up; dim = 0..1 dims the rest. */
R('x009_dots', (el, p, t, lt) => {
  const cols = el.cols ?? 30; const rows = el.rows ?? 8; const gap = el.gap ?? 44;
  const hats = K(el.hats, p, 0); const tilt = K(el.tilt, p, 0); const lit = K(el.lit, p, 0); const dim = K(el.dim, p, 0);
  const colors = [C.flamingo, C.grape, C.aqua, C.cobalt, C.lemon, C.tangerine];
  const n = cols * rows;
  const fill = el.fill !== undefined ? K(el.fill, p, 1) : ez(lt / 1.6);
  return S(
    <g>
      {Array.from({ length: n }, (_, i) => {
        const cx = (i % cols - (cols - 1) / 2) * gap;
        const cy = (Math.floor(i / cols) - (rows - 1) / 2) * gap;
        const order = rnd(i, 9) * 0.75;
        const grow = c01((fill - order) / 0.25);
        if (grow <= 0) return null;
        const old = rnd(i, 11) < hats;
        const isLit = (i % cols) / cols < lit;
        const tip = old ? tilt * 70 : 0;
        const o = isLit ? 1 : 1 - dim * 0.75;
        return (
          <g key={i} transform={`translate(${cx},${cy + gap * 0.3}) rotate(${tip}) scale(${ez(grow)})`} opacity={o}>
            <circle cx={0} cy={-gap * 0.3} r={gap * 0.3} fill={isLit ? C.lemon : colors[i % 6]} />
            {old && <path d={`M${-gap * 0.3},${-gap * 0.42} Q0,${-gap * 0.9} ${gap * 0.3},${-gap * 0.42} Z`} fill={STONE} />}
          </g>
        );
      })}
    </g>,
  );
});

// ---------------------------------------------------------------- vehicles and planes

/** A plane side silhouette (no face). kind 'jet' | 'bomber' | 'small'; s; split = 0..1 (breaks in two, halves drift apart);
 *  glow = 0..1 orange fire glow; flip = face left. turret = draw the round rear turret window (for Bo). */
R('x009_plane', (el, p, t) => {
  const s = (el.s ?? 100) / 100; const split = K(el.split, p, 0); const glow = K(el.glow, p, 0);
  const kind = el.kind ?? 'jet';
  const body = kind === 'bomber' ? '#9AA2BE' : C.paper;
  const shade = kind === 'bomber' ? '#6E7697' : SNOW_D;
  const front = (
    <g>
      <path d="M-40,-34 L210,-34 C270,-34 300,-10 300,0 C300,14 270,30 210,30 L-40,30 Z" fill={body} />
      <path d="M-40,8 L230,8 C270,8 296,10 300,4 C296,20 270,30 210,30 L-40,30 Z" fill={shade} />
      {kind !== 'bomber' && [0, 1, 2, 3, 4].map((i) => <circle key={i} cx={20 + i * 40} cy={-12} r={8} fill={C.cobalt} />)}
      {kind === 'bomber' && <path d="M232,-30 C262,-30 286,-14 292,-4 L240,-4 Z" fill={C.cobalt} opacity={0.8} />}
      <path d="M60,-4 L150,-4 L60,110 L20,110 Z" fill={shade} />
      {kind === 'bomber' && <rect x={30} y={60} width={50} height={22} rx={11} fill={shade} />}
    </g>
  );
  const back = (
    <g>
      <path d="M-40,-34 L-230,-26 L-290,-110 L-250,-110 L-190,-34 Z" fill={body} />
      <path d="M-40,-34 L-230,-26 C-260,-20 -270,-4 -260,4 L-40,30 Z" fill={body} />
      <path d="M-40,8 L-250,6 C-262,6 -262,10 -260,4 L-40,30 Z" fill={shade} />
      <path d="M-200,-10 L-120,-10 L-200,50 L-230,50 Z" fill={shade} />
      {kind !== 'bomber' && [0, 1, 2].map((i) => <circle key={i} cx={-80 - i * 40} cy={-12} r={8} fill={C.cobalt} />)}
      {el.turret && <circle cx={-262} cy={-4} r={34} fill={C.deep} stroke={STONE} strokeWidth={8} />}
    </g>
  );
  const d = split * 70;
  return S(
    <g transform={`scale(${(el.flip ? -1 : 1) * s},${s})`}>
      {glow > 0 && <ellipse cx={-50} cy={-20} rx={90 + 8 * Math.sin(t * 9)} ry={60} fill={C.tangerine} opacity={0.3 * glow} />}
      <g transform={`translate(${-d},${d * 0.6}) rotate(${-split * 14})`}>{back}</g>
      <g transform={`translate(${d},${d * 0.4}) rotate(${split * 18})`}>{front}</g>
      {glow > 0 && [0, 1, 2].map((i) => (
        <path key={i} d={`M${-80 + i * 34},-30 Q${-70 + i * 34},${-80 - 20 * Math.sin(t * 8 + i)} ${-50 + i * 34},-30 Z`} fill={i % 2 ? C.lemon : C.tangerine} opacity={glow} />
      ))}
      {split > 0.02 && split < 0.9 && <circle cx={0} cy={0} r={60 + 140 * split} fill={C.paper} opacity={0.6 * (1 - split)} />}
    </g>,
  );
});

/** A car seen from the side, windows open (cast can sit behind it). s; flip; spin = wheel rotation follows x. */
R('x009_car', (el, p, t) => {
  const s = (el.s ?? 100) / 100;
  const color = col(el.color ?? 'aqua');
  const wheel = (cx: number) => (
    <g transform={`translate(${cx},60) rotate(${t * 720})`}>
      <circle r={52} fill={C.ink} /><circle r={24} fill={STONE} />
      <rect x={-4} y={-24} width={8} height={48} fill={STONE_D} />
    </g>
  );
  return S(
    <g transform={`scale(${(el.flip ? -1 : 1) * s},${s})`}>
      <path fillRule="evenodd" d="M-330,50 L-330,-20 C-330,-50 -310,-60 -280,-62 L-180,-66 L-110,-160 L150,-160 L240,-66 L320,-56 C340,-52 350,-30 350,-10 L350,50 Z M-160,-70 L-100,-148 L10,-148 L10,-70 Z M30,-70 L30,-148 L140,-148 L210,-70 Z" fill={color} />
      <path d="M-330,10 L350,10 L350,50 L-330,50 Z" fill={mix(color, C.navy, 0.3)} />
      {/* open window frames: drawn as outlines so cast behind them show */}
      <path d="M-160,-70 L-100,-148 L10,-148 L10,-70 Z" fill="none" stroke={mix(color, C.navy, 0.3)} strokeWidth={10} strokeLinejoin="round" />
      <path d="M30,-70 L30,-148 L140,-148 L210,-70 Z" fill="none" stroke={mix(color, C.navy, 0.3)} strokeWidth={10} strokeLinejoin="round" />
      <rect x={300} y={-46} width={40} height={20} rx={8} fill={C.lemon} />
      {wheel(-200)}{wheel(220)}
    </g>,
  );
});

/** Mask for the car windows: the car body below the window line, drawn over cast sitting in the car. */
R('x009_cardoor', (el) => {
  const s = (el.s ?? 100) / 100;
  const color = col(el.color ?? 'aqua');
  return S(
    <g transform={`scale(${(el.flip ? -1 : 1) * s},${s})`}>
      <path d="M-330,50 L-330,-20 C-330,-50 -310,-60 -280,-62 L320,-56 C340,-52 350,-30 350,-10 L350,50 Z" fill={color} />
      <path d="M-330,10 L350,10 L350,50 L-330,50 Z" fill={mix(color, C.navy, 0.3)} />
      <line x1={20} y1={-60} x2={20} y2={40} stroke={mix(color, C.navy, 0.3)} strokeWidth={6} />
    </g>,
  );
});

/** A rocket sled on a rail (Stapp). fire = 0..1 flame; brake = 0..1 water splash at the front. */
R('x009_sled', (el, p, t) => {
  const s = (el.s ?? 100) / 100; const fire = K(el.fire, p, 0); const brake = K(el.brake, p, 0);
  return S(
    <g transform={`scale(${s})`}>
      {fire > 0 && <path d={`M-250,-30 L${-250 - 160 * fire - 30 * Math.sin(t * 30)},-6 L-250,20 Z`} fill={C.tangerine} />}
      {fire > 0 && <path d={`M-250,-18 L${-250 - 90 * fire - 20 * Math.sin(t * 37)},-6 L-250,8 Z`} fill={C.lemon} />}
      <rect x={-260} y={-50} width={120} height={80} rx={20} fill={STONE_D} />
      <path d="M-150,-40 L180,-40 L250,10 L-150,30 Z" fill={C.red} />
      <path d="M-150,0 L230,0 L250,10 L-150,30 Z" fill={mix(C.red, C.navy, 0.3)} />
      <rect x={-60} y={-130} width={26} height={100} rx={10} fill={STONE} />
      <rect x={-200} y={40} width={440} height={14} rx={6} fill={STONE} />
      {brake > 0 && brake < 1 && [0, 1, 2, 3, 4, 5].map((i) => (
        <path key={i} d={`M240,10 q${40 + i * 20},${-80 - i * 20 * brake} ${80 + i * 30},${-10}`} stroke={C.cobalt} strokeWidth={10} fill="none" strokeLinecap="round" opacity={(1 - brake) * 0.9} />
      ))}
    </g>,
  );
});

// ---------------------------------------------------------------- places from the survivor stories

/** A simplified country outline from a few coastline points (equirectangular). kind: czech | france | peru | usa | australia.
 *  w = width; draw = 0..1 outline draws in; fill = 0..1; forest = 0..1 fills it with green dots (Peru); pin = [lon, lat]; pinAt. */
const MAPS: Record<string, [number, number][]> = {
  france: [[-4.8, 48.4], [-1.6, 49.6], [1.6, 50.9], [4.2, 49.9], [8.2, 49.0], [7.6, 47.6], [6.8, 46.4], [7.0, 45.0], [7.5, 43.8], [4.8, 43.4], [3.1, 42.4], [-1.8, 43.4], [-1.2, 46.0], [-2.2, 47.2], [-4.5, 47.8]],
  czech: [[12.1, 50.3], [14.3, 51.0], [16.6, 50.2], [18.8, 49.5], [22.5, 49.1], [22.1, 48.4], [18.8, 47.8], [17.1, 48.0], [16.9, 48.7], [15.0, 49.0], [13.8, 48.6], [12.2, 49.8]],
  peru: [[-80.3, -3.5], [-78.4, -3.4], [-75.2, -0.1], [-73.5, -1.5], [-70.0, -4.2], [-72.9, -9.4], [-69.6, -11.0], [-68.7, -12.5], [-69.0, -15.2], [-70.4, -18.35], [-76.2, -13.9], [-77.2, -12.1], [-79.0, -8.2], [-81.3, -4.7]],
  usa: [[-124.7, 48.4], [-123, 46], [-124.2, 42], [-120, 34.5], [-117.1, 32.5], [-111, 31.3], [-106.5, 31.8], [-103, 29], [-97.2, 25.9], [-97.4, 27.8], [-94, 29.6], [-89.5, 29], [-84, 30], [-82.6, 27.5], [-81, 25.2], [-80, 26.7], [-81.4, 30.7], [-76, 35], [-76, 37], [-74, 40.6], [-70, 41.7], [-70.7, 43], [-67, 44.8], [-69.2, 47.4], [-71.5, 45], [-75, 45], [-79, 43.4], [-83, 42], [-82.5, 45.5], [-84.5, 46.5], [-89, 48], [-95.2, 49], [-123, 49]],
  australia: [[113.5, -22], [114, -26.5], [115.7, -31.8], [115, -34.3], [118, -35], [123.5, -33.9], [129, -31.6], [131, -31.5], [134.2, -32.8], [135.9, -34.8], [138, -34.5], [137.8, -32.8], [138.5, -35.6], [140, -37.9], [143.5, -38.8], [146.4, -39.1], [150, -37.5], [151.3, -33.9], [153.6, -28.2], [153, -25.3], [150.8, -22.6], [146.3, -19], [145.3, -15], [142.5, -10.7], [141.5, -13.5], [141.5, -17], [140, -17.7], [135.7, -15], [136.7, -12.2], [132.6, -11.5], [130.1, -12.4], [129.4, -15], [126.9, -13.8], [124.4, -16.3], [122.2, -18.2], [121, -19.6], [116.7, -20.6]],
};
R('x009_map', (el, p, t) => {
  const pts0 = MAPS[el.kind ?? 'france'];
  const lat0 = pts0.reduce((a, q) => a + q[1], 0) / pts0.length;
  const k = Math.cos((lat0 * Math.PI) / 180);
  const xs = pts0.map((q) => q[0] * k); const ys = pts0.map((q) => -q[1]);
  const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  const w = el.w ?? 700; const sc = Math.min(w / (x1 - x0), (el.h ?? 700) / (y1 - y0));
  const P = (lon: number, lat: number): [number, number] => [(lon * k - (x0 + x1) / 2) * sc, (-lat - (y0 + y1) / 2) * sc];
  const pts = pts0.map((q) => P(q[0], q[1]));
  const d = pts.map((q, i) => `${i ? 'L' : 'M'}${q[0].toFixed(1)},${q[1].toFixed(1)}`).join(' ') + ' Z';
  const draw = c01(K(el.draw, p, 1)); const fill = c01(K(el.fill, p, 1)); const forest = c01(K(el.forest, p, 0));
  const pin = el.pin ? P(el.pin[0], el.pin[1]) : null;
  const pg = el.pin ? ez((p - (el.pinAt ?? 0)) * 8) : 0;
  return S(
    <g>
      <path d={d} fill={C.cobalt} opacity={0.55 * fill} />
      {forest > 0 && pts0.length && Array.from({ length: 90 }, (_, i) => {
        const [fx, fy] = [(rnd(i, 1) - 0.5) * w * 0.9, (rnd(i, 2) - 0.5) * (y1 - y0) * sc * 0.9];
        return rnd(i, 3) < forest ? <circle key={i} cx={fx} cy={fy} r={16 + rnd(i, 4) * 10} fill={i % 2 ? LEAF : LEAF_D} opacity={0.85} clipPath="url(#x009clip)" /> : null;
      })}
      <clipPath id="x009clip"><path d={d} /></clipPath>
      <path d={d} fill="none" stroke={C.paper} strokeWidth={6} strokeLinejoin="round" pathLength={1} strokeDasharray={`${draw} 1`} />
      {pin && pg > 0 && (
        <g transform={`translate(${pin[0]},${pin[1] - 40 * (1 - pg)})`} opacity={pg}>
          <path d="M0,0 C-12,-20 -30,-32 -30,-52 C-30,-70 -16,-82 0,-82 C16,-82 30,-70 30,-52 C30,-32 12,-20 0,0 Z" fill={C.red} stroke={C.paper} strokeWidth={4} />
          <circle cx={0} cy={-52} r={11} fill={C.paper} />
        </g>
      )}
    </g>,
  );
});

/** A railway station with a glass roof (Magee). crack = 0..1 (middle panels crack and fall as shards). */
R('x009_station', (el, p) => {
  const crack = K(el.crack, p, 0);
  const panels = 8;
  return S(
    <g>
      <rect x={-560} y={-60} width={1120} height={420} fill={C.grid} stroke={STONE} strokeWidth={8} />
      {[-420, -140, 140, 420].map((x) => <rect key={x} x={x - 14} y={-60} width={28} height={420} fill={STONE_D} />)}
      <rect x={-560} y={330} width={1120} height={30} fill={STONE_D} />
      {Array.from({ length: panels }, (_, i) => {
        const x = -560 + i * 140;
        const mid = i === 3 || i === 4;
        const fall = mid ? crack : 0;
        return (
          <g key={i} transform={`translate(0,${fall * 260 * (1 + (i % 2) * 0.3)}) rotate(${fall * (i === 3 ? -25 : 30)},${x + 70},-130)`} opacity={1 - fall * 0.9}>
            <path d={`M${x},-60 L${x + 140},-60 L${x + 140},-200 L${x},-200 Z`} fill={C.aqua} opacity={0.4} stroke={C.paper} strokeWidth={5} />
            {mid && crack > 0.05 && <path d={`M${x + 70},-200 L${x + 50},-140 L${x + 90},-110 L${x + 60},-60`} stroke={C.paper} strokeWidth={4} fill="none" />}
          </g>
        );
      })}
      <path d="M-580,-200 L580,-200" stroke={STONE} strokeWidth={14} strokeLinecap="round" />
    </g>,
  );
});

/** A row of three plane seats (front view). s. */
R('x009_seats', (el) => {
  const s = (el.s ?? 100) / 100;
  return S(
    <g transform={`scale(${s})`}>
      <rect x={-200} y={20} width={400} height={26} rx={10} fill={STONE_D} />
      {[-130, 0, 130].map((x) => (
        <g key={x}>
          <rect x={x - 56} y={-110} width={112} height={140} rx={26} fill={C.cobalt} />
          <rect x={x - 44} y={-100} width={88} height={30} rx={12} fill={C.paper} opacity={0.85} />
          <rect x={x - 60} y={10} width={120} height={36} rx={14} fill={mix(C.cobalt, C.navy, 0.3)} />
        </g>
      ))}
    </g>,
  );
});

/** A maple seed (samara), spins with rot. s. */
R('x009_seed', (el, p, t) => {
  const s = (el.s ?? 100) / 100;
  return S(
    <g transform={`scale(${s}) rotate(${t * 400})`}>
      <path d="M0,0 C20,-40 90,-90 150,-70 C170,-50 120,-10 0,0 Z" fill={C.tangerine} />
      <path d="M0,0 C40,-30 100,-60 150,-70" stroke={mix(C.tangerine, C.navy, 0.3)} strokeWidth={4} fill="none" />
      <ellipse cx={-8} cy={6} rx={26} ry={20} fill={WOOD} />
    </g>,
  );
});

/** Rainforest map from above: a creek, a stream and a river drawn in turn (f1, f2, f3 0..1), a dotted path (walk 0..1), a hut (hut 0..1). */
R('x009_river', (el, p, t) => {
  const f1 = K(el.f1, p, 1), f2 = K(el.f2, p, 1), f3 = K(el.f3, p, 1), walk = K(el.walk, p, 0), hut = K(el.hut, p, 0);
  const seg = (d: string, w: number, f: number, c: string) => <path d={d} stroke={c} strokeWidth={w} fill="none" strokeLinecap="round" pathLength={1} strokeDasharray={`${c01(f)} 1`} />;
  const route = 'M-560,-260 C-440,-200 -420,-120 -300,-100 C-180,-80 -140,20 -20,40 C120,60 160,160 300,170 C400,178 460,240 540,260';
  return S(
    <g>
      <rect x={-640} y={-340} width={1280} height={680} rx={40} fill={LEAF_D} />
      {Array.from({ length: 60 }, (_, i) => <circle key={i} cx={-620 + rnd(i, 1) * 1240} cy={-320 + rnd(i, 2) * 640} r={22 + rnd(i, 3) * 20} fill={LEAF} opacity={0.6} />)}
      {seg('M-560,-260 C-440,-200 -420,-120 -300,-100', 8, f1, C.aqua)}
      {seg('M-300,-100 C-180,-80 -140,20 -20,40', 18, f2, C.aqua)}
      {seg('M-20,40 C120,60 160,160 300,170 C400,178 460,240 600,260', 34, f3, C.cobalt)}
      <path d={route} stroke={C.lemon} strokeWidth={6} fill="none" strokeDasharray="2 18" strokeLinecap="round" pathLength={1}
        style={{ strokeDasharray: undefined }} opacity={0} />
      <path d={route} stroke={C.lemon} strokeWidth={7} fill="none" strokeLinecap="round" pathLength={100} strokeDasharray={`0.1 2.4`} strokeDashoffset={0}
        mask="url(#x009walk)" />
      <mask id="x009walk"><path d={route} stroke="#fff" strokeWidth={40} fill="none" pathLength={1} strokeDasharray={`${c01(walk)} 1`} /></mask>
      {hut > 0 && (
        <g transform={`translate(470,170) scale(${ez(hut)})`}>
          <rect x={-50} y={-30} width={100} height={70} fill={WOOD} />
          <path d="M-70,-30 L0,-90 L70,-30 Z" fill={C.lemon} />
          <rect x={-14} y={6} width={28} height={34} fill={WOOD_D} />
        </g>
      )}
    </g>,
  );
});

/** A tube-shaped piece of plane body with a food trolley inside (Vesna). s; slide = handled by x/y. */
R('x009_tube', (el) => {
  const s = (el.s ?? 100) / 100;
  return S(
    <g transform={`scale(${s})`}>
      <ellipse cx={-190} cy={0} rx={50} ry={130} fill={C.ink} stroke={STONE} strokeWidth={8} />
      <path d="M-190,-130 L190,-130 L190,130 L-190,130 Z" fill={STONE} />
      <path d="M-190,40 L190,40 L190,130 L-190,130 Z" fill={STONE_D} />
      {[-110, -20, 70].map((x) => <rect key={x} x={x} y={-80} width={44} height={56} rx={20} fill={C.cobalt} />)}
      <ellipse cx={190} cy={0} rx={50} ry={130} fill={STONE} stroke={STONE_D} strokeWidth={8} />
      <path d="M170,-100 l20,30 l-14,20 l18,30" stroke={C.ink} strokeWidth={5} fill="none" />
    </g>,
  );
});

/** A food trolley (Vesna's), drawn in front of her. s. */
R('x009_trolley', (el) => {
  const s = (el.s ?? 100) / 100;
  return S(
    <g transform={`scale(${s})`}>
      <rect x={-70} y={-150} width={140} height={150} rx={12} fill={STONE} />
      <rect x={-56} y={-130} width={112} height={50} rx={8} fill={STONE_D} />
      <rect x={-56} y={-66} width={112} height={50} rx={8} fill={STONE_D} />
      <circle cx={-46} cy={8} r={12} fill={C.ink} /><circle cx={46} cy={8} r={12} fill={C.ink} />
    </g>,
  );
});

// ---------------------------------------------------------------- physics demos

/** A cube with top and side faces lit from the top right. s = edge in px; color. */
R('x009_cube', (el) => {
  const s = el.s ?? 200; const c = col(el.color ?? 'aqua'); const d = s * 0.3;
  return S(
    <g>
      <rect x={-s / 2} y={-s / 2} width={s} height={s} fill={c} />
      <path d={`M${-s / 2},${-s / 2} L${-s / 2 + d},${-s / 2 - d} L${s / 2 + d},${-s / 2 - d} L${s / 2},${-s / 2} Z`} fill={mix(c, '#FFFFFF', 0.35)} />
      <path d={`M${s / 2},${-s / 2} L${s / 2 + d},${-s / 2 - d} L${s / 2 + d},${s / 2 - d} L${s / 2},${s / 2} Z`} fill={mix(c, C.navy, 0.15)} />
    </g>,
  );
});

/** A mine shaft cut-away: ground surface, two walls going down. w (shaft width), d (depth), o. */
R('x009_shaft', (el, p, t, lt) => {
  const w = el.w ?? 360; const d = el.d ?? 800; const g = ez(lt / 1);
  return S(
    <g>
      <rect x={-900} y={0} width={900 - w / 2} height={d} fill={mix(WOOD_D, C.navy, 0.55)} />
      <rect x={w / 2} y={0} width={900 - w / 2} height={d} fill={mix(WOOD_D, C.navy, 0.55)} />
      <rect x={-900} y={-10} width={900 - w / 2} height={20} fill={LEAF} />
      <rect x={w / 2} y={-10} width={900 - w / 2} height={20} fill={LEAF} />
      <rect x={-w / 2} y={0} width={w} height={d * g} fill={C.deep} opacity={0.7} />
      <rect x={-w / 2} y={d - 30} width={w} height={30} fill={STONE_D} />
      {[0.25, 0.5, 0.75].map((f) => <line key={f} x1={-w / 2} y1={d * f} x2={-w / 2 - 30} y2={d * f} stroke={WOOD} strokeWidth={10} />)}
      {[0.35, 0.65].map((f) => <line key={f} x1={w / 2} y1={d * f} x2={w / 2 + 30} y2={d * f} stroke={WOOD} strokeWidth={10} />)}
    </g>,
  );
});

/** Animal silhouettes, no faces: kind mouse | rat | horse. s. */
R('x009_animal', (el) => {
  const s = (el.s ?? 100) / 100; const kind = el.kind ?? 'mouse';
  const c = el.color ? col(el.color) : STONE;
  if (kind === 'horse') return S(
    <g transform={`scale(${s})`} fill={c}>
      <path d="M-120,-60 C-60,-90 60,-90 100,-70 L150,-150 C170,-160 190,-150 200,-130 L190,-100 L140,-60 C150,-20 120,10 100,10 L-110,10 C-140,0 -150,-40 -120,-60 Z" />
      {[-90, -50, 60, 100].map((x) => <rect key={x} x={x - 10} y={0} width={20} height={110} rx={8} />)}
      <path d="M-130,-50 C-170,-40 -180,10 -170,50 C-150,10 -140,-20 -120,-30 Z" />
    </g>,
  );
  const big = kind === 'rat' ? 1.4 : 1;
  return S(
    <g transform={`scale(${s * big})`} fill={c}>
      <ellipse cx={0} cy={0} rx={46} ry={28} />
      <circle cx={42} cy={-10} r={20} />
      <circle cx={34} cy={-30} r={12} />
      <path d="M-46,4 C-80,10 -100,-20 -120,-10" stroke={c} strokeWidth={6} fill="none" strokeLinecap="round" />
      <rect x={-26} y={20} width={10} height={14} rx={4} /><rect x={18} y={20} width={10} height={14} rx={4} />
    </g>,
  );
});

/** A spring (the "something gave way" motif). s; squash = 0..1 compress; flat = 0..1 becomes a hard red line. */
R('x009_spring', (el, p, t) => {
  const s = (el.s ?? 100) / 100; const sq = K(el.squash, p, 0); const flat = K(el.flat, p, 0);
  const H = 220 * (1 - 0.6 * sq) * (1 - flat) + 6 * flat;
  const coils = 7;
  let d = `M0,0`;
  for (let i = 0; i <= coils * 2; i++) d += ` L${i % 2 ? 70 : -70},${-(i / (coils * 2)) * H}`;
  d += ` L0,${-H}`;
  return S(
    <g transform={`scale(${s})`}>
      <path d={d} stroke={flat > 0.5 ? C.red : C.aqua} strokeWidth={14} fill="none" strokeLinejoin="round" strokeLinecap="round" opacity={1 - flat} />
      <rect x={-110} y={-8} width={220} height={16} rx={8} fill={flat > 0.5 ? C.red : STONE} />
      <rect x={-110} y={-H - 8} width={220} height={16} rx={8} fill={flat > 0.5 ? C.red : STONE} />
    </g>,
  );
});

/** A hard floor slab with a red top line ("the short stop"). w; o. */
R('x009_floor', (el) => {
  const w = el.w ?? 900;
  return S(
    <g>
      <rect x={-w / 2} y={0} width={w} height={60} fill={STONE_D} />
      {Array.from({ length: Math.floor(w / 60) }, (_, i) => <line key={i} x1={-w / 2 + i * 60 + 20} y1={60} x2={-w / 2 + i * 60 + 50} y2={10} stroke={C.navy} strokeWidth={4} opacity={0.4} />)}
      <rect x={-w / 2} y={-6} width={w} height={12} rx={6} fill={C.red} />
    </g>,
  );
});

/** An egg (no face). s; crack = 0..1 thin crack line; squash handled by the engine. */
R('x009_egg', (el, p) => {
  const s = (el.s ?? 100) / 100; const crack = K(el.crack, p, 0);
  return S(
    <g transform={`scale(${s})`}>
      <path d="M0,-80 C40,-80 64,-20 64,20 C64,60 36,80 0,80 C-36,80 -64,60 -64,20 C-64,-20 -40,-80 0,-80 Z" fill={C.paper} />
      <path d="M10,-70 C40,-60 58,-10 60,20 C50,0 30,-40 10,-70 Z" fill="#FFFFFF" />
      <path d="M-64,20 C-64,60 -36,80 0,80 C-30,70 -50,50 -64,20 Z" fill={SNOW_D} />
      {crack > 0 && <path d={`M-50,30 L-30,10 L-14,34 L4,12 L22,36 L44,16`} stroke={C.ink} strokeWidth={5} fill="none" pathLength={1} strokeDasharray={`${crack} 1`} strokeLinecap="round" />}
    </g>,
  );
});

/** A pillow. w; sink = 0..1 dent in the middle. */
R('x009_pillow', (el, p) => {
  const w = el.w ?? 340; const sink = K(el.sink, p, 0);
  return S(
    <g>
      <path d={`M${-w / 2},0 C${-w / 2},-80 ${-w / 4},${-90 + sink * 60} 0,${-90 + sink * 70} C${w / 4},${-90 + sink * 60} ${w / 2},-80 ${w / 2},0 C${w / 2},40 ${-w / 2},40 ${-w / 2},0 Z`} fill={C.aqua} />
      <path d={`M${-w / 2 + 20},-10 C${-w / 4},${-60 + sink * 40} ${w / 4},${-60 + sink * 40} ${w / 2 - 20},-10`} stroke="#FFFFFF" strokeWidth={6} fill="none" opacity={0.4} />
    </g>,
  );
});

/** A parachute canopy with lines down to (0, 0). s; open = 0..1. */
R('x009_chute', (el, p) => {
  const s = (el.s ?? 100) / 100; const o = K(el.open, p, 1);
  const w = 160 + 200 * o;
  return S(
    <g transform={`scale(${s})`}>
      {[-1, -0.33, 0.33, 1].map((k) => <line key={k} x1={0} y1={0} x2={k * w * 0.9} y2={-300} stroke={C.paper} strokeWidth={3} opacity={0.8} />)}
      <path d={`M${-w},-300 C${-w},${-300 - 220 * o} ${w},${-300 - 220 * o} ${w},-300 C${w * 0.5},-330 ${-w * 0.5},-330 ${-w},-300 Z`} fill={C.flamingo} />
      <path d={`M0,${-300 - 165 * o} C${w * 0.5},${-300 - 160 * o} ${w},${-330} ${w},-300 C${w * 0.6},-320 ${w * 0.3},-325 0,-326 Z`} fill={C.lemon} />
    </g>,
  );
});

/** Flat head diagram: skull outline, brain inside. gap = 0..1 (older brain, more space); bleed = 0..1 a thin crescent grows
 *  between skull and brain on the top right; floor = draw a floor line at the bottom. */
R('x009_head', (el, p, t) => {
  const s = (el.s ?? 100) / 100; const gap = K(el.gap, p, 0); const bleed = K(el.bleed, p, 0);
  const br = 150 * (1 - 0.1 * gap);
  return S(
    <g transform={`scale(${s})`}>
      <circle r={180} fill={C.grid} stroke={C.paper} strokeWidth={14} />
      <circle r={166} fill={mix(C.navy, C.flamingo, 0.15)} />
      <g transform={`translate(${-6 * gap},${12 * gap})`}>
        <ellipse rx={br} ry={br * 0.86} fill={C.flamingo} opacity={0.85} />
        {[-60, -10, 40].map((x, i) => <path key={i} d={`M${x},${-br * 0.6} C${x + 40},${-br * 0.3} ${x - 30},${0} ${x + 20},${br * 0.4}`} stroke={mix(C.flamingo, C.navy, 0.35)} strokeWidth={7} fill="none" strokeLinecap="round" />)}
      </g>
      {bleed > 0 && <path d={`M${-40},${-162} A162,162 0 0 1 ${150},${-60} A${200},${200 * (1 - 0.15 * bleed)} 0 0 0 ${-40},${-162 + 40 * bleed} Z`}
        fill={C.red} opacity={Math.min(1, bleed * 2)} transform={`rotate(${-10 + 10 * bleed})`} />}
      {el.floor && <line x1={-260} y1={186} x2={260} y2={186} stroke={C.red} strokeWidth={10} strokeLinecap="round" />}
    </g>,
  );
});

/** Bone cross-section: honeycomb. sparse = 0..1 (holes grow, struts thin). s. */
R('x009_honey', (el, p) => {
  const s = (el.s ?? 100) / 100; const sp = K(el.sparse, p, 0);
  return S(
    <g transform={`scale(${s})`}>
      <ellipse rx={170} ry={140} fill={C.paper} />
      <clipPath id={`x009h${Math.round(sp * 100)}`}><ellipse rx={150} ry={120} /></clipPath>
      <g clipPath={`url(#x009h${Math.round(sp * 100)})`}>
        {Array.from({ length: 64 }, (_, i) => {
          const x = ((i % 8) - 3.5) * 42 + (Math.floor(i / 8) % 2) * 21;
          const y = (Math.floor(i / 8) - 3.5) * 36;
          return <circle key={i} cx={x} cy={y} r={7 + 13 * sp + rnd(i, 3) * 6 * sp} fill={mix(C.paper, C.navy, 0.55)} />;
        })}
      </g>
    </g>,
  );
});

/** X-ray style bone tile (skull, leg, spine, pelvis, hip) with an optional thin crack (0..1). s. */
R('x009_xray', (el, p) => {
  const s = (el.s ?? 100) / 100; const crack = K(el.crack, p, 0); const kind = el.kind ?? 'leg';
  const B = '#E9F0FF';
  let bone: React.ReactNode = null; let cr = 'M-10,-10 L8,4 L-6,16';
  if (kind === 'skull') { bone = <g><circle cy={-10} r={56} fill={B} /><rect x={-34} y={30} width={68} height={30} rx={10} fill={B} /><circle cx={-20} cy={-6} r={13} fill={XRAY} /><circle cx={20} cy={-6} r={13} fill={XRAY} /></g>; cr = 'M10,-64 L0,-40 L14,-24 L4,-6'; }
  if (kind === 'leg') { bone = <g><rect x={-12} y={-70} width={24} height={140} rx={10} fill={B} /><circle cx={-12} cy={-70} r={16} fill={B} /><circle cx={12} cy={-70} r={16} fill={B} /><circle cx={-12} cy={70} r={16} fill={B} /><circle cx={12} cy={70} r={16} fill={B} /></g>; cr = 'M-12,-4 L6,4 L-4,14 L12,20'; }
  if (kind === 'spine') { bone = <g>{[-60, -30, 0, 30, 60].map((y) => <rect key={y} x={-24} y={y - 11} width={48} height={22} rx={8} fill={B} />)}</g>; cr = 'M-24,2 L-4,-6 L8,6 L24,-2'; }
  if (kind === 'pelvis' || kind === 'hip') {
    bone = <g><path d="M-70,-40 C-80,10 -40,40 0,40 C40,40 80,10 70,-40 C40,-10 -40,-10 -70,-40 Z" fill={B} /><rect x={kind === 'hip' ? 30 : -60} y={30} width={22} height={60} rx={10} fill={B} transform={kind === 'hip' ? 'rotate(-20 40 40)' : ''} /></g>;
    cr = kind === 'hip' ? 'M36,46 L52,54 L40,62' : 'M-30,-14 L-14,0 L-26,14';
  }
  return S(
    <g transform={`scale(${s})`}>
      <rect x={-90} y={-90} width={180} height={180} rx={24} fill={XRAY} stroke={C.paper} strokeWidth={5} />
      {bone}
      {crack > 0 && <path d={cr} stroke={C.red} strokeWidth={6} fill="none" strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={`${crack} 1`} />}
    </g>,
  );
});

/** A balance scale with two labelled pans. tilt = keyframed -1..1 (positive: right side heavier). L, Rt labels. */
R('x009_balance', (el, p, t) => {
  const tilt = K(el.tilt, p, 0) * 16 + Math.sin(t * 2.2) * 0.8;
  const arm = 300; const rad = (tilt * Math.PI) / 180;
  const pan = (side: -1 | 1, lab: string, c: string) => {
    const x = side * arm * Math.cos(rad); const y = side * arm * Math.sin(rad);
    return (
      <g transform={`translate(${x},${y})`}>
        <line x1={0} y1={0} x2={-70} y2={120} stroke={STONE} strokeWidth={4} /><line x1={0} y1={0} x2={70} y2={120} stroke={STONE} strokeWidth={4} />
        <path d="M-100,120 L100,120 C80,160 -80,160 -100,120 Z" fill={c} />
        {T(lab, 0, 210, 42, C.paper)}
      </g>
    );
  };
  return S(
    <g>
      <rect x={-12} y={-20} width={24} height={360} fill={STONE_D} />
      <path d="M-120,340 L120,340 L90,300 L-90,300 Z" fill={STONE_D} />
      <line x1={-arm * Math.cos(rad)} y1={-arm * Math.sin(rad)} x2={arm * Math.cos(rad)} y2={arm * Math.sin(rad)} stroke={STONE} strokeWidth={14} strokeLinecap="round" />
      <circle r={20} fill={C.lemon} />
      {pan(-1, el.L ?? 'Heights', C.grape)}
      {pan(1, el.Rt ?? 'Floors', C.tangerine)}
    </g>,
  );
});

/** A simple bed (side view). w. */
R('x009_bed', (el) => {
  const w = el.w ?? 560;
  return S(
    <g>
      <rect x={-w / 2} y={-110} width={w} height={60} rx={20} fill={C.paper} />
      <rect x={-w / 2} y={-60} width={w} height={40} fill={STONE_D} />
      <rect x={-w / 2 - 20} y={-220} width={30} height={220} rx={10} fill={WOOD} />
      <rect x={w / 2 - 10} y={-160} width={30} height={160} rx={10} fill={WOOD} />
      <rect x={-w / 2 + 20} y={-150} width={120} height={46} rx={20} fill={SNOW} />
      <rect x={-w / 2 + 120} y={-120} width={w - 140} height={30} rx={14} fill={C.cobalt} opacity={0.85} />
    </g>,
  );
});

/** A newspaper front page with a big headline and a plane drawing. s; title. */
R('x009_news', (el) => {
  const s = (el.s ?? 100) / 100;
  return S(
    <g transform={`scale(${s}) rotate(-3)`}>
      <rect x={-300} y={-380} width={600} height={760} fill={C.paper} />
      <rect x={-300} y={-380} width={600} height={90} fill={C.ink} />
      {T('THE DAILY NEWS', 0, -320, 46, C.paper)}
      {T(el.title ?? 'Plane Crash!', 0, -210, 70, C.red)}
      <g transform="translate(0,-40) scale(0.8)">
        <path d="M-40,-34 L210,-34 C270,-34 300,-10 300,0 C300,14 270,30 210,30 L-40,30 Z M-40,-34 L-230,-26 L-290,-110 L-250,-110 L-190,-34 Z M-40,-34 L-230,-26 C-260,-20 -270,-4 -260,4 L-40,30 Z" fill={STONE_D} />
      </g>
      {[100, 150, 200, 250, 300].map((y) => <rect key={y} x={-250} y={y} width={y % 100 ? 380 : 500} height={14} rx={7} fill={STONE} />)}
    </g>,
  );
});

/** A grab bar on a tile wall (bathroom). w; medal = 0..1 a medal swings down onto it. */
R('x009_grab', (el, p, t) => {
  const w = el.w ?? 300; const medal = K(el.medal, p, 0);
  return S(
    <g>
      <rect x={-w / 2 - 20} y={-26} width={30} height={52} rx={8} fill={STONE_D} />
      <rect x={w / 2 - 10} y={-26} width={30} height={52} rx={8} fill={STONE_D} />
      <rect x={-w / 2} y={-12} width={w} height={24} rx={12} fill={STONE} />
      <rect x={-w / 2} y={-12} width={w} height={8} rx={4} fill="#FFFFFF" opacity={0.6} />
      {medal > 0 && (
        <g opacity={c01(medal * 3)} transform={`translate(0,${-200 + 200 * ez(medal)}) rotate(${Math.sin(t * 3) * 6 * (1 - ez(medal) * 0.6)})`}>
          <path d="M-30,-120 L0,0 L30,-120" stroke={C.flamingo} strokeWidth={16} fill="none" />
          <circle cy={40} r={46} fill={C.lemon} stroke={C.tangerine} strokeWidth={8} />
          <path d="M0,16 L8,32 L26,34 L12,46 L16,64 L0,54 L-16,64 L-12,46 L-26,34 L-8,32 Z" fill={C.tangerine} />
        </g>
      )}
    </g>,
  );
});

/** A short flight of stairs with handrails. rails = 0..1 (both rails appear). */
R('x009_stairs', (el, p) => {
  const rails = K(el.rails, p, 1);
  return S(
    <g>
      {[0, 1, 2, 3, 4].map((i) => <rect key={i} x={-200 + i * 80} y={-60 - i * 60} width={400 - i * 80} height={60} fill={i % 2 ? STONE : STONE_D} />)}
      {rails > 0 && [0, 1].map((k) => (
        <g key={k} opacity={ez(rails * 2 - k)}>
          <line x1={-200 + k * 30} y1={-170 - k * 20} x2={160 + k * 30} y2={-440 - k * 20} stroke={WOOD} strokeWidth={14} strokeLinecap="round" />
          {[0, 1, 2].map((j) => <line key={j} x1={-160 + j * 130 + k * 30} y1={-60 - j * 98 - k * 20} x2={-160 + j * 130 + k * 30} y2={-200 - j * 98 - k * 20} stroke={WOOD_D} strokeWidth={8} />)}
        </g>
      ))}
    </g>,
  );
});

// ---------------------------------------------------------------- small icons (k = kind), and costume props the cast wear

/** Small flat icons. k: bandage, sling, ribbon, bike, carsmall, sound, phone, hospital, pill, eyechart, scan, heartframe, bat, lightning,
 *  tick, cross, headache, zzz, question, seatbelt, boot, pack, harness, hut, bath, volcano, magnifier, wheelchair, legweak, balance, shoe, steam. */
R('x009_ico', (el, p, t, lt) => {
  const s = (el.s ?? 100) / 100; const k = el.k;
  const c = el.color ? col(el.color) : C.paper;
  let g: React.ReactNode = null;
  switch (k) {
    case 'bandage': g = <g transform="rotate(-30)"><rect x={-70} y={-24} width={140} height={48} rx={24} fill="#F2C6A0" /><rect x={-26} y={-24} width={52} height={48} fill="#E7B088" />{[-12, 0, 12].map((x) => <circle key={x} cx={x} cy={0} r={4} fill="#C98F66" />)}</g>; break;
    case 'sling': g = <g><path d="M-60,-60 L50,60 L60,40 L-40,-70 Z" fill={C.paper} /><path d="M-70,20 C-40,60 40,60 70,20 L70,50 C40,90 -40,90 -70,50 Z" fill={C.paper} /></g>; break;
    case 'ribbon': g = <g><path d="M-40,20 L-60,110 L-30,90 L-10,120 L0,30 Z M40,20 L60,110 L30,90 L10,120 L0,30 Z" fill={C.red} /><circle r={60} fill={C.lemon} stroke={C.tangerine} strokeWidth={8} /><path d="M0,-30 L9,-10 L30,-8 L14,6 L19,28 L0,17 L-19,28 L-14,6 L-30,-8 L-9,-10 Z" fill={C.tangerine} /></g>; break;
    case 'bike': g = <g stroke={c} strokeWidth={8} fill="none" strokeLinecap="round"><circle cx={-60} cy={20} r={40} /><circle cx={60} cy={20} r={40} /><path d="M-60,20 L-10,-40 L40,-40 L60,20 M-10,-40 L10,20 L40,-40 M-20,-56 L4,-56 M40,-40 L36,-64 L56,-64" /></g>; break;
    case 'carsmall': g = <g><path d="M-90,20 L-90,-10 L-60,-16 L-36,-50 L40,-50 L66,-16 L90,-10 L90,20 Z" fill={c} /><circle cx={-50} cy={22} r={18} fill={C.ink} /><circle cx={52} cy={22} r={18} fill={C.ink} /><path d="M-28,-42 L-6,-42 L-6,-16 L-46,-16 Z M8,-42 L34,-42 L54,-16 L8,-16 Z" fill={C.deep} opacity={0.6} /></g>; break;
    case 'sound': g = <g stroke={c} strokeWidth={8} fill="none" strokeLinecap="round">{[30, 60, 90].map((r) => <path key={r} d={`M${r * 0.5},${-r * 0.85} A${r},${r} 0 0 1 ${r * 0.5},${r * 0.85}`} />)}<path d="M-70,-20 L-40,-20 L-10,-50 L-10,50 L-40,20 L-70,20 Z" fill={c} stroke="none" /></g>; break;
    case 'phone': g = <g><rect x={-34} y={-60} width={68} height={120} rx={14} fill={C.ink} stroke={C.paper} strokeWidth={6} /><rect x={-24} y={-44} width={48} height={80} rx={6} fill={C.aqua} opacity={0.7} /></g>; break;
    case 'hospital': g = <g><rect x={-90} y={-60} width={180} height={140} fill={C.paper} /><path d="M-110,-60 L0,-120 L110,-60 Z" fill={STONE} /><rect x={-16} y={-46} width={32} height={80} fill={C.red} /><rect x={-40} y={-22} width={80} height={32} fill={C.red} /></g>; break;
    case 'pill': g = <g transform="rotate(-30)"><rect x={-60} y={-24} width={120} height={48} rx={24} fill={C.paper} /><path d="M0,-24 L36,-24 A24,24 0 0 1 36,24 L0,24 Z" fill={C.flamingo} /></g>; break;
    case 'bottle': g = <g><rect x={-40} y={-50} width={80} height={110} rx={12} fill={C.tangerine} opacity={0.9} /><rect x={-46} y={-76} width={92} height={30} rx={8} fill={C.paper} /><rect x={-30} y={-16} width={60} height={40} rx={6} fill={C.paper} /></g>; break;
    case 'eyechart': g = <g><rect x={-70} y={-90} width={140} height={180} rx={10} fill={C.paper} />{['E', 'F P', 'T O Z'].map((s2, i) => <text key={i} x={0} y={-36 + i * 46} textAnchor="middle" fontSize={44 - i * 10} fill={C.ink} {...FONT}>{s2}</text>)}</g>; break;
    case 'scan': g = <g><rect x={-70} y={-90} width={140} height={180} rx={14} fill={XRAY} stroke={C.paper} strokeWidth={5} /><rect x={-12} y={-60} width={24} height={120} rx={10} fill="#E9F0FF" /><line x1={-60} y1={-20 + 40 * Math.sin(t * 2)} x2={60} y2={-20 + 40 * Math.sin(t * 2)} stroke={C.aqua} strokeWidth={5} /></g>; break;
    case 'heartframe': g = <g><rect x={-80} y={-80} width={160} height={160} rx={14} fill={WOOD} /><rect x={-60} y={-60} width={120} height={120} rx={8} fill={C.paper} /><path d="M0,34 C-58,-6 -40,-52 -16,-44 C-6,-41 0,-32 0,-26 C0,-32 6,-41 16,-44 C40,-52 58,-6 0,34Z" fill={C.flamingo} transform="translate(0,6) scale(0.9)" /></g>; break;
    case 'bat': { const f = Math.sin(t * 14) * 0.5; g = <g fill={C.ink} stroke={STONE_D} strokeWidth={3}><ellipse rx={18} ry={24} /><path d={`M0,0 C-30,${-30 - f * 30} -80,${-20 - f * 40} -100,${10 - f * 20} C-80,0 -60,10 -40,20 C-30,10 -16,10 0,0 Z`} /><path d={`M0,0 C30,${-30 - f * 30} 80,${-20 - f * 40} 100,${10 - f * 20} C80,0 60,10 40,20 C30,10 16,10 0,0 Z`} /></g>; break; }
    case 'lightning': g = <path d="M10,-110 L-50,10 L-6,10 L-24,110 L50,-20 L6,-20 L30,-110 Z" fill={C.lemon} stroke={C.paper} strokeWidth={4} />; break;
    case 'tick': g = <g><circle r={60} fill={C.aqua} /><path d="M-28,2 L-8,24 L30,-22" stroke={C.ink} strokeWidth={14} fill="none" strokeLinecap="round" strokeLinejoin="round" /></g>; break;
    case 'cross': g = <g><circle r={60} fill={C.red} /><path d="M-24,-24 L24,24 M24,-24 L-24,24" stroke={C.paper} strokeWidth={14} strokeLinecap="round" /></g>; break;
    case 'headache': g = <g><circle r={56} fill={C.grape} /><path d="M-70,-50 L-40,-30 M70,-50 L40,-30 M0,-90 L0,-64" stroke={C.lemon} strokeWidth={10} strokeLinecap="round" /><path d="M-30,10 L-10,-6 L10,10 L30,-6" stroke={C.lemon} strokeWidth={8} fill="none" strokeLinecap="round" /></g>; break;
    case 'zzz': g = <g>{[0, 1, 2].map((i) => <text key={i} x={-40 + i * 40} y={40 - i * 40 + Math.sin(t * 2 + i) * 6} fontSize={60 - i * 10} fill={C.aqua} {...FONT}>Z</text>)}</g>; break;
    case 'question': g = <g><circle r={60} fill={C.tangerine} /><text x={0} y={30} textAnchor="middle" fontSize={90} fill={C.ink} {...FONT}>?</text></g>; break;
    case 'seatbelt': { const cl = c01(lt / 0.8); g = <g><path d="M-80,-80 L-10,0" stroke={STONE} strokeWidth={26} strokeLinecap="round" /><path d={`M${80 - 70 * cl},${80 - 80 * cl} L${80},${80}`} stroke={STONE} strokeWidth={26} strokeLinecap="round" /><rect x={-26} y={-20} width={52} height={40} rx={8} fill={C.lemon} transform={`translate(${30 * (1 - cl)},${30 * (1 - cl)})`} /></g>; break; }
    case 'boot': g = <path d="M-30,-60 L20,-60 L20,10 L60,24 C70,28 70,50 60,50 L-30,50 Z" fill={LEATHER} />; break;
    case 'pack': g = <g><rect x={-50} y={-60} width={100} height={120} rx={20} fill={STONE_D} /><rect x={-40} y={-50} width={80} height={30} rx={10} fill={STONE} /><path d="M40,10 C70,10 70,40 50,50" stroke={C.red} strokeWidth={8} fill="none" /><circle cx={50} cy={52} r={10} fill={C.red} /></g>; break;
    case 'harness': g = <g stroke={STONE} strokeWidth={12} fill="none" strokeLinecap="round"><path d="M-40,-60 L-40,60 M40,-60 L40,60 M-40,0 L40,0 M-40,60 C-20,80 20,80 40,60" /><rect x={-14} y={-14} width={28} height={28} fill={STONE_D} stroke="none" /></g>; break;
    case 'hut': g = <g><rect x={-60} y={-30} width={120} height={80} fill={WOOD} /><path d="M-84,-30 L0,-100 L84,-30 Z" fill={C.lemon} /><rect x={-16} y={10} width={32} height={40} fill={WOOD_D} /></g>; break;
    case 'bath': g = <g><path d="M-90,-10 L90,-10 L80,40 C70,60 -70,60 -80,40 Z" fill={C.paper} /><rect x={-100} y={-20} width={200} height={16} rx={8} fill={STONE} /><path d="M60,-20 L60,-80 L30,-80" stroke={STONE_D} strokeWidth={8} fill="none" /></g>; break;
    case 'volcano': g = <g><path d="M-120,60 L-30,-50 L30,-50 L120,60 Z" fill={WOOD_D} /><path d="M-30,-50 L30,-50 L20,-34 L-20,-34 Z" fill={C.tangerine} />{[0, 1, 2].map((i) => { const ph = ((t * 30 + i * 20) % 60) / 60; return <circle key={i} cx={-20 + i * 20} cy={-80 - ph * 60} r={12 + ph * 12} fill={C.paper} opacity={0.5 * Math.sin(Math.PI * ph)} />; })}</g>; break;
    case 'magnifier': g = <g><circle cx={-16} cy={-16} r={50} fill={C.aqua} fillOpacity={0.25} stroke={C.paper} strokeWidth={12} /><path d="M20,20 L70,70" stroke={WOOD} strokeWidth={20} strokeLinecap="round" /></g>; break;
    case 'wheelchair': g = <g stroke={C.paper} strokeWidth={10} fill="none" strokeLinecap="round"><circle cx={-10} cy={30} r={56} /><path d="M-40,-70 L-40,10 L40,10 L60,60 M-40,-30 L30,-30" /><circle cx={70} cy={74} r={10} fill={C.paper} /></g>; break;
    case 'legweak': g = <g><rect x={-18} y={-80} width={36} height={160} rx={18} fill={C.paper} /><path d="M-40,-10 L40,10" stroke={C.red} strokeWidth={10} strokeLinecap="round" />{T('?', 50, -40, 40, C.red)}</g>; break;
    case 'balance': g = <g><path d={`M-80,${Math.sin(t * 3) * 10} C-40,-30 40,30 80,${-Math.sin(t * 3) * 10}`} stroke={C.lemon} strokeWidth={10} fill="none" strokeLinecap="round" /><circle cx={0} cy={-40} r={16} fill={C.paper} /></g>; break;
    case 'taichi': g = <g><circle r={60} fill={C.paper} /><path d="M0,-60 A60,60 0 0 1 0,60 A30,30 0 0 1 0,0 A30,30 0 0 0 0,-60 Z" fill={C.ink} /><circle cy={-30} r={9} fill={C.ink} /><circle cy={30} r={9} fill={C.paper} /></g>; break;
    case 'bulb': g = <g><circle cy={-20} r={50} fill={C.lemon} /><rect x={-22} y={24} width={44} height={36} rx={8} fill={STONE} /><circle cy={-20} r={80 + 6 * Math.sin(t * 3)} fill={C.lemon} opacity={0.15} /></g>; break;
    case 'puff': { const k2 = c01(lt / 0.9); g = <g opacity={1 - k2}>{[0, 1, 2, 3, 4].map((i) => <circle key={i} cx={Math.cos(i * 1.26) * 60 * k2} cy={Math.sin(i * 1.26) * 40 * k2} r={30 + 20 * k2} fill={C.paper} />)}</g>; break; }
    case 'cubesmall': g = <rect x={-30} y={-30} width={60} height={60} fill={c} />; break;
    case 'hat': g = <path d="M-60,10 C-60,-60 60,-60 60,10 Z" fill={STONE} />; break;
    default: g = <circle r={50} fill={c} />;
  }
  return S(<g transform={`scale(${s})`}>{g}</g>);
});

/** Costume props, worn with ch(..., wear=[{t: 'x009_wear', k: 'flightcap', at: 'head', ...}]). Units: the character view box. */
R('x009_wear', (el, p, t, lt, sceneSec) => {
  const o = K(el.o, p, 1); const drop = K(el.drop, p, 0);
  if (o <= 0.001) return null;
  if (el.o !== undefined || el.drop !== undefined) {
    return <div style={{ position: 'absolute', opacity: o, transform: `translateY(${drop}px)` }}>{wearOne(el, p, t)}</div>;
  }
  return wearOne(el, p, t);
});
const wearOne = (el: any, p: number, t: number) => {
  const k = el.k;
  switch (k) {
    case 'flightcap': return S(<g><path d="M-58,0 C-50,-34 50,-34 58,0 Z" fill={C.cobalt} /><path d="M-58,0 L58,0 L52,10 L-52,10 Z" fill={mix(C.cobalt, C.navy, 0.35)} /><circle cx={-20} cy={-14} r={7} fill={C.lemon} /></g>);
    case 'aviator': return S(<g><path d="M-78,30 C-82,-60 82,-60 78,30 L60,40 C62,-30 -62,-30 -60,40 Z" fill={LEATHER} /><path d="M-82,20 L-70,70 L-56,70 L-60,24 Z M82,20 L70,70 L56,70 L60,24 Z" fill={LEATHER} />
      <rect x={-70} y={-6} width={140} height={14} rx={7} fill={C.ink} /><circle cx={-30} cy={0} r={24} fill={C.aqua} fillOpacity={0.6} stroke={STONE} strokeWidth={8} /><circle cx={30} cy={0} r={24} fill={C.aqua} fillOpacity={0.6} stroke={STONE} strokeWidth={8} /></g>);
    case 'softcap': return S(<g><path d="M-62,6 C-60,-40 60,-40 62,6 Z" fill={WOOD_D} /><path d="M10,0 L90,8 L84,18 L10,12 Z" fill={mix(WOOD_D, C.navy, 0.3)} /></g>);
    case 'sledhelmet': return S(<g><path d="M-74,30 C-80,-70 80,-70 74,30 Z" fill={C.paper} /><rect x={-74} y={18} width={148} height={16} rx={8} fill={C.red} /></g>);
    case 'roundhelmet': return S(<g><path d="M-72,20 C-76,-62 76,-62 72,20 Z" fill={LEAF_D} /><rect x={-80} y={12} width={160} height={14} rx={7} fill={mix(LEAF_D, C.navy, 0.3)} /></g>);
    case 'glasses': return S(<g fill="none" stroke={C.ink} strokeWidth={6}><circle cx={-34} cy={0} r={26} fill={C.paper} fillOpacity={0.15} /><circle cx={34} cy={0} r={26} fill={C.paper} fillOpacity={0.15} /><path d="M-8,0 L8,0" /></g>);
    case 'beanie': return S(<g><path d="M-66,14 C-68,-70 68,-70 66,14 Z" fill={STONE} /><rect x={-70} y={0} width={140} height={26} rx={12} fill={STONE_D} /><circle cy={-60} r={16} fill={C.paper} /></g>);
    case 'skihat': return S(<g><path d="M-66,14 C-68,-70 68,-70 66,14 Z" fill={C.red} /><path d="M-60,-20 L60,-20" stroke={C.paper} strokeWidth={10} strokeDasharray="12 10" /><rect x={-70} y={0} width={140} height={26} rx={12} fill={C.paper} /><circle cy={-62} r={18} fill={C.paper} /></g>);
    case 'cane': return S(<g><path d="M0,0 L0,170" stroke={WOOD} strokeWidth={12} strokeLinecap="round" /><path d="M0,0 C0,-40 -50,-40 -50,-10" stroke={WOOD} strokeWidth={12} fill="none" strokeLinecap="round" /></g>);
    case 'pointer': return S(<g><path d="M0,0 L120,-90" stroke={WOOD} strokeWidth={8} strokeLinecap="round" /><circle cx={120} cy={-90} r={10} fill={C.red} /></g>);
    case 'coat': return S(<g><path d="M-70,-50 L70,-50 L80,90 L-80,90 Z" fill={C.paper} opacity={0.95} /><path d="M0,-50 L-24,10 L0,90 L24,10 Z" fill={mix(C.paper, C.navy, 0.15)} /></g>);
    case 'stetho': return S(<g fill="none" strokeLinecap="round"><path d="M-44,-16 Q-40,40 0,44 Q40,40 44,-16" stroke={C.navy} strokeWidth={11} /><path d="M0,44 V72" stroke={C.navy} strokeWidth={11} /><circle cy={84} r={15} fill={C.paper} stroke={C.navy} strokeWidth={8} /></g>);
    case 'phone': return S(<g><rect x={-18} y={-34} width={36} height={68} rx={8} fill={C.ink} stroke={C.paper} strokeWidth={4} /></g>);
    default: return null;
  }
};

/** A faceless grey official (a rounded block with a peaked cap). Rocks side to side when shake = 1 ("no"). */
R('x009_official', (el, p, t) => {
  // A faceless wartime official: peaked cap, long coat with belt and buttons, boots. Never has a face.
  const s = (el.s ?? 100) / 100; const no = K(el.shake, p, 0);
  const coat = '#5A6478'; const coatD = '#465063'; const capC = '#3E4760';
  return S(
    <g transform={`scale(${s})`}>
      <rect x={-34} y={-70} width={26} height={70} rx={8} fill="#2A3142" />
      <rect x={8} y={-70} width={26} height={70} rx={8} fill="#2A3142" />
      <rect x={-40} y={-12} width={34} height={14} rx={6} fill="#1C2230" /><rect x={6} y={-12} width={34} height={14} rx={6} fill="#1C2230" />
      <path d="M-62,-196 C-70,-150 -66,-110 -58,-60 L58,-60 C66,-110 70,-150 62,-196 C40,-212 -40,-212 -62,-196 Z" fill={coat} />
      <path d="M-62,-196 C-70,-150 -66,-110 -58,-60 L-10,-60 L-10,-206 C-30,-206 -50,-204 -62,-196 Z" fill={coatD} />
      <rect x={-60} y={-120} width={120} height={14} rx={5} fill="#2A3142" />
      {[-170, -145, -92].map((y) => <circle key={y} cx={0} cy={y} r={4.5} fill={C.lemon} opacity={0.8} />)}
      <g transform={`rotate(${no * Math.sin(t * 7) * 10}, 0, -206)`}>
        <rect x={-14} y={-222} width={28} height={20} rx={8} fill="#8E97A8" />
        <circle cx={0} cy={-250} r={34} fill="#8E97A8" />
        <path d="M-40,-268 C-44,-300 44,-300 40,-268 Z" fill={capC} />
        <rect x={-42} y={-272} width={84} height={12} rx={6} fill="#2A3142" />
        <path d="M2,-262 L48,-258 C44,-250 20,-250 2,-254 Z" fill="#1C2230" />
      </g>
    </g>,
  );
});

/** A thought or speech bubble with a small icon inside (clock). Pure decoration around existing shared types. */
R('x009_tag', (el, p, t, lt) => {
  // a lemon pill label with an arrow pointing down (used to mark one dot or icon)
  const g = ez(lt / 0.5);
  return S(
    <g opacity={g}>
      <rect x={-(el.w ?? 260) / 2} y={-30} width={el.w ?? 260} height={60} rx={30} fill={col(el.color ?? 'lemon')} />
      {T(el.s ?? '', 0, 12, 34, C.ink)}
      <path d="M-14,30 L0,52 L14,30 Z" fill={col(el.color ?? 'lemon')} />
    </g>,
  );
});

/** A mountain silhouette with a snow cap (Everest for scale). w, h; label under the peak is drawn by the scene. */
R('x009_mountain', (el) => {
  const w = el.w ?? 700; const h = el.h ?? 420;
  return S(
    <g>
      <path d={`M${-w / 2},0 L${-w * 0.12},${-h} L${w * 0.05},${-h * 0.8} L${w * 0.18},${-h * 0.92} L${w / 2},0 Z`} fill={STONE_D} />
      <path d={`M${-w * 0.12},${-h} L${w * 0.05},${-h * 0.8} L${w * 0.18},${-h * 0.92} L${w / 2},0 L${w * 0.1},0 Z`} fill={STONE} />
      <path d={`M${-w * 0.12},${-h} L${-w * 0.2},${-h * 0.78} L${-w * 0.12},${-h * 0.82} L${-w * 0.04},${-h * 0.74} L${w * 0.05},${-h * 0.8} Z`} fill={SNOW} />
    </g>,
  );
});

export const _keep = [step];

// ================================================================ pieces drawn for the simpler script of 25 Dec 2026
/** Flames that lick and flicker. k 0..1 grows them. */
R('x009_flames', (el, p, t, lt) => { const s = (el.s ?? 100) / 100, k = K(el.k, p, 1) * ez(lt / 0.5); return S(<g transform={`scale(${s * k})`}>{[[-52, 0.75], [0, 1.1], [50, 0.8], [-24, 0.6], [28, 0.55]].map(([x, h], i) => { const w = 10 * Math.sin(t * 9 + i * 2), hh = 120 * h * (1 + 0.12 * Math.sin(t * 13 + i)); return <path key={i} d={`M${x - 34},20 Q${x - 46},${-hh * 0.45} ${x + w},${-hh} Q${x + 48},${-hh * 0.42} ${x + 34},20 Z`} fill={i < 3 ? C.tangerine : C.lemon} />; })}</g>); });
/** A heap of snow with snow thrown up as something lands in it. */
R('x009_drift', (el, p, t) => { const w = el.w ?? 700, k = c01(K(el.k, p, 0)); return S(<g>
  {k > 0 && k < 1 && Array.from({ length: 26 }, (_, i) => { const a = -Math.PI * (0.1 + 0.8 * rnd(i, 5)), v = 220 + 330 * rnd(i, 6), u = k * 1.1; return <circle key={i} cx={Math.cos(a) * v * u} cy={-40 + Math.sin(a) * v * u + 420 * u * u} r={(9 + 13 * rnd(i, 7)) * (1.1 - u * 0.8)} fill="#FFFFFF" opacity={c01(3 - 3 * u)} />; })}
  <path d={`M${-w / 2},40 Q${-w * 0.42},${-46 - 10 * k} ${-w * 0.2},${-50 - 16 * k} Q0,${-60 + 26 * k} ${w * 0.2},${-52 - 18 * k} Q${w * 0.42},${-44 - 8 * k} ${w / 2},40 Z`} fill="#FFFFFF" /><path d={`M${-w * 0.36},14 Q0,${-14 + 10 * k} ${w * 0.36},14`} stroke="#C6D8F0" strokeWidth={8} fill="none" strokeLinecap="round" /></g>); });
/** One of the four things that gave way, in a round picture. k: pine | glass | leaf | slope | belt; give 0..1 bends or breaks it. */
R('x009_card', (el, p, t, lt) => { const s = (el.s ?? 100) / 100, g = ez(c01(K(el.give, p, 0))), k = el.k ?? 'pine', id = `x9c${Math.round(el.x)}${Math.round(el.y)}`; return S(<g transform={`scale(${s * (0.6 + 0.4 * ez(lt / 0.5))})`}>
  <clipPath id={id}><circle r={92} /></clipPath><circle r={100} fill={C.paper} /><g clipPath={`url(#${id})`}><rect x={-100} y={-100} width={200} height={200} fill={k === 'glass' ? '#8CCBEA' : k === 'belt' ? '#6FA8D8' : '#5AA2DC'} />
    {k === 'pine' && <g><path d="M-100,60 Q0,40 100,60 V100 H-100Z" fill="#FFFFFF" /><rect x={-7} y={30} width={14} height={40} fill="#8A5642" />{[0, 1, 2].map((i) => <g key={i} transform={`translate(${26 * g * (i * 0.6)},${-i * 34 + 14 * g * i}) rotate(${16 * g * (i + 0.4)})`}><path d={`M${-52 + i * 9},38 Q0,${22} ${52 - i * 9},38 L0,${-34} Z`} fill="#2F8A6A" /><path d={`M${-30 + i * 5},10 L0,-34 L${30 - i * 5},10 Q0,-2 ${-30 + i * 5},10Z`} fill="#FFFFFF" /></g>)}</g>}
    {k === 'glass' && <g><path d="M-100,-10 L0,-62 L100,-10" stroke="#4E6474" strokeWidth={10} fill="none" />{[-1, 1].map((q) => <g key={q}>{[0, 1, 2, 3].map((i) => <path key={i} transform={`translate(${q * (24 + (i % 2) * 40) + q * 26 * g * rnd(i, q + 3)},${-24 + (i % 2) * 20 + 78 * g * (0.6 + 0.5 * rnd(i, 9))}) rotate(${q * 120 * g * rnd(i, 11)})`} d={i < 2 ? 'M-20,-16 L20,-6 L18,26 L-20,16Z' : 'M-14,30 L18,22 L8,54Z'} fill="#E2FAFE" stroke="#4E6474" strokeWidth={g > 0.03 ? 1.5 : 3} opacity={0.95} />)}</g>)}</g>}
    {k === 'leaf' && <g>{[[-56, -10], [0, -30], [56, -8], [-28, 24], [30, 26]].map(([x, y], i) => <g key={i} transform={`translate(${x},${y + 26 * g * (1 - Math.abs(x) / 90)}) rotate(${(x < 0 ? 1 : -1) * 20 * g + 3 * Math.sin(t + i)})`}><circle r={44} fill={['#2F8A58', '#4DB46C', '#3FA060', '#5FC47A', '#3A9A5C'][i]} /><circle cx={-10} cy={-12} r={12} fill="#A8E08A" opacity={0.5} /></g>)}</g>}
    {k === 'slope' && <g><path d="M-100,-40 Q-10,-20 100,64 V100 H-100Z" fill="#FFFFFF" /><path d="M-100,-10 Q-10,10 80,84" stroke="#C6D8F0" strokeWidth={8} fill="none" /><g transform={`translate(${-58 + 104 * g},${-50 + 68 * g}) rotate(${26 + 12 * g})`}><rect x={-30} y={-18} width={60} height={34} rx={14} fill="#E3EAF6" /><rect x={-30} y={-2} width={60} height={9} fill={C.flamingo} /></g></g>}
    {k === 'belt' && <g><path d={`M-100,${-70} Q${-10 + 20 * g},${-6 - 20 * g} 100,${46}`} stroke={C.ink} strokeWidth={26} fill="none" /><path d={`M-100,${-70} Q${-10 + 20 * g},${-6 - 20 * g} 100,${46}`} stroke="#5E6C9C" strokeWidth={14} fill="none" /><rect x={14} y={-6} width={52} height={40} rx={8} fill={C.flamingo} transform="rotate(26 40 14)" /><rect x={28} y={4} width={24} height={14} rx={4} fill={C.paper} transform="rotate(26 40 14)" /></g>}
  </g></g>); });
/** A slab of stone (or a hard floor). hard 0..1 lights its edge up. */
R('x009_stone', (el, p) => { const w = el.w ?? 420, h = K(el.hard, p, 0); return S(<g><path d={`M${-w / 2},-4 Q${-w / 2},-26 ${-w / 2 + 26},-28 H${w / 2 - 26} Q${w / 2},-26 ${w / 2},-4 L${w / 2 - 14},58 H${-w / 2 + 14}Z`} fill="#8C93B0" /><path d={`M${-w / 2 + 18},-24 H${w / 2 - 18}`} stroke={mix('#C4CAE0', C.lemon, h)} strokeWidth={8} strokeLinecap="round" />{Array.from({ length: Math.floor(w / 90) }, (_, i) => <path key={i} d={`M${-w / 2 + 50 + i * 90},${8 + 18 * rnd(i, 3)} l26,8`} stroke="#6E7594" strokeWidth={6} strokeLinecap="round" />)}</g>); });
R('x009_yolk', (el, p) => { const k = ez(c01(K(el.k, p, 1))); return S(<g transform={`scale(${k},${0.5 + 0.5 * k})`}><path d="M-150,16 Q-130,-14 -60,-10 Q0,-30 60,-10 Q140,-14 152,16 Q80,34 0,28 Q-90,36 -150,16Z" fill="#FFFFFF" /><ellipse cx={8} cy={0} rx={48} ry={20} fill={C.tangerine} /><ellipse cx={-4} cy={-6} rx={14} ry={5} fill="#FFE0A0" /></g>); });
/** A bar that grows up from its foot. h px (keys), w px. */
R('x009_barrow', (el, p) => { const w = el.w ?? 170, h = Math.max(0, K(el.h, p, 200)); const c = col(el.color ?? 'aqua'); return S(<g><rect x={-w / 2} y={-h} width={w} height={h} rx={Math.min(18, h / 2)} fill={c} stroke={C.paper} strokeWidth={h > 4 ? 6 : 0} /><rect x={-w / 2 + 14} y={-h + 14} width={16} height={Math.max(0, h - 34)} rx={8} fill="#FFFFFF" opacity={0.35} /><rect x={-w / 2 - 26} y={0} width={w + 52} height={10} rx={5} fill={C.paper} /></g>); });
/** Impact lines that burst out of a point. */
R('x009_impact', (el, p) => { const k = c01(K(el.k, p, 1)); const q = ez(k); return S(<g opacity={c01(4 - 4 * k) * 0.999 + 0.001}>{Array.from({ length: 13 }, (_, i) => { const a = -Math.PI * (i / 12), r0 = 60 + 190 * q, r1 = r0 + 90 * (1 - q * 0.5); return <line key={i} x1={Math.cos(a) * r0} y1={Math.sin(a) * r0 * 0.8} x2={Math.cos(a) * r1} y2={Math.sin(a) * r1 * 0.8} stroke={i % 2 ? C.lemon : C.paper} strokeWidth={14} strokeLinecap="round" />; })}</g>); });
R('x009_iceblock', (el) => { const w = el.w ?? 500; return S(<g><path d={`M${-w / 2},-70 H${w / 2} L${w / 2 - 20},50 H${-w / 2 + 20}Z`} fill="#8CC4EC" /><path d={`M${-w / 2},-70 L${-w / 2 + 50},-104 H${w / 2 - 40} L${w / 2},-70Z`} fill="#D8F1FC" />{[-0.3, 0, 0.28].map((x, i) => <path key={i} d={`M${w * x},-60 l24,34 l-14,26 l20,34`} stroke="#E8F8FF" strokeWidth={6} fill="none" opacity={0.8} />)}</g>); });
/** The stop, as a line of time: a tiny red block that stretches into a long green one. */
R('x009_stretchbar', (el, p) => { const k = ez(c01(K(el.k, p, 1))), w = 70 + 1130 * k; return S(<g><rect x={-620} y={-48} width={1240} height={96} rx={48} fill={C.navy} stroke={C.paper} strokeWidth={7} /><rect x={-600} y={-30} width={w} height={60} rx={30} fill={mix(C.flamingo, '#4DD6A0', k)} /><rect x={-582} y={-20} width={Math.max(0, w - 40)} height={12} rx={6} fill="#FFFFFF" opacity={0.4} /></g>); });
R('x009_stopbar', (el, p) => { const k = c01(K(el.k, p, 1)), w = Math.max(20, (el.w ?? 900) * k); return S(<g transform="translate(-370,0)"><rect x={0} y={-34} width={w} height={68} rx={Math.min(34, w / 2)} fill={col(el.color ?? 'aqua')} stroke={C.paper} strokeWidth={6} /></g>); });
/** A tree that tips over at its foot: the same fall as Ollie's. */
R('x009_tree', (el, p, t) => { const h = el.h ?? 500, a = K(el.tilt, p, 0); return S(<g transform={`rotate(${a})`}><path d={`M-24,0 L-14,${-h * 0.6} H14 L24,0Z`} fill="#A8693E" />{[[0, -0.86, 0.23], [-0.16, -0.7, 0.18], [0.17, -0.68, 0.18], [0.02, -0.62, 0.2]].map(([x, y, r], i) => <circle key={i} cx={x * h + 3 * Math.sin(t + i)} cy={y * h} r={r * h} fill={['#4FB56A', '#3FA25C', '#5CC476', '#46AC62'][i]} />)}<circle cx={-26} cy={-h * 0.92} r={h * 0.06} fill="#A8E08A" opacity={0.6} /></g>); });
/** Ten people; seven of them light up with grey hair and a cane. */
R('x009_elders', (el, p, t, lt) => { const k = c01(K(el.k, p, 1)); return S(<g>{Array.from({ length: 10 }, (_, i) => { const g = ez(lt * 1.6 - i * 0.12), on = i < 7 ? c01(k * 8 - i) : 0, c = mix('#5B7FC4', C.flamingo, on); return <g key={i} transform={`translate(${-675 + i * 150},${120 + 6 * Math.sin(t * 2 + i)}) scale(${0.001 + g})`}><path d="M-46,110 V20 Q-46,-34 0,-34 Q46,-34 46,20 V110 Q0,122 -46,110Z" fill={c} stroke={C.paper} strokeWidth={7} /><circle cy={-86} r={44} fill="#F6C99C" stroke={C.paper} strokeWidth={7} />{<path d="M-44,-92 A44,44 0 0 1 44,-92 Q0,-116 -44,-92Z" fill={mix('#7A4836', '#F1F3FA', on)} />}{on > 0.5 && <path d="M66,112 V14 Q66,-10 44,-8" stroke="#8A5642" strokeWidth={11} fill="none" strokeLinecap="round" />}</g>; })}</g>); });
R('x009_num', (el, p, t, lt) => { const s = (el.s ?? 100) / 100; const g = ez(lt / 0.5); return S(<g transform={`scale(${s * g}) rotate(${3 * Math.sin(t * 1.6)})`}><circle r={74} fill={[C.tangerine, C.cobalt, C.grape][(el.n ?? 1) - 1]} stroke={C.paper} strokeWidth={9} />{T(String(el.n ?? 1), 0, 6, 92, C.paper)}</g>); });
/** A tear-off calendar that counts the days in bed. */
R('x009_calendar', (el, p, t) => { const s = (el.s ?? 100) / 100, n = K(el.n, p, 1), f = n % 1; return S(<g transform={`scale(${s})`}><rect x={-90} y={-90} width={180} height={190} rx={20} fill={C.paper} /><path d="M-90,-46 V-70 Q-90,-90 -70,-90 H70 Q90,-90 90,-70 V-46Z" fill={C.flamingo} />{[-44, 44].map((x) => <rect key={x} x={x - 7} y={-106} width={14} height={34} rx={7} fill={C.navy} />)}{T(String(Math.floor(n)), 0, 34, 92, C.ink)}{f > 0.02 && n < 29.9 && <path d={`M-90,-46 H90 L${80 - 20 * f},${100 - 130 * f} Q0,${120 - 150 * f} ${-84 + 10 * f},${100 - 110 * f}Z`} fill="#E6ECF8" opacity={0.75} />}</g>); });
R('x009_hutlight', (el, p, t, lt) => { const g = ez(lt / 0.8); return S(<g transform={`scale(${0.7 + 0.3 * g})`} opacity={g}><circle cy={-90} r={250} fill="#FFE9A8" opacity={0.22 + 0.04 * Math.sin(t * 3)} /><rect x={-150} y={-160} width={300} height={170} fill="#A8693E" />{[0, 1, 2].map((i) => <rect key={i} x={-150} y={-122 + i * 42} width={300} height={6} fill="#8A5642" />)}<path d="M-200,-150 L0,-300 L200,-150Z" fill="#E3B45C" /><rect x={-40} y={-114} width={80} height={124} fill="#FFE9A8" /></g>); });
/** Five people, one of them fades: about one in five. */
R('x009_fivepeople', (el, p, t, lt) => { const s = (el.s ?? 100) / 100, k = c01(K(el.k, p, 1)); return S(<g transform={`scale(${s})`}>{[0, 1, 2, 3, 4].map((i) => { const g = ez(lt * 1.8 - i * 0.16), on = i === 2 ? k : 0; return <g key={i} transform={`translate(${-320 + i * 160},${5 * Math.sin(t * 2 + i) * (1 - on)}) scale(${0.001 + g})`}><path d="M-52,130 V26 Q-52,-34 0,-34 Q52,-34 52,26 V130 Q0,142 -52,130Z" fill={mix('#5B8DE0', '#A8B0CC', on)} stroke={on > 0.1 ? C.flamingo : C.paper} strokeWidth={8} /><circle cy={-92} r={50} fill={mix('#F6C99C', '#D2D6E4', on)} stroke={on > 0.1 ? C.flamingo : C.paper} strokeWidth={8} /><path d="M-50,-98 A50,50 0 0 1 50,-98 Q0,-126 -50,-98Z" fill="#F1F3FA" /></g>; })}</g>); });
R('x009_clapper', (el, p, t, lt) => { const s = (el.s ?? 100) / 100; const a = -26 * Math.max(0, 1 - ((lt * 1.1) % 1.8) * 4); return S(<g transform={`scale(${s})`}><rect x={-120} y={-30} width={240} height={140} rx={12} fill={C.ink} stroke={C.paper} strokeWidth={7} /><g transform={`rotate(${a} -112 -42)`}><rect x={-120} y={-72} width={240} height={38} rx={8} fill={C.paper} />{[0, 1, 2, 3].map((i) => <path key={i} d={`M${-100 + i * 60},-70 h28 l-18,34 h-28Z`} fill={C.ink} />)}</g><path d="M-24,12 L36,42 L-24,72Z" fill={C.lemon} /></g>); });
R('x009_hearts', (el, p, t, lt) => S(<g>{Array.from({ length: 9 }, (_, i) => { const u = (lt * 0.34 + i / 9) % 1; const s = 0.5 + 0.7 * rnd(i, 2); return <path key={i} transform={`translate(${-330 + 660 * u},${-60 - 170 * Math.sin(u * Math.PI) + 50 * (rnd(i, 3) - 0.5)}) scale(${s * Math.sin(u * Math.PI)})`} d="M0,34 C-64,-8 -40,-54 -8,-38 Q0,-32 0,-24 Q0,-32 8,-38 C40,-54 64,-8 0,34Z" fill={i % 2 ? C.flamingo : '#FF9DB4'} />; })}</g>));
