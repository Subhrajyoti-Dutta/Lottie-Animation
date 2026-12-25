// Video 004's own props (Will the Sun Eat Earth?). Every type is prefixed x004_.
// Flat shapes in the channel palette, light from the top right, no faces on props, no blur.
// el = element (keyframed values raw), p = scene progress, t = video seconds, lt = seconds since it appeared.
import React from 'react';
import { registerElement } from '../../shared/engine/registry';
import '../../shared/engine/skies';
import { kf, step } from '../../shared/engine/kf';
import { C, col } from '../../shared/brand/palette';
import { S, c01, ez, mix, rnd, label } from '../../shared/engine/props';
import { drawProp2 } from '../../shared/engine/props2';
import { OrbitRing, onHalf } from '../../shared/engine/curve';
import { ARM_POSES } from '../../shared/motions/rig';

// both hands on the rope: pullR for the left team (rope on their right), pullL for the right team
ARM_POSES.pullR = (s) => (s > 0 ? { c: [26, 26], h: [44, 26] } : { c: [6, 40], h: [34, 40], front: true });
ARM_POSES.pullL = (s) => (s < 0 ? { c: [-26, 26], h: [-44, 26] } : { c: [-6, 40], h: [-34, 40], front: true });

const K = (v: any, p: number, d = 0) => (v === undefined ? d : kf(v, p, d));
const TAU = Math.PI * 2;

// ---------------------------------------------------------------- the Sun by age
// age: 0 today (lemon), 1 hottest (paler), 2 tired (tangerine), 3 red giant (red-flamingo)
const sunFill = (age: number) => {
  if (age <= 1) return mix(C.lemon, '#FFF0B8', age);
  if (age <= 2) return mix('#FFF0B8', C.tangerine, age - 1);
  return mix(C.tangerine, '#F0503C', age - 2);
};
/** The Sun's body: bright centre, darker rim, boiling cells, a soft moving glow and loops of gas at the rim. It shines, so it has no shadow side. */
const SunDisc: React.FC<{ R: number; age: number; t: number; bulge?: number; ba?: number }> = ({ R, age, t, bulge = 0, ba = 0 }) => {
  const fill = sunFill(age), id = 'sun' + Math.round(age * 60), giant = c01(age - 2), cells = R < 60 ? 24 : R > 420 ? 300 : 120;
  const wavy = (q: number, amp: number, sp: number, n: number) => {
    const N = 220;
    const P = Array.from({ length: N + 1 }, (_, i) => {
      const a = (i / N) * TAU;
      const w = 1 + amp * (Math.sin(a * n + t * sp) * 0.6 + Math.sin(a * (n + 4) - t * sp * 0.7 + 2) * 0.4);
      const e = 1 + 0.16 * bulge * Math.pow(Math.abs(Math.cos(a - (ba * Math.PI) / 180)), 3);
      return `${(Math.cos(a) * R * q * w * e).toFixed(1)},${(Math.sin(a) * R * q * w * e).toFixed(1)}`;
    });
    return `M${P.join('L')}Z`;
  };
  return (
    <g>
      <defs>
        <radialGradient id={id} gradientUnits="userSpaceOnUse" cx={0} cy={0} r={R * (1 + 0.1 * bulge)}>
          <stop offset={0} stopColor={mix(fill, '#FFF7DC', 0.55 - 0.2 * giant)} /><stop offset={0.5} stopColor={mix(fill, '#FFE9A8', 0.22 - 0.1 * giant)} />
          <stop offset={0.85} stopColor={fill} /><stop offset={1} stopColor={mix(fill, C.tangerine, 0.45 - 0.2 * giant)} />
        </radialGradient>
        <radialGradient id={id + 'h'}><stop offset={0} stopColor="#FFC08A" stopOpacity={0.6} /><stop offset={1} stopColor="#FFC08A" stopOpacity={0} /></radialGradient>
        <radialGradient id={id + 'c'}><stop offset={0} stopColor="#A82A1C" stopOpacity={0.5} /><stop offset={1} stopColor="#A82A1C" stopOpacity={0} /></radialGradient>
        <radialGradient id={id + 'g'} gradientUnits="userSpaceOnUse" cx={0} cy={0} r={R * 1.55}>
          <stop offset={0.55} stopColor={fill} stopOpacity={0.55} /><stop offset={1} stopColor={fill} stopOpacity={0} />
        </radialGradient>
      </defs>
      <circle r={R * 1.55} fill={`url(#${id}g)`} />
      <path d={wavy(1.14, 0.016, 1.1, 7)} fill={fill} opacity={0.18} />
      <path d={wavy(1.06, 0.01, 1.6, 9)} fill={fill} opacity={0.35} />
      {Array.from({ length: 5 }, (_, i) => { // loops of glowing gas standing on the rim
        const a = i * 1.31 + 0.5 + t * 0.03, g = 0.5 + 0.5 * Math.sin(t * 0.5 + i * 2.1), q = Math.min(1, 420 / R), h = R * (0.05 + 0.1 * g) * q, w = R * (0.09 + 0.03 * (i % 3)) * q;
        return <path key={i} d={`M${-w},4 C${-w},${-h * 1.5} ${w},${-h * 1.5} ${w},4`} fill="none" stroke={mix(fill, C.tangerine, 0.35)} strokeWidth={Math.min(9, R * 0.022)} strokeLinecap="round" opacity={0.75}
          transform={`rotate(${(a * 180) / Math.PI + 90}) translate(0,${-R * 0.985})`} />;
      })}
      <path d={wavy(1, 0.004 + 0.006 * giant, 1.3, 8)} fill={`url(#${id})`} />
      {giant > 0 && Array.from({ length: 9 }, (_, i) => { // a giant's huge, soft hot and cool patches, slowly rising and sinking
        const a = i * 2.39996 + 0.4 + t * 0.01, d = R * 0.74 * Math.sqrt((i + 0.4) / 9), b = 0.5 + 0.5 * Math.sin(t * 0.35 + i * 2.2);
        return <circle key={'p' + i} cx={Math.cos(a) * d} cy={Math.sin(a) * d} r={R * (0.2 + 0.05 * b)} fill={`url(#${id}${i % 2 ? 'h' : 'c'})`} opacity={giant * (0.45 + 0.45 * b)} />;
      })}
      {Array.from({ length: cells }, (_, i) => { // boiling cells, spread evenly, breathing at their own pace
        const a = i * 2.39996 + t * 0.012, d = R * 0.94 * Math.sqrt((i + 0.5) / cells), b = 0.5 + 0.5 * Math.sin(t * (0.5 + 0.5 * rnd(i, 21)) + i * 1.9);
        const s = R * (0.78 / Math.sqrt(cells)) * (0.55 + 0.5 * rnd(i, 22));
        const sq = Math.sqrt(Math.max(0.1, 1 - (d / R) * (d / R)));
        return <ellipse key={i} cx={Math.cos(a) * d} cy={Math.sin(a) * d} rx={s * sq} ry={s} fill={i % 3 ? '#FFF3C8' : mix(fill, '#B5321E', 0.5)} opacity={0.05 + 0.1 * b}
          transform={`rotate(${(a * 180) / Math.PI} ${Math.cos(a) * d} ${Math.sin(a) * d})`} />;
      })}
    </g>
  );
};
registerElement('x004_sun', (el, p, t) => {
  const r = K(el.r, p, 200), age = K(el.age, p, 0), bulge = K(el.bulge, p, 0);
  // the tidal bulge points at the planet: a fixed angle `ba`, or the angle of a tilted orbit (a0, baSpeed, baFlat)
  const oa = (((el.a0 ?? 0) + t * (el.baSpeed ?? 0)) * Math.PI) / 180;
  const ba = el.baSpeed !== undefined ? (Math.atan2(Math.sin(oa) * (el.baFlat ?? 1), Math.cos(oa)) * 180) / Math.PI : el.ba ?? 180;
  const flick = (el.flicker ? K(el.flicker, p, 0) : 0) * (0.5 + 0.5 * Math.sin(t * 7.3) * Math.sin(t * 3.1));
  const fill = sunFill(age), R = r * (1 + 0.01 * Math.sin(t * 1.3)), rays = c01(1.55 - age * 0.62); // rays fade as it swells into a giant
  return S(
    <g opacity={1 - 0.22 * flick}>
      {rays > 0 && <g transform={`rotate(${t * 4})`} opacity={rays * 0.8}>
        {Array.from({ length: 16 }, (_, i) => {
          const L = 1.3 + (i % 2 ? 0.05 : 0.13) + 0.04 * Math.sin(t * 2 + i * 1.7);
          return <path key={i} d={`M${-R * 0.04},${-R * 1.13} Q0,${-R * (L + 0.05)} ${R * 0.04},${-R * 1.13}Z`} fill={mix(fill, C.paper, 0.3)} transform={`rotate(${i * 22.5})`} />;
        })}
      </g>}
      <SunDisc R={R} age={age} t={t} bulge={bulge} ba={ba} />
    </g>,
  );
});

// ---------------------------------------------------------------- Earth with states
// dry 0..1 (oceans to tan), glow 0..1 (molten orange), ice 0..1 (frozen white), dark 0..1 (frozen in the dark)
const LAND = [
  'M-30,-22 Q-24,-34 -10,-32 Q2,-34 8,-24 Q4,-18 6,-10 Q-2,-8 -4,2 Q-10,8 -16,2 Q-22,-4 -30,-8 Q-36,-14 -30,-22Z',
  'M8,6 Q18,-2 28,4 Q38,10 34,20 Q30,28 22,36 Q16,34 14,24 Q4,20 8,6Z',
  'M-10,-45 Q4,-49 16,-42 Q8,-36 -2,-38 Q-10,-40 -10,-45Z',
  'M-42,14 Q-34,8 -26,16 Q-24,26 -32,32 Q-42,28 -42,14Z',
  'M36,-26 Q46,-32 52,-24 Q50,-16 42,-16 Q34,-18 36,-26Z',
];
const Globe: React.FC<{ r: number; dry: number; glow: number; ice: number; t: number; id: string }> = ({ r, dry, glow, ice, t, id }) => {
  const shift = (t * 0.03) % 1;
  const g1 = Math.min(1, glow * 1.8); // blue turns to baked rock first, then glows (never a muddy mix)
  const sea = mix(mix(mix(mix(C.cobalt, '#C08A58', dry), '#A8502C', g1), '#E8622A', glow), '#CFE0F0', ice);
  const ground = mix(mix(mix(mix(C.aqua, '#8E5E36', dry), '#7A3A22', g1), '#FFB04A', glow), '#F6F8FB', ice);
  const rim = mix(mix(C.aqua, '#E8B07A', dry), '#FFB04A', glow);
  return (
    <g>
      <defs>
        <clipPath id={id}><circle r={r} /></clipPath>
        <radialGradient id={id + 's'} cx="0.62" cy="0.36" r="0.75"><stop offset={0.45} stopColor={C.deep} stopOpacity={0} /><stop offset={1} stopColor={C.deep} stopOpacity={0.42 * (1 - glow * 0.6)} /></radialGradient>
      </defs>
      <circle r={r * 1.09} fill={rim} opacity={0.16 * (1 - dry * 0.6)} />
      {glow > 0 && <circle r={r * 1.26} fill="#FF8A3A" opacity={0.3 * glow} />}
      <circle r={r} fill={sea} />
      <g clipPath={`url(#${id})`}>
        {[-1, 0, 1].map((k) => (
          <g key={k} transform={`translate(${(k + shift) * r * 2.6}, 0) scale(${r / 48})`}>
            {LAND.map((d, i) => <path key={i} d={d} fill={ground} />)}
            {dry > 0.3 && Array.from({ length: 9 }, (_, i) => <circle key={'c' + i} cx={-56 + i * 14} cy={-34 + 66 * rnd(i, 11)} r={2 + 4 * rnd(i, 12)} fill="#7A4E2C" opacity={0.4 * c01((dry - 0.3) / 0.5)} />)}
            {[[-16, -6, 16], [22, -20, 12], [2, 30, 14], [44, 6, 11]].map(([x, y, w], i) => <g key={'w' + i} fill={C.paper} opacity={0.6 * c01(1 - dry * 1.4) * (1 - glow)}><ellipse cx={x} cy={y} rx={w} ry={3} /><ellipse cx={x + 5} cy={y - 2.4} rx={w * 0.5} ry={3} /></g>)}
          </g>
        ))}
        {glow > 0 && Array.from({ length: 7 }, (_, i) => {
          const a = i * 0.92 + 0.3, L = r * (0.5 + 0.45 * rnd(i, 9));
          return <path key={i} d={`M${Math.cos(a) * r * 0.12},${Math.sin(a) * r * 0.12} L${Math.cos(a + 0.22) * L * 0.6},${Math.sin(a + 0.22) * L * 0.6} L${Math.cos(a - 0.1) * L},${Math.sin(a - 0.1) * L}`} fill="none" stroke="#FFE08A" strokeWidth={r * 0.03} strokeLinecap="round" opacity={glow} />;
        })}
        <circle r={r} fill={`url(#${id}s)`} />
      </g>
    </g>
  );
};
registerElement('x004_earth', (el, p, t, lt) => {
  const r = K(el.r, p, 150), dark = K(el.dark, p, 0);
  return S(
    <g>
      <Globe r={r} dry={K(el.dry, p, 0)} glow={K(el.glow, p, 0)} ice={K(el.ice, p, 0)} t={t} id={'gl' + (el.ident ?? 'e')} />
      <circle r={r} fill={C.deep} opacity={dark * 0.75} /><circle r={r} fill="none" stroke={C.paper} strokeWidth={Math.max(2, r * 0.03)} opacity={dark * 0.5} />
    </g>,
  );
});

// ---------------------------------------------------------------- other worlds
const PLANET: Record<string, [string, string]> = {
  mercury: ['#A9A4B4', '#7E7A8C'], venus: ['#F2D28A', '#D9AE5E'], mars: ['#E0663C', '#B44A2A'],
  jupiter: ['#E8B07A', '#B87A4A'], titan: ['#F0A23A', '#C77A22'], moon: ['#C9CCDA', '#A9ADBF'],
  icy: ['#DDE6F2', '#AFC0D8'], wd: ['#F6F2E9', '#DDE6F2'], neptune: ['#5B8DEF', '#3D6BD0'], saturn: ['#E8CF8A', '#C9A55A'],
};
const World: React.FC<{ k: string; r: number; t: number; ring?: boolean }> = ({ k, r, t, ring }) => {
  const [a, b] = PLANET[k] ?? PLANET.mercury, id = 'wo' + k + Math.round(r), hot = k === 'wd', gas = k === 'jupiter' || k === 'saturn', pits = k === 'mercury' || k === 'moon' || k === 'mars';
  return (
    <g>
      <defs><clipPath id={id}><circle r={r} /></clipPath><radialGradient id={id + 's'} cx="0.62" cy="0.36" r="0.75"><stop offset={0.45} stopColor={C.deep} stopOpacity={0} /><stop offset={1} stopColor={C.deep} stopOpacity={0.45} /></radialGradient></defs>
      {hot && [3.4, 2.5, 1.7].map((q, i) => <circle key={i} r={r * (q + 0.12 * Math.sin(t * 3 + i))} fill={C.paper} opacity={0.08 + 0.05 * i} />)}
      {(k === 'titan' || k === 'venus') && <circle r={r * 1.14} fill={a} opacity={0.3} />}
      {ring && <OrbitRing rx={r * 1.95} ry={r * 0.5} half="back" stroke={b} width={r * 0.2} opacity={0.7} />}
      <circle r={r} fill={a} />
      <g clipPath={`url(#${id})`}>
        {gas && [-0.62, -0.3, 0.02, 0.36, 0.66].map((y, i) => <ellipse key={i} cx={0} cy={r * y} rx={r * 1.1} ry={r * (i % 2 ? 0.07 : 0.12)} fill={i % 2 ? C.paper : b} opacity={i % 2 ? 0.35 : 0.75} />)}
        {k === 'jupiter' && <ellipse cx={r * (0.3 + 0.1 * Math.sin(t * 0.2))} cy={r * 0.38} rx={r * 0.2} ry={r * 0.12} fill="#C8552E" />}
        {(k === 'venus' || k === 'titan' || k === 'neptune' || k === 'icy') && [-0.5, -0.05, 0.42].map((y, i) => <path key={i} d={`M${-r},${r * y} Q${-r * 0.4},${r * (y - 0.16)} 0,${r * y} T${r},${r * y}`} fill="none" stroke={b} strokeWidth={r * 0.13} opacity={0.6} transform={`translate(${r * 0.1 * Math.sin(t * 0.3 + i)},0)`} />)}
        {pits && Array.from({ length: 9 }, (_, i) => { const an = i * 2.4 + 0.6, d = r * 0.82 * Math.sqrt((i + 0.4) / 9), s = r * (0.09 + 0.11 * rnd(i, 13)); return <g key={i}><circle cx={Math.cos(an) * d} cy={Math.sin(an) * d} r={s} fill={b} /><circle cx={Math.cos(an) * d - s * 0.18} cy={Math.sin(an) * d + s * 0.18} r={s * 0.72} fill={C.deep} opacity={0.14} /></g>; })}
        {!hot && <circle r={r} fill={`url(#${id}s)`} />}
      </g>
      {ring && <OrbitRing rx={r * 1.95} ry={r * 0.5} half="front" stroke={b} width={r * 0.2} opacity={0.95} />}
    </g>
  );
};
registerElement('x004_planet', (el, p, t, lt) => S(<g opacity={K(el.o, p, 1)} transform={el.ring ? 'rotate(-14)' : undefined}><World k={el.k ?? 'mercury'} r={K(el.r, p, 40)} t={t} ring={el.ring} /></g>));

// ---------------------------------------------------------------- elevator doors (full frame overlay)
// open 0 = doors shut, 1 = doors fully open; the frame and panel fade away once the doors are open.
// floor: keyframed text on the panel; ding: keyframed 0..1 light.
// the view behind the small lift doors: open space (same size as the doors)
registerElement('x004_cab', (el, p, t) => S(
  <g>
    <rect x={-960} y={-540} width={1920} height={1080} fill="#0B0E2A" />
    {Array.from({ length: 70 }, (_, i) => <circle key={i} cx={-900 + 1800 * rnd(i, 81)} cy={-420 + 940 * rnd(i, 82)} r={2 + 4 * rnd(i, 83)} fill={C.paper} opacity={0.45 + 0.4 * Math.sin(t * 1.5 + i * 2)} />)}
  </g>,
));
registerElement('x004_doors', (el, p, t, lt) => {
  const o = c01(K(el.open, p, 0));
  const e = o * o * (3 - 2 * o);
  const frame = el.keep ? 1 : 1 - ez((o - 0.82) / 0.18);
  const ding = c01(K(el.ding, p, 0) + (1 - o) * 0.25 * (0.5 + 0.5 * Math.sin(t * 3)));
  const hum = (1 - o) * 2 * Math.sin(t * 2.2);
  const floor = step<string>(el.floor, p, '');
  const W2 = 960, H2 = 540, gold = '#E9B84A', dark = '#2A1E5C', body = '#4A35A0', lite = '#6A50CC';
  // Two brass-trimmed lift doors. Together they show a rising sun; it splits in two when they open.
  const door = (side: number) => {
    const id = side < 0 ? 'x004dl' : 'x004dr';
    return (
      <g key={side} transform={`translate(${side * e * (W2 + 20)},0)`}>
        <clipPath id={id}><rect x={side < 0 ? -W2 : 0} y={-H2} width={W2} height={H2 * 2} /></clipPath>
        <g clipPath={`url(#${id})`}>
          <rect x={-W2} y={-H2} width={W2 * 2} height={H2 * 2} fill={body} />
          {Array.from({ length: 21 }, (_, i) => { const a = Math.PI + (i / 20) * Math.PI, w = 0.036; const L = 1500; return <path key={i} d={`M0,300 L${Math.cos(a - w) * L},${300 + Math.sin(a - w) * L} L${Math.cos(a + w) * L},${300 + Math.sin(a + w) * L}Z`} fill={i % 2 ? gold : lite} opacity={i % 2 ? 0.3 + 0.12 * ding : 0.5} />; })}
          <circle cy={300} r={250} fill={dark} /><circle cy={300} r={226} fill={gold} /><circle cy={300} r={196} fill={mix(C.lemon, C.paper, 0.35 * ding)} />
          <rect x={-W2} y={300} width={W2 * 2} height={H2} fill={dark} />
          {[322, 366, 410, 454].map((y, i) => <rect key={i} x={-W2} y={y} width={W2 * 2} height={10} fill={gold} opacity={0.55 - i * 0.1} />)}
          <rect x={side < 0 ? -W2 + 84 : 14} y={-H2 + 140} width={W2 - 98} height={H2 * 2 - 160} rx={14} fill="none" stroke={gold} strokeWidth={8} opacity={0.8} />
        </g>
        <rect x={side < 0 ? -12 : 0} y={-H2} width={12} height={H2 * 2} fill={dark} /><rect x={side < 0 ? -4 : 0} y={-H2} width={4} height={H2 * 2} fill={C.lemon} opacity={0.35 + 0.65 * ding} />
      </g>
    );
  };
  return S(
    <g opacity={K(el.opacity2, p, 1)}>
      <defs><clipPath id="x004dclip"><rect x={-W2} y={-H2} width={W2 * 2} height={H2 * 2} /></clipPath></defs>
      {e < 1 && <g clipPath="url(#x004dclip)"><g transform={`translate(0,${hum})`}>{[-1, 1].map(door)}</g></g>}
      <g opacity={frame}>
        {[-1, 1].map((s) => <g key={s}><rect x={s < 0 ? -W2 : W2 - 70} y={-H2} width={70} height={H2 * 2} fill={dark} /><rect x={s < 0 ? -W2 + 62 : W2 - 70} y={-H2} width={8} height={H2 * 2} fill={gold} />
          {Array.from({ length: 7 }, (_, i) => <circle key={i} cx={s * (W2 - 33)} cy={-300 + i * 125} r={9} fill={gold} opacity={0.8} />)}</g>)}
        <rect x={-W2} y={-H2} width={W2 * 2} height={122} fill={dark} /><rect x={-W2} y={-H2 + 114} width={W2 * 2} height={8} fill={gold} />
        <rect x={-310} y={-H2 + 12} width={620} height={92} rx={46} fill={C.ink} stroke={gold} strokeWidth={6} />
        <circle cx={-250} cy={-H2 + 58} r={34} fill={C.lemon} opacity={0.25 * ding} /><circle cx={-250} cy={-H2 + 58} r={22} fill={C.lemon} opacity={0.3 + 0.7 * ding} />
        <path d={`M-261,${-H2 + 66} L-250,${-H2 + 47} L-239,${-H2 + 66}Z`} fill={C.ink} />
        <text x={24} y={-H2 + 74} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={46} fill={mix(C.lemon, C.paper, 1 - ding)}>{floor}</text>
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
  const w = el.w ?? 600, h = el.h ?? 420, rate = K(el.rate, p, 1), co2 = c01(K(el.co2, p, 1)); // co2: how much is left in the air
  // distance fallen so far (the rate may change: keep the drops where they are instead of jumping)
  const n = 22;
  return S(
    <g>
      {Array.from({ length: n }, (_, i) => {
        const x = -w / 2 + (i + 0.5) * (w / n) + Math.sin(i * 3.1) * 10, ph = (t * 0.75 + ((i * 9 + (i % 3) * 5) % n) / n) % 1, y = -h / 2 + ph * h;
        const on = i % 2 === 0 ? 1 : c01(rate - 1); // more drops when it rains harder
        return <g key={i} opacity={on * ez(ph / 0.1) * (1 - ez((ph - 0.9) / 0.1))}>
          <path d={`M${x},${y - 30} Q${x + 13},${y} ${x},${y + 9} Q${x - 13},${y} ${x},${y - 30}Z`} fill="#BFE6FF" />
          {i % 4 === 0 && <circle cx={x} cy={y - 2} r={7} fill={C.lemon} opacity={co2 > 0.05 ? 1 : 0.2} />}
        </g>;
      })}
      <g transform={`translate(${8 * Math.sin(t * 0.6)},${-h / 2 - 40})`}>
        {[[-0.34, 6, 0.2], [0.34, 8, 0.19], [-0.12, -26, 0.25], [0.14, -18, 0.23], [0, 14, 0.3]].map(([x, y, q], i) => <ellipse key={i} cx={x * w} cy={y} rx={w * q} ry={w * q * 0.5} fill={i === 4 ? '#C9D6EA' : C.paper} />)}
      </g>
      {Array.from({ length: 18 }, (_, i) => ( // CO2 in the air around the cloud
        <circle key={'c' + i} cx={-w * 0.76 + ((i + 0.5) / 18) * w * 1.52 + 10 * Math.sin(t * 0.8 + i * 2)} cy={-h / 2 - 112 + 190 * ((i * 0.618 + 0.2) % 1) + 8 * Math.sin(t + i)} r={9} fill={C.lemon} opacity={0.9 * ez(co2 * 18 - i)} />
      ))}
    </g>,
  );
});

// ---------------------------------------------------------------- steam rising from an ocean
registerElement('x004_steam', (el, p, t, lt) => {
  const w = el.w ?? 900, k = c01(K(el.k, p, 1)), H = el.h ?? 420;
  return S(
    <g>
      <defs><radialGradient id="x004puff"><stop offset={0} stopColor={C.paper} stopOpacity={0.9} /><stop offset={0.5} stopColor={C.paper} stopOpacity={0.45} /><stop offset={1} stopColor={C.paper} stopOpacity={0} /></radialGradient></defs>
      {Array.from({ length: 60 }, (_, i) => { // soft puffs that rise, grow and thin out
        const ph = (t * (0.1 + 0.05 * rnd(i, 7)) + rnd(i, 6)) % 1, x = -w / 2 + ((i * 0.618) % 1) * w + 34 * Math.sin(ph * 5 + i);
        return <circle key={i} cx={x} cy={-ph * H} r={34 + 95 * ph} fill="url(#x004puff)" opacity={k * 0.5 * Math.sin(Math.min(1, ph * 1.15) * Math.PI)} />;
      })}
    </g>,
  );
});

// ---------------------------------------------------------------- a water molecule that splits at k
registerElement('x004_h2o', (el, p, t, lt) => {
  const k = ez(K(el.k, p, 0)), esc = ez(K(el.esc, p, 0)), s = (el.s ?? 100) / 100; // k: it breaks; esc: the light hydrogen flies off into space
  const at = (x: number, y: number, r: number, c: string, l: string, o = 1) => <g transform={`translate(${x},${y})`} opacity={o}><circle r={r} fill={c} /><circle cx={r * 0.3} cy={-r * 0.32} r={r * 0.3} fill={C.paper} opacity={0.45} /><text y={r * 0.34} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={r} fill={C.ink}>{l}</text></g>;
  const hx = 56 + 90 * k + 60 * esc, hy = 34 - 20 * k - 420 * esc;
  return S(
    <g transform={`scale(${s}) rotate(${4 * Math.sin(t * 1.2) * (1 - k)})`}>
      {[-1, 1].map((q) => <line key={q} x1={q * hx} y1={hy} x2={0} y2={0} stroke={C.paper} strokeWidth={10} opacity={c01(1 - k * 2.5)} />)}
      {[-1, 1].map((q) => <React.Fragment key={q}>{at(q * hx, hy, 28, '#BFE6FF', 'H', 1 - ez((esc - 0.55) / 0.45))}</React.Fragment>)}
      {at(0, -4 + 30 * k, 42, '#FF6A5A', 'O')}
      {k > 0.03 && k < 0.97 && Array.from({ length: 8 }, (_, i) => <line key={i} x1={0} y1={0} x2={40} y2={0} stroke={C.lemon} strokeWidth={7} strokeLinecap="round" opacity={1 - k} transform={`rotate(${i * 45 + 20}) translate(${50 + 90 * k},0)`} />)}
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
      {Math.abs(sq) > 0.5 && <text y={r * 0.2} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={r * 0.56} fill={C.ink} transform={`scale(1,${Math.abs(sq)})`}>{face ? 'Hit' : 'Miss'}</text>}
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
  const w = el.w ?? 1560, m = K(el.m, p, 0), sag = 7 + 3 * Math.sin(t * 3), shift = m * (el.travel ?? 160) + 3 * Math.sin(t * 5.2);
  const d = `M${-w / 2 + shift},4 Q${shift},${sag} ${w / 2 + shift},4`;
  return S(
    <g>
      {/* the line on the ground, a post on each side of it */}
      <line x1={0} y1={44} x2={0} y2={120} stroke={C.paper} strokeWidth={7} strokeDasharray="14 10" opacity={0.8} />
      <path d={d} fill="none" stroke="#7A5A30" strokeWidth={18} strokeLinecap="round" /><path d={d} fill="none" stroke="#D6B078" strokeWidth={13} strokeLinecap="round" />
      <path d={d} fill="none" stroke="#9A7440" strokeWidth={13} strokeDasharray="5 15" />
      <g transform={`translate(${shift},${sag * 0.5 + 4})`}>
        <rect x={-9} y={-13} width={18} height={26} rx={6} fill="#C22E3E" />
        <path d={`M-6,10 L-14,${56 + 3 * Math.sin(t * 4)} L-2,46 L10,${58 + 3 * Math.sin(t * 4 + 1)} L7,10Z`} fill={C.red} />
      </g>
    </g>,
  );
});

// ---------------------------------------------------------------- planetary nebula: soft rings drifting outward
registerElement('x004_nebula', (el, p, t) => {
  const k = c01(K(el.k, p, 1)), R = (el.r ?? 380) * (0.12 + 0.88 * ez(k)), id = 'neb' + (el.dust ? 'd' : 'n'), P = el.dust ? ['#FFC27A', '#E8824A', '#A84A34'] : [C.aqua, C.grape, C.flamingo];
  const edge = (a: number, m: number) => 1 + m * (0.055 * Math.sin(a * 3 + 1 + t * 0.06) + 0.035 * Math.sin(a * 5 - t * 0.09 + m) + 0.02 * Math.sin(a * 11 + m * 3));
  const ring = (q: number, m: number) => 'M' + Array.from({ length: 121 }, (_, i) => { const a = (i / 120) * TAU, r = R * q * edge(a, m); return `${(Math.cos(a) * r).toFixed(1)},${(Math.sin(a) * r * 0.86).toFixed(1)}`; }).join('L') + 'Z';
  return S(
    <g opacity={K(el.o, p, 1) * Math.min(1, k * 5)} transform={`rotate(${-14 + t * 0.6})`}>
      <defs><radialGradient id={id} gradientUnits="userSpaceOnUse" cx={0} cy={0} r={R} gradientTransform="scale(1,0.88)">
        <stop offset={0} stopColor={P[0]} stopOpacity={0.05} /><stop offset={0.36} stopColor={P[0]} stopOpacity={0.2} /><stop offset={0.56} stopColor={P[0]} stopOpacity={0.55} />
        <stop offset={0.72} stopColor={P[1]} stopOpacity={0.5} /><stop offset={0.86} stopColor={P[2]} stopOpacity={0.28} /><stop offset={1} stopColor={P[2]} stopOpacity={0} />
      </radialGradient></defs>
      <ellipse rx={R} ry={R * 0.88} fill={`url(#${id})`} />
      {[[0.5, 0, 0.16], [0.56, 0, 0.18], [0.63, 0, 0.16], [0.7, 1, 0.18], [0.77, 1, 0.14], [0.84, 2, 0.14], [0.9, 2, 0.09]].map(([q, c, o], i) => ( // shells of gas, one inside the other
        <path key={i} d={ring(q, 0.7 + 0.35 * i)} fill="none" stroke={P[c]} strokeWidth={R * (0.05 + 0.012 * i)} strokeLinejoin="round" opacity={o + 0.04 * Math.sin(t * 0.7 + i)} />
      ))}
      <path d={ring(0.53, 0.8)} fill="none" stroke={C.paper} strokeWidth={R * 0.008} opacity={0.5} />
      {Array.from({ length: 110 }, (_, i) => { // fine threads of gas pointing away from the centre
        const a = (i / 110) * TAU + 0.05 * Math.sin(i * 7), q0 = 0.52 + 0.14 * rnd(i, 41), q1 = q0 + 0.06 + 0.24 * rnd(i, 42);
        return <line key={i} x1={Math.cos(a) * R * q0} y1={Math.sin(a) * R * q0 * 0.86} x2={Math.cos(a) * R * q1} y2={Math.sin(a) * R * q1 * 0.86} stroke={i % 3 ? P[i % 3] : C.paper} strokeWidth={1.5 + 2.5 * rnd(i, 43)} strokeLinecap="round" opacity={0.2 + 0.14 * Math.sin(t * 0.8 + i)} />;
      })}
    </g>,
  );
});
// a planet spiralling into its star; k 0..1 along the way (drawn trail stays behind it), centre 0,0 = the star
registerElement('x004_fall', (el, p, t) => {
  const k = c01(K(el.k, p, 0)), R = el.r ?? 260, n = el.turns ?? 2.5, q = (u: number): [number, number] => { const a = u * n * TAU - 0.6, d = R * (1 - 0.86 * u); return [Math.cos(a) * d, Math.sin(a) * d * 0.55]; };
  const line = (a: number, b: number) => Array.from({ length: 161 }, (_, i) => q(a + ((b - a) * i) / 160)).map(([x, y], i) => `${i ? 'L' : 'M'}${x.toFixed(1)},${y.toFixed(1)}`).join('');
  const [x, y] = q(k);
  return S(
    <g>
      <path d={line(0, 1)} fill="none" stroke={C.paper} strokeWidth={3} strokeDasharray="4 12" strokeLinecap="round" opacity={0.35} />
      {k > 0.002 && <path d={line(Math.max(0, k - 0.16), k)} fill="none" stroke={C.tangerine} strokeWidth={8} strokeLinecap="round" opacity={0.6} />}
      <g transform={`translate(${x},${y})`} opacity={1 - ez((k - 0.93) / 0.07)}><World k="jupiter" r={26 - 8 * k} t={t} /></g>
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
  const R = K(el.R, p, 300), r = el.r ?? 26, flat = el.flat ?? 1, half = el.half as 'back' | 'front' | undefined;
  const a = (el.ang !== undefined ? K(el.ang, p, 0) : (el.a0 ?? 0) + t * (el.speed ?? 8)) * (Math.PI / 180);
  const o = K(el.o, p, 1), dry = K(el.dry, p, 0), dark = K(el.dark, p, 0), kind = el.k ?? 'earth';
  const q = r * (1 + (flat < 0.9 ? 0.14 * Math.sin(a) : 0)); // a touch bigger when nearer
  return S(
    <g opacity={o}>
      {el.ring !== false && <OrbitRing rx={R} ry={R * flat} half={half} stroke={C.paper} dash="8 14" opacity={half === 'back' ? 0.25 : 0.42} />}
      {onHalf(a, half) && <g transform={`translate(${Math.cos(a) * R},${Math.sin(a) * R * flat})`}>
        {kind === 'earth' ? <Globe r={q} dry={dry} glow={0} ice={0} t={t} id={'orb' + (half ?? '')} /> : <World k={kind} r={q} t={t} />}
        {dark > 0 && <><circle r={q} fill={C.deep} opacity={0.6 * dark} /><circle r={q} fill="none" stroke={C.paper} strokeWidth={2.5} opacity={0.7 * dark} /></>}
      </g>}
    </g>,
  );
});

// ---------------------------------------------------------------- Webb-style telescope mirror (flat gold hexagons)
registerElement('x004_webb', (el, p, t) => {
  const s = (el.s ?? 120) / 100;
  const cells: [number, number][] = []; // 18 gold mirror hexagons around an empty centre
  for (let q = -2; q <= 2; q++) for (let r = -2; r <= 2; r++) if (Math.abs(q + r) <= 2 && (q || r)) cells.push([q * 31, (r + q / 2) * 35.8]);
  const gleam = ((t * 0.22) % 1) * 300 - 150;
  return S(
    <g transform={`scale(${s}) rotate(${-8 + Math.sin(t * 0.8) * 3})`}>
      {[0, 1, 2, 3].map((i) => <path key={i} d={`M-136,${112 + i * 9} L0,${84 + i * 7} L136,${112 + i * 9} L0,${146 + i * 7}Z`} fill={['#E9D3EC', '#C9A9D8', '#A583C4', '#7F60A8'][3 - i]} stroke="#6A4C94" strokeWidth={1.5} />)}
      <path d="M-14,84 L-8,112 L8,112 L14,84Z" fill="#7E7A8C" />
      {cells.map(([x, y], i) => {
        const pts = Array.from({ length: 6 }, (_, k) => { const a = (k * 60 * Math.PI) / 180; return `${x + Math.cos(a) * 20},${y + Math.sin(a) * 20}`; }).join(' ');
        const g = Math.max(0, 1 - Math.abs(x + y * 0.5 - gleam) / 45);
        return <polygon key={i} points={pts} fill={mix(mix('#F2C14E', '#D79A30', rnd(i, 2) * 0.7), '#FFF6D8', g * 0.8)} stroke="#6E4A14" strokeWidth={2} />;
      })}
      <circle r={13} fill="#3A3350" />
      {[-90, 40, 140].map((d) => <line key={d} x1={Math.cos((d * Math.PI) / 180) * 88} y1={Math.sin((d * Math.PI) / 180) * 88} x2={0} y2={-6} stroke="#B9BDD0" strokeWidth={4} />)}
      <circle cy={-6} r={10} fill="#E8EAF4" stroke="#8C90A6" strokeWidth={3} />
    </g>,
  );
});

// ---------------------------------------------------------------- explosion burst cartoon (for the "Sun explodes" myth), deflates with k
registerElement('x004_boom', (el, p, t, lt) => {
  const k = c01(K(el.k, p, 0)), R = (el.r ?? 200) * (0.35 + 0.65 * Math.min(1, lt / 0.7) * (2 - Math.min(1, lt / 0.7))) * (1 - 0.85 * ez(k)); // bursts open, deflates with k
  const blob = (q: number, n: number, sd: number) => 'M' + Array.from({ length: 73 }, (_, i) => { const a = (i / 72) * TAU, w = 1 + 0.12 * Math.sin(a * n + sd + t * 0.5) + 0.08 * Math.sin(a * (n + 5) - sd - t * 0.7); return `${(Math.cos(a) * R * q * w).toFixed(1)},${(Math.sin(a) * R * q * w).toFixed(1)}`; }).join('L') + 'Z';
  return S(
    <g opacity={1 - ez((k - 0.85) / 0.15)}>
      {Array.from({ length: 30 }, (_, i) => { const a = i * 2.39996, u = (t * 0.35 + rnd(i, 14)) % 1; return <line key={i} x1={R * (0.8 + 0.5 * u)} x2={R * (0.9 + 0.5 * u)} y1={0} y2={0} stroke={i % 2 ? C.lemon : C.paper} strokeWidth={5} strokeLinecap="round" opacity={Math.sin(u * Math.PI)} transform={`rotate(${(a * 180) / Math.PI})`} />; })}
      <path d={blob(1.05, 9, 0)} fill="#C2362A" opacity={0.55} /><path d={blob(0.88, 8, 2)} fill={C.tangerine} /><path d={blob(0.62, 7, 4)} fill={C.lemon} /><path d={blob(0.34, 6, 1)} fill={C.paper} />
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
  const glow = K(el.glow, p, 0);
  const cut = c01(K(el.cut, p, 1));
  return S(
    <g>
      <SunDisc R={R} age={age} t={t} />
      <g opacity={cut}>
      <circle r={cr * 1.18} fill="#FFF6D8" opacity={0.18 + 0.12 * Math.sin(t * 2.2)} />
      <circle r={cr} fill={mix('#E8621E', '#FFF0C0', glow)} />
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
  const r = el.r ?? 60, k = c01(K(el.k, p, 0));
  if (k <= 0) return null;
  return S(
    <g opacity={1 - ez((k - 0.55) / 0.45)}>
      <circle r={r * (0.6 + 1.8 * ez(k))} fill="#FFE08A" opacity={0.35 * (1 - k)} />
      {Array.from({ length: 26 }, (_, i) => { // glowing chunks of the planet, streaming away and melting
        const a = i * 2.39996, d = r * (0.2 + 2.9 * ez(k) * (0.35 + 0.65 * rnd(i, 8))), s = r * (0.1 + 0.24 * rnd(i, 9)) * (1 - 0.5 * k), dx = -r * 1.6 * k * k;
        const pts = Array.from({ length: 6 }, (_, j) => { const b = (j / 6) * TAU, q = s * (0.75 + 0.45 * rnd(i * 7 + j, 12)); return `${Math.cos(b) * q},${Math.sin(b) * q}`; }).join(' ');
        return <g key={i} transform={`translate(${Math.cos(a) * d + dx},${Math.sin(a) * d * 0.8}) rotate(${k * 200 * (rnd(i, 10) - 0.5) + i * 40})`}><circle r={s * 1.6} fill={C.tangerine} opacity={0.3} /><polygon points={pts} fill={['#FFB04A', '#FFE08A', '#9A5A34', '#E8622A'][i % 4]} /></g>;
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
      <line x1={0} y1={0} x2={dx} y2={dy} stroke={C.red} strokeWidth={10} strokeLinecap="round" opacity={0.25} />
      <line x1={0} y1={0} x2={dx} y2={dy} stroke="#FF8A8A" strokeWidth={4} strokeLinecap="round" />
      <circle cx={dx * u} cy={dy * u} r={12} fill={C.red} />
      <circle cx={dx * u} cy={dy * u} r={24} fill={C.red} opacity={0.25} />
    </g>,
  );
});


// ---------------------------------------------------------------- stellar wind: soft rings puffing outward from r0 to r1
registerElement('x004_wind', (el, p, t, lt) => {
  const r0 = el.r0 ?? 180, r1 = el.r1 ?? 520, k = c01(K(el.k, p, 1)), flat = el.flat ?? 1, n = el.n ?? 130;
  return S(
    <g opacity={k}>
      {Array.from({ length: n }, (_, i) => { // streaks of gas blown off the star; half: only the far or the near side
        const a = i * 2.39996; if (!onHalf(a, el.half)) return null;
        const ph = (t * (0.13 + 0.06 * rnd(i, 45)) + rnd(i, 46)) % 1, r = r0 + (r1 - r0) * ph, L = 10 + 26 * rnd(i, 47), X = Math.cos(a), Y = Math.sin(a) * flat;
        return <line key={i} x1={X * r} y1={Y * r} x2={X * (r + L)} y2={Y * (r + L)} stroke={el.color ? col(el.color) : i % 3 ? '#FF9A6A' : C.lemon} strokeWidth={3 + 4 * rnd(i, 48)} strokeLinecap="round" opacity={0.75 * Math.sin(ph * Math.PI)} />;
      })}
    </g>,
  );
});


// ---------------------------------------------------------------- a shared prop (el.as) drawn as if it had been on screen for a while,
// so it can carry over from one scene to the next without fading in again (the engine's own entrance still applies)
registerElement('x004_g', (el, p, t, lt, sec) => drawProp2({ ...el, t: el.as }, p, t, lt + 60, sec));

// ---------------------------------------------------------------- the sea, with a gently moving wavy top

// ---------------------------------------------------------------- a day on Earth (full frame): sky, hills, far sea, land. x=960, y=540.
// heat 0..1: blue sky and green land -> hazy orange sky and dry land; lvl 0..1: the sea sinks and leaves a cracked bed;
registerElement('x004_day', (el, p, t) => {
  const h = c01(K(el.heat, p, 0)), lvl = c01(K(el.lvl, p, 0));
  const m3 = (a: string, b: string, c: string) => (h < 0.5 ? mix(a, b, h * 2) : mix(b, c, h * 2 - 1));
  const top = m3('#1B4A94', '#4A4478', '#4A2A3C'), mid = m3('#2F72BE', '#8C5C74', '#8E4636'), low = m3('#5598D6', '#D08A62', '#D07A3E');
  const land = m3('#2F9468', '#8F8A48', '#8A5A34'), land2 = m3('#257A5A', '#75743E', '#6E4428'), hill = m3('#3A8FA0', '#8C7868', '#8E5238');
  const id = 'day' + Math.round(h * 200), sea = 365 - 96 + lvl * 84; // sea surface, from the frame centre
  const ridge = (y: number, a: number, n: number, k: number) => `M-1100,640 L-1100,${y} ` + Array.from({ length: 56 }, (_, i) => { const x = -1100 + i * 40; return `L${x},${(y - a * (0.5 + 0.5 * Math.sin(x * n + k)) - a * 0.4 * Math.sin(x * n * 2.3 + k * 2)).toFixed(1)}`; }).join(' ') + ' L1100,640Z';
  return S(
    <g>
      <defs>
        <linearGradient id={id} x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor={top} /><stop offset={0.5} stopColor={mid} /><stop offset={0.86} stopColor={low} /></linearGradient>
      </defs>
      <g>
        <rect x={-1100} y={-640} width={2200} height={1280} fill={`url(#${id})`} />
        {Array.from({ length: 6 }, (_, i) => { // slow clouds, thinning out as the air heats up
          const w = 150 + 90 * rnd(i, 31), x = ((i * 370 + t * (7 + 5 * rnd(i, 32))) % 2400) - 1200, y = -300 + 330 * rnd(i, 33);
          return <g key={i} transform={`translate(${x},${y})`} opacity={0.2 * (1 - h * 0.7)} fill={C.paper}>
            <ellipse rx={w} ry={w * 0.16} /><ellipse cx={-w * 0.3} cy={-w * 0.12} rx={w * 0.35} ry={w * 0.2} /><ellipse cx={w * 0.2} cy={-w * 0.16} rx={w * 0.42} ry={w * 0.26} />
          </g>;
        })}
        <path d={ridge(300, 70, 0.006, 1)} fill={hill} opacity={0.75} />
        {/* the sea on the horizon, and the cracked bed it leaves behind */}
        <rect x={-1100} y={268} width={2200} height={110} fill={m3('#B79A6A', '#A87E50', '#94643C')} />
        {Array.from({ length: 26 }, (_, i) => <path key={i} d={`M${-960 + i * 76},${282 + 40 * rnd(i, 34)} l${20 + 20 * rnd(i, 35)},${14 + 10 * rnd(i, 36)} l${-14},${18}`} fill="none" stroke="#5C3A1E" strokeWidth={3} opacity={0.45} />)}
        <path d={`M-1100,380 L-1100,${sea} ` + Array.from({ length: 74 }, (_, i) => `L${-1100 + i * 30},${(sea + 3.5 * Math.sin(i * 0.9 + t * 1.5)).toFixed(1)}`).join(' ') + ' L1100,380Z'} fill={m3('#2E63D8', '#4A6AA8', '#5A5C80')} />
        {Array.from({ length: 22 }, (_, i) => { const x = ((i * 97 + t * 12) % 1960) - 980; return <line key={i} x1={x} x2={x + 46} y1={sea + 16 + 62 * rnd(i, 37)} y2={sea + 16 + 62 * rnd(i, 37)} stroke={C.paper} strokeWidth={3} strokeLinecap="round" opacity={0.28} />; })}
        <path d={`M-1100,640 L-1100,362 ` + Array.from({ length: 56 }, (_, i) => { const x = -1100 + i * 40; return `L${x},${(364 + 7 * Math.sin(x * 0.007)).toFixed(1)}`; }).join(' ') + ' L1100,640Z'} fill={land} />
        <path d={ridge(486, 14, 0.008, 3)} fill={land2} opacity={0.7} />
        {Array.from({ length: 46 }, (_, i) => { // tufts of grass that dry out and lie down
          const x = -960 + i * 42 + 20 * rnd(i, 38), y = 384 + 140 * rnd(i, 39), s = 9 + 9 * rnd(i, 40), b = (Math.sin(t * 1.3 + x * 0.01) * 3 + h * 14) * (i % 2 ? 1 : -1);
          return <path key={i} d={`M${x - s * 0.5},${y} q${b * 0.3},${-s} ${b - 3},${-s * 1.5 * (1 - h * 0.4)} M${x},${y} q0,${-s} ${b * 0.6},${-s * 1.9 * (1 - h * 0.4)} M${x + s * 0.5},${y} q${b * 0.3},${-s} ${b + 5},${-s * 1.4 * (1 - h * 0.4)}`} fill="none" stroke={mix(land, h > 0.5 ? '#D9B36A' : '#7FE0A8', 0.45)} strokeWidth={3} strokeLinecap="round" />;
        })}
      </g>
    </g>,
  );
});

// ---------------------------------------------------------------- hot rocky ground (full width, top at y=905) that cracks and melts with k
registerElement('x004_lava', (el, p, t) => {
  const k = c01(K(el.k, p, 0)), top = (x: number) => 365 + 8 * Math.sin(x * 0.011) + 5 * Math.sin(x * 0.031 + 1);
  return S(
    <g>
      <path d={`M-1100,640 ` + Array.from({ length: 74 }, (_, i) => { const x = -1100 + i * 30; return `L${x},${top(x).toFixed(1)}`; }).join(' ') + ' L1100,640Z'} fill={mix('#5A3626', '#7A3420', k)} />
      <path d={Array.from({ length: 74 }, (_, i) => { const x = -1100 + i * 30; return `${i ? 'L' : 'M'}${x},${top(x).toFixed(1)}`; }).join(' ')} fill="none" stroke={mix('#8A5A3C', '#FF9A4A', k)} strokeWidth={6} />
      {Array.from({ length: 15 }, (_, i) => { // cracks that open and fill with glowing rock
        const x = -930 + i * 132 + 40 * rnd(i, 51), g = ez(k * 1.8 - rnd(i, 52) * 0.6), y = top(x) + 26, w = 3 + 9 * g;
        const z = (j: number, m: number) => (rnd(i * 5 + j, 53) - 0.5) * m;
        const d = `M${x},${y} l${z(0, 70)},${20 + z(1, 14)} l${z(2, 90)},${30 + z(3, 16)} l${z(4, 80)},${32 + z(0, 20)} l${z(1, 90)},${50}` + (i % 2 ? ` M${x + z(0, 70)},${y + 20 + z(1, 14)} l${50 * (z(2, 2) > 0 ? -1 : 1)},${22} l${24},${26}` : '');
        return <g key={i} fill="none" strokeLinecap="round" strokeLinejoin="round"><path d={d} stroke="#3A2016" strokeWidth={w + 6} /><path d={d} stroke={C.tangerine} strokeWidth={w} opacity={g} /><path d={d} stroke={C.lemon} strokeWidth={w * 0.4} opacity={g * (0.7 + 0.3 * Math.sin(t * 3 + i))} /></g>;
      })}
      {k > 0.3 && Array.from({ length: 16 }, (_, i) => { // sparks drifting up
        const ph = (t * (0.16 + 0.12 * rnd(i, 54)) + rnd(i, 55)) % 1;
        return <circle key={i} cx={-940 + i * 122 + 24 * Math.sin(ph * 9 + i)} cy={360 - ph * 330} r={3 + 3 * rnd(i, 56)} fill={i % 2 ? C.lemon : C.tangerine} opacity={c01((k - 0.3) * 2) * Math.sin(ph * Math.PI)} />;
      })}
    </g>,
  );
});

// ---------------------------------------------------------------- a boulder standing on the ground (0,0 = where it stands), s = width
registerElement('x004_rock', (el, p, t) => {
  const s = K(el.s, p, 200) / 200, f = c01(K(el.fill2, p, 0)); // fill2: CO2 locked inside, shown as small pale dots
  return S(
    <g transform={`scale(${s})`}>
      <path d="M-100,0 L-92,-52 L-58,-98 L-6,-122 L52,-104 L90,-58 L102,0Z" fill="#8C90A6" stroke="#8C90A6" strokeWidth={10} strokeLinejoin="round" />
      <path d="M-58,-98 L-6,-122 L52,-104 L20,-70 L-34,-64Z" fill="#B9BDD0" /><path d="M52,-104 L90,-58 L102,0 L44,0 L20,-70Z" fill="#A2A6BC" />
      <path d="M-100,0 L-92,-52 L-58,-98 L-34,-64 L-50,0Z" fill="#747890" />
      <path d="M-34,-64 L-18,-36 L-26,0 M20,-70 L30,-42 L18,-20" fill="none" stroke="#5E627A" strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" />
      <path d="M-96,-6 q18,-20 34,-6 q16,-14 28,2 q-30,16 -62,4Z" fill={C.aqua} opacity={0.65} />
      {Array.from({ length: 11 }, (_, i) => <circle key={i} cx={-62 + (i % 6) * 25 + (i > 5 ? 12 : 0)} cy={-22 - (i > 5 ? 32 : 0) - 6 * rnd(i, 57)} r={7} fill={C.paper} opacity={0.9 * ez(f * 11 - i)} />)}
    </g>,
  );
});

// ---------------------------------------------------------------- a campfire standing on the ground; dim 0..1: burns down
registerElement('x004_fire', (el, p, t) => {
  const s = (el.s ?? 300) / 300, d = c01(K(el.dim, p, 0)), q = 1 - 0.5 * d;
  const flame = (w: number, h: number, ph: number, lean = 0) => {
    const f = (k: number) => Math.sin(t * k + ph) * 9, H = h * q * (1 + 0.06 * Math.sin(t * 7 + ph));
    return `M${-w * q},-18 C${-w * 1.25 * q + f(5)},${-H * 0.45} ${-w * 0.25 + f(4)},${-H * 0.55} ${lean + f(6)},${-H} C${w * 0.35 + f(4.4)},${-H * 0.62} ${w * 1.3 * q + f(5.3)},${-H * 0.42} ${w * q},-18Z`;
  };
  return S(
    <g transform={`scale(${s})`}>
      <circle cy={-110} r={210 * q} fill={C.tangerine} opacity={0.12 * (1 + 0.15 * Math.sin(t * 6))} />
      <path d={flame(84, 285, 0, 8)} fill="#F0503C" /><path d={flame(52, 190, 2, -46)} fill={C.tangerine} transform="translate(-26,0)" />
      <path d={flame(58, 205, 1, 10)} fill={C.tangerine} transform="translate(12,0)" /><path d={flame(34, 125, 3, 4)} fill={C.lemon} />
      {Array.from({ length: 9 }, (_, i) => { const ph = (t * 0.5 + rnd(i, 61)) % 1; return <circle key={i} cx={(rnd(i, 62) - 0.5) * 110 + 16 * Math.sin(ph * 8 + i)} cy={-90 - ph * 270 * q} r={4} fill={C.lemon} opacity={(1 - d) * Math.sin(ph * Math.PI)} />; })}
      {[[-14, '#7A4A2C'], [14, '#8E5836']].map(([a, c], i) => <g key={i} transform={`rotate(${a}) translate(0,-14)`}><rect x={-120} y={-17} width={240} height={34} rx={17} fill={c as string} /><circle cx={i ? -106 : 106} r={13} fill="#D9A870" /></g>)}
    </g>,
  );
});

// ---------------------------------------------------------------- ALMA: dishes on a high desert, all turning to the same star (0,0 = ground)
registerElement('x004_alma', (el, p, t) => {
  const s = (el.s ?? 100) / 100, aim = K(el.aim, p, 0);
  const dish = (x: number, k: number, i: number) => (
    <g key={i} transform={`translate(${x},0) scale(${k})`}>
      <path d="M-34,0 L-20,-46 L20,-46 L34,0Z" fill="#A9ADBF" /><rect x={-26} y={-62} width={52} height={22} rx={6} fill="#7E7A8C" />
      <g transform={`translate(0,-70) rotate(${20 + aim * 22 + 1.5 * Math.sin(t * 0.7)})`}>
        <path d="M-62,-26 Q0,34 62,-26Z" fill={C.paper} /><path d="M-62,-26 Q0,-6 62,-26 Q0,-44 -62,-26Z" fill="#C9CCDA" />
        <path d="M-40,-26 L0,-70 L40,-26" fill="none" stroke="#A9ADBF" strokeWidth={4} /><circle cy={-72} r={7} fill={C.lemon} />
      </g>
    </g>
  );
  return S(<g transform={`scale(${s})`}>{[dish(-150, 0.72, 0), dish(148, 0.78, 1), dish(0, 1.05, 2)]}</g>);
});

// ---------------------------------------------------------------- the top of our own Earth, seen close (a big ball: el.r, centre 0,0): sea, land, trees, clouds
registerElement('x004_home', (el, p, t) => {
  const R = K(el.r, p, 1400), at = (d: number, q: number) => [Math.sin((d * Math.PI) / 180) * R * q, -Math.cos((d * Math.PI) / 180) * R * q];
  const patch = (d0: number, d1: number, dep: number, sd: number) => {
    const top = Array.from({ length: 13 }, (_, i) => at(d0 + ((d1 - d0) * i) / 12, 1)), bot = Array.from({ length: 13 }, (_, i) => at(d1 - ((d1 - d0) * i) / 12, 1 - dep * Math.sin((i / 12) * Math.PI) * (0.75 + 0.25 * Math.sin(i * 1.7 + sd))));
    return 'M' + [...top, ...bot].map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join('L') + 'Z';
  };
  return S(
    <g>
      <circle r={R * 1.025} fill={C.aqua} opacity={0.14} /><circle r={R * 1.01} fill={C.aqua} opacity={0.22} />
      <circle r={R} fill={C.cobalt} />
      {[[-31, -13, 0.12], [-9, 13, 0.15], [17, 33, 0.1]].map(([a, b, d], i) => <g key={i}><path d={patch(a, b, d, i)} fill="#2FA874" /><path d={patch(a + 1.5, b - 1.5, d * 0.45, i + 2)} fill="#45C08A" /></g>)}
      {Array.from({ length: 24 }, (_, i) => { // trees along the rim
        const d = -30 + i * 2.6 + rnd(i, 71); if ((d > -14 && d < -8) || (d > 12 && d < 18)) return null;
        const [x, y] = at(d, 1), h = 26 + 18 * rnd(i, 72);
        return <g key={i} transform={`translate(${x},${y}) rotate(${d + 1.5 * Math.sin(t * 1.2 + i)})`}><rect x={-3} y={-h * 0.5} width={6} height={h * 0.6} fill="#8A5A34" /><circle cy={-h * 0.8} r={h * 0.38} fill="#1F8A5E" /><circle cx={h * 0.1} cy={-h * 0.9} r={h * 0.2} fill="#45C08A" /></g>;
      })}
      {[[-20, 0.9], [4, 0.86], [24, 0.91]].map(([d, q], i) => { const [x, y] = at(d + Math.sin(t * 0.15 + i) * 1.5, q); return <ellipse key={i} cx={x} cy={y} rx={120} ry={16} fill={C.paper} opacity={0.35} transform={`rotate(${d} ${x} ${y})`} />; })}
    </g>,
  );
});

export const _unused = [React, label];
