// Renders the Phase 1 static preview sheets to PNG with Playwright.
//
// Usage (from the repo root):
//   npm i --prefix /tmp/fonts @fontsource/fredoka @fontsource/inter @fontsource/baloo-2 @fontsource/dm-sans
//   node docs/previews/phase1/src/render.mjs /tmp/fonts/node_modules/@fontsource
//
// Fonts are not committed; they are read from @fontsource packages (OFL-1.1).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
import { character, EXPRESSIONS } from './character.mjs';
import { palettes, shadeOf, contrast, mix } from './palettes.mjs';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const here = path.dirname(fileURLToPath(import.meta.url));
const OUT = path.resolve(here, '..');
const FONT_DIR = process.argv[2] ?? '/tmp/fonts/node_modules/@fontsource';

// ---------- fonts ----------------------------------------------------------
const FONTS = [
  ['Fredoka', 'fredoka', [500, 600, 700]],
  ['Inter', 'inter', [400, 500, 600, 800]],
  ['Baloo 2', 'baloo-2', [600, 700, 800]],
  ['DM Sans', 'dm-sans', [400, 500, 700]],
];
const fontCss = FONTS.flatMap(([family, pkg, weights]) =>
  weights.map((w) => {
    const file = path.join(FONT_DIR, pkg, 'files', `${pkg}-latin-${w}-normal.woff2`);
    const b64 = fs.readFileSync(file).toString('base64');
    return `@font-face{font-family:'${family}';font-weight:${w};src:url(data:font/woff2;base64,${b64}) format('woff2');}`;
  }),
).join('\n');

// ---------- helpers --------------------------------------------------------
const W = 1280;
const H = 720;
const P0 = palettes[0];

const ch = (p, shape, i, expression, extra = {}) => {
  const hex = typeof i === 'string' ? i : p.colours[i % p.colours.length].hex;
  return character({ shape, colour: hex, shadeColour: shadeOf(hex, p), palette: p, expression, ...extra });
};

/** Seeded random so every render is identical. */
function rng(seed) {
  let s = seed;
  return () => ((s = (s * 16807) % 2147483647) - 1) / 2147483646;
}

/** Channel background: navy, faint grid, particles, 2 soft parallax layers. */
function background(p, { w = W, h = H, layers = true, seed = 7 } = {}) {
  const r = rng(seed);
  let parts = '';
  for (let i = 0; i < 26; i++) {
    parts += `<circle cx="${(r() * w).toFixed(0)}" cy="${(r() * h).toFixed(0)}" r="${(1 + r() * 2.2).toFixed(1)}" fill="${p.paper}" opacity="${(0.12 + r() * 0.25).toFixed(2)}"/>`;
  }
  const far = mix(p.navy, p.paper, 0.035);
  const mid = mix(p.navy, p.paper, 0.065);
  const hills = layers
    ? `<path d="M0,${h * 0.72} C${w * 0.15},${h * 0.6} ${w * 0.3},${h * 0.66} ${w * 0.45},${h * 0.7} S${w * 0.8},${h * 0.58} ${w},${h * 0.66} L${w},${h} L0,${h}Z" fill="${far}"/>` +
      `<path d="M0,${h * 0.84} C${w * 0.2},${h * 0.78} ${w * 0.4},${h * 0.86} ${w * 0.6},${h * 0.82} S${w * 0.9},${h * 0.78} ${w},${h * 0.8} L${w},${h} L0,${h}Z" fill="${mid}"/>`
    : '';
  return `<svg class="bg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" style="position:absolute;inset:0">
    <defs><pattern id="g${seed}" width="48" height="48" patternUnits="userSpaceOnUse">
      <path d="M48,0 L0,0 0,48" fill="none" stroke="${p.grid}" stroke-width="1.2"/></pattern></defs>
    <rect width="100%" height="100%" fill="${p.navy}"/>
    <rect width="100%" height="100%" fill="url(#g${seed})"/>
    ${hills}${parts}</svg>`;
}

function page(body, { w = W, h = H, p = P0 } = {}) {
  return `<!doctype html><html><head><style>${fontCss}
    *{box-sizing:border-box;margin:0;padding:0}
    body{width:${w}px;height:${h}px;position:relative;overflow:hidden;background:${p.navy};color:${p.paper};font-family:'Inter';}
    .abs{position:absolute}
    .h{font-family:'Fredoka';font-weight:600}
    .label{font-family:'Inter';font-weight:600;font-size:13px;letter-spacing:.06em;text-transform:uppercase;opacity:.7}
    .row{display:flex;align-items:flex-end}
    .cell{display:flex;flex-direction:column;align-items:center;gap:4px}
    .tag{font-family:'Inter';font-size:14px;font-weight:500;opacity:.85}
  </style></head><body>${body}</body></html>`;
}

// ---------- 1. palette previews -------------------------------------------
function palettePage(p, idx) {
  const cast = [
    ['circle', 0, 'excited'],
    ['square', 1, 'shocked'],
    ['triangle', 2, 'thinking'],
    ['star', 3, 'happy'],
    ['blob', 4, 'worried'],
  ];
  const chars = cast.map(([s, i, e]) => `<div class="cell">${ch(p, s, i, e, { size: 200 })}</div>`).join('');
  // small bar chart in palette colours
  const vals = [0.35, 0.6, 0.85, 0.5, 0.72, 0.95];
  const bars = vals
    .map((v, i) => {
      const c = p.colours[i].hex;
      const hgt = 150 * v;
      return `<rect x="${i * 40}" y="${160 - hgt}" width="28" height="${hgt}" rx="7" fill="${shadeOf(c, p)}"/>` +
        `<rect x="${i * 40}" y="${160 - hgt}" width="24" height="${hgt - 4}" rx="7" fill="${c}"/>`;
    })
    .join('');
  const swatches = p.colours
    .map((c) => {
      const cr = contrast(c.hex, p.navy).toFixed(1);
      return `<div style="display:flex;flex-direction:column;gap:6px;width:140px">
        <div style="height:54px;border-radius:12px;background:${c.hex};position:relative;overflow:hidden">
          <div style="position:absolute;right:0;bottom:0;width:38%;height:100%;background:${shadeOf(c.hex, p)}"></div></div>
        <div style="font-weight:600;font-size:15px">${c.name}</div>
        <div style="font-size:13px;opacity:.75;font-variant-numeric:tabular-nums">${c.hex} · shade ${shadeOf(c.hex, p)}</div>
        <div style="font-size:12px;opacity:.55">contrast on navy ${cr}:1</div></div>`;
    })
    .join('');
  const base = [
    ['Navy (bg)', p.navy],
    ['Grid', p.grid],
    ['Deep (shadow)', p.deep],
    ['Ink', p.ink],
    ['Paper (text)', p.paper],
  ]
    .map(([n, hx]) => `<div style="display:flex;align-items:center;gap:8px;font-size:13px"><span style="width:22px;height:22px;border-radius:6px;background:${hx};border:1px solid ${mix(p.navy, p.paper, 0.25)}"></span><span style="opacity:.8">${n} ${hx}</span></div>`)
    .join('');
  return page(
    `${background(p, { seed: 11 + idx })}
    <div class="abs" style="left:56px;top:40px">
      <div class="label">Palette option ${p.id}</div>
      <div class="h" style="font-size:52px;line-height:1.1">${p.name}</div>
      <div style="font-size:17px;opacity:.8;margin-top:6px;max-width:560px">${p.mood}</div>
    </div>
    <div class="abs" style="right:70px;top:54px;text-align:right">
      <svg width="236" height="166" viewBox="-4 0 240 166">${bars}<line x1="-4" y1="162" x2="236" y2="162" stroke="${p.paper}" stroke-opacity=".35" stroke-width="2"/></svg>
    </div>
    <div class="abs row" style="left:40px;top:205px;gap:6px">${chars}</div>
    <div class="abs" style="left:56px;bottom:30px;display:flex;gap:16px">${swatches}</div>
    <div class="abs" style="right:56px;top:258px;display:flex;flex-direction:column;gap:8px">${base}</div>`,
    { p },
  );
}

// ---------- 2. font pairing previews --------------------------------------
const PAIRS = [
  { id: 1, head: 'Fredoka', hw: 600, body: 'Inter', note: 'Fredoka 600 (rounded, friendly, very legible) + Inter (neutral, built for screens, has tabular numbers).' },
  { id: 2, head: 'Baloo 2', hw: 800, body: 'DM Sans', note: 'Baloo 2 ExtraBold (chunkier, more "poster") + DM Sans (geometric, warm, slightly rounder than Inter).' },
];
function fontPage(f) {
  const p = P0;
  const yellow = p.colours[0].hex;
  const coral = p.colours[1].hex;
  return page(
    `${background(p, { seed: 30 + f.id })}
    <div class="abs" style="left:56px;top:40px">
      <div class="label">Font pairing ${f.id}</div>
      <div style="font-family:'${f.head}';font-weight:${f.hw};font-size:30px;margin-top:2px">${f.head} <span style="font-family:'${f.body}';font-weight:500;opacity:.7;font-size:24px">+ ${f.body}</span></div>
    </div>
    <div class="abs" style="left:56px;top:130px;width:780px;font-family:'${f.head}';font-weight:${f.hw};font-size:84px;line-height:1.02">
      How big is a <span style="color:${yellow}">trillion</span> euros?</div>
    <div class="abs" style="left:56px;top:330px;font-family:'${f.head}';font-weight:${f.hw};font-size:64px;color:${yellow};font-variant-numeric:tabular-nums">€1,000,000,000,000</div>
    <div class="abs" style="left:58px;top:420px;width:640px;font-family:'${f.body}';font-size:20px;line-height:1.5;opacity:.88">
      If you spent one million euros every single day, it would take you more than 2,700 years to spend it all.</div>
    <div class="abs" style="left:58px;top:500px;font-family:'${f.body}';font-size:14px;opacity:.6">Labels and sources · 1 trillion = 1,000,000 × 1,000,000</div>
    <div class="abs" style="left:50%;transform:translateX(-50%);bottom:42px;white-space:nowrap;font-family:'${f.body}';font-weight:700;font-size:34px;padding:10px 22px;border-radius:14px;background:${mix(p.deep, p.navy, 0.3)}cc">
      that's <span style="color:${p.ink};background:${yellow};border-radius:8px;padding:0 8px">one million</span> days of spending</div>
    <div class="abs" style="right:70px;top:170px">${ch(p, 'circle', 1, 'shocked', { size: 280 })}</div>
    <div class="abs" style="right:56px;top:470px;width:330px;font-size:13px;line-height:1.45;opacity:.7;text-align:right">${f.note}</div>
    <div class="abs" style="left:58px;top:560px;font-family:'${f.head}';font-weight:${f.hw};font-size:26px;color:${coral}">0123456789 €$%</div>`,
  );
}

// ---------- 3. character sheets -------------------------------------------
const SHEET_H = 760;
function sheetCast() {
  const p = P0;
  const shapes = ['circle', 'square', 'triangle', 'star', 'blob'];
  const cast = shapes
    .map((s, i) => `<div class="cell">${ch(p, s, i, 'neutral', { size: 230 })}<div class="tag">${s[0].toUpperCase() + s.slice(1)}</div></div>`)
    .join('');
  const c = p.colours[0].hex;
  const steps = [
    ['1. Flat body', ch(p, 'circle', c, 'neutral', { size: 190, shade: false, shadow: false })],
    ['2. + inner shade', ch(p, 'circle', c, 'neutral', { size: 190, shadow: false })],
    ['3. + ground shadow', ch(p, 'circle', c, 'neutral', { size: 190 })],
  ]
    .map(([t, svg]) => `<div class="cell">${svg}<div class="tag">${t}</div></div>`)
    .join('');
  return page(
    `${background(p, { h: SHEET_H, layers: false, seed: 51 })}
    <div class="abs" style="left:56px;top:36px"><div class="label">Character sheet 1 of 3</div>
      <div class="h" style="font-size:44px">The base cast</div>
      <div style="font-size:16px;opacity:.8;margin-top:4px">Five shapes, one rule set: same eyes, same thin limbs, no outline, light from the top-left.</div></div>
    <div class="abs row" style="left:46px;top:150px;gap:14px">${cast}</div>
    <div class="abs" style="left:56px;top:462px"><div class="h" style="font-size:26px">Fake depth, built in 3 steps</div></div>
    <div class="abs row" style="left:46px;top:500px;gap:30px">${steps}</div>
    <div class="abs" style="left:740px;top:520px;width:500px;font-size:15px;line-height:1.55;opacity:.85">
      <svg width="64" height="64" viewBox="0 0 64 64" style="position:absolute;left:0;top:0"><circle cx="14" cy="14" r="9" fill="${c}"/><path d="M24,24 L52,52" stroke="${p.paper}" stroke-width="3.5" stroke-linecap="round"/><path d="M40,52 L52,52 L52,40" stroke="${p.paper}" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
      <div style="margin-left:78px"><b>Inner shade:</b> a copy of the body in a darker tone, peeking out 11 px at the bottom-right. Same offset on every shape.<br>
      <b>Ground shadow:</b> a flat dark ellipse, never blurred.<br>
      <b>Not used:</b> outlines, gradients, glows, blur, 3D.</div></div>`,
    { h: SHEET_H },
  );
}

function sheetEyesLimbs() {
  const p = P0;
  const opts = [
    ['A', 'Capsule', 'capsule', 'Tall white capsules, big ink pupil, top-left shine. Most expressive. Recommended.'],
    ['B', 'Ink dots', 'dot', 'Solid dots with a shine. Simplest and cleanest, but fewer emotions read clearly.'],
    ['C', 'Shared band', 'band', 'One white band holds both pupils. Most unusual silhouette, slightly harder to animate.'],
  ];
  const exprs = ['neutral', 'shocked', 'angry', 'happy'];
  const rows = opts
    .map(([k, name, eyes, note], r) =>
      `<div class="abs" style="left:56px;top:${130 + r * 168}px;width:240px">
         <div class="h" style="font-size:26px">${k}. ${name}</div>
         <div style="font-size:14px;line-height:1.45;opacity:.8;margin-top:4px">${note}</div></div>
       <div class="abs row" style="left:300px;top:${112 + r * 168}px;gap:4px">${exprs
         .map((e, i) => ch(p, ['circle', 'square', 'blob', 'triangle'][i], (i + r) % 6, e, { eyes, size: 170, shadow: true }))
         .join('')}</div>`,
    )
    .join('');
  const limbs = [
    ['Matching colour', 'match', 'Recommended: reads as one object, no black lines.'],
    ['Paper (cream)', 'paper', 'Pops more on navy, but busier in crowds.'],
  ]
    .map(([t, l, n], i) => `<div class="cell" style="width:170px">${ch(p, 'star', 3 + i, 'happy', { limbs: l, pose: 'wave', size: 200 })}<div class="tag">${t}</div><div style="font-size:12.5px;opacity:.65;text-align:center">${n}</div></div>`)
    .join('');
  return page(
    `${background(p, { h: SHEET_H, layers: false, seed: 52 })}
    <div class="abs" style="left:56px;top:36px"><div class="label">Character sheet 2 of 3</div>
      <div class="h" style="font-size:44px">Eye style and limb options</div></div>
    ${rows}
    <div class="abs" style="left:900px;top:40px;width:1px;height:680px;background:${p.grid}"></div>
    <div class="abs" style="left:930px;top:120px"><div class="h" style="font-size:26px;margin-bottom:6px">Limbs</div>
      <div style="font-size:14px;opacity:.8;width:320px;line-height:1.45">Thin (6 px at 260 px tall), gently curved, round dot hands and small oval feet.</div></div>
    <div class="abs row" style="left:925px;top:240px;gap:4px;align-items:flex-start">${limbs}</div>`,
    { h: SHEET_H },
  );
}

function sheetExpressions() {
  const p = P0;
  const names = Object.keys(EXPRESSIONS);
  const shapes = ['circle', 'square', 'triangle', 'star', 'blob'];
  const cell = (e, i) => `<div class="cell" style="width:240px">${ch(p, shapes[i % 5], i % 6, e, { size: 220 })}<div class="tag">${e[0].toUpperCase() + e.slice(1)}</div></div>`;
  const r1 = names.slice(0, 5).map(cell).join('');
  const r2 = names.slice(5).map((e, i) => cell(e, i + 5)).join('');
  return page(
    `${background(p, { h: SHEET_H, layers: false, seed: 53 })}
    <div class="abs" style="left:56px;top:36px"><div class="label">Character sheet 3 of 3</div>
      <div class="h" style="font-size:44px">The 9 expressions</div>
      <div style="font-size:16px;opacity:.8;margin-top:4px">Built only from lids, brows, pupils, mouth and a default arm pose, so every shape gets them for free.</div></div>
    <div class="abs row" style="left:20px;top:150px">${r1}</div>
    <div class="abs row" style="left:140px;top:450px">${r2}</div>`,
    { h: SHEET_H },
  );
}

// ---------- render ---------------------------------------------------------
const jobs = [
  ...palettes.map((p, i) => [`palette-${p.id}.png`, palettePage(p, i), H]),
  ...PAIRS.map((f) => [`fonts-${f.id}.png`, fontPage(f), H]),
  ['characters-1-cast.png', sheetCast(), SHEET_H],
  ['characters-2-eyes-limbs.png', sheetEyesLimbs(), SHEET_H],
  ['characters-3-expressions.png', sheetExpressions(), SHEET_H],
];

const browser = await chromium.launch();
for (const [name, html, h] of jobs) {
  const pg = await browser.newPage({ viewport: { width: W, height: h }, deviceScaleFactor: 2 });
  await pg.setContent(html);
  await pg.evaluate(() => document.fonts.ready);
  await pg.screenshot({ path: path.join(OUT, name) });
  await pg.close();
  console.log('wrote', name);
}
await browser.close();

// print contrast table for the docs
for (const p of palettes) {
  console.log(p.id, p.colours.map((c) => `${c.name} ${contrast(c.hex, p.navy).toFixed(1)}`).join(', '), '| paper', contrast(p.paper, p.navy).toFixed(1));
}
