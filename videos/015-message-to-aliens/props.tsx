// Video 015's own props (all prefixed x015_). Flat shapes, palette colours only, light from the top right,
// no faces on props, no blur. Each element is drawn centred on (0, 0); the engine places, fades and moves it.
//
// x015_grid      the real 1,679-bit Arecibo message (23 x 73), lit part by part
// x015_pix       any small pixel picture (martini glass, amino-acid clusters, crop circle...)
// x015_ribbon    the signal: a line of dots flying through space, bright for 1, dim for 0 (real bits)
// x015_dish      our drawn Arecibo telescope: builds itself, glows, fires a beam, loses cables, collapses
// x015_farplanet the aliens' world: grape horizon, ringed lemon planet, little plants
// x015_hoverdisc the aliens' small floating platform
// x015_antenna   antenna headband, worn by Kiki and Tess (wear=[{t:'x015_antenna', at:'head'}])
// x015_wave      two-level radio signal (high = 1, low = 0) scrolling at 10 bits a second
// x015_wheat     a wheat field seen from above
// x015_crowd     the 1974 audience seen from behind (cast colours, no faces): sits, stands, walks out
// x015_tent      the ceremony tent with its stage and speaker
// x015_cluster   a globular star cluster (M13), can leave a dashed ghost where it was
// x015_beam      a beam between two points carrying dots, notes, bubbles or a snack bag
// x015_planet    a small planet or star, can fade to a dashed "probably not there" outline
// x015_phone     a phone with text-message bubbles
// x015_box       a radar transmitter box with a hook line (the 1974 upgrade)
// x015_orbiter   a small spacecraft
// x015_signals   tiny dishes around a globe, each firing a beam
import React from 'react';
import { registerElement } from '../../shared/engine/registry';
import { kf, step } from '../../shared/engine/kf';
import { C, col } from '../../shared/brand/palette';

const S = (children: React.ReactNode) => (
  <svg style={{ position: 'absolute', overflow: 'visible' }} width={1} height={1}>{children}</svg>
);
const cl = (v: number, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const sm = (v: number) => { const x = cl(v); return x * x * (3 - 2 * x); };
const seg = (v: number, a: number, b: number) => sm((v - a) / (b - a));
const rnd = (i: number, k = 1) => { const v = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return v - Math.floor(v); };
const hex = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
const mix = (a: string, b: string, m: number) => {
  const A = hex(a); const B = hex(b);
  return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * cl(m)).toString(16).padStart(2, '0')).join('');
};
const SOFT = '#2A3463'; // off cells: a touch lighter than Grid
const GREY = '#6B7089';
const LEAF = '#1F8F78'; // darker Aqua for hills (shadow side)

// ------------------------------------------------------------------ the message
// Source: OEIS A248747 (the Arecibo message as a binary string), checked twice line by line.
export const ROWS = [
  '00000010101010000000000',
  '00101000001010000000100',
  '10001000100010010110010',
  '10101010101010100100100',
  '00000000000000000000000',
  '00000000000011000000000',
  '00000000001101000000000',
  '00000000001101000000000',
  '00000000010101000000000',
  '00000000011111000000000',
  '00000000000000000000000',
  '11000011100011000011000',
  '10000000000000110010000',
  '11010001100011000011010',
  '11111011111011111011111',
  '00000000000000000000000',
  '00010000000000000000010',
  '00000000000000000000000',
  '00001000000000000000001',
  '11111000000000000011111',
  '00000000000000000000000',
  '11000011000011100011000',
  '10000000100000000010000',
  '11010000110001110011010',
  '11111011111011111011111',
  '00000000000000000000000',
  '00010000001100000000010',
  '00000000001100000000000',
  '00001000001100000000001',
  '11111000001100000011111',
  '00000000001100000000000',
  '00100000000100000000100',
  '00010000001100000001000',
  '00001100001100000010000',
  '00000011000100001100000',
  '00000000001100110000000',
  '00000011000100001100000',
  '00001100001100000010000',
  '00010000001000000001000',
  '00100000001100000000100',
  '01000000001100000000100',
  '01000000000100000001000',
  '00100000001000000010000',
  '00010000000000001100000',
  '00001100000000110000000',
  '00100011101011000000000',
  '00100000001000000000000',
  '00100000111110000000000',
  '00100001011101001011011',
  '00000010011100100111111',
  '10111000011100000110111',
  '00000000010100000111011',
  '00100000010100000111111',
  '00100000010100000110000',
  '00100000110110000000000',
  '00000000000000000000000',
  '00111000001000000000000',
  '00111010100010101010101',
  '00111000000000101010100',
  '00000000000000101000000',
  '00000000111110000000000',
  '00000011111111100000000',
  '00001110000000111000000',
  '00011000000000001100000',
  '00110100000000010110000',
  '01100110000000110011000',
  '01000101000001010001000',
  '01000100100010010001000',
  '00000100010100010000000',
  '00000100001000010000000',
  '00000100000000010000000',
  '00000001001010000000000',
  '01111001111101001111000',
];
export const BITS = ROWS.join('');
export const PART_COL = [C.paper, C.grape, C.aqua, C.cobalt, C.flamingo, C.lemon, C.tangerine];
/** Which of the seven parts a cell belongs to (0 counting ... 6 telescope), -1 for blank rows. */
export const partOf = (r: number, c: number) => {
  if (r <= 3) return 0;
  if (r >= 5 && r <= 9) return 1;
  if (r >= 11 && r <= 29) return r >= 26 && (c === 10 || c === 11) ? 3 : 2;
  if (r >= 30 && r <= 44) return 3;
  if (r === 45) return c < 5 ? 4 : 3;
  if (r >= 46 && r <= 54) return 4;
  if (r >= 56 && r <= 59) return 5;
  if (r >= 60) return 6;
  return -1;
};
// regions for highlight boxes: [row0, row1, col0, col1] (inclusive)
const REGION: Record<string, [number, number, number, number]> = {
  part0: [0, 3, 0, 22], part1: [5, 9, 9, 13], part2: [11, 29, 0, 22], part3: [26, 45, 2, 20], part4: [45, 54, 0, 22],
  part5: [56, 59, 2, 22], part6: [60, 72, 0, 22], dna: [26, 45, 10, 11], pop: [48, 53, 16, 22], height: [45, 54, 0, 4],
  human: [46, 54, 6, 14], earth: [56, 56, 10, 10], pluto: [57, 57, 22, 22], sun: [56, 58, 2, 4], planets: [56, 59, 6, 22],
  width: [71, 72, 0, 22], dish: [60, 70, 0, 20], nums: [0, 3, 0, 22], atoms: [5, 9, 9, 13],
};

// The 2001 crop-field version (simplified): silicon added, a third DNA strand, a big-headed figure,
// Mars and Jupiter raised too, and a circle where the telescope was.
const CROP_HUMAN = [
  '.....###...', '....#####..', '....#####..', '.....###...', '...#######.', '.....###...', '.....###...', '.....#.#...', '....##.##..',
];
export const cropBits = (() => {
  const g = ROWS.map((r) => r.split('').map(Number));
  // silicon (14) as a sixth column after phosphorus
  [[6, 15, 1], [7, 15, 1], [8, 15, 1], [9, 15, 1]].forEach(([r, c, v]) => { g[r][c] = v; });
  // third strand: copy the left strand two cells further out
  for (let r = 31; r <= 44; r++) for (let c = 2; c < 10; c++) if (ROWS[r][c] === '1' && c - 2 >= 0) g[r][c - 2] = 1;
  // figure
  for (let r = 46; r <= 54; r++) for (let c = 5; c <= 15; c++) g[r][c] = CROP_HUMAN[r - 46][c - 5] === '#' ? 1 : 0;
  // raise Mars and Jupiter
  g[57][12] = 0; g[56][12] = 1; g[57][14] = 0; g[56][14] = 1;
  // circle instead of the telescope
  for (let r = 60; r <= 72; r++) for (let c = 0; c < 23; c++) {
    const d = Math.hypot(r - 66, (c - 11) * 1.0);
    g[r][c] = (Math.abs(d - 5.2) < 0.62 || Math.abs(d - 2.4) < 0.55 || (d < 0.8)) ? 1 : 0;
  }
  return g.map((r) => r.join('')).join('');
})();

registerElement('x015_grid', (el, p, t) => {
  const c = kf(el.cell, p, 12);
  const cols = el.cols ?? 23;
  const rows = Math.ceil(1679 / cols);
  const show = kf(el.show, p, 1) * 1679;
  const lit = kf(el.lit, p, 0);
  const colour = kf(el.color, p, 1);
  const inv = kf(el.inv, p, 0);
  const noise = kf(el.noise, p, 0);
  const ghost = kf(el.ghost, p, 0);
  const pluto = kf(el.pluto, p, 0);
  const crop = kf(el.crop, p, 0);
  const dim = kf(el.dim, p, 0);
  const focus = step<number>(el.focus, p, -1);
  const offA = kf(el.off, p, 0.55);
  const brackets = kf(el.brackets, p, 0);
  const hlK = kf(el.hlK, p, 0);
  const hl = step<string>(el.hl, p, '');
  const blank = kf(el.blank, p, 0);
  const src = crop > 0.5 ? cropBits : BITS;
  const ox = (-cols / 2) * c;
  const oy = (-rows / 2) * c;
  const q = c * 0.86;
  const offCells: React.ReactNode[] = [];
  const onCells: React.ReactNode[] = [];
  for (let i = 0; i < Math.min(1679, Math.ceil(show)); i++) {
    const r = Math.floor(i / cols);
    const cc = i % cols;
    const fresh = cl(show - i);
    let on = src[i] === '1' ? 1 : 0;
    if (inv > 0) on = on * (1 - inv) + (1 - on) * inv;
    if (blank > 0) on *= 1 - blank;
    if (noise > 0 && rnd(i + Math.floor(t * 8) * 1931, 5) < noise * 0.5) on = 1 - on;
    const x = ox + cc * c + (c - q) / 2;
    const y = oy + r * c + (c - q) / 2;
    if (offA > 0.01) offCells.push(<rect key={'o' + i} x={x} y={y} width={q} height={q} rx={q * 0.18} fill={crop > 0.5 ? '#B98E1C' : SOFT} opacity={offA * fresh} />);
    if (on < 0.02) continue;
    const pr = cols === 23 ? partOf(r, cc) : -1;
    let fill: string = C.paper;
    if (pr >= 0 && crop <= 0.5) fill = mix(C.paper, PART_COL[pr], cl(lit - pr) * colour);
    let o = on * fresh;
    if (dim > 0 && pr !== focus) o *= 1 - 0.72 * dim;
    if (pr === 5 && r === 57 && cc === 22 && pluto > 0) fill = mix(fill, GREY, pluto);
    if (pr === 6 && ghost > 0) {
      onCells.push(<rect key={'g' + i} x={x + 1} y={y + 1} width={q - 2} height={q - 2} rx={q * 0.18} fill={fill} fillOpacity={o * (1 - ghost)}
        stroke={C.tangerine} strokeWidth={1.6} strokeDasharray="3 3" strokeOpacity={o * ghost} />);
      continue;
    }
    onCells.push(<rect key={'n' + i} x={x} y={y} width={q} height={q} rx={q * 0.18} fill={fill} opacity={o} />);
  }
  // seven brackets down the left side
  const br: React.ReactNode[] = [];
  if (brackets > 0 && cols === 23) {
    const spans: [number, number][] = [[0, 3], [5, 9], [11, 29], [30, 45], [46, 54], [56, 59], [60, 72]];
    spans.forEach(([a, b], i) => {
      const k = cl(brackets - i);
      if (k <= 0) return;
      const y0 = oy + a * c + 2; const y1 = oy + (b + 1) * c - 2; const xx = ox - 14;
      br.push(<g key={'b' + i} opacity={k}>
        <path d={`M${xx + 8},${y0} H${xx} V${y1} H${xx + 8}`} fill="none" stroke={PART_COL[i]} strokeWidth={4} strokeLinecap="round" strokeLinejoin="round" />
        <circle cx={xx - 22} cy={(y0 + y1) / 2} r={15} fill={PART_COL[i]} />
        <text x={xx - 22} y={(y0 + y1) / 2 + 7} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={20} fill={C.ink}>{i + 1}</text>
      </g>);
    });
  }
  let box: React.ReactNode = null;
  if (hl && hlK > 0 && REGION[hl]) {
    const [r0, r1, c0, c1] = REGION[hl];
    const pad = 5 + Math.sin(t * 4) * 2;
    box = <rect x={ox + c0 * c - pad} y={oy + r0 * c - pad} width={(c1 - c0 + 1) * c + pad * 2} height={(r1 - r0 + 1) * c + pad * 2}
      rx={8} fill="none" stroke={C.lemon} strokeWidth={4} opacity={hlK} />;
  }
  return S(<g>
    {crop > 0.5 && <rect x={ox - c} y={oy - c} width={(cols + 2) * c} height={(rows + 2) * c} rx={c} fill="#C99A1E" opacity={0} />}
    {offCells}{onCells}{br}{box}
    {el.cursor && <rect x={ox + (c - q) / 2} y={oy + (c - q) / 2} width={q} height={q} rx={q * 0.18} fill={C.lemon} opacity={Math.sin(t * 6) > 0 ? 1 : 0.15} />}
  </g>);
});

// ------------------------------------------------------------------ small pixel pictures
registerElement('x015_pix', (el, p, t) => {
  const rows: string[] = el.rows ?? [];
  const c = el.cell ?? 22;
  const show = kf(el.show, p, 1);
  const n = rows.reduce((a, r) => a + r.length, 0);
  const W0 = Math.max(...rows.map((r) => r.length)) * c;
  const H0 = rows.length * c;
  const colours: Record<string, string> = { '#': col(el.color ?? 'paper'), o: C.aqua, a: C.lemon, b: C.flamingo, c: C.aqua, d: C.grape, e: C.tangerine, g: GREY };
  const out: React.ReactNode[] = [];
  let i = 0;
  rows.forEach((row, r) => row.split('').forEach((ch, cc) => {
    const k = cl(show * n - i); i++;
    const x = -W0 / 2 + cc * c; const y = -H0 / 2 + r * c;
    if (el.off !== false) out.push(<rect key={'o' + r + '-' + cc} x={x + 1} y={y + 1} width={c - 2} height={c - 2} rx={c * 0.18} fill={SOFT} opacity={0.5 * k} />);
    if (ch !== '.' && ch !== ' ' && k > 0) {
      const tw = el.twinkle ? 0.85 + 0.15 * Math.sin(t * 3 + r + cc) : 1;
      out.push(<rect key={'n' + r + '-' + cc} x={x + 1} y={y + 1} width={c - 2} height={c - 2} rx={c * 0.18} fill={colours[ch] ?? colours['#']} opacity={k * tw} />);
    }
  }));
  return S(<g>{el.frame !== false && <rect x={-W0 / 2 - 12} y={-H0 / 2 - 12} width={W0 + 24} height={H0 + 24} rx={14} fill={C.grid} stroke={C.paper} strokeOpacity={0.5} strokeWidth={3} opacity={cl(show * 4)} />}{out}</g>);
});

// ------------------------------------------------------------------ the signal ribbon
registerElement('x015_ribbon', (el, p, t) => {
  const len = kf(el.len, p, 900);
  const ang = (kf(el.ang, p, -30) * Math.PI) / 180;
  const grow = kf(el.grow, p, 1);
  const gap = el.gap ?? 26;
  const speed = el.speed ?? 90;
  const amp = kf(el.amp, p, 10);
  const r0 = el.r ?? 7;
  const colr = col(el.color ?? 'paper');
  const L = len * grow;
  const off = (t * speed) % gap;
  const base = Math.floor((t * speed) / gap);
  const ux = Math.cos(ang); const uy = Math.sin(ang);
  const dots: React.ReactNode[] = [];
  const N = Math.floor(L / gap) + 1;
  for (let i = 0; i < N; i++) {
    const s = i * gap + off;
    if (s > L) break;
    const bit = BITS[((base - i) % 1679 + 1679) % 1679] === '1';
    const w = Math.sin(s * 0.018 - t * 2.2) * amp;
    const x = ux * s - uy * w; const y = uy * s + ux * w;
    const fadeTail = cl(s / 80) * cl((L - s) / 30 + 0.4);
    dots.push(<circle key={i} cx={x} cy={y} r={bit ? r0 : r0 * 0.45} fill={colr} opacity={(bit ? 1 : 0.45) * fadeTail} />);
  }
  const hx = ux * L; const hy = uy * L;
  const pulse = 1 + 0.25 * Math.sin(t * 6);
  return S(<g>
    {dots}
    {grow > 0.02 && el.head !== false && <>
      <circle cx={hx} cy={hy} r={r0 * 3.2 * pulse} fill={colr} opacity={0.18} />
      <circle cx={hx} cy={hy} r={r0 * 1.6} fill={colr} />
    </>}
  </g>);
});

// ------------------------------------------------------------------ the dish
registerElement('x015_dish', (el, p, t, lt) => {
  const s = el.s ?? 640;
  const u = s / 640;
  const build = kf(el.build, p, 1);
  const glow = kf(el.glow, p, 0);
  const beam = kf(el.beam, p, 0);
  const bang = (kf(el.beamAng, p, -62) * Math.PI) / 180;
  const snap1 = kf(el.snap1, p, 0);
  const snap2 = kf(el.snap2, p, 0);
  const fall = kf(el.fall, p, 0);
  const dust = kf(el.dust, p, 0);
  const gash = kf(el.gash, p, 0);
  const hills = el.hills !== false;
  const bowl = seg(build, 0, 0.3);
  const towers = seg(build, 0.25, 0.55);
  const cables = seg(build, 0.5, 0.8);
  const plat = seg(build, 0.75, 1);
  const rx = 300 * u; const ry = 86 * u;
  const tx = [-340 * u, 340 * u, 0];
  const th = [300 * u, 300 * u, 250 * u];
  const tyTop = (i: number) => -th[i] * towers + (i === 2 ? -40 * u : 0);
  // platform (hangs at -170u, falls into the bowl)
  const fallY = fall * fall * 190 * u;
  const tilt = fall * 14;
  const py = -170 * u + fallY;
  const swing = (k: number) => Math.sin(lt * 3.2) * 30 * k * Math.exp(-lt * 0.25);
  const out: React.ReactNode[] = [];
  if (hills) {
    out.push(<path key="h1" d={`M${-560 * u},${60 * u} Q${-460 * u},${-120 * u} ${-300 * u},${-10 * u} Q${-200 * u},${-90 * u} ${-60 * u},${10 * u} L${-60 * u},${140 * u} L${-560 * u},${140 * u}Z`} fill={LEAF} />);
    out.push(<path key="h2" d={`M${560 * u},${60 * u} Q${470 * u},${-140 * u} ${300 * u},${-20 * u} Q${200 * u},${-80 * u} ${60 * u},${10 * u} L${60 * u},${140 * u} L${560 * u},${140 * u}Z`} fill={C.aqua} opacity={0.85} />);
    out.push(<rect key="h3" x={-560 * u} y={40 * u} width={1120 * u} height={100 * u} rx={40 * u} fill={LEAF} />);
  }
  // bowl: dark sinkhole with a mesh
  out.push(<g key="bowl" opacity={bowl} transform={`translate(0,${(1 - bowl) * 30 * u})`}>
    <ellipse cx={0} cy={0} rx={rx} ry={ry} fill={C.ink} />
    <path d={`M${-rx},0 A${rx},${ry} 0 0 0 ${rx},0 A${rx},${ry * 0.55} 0 0 1 ${-rx},0Z`} fill={C.grid} />
    {[0.25, 0.5, 0.75].map((f) => <ellipse key={f} cx={0} cy={ry * 0.2 * f} rx={rx * (1 - f * 0.8)} ry={ry * (1 - f * 0.8) * 0.8} fill="none" stroke={C.cobalt} strokeOpacity={0.5} strokeWidth={2 * u} />)}
    {[-0.66, -0.33, 0, 0.33, 0.66].map((f) => <line key={'m' + f} x1={rx * f} y1={-ry * Math.sqrt(1 - f * f) * 0.9} x2={rx * f * 0.3} y2={ry * 0.5} stroke={C.cobalt} strokeOpacity={0.4} strokeWidth={2 * u} />)}
    <ellipse cx={0} cy={0} rx={rx} ry={ry} fill="none" stroke={C.paper} strokeWidth={4 * u} opacity={0.9} />
    {gash > 0 && <path d={`M${80 * u},${-20 * u} L${130 * u},${10 * u} L${170 * u},${-5 * u} L${215 * u},${30 * u}`} fill="none" stroke={C.deep} strokeWidth={9 * u * gash} strokeLinecap="round" />}
  </g>);
  // towers (behind tower first)
  [2, 0, 1].forEach((i) => {
    if (towers <= 0) return;
    const x = tx[i]; const top = tyTop(i); const w0 = (i === 2 ? 20 : 26) * u;
    out.push(<g key={'t' + i}>
      <path d={`M${x - w0},${i === 2 ? -40 * u : 10 * u} L${x - w0 * 0.45},${top} L${x + w0 * 0.45},${top} L${x + w0},${i === 2 ? -40 * u : 10 * u}Z`} fill={i === 1 ? C.paper : '#C9C3B8'} />
      <path d={`M${x},${i === 2 ? -40 * u : 10 * u} L${x + w0 * 0.45},${top} L${x + w0},${i === 2 ? -40 * u : 10 * u}Z`} fill={C.paper} opacity={0.7} />
    </g>);
  });
  // cables tower -> platform
  const pc = [[-60 * u, py - 14 * u], [60 * u, py - 14 * u], [0, py - 20 * u]];
  if (cables > 0) {
    [0, 1, 2].forEach((i) => {
      const x0 = tx[i]; const y0 = tyTop(i);
      const [x1, y1] = pc[i];
      const broken = (i === 1 && snap2 > 0.5) || (i === 2 && fall > 0);
      if (broken) {
        // a snapped cable swings down from its tower
        const a = (Math.PI / 2) * 0.8 + swing(1) * 0.01;
        out.push(<line key={'cb' + i} x1={x0} y1={y0} x2={x0 + Math.cos(a) * 160 * u * (i === 1 ? -1 : 1)} y2={y0 + Math.sin(a) * 160 * u} stroke={C.paper} strokeWidth={3 * u} opacity={0.8} />);
        return;
      }
      const ex = x0 + (x1 - x0) * cables; const ey = y0 + (y1 - y0) * cables;
      out.push(<line key={'c' + i} x1={x0} y1={y0} x2={ex} y2={ey} stroke={C.paper} strokeWidth={3 * u} opacity={0.85} />);
    });
    // auxiliary cable (the first to snap)
    if (snap1 < 0.5) out.push(<line key="aux" x1={tx[1] - 8 * u} y1={tyTop(1) + 20 * u} x2={70 * u} y2={py + 4 * u} stroke={C.paper} strokeWidth={2 * u} opacity={0.6 * cables} />);
    else {
      const k = Math.min(1, (snap1 - 0.5) * 2);
      const a = 1.2 + Math.sin(lt * 4) * 0.3 * (1 - k);
      out.push(<line key="aux2" x1={tx[1] - 8 * u} y1={tyTop(1) + 20 * u} x2={tx[1] - 8 * u - Math.cos(a) * 170 * u} y2={tyTop(1) + 20 * u + Math.sin(a) * 170 * u} stroke={C.paper} strokeWidth={2 * u} opacity={0.6} />);
    }
  }
  // platform + Gregorian dome
  if (plat > 0) {
    out.push(<g key="plat" opacity={plat * (1 - seg(fall, 0.85, 1))} transform={`translate(0,${py + (1 - plat) * -40 * u}) rotate(${tilt})`}>
      {glow > 0 && <circle cx={0} cy={36 * u} r={(70 + 14 * Math.sin(t * 5)) * u} fill={C.lemon} opacity={0.22 * glow} />}
      <path d={`M${-90 * u},${-10 * u} L${90 * u},${-10 * u} L${60 * u},${10 * u} L${-60 * u},${10 * u}Z`} fill={'#C9C3B8'} />
      <path d={`M${0},${-10 * u} L${90 * u},${-10 * u} L${60 * u},${10 * u} L${0},${10 * u}Z`} fill={C.paper} />
      <line x1={-90 * u} y1={-10 * u} x2={90 * u} y2={-10 * u} stroke={C.paper} strokeWidth={4 * u} />
      <circle cx={0} cy={34 * u} r={26 * u} fill={glow > 0 ? mix('#C9C3B8', C.lemon, glow) : '#C9C3B8'} />
      <path d={`M${0},${8 * u} A${26 * u},${26 * u} 0 0 1 ${26 * u},${34 * u} L0,${34 * u}Z`} fill={glow > 0 ? mix(C.paper, C.lemon, glow) : C.paper} />
    </g>);
  }
  // beam: a narrow wedge from the dome to the sky
  if (beam > 0) {
    const L = 900 * u * beam;
    const bx = Math.cos(bang); const by = Math.sin(bang);
    const ox = 0; const oy = py + 34 * u;
    const wdt = 26 * u;
    const nx = -by; const ny = bx;
    out.push(<g key="beam">
      <path d={`M${ox + nx * 10 * u},${oy + ny * 10 * u} L${ox + bx * L + nx * wdt},${oy + by * L + ny * wdt} L${ox + bx * L - nx * wdt},${oy + by * L - ny * wdt} L${ox - nx * 10 * u},${oy - ny * 10 * u}Z`} fill={C.lemon} opacity={0.22} />
      <line x1={ox} y1={oy} x2={ox + bx * L} y2={oy + by * L} stroke={C.lemon} strokeWidth={5 * u} opacity={0.9} />
      {Array.from({ length: 8 }, (_, i) => { const f = ((t * 0.9 + i / 8) % 1); return f * 900 * u < L ? <circle key={i} cx={ox + bx * f * 900 * u} cy={oy + by * f * 900 * u} r={7 * u} fill={C.paper} /> : null; })}
    </g>);
  }
  if (dust > 0) {
    out.push(<g key="dust">{Array.from({ length: 16 }, (_, i) => {
      const a = Math.PI + (i / 15) * Math.PI;
      const d = (20 + rnd(i, 3) * 160) * u * (0.1 + dust);
      const born = Math.min(1, dust * 6); // the puff swells out of the impact instead of appearing at full size
      return <circle key={i} cx={Math.cos(a) * d * 1.6} cy={-10 * u + Math.sin(a) * d * 0.5} r={(18 + rnd(i, 4) * 22) * u * (0.25 + 0.75 * born)} fill="#8A8FA8" opacity={(0.55 * (1 - dust) + 0.1) * born} />;
    })}</g>);
  }
  return S(<g>{out}</g>);
});

// ------------------------------------------------------------------ the far planet
registerElement('x015_farplanet', (el, p, t) => {
  const w = el.w ?? 2400;
  const R = el.R ?? 2600;
  const px = el.px ?? 520; const py = el.py ?? -560;
  const pr = el.pr ?? 70;
  const box: number[] | undefined = el.box; // [width, above, below]: clip to a panel
  const cid = 'fp' + Math.round(kf(el.x, 0, 0)) + '_' + Math.round(kf(el.y, 0, 0));
  return S(<g clipPath={box ? `url(#${cid})` : undefined}>
    {box && <defs><clipPath id={cid}><rect x={-box[0] / 2} y={-box[1]} width={box[0]} height={box[1] + box[2]} rx={24} /></clipPath></defs>}
    {el.sky !== false && <g transform={`translate(${px},${py + Math.sin(t * 0.4) * 6})`}>
      <ellipse cx={0} cy={0} rx={pr * 2.1} ry={pr * 0.5} fill="none" stroke={C.tangerine} strokeWidth={8} transform="rotate(-14)" opacity={0.9} />
      <circle r={pr} fill={C.lemon} />
      <path d={`M0,${-pr} A${pr},${pr} 0 0 0 0,${pr} A${pr * 0.55},${pr} 0 0 1 0,${-pr}Z`} fill={C.tangerine} opacity={0.55} />
      <path d={`M${-pr * 2.1},0 A${pr * 2.1},${pr * 0.5} 0 0 0 ${pr * 2.1},0`} fill="none" stroke={C.tangerine} strokeWidth={8} transform="rotate(-14)" />
    </g>}
    <circle cx={0} cy={R} r={R} fill={C.grape} />
    <circle cx={-R * 0.08} cy={R + 30} r={R} fill="#6A3FD6" />
    {Array.from({ length: 9 }, (_, i) => {
      const x = -w / 2 + 140 + i * (w - 280) / 8 + rnd(i, 2) * 60;
      const y = R - Math.sqrt(Math.max(0, R * R - x * x)) + 2;
      const h = 40 + rnd(i, 5) * 50;
      const sw = Math.sin(t * 1.4 + i) * 6;
      return <g key={i}>
        <path d={`M${x},${y} Q${x + sw},${y - h * 0.6} ${x + sw * 1.5},${y - h}`} fill="none" stroke={C.aqua} strokeWidth={6} strokeLinecap="round" />
        <circle cx={x + sw * 1.5} cy={y - h} r={9} fill={i % 2 ? C.lemon : C.flamingo} />
      </g>;
    })}
  </g>);
});

registerElement('x015_hoverdisc', (el, p, t) => {
  const s = el.s ?? 1;
  return S(<g transform={`scale(${s})`}>
    <ellipse cx={0} cy={26} rx={150} ry={20} fill={C.aqua} opacity={0.18 + 0.08 * Math.sin(t * 5)} />
    <ellipse cx={0} cy={0} rx={140} ry={26} fill={C.cobalt} />
    <path d="M-140,0 A140,26 0 0 1 140,0 A140,14 0 0 0 -140,0Z" fill={C.paper} opacity={0.35} />
    {[-90, -45, 0, 45, 90].map((x, i) => <circle key={x} cx={x} cy={12} r={6} fill={i % 2 ? C.lemon : C.aqua} opacity={0.6 + 0.4 * Math.sin(t * 6 + i)} />)}
  </g>);
});

registerElement('x015_antenna', (el, p, t) => {
  const sag = kf(el.sag, p, 0);
  const wob = Math.sin(t * 5) * 6 * (1 - sag);
  const stalk = (side: number) => {
    const bx = side * (34 + sag * 30); const by = -70 + sag * 70;
    return <g key={side}>
      <path d={`M${side * 14},0 Q${side * 20 + wob},${-40 + sag * 30} ${bx + wob},${by}`} fill="none" stroke={C.paper} strokeWidth={7} strokeLinecap="round" />
      <circle cx={bx + wob} cy={by} r={13} fill={side > 0 ? C.aqua : C.lemon} />
      <circle cx={bx + wob + 4} cy={by - 4} r={4} fill={C.paper} opacity={0.8} />
    </g>;
  };
  return S(<g>{stalk(-1)}{stalk(1)}<ellipse cx={0} cy={2} rx={24} ry={8} fill={C.paper} /><ellipse cx={6} cy={0} rx={10} ry={4} fill={C.lemon} opacity={0.6} /></g>);
});

// ------------------------------------------------------------------ the two-level wave
registerElement('x015_wave', (el, p, t) => {
  const w = el.w ?? 1200; const h = el.h ?? 120; const bw = el.bitw ?? 60;
  const rate = el.rate ?? 10 * (bw / 60) * 6; // px per second (default: 1 bit a second visually)
  const off = (t * rate) % bw;
  const first = Math.floor((t * rate) / bw);
  const n = Math.ceil(w / bw) + 2;
  let d = '';
  for (let i = 0; i < n; i++) {
    const b = BITS[(first + i) % 1679] === '1';
    const x0 = -w / 2 + i * bw - off; const x1 = x0 + bw;
    const y = b ? -h / 2 : h / 2;
    d += `${i ? 'L' : 'M'}${Math.max(-w / 2, x0)},${y} L${Math.min(w / 2, x1)},${y} `;
  }
  const labels = el.labels !== false;
  return S(<g>
    <rect x={-w / 2 - 20} y={-h / 2 - 40} width={w + 40} height={h + 80} rx={22} fill={C.grid} opacity={0.8} />
    <path d={d} fill="none" stroke={C.aqua} strokeWidth={7} strokeLinejoin="round" />
    {labels && <>
      <text x={-w / 2 - 40} y={-h / 2 + 10} textAnchor="end" fontFamily="Fredoka" fontWeight={600} fontSize={40} fill={C.lemon}>1</text>
      <text x={-w / 2 - 40} y={h / 2 + 10} textAnchor="end" fontFamily="Fredoka" fontWeight={600} fontSize={40} fill={C.lemon}>0</text>
    </>}
  </g>);
});

// ------------------------------------------------------------------ wheat field from above
registerElement('x015_wheat', (el, p, t) => {
  const w = el.w ?? 900; const h = el.h ?? 700;
  const out: React.ReactNode[] = [<rect key="bg" x={-w / 2} y={-h / 2} width={w} height={h} rx={26} fill="#C99A1E" />];
  for (let i = 0; i < Math.floor(w / 18); i++) {
    const x = -w / 2 + 9 + i * 18 + Math.sin(t * 1.2 + i * 0.4) * 2;
    out.push(<line key={i} x1={x} y1={-h / 2 + 10} x2={x} y2={h / 2 - 10} stroke={C.lemon} strokeWidth={8} strokeLinecap="round" opacity={0.75} />);
  }
  return S(<g>{out}</g>);
});

// ------------------------------------------------------------------ the audience, seen from behind
const BODY: Record<string, (s: number) => React.ReactNode> = {
  stella: (s) => <path d={Array.from({ length: 12 }, (_, i) => { const a = -Math.PI / 2 + (i * Math.PI) / 6; const r = i % 2 ? s * 0.27 : s * 0.5; return `${i ? 'L' : 'M'}${Math.cos(a) * r},${Math.sin(a) * r - s * 0.5}`; }).join(' ') + 'Z'} fill={C.flamingo} />,
  bo: (s) => <rect x={-s * 0.42} y={-s * 0.9} width={s * 0.84} height={s * 0.84} rx={s * 0.12} fill={C.grape} />,
  reggie: (s) => <rect x={-s * 0.3} y={-s * 1.15} width={s * 0.6} height={s * 1.1} rx={s * 0.1} fill={C.aqua} />,
  ollie: (s) => <circle cx={0} cy={-s * 0.48} r={s * 0.44} fill={C.cobalt} />,
  kiki: (s) => <path d={`M0,${-s} L${s * 0.42},${-s * 0.5} L0,${-s * 0.02} L${-s * 0.42},${-s * 0.5}Z`} fill={C.lemon} strokeLinejoin="round" />,
  tess: (s) => <path d={`M0,${-s * 0.95} L${s * 0.48},${-s * 0.06} L${-s * 0.48},${-s * 0.06}Z`} fill={C.tangerine} />,
};
const WHO = ['ollie', 'tess', 'bo', 'kiki', 'reggie', 'stella'];
registerElement('x015_crowd', (el, p, t) => {
  const rows = el.rows ?? 3; const cols = el.cols ?? 7; const s = el.s ?? 70; const gap = el.gap ?? 110;
  const stand = kf(el.stand, p, 0); const leave = kf(el.leave, p, 0); const look = kf(el.look, p, 0); const walking = kf(el.walking, p, 0);
  const out: React.ReactNode[] = [];
  for (let r = rows - 1; r >= 0; r--) for (let c = 0; c < cols; c++) {
    const i = r * cols + c;
    const who = WHO[(i * 5 + r) % 6];
    const x0 = (c - (cols - 1) / 2) * gap + (r % 2) * gap * 0.4;
    const y0 = (r - (rows - 1) / 2) * s * 0.9;
    // back rows stand first; then the whole crowd walks out to the right, front row last
    const st = cl(stand * 1.6 - (rows - 1 - r) * 0.25 - rnd(i, 7) * 0.2);
    const lv = cl(leave * 1.7 - r * 0.15 - (cols - 1 - c) * 0.05 - rnd(i, 8) * 0.15);
    const x = x0 + sm(lv) * (el.exit ?? 1400);
    const hop = (lv > 0 && lv < 1 ? 1 : walking) * Math.abs(Math.sin(t * 9 + i)) * 10;
    const y = y0 + (1 - st) * s * 0.35 - hop - look * Math.sin(i) * 3;
    const sc = 1 - (rows - 1 - r) * 0.08;
    out.push(<g key={i} transform={`translate(${x},${y}) scale(${sc}, ${sc * (0.8 + 0.2 * st)})`}>
      <g transform={`translate(0,${-s * 0.05})`}>{BODY[who](s)}</g>
      <rect x={-s * 0.2} y={-s * 0.04} width={s * 0.12} height={s * 0.28 * st + 4} rx={4} fill={C.ink} />
      <rect x={s * 0.08} y={-s * 0.04} width={s * 0.12} height={s * 0.28 * st + 4} rx={4} fill={C.ink} />
    </g>);
  }
  return S(<g>{out}</g>);
});

registerElement('x015_tent', (el, p, t) => {
  const w = el.w ?? 1500; const h = el.h ?? 700;
  const sp = kf(el.sound, p, 0);
  const out: React.ReactNode[] = [];
  out.push(<path key="roof" d={`M${-w / 2},${-h * 0.2} L${-w * 0.3},${-h / 2} L${w * 0.3},${-h / 2} L${w / 2},${-h * 0.2} L${w / 2},${h / 2} L${-w / 2},${h / 2}Z`} fill={C.paper} opacity={0.08} stroke={C.paper} strokeWidth={6} strokeLinejoin="round" />);
  out.push(<path key="r2" d={`M${-w * 0.3},${-h / 2} L${-w * 0.15},${-h * 0.2} L0,${-h / 2} L${w * 0.15},${-h * 0.2} L${w * 0.3},${-h / 2}`} fill="none" stroke={C.paper} strokeOpacity={0.5} strokeWidth={4} />);
  // stage on the left, speaker on a stand
  out.push(<rect key="stage" x={-w * 0.46} y={h * 0.08} width={w * 0.2} height={h * 0.1} rx={10} fill={C.grape} />);
  const sx = -w * 0.36; const sy = -h * 0.05;
  out.push(<g key="spk" transform={`translate(${sx},${sy})`}>
    <rect x={-30} y={-50} width={60} height={100} rx={12} fill={C.ink} stroke={C.paper} strokeWidth={4} />
    <circle cx={0} cy={-14} r={18 + sp * 3 * Math.sin(t * 30)} fill={C.grid} stroke={C.paper} strokeWidth={3} />
    <circle cx={0} cy={28} r={9} fill={C.grid} stroke={C.paper} strokeWidth={3} />
    {sp > 0 && [0, 1, 2].map((i) => { const r = 50 + ((t * 120 + i * 50) % 150); return <path key={i} d={`M${r * 0.7},${-r * 0.7} A${r},${r} 0 0 1 ${r * 0.7},${r * 0.7}`} fill="none" stroke={C.lemon} strokeWidth={5} opacity={sp * (1 - (r - 50) / 150)} />; })}
  </g>);
  // exit flap on the right
  out.push(<path key="flap" d={`M${w / 2 - 8},${-h * 0.05} L${w / 2 - 8},${h / 2} L${w / 2 - 110},${h / 2}Z`} fill={C.paper} opacity={0.18} />);
  return S(<g>{out}</g>);
});

// ------------------------------------------------------------------ M13
registerElement('x015_cluster', (el, p, t) => {
  const r = el.r ?? 160;
  const ghost = kf(el.ghost, p, 0);
  const n = el.n ?? 220;
  const dots: React.ReactNode[] = [];
  for (let i = 0; i < n; i++) {
    const a = rnd(i, 1) * Math.PI * 2;
    const d = Math.pow(rnd(i, 2), 1.8) * r;
    const tw = 0.6 + 0.4 * Math.sin(t * 2 + i);
    dots.push(<circle key={i} cx={Math.cos(a) * d} cy={Math.sin(a) * d} r={1.5 + rnd(i, 3) * 3.5} fill={i % 7 === 0 ? C.lemon : i % 11 === 0 ? C.tangerine : C.paper} opacity={tw * (1 - ghost)} />);
  }
  return S(<g>
    <circle r={r * 0.45} fill={C.paper} opacity={0.12 * (1 - ghost)} />
    <circle r={r * 0.25} fill={C.paper} opacity={0.18 * (1 - ghost)} />
    {dots}
    {ghost > 0 && <circle r={r} fill="none" stroke={C.paper} strokeWidth={4} strokeDasharray="14 12" opacity={ghost * 0.8} />}
  </g>);
});

// ------------------------------------------------------------------ beam with cargo
registerElement('x015_beam', (el, p, t) => {
  const dx = el.dx ?? 600; const dy = el.dy ?? -300;
  const grow = kf(el.grow, p, 1);
  const kind = el.kind ?? 'dots';
  const colr = col(el.color ?? 'lemon');
  const n = el.n ?? 6;
  const L = Math.hypot(dx, dy);
  const ux = dx / L; const uy = dy / L;
  const items: React.ReactNode[] = [];
  for (let i = 0; i < n; i++) {
    const f = (t * (el.speed ?? 0.25) + i / n) % 1;
    if (f > grow) continue;
    const x = ux * f * L; const y = uy * f * L;
    const o = cl(f * 8) * cl((grow - f) * 8 + 0.2);
    const k = i % 3;
    if (kind === 'dots') items.push(<circle key={i} cx={x} cy={y} r={7} fill={C.paper} opacity={o} />);
    if (kind === 'morse') items.push(k === 1 ? <rect key={i} x={x - 14} y={y - 5} width={28} height={10} rx={5} fill={C.paper} opacity={o} /> : <circle key={i} cx={x} cy={y} r={6} fill={C.paper} opacity={o} />);
    if (kind === 'notes') items.push(<g key={i} transform={`translate(${x},${y}) rotate(${Math.sin(t * 3 + i) * 12})`} opacity={o}>
      <ellipse cx={-6} cy={8} rx={10} ry={8} fill={k ? C.paper : C.lemon} /><rect x={2} y={-22} width={4} height={30} fill={k ? C.paper : C.lemon} />
      <path d="M6,-22 Q18,-16 14,-4" fill="none" stroke={k ? C.paper : C.lemon} strokeWidth={4} /></g>);
    if (kind === 'bubbles') items.push(<g key={i} transform={`translate(${x},${y})`} opacity={o}>
      <rect x={-18} y={-12} width={36} height={24} rx={10} fill={k === 0 ? C.aqua : C.paper} /><path d="M-8,10 L-14,20 L0,11Z" fill={k === 0 ? C.aqua : C.paper} /></g>);
    if (kind === 'bag') items.push(<g key={i} transform={`translate(${x},${y}) rotate(${Math.sin(t * 2 + i) * 15})`} opacity={o}>
      <path d="M-18,-24 L18,-24 L14,24 L-14,24Z" fill={C.tangerine} /><path d="M-18,-24 L18,-24 L16,-16 L-16,-16Z" fill={C.paper} opacity={0.5} />
      <path d="M-6,0 L6,-6 L4,8Z" fill={C.lemon} /></g>);
    if (kind === 'math') items.push(<text key={i} x={x} y={y + 10} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={30} fill={k ? C.paper : C.aqua} opacity={o}>{['1+1', 'π', '=', '2'][i % 4]}</text>);
  }
  return S(<g>
    <line x1={0} y1={0} x2={ux * L * grow} y2={uy * L * grow} stroke={colr} strokeWidth={4} strokeDasharray="10 10" strokeDashoffset={-t * 40} opacity={0.6} />
    {items}
  </g>);
});

registerElement('x015_planet', (el, p, t) => {
  const r = el.r ?? 40;
  const dash = kf(el.dash, p, 0);
  const c0 = col(el.color ?? 'cobalt');
  const star = el.star;
  return S(<g>
    {star && <circle r={r * 1.9 + Math.sin(t * 3) * 4} fill={c0} opacity={0.18 * (1 - dash)} />}
    <circle r={r} fill={c0} opacity={1 - dash} />
    {!star && <path d={`M0,${-r} A${r},${r} 0 0 1 0,${r} A${r * 0.45},${r} 0 0 0 0,${-r}Z`} fill={C.paper} opacity={0.25 * (1 - dash)} />}
    {dash > 0 && <circle r={r} fill="none" stroke={C.paper} strokeWidth={4} strokeDasharray="10 8" opacity={dash} />}
    {dash > 0.5 && <text x={0} y={r * 0.38} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={r * 1.1} fill={C.paper} opacity={(dash - 0.5) * 2}>?</text>}
  </g>);
});

registerElement('x015_phone', (el, p, t) => {
  const s = el.s ?? 1;
  const fill = kf(el.fill, p, 1); // bubbles shown (1.5 = one and a half)
  const bubble = (y: number, f: number, key: string, c: string) => f > 0 && (
    <g key={key}>
      <rect x={-110} y={y} width={220 * Math.min(1, f)} height={70} rx={22} fill={c} />
      {f >= 0.98 && <path d={`M-90,${y + 66} L-104,${y + 86} L-70,${y + 68}Z`} fill={c} />}
    </g>
  );
  return S(<g transform={`scale(${s})`}>
    <rect x={-150} y={-260} width={300} height={520} rx={44} fill={C.ink} stroke={C.paper} strokeWidth={6} />
    <rect x={-128} y={-210} width={256} height={420} rx={14} fill={C.grid} />
    <rect x={-40} y={-240} width={80} height={10} rx={5} fill={C.paper} opacity={0.5} />
    {bubble(-170, cl(fill), 'b1', C.aqua)}
    {bubble(-70, cl(fill - 1), 'b2', C.aqua)}
  </g>);
});

registerElement('x015_box', (el, p, t) => {
  const s = el.s ?? 1;
  return S(<g transform={`scale(${s})`}>
    <line x1={0} y1={-46} x2={0} y2={-(el.rope ?? 400)} stroke={C.paper} strokeWidth={4} opacity={el.rope === 0 ? 0 : 0.8} />
    <rect x={-60} y={-46} width={120} height={80} rx={10} fill={C.tangerine} />
    <rect x={0} y={-46} width={60} height={80} rx={10} fill={C.lemon} opacity={0.45} />
    <circle cx={-30} cy={-6} r={10} fill={C.ink} opacity={0.6} /><circle cx={0} cy={-6} r={6 + Math.abs(Math.sin(t * 4)) * 3} fill={C.lemon} />
  </g>);
});

registerElement('x015_orbiter', (el, p, t) => {
  const s = el.s ?? 1;
  return S(<g transform={`scale(${s}) rotate(${Math.sin(t * 0.8) * 6})`}>
    <rect x={-120} y={-14} width={80} height={28} rx={4} fill={C.cobalt} /><rect x={40} y={-14} width={80} height={28} rx={4} fill={C.cobalt} />
    {[-100, -80, -60, 60, 80, 100].map((x) => <line key={x} x1={x} y1={-14} x2={x} y2={14} stroke={C.paper} strokeOpacity={0.4} strokeWidth={2} />)}
    <rect x={-34} y={-30} width={68} height={60} rx={10} fill={C.paper} />
    <rect x={0} y={-30} width={34} height={60} rx={10} fill={C.lemon} opacity={0.4} />
    <path d="M-20,30 L0,52 L20,30" fill={C.grape} />
  </g>);
});

registerElement('x015_signals', (el, p, t) => {
  const n = kf(el.n, p, 0);
  const R = el.r ?? 150;
  const out: React.ReactNode[] = [];
  for (let i = 0; i < 8; i++) {
    const k = cl(n - i);
    if (k <= 0) continue;
    const a = -Math.PI / 2 + (i - 3.5) * 0.36;
    const x = Math.cos(a) * R; const y = Math.sin(a) * R;
    const L = 120 + ((t * 160 + i * 37) % 160);
    out.push(<g key={i} opacity={k} transform={`translate(${x},${y}) rotate(${(a * 180) / Math.PI + 90})`}>
      <path d="M-16,0 A16,10 0 0 0 16,0Z" fill={C.paper} /><line x1={0} y1={0} x2={0} y2={-14} stroke={C.paper} strokeWidth={3} />
      <line x1={0} y1={-16} x2={0} y2={-L} stroke={[C.lemon, C.flamingo, C.aqua, C.tangerine][i % 4]} strokeWidth={4} strokeDasharray="8 8" strokeDashoffset={-t * 60} />
    </g>);
  }
  return S(<g>{out}</g>);
});

// ------------------------------------------------------------------ the radio-wave ruler
registerElement('x015_stack', (el, p, t) => {
  const n = kf(el.n, p, 14);
  const H0 = el.h ?? 300; const seg0 = H0 / 14; const w = el.w ?? 26;
  const out: React.ReactNode[] = [];
  for (let i = 0; i < 14; i++) {
    const k = cl(n - i);
    if (k <= 0) continue;
    const y1 = -i * seg0; const y0 = y1 - seg0;
    let d = '';
    for (let j = 0; j <= 16; j++) { const f = j / 16; d += `${j ? 'L' : 'M'}${Math.sin(f * Math.PI * 2) * w * 0.5},${y1 - f * seg0}`; }
    out.push(<g key={i} opacity={k} transform={`translate(0,${(1 - k) * -20})`}>
      <path d={d} fill="none" stroke={i % 2 ? C.aqua : C.lemon} strokeWidth={5} strokeLinecap="round" />
      <line x1={-w * 0.8} y1={y0} x2={w * 0.8} y2={y0} stroke={C.paper} strokeWidth={2} opacity={0.6} />
    </g>);
  }
  return S(<g>{out}<line x1={-w} y1={0} x2={w} y2={0} stroke={C.paper} strokeWidth={4} /></g>);
});

// ------------------------------------------------------------------ population dots (1 dot = 100 million people)
registerElement('x015_dots', (el, p, t) => {
  const n = kf(el.n, p, 43);
  const cols = el.cols ?? 10; const g = el.gap ?? 40; const r = el.r ?? 14;
  const split = el.split ?? 43;
  const rows = Math.ceil((el.max ?? 82) / cols);
  const out: React.ReactNode[] = [];
  for (let i = 0; i < Math.ceil(n); i++) {
    const k = cl(n - i);
    const x = (i % cols - (cols - 1) / 2) * g; const y = (Math.floor(i / cols) - (rows - 1) / 2) * g;
    out.push(<circle key={i} cx={x} cy={y + (1 - k) * 10} r={r * (0.6 + 0.4 * k)} fill={i < split ? C.flamingo : C.aqua} opacity={k} />);
  }
  return S(<g>{out}</g>);
});

export const _unused = [col];
