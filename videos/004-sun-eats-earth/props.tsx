// Video 004's own props (Will the Sun Eat Earth?). Every type is prefixed x004_.
// Flat shapes in the channel palette, light from the top right, no faces on props, no blur.
// el = element (keyframed values raw), p = scene progress, t = video seconds, lt = seconds since it appeared.
import React from 'react';
import { registerElement } from '../../shared/engine/registry';
import { kf, step } from '../../shared/engine/kf';
import { C, col } from '../../shared/brand/palette';
import { S, c01, ez, mix, rnd, label } from '../../shared/engine/props';
import { drawProp2 } from '../../shared/engine/props2';

const K = (v: any, p: number, d = 0) => (v === undefined ? d : kf(v, p, d));
const TAU = Math.PI * 2;

// ---------------------------------------------------------------- the Sun by age
// age: 0 today (lemon), 1 hottest (paler), 2 tired (tangerine), 3 red giant (red-flamingo)
const sunFill = (age: number) => {
  if (age <= 1) return mix(C.lemon, '#FFF0B8', age);
  if (age <= 2) return mix('#FFF0B8', C.tangerine, age - 1);
  return mix(C.tangerine, '#F0503C', age - 2);
};
registerElement('x004_sun', (el, p, t, lt) => {
  const r = K(el.r, p, 200);
  const age = K(el.age, p, 0);
  const bulge = K(el.bulge, p, 0);            // tidal bulge toward angle `ba` (degrees)
  const ba = el.baSpeed !== undefined ? (el.a0 ?? 0) + t * el.baSpeed : el.ba ?? 180;
  const flick = (el.flicker ? K(el.flicker, p, 0) : 0) * (0.5 + 0.5 * Math.sin(t * 7.3) * Math.sin(t * 3.1));
  const fill = sunFill(age);
  const g = 1;
  const breathe = 1 + 0.01 * Math.sin(t * 1.3);
  const R = r * breathe;
  const rays = c01(1.6 - age * 0.55);         // rays fade as the Sun swells into a giant
  return S(
    <g opacity={g * (1 - 0.18 * flick)}>
      <circle r={R * 1.18} fill={fill} opacity={0.16} />
      <circle r={R * 1.38} fill={fill} opacity={0.07} />
      {rays > 0 && (
        <g transform={`rotate(${t * 6})`} opacity={rays}>
          {Array.from({ length: 12 }, (_, i) => (
            <path key={i} d={`M${-R * 0.035},${-R * 1.1} L0,${-R * (1.26 + 0.06 * Math.sin(t * 2.4 + i * 1.7))} L${R * 0.035},${-R * 1.1}Z`} fill={mix(fill, C.paper, 0.35)} opacity={0.75} strokeLinejoin="round" stroke={mix(fill, C.paper, 0.35)} strokeWidth={R * 0.03} transform={`rotate(${(i * 360) / 12 + 15})`} />
          ))}
        </g>
      )}
      <g transform={`rotate(${ba})`}>
        <ellipse rx={R * (1 + 0.16 * bulge)} ry={R * (1 - 0.03 * bulge)} fill={fill} />
      </g>
      {/* inner shade away from the top-right light */}
      <circle cx={-R * 0.32} cy={R * 0.28} r={R * 0.74} fill={C.deep} opacity={0.12} />
      {/* slow surface cells for big giants */}
      {age > 2 && Array.from({ length: 9 }, (_, i) => (
        <circle key={i} cx={Math.cos(i * 2.4 + t * 0.05) * R * 0.55 * rnd(i, 2)} cy={Math.sin(i * 2.4 + t * 0.05) * R * 0.55 * rnd(i, 3)} r={R * (0.08 + 0.06 * rnd(i, 4))} fill={C.deep} opacity={0.06 * (age - 2)} />
      ))}
      <circle cx={R * 0.32} cy={-R * 0.34} r={R * 0.22} fill={C.paper} opacity={0.18} />
    </g>,
  );
});

// ---------------------------------------------------------------- Earth with states
// dry 0..1 (oceans to tan), glow 0..1 (molten orange), ice 0..1 (frozen white), dark 0..1 (frozen in the dark)
registerElement('x004_earth', (el, p, t, lt) => {
  const r = K(el.r, p, 150);
  const dry = K(el.dry, p, 0);
  const glow = K(el.glow, p, 0);
  const ice = K(el.ice, p, 0);
  const dark = K(el.dark, p, 0);
  const shift = (t * 0.03) % 1;
  const land = [
    'M-30,-22 Q-12,-36 6,-22 Q2,-2 -22,4 Q-36,-8 -30,-22Z',
    'M10,8 Q30,2 36,20 Q22,36 6,26 Q2,14 10,8Z',
    'M-8,-44 Q6,-48 14,-40 Q4,-34 -8,-44Z',
    'M-40,16 Q-28,12 -24,24 Q-34,32 -40,16Z',
  ];
  const sea = mix(mix(mix(C.cobalt, '#C8925A', dry), '#F06A2A', glow), '#DDE6F2', ice);
  const ground = mix(mix(mix(C.aqua, '#9A6A3C', dry), '#FFB04A', glow), C.paper, ice);
  const id = 'e' + Math.round((el.x0 ?? 0) + r * 7);
  return S(
    <g>
      <defs><clipPath id={id}><circle r={r} /></clipPath></defs>
      {glow > 0 && <circle r={r * 1.22} fill="#FF8A3A" opacity={0.25 * glow} />}
      <circle r={r} fill={sea} />
      <g clipPath={`url(#${id})`}>
        {[-1, 0, 1].map((k) => (
          <g key={k} transform={`translate(${(k + shift) * r * 2.6}, 0) scale(${r / 48})`}>
            {land.map((d, i) => <path key={i} d={d} fill={ground} />)}
            <ellipse cx={-16} cy={-6} rx={16} ry={4} fill={C.paper} opacity={0.55 * (1 - dry)} />
            <ellipse cx={22} cy={-20} rx={12} ry={3.5} fill={C.paper} opacity={0.55 * (1 - dry)} />
          </g>
        ))}
        {/* cracks on a dry or molten world */}
        {(dry > 0.4 || glow > 0) && Array.from({ length: 6 }, (_, i) => {
          const a = i * 1.05 + 0.3; const L = r * (0.4 + 0.4 * rnd(i, 9));
          return <path key={i} d={`M${Math.cos(a) * r * 0.1},${Math.sin(a) * r * 0.1} L${Math.cos(a + 0.2) * L * 0.6},${Math.sin(a + 0.2) * L * 0.6} L${Math.cos(a - 0.1) * L},${Math.sin(a - 0.1) * L}`}
            fill="none" stroke={glow > 0.2 ? '#FFE08A' : '#5C3A1E'} strokeWidth={r * 0.025} strokeLinecap="round" opacity={Math.max(c01((dry - 0.4) / 0.4) * 0.7, glow)} />;
        })}
        <circle cx={-r * 0.45} cy={r * 0.35} r={r * 1.1} fill={C.deep} opacity={0.18} />
      </g>
      <circle r={r} fill={C.deep} opacity={dark * 0.75} />
      <circle r={r} fill="none" stroke={C.paper} strokeWidth={Math.max(2, r * 0.03)} opacity={dark * 0.5} />
    </g>,
  );
});

// ---------------------------------------------------------------- other worlds
const PLANET: Record<string, [string, string]> = {
  mercury: ['#A9A4B4', '#7E7A8C'], venus: ['#F2D28A', '#D9AE5E'], mars: ['#E0663C', '#B44A2A'],
  jupiter: ['#E8B07A', '#B87A4A'], titan: ['#F0A23A', '#C77A22'], moon: ['#C9CCDA', '#A9ADBF'],
  icy: ['#DDE6F2', '#AFC0D8'], wd: ['#F6F2E9', '#DDE6F2'], neptune: ['#5B8DEF', '#3D6BD0'], saturn: ['#E8CF8A', '#C9A55A'],
};
registerElement('x004_planet', (el, p, t, lt) => {
  const r = K(el.r, p, 40);
  const [a, b] = PLANET[el.k ?? 'mercury'] ?? PLANET.mercury;
  const g = 1;
  const haze = el.k === 'titan';
  return S(
    <g opacity={g * K(el.o, p, 1)}>
      {el.k === 'wd' && <circle r={r * (2.2 + 0.15 * Math.sin(t * 3))} fill={C.paper} opacity={0.12} />}
      {haze && <circle r={r * 1.12} fill="#FFC870" opacity={0.35} />}
      <circle r={r} fill={a} />
      {(el.k === 'jupiter' || el.k === 'saturn') && [-0.45, -0.1, 0.25, 0.55].map((y, i) => { const hw = r * Math.sqrt(Math.max(0, 1 - (y + 0.065) * (y + 0.065))); return <rect key={i} x={-hw} y={r * y} width={hw * 2} height={r * 0.13} rx={r * 0.06} fill={b} opacity={0.8} />; })}
      {(el.k === 'mercury' || el.k === 'moon') && <>
        <circle cx={-r * 0.3} cy={-r * 0.2} r={r * 0.18} fill={b} /><circle cx={r * 0.3} cy={r * 0.3} r={r * 0.13} fill={b} />
      </>}
      <circle cx={-r * 0.4} cy={r * 0.32} r={r * 0.95} fill={C.deep} opacity={el.k === 'wd' ? 0.05 : 0.2} />
      {el.ring && <ellipse rx={r * 1.9} ry={r * 0.5} fill="none" stroke={b} strokeWidth={r * 0.12} opacity={0.8} />}
    </g>,
  );
});

// ---------------------------------------------------------------- elevator doors (full frame overlay)
// open 0 = doors shut, 1 = doors fully open; the frame and panel fade away once the doors are open.
// floor: keyframed text on the panel; ding: keyframed 0..1 light.
registerElement('x004_doors', (el, p, t, lt) => {
  const o = c01(K(el.open, p, 0));
  const e = o * o * (3 - 2 * o);
  const frame = 1 - ez((o - 0.82) / 0.18);
  const ding = c01(K(el.ding, p, 0) + (1 - o) * 0.25 * (0.5 + 0.5 * Math.sin(t * 3)));
  const hum = (1 - o) * 2.5 * Math.sin(t * 2.2);
  const floor = step<string>(el.floor, p, '');
  const W2 = 960, H2 = 540;
  const door = (side: number) => {
    const x0 = side < 0 ? -W2 - e * W2 : e * W2;
    return (
      <g key={side}>
        <rect x={x0} y={-H2} width={W2} height={H2 * 2} fill={C.grape} />
        <rect x={x0 + (side < 0 ? 0 : 0)} y={-H2} width={36} height={H2 * 2} fill={C.deep} opacity={0.18} />
        <rect x={x0 + 120} y={-H2 + 200} width={W2 - 240} height={H2 * 2 - 400} rx={20} fill={C.deep} opacity={0.1} />
        <rect x={side < 0 ? x0 + W2 - 10 : x0} y={-H2} width={10} height={H2 * 2} fill={C.deep} opacity={0.35} />
      </g>
    );
  };
  return S(
    <g opacity={K(el.opacity2, p, 1)}>
      <defs><clipPath id="x004dclip"><rect x={-W2} y={-H2} width={W2 * 2} height={H2 * 2} /></clipPath></defs>
      {e < 1 && <g clipPath="url(#x004dclip)"><g transform={`translate(0,${hum})`}>{[-1, 1].map(door)}</g></g>}
      <g opacity={frame}>
        {/* frame edges */}
        <rect x={-W2} y={-H2} width={70} height={H2 * 2} fill={C.ink} />
        <rect x={W2 - 70} y={-H2} width={70} height={H2 * 2} fill={C.ink} />
        <rect x={-W2} y={-H2} width={W2 * 2} height={120} fill={C.ink} />
        {/* floor panel */}
        <rect x={-300} y={-H2 + 16} width={600} height={88} rx={44} fill={C.deep} />
        <circle cx={-250} cy={-H2 + 60} r={22} fill={C.lemon} opacity={0.3 + 0.7 * ding} />
        <path d={`M-260,${-H2 + 68} L-250,${-H2 + 50} L-240,${-H2 + 68}Z`} fill={C.ink} />
        <text x={20} y={-H2 + 76} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={44} fill={mix(C.lemon, C.paper, 1 - ding)}>{floor}</text>
      </g>
    </g>,
  );
});

// ---------------------------------------------------------------- thermostat dial
registerElement('x004_dial', (el, p, t, lt) => {
  const v = c01(K(el.v, p, 0.3));
  const r = el.r ?? 110;
  const a = -130 + 260 * v;
  const g = 1;
  return S(
    <g opacity={g}>
      <circle r={r} fill={C.grid} stroke={C.paper} strokeWidth={6} />
      <path d={`M${Math.cos((-220 * Math.PI) / 180) * r * 0.78},${Math.sin((-220 * Math.PI) / 180) * r * 0.78} A${r * 0.78},${r * 0.78} 0 1 1 ${Math.cos((40 * Math.PI) / 180) * r * 0.78},${Math.sin((40 * Math.PI) / 180) * r * 0.78}`} fill="none" stroke={C.aqua} strokeWidth={10} strokeLinecap="round" opacity={0.5} />
      <path d={`M${Math.cos((-10 * Math.PI) / 180) * r * 0.78},${Math.sin((-10 * Math.PI) / 180) * r * 0.78} A${r * 0.78},${r * 0.78} 0 0 1 ${Math.cos((40 * Math.PI) / 180) * r * 0.78},${Math.sin((40 * Math.PI) / 180) * r * 0.78}`} fill="none" stroke={C.red} strokeWidth={10} strokeLinecap="round" opacity={0.8} />
      <g transform={`rotate(${a})`}>
        <path d={`M-8,0 L0,${-r * 0.72} L8,0Z`} fill={C.lemon} />
      </g>
      <circle r={14} fill={C.paper} />
    </g>,
  );
});

// ---------------------------------------------------------------- plant that droops and browns
registerElement('x004_plant', (el, p, t, lt) => {
  const s = (el.s ?? 200) / 200;
  const d = c01(K(el.droop, p, 0));
  const g = 1;
  const leaf = mix(C.aqua, '#9A6A3C', d);
  const sway = Math.sin(t * 1.4) * 3 * (1 - d);
  return S(
    <g transform={`scale(${s})`} opacity={g}>
      <path d="M-50,0 L50,0 L38,60 L-38,60Z" fill={C.tangerine} />
      <rect x={-56} y={-10} width={112} height={18} rx={6} fill={mix(C.tangerine, C.deep, 0.25)} />
      <g transform={`rotate(${sway + d * 18})`}>
        <path d={`M0,-8 Q${-6 - d * 30},-90 ${-d * 70},${-170 + d * 70}`} fill="none" stroke={leaf} strokeWidth={10} strokeLinecap="round" />
        {[0.35, 0.6, 0.85].map((f, i) => {
          const x = -d * 70 * f; const y = -8 + (-162 + d * 70) * f; const side = i % 2 ? 1 : -1;
          return <ellipse key={i} cx={x + side * 30} cy={y + d * 26} rx={34} ry={14} fill={leaf} transform={`rotate(${side * (20 + d * 60)} ${x + side * 30} ${y + d * 26})`} />;
        })}
      </g>
    </g>,
  );
});

// ---------------------------------------------------------------- line chart that draws on
// pts: [[x 0..1, y 0..1], ...]; f: drawn fraction 0..1; w,h: size; xl/yl: axis labels
registerElement('x004_chart', (el, p, t, lt) => {
  const w = el.w ?? 900, h = el.h ?? 420;
  const f = c01(K(el.f, p, 1));
  const c = col(el.color ?? 'lemon');
  const pts: number[][] = el.pts ?? [[0, 0.2], [1, 0.8]];
  const g = 1;
  const N = 120; const path: string[] = [];
  const at = (u: number) => {
    let i = 0; while (i < pts.length - 2 && pts[i + 1][0] < u) i++;
    const [x0, y0] = pts[i]; const [x1, y1] = pts[i + 1];
    const k = x1 === x0 ? 0 : (u - x0) / (x1 - x0);
    const s = k * k * (3 - 2 * k);
    return y0 + (y1 - y0) * (el.smooth === false ? k : s);
  };
  const u0 = pts[0][0], u1 = pts[pts.length - 1][0];
  let last: number[] = [0, 0];
  for (let i = 0; i <= N; i++) {
    const u = u0 + ((u1 - u0) * i) / N;
    if ((u - u0) / (u1 - u0 || 1) > f) break;
    const X = -w / 2 + u * w; const Y = h / 2 - at(u) * h;
    path.push(`${i ? 'L' : 'M'}${X.toFixed(1)},${Y.toFixed(1)}`); last = [X, Y];
  }
  return S(
    <g opacity={g * K(el.o, p, 1)}>
      <line x1={-w / 2} y1={h / 2} x2={w / 2 + 20} y2={h / 2} stroke={C.paper} strokeWidth={4} opacity={0.6} />
      <line x1={-w / 2} y1={h / 2} x2={-w / 2} y2={-h / 2 - 20} stroke={C.paper} strokeWidth={4} opacity={0.6} />
      {el.yl && <text x={-w / 2 + 16} y={-h / 2 - 30} fontFamily="Fredoka" fontWeight={600} fontSize={36} fill={C.paper}>{el.yl}</text>}
      {el.xl && <text x={w / 2} y={h / 2 + 50} textAnchor="end" fontFamily="Inter" fontWeight={500} fontSize={30} fill={C.paper} opacity={0.8}>{el.xl}</text>}
      {path.length > 1 && <path d={path.join(' ')} fill="none" stroke={c} strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" />}
      {path.length > 1 && f > 0.01 && <circle cx={last[0]} cy={last[1]} r={14 + 3 * Math.sin(t * 5)} fill={c} />}
    </g>,
  );
});

// ---------------------------------------------------------------- a loop of three labelled steps with turning arrows
registerElement('x004_loop', (el, p, t, lt) => {
  const R = el.r ?? 230;
  const items: string[] = el.items ?? ['A', 'B', 'C'];
  const spd = K(el.speed, p, 1);
  const g = 1;
  const ph = el._ph ?? 0;
  const turn = (t * 40 * spd + ph) % 360;
  const n = items.length;
  return S(
    <g opacity={g}>
      <circle r={R} fill="none" stroke={C.paper} strokeWidth={4} opacity={0.25} strokeDasharray="10 16" />
      {Array.from({ length: 3 }, (_, i) => {
        const a = ((turn + i * 120) * Math.PI) / 180;
        return <g key={i} transform={`translate(${Math.cos(a) * R},${Math.sin(a) * R}) rotate(${(turn + i * 120) + 90})`}><path d="M-16,-12 L16,0 L-16,12Z" fill={col(el.color ?? 'lemon')} /></g>;
      })}
      {items.map((s, i) => {
        const a = (-90 + (i * 360) / n) * (Math.PI / 180);
        const show = ez((lt - 0.3 - i * 0.5) / 0.5);
        return <g key={i} transform={`translate(${Math.cos(a) * R},${Math.sin(a) * R})`} opacity={show}>
          <rect x={-150} y={-38} width={300} height={76} rx={38} fill={C.grid} stroke={C.paper} strokeWidth={4} />
          <text y={13} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={36} fill={C.paper}>{s}</text>
        </g>;
      })}
    </g>,
  );
});

// ---------------------------------------------------------------- falling rain that carries CO2 dots into a rock
registerElement('x004_rain', (el, p, t, lt) => {
  const w = el.w ?? 600, h = el.h ?? 420;
  const rate = K(el.rate, p, 1);
  const co2 = c01(K(el.co2, p, 1));           // how many CO2 dots are left in the air
  const g = 1;
  return S(
    <g opacity={g}>
      {Array.from({ length: 14 }, (_, i) => {
        const x = -w / 2 + (i + 0.5) * (w / 14) + Math.sin(i * 3.1) * 10;
        const ph = ((t * 0.55 * rate + rnd(i, 4)) % 1);
        const y = -h / 2 + ph * h;
        return <g key={i} opacity={ez(ph / 0.1) * (1 - ez((ph - 0.85) / 0.15))}>
          <path d={`M${x},${y - 30} Q${x + 15},${y} ${x},${y + 10} Q${x - 15},${y} ${x},${y - 30}Z`} fill={C.aqua} />
          {i % 2 === 0 && <circle cx={x + 14} cy={y + 2} r={6} fill={C.paper} opacity={0.8} />}
        </g>;
      })}
      {Array.from({ length: 16 }, (_, i) => (
        <circle key={'c' + i} cx={-w / 2 + rnd(i, 1) * w} cy={-h / 2 - 50 - rnd(i, 2) * 80 + Math.sin(t + i) * 6} r={9} fill={C.paper}
          opacity={0.75 * ez((co2 * 16 - i) )} />
      ))}
    </g>,
  );
});

// ---------------------------------------------------------------- steam rising from an ocean
registerElement('x004_steam', (el, p, t, lt) => {
  const w = el.w ?? 900; const k = c01(K(el.k, p, 1));
  return S(
    <g opacity={1}>
      {Array.from({ length: 9 }, (_, i) => {
        const x = -w / 2 + (i + 0.5) * (w / 9);
        const ph = (t * 0.3 + rnd(i, 6)) % 1;
        const y = -ph * 360;
        return <path key={i} d={`M${x},${y} q20,-30 0,-60 q-20,-30 0,-60`} fill="none" stroke={C.paper} strokeWidth={7} strokeLinecap="round" opacity={k * 0.55 * (1 - ph)} />;
      })}
    </g>,
  );
});

// ---------------------------------------------------------------- a water molecule that splits at k
registerElement('x004_h2o', (el, p, t, lt) => {
  const k = ez(K(el.k, p, 0));
  const s = (el.s ?? 100) / 100;
  return S(
    <g transform={`scale(${s})`} opacity={1}>
      <circle cx={-56 - 80 * k} cy={34 + 40 * k} r={26} fill={C.paper} opacity={1 - 0.5 * k} />
      <circle cx={56 + 80 * k} cy={34 + 40 * k} r={26} fill={C.paper} opacity={1 - 0.5 * k} />
      <line x1={-40 - 60 * k} y1={24 + 30 * k} x2={-10} y2={4} stroke={C.paper} strokeWidth={8} opacity={1 - k} />
      <line x1={40 + 60 * k} y1={24 + 30 * k} x2={10} y2={4} stroke={C.paper} strokeWidth={8} opacity={1 - k} />
      <circle cx={0} cy={-6 - 90 * k} r={40} fill={C.red} />
      {k > 0.05 && k < 0.9 && <circle r={90 * k} fill="none" stroke={C.lemon} strokeWidth={6} opacity={1 - k} />}
    </g>,
  );
});

// ---------------------------------------------------------------- coin flip (2D squash)
registerElement('x004_coin', (el, p, t, lt) => {
  const k = c01(K(el.k, p, 0));
  const r = el.r ?? 90;
  const flips = 5;
  const sq = Math.cos(k * flips * Math.PI);
  const up = Math.sin(k * Math.PI) * 220;
  const face = sq >= 0;
  return S(
    <g transform={`translate(0,${-up})`} opacity={1}>
      <ellipse rx={r} ry={r * Math.max(0.06, Math.abs(sq))} fill={face ? C.lemon : C.tangerine} />
      <ellipse rx={r * 0.7} ry={r * 0.7 * Math.max(0.06, Math.abs(sq))} fill="none" stroke={C.deep} strokeWidth={6} opacity={0.2} />
      {Math.abs(sq) > 0.5 && <text y={r * 0.2} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={r * 0.56} fill={C.ink} transform={`scale(1,${Math.abs(sq)})`}>50%</text>}
    </g>,
  );
});

// ---------------------------------------------------------------- dense dot grid revealed by a sweep (model runs)
registerElement('x004_dots', (el, p, t, lt) => {
  const w = el.w ?? 700, h = el.h ?? 360; const f = c01(K(el.f, p, 1));
  const cols = el.cols ?? 40, rows = el.rows ?? 18;
  const c = col(el.color ?? 'aqua');
  return S(
    <g opacity={K(el.o, p, 1)}>
      {Array.from({ length: cols * rows }, (_, i) => {
        const cx = i % cols, cy = Math.floor(i / cols);
        const show = ez((f * (cols + 6) - cx - rnd(i, 3) * 6) / 2);
        return show > 0 && <circle key={i} cx={-w / 2 + (cx + 0.5) * (w / cols)} cy={-h / 2 + (cy + 0.5) * (h / rows)} r={4.5} fill={c} opacity={show * (0.5 + 0.5 * rnd(i, 5))} />;
      })}
    </g>,
  );
});

// ---------------------------------------------------------------- tug of war rope with a flag; m = -1 (left wins) .. 1 (right wins)
registerElement('x004_rope', (el, p, t, lt) => {
  const w = el.w ?? 1100; const m = K(el.m, p, 0);
  const g = 1;
  const sag = 10 + 6 * Math.sin(t * 3);
  const shift = m * (el.travel ?? 160);
  return S(
    <g opacity={g}>
      <path d={`M${-w / 2 + shift},0 Q${shift},${sag} ${w / 2 + shift},0`} fill="none" stroke="#C9A36A" strokeWidth={14} strokeLinecap="round" />
      <path d={`M${-w / 2 + shift},0 Q${shift},${sag} ${w / 2 + shift},0`} fill="none" stroke="#8A6A3A" strokeWidth={14} strokeLinecap="round" strokeDasharray="6 22" />
      <line x1={0} y1={-90} x2={0} y2={90} stroke={C.paper} strokeWidth={4} strokeDasharray="10 12" opacity={0.6} />
      <g transform={`translate(${shift},${sag * 0.5})`}>
        <line x1={0} y1={0} x2={0} y2={70} stroke={C.paper} strokeWidth={5} />
        <path d="M0,70 L44,86 L0,102Z" fill={C.red} />
      </g>
    </g>,
  );
});

// ---------------------------------------------------------------- planetary nebula: soft rings drifting outward
registerElement('x004_nebula', (el, p, t, lt) => {
  const k = c01(K(el.k, p, 1)); const R = el.r ?? 380;
  const cs = [C.aqua, C.grape, C.flamingo, C.cobalt];
  return S(
    <g opacity={1 * K(el.o, p, 1)}>
      {cs.map((c, i) => {
        const r = R * (0.25 + 0.75 * ez(k - i * 0.08)) * (1 + 0.02 * Math.sin(t + i));
        return <ellipse key={i} rx={r * (1 + 0.08 * i)} ry={r * (0.86 - 0.05 * i)} fill="none" stroke={c} strokeWidth={30 - i * 4} opacity={0.32 - i * 0.04} transform={`rotate(${20 + i * 25 + t * 2})`} />;
      })}
      <circle r={R * 0.5 * ez(k)} fill={C.aqua} opacity={0.08} />
    </g>,
  );
});

// ---------------------------------------------------------------- heat shimmer lines (no blur)
registerElement('x004_heat', (el, p, t, lt) => {
  const w = el.w ?? 1600; const n = el.n ?? 7; const k = c01(K(el.k, p, 1));
  return S(
    <g opacity={1 * k}>
      {Array.from({ length: n }, (_, i) => {
        const y = -i * 70 - ((t * 30) % 70);
        const pts = Array.from({ length: 30 }, (_, j) => `${-w / 2 + (j * w) / 29},${y + Math.sin(j * 0.7 + t * 2 + i) * 8}`).join(' ');
        return <polyline key={i} points={pts} fill="none" stroke="#FFB04A" strokeWidth={4} opacity={0.25 * (1 - i / n)} />;
      })}
    </g>,
  );
});

// ---------------------------------------------------------------- orbit ring with a planet going round (top-down view)
// R: ring radius (keyframed), k: planet kind ('earth' draws a small globe), a0: start angle, speed: deg/s, show: ring visible
registerElement('x004_orbit', (el, p, t, lt) => {
  const R = K(el.R, p, 300); const r = el.r ?? 26;
  const a = (el.ang !== undefined ? K(el.ang, p, 0) : (el.a0 ?? 0) + t * (el.speed ?? 8)) * (Math.PI / 180);
  const o = K(el.o, p, 1);
  const pk = el.k ?? 'earth';
  const PC: Record<string, string> = { earth: C.cobalt, mercury: '#A9A4B4', venus: '#F2D28A', mars: '#E0663C', jupiter: '#E8B07A' };
  const x = Math.cos(a) * R, y = Math.sin(a) * R * (el.flat ?? 1);
  const dry = K(el.dry, p, 0);
  const dark = K(el.dark, p, 0);
  return S(
    <g opacity={o}>
      {el.ring !== false && <ellipse rx={R} ry={R * (el.flat ?? 1)} fill="none" stroke={C.paper} strokeWidth={3} strokeDasharray="8 14" opacity={0.35} />}
      <g transform={`translate(${x},${y})`}>
        <circle r={r} fill={pk === 'earth' ? mix(C.cobalt, '#9A6A3C', dry) : PC[pk]} />
        {pk === 'earth' && <path d={`M${-r * 0.5},${-r * 0.2} q${r * 0.3},${-r * 0.4} ${r * 0.6},0 q${-r * 0.2},${r * 0.5} ${-r * 0.6},0Z`} fill={mix(C.aqua, '#5C3A1E', dry)} />}
        <circle cx={-r * 0.35} cy={r * 0.3} r={r * 0.9} fill={C.deep} opacity={0.2} />
        {dark > 0 && <circle r={r} fill={C.deep} opacity={0.7 * dark} />}
        {dark > 0 && <circle r={r} fill="none" stroke={C.paper} strokeWidth={2} opacity={0.5 * dark} />}
      </g>
    </g>,
  );
});

// ---------------------------------------------------------------- Webb-style telescope mirror (flat gold hexagons)
registerElement('x004_webb', (el, p, t, lt) => {
  const s = (el.s ?? 120) / 100;
  const hex = (cx: number, cy: number, i: number) => {
    const pts = Array.from({ length: 6 }, (_, k) => { const a = (k * 60 + 30) * Math.PI / 180; return `${cx + Math.cos(a) * 20},${cy + Math.sin(a) * 20}`; }).join(' ');
    return <polygon key={i} points={pts} fill={mix('#F2C14E', '#C98B2A', rnd(i, 2) * 0.6)} stroke={C.deep} strokeWidth={2} />;
  };
  const cells: [number, number][] = [[0, 0], [0, -35], [0, 35], [30, -17], [30, 17], [-30, -17], [-30, 17], [60, 0], [-60, 0], [30, -52], [-30, -52], [30, 52], [-30, 52], [60, -35], [-60, 35], [60, 35], [-60, -35]];
  return S(
    <g transform={`scale(${s}) rotate(${Math.sin(t * 0.8) * 3})`} opacity={1}>
      <path d="M-110,80 L110,80 L80,110 L-80,110Z" fill={C.grape} opacity={0.8} />
      {cells.map(([x, y], i) => hex(x, y, i))}
    </g>,
  );
});

// ---------------------------------------------------------------- explosion burst cartoon (for the "Sun explodes" myth), deflates with k
registerElement('x004_boom', (el, p, t, lt) => {
  const k = c01(K(el.k, p, 0)); const r = (el.r ?? 200) * (1 - 0.85 * ez(k));
  const pts = Array.from({ length: 24 }, (_, i) => {
    const a = (i / 24) * TAU; const rr = i % 2 ? r * 0.62 : r * (1 + 0.08 * Math.sin(t * 6 + i));
    return `${Math.cos(a) * rr},${Math.sin(a) * rr}`;
  }).join(' ');
  return S(
    <g opacity={1 * (1 - ez((k - 0.85) / 0.15))}>
      <polygon points={pts} fill={C.tangerine} />
      <polygon points={pts} fill={C.lemon} transform="scale(0.62)" />
      <circle r={r * 0.25} fill={C.paper} />
    </g>,
  );
});

// ---------------------------------------------------------------- range bar between two values, with a soft fill
registerElement('x004_range', (el, p, t, lt) => {
  const w = el.w ?? 700; const f = c01(K(el.f, p, 1));
  const c = col(el.color ?? 'lemon');
  return S(
    <g opacity={1}>
      <rect x={-w / 2} y={-18} width={w * f} height={36} rx={18} fill={c} opacity={0.35} />
      <rect x={-w / 2} y={-18} width={w * f} height={36} rx={18} fill="none" stroke={c} strokeWidth={4} />
      {[0, 1].map((i) => <circle key={i} cx={-w / 2 + (i ? w * f : 0)} cy={0} r={16} fill={c} opacity={i ? f : 1} />)}
    </g>,
  );
});


// ---------------------------------------------------------------- cut-away core of the Sun
// fuse 0..1: hydrogen pairs squeezing into helium; ash 0..1: grey helium filling the core;
// shell 0..1: bright burning shell moving outward; R: outer radius (keyframed), core: core radius (keyframed)
registerElement('x004_core', (el, p, t, lt) => {
  const R = K(el.R, p, 260); const cr = K(el.core, p, R * 0.42);
  const fuse = c01(K(el.fuse, p, 1)); const ash = c01(K(el.ash, p, 0)); const shell = c01(K(el.shell, p, 0));
  const age = K(el.age, p, 0);
  const fill = sunFill(age);
  const glow = K(el.glow, p, 0);
  const cut = c01(K(el.cut, p, 1));
  return S(
    <g>
      <circle r={R * 1.12} fill={fill} opacity={0.14} />
      <circle r={R * 1.3} fill={fill} opacity={0.06} />
      <circle r={R} fill={fill} />
      <circle cx={-R * 0.3} cy={R * 0.26} r={R * 0.76} fill={C.deep} opacity={0.1} />
      <circle cx={R * 0.32} cy={-R * 0.34} r={R * 0.22} fill={C.paper} opacity={0.14} />
      <g opacity={cut}>
      <circle r={cr} fill={mix(C.tangerine, '#FFF6D8', glow)} opacity={0.9} />
      {/* helium ash */}
      {Array.from({ length: 26 }, (_, i) => {
        const a = i * 2.39996; const d = cr * 0.85 * Math.sqrt((i + 0.5) / 26);
        const on = ez(ash * 26 - i);
        return on > 0 && <circle key={'a' + i} cx={Math.cos(a) * d} cy={Math.sin(a) * d} r={cr * 0.1} fill="#8E8AA0" opacity={0.85 * on} />;
      })}
      {/* hydrogen pairs fusing: two dots slide together, flash, and leave one bigger dot */}
      {fuse > 0 && Array.from({ length: 6 }, (_, i) => {
        const ph = (t * 0.45 + i / 6) % 1;
        const a = i * 1.047 + 0.4; const d = cr * 0.55;
        const cx = Math.cos(a) * d, cy = Math.sin(a) * d;
        const gap = cr * 0.22 * (1 - ez(ph / 0.55));
        const fl = ph > 0.55 && ph < 0.75 ? 1 - Math.abs(ph - 0.65) / 0.1 : 0;
        return <g key={'f' + i} opacity={fuse * (1 - ez((ph - 0.85) / 0.15))}>
          {ph < 0.6 ? <>
            <circle cx={cx - gap} cy={cy} r={cr * 0.1} fill={C.paper} />
            <circle cx={cx + gap} cy={cy} r={cr * 0.1} fill={C.paper} />
          </> : <circle cx={cx} cy={cy} r={cr * 0.14} fill="#B9B4CC" />}
          {fl > 0 && <circle cx={cx} cy={cy} r={cr * (0.12 + 0.2 * fl)} fill="none" stroke={C.paper} strokeWidth={4} opacity={fl} />}
        </g>;
      })}
      {shell > 0 && <circle r={cr + (R - cr) * 0.08 + (R - cr) * 0.5 * shell} fill="none" stroke="#FFF6D8" strokeWidth={14} opacity={0.85 * Math.min(1, shell * 4)} />}
      <circle r={cr} fill="none" stroke={C.paper} strokeWidth={4} strokeDasharray="10 12" opacity={0.5} />
      </g>
    </g>,
  );
});

// ---------------------------------------------------------------- sparkles of light flying from (0,0) to (dx,dy)
registerElement('x004_spark', (el, p, t, lt) => {
  const dx = K(el.dx, p, 400), dy = K(el.dy, p, 0); const n = el.n ?? 8; const k = c01(K(el.k, p, 1));
  return S(
    <g opacity={k}>
      {Array.from({ length: n }, (_, i) => {
        const ph = (t * 0.5 + i / n) % 1; const e = ph * ph * (3 - 2 * ph);
        const wob = Math.sin(ph * 6 + i) * 30;
        const x = dx * e, y = dy * e + wob * Math.sin(ph * Math.PI);
        const s = (el.size ?? 18) + 6 * Math.sin(t * 6 + i);
        return <g key={i} transform={`translate(${x},${y}) rotate(${t * 90 + i * 40})`} opacity={Math.sin(ph * Math.PI)}>
          <path d={`M0,${-s} L${s * 0.28},${-s * 0.28} L${s},0 L${s * 0.28},${s * 0.28} L0,${s} L${-s * 0.28},${s * 0.28} L${-s},0 L${-s * 0.28},${-s * 0.28}Z`} fill={C.lemon} />
        </g>;
      })}
    </g>,
  );
});

// ---------------------------------------------------------------- red fog of thin gas (the giant's outer layers)
registerElement('x004_fog', (el, p, t, lt) => {
  const R = el.r ?? 500; const k = c01(K(el.k, p, 1));
  return S(
    <g opacity={k}>
      {Array.from({ length: 60 }, (_, i) => {
        const a = rnd(i, 1) * TAU + t * 0.04 * (rnd(i, 2) - 0.5);
        const d = R * Math.sqrt(rnd(i, 3));
        return <circle key={i} cx={Math.cos(a) * d} cy={Math.sin(a) * d * 0.7} r={18 + 40 * rnd(i, 4)} fill={i % 3 ? '#F0503C' : C.tangerine} opacity={0.08 + 0.12 * rnd(i, 5)} />;
      })}
    </g>,
  );
});

// ---------------------------------------------------------------- flat pieces drifting apart and fading (k 0..1)
registerElement('x004_shards', (el, p, t, lt) => {
  const r = el.r ?? 60; const k = c01(K(el.k, p, 0));
  if (k <= 0) return null;
  return S(
    <g opacity={1 - ez((k - 0.5) / 0.5)}>
      {Array.from({ length: 9 }, (_, i) => {
        const a = (i / 9) * TAU + rnd(i, 7); const d = r * 0.3 + r * 2.2 * ez(k) * (0.6 + 0.6 * rnd(i, 8));
        const s = r * (0.28 + 0.2 * rnd(i, 9));
        return <path key={i} d={`M0,${-s} L${s * 0.9},${s * 0.4} L${-s * 0.7},${s * 0.7}Z`} fill={i % 2 ? '#FFB04A' : '#FFE08A'}
          transform={`translate(${Math.cos(a) * d},${Math.sin(a) * d}) rotate(${k * 160 * (rnd(i, 10) - 0.5) + i * 40})`} />;
      })}
    </g>,
  );
});

// ---------------------------------------------------------------- a laser pulse bouncing between (0,0) and (dx,dy)
registerElement('x004_laser', (el, p, t, lt) => {
  const dx = K(el.dx, p, 600), dy = K(el.dy, p, 0); const k = c01(K(el.k, p, 1));
  const ph = (t * 0.7) % 1; const u = ph < 0.5 ? ph * 2 : 2 - ph * 2;
  return S(
    <g opacity={k}>
      <line x1={0} y1={0} x2={dx} y2={dy} stroke={C.red} strokeWidth={3} strokeDasharray="6 14" opacity={0.5} />
      <circle cx={dx * u} cy={dy * u} r={12} fill={C.red} />
      <circle cx={dx * u} cy={dy * u} r={24} fill={C.red} opacity={0.25} />
    </g>,
  );
});


// ---------------------------------------------------------------- stellar wind: soft rings puffing outward from r0 to r1
registerElement('x004_wind', (el, p, t, lt) => {
  const r0 = el.r0 ?? 180, r1 = el.r1 ?? 520; const k = c01(K(el.k, p, 1)); const flat = el.flat ?? 1;
  return S(
    <g opacity={k}>
      {Array.from({ length: 4 }, (_, i) => {
        const ph = (t * 0.22 + i / 4) % 1; const r = r0 + (r1 - r0) * ph;
        return <ellipse key={i} rx={r} ry={r * flat} fill="none" stroke={el.color ? col(el.color) : '#FF9A6A'} strokeWidth={10 * (1 - ph) + 2} strokeDasharray="4 18" strokeLinecap="round" opacity={0.55 * Math.sin(ph * Math.PI)} />;
      })}
    </g>,
  );
});


// ---------------------------------------------------------------- a shared prop (el.as) drawn as if it had been on screen for a while,
// so it can carry over from one scene to the next without fading in again (the engine's own entrance still applies)
registerElement('x004_g', (el, p, t, lt, sec) => drawProp2({ ...el, t: el.as }, p, t, lt + 60, sec));

// ---------------------------------------------------------------- the sea, with a gently moving wavy top
registerElement('x004_sea', (el, p, t, lt) => {
  const w = el.w ?? 1920, h = el.h ?? 260; const lvl = K(el.lvl, p, 0);
  const top = -h / 2 + lvl;
  const pts = Array.from({ length: 41 }, (_, j) => `${-w / 2 + (j * w) / 40},${top + Math.sin(j * 0.8 + t * 1.6) * 7}`).join(' L');
  return S(
    <g>
      <path d={`M${pts} L${w / 2},${h / 2} L${-w / 2},${h / 2}Z`} fill={C.cobalt} />
      <path d={`M${pts}`} fill="none" stroke={C.aqua} strokeWidth={5} opacity={0.7} />
      {[0.35, 0.65].map((f, i) => <line key={i} x1={-w / 2 + 80 + i * 300 + ((t * 20) % 200)} y1={top + h * f * 0.8} x2={-w / 2 + 220 + i * 300 + ((t * 20) % 200)} y2={top + h * f * 0.8} stroke={C.paper} strokeWidth={4} strokeLinecap="round" opacity={0.25} />)}
    </g>,
  );
});

export const _unused = [React, label];
