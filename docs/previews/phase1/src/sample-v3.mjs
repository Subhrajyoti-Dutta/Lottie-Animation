// One-off preview: bolder body + longer limbs sample ("v2"), compared with Phase 1.
// Usage: node docs/previews/phase1/src/sample-v2.mjs /tmp/fonts/node_modules/@fontsource
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
import { character } from './character.mjs';
import { palettes, shadeOf, mix } from './palettes.mjs';

const { chromium } = createRequire(import.meta.url)('playwright');
const here = path.dirname(fileURLToPath(import.meta.url));
const FONT_DIR = process.argv[2] ?? '/tmp/fonts/node_modules/@fontsource';
const font = (fam, pkg, w) =>
  `@font-face{font-family:'${fam}';font-weight:${w};src:url(data:font/woff2;base64,${fs
    .readFileSync(path.join(FONT_DIR, pkg, 'files', `${pkg}-latin-${w}-normal.woff2`))
    .toString('base64')}) format('woff2');}`;

const p = palettes[0];
const C = (i) => p.colours[i].hex;
// v3: dark limbs (darker tone of each body colour), straight legs, sneakers, bigger eyes
const v3 = (i, extra) => ({
  colour: C(i), shadeColour: shadeOf(C(i), p), palette: p, eyes: 'capsule',
  limbs: 'dark', darkMix: 0.42, limbW: 8, legExtra: 60, armScale: 1.5, shadeOff: 14,
  straightLegs: true, shoes: { upper: p.paper, sole: shadeOf(C(i), p) },
  eyeBoost: 1.35, eyeGap: 1.12, doubleShine: true, ...extra,
});
const cells = [
  ['Neutral', character({ ...v3(1), shape: 'squareBold', expression: 'neutral', size: 360 })],
  ['Amazed', character({ ...v3(0), shape: 'circle', expression: 'amazed', size: 360 })],
  ['Excited, mid-step', character({ ...v3(4), shape: 'blob', faceDy: 12, expression: 'excited', stride: true, size: 360 })],
  ['Happy wave', character({ ...v3(3), shape: 'star', expression: 'happy', pose: 'wave', size: 360 })],
];
const html = `<!doctype html><html><head><style>${font('Fredoka', 'fredoka', 600)}${font('Inter', 'inter', 500)}
*{margin:0;box-sizing:border-box} body{width:1280px;height:720px;background:${p.navy};color:${p.paper};font-family:Inter;position:relative;overflow:hidden;
background-image:linear-gradient(${p.grid} 1.2px,transparent 1.2px),linear-gradient(90deg,${p.grid} 1.2px,transparent 1.2px);background-size:48px 48px}
.row{position:absolute;left:30px;right:30px;bottom:40px;display:flex;align-items:flex-end;justify-content:space-between}
.cell{display:flex;flex-direction:column;align-items:center;gap:6px;font-size:15px}
.dim>div{opacity:.6}</style></head><body>
<div style="position:absolute;left:56px;top:36px"><div style="font-size:13px;letter-spacing:.06em;text-transform:uppercase;opacity:.7;font-weight:500">Style sample v3</div>
<div style="font-family:Fredoka;font-weight:600;font-size:44px">Dark limbs, sneakers, bigger eyes</div>
<div style="font-size:16px;opacity:.8;margin-top:4px;max-width:900px">Limbs are a darker tone of each body colour, legs are straight, cream sneakers with a sole in the body's shade, eyes 35% bigger with a double shine.</div></div>
<div class="row">${cells.map(([t, svg, dim]) => `<div class="cell ${dim ? 'dim' : ''}">${svg}<div>${t}</div></div>`).join('')}</div>
</body></html>`;

const b = await chromium.launch();
const pg = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 2 });
await pg.setContent(html);
await pg.evaluate(() => document.fonts.ready);
await pg.screenshot({ path: path.join(here, '..', 'sample-v3-dark-limbs-shoes.png') });
await b.close();
console.log('ok');
