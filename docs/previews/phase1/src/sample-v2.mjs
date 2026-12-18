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
const hex = p.colours[1].hex; // Coral
const base = { colour: hex, shadeColour: shadeOf(hex, p), palette: p, eyes: 'capsule', limbs: 'match' };
const v2 = { ...base, shape: 'squareBold', limbW: 8, legExtra: 70, armScale: 1.55, shadeOff: 15 };

const cells = [
  ['Phase 1 version', character({ ...base, shape: 'square', expression: 'neutral', size: 330 }), true],
  ['v2: neutral', character({ ...v2, expression: 'neutral', size: 400 })],
  ['v2: happy wave', character({ ...v2, expression: 'happy', pose: 'wave', size: 400 })],
  ['v2: excited, mid-step', character({ ...v2, expression: 'excited', stride: true, size: 400 })],
];
const html = `<!doctype html><html><head><style>${font('Fredoka', 'fredoka', 600)}${font('Inter', 'inter', 500)}
*{margin:0;box-sizing:border-box} body{width:1280px;height:720px;background:${p.navy};color:${p.paper};font-family:Inter;position:relative;overflow:hidden;
background-image:linear-gradient(${p.grid} 1.2px,transparent 1.2px),linear-gradient(90deg,${p.grid} 1.2px,transparent 1.2px);background-size:48px 48px}
.row{position:absolute;left:30px;right:30px;bottom:40px;display:flex;align-items:flex-end;justify-content:space-between}
.cell{display:flex;flex-direction:column;align-items:center;gap:6px;font-size:15px}
.dim>div{opacity:.6}</style></head><body>
<div style="position:absolute;left:56px;top:36px"><div style="font-size:13px;letter-spacing:.06em;text-transform:uppercase;opacity:.7;font-weight:500">Style sample v2</div>
<div style="font-family:Fredoka;font-weight:600;font-size:44px">Bolder body, longer limbs</div>
<div style="font-size:16px;opacity:.8;margin-top:4px;max-width:900px">Body 18% bigger, limbs 33% thicker, legs about 2.2x longer, arms 1.55x. Still no outline, capsule eyes, limbs in body colour.</div></div>
<div class="row">${cells.map(([t, svg, dim]) => `<div class="cell ${dim ? 'dim' : ''}">${svg}<div>${t}</div></div>`).join('')}</div>
</body></html>`;

const b = await chromium.launch();
const pg = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 2 });
await pg.setContent(html);
await pg.evaluate(() => document.fonts.ready);
await pg.screenshot({ path: path.join(here, '..', 'sample-v2-bold-long-limbs.png') });
await b.close();
console.log('ok');
