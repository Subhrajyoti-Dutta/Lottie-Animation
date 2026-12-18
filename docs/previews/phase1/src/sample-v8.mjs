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

// Vivid palette direction: our own hex values (not sampled from any reference image).
const p = { ...palettes[0], colours: [
  { name: 'Flamingo', hex: '#FF5FA8' }, { name: 'Tangerine', hex: '#FF7F2A' },
  { name: 'Grape', hex: '#8E5BFF' }, { name: 'Aqua Mint', hex: '#2ED8B6' },
  { name: 'Lemon', hex: '#FFCB2E' }, { name: 'Cobalt', hex: '#3D7BFF' },
] };
const C = (i) => p.colours[i].hex;
// v6: stadium eyes, cute smiles with hidden-ish teeth, smaller faces, body gradient, triangle
const v5 = (i, extra) => ({
  colour: C(i), shadeColour: shadeOf(C(i), p), palette: p, eyes: 'pill',
  limbs: 'dark', darkMix: 0.6, limbW: 8, legExtra: 48, armScale: 1.45, shadeOff: 14, noodle: true, blush: '#FF5C8A',
  straightLegs: true, shoes: { upper: p.paper, sole: shadeOf(C(i), p) },
  eyeBoost: 1.15, eyeGap: 1.05, doubleShine: true, light: 'right', softShadow: true, cute: true, mouthSet: 'ref', fullPupil: true, bodyGradient: true, lidScale: 0.45, faceScale: 0.84, ...extra,
});
const cells = [
  ['Six-point star', character({ ...v5(0), shape: 'star6', expression: 'amazed', size: 310 })],
  ['Square', character({ ...v5(2), shape: 'squareBold', expression: 'happy', pose: 'wave', size: 310 })],
  ['Tall rectangle', character({ ...v5(3), shape: 'rect', expression: 'excited', stride: true, size: 310 })],
  ['Circle', character({ ...v5(5), shape: 'circleBig', expression: 'happy', size: 310 })],
  ['Triangle', character({ ...v5(1), shape: 'triangleBig', expression: 'shocked', size: 310 })],
];
const html = `<!doctype html><html><head><style>${font('Fredoka', 'fredoka', 600)}${font('Inter', 'inter', 500)}
*{margin:0;box-sizing:border-box} body{width:1280px;height:720px;background:${p.navy};color:${p.paper};font-family:Inter;position:relative;overflow:hidden;
background-image:linear-gradient(${p.grid} 1.2px,transparent 1.2px),linear-gradient(90deg,${p.grid} 1.2px,transparent 1.2px);background-size:48px 48px}
.row{position:absolute;left:30px;right:30px;bottom:40px;display:flex;align-items:flex-end;justify-content:space-between}
.cell{display:flex;flex-direction:column;align-items:center;gap:6px;font-size:15px}
.dim>div{opacity:.6}</style></head><body>
<div style="position:absolute;left:56px;top:36px"><div style="font-size:13px;letter-spacing:.06em;text-transform:uppercase;opacity:.7;font-weight:500">Style sample v8</div>
<div style="font-family:Fredoka;font-weight:600;font-size:44px">Your mouths, full-height pupils</div>
<div style="font-size:16px;opacity:.8;margin-top:4px;max-width:900px">Smile: wide mouth, gently curved top, deep round bottom, pink tongue, no teeth. Amazed: wide rounded open mouth with a band of top teeth. Pupils now fill the eye from top to bottom.</div></div>
<div class="row">${cells.map(([t, svg, dim]) => `<div class="cell ${dim ? 'dim' : ''}">${svg}<div>${t}</div></div>`).join('')}</div>
</body></html>`;

const b = await chromium.launch();
const pg = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 2 });
await pg.setContent(html);
await pg.evaluate(() => document.fonts.ready);
await pg.screenshot({ path: path.join(here, '..', 'sample-v8-ref-mouths-full-pupils.png') });
await b.close();
console.log('ok');
