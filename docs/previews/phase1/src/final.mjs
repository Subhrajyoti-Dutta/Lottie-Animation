// Renders the locked Phase 1 sheets: final cast and 9 expressions.
// Usage: node docs/previews/phase1/src/final.mjs /tmp/fonts/node_modules/@fontsource
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
import { CAST, palette as p, renderMember } from './cast.mjs';
import { EXPRESSIONS } from './character.mjs';

const { chromium } = createRequire(import.meta.url)('playwright');
const here = path.dirname(fileURLToPath(import.meta.url));
const FONT_DIR = process.argv[2] ?? '/tmp/fonts/node_modules/@fontsource';
const font = (fam, pkg, w) =>
  `@font-face{font-family:'${fam}';font-weight:${w};src:url(data:font/woff2;base64,${fs
    .readFileSync(path.join(FONT_DIR, pkg, 'files', `${pkg}-latin-${w}-normal.woff2`))
    .toString('base64')}) format('woff2');}`;

const page = (title, sub, body, h = 720) => `<!doctype html><html><head><style>${font('Fredoka', 'fredoka', 600)}${font('Inter', 'inter', 500)}
*{margin:0;box-sizing:border-box} body{width:1280px;height:${h}px;background:${p.navy};color:${p.paper};font-family:Inter;position:relative;overflow:hidden;
background-image:linear-gradient(${p.grid} 1.2px,transparent 1.2px),linear-gradient(90deg,${p.grid} 1.2px,transparent 1.2px);background-size:48px 48px}
.row{display:flex;align-items:flex-end;justify-content:space-around}
.cell{display:flex;flex-direction:column;align-items:center;gap:2px}
.name{font-family:Fredoka;font-weight:600;font-size:24px}.tag{font-size:13px;opacity:.7}</style></head><body>
<div style="position:absolute;left:56px;top:34px"><div style="font-size:13px;letter-spacing:.06em;text-transform:uppercase;opacity:.7">Behind the Questions · final cast (Phase 1, locked)</div>
<div style="font-family:Fredoka;font-weight:600;font-size:44px">${title}</div>
<div style="font-size:16px;opacity:.8;margin-top:2px;max-width:1100px">${sub}</div></div>${body}</body></html>`;

const shapeName = { star6: 'Six-point star', squareBold: 'Square', rect: 'Tall rectangle', circleBig: 'Circle', diamond: 'Kite', triangleBig: 'Triangle' };
const poses = { stella: { expression: 'amazed' }, bo: { expression: 'happy', pose: 'wave' }, reggie: { expression: 'excited', stride: true }, ollie: { expression: 'happy' }, kiki: { expression: 'excited' }, tess: { expression: 'happy' } };

const castHtml = page(
  'Meet the cast',
  'Three girls, three boys. Girls get eyelashes and a bow; everything else follows the same rules, so any character can play any role.',
  `<div class="row" style="position:absolute;left:0;right:0;bottom:22px">${CAST.map(
    (m) => `<div class="cell">${renderMember(m, { size: 268, ...poses[m.id] })}<div class="name">${m.name}</div><div class="tag">${shapeName[m.shape]}</div></div>`,
  ).join('')}</div>`,
);

const names = Object.keys(EXPRESSIONS).filter((e) => e !== 'amazed');
names.push('amazed');
const exprCell = (e, i) => {
  const m = CAST[i % CAST.length];
  return `<div class="cell" style="width:250px">${renderMember(m, { expression: e, size: 250 })}<div class="name" style="font-size:20px">${e[0].toUpperCase() + e.slice(1)}</div><div class="tag">${m.name}</div></div>`;
};
const exprHtml = page(
  'Expressions',
  'The 9 core expressions plus "amazed", on the final style. Each is pure data, so every character gets all of them.',
  `<div class="row" style="position:absolute;left:0;right:0;top:150px">${names.slice(0, 5).map(exprCell).join('')}</div>
   <div class="row" style="position:absolute;left:0;right:0;top:500px">${names.slice(5).map((e, i) => exprCell(e, i + 5)).join('')}</div>`,
  860,
);

const b = await chromium.launch();
for (const [file, html, h] of [['final-cast.png', castHtml, 720], ['final-expressions.png', exprHtml, 860]]) {
  const pg = await b.newPage({ viewport: { width: 1280, height: h }, deviceScaleFactor: 2 });
  await pg.setContent(html);
  await pg.evaluate(() => document.fonts.ready);
  await pg.screenshot({ path: path.join(here, '..', file) });
  await pg.close();
  console.log('wrote', file);
}
await b.close();
