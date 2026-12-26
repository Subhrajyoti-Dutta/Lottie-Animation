// Stills of a video for checking by eye, without touching src/active.generated.ts (safe next to other work).
//   node tools/qa/stills.mjs 003                    three moments of every scene, contact sheets of 4 x 5
//   node tools/qa/stills.mjs 003 S10 S14            only these scenes, six moments each
//   node tools/qa/stills.mjs 003 S10@0.4 S14@0.9    exact moments (scene fraction), larger pictures
//   node tools/qa/stills.mjs 003 thumbs         the video's thumbnails, thumb-K.jpg
//   QA_Q=0.05,0.95 node tools/qa/stills.mjs 003     other moments of every scene (0.05 = the opening)
// Output: .tmp/stills/NNN/sheet-*.jpg (each picture is labelled with its scene and fraction). QA_CONC = browser tabs (2).
import { bundle } from '@remotion/bundler';
import { renderStill, selectComposition, openBrowser } from '@remotion/renderer';
import webpack from 'webpack';
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
const [vid, ...want] = process.argv.slice(2);
// needs about 2 GB: wait until the laptop has memory to spare (it ran out twice on 2026-12-25)
const freeGb = () => Number(/MemAvailable:\s+(\d+)/.exec(fs.readFileSync('/proc/meminfo', 'utf8'))[1]) / 1048576;
while (freeGb() < 5) { console.log(`waiting: only ${freeGb().toFixed(1)} GB memory free`); await new Promise((r) => setTimeout(r, 30000)); }
const root = process.cwd();
try { execFileSync('python3', ['tools/storage/storage.py', 'ensure', '--lenient'], { stdio: ['ignore', 'ignore', 'inherit'] }); } catch { process.exit(1); } // big files go to the secondary drive
const dir = fs.readdirSync('videos').find((d) => d.startsWith(vid + '-'));
const work = path.join(root, '.tmp/stills', vid); fs.rmSync(work, { recursive: true, force: true }); fs.mkdirSync(work, { recursive: true });
const act = path.join(work, 'active.ts'); fs.writeFileSync(act, `export { video } from '${root}/videos/${dir}/index';\n`);
// stills need no sound: a small public folder with only the pictures and a stub narration
const pub = path.join(work, 'public'); fs.mkdirSync(pub);
for (const f of ['img', 'music', 'sfx', 'fonts']) if (fs.existsSync(`public/${f}`)) fs.symlinkSync(path.join(root, 'public', f), path.join(pub, f));
const serveUrl = await bundle({ entryPoint: path.join(root, 'src/index.ts'), publicDir: pub, outDir: path.join(work, 'bundle'),
  webpackOverride: (c) => ({ ...c, plugins: [...c.plugins, new webpack.NormalModuleReplacementPlugin(/active\.generated$/, act)] }) });
const T = JSON.parse(fs.readFileSync(`videos/${dir}/narration/timing.json`)); const P = T.paragraphs; const FPS = 30;
const tail = (i) => (i < 0 || i >= P.length - 1 || P[i + 1].chapter === P[i].chapter ? 0 : Math.max(0, Math.min(1.2, P[i + 1].start - P[i].end - 2.5)));
const at = (i, q) => { // the same layout as VideoTemplate.tsx
  const p = P[i]; const from = i === 0 ? 0 : Math.round((P[i - 1].end + tail(i - 1)) * FPS); const to = Math.round((i === P.length - 1 ? T.duration : p.end + tail(i)) * FPS);
  const first = i > 0 && P[i - 1].chapter !== p.chapter; const s = first ? Math.max(45, Math.round(p.start * FPS) - from) + 4 : 0;
  return Math.min(to - 1, Math.round(from + s + (to - from - s) * q)); };
const jobs = []; const exact = want.some((w) => w.includes('@'));
P.forEach((p, i) => {
  if (!want.length) for (const q of (process.env.QA_Q ?? '0.3,0.62,0.95').split(',').map(Number)) jobs.push([p.scene, q, at(i, q)]);
  for (const w of want) { const [s, q] = w.split('@'); if (s !== p.scene) continue;
    for (const v of q ? [Number(q)] : [0.08, 0.25, 0.42, 0.6, 0.78, 0.96]) jobs.push([p.scene, v, at(i, v)]); }
});
if (want[0] === 'thumbs') { // the thumbnails instead of scenes
  const browser = await openBrowser('chrome');
  for (let k = 1; k <= JSON.parse(fs.readFileSync(`videos/${dir}/thumbs.json`)).length; k++) await renderStill({ serveUrl, composition: await selectComposition({ serveUrl, id: `V${vid}-thumb${k}`, puppeteerInstance: browser }), imageFormat: 'jpeg', puppeteerInstance: browser, output: path.join(work, `thumb-${k}.jpg`) });
  await browser.close({ silent: true }); fs.rmSync(path.join(work, 'bundle'), { recursive: true, force: true }); fs.rmSync(pub, { recursive: true, force: true }); process.exit(0);
}
const scale = exact ? 0.5 : 0.25; const conc = Number(process.env.QA_CONC ?? 2);
const browser = await openBrowser('chrome'); const comp = await selectComposition({ serveUrl, id: 'V' + vid, puppeteerInstance: browser });
let n = 0; await Promise.all(Array.from({ length: conc }, async () => { while (n < jobs.length) { const k = n++; const [s, q, f] = jobs[k];
  await renderStill({ serveUrl, composition: comp, frame: f, scale, imageFormat: 'jpeg', jpegQuality: 85, puppeteerInstance: browser, output: path.join(work, `f${String(k).padStart(4, '0')}_${s}_${q}.jpg`) }); } }));
await browser.close({ silent: true });
execFileSync('python3', ['-c', `
import glob,sys
from PIL import Image, ImageDraw
F=sorted(glob.glob(sys.argv[1]+'/f*.jpg')); c,r=(2,3) if sys.argv[2]=='1' else (3,5) if len(sys.argv[3])>0 and sys.argv[3]!='all' else (3,5)
w,h=Image.open(F[0]).size
for i in range(0,len(F),c*r):
    S=Image.new('RGB',(c*w+(c-1)*4,r*(h+20)),'white'); d=ImageDraw.Draw(S)
    for j,f in enumerate(F[i:i+c*r]):
        x,y=(j%c)*(w+4),(j//c)*(h+20); S.paste(Image.open(f),(x,y+18)); d.text((x+4,y+3),f.split('_',1)[1][:-4].replace('_',' @ '),fill='black')
    S.save(sys.argv[1]+'/sheet-%02d.jpg'%(i//(c*r)+1),quality=85)
`, work, exact ? '1' : '0', want.length ? 'some' : 'all'], { stdio: 'inherit' });
for (const f of fs.readdirSync(work)) if (/^f\d+_/.test(f)) fs.rmSync(path.join(work, f));
fs.rmSync(path.join(work, 'bundle'), { recursive: true, force: true }); fs.rmSync(pub, { recursive: true, force: true });
console.log(jobs.length, 'stills in', path.relative(root, work));
