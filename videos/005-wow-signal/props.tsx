// Video 005's own props (the Wow! signal). Each is registered as x005_<name>.
// Rules: flat shapes, palette colours only, light from the top right, no faces on props,
// no blur, every value that acts out an idea is keyframed (kf) so it lands on the narrator's word.
// el = element (x, y, opacity, at, until handled by the engine), p = scene progress 0..1,
// t = video seconds, lt = seconds since the element appeared, sec = scene length in seconds.
import '../../shared/engine/skies';
import React from 'react';
import { registerElement } from '../../shared/engine/registry';
import { kf } from '../../shared/engine/kf';
import { C, col } from '../../shared/brand/palette';
import { S, c01, ez, rnd, mix } from '../../shared/engine/props';

// Fade-in on first appearance only: a copy carried over from the previous scene sets built: true (no second fade).
const IN = (_el: any, _lt: number, _d: number) => 1; // the engine fades things in and out
const SHADE = (c: string) => mix(c, C.deep, 0.3);
const FONT = 'Fredoka';
const BODY = 'Inter';

// ------------------------------------------------------------------ printout
// A dot-matrix paper strip with tractor holes. Rows of 1, 2 and blanks scroll up (scroll = rows moved).
// The Wow column lights up letter by letter (reveal 0..6), a Flamingo pen circle draws round it (circle 0..1)
// and "Wow!" is written in the margin (wow 0..1). rows = visible rows.
const WOW = ['6', 'E', 'Q', 'U', 'J', '5'];
registerElement('x005_printout', (el, p, t, lt) => {
  const w = kf(el.w, p, 520) as number;
  const h = kf(el.h, p, 760) as number;
  const rows = kf(el.rows, p, 16) as number;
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
      const k = rr - ((el.end ?? 15) + wowRow); // the signal sits on a fixed row of the strip and scrolls in with it
      if (el.sig && c > wc && k >= 0 && k <= 5) continue; // room for the handwritten word
      if (c === wc && k >= 0 && k < 6 && el.sig) {
        ch = String(1 + Math.floor(3 * rnd(k, 9)));
        const on = c01(reveal - k);
        if (on > 0) { ch = WOW[k]; fill = mix(C.ink, '#B8860B', on); op = 0.75 + 0.25 * on; }
      }
      if (ch !== ' ') cells.push(<text key={`${r}-${c}`} x={x0 + c * cw + cw / 2} y={y} textAnchor="middle" fontFamily={BODY} fontWeight={600} fontSize={rh * 0.84} fill={fill} opacity={op}>{ch}</text>);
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

// ------------------------------------------------------------------ sky window (beam)
// A rounded window onto the sky. Stars drift right to left (drift = px per second). horns 1 or 2 windows
// side by side. src = keyframed x of a Lemon source (in window px, 0 = centre; null = none). on1/on2 =
// how strongly each horn's meter lights (0..1). label shows "Horn 1"/"Horn 2" when horns = 2.
registerElement('x005_sky', (el, p, t, lt) => {
  const w = kf(el.w, p, 520) as number;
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
        <radialGradient id={id + 'm'}><stop offset={0} stopColor="#B9A8F4" stopOpacity={0.3} /><stop offset={1} stopColor="#8E9BE8" stopOpacity={0} /></radialGradient><linearGradient id={id + 'g'} x1={0} y1={0} x2={0.4} y2={1}><stop offset={0} stopColor="#131C52" /><stop offset={0.55} stopColor="#2A2F7C" /><stop offset={1} stopColor="#1A4A72" /></linearGradient>
        <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={34} fill={`url(#${id}g)`} />
        <g clipPath={`url(#${id})`}>
          {Array.from({ length: 9 }, (_, k) => { // a band of soft light that slides past with the stars
            const span = w + 900, xx = ((k * span / 9 - t * drift * 0.7 - i * 137) % span + span) % span - span / 2;
            return <ellipse key={'m' + k} cx={xx} cy={h * 0.22 * Math.sin(k * 1.9)} rx={300} ry={h * 0.32} fill={`url(#${id}m)`} opacity={k % 3 ? 0.8 : 1} transform={`rotate(-14 ${xx} 0)`} />;
          })}
          {Array.from({ length: 60 }, (_, k) => {
            const span = w + 200;
            const xx = ((rnd(k, 3) * span - t * drift - i * 137) % span + span) % span - span / 2;
            const yy = (rnd(k, 5) - 0.5) * h;
            return <circle key={k} cx={xx} cy={yy} r={1.4 + 3.4 * rnd(k, 9) * rnd(k, 11)} fill={k % 7 === 0 ? '#FFE3A0' : k % 5 === 0 ? '#BFD4FF' : C.paper} opacity={0.35 + 0.5 * Math.abs(Math.sin(t * (0.6 + rnd(k, 2)) + k))} />;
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
        {horns === 2 && <rect x={-w * 0.3} y={h / 2 + 26} width={w * 0.6} height={22} rx={11} fill="#2F3A78" />}
        {horns === 2 && <rect x={-w * 0.3} y={h / 2 + 26} width={Math.max(22, w * 0.6 * on)} height={22} rx={11} fill={on > 0.02 ? C.lemon : '#2F3A78'} />}
        {horns === 2 && <text x={0} y={-h / 2 - 24} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={40} fill={C.paper}>{`Ear ${i + 1}`}</text>}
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
  // a smooth curve through the points (Catmull-Rom), drawn as far as n points
  const at = (q: number, H: (v: number) => number): [number, number] => {
    const i = Math.max(0, Math.min(vals.length - 2, Math.floor(q))), u = q - i, g = (j: number) => vals[Math.max(0, Math.min(vals.length - 1, j))];
    const v = 0.5 * (2 * g(i) + (g(i + 1) - g(i - 1)) * u + (2 * g(i - 1) - 5 * g(i) + 4 * g(i + 1) - g(i + 2)) * u * u + (3 * g(i) - g(i - 1) - 3 * g(i + 1) + g(i + 2)) * u * u * u);
    return [X(0) + (X(1) - X(0)) * q, H(v)];
  };
  const smooth = (to: number, H: (v: number) => number) => Array.from({ length: 121 }, (_, i) => at((to * i) / 120, H)).map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`);
  const pts: string[] = n > 1 ? smooth(Math.min(vals.length - 1, n - 1), Y) : [];
  // beam curve: a smooth bump that peaks between U and J, the shape a fixed point makes crossing the beam
  const bpts: string[] = [];
  for (let i = 0; i <= 80 * beam; i++) {
    const f = i / 80;
    const xx = -w / 2 + 60 + f * (w - 80);
    const v = 31 * Math.exp(-Math.pow((f - 0.53) / 0.31, 2));
    bpts.push(`${xx},${Yg(v)}`);
  }
  return S(
    <g opacity={g}>
      <line x1={-w / 2 + 40} y1={h / 2 - 40} x2={w / 2} y2={h / 2 - 40} stroke={C.paper} strokeWidth={4} strokeLinecap="round" />
      <line x1={-w / 2 + 40} y1={h / 2 - 40} x2={-w / 2 + 40} y2={-h / 2} stroke={C.paper} strokeWidth={4} strokeLinecap="round" />
      <text x={w / 2} y={h / 2 + 8} textAnchor="end" fontFamily={BODY} fontWeight={500} fontSize={30} fill={C.paper} opacity={0.8}>{el.xlab ?? '72 seconds'}</text>
      <text x={-w / 2 + 52} y={-h / 2 + 10} fontFamily={BODY} fontWeight={500} fontSize={30} fill={C.paper} opacity={0.8}>{el.ylab ?? 'Louder'}</text>
      {ghost > 0 && <polyline points={smooth(vals.length - 1, (v) => h / 2 - 40 - (v / max) * (h - 90) * 0.24).join(' ')} fill="none" stroke={C.paper} strokeWidth={5} strokeDasharray="10 10" opacity={0.45 * ghost} />}
      {bpts.length > 1 && <polyline points={bpts.join(' ')} fill="none" stroke={C.aqua} strokeWidth={6} strokeDasharray="16 12" strokeLinecap="round" />}
      {pts.length > 1 && <polyline points={pts.join(' ')} fill="none" stroke={C.lemon} strokeWidth={8} strokeLinejoin="round" strokeLinecap="round" />}
      {vals.map((v, i) => {
        const o = c01((n - i) * 4);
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
      {band > 0 && <text x={bx} y={120} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={46} fill={C.aqua} opacity={band}>{el.lab ?? 'Hydrogen'}</text>}
      {fence > 0 && (
        <g opacity={fence}>
          {Array.from({ length: 7 }, (_, i) => <rect key={i} x={bx - 120 + i * 40 - 6} y={-10 + (1 - fence) * 40} width={12} height={70} rx={6} fill={C.tangerine} />)}
          <rect x={bx - 126} y={10 + (1 - fence) * 40} width={252} height={12} rx={6} fill={C.tangerine} />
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
      {open > 0.05 && (
        <g>
          <circle cx={-w * 0.18} cy={-h - 10 * open} r={44} fill={C.grid} stroke={C.paper} strokeWidth={5} />
          <circle cx={-w * 0.18} cy={-h - 10 * open} r={12} fill={C.paper} />
          <rect x={w * 0.02} y={-h - 60 * open} width={120} height={150} rx={6} fill={C.paper} transform={`rotate(${6 * open})`} />
        </g>
      )}
      <rect x={-w / 2} y={-h} width={w} height={h} rx={10} fill={brown} />
      <rect x={-w / 2} y={-h} width={w * 0.22} height={h} rx={10} fill={SHADE(brown)} />
      {[-1, 1].map((s) => <g key={s} transform={`translate(${s * w / 2},${-h}) scale(${-s},1) rotate(${-206 * open})`}><rect x={0} y={-14} width={w * 0.34} height={18} rx={7} fill={mix(brown, C.paper, 0.18)} /></g>)}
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
      {[-1, 1].map((half) => <React.Fragment key={half}>
        {half === 1 && <g><circle r={44} fill={C.aqua} /><circle cx={12} cy={-12} r={18} fill={mix(C.aqua, C.paper, 0.45)} /></g>}
        {(Math.sin((ang * Math.PI) / 180) >= 0 ? 1 : -1) === half && <g transform={`rotate(-20) translate(${150 * Math.cos((ang * Math.PI) / 180)},${60 * Math.sin((ang * Math.PI) / 180)})`}><circle r={18} fill={C.lemon} /><circle cx={5} cy={-5} r={6} fill={C.paper} /></g>}
      </React.Fragment>)}
      {flip > 0 && flip < 1 && [0, 1, 2].map((i) => <circle key={i} r={60 + (flip * 3 - i * 0.4) * 160} fill="none" stroke={C.aqua} strokeWidth={6} opacity={c01(1 - flip) * c01(flip * 3 - i * 0.4)} />)}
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
      <rect x={-70} y={-260} width={140} height={260} fill={C.lemon} opacity={0.9 * c01(open * 4)} />
      {open > 0.05 && Array.from({ length: 5 }, (_, i) => <circle key={i} cx={52 - 14 * (i % 2)} cy={-40 - 44 * i + 5 * Math.sin(t * 2 + i)} r={5} fill={C.paper} opacity={c01(open * 3)} />)}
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

// ================================================================== places (full frame, drawn round the frame centre)
const TAU = Math.PI * 2;
const line = (n: number, f: (i: number) => [number, number]) => Array.from({ length: n }, (_, i) => f(i)).map(([x, y], i) => `${i ? 'L' : 'M'}${x.toFixed(1)},${y.toFixed(1)}`).join('');

// Ohio at night: a deep sky with the Milky Way, far trees, a grass field the cast stands on (y = 900 and below).
registerElement('x005_night', (el, p, t) => {
  const tops = (x: number) => 340 - 16 * Math.abs(Math.sin(x * 0.021 + 1)) - 12 * Math.abs(Math.sin(x * 0.047)) - 8 * Math.sin(x * 0.006);
  return S(
    <g>
      <defs>
        <linearGradient id="n5sky" x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor="#0B1130" /><stop offset={0.55} stopColor="#17235A" /><stop offset={0.82} stopColor="#2B3F86" /></linearGradient>
        <radialGradient id="n5mw"><stop offset={0} stopColor="#8E9BE8" stopOpacity={0.2} /><stop offset={1} stopColor="#8E9BE8" stopOpacity={0} /></radialGradient>
      </defs>
      <rect x={-1100} y={-640} width={2200} height={1280} fill="url(#n5sky)" />
      <g transform={`rotate(${-24 + t * 0.05})`}>
        {Array.from({ length: 7 }, (_, i) => <ellipse key={i} cx={-900 + i * 300} cy={-120 + 40 * Math.sin(i * 1.7)} rx={330} ry={120 + 30 * Math.sin(i * 2.3)} fill="url(#n5mw)" />)}
      </g>
      {Array.from({ length: 150 }, (_, i) => {
        const x = -1080 + 2160 * rnd(i, 61), y = -620 + 900 * rnd(i, 62);
        return <circle key={i} cx={x} cy={y} r={1 + 2.2 * rnd(i, 63) * rnd(i, 64)} fill={C.paper} opacity={0.35 + 0.45 * Math.abs(Math.sin(t * (0.4 + 0.5 * rnd(i, 65)) + i))} />;
      })}
      <path d={`M-1100,640 ${line(111, (i) => [-1100 + i * 20, tops(-1100 + i * 20)]).replace('M', 'L')} L1100,640Z`} fill="#152A55" />
      <path d={`M-1100,640 ${line(56, (i) => [-1100 + i * 40, 362 + 6 * Math.sin((-1100 + i * 40) * 0.008)]).replace('M', 'L')} L1100,640Z`} fill="#1F5A5A" />
      <path d={`M-1100,640 ${line(56, (i) => [-1100 + i * 40, 470 + 10 * Math.sin((-1100 + i * 40) * 0.006 + 2)]).replace('M', 'L')} L1100,640Z`} fill="#184A4E" />
      {Array.from({ length: 52 }, (_, i) => {
        const x = -960 + i * 37 + 20 * rnd(i, 66), y = 392 + 140 * rnd(i, 67), s = 9 + 8 * rnd(i, 68), b = 4 * Math.sin(t * 1.2 + x * 0.01);
        return <path key={i} d={`M${x - 5},${y} q${b * 0.3},${-s} ${b - 3},${-s * 1.5} M${x},${y} q0,${-s} ${b * 0.6},${-s * 1.9} M${x + 5},${y} q${b * 0.3},${-s} ${b + 5},${-s * 1.4}`} fill="none" stroke="#3E8A7C" strokeWidth={3} strokeLinecap="round" opacity={0.65} />;
      })}
      {Array.from({ length: 9 }, (_, i) => <circle key={i} cx={-820 + i * 205 + 40 * Math.sin(t * 0.4 + i * 2)} cy={330 + 60 * rnd(i, 69) + 18 * Math.sin(t * 0.7 + i)} r={4} fill={C.lemon} opacity={0.25 + 0.55 * Math.max(0, Math.sin(t * 1.4 + i * 1.9))} />)}
    </g>,
  );
});

// The 1977 office: wall, night window, shelves, a big computer with turning tape reels, a lamp. Floor from y = 905.
registerElement('x005_room', (el, p, t) => {
  const reel = (x: number, y: number, r: number, sp: number) => (
    <g key={x + ',' + y} transform={`translate(${x},${y}) rotate(${t * sp})`}>
      <circle r={r} fill="#E9E2D2" /><circle r={r * 0.8} fill="#4B4468" /><circle r={r * 0.34} fill="#E9E2D2" />
      {[0, 120, 240].map((a) => <circle key={a} cx={r * 0.57} cy={0} r={r * 0.16} fill="#E9E2D2" transform={`rotate(${a})`} />)}
    </g>
  );
  return S(
    <g>
      <defs>
        <linearGradient id="r5wall" x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor="#2A2450" /><stop offset={1} stopColor="#3D3468" /></linearGradient>
        <radialGradient id="r5lamp"><stop offset={0} stopColor={C.lemon} stopOpacity={0.3} /><stop offset={1} stopColor={C.lemon} stopOpacity={0} /></radialGradient>
      </defs>
      <rect x={-1100} y={-640} width={2200} height={1010} fill="url(#r5wall)" />
      <rect x={-1100} y={365} width={2200} height={280} fill="#5A3F3A" />
      {Array.from({ length: 6 }, (_, i) => <line key={i} x1={-1100} x2={1100} y1={398 + i * 40} y2={398 + i * 40} stroke="#4A332F" strokeWidth={4} />)}
      <rect x={-1100} y={349} width={2200} height={18} fill="#241E45" />
      {/* window onto the night */}
      <g transform="translate(-640,-190)">
        <rect x={-150} y={-130} width={300} height={260} rx={10} fill="#0E1640" stroke="#6A5E9C" strokeWidth={14} />
        {Array.from({ length: 16 }, (_, i) => <circle key={i} cx={-130 + 260 * rnd(i, 71)} cy={-110 + 220 * rnd(i, 72)} r={1.5 + 2 * rnd(i, 73)} fill={C.paper} opacity={0.4 + 0.5 * Math.abs(Math.sin(t * 0.8 + i))} />)}
        <line x1={0} x2={0} y1={-130} y2={130} stroke="#6A5E9C" strokeWidth={8} /><line x1={-150} x2={150} y1={0} y2={0} stroke="#6A5E9C" strokeWidth={8} />
      </g>
      {/* the computer */}
      <g transform="translate(700,60)">
        <rect x={-190} y={-330} width={380} height={630} rx={16} fill="#6C7FB8" /><rect x={-190} y={-330} width={34} height={630} rx={14} fill="#566799" />
        <rect x={-140} y={-300} width={310} height={210} rx={12} fill="#2B2F55" />
        {reel(-66, -196, 62, 50)}{reel(94, -196, 62, 50)}
        <path d="M-66,-134 Q14,-96 94,-134" fill="none" stroke="#C9B48A" strokeWidth={5} />
        {Array.from({ length: 24 }, (_, i) => <circle key={i} cx={-122 + (i % 8) * 38} cy={-50 + Math.floor(i / 8) * 34} r={9} fill={[C.lemon, C.aqua, C.tangerine][i % 3]} opacity={0.25 + 0.75 * (Math.sin(t * (1.5 + 2 * rnd(i, 74)) + i * 2) > 0.1 ? 1 : 0.1)} />)}
        <rect x={-140} y={80} width={310} height={170} rx={10} fill="#566799" />{[0, 1, 2, 3].map((i) => <rect key={i} x={-110} y={104 + i * 34} width={250} height={10} rx={5} fill="#40507E" />)}
      </g>
      {/* lamp */}
      <g transform="translate(-350,-540)">
        <line x1={0} y1={-100} x2={0} y2={90} stroke="#241E45" strokeWidth={8} /><path d="M-70,150 L-34,90 L34,90 L70,150Z" fill={C.tangerine} /><ellipse cy={150} rx={70} ry={12} fill={C.lemon} />
        <circle cy={170} r={620} fill="url(#r5lamp)" opacity={0.9 + 0.05 * Math.sin(t * 2)} />
      </g>
    </g>,
  );
});

// A city at night. Streets at y = 905 where the cast stands. tower 0..1 raises one glowing tower in the middle.
registerElement('x005_city', (el, p, t) => {
  const k = ez(c01(kf(el.tower, p, 0))), H = 590 * k;
  const row = (n: number, y: number, h0: number, h1: number, col1: string, sd: number, op: number) => Array.from({ length: n }, (_, i) => {
    const w = 2200 / n, x = -1100 + i * w, h = h0 + (h1 - h0) * rnd(i, sd);
    return (
      <g key={sd + '-' + i}>
        <rect x={x + 2} y={y - h} width={w - 6} height={h + 40} fill={col1} />
        {i % 3 === 0 && <rect x={x + w / 2 - 3} y={y - h - 34} width={6} height={36} fill={col1} />}
        {Array.from({ length: Math.floor(h / 42) * 3 }, (_, j) => rnd(i * 40 + j, sd + 1) > 0.45 && <rect key={j} x={x + 16 + (j % 3) * ((w - 34) / 3)} y={y - h + 18 + Math.floor(j / 3) * 42} width={(w - 60) / 3} height={20} rx={3} fill={C.lemon} opacity={op * (0.4 + 0.6 * (Math.sin(t * 0.3 * (1 + rnd(j, i)) + i * 3 + j) > -0.6 ? 1 : 0.2))} />)}
      </g>
    );
  });
  return S(
    <g>
      <defs><linearGradient id="c5sky" x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor="#10173C" /><stop offset={0.85} stopColor="#3A3E86" /></linearGradient>
        <linearGradient id="c5t" x1={0} y1={0} x2={1} y2={0}><stop offset={0} stopColor="#1C8F80" /><stop offset={0.5} stopColor={C.aqua} /><stop offset={1} stopColor="#8CF0DF" /></linearGradient></defs>
      <rect x={-1100} y={-640} width={2200} height={1280} fill="url(#c5sky)" />
      {Array.from({ length: 60 }, (_, i) => <circle key={i} cx={-1080 + 2160 * rnd(i, 81)} cy={-620 + 500 * rnd(i, 82)} r={1 + 1.8 * rnd(i, 83)} fill={C.paper} opacity={0.4 + 0.3 * Math.sin(t + i)} />)}
      {row(20, 360, 190, 480, '#28327A', 84, 0.35)}
      {k > 0 && <g>
        <circle cx={0} cy={350 - H} r={78 + 8 * Math.sin(t * 3)} fill={C.lemon} opacity={0.16 * k} />
        <path d={`M-62,360 L-40,${360 - H * 0.86} L40,${360 - H * 0.86} L62,360Z`} fill="url(#c5t)" />
        <path d={`M-40,${360 - H * 0.86} L0,${360 - H} L40,${360 - H * 0.86}Z`} fill="#8CF0DF" />
        {Array.from({ length: 9 }, (_, i) => <rect key={i} x={-26} y={360 - H * (0.12 + i * 0.08)} width={52} height={Math.max(1, 12 * k)} rx={4} fill="#0F5B55" opacity={0.6} />)}
        <circle cx={0} cy={350 - H} r={15 + 4 * Math.sin(t * 5)} fill={C.lemon} />
      </g>}
      {row(13, 366, 90, 250, '#1A2152', 86, 0.6)}
      <rect x={-1100} y={362} width={2200} height={290} fill="#2A2F5E" /><rect x={-1100} y={362} width={2200} height={12} fill="#474E8C" />
      {Array.from({ length: 13 }, (_, i) => <rect key={i} x={-1060 + i * 170} y={500} width={90} height={10} rx={5} fill={C.paper} opacity={0.3} />)}
    </g>,
  );
});

// The police line-up wall: height lines and a floor.
registerElement('x005_lineup', (el, p, t) => S(
  <g>
    <defs><linearGradient id="l5" x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor="#26305F" /><stop offset={1} stopColor="#33407A" /></linearGradient></defs>
    <rect x={-1100} y={-640} width={2200} height={1010} fill="url(#l5)" />
    {Array.from({ length: 9 }, (_, i) => <line key={i} x1={-1100} x2={1100} y1={-300 + i * 78} y2={-300 + i * 78} stroke={C.paper} strokeWidth={i % 2 ? 2 : 4} opacity={0.12} />)}
    <rect x={-1100} y={365} width={2200} height={290} fill="#1E2650" /><rect x={-1100} y={360} width={2200} height={10} fill="#4A5797" />
  </g>,
));

// ================================================================== Big Ear, seen from the side and a little from above.
// Origin = middle of its front edge on the ground. A metal floor; on the right the flat reflector leaning back towards the
// sky; on the left the curved wall; near the middle right the receiver with its two horns.
// wave 0..1: a radio wave comes down, bounces off the flat reflector, crosses to the curved wall, and back into the receiver.
registerElement('x005_bigear', (el, p, t) => {
  const s = kf(el.s, p, 100) / 100, wave = c01(kf(el.wave, p, 0));
  const way: [number, number][] = [[120, -640], [536, -190], [-590, -170], [318, -112]];
  const L = way.slice(1).map(([x, y], i) => Math.hypot(x - way[i][0], y - way[i][1])), sum = L.reduce((a, b) => a + b, 0);
  const at = (d: number): [number, number] => { let k = 0; while (k < L.length - 1 && d > L[k]) { d -= L[k]; k++; } const u = Math.min(1, d / L[k]); return [way[k][0] + (way[k + 1][0] - way[k][0]) * u, way[k][1] + (way[k + 1][1] - way[k][1]) * u]; };
  const head = wave * sum, tail = Math.max(0, head - 900);
  const q = (u: number, v: number): [number, number] => [420 + 100 * u + 130 * v, -110 * u - 260 * v]; // the flat reflector: u = into the depth, v = up
  const c = (u: number, v: number): [number, number] => { const x = -600 + 80 * u - 46 * Math.sin(u * Math.PI); return [x, -110 * u - 250 * v]; };
  const P = (a: [number, number][]) => a.map(([x, y], i) => `${i ? 'L' : 'M'}${x},${y}`).join('') + 'Z';
  const cu = Array.from({ length: 13 }, (_, i) => i / 12);
  return S(
    <g transform={`scale(${s})`}>
      {/* metal floor */}
      <path d="M-600,0 L420,0 L520,-110 L-520,-110Z" fill="#7F8DBC" /><path d="M-600,0 L420,0 L420,12 L-600,12Z" fill="#4C588A" />
      {Array.from({ length: 13 }, (_, i) => <line key={i} x1={-600 + i * 85} y1={0} x2={-520 + i * 86.6} y2={-110} stroke="#5D6A9C" strokeWidth={3} />)}
      {[0.33, 0.66].map((u) => <line key={u} x1={-600 + 80 * u} y1={-110 * u} x2={420 + 100 * u} y2={-110 * u} stroke="#5D6A9C" strokeWidth={3} />)}
      {/* curved wall */}
      <path d={P([...cu.map((u) => c(u, 0)), ...cu.slice().reverse().map((u) => c(u, 1))])} fill="#A9B5DE" />
      <path d={P([...cu.slice(0, 7).map((u) => c(u, 0)), ...cu.slice(0, 7).reverse().map((u) => c(u, 1))])} fill="#8E9BCB" />
      {cu.map((u) => <line key={u} x1={c(u, 0)[0]} y1={c(u, 0)[1]} x2={c(u, 1)[0]} y2={c(u, 1)[1]} stroke="#6E7BAE" strokeWidth={3} />)}
      {[0.25, 0.5, 0.75].map((v) => <polyline key={v} points={cu.map((u) => c(u, v).join(',')).join(' ')} fill="none" stroke="#6E7BAE" strokeWidth={2.5} />)}
      <polyline points={cu.map((u) => c(u, 1).join(',')).join(' ')} fill="none" stroke={C.paper} strokeWidth={6} strokeLinecap="round" />
      {/* struts and the flat reflector */}
      {[0, 1].map((u) => <g key={u}><line x1={q(u, 0.95)[0]} y1={q(u, 0.95)[1]} x2={q(u, 0)[0] + 230} y2={q(u, 0)[1]} stroke="#4C588A" strokeWidth={10} /><line x1={q(u, 0.5)[0]} y1={q(u, 0.5)[1]} x2={q(u, 0)[0] + 230} y2={q(u, 0)[1]} stroke="#4C588A" strokeWidth={7} /></g>)}
      <path d={P([q(0, 0), q(1, 0), q(1, 1), q(0, 1)])} fill="#C3CCEB" />
      {Array.from({ length: 6 }, (_, i) => <line key={i} x1={q(i / 5, 0)[0]} y1={q(i / 5, 0)[1]} x2={q(i / 5, 1)[0]} y2={q(i / 5, 1)[1]} stroke="#7F8DBC" strokeWidth={3} />)}
      {Array.from({ length: 7 }, (_, i) => <line key={i} x1={q(0, i / 6)[0]} y1={q(0, i / 6)[1]} x2={q(1, i / 6)[0]} y2={q(1, i / 6)[1]} stroke="#7F8DBC" strokeWidth={3} />)}
      <path d={P([q(0, 1), q(1, 1), q(1, 0.97), q(0, 0.97)])} fill={C.paper} />
      {/* receiver hut with its two horns */}
      <g transform="translate(330,-46)">
        <path d="M-34,0 L34,0 L52,-20 L-14,-20Z" fill="#28407E" /><rect x={-34} y={-48} width={68} height={48} rx={4} fill={C.cobalt} /><path d="M34,-48 L52,-64 L52,-18 L34,0Z" fill="#2850B0" />
        <rect x={-18} y={-32} width={20} height={16} rx={3} fill={C.lemon} opacity={0.7 + 0.25 * Math.sin(t * 2)} />
        <path d="M-26,-48 L-46,-82 L-14,-82 L-12,-48Z" fill={C.paper} /><path d="M6,-48 L-6,-82 L26,-82 L22,-48Z" fill={C.paper} /><ellipse cx={-30} cy={-82} rx={16} ry={6} fill="#2B2F55" /><ellipse cx={10} cy={-82} rx={16} ry={6} fill="#2B2F55" />
        {wave >= 0.985 && <circle cx={-10} cy={-84} r={40 + 8 * Math.sin(t * 6)} fill={C.lemon} opacity={0.4} />}
      </g>
      {wave > 0 && wave < 1 && <g>
        {Array.from({ length: 30 }, (_, i) => { const d = tail + ((head - tail) * i) / 30; if (d < 0) return null; const [x, y] = at(d); const [x2, y2] = at(Math.min(head, d + 6)); const a = Math.atan2(y2 - y, x2 - x); const w = 16 * Math.sin((d - t * 260) * 0.05);
          return <circle key={i} cx={x - Math.sin(a) * w} cy={y + Math.cos(a) * w} r={6} fill={C.lemon} opacity={0.25 + 0.75 * (i / 30)} />; })}
        <circle cx={at(head)[0]} cy={at(head)[1]} r={14} fill={C.lemon} /><circle cx={at(head)[0]} cy={at(head)[1]} r={30} fill={C.lemon} opacity={0.3} />
      </g>}
    </g>,
  );
});

// The line printer the strip grows out of (origin = top middle of the machine, where the paper leaves it).
registerElement('x005_printer', (el, p, t) => S(
  <g>
    <rect x={-300} y={6} width={600} height={150} rx={22} fill="#6C7FB8" /><rect x={-300} y={6} width={600} height={40} rx={20} fill="#8A9BD0" /><rect x={-270} y={0} width={540} height={16} rx={8} fill="#2B2F55" />
    {[0, 1, 2].map((i) => <circle key={i} cx={200 + i * 32} cy={90} r={10} fill={[C.aqua, C.lemon, C.red][i]} opacity={0.35 + 0.6 * (Math.sin(t * (3 + i) + i) > 0 ? 1 : 0)} />)}
    <rect x={-260} y={72} width={300} height={12} rx={6} fill="#566799" /><rect x={-260} y={100} width={240} height={12} rx={6} fill="#566799" />
    <rect x={-250} y={156} width={26} height={120} fill="#40507E" /><rect x={224} y={156} width={26} height={120} fill="#40507E" />
  </g>,
));

// ================================================================== a suspect in the line-up
// origin = its middle; on 0..1 = its spotlight; v 0..1 = the verdict plate under it lands. A drawn, moving thing, no face.
registerElement('x005_suspect', (el, p, t) => {
  const on = c01(kf(el.on, p, 0)), v = c01(kf(el.v, p, 0)), c = col(el.vcol ?? 'red'), id = 'su' + el.k, R = 92, bob = 5 * Math.sin(t * 1.3 + (el.ph ?? 0));
  const art = () => {
    switch (el.k) {
      case 'planet': return <g><path d="M-150,30 A150,34 -14 0 1 146,-36" fill="none" stroke="#E9C98A" strokeWidth={14} opacity={0.7} /><circle r={78} fill={C.tangerine} /><path d="M-74,-24 Q0,-6 74,-24 M-77,8 Q0,28 77,8 M-66,40 Q0,56 66,40" fill="none" stroke="#C2542A" strokeWidth={10} /><path d="M146,-36 A150,34 -14 0 1 -150,30" fill="none" stroke="#E9C98A" strokeWidth={14} /></g>;
      case 'plane': return <g transform={`rotate(${-8 + 3 * Math.sin(t * 1.6)})`}><path d="M-120,4 Q-124,-22 -92,-22 L70,-24 Q118,-20 124,2 Q112,24 70,24 L-92,24 Q-118,22 -120,4Z" fill={C.paper} /><path d="M-10,8 L-64,86 L-34,86 L48,8Z" fill="#B9C3E4" /><path d="M-92,-20 L-126,-78 L-98,-78 L-58,-20Z" fill={C.cobalt} />{[0, 1, 2, 3, 4].map((i) => <circle key={i} cx={-54 + i * 26} cy={-6} r={7} fill={C.cobalt} />)}<path d="M80,-16 Q104,-14 112,-2 L84,-2Z" fill={C.cobalt} /></g>;
      case 'satellite': return <g transform={`rotate(${-16 + 6 * Math.sin(t * 0.9)})`}><line x1={-140} x2={140} y1={0} y2={0} stroke="#9AA6C8" strokeWidth={8} />{[-1, 1].map((s) => <g key={s} transform={`translate(${s * 96},0)`}><rect x={-46} y={-32} width={92} height={64} rx={6} fill={C.cobalt} stroke={C.paper} strokeWidth={4} /><path d="M-15,-32 V32 M16,-32 V32 M-46,0 H46" stroke={C.paper} strokeWidth={3} opacity={0.6} /></g>)}<rect x={-34} y={-42} width={68} height={84} rx={10} fill={C.lemon} /><path d="M-30,58 Q0,96 30,58Z" fill={C.paper} /><line x1={0} y1={42} x2={0} y2={60} stroke="#9AA6C8" strokeWidth={7} /></g>;
      case 'us': return <g><circle r={80} fill={C.cobalt} /><path d="M-52,-48 Q-10,-70 6,-38 Q-10,-8 -40,-14Z M8,10 Q52,-6 62,26 Q36,62 12,44Z M-60,20 Q-36,14 -30,38 Q-42,54 -56,44Z" fill={C.aqua} /><g transform="translate(52,-66) rotate(24)"><rect x={-4} y={-40} width={8} height={44} fill={C.paper} />{[0, 1, 2].map((i) => <path key={i} d={`M${-14 - i * 12},${-48 - i * 9} Q0,${-66 - i * 14} ${14 + i * 12},${-48 - i * 9}`} fill="none" stroke={C.lemon} strokeWidth={6} strokeLinecap="round" opacity={0.3 + 0.7 * Math.max(0, Math.sin(t * 4 - i))} />)}</g></g>;
      case 'comet': return <g transform="rotate(-24)">{Array.from({ length: 12 }, (_, i) => <circle key={i} cx={-i * 17 + 40} cy={3 * Math.sin(t * 2 + i)} r={52 - i * 3.6} fill={C.aqua} opacity={0.13} />)}<circle cx={48} r={30} fill={C.paper} /><circle cx={56} cy={-8} r={9} fill="#C3CCEB" /></g>;
      default: return <g><path d="M-120,16 Q0,-34 120,16 Q0,64 -120,16Z" fill="#8E9BCB" /><path d="M-52,-2 Q-46,-70 0,-72 Q46,-70 52,-2 Q0,14 -52,-2Z" fill={C.aqua} opacity={0.85} />{[-78, -28, 28, 78].map((x, i) => <circle key={x} cx={x} cy={20} r={9} fill={C.lemon} opacity={0.35 + 0.65 * Math.max(0, Math.sin(t * 5 - i))} />)}<text y={-18} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={54} fill={C.navy}>?</text></g>;
    }
  };
  return S(
    <g>
      <defs><linearGradient id={id} x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor={C.lemon} stopOpacity={0.5} /><stop offset={1} stopColor={C.lemon} stopOpacity={0.05} /></linearGradient></defs>
      {on > 0 && <path d={`M-26,-262 L26,-262 L${120},${R + 60} L-120,${R + 60}Z`} fill={`url(#${id})`} opacity={on * 0.75} />}
      <g transform={`translate(0,${bob}) scale(${0.8 + 0.1 * on})`}>{art()}</g>
      <text y={R + 70} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={40} fill={C.paper}>{el.title}</text>
      {v > 0 && <g transform={`translate(0,${R + 128}) rotate(-4) scale(${1 + 0.35 * (1 - ez(v))})`} opacity={ez(v)}>
        <rect x={-122} y={-32} width={244} height={62} rx={14} fill={C.navy} stroke={c} strokeWidth={5} /><text y={11} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={32} fill={c}>{el.verdict}</text>
      </g>}
    </g>,
  );
});

// ================================================================== the cosmic fishing line
// Origin = the angler's hand. A rod, a line that hangs in a curve up into the stars, and a fish made of light.
// tug 0..1 pulls the rod and line tight; gone 0..1: the fish swims off and the line goes slack.
registerElement('x005_fish', (el, p, t) => {
  const tug = c01(kf(el.tug, p, 0)), gone = ez(c01(kf(el.gone, p, 0))), sh = tug * Math.sin(t * 16) * 9;
  const tip: [number, number] = [190 + 40 * tug, -290 + 60 * tug + sh * 0.4], F: [number, number] = [860 + 30 * Math.sin(t * 0.7) + sh * 2 + gone * 700, -420 + 20 * Math.sin(t * 1.1) + sh - gone * 260];
  const end: [number, number] = [F[0] * (1 - gone) + (tip[0] + 60) * gone, F[1] * (1 - gone) + (-40 + 12 * Math.sin(t * 1.5)) * gone], sag = 170 * (1 - tug) * (1 - gone);
  return S(
    <g>
      <path d={`M0,0 Q${90 + 50 * tug},${-190 + 20 * tug} ${tip[0]},${tip[1]}`} fill="none" stroke="#C98A4B" strokeWidth={11} strokeLinecap="round" />
      <path d={`M${tip[0]},${tip[1]} Q${(tip[0] + end[0]) / 2},${(tip[1] + end[1]) / 2 + sag} ${end[0]},${end[1]}`} fill="none" stroke={C.paper} strokeWidth={4} />
      <circle cx={end[0]} cy={end[1]} r={6} fill={C.red} opacity={gone} />
      <g transform={`translate(${F[0]},${F[1]}) rotate(${-10 + sh * 0.8 - gone * 14})`} opacity={1 - c01((gone - 0.75) * 4)}>
        <circle r={150} fill={C.lemon} opacity={0.1 + 0.05 * Math.sin(t * 2)} />
        <g transform="scale(-1,1)"><g transform={`rotate(${10 * Math.sin(t * 6)} -84 0)`}><path d="M-72,0 L-142,-48 Q-122,0 -142,48Z" fill={C.tangerine} /></g></g>
        <g transform="scale(-1,1)"><path d="M-84,0 Q-20,-70 70,-24 Q104,0 70,24 Q-20,70 -84,0Z" fill={C.lemon} /><path d="M-20,-48 Q6,-84 40,-40Z" fill={C.tangerine} /><path d="M-6,8 Q-34,34 -50,16" fill="none" stroke={C.tangerine} strokeWidth={8} strokeLinecap="round" /></g>
        {Array.from({ length: 9 }, (_, i) => <circle key={i} cx={-60 + 130 * rnd(i, 91)} cy={-24 + 48 * rnd(i, 92)} r={3} fill={C.paper} opacity={0.4 + 0.6 * Math.abs(Math.sin(t * 2 + i))} />)}
      </g>
    </g>,
  );
});

// ================================================================== Arecibo: a bowl in green hills under a hanging platform
// Origin = middle of the bowl's rim. fall 0..1: the cables let go and the platform drops into the dish; scan 0..1: it listens.
registerElement('x005_arecibo', (el, p, t) => {
  const s = (el.s ?? 100) / 100, fall = c01(kf(el.fall, p, 0)), scan = c01(kf(el.scan, p, 0)), f = fall * fall, py = -250 + f * 275;
  const hill = (y: number, a: number, k: number) => `M-1100,560 ${line(56, (i) => { const x = -1100 + i * 40; return [x, y - a * (0.5 + 0.5 * Math.sin(x * 0.0052 + k)) - a * 0.25 * Math.sin(x * 0.013 + k * 2)]; }).replace('M', 'L')} L1100,560Z`;
  const T: [number, number, number][] = [[-520, 40, -370], [0, -80, -420], [520, 40, -370]];
  return S(
    <g transform={`scale(${s})`}>
      <path d={hill(-60, 130, 0.6)} fill="#1C5A5E" /><path d={hill(20, 90, 2.4)} fill="#1F6E66" />
      {T.slice(1, 2).map(([x, y0, y1], i) => <path key={i} d={`M${x - 16},${y0} L${x - 9},${y1} L${x + 9},${y1} L${x + 16},${y0}Z`} fill="#8E9BCB" />)}
      <ellipse rx={450} ry={104} fill="#174D50" /><ellipse rx={430} ry={94} fill="#B9C3E4" />
      <path d="M-430,0 A430,94 0 0 1 430,0 Q0,70 -430,0Z" fill="#8E9BCB" />
      {Array.from({ length: 13 }, (_, i) => { const a = (i / 12) * Math.PI; return <path key={i} d={`M${-430 * Math.cos(a)},${-94 * Math.sin(a)} Q${-190 * Math.cos(a)},30 ${-430 * Math.cos(a)},${94 * Math.sin(a)}`} fill="none" stroke="#6E7BAE" strokeWidth={2.5} opacity={0.7} />; })}
      {[0.35, 0.68].map((q) => <ellipse key={q} cy={18 * (1 - q)} rx={430 * q} ry={94 * q} fill="none" stroke="#6E7BAE" strokeWidth={2.5} opacity={0.7} />)}
      {scan > 0 && <g opacity={scan}><path d={`M-40,${py - 20} L40,${py - 20} L150,-438 L-150,-438Z`} fill={C.lemon} opacity={0.14} />{Array.from({ length: 5 }, (_, i) => { const u = (t * 0.45 + i / 5) % 1; return <ellipse key={i} cy={-425 + u * (py + 385)} rx={135 - 92 * u} ry={16 - 8 * u} fill="none" stroke={C.lemon} strokeWidth={5} opacity={Math.sin(u * Math.PI)} />; })}</g>}
      {T.map(([x, , y1], i) => { const g = c01((fall - 0.08 * i) * 3); return <path key={i} d={`M${x},${y1} Q${x * (0.5 + 0.35 * g)},${(y1 + py) / 2 + 40 + 190 * g} ${x * 0.12 + x * 0.8 * g},${py - 14 + g * (y1 * 0.2 + 260 - py)}`} fill="none" stroke={C.paper} strokeWidth={4} opacity={0.75} />; })}
      <g transform={`translate(0,${py}) rotate(${f * 17})`}>
        <path d="M-92,-20 L92,-20 L70,14 L-70,14Z" fill="#6C7FB8" stroke={C.paper} strokeWidth={4} /><path d="M-80,-16 L-40,10 L0,-16 L40,10 L80,-16" fill="none" stroke={C.paper} strokeWidth={3} opacity={0.6} />
        <path d="M-46,14 A46,46 0 0 0 46,14Z" fill={C.paper} /><rect x={-5} y={40} width={10} height={44} rx={5} fill={C.tangerine} />
      </g>
      {[T[0], T[2]].map(([x, y0, y1], i) => <path key={i} d={`M${x - 18},${y0} L${x - 10},${y1} L${x + 10},${y1} L${x + 18},${y0}Z`} fill="#C3CCEB" />)}
      {fall > 0.92 && Array.from({ length: 18 }, (_, i) => { const u = c01((fall - 0.92) / 0.08), a = Math.PI * (0.08 + 0.84 * rnd(i, 95)); return <circle key={i} cx={Math.cos(a) * 230 * u * (0.4 + rnd(i, 96))} cy={20 - Math.sin(a) * 120 * u * (0.3 + rnd(i, 97)) + 6 * Math.sin(t + i)} r={16 + 22 * rnd(i, 98)} fill={C.paper} opacity={0.16} />; })}
      <path d={hill(250, 60, 4.1)} fill="#2A8272" />
    </g>,
  );
});

// ================================================================== cold hydrogen cloud
// Soft gas with n atoms that each hum on their own; sync 0..1 brings them into step; bright 0..1 lights the whole cloud;
// flash 0..1 = a wave of light sweeps across it from the right.
registerElement('x005_cloud', (el, p, t) => {
  const n = el.n ?? 46, r = kf(el.r, p, 230), sync = c01(kf(el.sync, p, 0)), flash = c01(kf(el.flash, p, 0)), b = c01(kf(el.bright, p, 0)), id = 'cl' + (el.cid ?? 0);
  const tog = 0.5 + 0.5 * Math.sin(t * 3.4), pulse = sync * tog;
  const fx = r * 1.7 - flash * r * 3.4;
  return S(
    <g>
      <defs>
        <radialGradient id={id}><stop offset={0} stopColor={mix(C.aqua, C.lemon, b * 0.55)} stopOpacity={0.42} /><stop offset={0.6} stopColor={mix(C.aqua, C.lemon, b * 0.3)} stopOpacity={0.2} /><stop offset={1} stopColor={C.aqua} stopOpacity={0} /></radialGradient>
        <radialGradient id={id + 'g'}><stop offset={0} stopColor={C.lemon} stopOpacity={0.55} /><stop offset={1} stopColor={C.lemon} stopOpacity={0} /></radialGradient>
      </defs>
      {(b > 0 || pulse > 0) && <circle r={r * (1.7 + 0.15 * tog)} fill={`url(#${id}g)`} opacity={Math.max(b * 0.75, pulse * 0.6)} />}
      {Array.from({ length: 11 }, (_, i) => { const a = i * 2.4, d = r * 0.62 * Math.sqrt((i + 0.3) / 11); return <ellipse key={i} cx={Math.cos(a) * d * 1.35 + 8 * Math.sin(t * 0.3 + i)} cy={Math.sin(a) * d * 0.85 + 6 * Math.cos(t * 0.35 + i)} rx={r * (0.62 + 0.14 * rnd(i, 4))} ry={r * (0.44 + 0.1 * rnd(i, 5))} fill={`url(#${id})`} opacity={0.6 + 0.4 * Math.max(b, pulse)} />; })}
      {Array.from({ length: n }, (_, i) => {
        const a = i * 2.39996, d = Math.sqrt((i + 0.5) / n), x = Math.cos(a) * d * r * 1.15 + Math.sin(t * 0.4 + i) * 5, y = Math.sin(a) * d * r * 0.7 + Math.cos(t * 0.5 + i) * 5;
        const own = 0.5 + 0.5 * Math.sin(t * (1.5 + rnd(i, 3) * 2.5) + i * 2.1), v = own * (1 - sync) + tog * sync, hit = flash > 0 && flash < 1 ? c01(1 - Math.abs(x - fx) / (r * 0.35)) : 0;
        return <g key={i}><circle cx={x} cy={y} r={(11 + 6 * v) * Math.min(1, r / 160)} fill={mix(C.aqua, C.lemon, Math.max(b, sync * tog, hit))} opacity={0.18 + 0.25 * v} /><circle cx={x} cy={y} r={(5 + 3 * v + 2 * hit) * Math.min(1, r / 160)} fill={mix('#9FF0E2', C.lemon, Math.max(b * 0.8, sync * tog, hit))} opacity={0.5 + 0.5 * Math.max(v, hit)} /></g>;
      })}
      {flash > 0 && flash < 1 && <ellipse cx={fx} rx={r * 0.2} ry={r * 1.05} fill="#D9C8FF" opacity={0.42 * Math.sin(flash * Math.PI)} />}
    </g>,
  );
});

// ================================================================== magnetar: a small dead star inside huge magnetic loops
// burst 0..1 = it erupts (a flash, rays and a shell racing outwards).
registerElement('x005_magnetar', (el, p, t) => {
  const r = kf(el.r, p, 60), raw = kf(el.burst, p, 0) % 1, burst = raw < 0.5 ? Math.cbrt(raw / 4) : 1 - Math.cbrt((1 - raw) / 4), e = Math.sin(burst * Math.PI);
  const loop = (k: number, side: number) => <path key={k + ',' + side} d={`M0,${-r * 0.9} C${side * r * (1.6 + k * 1.5)},${-r * (1.6 + k * 0.9)} ${side * r * (1.6 + k * 1.5)},${r * (1.6 + k * 0.9)} 0,${r * 0.9}`} fill="none" stroke={mix(C.grape, C.paper, 0.35)} strokeWidth={Math.max(2, r * 0.06)} strokeDasharray={`${r * 0.5} ${r * 0.16}`} strokeDashoffset={-t * r * 0.5} opacity={0.85 - k * 0.2} />;
  return S(
    <g>
      <defs><radialGradient id="mg5"><stop offset={0} stopColor="#C9B0FF" stopOpacity={0.6} /><stop offset={1} stopColor={C.grape} stopOpacity={0} /></radialGradient><radialGradient id="mg5s" cx={0.62} cy={0.35}><stop offset={0} stopColor={C.paper} /><stop offset={0.5} stopColor="#B99BFF" /><stop offset={1} stopColor={C.grape} /></radialGradient></defs>
      <g transform={`rotate(${20 + 7 * Math.sin(t * 0.5)})`}>{[0, 1, 2].flatMap((k) => [loop(k, -1), loop(k, 1)])}</g>
      <circle r={r * (2.2 + 3 * e)} fill="url(#mg5)" opacity={0.8} />
      {burst > 0 && burst < 1 && Array.from({ length: 22 }, (_, i) => { const a = (i / 22) * TAU + rnd(i, 7) * 0.2, L = r * (2 + (4 + 5 * rnd(i, 8)) * burst); return <line key={i} x1={Math.cos(a) * r * 1.3} y1={Math.sin(a) * r * 1.3} x2={Math.cos(a) * L} y2={Math.sin(a) * L} stroke={i % 2 ? C.paper : '#C9B0FF'} strokeWidth={r * 0.11} strokeLinecap="round" opacity={e} />; })}
      {burst > 0 && burst < 1 && [0, 0.2].map((d) => { const u = c01(burst * 1.2 - d); return u > 0 ? <circle key={d} r={r * (1.2 + u * 9)} fill="none" stroke={C.paper} strokeWidth={r * 0.3 * (1 - u)} opacity={(1 - u) * c01(u * 8)} /> : null; })}
      <circle r={r * (1 + 0.12 * e)} fill="url(#mg5s)" />
      {[0, 1, 2].map((i) => <path key={i} d={`M${-r * 0.7},${r * (-0.4 + i * 0.4)} Q0,${r * (-0.2 + i * 0.4) + 4 * Math.sin(t + i)} ${r * 0.7},${r * (-0.4 + i * 0.4)}`} fill="none" stroke={C.grape} strokeWidth={r * 0.05} opacity={0.5} />)}
    </g>,
  );
});

// ================================================================== the answer gauge
// A half dial from "No" to "Yes". k = where the needle points (0 = definitely not, 1 = definitely). zones named on the arc.
registerElement('x005_gauge', (el, p, t) => {
  const k = kf(el.k, p, 0.5) + 0.006 * Math.sin(t * 2.6), R = el.r ?? 360, zones: [string, string][] = [['Definitely Not', '#C2413A'], ['Probably Not', C.tangerine], ['Maybe', C.lemon], ['Yes', C.aqua]];
  const pt = (f: number, q: number): [number, number] => { const a = Math.PI * (1 - f); return [Math.cos(a) * R * q, -Math.sin(a) * R * q]; };
  const seg = (a: number, b: number) => { const n = 24; const o = Array.from({ length: n + 1 }, (_, i) => pt(a + ((b - a) * i) / n, 1)), q = Array.from({ length: n + 1 }, (_, i) => pt(b - ((b - a) * i) / n, 0.72)); return [...o, ...q].map(([x, y], i) => `${i ? 'L' : 'M'}${x.toFixed(1)},${y.toFixed(1)}`).join('') + 'Z'; };
  const hot = Math.max(0, Math.min(3, Math.floor(k * 4)));
  const [nx, ny] = pt(k, 0.94);
  return S(
    <g>
      {zones.map(([, c], i) => <path key={i} d={seg(i / 4 + 0.006, (i + 1) / 4 - 0.006)} fill={c} opacity={i === hot ? 1 : 0.5} />)}
      {zones.map(([s], i) => { const [x, y] = pt(i / 4 + 0.125, 1.1); return <text key={s} x={x} y={y + (i === 0 || i === 3 ? 14 : 0)} textAnchor={i < 2 ? 'end' : 'start'} fontFamily={FONT} fontWeight={600} fontSize={i === hot ? 50 : 40} fill={C.paper} opacity={i === hot ? 1 : 0.75}>{s}</text>; })}
      <path d={`M${-ny * 0.045},${nx * 0.045} L${nx},${ny} L${ny * 0.045},${-nx * 0.045}Z`} fill={C.paper} /><circle r={30} fill={C.paper} /><circle r={13} fill={C.navy} />
    </g>,
  );
});

// Musical notes rising (the choir).
registerElement('x005_notes', (el, p, t) => S(
  <g>{Array.from({ length: 10 }, (_, i) => { const u = (t * 0.28 + i / 10) % 1, x = -((el.w ?? 900) / 2) + (el.w ?? 900) * rnd(i, 31) + 24 * Math.sin(t * 1.6 + i); return <g key={i} transform={`translate(${x},${-230 * u}) rotate(${10 * Math.sin(t * 2 + i)})`} opacity={Math.sin(u * Math.PI)}><ellipse rx={15} ry={11} fill={i % 2 ? C.lemon : C.aqua} transform="rotate(-18)" /><path d="M13,-4 V-52 Q30,-44 32,-26" fill="none" stroke={i % 2 ? C.lemon : C.aqua} strokeWidth={6} strokeLinecap="round" /></g>; })}</g>,
));

// ================================================================== the loudness scale: blank, 1 to 9, then A to U, each on a taller bar
registerElement('x005_scale', (el, p, t) => {
  const n = kf(el.n, p, 31), w = el.w ?? 1600, h = el.h ?? 430, bw = w / 31;
  return S(
    <g>
      {Array.from({ length: 31 }, (_, i) => {
        const on = ez(c01(n - i)); if (on <= 0) return null;
        const letter = i > 9, s = i === 0 ? '·' : letter ? String.fromCharCode(55 + i) : String(i), hh = (8 + (h * i) / 30) * on * (1 + 0.025 * Math.sin(t * 5 + i * 1.3)), x = -w / 2 + (i + 0.5) * bw;
        return <g key={i} opacity={on}><rect x={x - bw * 0.36} y={-hh} width={bw * 0.72} height={hh} rx={9} fill={letter ? C.lemon : C.aqua} opacity={0.9} /><text x={x} y={48} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={42} fill={letter ? C.lemon : C.paper}>{s}</text></g>;
      })}
      <line x1={-w / 2} x2={w / 2} y1={3} y2={3} stroke={C.paper} strokeWidth={4} strokeLinecap="round" opacity={0.6} />
    </g>,
  );
});

// ================================================================== a radio signal leaving Earth and bouncing off a tumbling piece of junk
// Origin = middle. out 0..1 the wave travels to the junk; back 0..1 it comes home.
registerElement('x005_bounce', (el, p, t) => {
  const out = c01(kf(el.out, p, 0)), back = c01(kf(el.back, p, 0)), A: [number, number] = [-470, 60], B: [number, number] = [520, -190];
  const arcs = (k: number, f: [number, number], g: [number, number], c: string) => k > 0 && k < 1 && Array.from({ length: 5 }, (_, i) => {
    const u = k * 1.25 - i * 0.06; if (u < 0 || u > 1) return null;
    const x = f[0] + (g[0] - f[0]) * u, y = f[1] + (g[1] - f[1]) * u, a = (Math.atan2(g[1] - f[1], g[0] - f[0]) * 180) / Math.PI;
    return <path key={i} d="M-14,-52 Q18,0 -14,52" fill="none" stroke={c} strokeWidth={9} strokeLinecap="round" transform={`translate(${x},${y}) rotate(${a})`} opacity={1 - i * 0.17} />;
  });
  return S(
    <g>
      <line x1={A[0]} y1={A[1]} x2={B[0]} y2={B[1]} stroke={C.paper} strokeWidth={3} strokeDasharray="4 16" strokeLinecap="round" opacity={0.3} />
      {arcs(out, A, B, C.lemon)}{arcs(back, B, A, C.tangerine)}
      <g transform={`translate(${B[0]},${B[1]}) rotate(${t * 26}) scale(1.7)`}><path d="M-34,-20 L26,-26 L34,10 L10,24 L-30,18Z" fill="#9AA6C8" /><path d="M-34,-20 L-12,-22 L-8,20 L-30,18Z" fill="#6E7BAE" /><rect x={32} y={-10} width={44} height={18} fill={C.cobalt} /><line x1={-30} y1={0} x2={-62} y2={-22} stroke={C.paper} strokeWidth={4} /></g>
    </g>,
  );
});

// Three little worlds going round a star (which planets could have life?). The far half of each orbit is behind the star.
registerElement('x005_worlds', (el, p, t) => {
  const W = [{ a: 170, r: 26, c: '#E9785A', s: 0.75 }, { a: 285, r: 36, c: C.cobalt, s: 0.5 }, { a: 400, r: 31, c: '#C9B0FF', s: 0.34 }];
  const at = (i: number) => { const f = t * W[i].s + i * 2.2; return [Math.cos(f) * W[i].a, Math.sin(f) * W[i].a * 0.34, Math.sin(f)]; };
  const half = (front: boolean) => W.map((w, i) => {
    const [x, y, z] = at(i);
    return <g key={i}><path d={`M${-w.a},0 A${w.a},${w.a * 0.34} 0 0 ${front ? 0 : 1} ${w.a},0`} fill="none" stroke={C.paper} strokeWidth={3} opacity={0.35} />
      {(z >= 0) === front && <g transform={`translate(${x},${y})`}><circle r={w.r} fill={w.c} />{i === 1 && <path d="M-22,-16 Q-4,-28 6,-14 Q-4,0 -20,-2Z M4,6 Q24,0 26,14 Q12,28 2,18Z" fill={C.aqua} />}{i === 1 && <text y={-50} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={46} fill={C.lemon}>?</text>}</g>}</g>;
  });
  return S(<g>{half(false)}<circle r={96 + 4 * Math.sin(t * 2)} fill={C.lemon} opacity={0.2} /><circle r={62} fill={C.lemon} />{half(true)}</g>);
});
