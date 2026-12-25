// More animated props (second file, same rules as props.tsx): each acts out one idea and
// takes keyframed values so the scene data can land the action on the narrator's words.
import React from 'react';
import { C, col } from '../brand/palette';
import type { El } from './Engine';
import { kf, step } from './kf';
import { S, c01, ez, rnd, mix, label, Globe } from './props';
import { OrbitRing, curvePath, onHalf } from './curve';

/** Keyframes read in straight lines (no easing): for clocks and countdowns that must run evenly. */
export const lin = (v: any, p: number, fb = 0): number => {
  if (v === undefined) return fb;
  if (typeof v === 'number') return v;
  if (p <= v[0][0]) return v[0][1];
  for (let i = 1; i < v.length; i++) {
    if (p <= v[i][0]) { const [a, x] = v[i - 1]; const [b, y] = v[i]; return x + ((y - x) * (p - a)) / Math.max(1e-6, b - a); }
  }
  return v[v.length - 1][1];
};
/** A keyframed list of words with the one before it and the seconds since the change. */
const stepPrev = (v: any, p: number, sceneSec: number) => {
  let cur = ''; let prev = ''; let at = -1;
  if (!Array.isArray(v)) return { cur: String(v ?? ''), prev: '', since: 99 };
  for (const [a, val] of v) if (p >= a) { prev = cur; cur = val; at = a; }
  return { cur, prev, since: at < 0 ? 99 : (p - at) * sceneSec };
};
const heartPath = 'M0,34 C-58,-6 -40,-52 -16,-44 C-6,-41 0,-32 0,-26 C0,-32 6,-41 16,-44 C40,-52 58,-6 0,34Z';

export function drawProp2(el: El, p: number, t: number, lt: number, sceneSec: number): React.ReactNode | undefined {
  const K = (v: any, fb = 0) => kf(v, p, fb);
  switch (el.t) {
    /** A flash: a ring and rays that burst outward and fade. k 0..1 (or plays once over `secs`). */
    case 'burst': {
      const k = el.k !== undefined ? c01(K(el.k)) : c01(lt / (el.secs ?? 0.9));
      if (k <= 0 || k >= 1) return null;
      const R = el.r ?? 300;
      const e = 1 - Math.pow(1 - k, 3);
      const c = col(el.color ?? 'paper');
      return S(
        <g opacity={1 - k * k}>
          <circle r={R * 0.45 * e} fill={c} opacity={0.4 * (1 - k)} />
          <circle r={R * e} fill="none" stroke={c} strokeWidth={3 + 16 * (1 - k)} />
          {Array.from({ length: 12 }, (_, i) => (
            <line key={i} x1={0} y1={-R * e * 0.62} x2={0} y2={-R * e * (1.12 + 0.1 * rnd(i, 3))} stroke={c} strokeWidth={6 * (1 - k) + 1} strokeLinecap="round" transform={`rotate(${i * 30 + 10})`} />
          ))}
        </g>,
      );
    }

    /** A stretchy band from (0,0) to (dx,dy): it thins as it gets longer, like a noodle. */
    case 'link': {
      const dx = K(el.dx, 200);
      const dy = K(el.dy, 0);
      const L = Math.max(1, Math.hypot(dx, dy));
      const L0 = el.L0 ?? 200;
      const w = Math.max(el.min ?? 7, (el.w ?? 44) * Math.min(1, Math.sqrt(L0 / L)));
      const wob = (el.wob ?? 0) * Math.sin(t * 5);
      const nx = -dy / L;
      const ny = dx / L;
      const c = col(el.color ?? 'paper');
      return S(
        <g strokeLinecap="round" fill="none">
          <path d={`M0,0 Q${dx / 2 + nx * wob},${dy / 2 + ny * wob} ${dx},${dy}`} stroke={c} strokeWidth={w} />
          <path d={`M0,0 Q${dx / 2 + nx * wob},${dy / 2 + ny * wob} ${dx},${dy}`} stroke={C.deep} strokeWidth={w * 0.3} opacity={0.12} transform={`translate(${-w * 0.2},${w * 0.2})`} />
          {el.knot && <circle cx={dx / 2 + nx * wob * 0.5} cy={dy / 2 + ny * wob * 0.5} r={w * 0.75} fill={C.paper} stroke="#D9D3C4" strokeWidth={4} />}
        </g>,
      );
    }

    /** Earth with its oceans pulled into a bulge that follows the Moon around. k = strength 0..1. */
    case 'tide': {
      const r = el.r ?? 150;
      const k = K(el.k, 1);
      const d = el.d ?? r * 2.6;
      const a = (el.a0 ?? -25) + lt * (el.speed ?? 12);
      const rad = (a * Math.PI) / 180;
      const mr = el.mr ?? r * 0.27;
      return (
        <>
          {S(
            <g>
              <ellipse rx={r * (1.03 + 0.2 * k)} ry={r * (1.03 - 0.03 * k)} fill={C.aqua} opacity={0.75} transform={`rotate(${a})`} />
              <ellipse rx={r * (1.03 + 0.2 * k)} ry={r * (1.03 - 0.03 * k)} fill="none" stroke={C.paper} strokeWidth={3} opacity={0.5} transform={`rotate(${a})`} />
            </g>,
          )}
          <Globe r={r} t={t} dark={0} />
          {S(
            <g>
              <ellipse rx={d} ry={d * (el.flat ?? 0.42)} fill="none" stroke={C.paper} strokeWidth={3} strokeDasharray="6 14" opacity={0.3 * ez(lt / 0.8)} />
              <g transform={`translate(${Math.cos(rad) * d},${Math.sin(rad) * d * (el.flat ?? 0.42)})`} opacity={ez(lt / 0.6)}>
                <circle r={mr} fill="#C9CCDA" />
                <circle cx={-mr * 0.3} cy={-mr * 0.2} r={mr * 0.2} fill="#A9ADBF" /><circle cx={mr * 0.25} cy={mr * 0.3} r={mr * 0.14} fill="#A9ADBF" />
              </g>
            </g>,
          )}
        </>
      );
    }

    /** A time readout in a rounded box. v = keyframed number; fmt: 'hm' (minutes -> "6 h 36 min"), 's1' ("12.8 s"), 'min', 'int'. */
    case 'digital': {
      const v = Math.max(0, lin(el.v, p, 0));
      const fmt = el.fmt ?? 'hm';
      const txt = fmt === 'hm' ? `${Math.floor(Math.round(v) / 60)} h ${String(Math.round(v) % 60).padStart(2, '0')} min`
        : fmt === 's1' ? `${v.toFixed(1)} s` : fmt === 'min' ? `${Math.round(v)} min` : `${Math.round(v).toLocaleString('en-GB')}${el.suffix ?? ''}`;
      const w = el.w ?? 380;
      const h = el.h ?? 110;
      const c = col(el.color ?? 'lemon');
      return S(
        <g>
          <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={22} fill={C.grid} stroke={c} strokeWidth={5} />
          <text x={0} y={(el.size ?? 60) * 0.34} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={el.size ?? 60} fill={c}>{txt}</text>
          {el.label && label(el.label, -h / 2 - 22, el.lsize ?? 36, C.paper)}
        </g>,
      );
    }

    /** A bar that fills from the left. f = keyframed fill 0..1 of width w; `label` sits above, `val` (keyframed words) after it. */
    case 'bar': {
      const w = el.w ?? 700;
      const h = el.h ?? 40;
      const f = c01(K(el.f, 0));
      const c = col(el.color ?? 'lemon');
      const val = step<string>(el.val, p, '');
      const more = el.more ? ez((f - 0.97) / 0.03) : 0;
      return S(
        <g opacity={ez(lt / 0.5)}>
          <rect x={0} y={-h / 2} width={w} height={h} rx={h / 2} fill={C.grid} stroke={C.paper} strokeWidth={3} strokeOpacity={0.4} />
          <rect x={0} y={-h / 2} width={Math.max(h, w * f)} height={h} rx={h / 2} fill={c} />
          {more > 0 && [0, 1, 2].map((i) => (
            <path key={i} d={`M${w + 22 + i * 30},${-h * 0.45} L${w + 42 + i * 30},0 L${w + 22 + i * 30},${h * 0.45}`} fill="none" stroke={c} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round"
              opacity={more * (0.35 + 0.65 * Math.abs(Math.sin(t * 3 - i * 0.7)))} />
          ))}
          {el.label && <text x={0} y={-h / 2 - 16} fontFamily="Fredoka" fontWeight={600} fontSize={el.lsize ?? 38} fill={C.paper}>{el.label}</text>}
          {val && <text x={w} y={-h / 2 - 16} textAnchor="end" fontFamily="Fredoka" fontWeight={600} fontSize={el.lsize ?? 38} fill={c}>{val}</text>}
        </g>,
      );
    }

    /** A signpost that grows out of the ground and shows a few words. */
    case 'sign': {
      const w = el.w ?? 380;
      const h = el.h ?? 120;
      const g = ez(lt / 0.6);
      const sway = Math.sin(t * 1.6) * 1.5;
      const lines = String(el.s ?? '').split('\n');
      return S(
        <g transform={`rotate(${sway}) scale(1,${g})`}>
          <rect x={-9} y={-(el.pole ?? 190)} width={18} height={el.pole ?? 190} rx={6} fill="#C9CCDA" />
          <g transform={`translate(0,${-(el.pole ?? 190) - h / 2 + 30})`}>
            <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={16} fill={col(el.color ?? 'red')} stroke={C.paper} strokeWidth={6} />
            {lines.map((s, i) => (
              <text key={i} x={0} y={(i - (lines.length - 1) / 2) * (el.size ?? 34) * 1.12 + (el.size ?? 34) * 0.35} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={el.size ?? 34} fill={C.paper}>{s}</text>
            ))}
          </g>
        </g>,
      );
    }

    /** A tear-off calendar: `pages` = keyframed words; each change flips the old page away. */
    case 'flip': {
      const s = (el.s ?? 240) / 240;
      const pg = stepPrev(el.pages, p, sceneSec);
      const f = c01(pg.since / 0.45);
      const page = (txt: string, sy = 1, o = 1) => (
        <g transform={`translate(0,-66) scale(1,${sy}) translate(0,66)`} opacity={o}>
          <rect x={-120} y={-66} width={240} height={190} rx={14} fill={C.paper} />
          <text x={0} y={52} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={txt.length > 9 ? 36 : txt.length > 6 ? 42 : 60} fill={C.ink}>{txt}</text>
        </g>
      );
      return S(
        <g transform={`scale(${s})`}>
          <rect x={-112} y={-52} width={240} height={190} rx={14} fill={C.deep} opacity={0.3} />
          {page(pg.cur)}
          {f < 1 && pg.prev && page(pg.prev, 1 - ez(f), 1 - f * 0.4)}
          <rect x={-120} y={-110} width={240} height={56} rx={14} fill={col(el.color ?? 'flamingo')} />
          {[-70, 70].map((x) => <rect key={x} x={x - 7} y={-126} width={14} height={34} rx={7} fill="#C9CCDA" />)}
          {el.head && <text x={0} y={-72} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={26} fill={C.paper}>{el.head}</text>}
        </g>,
      );
    }

    /** Letters that start as a word and scramble into a drifting cloud. k 0 = in order, 1 = scrambled; rise lifts them like smoke. */
    case 'letters': {
      const txt = String(el.s ?? 'STELLA');
      const k = c01(K(el.k, 0));
      const rise = K(el.rise, 0);
      const size = el.size ?? 56;
      const gap = el.gap ?? size * 0.78;
      const R = el.R ?? 170;
      const c = col(el.color ?? 'paper');
      return S(
        <g>
          {[...txt].map((ch, i) => {
            const ox = (i - (txt.length - 1) / 2) * gap;
            const a = rnd(i, 11) * Math.PI * 2 + t * 0.5 * (i % 2 ? 1 : -1);
            const d = (0.35 + 0.65 * rnd(i, 12)) * R;
            const x = ox + (Math.cos(a) * d - ox) * k;
            const y = (Math.sin(a) * d * 0.7 - rise * (0.6 + 0.8 * rnd(i, 13))) * k + Math.sin(t * 2 + i) * 3;
            const rot = (rnd(i, 14) - 0.5) * 300 * k + Math.sin(t * 1.3 + i) * 8 * k;
            return (
              <text key={i} x={0} y={size * 0.35} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={size * (1 - 0.25 * k)} fill={k > 0.5 && i % 3 === 0 ? col(el.alt ?? 'lemon') : c}
                transform={`translate(${x},${y}) rotate(${rot})`}>{ch}</text>
            );
          })}
        </g>,
      );
    }

    /** A stack of pancakes (squashed flat) for "pancake instead of spaghetti". */
    case 'pancake': {
      const s = (el.s ?? 200) / 200;
      return S(
        <g transform={`scale(${s})`}>
          <ellipse cy={46} rx={104} ry={22} fill={C.paper} />
          {[0, 1, 2].map((i) => (
            <g key={i} transform={`translate(0,${30 - i * 22 + Math.sin(t * 2 + i) * 1.2})`}>
              <ellipse rx={80 - i * 4} ry={17} fill="#E0672A" /><ellipse cy={-5} rx={80 - i * 4} ry={15} fill={C.lemon} />
            </g>
          ))}
          <rect x={-14} y={-34} width={28} height={16} rx={4} fill={C.paper} />
        </g>,
      );
    }

    /** Little satellites circling a centre on a flat ring. */
    case 'sats': {
      const r = el.r ?? 260;
      const n = el.n ?? 7;
      const flat = el.flat ?? 0.32;
      const g = ez(lt / 0.8);
      return S(
        <g opacity={g}>
          <OrbitRing rx={r} ry={r * flat} half={el.half} stroke={C.aqua} dash="5 13" opacity={el.half === 'back' ? 0.4 : 0.6} />
          {Array.from({ length: n }, (_, i) => {
            const a = (i / n) * Math.PI * 2 + t * (el.speed ?? 0.25);
            if (!onHalf(a, el.half)) return null; // the scene draws the far half behind the body, the near half in front
            const near = flat < 0.9 ? 1 + 0.16 * Math.sin(a) : 1; // a touch bigger when nearer
            return (
              <g key={i} transform={`translate(${Math.cos(a) * r},${Math.sin(a) * r * flat}) rotate(${-18}) scale(${near})`}>
                <rect x={-22} y={-5} width={14} height={10} fill={C.cobalt} /><rect x={8} y={-5} width={14} height={10} fill={C.cobalt} />
                <rect x={-8} y={-8} width={16} height={16} rx={3} fill={C.paper} />
              </g>
            );
          })}
        </g>,
      );
    }

    /**
     * Arrows from one point in every direction. bend 0 = they all point outward (every way is open),
     * bend 1 = every one of them curves round toward `to` (degrees): all paths lead the same way.
     */
    case 'compass': {
      const n = el.n ?? 8;
      const L = el.L ?? 170;
      const bend = c01(K(el.bend, 0));
      const to = ((el.to ?? 0) * Math.PI) / 180;
      const c = mix(C.aqua, C.red, bend);
      return S(
        <g>
          {Array.from({ length: n }, (_, i) => {
            const a = (i / n) * Math.PI * 2 - Math.PI / 2;
            const g = ez((lt - i * 0.07) / 0.5);
            if (g <= 0) return null;
            let dlt = to - a;
            while (dlt > Math.PI) dlt -= Math.PI * 2;
            while (dlt < -Math.PI) dlt += Math.PI * 2;
            const b = a + dlt * bend;
            const r0 = el.r0 ?? 46;
            const x0 = Math.cos(a) * r0; const y0 = Math.sin(a) * r0;
            const xm = x0 + Math.cos(a) * L * 0.5 * g; const ym = y0 + Math.sin(a) * L * 0.5 * g;
            const x1 = xm + Math.cos(b) * L * 0.5 * g; const y1 = ym + Math.sin(b) * L * 0.5 * g;
            const hd = (b * 180) / Math.PI;
            return (
              <g key={i} opacity={g}>
                <path d={`M${x0},${y0} Q${xm},${ym} ${x1},${y1}`} fill="none" stroke={c} strokeWidth={9} strokeLinecap="round" />
                <path d="M16,0 L-12,-14 L-12,14Z" fill={c} transform={`translate(${x1},${y1}) rotate(${hd})`} />
              </g>
            );
          })}
        </g>,
      );
    }

    /** Supercomputer cabinets with rows of blinking lights. */
    case 'rack': {
      const n = el.n ?? 3;
      const s = (el.s ?? 300) / 300;
      const busy = K(el.busy, 1);
      return S(
        <g transform={`scale(${s})`}>
          {Array.from({ length: n }, (_, i) => {
            const x = (i - (n - 1) / 2) * 104;
            const g = ez((lt - i * 0.12) / 0.5);
            return (
              <g key={i} transform={`translate(${x},${(1 - g) * 30})`} opacity={g}>
                <rect x={-46} y={-120} width={92} height={240} rx={10} fill={C.grid} stroke={C.paper} strokeWidth={4} />
                {Array.from({ length: 7 }, (_, r) => (
                  <g key={r}>
                    <rect x={-36} y={-106 + r * 31} width={72} height={22} rx={4} fill={C.ink} />
                    {[0, 1, 2, 3].map((j) => {
                      const on = Math.sin(t * (5 + rnd(i * 31 + r * 7 + j, 2) * 14) * busy + rnd(i * 31 + r * 7 + j, 3) * 9) > 0.1;
                      return <circle key={j} cx={-24 + j * 16} cy={-95 + r * 31} r={4} fill={j === 3 ? C.flamingo : j === 2 ? C.lemon : C.aqua} opacity={on ? 1 : 0.2} />;
                    })}
                  </g>
                ))}
              </g>
            );
          })}
        </g>,
      );
    }

    /** A heart that beats at a steady, normal rate, with its pulse line underneath. */
    case 'heartbeat': {
      const s = (el.s ?? 200) / 200;
      const ph = (lt * (el.bpm ?? 66)) / 60;
      const beat = Math.exp(-((ph % 1) * 7)) * 0.16 + Math.exp(-(((ph + 0.82) % 1) * 9)) * 0.08;
      const N = 60;
      let d = '';
      for (let i = 0; i <= N; i++) {
        const u = i / N;
        const q = ((u * 3 - ph) % 1 + 1) % 1;
        const y = q < 0.08 ? -q * 300 : q < 0.14 ? -24 + (q - 0.08) * 900 : q < 0.2 ? 30 - (q - 0.14) * 500 : 0;
        d += `${i ? 'L' : 'M'}${(-130 + u * 260).toFixed(1)},${(100 + y * 0.9).toFixed(1)}`;
      }
      return S(
        <g transform={`scale(${s})`}>
          <g transform={`scale(${1 + beat})`}>
            <path d={heartPath} fill={C.flamingo} transform="scale(1.6)" />
            <path d="M-34,-36 C-44,-30 -46,-16 -40,-8" fill="none" stroke={C.paper} strokeWidth={7} strokeLinecap="round" opacity={0.6} transform="scale(1.0)" />
          </g>
          <path d={d} fill="none" stroke={C.paper} strokeWidth={5} strokeLinejoin="round" strokeLinecap="round" opacity={0.85} />
        </g>,
      );
    }

    /** A giant star that swells, flashes and collapses. k 0 = calm star, 0.5 = swollen and red, 1 = gone (leave the black hole to another piece). */
    case 'bigstar': {
      const k = c01(K(el.k, 0));
      const r0 = el.r ?? 150;
      const swell = ez(k / 0.55);
      const fall = ez((k - 0.6) / 0.4);
      const r = r0 * (1 + 0.35 * swell) * (1 - 0.93 * fall);
      const fill = mix(mix(C.lemon, C.tangerine, swell), C.red, swell * 0.5);
      return S(
        <g opacity={1 - ez((k - 0.92) / 0.08)}>
          <circle r={r * (1.25 + 0.05 * Math.sin(t * 3))} fill={fill} opacity={0.2} />
          <g transform={`rotate(${t * 8})`}>
            {Array.from({ length: 14 }, (_, i) => (
              <path key={i} d={`M${-r * 0.09},${-r * 1.03} L0,${-r * (1.2 + 0.07 * Math.sin(t * 4 + i * 1.3) + 0.1 * swell)} L${r * 0.09},${-r * 1.03}Z`} fill={fill} transform={`rotate(${(i * 360) / 14})`} />
            ))}
          </g>
          <circle r={r} fill={fill} />
          <circle cx={-r * 0.28} cy={r * 0.22} r={r * 0.7} fill={C.red} opacity={0.16} />
          <circle cx={r * 0.3} cy={-r * 0.3} r={r * 0.2} fill={C.paper} opacity={0.25} />
        </g>,
      );
    }

    /** A spinning swirl of stars: a galaxy seen at a tilt. */
    case 'galaxy': {
      const r = K(el.r, 260);
      const spin = t * (el.speed ?? 10) + K(el.turn, 0);
      const g = ez(lt / 0.9);
      return S(
        <g transform={`rotate(${el.tilt ?? -14}) scale(1,${el.flat ?? 0.5})`} opacity={g * K(el.o, 1)}>
          <circle r={r * 0.98} fill={C.cobalt} opacity={0.1} />
          <circle r={r * 0.6} fill={C.grape} opacity={0.14} />
          <circle r={r * 0.3} fill={C.lemon} opacity={0.3} />
          <g transform={`rotate(${spin})`}>
            {Array.from({ length: 150 }, (_, i) => {
              const arm = i % 2;
              const u = Math.floor(i / 2) / 75;
              const a = arm * Math.PI + u * 5.6 + (rnd(i, 21) - 0.5) * 0.7;
              const d = r * (0.14 + u * 0.84) + (rnd(i, 22) - 0.5) * r * 0.12;
              return <circle key={i} cx={Math.cos(a) * d} cy={Math.sin(a) * d} r={3 + rnd(i, 23) * 6} fill={i % 7 === 0 ? C.aqua : i % 5 === 0 ? C.flamingo : i % 3 === 0 ? C.lemon : C.paper} opacity={0.5 + 0.5 * rnd(i, 24)} />;
            })}
          </g>
          <circle r={r * 0.13} fill={C.paper} />
        </g>,
      );
    }

    /** A row of words that light up one at a time ("slow -> red -> faint -> gone"): `on` = keyframed count shown. */
    case 'chips': {
      const items: string[] = el.items ?? [];
      const on = K(el.on, items.length);
      const gap = el.gap ?? 300;
      const size = el.size ?? 44;
      return S(
        <g>
          {items.map((s, i) => {
            const k = c01(on - i);
            if (k <= 0) return null;
            const x = el.vertical ? 0 : (i - (items.length - 1) / 2) * gap;
            const y = el.vertical ? i * gap : 0;
            const w = s.length * size * 0.56 + 54;
            const c = col((el.colors ?? [])[i] ?? el.color ?? 'paper');
            return (
              <g key={i} transform={`translate(${x},${y + (1 - ez(k)) * 18})`} opacity={ez(k)}>
                <rect x={-w / 2} y={-size * 0.82} width={w} height={size * 1.64} rx={size * 0.82} fill={C.grid} stroke={c} strokeWidth={4} />
                <text x={0} y={size * 0.34} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={size} fill={c}>{s}</text>
              </g>
            );
          })}
        </g>,
      );
    }

    /** A thought bubble (cloud) that holds another idea; the scene places things on top of it. */
    case 'bubble': {
      const w = el.w ?? 520;
      const h = el.h ?? 360;
      const g = ez(lt / 0.6);
      const tail = el.tail ?? -1; // -1: tail to the lower left, 1: lower right
      return S(
        <g opacity={g}>
          {[0, 1, 2].map((i) => <circle key={i} cx={tail * (w * 0.36 + i * 34)} cy={h * 0.5 + 26 + i * 34} r={(22 - i * 6) * ez((lt - 0.1 * (2 - i)) / 0.4)} fill={C.grid} stroke={C.paper} strokeWidth={4} />)}
          <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={Math.min(w, h) * 0.32} fill={C.grid} stroke={C.paper} strokeWidth={5} transform={`scale(${0.9 + 0.1 * g + 0.006 * Math.sin(t * 2)})`} />
        </g>,
      );
    }

    /** A jigsaw piece (left or right half) with a word on it; the two halves try to join. */
    case 'jig': {
      const s = (el.s ?? 260) / 100;
      const left = el.side !== 'right';
      const c = col(el.color ?? (left ? 'cobalt' : 'flamingo'));
      return S(
        <g transform={`scale(${s})`}>
          <path d={left ? 'M-72,-40 L10,-40 L10,-14 A12,12 0 1 1 10,10 L10,40 L-72,40Z' : 'M72,-44 L-6,-44 L-6,-20 A12,12 0 1 0 -6,6 L-6,36 L72,36Z'} fill={c} />
          <text x={left ? -31 : 33} y={6} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={el.size ?? 13} fill={C.paper}>{el.s2 ?? ''}</text>
        </g>,
      );
    }

    /** A warning triangle with "!" that wobbles a little. */
    case 'warn': {
      const s = (el.s ?? 100) / 100;
      return S(
        <g transform={`scale(${s}) rotate(${Math.sin(t * 4) * 4})`}>
          <path d="M0,-52 L54,42 L-54,42Z" fill={C.tangerine} stroke={C.paper} strokeWidth={8} strokeLinejoin="round" />
          <rect x={-6} y={-22} width={12} height={34} rx={6} fill={C.ink} /><circle cy={26} r={7} fill={C.ink} />
        </g>,
      );
    }

    /**
     * A light wave from (0,0) to (dx,dy) (both keyframable, so it can follow a moving source). As `wstretch`
     * goes 0..1 its ripples stretch out and it turns from yellow to deep red, while bright pulses travel
     * along it ever more slowly. It stays bright (a glow under the line); dim it with the element's opacity.
     */
    case 'lightwave': {
      const dx = K(el.dx, 500);
      const dy = K(el.dy, 0);
      const L = Math.hypot(dx, dy);
      // wstretch: the wave's own stretch (the element-wide `stretch` also squashes the whole drawing; kept for old scenes)
      const st = c01(K(el.wstretch ?? el.stretch, 0));
      const c = mix(C.lemon, C.red, st);
      const wl = (el.wl ?? 36) * (1 + 3.2 * st);
      const amp = (el.amp ?? 20) * (1 - 0.3 * st);
      const g = ez(lt / 0.8);
      const speed = 90 * (1 - 0.75 * st);
      const N = 200;
      const yAt = (u: number) => {
        const env = Math.sin(Math.PI * Math.min(1, u / L)) ** 0.5;
        return Math.sin(((u - t * speed) / wl) * Math.PI * 2) * amp * env;
      };
      const d = curvePath((q) => [q * L, yAt(q * L)], g, 0, N);
      // bright packets riding the wave, slowing as it stretches
      const packets = [0, 1, 2].map((k) => {
        const u = (((t * speed * 2.2) / L + k / 3) % 1) * L * g;
        return { u, y: yAt(u) };
      });
      return S(<g transform={`rotate(${(Math.atan2(dy, dx) * 180) / Math.PI})`}>
        <path d={d} fill="none" stroke={c} strokeWidth={22} strokeLinecap="round" strokeLinejoin="round" opacity={0.22} />
        <path d={d} fill="none" stroke={c} strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" />
        {packets.map((q, k) => <circle key={k} cx={q.u} cy={q.y} r={9} fill={mix(C.paper, c, 0.35)} opacity={0.9} />)}
      </g>);
    }

    /**
     * Water around a drain, as one coherent picture: a tilted whirlpool of streaks that spiral inwards,
     * speeding up as they near the dark centre, over faint rings. s = size (diameter).
     */
    case 'swirl': {
      const R = (el.s ?? 240) / 2;
      const tilt = el.tilt ?? 0.55;
      const c1 = col(el.color ?? 'aqua');
      const c2 = col(el.color2 ?? 'lemon');
      const arms = el.arms ?? 3;
      const per = el.n ?? 9;
      const g = ez(lt / 1.0);
      const streaks: React.ReactNode[] = [];
      for (let a = 0; a < arms; a++) {
        for (let k = 0; k < per; k++) {
          // each streak travels from the rim to the centre over 3 s, then starts again (staggered)
          const life = ((t / 3 + k / per + a * 0.137) % 1);
          const r = R * (1 - life) ** 0.8 + 6;
          const ang = (a / arms) * Math.PI * 2 + life * Math.PI * 3.2 + t * 0.6;
          const len = 0.55 + 0.4 * life; // longer arcs near the centre (faster)
          let d = '';
          for (let j = 0; j <= 10; j++) {
            const q = j / 10;
            const rr = r * (1 + 0.25 * (1 - q) * len);
            const aa = ang - len * (1 - q);
            d += `${j ? 'L' : 'M'}${(Math.cos(aa) * rr).toFixed(1)},${(Math.sin(aa) * rr * tilt).toFixed(1)}`;
          }
          const fade = Math.sin(Math.PI * life);
          streaks.push(<path key={a * 100 + k} d={d} fill="none" stroke={mix(c1, c2, life * 0.6)} strokeWidth={3 + 4 * life} strokeLinecap="round" opacity={fade * g} />);
        }
      }
      return S(<g>
        {[1, 0.72, 0.46].map((k, i) => <ellipse key={i} rx={R * k} ry={R * k * tilt} fill="none" stroke={c1} strokeWidth={2} opacity={0.18 * g} />)}
        <ellipse rx={R * 1.02} ry={R * 1.02 * tilt} fill={c1} opacity={0.06 * g} />
        {streaks}
        <ellipse rx={R * 0.14} ry={R * 0.14 * tilt} fill={C.deep} stroke={c1} strokeWidth={3} opacity={g} />
      </g>);
    }

    /**
     * The way in: a tilted spiral orbit drawn as a glowing comet trail. The traveller speeds up as the
     * orbit tightens (like a real infall), its trail fades behind it, it passes behind the black hole on
     * the far side, and a tick lights on the path each time an orbit is completed.
     * f = progress 0..1 (keyframed), turns, r = outer radius, tilt, hole = black hole radius (for hiding).
     */
    case 'orbitfall': {
      const turns = el.turns ?? 1.9;
      const R = el.r ?? 430;
      const tilt = el.tilt ?? 0.42;
      const hole = el.hole ?? 70;
      const f = c01(K(el.f, 0));
      // angle grows faster near the end (tight inner orbits are quicker)
      const ang = (q: number) => turns * Math.PI * 2 * (q ** 1.35) - Math.PI * 0.75;
      const rad = (q: number) => R * (1 - 0.82 * q) ;
      const pt = (q: number): [number, number] => [Math.cos(ang(q)) * rad(q), Math.sin(ang(q)) * rad(q) * tilt];
      const g = ez(lt / 1.4);
      // faint full path (dashed), drawn on at the start
      const path = curvePath(pt, g);
      // trail: the last part of the path behind the traveller, in segments that fade
      const segs: React.ReactNode[] = [];
      const TR = 0.28;
      for (let i = 0; i < 28; i++) {
        const q0 = f - TR * (i + 1) / 28;
        const q1 = f - TR * i / 28;
        if (q1 <= 0) break;
        const [x0, y0] = pt(Math.max(0, q0));
        const [x1, y1] = pt(q1);
        const behind = Math.sin(ang(q1)) < 0 && Math.hypot(x1, y1 / tilt) < hole * 2.4 && Math.abs(x1) < hole;
        segs.push(<line key={i} x1={x0} y1={y0} x2={x1} y2={y1} stroke={col(el.color ?? 'flamingo')} strokeWidth={10 * (1 - i / 28) + 2} strokeLinecap="round" opacity={(1 - i / 28) * (behind ? 0.15 : 0.85)} />);
      }
      const [px, py] = pt(f);
      // hidden while it is behind the black hole's disc
      const hidden = Math.sin(ang(f)) < 0 && Math.abs(px) < hole * 0.95 && Math.abs(py) < hole * 1.1;
      const orbitsDone = Math.floor((ang(f) + Math.PI * 0.75) / (Math.PI * 2) + 1e-6);
      const ticks = Array.from({ length: Math.min(orbitsDone, Math.floor(turns)) }, (_, k) => {
        const q = ((k + 1) / turns) ** (1 / 1.35);
        const [x, y] = pt(q);
        return <g key={'k' + k}><circle cx={x} cy={y} r={14} fill="none" stroke={C.lemon} strokeWidth={4} /><circle cx={x} cy={y} r={5} fill={C.lemon} /></g>;
      });
      return S(<g>
        <path d={path} fill="none" stroke={C.paper} strokeWidth={3} strokeDasharray="8 12" opacity={0.35} />
        {segs}
        {ticks}
        {!hidden && f > 0 && <>
          <circle cx={px} cy={py} r={26 + Math.sin(t * 6) * 4} fill={col(el.color ?? 'flamingo')} opacity={0.28} />
          <circle cx={px} cy={py} r={15} fill={col(el.color ?? 'flamingo')} stroke={C.paper} strokeWidth={3} />
        </>}
      </g>);
    }

    /**
     * A proper jigsaw piece with a round knob (tab) on one side, text centred in the piece's body
     * (labels up to w - 4 knob radii wide never touch a hole, so equal piece spacing gives equal label spacing). side: 'left' piece has its knob on the right; 'right' piece has a hole on the left
     * that the left piece's knob fits into; 'gap' is the empty outline of the missing middle piece
     * (holes on both sides... drawn dashed). w, h: body size; s2: label; size: font size.
     */
    case 'jigsaw': {
      const w = el.w ?? 300;
      const h = el.h ?? 230;
      const kr = el.kr ?? Math.min(w, h) * 0.12; // knob radius (small enough that a centred label never meets a hole)
      const side = el.side ?? 'left';
      const x0 = -w / 2; const x1 = w / 2; const y0 = -h / 2; const y1 = h / 2;
      // one edge feature: a tab (sticks out) or a hole (cut in), round, square or triangle. x = the edge,
      // dir = +1/-1 the direction it bulges in x, down = the outline runs downwards along this edge
      const feature = (x: number, dir: number, down: boolean, shape: string) => {
        const sy = down ? 1 : -1;
        if (shape === 'square') {
          const a = kr * 0.95; const b = kr * 1.75;
          return `L${x},${-a * sy} L${x + dir * b},${-a * sy} L${x + dir * b},${a * sy} L${x},${a * sy}`;
        }
        if (shape === 'triangle') {
          const a = kr * 1.1; const b = kr * 1.9;
          return `L${x},${-a * sy} L${x + dir * b},0 L${x},${a * sy}`;
        }
        return `L${x},${-kr * 0.75 * sy} C${x + dir * kr * 0.2},${-kr * 0.9 * sy} ${x + dir * kr * 0.35},${-kr * 1.45 * sy} ${x + dir * kr * 1.1},${-kr * 1.35 * sy} ` +
          `C${x + dir * kr * 2.2},${-kr * 1.25 * sy} ${x + dir * kr * 2.2},${kr * 1.25 * sy} ${x + dir * kr * 1.1},${kr * 1.35 * sy} ` +
          `C${x + dir * kr * 0.35},${kr * 1.45 * sy} ${x + dir * kr * 0.2},${kr * 0.9 * sy} ${x},${kr * 0.75 * sy}`;
      };
      // edges: el.left / el.right = 'flat' | 'tab' | 'hole'; el.knob (or knobL / knobR) = 'round' | 'square' | 'triangle'.
      // Defaults keep the old pieces: 'left' = tab on the right, 'right' = hole on the left, 'gap' = hole left, tab right.
      const eR: string = el.right ?? (side === 'left' || side === 'gap' ? 'tab' : 'flat');
      const eL: string = el.left ?? (side === 'right' || side === 'gap' ? 'hole' : 'flat');
      const kR: string = el.knobR ?? el.knob ?? 'round';
      const kL: string = el.knobL ?? el.knob ?? 'round';
      const rightEdge = eR === 'flat' ? '' : feature(x1, eR === 'tab' ? 1 : -1, true, kR);
      const leftEdge = eL === 'flat' ? '' : feature(x0, eL === 'tab' ? -1 : 1, false, kL);
      const d = `M${x0},${y0} L${x1},${y0} ${rightEdge} L${x1},${y1} L${x0},${y1} ${leftEdge} Z`;
      const gap = side === 'gap';
      const c = col(el.color ?? (side === 'left' ? 'cobalt' : side === 'right' ? 'flamingo' : 'lemon'));
      const g = ez(lt / 0.6);
      return <>
        {S(<g opacity={g}>
          <path d={d} fill={gap ? 'none' : c} stroke={gap ? c : mix(c, C.paper, 0.35)} strokeWidth={gap ? 6 : 4}
            strokeDasharray={gap ? '18 12' : undefined} strokeLinejoin="round" />
          {!gap && <path d={`M${x0 + 14},${y0 + 14} L${x1 - 14},${y0 + 14}`} stroke={C.paper} strokeOpacity={0.3} strokeWidth={6} strokeLinecap="round" />}
        </g>)}
        {el.s2 && <div style={{ position: 'absolute', left: -w / 2, top: -h / 2, width: w, height: h, display: 'flex', alignItems: 'center', justifyContent: 'center',
          fontFamily: 'Fredoka', fontWeight: 600, fontSize: el.size ?? 54, color: gap ? c : C.paper, opacity: g, lineHeight: 1, textAlign: 'center' }}>{el.s2}</div>}
      </>;
    }

    /**
     * A YouTube end-screen placeholder, drawn where YouTube's own element will sit: 'video' = a 16:9 frame
     * (w wide) with a softly moving shine; 'subscribe' = a circle (w = diameter) with a pulsing ring.
     * Empty inside on purpose: YouTube draws the real video thumbnail / channel button on top.
     */
    case 'endslot': {
      const kind = el.kind ?? 'video';
      const w = el.w ?? 640;
      const h = kind === 'video' ? w * 9 / 16 : w;
      const g = ez(lt / 0.9);
      const c = col(el.color ?? 'paper');
      if (kind === 'subscribe') {
        const pulse = (t * 0.6) % 1;
        return S(<g opacity={g}>
          <circle r={w / 2 + 26 * pulse} fill="none" stroke={c} strokeWidth={4} opacity={0.5 * (1 - pulse)} />
          <circle r={w / 2} fill={C.deep} fillOpacity={0.45} stroke={c} strokeWidth={6} />
        </g>);
      }
      const sh = ((t * 0.25 + (el.phase ?? 0)) % 1.6) - 0.3;
      return S(<g opacity={g}>
        <defs>
          <clipPath id={'es' + Math.round(el.x ?? 0) + Math.round(el.y ?? 0)}><rect x={-w / 2} y={-h / 2} width={w} height={h} rx={22} /></clipPath>
        </defs>
        <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={22} fill={C.deep} fillOpacity={0.5} stroke={c} strokeWidth={5} />
        <g clipPath={`url(#es${Math.round(el.x ?? 0)}${Math.round(el.y ?? 0)})`}>
          <rect x={-w / 2 + sh * w} y={-h} width={w * 0.18} height={h * 2} fill={C.paper} opacity={0.07} transform="rotate(18)" />
        </g>
      </g>);
    }

    /**
     * The world outside racing ahead in fast-forward: a small Sun with an Earth whipping round it, a year
     * counter spinning up and a fast-forward sign. speed: how fast (1 = calm). r = orbit radius.
     */
    case 'ffworld': {
      const r = el.r ?? 110;
      const sp = K(el.speed, 1);
      const g = ez(lt / 0.8);
      // integrate the speed so a change of speed never makes the Earth jump
      const N = 40;
      let acc = 0;
      for (let i = 0; i < N; i++) acc += lin(el.speed, (p * (i + 0.5)) / N, 1);
      const a = (acc / N) * p * sceneSec * 1.4 + 0.6;
      const ex = Math.cos(a) * r;
      const ey = Math.sin(a) * r * 0.45;
      const tail = Array.from({ length: 10 }, (_, i) => {
        const aa = a - (i + 1) * 0.09 * Math.min(4, sp);
        return <circle key={i} cx={Math.cos(aa) * r} cy={Math.sin(aa) * r * 0.45} r={9 - i * 0.7} fill={C.cobalt} opacity={0.5 * (1 - i / 10)} />;
      });
      const ff = sp > 2;
      return S(<g opacity={g}>
        <ellipse rx={r} ry={r * 0.45} fill="none" stroke={C.paper} strokeWidth={2} opacity={0.35} />
        <circle r={30} fill={C.lemon} />
        <circle r={44} fill={C.lemon} opacity={0.18} />
        {tail}
        <circle cx={ex} cy={ey} r={13} fill={C.cobalt} stroke={C.paper} strokeWidth={2} />
        {ff && <g transform={`translate(${r + 70},${-r * 0.1})`} opacity={c01((sp - 2) / 2)}>
          <path d="M-34,-24 L0,0 L-34,24Z M0,-24 L34,0 L0,24Z" fill={C.paper} />
        </g>}
      </g>);
    }

    default:
      return undefined;
  }
}
