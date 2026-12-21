// More animated props (second file, same rules as props.tsx): each acts out one idea and
// takes keyframed values so the scene data can land the action on the narrator's words.
import React from 'react';
import { C, col } from '../brand/palette';
import type { El } from './Engine';
import { kf, step } from './kf';
import { S, c01, ez, rnd, mix, label, Globe } from './props';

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
          <text x={0} y={52} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={txt.length > 6 ? 42 : 60} fill={C.ink}>{txt}</text>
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
          <ellipse rx={r} ry={r * flat} fill="none" stroke={C.aqua} strokeWidth={3} strokeDasharray="5 13" opacity={0.5} />
          {Array.from({ length: n }, (_, i) => {
            const a = (i / n) * Math.PI * 2 + t * (el.speed ?? 0.25);
            return (
              <g key={i} transform={`translate(${Math.cos(a) * r},${Math.sin(a) * r * flat}) rotate(${-18})`}>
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

    /** A light wave from (0,0) to (dx,dy) whose ripples stretch out (and turn red) as `stretch` goes 0..1. */
    case 'lightwave': {
      const dx = el.dx ?? 500;
      const dy = el.dy ?? 0;
      const L = Math.hypot(dx, dy);
      const st = c01(K(el.stretch, 0));
      const c = mix(C.lemon, C.red, st);
      const wl = (el.wl ?? 36) * (1 + 3.2 * st);
      const amp = (el.amp ?? 20) * (1 - 0.35 * st);
      const g = ez(lt / 0.8);
      const N = 160;
      let d = '';
      for (let i = 0; i <= N * g; i++) {
        const u = (i / N) * L;
        const env = Math.sin(Math.PI * Math.min(1, u / L)) ** 0.5;
        d += `${i ? 'L' : 'M'}${u.toFixed(1)},${(Math.sin(((u - t * 90 * (1 - 0.7 * st)) / wl) * Math.PI * 2) * amp * env).toFixed(1)}`;
      }
      return S(<path d={d} fill="none" stroke={c} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" opacity={0.9 - 0.45 * st}
        transform={`rotate(${(Math.atan2(dy, dx) * 180) / Math.PI})`} />);
    }

    default:
      return undefined;
  }
}
