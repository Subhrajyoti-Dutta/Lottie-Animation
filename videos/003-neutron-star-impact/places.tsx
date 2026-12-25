// Video 003: the places the scenes happen in. Each is full frame, drawn round the frame centre (x 960, y 540).
import React from 'react';
import { registerElement } from '../../shared/engine/registry';
import { kf } from '../../shared/engine/kf';
import { C } from '../../shared/brand/palette';
import { S, c01, ez, rnd, mix } from '../../shared/engine/props';

const K = (v: any, p: number, d = 0) => (v === undefined ? d : kf(v, p, d));
const wave = (y0: number, y1: number, step: number, f: (x: number) => number) => { let d = `M-1100,${y1}`; for (let x = -1100; x <= 1100; x += step) d += ` L${x},${f(x).toFixed(1)}`; return `${d} L1100,${y1}Z`; };

// sky colours [top, middle, bottom] and the two clouds of glowing gas
const TINT: Record<string, string[]> = {
  blue: ['#0D1440', '#1B2A72', '#2C4596', '#5B7CF0', '#A06BE8'], violet: ['#150F40', '#2C1F6E', '#4A3292', '#A06BE8', '#F07AB8'],
  teal: ['#0B1A40', '#14386A', '#1E5C86', '#38B8C8', '#6C7CF0'], red: ['#1C0F38', '#451A58', '#7A2C5C', '#F0607A', '#F59A4A'], gold: ['#1A1440', '#3C2A66', '#6A4468', '#F5B84A', '#E07AA8'],
};
/** x003_place: deep space with the Milky Way, glowing gas and twinkling stars. tint: a TINT name.
 *  gr 0..1 raises a pale moon landscape the cast stands on (top at y 900). hot 0..1 turns that ground into neutron star crust. */
registerElement('x003_place', (el, p, t) => {
  const c = TINT[el.tint ?? 'blue'], id = 'pl3' + (el.tint ?? 'blue'), gr = c01(K(el.gr, p, 0)), hot = c01(K(el.hot, p, 0)), up = (1 - gr) * 330;
  const far = mix('#343C80', '#3566B4', hot), mid = mix('#414B96', '#4A7ECC', hot), near = mix('#525DAE', '#5C92DE', hot), rim = mix('#98A3EA', '#E4F1FF', hot);
  const top = (x: number) => 362 + 7 * Math.sin(x * 0.0043 + 0.6) + 3 * Math.sin(x * 0.013 + 2);
  const hills = (x: number) => 318 - (1 - hot) * (46 * Math.pow(Math.abs(Math.sin(x * 0.0031 + 0.8)), 1.6) + 20 * Math.abs(Math.sin(x * 0.0083 + 2)));
  return S(
    <g>
      <defs>
        <linearGradient id={id} x1={0} y1={0} x2={0.25} y2={1}><stop offset={0} stopColor={c[0]} /><stop offset={0.6} stopColor={c[1]} /><stop offset={1} stopColor={c[2]} /></linearGradient>
        {[3, 4].map((i) => <radialGradient key={i} id={id + i}><stop offset={0} stopColor={c[i]} stopOpacity={0.3} /><stop offset={0.5} stopColor={c[i]} stopOpacity={0.12} /><stop offset={1} stopColor={c[i]} stopOpacity={0} /></radialGradient>)}
        <radialGradient id={id + 'm'}><stop offset={0} stopColor="#C9D2FF" stopOpacity={0.12} /><stop offset={1} stopColor="#C9D2FF" stopOpacity={0} /></radialGradient>
        <linearGradient id={id + 'g'} x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor={near} /><stop offset={1} stopColor={mix(near, far, 0.75)} /></linearGradient>
      </defs>
      <rect x={-1100} y={-640} width={2200} height={1280} fill={`url(#${id})`} />
      {[[-620, -210, 560, 330, 3], [640, 130, 640, 380, 4], [380, -420, 460, 260, 3], [-420, 380, 520, 260, 4]].map(([x, y, a, b, k], i) => <ellipse key={i} cx={x + 26 * Math.sin(t * 0.09 + i)} cy={y + 18 * Math.cos(t * 0.08 + i * 2)} rx={a} ry={b} fill={`url(#${id}${k})`} opacity={0.75 + 0.15 * Math.sin(t * 0.3 + i)} />)}
      <g transform={`rotate(${-27 + 0.4 * Math.sin(t * 0.04)})`}>
        {Array.from({ length: 9 }, (_, i) => <ellipse key={i} cx={-1080 + i * 270} cy={55 * Math.sin(i * 1.7)} rx={380 + 60 * Math.sin(i * 3.1)} ry={190 + 80 * Math.sin(i * 2.3)} fill={`url(#${id}m)`} />)}
        {Array.from({ length: 110 }, (_, i) => <circle key={i} cx={-1150 + 2300 * rnd(i, 41)} cy={(rnd(i, 42) + rnd(i, 43) - 1) * 230} r={1 + 1.3 * rnd(i, 44)} fill={C.paper} opacity={0.4} />)}
      </g>
      {Array.from({ length: 130 }, (_, i) => <circle key={i} cx={-1080 + 2160 * rnd(i, 45)} cy={-620 + 1240 * rnd(i, 46)} r={1.2 + 2.6 * rnd(i, 47) * rnd(i, 48)} fill={i % 7 ? C.paper : i % 2 ? '#FFE2A0' : '#A9C8FF'} opacity={0.45 + 0.5 * Math.abs(Math.sin(t * (0.4 + 0.6 * rnd(i, 49)) + i))} />)}
      {Array.from({ length: 7 }, (_, i) => { const x = -900 + 300 * i + 90 * rnd(i, 50), y = -470 + 720 * rnd(i, 51), s = (13 + 8 * rnd(i, 52)) * (0.7 + 0.3 * Math.sin(t * 1.3 + i * 2)); return <path key={i} d={`M${x},${y - s} Q${x},${y} ${x + s},${y} Q${x},${y} ${x},${y + s} Q${x},${y} ${x - s},${y} Q${x},${y} ${x},${y - s}Z`} fill={C.paper} opacity={0.8} />; })}
      {gr > 0 && (
        <g transform={`translate(0,${up})`}>
          <path d={wave(0, 980, 22, hills)} fill={far} />
          <path d={wave(0, 980, 44, (x) => 344 + 8 * Math.sin(x * 0.006 + 3))} fill={mid} />
          <path d={wave(0, 980, 44, top)} fill={`url(#${id}g)`} />
          <path d={wave(0, 980, 44, top).replace(/^M\S+ L/, 'M').replace(/ L1100,980Z$/, '')} fill="none" stroke={rim} strokeWidth={5} opacity={0.85} />
          {[[-870, 398, 46], [-560, 392, 30], [-130, 400, 52], [250, 391, 32], [560, 400, 44], [900, 394, 36], [-740, 505, 110], [-250, 512, 90], [330, 508, 120], [830, 514, 96]].map(([x, y, w], i) => ( // craters: a lit rim and a paler floor, never a dark blot
            <g key={i} opacity={1 - hot}><ellipse cx={x} cy={y} rx={w} ry={w * 0.17} fill={mix(near, far, 0.35)} /><path d={`M${x - w},${y} A${w},${w * 0.17} 0 0 0 ${x + w},${y}`} fill="none" stroke={rim} strokeWidth={3.5} strokeLinecap="round" opacity={0.8} /></g>
          ))}
          {[[-960, 384, 40], [-340, 380, 26], [420, 379, 24], [968, 382, 44]].map(([x, y, w], i) => <g key={i} opacity={1 - hot} transform={`translate(${x},${y})`}><path d={`M${-w},6 L${-w * 0.8},${-w * 0.5} L${-w * 0.1},${-w * 0.85} L${w * 0.7},${-w * 0.5} L${w},6Z`} fill={mid} /><path d={`M${-w * 0.1},${-w * 0.85} L${w * 0.7},${-w * 0.5} L${w},6 L${w * 0.15},6Z`} fill={rim} opacity={0.75} /></g>)}
          {hot > 0 && Array.from({ length: 22 }, (_, i) => { // the smooth, hard crust: glowing seams
            const x = -1040 + i * 98 + 30 * rnd(i, 53), y = 384 + 60 * rnd(i, 54), z = (j: number) => (rnd(i * 4 + j, 55) - 0.5) * 70;
            return <path key={'h' + i} d={`M${x},${y} l${z(0)},${30} l${z(1)},${34} l${z(2)},${50}`} fill="none" stroke="#FFFFFF" strokeWidth={4} strokeLinecap="round" strokeLinejoin="round" opacity={hot * (0.45 + 0.3 * Math.sin(t * 1.6 + i))} />;
          })}
        </g>
      )}
    </g>,
  );
});

/** x003_day: the sky over a coast or over land by day. mood 0 = a calm blue day, 1 = a red, ash-filled sky. */
registerElement('x003_day', (el, p, t) => {
  const m = c01(K(el.mood, p, 0)), id = 'dy3', sun = K(el.sun, p, 1);
  return S(
    <g>
      <defs>
        <linearGradient id={id} x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor={mix('#17469A', '#4A1F48', m)} /><stop offset={0.55} stopColor={mix('#2E77C8', '#A03A50', m)} /><stop offset={0.85} stopColor={mix('#5BA4DE', '#E0784A', m)} /></linearGradient>
        <radialGradient id={id + 's'}><stop offset={0.12} stopColor="#FFF6D8" stopOpacity={0.9} /><stop offset={0.35} stopColor="#FFF3D8" stopOpacity={0.3} /><stop offset={1} stopColor="#FFF3D8" stopOpacity={0} /></radialGradient>
      </defs>
      <rect x={-1100} y={-640} width={2200} height={1280} fill={`url(#${id})`} />
      {sun > 0 && <g transform="translate(470,-95)" opacity={sun * (1 - 0.35 * m)}><circle r={300 + 8 * Math.sin(t)} fill={`url(#${id}s)`} /><circle r={52} fill={mix('#FFF3C0', '#FFB070', m)} /></g>}
      {Array.from({ length: 8 }, (_, i) => {
        const w = 130 + 110 * rnd(i, 31), x = ((i * 300 + t * (9 + 6 * rnd(i, 32)) * (1 + m)) % 2500) - 1250, y = -90 + 150 * rnd(i, 33); // clouds float below the headings
        return <g key={i} transform={`translate(${x},${y})`} opacity={0.3 + 0.12 * m} fill={mix(C.paper, '#5A2A44', m)}><ellipse rx={w} ry={w * 0.16} /><ellipse cx={-w * 0.3} cy={-w * 0.12} rx={w * 0.35} ry={w * 0.2} /><ellipse cx={w * 0.2} cy={-w * 0.16} rx={w * 0.42} ry={w * 0.26} /></g>;
      })}
      {m < 0.5 && [0, 1, 2].map((i) => { const x = ((i * 90 + t * 34) % 2400) - 1200, y = -80 - i * 34 + 14 * Math.sin(t + i), f = 9 * Math.sin(t * 5 + i); return <path key={i} d={`M${x - 22},${y - f} Q${x - 8},${y - 10} ${x},${y} Q${x + 8},${y - 10} ${x + 22},${y - f}`} fill="none" stroke={C.paper} strokeWidth={4} strokeLinecap="round" opacity={1 - 2 * m} />; })}
      {m > 0 && Array.from({ length: 26 }, (_, i) => { const u = (t * (0.05 + 0.05 * rnd(i, 34)) + rnd(i, 35)) % 1; return <circle key={i} cx={-1000 + 2000 * rnd(i, 36) + 40 * Math.sin(u * 9 + i)} cy={-600 + 1050 * u} r={2.5 + 3 * rnd(i, 37)} fill={i % 3 ? '#D9B8B0' : C.tangerine} opacity={m * 0.7 * Math.sin(u * Math.PI)} />; })}
    </g>,
  );
});

/** x003_field: the field near Cambridge in 1967: rows of wooden posts strung with wire, which together were the radio telescope. */
registerElement('x003_field', (el, p, t) => {
  const post = (x: number, y: number, h: number, i: number) => <g key={i + '-' + x}><rect x={x - h * 0.035} y={y - h} width={h * 0.07} height={h} fill="#B98A5E" /><rect x={x - h * 0.2} y={y - h * 0.96} width={h * 0.4} height={h * 0.05} fill="#D9AE7E" /></g>;
  return S(
    <g>
      <defs><linearGradient id="fl3" x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor="#1E1C5C" /><stop offset={0.5} stopColor="#54409A" /><stop offset={0.8} stopColor="#C8749A" /><stop offset={0.88} stopColor="#F2A878" /></linearGradient></defs>
      <rect x={-1100} y={-640} width={2200} height={1280} fill="url(#fl3)" />
      {Array.from({ length: 80 }, (_, i) => <circle key={i} cx={-1080 + 2160 * rnd(i, 61)} cy={-620 + 560 * rnd(i, 62)} r={1.2 + 2 * rnd(i, 63)} fill={C.paper} opacity={0.3 + 0.55 * Math.abs(Math.sin(t * (0.5 + 0.5 * rnd(i, 64)) + i))} />)}
      <path d={wave(0, 640, 40, (x) => 268 - 22 * Math.sin(x * 0.004 + 1) - 8 * Math.abs(Math.sin(x * 0.03)))} fill="#4A3E86" />
      <path d={wave(0, 640, 40, (x) => 312 + 6 * Math.sin(x * 0.006))} fill="#3C7A6E" />
      {[[330, 92, 16], [352, 130, 12]].map(([y, h, n], r) => (
        <g key={r}>
          {Array.from({ length: n }, (_, i) => post(-1040 + (2080 / (n - 1)) * i, y, h, i))}
          {[0.95, 0.8].map((q) => <path key={q} d={Array.from({ length: n - 1 }, (_, i) => { const w = 2080 / (n - 1), x = -1040 + w * i; return `M${x},${y - h * q} q${w / 2},${h * 0.09 + 2 * Math.sin(t * 1.5 + i)} ${w},0`; }).join(' ')} fill="none" stroke="#F0DDC0" strokeWidth={2.5} opacity={0.8} />)}
        </g>
      ))}
      <path d={wave(0, 640, 40, (x) => 360 + 6 * Math.sin(x * 0.007 + 1))} fill="#4E9C7C" /><path d={wave(0, 640, 40, (x) => 470 + 9 * Math.sin(x * 0.005 + 2))} fill="#3F8A70" />
      {Array.from({ length: 50 }, (_, i) => { const x = -970 + i * 39 + 20 * rnd(i, 66), y = 392 + 140 * rnd(i, 67), s = 9 + 8 * rnd(i, 68), b = 4 * Math.sin(t * 1.2 + x * 0.01); return <path key={i} d={`M${x - 5},${y} q${b * 0.3},${-s} ${b - 3},${-s * 1.5} M${x},${y} q0,${-s} ${b * 0.6},${-s * 1.9} M${x + 5},${y} q${b * 0.3},${-s} ${b + 5},${-s * 1.4}`} fill="none" stroke="#8FD8AE" strokeWidth={3} strokeLinecap="round" opacity={0.6} />; })}
    </g>,
  );
});
export const _p003 = [React, ez];
