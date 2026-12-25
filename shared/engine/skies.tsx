// Deep space for the astronomy videos: a full-frame sky with the Milky Way and a moon landscape the cast stands on.
// Import this file from a video's props.tsx. tools/scenekit/places.py finish_sky() puts it behind every scene.
import React from 'react';
import { registerElement } from './registry';
import { kf } from './kf';
import { C } from '../brand/palette';
import { S, c01, rnd, mix, ez } from './props';
import { irisReach } from './placekit';

const K = (v: any, p: number, d = 0) => (v === undefined ? d : kf(v, p, d));
const wave = (y0: number, y1: number, step: number, f: (x: number) => number) => { let d = `M-1100,${y1}`; for (let x = -1100; x <= 1100; x += step) d += ` L${x},${f(x).toFixed(1)}`; return `${d} L1100,${y1}Z`; };

// sky colours [top, middle, bottom] and the two clouds of glowing gas
const TINT: Record<string, string[]> = {
  blue: ['#0D1440', '#1B2A72', '#2C4596', '#5B7CF0', '#A06BE8'], violet: ['#150F40', '#2C1F6E', '#4A3292', '#A06BE8', '#F07AB8'],
  teal: ['#0B1A40', '#14386A', '#1E5C86', '#38B8C8', '#6C7CF0'], red: ['#1C0F38', '#451A58', '#7A2C5C', '#F0607A', '#F59A4A'], gold: ['#1A1440', '#3C2A66', '#6A4468', '#F5B84A', '#E07AA8'],
};
/** x000_sky: deep space with the Milky Way, glowing gas and twinkling stars. tint: a TINT name.
 *  gr 0..1 raises a pale moon landscape the cast stands on (top at y 900). */
/** ident 'place-sky' + iris: the sky opens like a circle out of `from` (screen coordinates), as the drawn places do. */
registerElement('x000_sky', (el, p, t, lt) => {
  const c = TINT[el.tint ?? 'blue'], id = 'sky' + (el.tint ?? 'blue'), gr = c01(K(el.gr, p, 0)), up = (1 - gr) * 330;
  const far = '#343C80', mid = '#414B96', near = '#525DAE', rim = '#98A3EA';
  const top = (x: number) => 362 + 7 * Math.sin(x * 0.0043 + 0.6) + 3 * Math.sin(x * 0.013 + 2);
  const hills = (x: number) => 318 - (46 * Math.pow(Math.abs(Math.sin(x * 0.0031 + 0.8)), 1.6) + 20 * Math.abs(Math.sin(x * 0.0083 + 2)));
  const all = (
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
            <g key={i}><ellipse cx={x} cy={y} rx={w} ry={w * 0.17} fill={mix(near, far, 0.35)} /><path d={`M${x - w},${y} A${w},${w * 0.17} 0 0 0 ${x + w},${y}`} fill="none" stroke={rim} strokeWidth={3.5} strokeLinecap="round" opacity={0.8} /></g>
          ))}
          {[[-960, 384, 40], [-340, 380, 26], [420, 379, 24], [968, 382, 44]].map(([x, y, w], i) => <g key={i} transform={`translate(${x},${y})`}><path d={`M${-w},6 L${-w * 0.8},${-w * 0.5} L${-w * 0.1},${-w * 0.85} L${w * 0.7},${-w * 0.5} L${w},6Z`} fill={mid} /><path d={`M${-w * 0.1},${-w * 0.85} L${w * 0.7},${-w * 0.5} L${w},6 L${w * 0.15},6Z`} fill={rim} opacity={0.75} /></g>)}
        </g>
      )}
    </g>
  );
  if (!el.iris || lt >= 0.95) return S(all);
  const [fx, fy] = el.from ?? [960, 520], r = irisReach(fx, fy) * ez(c01(lt / 0.95)) ** 1.25;
  return S(<g><defs><clipPath id="skyiris"><circle cx={fx - 960} cy={fy - 540} r={Math.max(0.1, r)} /></clipPath></defs><g clipPath="url(#skyiris)">{all}</g><circle cx={fx - 960} cy={fy - 540} r={r} fill="none" stroke={C.lemon} strokeWidth={14 * (1 - lt / 0.95)} /></g>);
});
