// Video 005's own props (the Wow! signal). Each is registered as x005_<name>.
// Rules: flat shapes, palette colours only, light from the top right, no faces on props,
// no blur, every value that acts out an idea is keyframed (kf) so it lands on the narrator's word.
// el = element (x, y, opacity, at, until handled by the engine), p = scene progress 0..1,
// t = video seconds, lt = seconds since the element appeared, sec = scene length in seconds.
import React from 'react';
import { registerElement } from '../../shared/engine/registry';
import { kf } from '../../shared/engine/kf';
import { C, col } from '../../shared/brand/palette';
import { S, c01, ez, rnd, mix } from '../../shared/engine/props';

// Fade-in on first appearance only: a copy carried over from the previous scene sets built: true (no second fade).
const IN = (el: any, lt: number, d: number) => (el.built ? 1 : ez(lt / d));
const SHADE = (c: string) => mix(c, C.deep, 0.3);
const FONT = 'Fredoka';
const BODY = 'Inter';

// ------------------------------------------------------------------ printout
// A dot-matrix paper strip with tractor holes. Rows of 1, 2 and blanks scroll up (scroll = rows moved).
// The Wow column lights up letter by letter (reveal 0..6), a Flamingo pen circle draws round it (circle 0..1)
// and "Wow!" is written in the margin (wow 0..1). rows = visible rows.
const WOW = ['6', 'E', 'Q', 'U', 'J', '5'];
registerElement('x005_printout', (el, p, t, lt) => {
  const w = el.w ?? 520;
  const h = el.h ?? 760;
  const rows = el.rows ?? 16;
  const cols = el.cols ?? 7;
  const scroll = kf(el.scroll, p, 0);
  const reveal = kf(el.reveal, p, 0);
  const circle = c01(kf(el.circle, p, 0));
  const wow = c01(kf(el.wow, p, 0));
  const wc = el.wcol ?? 2; // the column that holds the signal
  const rh = (h - 60) / rows;
  const cw = (w - 120) / cols;
  const x0 = -w / 2 + 70;
  const y0 = -h / 2 + 40;
  const wowRow = el.wrow ?? Math.floor(rows / 2) - 3; // first row of the 6 signal letters
  const g = IN(el, lt, 0.6);
  const cells: React.ReactNode[] = [];
  const off = scroll - Math.floor(scroll);
  for (let r = -1; r <= rows; r++) {
    const rr = r + Math.floor(scroll);
    const y = y0 + (r - off) * rh + rh * 0.75;
    if (y < -h / 2 + 18 || y > h / 2 - 10) continue;
    for (let c = 0; c < cols; c++) {
      const v = rnd(rr * 13 + c, 7);
      let ch = v < 0.55 ? ' ' : v < 0.85 ? '1' : v < 0.96 ? '2' : '3';
      let fill: string = C.ink;
      let op = 0.75;
      const k = r - wowRow;
      if (c === wc && k >= 0 && k < 6 && el.reveal !== undefined) {
        const on = c01(reveal - k);
        if (on > 0) { ch = WOW[k]; fill = mix(C.ink, '#B8860B', on); op = 0.75 + 0.25 * on; }
      }
      if (ch !== ' ') cells.push(<text key={`${r}-${c}`} x={x0 + c * cw + cw / 2} y={y} textAnchor="middle" fontFamily={BODY} fontWeight={600} fontSize={rh * 0.62} fill={fill} opacity={op}>{ch}</text>);
    }
  }
  // the pen circle: an ellipse round the six letters, drawn as a stroke that grows
  const cx = x0 + wc * cw + cw / 2;
  const cy = y0 + (wowRow - off + 2.5) * rh + rh * 0.5;
  const rx = cw * 0.75;
  const ry = rh * 3.6;
  const L = 2 * Math.PI * Math.sqrt((rx * rx + ry * ry) / 2);
  const glow = el.reveal !== undefined ? c01(reveal / 6) : 0;
  return S(
    <g opacity={g}>
      <rect x={-w / 2 + 14} y={-h / 2 + 14} width={w} height={h} rx={10} fill={C.deep} opacity={0.45} />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={10} fill={C.paper} />
      <rect x={-w / 2} y={-h / 2} width={w * 0.07} height={h} fill={mix(C.paper, C.deep, 0.08)} />
      <rect x={w / 2 - w * 0.07} y={-h / 2} width={w * 0.07} height={h} fill={mix(C.paper, C.deep, 0.08)} />
      {Array.from({ length: 14 }, (_, i) => {
        const y = -h / 2 + ((i + 0.5 - (off * rows) / 14) / 14) * h;
        if (y < -h / 2 + 10 || y > h / 2 - 10) return null;
        return <g key={i}><circle cx={-w / 2 + w * 0.035} cy={y} r={8} fill={C.navy} /><circle cx={w / 2 - w * 0.035} cy={y} r={8} fill={C.navy} /></g>;
      })}
      {glow > 0 && <rect x={cx - cw * 0.55} y={cy - rh * 3.1} width={cw * 1.1} height={rh * 6.2} rx={cw * 0.3} fill={C.lemon} opacity={0.35 * glow} />}
      {cells}
      {circle > 0 && <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke={C.flamingo} strokeWidth={7} strokeLinecap="round"
        strokeDasharray={`${L * circle} ${L}`} transform={`rotate(-6 ${cx} ${cy})`} />}
      {wow > 0 && (
        <g transform={`translate(${cx + rx + 26},${cy - 10}) rotate(-8)`}>
          <clipPath id={`wowclip${el.wid ?? 0}`}><rect x={0} y={-80} width={230 * wow} height={120} /></clipPath>
          <text x={0} y={18} fontFamily={FONT} fontWeight={600} fontSize={72} fill={C.flamingo} clipPath={`url(#wowclip${el.wid ?? 0})`}>Wow!</text>
        </g>
      )}
    </g>,
  );
});

// ------------------------------------------------------------------ Big Ear
// Side view: ground, the long flat reflector tilted up, the curved wall at the far end, the receiver hut
// in between. wave 0..1 sends a Lemon radio wave down from the sky, off the flat reflector, to the curved
// wall and down into the receiver. s = scale (1 = 1400 px wide).
registerElement('x005_bigear', (el, p, t, lt) => {
  const s = kf(el.s, p, 100) / 100;
  const wave = c01(kf(el.wave, p, 0));
  const g = (i: number) => IN(el, lt - i * 0.12, 0.7);
  const metal = '#9AA6C8';
  const path: [number, number][] = [[260, -620], [170, -120], [-560, -300], [-430, -60]];
  const seg = (f: number) => {
    // point along the three-segment path at fraction f
    const n = path.length - 1;
    const k = Math.min(n - 1, Math.floor(f * n));
    const u = f * n - k;
    const [a, b] = [path[k], path[k + 1]];
    return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u];
  };
  const pts: string[] = [];
  for (let i = 0; i <= 60; i++) { const f = (i / 60) * wave; const [x, y] = seg(f); pts.push(`${x.toFixed(1)},${y.toFixed(1)}`); }
  const head = seg(wave);
  return S(
    <g transform={`scale(${s})`}>
      <rect x={-760} y={0} width={1520} height={40} rx={20} fill={C.grid} opacity={g(0)} />
      {/* flat reflector: long tilted plane on legs (lit from the top right) */}
      <g opacity={g(1)} transform={`translate(0,${(1 - g(1)) * 30})`}>
        {[-460, -260, -60, 140, 340, 520].map((x, i) => <rect key={i} x={x} y={-80 - (x + 460) * 0.07} width={14} height={80 + (x + 460) * 0.07} fill={C.grid} />)}
        <path d="M-480,-84 L560,-160 L560,-130 L-480,-58Z" fill={metal} />
        <path d="M-480,-84 L560,-160 L560,-148 L-480,-76Z" fill={C.paper} opacity={0.65} />
        {Array.from({ length: 12 }, (_, i) => <line key={i} x1={-480 + i * 87} y1={-84 - i * 6.3} x2={-480 + i * 87} y2={-58 - i * 6.3} stroke={C.grid} strokeWidth={3} opacity={0.6} />)}
      </g>
      {/* curved wall at the far (left) end */}
      <g opacity={g(2)} transform={`translate(0,${(1 - g(2)) * 30})`}>
        <path d="M-700,0 L-700,-330 Q-640,-360 -560,-350 L-560,0Z" fill={SHADE(metal)} />
        <path d="M-700,-330 Q-640,-360 -560,-350 L-560,-300 Q-630,-312 -690,-290Z" fill={metal} />
        {Array.from({ length: 6 }, (_, i) => <line key={i} x1={-690 + i * 22} y1={-320 + i * 3} x2={-690 + i * 22} y2={0} stroke={C.grid} strokeWidth={3} opacity={0.5} />)}
      </g>
      {/* receiver hut with horns */}
      <g opacity={g(3)} transform={`translate(-430,0)`}>
        <rect x={-50} y={-70} width={100} height={70} rx={8} fill={C.cobalt} />
        <rect x={-50} y={-70} width={30} height={70} rx={8} fill={SHADE(C.cobalt)} />
        <rect x={10} y={-50} width={22} height={18} rx={3} fill={C.lemon} opacity={0.6 + 0.3 * Math.sin(t * 2)} />
        <path d="M-30,-70 L-46,-104 L-14,-104Z" fill={C.paper} /><path d="M14,-70 L-2,-104 L30,-104Z" fill={C.paper} />
      </g>
      {wave > 0 && wave < 1.0 && (
        <g>
          <polyline points={pts.join(' ')} fill="none" stroke={C.lemon} strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" strokeDasharray="22 14" strokeDashoffset={-t * 60} />
          <circle cx={head[0]} cy={head[1]} r={16} fill={C.lemon} />
          <circle cx={head[0]} cy={head[1]} r={30 + Math.sin(t * 8) * 5} fill={C.lemon} opacity={0.25} />
        </g>
      )}
      {wave >= 1 && <circle cx={-430} cy={-80} r={26 + Math.sin(t * 5) * 6} fill={C.lemon} opacity={0.35} />}
    </g>,
  );
});

// ------------------------------------------------------------------ sky window (beam)
// A rounded window onto the sky. Stars drift right to left (drift = px per second). horns 1 or 2 windows
// side by side. src = keyframed x of a Lemon source (in window px, 0 = centre; null = none). on1/on2 =
// how strongly each horn's meter lights (0..1). label shows "Horn 1"/"Horn 2" when horns = 2.
registerElement('x005_sky', (el, p, t, lt) => {
  const w = el.w ?? 520;
  const h = el.h ?? 380;
  const horns = el.horns ?? 1;
  const gap = el.gap ?? 80;
  const drift = kf(el.drift, p, 30);
  const src = el.src === undefined ? null : kf(el.src, p, 0);
  const srcO = c01(kf(el.srcO, p, 1));
  const g = IN(el, lt, 0.6);
  const total = horns * w + (horns - 1) * gap;
  const win = (i: number) => {
    const ox = -total / 2 + i * (w + gap) + w / 2;
    const on = c01(kf(i === 0 ? el.on1 : el.on2, p, 0));
    const id = `skyclip${el.cid ?? 0}${i}`;
    return (
      <g key={i} transform={`translate(${ox},0)`}>
        <clipPath id={id}><rect x={-w / 2} y={-h / 2} width={w} height={h} rx={34} /></clipPath>
        <rect x={-w / 2 + 12} y={-h / 2 + 12} width={w} height={h} rx={34} fill={C.deep} opacity={0.5} />
        <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={34} fill={C.deep} />
        <g clipPath={`url(#${id})`}>
          {Array.from({ length: 34 }, (_, k) => {
            const span = w + 200;
            const xx = ((rnd(k, 3) * span - t * drift - i * 137) % span + span) % span - span / 2;
            const yy = (rnd(k, 5) - 0.5) * h;
            return <circle key={k} cx={xx} cy={yy} r={1.5 + rnd(k, 9) * 2.5} fill={C.paper} opacity={0.35 + 0.5 * Math.abs(Math.sin(t * (0.6 + rnd(k, 2)) + k))} />;
          })}
          {src !== null && srcO > 0 && (
            <g opacity={srcO}>
              <circle cx={src - i * (w + gap)} cy={0} r={34 + Math.sin(t * 6) * 6} fill={C.lemon} opacity={0.25} />
              <circle cx={src - i * (w + gap)} cy={0} r={16} fill={C.lemon} />
            </g>
          )}
        </g>
        <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={34} fill="none" stroke={on > 0.02 ? mix(C.paper, C.lemon, on) : C.paper} strokeWidth={6 + 4 * on} opacity={0.9} />
        {/* meter under the window */}
        <rect x={-w * 0.3} y={h / 2 + 26} width={w * 0.6} height={22} rx={11} fill={C.grid} />
        <rect x={-w * 0.3} y={h / 2 + 26} width={Math.max(22, w * 0.6 * on)} height={22} rx={11} fill={on > 0.02 ? C.lemon : C.grid} />
        {horns === 2 && <text x={0} y={-h / 2 - 24} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={40} fill={C.paper}>{`Horn ${i + 1}`}</text>}
      </g>
    );
  };
  return S(<g opacity={g}>{Array.from({ length: horns }, (_, i) => win(i))}</g>);
});

// ------------------------------------------------------------------ line chart
// The Wow! volume chart: axes 0..72 s (x) and 0..max (y). vals are plotted as points with letters.
// n = keyframed number of points shown (fractional = the line grows to the next point). beam 0..1
// overlays the smooth beam-crossing curve (dashed, Aqua). ys = keyframed y scale (1 = normal; the
// 2025 re-analysis grows it). Size w x h, origin at the centre.
registerElement('x005_chart', (el, p, t, lt) => {
  const w = el.w ?? 900;
  const h = el.h ?? 520;
  const vals: number[] = el.vals ?? [6, 14, 26, 30, 19, 5];
  const labs: string[] = el.labs ?? ['6', 'E', 'Q', 'U', 'J', '5'];
  const max = el.max ?? 34;
  const n = kf(el.n, p, vals.length);
  const beam = c01(kf(el.beam, p, 0));
  const ys = kf(el.ys, p, 1);
  const ghost = c01(kf(el.ghost, p, 0));
  const g = IN(el, lt, 0.5);
  const X = (i: number) => -w / 2 + 60 + ((i + 0.5) / vals.length) * (w - 80);
  const Y = (v: number) => h / 2 - 40 - (v / max) * (h - 90) * ys;
  const Yg = (v: number) => h / 2 - 40 - (v / max) * (h - 90);
  const k = Math.floor(n);
  const u = n - k;
  const pts: string[] = [];
  for (let i = 0; i < Math.min(k, vals.length); i++) pts.push(`${X(i)},${Y(vals[i])}`);
  if (k >= 1 && k < vals.length && u > 0) pts.push(`${X(k - 1) + (X(k) - X(k - 1)) * u},${Y(vals[k - 1]) + (Y(vals[k]) - Y(vals[k - 1])) * u}`);
  // beam curve: a smooth bump that peaks between U and J, the shape a fixed point makes crossing the beam
  const bpts: string[] = [];
  for (let i = 0; i <= 80 * beam; i++) {
    const f = i / 80;
    const xx = -w / 2 + 60 + f * (w - 80);
    const v = 31 * Math.exp(-Math.pow((f - 0.52) / 0.2, 2));
    bpts.push(`${xx},${Yg(v)}`);
  }
  return S(
    <g opacity={g}>
      <line x1={-w / 2 + 40} y1={h / 2 - 40} x2={w / 2} y2={h / 2 - 40} stroke={C.paper} strokeWidth={4} strokeLinecap="round" />
      <line x1={-w / 2 + 40} y1={h / 2 - 40} x2={-w / 2 + 40} y2={-h / 2} stroke={C.paper} strokeWidth={4} strokeLinecap="round" />
      <text x={w / 2} y={h / 2 + 8} textAnchor="end" fontFamily={BODY} fontWeight={500} fontSize={30} fill={C.paper} opacity={0.8}>{el.xlab ?? '72 seconds'}</text>
      <text x={-w / 2 + 52} y={-h / 2 + 10} fontFamily={BODY} fontWeight={500} fontSize={30} fill={C.paper} opacity={0.8}>{el.ylab ?? 'Louder'}</text>
      {ghost > 0 && <polyline points={vals.map((v, i) => `${X(i)},${Yg(v)}`).join(' ')} fill="none" stroke={C.paper} strokeWidth={5} strokeDasharray="10 10" opacity={0.45 * ghost} />}
      {bpts.length > 1 && <polyline points={bpts.join(' ')} fill="none" stroke={C.aqua} strokeWidth={6} strokeDasharray="16 12" strokeLinecap="round" />}
      {pts.length > 1 && <polyline points={pts.join(' ')} fill="none" stroke={C.lemon} strokeWidth={8} strokeLinejoin="round" strokeLinecap="round" />}
      {vals.map((v, i) => {
        const o = c01((n - i) * 3);
        if (o <= 0) return null;
        return (
          <g key={i} opacity={o} transform={`translate(${X(i)},${Y(v)})`}>
            <circle r={14 * (0.6 + 0.4 * ez(o))} fill={C.lemon} />
            <text y={-30} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={44} fill={C.lemon}>{labs[i]}</text>
          </g>
        );
      })}
    </g>,
  );
});

// ------------------------------------------------------------------ frequency dial
// A long horizontal radio dial. ticks across width w; band 0..1 shows the Aqua hydrogen band with its
// "1420 MHz" label at bx; mark = keyframed x of the Lemon Wow! marker (null hides it); fence 0..1 draws a
// "protected" fence round the band; spin = keyframed offset that makes the ticks scroll (searching).
registerElement('x005_dial', (el, p, t, lt) => {
  const w = el.w ?? 1500;
  const band = c01(kf(el.band, p, 0));
  const fence = c01(kf(el.fence, p, 0));
  const spin = kf(el.spin, p, 0);
  const bx = el.bx ?? 0;
  const markO = c01(kf(el.markO, p, el.mark === undefined ? 0 : 1));
  const mark = kf(el.mark, p, 0);
  const g = IN(el, lt, 0.6);
  const ticks: React.ReactNode[] = [];
  for (let i = -60; i <= 60; i++) {
    const x = ((i * 26 - spin) % (w + 52) + (w + 52) * 3) % (w + 52) - (w + 52) / 2;
    if (Math.abs(x) > w / 2) continue;
    const big = ((i % 5) + 5) % 5 === 0;
    ticks.push(<line key={i} x1={x} y1={-10} x2={x} y2={big ? -54 : -32} stroke={C.paper} strokeWidth={big ? 4 : 2.5} opacity={0.75 - Math.abs(x) / w} />);
  }
  return S(
    <g opacity={g}>
      <rect x={-w / 2 - 20} y={-80} width={w + 40} height={120} rx={40} fill={C.grid} />
      {band > 0 && <rect x={bx - 40} y={-76} width={80} height={112} rx={20} fill={C.aqua} opacity={0.35 * band} />}
      {ticks}
      <line x1={-w / 2} y1={-10} x2={w / 2} y2={-10} stroke={C.paper} strokeWidth={4} opacity={0.6} />
      {band > 0 && <text x={bx} y={110} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={46} fill={C.aqua} opacity={band}>1420 MHz</text>}
      {fence > 0 && (
        <g opacity={fence}>
          {Array.from({ length: 7 }, (_, i) => <rect key={i} x={bx - 120 + i * 40 - 6} y={-130 + (1 - fence) * 40} width={12} height={70} rx={6} fill={C.tangerine} />)}
          <rect x={bx - 126} y={-112 + (1 - fence) * 40} width={252} height={12} rx={6} fill={C.tangerine} />
        </g>
      )}
      {markO > 0 && (
        <g transform={`translate(${mark},0)`} opacity={markO}>
          <path d="M0,-96 L-22,-130 L22,-130Z" fill={C.lemon} />
          <rect x={-5} y={-96} width={10} height={100} rx={5} fill={C.lemon} />
        </g>
      )}
    </g>,
  );
});

// ------------------------------------------------------------------ 50 channels
// 50 slim bars side by side; one (index hot) rises Lemon as lit goes 0..1. smear 0..1 lights a wide
// natural-looking hump across many bars instead (a crowd shouting).
registerElement('x005_channels', (el, p, t, lt) => {
  const n = el.n ?? 50;
  const w = el.w ?? 1000;
  const h = el.h ?? 260;
  const hot = el.hot ?? 18;
  const lit = c01(kf(el.lit, p, 0));
  const smear = c01(kf(el.smear, p, 0));
  const bw = w / n;
  return S(
    <g opacity={IN(el, lt, 0.5)}>
      {Array.from({ length: n }, (_, i) => {
        const noise = 10 + 14 * Math.abs(Math.sin(t * (2 + rnd(i, 4) * 3) + i * 1.7));
        const hump = smear * h * 0.75 * Math.exp(-Math.pow((i - n / 2) / (n * 0.22), 2));
        const spike = i === hot ? lit * h * 0.95 : 0;
        const hh = Math.max(noise, hump + noise * 0.5, spike);
        const c = i === hot && lit > 0.05 ? C.lemon : hump > 20 ? C.aqua : mix(C.paper, C.navy, 0.55);
        return <rect key={i} x={-w / 2 + i * bw + 1} y={-hh} width={bw - 3} height={hh} rx={(bw - 3) / 2} fill={c} />;
      })}
      <line x1={-w / 2} y1={2} x2={w / 2} y2={2} stroke={C.paper} strokeWidth={3} opacity={0.5} />
    </g>,
  );
});

// ------------------------------------------------------------------ volume meter
// A tall meter: level = keyframed loudness (times the noise, 0..34). The background hiss wobbles near 1.
registerElement('x005_meter', (el, p, t, lt) => {
  const h = el.h ?? 520;
  const w = el.w ?? 110;
  const max = el.max ?? 34;
  const lv = Math.max(0, kf(el.level, p, 0)) + 0.7 + 0.4 * Math.abs(Math.sin(t * 7));
  const f = c01(lv / max);
  const c = lv > 4 ? C.lemon : mix(C.paper, C.navy, 0.4);
  return S(
    <g opacity={IN(el, lt, 0.5)}>
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={w / 2} fill={C.grid} stroke={C.paper} strokeWidth={4} strokeOpacity={0.4} />
      <rect x={-w / 2 + 10} y={h / 2 - 10 - (h - 20) * f} width={w - 20} height={(h - 20) * f} rx={(w - 20) / 2} fill={c} />
      {[10, 20, 30].map((v) => <g key={v}><line x1={w / 2 + 8} y1={h / 2 - 10 - (h - 20) * (v / max)} x2={w / 2 + 26} y2={h / 2 - 10 - (h - 20) * (v / max)} stroke={C.paper} strokeWidth={3} opacity={0.6} />
        <text x={w / 2 + 34} y={h / 2 - (h - 20) * (v / max)} fontFamily={BODY} fontWeight={600} fontSize={26} fill={C.paper} opacity={0.7}>{`${v}x`}</text></g>)}
    </g>,
  );
});

// ------------------------------------------------------------------ radio dish
// A small radio dish on a stand (lit from the top right). s = size; tilt = keyframed aim angle;
// glow 0..1 = Lemon ring at the focus (hearing something); big = a giant dish set into hills (Arecibo).
registerElement('x005_dish', (el, p, t, lt) => {
  // small dishes: s = 120 draws a dish 180 px wide; big (Arecibo): s = 200 draws it 660 px wide
  const s = (el.s ?? 200) / (el.big ? 200 : 120);
  const tilt = kf(el.tilt, p, -25);
  const glow = c01(kf(el.glow, p, 0));
  const fall = c01(kf(el.fall, p, 0));
  const g = IN(el, lt, 0.6);
  const c = col(el.color ?? 'paper');
  if (el.big) {
    // Arecibo-style: a bowl in the hills with a platform hung over it on three cables
    const py = -170 + fall * 150;
    return S(
      <g transform={`scale(${s})`} opacity={g}>
        <path d="M-330,0 Q-260,-120 -170,-60 L170,-60 Q260,-140 330,0Z" fill={mix(C.aqua, C.deep, 0.55)} />
        <path d="M-200,-50 Q0,70 200,-50Z" fill={mix(C.paper, C.deep, 0.25)} />
        <path d="M-200,-50 Q0,70 200,-50 Q0,30 -200,-50Z" fill={C.paper} opacity={0.6} />
        {fall < 1 && [[-230, -260], [0, -300], [230, -260]].map(([x, y], i) => (
          <g key={i} opacity={1 - fall}><rect x={x - 6} y={y} width={12} height={-y - 40} fill={C.grid} /><line x1={x} y1={y} x2={0} y2={py} stroke={C.paper} strokeWidth={3} opacity={0.6} /></g>
        ))}
        <g transform={`translate(0,${py}) rotate(${fall * 14})`}>
          <rect x={-60} y={-14} width={120} height={28} rx={6} fill={C.grid} stroke={C.paper} strokeWidth={3} />
          <path d="M-14,14 L14,14 L0,46Z" fill={C.paper} />
        </g>
        {fall > 0.6 && Array.from({ length: 6 }, (_, i) => <circle key={i} cx={(i - 2.5) * 40} cy={-20 - (fall - 0.6) * 120 * (0.5 + rnd(i, 3))} r={18 * (1 - (fall - 0.6) * 1.6)} fill={C.paper} opacity={0.3} />)}
      </g>,
    );
  }
  return S(
    <g transform={`scale(${s})`} opacity={g}>
      <rect x={-10} y={-90} width={20} height={90} rx={6} fill={C.grid} />
      <path d="M-50,0 L50,0 L30,-20 L-30,-20Z" fill={C.grid} />
      <g transform={`translate(0,-100) rotate(${tilt})`}>
        <path d="M-90,0 Q0,70 90,0Z" fill={SHADE(c)} />
        <path d="M-90,0 Q0,46 90,0Z" fill={c} />
        <line x1={0} y1={8} x2={0} y2={-70} stroke={C.paper} strokeWidth={5} />
        <circle cx={0} cy={-74} r={9} fill={C.tangerine} />
        {glow > 0 && <circle cx={0} cy={-74} r={24 + Math.sin(t * 7) * 6} fill={C.lemon} opacity={0.5 * glow} />}
      </g>
    </g>,
  );
});

// ------------------------------------------------------------------ suspect card
// A card on the suspect board: title, a drawn icon (planet, asteroid, plane, satellite, earth, comet,
// alien), flip 0..1 turns it face up, stamp text lands as stampAt keyframe passes, stamp colour.
const SUSPECT_ICON = (k: string, t: number) => {
  switch (k) {
    case 'planet': return <g><circle r={44} fill={C.tangerine} /><ellipse rx={72} ry={14} fill="none" stroke={C.paper} strokeWidth={6} transform="rotate(-15)" /></g>;
    case 'asteroid': return <path d="M-40,-10 L-20,-38 L18,-34 L42,-6 L30,30 L-10,40 L-38,22Z" fill="#9AA6C8" />;
    case 'plane': return <g transform={`translate(${Math.sin(t * 2) * 6},0)`}><path d="M-50,0 L40,-6 Q56,0 40,6 Z" fill={C.paper} /><path d="M-6,-2 L-26,-40 L-12,-40 L18,-2Z" fill={C.paper} /><path d="M-6,2 L-26,40 L-12,40 L18,2Z" fill={C.paper} /><path d="M-46,0 L-56,-18 L-46,-18 L-36,0Z" fill={C.paper} /></g>;
    case 'satellite': return <g transform={`rotate(${Math.sin(t) * 8})`}><rect x={-14} y={-14} width={28} height={28} rx={4} fill={C.paper} /><rect x={-62} y={-10} width={40} height={20} fill={C.cobalt} /><rect x={22} y={-10} width={40} height={20} fill={C.cobalt} /></g>;
    case 'earth': return <g><circle r={44} fill={C.cobalt} /><path d="M-20,-30 Q0,-36 10,-20 Q-4,-6 -24,-10Z M10,8 Q30,4 34,20 Q14,34 6,22Z" fill={C.aqua} /></g>;
    case 'comet': return <g><path d="M-50,30 L20,-10 L30,8Z" fill={C.paper} opacity={0.5} /><circle cx={26} cy={-2} r={18} fill={C.paper} /></g>;
    case 'alien': return <g><circle r={36} fill={C.grid} stroke={C.lemon} strokeWidth={6} /><text y={20} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={60} fill={C.lemon}>?</text><line x1={-16} y1={-34} x2={-26} y2={-62} stroke={C.lemon} strokeWidth={5} /><line x1={16} y1={-34} x2={26} y2={-62} stroke={C.lemon} strokeWidth={5} /><circle cx={-26} cy={-64} r={7} fill={C.lemon} /><circle cx={26} cy={-64} r={7} fill={C.lemon} /></g>;
    default: return null;
  }
};
registerElement('x005_card', (el, p, t, lt) => {
  const w = el.w ?? 250;
  const h = el.h ?? 300;
  const flip = c01(kf(el.flip, p, 1));
  const st = c01(kf(el.stamp, p, 0));
  const sx = Math.abs(Math.cos((1 - flip) * Math.PI));
  const face = flip > 0.5;
  const sc = col(el.scol ?? 'red');
  return S(
    <g opacity={IN(el, lt, 0.4)}>
      <g transform={`scale(${Math.max(0.02, sx)},1)`}>
        <rect x={-w / 2 + 10} y={-h / 2 + 10} width={w} height={h} rx={22} fill={C.deep} opacity={0.5} />
        <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={22} fill={face ? C.grid : C.cobalt} stroke={C.paper} strokeWidth={5} />
        {face ? (
          <g>
            <g transform={`translate(0,${-h * 0.12})`}>{SUSPECT_ICON(el.k ?? 'planet', t)}</g>
            <text y={h / 2 - 34} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={el.size ?? 34} fill={C.paper}>{el.title ?? ''}</text>
          </g>
        ) : <text y={22} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={80} fill={C.paper} opacity={0.8}>?</text>}
      </g>
      {st > 0 && (
        <g transform={`rotate(-12) scale(${1 + 0.6 * (1 - ez(st))})`} opacity={ez(st)}>
          <rect x={-w * 0.56} y={-34} width={w * 1.12} height={68} rx={12} fill={C.navy} fillOpacity={0.85} stroke={sc} strokeWidth={6} />
          <text y={14} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={el.ssize ?? 34} fill={sc}>{el.stext ?? 'UNLIKELY'}</text>
        </g>
      )}
    </g>,
  );
});

// ------------------------------------------------------------------ hydrogen cloud / choir
// A cold hydrogen cloud as n Aqua dots. Each blinks on its own (hum) until sync 0..1 pulls them into
// step; then they blink together and send a Lemon pulse (burst 0..1). flash 0..1 = a Grape sweep across.
registerElement('x005_cloud', (el, p, t, lt) => {
  const n = el.n ?? 46;
  const r = el.r ?? 230;
  const sync = c01(kf(el.sync, p, 0));
  const flash = c01(kf(el.flash, p, 0));
  const bright = kf(el.bright, p, 0);
  const g = IN(el, lt, 0.8);
  return S(
    <g opacity={g}>
      <ellipse rx={r * 1.15} ry={r * 0.8} fill={C.aqua} opacity={0.08 + 0.1 * c01(bright)} />
      {Array.from({ length: n }, (_, i) => {
        const a = rnd(i, 1) * Math.PI * 2;
        const d = Math.sqrt(rnd(i, 2));
        const x = Math.cos(a) * d * r * 1.05 + Math.sin(t * 0.4 + i) * 4;
        const y = Math.sin(a) * d * r * 0.72 + Math.cos(t * 0.5 + i) * 4;
        const own = 0.5 + 0.5 * Math.sin(t * (2 + rnd(i, 3) * 3) + i * 2.1);
        const tog = 0.5 + 0.5 * Math.sin(t * 4);
        const v = own * (1 - sync) + tog * sync;
        return <circle key={i} cx={x} cy={y} r={7 + 4 * v + 3 * c01(bright)} fill={mix(C.aqua, C.lemon, c01((sync - 0.4) / 0.6) * c01((tog - 0.45) * 2.5))} opacity={0.35 + 0.6 * v} />;
      })}
      {flash > 0 && flash < 1 && <rect x={-r * 1.6 + flash * r * 3.2 - 40} y={-r} width={80} height={r * 2} rx={40} fill={C.grape} opacity={0.45 * Math.sin(flash * Math.PI)} />}
    </g>,
  );
});

// ------------------------------------------------------------------ magnetar
// A small dense Grape star with looping field lines that slowly turn; burst 0..1 = a flare ring.
registerElement('x005_magnetar', (el, p, t, lt) => {
  const r = el.r ?? 60;
  const burst = c01(kf(el.burst, p, 0));
  const g = IN(el, lt, 0.6);
  return S(
    <g opacity={g}>
      <g transform={`rotate(${t * 12})`}>
        {[1, 2, 3].map((k) => (
          <g key={k}>
            <ellipse cx={0} cy={-r * (0.9 + k * 0.7)} rx={r * (0.5 + k * 0.45)} ry={r * (0.9 + k * 0.7)} fill="none" stroke={C.grape} strokeWidth={4} opacity={0.7 - k * 0.15} />
            <ellipse cx={0} cy={r * (0.9 + k * 0.7)} rx={r * (0.5 + k * 0.45)} ry={r * (0.9 + k * 0.7)} fill="none" stroke={C.grape} strokeWidth={4} opacity={0.7 - k * 0.15} />
          </g>
        ))}
      </g>
      <circle r={r * 1.5} fill={C.grape} opacity={0.18 + 0.06 * Math.sin(t * 3)} />
      <circle r={r} fill={C.grape} />
      <circle cx={r * 0.3} cy={-r * 0.3} r={r * 0.45} fill={mix(C.grape, C.paper, 0.35)} />
      {burst > 0 && burst < 1 && <circle r={r * (1.4 + burst * 9)} fill="none" stroke={C.paper} strokeWidth={18 * (1 - burst)} opacity={c01(burst * 6) * (1 - burst)} />}
      {burst > 0 && burst < 1 && <circle r={r * (1.2 + burst * 6)} fill={C.grape} opacity={0.4 * c01(burst * 6) * (1 - burst)} />}
    </g>,
  );
});

// ------------------------------------------------------------------ lighthouse in space
// A lighthouse whose beam swings past at random moments (deterministic). spin 0..1 brightness.
registerElement('x005_lighthouse', (el, p, t, lt) => {
  const s = (el.s ?? 300) / 300;
  const g = IN(el, lt, 0.6);
  // random sweeps: the beam angle jumps to a new heading every couple of seconds, eased
  const k = Math.floor(t / 2.2);
  const u = ez((t / 2.2 - k) / 0.5);
  const a0 = -60 + rnd(k, 4) * 120;
  const a1 = -60 + rnd(k + 1, 4) * 120;
  const a = a0 + (a1 - a0) * u;
  return S(
    <g transform={`scale(${s})`} opacity={g}>
      <g transform={`translate(0,-260) rotate(${a})`}>
        <path d="M0,0 L520,-70 L520,70Z" fill={C.lemon} opacity={0.22} />
      </g>
      <path d="M-50,0 L-34,-220 L34,-220 L50,0Z" fill={C.paper} />
      <path d="M-50,0 L-34,-220 L-10,-220 L-18,0Z" fill={SHADE(C.paper)} />
      {[-60, -130].map((y, i) => <path key={i} d={`M${-46 + i * 5},${y} L${46 - i * 5},${y} L${44 - i * 5},${y - 26} L${-44 + i * 5},${y - 26}Z`} fill={C.flamingo} />)}
      <rect x={-30} y={-280} width={60} height={60} rx={8} fill={C.lemon} />
      <path d="M-40,-280 L0,-320 L40,-280Z" fill={C.flamingo} />
    </g>,
  );
});

// ------------------------------------------------------------------ data box
// A dusty cardboard box with tape reels and printouts. open 0..1 lifts the lid; label on the front.
registerElement('x005_box', (el, p, t, lt) => {
  const w = el.w ?? 420;
  const h = el.h ?? 260;
  const open = c01(kf(el.open, p, 0));
  const brown = '#C98A4B';
  return S(
    <g opacity={IN(el, lt, 0.5)}>
      <rect x={-w / 2 + 12} y={-h + 12} width={w} height={h} rx={10} fill={C.deep} opacity={0.5} />
      {open > 0.05 && (
        <g>
          <circle cx={-w * 0.18} cy={-h - 10 * open} r={44} fill={C.grid} stroke={C.paper} strokeWidth={5} />
          <circle cx={-w * 0.18} cy={-h - 10 * open} r={12} fill={C.paper} />
          <rect x={w * 0.02} y={-h - 60 * open} width={120} height={150} rx={6} fill={C.paper} transform={`rotate(${6 * open})`} />
        </g>
      )}
      <rect x={-w / 2} y={-h} width={w} height={h} rx={10} fill={brown} />
      <rect x={-w / 2} y={-h} width={w * 0.22} height={h} rx={10} fill={SHADE(brown)} />
      <g transform={`translate(${-w / 2},${-h}) rotate(${-70 * open})`}>
        <rect x={0} y={-18} width={w} height={26} rx={8} fill={mix(brown, C.paper, 0.15)} />
      </g>
      <rect x={-w * 0.34} y={-h * 0.62} width={w * 0.68} height={h * 0.34} rx={8} fill={C.paper} />
      <text x={0} y={-h * 0.4} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={el.size ?? 34} fill={C.ink}>{el.s ?? 'OHIO DATA'}</text>
      {Array.from({ length: 5 }, (_, i) => <circle key={i} cx={(rnd(i, 1) - 0.5) * w * 0.9} cy={-rnd(i, 2) * h} r={3} fill={C.paper} opacity={0.25 + 0.2 * Math.sin(t + i)} />)}
    </g>,
  );
});

// ------------------------------------------------------------------ star chart
// Simple Sagittarius "teapot" star chart (our own drawing). lines 0..1 draws the constellation, boxes 0..1
// shows the two candidate patches (south-east of the teapot, near a small group labelled Chi Sagittarii),
// shift 0..1 nudges the boxes to their 2025 positions; pick 0..1 rings one star (the Sun-like candidate).
const TEAPOT: [number, number][] = [[-260, 60], [-180, -20], [-100, 40], [-120, 140], [-240, 150], [-260, 60], [-100, 40], [-20, -40], [60, 20], [-100, 40]];
registerElement('x005_starchart', (el, p, t, lt) => {
  const s = (el.s ?? 100) / 100;
  const lines = c01(kf(el.lines, p, 1));
  const boxes = c01(kf(el.boxes, p, 0));
  const shift = c01(kf(el.shift, p, 0));
  const pick = c01(kf(el.pick, p, 0));
  const miss = c01(kf(el.miss, p, 0));
  const segs = TEAPOT.length - 1;
  const shown = lines * segs;
  const bx = 240 + shift * 26;
  const by = 160 + shift * 8;
  return S(
    <g transform={`scale(${s})`} opacity={IN(el, lt, 0.6)}>
      {Array.from({ length: 60 }, (_, i) => <circle key={i} cx={(rnd(i, 1) - 0.5) * 1100} cy={(rnd(i, 2) - 0.5) * 640} r={1.5 + rnd(i, 3) * 2} fill={C.paper} opacity={0.3 + 0.3 * Math.abs(Math.sin(t * 0.7 + i))} />)}
      {TEAPOT.slice(0, -1).map(([x, y], i) => {
        const f = c01(shown - i);
        if (f <= 0) return null;
        const [x2, y2] = TEAPOT[i + 1];
        return <line key={i} x1={x} y1={y} x2={x + (x2 - x) * f} y2={y + (y2 - y) * f} stroke={C.paper} strokeWidth={3} opacity={0.6} />;
      })}
      {TEAPOT.map(([x, y], i) => <circle key={i} cx={x} cy={y} r={7} fill={C.paper} />)}
      <text x={-140} y={240} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={40} fill={C.paper} opacity={lines}>Sagittarius</text>
      {[[150, 90], [172, 70], [160, 112]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={6} fill={C.lemon} opacity={0.8 * boxes} />)}
      <text x={160} y={44} textAnchor="middle" fontFamily={BODY} fontWeight={600} fontSize={26} fill={C.lemon} opacity={boxes}>Chi Sagittarii</text>
      {boxes > 0 && [0, 1].map((i) => (
        <g key={i} opacity={boxes}>
          <rect x={bx + i * 76 - 34} y={by - 60} width={68} height={120} rx={10} fill={C.lemon} fillOpacity={0.12} stroke={C.lemon} strokeWidth={4} strokeDasharray="10 8" />
          <text x={bx + i * 76} y={by + 14} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={40} fill={C.lemon}>?</text>
        </g>
      ))}
      {pick > 0 && <g opacity={pick}><circle cx={bx + 76} cy={by - 30} r={8} fill={C.paper} /><circle cx={bx + 76} cy={by - 30} r={26 + 4 * Math.sin(t * 4)} fill="none" stroke={C.lemon} strokeWidth={4} /></g>}
      {miss > 0 && <rect x={bx - 34 - 70} y={by - 64} width={68} height={128} rx={10} fill="none" stroke={C.paper} strokeWidth={4} strokeDasharray="6 10" opacity={0.7 * miss} />}
    </g>,
  );
});

// ------------------------------------------------------------------ small pieces
// Hydrogen atom: proton and electron; flip 0..1 drops the electron's spin (it flips) and sends a ripple.
registerElement('x005_atom', (el, p, t, lt) => {
  const flip = c01(kf(el.flip, p, 0));
  const ang = t * 80;
  return S(
    <g opacity={IN(el, lt, 0.5)}>
      <ellipse rx={150} ry={60} fill="none" stroke={C.paper} strokeWidth={3} opacity={0.35} transform="rotate(-20)" />
      <circle r={38} fill={C.aqua} /><circle cx={10} cy={-10} r={16} fill={mix(C.aqua, C.paper, 0.4)} />
      <g transform={`rotate(-20) translate(${150 * Math.cos((ang * Math.PI) / 180)},${60 * Math.sin((ang * Math.PI) / 180)})`}>
        <circle r={16} fill={C.paper} />
        <path d={`M0,-30 L${-10},-14 L10,-14Z`} fill={C.lemon} transform={`rotate(${flip * 180})`} />
      </g>
      {flip > 0 && flip < 1 && [0, 1, 2].map((i) => <circle key={i} r={60 + (flip * 3 - i * 0.4) * 160} fill="none" stroke={C.aqua} strokeWidth={6} opacity={c01(1 - flip) * c01(flip * 3 - i * 0.4)} />)}
    </g>,
  );
});

// One tall tower that rises out of a city (the meeting point). rise 0..1.
registerElement('x005_tower', (el, p, t, lt) => {
  const rise = c01(kf(el.rise, p, 0));
  const h = (el.h ?? 520) * ez(rise);
  return S(
    <g>
      <rect x={-40} y={-h} width={80} height={h} rx={8} fill={C.aqua} />
      <rect x={-40} y={-h} width={26} height={h} rx={8} fill={SHADE(C.aqua)} />
      {rise > 0.9 && <circle cx={0} cy={-h - 20} r={14 + 6 * Math.sin(t * 4)} fill={C.lemon} />}
    </g>,
  );
});

// A plane that crosses (fly 0..1 from left to right across span).
registerElement('x005_plane', (el, p, t, lt) => {
  const f = kf(el.fly, p, 0.5);
  const span = el.span ?? 900;
  const s = (el.s ?? 100) / 100;
  return S(
    <g transform={`translate(${(f - 0.5) * span},${Math.sin(t * 2) * 6}) scale(${s})`} opacity={IN(el, lt, 0.4)}>
      <path d="M-60,0 L48,-7 Q66,0 48,7 Z" fill={C.paper} />
      <path d="M-8,-3 L-30,-46 L-14,-46 L20,-3Z" fill={C.paper} /><path d="M-8,3 L-30,46 L-14,46 L20,3Z" fill={SHADE(C.paper)} />
      <path d="M-54,0 L-66,-22 L-54,-22 L-42,0Z" fill={C.paper} />
    </g>,
  );
});

// A fuzzy comet (head + tail) drifting; s = size.
registerElement('x005_comet', (el, p, t, lt) => {
  const s = (el.s ?? 100) / 100;
  return S(
    <g transform={`scale(${s}) rotate(${el.rot ?? -20})`} opacity={IN(el, lt, 0.6)}>
      {Array.from({ length: 10 }, (_, i) => <circle key={i} cx={-i * 26} cy={Math.sin(t * 2 + i) * 3} r={44 - i * 3.6} fill={C.aqua} opacity={0.16} />)}
      <circle r={70} fill={C.aqua} opacity={0.15} />
      <circle r={22} fill={C.paper} />
    </g>,
  );
});

// A tumbling piece of space junk that a radio wave bounces off.
registerElement('x005_junk', (el, p, t, lt) => (
  S(<g transform={`rotate(${t * 40}) scale(${(el.s ?? 100) / 100})`} opacity={IN(el, lt, 0.5)}>
    <rect x={-30} y={-18} width={60} height={36} rx={4} fill="#9AA6C8" /><rect x={-30} y={-18} width={20} height={36} rx={4} fill={SHADE('#9AA6C8')} />
    <rect x={30} y={-6} width={40} height={12} fill={C.cobalt} /><line x1={-30} y1={0} x2={-60} y2={-20} stroke={C.paper} strokeWidth={4} />
  </g>)
));

// A door left ajar with light spilling out; s = label.
registerElement('x005_door', (el, p, t, lt) => {
  const open = c01(kf(el.open, p, 0.25));
  return S(
    <g opacity={IN(el, lt, 0.5)}>
      <path d={`M-70,0 L${-70 + 140 * (1 - open * 0.6)},0 L${-70 + 140 * (1 - open * 0.6)},-260 L-70,-260Z`} fill={C.lemon} opacity={0.35} />
      <rect x={-80} y={-270} width={160} height={270} rx={6} fill="none" stroke={C.paper} strokeWidth={6} />
      <g transform={`translate(-70,0) scale(${1 - open * 0.6},1)`}>
        <rect x={0} y={-260} width={140} height={260} rx={4} fill={C.grape} /><circle cx={118} cy={-130} r={8} fill={C.lemon} />
      </g>
      <text y={50} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={36} fill={C.paper}>{el.s ?? ''}</text>
    </g>,
  );
});

// A golf flag on grass (Big Ear's site today).
registerElement('x005_flag', (el, p, t, lt) => (
  S(<g opacity={IN(el, lt, 0.6)}>
    <ellipse cx={0} cy={0} rx={300} ry={30} fill={mix(C.aqua, C.deep, 0.45)} />
    <rect x={-4} y={-200} width={8} height={200} fill={C.paper} />
    <path d={`M4,-200 L${90 + Math.sin(t * 3) * 6},-176 L4,-152Z`} fill={C.red} />
    <ellipse cx={0} cy={0} rx={16} ry={5} fill={C.deep} />
  </g>)
));

// A long glowing "river" of tiny signal marks (the archive): marks flow from left to right; ring 0..1
// circles one mark far down the river in Flamingo with a "?".
registerElement('x005_river', (el, p, t, lt) => {
  const w = el.w ?? 1500;
  const ring = c01(kf(el.ring, p, 0));
  const g = IN(el, lt, 0.8);
  return S(
    <g opacity={g}>
      <path d={`M${-w / 2},40 C${-w / 4},-60 ${w / 4},120 ${w / 2},0`} fill="none" stroke={C.lemon} strokeWidth={90} opacity={0.08} strokeLinecap="round" />
      {Array.from({ length: 140 }, (_, i) => {
        const f = (rnd(i, 1) + t * 0.01) % 1;
        const x = -w / 2 + f * w;
        const yb = 40 * (1 - f) * (1 - f) * (1 - f) + 3 * (1 - f) * (1 - f) * f * -60 + 3 * (1 - f) * f * f * 120;
        const y = yb + (rnd(i, 2) - 0.5) * 70;
        return <rect key={i} x={x} y={y} width={4} height={10 + rnd(i, 3) * 14} rx={2} fill={rnd(i, 4) < 0.12 ? C.lemon : C.paper} opacity={0.3 + 0.4 * rnd(i, 5)} />;
      })}
      {ring > 0 && <g transform={`translate(${w * 0.36},10)`} opacity={ring}><ellipse rx={46} ry={34} fill="none" stroke={C.flamingo} strokeWidth={6} strokeDasharray={`${260 * ring} 400`} /><text x={60} y={-30} fontFamily={FONT} fontWeight={600} fontSize={52} fill={C.flamingo}>?</text></g>}
    </g>,
  );
});

// A big "probably not" bar: f = fill 0..1 of "Probably not"; the rest stays as a thin sliver.
registerElement('x005_verdict', (el, p, t, lt) => {
  const w = el.w ?? 1100;
  const f = c01(kf(el.f, p, 0));
  const sl = c01(kf(el.sliver, p, 0));
  return S(
    <g opacity={IN(el, lt, 0.5)}>
      <rect x={-w / 2} y={-50} width={w} height={100} rx={50} fill={C.grid} stroke={C.paper} strokeWidth={4} strokeOpacity={0.4} />
      <rect x={-w / 2} y={-50} width={Math.max(1, w * 0.9 * f)} height={100} rx={Math.min(50, w * 0.45 * f)} fill={C.aqua} opacity={c01(f * 8)} />
      {f > 0.3 && <text x={-w / 2 + 40} y={16} fontFamily={FONT} fontWeight={600} fontSize={48} fill={C.ink} opacity={c01((f - 0.3) * 3)}>Probably Not Aliens</text>}
      {sl > 0 && <g opacity={sl}><rect x={w / 2 - w * 0.1 + 6} y={-50} width={w * 0.1 - 6} height={100} rx={30} fill={C.lemon} />
        <text x={w / 2 - w * 0.05} y={110} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={34} fill={C.lemon}>Not Ruled Out</text></g>}
    </g>,
  );
});

export const _keep = [C, col];

// ------------------------------------------------------------------ toy antenna headband (costume)
// Worn by Stella (the Believer): ch('stella', ..., wear=[{t:'x005_headband', at:'head', dy:-30}]).
// A thin band with two springy stalks topped by Lemon balls that wobble on their springs.
// In the character's view box units (the head anchor is the origin).
registerElement('x005_headband', (el, p, t) => {
  // on (keyframes 0..1): the headband is put on (it drops onto the head and settles); 1 = worn
  const on = el.on === undefined ? 1 : c01(kf(el.on, p, 1));
  if (on <= 0) return null;
  const s = (el.s ?? 1) * (0.6 + 0.4 * ez(on));
  const wob = (k: number) => Math.sin(t * 5.2 + k * 1.7) * 7 + Math.sin(t * 2.1 + k) * 4;
  const stalk = (side: number) => {
    const bx = side * 26;
    const tipx = side * 62 + wob(side);
    const tipy = -92 + Math.abs(wob(side + 3)) * 0.4;
    const mx = (bx + tipx) / 2 + side * 10;
    const my = (tipy - 6) / 2;
    // a spring: zig-zag along the stalk
    const pts: string[] = [];
    for (let i = 0; i <= 12; i++) {
      const u = i / 12;
      const x = (1 - u) * (1 - u) * bx + 2 * (1 - u) * u * mx + u * u * tipx;
      const y = (1 - u) * (1 - u) * -6 + 2 * (1 - u) * u * my + u * u * tipy;
      const z = i % 2 ? 6 : -6;
      pts.push(`${(x + z * 0.8).toFixed(1)},${(y + z * 0.3).toFixed(1)}`);
    }
    return (
      <g key={side}>
        <polyline points={pts.join(' ')} fill="none" stroke={C.paper} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" />
        <circle cx={tipx} cy={tipy} r={17} fill={C.lemon} />
        <circle cx={tipx + 5} cy={tipy - 6} r={6} fill={C.paper} opacity={0.8} />
      </g>
    );
  };
  return S(
    <g transform={`translate(0,${-60 * (1 - ez(on))}) scale(${s})`} opacity={ez(on)}>
      <path d="M-40,2 Q0,-22 40,2" fill="none" stroke={C.grape} strokeWidth={11} strokeLinecap="round" />
      {stalk(-1)}
      {stalk(1)}
    </g>,
  );
});
