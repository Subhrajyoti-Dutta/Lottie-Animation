// Video 003: the neutron star, the Sun, big stars and Earth. They are the important things on screen, so they are always bright.
import React from 'react';
import { registerElement } from '../../shared/engine/registry';
import { kf } from '../../shared/engine/kf';
import { C } from '../../shared/brand/palette';
import { S, c01, ez, rnd, mix } from '../../shared/engine/props';

const K = (v: any, p: number, d = 0) => (v === undefined ? d : kf(v, p, d));
const TAU = Math.PI * 2;
const uid = () => React.useId().replace(/:/g, '');

/** A soft round glow from radius r0 out to r1. */
export const Glow: React.FC<{ r0: number; r1: number; c: string; o?: number }> = ({ r0, r1, c, o = 0.6 }) => {
  const id = 'gw' + uid();
  return <g><defs><radialGradient id={id} gradientUnits="userSpaceOnUse" cx={0} cy={0} r={r1}><stop offset={Math.min(0.95, (r0 / r1) * 0.7)} stopColor={c} stopOpacity={o} /><stop offset={1} stopColor={c} stopOpacity={0} /></radialGradient></defs><circle r={r1} fill={`url(#${id})`} /></g>;
};

type NSP = { r: number; t: number; cold?: number; beams?: number; blen?: number; spin?: number; field?: number; rim?: number; rot?: number };
/** The neutron star. cold 0: a young one, white hot and blue. cold 1: an old one, a violet ball with a bright edge and starlight bent around it. */
export const NSBody: React.FC<NSP> = ({ r, t, cold = 0, beams = 0, blen = 9, spin = 120, field = 0, rim = 1, rot }) => {
  const id = 'ns' + uid(), k = c01(cold), a = beams > 0 ? (t * spin) % 360 : t * 22, turn = rot ?? a;
  const halo = Math.min(r * 1.5, 420) + 26, glow = mix('#8FC2FF', '#A693FF', k), edge = mix('#FFFFFF', '#F1EDFF', k);
  const lw = Math.max(3, Math.min(9, r * 0.07));
  return (
    <g>
      <defs>
        <radialGradient id={id} cx="0.56" cy="0.42" r="0.62">
          <stop offset={0} stopColor={mix('#FFFFFF', '#D3CDFF', k)} /><stop offset={0.45} stopColor={mix('#DCEBFF', '#9488FA', k)} /><stop offset={1} stopColor={mix('#79AEFF', '#5D4FD0', k)} />
        </radialGradient>
        <linearGradient id={id + 'b'} x1={0} y1={0} x2={0} y2={-r * blen} gradientUnits="userSpaceOnUse">
          <stop offset={0} stopColor="#EAF3FF" stopOpacity={0.95} /><stop offset={0.45} stopColor="#A9CBFF" stopOpacity={0.45} /><stop offset={1} stopColor="#A9CBFF" stopOpacity={0} />
        </linearGradient>
        <clipPath id={id + 'c'}><circle r={r} /></clipPath>
      </defs>
      {field > 0 && (
        <g opacity={c01(field)} transform="rotate(-18)">
          {[1, 2, 3].map((i) => {
            const s = (0.6 + i * 0.75) * (0.4 + 0.6 * field), sw = Math.max(3.5, r * 0.09), dash = `${r * 0.6} ${r * 0.25}`, col = ['#9CC4FF', '#6FA0FF', '#5C86F5'][i - 1];
            return [1, -1].map((m) => <ellipse key={i + 'm' + m} cx={m * r * 1.8 * s} rx={r * 1.8 * s} ry={r * 1.1 * s} fill="none" stroke={col} strokeWidth={sw} opacity={0.95 - i * 0.13} strokeDasharray={dash} strokeDashoffset={-m * t * 40 * i} />);
          })}
        </g>
      )}
      {beams > 0 && (
        <g transform={`rotate(${a})`} opacity={c01(beams)}>
          {[0, 180].map((b) => <path key={b} d={`M0,0 L${-r * 1.2},${-r * blen} L${r * 1.2},${-r * blen}Z`} fill={`url(#${id}b)`} transform={`rotate(${b})`} />)}
        </g>
      )}
      <g opacity={rim}><Glow r0={r} r1={r + halo * (1 + 0.05 * Math.sin(t * 2.1))} c={glow} o={0.75 - 0.1 * k} /></g>
      {k > 0.05 && r >= 34 && [0, 1, 2].map((i) => { // starlight bent into thin arcs that slide around the old star
        const q = r + 14 + i * Math.max(9, r * 0.13), s0 = t * (0.35 - 0.08 * i) + i * 2.1, L = 1.1 - 0.2 * i, pt = (z: number) => `${(Math.cos(z) * q).toFixed(1)},${(Math.sin(z) * q).toFixed(1)}`;
        return [0, Math.PI].map((o) => <path key={i + '-' + o} d={`M${pt(s0 + o)} A${q},${q} 0 0 1 ${pt(s0 + o + L)}`} fill="none" stroke="#E9E4FF" strokeWidth={Math.max(2, 3.5 - i * 0.7)} strokeLinecap="round" opacity={k * rim * (0.75 - 0.2 * i)} />);
      })}
      <circle r={r} fill={`url(#${id})`} />
      <g clipPath={`url(#${id}c)`}>
        <g transform={`rotate(${turn % 360})`}>
          {Array.from({ length: 9 }, (_, i) => { // plates of the hard crust
            const q = (i / 9) * TAU, d = r * (0.42 + 0.2 * rnd(i, 7)), x = Math.cos(q) * d, y = Math.sin(q) * d, n = ((i + 1) / 9) * TAU, d2 = r * (0.42 + 0.2 * rnd((i + 1) % 9, 7));
            return <path key={i} d={`M${x},${y} L${Math.cos(n) * d2},${Math.sin(n) * d2} M${x},${y} L${Math.cos(q + 0.12) * r * 1.02},${Math.sin(q + 0.12) * r * 1.02}`} fill="none" stroke={mix('#5E93F2', '#E4DFFF', k)} strokeWidth={Math.max(1.5, Math.min(8, r * 0.025))} strokeLinecap="round" opacity={r < 18 ? 0 : 0.4} />;
          })}
          {[-1, 1].map((m) => <circle key={m} cy={m * r * 0.72} r={r * 0.17} fill={mix('#FFFFFF', '#EFEAFF', k)} opacity={0.7} />)}
        </g>
      </g>
      <circle r={r - lw * 0.4} fill="none" stroke={edge} strokeWidth={lw} opacity={0.95 * (0.35 + 0.65 * rim)} />
    </g>
  );
};
/** x003_ns: r, cold 0..1, beams 0..1, spin (deg/s), field 0..1 (magnetic loops), rim 0..1. */
registerElement('x003_ns', (el, p, t) => S(<NSBody r={Math.max(1, K(el.r, p, 40))} t={t} cold={K(el.cold, p, 0)} beams={K(el.beams, p, 0)} blen={el.blen ?? 9} spin={el.spin ?? 120} field={K(el.field, p, 0)} rim={K(el.rim, p, 1)} />));

// ---------------------------------------------------------------- stars like the Sun. age 0 today, 1 tired and orange, 2 swollen and red
const starFill = (a: number) => (a <= 1 ? mix(C.lemon, C.tangerine, a) : mix(C.tangerine, '#F0503C', a - 1));
export const StarBody: React.FC<{ R: number; t: number; age?: number; rays?: number }> = ({ R, t, age = 0, rays = 1 }) => {
  const id = 'st' + uid(), fill = starFill(age), n = R < 60 ? 14 : 46;
  const wavy = (q: number, amp: number, sp: number, m: number) => `M${Array.from({ length: 121 }, (_, i) => { const a = (i / 120) * TAU, w = 1 + amp * (Math.sin(a * m + t * sp) * 0.6 + Math.sin(a * (m + 4) - t * sp * 0.7 + 2) * 0.4); return `${(Math.cos(a) * R * q * w).toFixed(1)},${(Math.sin(a) * R * q * w).toFixed(1)}`; }).join('L')}Z`;
  return (
    <g>
      <defs><radialGradient id={id}><stop offset={0} stopColor={mix(fill, '#FFF7DC', 0.6)} /><stop offset={0.55} stopColor={mix(fill, '#FFE9A8', 0.25)} /><stop offset={0.88} stopColor={fill} /><stop offset={1} stopColor={mix(fill, C.tangerine, 0.5)} /></radialGradient></defs>
      <Glow r0={R} r1={R * 1.6} c={fill} o={0.55} />
      {rays > 0 && <g transform={`rotate(${t * 4})`} opacity={rays * 0.85}>
        {Array.from({ length: 14 }, (_, i) => <path key={i} d={`M${-R * 0.045},${-R * 1.12} Q0,${-R * (1.36 + (i % 2 ? 0 : 0.09) + 0.04 * Math.sin(t * 2 + i * 1.7))} ${R * 0.045},${-R * 1.12}Z`} fill={mix(fill, C.paper, 0.3)} transform={`rotate(${(i * 360) / 14})`} />)}
      </g>}
      <path d={wavy(1.06, 0.012, 1.6, 9)} fill={fill} opacity={0.35} /><path d={wavy(1, 0.006, 1.3, 8)} fill={`url(#${id})`} />
      {Array.from({ length: n }, (_, i) => { const a = i * 2.39996 + t * 0.012, d = R * 0.92 * Math.sqrt((i + 0.5) / n), s = (R * 0.75 / Math.sqrt(n)) * (0.55 + 0.5 * rnd(i, 22)); return <circle key={i} cx={Math.cos(a) * d} cy={Math.sin(a) * d} r={s} fill={i % 3 ? '#FFF3C8' : mix(fill, '#B5321E', 0.5)} opacity={0.06 + 0.1 * (0.5 + 0.5 * Math.sin(t * (0.5 + 0.5 * rnd(i, 21)) + i * 1.9))} />; })}
    </g>
  );
};
registerElement('x003_sun', (el, p, t) => S(<StarBody R={Math.max(1, K(el.r, p, 100))} t={t} />));
/** x003_big: a star much heavier than the Sun. k 0 calm, 0.5 swollen and red, 1 its middle has fallen in (gone). */
registerElement('x003_big', (el, p, t) => {
  const k = c01(K(el.k, p, 0)), sw = ez(k / 0.55), fall = ez((k - 0.6) / 0.4), R = (el.r ?? 150) * (1 + 0.35 * sw) * (1 - 0.93 * fall);
  return S(<g opacity={1 - ez((k - 0.92) / 0.08)}><StarBody R={R} t={t} age={0.35 + 1.3 * sw} rays={1 - sw * 0.6} /></g>);
});

// ---------------------------------------------------------------- Earth
const LAND = [
  'M-30,-22 Q-24,-34 -10,-32 Q2,-34 8,-24 Q4,-18 6,-10 Q-2,-8 -4,2 Q-10,8 -16,2 Q-22,-4 -30,-8 Q-36,-14 -30,-22Z', 'M8,6 Q18,-2 28,4 Q38,10 34,20 Q30,28 22,36 Q16,34 14,24 Q4,20 8,6Z',
  'M-10,-45 Q4,-49 16,-42 Q8,-36 -2,-38 Q-10,-40 -10,-45Z', 'M-42,14 Q-34,8 -26,16 Q-24,26 -32,32 Q-42,28 -42,14Z', 'M36,-26 Q46,-32 52,-24 Q50,-16 42,-16 Q34,-18 36,-26Z',
];
/** Earth. glow 0..1: the ground tears open and glows. */
export const EarthBody: React.FC<{ r: number; t: number; glow?: number }> = ({ r, t, glow = 0 }) => {
  const id = 'ea' + uid(), shift = (t * 0.03) % 1;
  return (
    <g>
      <defs><clipPath id={id}><circle r={r} /></clipPath><radialGradient id={id + 's'} cx="0.62" cy="0.36" r="0.78"><stop offset={0.5} stopColor={C.deep} stopOpacity={0} /><stop offset={1} stopColor={C.deep} stopOpacity={0.34} /></radialGradient></defs>
      <Glow r0={r} r1={r * 1.32} c={mix('#6FD8FF', '#FF9A4A', glow)} o={0.55} />
      <circle r={r} fill={C.cobalt} />
      <g clipPath={`url(#${id})`}>
        {[-1, 0, 1].map((k) => (
          <g key={k} transform={`translate(${(k + shift) * r * 2.6},0) scale(${r / 48})`}>
            {LAND.map((d, i) => <path key={i} d={d} fill={C.aqua} />)}
            {[[-16, -6, 16], [22, -20, 12], [2, 30, 14], [44, 6, 11]].map(([x, y, w], i) => <g key={'w' + i} fill={C.paper} opacity={0.65}><ellipse cx={x} cy={y} rx={w} ry={3} /><ellipse cx={x + 5} cy={y - 2.4} rx={w * 0.5} ry={3} /></g>)}
          </g>
        ))}
        {glow > 0 && Array.from({ length: 9 }, (_, i) => { const a = i * 0.7 + 0.3, L = r * (0.6 + 0.4 * rnd(i, 9)); return <path key={i} d={`M${Math.cos(a) * r * 0.1},${Math.sin(a) * r * 0.1} L${Math.cos(a + 0.22) * L * 0.6},${Math.sin(a + 0.22) * L * 0.6} L${Math.cos(a - 0.1) * L},${Math.sin(a - 0.1) * L}`} fill="none" stroke={i % 2 ? '#FFE08A' : '#FF8A3A'} strokeWidth={r * 0.05} strokeLinecap="round" opacity={glow} />; })}
        <circle r={r} fill={`url(#${id}s)`} />
      </g>
    </g>
  );
};
/** x003_earth: r, egg (1 = round, 1.4 = stretched sideways), glow. */
registerElement('x003_earth', (el, p, t) => { const e = K(el.egg, p, 1); return S(<g transform={`scale(${e},${1 / Math.sqrt(e)})`}><EarthBody r={Math.max(1, K(el.r, p, 120))} t={t} glow={c01(K(el.glow, p, 0))} /></g>); });
