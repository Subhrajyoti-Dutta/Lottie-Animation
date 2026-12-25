// Static SVG prototype of the "Behind the Questions" shape characters.
// Design-only: this is a plain string generator for Phase 1 previews.
// The real, prop-driven Remotion component is built in Phase 2 and will
// follow the same geometry and rules.
//
// Coordinate space: every character lives in a 200 x 260 box.
// Light comes from the top-left, so the inner shade sits bottom-right.

let uid = 0;

function mixHex(a, b, t) {
  const h = (x) => [1, 3, 5].map((i) => parseInt(x.slice(i, i + 2), 16));
  const [pa, pb] = [h(a), h(b)];
  return '#' + pa.map((v, i) => Math.round(v + (pb[i] - v) * t).toString(16).padStart(2, '0')).join('');
}

/**
 * Cartoon glove at hand point h. g = { hand, cuff }: a cuff band in the
 * character's colour, then a rounded hand with a thumb and two finger bumps.
 * prev = a point back along the arm, used for direction.
 */
function glove(h, prev, s, g, LW) {
  if (typeof g === 'string') g = { hand: g, cuff: g };
  const ang = (Math.atan2(h[1] - prev[1], h[0] - prev[0]) * 180) / Math.PI;
  const L = LW;
  const line = mixHex(g.hand, '#000000', 0.18); // finger separation lines
  // drawn along +x (the arm direction), then rotated into place; thumb on side s
  const t = s > 0 ? 1 : -1;
  return `<g transform="translate(${r1(h[0])},${r1(h[1])}) rotate(${r1(ang)})">` +
    `<ellipse cx="${r1(L * 0.9)}" cy="${r1(-t * L * 1.05)}" rx="${r1(L * 0.75)}" ry="${r1(L * 0.5)}" transform="rotate(${-t * 35} ${r1(L * 0.9)} ${r1(-t * L * 1.05)})" fill="${g.hand}"/>` +
    `<rect x="${r1(L * 0.5)}" y="${r1(-L * 1.15)}" width="${r1(L * 2.3)}" height="${r1(L * 2.3)}" rx="${r1(L * 1.1)}" fill="${g.hand}"/>` +
    `<path d="M${r1(L * 2.2)},${r1(-L * 0.35)} L${r1(L * 2.75)},${r1(-L * 0.35)} M${r1(L * 2.2)},${r1(L * 0.35)} L${r1(L * 2.75)},${r1(L * 0.35)}" stroke="${line}" stroke-width="1.4" stroke-linecap="round"/>` +
    `<rect x="${r1(-L * 0.15)}" y="${r1(-L * 1.0)}" width="${r1(L * 0.9)}" height="${r1(L * 2.0)}" rx="${r1(L * 0.42)}" fill="${g.cuff}"/>` +
    `</g>`;
}

/** Hair bow at { x, y, colour, size, tilt }: two rounded loops and a knot. */
function bow(b, p) {
  const k = (b.size ?? 16) / 16;
  const shade = mixHex(b.colour, p.deep, 0.3);
  const loop = (s) => `<path d="M0,0 C${s * 6 * k},${-12 * k} ${s * 18 * k},${-12 * k} ${s * 17 * k},${-2 * k} C${s * 18 * k},${9 * k} ${s * 6 * k},${11 * k} 0,0 Z" fill="${b.colour}"/>`;
  return `<g transform="translate(${b.x},${b.y}) rotate(${b.tilt ?? -15})">${loop(-1)}${loop(1)}` +
    `<circle r="${r1(4.6 * k)}" fill="${shade}"/></g>`;
}

/**
 * Hats. anchor = [x, bottom y, half width]. hat = { type, colour, accent }.
 * beanie: dome + folded cuff + pom-pom; stripes: beanie with stripes;
 * cap: dome + brim pointing toward the light side (right).
 */
function hat([x0, y0, w0], h, p) {
  // optional size, offset and tilt so a hat can sit jauntily on a wide head
  const w = w0 * (h.scale ?? 1);
  const x = x0 + (h.dx ?? 0);
  const y = y0 + (h.dy ?? 0);
  const inner = hatInner(x, y, w, h, p);
  return h.tilt ? `<g transform="rotate(${h.tilt} ${x} ${y})">${inner}</g>` : inner;
}
function hatInner(x, y, w, h, p) {
  const shade = mixHex(h.colour, p.deep, 0.3);
  const H = w * 0.95;
  const dome = `M${x - w},${y} Q${x - w},${y - H} ${x},${y - H} Q${x + w},${y - H} ${x + w},${y} Z`;
  if (h.type === 'pointy') {
    // tall knitted "gnome" hat: covers a pointed head, tip flops to one side
    const Hp = h.height ?? w * 2.6;
    const tipX = x - w * 0.55;
    const tipY = y - Hp;
    const cone = `M${x - w},${y} C${x - w * 0.9},${y - Hp * 0.55} ${x - w * 0.2},${y - Hp * 0.85} ${tipX},${tipY} C${x + w * 0.4},${y - Hp * 0.8} ${x + w * 0.95},${y - Hp * 0.45} ${x + w},${y} Z`;
    const cid2 = `h${++mid}`;
    const bands = h.accent2
      ? `<clipPath id="${cid2}"><path d="${cone}"/></clipPath><g clip-path="url(#${cid2})" fill="${h.accent2}">` +
        [0.35, 0.62].map((t) => `<rect x="${x - w * 1.5}" y="${r1(y - Hp * t - 4)}" width="${3 * w}" height="8"/>`).join('') + `</g>`
      : '';
    return `<path d="${cone}" fill="${h.colour}"/>` + bands +
      `<rect x="${x - w - 4}" y="${y - 10}" width="${2 * w + 8}" height="16" rx="8" fill="${shade}"/>` +
      Array.from({ length: Math.floor((2 * w + 4) / 7) }, (_, i) => `<line x1="${r1(x - w + 1 + i * 7)}" y1="${y - 7}" x2="${r1(x - w + 1 + i * 7)}" y2="${y + 3}" stroke="${mixHex(shade, p.deep, 0.3)}" stroke-width="1.6" stroke-linecap="round"/>`).join('') +
      `<circle cx="${r1(tipX)}" cy="${r1(tipY)}" r="${r1(Math.max(7, w * 0.26))}" fill="${h.accent ?? p.paper}"/>`;
  }
  if (h.type === 'cap') {
    return `<path d="${dome}" fill="${h.colour}"/>` +
      `<path d="M${x - w * 0.2},${y - H * 0.98} L${x - w * 0.2},${y}" stroke="${shade}" stroke-width="2.5"/>` +
      `<path d="M${x + w * 0.6},${y - 4} Q${x + w * 1.7},${y - 6} ${x + w * 1.75},${y + 2} Q${x + w * 1.2},${y + 5} ${x + w * 0.6},${y + 3} Z" fill="${shade}"/>` +
      `<rect x="${x - w - 1}" y="${y - 5}" width="${2 * w + 2}" height="8" rx="4" fill="${shade}"/>` +
      `<circle cx="${x}" cy="${y - H}" r="3.5" fill="${shade}"/>`;
  }
  const cid = `h${++mid}`;
  const stripes = h.type === 'stripes'
    ? `<clipPath id="${cid}"><path d="${dome}"/></clipPath><g clip-path="url(#${cid})" fill="${h.accent}">` +
      [0.3, 0.6].map((t) => `<rect x="${x - w}" y="${r1(y - H * t - 4)}" width="${2 * w}" height="7"/>`).join('') + `</g>`
    : '';
  return `<path d="${dome}" fill="${h.colour}"/>` + stripes +
    `<rect x="${x - w - 3}" y="${y - 9}" width="${2 * w + 6}" height="14" rx="7" fill="${shade}"/>` +
    // woolly ribs on the folded cuff
    (h.ribs ? Array.from({ length: Math.floor((2 * w) / 7) }, (_, i) => `<line x1="${r1(x - w + 3 + i * 7)}" y1="${y - 6}" x2="${r1(x - w + 3 + i * 7)}" y2="${y + 2}" stroke="${mixHex(shade, p.deep, 0.3)}" stroke-width="1.6" stroke-linecap="round"/>`).join('') : '') +
    `<circle cx="${x}" cy="${r1(y - H - 4)}" r="${r1(Math.max(6, w * 0.22))}" fill="${h.accent ?? p.paper}"/>`;
}

/**
 * Rounded sneaker, toe pointing outward (side s). Bottom of the sole at y.
 * shoes = { upper, sole }.
 */
function shoe(x, y, s, shoes) {
  const k = shoes.scale ?? 1.5; // chunky sneaker size
  const t = (dx) => r1(x + s * dx * k);
  const v = (dy) => r1(y - dy * k);
  const upper = `<path d="M${t(-9)},${v(4)} L${t(-9)},${v(13)} Q${t(-9)},${v(19)} ${t(-3)},${v(19)} L${t(3)},${v(19)} Q${t(8)},${v(19)} ${t(9)},${v(13)} Q${t(21)},${v(12)} ${t(22)},${v(5)} L${t(22)},${v(4)} Z" fill="${shoes.upper}"/>`;
  const x1 = x + s * -11 * k;
  const x2 = x + s * 24 * k;
  const sole = `<rect x="${r1(Math.min(x1, x2))}" y="${v(6)}" width="${r1(35 * k)}" height="${r1(6.5 * k)}" rx="${r1(3.2 * k)}" fill="${shoes.sole}"/>`;
  return upper + sole;
}
const id = (p) => `${p}${++uid}`;
const r1 = (n) => Math.round(n * 10) / 10;

/** Polygon with rounded corners (radius r), returned as an SVG path. */
function roundedPolygon(pts, r) {
  const n = pts.length;
  let d = '';
  for (let i = 0; i < n; i++) {
    const p = pts[i];
    const prev = pts[(i - 1 + n) % n];
    const next = pts[(i + 1) % n];
    const toPrev = norm(prev[0] - p[0], prev[1] - p[1]);
    const toNext = norm(next[0] - p[0], next[1] - p[1]);
    const a = [p[0] + toPrev[0] * r, p[1] + toPrev[1] * r];
    const b = [p[0] + toNext[0] * r, p[1] + toNext[1] * r];
    d += `${i === 0 ? 'M' : 'L'}${r1(a[0])},${r1(a[1])} Q${r1(p[0])},${r1(p[1])} ${r1(b[0])},${r1(b[1])} `;
  }
  return d + 'Z';
}
function norm(x, y) {
  const l = Math.hypot(x, y);
  return [x / l, y / l];
}

/** Smooth closed path through points (Catmull-Rom converted to Bezier). */
function smoothClosed(pts) {
  const n = pts.length;
  let d = `M${r1(pts[0][0])},${r1(pts[0][1])} `;
  for (let i = 0; i < n; i++) {
    const p0 = pts[(i - 1 + n) % n];
    const p1 = pts[i];
    const p2 = pts[(i + 1) % n];
    const p3 = pts[(i + 2) % n];
    const c1 = [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6];
    const c2 = [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6];
    d += `C${r1(c1[0])},${r1(c1[1])} ${r1(c2[0])},${r1(c2[1])} ${r1(p2[0])},${r1(p2[1])} `;
  }
  return d + 'Z';
}

function starPoints(cx, cy, R, rIn, n = 5) {
  const pts = [];
  for (let i = 0; i < n * 2; i++) {
    const a = (-90 + (i * 180) / n) * (Math.PI / 180);
    const rad = i % 2 === 0 ? R : rIn;
    pts.push([cx + Math.cos(a) * rad, cy + Math.sin(a) * rad]);
  }
  return pts;
}

/**
 * Body shapes. face = centre of the eye line; shoulders = where arms start
 * (hidden behind the body); hips = half distance between legs + their y.
 */
export const SHAPES = {
  circle: {
    d: 'M30,116 a70,70 0 1,0 140,0 a70,70 0 1,0 -140,0 Z',
    face: [100, 100],
    shoulders: [[-62, 138], [62, 138]],
    hips: [24, 176],
  },
  square: {
    d: roundedPolygon([[34, 50], [166, 50], [166, 186], [34, 186]], 26),
    face: [100, 104],
    shoulders: [[-60, 136], [60, 136]],
    hips: [26, 180],
  },
  // Bolder variant (v2 sample): bigger, chunkier body for the same eyes.
  squareBold: {
    hat: [100, 42, 70],
    d: roundedPolygon([[22, 34], [178, 34], [178, 192], [22, 192]], 32),
    face: [100, 92],
    shoulders: [[-70, 132], [70, 132]],
    hips: [30, 186],
  },
  triangle: {
    d: roundedPolygon([[100, 26], [180, 188], [20, 188]], 22),
    face: [100, 132],
    shoulders: [[-46, 150], [46, 150]],
    hips: [26, 182],
  },
  // Six-point star (v5 sample)
  star6: {
    hat: [100, 66, 30],
    d: roundedPolygon(starPoints(100, 118, 90, 56, 6), 10),
    face: [100, 114],
    shoulders: [[-64, 128], [64, 128]],
    hips: [26, 178],
  },
  // Tall rounded rectangle (v5 sample)
  rect: {
    hat: [100, 24, 50],
    d: roundedPolygon([[48, 14], [152, 14], [152, 192], [48, 192]], 30),
    face: [100, 78],
    shoulders: [[-46, 128], [46, 128]],
    hips: [24, 186],
  },
  // Larger-torso variants (v7)
  circleBig: {
    hat: [100, 50, 54],
    d: 'M20,112 a80,80 0 1,0 160,0 a80,80 0 1,0 -160,0 Z',
    face: [100, 98],
    shoulders: [[-70, 132], [70, 132]],
    hips: [26, 186],
  },
  triangleBig: {
    hat: [100, 74, 34],
    d: roundedPolygon([[100, 8], [194, 196], [6, 196]], 24),
    face: [100, 128],
    shoulders: [[-54, 150], [54, 150]],
    hips: [30, 190],
  },
  star: {
    d: roundedPolygon(starPoints(100, 124, 86, 46), 9),
    face: [100, 118],
    shoulders: [[-66, 104], [66, 104]],
    hips: [26, 168],
  },
  // Diamond (v17, the yellow character)
  diamond: {
    // upside-down kite: long upper triangle, short lower triangle
    hat: [100, 40, 26],
    d: roundedPolygon([[100, -6], [180, 124], [100, 208], [20, 124]], 22),
    face: [100, 100],
    shoulders: [[-58, 124], [58, 124]],
    hips: [18, 198],
  },
  // Larger blob (v16, the yellow character)
  blobBig: {
    hat: [98, 40, 52],
    d: smoothClosed(
      [0, 45, 90, 135, 180, 225, 270, 315].map((deg, i) => {
        const rad = [80, 72, 76, 74, 78, 68, 82, 70][i];
        const a = (deg * Math.PI) / 180;
        return [100 + Math.cos(a) * rad * 1.04, 112 + Math.sin(a) * rad];
      }),
    ),
    face: [98, 100],
    shoulders: [[-66, 134], [68, 132]],
    hips: [26, 182],
  },
  blob: {
    d: smoothClosed(
      [0, 45, 90, 135, 180, 225, 270, 315].map((deg, i) => {
        const rad = [74, 66, 70, 68, 72, 62, 76, 64][i];
        const a = (deg * Math.PI) / 180;
        return [100 + Math.cos(a) * rad * 1.02, 116 + Math.sin(a) * rad * 0.98];
      }),
    ),
    face: [98, 102],
    shoulders: [[-60, 136], [62, 134]],
    hips: [24, 178],
  },
};

/**
 * Expressions are pure data: lid coverage/angle, lower lid, brows,
 * pupil gaze and size, mouth and a default pose.
 * Per-side values are [left, right].
 */
export const EXPRESSIONS = {
  neutral: { lid: [0.18, 0.18], ang: 0, brow: [[0, 0], [0, 0]], mouth: 'smallSmile', pose: 'relaxed' },
  happy: { lid: [0.04, 0.04], low: 0.36, ang: 0, gaze: [0, -3], brow: [[4, -6], [4, -6]], mouth: 'smile', pose: 'relaxed' },
  shocked: { lid: [0, 0], ang: 0, eye: 1.16, pupil: 0.6, brow: [[11, -4], [11, -4]], mouth: 'o', pose: 'shrugUp' },
  sad: { lid: [0.32, 0.32], ang: -18, gaze: [0, 4], brow: [[2, -24], [2, -24]], mouth: 'frown', pose: 'droop' },
  worried: { lid: [0.12, 0.12], ang: -12, gaze: [-4, 1], brow: [[7, -26], [7, -26]], mouth: 'wavy', pose: 'hug' },
  angry: { lid: [0.38, 0.38], ang: 24, brow: [[-3, 28], [-3, 28]], mouth: 'grit', pose: 'fists' },
  thinking: { lid: [0.28, 0.18], ang: 0, gaze: [5, -6], brow: [[0, 8], [8, -10]], mouth: 'flat', pose: 'chin' },
  confused: { lid: [0.06, 0.3], ang: 0, gaze: [-3, -3], brow: [[9, -16], [-1, 14]], mouth: 'slant', pose: 'shrug' },
  amazed: { lid: [0, 0], ang: 0, eye: 1.1, pupil: 1.3, sparkle: true, brow: [[12, -8], [12, -8]], mouth: 'o', pose: 'shrugUp' },
  // sleepy faces (added for 007). Cast lids use lidScale 0.45, so 2.4 = fully closed and 1.05 = about half.
  tired: { lid: [1.05, 1.05], low: 0.1, ang: -6, gaze: [0, 3], brow: [[0, -10], [0, -10]], mouth: 'smallSmile', pose: 'droop' },
  asleep: { lid: [2.4, 2.4], ang: 0, gaze: [0, 0], brow: [[0, 0], [0, 0]], mouth: 'smallSmile', pose: 'relaxed' },
  excited: { lid: [0, 0], low: 0.12, ang: 0, eye: 1.08, pupil: 1.15, sparkle: true, brow: [[9, -6], [9, -6]], mouth: 'open', pose: 'armsUp' },
  scared: { lid: [0, 0], ang: -10, eye: 1.12, pupil: 0.7, brow: [[10, -22], [10, -22]], mouth: 'wavy', pose: 'hug' },
  proud: { lid: [0.2, 0.2], low: 0.3, ang: 0, gaze: [0, -4], brow: [[3, -4], [3, -4]], mouth: 'smile', pose: 'relaxed' },
  love: { lid: [0, 0], low: 0.3, ang: 0, pupil: 1.3, sparkle: true, brow: [[8, -8], [8, -8]], mouth: 'smile', pose: 'relaxed' },
};

const CUTE = { smallSmile: 'cuteClosed', smile: 'cuteOpen', open: 'cuteBig' };
// v7 "grin" set: open grins and gasps with visible top teeth, like classic cartoon mouths
// Teeth dropped after review (v9): gasp is a plain open mouth with a tongue.
const REF = { smallSmile: 'cuteClosed', smile: 'dSmile', open: 'dBig', o: 'gaspPlain', grit: 'frown' };
// v11: band smiles, and the v8 gasp with a thin top-teeth band (user preferred v8)
const CURVY = { smallSmile: 'cuteClosed', smile: 'bandCurvy', open: 'bandCurvyBig', o: 'teethGasp' };
const BAND = { smallSmile: 'cuteClosed', smile: 'bandSmile', open: 'bandBig', o: 'teethGasp' };
const GRIN = { smallSmile: 'cuteClosed', smile: 'grin', open: 'grinBig', o: 'gasp' };
let mid = 0;
function cuteOpenMouth(ink, paper, w, h) {
  const cid = `m${++mid}`;
  const d = `M${-w},-1 Q${-w},${-2.5} ${-w + 3},${-2.5} L${w - 3},-2.5 Q${w},-2.5 ${w},-1 Q${w * 0.8},${h} 0,${h} Q${-w * 0.8},${h} ${-w},-1 Z`;
  return `<clipPath id="${cid}"><path d="${d}"/></clipPath><path d="${d}" fill="${ink}" stroke="${ink}" stroke-width="2.5" stroke-linejoin="round"/>` +
    `<g clip-path="url(#${cid})"><rect x="${-w * 0.55}" y="-3" width="${w * 1.1}" height="${(h * 0.22).toFixed(1)}" rx="1.5" fill="${paper}"/>` +
    `<ellipse cx="0" cy="${h}" rx="${w * 0.55}" ry="${h * 0.42}" fill="#FF7E8F"/></g>`;
}

function grinMouth(ink, paper, w, h, tilt) {
  const cid = `g${++mid}`;
  const d = `M${-w},${-tilt} Q0,${-2} ${w},${tilt} Q${w * 0.85},${h} ${w * 0.1},${h} Q${-w * 0.9},${h} ${-w},${-tilt} Z`;
  return `<clipPath id="${cid}"><path d="${d}"/></clipPath><path d="${d}" fill="${ink}" stroke="${ink}" stroke-width="2.5" stroke-linejoin="round"/>` +
    `<g clip-path="url(#${cid})"><path d="M${-w},-8 L${w},-8 L${w},${(h * 0.28 + tilt * 0.4).toFixed(1)} Q0,${(h * 0.34).toFixed(1)} ${-w},${(h * 0.28 - tilt * 0.4).toFixed(1)} Z" fill="${paper}"/>` +
    `<ellipse cx="${(w * 0.15).toFixed(1)}" cy="${h + 1}" rx="${(w * 0.6).toFixed(1)}" ry="${(h * 0.45).toFixed(1)}" fill="#FF7E8F"/></g>`;
}
function gaspMouth(ink, paper, w, h) {
  const cid = `g${++mid}`;
  const d = `M${-w * 0.8},0 Q${-w},${-h * 0.35} 0,${-h * 0.35} Q${w},${-h * 0.35} ${w * 0.8},0 Q${w * 0.7},${h} 0,${h} Q${-w * 0.7},${h} ${-w * 0.8},0 Z`;
  return `<clipPath id="${cid}"><path d="${d}"/></clipPath><path d="${d}" fill="${ink}"/>` +
    `<g clip-path="url(#${cid})"><rect x="${-w}" y="${-h}" width="${2 * w}" height="${(h * 0.85).toFixed(1)}" rx="3" fill="${paper}"/>` +
    `<ellipse cx="0" cy="${h}" rx="${(w * 0.55).toFixed(1)}" ry="${(h * 0.4).toFixed(1)}" fill="#FF7E8F"/></g>`;
}

// v8 mouths. dSmile: wide mouth with a gently curved top edge, deep round
// bottom, small tongue, no teeth. teethGasp: wide rounded open mouth with a
// band of top teeth.
function dSmile(ink, w, h) {
  const cid = `d${++mid}`;
  // v9 shape (chosen): gently curved top edge, deep round bottom
  const d = `M${-w},0 Q${-w},${-3} ${-w + 4},${-3} Q0,${-1} ${w - 4},${-3} Q${w},${-3} ${w},0 C${w},${h * 0.9} ${w * 0.45},${h} 0,${h} C${-w * 0.45},${h} ${-w},${h * 0.9} ${-w},0 Z`;
  return `<clipPath id="${cid}"><path d="${d}"/></clipPath><path d="${d}" fill="${ink}"/>` +
    `<g clip-path="url(#${cid})"><ellipse cx="${(w * 0.1).toFixed(1)}" cy="${(h * 1.02).toFixed(1)}" rx="${(w * 0.62).toFixed(1)}" ry="${(h * 0.42).toFixed(1)}" fill="#FF8FC8"/></g>`;
}
function teethGasp(ink, paper, w, h, teeth = true) {
  const cid = `t${++mid}`;
  const d = `M${-w},${h * 0.15} C${-w},${-h * 0.25} ${-w * 0.5},${-h * 0.3} 0,${-h * 0.3} C${w * 0.5},${-h * 0.3} ${w},${-h * 0.25} ${w},${h * 0.15} C${w},${h * 0.75} ${w * 0.5},${h * 0.8} 0,${h * 0.8} C${-w * 0.5},${h * 0.8} ${-w},${h * 0.75} ${-w},${h * 0.15} Z`;
  return `<clipPath id="${cid}"><path d="${d}"/></clipPath><path d="${d}" fill="${ink}"/>` +
    `<g clip-path="url(#${cid})">` + (teeth ? '' : `<ellipse cx="0" cy="${(h * 0.85).toFixed(1)}" rx="${(w * 0.55).toFixed(1)}" ry="${(h * 0.35).toFixed(1)}" fill="#FF8FC8"/></g>`) + (!teeth ? '' : `<path d="M${-w},${-h} L${w},${-h} L${w},${(-h * 0.02).toFixed(1)} Q0,${(h * 0.06).toFixed(1)} ${-w},${(-h * 0.02).toFixed(1)} Z" fill="${paper}"/></g>`);
}

// v11 smile: one thick curved band of even width with semicircle ends
// (a stroked arc with round caps), with a pink tongue inside its lower middle.
function bandSmile(ink, w, h, t, tongue = true) {
  const mk = `b${++mid}`;
  const arc = `M${-w},0 Q0,${h * 2} ${w},0`;
  return `<mask id="${mk}" maskUnits="userSpaceOnUse" x="-60" y="-40" width="120" height="100"><path d="${arc}" stroke="#fff" stroke-width="${t}" fill="none" stroke-linecap="round"/></mask>` +
    `<path d="${arc}" stroke="${ink}" stroke-width="${t}" fill="none" stroke-linecap="round"/>` +
    (!tongue ? '' : `<g mask="url(#${mk})"><ellipse cx="${(w * 0.08).toFixed(1)}" cy="${(h + t * 0.45).toFixed(1)}" rx="${(w * 0.55).toFixed(1)}" ry="${(t * 0.5).toFixed(1)}" fill="#FF8FC8"/></g>`);
}

const MOUTHS = {
  // v12: curvier band, no tongue
  bandCurvy: (ink) => bandSmile(ink, 19, 11, 11, false),
  bandCurvyBig: (ink) => bandSmile(ink, 22, 13, 13, false),
  bandSmile: (ink) => bandSmile(ink, 20, 6, 12),
  bandBig: (ink) => bandSmile(ink, 23, 7, 14),
  dSmall: (ink) => dSmile(ink, 13, 13),
  dSmile: (ink) => dSmile(ink, 18, 17),
  dBig: (ink) => dSmile(ink, 21, 21),
  teethGasp: (ink, paper) => teethGasp(ink, paper, 17, 22),
  gaspPlain: (ink, paper) => teethGasp(ink, paper, 15, 22, false),
  grin: (ink, paper) => grinMouth(ink, paper, 19, 18, 3),
  grinBig: (ink, paper) => grinMouth(ink, paper, 22, 23, 4),
  gasp: (ink, paper) => gaspMouth(ink, paper, 12, 17),
  // "cute" set (v6): soft smile with tiny upturned corners; open mouths show a
  // thin strip of top teeth that is mostly hidden, plus a small tongue.
  cuteClosed: (ink) => `<path d="M-12,-3 Q-11.5,0 -9,0.5 Q0,8 9,0.5 Q11.5,0 12,-3" stroke="${ink}" stroke-width="3.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`,
  cuteOpen: (ink, paper) => cuteOpenMouth(ink, paper, 10, 11),
  cuteBig: (ink, paper) => cuteOpenMouth(ink, paper, 14, 15),
  smallSmile: (ink) => `<path d="M-8,0 Q0,6 8,0" stroke="${ink}" stroke-width="4.5" fill="none" stroke-linecap="round"/>`,
  smile: (ink) => `<path d="M-14,-3 Q0,13 14,-3" stroke="${ink}" stroke-width="5" fill="none" stroke-linecap="round"/>`,
  o: (ink) => `<ellipse cx="0" cy="4" rx="7.5" ry="10.5" fill="${ink}"/>`,
  frown: (ink) => `<path d="M-11,7 Q0,-4 11,7" stroke="${ink}" stroke-width="4.5" fill="none" stroke-linecap="round"/>`,
  wavy: (ink) => `<path d="M-13,3 q4.3,-6 8.6,0 t8.6,0 t8.6,0" stroke="${ink}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`,
  grit: (ink, paper) => `<rect x="-12" y="-3" width="24" height="10" rx="5" fill="${ink}"/><line x1="-7" y1="2" x2="7" y2="2" stroke="${paper}" stroke-width="2.4" stroke-linecap="round"/>`,
  flat: (ink) => `<path d="M-1,2 L13,0" stroke="${ink}" stroke-width="4.5" fill="none" stroke-linecap="round"/>`,
  slant: (ink) => `<path d="M-10,5 Q0,2 3,0 T12,-3" stroke="${ink}" stroke-width="4.5" fill="none" stroke-linecap="round"/>`,
  open: (ink) => `<path d="M-17,-4 Q0,28 17,-4 Z" fill="${ink}" stroke="${ink}" stroke-width="3" stroke-linejoin="round"/><path d="M-7,11 Q0,5 7,11 Q0,17 -7,11Z" fill="#FF7E8F"/>`,
};

/**
 * Arm poses, relative to the shoulder (sx, sy) for side s (-1 left, +1 right).
 * Returns { c: control point, h: hand point, front: draw over the body }.
 */
function armPose(pose, s, sx, sy, face) {
  const P = (c, h, front = false) => ({ c, h, front });
  switch (pose) {
    case 'wave':
      return s > 0 ? P([sx + 40, sy - 6], [sx + 30, sy - 58]) : P([sx - 24, sy + 12], [sx - 20, sy + 48]);
    case 'armsUp':
      return P([sx + s * 36, sy - 8], [sx + s * 28, sy - 60]);
    case 'shrug':
      return P([sx + s * 22, sy + 30], [sx + s * 42, sy - 10]);
    case 'shrugUp':
      return P([sx + s * 34, sy + 8], [sx + s * 40, sy - 34]);
    case 'droop':
      return P([sx + s * 14, sy + 14], [sx + s * 10, sy + 50]);
    case 'hug':
      return P([sx + s * 22, sy + 26], [sx - s * 18, sy + 34], true);
    case 'fists':
      return P([sx + s * 30, sy + 2], [sx + s * 18, sy + 34]);
    case 'chin':
      return s > 0
        ? P([sx + 26, sy + 44], [face[0] + 14, face[1] + 46], true)
        : P([sx - 24, sy + 12], [sx - 20, sy + 48]);
    case 'point':
      return s > 0 ? P([sx + 30, sy - 2], [sx + 58, sy - 18]) : P([sx - 24, sy + 12], [sx - 20, sy + 48]);
    default: // relaxed
      return P([sx + s * 26, sy + 10], [sx + s * 22, sy + 48]);
  }
}

/**
 * Render one character as an SVG string.
 * @param {object} o
 *  shape, colour, palette, expression, eyes ('capsule' | 'dot' | 'band'),
 *  limbs ('match' | 'paper'), pose (overrides expression pose), size (px height),
 *  shade (bool), shadow (bool), x/y offsets not needed for previews.
 */
export function character(o) {
  const p = o.palette;
  const S = SHAPES[o.shape];
  // Rig overrides (Phase 2): o.E = blended expression object, o.arms = per-side
  // {c,h,front} offsets from the shoulder, o.feet = per-side [dx,dy] foot offsets,
  // o.gaze = pupil offset, o.mouth = mouth key (for talking).
  const E = { ...(o.E ?? EXPRESSIONS[o.expression ?? 'neutral']), ...(o.gaze ? { gaze: o.gaze } : {}), ...(o.mouth ? { mouth: o.mouth } : {}) };
  const base = o.colour;
  const shade = o.shadeColour;
  // limbs: 'match' (body colour), 'paper' (cream) or 'dark' (darker tone of the body)
  const limb = o.limbs === 'paper' ? p.paper : o.limbs === 'dark' ? mixHex(base, p.deep, o.darkMix ?? 0.5) : base;
  const ink = p.ink;
  const pose = o.pose ?? E.pose;
  const eyes = o.eyes ?? 'capsule';
  const fx = S.face[0];
  const fy = S.face[1] + (o.faceDy ?? 0); // move the face down for big eyes on small tops
  const clipBody = id('b');

  // ---- limbs -------------------------------------------------------------
  // proportion options (defaults = Phase 1 look)
  const LW = o.limbW ?? 6; // limb thickness
  const LD = o.light === 'right' ? -1 : 1; // light from top-left (1) or top-right (-1)
  const EXTRA = o.legExtra ?? 0; // extra leg length; moves the ground down
  const AS = o.armScale ?? 1; // arm length multiplier
  const SO = o.shadeOff ?? 11; // inner shade offset
  const arms = S.shoulders.map(([dx, dy], i) => {
    const s = i === 0 ? -1 : 1;
    const sx = 100 + dx;
    const sy = dy;
    const ov = o.arms?.[i];
    const a0 = ov ? { c: [sx + ov.c[0], sy + ov.c[1]], h: [sx + ov.h[0], sy + ov.h[1]], front: !!ov.front } : armPose(pose, s, sx, sy, S.face);
    const sc = (pt) => [sx + (pt[0] - sx) * AS, sy + (pt[1] - sy) * AS];
    const a = a0.front ? a0 : { ...a0, c: sc(a0.c), h: sc(a0.h) };
    // an arm crossing in front of the body uses the shade tone so it stays visible
    const col = a.front && o.limbs === 'match' ? shade : limb;
    // noodle arms: a soft S-curve that ends in a plain round cap (no ball hand)
    const curve = o.noodle
      ? `C${r1(a.c[0])},${r1(a.c[1])} ${r1(a.h[0] - s * 14)},${r1(a.h[1] + (a.h[1] < sy ? 18 : -6))} ${r1(a.h[0])},${r1(a.h[1])}`
      : `Q${r1(a.c[0])},${r1(a.c[1])} ${r1(a.h[0])},${r1(a.h[1])}`;
    const svg = `<path d="M${sx - s * 10},${sy} ${curve}" stroke="${col}" stroke-width="${LW}" fill="none" stroke-linecap="round"/>` +
      (o.noodle ? '' : `<circle cx="${r1(a.h[0])}" cy="${r1(a.h[1])}" r="${r1(LW * 0.95)}" fill="${col}"/>`) +
      (o.gloves ? glove(a.h, [a.h[0] - s * 14, a.h[1] + (a.h[1] < sy ? 18 : -6)], s, o.gloves, LW) : '');
    return { svg, front: a.front };
  });
  const [hx, hy] = S.hips;
  const legs = [-1, 1]
    .map((s) => {
      const x0 = 100 + s * hx;
      // stride: legs spread like a mid-step
      const ft = o.feet?.[s < 0 ? 0 : 1] ?? [0, 0];
      const fx2 = r1(x0 + s * (o.stride ? 22 : 4) + ft[0]);
      const ctrl = o.straightLegs ? `${r1((x0 + fx2) / 2)},${r1(hy + 34 + EXTRA / 2)}` : `${x0 + s * -4},${r1(hy + 34 + EXTRA / 2)}`;
      const legEnd = r1((o.shoes ? 222 + EXTRA : 236 + EXTRA) + ft[1]);
      const leg = `<path d="M${x0},${hy - 14} Q${ctrl} ${fx2},${legEnd}" stroke="${limb}" stroke-width="${LW}" fill="none" stroke-linecap="round"/>`;
      // short socks: a thicker band just above the shoe
      const sock = o.socks
        ? (() => {
            const t0 = 0.86; // short ankle sock
            const ax = x0 + (fx2 - x0) * t0;
            const ay = hy - 14 + (legEnd - (hy - 14)) * t0;
            const sk = typeof o.socks === 'string' ? { main: o.socks, band: o.socks } : o.socks;
            const bx = x0 + (fx2 - x0) * (t0 - 0.035);
            const by = hy - 14 + (legEnd - (hy - 14)) * (t0 - 0.035);
            return `<path d="M${r1(ax)},${r1(ay)} L${fx2},${legEnd}" stroke="${sk.main}" stroke-width="${LW + 3}" stroke-linecap="round"/>` +
              `<path d="M${r1(bx)},${r1(by)} L${r1(ax)},${r1(ay)}" stroke="${sk.band}" stroke-width="${LW + 3.5}" stroke-linecap="round"/>`;
          })()
        : '';
      if (o.shoes) return leg + sock + shoe(fx2, r1(240 + EXTRA + ft[1]), s, o.shoes);
      return leg + `<ellipse cx="${fx2 + s * 5}" cy="${238 + EXTRA}" rx="${r1(LW * 1.7)}" ry="${r1(LW * 0.8)}" fill="${limb}"/>`;
    })
    .join('');

  // ---- body with inner shade (bottom-right) --------------------------------
  const body = o.shade === false
    ? `<path d="${S.d}" fill="${base}"/>`
    : `<clipPath id="${clipBody}"><path d="${S.d}"/></clipPath>` +
      `<path d="${S.d}" fill="${shade}"/>` +
      (o.bodyGradient ? `<linearGradient id="${clipBody}g" x1="${LD > 0 ? 0 : 1}" y1="0" x2="${LD > 0 ? 1 : 0}" y2="0"><stop offset="0.1" stop-color="${base}"/><stop offset="1" stop-color="${mixHex(base, p.deep, 0.22)}"/></linearGradient>` : '') +
      `<g clip-path="url(#${clipBody})"><path d="${S.d}" fill="${o.bodyGradient ? `url(#${clipBody}g)` : base}" transform="translate(${-SO * LD},${-SO * 0.9})"/></g>`;

  // ---- eyes -------------------------------------------------------------
  const EB = o.eyeBoost ?? 1; // overall eye size multiplier
  const EX = 26 * (o.eyeGap ?? EB); // half distance between eye centres
  const scale = (E.eye ?? 1) * EB;
  // capsule = tall; pill = wide horizontal pill
  const RX = (eyes === 'pill' ? 18 : 16) * scale;
  const RY = (eyes === 'pill' ? 11.5 : 21) * scale;
  const gaze = E.gaze ?? [0, 0];
  // fullPupil: pupil diameter equals the eye's height (it fills the eye top to bottom)
  const pr = o.fullPupil ? 11.5 * (E.eye ?? 1) * EB : 9.6 * (E.pupil ?? 1) * EB * (o.pupilBoost ?? 1);
  let eyeSvg = '';
  const eyeClip = id('e');
  let whites = '';
  if (eyes === 'capsule' || eyes === 'pill') {
    whites = [-1, 1].map((s) => `<rect x="${r1(fx + s * EX - RX)}" y="${r1(fy - RY)}" width="${r1(RX * 2)}" height="${r1(RY * 2)}" rx="${r1(eyes === 'pill' ? RY : RX)}"/>`).join('');
  } else if (eyes === 'band') {
    whites = `<rect x="${r1(fx - EX - RX - 3)}" y="${r1(fy - RY)}" width="${r1((EX + RX + 3) * 2)}" height="${r1(RY * 2)}" rx="${r1(RY)}"/>`;
  } else {
    // dot: the eye is the pupil itself, slightly bigger
    whites = [-1, 1].map((s) => `<circle cx="${fx + s * EX}" cy="${fy}" r="${r1(12.5 * scale * (E.pupil ?? 1) ** 0.3)}"/>`).join('');
  }

  // pupils (or dots) + highlight from the top-left
  let pupils = '';
  for (const s of [-1, 1]) {
    const cx = fx + s * EX + (eyes === 'dot' ? gaze[0] * 0.4 : gaze[0]);
    const cy = o.fullPupil ? fy : fy + (eyes === 'dot' ? gaze[1] * 0.4 : gaze[1]) + (eyes === 'dot' ? 0 : 2);
    if (eyes === 'dot') {
      pupils += `<circle cx="${cx}" cy="${cy}" r="${r1(12.5 * scale * (E.pupil ?? 1) ** 0.3)}" fill="${ink}"/>`;
      pupils += `<circle cx="${cx - 3.4}" cy="${cy - 3.6}" r="3" fill="${p.paper}"/>`;
    } else {
      pupils += `<circle cx="${cx}" cy="${cy}" r="${r1(pr)}" fill="${ink}"/>`;
      pupils += `<circle cx="${r1(cx - LD * pr * 0.36)}" cy="${r1(cy - pr * 0.4)}" r="${r1(Math.max(2.2, pr * 0.3))}" fill="${p.paper}"/>`;
      if (E.sparkle || o.doubleShine) pupils += `<circle cx="${r1(cx + LD * pr * 0.4)}" cy="${r1(cy + pr * 0.35)}" r="${r1(Math.max(1.6, pr * 0.14))}" fill="${p.paper}"/>`;
    }
  }
  // lid shapes (used as a mask below)
  let lids = '';
  const top = fy - RY;
  const H = RY * 2;
  for (const [i, s] of [[0, -1], [1, 1]]) {
    const cx = fx + s * EX;
    const W = RX + 6;
    // band eyes share one white shape, so the lid must reach the middle
    const inner = eyes === 'band' ? fx : cx - s * W;
    const outer = cx + s * W;
    const k = Math.tan(((E.ang ?? 0) * Math.PI) / 180) * W;
    const f = E.lid[i] * (o.lidScale ?? 1);
    if (f > 0 || E.ang) {
      const yb = top + f * H;
      lids += `<path d="M${r1(inner)},${r1(top - 12)} L${r1(outer)},${r1(top - 12)} L${r1(outer)},${r1(yb - k)} L${r1(inner)},${r1(yb + k)} Z"/>`;
    }
    if (E.low) {
      const yb = top + H - E.low * (o.lidScale ?? 1) * H;
      lids += `<path d="M${r1(inner)},${r1(top + H + 12)} L${r1(inner)},${r1(yb + 4)} Q${cx},${r1(yb - 8)} ${r1(outer)},${r1(yb + 4)} L${r1(outer)},${r1(top + H + 12)} Z"/>`;
    }
  }
  // Lids work as a mask: white = visible eye, black = covered by the lid.
  // A mask (not body-coloured shapes on top) avoids thin anti-alias fringes.
  eyeSvg += `<mask id="${eyeClip}" maskUnits="userSpaceOnUse" x="-30" y="-30" width="260" height="${290 + EXTRA}">` +
    `<g fill="#fff">${whites}</g><g fill="#000">${lids}</g></mask>` +
    `<g mask="url(#${eyeClip})">` +
    (eyes !== 'dot' ? `<g fill="${p.paper}">${whites}</g>` : '') +
    `<clipPath id="${eyeClip}c">${whites}</clipPath><g clip-path="url(#${eyeClip}c)">${pupils}</g></g>`;

  // brows: short ink strokes; [lift, angle] per side; +angle = inner end down
  let brows = '';
  E.brow.forEach(([lift, ang], i) => {
    const s = i === 0 ? -1 : 1;
    const cx = fx + s * EX;
    const by = top - 9 - lift;
    const k = Math.tan((ang * Math.PI) / 180) * 9;
    const ix = cx - s * 9;
    const ox = cx + s * 9;
    brows += `<path d="M${r1(ox)},${r1(by - k)} Q${cx},${r1(by - 3.5)} ${r1(ix)},${r1(by + k)}" stroke="${ink}" stroke-width="4.2" fill="none" stroke-linecap="round"/>`;
  });
  // lashes: two short flicks at the outer top corner of each eye
  if (o.lashes) {
    for (const s of [-1, 1]) {
      const ex = fx + s * EX + s * RX * 0.72;
      const ey = top + RY * 0.35;
      brows += `<path d="M${r1(ex)},${r1(ey)} l${r1(s * 7)},${-5} M${r1(ex - s * 3)},${r1(ey - 4.5)} l${r1(s * 5)},${-6.5}" stroke="${ink}" stroke-width="3" fill="none" stroke-linecap="round"/>`;
    }
  }

  const mouthDx = o.expression === 'thinking' ? 4 : 0;
  const mouthY = fy + RY + 14;
  // cheeks: soft flat ovals under the outer edge of each eye
  const blush = o.blush
    ? [-1, 1].map((s) => `<ellipse cx="${r1(fx + s * (EX + RX * 0.55))}" cy="${r1(fy + RY + 9)}" rx="9" ry="5" fill="${o.blush}" opacity="0.55"/>`).join('')
    : '';
  const mouth = `<g transform="translate(${fx + mouthDx},${r1(mouthY)})">${MOUTHS[(o.mouthSet === 'curvy' ? CURVY : o.mouthSet === 'band' ? BAND : o.mouthSet === 'ref' ? REF : o.mouthSet === 'grin' ? GRIN : o.cute ? CUTE : {})[E.mouth] ?? E.mouth](ink, p.paper)}</g>`;

  // Ground shadow sits on the side away from the light. Optional soft
  // gradient "cast" shadow behind it (a static radial gradient, cheap to render).
  const shX = 100 + LD * 10;
  const gid = id('gs');
  const soft = o.softShadow
    ? `<radialGradient id="${gid}"><stop offset="0" stop-color="#000000" stop-opacity="0.55"/><stop offset="1" stop-color="${p.deep}" stop-opacity="0"/></radialGradient>` +
      `<ellipse cx="${100 + LD * 48}" cy="${238 + EXTRA}" rx="120" ry="24" fill="url(#${gid})"/>`
    : '';
  const shadow = o.shadow === false ? '' : soft + `<ellipse cx="${shX}" cy="${241 + EXTRA}" rx="58" ry="8.5" fill="${p.deep}" opacity="0.75"/>`;

  const VH = 290 + EXTRA;
  const height = o.size ?? VH; // rendered height in px
  const width = (height * 260) / VH;
  const back = arms.filter((a) => !a.front).map((a) => a.svg).join('');
  const front = arms.filter((a) => a.front).map((a) => a.svg).join('');
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="-30 -30 260 ${VH}" width="${r1(width)}" height="${r1(height)}" style="overflow:visible">` +
    shadow + legs + back + body +
    `<g transform="translate(${fx},${fy}) scale(${o.faceScale ?? 1}) translate(${-fx},${-fy})">` + blush + eyeSvg + brows + mouth + `</g>` +
    front + (o.hat ? hat(S.hat ?? [100, S.face[1] - 70, 40], o.hat, p) : '') + (o.bow ? bow(o.bow, p) : '') + `</svg>`;
}
