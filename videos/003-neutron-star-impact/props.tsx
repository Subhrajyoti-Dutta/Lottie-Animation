// Video 003 (neutron star impact): its own props. Flat shapes, palette colours, light from the
// top right, no faces, no blur. Each prop acts out one idea and takes keyframed values (k, f,
// tilt...) so make_scenes.py can land the action on the narrator's word.
import React from 'react';
import { registerElement } from '../../shared/engine/registry';
import { kf, step } from '../../shared/engine/kf';
import { C, col } from '../../shared/brand/palette';
import { S, c01, ez, rnd, mix, label, Globe } from '../../shared/engine/props';

const K = (v: any, p: number, fb = 0) => kf(v, p, fb);
const RIM = '#C9CCDA';

/** The neutron star itself: darker than the night, with a thin lit rim on the top right. */
const NeutronStar: React.FC<{ r: number; t: number; beams?: number; spin?: number; field?: number; rimO?: number }> = ({ r, t, beams = 0, spin = 120, field = 0, rimO = 1 }) => {
  const a = (t * spin) % 360;
  return S(
    <g>
      {field > 0 && (
        <g opacity={0.8 * c01(field)} transform={`rotate(-18)`}>
          {[1, 2, 3].map((i) => {
            const s = (0.6 + i * 0.75) * (0.4 + 0.6 * field);
            return (
              <g key={i}>
                <ellipse cx={r * 1.8 * s} rx={r * 1.8 * s} ry={r * 1.1 * s} fill="none" stroke={C.cobalt} strokeWidth={Math.max(3, r * 0.08)} opacity={0.75 - i * 0.12} strokeDasharray={`${r * 0.6} ${r * 0.25}`} strokeDashoffset={-t * 40 * i} />
                <ellipse cx={-r * 1.8 * s} rx={r * 1.8 * s} ry={r * 1.1 * s} fill="none" stroke={C.cobalt} strokeWidth={Math.max(3, r * 0.08)} opacity={0.75 - i * 0.12} strokeDasharray={`${r * 0.6} ${r * 0.25}`} strokeDashoffset={t * 40 * i} />
              </g>
            );
          })}
        </g>
      )}
      {beams > 0 && (
        <g transform={`rotate(${a})`} opacity={0.5 * c01(beams)}>
          {[0, 180].map((b) => (
            <path key={b} d={`M0,0 L${-r * 1.2},${-r * 9} L${r * 1.2},${-r * 9}Z`} fill={C.paper} transform={`rotate(${b})`} opacity={0.55} />
          ))}
        </g>
      )}
      <circle r={r} fill={C.deep} />
      <circle cx={-r * 0.35} cy={r * 0.3} r={r * 0.12} fill={C.ink} opacity={0.9} />
      <circle cx={r * 0.25} cy={-r * 0.1} r={r * 0.08} fill={C.ink} opacity={0.9} />
      <path d={`M${r * Math.cos(-2.6)},${r * Math.sin(-2.6)} A${r},${r} 0 0 1 ${r * Math.cos(0.5)},${r * Math.sin(0.5)}`} fill="none" stroke={RIM} strokeWidth={Math.max(2, r * 0.09)} strokeLinecap="round" opacity={0.9 * rimO} />
    </g>,
  );
};

/** x003_ns: r, beams 0..1, spin (deg/s), field 0..1 (magnetic loops), rim 0..1. */
registerElement('x003_ns', (el, p, t) => <NeutronStar r={K(el.r, p, 40)} t={t} beams={K(el.beams, p, 0)} spin={el.spin ?? 120} field={K(el.field, p, 0)} rimO={K(el.rim, p, 1)} />);

/** x003_atoms: electrons (cobalt) and protons (flamingo) pressed together into neutrons (paper). k 0..1. */
registerElement('x003_atoms', (el, p, t) => {
  const k = c01(K(el.k, p, 0));
  const n = el.n ?? 9;
  const R = el.R ?? 260;
  return S(
    <g>
      {Array.from({ length: n }, (_, i) => {
        const ga = (i / n) * Math.PI * 2 + rnd(i, 3);
        const gr = R * (0.35 + 0.6 * rnd(i, 4));
        const px = Math.cos(ga) * gr, py = Math.sin(ga) * gr;
        const tx = ((i % 3) - 1) * 70, ty = (Math.floor(i / 3) - 1) * 70;
        const e = ez(k);
        const cx = px + (tx - px) * e + Math.sin(t * 2 + i) * 6 * (1 - e);
        const cy = py + (ty - py) * e + Math.cos(t * 2.3 + i) * 6 * (1 - e);
        const sep = 34 * (1 - e);
        const done = ez((k - 0.7) / 0.3);
        return (
          <g key={i} transform={`translate(${cx},${cy})`}>
            <circle cx={-sep} r={30 * (1 - done)} fill={C.flamingo} />
            <circle cx={sep} cy={-sep * 0.4} r={16 * (1 - done)} fill={C.cobalt} />
            <circle r={32 * done} fill={C.paper} />
            <circle cx={-9} cy={9} r={20 * done} fill={mix(C.paper, C.deep, 0.15)} opacity={done} />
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
      <ellipse cx={-6} cy={58} rx={90} ry={10} fill={C.deep} opacity={0.5} />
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
      <ellipse cx={-s * 0.15} cy={s * 0.55} rx={s * 0.75} ry={s * 0.12} fill={C.deep} opacity={0.5} />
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
  const spin = (el.spin ?? 0) * lt;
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

/** x003_shell: a lopsided supernova shell. k 0..1 = it blows outward; the thin side is on the right. */
registerElement('x003_shell', (el, p) => {
  const k = c01(K(el.k, p, 0));
  const R = (el.r ?? 420) * ez(k);
  const pts = Array.from({ length: 40 }, (_, i) => {
    const a = (i / 40) * Math.PI * 2;
    const rr = R * (1 + 0.12 * Math.sin(a * 3 + 1) + 0.2 * Math.cos(a));
    return `${(Math.cos(a) * rr).toFixed(1)},${(Math.sin(a) * rr).toFixed(1)}`;
  }).join(' ');
  return S(
    <g opacity={1 - ez((k - 0.75) / 0.25) * 0.7}>
      <polygon points={pts} fill={C.tangerine} opacity={0.18} />
      <polygon points={pts} fill="none" stroke={C.tangerine} strokeWidth={22} strokeDasharray="60 18" opacity={0.85} />
      <polygon points={pts} fill="none" stroke={C.lemon} strokeWidth={6} strokeDasharray="10 30" opacity={0.8} />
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
        const o = lit ? 0.6 + 0.4 * glow : 0.75 * (1 - 0.85 * fade);
        const s = lit ? 1 + 0.5 * glow : 1;
        return (
          <g key={i} transform={`translate(${x.toFixed(1)},${y.toFixed(1)}) rotate(${(a * 180) / Math.PI}) scale(${s})`} opacity={o}>
            <line x1={-12} x2={8} y1={0} y2={0} stroke={c} strokeWidth={3} strokeLinecap="round" />
            <path d="M8,-6 L16,0 L8,6Z" fill={c} />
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
      {AU.map((au, i) => <polyline key={i} points={orbit(Math.sqrt(au) * k, i)} fill="none" stroke={i === 2 ? C.aqua : C.paper} strokeWidth={i === 2 ? 4 : 2.5} strokeDasharray="6 12" opacity={i === 2 ? 0.7 : 0.35} />)}
      {AU.map((au, i) => {
        const R = Math.sqrt(au) * k;
        const a = t * (0.5 / Math.sqrt(au)) + i * 1.7;
        return <circle key={'p' + i} cx={Math.cos(a) * R + sunx} cy={Math.sin(a) * R} r={i === 2 ? 11 : i >= 4 ? 10 : 6} fill={PC[i]} />;
      })}
      <circle cx={sunx} r={k * 0.32} fill={C.lemon} />
      <circle cx={sunx - k * 0.08} cy={k * 0.06} r={k * 0.22} fill={C.tangerine} opacity={0.25} />
      {show > 0 && (
        <g transform={`translate(${nsx},${nsy})`} opacity={show}>
          <circle r={14} fill={C.deep} />
          <path d="M-12,-7 A14,14 0 0 1 12,7" fill="none" stroke={RIM} strokeWidth={3} strokeLinecap="round" />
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
    const size = 2 + rnd(i, 53) * 3.5;
    return (
      <ellipse key={i} cx={x} cy={y} rx={size * Math.min(9, stretch)} ry={size * Math.max(0.5, 1 / Math.sqrt(stretch))} fill={i % 6 ? C.paper : C.lemon}
        opacity={0.5 + 0.5 * Math.sin(t * 2 + i)} transform={`rotate(${(a * 180) / Math.PI + 90},${x},${y})`} />
    );
  });
  const clip = mask === 'scope' ? <circle r={R} /> : mask === 'binoc' ? <><circle cx={-R * 0.52} r={R * 0.55} /><circle cx={R * 0.52} r={R * 0.55} /></> : null;
  return S(
    <g>
      {clip && <defs><clipPath id={id}>{clip}</clipPath></defs>}
      {clip && (mask === 'scope' ? <circle r={R} fill={C.deep} /> : <><circle cx={-R * 0.52} r={R * 0.55} fill={C.deep} /><circle cx={R * 0.52} r={R * 0.55} fill={C.deep} /></>)}
      <g clipPath={clip ? `url(#${id})` : undefined}>{stars}</g>
      {mask === 'scope' && <circle r={R} fill="none" stroke={C.grid} strokeWidth={26} />}
      {mask === 'binoc' && <><circle cx={-R * 0.52} r={R * 0.55} fill="none" stroke={C.grid} strokeWidth={22} /><circle cx={R * 0.52} r={R * 0.55} fill="none" stroke={C.grid} strokeWidth={22} /></>}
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
      <path d={`M${-w / 2},0 L${w / 2},-60 L${w / 2},260 L${-w / 2},260Z`} fill={mix(C.lemon, C.tangerine, 0.25)} />
      <path d={`M${-w / 2},40 L${w / 2},-20 L${w / 2},260 L${-w / 2},260Z`} fill={mix(C.lemon, C.deep, 0.2)} opacity={0.35} />
      <path d={`M${shore},${-30} Q${shore - 40},${60} ${shore - 10},${260} L${w / 2},260 L${w / 2},-70 Z`} fill={C.cobalt} />
      <path d={`M${shore},${-30} Q${shore - 40},${60} ${shore - 10},${260}`} fill="none" stroke={C.paper} strokeWidth={10} opacity={0.8} />
      {[0, 1, 2].map((i) => <path key={i} d={`M${shore + 120 + i * 180},${40 + i * 50} q30,-16 60,0 q30,16 60,0`} fill="none" stroke={C.paper} strokeWidth={5} opacity={0.4} transform={`translate(${Math.sin(t + i) * 12},0)`} />)}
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
  const w = el.w ?? 1700;
  const flex = K(el.flex, p, 0), crack = K(el.crack, p, 0), puff = K(el.puff, p, 0);
  const amp = 6 + flex * 70;
  const wave = (yy: number, ph: number) => {
    const pts: string[] = [];
    for (let x = -w / 2; x <= w / 2; x += 20) pts.push(`${x},${(yy + Math.sin(x / 260 + t * 1.6 + ph) * amp).toFixed(1)}`);
    return pts.join(' ');
  };
  const layer = (y0: number, y1: number, c: string, ph: number) => (
    <polygon points={`${wave(y0, ph)} ${w / 2},${y1 + 40} ${-w / 2},${y1 + 40}`} fill={c} />
  );
  return S(
    <g>
      {layer(0, 120, mix(C.aqua, C.deep, 0.35), 0)}
      {layer(60, 200, mix(C.tangerine, C.deep, 0.3), 0.3)}
      {layer(150, 300, mix(C.flamingo, C.deep, 0.45), 0.6)}
      {crack > 0 && [-500, -120, 260, 600].map((x, i) => (
        <polyline key={i} points={`${x},${Math.sin(x / 260 + t * 1.6) * amp} ${x + 20},${40 * crack} ${x - 10},${90 * crack} ${x + 16},${150 * crack}`} fill="none" stroke={C.deep} strokeWidth={8} strokeLinejoin="round" opacity={c01(crack * 2 - i * 0.3)} />
      ))}
      {puff > 0 && (
        <g transform={`translate(560,${Math.sin(560 / 260 + t * 1.6) * amp}) scale(1,${ez(puff * 2.5)})`}>
          <path d="M-110,0 L-30,-110 L30,-110 L110,0Z" fill={mix(C.tangerine, C.deep, 0.4)} />
          <path d="M-30,-110 L30,-110 L22,-96 L-22,-96Z" fill={C.red} />
          {[0, 1, 2].map((i) => <circle key={i} cx={(i - 1) * 34 + Math.sin(t * 2 + i) * 6} cy={-150 - i * 30 * puff} r={30 + 26 * puff} fill={RIM} opacity={0.75 * puff} />)}
        </g>
      )}
    </g>,
  );
});

/** x003_egg: Earth stretched towards the right (egg 1 = round, 1.6 = egg). Not called `stretch`: the engine uses that name. */
registerElement('x003_egg', (el, p, t) => {
  const st = K(el.egg, p, 1);
  const r = K(el.r, p, 160);
  return <div style={{ position: 'absolute', left: 0, top: 0, transform: `scale(${st}, ${1 / Math.sqrt(st)})` }}><Globe r={r} t={t} dark={0} /></div>;
});

/** x003_stream: Earth pulled into a long ribbon of layers that pours into a point at (dx, dy).
 *  k 0..1: 0 = whole planet (round), 1 = fully poured in. Layers peel off in order: oceans, crust, rock, core. */
registerElement('x003_stream', (el, p, t) => {
  const k = c01(K(el.k, p, 0));
  const dx = el.dx ?? 700, dy = el.dy ?? 0;
  const r = el.r ?? 150;
  const L = Math.hypot(dx, dy), ang = (Math.atan2(dy, dx) * 180) / Math.PI;
  const layers = [
    { c: C.cobalt, w: 1.0, d: 0.0 }, { c: C.tangerine, w: 0.8, d: 0.15 }, { c: C.flamingo, w: 0.6, d: 0.32 }, { c: C.lemon, w: 0.36, d: 0.5 },
  ];
  const body = 1 - ez(k * 1.2);
  return S(
    <g transform={`rotate(${ang})`}>
      {layers.map((ly, i) => {
        const f = c01((k - ly.d) / 0.5);
        if (f <= 0) return null;
        const head = L * ez(f);
        const tail = L * ez(c01((k - ly.d - 0.35) / 0.5));
        const th = r * ly.w * (1 - 0.55 * ez(f));
        const pts: string[] = [];
        for (let s = 0; s <= 30; s++) {
          const x = tail + ((head - tail) * s) / 30;
          const y = Math.sin(x / 90 - t * 3 + i) * 10 * (1 - x / L);
          pts.push(`${x.toFixed(1)},${(y - th / 2 * (1 - x / (L + 1))).toFixed(1)}`);
        }
        for (let s = 30; s >= 0; s--) {
          const x = tail + ((head - tail) * s) / 30;
          const y = Math.sin(x / 90 - t * 3 + i) * 10 * (1 - x / L);
          pts.push(`${x.toFixed(1)},${(y + th / 2 * (1 - x / (L + 1))).toFixed(1)}`);
        }
        return <polygon key={i} points={pts.join(' ')} fill={ly.c} opacity={0.92} />;
      })}
      {body > 0.02 && (
        // the planet first stretches like gum towards the neutron star (k up to 0.3), then thins out
        <g transform={`translate(${r * 0.9 * ez(k / 0.3)},0) scale(${(1 + 2.2 * ez(k / 0.3)) * Math.max(0.3, body)},${body * (1 - 0.35 * ez(k / 0.3))})`}>
          <circle r={r * body} fill={C.cobalt} />
          <circle r={r * 0.75 * body} fill={C.tangerine} opacity={k > 0.15 ? 1 : 0} />
          <circle r={r * 0.5 * body} fill={C.flamingo} opacity={k > 0.32 ? 1 : 0} />
          <circle r={r * 0.3 * body} fill={C.lemon} opacity={ez((k - 0.04) / 0.1)} />
        </g>
      )}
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
          <NeutronStar r={r} t={t} />
        </div>
      ))}
      {S(<circle r={r * (1 + 9 * ez(flash))} fill={C.paper} opacity={flash > 0 ? (1 - flash) * 0.9 : 0} />)}
    </>
  );
});

/** x003_cloud: the glowing cloud after the crash, with gold (Au) and platinum (Pt) tiles drifting out. k 0..1. */
registerElement('x003_cloud', (el, p, t) => {
  const k = K(el.k, p, 0);
  const n = el.n ?? 10;
  return S(
    <g>
      {Array.from({ length: 9 }, (_, i) => (
        <circle key={i} cx={Math.cos(i * 0.7) * 90 * (1 + 0.1 * Math.sin(t + i))} cy={Math.sin(i * 1.3) * 60} r={90 + 30 * rnd(i, 61)} fill={i % 2 ? C.grape : C.flamingo} opacity={0.22} />
      ))}
      {Array.from({ length: n }, (_, i) => {
        const f = c01((k - i / (n + 2)) / 0.3);
        if (f <= 0) return null;
        const a = rnd(i, 62) * Math.PI * 2;
        const d = 40 + ez(f) * (180 + 120 * rnd(i, 63));
        const gold = i % 3 !== 2;
        return (
          <g key={i} transform={`translate(${Math.cos(a) * d},${Math.sin(a) * d * 0.7 + Math.sin(t * 1.5 + i) * 6}) rotate(${Math.sin(t + i) * 8})`} opacity={ez(f)}>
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

/** x003_moonorbit: Earth with the Moon on a dotted orbit. pull 0..1 drags the orbit towards the right; snap 0..1 sends the Moon away. */
registerElement('x003_moonorbit', (el, p, t) => {
  const st = K(el.pull, p, 0), snap = K(el.snap, p, 0);
  const R = el.R ?? 260;
  const a = t * 0.8;
  const rx = R * (1 + 0.5 * st), ry = R * (1 - 0.25 * st);
  const mx0 = Math.cos(a) * rx + st * 120, my0 = Math.sin(a) * ry;
  const fly = ez(snap);
  const mx = mx0 + fly * 900, my = my0 - fly * 260;
  return (
    <>
      {S(<ellipse cx={st * 120} rx={rx} ry={ry} fill="none" stroke={C.paper} strokeWidth={3} strokeDasharray="6 14" opacity={0.45 * (1 - fly)} />)}
      <Globe r={el.r ?? 110} t={t} dark={0} />
      {S(
        <g transform={`translate(${mx},${my})`}>
          <circle r={36} fill={RIM} />
          <circle cx={-10} cy={-6} r={8} fill="#A9ADBF" /><circle cx={12} cy={10} r={6} fill="#A9ADBF" />
        </g>,
      )}
    </>
  );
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
    <rect x={-(el.w ?? 560) / 2} y={-(el.h ?? 330) / 2} width={el.w ?? 560} height={el.h ?? 330} rx={30} fill={C.grid} opacity={0.92} />
    <rect x={-(el.w ?? 560) / 2} y={-(el.h ?? 330) / 2} width={el.w ?? 560} height={el.h ?? 330} rx={30} fill="none" stroke={C.paper} strokeWidth={4} opacity={0.4} />
    <rect x={-(el.w ?? 560) / 2 + 30} y={(el.h ?? 330) / 2 - 40} width={(el.w ?? 560) - 60} height={10} rx={5} fill={C.deep} opacity={0.6} />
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
          : <circle key={i} cx={x} cy={y} r={5} fill={C.deep} stroke={C.cobalt} strokeWidth={1.5} opacity={0.55 * show} />;
      })}
      {q > 0 && [0, 1, 2, 3, 4].map((i) => (
        <text key={'q' + i} x={Math.cos(i * 1.3 + 0.4) * R * 0.6} y={Math.sin(i * 1.3 + 0.4) * R * 0.6 * flat + Math.sin(t * 2 + i) * 6} textAnchor="middle" fontFamily="Fredoka" fontWeight={600}
          fontSize={52} fill={C.lemon} opacity={ez((q - i * 0.12) / 0.4)}>?</text>
      ))}
    </g>,
  );
});

export const _x003 = [step, label];
