// Video 007's own props (stop sleeping). Each one acts out one idea and takes keyframed values,
// so make_scenes.py lands the action on the narrator's word. Flat shapes, palette colours only,
// light from the top right (shade lower left), no faces on props, no blur.
import React from 'react';
import { registerElement } from '../../shared/engine/registry';
import { kf } from '../../shared/engine/kf';
import { C, col } from '../../shared/brand/palette';
import { S, c01, ez, rnd, label } from '../../shared/engine/props';

const K = (el: any, k: string, p: number, fb = 0) => kf(el[k], p, fb);
const LIMB = '#2A3566';
/** A stable svg id for an element (no hooks: props are drawn from plain functions). */
const uid = (el: any) => {
  const str = JSON.stringify(el);
  let h = 5381;
  for (let i = 0; i < str.length; i++) h = ((h * 33) ^ str.charCodeAt(i)) >>> 0;
  return 'x7' + h.toString(36);
};
const STEEL = '#C9CCDA';
const txt = (s: string, x: number, y: number, size: number, fill: string, o = 1, anchor: 'middle' | 'start' | 'end' = 'middle', font = 'Fredoka', weight = 600) => (
  <text x={x} y={y} textAnchor={anchor} fontFamily={font} fontWeight={weight} fontSize={size} fill={fill} opacity={o}>{s}</text>
);
/** Keyframes read in straight lines (for counters that must run evenly). */
const lin = (v: any, p: number, fb = 0): number => {
  if (v === undefined) return fb;
  if (typeof v === 'number') return v;
  if (p <= v[0][0]) return v[0][1];
  for (let i = 1; i < v.length; i++) {
    if (p <= v[i][0]) { const [a, x] = v[i - 1]; const [b, y] = v[i]; return x + ((y - x) * (p - a)) / Math.max(1e-6, b - a); }
  }
  return v[v.length - 1][1];
};

// ------------------------------------------------------------ the Awake Clock
/** "Hours Awake" readout. v = keyframed hours (straight lines), q = 1 shows "??". */
/** Blend two #rrggbb colours (k = 0 gives a, 1 gives b), so colour changes never snap. */
const mix = (a: string, b: string, k: number) => {
  const h = (c: string, i: number) => parseInt(c.slice(1 + 2 * i, 3 + 2 * i), 16);
  const q = Math.max(0, Math.min(1, k));
  return '#' + [0, 1, 2].map((i) => Math.round(h(a, i) + (h(b, i) - h(a, i)) * q).toString(16).padStart(2, '0')).join('');
};

registerElement('x007_awake', (el, p, t) => {
  const v = Math.max(0, lin(el.v, p, 0));
  const q = K(el, 'q', p, 0);
  const w = el.w ?? 330;
  const h = 150;
  const n = Math.floor(v + 1e-6);
  const qk = ez(c01(q));
  const pulse = (el.v && Array.isArray(el.v) && Math.abs(v - n) < 0.001) ? 0 : 0;
  const hand = (v % 12) * 30;
  return S(
    <g>
      <rect x={-w / 2 - 6} y={-h / 2 + 8} width={w} height={h} rx={30} fill={C.deep} opacity={0.35} />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={30} fill={C.grid} stroke={C.lemon} strokeWidth={6} />
      <g transform={`translate(${-w / 2 + 62},6)`}>
        <circle r={36} fill={C.paper} />
        <line x1={0} y1={0} x2={0} y2={-26} stroke={C.ink} strokeWidth={6} strokeLinecap="round" transform={`rotate(${hand})`} />
        <line x1={0} y1={0} x2={0} y2={-18} stroke={C.flamingo} strokeWidth={5} strokeLinecap="round" transform={`rotate(${hand * 12 + t * 2})`} />
        <circle r={5} fill={C.ink} />
      </g>
      {qk < 0.999 && <g opacity={1 - qk}>{txt(String(n).padStart(2, '0'), 40, 36 + pulse - 24 * qk, 92, C.lemon)}</g>}
      {qk > 0.001 && <g opacity={qk}>{txt('??', 40, 36 + pulse + 24 * (1 - qk), 92, C.lemon)}</g>}
      {txt('Hours Awake', 0, -h / 2 - 18, 30, C.paper, 0.9, 'middle', 'Inter', 600)}
    </g>,
  );
});

// ------------------------------------------------------------ hourglass (sleep pressure)
/** sand = 0..1 of the sand in the glass's own bottom bulb; flip 0..1 turns it over (after a turn, the glass's own
 *  bottom bulb is on top, so the sand falls the other way: lower `sand` to show it running down again);
 *  flow 0..1 shows the trickle; cover 0..1 slides a see-through "caffeine" curtain over the glass. */
registerElement('x007_hourglass', (el, p, t) => {
  const s = (el.s ?? 300) / 300;
  const sand = c01(K(el, 'sand', p, 0));
  const flip = ez(K(el, 'flip', p, 0));
  const flow = c01(K(el, 'flow', p, 0));
  const cover = ez(K(el, 'cover', p, 0));
  const H = 130; // half height of the glass
  const neck = 10;
  const up = flip > 0.5; // the glass's own top bulb is now the lower one
  const bulb = (dir: number) => `M${-neck},0 C${-neck},${dir * 30} ${-92},${dir * 50} ${-92},${dir * 100} L${-92},${dir * H} L${92},${dir * H} L${92},${dir * 100} C${92},${dir * 50} ${neck},${dir * 30} ${neck},0Z`;
  const id = uid(el);
  // sand in each bulb: the bulb that is lower on screen holds a pile, the upper one a flat layer that empties
  const amtB = sand; // own bottom bulb
  const amtT = 1 - sand; // own top bulb
  const layer = (dir: number, amt: number, lower: boolean) => {
    if (amt < 0.01) return null;
    if (!lower) {
      // flat layer against the far end of the bulb (towards dir * H)
      const depth = amt * (H - 20);
      return dir < 0 ? <rect x={-100} y={-H - 4} width={200} height={depth + 10} fill={C.lemon} /> : <rect x={-100} y={H - depth - 6} width={200} height={depth + 10} fill={C.lemon} />;
    }
    // a pile that rises from the far end toward the neck
    const yS = dir * (H - 6 - amt * (H - 26));
    return <path d={`M-110,${dir * (H + 4)} L-110,${yS + dir * 26} Q0,${yS - dir * 18} 110,${yS + dir * 26} L110,${dir * (H + 4)}Z`} fill={C.lemon} />;
  };
  const srcAmt = up ? amtB : amtT;
  const dst = up ? -1 : 1; // the stream runs from the neck toward this end (own coordinates)
  const dstAmt = up ? amtT : amtB;
  const reach = H - 6 - dstAmt * (H - 26);
  return S(
    <g transform={`scale(${s}) rotate(${flip * 180})`}>
      <defs>
        <clipPath id={id + 't'}><path d={bulb(-1)} /></clipPath>
        <clipPath id={id + 'b'}><path d={bulb(1)} /></clipPath>
      </defs>
      <path d={bulb(-1)} fill={C.paper} opacity={0.14} />
      <path d={bulb(1)} fill={C.paper} opacity={0.14} />
      <g clipPath={`url(#${id}t)`}>{layer(-1, amtT, up)}</g>
      <g clipPath={`url(#${id}b)`}>{layer(1, amtB, !up)}</g>
      {flow > 0.05 && srcAmt > 0.02 && flip < 0.02 || flow > 0.05 && srcAmt > 0.02 && flip > 0.98 ? <>
        {Array.from({ length: 6 }, (_, i) => {
          const u = ((t * 1.6 + i / 6) % 1);
          return <circle key={i} cx={Math.sin(i * 3.1) * 1.5} cy={dst * u * (reach - 4)} r={3.5} fill={C.lemon} opacity={flow} />;
        })}
        <rect x={-2.5} y={dst > 0 ? 0 : -Math.max(0, reach - 6)} width={5} height={Math.max(0, reach - 6)} fill={C.lemon} opacity={0.75 * flow} />
      </> : null}
      <path d={bulb(-1)} fill="none" stroke={C.paper} strokeWidth={7} strokeLinejoin="round" />
      <path d={bulb(1)} fill="none" stroke={C.paper} strokeWidth={7} strokeLinejoin="round" />
      <rect x={-120} y={-H - 22} width={240} height={24} rx={10} fill={C.tangerine} />
      <rect x={-120} y={H - 2} width={240} height={24} rx={10} fill={C.tangerine} />
      {cover > 0.01 && (
        <g transform={`rotate(${-flip * 180})`}>
          <rect x={-110} y={-H - 10} width={220 * cover} height={2 * H + 20} rx={18} fill={C.grape} opacity={0.72} />
          {Array.from({ length: 5 }, (_, i) => <line key={i} x1={-110 + (i + 0.5) * 44 * cover} y1={-H} x2={-110 + (i + 0.5) * 44 * cover} y2={H} stroke={C.deep} strokeWidth={4} opacity={0.25} />)}
          {cover > 0.9 && txt('Caffeine', 0, 12, 40, C.paper, ez((cover - 0.9) / 0.1))}
        </g>
      )}
    </g>,
  );
});

// ------------------------------------------------------------ brain (side view)
/** A side-view brain outline (front to the right). Values 0..1: amy (alarm bell glow, flamingo), front (prefrontal,
 *  cobalt), thal (thalamus, tangerine), hippo (memory area, grape), dots (neuron grid), off (fraction of dots
 *  napping, they flicker off in small groups), waves (slow waves rolling across), amyloid (grape specks),
 *  link (line between the alarm and the front: 1 strong, 0 gone), ring (bell shakes). */
const BRAIN = 'M-250,40 C-290,-30 -250,-140 -150,-175 C-80,-215 30,-215 110,-185 C200,-155 270,-90 265,0 C262,55 230,90 180,100 C150,140 90,150 40,130 C0,160 -70,160 -110,130 C-170,140 -235,110 -250,40Z';
const STEM = 'M-30,120 C-25,170 -20,210 -10,250 L30,250 C25,210 30,170 35,130Z';
const FOLDS = ['M-180,-90 C-140,-120 -100,-110 -70,-140', 'M-40,-170 C-20,-120 30,-130 50,-90', 'M120,-150 C100,-100 150,-80 140,-30', 'M-200,10 C-150,-20 -110,20 -60,-10', 'M60,40 C100,10 160,40 200,10', 'M-120,80 C-80,60 -40,90 0,70'];
registerElement('x007_brain', (el, p, t) => {
  const s = (el.s ?? 520) / 520;
  const id = uid(el);
  const amy = c01(K(el, 'amy', p, 0));
  const front = c01(K(el, 'front', p, 0));
  const thal = c01(K(el, 'thal', p, 0));
  const hippo = c01(K(el, 'hippo', p, 0));
  const dots = c01(K(el, 'dots', p, 0));
  const off = c01(K(el, 'off', p, 0));
  const waves = c01(K(el, 'waves', p, 0));
  const amyloid = c01(K(el, 'amyloid', p, 0));
  const link = K(el, 'link', p, -1);
  const ring = c01(K(el, 'ring', p, 0));
  const big = K(el, 'bell', p, 1); // bell size
  const glow = (cx: number, cy: number, r: number, c: string, k: number) => k > 0.01 && (
    <g opacity={k}>
      <circle cx={cx} cy={cy} r={r * (1.5 + 0.12 * Math.sin(t * 3))} fill={c} opacity={0.25} />
      <circle cx={cx} cy={cy} r={r} fill={c} />
    </g>
  );
  const grid: [number, number][] = [];
  for (let gy = -170; gy <= 130; gy += 34) for (let gx = -250; gx <= 260; gx += 34) grid.push([gx + ((gy / 34) % 2 ? 17 : 0), gy]);
  return S(
    <g transform={`scale(${s})`}>
      <defs><clipPath id={id}><path d={BRAIN} /></clipPath></defs>
      <path d={STEM} fill={C.flamingo} opacity={0.55} />
      <path d={BRAIN} fill="#F79FC4" />
      <g clipPath={`url(#${id})`}>
        <circle cx={-260} cy={160} r={330} fill={C.deep} opacity={0.1} />
        {FOLDS.map((d, i) => <path key={i} d={d} fill="none" stroke="#D9729F" strokeWidth={9} strokeLinecap="round" />)}
        {dots > 0.01 && grid.map(([x, y], i) => {
          const grp = Math.floor(rnd(Math.floor((x + 300) / 102) * 7 + Math.floor((y + 200) / 102), 5) * 100);
          const nap = grp < off * 100 && (Math.sin(t * 2.2 + grp) > -0.2);
          return <circle key={i} cx={x} cy={y} r={7} fill={nap ? C.ink : C.lemon} opacity={dots * (nap ? 0.55 : 0.9)} />;
        })}
        {waves > 0.01 && [0, 1, 2].map((i) => {
          const x0 = -320 + (((t * 70 + i * 220) % 660));
          return <path key={i} d={`M${x0 - 90},40 C${x0 - 60},-120 ${x0 - 30},-120 ${x0},40 C${x0 + 30},200 ${x0 + 60},200 ${x0 + 90},40`} fill="none" stroke={C.cobalt} strokeWidth={14} opacity={0.75 * waves} />;
        })}
        {amyloid > 0.01 && Array.from({ length: 26 }, (_, i) => {
          const k = c01(amyloid * 26 - i);
          return k > 0 && <circle key={i} cx={-140 + rnd(i, 3) * 190} cy={10 + rnd(i, 4) * 100} r={7 * ez(k)} fill={C.grape} />;
        })}
      </g>
      {glow(140, -60, 54, C.cobalt, front)}
      {glow(-20, 10, 34, C.tangerine, thal)}
      {glow(-90, 70, 32, C.grape, hippo)}
      {link > -0.5 && <path d="M30,70 C80,40 110,0 130,-40" fill="none" stroke={C.paper} strokeWidth={10} strokeLinecap="round"
        strokeDasharray={link < 0.6 ? `${8 + link * 30} ${26 - link * 20}` : undefined} opacity={0.3 + 0.7 * c01(link)} />}
      {amy > 0.01 && (
        <g transform={`translate(20,80) rotate(${Math.sin(t * 22) * 14 * ring}) scale(${big})`} opacity={amy}>
          <circle r={58} fill={C.flamingo} opacity={0.22 + 0.1 * Math.sin(t * 4)} />
          <path d="M-26,14 C-26,-12 -18,-30 0,-30 C18,-30 26,-12 26,14 L32,22 L-32,22Z" fill={C.flamingo} stroke={C.paper} strokeWidth={4} strokeLinejoin="round" />
          <circle cy={28} r={7} fill={C.paper} />
          {ring > 0.05 && [1, -1].map((d) => <path key={d} d={`M${d * 40},-20 Q${d * 52},0 ${d * 40},20 M${d * 52},-30 Q${d * 68},0 ${d * 52},30`} fill="none" stroke={C.flamingo} strokeWidth={5} strokeLinecap="round" opacity={ring * (0.5 + 0.5 * Math.sin(t * 9))} />)}
        </g>
      )}
      <path d={BRAIN} fill="none" stroke={C.paper} strokeWidth={8} strokeLinejoin="round" />
    </g>,
  );
});

// ------------------------------------------------------------ animals (faceless, flat)
/** A rat seen from the side, facing right. walk 0..1 moves the legs, reach 0..1 stretches a front paw forward,
 *  dim 0..1 fades it to an outline (never shown hurt). flip mirrors it. */
registerElement('x007_rat', (el, p, t) => {
  const s = (el.s ?? 200) / 200;
  const walk = c01(K(el, 'walk', p, 0));
  const reach = ez(K(el, 'reach', p, 0));
  const dim = c01(K(el, 'dim', p, 0));
  const body = '#B9B4C9';
  const leg = (x: number, ph: number) => {
    const a = Math.sin(t * 9 + ph) * 18 * walk;
    return <line x1={x} y1={20} x2={x + Math.sin((a * Math.PI) / 180) * 30} y2={48} stroke={LIMB} strokeWidth={9} strokeLinecap="round" />;
  };
  const bob = Math.abs(Math.sin(t * 9)) * 4 * walk;
  return S(
    <g transform={`scale(${(el.flip ? -1 : 1) * s},${s}) translate(0,${-bob})`} opacity={1 - dim * 0.55}>
      <path d={`M-70,10 C-120,20 -150,0 -175,-20`} fill="none" stroke="#E8A6BE" strokeWidth={8} strokeLinecap="round" />
      {leg(-40, 0)}{leg(-10, 2)}
      <line x1={50} y1={18} x2={50 + 46 * reach} y2={44 - 30 * reach} stroke={LIMB} strokeWidth={9} strokeLinecap="round" />
      {leg(30, 1)}
      <ellipse cx={0} cy={0} rx={78} ry={42} fill={body} fillOpacity={1 - dim} stroke={dim > 0.01 ? C.paper : 'none'} strokeWidth={dim * 5} />
      <path d="M50,-26 C90,-30 112,-6 122,8 C100,20 70,24 48,18Z" fill={body} fillOpacity={1 - dim} stroke={dim > 0.01 ? C.paper : 'none'} strokeWidth={dim * 5} />
      <circle cx={58} cy={-36} r={18} fill="#E8A6BE" opacity={1 - dim} />
      <circle cx={122} cy={8} r={7} fill="#E8A6BE" opacity={1 - dim} />
      <ellipse cx={-20} cy={18} rx={60} ry={18} fill={C.deep} opacity={0.12 * (1 - dim)} />
    </g>,
  );
});

/** A fruit fly from above. sparks 0..1 = harmful molecules building up in the gut (tangerine specks); dim 0..1. */
registerElement('x007_fly', (el, p, t) => {
  const s = (el.s ?? 160) / 160;
  const sparks = c01(K(el, 'sparks', p, 0));
  const dim = c01(K(el, 'dim', p, 0));
  const fl = Math.sin(t * 40) * 6;
  return S(
    <g transform={`scale(${s})`} opacity={1 - dim * 0.6}>
      {[-1, 1].map((d) => <ellipse key={d} cx={d * 46} cy={-14} rx={46} ry={22 + fl * 0.3} transform={`rotate(${d * 25})`} fill={C.paper} opacity={0.4} stroke={C.paper} strokeWidth={3} />)}
      {[-1, 1].flatMap((d) => [-20, 0, 20].map((y) => <line key={d + '' + y} x1={d * 14} y1={y} x2={d * 44} y2={y + 18} stroke={LIMB} strokeWidth={5} strokeLinecap="round" />))}
      <ellipse cx={0} cy={22} rx={22} ry={44} fill={C.tangerine} />
      <ellipse cx={0} cy={-26} rx={20} ry={18} fill="#C96320" />
      <circle cx={-14} cy={-38} r={9} fill={C.red} /><circle cx={14} cy={-38} r={9} fill={C.red} />
      {[0, 1, 2].map((i) => <line key={i} x1={-16} y1={14 + i * 14} x2={16} y2={14 + i * 14} stroke={C.deep} strokeWidth={4} opacity={0.3} />)}
      {sparks > 0.01 && Array.from({ length: 12 }, (_, i) => {
        const k = c01(sparks * 12 - i);
        return k > 0 && <circle key={i} cx={(rnd(i, 1) - 0.5) * 26} cy={10 + rnd(i, 2) * 50} r={4 + 3 * Math.abs(Math.sin(t * 6 + i))} fill={C.lemon} opacity={k} />;
      })}
    </g>,
  );
});

/** A mouse from the side (smaller, rounder than the rat), with the same gut sparks. */
registerElement('x007_mouse', (el, p, t) => {
  const s = (el.s ?? 150) / 150;
  const sparks = c01(K(el, 'sparks', p, 0));
  return S(
    <g transform={`scale(${(el.flip ? -1 : 1) * s},${s})`}>
      <path d="M-50,10 C-90,10 -100,-20 -120,-30" fill="none" stroke="#E8A6BE" strokeWidth={6} strokeLinecap="round" />
      <ellipse cx={0} cy={0} rx={56} ry={36} fill={STEEL} />
      <path d="M36,-20 C64,-22 82,-4 88,6 C70,16 50,18 34,14Z" fill={STEEL} />
      <circle cx={34} cy={-36} r={18} fill="#E8A6BE" /><circle cx={88} cy={6} r={6} fill="#E8A6BE" />
      {[-20, 20].map((x) => <line key={x} x1={x} y1={28} x2={x + 4} y2={42} stroke={LIMB} strokeWidth={7} strokeLinecap="round" />)}
      {sparks > 0.01 && Array.from({ length: 9 }, (_, i) => {
        const k = c01(sparks * 9 - i);
        return k > 0 && <circle key={i} cx={-24 + rnd(i, 5) * 44} cy={-6 + rnd(i, 6) * 24} r={4 + 2 * Math.abs(Math.sin(t * 6 + i))} fill={C.lemon} opacity={k} />;
      })}
    </g>,
  );
});

/** The rat disc: a round platform over a tray of shallow water. spin = keyframed degrees (the divider turns). */
registerElement('x007_disc', (el, p, t) => {
  const r = el.r ?? 260;
  const a = K(el, 'spin', p, 0);
  const tray = el.tray !== false;
  return S(
    <g>
      {tray && <>
        <ellipse cx={0} cy={60} rx={r * 1.35} ry={r * 0.36} fill={C.cobalt} opacity={0.55} />
        {[0, 1, 2].map((i) => <ellipse key={i} cx={0} cy={60} rx={r * (0.6 + 0.25 * i) + 10 * Math.sin(t * 2 + i)} ry={r * (0.15 + 0.06 * i)} fill="none" stroke={C.aqua} strokeWidth={3} opacity={0.5} />)}
        <path d={`M${-r * 1.35},60 L${-r * 1.35},90 A${r * 1.35},${r * 0.36} 0 0 0 ${r * 1.35},90 L${r * 1.35},60`} fill={C.grid} opacity={0.9} />
      </>}
      <rect x={-10} y={0} width={20} height={70} fill={STEEL} />
      <ellipse cx={0} cy={0} rx={r} ry={r * 0.28} fill={C.paper} />
      <ellipse cx={-r * 0.25} cy={r * 0.06} rx={r * 0.8} ry={r * 0.2} fill={C.deep} opacity={0.08} />
      <line x1={-Math.cos((a * Math.PI) / 180) * r} y1={-Math.sin((a * Math.PI) / 180) * r * 0.28} x2={Math.cos((a * Math.PI) / 180) * r} y2={Math.sin((a * Math.PI) / 180) * r * 0.28}
        stroke={C.tangerine} strokeWidth={10} strokeLinecap="round" />
      <ellipse cx={0} cy={0} rx={r} ry={r * 0.28} fill="none" stroke={STEEL} strokeWidth={6} />
    </g>,
  );
});

// ------------------------------------------------------------ study cards
/** A lab card for a study: year (big), who (one line), and up to two short lines. w/h size. */
registerElement('x007_card', (el, p, t) => {
  const w = el.w ?? 520;
  const h = el.h ?? 300;
  const lines: string[] = el.lines ?? [];
  const accent = col(el.color ?? 'grape');
  return S(
    <g transform={`rotate(${(el.tilt ?? -2) + Math.sin(t * 0.8) * 0.6})`}>
      <rect x={-w / 2 - 8} y={-h / 2 + 10} width={w} height={h} rx={26} fill={C.deep} opacity={0.35} />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={26} fill={C.paper} />
      <path d={`M${-w / 2},${-h / 2 + 26} Q${-w / 2},${-h / 2} ${-w / 2 + 26},${-h / 2} L${w / 2 - 26},${-h / 2} Q${w / 2},${-h / 2} ${w / 2},${-h / 2 + 26} L${w / 2},${-h / 2 + 70} L${-w / 2},${-h / 2 + 70}Z`} fill={accent} />
      {txt('Study', -w / 2 + 30, -h / 2 + 48, 32, C.paper, 1, 'start', 'Inter', 700)}
      {txt(String(el.year ?? ''), w / 2 - 30, -h / 2 + 52, 44, C.paper, 1, 'end')}
      {txt(el.who ?? '', 0, -h / 2 + 140, el.whoSize ?? 46, C.ink)}
      {lines.map((s, i) => txt(s, 0, -h / 2 + 200 + i * 48, 36, '#4A5178', 1, 'middle', 'Inter', 600))}
    </g>,
  );
});

// ------------------------------------------------------------ alcohol gauge
/** A dial from 0 to 0.12 % blood alcohol. v = keyframed value; marks at 0.05 and 0.1 light up as the needle passes. */
registerElement('x007_gauge', (el, p, t) => {
  const r = el.r ?? 230;
  const v = Math.max(0, K(el, 'v', p, 0));
  const max = 0.12;
  const ang = (x: number) => -180 + (Math.min(x, max) / max) * 180;
  const pt = (x: number, rr: number) => [Math.cos((ang(x) * Math.PI) / 180) * rr, Math.sin((ang(x) * Math.PI) / 180) * rr];
  const arc = (a: number, b: number, rr: number) => { const [x0, y0] = pt(a, rr); const [x1, y1] = pt(b, rr); return `M${x0},${y0} A${rr},${rr} 0 0 1 ${x1},${y1}`; };
  const [nx, ny] = pt(v, r * 0.82);
  const wob = Math.sin(t * 7) * 0.4;
  return S(
    <g>
      <path d={arc(0, max, r)} fill="none" stroke={C.grid} strokeWidth={46} />
      <path d={arc(0, 0.05, r)} fill="none" stroke={C.aqua} strokeWidth={30} />
      <path d={arc(0.05, 0.1, r)} fill="none" stroke={C.lemon} strokeWidth={30} />
      <path d={arc(0.1, max, r)} fill="none" stroke={C.red} strokeWidth={30} />
      {[0.05, 0.1].map((m) => { const [x, y] = pt(m, r + 50); const on = ez((v - m + 0.004) / 0.004); return <g key={m}>{txt(m === 0.05 ? '0.05%' : '0.1%', x, y + 10, 40, on > 0.5 ? C.lemon : C.paper, 0.5 + 0.5 * on)}</g>; })}
      <line x1={0} y1={0} x2={nx} y2={ny} stroke={C.paper} strokeWidth={12} strokeLinecap="round" transform={`rotate(${wob})`} />
      <circle r={24} fill={C.paper} />
      <rect x={-130} y={34} width={260} height={84} rx={20} fill={C.grid} stroke={C.paper} strokeWidth={4} />
      {txt(`${v.toFixed(2)}%`, 0, 94, 56, C.lemon)}
    </g>,
  );
});

/** A reaction buzzer: a lamp that lights (light 0..1) and a big button pressed down (press 0..1). */
registerElement('x007_buzzer', (el, p, t) => {
  const light = c01(K(el, 'light', p, 0));
  const press = ez(K(el, 'press', p, 0));
  return S(
    <g>
      <rect x={-12} y={-210} width={24} height={110} fill={STEEL} />
      <circle cx={0} cy={-230} r={44} fill={C.grid} stroke={C.paper} strokeWidth={6} />
      {light > 0.001 && <circle cx={0} cy={-230} r={41} fill={C.lemon} opacity={light} />}
      {light > 0.001 && <circle cx={0} cy={-230} r={70 + 6 * Math.sin(t * 8)} fill={C.lemon} opacity={0.25 * light} />}
      <rect x={-110} y={-20} width={220} height={60} rx={14} fill={C.grid} stroke={C.paper} strokeWidth={4} />
      <ellipse cx={0} cy={-26 + press * 18} rx={72} ry={26} fill={C.red} />
      <rect x={-72} y={-26 + press * 18} width={144} height={Math.max(0, 22 - press * 18)} fill={C.red} />
      <ellipse cx={0} cy={-4} rx={72} ry={24} fill="#B5302C" opacity={0.0} />
    </g>,
  );
});

// ------------------------------------------------------------ body clock wheel
/** Sun and Moon on a slowly turning wheel behind a hill line. a = keyframed degrees (0: Sun at top, 180: Moon at top). */
registerElement('x007_wheel', (el, p, t) => {
  const r = el.r ?? 260;
  const a = K(el, 'a', p, 0);
  const id = uid(el);
  const at = (deg: number) => [Math.sin((deg * Math.PI) / 180) * r, -Math.cos((deg * Math.PI) / 180) * r];
  const [sx, sy] = at(a);
  const [mx, my] = at(a + 180);
  return S(
    <g>
      <defs><clipPath id={id}><rect x={-r * 1.6} y={-r * 1.6} width={r * 3.2} height={r * 1.6 + 20} /></clipPath></defs>
      <g clipPath={`url(#${id})`}>
        <circle r={r} fill="none" stroke={C.paper} strokeWidth={3} strokeDasharray="10 14" opacity={0.35} />
        <g transform={`translate(${sx},${sy})`}>
          <circle r={70 + 4 * Math.sin(t * 2)} fill={C.lemon} opacity={0.22} />
          {Array.from({ length: 10 }, (_, i) => <line key={i} x1={0} y1={-62} x2={0} y2={-84} stroke={C.lemon} strokeWidth={8} strokeLinecap="round" transform={`rotate(${i * 36 + t * 10})`} />)}
          <circle r={52} fill={C.lemon} />
        </g>
        <g transform={`translate(${mx},${my})`}>
          <circle r={48} fill={C.paper} />
          <circle cx={-20} cy={10} r={42} fill={C.navy} />
        </g>
      </g>
      <path d={`M${-r * 1.6},18 Q${-r * 0.6},-14 0,10 T${r * 1.6},6 L${r * 1.6},40 L${-r * 1.6},40Z`} fill={C.grid} />
    </g>,
  );
});

// ------------------------------------------------------------ the two-force chart
/** The two forces over 48 hours awake. k draws the lines on (0..1); show: 'both' | 'pressure' | 'clock';
 *  felt 0..1 adds the "how awake you feel" line (clock minus pressure) with a second-wind bump;
 *  dash 0..1 adds a dashed pressure line that keeps climbing. now = keyframed hour marker. */
registerElement('x007_chart', (el, p, t) => {
  const w = el.w ?? 900;
  const h = el.h ?? 420;
  const k = c01(K(el, 'k', p, 1));
  const felt = c01(K(el, 'felt', p, 0));
  const dash = c01(K(el, 'dash', p, 0));
  const now = K(el, 'now', p, -1);
  const show = el.show ?? 'both';
  const X = (hr: number) => -w / 2 + (hr / 48) * w;
  const pres = (hr: number) => h / 2 - 40 - (hr / 48) * (h - 120);
  const clock = (hr: number) => -Math.cos(((hr - 9) / 24) * Math.PI * 2) * 70; // high late morning to evening, low before dawn
  const path = (f: (hr: number) => number, upto: number) => {
    const pts: string[] = [];
    for (let i = 0; i <= 96 * upto; i++) { const hr = i / 2; pts.push(`${X(hr).toFixed(1)},${f(hr).toFixed(1)}`); }
    return 'M' + pts.join(' L');
  };
  const feltY = (hr: number) => -30 + clock(hr) * 1.1 + (hr / 48) * 160;
  return S(
    <g>
      {!el.nobg && <rect x={-w / 2 - 40} y={-h / 2 - 30} width={w + 80} height={h + 90} rx={24} fill={C.grid} opacity={0.85} />}
      {!el.nobg && <line x1={-w / 2} y1={h / 2} x2={w / 2} y2={h / 2} stroke={C.paper} strokeWidth={4} opacity={0.6} />}
      {!el.nobg && [0, 24, 48].map((hr) => txt(`${hr} h`, X(hr), h / 2 + 44, 30, C.paper, 0.7, 'middle', 'Inter'))}
      {show !== 'clock' && <path d={path(pres, k)} fill="none" stroke={C.lemon} strokeWidth={10} strokeLinecap="round" opacity={1 - felt * 0.35} />}
      {show !== 'pressure' && <path d={path((hr) => -h * 0.05 + clock(hr), k)} fill="none" stroke={C.aqua} strokeWidth={10} strokeLinecap="round" opacity={1 - felt * 0.35} />}
      {show !== 'clock' && k > 0.98 && txt('Pressure', X(44), pres(44) - 30, 34, C.lemon, 1, 'end')}
      {show !== 'pressure' && k > 0.98 && txt('Body Clock', X(4), -h * 0.05 + clock(4) - 30, 34, C.aqua, 1, 'start')}
      {felt > 0.01 && <path d={path(feltY, felt)} fill="none" stroke={C.paper} strokeWidth={9} strokeLinecap="round" />}
      {felt > 0.98 && txt('How Awake You Feel', X(34), feltY(34) + 54, 32, C.paper)}
      {dash > 0.01 && <path d={path(pres, 1)} fill="none" stroke={C.lemon} strokeWidth={8} strokeDasharray="18 14" opacity={dash} />}
      {now >= 0 && <g transform={`translate(${X(now)},0)`}>
        <line x1={0} y1={-h / 2} x2={0} y2={h / 2} stroke={C.flamingo} strokeWidth={5} strokeDasharray="12 10" />
        <circle cy={h / 2} r={12} fill={C.flamingo} />
      </g>}
    </g>,
  );
});

// ------------------------------------------------------------ road things
/** A small car seen from the side, facing right. A cast member placed just before it in the scene list sits
 *  "in" it (the body hides their lower half). roll = keyframed distance in px (wheels turn), color. */
registerElement('x007_car', (el, p, t) => {
  const s = (el.s ?? 1);
  const roll = K(el, 'roll', p, 0);
  const c = col(el.color ?? 'tangerine');
  const wheel = (x: number) => (
    <g transform={`translate(${x},70) rotate(${(roll / 34) * (180 / Math.PI)})`}>
      <circle r={42} fill={C.ink} /><circle r={18} fill={STEEL} />
      <rect x={-4} y={-38} width={8} height={20} fill={STEEL} />
    </g>
  );
  const bump = Math.sin(t * 13) * (Math.abs(lin(el.roll, Math.min(1, p + 0.01), 0) - roll) > 0.1 ? 2 : 0.6);
  return S(
    <g transform={`scale(${(el.flip ? -1 : 1) * s},${s})`}>
      <g transform={`translate(0,${bump})`}>
        {/* the window is a real hole, so whoever sits inside shows through */}
        <path fillRule="evenodd" d="M-210,60 L-210,-10 Q-200,-40 -150,-44 L-100,-46 L-60,-110 Q-50,-122 -30,-122 L90,-122 Q112,-122 124,-106 L170,-46 Q210,-40 216,-6 L216,60Z M-40,-108 L80,-108 Q98,-108 106,-96 L140,-50 L-82,-50Z" fill={c} />
        <path d="M-40,-108 L80,-108 Q98,-108 106,-96 L140,-50 L-82,-50Z" fill={C.paper} opacity={0.1} />
        <rect x={-210} y={20} width={426} height={40} fill={C.deep} opacity={0.18} />
        <rect x={190} y={-20} width={26} height={18} rx={6} fill={C.lemon} />
        <rect x={-210} y={-6} width={18} height={18} rx={5} fill={C.red} />
      </g>
      {wheel(-120)}{wheel(130)}
    </g>,
  );
});

/** A road seen from the side: lane dashes that scroll by (speed px/s), optional wobble 0..1 (the lanes drift). */
registerElement('x007_road', (el, p, t) => {
  const w = el.w ?? 2200;
  const sp = el.speed ?? 300;
  const wob = c01(K(el, 'wobble', p, 0));
  const off = (t * sp) % 160;
  return S(
    <g>
      <rect x={-w / 2} y={0} width={w} height={150} fill={C.grid} />
      <rect x={-w / 2} y={0} width={w} height={8} fill={STEEL} opacity={0.6} />
      {Array.from({ length: Math.ceil(w / 160) + 2 }, (_, i) => {
        const x = -w / 2 + i * 160 - off;
        const dy = Math.sin(t * 1.4 + i * 0.5) * 16 * wob;
        return <rect key={i} x={x} y={70 + dy} width={90} height={12} rx={6} fill={C.lemon} opacity={0.8} />;
      })}
    </g>,
  );
});

/** A cone of sight from (0,0) to the right, length L; fill 0..1 fills it slowly like a loading bar. */
registerElement('x007_cone', (el, p) => {
  const L = el.L ?? 600;
  const f = c01(K(el, 'fill', p, 0));
  const id = uid(el);
  return S(
    <g>
      <defs><clipPath id={id}><rect x={0} y={-L} width={L * f} height={L * 2} /></clipPath></defs>
      <path d={`M0,0 L${L},${-L * 0.32} L${L},${L * 0.32}Z`} fill={C.lemon} opacity={0.12} stroke={C.lemon} strokeWidth={3} strokeDasharray="12 10" />
      <path d={`M0,0 L${L},${-L * 0.32} L${L},${L * 0.32}Z`} fill={C.lemon} opacity={0.4} clipPath={`url(#${id})`} />
    </g>,
  );
});

/** 100 little cars in a 20 x 5 grid. hot = how many glow tangerine (9.5 = nine and a half), out = how many get a paper outline. */
registerElement('x007_cars100', (el, p, t) => {
  const hot = Math.max(0, K(el, 'hot', p, 0));
  const out = Math.max(0, K(el, 'out', p, 0));
  const gap = el.gap ?? 70;
  return S(
    <g>
      {Array.from({ length: 100 }, (_, i) => {
        const cx = ((i % 20) - 9.5) * gap;
        const cy = (Math.floor(i / 20) - 2) * gap * 0.8;
        const kh = c01(hot - i);
        const ko = c01(out - i);
        const fill = kh > 0 ? C.tangerine : C.grid;
        const r = gap * 0.36;
        return (
          <g key={i} transform={`translate(${cx},${cy})`}>
            <rect x={-r} y={-r * 0.5} width={r * 2} height={r} rx={r * 0.35} fill={C.grid} stroke={C.paper} strokeOpacity={0.25} strokeWidth={2} />
            {kh > 0 && <rect x={-r} y={-r * 0.5} width={r * 2 * kh} height={r} rx={r * 0.35} fill={fill} />}
            <rect x={-r * 0.5} y={-r * 0.85} width={r} height={r * 0.4} rx={r * 0.18} fill={kh > 0 ? fill : C.grid} />
            {ko > 0 && <rect x={-r - 6} y={-r - 2} width={r * 2 + 12} height={r * 1.6} rx={r * 0.4} fill="none" stroke={C.paper} strokeWidth={5} opacity={ko} />}
          </g>
        );
      })}
    </g>,
  );
});

// ------------------------------------------------------------ everyday things
/** A laptop with a loading spinner on its screen (spin 0..1 shows it). */
registerElement('x007_laptop', (el, p, t) => {
  const s = (el.s ?? 300) / 300;
  const spin = c01(K(el, 'spin', p, 1));
  return S(
    <g transform={`scale(${s})`}>
      <rect x={-150} y={-190} width={300} height={190} rx={14} fill={C.ink} stroke={STEEL} strokeWidth={8} />
      <rect x={-130} y={-172} width={260} height={154} rx={6} fill={C.paper} />
      {spin > 0 && Array.from({ length: 8 }, (_, i) => (
        <circle key={i} cx={Math.sin(((i * 45 + Math.floor(t * 10) * 45) * Math.PI) / 180) * 34} cy={-95 - Math.cos(((i * 45 + Math.floor(t * 10) * 45) * Math.PI) / 180) * 34} r={9} fill={C.cobalt} opacity={spin * (0.15 + (i / 8) * 0.85)} />
      ))}
      <path d="M-190,0 L190,0 L170,26 L-170,26Z" fill={STEEL} />
    </g>,
  );
});

/** A desk with a ringing phone. ring 0..1 shakes the phone and sends out rings. */
registerElement('x007_desk', (el, p, t) => {
  const ring = c01(K(el, 'ring', p, 0));
  const sh = Math.sin(t * 40) * 5 * ring;
  return S(
    <g>
      <rect x={-260} y={0} width={520} height={34} rx={10} fill={C.tangerine} />
      <rect x={-240} y={34} width={30} height={170} fill="#C96320" /><rect x={210} y={34} width={30} height={170} fill="#C96320" />
      <g transform={`translate(${150 + sh},-2) rotate(${sh})`}>
        <rect x={-60} y={-40} width={120} height={40} rx={12} fill={C.red} />
        <path d="M-70,-50 Q-70,-80 0,-80 Q70,-80 70,-50 L50,-44 Q40,-62 0,-62 Q-40,-62 -50,-44Z" fill={C.red} stroke={C.deep} strokeOpacity={0.2} strokeWidth={4} />
      </g>
      {ring > 0.05 && [0, 1].map((i) => { const u = (t * 1.2 + i * 0.5) % 1; return <circle key={i} cx={150} cy={-50} r={40 + u * 90} fill="none" stroke={C.lemon} strokeWidth={5} opacity={ring * (1 - u)} />; })}
    </g>,
  );
});

/** Snack icons. kind: crisps | cake | salad | donut | mug. */
registerElement('x007_food', (el, p, t) => {
  const s = (el.s ?? 120) / 120;
  const k = el.kind ?? 'crisps';
  const g = (c: React.ReactNode) => S(<g transform={`scale(${s})`}>{c}</g>);
  switch (k) {
    case 'crisps': return g(<>
      <path d="M-44,-56 L44,-56 L38,56 L-38,56Z" fill={C.flamingo} />
      <path d="M-44,-56 L-38,-66 L-28,-56 L-18,-66 L-8,-56 L2,-66 L12,-56 L22,-66 L32,-56 L44,-66 L44,-56Z" fill={C.flamingo} />
      <ellipse cx={0} cy={0} rx={26} ry={18} fill={C.lemon} />{txt('Crisps', 0, 42, 20, C.paper)}
    </>);
    case 'cake': return g(<>
      <path d="M-50,40 L50,40 L50,-10 L-50,20Z" fill="#F7D7A8" />
      <path d="M-50,20 L50,-10 L50,-24 L-50,6Z" fill={C.flamingo} />
      <circle cx={30} cy={-34} r={12} fill={C.red} />
    </>);
    case 'salad': return g(<>
      <path d="M-56,-4 L56,-4 Q50,46 0,48 Q-50,46 -56,-4Z" fill={C.paper} />
      {[-30, -8, 14, 34].map((x, i) => <circle key={i} cx={x} cy={-10 - (i % 2) * 8} r={16} fill={i % 2 ? C.aqua : '#3FB37F'} />)}
      <circle cx={4} cy={-20} r={8} fill={C.red} />
    </>);
    case 'donut': return g(<>
      <circle r={50} fill="#E0A458" /><circle r={46} fill={C.flamingo} /><circle r={16} fill={C.navy} />
      {[0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={-3} y={-34} width={6} height={12} rx={3} fill={[C.lemon, C.aqua, C.paper][i % 3]} transform={`rotate(${i * 60 + 20})`} />)}
    </>);
    case 'glass': return g(<>
      <path d="M-34,-56 L34,-56 L26,50 L-26,50Z" fill={C.paper} opacity={0.25} stroke={C.paper} strokeWidth={5} />
      <path d={`M-30,${-20 + Math.sin(t * 2) * 3} L30,${-20 - Math.sin(t * 2) * 3} L26,46 L-26,46Z`} fill={C.lemon} opacity={0.85} />
      {[0, 1, 2].map((i) => <circle key={i} cx={-10 + i * 10} cy={30 - ((t * 30 + i * 20) % 50)} r={4} fill={C.paper} opacity={0.7} />)}
    </>);
    default: return g(<>
      <rect x={-40} y={-40} width={80} height={90} rx={12} fill={C.paper} />
      <path d="M40,-20 Q72,-20 72,10 Q72,36 40,36" fill="none" stroke={C.paper} strokeWidth={12} />
      <rect x={-34} y={-34} width={68} height={16} rx={6} fill="#7A4A2A" />
      {[-14, 6].map((x, i) => <path key={i} d={`M${x},-52 Q${x - 8},${-66 - 4 * Math.sin(t * 3 + i)} ${x},-80 Q${x + 8},-94 ${x},-106`} fill="none" stroke={C.paper} strokeWidth={5} strokeLinecap="round" opacity={0.5} />)}
    </>);
  }
});

/** A ballot box; k 0..1 drops a card labelled `s` into the slot. */
registerElement('x007_ballot', (el, p) => {
  const k = c01(K(el, 'k', p, 0));
  const y = -160 + ez(k) * 150;
  return S(
    <g>
      {k < 0.98 && <g transform={`translate(0,${y})`}><rect x={-70} y={-50} width={140} height={90} rx={8} fill={C.paper} />{txt(el.s ?? 'Crisps', 0, 8, 30, C.ink)}</g>}
      <rect x={-130} y={-20} width={260} height={180} rx={16} fill={C.cobalt} />
      <rect x={-80} y={-28} width={160} height={16} rx={8} fill={C.deep} />
      <rect x={-130} y={100} width={260} height={60} rx={16} fill={C.deep} opacity={0.2} />
      {txt('Vote', 0, 80, 44, C.paper)}
    </g>,
  );
});

/** Brain cells as round blobs with gaps between them. gap 0..1 opens the gaps; flow (keyframed speed) sends
 *  blue water through the gaps, carrying grape specks (waste) away to the right. */
registerElement('x007_cells', (el, p, t) => {
  const w = el.w ?? 640;
  const h = el.h ?? 360;
  const gap = c01(K(el, 'gap', p, 0));
  const flow = Math.max(0, K(el, 'flow', p, 0));
  const id = uid(el);
  const r = 58 - gap * 14;
  const cells: [number, number][] = [];
  for (let y = -1; y <= 1; y++) for (let x = -3; x <= 3; x++) cells.push([x * 100 + (y % 2 ? 50 : 0), y * 110]);
  const ph = (el.ph ?? 0) + t * flow;
  return S(
    <g>
      <defs><clipPath id={id}><rect x={-w / 2} y={-h / 2} width={w} height={h} rx={30} /></clipPath></defs>
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={30} fill={C.grid} stroke={C.paper} strokeWidth={4} />
      <g clipPath={`url(#${id})`}>
        {flow > 0.001 && gap > 0.05 && Array.from({ length: 6 }, (_, i) => <path key={i} d={`M${-w},${-150 + i * 60} Q0,${-150 + i * 60 + 20 * Math.sin(i)} ${w},${-150 + i * 60}`} stroke={C.cobalt} strokeWidth={10 * gap} opacity={0.5} fill="none" />)}
        {cells.map(([x, y], i) => <circle key={i} cx={x} cy={y} r={r} fill="#F79FC4" stroke="#D9729F" strokeWidth={4} />)}
        {Array.from({ length: 22 }, (_, i) => {
          const x = ((rnd(i, 1) * w + ph * 120) % w) - w / 2;
          const y = -h / 2 + rnd(i, 2) * h;
          return <circle key={i} cx={x} cy={y} r={7} fill={C.grape} opacity={0.4 + 0.6 * gap} />;
        })}
      </g>
    </g>,
  );
});

/** A bar of hours (0 to 96) with a marker. marker = keyframed hour; band = [from, to] keyframed highlight. */
registerElement('x007_hours', (el, p) => {
  const w = el.w ?? 1300;
  const m = K(el, 'marker', p, 0);
  const b0 = K(el, 'b0', p, 0);
  const b1 = K(el, 'b1', p, 0);
  const X = (hr: number) => -w / 2 + (hr / 96) * w;
  return S(
    <g>
      <rect x={-w / 2} y={-14} width={w} height={28} rx={14} fill={C.grid} stroke={C.paper} strokeWidth={3} strokeOpacity={0.5} />
      {b1 > b0 && <rect x={X(b0)} y={-14} width={X(b1) - X(b0)} height={28} rx={14} fill={C.grape} />}
      {[0, 24, 48, 72, 96].map((hr) => <g key={hr}><line x1={X(hr)} y1={-26} x2={X(hr)} y2={26} stroke={C.paper} strokeWidth={4} opacity={0.6} />{txt(`${hr} h`, X(hr), 66, 32, C.paper, 0.8, 'middle', 'Inter')}</g>)}
      <g transform={`translate(${X(m)},0)`}><path d="M0,-30 L-20,-62 L20,-62Z" fill={C.lemon} /><circle r={16} fill={C.lemon} /></g>
    </g>,
  );
});

/** Senses: kind eye | ear | hand, lit 0..1 (glows lemon). */
registerElement('x007_sense', (el, p, t) => {
  const s = (el.s ?? 140) / 140;
  const lit = c01(K(el, 'lit', p, 0));
  const c = mix(C.paper, C.lemon, ez(lit));
  const k = el.kind ?? 'eye';
  return S(
    <g transform={`scale(${s})`}>
      <circle r={70} fill={C.grid} stroke={c} strokeWidth={6} />
      {lit > 0.01 && <circle r={84 + 4 * Math.sin(t * 5)} fill="none" stroke={C.lemon} strokeWidth={4} opacity={lit * 0.6} />}
      {k === 'eye' && <><path d="M-46,0 Q0,-40 46,0 Q0,40 -46,0Z" fill="none" stroke={c} strokeWidth={7} /><circle r={14} fill={c} /></>}
      {k === 'ear' && <path d="M-12,40 Q-36,10 -30,-14 Q-24,-44 6,-44 Q36,-44 36,-10 Q36,10 14,20 Q4,26 4,40" fill="none" stroke={c} strokeWidth={8} strokeLinecap="round" />}
      {k === 'hand' && <path d="M-26,40 L-26,-6 M-26,-6 L-26,-30 M-10,0 L-10,-44 M6,0 L6,-46 M22,4 L22,-34 M-26,40 Q0,52 26,40 L30,0 M30,0 Q34,-12 44,-10" fill="none" stroke={c} strokeWidth={9} strokeLinecap="round" />}
    </g>,
  );
});

/** A dashed outline of a woolly hat that isn't there (worn on a cast member's head). flicker 0..1. */
registerElement('x007_hat', (el, p, t) => {
  const f = c01(K(el, 'flicker', p, 1));
  const o = f * (0.55 + 0.45 * Math.abs(Math.sin(t * 3.1) * Math.sin(t * 1.7 + 1)));
  return S(
    <g opacity={o}>
      <path d="M-70,0 Q-70,-80 0,-84 Q70,-80 70,0Z" fill={C.paper} fillOpacity={0.08} stroke={C.paper} strokeWidth={5} strokeDasharray="14 10" />
      <rect x={-78} y={-6} width={156} height={26} rx={12} fill="none" stroke={C.paper} strokeWidth={5} strokeDasharray="14 10" />
      <circle cy={-96} r={16} fill="none" stroke={C.paper} strokeWidth={5} strokeDasharray="8 6" />
    </g>,
  );
});

// ------------------------------------------------------------ Randy's story
/** A simple California coast with Stanford (north) and San Diego (south). k 0..1 drives the dotted route
 *  and a little car along it; pin 0..1 drops the San Diego pin. */
registerElement('x007_map', (el, p, t) => {
  const s = (el.s ?? 1);
  const k = c01(K(el, 'k', p, 0));
  const pin = ez(K(el, 'pin', p, 1));
  const st = ez(K(el, 'stanford', p, 0));
  const coast = 'M-150,-330 C-170,-250 -190,-200 -170,-120 C-150,-60 -120,-10 -80,60 C-40,120 20,190 60,250 C80,280 90,300 100,330 L260,330 L260,-330Z';
  const A: [number, number] = [-150, -170]; // Stanford
  const B: [number, number] = [96, 300]; // San Diego
  const route = (u: number): [number, number] => [A[0] + (B[0] - A[0]) * u + Math.sin(u * Math.PI) * 60, A[1] + (B[1] - A[1]) * u];
  const pts = Array.from({ length: 41 }, (_, i) => route((i / 40) * k));
  const [cx, cy] = route(k);
  return S(
    <g transform={`scale(${s})`}>
      <rect x={-300} y={-340} width={570} height={680} rx={30} fill={C.cobalt} opacity={0.35} />
      <path d={coast} fill="#3FB37F" />
      <path d={coast} fill={C.deep} opacity={0.12} transform="translate(-10,10)" />
      {k > 0.01 && <polyline points={pts.map((q) => q.join(',')).join(' ')} fill="none" stroke={C.paper} strokeWidth={6} strokeDasharray="4 14" strokeLinecap="round" />}
      {k > 0.01 && k < 0.99 && <rect x={cx - 18} y={cy - 12} width={36} height={24} rx={8} fill={C.flamingo} />}
      {st > 0.01 && <g opacity={st}><circle cx={A[0]} cy={A[1]} r={14} fill={C.paper} />{txt('Stanford', A[0] + 30, A[1] + 12, 34, C.paper, 1, 'start')}</g>}
      {pin > 0.01 && <g transform={`translate(${B[0]},${B[1] - (1 - pin) * 80})`} opacity={pin}>
        <path d="M0,0 C-26,-30 -26,-64 0,-64 C26,-64 26,-30 0,0Z" fill={C.red} /><circle cy={-44} r={9} fill={C.paper} />
      </g>}
      {pin > 0.01 && txt('San Diego', B[0] - 30, B[1] - 80, 34, C.paper, pin, 'end')}
    </g>,
  );
});

/** A science fair tri-fold board. */
registerElement('x007_board', (el, p, t) => {
  return S(
    <g>
      <path d="M-300,-170 L-150,-200 L-150,120 L-300,140Z" fill={C.cobalt} />
      <path d="M150,-200 L300,-170 L300,140 L150,120Z" fill={C.cobalt} />
      <rect x={-150} y={-200} width={300} height={320} fill={C.cobalt} />
      <path d="M-300,-170 L-150,-200 L-150,120 L-300,140Z" fill={C.deep} opacity={0.2} />
      <rect x={-130} y={-180} width={260} height={70} rx={8} fill={C.paper} />
      {txt('Stay Awake!', 0, -132, 40, C.ink)}
      <rect x={-120} y={-90} width={110} height={90} rx={6} fill={C.paper} opacity={0.9} />
      <rect x={10} y={-90} width={110} height={90} rx={6} fill={C.paper} opacity={0.9} />
      <circle cx={-65} cy={-45} r={30} fill="none" stroke={C.ink} strokeWidth={5} />
      <line x1={-65} y1={-45} x2={-65} y2={-68} stroke={C.ink} strokeWidth={5} transform={`rotate(${t * 30} -65 -45)`} />
      <path d="M20,-20 L50,-50 L80,-36 L110,-80" fill="none" stroke={C.flamingo} strokeWidth={6} />
      {[-260, -210].map((x, i) => <rect key={i} x={x} y={-110 + i * 40} width={90} height={24} rx={6} fill={C.paper} opacity={0.6} transform={`skewY(-11)`} />)}
      {[180, 230].map((x, i) => <rect key={i} x={x} y={-90 + i * 50} width={80} height={24} rx={6} fill={C.paper} opacity={0.6} transform={`skewY(11)`} />)}
    </g>,
  );
});

/** A folded newspaper with a headline; it flutters a little. */
registerElement('x007_news', (el, p, t) => {
  const r = Math.sin(t * 2 + (el.seed ?? 0)) * 4;
  return S(
    <g transform={`rotate(${(el.tilt ?? 0) + r})`}>
      <rect x={-150} y={-100} width={300} height={200} rx={6} fill={C.paper} />
      <rect x={-130} y={-84} width={260} height={8} fill={C.ink} opacity={0.6} />
      {txt(el.s ?? 'Boy Stays Awake', 0, -38, 32, C.ink)}
      {Array.from({ length: 5 }, (_, i) => <rect key={i} x={-130} y={-10 + i * 20} width={i % 2 ? 120 : 260} height={8} rx={4} fill={C.ink} opacity={0.25} />)}
      <rect x={10} y={-10} width={120} height={90} rx={4} fill={C.grape} opacity={0.5} />
    </g>,
  );
});

/** A basketball hoop; k 0..1 sends a ball along an arc; miss = true bounces it off the rim. */
registerElement('x007_hoop', (el, p, t) => {
  const k = c01(K(el, 'k', p, 0));
  const miss = !!el.miss;
  const x0 = -420, y0 = 40, x1 = -10, y1 = -250;
  let bx = x0 + (x1 - x0) * k;
  let by = y0 + (y1 - y0) * k - Math.sin(k * Math.PI) * 280;
  if (miss && k > 0.85) { const u = (k - 0.85) / 0.15; bx = x1 + u * 140; by = y1 - Math.sin(u * Math.PI) * 90 + u * 180; }
  return S(
    <g>
      <rect x={60} y={-420} width={22} height={620} fill={STEEL} />
      <rect x={20} y={-430} width={30} height={200} rx={6} fill={C.paper} />
      <rect x={-60} y={-262} width={80} height={10} rx={5} fill={C.tangerine} />
      <path d="M-56,-252 L-44,-200 L-4,-200 L16,-252" fill="none" stroke={C.paper} strokeWidth={4} opacity={0.7} />
      {k > 0.001 && k < 0.999 && <g transform={`translate(${bx},${by}) rotate(${k * 540})`}><circle r={30} fill={C.tangerine} /><path d="M-30,0 L30,0 M0,-30 L0,30" stroke={C.ink} strokeWidth={4} /></g>}
    </g>,
  );
});

/** A pinball cabinet with flashing lights (busy 0..1). */
registerElement('x007_pinball', (el, p, t) => {
  const busy = c01(K(el, 'busy', p, 1));
  return S(
    <g>
      <path d="M-120,40 L120,40 L100,-260 L-100,-260Z" fill={C.grape} />
      <rect x={-110} y={-330} width={220} height={90} rx={10} fill={C.ink} stroke={C.lemon} strokeWidth={5} />
      {txt('Tilt!', 0, -270, 40, Math.floor(t * 4) % 2 && busy > 0.5 ? C.lemon : C.flamingo)}
      {Array.from({ length: 6 }, (_, i) => <circle key={i} cx={-60 + (i % 3) * 60} cy={-200 + Math.floor(i / 3) * 70} r={18} fill={Math.floor(t * 5 + i) % 2 && busy > 0.3 ? C.lemon : C.aqua} />)}
      <rect x={-100} y={40} width={20} height={120} fill={STEEL} /><rect x={80} y={40} width={20} height={120} fill={STEEL} />
    </g>,
  );
});

/** Sleeping z's drifting up and fading. on 0..1. */
registerElement('x007_zzz', (el, p, t) => {
  const on = c01(K(el, 'on', p, 1));
  return S(
    <g opacity={on}>
      {[0, 1, 2].map((i) => { const u = (t * 0.35 + i / 3) % 1; return txt('z', 40 * u + i * 6, -u * 180, 40 + i * 14, C.paper, Math.sin(u * Math.PI)); })}
    </g>,
  );
});

/** A cloud-shaped pillow. */
registerElement('x007_pillow', (el, p, t) => S(
  <g transform={`scale(${(el.s ?? 300) / 300})`}>
    {[[-90, 10, 70], [-20, -20, 90], [70, 0, 80], [0, 30, 80]].map(([x, y, r], i) => <circle key={i} cx={x} cy={y} r={r + Math.sin(t * 1.5 + i) * 2} fill={C.paper} />)}
    <ellipse cx={-30} cy={60} rx={150} ry={30} fill={C.deep} opacity={0.15} />
  </g>,
));

/** A trophy on a stand. */
registerElement('x007_trophy', (el, p, t) => S(
  <g transform={`scale(${(el.s ?? 260) / 260})`}>
    <path d="M-70,-150 L70,-150 Q70,-50 0,-30 Q-70,-50 -70,-150Z" fill={C.lemon} />
    <path d="M-70,-130 Q-120,-130 -110,-90 Q-100,-60 -60,-60 M70,-130 Q120,-130 110,-90 Q100,-60 60,-60" fill="none" stroke={C.lemon} strokeWidth={12} />
    <rect x={-14} y={-34} width={28} height={50} fill="#D9A520" />
    <rect x={-60} y={16} width={120} height={40} rx={8} fill={C.grape} />
    <path d="M20,-140 Q40,-100 20,-60" fill="none" stroke={C.paper} strokeWidth={8} strokeLinecap="round" opacity={0.5 + 0.2 * Math.sin(t * 2)} />
  </g>,
));

/** A bed seen from the side (head to the left) with a night window above. q 0..1 turns the window's Moon into "?". */
registerElement('x007_bed', (el, p, t) => {
  const q = ez(K(el, 'q', p, 0));
  return S(
    <g>
      <g transform="translate(-60,-420)">
        <rect x={-130} y={-110} width={260} height={220} rx={16} fill={C.deep} stroke={STEEL} strokeWidth={10} />
        <line x1={0} y1={-110} x2={0} y2={110} stroke={STEEL} strokeWidth={8} /><line x1={-130} y1={0} x2={130} y2={0} stroke={STEEL} strokeWidth={8} />
        <g opacity={1 - q}><circle cx={60} cy={-50} r={34} fill={C.paper} /><circle cx={44} cy={-58} r={30} fill={C.deep} /></g>
        {q > 0.01 && txt('?', 60, -18, 110 * q, C.lemon, q)}
        {[[-80, -70], [-40, 60], [90, 70]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={4} fill={C.paper} opacity={0.4 + 0.4 * Math.sin(t * 2 + i)} />)}
      </g>
      <rect x={-360} y={-150} width={40} height={220} rx={10} fill="#8A5A3C" />
      <rect x={-330} y={-30} width={680} height={70} rx={14} fill="#8A5A3C" />
      <rect x={-320} y={-70} width={660} height={50} rx={14} fill={C.paper} />
      <rect x={-320} y={30} width={24} height={60} fill="#6E472F" /><rect x={316} y={30} width={24} height={60} fill="#6E472F" />
    </g>,
  );
});

/** A blanket laid over a sleeping cast member (drawn in front). w width, k 0..1 pulls it up. */
registerElement('x007_blanket', (el, p) => {
  const w = el.w ?? 520;
  const k = ez(K(el, 'k', p, 1));
  return S(<g transform={`scale(${0.4 + 0.6 * k},1)`} opacity={k}>
    <path d={`M${-w / 2},40 Q${-w / 2},-30 ${-w / 2 + 60},-40 L${w / 2 - 20},-40 Q${w / 2},-30 ${w / 2},40Z`} fill={C.grape} />
    {[-0.25, 0.05, 0.3].map((u, i) => <line key={i} x1={u * w} y1={-36} x2={u * w + 20} y2={40} stroke={C.deep} strokeWidth={5} opacity={0.25} />)}
  </g>);
});

/** A thermometer; v 0..1 fills it; label at the top. */
registerElement('x007_thermo', (el, p, t) => {
  const v = c01(K(el, 'v', p, 0));
  const h = el.h ?? 340;
  return S(
    <g>
      <rect x={-26} y={-h} width={52} height={h} rx={26} fill={C.paper} />
      <circle cy={20} r={46} fill={C.paper} />
      <circle cy={20} r={34} fill={C.red} />
      <rect x={-13} y={-h * v + 10} width={26} height={h * v + 10} rx={13} fill={C.red} />
      {[0.25, 0.5, 0.75].map((u) => <line key={u} x1={26} y1={-h * u} x2={44} y2={-h * u} stroke={C.paper} strokeWidth={4} />)}
      {el.label && txt(el.label, 0, -h - 30, 40, C.paper)}
    </g>,
  );
});

/** A four-week calendar; days from `a` to `b` (keyframed day numbers) are shaded flamingo. */
registerElement('x007_days', (el, p) => {
  const a = K(el, 'a', p, 0);
  const b = K(el, 'b', p, 0);
  const cell = el.cell ?? 64;
  return S(
    <g>
      <rect x={-cell * 3.5 - 20} y={-cell * 2 - 60} width={cell * 7 + 40} height={cell * 4 + 80} rx={20} fill={C.paper} />
      <rect x={-cell * 3.5 - 20} y={-cell * 2 - 60} width={cell * 7 + 40} height={50} rx={20} fill={C.flamingo} />
      {Array.from({ length: 28 }, (_, i) => {
        const d = i + 1;
        const x = ((i % 7) - 3) * cell;
        const y = (Math.floor(i / 7) - 1.5) * cell + 6;
        const on = d >= a && d <= b && b > a;
        return <g key={i}>
          {on && <rect x={x - cell * 0.44} y={y - cell * 0.44} width={cell * 0.88} height={cell * 0.88} rx={10} fill={C.flamingo} opacity={0.85 * c01(b - d + 1)} />}
          {txt(String(d), x, y + 12, 30, on ? C.paper : C.ink, 0.85, 'middle', 'Inter')}
        </g>;
      })}
    </g>,
  );
});

/** A magnifying glass. */
registerElement('x007_glass', (el, p, t) => S(
  <g transform={`scale(${(el.s ?? 160) / 160}) rotate(${-30 + Math.sin(t * 2) * 6})`}>
    <circle r={60} fill={C.aqua} opacity={0.18} stroke={C.paper} strokeWidth={14} />
    <rect x={-12} y={66} width={24} height={90} rx={12} fill={C.tangerine} />
    <path d="M-30,-30 Q-10,-46 14,-40" fill="none" stroke={C.paper} strokeWidth={8} strokeLinecap="round" opacity={0.7} />
  </g>,
));

/** Fly survival: share of flies alive over 40 days. kN draws normal flies, kT draws the sleepless flies, save 0..1 lifts
 *  the sleepless line toward normal (antioxidants). */
registerElement('x007_survival', (el, p) => {
  const w = el.w ?? 820;
  const h = el.h ?? 380;
  const kN = c01(K(el, 'kN', p, 0));
  const kT = c01(K(el, 'kT', p, 0));
  const save = c01(K(el, 'save', p, 0));
  const X = (d: number) => -w / 2 + (d / 45) * w;
  const Y = (f: number) => h / 2 - f * h;
  const normal = (d: number) => (d < 25 ? 1 : d > 45 ? 0 : 1 - ez((d - 25) / 20));
  const tired = (d: number) => {
    const base = d < 10 ? 1 : d > 20 ? 0 : 1 - ez((d - 10) / 10);
    return base + (normal(d) * 0.92 - base) * save;
  };
  const path = (f: (d: number) => number, k: number) => 'M' + Array.from({ length: Math.max(2, Math.round(90 * k)) }, (_, i) => { const d = (i / 89) * 45; return `${X(d).toFixed(1)},${Y(f(d)).toFixed(1)}`; }).join(' L');
  return S(
    <g>
      <rect x={-w / 2 - 50} y={-h / 2 - 50} width={w + 100} height={h + 130} rx={24} fill={C.grid} opacity={0.85} />
      <line x1={-w / 2} y1={h / 2} x2={w / 2} y2={h / 2} stroke={C.paper} strokeWidth={4} opacity={0.6} />
      <line x1={-w / 2} y1={h / 2} x2={-w / 2} y2={-h / 2} stroke={C.paper} strokeWidth={4} opacity={0.6} />
      {[0, 10, 20, 30, 40].map((d) => txt(`Day ${d}`, X(d), h / 2 + 46, 28, C.paper, 0.75, 'middle', 'Inter'))}
      {txt('Alive', -w / 2 - 20, -h / 2 - 14, 28, C.paper, 0.75, 'start', 'Inter')}
      {kN > 0.01 && <path d={path(normal, kN)} fill="none" stroke={C.aqua} strokeWidth={10} strokeLinecap="round" />}
      {kT > 0.01 && <path d={path(tired, kT)} fill="none" stroke={C.tangerine} strokeWidth={10} strokeLinecap="round" />}
    </g>,
  );
});

/** A row of Moons, each smaller than the last, the last one empty. on = how many are shown. */
registerElement('x007_moons', (el, p) => {
  const n = el.n ?? 5;
  const on = K(el, 'on', p, n);
  const gap = el.gap ?? 170;
  return S(
    <g>
      {Array.from({ length: n }, (_, i) => {
        const k = ez(c01(on - i));
        if (k <= 0) return null;
        const r = 60 * (1 - i / (n - 0.2));
        const x = (i - (n - 1) / 2) * gap;
        return <g key={i} opacity={k} transform={`translate(${x},${(1 - k) * 20})`}>
          {i < n - 1 ? <><circle r={Math.max(8, r)} fill={C.paper} /><circle cx={-r * 0.4} cy={-r * 0.1} r={Math.max(6, r * 0.85)} fill={C.navy} /></>
            : <circle r={30} fill="none" stroke={C.paper} strokeWidth={5} strokeDasharray="8 8" />}
        </g>;
      })}
    </g>,
  );
});

/** A group of faceless little figures (pawns) in rows. n, cols, color(s); dim = how many droop and fade (tired);
 *  sneeze = how many have a sneeze burst; gap. */
registerElement('x007_crowd', (el, p, t) => {
  const n = el.n ?? 10;
  const cols = el.cols ?? n;
  const gap = el.gap ?? 80;
  const dim = K(el, 'dim', p, 0);
  const sneeze = K(el, 'sneeze', p, 0);
  const colors: string[] = el.colors ?? [C.cobalt, C.flamingo, C.aqua, C.lemon, C.grape, C.tangerine];
  const s = (el.s ?? 1);
  return S(
    <g transform={`scale(${s})`}>
      {Array.from({ length: n }, (_, i) => {
        const x = ((i % cols) - (cols - 1) / 2) * gap;
        const y = Math.floor(i / cols) * gap * 1.25;
        const d = ez(c01(dim - i));
        const sn = c01(sneeze - i);
        const c = col(el.color ?? colors[i % colors.length]);
        const bob = Math.sin(t * 2 + i * 1.3) * 3 * (1 - d);
        return <g key={i} transform={`translate(${x},${y + bob}) rotate(${d * (i % 2 ? 8 : -8)})`} opacity={1 - d * 0.55}>
          <path d="M-24,0 Q-26,-40 0,-44 Q26,-40 24,0Z" fill={c} />
          <circle cy={-58 + d * 6} r={18} fill={c} />
          <ellipse cx={0} cy={2} rx={28} ry={6} fill={C.deep} opacity={0.25} />
          {sn > 0 && <g opacity={sn * (0.6 + 0.4 * Math.sin(t * 6 + i))}>{[0, 1, 2, 3].map((j) => <circle key={j} cx={24 + j * 10} cy={-60 + (j - 1.5) * 9} r={4} fill={C.paper} />)}</g>}
        </g>;
      })}
    </g>,
  );
});

/** The 2003 study chart: attention lapses over 14 days for 8 h, 6 h, 4 h and the group kept awake 3 nights.
 *  k draws the lines on; hi = which line is highlighted ('6h'). */
registerElement('x007_lapses', (el, p) => {
  const w = el.w ?? 900;
  const h = el.h ?? 420;
  const k = c01(K(el, 'k', p, 0));
  const lvl = c01(K(el, 'level', p, 0)); // a dashed level line at the 2-nights mark
  const X = (d: number) => -w / 2 + (d / 14) * w;
  const Y = (v: number) => h / 2 - (v / 16) * h;
  const lines: { id: string; c: string; f: (d: number) => number; end: number; lab: string }[] = [
    { id: '8h', c: C.aqua, f: () => 1.5, end: 14, lab: '8 h' },
    { id: '6h', c: C.lemon, f: (d) => 1.5 + d * 0.55, end: 14, lab: '6 h' },
    { id: '4h', c: C.tangerine, f: (d) => 1.5 + d * 0.95, end: 14, lab: '4 h' },
    { id: 'aw', c: C.flamingo, f: (d) => 1.5 + d * 3.2, end: 3, lab: 'No Sleep' },
  ];
  return S(
    <g>
      <rect x={-w / 2 - 50} y={-h / 2 - 50} width={w + 170} height={h + 130} rx={24} fill={C.grid} opacity={0.85} />
      <line x1={-w / 2} y1={h / 2} x2={w / 2} y2={h / 2} stroke={C.paper} strokeWidth={4} opacity={0.6} />
      {[0, 7, 14].map((d) => txt(`Day ${d}`, X(d), h / 2 + 46, 28, C.paper, 0.75, 'middle', 'Inter'))}
      {txt('Attention Lapses', -w / 2 - 20, -h / 2 - 14, 28, C.paper, 0.75, 'start', 'Inter')}
      {lvl > 0.01 && <line x1={-w / 2} y1={Y(1.5 + 2 * 3.2)} x2={-w / 2 + w * lvl} y2={Y(1.5 + 2 * 3.2)} stroke={C.flamingo} strokeWidth={4} strokeDasharray="14 12" />}
      {lines.map((L) => {
        const upto = Math.min(L.end, 14 * k);
        if (upto <= 0.05) return null;
        const pts = Array.from({ length: 30 }, (_, i) => { const d = (i / 29) * upto; return `${X(d).toFixed(1)},${Y(L.f(d)).toFixed(1)}`; });
        const hi = el.hi === L.id;
        return <g key={L.id}>
          <polyline points={pts.join(' ')} fill="none" stroke={L.c} strokeWidth={hi ? 14 : 8} strokeLinecap="round" opacity={el.hi && !hi ? 0.45 : 1} />
          {upto >= L.end - 0.01 && txt(L.lab, X(L.end) + 16, Y(L.f(L.end)) + 12, 30, L.c, el.hi && !hi ? 0.5 : 1, 'start')}
        </g>;
      })}
    </g>,
  );
});

/** "The trap": how sleepy they felt (flattens) vs. how they scored (keeps sinking). k draws, gap 0..1 shades the gap. */
registerElement('x007_trap', (el, p) => {
  const w = el.w ?? 900;
  const h = el.h ?? 400;
  const kf1 = c01(K(el, 'kFelt', p, 0));
  const ks = c01(K(el, 'kScore', p, 0));
  const g = c01(K(el, 'gap', p, 0));
  const X = (d: number) => -w / 2 + (d / 14) * w;
  const felt = (d: number) => h / 2 - 60 - (1 - Math.exp(-d / 2)) * 140;
  const score = (d: number) => -h / 2 + 60 + d * 22;
  const pts = (f: (d: number) => number, k: number) => Array.from({ length: 40 }, (_, i) => { const d = (i / 39) * 14 * k; return [X(d), f(d)]; });
  const a = pts(felt, 1);
  const b = pts(score, 1);
  return S(
    <g>
      <rect x={-w / 2 - 50} y={-h / 2 - 40} width={w + 100} height={h + 110} rx={24} fill={C.grid} opacity={0.85} />
      <line x1={-w / 2} y1={h / 2} x2={w / 2} y2={h / 2} stroke={C.paper} strokeWidth={4} opacity={0.6} />
      {[0, 7, 14].map((d) => txt(`Day ${d}`, X(d), h / 2 + 46, 28, C.paper, 0.75, 'middle', 'Inter'))}
      {g > 0.01 && <path d={'M' + a.map((q) => q.join(',')).join(' L') + ' L' + b.slice().reverse().map((q) => q.join(',')).join(' L') + 'Z'} fill={C.flamingo} opacity={0.25 * g} />}
      {kf1 > 0.01 && <polyline points={pts(felt, kf1).map((q) => q.join(',')).join(' ')} fill="none" stroke={C.aqua} strokeWidth={10} strokeLinecap="round" />}
      {ks > 0.01 && <polyline points={pts(score, ks).map((q) => q.join(',')).join(' ')} fill="none" stroke={C.lemon} strokeWidth={10} strokeLinecap="round" />}
      {kf1 > 0.98 && txt('How Sleepy They Felt', X(14), felt(14) - 24, 32, C.aqua, 1, 'end')}
      {ks > 0.98 && txt('How Well They Did', X(14), score(14) - 26, 32, C.lemon, 1, 'end')}
    </g>,
  );
});

/** Blood sugar after a meal: rested (aqua) comes down, short-sleep (tangerine) takes 40% longer. k draws both. */
registerElement('x007_sugar', (el, p) => {
  const w = el.w ?? 720;
  const h = el.h ?? 320;
  const k = c01(K(el, 'k', p, 0));
  const X = (m: number) => -w / 2 + (m / 240) * w;
  const curve = (m: number, slow: number) => h / 2 - 30 - (h - 90) * (m / 40) * Math.exp(1 - m / 40 / slow) / (slow > 1 ? 1.05 : 1) * (m < 1 ? 0 : 1);
  const line = (slow: number) => Array.from({ length: 60 }, (_, i) => { const m = (i / 59) * 240 * k; return `${X(m).toFixed(1)},${Math.min(h / 2 - 30, curve(m, slow)).toFixed(1)}`; }).join(' ');
  return S(
    <g>
      <rect x={-w / 2 - 50} y={-h / 2 - 40} width={w + 100} height={h + 110} rx={24} fill={C.grid} opacity={0.85} />
      <line x1={-w / 2} y1={h / 2 - 30} x2={w / 2} y2={h / 2 - 30} stroke={C.paper} strokeWidth={4} opacity={0.6} />
      {txt('Blood Sugar After a Meal', 0, -h / 2 - 2, 30, C.paper, 0.8, 'middle', 'Inter')}
      {k > 0.01 && <polyline points={line(1)} fill="none" stroke={C.aqua} strokeWidth={9} strokeLinecap="round" />}
      {k > 0.01 && <polyline points={line(1.4)} fill="none" stroke={C.tangerine} strokeWidth={9} strokeLinecap="round" />}
      {k > 0.98 && <>{txt('Rested', X(40), -h / 2 + 50, 30, C.aqua)}{txt('4 h Sleep', X(150), -h / 2 + 90, 30, C.tangerine)}</>}
    </g>,
  );
});

/** Seven weekday bars of heart attacks; Monday (index 0) +25%, the rest slightly lower so the week total stays the same.
 *  k grows them; hi 0..1 lights Monday. */
registerElement('x007_week', (el, p) => {
  const k = ez(K(el, 'k', p, 0));
  const hi = c01(K(el, 'hi', p, 0));
  const flat = c01(K(el, 'flat', p, 0)); // 0: Monday spike, 1: shows the "same total" line
  const days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
  const v = [1.25, 0.97, 0.96, 0.96, 0.95, 0.96, 0.95];
  return S(
    <g>
      {days.map((d, i) => {
        const x = (i - 3) * 110;
        const hh = 220 * v[i] * k;
        return <g key={d}>
          <rect x={x - 38} y={-hh} width={76} height={hh} rx={10} fill={i === 0 ? mix(C.paper, C.red, ez(hi)) : C.paper} opacity={i === 0 ? 1 : 0.75} />
          {txt(d, x, 44, 30, C.paper, 0.85, 'middle', 'Inter')}
        </g>;
      })}
      {flat > 0.01 && <line x1={-400} y1={-220} x2={-400 + 800 * flat} y2={-220} stroke={C.lemon} strokeWidth={5} strokeDasharray="14 10" />}
      <line x1={-400} y1={0} x2={400} y2={0} stroke={C.paper} strokeWidth={4} opacity={0.6} />
    </g>,
  );
});

/** A wall clock whose hour hand points at `h` (keyframed hours, eased), for "spring forward". */
registerElement('x007_dial', (el, p) => {
  const r = el.r ?? 120;
  const hrs = K(el, 'h', p, 2);
  return S(
    <g>
      <circle r={r} fill={C.paper} stroke={C.cobalt} strokeWidth={14} />
      {Array.from({ length: 12 }, (_, i) => <line key={i} x1={0} y1={-r * 0.8} x2={0} y2={-r * 0.92} stroke={C.ink} strokeWidth={5} transform={`rotate(${i * 30})`} />)}
      <line x1={0} y1={0} x2={0} y2={-r * 0.5} stroke={C.ink} strokeWidth={10} strokeLinecap="round" transform={`rotate(${hrs * 30})`} />
      <line x1={0} y1={0} x2={0} y2={-r * 0.75} stroke={C.ink} strokeWidth={6} strokeLinecap="round" transform={`rotate(${hrs * 360})`} />
      <circle r={10} fill={C.ink} />
    </g>,
  );
});

/** A phone showing the time; dim 0..1 turns the screen off. */
registerElement('x007_phone', (el, p, t) => {
  const dim = c01(K(el, 'dim', p, 0));
  return S(
    <g transform={`scale(${(el.s ?? 300) / 300})`}>
      <rect x={-90} y={-160} width={180} height={320} rx={28} fill={C.ink} stroke={STEEL} strokeWidth={6} />
      <rect x={-76} y={-140} width={152} height={280} rx={16} fill={C.cobalt} opacity={1 - dim * 0.85} />
      {txt(el.s2 ?? '2:00', 0, -20, 58, C.paper, 1 - dim)}
      {txt('AM', 0, 24, 30, C.paper, 1 - dim)}
      <rect x={-30} y={-152} width={60} height={8} rx={4} fill={STEEL} />
    </g>,
  );
});

/** Sockets on a brain cell with adenosine pieces plugging in; caps (caffeine beans) cover the sockets as cap 0..1 rises.
 *  plug 0..1 = how full the sockets are with adenosine. */
registerElement('x007_sockets', (el, p, t) => {
  const plug = c01(K(el, 'plug', p, 0));
  const cap = c01(K(el, 'cap', p, 0));
  const n = 5;
  return S(
    <g>
      <rect x={-320} y={0} width={640} height={90} rx={30} fill="#F79FC4" />
      <rect x={-320} y={50} width={640} height={40} rx={20} fill={C.deep} opacity={0.12} />
      {Array.from({ length: n }, (_, i) => {
        const x = (i - (n - 1) / 2) * 130;
        const kc = ez(c01(cap * n - i));
        const kp = ez(c01(plug * n - i));
        return <g key={i} transform={`translate(${x},0)`}>
          <path d="M-30,0 L-30,-30 L-14,-30 L-14,-14 L14,-14 L14,-30 L30,-30 L30,0Z" fill="#D9729F" />
          {kc > 0.01 && <g transform={`translate(0,${-34 - (1 - kc) * 160})`} opacity={kc}><ellipse rx={30} ry={20} fill="#7A4A2A" /><path d="M-18,0 Q0,-12 18,0" fill="none" stroke="#4E2E1A" strokeWidth={5} /></g>}
          {kp > 0.01 && <g transform={`translate(${kc * Math.sin(t * 2 + i) * 30},${(-34 - (1 - kp) * 160) * (1 - kc) + (-120 - (i % 2) * 30) * kc})`} opacity={kp * (1 - 0.1 * kc)}><circle r={22} fill={C.lemon} /></g>}
        </g>;
      })}
    </g>,
  );
});

/** A shopping basket with supplement bottles (worn or on its own). */
registerElement('x007_basket', (el) => S(
  <g transform={`scale(${(el.s ?? 160) / 160})`}>
    {[-36, 0, 36].map((x, i) => <g key={i}><rect x={x - 14} y={-70} width={28} height={50} rx={6} fill={[C.aqua, C.lemon, C.flamingo][i]} /><rect x={x - 10} y={-80} width={20} height={12} rx={3} fill={C.paper} /></g>)}
    <path d="M-70,-30 L70,-30 L56,40 L-56,40Z" fill={C.tangerine} />
    <path d="M-50,-30 Q0,-110 50,-30" fill="none" stroke={C.tangerine} strokeWidth={8} />
    {[-30, 0, 30].map((x) => <line key={x} x1={x} y1={-24} x2={x * 0.8} y2={34} stroke={C.deep} strokeWidth={4} opacity={0.25} />)}
  </g>,
));

/** A blinking text cursor. */
registerElement('x007_cursor', (el, p, t) => S(<rect x={-5} y={-50} width={10} height={100} rx={4} fill={C.lemon} opacity={Math.floor(t * 2) % 2 ? 0.15 : 1} />));

/** Next video teaser: a faceless parasite (a wavy worm) inside a frame. */
registerElement('x007_worm', (el, p, t) => {
  const pts = Array.from({ length: 30 }, (_, i) => `${-140 + i * 10},${Math.sin(t * 3 + i * 0.5) * 20 * Math.sin((i / 29) * Math.PI)}`).join(' ');
  return S(<g><polyline points={pts} fill="none" stroke={C.aqua} strokeWidth={26} strokeLinecap="round" strokeLinejoin="round" /><polyline points={pts} fill="none" stroke={C.paper} strokeWidth={6} strokeLinecap="round" opacity={0.35} transform="translate(4,-6)" /></g>);
});

/** Walls that slowly breathe in and out at both sides of the stage. k 0..1 = how much. */
registerElement('x007_breathe', (el, p, t) => {
  const k = c01(K(el, 'k', p, 0));
  const b = Math.sin(t * 1.1) * 38 * k;
  const wall = (side: number) => {
    const x0 = side * 960;
    const x1 = side * (860 - b);
    return <path d={`M${x0},-560 L${side * 860},-560 Q${x1},0 ${side * 860},560 L${x0},560Z`} fill={C.grape} opacity={0.22 + 0.12 * k} />;
  };
  return S(<g>{wall(-1)}{wall(1)}</g>);
});

export const _x007 = label;
