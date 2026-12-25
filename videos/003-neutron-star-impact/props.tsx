// Video 003 (neutron star impact): its own props. Flat shapes, palette colours, light from the
// top right, no faces, no blur. Each prop acts out one idea and takes keyframed values (k, f,
// tilt...) so make_scenes.py can land the action on the narrator's word.
import React from 'react';
import { registerElement } from '../../shared/engine/registry';
import { kf, step } from '../../shared/engine/kf';
import { C, col } from '../../shared/brand/palette';
import { OrbitRing } from '../../shared/engine/curve';
import { S, c01, ez, rnd, mix, label } from '../../shared/engine/props';
import { NSBody, StarBody, EarthBody, Glow } from './bodies';

const K = (v: any, p: number, fb = 0) => kf(v, p, fb);
const RIM = '#C9CCDA';


/** x003_atoms: loose protons and electrons (k 0) are pressed together into a tight ball of neutrons (k 1). */
registerElement('x003_atoms', (el, p, t) => {
  const k = c01(K(el.k, p, 0)), R = el.R ?? 300, e = ez(k), q = 62;
  const cells: [number, number][] = []; // a hexagon of 19 places
  for (let a = -2; a <= 2; a++) for (let b = -2; b <= 2; b++) if (Math.abs(a + b) <= 2) cells.push([(a + b / 2) * q * 1.02, b * q * 0.89]);
  const ball = (r: number, c: string, hi: string) => <><circle r={r} fill={c} /><circle cx={r * 0.28} cy={-r * 0.3} r={r * 0.42} fill={hi} opacity={0.55} /></>;
  const done = ez((k - 0.7) / 0.3), sep = 44 * (1 - e);
  return S(
    <g>
      <Glow r0={60 + 60 * done} r1={R * (1.05 - 0.2 * e)} c="#8FC2FF" o={0.25 + 0.4 * done} />
      {cells.map(([tx, ty], i) => {
        const ga = i * 2.39996, gr = R * (0.28 + 0.72 * Math.sqrt((i + 0.5) / 19)), px = Math.cos(ga) * gr, py = Math.sin(ga) * gr * 0.86;
        const cx = px + (tx - px) * e + Math.sin(t * 2 + i) * 8 * (1 - e) + Math.sin(t * 17 + i * 3) * 1.6 * done, cy = py + (ty - py) * e + Math.cos(t * 2.3 + i) * 8 * (1 - e), o = t * 1.6 + i * 1.3;
        return (
          <g key={i} transform={`translate(${cx},${cy})`}>
            {done < 1 && <><circle r={sep} fill="none" stroke="#9FE8E0" strokeWidth={2} opacity={0.45 * (1 - e)} /><g transform={`scale(${1 - done})`}>{ball(27, C.flamingo, '#FFC2DD')}</g><g transform={`translate(${Math.cos(o) * sep},${Math.sin(o) * sep}) scale(${1 - done})`}>{ball(13, C.aqua, '#D6FFF7')}</g></>}
            {done > 0 && <g transform={`scale(${done})`}>{ball(q * 0.49, '#C9D8F5', '#FFFFFF')}</g>}
          </g>
        );
      })}
    </g>,
  );
});

/** x003_chart: a chart recorder. The paper scrolls; after `on` (fraction) a pulse appears every `period` seconds. */
registerElement('x003_chart', (el, p, t, lt, sceneSec) => {
  // The paper runs on the global clock, so a chart carried into the next scene keeps scrolling without a jump.
  // on: scene fraction when the pulses start (negative = they were already running).
  const w = el.w ?? 760, h = el.h ?? 300;
  const on = el.on ?? 0;
  const period = el.period ?? 1.33;
  const speed = 140; // px per second
  const onT = on < 0 ? -1e9 : t - (p - on) * sceneSec; // global time when the pulses start
  const pts: string[] = [];
  for (let x = -w / 2 + 20; x <= w / 2 - 60; x += 6) {
    const age = (w / 2 - 60 - x) / speed; // seconds ago this bit of paper was under the pen
    const when = t - age;
    let y = Math.sin(when * 23) * 4 + Math.sin(when * 41 + 1) * 3;
    if (when > onT) {
      const ph = (((when % period) + period) % period) / period;
      y -= ph < 0.06 ? Math.sin((ph / 0.06) * Math.PI) * 70 : 0;
    }
    pts.push(`${x.toFixed(1)},${y.toFixed(1)}`);
  }
  return S(
    <g>
      <rect x={-w / 2 - 30} y={-h / 2 - 30} width={w + 60} height={h + 90} rx={26} fill={C.grid} />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={10} fill={C.paper} />
      {Array.from({ length: 9 }, (_, i) => <line key={i} x1={-w / 2} x2={w / 2} y1={-h / 2 + (i + 1) * (h / 10)} y2={-h / 2 + (i + 1) * (h / 10)} stroke={C.aqua} strokeWidth={1.5} opacity={0.35} />)}
      {Array.from({ length: 12 }, (_, i) => {
        const x = -w / 2 + ((i * 80 - t * speed) % w + w) % w;
        return <line key={'v' + i} x1={x} x2={x} y1={-h / 2} y2={h / 2} stroke={C.aqua} strokeWidth={1.5} opacity={0.3} />;
      })}
      <polyline points={pts.join(' ')} fill="none" stroke={C.ink} strokeWidth={4} strokeLinejoin="round" />
      <rect x={w / 2 - 60} y={-6} width={70} height={12} rx={6} fill={C.flamingo} />
      <circle cx={w / 2 - 60} cy={0} r={9} fill={C.ink} />
      <circle cx={-w / 2 + 10} cy={h / 2 + 32} r={14} fill={C.lemon} />
      <circle cx={-w / 2 + 50} cy={h / 2 + 32} r={14} fill={C.aqua} opacity={0.6 + 0.4 * Math.sin(t * 4)} />
    </g>,
  );
});

/** x003_car: a small car whose wheels turn while it moves (the engine moves it with x keyframes). */
registerElement('x003_car', (el, p, t) => {
  const s = (el.s ?? 160) / 160;
  const spin = t * 400;
  const c = col(el.color ?? 'aqua');
  return S(
    <g transform={`scale(${s})`}>
      <path d="M-80,30 L-80,0 Q-78,-14 -60,-16 L-36,-16 L-18,-46 Q-12,-54 0,-54 L42,-54 Q54,-54 60,-44 L76,-16 Q90,-14 90,0 L90,30Z" fill={c} />
      <path d="M-80,30 L-80,8 L90,8 L90,30Z" fill={mix(c, C.deep, 0.3)} />
      <path d="M-12,-44 L-4,-48 L38,-48 Q46,-48 50,-42 L60,-20 L-24,-20Z" fill={C.paper} opacity={0.85} />
      <rect x={70} y={-8} width={18} height={10} rx={4} fill={C.lemon} />
      {[-48, 54].map((x) => (
        <g key={x} transform={`translate(${x},32) rotate(${spin})`}>
          <circle r={24} fill={C.ink} />
          <circle r={10} fill={RIM} />
          <rect x={-2} y={-22} width={4} height={14} fill={RIM} />
        </g>
      ))}
    </g>,
  );
});

/** x003_cube: a sugar cube. s = size. */
registerElement('x003_cube', (el) => {
  const s = el.s ?? 90;
  const d = s * 0.32;
  return S(
    <g>
      <path d={`M${-s / 2},${-s / 2} L${-s / 2 + d},${-s / 2 - d} L${s / 2 + d},${-s / 2 - d} L${s / 2},${-s / 2}Z`} fill={C.paper} />
      <path d={`M${s / 2},${-s / 2} L${s / 2 + d},${-s / 2 - d} L${s / 2 + d},${s / 2 - d} L${s / 2},${s / 2}Z`} fill="#FFFFFF" />
      <rect x={-s / 2} y={-s / 2} width={s} height={s} fill={mix(C.paper, C.deep, 0.14)} />
      {Array.from({ length: 10 }, (_, i) => <circle key={i} cx={-s / 2 + s * rnd(i, 7)} cy={-s / 2 + s * rnd(i, 8)} r={2.5} fill={C.paper} opacity={0.8} />)}
    </g>,
  );
});

/** A flat mountain with a snow cap (light from the top right). */
const Mountain = (w: number) => (
  <g>
    <path d={`M${-w / 2},0 L${-w * 0.05},${-w * 0.62} L${w / 2},0Z`} fill={mix(C.grape, C.deep, 0.25)} />
    <path d={`M${-w * 0.05},${-w * 0.62} L${w / 2},0 L${w * 0.12},0Z`} fill={C.grape} />
    <path d={`M${-w * 0.05},${-w * 0.62} L${-w * 0.16},${-w * 0.47} L${-w * 0.07},${-w * 0.5} L${0.02 * w},${-w * 0.44} L${w * 0.08},${-w * 0.5}Z`} fill={C.paper} />
  </g>
);
registerElement('x003_mountain', (el) => S(Mountain(el.w ?? 260)));

/** x003_balance: a balance scale; tilt in degrees (negative = left side down). Left holds a cube, right a mountain. */
registerElement('x003_balance', (el, p) => {
  const tilt = K(el.tilt, p, 0);
  const L = el.L ?? 320;
  const rad = (tilt * Math.PI) / 180;
  const pan = (side: number) => ({ x: side * L * Math.cos(rad), y: side * L * Math.sin(rad) });
  const l = pan(-1), r = pan(1);
  const cube = el.cube ?? 46;
  return S(
    <g>
      <path d="M-70,250 L70,250 L20,220 L-20,220Z" fill={C.grid} />
      <rect x={-10} y={-10} width={20} height={240} rx={8} fill={RIM} />
      <g transform={`rotate(${tilt})`}><rect x={-L} y={-8} width={L * 2} height={16} rx={8} fill={C.paper} /></g>
      <circle r={18} fill={C.lemon} />
      {[l, r].map((q, i) => (
        <g key={i} transform={`translate(${q.x},${q.y})`}>
          <line x1={-60} y1={110} x2={0} y2={0} stroke={RIM} strokeWidth={3} />
          <line x1={60} y1={110} x2={0} y2={0} stroke={RIM} strokeWidth={3} />
          <path d="M-90,110 L90,110 Q70,140 0,140 Q-70,140 -90,110Z" fill={C.paper} />
          {i === 0 && (
            <g transform={`translate(0,${110 - cube / 2 - 6})`}>
              <rect x={-cube / 2} y={-cube / 2} width={cube} height={cube} fill={mix(C.paper, C.deep, 0.14)} />
              <path d={`M${-cube / 2},${-cube / 2} L${-cube / 2 + 12},${-cube / 2 - 12} L${cube / 2 + 12},${-cube / 2 - 12} L${cube / 2},${-cube / 2}Z`} fill={C.paper} />
            </g>
          )}
          {i === 1 && el.right !== 'none' && <g transform="translate(0,108)">{Mountain(170)}</g>}
        </g>
      ))}
    </g>,
  );
});

/** x003_blender: a kitchen blender; the blade and the swirl spin. */
registerElement('x003_blender', (el, p, t) => {
  const s = (el.s ?? 260) / 260;
  const a = (t * 1400) % 360;
  return S(
    <g transform={`scale(${s})`}>
      <path d="M-70,-150 L70,-150 L52,60 L-52,60Z" fill={C.aqua} opacity={0.28} />
      <path d="M-70,-150 L70,-150 L52,60 L-52,60Z" fill="none" stroke={C.paper} strokeWidth={6} />
      <rect x={-80} y={-172} width={160} height={24} rx={10} fill={C.flamingo} />
      <g transform={`translate(0,40) scale(1,0.3) rotate(${a})`}>
        <rect x={-46} y={-6} width={92} height={12} rx={6} fill={RIM} />
        <rect x={-6} y={-46} width={12} height={92} rx={6} fill={RIM} />
      </g>
      {[0, 1, 2].map((i) => <ellipse key={i} cx={0} cy={-20 - i * 40} rx={40 - i * 4} ry={8} fill="none" stroke={C.paper} strokeWidth={3} opacity={0.35} strokeDasharray="20 14" strokeDashoffset={-t * 300} />)}
      <path d="M-70,60 L70,60 L84,150 L-84,150Z" fill={C.grape} />
      <path d="M10,60 L70,60 L84,150 L26,150Z" fill={mix(C.grape, C.paper, 0.15)} />
      <circle cx={0} cy={110} r={16} fill={C.lemon} />
    </g>,
  );
});

/** x003_card: a credit card (k 0..1 = tumble while it flies; the engine moves it). */
registerElement('x003_card', (el, p, t, lt) => {
  const spin = K(el.spin, p, 0);
  return S(
    <g transform={`rotate(${spin})`}>
      <rect x={-80} y={-50} width={160} height={100} rx={12} fill={C.cobalt} />
      <rect x={-80} y={-26} width={160} height={20} fill={C.ink} />
      <rect x={-60} y={12} width={34} height={24} rx={5} fill={C.lemon} />
      <rect x={-10} y={20} width={70} height={8} rx={4} fill={C.paper} opacity={0.7} />
    </g>,
  );
});

/** x003_pen: a pen (it tumbles as it flies). */
registerElement('x003_pen', (el, p, t, lt) => S(
  <g transform={`rotate(${(el.spin ?? 0) * lt + (el.rot0 ?? 0)})`}>
    <rect x={-70} y={-9} width={120} height={18} rx={9} fill={C.flamingo} />
    <path d="M50,-9 L78,0 L50,9Z" fill={C.paper} />
    <rect x={-60} y={-14} width={40} height={6} rx={3} fill={RIM} />
  </g>,
));

/** x003_shell: a lopsided supernova. k 0..1 = it blows outward: a hot glow, streaming filaments and a ragged shell of
 *  glowing knots that spread and thin. The blast reaches further on the left (so the star is kicked to the right). */
registerElement('x003_shell', (el, p, t) => {
  const k = c01(K(el.k, p, 0));
  const R = (el.r ?? 420) * ez(k);
  if (R < 4) return null;
  const gid = 'nova' + Math.round(el.r ?? 420);
  const reach = (a: number) => R * (1 + 0.08 * Math.sin(a * 3 + 1) + 0.05 * Math.sin(a * 7 + 2) - 0.2 * Math.cos(a));
  const cols = [C.tangerine, C.flamingo, C.lemon, C.tangerine, C.red];
  const fade = 1 - 0.18 * ez((k - 0.7) / 0.3);
  return S(
    <g opacity={fade}>
      <defs><radialGradient id={gid}>
        <stop offset={0} stopColor={C.paper} stopOpacity={0.95 * (1 - 0.35 * k)} /><stop offset={0.14} stopColor={mix(C.lemon, C.paper, 0.3)} stopOpacity={0.85 * (1 - 0.3 * k)} />
        <stop offset={0.42} stopColor={C.tangerine} stopOpacity={0.6} /><stop offset={0.78} stopColor={C.flamingo} stopOpacity={0.4} /><stop offset={1} stopColor={C.flamingo} stopOpacity={0} />
      </radialGradient></defs>
      <circle cx={-R * 0.16} r={R * 1.18} fill={`url(#${gid})`} />
      {Array.from({ length: 46 }, (_, i) => { // billowing gas inside the blast
        const a = i * 2.39996, u = 0.3 + 0.62 * Math.sqrt((i + 1) / 46), q = reach(a) * u;
        return <circle key={'b' + i} cx={Math.cos(a) * q} cy={Math.sin(a) * q} r={R * (0.1 + 0.09 * rnd(i, 92)) * (1 + 0.05 * Math.sin(t * 1.6 + i))} fill={cols[(i * 2) % 5]} opacity={0.13} />;
      })}
      {Array.from({ length: 70 }, (_, i) => { // filaments streaming outwards, no two alike
        const a = (i / 70) * Math.PI * 2 + (rnd(i, 81) - 0.5) * 0.2;
        const q = reach(a), a1 = a + (rnd(i, 82) - 0.5) * 0.3;
        const f0 = 0.3 + 0.4 * rnd(i, 83), f1 = Math.min(1.02, f0 + 0.2 + 0.3 * rnd(i, 84));
        const m = (f0 + f1) / 2, am = (a + a1) / 2 + (rnd(i, 93) - 0.5) * 0.18;
        return <path key={'f' + i} d={`M${Math.cos(a) * q * f0},${Math.sin(a) * q * f0} Q${Math.cos(am) * q * m},${Math.sin(am) * q * m} ${Math.cos(a1) * q * f1},${Math.sin(a1) * q * f1}`}
          fill="none" stroke={cols[i % 5]} strokeWidth={R * (0.004 + 0.012 * rnd(i, 85))} strokeLinecap="round" opacity={0.35 + 0.35 * rnd(i, 94)} />;
      })}
      {Array.from({ length: 210 }, (_, i) => { // the ragged shell: knots of hot gas, many small and a few big
        const a = (i / 210) * Math.PI * 2 + (rnd(i, 86) - 0.5) * 0.2;
        const q = reach(a) * (1.03 - 0.3 * rnd(i, 87) * rnd(i, 99)) * (1 + 0.01 * Math.sin(t * 2 + i));
        const s = R * (0.008 + 0.038 * rnd(i, 88) * rnd(i, 100));
        const x = Math.cos(a) * q, y = Math.sin(a) * q;
        return <g key={i}><circle cx={x} cy={y} r={s * 1.9} fill={cols[i % 5]} opacity={0.22} /><circle cx={x} cy={y} r={s} fill={i % 4 === 0 ? C.lemon : cols[i % 5]} opacity={0.85} /></g>;
      })}
      {Array.from({ length: 26 }, (_, i) => { // sparks thrown ahead
        const a = rnd(i, 89) * Math.PI * 2;
        const q = reach(a) * (1.04 + 0.16 * rnd(i, 90));
        return <circle key={'s' + i} cx={Math.cos(a) * q} cy={Math.sin(a) * q} r={2.5 + 3 * rnd(i, 91)} fill={i % 3 ? C.paper : C.lemon} opacity={0.4 + 0.5 * Math.abs(Math.sin(t * 3 + i))} />;
      })}
    </g>,
  );
});

/** x003_arrows: a field of n small arrows (pulsars), each drifting its own way. glow 0..1 lights a few; fade 0..1 dims the rest. */
registerElement('x003_arrows', (el, p, t, lt) => {
  const n = el.n ?? 233;
  const w = el.w ?? 1500, h = el.h ?? 620;
  const glow = K(el.glow, p, 0), fade = K(el.fade, p, 0), move = K(el.move, p, 1);
  const g = ez(lt / 0.9);
  return S(
    <g opacity={g}>
      {Array.from({ length: n }, (_, i) => {
        const a = rnd(i, 31) * Math.PI * 2;
        const sp = 18 + rnd(i, 32) * 30;
        // global clock (t), so the field carries into the next scene without a jump
        const x = -w / 2 + ((rnd(i, 33) * w + Math.cos(a) * sp * t * move) % w + w) % w;
        const y = -h / 2 + ((rnd(i, 34) * h + Math.sin(a) * sp * t * move) % h + h) % h;
        const lit = i % 9 === 0;
        const c = lit ? (i % 2 ? C.cobalt : C.lemon) : C.paper;
        const o = lit ? 0.8 + 0.2 * glow : 0.9 * (1 - 0.8 * fade);
        const s = (lit ? 1.35 + 0.5 * glow : 1.2) * (el.big ?? 1);
        return (
          <g key={i} transform={`translate(${x.toFixed(1)},${y.toFixed(1)}) rotate(${(a * 180) / Math.PI}) scale(${s})`} opacity={o}>
            <line x1={-26} x2={0} y1={0} y2={0} stroke={c} strokeWidth={3} strokeLinecap="round" opacity={0.45} /><circle cx={4} r={10} fill={c} opacity={0.25} /><circle cx={4} r={5.5} fill={c} />
          </g>
        );
      })}
    </g>,
  );
});

/** x003_system: the Solar System seen from above. AU radii are square-root scaled (k px per sqrt AU).
 *  nsx/nsy = where the neutron star is (keyframed, px from the Sun); bend 0..1 pulls the outer orbits towards it;
 *  peel 0..1 bends Earth's orbit into a path towards the neutron star; sunx = the Sun's small drift. */
registerElement('x003_system', (el, p, t) => {
  const k = el.k ?? 70;
  const nsx = K(el.nsx, p, 900), nsy = K(el.nsy, p, -300);
  const bend = K(el.bend, p, 0), peel = K(el.peel, p, 0), sunx = K(el.sunx, p, 0);
  const show = K(el.ns, p, 1);
  const AU = [0.39, 0.72, 1, 1.52, 5.2, 9.5, 19.2, 30];
  const max = el.max ?? 8; // draw only the innermost `max` planets
  const PC = [RIM, C.tangerine, C.cobalt, C.red, C.tangerine, C.lemon, C.aqua, C.cobalt];
  const orbit = (R: number, i: number) => {
    const pts: string[] = [];
    for (let j = 0; j <= 72; j++) {
      const a = (j / 72) * Math.PI * 2;
      let x = Math.cos(a) * R, y = Math.sin(a) * R;
      const dx = nsx - x, dy = nsy - y, d = Math.hypot(dx, dy);
      const pull = (i >= 4 ? bend : bend * 0.25) * Math.min(60, 9000 / Math.max(60, d));
      x += (dx / d) * pull; y += (dy / d) * pull;
      if (i === 2 && peel > 0) {
        const toward = c01(1 - Math.abs(((a - Math.atan2(nsy, nsx) + Math.PI * 3) % (Math.PI * 2)) - Math.PI) / 1.2);
        x += (nsx - x) * 0.45 * peel * toward; y += (nsy - y) * 0.45 * peel * toward;
      }
      pts.push(`${(x + sunx).toFixed(1)},${y.toFixed(1)}`);
    }
    return pts.join(' ');
  };
  return S(
    <g>
      {AU.slice(0, max).map((au, i) => <polyline key={i} points={orbit(Math.sqrt(au) * k, i)} fill="none" stroke={i === 2 ? C.aqua : C.paper} strokeWidth={i === 2 ? 5 : 3} strokeDasharray="8 11" opacity={i === 2 ? 0.95 : 0.5} />)}
      {AU.slice(0, max).map((au, i) => {
        const R = Math.sqrt(au) * k;
        const a = t * (0.5 / Math.sqrt(au)) + i * 1.7;
        const q = [8, 11, 15, 9, 24, 20, 16, 16][i], x = Math.cos(a) * R + sunx, y = Math.sin(a) * R;
        return (
          <g key={'p' + i} transform={`translate(${x},${y})`}>
            {i === 2 ? <EarthBody r={q} t={t} /> : <><circle r={q * 1.5} fill={PC[i]} opacity={0.22} /><circle r={q} fill={PC[i]} /><circle cx={q * 0.25} cy={-q * 0.28} r={q * 0.45} fill={C.paper} opacity={0.35} /></>}
            {i === 5 && <ellipse rx={q * 1.8} ry={q * 0.45} fill="none" stroke={C.paper} strokeWidth={4} opacity={0.8} transform="rotate(-14)" />}
          </g>
        );
      })}
      <g transform={`translate(${sunx},0)`}><StarBody R={k * 0.3} t={t} /></g>
      {show > 0 && (
        <g transform={`translate(${nsx},${nsy})`} opacity={show}>
          <NSBody r={el.nr ?? 20} t={t} cold={1} />
        </g>
      )}
    </g>,
  );
});

/** x003_lens: stars bent around an invisible heavy point. k 0..1 = strength. mask: 'none' | 'scope' | 'binoc'. */
registerElement('x003_lens', (el, p, t) => {
  const k = K(el.k, p, 0);
  const R = el.R ?? 420;
  const mask = el.mask ?? 'none';
  const id = `l3${Math.round(R)}${mask}`;
  const stars = Array.from({ length: 120 }, (_, i) => {
    const a = rnd(i, 51) * Math.PI * 2 + t * 0.01;
    const d0 = 20 + Math.sqrt(rnd(i, 52)) * R;
    const E = 90 * k; // ring radius
    const d = 0.5 * (d0 + Math.sqrt(d0 * d0 + 4 * E * E));
    const stretch = 1 + (E * E) / (d0 * d0 + 400) * 6;
    const x = Math.cos(a) * d, y = Math.sin(a) * d;
    const size = 3 + rnd(i, 53) * 5;
    return (
      <ellipse key={i} cx={x} cy={y} rx={size * Math.min(9, stretch)} ry={size * Math.max(0.5, 1 / Math.sqrt(stretch))} fill={i % 6 ? C.paper : C.lemon}
        opacity={0.5 + 0.5 * Math.sin(t * 2 + i)} transform={`rotate(${(a * 180) / Math.PI + 90},${x},${y})`} />
    );
  });
  const clip = mask === 'scope' ? <circle r={R} /> : mask === 'binoc' ? <><circle cx={-R * 0.52} r={R * 0.55} /><circle cx={R * 0.52} r={R * 0.55} /></> : null;
  return S(
    <g>
      {clip && <defs><clipPath id={id}>{clip}</clipPath></defs>}
      {clip && <defs><radialGradient id={id + 'g'}><stop offset={0} stopColor="#3A4FB0" /><stop offset={0.7} stopColor="#2A2E84" /><stop offset={1} stopColor="#211F66" /></radialGradient></defs>}
      {clip && (mask === 'scope' ? <circle r={R} fill={`url(#${id}g)`} /> : <><circle cx={-R * 0.52} r={R * 0.55} fill="#2C3590" /><circle cx={R * 0.52} r={R * 0.55} fill="#2C3590" /></>)}
      <g clipPath={clip ? `url(#${id})` : undefined}>{stars}</g>
      {mask === 'scope' && <circle r={R} fill="none" stroke="#C9CCDA" strokeWidth={26} />}
      {mask === 'binoc' && <><circle cx={-R * 0.52} r={R * 0.55} fill="none" stroke="#C9CCDA" strokeWidth={22} /><circle cx={R * 0.52} r={R * 0.55} fill="none" stroke="#C9CCDA" strokeWidth={22} /></>}
    </g>,
  );
});

/** x003_beach: sand on the left, sea on the right. level = how far up the beach the water reaches (0 low, 1 high, >1 floods). */
registerElement('x003_beach', (el, p, t) => {
  const w = el.w ?? 1920;
  const lvl = K(el.level, p, 0.3) + Math.sin(t * 1.2) * 0.02;
  const shore = w * 0.25 - lvl * w * 0.38; // x where water ends
  return S(
    <g>
      <path d={`M${-w / 2},0 L${w / 2},-60 L${w / 2},420 L${-w / 2},420Z`} fill={mix(C.lemon, C.tangerine, 0.25)} />
      <path d={`M${-w / 2},40 L${w / 2},-20 L${w / 2},420 L${-w / 2},420Z`} fill={mix(C.lemon, C.deep, 0.2)} opacity={0.35} />
      <path d={`M${shore},${-30} Q${shore - 40},${60} ${shore - 10},${420} L${w / 2},420 L${w / 2},-70 Z`} fill={C.cobalt} />
      <path d={`M${shore},${-30} Q${shore - 40},${60} ${shore - 10},${420}`} fill="none" stroke={C.paper} strokeWidth={10} opacity={0.8} />
      <path d={`M${shore - 26},${-26} Q${shore - 70},${60} ${shore - 40},${420}`} fill="none" stroke={C.paper} strokeWidth={6} opacity={0.35 + 0.2 * Math.sin(t * 1.2)} />
      {Array.from({ length: 14 }, (_, i) => { const x = shore + 90 + (i % 7) * 190 + (i > 6 ? 90 : 0) + Math.sin(t * 0.8 + i) * 16, y = 10 + (i > 6 ? 150 : 45) + 26 * rnd(i, 24); return x < w / 2 - 40 ? <path key={i} d={`M${x},${y} q30,-16 60,0 q30,16 60,0`} fill="none" stroke={C.paper} strokeWidth={5} strokeLinecap="round" opacity={0.45} /> : null; })}
      {Array.from({ length: 34 }, (_, i) => { const x = -w / 2 + 30 + rnd(i, 25) * w * 0.8, y = 30 + rnd(i, 26) * 220; return x < shore - 110 ? <circle key={i} cx={x} cy={y} r={3 + 3 * rnd(i, 27)} fill={mix(C.lemon, C.tangerine, 0.75)} opacity={0.6} /> : null; })}
      <g transform={`translate(${-w / 2 + 130},24) scale(0.78) rotate(${1.5 * Math.sin(t * 0.9)})`}>
        <path d="M-12,10 Q-22,-150 26,-300 L44,-294 Q4,-150 16,10Z" fill="#9A6236" />
        {[-170, -140, -100, -45, -10, 25].map((q, i) => <path key={q} d="M0,0 Q70,-46 150,14 Q80,-6 0,12Z" fill={i % 2 ? '#2FA874' : '#24906A'} transform={`translate(35,-296) rotate(${q + 3 * Math.sin(t * 1.4 + i)})`} />)}
      </g>
    </g>,
  );
});

/** x003_towel: a striped beach towel and a bucket. */
registerElement('x003_towel', () => S(
  <g>
    <path d="M-110,0 L90,-20 L110,30 L-90,50Z" fill={C.flamingo} />
    {[0, 1, 2].map((i) => <path key={i} d={`M${-70 + i * 60},-4 L${-50 + i * 60},-6 L${-30 + i * 60},44 L${-50 + i * 60},46Z`} fill={C.paper} opacity={0.8} />)}
    <path d="M140,-40 L190,-40 L182,20 L148,20Z" fill={C.lemon} />
    <path d="M140,-40 Q165,-80 190,-40" fill="none" stroke={C.paper} strokeWidth={4} />
  </g>,
));

/** x003_ground: a slice of ground. flex = how much the rock bends (0..1); crack 0..1 draws cracks; puff 0..1 a volcano puff. */
registerElement('x003_ground', (el, p, t) => {
  const w = el.w ?? 2000;
  const flex = K(el.flex, p, 0), crack = K(el.crack, p, 0), puff = K(el.puff, p, 0);
  const amp = 6 + flex * 70;
  const calm = (x: number) => 1 - 0.94 * ez((Math.abs(x) - 300) / 430);
  const top = (x: number, ph = 0) => Math.sin(x / 260 + t * 1.6 + ph) * amp * calm(x);
  const wave = (yy: number, ph: number) => {
    const pts: string[] = [];
    for (let x = -w / 2; x <= w / 2; x += 20) pts.push(`${x},${(yy + top(x, ph)).toFixed(1)}`);
    return pts.join(' ');
  };
  const layer = (y0: number, c: string, ph: number) => <polygon points={`${wave(y0, ph)} ${w / 2},520 ${-w / 2},520`} fill={c} />;
  const vx = 380;
  return S(
    <g>
      {puff > 0 && (
        <g transform={`translate(${vx},${top(vx) + 14}) scale(1,${ez(puff * 2.5)})`}>
          {[0, 1, 2, 3, 4].map((i) => { // smoke rising out of the crater
            const u = (t * 0.22 + i / 5) % 1;
            return <circle key={i} cx={Math.sin(u * 5 + i) * 16 + u * 40} cy={-118 - u * 130} r={(16 + 34 * u) * puff} fill={RIM} opacity={0.75 * (1 - u) * puff} />;
          })}
          {Array.from({ length: 9 }, (_, i) => { // glowing rocks thrown up
            const u = (t * 0.7 + rnd(i, 95)) % 1, vxx = (rnd(i, 96) - 0.5) * 220;
            return <circle key={'r' + i} cx={vxx * u} cy={-112 - 300 * u * (1 - u) * (0.6 + 0.5 * rnd(i, 97))} r={5 + 5 * rnd(i, 98)} fill={i % 2 ? C.tangerine : C.lemon} opacity={puff * (1 - u * 0.6)} />;
          })}
          <path d="M-130,0 L-32,-114 L32,-114 L130,0Z" fill={mix(C.tangerine, C.deep, 0.5)} />
          <path d="M32,-114 L130,0 L46,0 L14,-114Z" fill={mix(C.tangerine, C.deep, 0.35)} />
          <path d="M-32,-114 L32,-114 L26,-92 Q16,-60 8,-88 Q0,-40 -9,-86 Q-18,-66 -26,-94Z" fill={C.red} />
        </g>
      )}
      {layer(0, mix(C.aqua, C.deep, 0.35), 0)}
      {layer(80, mix(C.tangerine, C.deep, 0.3), 0.3)}
      {layer(190, mix(C.flamingo, C.deep, 0.45), 0.6)}
      {Array.from({ length: 70 }, (_, i) => { const x = -w / 2 + 20 + i * (w / 70), y = top(x) + 6, b = 3 * Math.sin(t * 1.4 + i); return <path key={'g' + i} d={`M${x - 5},${y} l${b - 3},-15 M${x},${y} l${b},-20 M${x + 5},${y} l${b + 3},-14`} stroke="#4FC79A" strokeWidth={3.5} strokeLinecap="round" opacity={0.9} />; })}
      {[[-520, 1], [-390, 0], [-300, 2], [-170, 1], [-40, 2], [90, 0], [200, 1], [560, 1], [660, 2]].map(([x, kind], i) => { // trees and houses sway with the ground
        const y = top(x) + 4, lean = ((top(x + 12) - top(x - 12)) / 24) * 45 + (kind ? 2 * Math.sin(t * 1.3 + i) : 0);
        return (
          <g key={'h' + i} transform={`translate(${x},${y}) rotate(${lean})`} opacity={x > 100 && x < 640 ? 1 - ez(puff * 3) : 1}>
            {kind === 0 ? <><rect x={-34} y={-46} width={68} height={48} fill="#F3E3C8" /><path d="M-44,-44 L0,-82 L44,-44Z" fill={C.red} /><rect x={-8} y={-26} width={16} height={28} fill="#8A5A34" /><rect x={14} y={-34} width={13} height={13} fill={C.lemon} /></>
              : kind === 1 ? <><rect x={-5} y={-40} width={10} height={42} fill="#8A5A34" /><circle cy={-62} r={30} fill="#1F8A5E" /><circle cx={9} cy={-72} r={16} fill="#45C08A" /></>
              : <><rect x={-4} y={-22} width={8} height={24} fill="#8A5A34" /><path d="M-26,-18 L0,-92 L26,-18Z" fill="#1F8A5E" /><path d="M0,-92 L26,-18 L4,-18Z" fill="#45C08A" /></>}
          </g>
        );
      })}
      {Array.from({ length: 46 }, (_, i) => { const x = -w / 2 + rnd(i, 71) * w, d = i % 2 ? 100 + 70 * rnd(i, 72) : 215 + 110 * rnd(i, 72), y = top(x, i % 2 ? 0.3 : 0.6) + d, q = 8 + 14 * rnd(i, 73); return <ellipse key={'s' + i} cx={x} cy={y} rx={q} ry={q * 0.6} fill={i % 2 ? '#E8904A' : '#C95A8E'} opacity={0.6} transform={`rotate(${40 * rnd(i, 74) - 20} ${x} ${y})`} />; })}
      {crack > 0 && [-430, -150, 120, 520].map((x, i) => {
        const g = ez(c01(crack * 1.8 - i * 0.25)); const y0 = top(x) - 4;
        return <path key={i} d={`M${x - 13 * g},${y0} L${x + 14},${y0 + 60 * g} L${x - 12},${y0 + 120 * g} L${x + 8},${y0 + 210 * g} L${x + 6},${y0 + 118 * g} L${x + 34 * g},${y0 + 56 * g} L${x + 13 * g},${y0}Z`} fill="#FF8A2A" stroke="#7A1F2E" strokeWidth={5} strokeLinejoin="round" opacity={g} />;
      })}
    </g>,
  );
});

/** x003_tear: Earth is pulled apart and winds down onto the neutron star (0,0 is the neutron star; ex, ey is Earth).
 *  k 0 a round Earth, 0.12 stretched like gum, 0.33 a stream all the way round and in, 0.8 only the iron core is left, 1 all gone.
 *  What leaves first is what lay on top: oceans, crust, rock, iron core. */
registerElement('x003_tear', (el, p, t) => {
  const k = c01(K(el.k, p, 0)), ex = el.ex ?? 340, ey = el.ey ?? -180, r = el.r ?? 90, rn = el.rn ?? 60;
  const R0 = Math.hypot(ex, ey), a0 = Math.atan2(ey, ex), TURN = el.turn ?? 7.2;
  const at = (u: number): [number, number] => { // u 0 = Earth, 1 = the neutron star's surface, below 0 = the far side that lags behind
    const a = u >= 0 ? a0 + TURN * Math.pow(u, 1.45) : a0 + 0.12 * u, q = u >= 0 ? rn * 0.9 + (R0 - rn * 0.9) * Math.pow(Math.max(0, 1 - u), 1.5) : R0 * (1 - 0.42 * u);
    return [Math.cos(a) * q, Math.sin(a) * q];
  };
  const LAY = ['#4F93FF', '#FF9A3C', '#FF5E8A', '#FFE27A'], T = [0.33, 0.45, 0.62];
  const hue = (d: number) => { let c = LAY[0]; T.forEach((x, i) => { c = mix(c, LAY[i + 1], ez((d - x + 0.03) / 0.06)); }); return c; };
  const head = ez(k / 0.34), tail = ez((k - 0.84) / 0.16), mass = 1 - ez((k - 0.16) / 0.72), lag = 0.9 * ez(k / 0.3) * (1 - ez((k - 0.55) / 0.3));
  const N = 110, u0 = tail > 0 ? tail : -lag, u1 = Math.max(u0, head);
  const width = (u: number) => {
    const near = r * 1.5 * Math.sqrt(Math.max(0.03, mass)) * Math.exp(-Math.abs(u) * (u < 0 ? 3.2 : 11)), run = u < 0 ? 14 * (1 + u) : 34 * (1 - 0.45 * u);
    const end = c01((u1 - u) / 0.05), start = tail > 0 ? c01((u - u0) / 0.06) : c01((u - u0) / 0.3);
    return Math.max(0, (near + run) * Math.min(1, 0.12 + end) * Math.min(1, 0.05 + start) * ez(k / 0.1));
  };
  const pts = Array.from({ length: N + 1 }, (_, i) => { const u = u0 + ((u1 - u0) * i) / N, [x, y] = at(u), [x2, y2] = at(u + 0.002), L = Math.hypot(x2 - x, y2 - y) || 1; return { u, x, y, nx: -(y2 - y) / L, ny: (x2 - x) / L, w: width(u) * (1 + 0.07 * Math.sin(u * 60 - t * 7)) }; });
  const st = ez(k / 0.2), size = Math.sqrt(Math.max(0, mass)), [fx, fy] = at(0.035), [bx, by] = at(-0.06), dir = (Math.atan2(fy - by, fx - bx) * 180) / Math.PI, hot = ez((k - 0.02) / 0.16);
  const band = (f: number, col: (d: number, u: number) => string, o: number) => pts.slice(0, -1).map((a, i) => {
    const b = pts[i + 1], c = col(k - Math.max(0, a.u) * 0.3, Math.max(0, a.u));
    return <path key={i} d={`M${a.x + (a.nx * a.w * f) / 2},${a.y + (a.ny * a.w * f) / 2} L${b.x + (b.nx * b.w * f) / 2},${b.y + (b.ny * b.w * f) / 2} L${b.x - (b.nx * b.w * f) / 2},${b.y - (b.ny * b.w * f) / 2} L${a.x - (a.nx * a.w * f) / 2},${a.y - (a.ny * a.w * f) / 2}Z`} fill={c} stroke={o > 0.9 ? c : 'none'} strokeWidth={1.2} opacity={o} />;
  });
  const line = 'M' + pts.map((a) => `${a.x.toFixed(1)},${a.y.toFixed(1)}`).join(' L');
  const halo = (w: number, c: string, o: number) => <path d={line} fill="none" stroke={c} strokeWidth={w * ez(k / 0.12)} strokeLinecap="round" strokeLinejoin="round" opacity={o * (1 - ez((k - 0.94) / 0.06))} />;
  return S(
    <g>
      {k > 0.01 && <>
        {halo(92, '#FFB45E', 0.1)}{halo(66, '#FFC27A', 0.14)}{halo(46, '#FFD48A', 0.2)}
        {band(1, (d, u) => mix(hue(d), '#FFF3C8', 0.5 * u * u), 1)}
        {band(0.34, (d, u) => mix(hue(d), '#FFFBE8', 0.45 + 0.4 * u), 0.95)}
        {Array.from({ length: 90 }, (_, i) => { // glowing crumbs streaming down, faster and faster
          const q = (rnd(i, 101) + t * (0.1 + 0.05 * rnd(i, 102))) % 1, u = u0 + (u1 - u0) * Math.pow(q, 0.85), [x, y] = at(u), [x2, y2] = at(u + 0.002), L = Math.hypot(x2 - x, y2 - y) || 1, side = (rnd(i, 103) - 0.5) * (width(u) * 1.5 + 14);
          return <circle key={'q' + i} cx={x - ((y2 - y) / L) * side} cy={y + ((x2 - x) / L) * side} r={2 + 3.4 * rnd(i, 104)} fill={i % 3 ? '#FFF1C4' : hue(k - Math.max(0, u) * 0.3)} opacity={Math.sin(Math.PI * q) * ez(k / 0.12)} />;
        })}
      </>}
      {size > 0.04 && (
        <g transform={`translate(${ex},${ey}) rotate(${dir}) scale(${size * (1 + 0.75 * st)},${size * (1 - 0.28 * st)}) rotate(${-dir})`}>
          <EarthBody r={r} t={t} glow={hot} />
          <g opacity={0.92 * ez((k - 0.3) / 0.12)}><circle r={r * 1.01} fill={hue(k + 0.03)} /><circle cx={r * 0.12} cy={-r * 0.1} r={r * 0.66} fill={mix(hue(k + 0.1), '#FFF3C8', 0.3)} /><circle cx={r * 0.1} cy={-r * 0.1} r={r * 0.32} fill="#FFF3C8" opacity={0.9} /></g>
        </g>
      )}
    </g>,
  );
});

/** x003_alien: the joke of 1967, a little green man popping up from behind the chart. up 0..1. */
registerElement('x003_alien', (el, p, t) => {
  const u = ez(c01(K(el.up, p, 0))), id = 'al3', bl = (t % 3.1) < 0.14 ? 0.1 : 1, w = Math.sin(t * 7) * 22;
  return S(
    <g>
      <defs><clipPath id={id}><rect x={-160} y={-260} width={320} height={260} /></clipPath></defs>
      <g clipPath={`url(#${id})`}><g transform={`translate(${Math.sin(t * 2.2) * 5},${190 * (1 - u)}) rotate(${Math.sin(t * 2.2) * 3})`}>
        {[-1, 1].map((m) => <g key={m}><path d={`M${m * 22},-120 Q${m * 34},-160 ${m * 46 + Math.sin(t * 4 + m) * 5},-176`} fill="none" stroke="#3FBF6A" strokeWidth={7} strokeLinecap="round" /><circle cx={m * 46 + Math.sin(t * 4 + m) * 5} cy={-178} r={11} fill={C.lemon} /></g>)}
        <path d={`M62,-24 Q104,-30 ${112 + w * 0.3},-86`} fill="none" stroke="#3FBF6A" strokeWidth={13} strokeLinecap="round" transform={`rotate(${w * 0.4} 62 -24)`} />
        <path d="M-52,10 Q-60,-40 0,-44 Q60,-40 52,10Z" fill="#3FBF6A" /><ellipse cy={-86} rx={70} ry={52} fill="#5FDD88" /><ellipse cx={18} cy={-104} rx={34} ry={18} fill="#A6F2BC" opacity={0.6} />
        {[-1, 1].map((m) => <g key={m} transform={`translate(${m * 27},-86) rotate(${m * -14}) scale(1,${bl})`}><ellipse rx={17} ry={22} fill={C.ink} /><circle cx={5} cy={-8} r={6} fill={C.paper} /></g>)}
        <path d="M-16,-52 Q0,-42 16,-52" fill="none" stroke={C.ink} strokeWidth={5} strokeLinecap="round" />
      </g></g>
    </g>,
  );
});

/** x003_band: the Roche limit as a band between r0 and r1, drawn on with k. */
registerElement('x003_band', (el, p, t) => {
  const k = ez(K(el.k, p, 1));
  const r0 = K(el.r0, p, 200), r1 = K(el.r1, p, 380);
  const glow = K(el.glow, p, 0);
  return S(
    <g transform={`rotate(${t * 6})`}>
      <circle r={(r0 + r1) / 2} fill="none" stroke={C.flamingo} strokeWidth={r1 - r0} opacity={(0.12 + 0.12 * glow) * k} />
      <circle r={r0} fill="none" stroke={C.flamingo} strokeWidth={5} strokeDasharray="22 16" opacity={k} />
      <circle r={r1} fill="none" stroke={C.flamingo} strokeWidth={5} strokeDasharray="22 16" opacity={k} />
    </g>,
  );
});

/** x003_pitches: three football pitches end to end; Earth squeezed to a ball sits beside them (ball 0..1). */
registerElement('x003_pitches', (el, p) => {
  const pw = el.pw ?? 300, ph = pw * 0.65;
  return S(
    <g>
      {[0, 1, 2].map((i) => (
        <g key={i} transform={`translate(${(i - 1) * pw},0)`}>
          <rect x={-pw / 2} y={-ph / 2} width={pw} height={ph} fill={mix(C.aqua, C.deep, 0.35)} />
          <rect x={-pw / 2 + 6} y={-ph / 2 + 6} width={pw - 12} height={ph - 12} fill="none" stroke={C.paper} strokeWidth={3} opacity={0.8} />
          <line x1={0} x2={0} y1={-ph / 2 + 6} y2={ph / 2 - 6} stroke={C.paper} strokeWidth={3} opacity={0.8} />
          <circle r={ph * 0.16} fill="none" stroke={C.paper} strokeWidth={3} opacity={0.8} />
        </g>
      ))}
    </g>,
  );
});

/** x003_pair: two neutron stars spiralling in and merging. k 0..1 spiral; flash 0..1 after the merger. */
registerElement('x003_pair', (el, p, t) => {
  const k = c01(K(el.k, p, 0));
  const d = (el.d ?? 260) * (1 - ez(k)) + 4;
  const a = (k * k * 14 + t * 0.4) * Math.PI * 2 * 0.25 * (1 + 6 * k);
  const r = el.r ?? 30;
  const flash = K(el.flash, p, 0);
  return (
    <>
      {k < 0.99 && [0, 1].map((i) => (
        <div key={i} style={{ position: 'absolute', left: Math.cos(a + i * Math.PI) * d, top: Math.sin(a + i * Math.PI) * d * 0.55 }}>
          {S(<NSBody r={r} t={t} />)}
        </div>
      ))}
      {k >= 0.99 && S(<NSBody r={r * 1.25} t={t} />)}
      {S(<circle r={r * (1 + 9 * ez(flash))} fill={C.paper} opacity={flash > 0 ? (1 - flash) * 0.9 : 0} />)}
    </>
  );
});

/** x003_cloud: the glowing cloud after the crash, with gold (Au) and platinum (Pt) tiles drifting out evenly. k 0..1. */
registerElement('x003_cloud', (el, p, t, lt) => {
  const k = K(el.k, p, 0);
  const n = el.n ?? 10;
  const cols = [C.grape, C.flamingo, C.cobalt, C.flamingo, C.grape, C.tangerine];
  const g = ez(lt / 1.2);
  return S(
    <g>
      <defs><radialGradient id="kilo">
        <stop offset={0} stopColor={C.paper} stopOpacity={0.95} /><stop offset={0.18} stopColor={C.lemon} stopOpacity={0.7} />
        <stop offset={0.55} stopColor={C.flamingo} stopOpacity={0.3} /><stop offset={1} stopColor={C.grape} stopOpacity={0} />
      </radialGradient>{cols.map((c, i) => <radialGradient key={i} id={'kp' + i}><stop offset={0} stopColor={mix(c, C.paper, 0.25)} stopOpacity={0.62} /><stop offset={0.6} stopColor={c} stopOpacity={0.3} /><stop offset={1} stopColor={c} stopOpacity={0} /></radialGradient>)}</defs>
      {Array.from({ length: 30 }, (_, i) => { // billowing puffs, drifting slowly outwards
        const a = i * 2.39996 + t * 0.05, d = 44 * Math.sqrt(i) * (0.55 + 0.45 * g) * (1 + 0.04 * Math.sin(t * 1.3 + i));
        return <circle key={i} cx={Math.cos(a) * d} cy={Math.sin(a) * d * 0.72} r={(80 + 56 * rnd(i, 61)) * g} fill={`url(#kp${i % 6})`} />;
      })}
      <circle r={150 * g * (1 + 0.05 * Math.sin(t * 2.2))} fill="url(#kilo)" />
      {Array.from({ length: 22 }, (_, i) => {
        const u = (t * 0.12 + rnd(i, 64)) % 1, a = rnd(i, 65) * Math.PI * 2;
        return <circle key={'s' + i} cx={Math.cos(a) * (60 + 220 * u)} cy={Math.sin(a) * (60 + 220 * u) * 0.72} r={2 + 3 * rnd(i, 66)} fill={i % 2 ? C.lemon : C.paper} opacity={g * Math.sin(u * Math.PI) * 0.8} />;
      })}
      {Array.from({ length: n }, (_, i) => {
        const o = (i * 5) % n; // they pop out here and there, not in a row round the circle
        const f = c01((k - o / (n + 2)) / 0.3);
        if (f <= 0) return null;
        const a = (i / n) * Math.PI * 2 + 0.2;
        const d = 40 + ez(f) * (i % 2 ? 290 : 380);
        const gold = i % 3 !== 2;
        return (
          <g key={i} transform={`translate(${Math.cos(a) * d * 1.25},${Math.sin(a) * d * 0.62 + Math.sin(t * 1.5 + i) * 6}) rotate(${Math.sin(t + i) * 8}) scale(${0.5 + 0.5 * ez(f)})`} opacity={ez(f)}>
            <rect x={-40} y={-40} width={80} height={80} rx={14} fill={gold ? C.lemon : RIM} />
            <rect x={-40} y={-40} width={80} height={80} rx={14} fill="none" stroke={C.paper} strokeWidth={3} opacity={0.6} />
            <text x={0} y={16} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={44} fill={C.ink}>{gold ? 'Au' : 'Pt'}</text>
          </g>
        );
      })}
    </g>,
  );
});

/** x003_goldring: a gold ring with a glint that sweeps across now and then. */
registerElement('x003_goldring', (el, p, t) => {
  const s = (el.s ?? 200) / 200;
  const g = (t * 0.6) % 1;
  return S(
    <g transform={`scale(${s})`}>
      <ellipse rx={100} ry={40} fill="none" stroke={mix(C.lemon, C.tangerine, 0.4)} strokeWidth={34} transform="translate(-4,6)" />
      <ellipse rx={100} ry={40} fill="none" stroke={C.lemon} strokeWidth={26} />
      <ellipse rx={100} ry={40} fill="none" stroke={C.paper} strokeWidth={6} strokeDasharray={`20 600`} strokeDashoffset={-g * 620} opacity={0.9} />
      <path d="M-14,-56 L0,-86 L14,-56 L0,-46Z" fill={C.aqua} />
    </g>,
  );
});

/** x003_thermo: a thermometer; level -1 (cold, blue) .. 1 (hot, red). */
registerElement('x003_thermo', (el, p) => {
  const lv = K(el.level, p, 0);
  const c = lv >= 0 ? mix(C.tangerine, C.red, lv) : mix(C.cobalt, C.aqua, 1 + lv);
  const h = 60 + (lv + 1) * 70;
  return S(
    <g>
      <rect x={-22} y={-170} width={44} height={200} rx={22} fill={C.paper} />
      <circle cy={40} r={40} fill={C.paper} />
      <rect x={-11} y={30 - h} width={22} height={h} rx={11} fill={c} />
      <circle cy={40} r={28} fill={c} />
    </g>,
  );
});

/** x003_moonorbit: Earth with the Moon on a tilted dotted orbit (behind Earth on the far half, in front on the near half).
 *  pull 0..1 drags the orbit towards the right; snap 0..1 sends the Moon away to the left. */
registerElement('x003_moonorbit', (el, p, t) => {
  const st = K(el.pull, p, 0), snap = K(el.snap, p, 0);
  const R = el.R ?? 260;
  const a = t * 0.8;
  const rx = R * (1 + 0.3 * st), ry = R * 0.42 * (1 - 0.15 * st), cx = st * R * 0.35;
  const fly = ez(snap);
  const mx = Math.cos(a) * rx + cx - fly * 1300, my = Math.sin(a) * ry - fly * 40;
  const s = 1 + 0.16 * Math.sin(a) * (1 - fly);
  const moon = S(
    <g transform={`translate(${mx},${my}) scale(${s})`}>
      <circle r={36} fill={RIM} />
      <circle cx={-10} cy={-6} r={8} fill="#A9ADBF" /><circle cx={12} cy={10} r={6} fill="#A9ADBF" />
    </g>,
  );
  const ring = (half: 'back' | 'front') => S(<g transform={`translate(${cx},0)`}><OrbitRing rx={rx} ry={ry} half={half} stroke={C.paper} dash="6 14" opacity={(half === 'back' ? 0.35 : 0.6) * (1 - fly)} /></g>);
  const behind = Math.sin(a) < 0;
  return <>{ring('back')}{behind && moon}{S(<EarthBody r={el.r ?? 110} t={t} />)}{ring('front')}{!behind && moon}</>;
});

/** x003_sat: a small satellite (Gaia-like or space station), drifting. kind 'gaia' | 'iss'. */
registerElement('x003_sat', (el, p, t) => S(
  <g transform={`rotate(${Math.sin(t * 0.6) * 4})`}>
    {el.kind === 'iss' ? (
      <g>
        <rect x={-90} y={-6} width={180} height={12} fill={RIM} />
        {[-80, -40, 40, 80].map((x) => <rect key={x} x={x - 14} y={-50} width={28} height={100} fill={C.cobalt} stroke={C.paper} strokeWidth={2} />)}
        <rect x={-20} y={-16} width={40} height={32} rx={6} fill={C.paper} />
      </g>
    ) : (
      <g>
        <ellipse cy={30} rx={110} ry={18} fill={C.cobalt} />
        <ellipse cy={26} rx={110} ry={14} fill="none" stroke={C.paper} strokeWidth={2} opacity={0.6} />
        <path d="M-40,26 L-30,-40 L30,-40 L40,26Z" fill={RIM} />
        <rect x={-30} y={-52} width={60} height={14} rx={5} fill={C.paper} />
      </g>
    )}
  </g>,
));

/** x003_studio: a rounded studio panel (where the cast watches from, safely). */
registerElement('x003_studio', (el) => S(
  <g>
    <rect x={-(el.w ?? 560) / 2} y={-(el.h ?? 330) / 2} width={el.w ?? 560} height={el.h ?? 330} rx={30} fill={C.grid} opacity={0.96} />
    <rect x={-(el.w ?? 560) / 2} y={-(el.h ?? 330) / 2} width={el.w ?? 560} height={el.h ?? 330} rx={30} fill="none" stroke={C.paper} strokeWidth={4} opacity={0.4} />
    <path d={`M${-(el.w ?? 560) / 2 + 2},${(el.h ?? 330) / 2 - 58} L${(el.w ?? 560) / 2 - 2},${(el.h ?? 330) / 2 - 58} L${(el.w ?? 560) / 2 - 2},${(el.h ?? 330) / 2 - 30} Q${(el.w ?? 560) / 2 - 2},${(el.h ?? 330) / 2 - 2} ${(el.w ?? 560) / 2 - 30},${(el.h ?? 330) / 2 - 2} L${-(el.w ?? 560) / 2 + 30},${(el.h ?? 330) / 2 - 2} Q${-(el.w ?? 560) / 2 + 2},${(el.h ?? 330) / 2 - 2} ${-(el.w ?? 560) / 2 + 2},${(el.h ?? 330) / 2 - 30}Z`} fill="#34407A" />
  </g>,
));

/** x003_dots: the galaxy's neutron stars. lit 0..1 shows the few thousand we have found (bright);
 *  ghost 0..1 shows the tens to hundreds of millions we think are there (dark, faint). */
registerElement('x003_dots', (el, p, t) => {
  const R = el.R ?? 420, flat = el.flat ?? 0.5;
  const lit = c01(K(el.lit, p, 0)), ghost = c01(K(el.ghost, p, 0)), q = c01(K(el.q, p, 0));
  const N = 260;
  return S(
    <g transform={`rotate(${el.tilt ?? -14})`}>
      {Array.from({ length: N }, (_, i) => {
        const a = rnd(i, 71) * Math.PI * 2;
        const d = Math.sqrt(rnd(i, 72)) * R;
        const x = Math.cos(a) * d, y = Math.sin(a) * d * flat;
        const isLit = i % 26 === 0;
        const show = isLit ? ez((lit - rnd(i, 73) * 0.5) / 0.5) : ez((ghost - rnd(i, 74) * 0.6) / 0.4);
        if (show <= 0) return null;
        return isLit
          ? <g key={i} opacity={show}><circle cx={x} cy={y} r={14} fill={C.aqua} opacity={0.25 + 0.1 * Math.sin(t * 3 + i)} /><circle cx={x} cy={y} r={6} fill={C.paper} /></g>
          : <circle key={i} cx={x} cy={y} r={5.5} fill="#7A6CE8" stroke="#D5CCFF" strokeWidth={1.5} opacity={0.9 * show} />;
      })}
      {q > 0 && [0, 1, 2, 3, 4].map((i) => (
        <text key={'q' + i} x={Math.cos(i * 1.3 + 0.4) * R * 0.6} y={Math.sin(i * 1.3 + 0.4) * R * 0.6 * flat + Math.sin(t * 2 + i) * 6} textAnchor="middle" fontFamily="Fredoka" fontWeight={600}
          fontSize={52} fill={C.lemon} opacity={ez((q - i * 0.12) / 0.4)}>?</text>
      ))}
    </g>,
  );
});

/** x003_ice: a small tumbling lump of ice. */
registerElement('x003_ice', (el, p, t) => {
  const s = (el.s ?? 30) / 30, q = el.q ?? 0;
  return S(
    <g transform={`scale(${s}) rotate(${t * 25 + q * 70})`}>
      <path d="M-26,-6 L-14,-24 L8,-22 L26,-8 L22,14 L2,24 L-20,16Z" fill={mix(C.aqua, C.paper, 0.35)} />
      <path d="M-26,-6 L-14,-24 L8,-22 L-2,-4Z" fill={C.paper} opacity={0.75} />
      <path d="M-2,-4 L26,-8 L22,14 L2,24Z" fill={mix(C.aqua, C.deep, 0.35)} opacity={0.6} />
    </g>,
  );
});

/** x003_street: the neutron star as a huge round city-sized ball, seen close: only its top curve is in the picture, with a
 *  dashed road over it. The car (at 0..1 along the road) drives across. r = radius, road from -half to +half degrees. */
registerElement('x003_street', (el, p, t) => {
  const r = el.r ?? 900, half = el.half ?? 62;
  const car = K(el.car, p, 0);
  const a = (-half * 1.25 + car * half * 2.5) * (Math.PI / 180);
  const s = 0.95, spin = t * 400;
  return S(
    <g>
      <circle r={r} fill="#5C92DE" /><circle r={r - 60} fill="#4F84D2" /><circle r={r - 170} fill="#4576C2" />
      {Array.from({ length: 26 }, (_, i) => { const q = ((-50 + i * 4) * Math.PI) / 180, d = r - 80 - 90 * rnd(i, 23); return <path key={'c' + i} d={`M${Math.sin(q) * d},${-Math.cos(q) * d} l${26 * (rnd(i, 28) - 0.5)},${34} l${50 * (rnd(i, 29) - 0.5)},${40}`} fill="none" stroke="#E4F1FF" strokeWidth={4} strokeLinecap="round" strokeLinejoin="round" opacity={0.5} />; })}
      <circle r={r - 20} fill="none" stroke={C.grid} strokeWidth={40} />
      <circle r={r - 20} fill="none" stroke={C.lemon} strokeWidth={5} strokeDasharray="34 26" opacity={0.85} />
      <circle r={r} fill="none" stroke={RIM} strokeWidth={6} opacity={0.9} />
      <g transform={`rotate(${(a * 180) / Math.PI}) translate(0,${-r - 52 * s}) scale(${s})`}>
        <path d="M-80,30 L-80,0 Q-78,-14 -60,-16 L-36,-16 L-18,-46 Q-12,-54 0,-54 L42,-54 Q54,-54 60,-44 L76,-16 Q90,-14 90,0 L90,30Z" fill={C.aqua} />
        <path d="M-80,30 L-80,8 L90,8 L90,30Z" fill={mix(C.aqua, C.deep, 0.3)} />
        <path d="M-12,-44 L-4,-48 L38,-48 Q46,-48 50,-42 L60,-20 L-24,-20Z" fill={C.paper} opacity={0.85} />
        <rect x={76} y={-8} width={14} height={10} rx={4} fill={C.lemon} />
        {[-48, 54].map((x) => (
          <g key={x} transform={`translate(${x},32) rotate(${spin})`}><circle r={24} fill={C.ink} /><circle r={10} fill={RIM} /><rect x={-2} y={-22} width={4} height={14} fill={RIM} /></g>
        ))}
      </g>
    </g>,
  );
});

/** x003_fill: little Earths that drop in and fill a ball of radius R (the Sun). k 0..1 = how full. */
registerElement('x003_fill', (el, p) => {
  const R = el.R ?? 250, g = el.gap ?? 42, k = c01(K(el.k, p, 0));
  const P: [number, number][] = [];
  for (let j = 0, y = R - g * 0.7; y > -R; j++, y -= g * 0.87) for (let x = -R + (j % 2 ? g / 2 : 0); x <= R; x += g) if (Math.hypot(x, y) < R - g * 0.62) P.push([x, y]);
  return S(
    <g>
      {P.map(([x, y], i) => {
        const u = ez(c01((k * (1 + 14 / P.length) - i / P.length) * (P.length / 14)));
        return u > 0 && (
          <g key={i} transform={`translate(${x},${y - (1 - u) * 90})`} opacity={u}>
            <circle r={g * 0.42} fill={C.cobalt} /><path d={`M${-g * 0.26},${-g * 0.12} q${g * 0.2},${-g * 0.2} ${g * 0.34},0 q${-g * 0.06},${g * 0.2} ${-g * 0.22},${g * 0.16}Z`} fill={C.aqua} />
          </g>
        );
      })}
    </g>,
  );
});

/** x003_ripple: waves in space itself, spreading from the pair on the same tilted plane. r = how far they reach. */
registerElement('x003_ripple', (el, p, t, lt) => {
  const R = el.r ?? 420, g = ez(lt / 1);
  return S(<>{[0, 1, 2, 3, 4].map((i) => {
    const u = (lt * 0.28 + i / 5) % 1;
    return <ellipse key={i} rx={40 + u * R} ry={(40 + u * R) * 0.55} fill="none" stroke={C.aqua} strokeWidth={6 - 3 * u} opacity={g * Math.sin(u * Math.PI) * 0.8} />;
  })}</>);
});

/** x003_flash: a soft flash of light that swells and fades (no hard ring). k 0..1, r = reach. */
registerElement('x003_flash', (el, p) => {
  const k = c01(K(el.k, p, 0)), R = (el.r ?? 300) * (0.15 + 0.85 * (1 - Math.pow(1 - k, 3)));
  if (k <= 0 || k >= 1) return null;
  const c = col(el.color ?? 'paper'), id = 'fl' + Math.round((el.x?.length ? 7 : el.x ?? 0) + (el.r ?? 300));
  return S(
    <g opacity={Math.min(1, k * 8) * (1 - ez((k - 0.25) / 0.75))}>
      <defs><radialGradient id={id}><stop offset={0} stopColor={C.paper} stopOpacity={1} /><stop offset={0.25} stopColor={C.paper} stopOpacity={0.75} /><stop offset={0.55} stopColor={c} stopOpacity={0.4} /><stop offset={1} stopColor={c} stopOpacity={0} /></radialGradient></defs>
      <circle r={R} fill={`url(#${id})`} />
      {[0, 90].map((a) => <ellipse key={a} rx={R * 1.35} ry={R * 0.025} fill={C.paper} opacity={0.8} transform={`rotate(${a + 20})`} />)}
    </g>,
  );
});

/** x003_planet: a banded planet of another star, with a ring that runs behind and in front of it, and a small moon. */
registerElement('x003_planet', (el, p, t) => {
  const r = el.r ?? 90, a = t * 0.5, id = 'pl' + Math.round(r);
  const moon = <circle cx={Math.cos(a) * r * 2.5} cy={Math.sin(a) * r * 0.75} r={r * 0.16 * (1 + 0.15 * Math.sin(a))} fill={RIM} />;
  return S(
    <g transform="rotate(-14)">
      <OrbitRing rx={r * 1.75} ry={r * 0.45} half="back" stroke={C.lemon} width={r * 0.14} opacity={0.6} />
      {Math.sin(a) < 0 && moon}
      <defs><clipPath id={id}><circle r={r} /></clipPath></defs>
      <circle r={r} fill={C.tangerine} />
      <g clipPath={`url(#${id})`}>
        {[-0.62, -0.2, 0.3, 0.7].map((y, i) => <rect key={i} x={-r} y={y * r} width={2 * r} height={r * (i % 2 ? 0.14 : 0.24)} fill={i % 2 ? C.flamingo : C.paper} opacity={0.22} />)}
        <circle cx={-r * 0.45} cy={r * 0.35} r={r * 1.1} fill={C.deep} opacity={0.2} />
      </g>
      <OrbitRing rx={r * 1.75} ry={r * 0.45} half="front" stroke={C.lemon} width={r * 0.14} opacity={0.9} />
      {Math.sin(a) >= 0 && moon}
    </g>,
  );
});

export const _x003 = [step, label];

/** x003_moon: a full Moon with soft grey seas and craters. */
registerElement('x003_moon', (el, p) => {
  const r = K(el.r, p, 48);
  return S(
    <g transform={`scale(${r / 50})`}>
      <circle r={62} fill={C.paper} opacity={0.08} /><circle r={50} fill="#D9DBE4" /><path d="M14,-48 A50,50 0 1 0 48,14 A54,54 0 0 1 14,-48Z" fill="#B9BDCB" opacity={0.55} />
      {[[-16, -14, 15, 11], [2, -20, 11, 8], [-20, 10, 12, 14], [14, 6, 13, 9], [4, 26, 9, 6]].map(([x, y, a, b], i) => <ellipse key={i} cx={x} cy={y} rx={a} ry={b} fill="#A4A9BB" opacity={0.75} />)}
      {[[28, -20, 5], [-34, -6, 3.5], [24, 28, 4.5], [-6, 40, 3.5]].map(([x, y, a], i) => <g key={'c' + i}><circle cx={x} cy={y} r={a} fill="#C4C8D4" /><circle cx={x + 1} cy={y - 1} r={a * 0.6} fill="#F1F2F6" /></g>)}
    </g>,
  );
});
