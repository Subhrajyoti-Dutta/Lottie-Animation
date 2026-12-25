// Video 012 (Dead Sea) props. Flat shapes in the channel palette, light from the top right,
// no faces on props, no blur. Every prop is drawn around (0, 0); the engine places, fades and
// moves it. Keyframed fields (k, lvl, v, ...) let the scene data land each action on a word.
import React from 'react';
import { registerElement } from '../../shared/engine/registry';
import { kf, step } from '../../shared/engine/kf';
import { C, col } from '../../shared/brand/palette';
import { S, c01, ez, rnd, mix, label } from '../../shared/engine/props';
import './places';
import '../011-536-dark-sky/props';

// derived tones (never picked by hand, see docs/style-guide.md)
const SAND = mix(C.tangerine, C.deep, 0.45);
const SAND_D = mix(C.tangerine, C.deep, 0.62);
const SAND_L = mix(C.tangerine, C.paper, 0.35);
const WATER = C.cobalt;
const WATER_D = mix(C.cobalt, C.deep, 0.35);
const WATER_L = mix(C.cobalt, C.paper, 0.3);
const SALT = C.paper;
const SALT_EDGE = mix(C.paper, C.lemon, 0.35);
const GREEN = mix(C.aqua, C.deep, 0.15);

const P = (pts: [number, number][], close = true) =>
  pts.map(([x, y], i) => `${i ? 'L' : 'M'}${x.toFixed(1)},${y.toFixed(1)}`).join(' ') + (close ? 'Z' : '');

/** Gentle surface wobble on a horizontal line from x0 to x1 at y. */
const surface = (x0: number, x1: number, y: number, t: number, amp = 4, n = 24): [number, number][] =>
  Array.from({ length: n + 1 }, (_, i) => {
    const x = x0 + ((x1 - x0) * i) / n;
    return [x, y + Math.sin(x * 0.02 + t * 1.6) * amp + Math.sin(x * 0.05 - t * 1.1) * amp * 0.4] as [number, number];
  });

// ------------------------------------------------------------------ lake cross-section
/**
 * x012_lake: a lake in a bowl-shaped basin, seen from the side.
 * w, d: basin width and depth (px). lvl: water level 0..1 of the depth (keyframed).
 * two: 0..1 strength of a lighter top layer; mixed: 0..1 (1 = one colour); topT: top layer thickness (px).
 * salt: 0..1 thickness of a white rock-salt floor; warm: 0..1 tint the top layer warm (summer).
 * ghost: 0..1 faint line at an old level (oldLvl). dry: 0..1 cracked ring on exposed slopes.
 */
registerElement('x012_lake', (el, p, t, lt) => {
  const K = (v: any, d: number) => kf(v, p, d);
  const w = el.w ?? 1400, d = el.d ?? 420, hw = w / 2;
  const lvl = c01(K(el.lvl, 0.8));
  const prof = (x: number) => d * (1 - Math.pow(Math.min(1, Math.abs(x) / hw), 2));
  const n = 60;
  const basin: [number, number][] = Array.from({ length: n + 1 }, (_, i) => { const x = -hw + (w * i) / n; return [x, prof(x)]; });
  const eL = el.edgeL ?? 120, eR = el.edgeR ?? 120; // ground beyond the rim on each side
  const ground: [number, number][] = [[-hw - eL, 0], ...basin, [hw + eR, 0], [hw + eR, d + 90], [-hw - eL, d + 90]];
  const yL = d * (1 - lvl);
  const xw = hw * Math.sqrt(Math.max(0, 1 - yL / d));
  const under: [number, number][] = Array.from({ length: 41 }, (_, i) => { const x = xw - (2 * xw * i) / 40; return [x, prof(x)]; });
  const water = [...surface(-xw, xw, yL, t, 3), ...under];
  const two = K(el.two, 0) * (1 - K(el.mixed, 0));
  const topT = el.topT ?? 70;
  const yT = Math.min(d, yL + topT);
  const xt = hw * Math.sqrt(Math.max(0, 1 - yT / d));
  const topBand: [number, number][] = [...surface(-xw, xw, yL, t, 3), [xt, yT], [-xt, yT]];
  const warm = K(el.warm, 0);
  const salt = K(el.salt, 0);
  const sT = 6 + salt * 34;
  const floor: [number, number][] = [
    ...Array.from({ length: 41 }, (_, i) => { const x = -xw * 0.92 + (1.84 * xw * i) / 40; return [x, prof(x)] as [number, number]; }),
    ...Array.from({ length: 41 }, (_, i) => { const x = xw * 0.92 - (1.84 * xw * i) / 40; return [x, prof(x) - sT * (1 - Math.pow(Math.abs(x) / (xw + 1), 4))] as [number, number]; }),
  ];
  const ghost = K(el.ghost, 0);
  const yG = d * (1 - (el.oldLvl ?? 0.95));
  const xg = hw * Math.sqrt(Math.max(0, 1 - yG / d));
  const dry = K(el.dry, 0);
  const g = 1; // the engine fades elements in (an internal fade would restart on carry-overs)
  return S(
    <g opacity={g}>
      <path d={P(ground)} fill={SAND} />
      <path d={P(ground.map(([x, y]) => [x - 14, y + 12]))} fill={SAND_D} opacity={0.35} />
      {lvl > 0.003 && <path d={P(water)} fill={WATER_D} />}
      {lvl > 0.003 && two > 0 && <path d={P(topBand)} fill={mix(WATER_L, C.tangerine, warm * 0.55)} opacity={two} />}
      {lvl > 0.003 && <path d={P(surface(-xw, xw, yL, t, 3), false)} fill="none" stroke={WATER_L} strokeWidth={5} strokeLinecap="round" />}
      {salt > 0.01 && <path d={P(floor)} fill={SALT} opacity={0.92} />}
      {salt > 0.01 && <path d={P(floor.slice(0, 41), false)} fill="none" stroke={SALT_EDGE} strokeWidth={3} opacity={0.8} />}
      {ghost > 0 && <line x1={-xg} y1={yG} x2={xg} y2={yG} stroke={C.paper} strokeWidth={4} strokeDasharray="14 12" opacity={ghost * 0.55} />}
      {dry > 0 && Array.from({ length: 10 }, (_, i) => {
        const side = i % 2 ? 1 : -1;
        const x = side * (xw + (hw - xw) * (0.15 + 0.7 * rnd(i, 3)));
        const y = prof(x);
        return <ellipse key={i} cx={x} cy={y - 2} rx={16 + 14 * rnd(i, 5)} ry={6} fill={C.deep} opacity={dry * 0.85 * ez(dry * 10 - i)} />;
      })}
    </g>,
  );
});

// ------------------------------------------------------------------ depth gauge
/**
 * x012_gauge: a vertical ruler for metres relative to sea level. h: pixel height for the range top..bot.
 * top, bot: values at the ends (default 0 and -600). v: marker value (keyframed). band: [lo, hi] shaded, bandO 0..1.
 * ticks: step between labels. mark2: optional second tick value (m2O opacity). q: 0..1 dotted extension below band.
 */
registerElement('x012_gauge', (el, p, t, lt) => {
  const K = (v: any, d: number) => kf(v, p, d);
  const h = el.h ?? 760, top = el.top ?? 0, bot = el.bot ?? -600;
  const Y = (v: number) => -h / 2 + ((top - v) / (top - bot)) * h;
  const v = K(el.v, -440);
  const ticks = el.ticks ?? 100;
  const bandO = K(el.bandO, 0);
  const g = 1; // the engine fades elements in (an internal fade would restart on carry-overs)
  const m2O = K(el.m2O, 0);
  const q = K(el.q, 0);
  const vals: number[] = [];
  for (let x = top; x >= bot - 1e-6; x -= ticks) vals.push(x);
  return S(
    <g opacity={g}>
      <line x1={0} y1={-h / 2} x2={0} y2={h / 2} stroke={C.paper} strokeWidth={6} strokeLinecap="round" opacity={0.8} />
      {vals.map((x) => (
        <g key={x}>
          <line x1={-14} y1={Y(x)} x2={14} y2={Y(x)} stroke={C.paper} strokeWidth={4} opacity={0.7} />
          <text x={-28} y={Y(x) + 11} textAnchor="end" fontFamily="Inter" fontWeight={600} fontSize={30} fill={C.paper} opacity={0.75}>{x === 0 ? 'sea level' : `${x} m`}</text>
        </g>
      ))}
      {bandO > 0 && el.band && (
        <rect x={-22} y={Y(el.band[1])} width={44} height={Y(el.band[0]) - Y(el.band[1])} rx={12} fill={C.lemon} opacity={0.45 * bandO} />
      )}
      {q > 0 && el.band && <line x1={0} y1={Y(el.band[0])} x2={0} y2={Y(el.band[0]) + 150 * q} stroke={C.lemon} strokeWidth={6} strokeDasharray="10 12" />}
      {m2O > 0 && el.mark2 !== undefined && (
        <g opacity={m2O}>
          <path d={`M30,${Y(el.mark2)} L58,${Y(el.mark2) - 16} L58,${Y(el.mark2) + 16}Z`} fill={C.aqua} />
          <text x={70} y={Y(el.mark2) + 11} fontFamily="Fredoka" fontWeight={600} fontSize={36} fill={C.aqua}>{`${el.mark2} m`}</text>
        </g>
      )}
      <g transform={`translate(0,${Y(v)})`}>
        <circle r={16 + Math.sin(t * 3) * 2} fill={WATER} stroke={C.paper} strokeWidth={4} />
        {el.lab !== false && <text x={34} y={14} fontFamily="Fredoka" fontWeight={600} fontSize={el.lsize ?? 44} fill={C.lemon}>{`${Math.round(v)} m`}</text>}
      </g>
    </g>,
  );
});

// ------------------------------------------------------------------ ground cross-section (sinkholes)
/**
 * x012_ground: ground cut-away near the shore. w, d.
 * lake: 0..1 how far the lake water reaches in from the right (1 = covers all).
 * gw: 0..1 progress of fresh groundwater arrows from the left. cav: 0..1 cavity eaten in the salt layer.
 * sag: 0..1 the surface collapses into the cavity. x: nothing in x/y, those are the engine's.
 */
registerElement('x012_ground0', (el, p, t, lt) => {
  const K = (v: any, d: number) => kf(v, p, d);
  const w = el.w ?? 1500, d = el.d ?? 520, hw = w / 2;
  const lake = c01(K(el.lake, 0));
  const gw = c01(K(el.gw, 0));
  const cav = c01(K(el.cav, 0));
  const sag = c01(K(el.sag, 0));
  const sy = 230, sh = 90; // salt layer top and thickness
  const cx = 60, cw = 260 * cav; // cavity centre and half width
  const surfY = (x: number) => {
    const u = Math.abs(x - cx) / Math.max(1, cw * 0.95);
    return u < 1 ? sag * (sy + sh * 0.55) * Math.pow(1 - u * u, 1.2) : 0;
  };
  const top: [number, number][] = Array.from({ length: 81 }, (_, i) => { const x = -hw + (w * i) / 80; return [x, surfY(x)]; });
  const cavPts: [number, number][] = Array.from({ length: 41 }, (_, i): [number, number] => {
    const a = Math.PI * (i / 40);
    return [cx + Math.cos(a) * cw, sy + sh / 2 - Math.sin(a) * (sh / 2 + 18 * cav)];
  }).concat(Array.from({ length: 41 }, (_, i) => {
    const a = Math.PI * (i / 40);
    return [cx - Math.cos(a) * cw, sy + sh / 2 + Math.sin(a) * (sh / 2) * 0.9];
  }) as [number, number][]);
  const g = 1; // the engine fades elements in (an internal fade would restart on carry-overs)
  const lakeX = hw - w * lake;
  return S(
    <g opacity={g}>
      <path d={P([...top, [hw, d], [-hw, d]])} fill={SAND} />
      <rect x={-hw} y={sy} width={w} height={sh} fill={SALT} opacity={0.9} />
      <line x1={-hw} y1={sy} x2={hw} y2={sy} stroke={SALT_EDGE} strokeWidth={3} />
      {Array.from({ length: 9 }, (_, i) => <line key={i} x1={-hw + 40 + i * 170} y1={110 + (i % 3) * 30} x2={-hw + 130 + i * 170} y2={110 + (i % 3) * 30} stroke={SAND_D} strokeWidth={4} opacity={0.5} />)}
      {cav > 0.01 && <path d={P(cavPts)} fill={C.deep} />}
      {sag > 0.01 && <path d={P([...top.filter(([x]) => Math.abs(x - cx) < cw), [cx + cw, 0], [cx - cw, 0]])} fill={C.deep} opacity={0.9} />}
      {lake > 0.01 && <path d={P([...surface(lakeX, hw, -70, t, 3), [hw, 0], [lakeX - 30, 0]])} fill={WATER} opacity={0.95} />}
      {lake > 0.01 && <rect x={lakeX} y={14} width={hw - lakeX} height={sy - 14} fill={WATER} opacity={0.22} />}
      {gw > 0 && Array.from({ length: 4 }, (_, i) => {
        const y = 150 + i * 40;
        const L = 140;
        const x0 = -hw + 40 + ((t * 120 + i * 90) % 260);
        const reach = -hw + 40 + (w * 0.55) * gw;
        return x0 + L < reach + 260 && (
          <g key={i} opacity={ez(gw * 3) * 0.9}>
            <line x1={Math.min(x0, reach)} y1={y} x2={Math.min(x0 + L, reach)} y2={y} stroke={WATER_L} strokeWidth={8} strokeLinecap="round" />
            <path d={`M${Math.min(x0 + L, reach) + 16},${y} L${Math.min(x0 + L, reach) - 6},${y - 13} L${Math.min(x0 + L, reach) - 6},${y + 13}Z`} fill={WATER_L} />
          </g>
        );
      })}
    </g>,
  );
});

// ------------------------------------------------------------------ salt snow
/** x012_snow: flakes falling in a w x h band. rate 0..1 (share of n flakes shown). fingers 0..1 thin salty fingers from the top. */
registerElement('x012_snow', (el, p, t, lt) => {
  const K = (v: any, d: number) => kf(v, p, d);
  const w = el.w ?? 1200, h = el.h ?? 600, n = el.n ?? 60;
  const rate = c01(K(el.rate, 1));
  const fingers = c01(K(el.fingers, 0));
  const g = 1; // the engine fades elements in (an internal fade would restart on carry-overs)
  return S(
    <g opacity={g}>
      {fingers > 0 && Array.from({ length: 14 }, (_, i) => {
        const x = -w / 2 + (w * (i + 0.5)) / 14;
        const L = h * 0.45 * fingers * (0.6 + 0.4 * rnd(i, 2));
        return <path key={'f' + i} d={`M${x - 9},0 Q${x + Math.sin(t + i) * 8},${L * 0.6} ${x},${L} Q${x + Math.sin(t + i) * 8},${L * 0.6} ${x + 9},0Z`} fill={mix(C.tangerine, C.cobalt, 0.55)} opacity={0.75} />;
      })}
      {Array.from({ length: n }, (_, i) => {
        if (i / n >= rate) return null;
        const sp = 40 + 50 * rnd(i, 1);
        const y0 = (rnd(i, 2) * h + t * sp) % h;
        const x = -w / 2 + rnd(i, 3) * w + Math.sin(t * 1.3 + i) * 10;
        const s = 5 + 6 * rnd(i, 4);
        const fade = Math.min(1, y0 / 40, (h - y0) / 40);
        return <path key={i} d={`M${x},${y0 - s} L${x + s},${y0} L${x},${y0 + s} L${x - s},${y0}Z`} fill={SALT} opacity={0.9 * Math.max(0, fade)}
          transform={`rotate(${(t * 40 + i * 30) % 360} ${x} ${y0})`} />;
      })}
    </g>,
  );
});

// ------------------------------------------------------------------ evaporation ponds (top view)
/** x012_ponds: cols x rows of ponds. water 0..1, crust 0..1 (white mineral crust grows). */
registerElement('x012_ponds0', (el, p, t, lt) => {
  const K = (v: any, d: number) => kf(v, p, d);
  const cols = el.cols ?? 3, rows = el.rows ?? 2, pw = el.pw ?? 260, ph = el.ph ?? 170, gap = 34;
  const water = c01(K(el.water, 1));
  const crust = c01(K(el.crust, 0));
  const W = cols * pw + (cols - 1) * gap, H = rows * ph + (rows - 1) * gap;
  const g = 1; // the engine fades elements in (an internal fade would restart on carry-overs)
  return S(
    <g opacity={g}>
      <rect x={-W / 2 - 30} y={-H / 2 - 30} width={W + 60} height={H + 60} rx={26} fill={SAND} />
      {Array.from({ length: cols * rows }, (_, i) => {
        const cx = -W / 2 + (i % cols) * (pw + gap);
        const cy = -H / 2 + Math.floor(i / cols) * (ph + gap);
        const wq = c01(water * 1.4 - (i / (cols * rows)) * 0.4);
        return (
          <g key={i}>
            <rect x={cx} y={cy} width={pw} height={ph} rx={14} fill={SAND_D} />
            <rect x={cx + 6} y={cy + 6} width={pw - 12} height={ph - 12} rx={10} fill={WATER} opacity={wq * 0.9} />
            {Array.from({ length: 5 }, (_, j) => (
              <circle key={j} cx={cx + pw * (0.2 + 0.6 * rnd(i * 7 + j, 1))} cy={cy + ph * (0.25 + 0.5 * rnd(i * 7 + j, 2))}
                r={Math.max(0, crust * (22 + 18 * rnd(i * 7 + j, 3)))} fill={SALT} opacity={0.9} />
            ))}
            {wq > 0.2 && <path d={P(surface(cx + 20, cx + pw - 20, cy + ph * 0.5, t + i, 3, 10), false)} fill="none" stroke={WATER_L} strokeWidth={3} opacity={0.6 * wq} />}
          </g>
        );
      })}
    </g>,
  );
});

// ------------------------------------------------------------------ Jordan river schematic
/**
 * x012_river: the Jordan from the Sea of Galilee (top) to the Dead Sea (bottom), with drops flowing.
 * east, west: 0..1 how much of each side pipe is drawn. eastQ, westQ: share of drops that turn into each pipe.
 * flow: 0..1 number of drops shown. ds: 0..1 Dead Sea shown at the bottom. glow: 0..1 Galilee highlight.
 * extra: 0..1 small extra pumps along the river.
 */
const riverPt = (s: number): [number, number] => [Math.sin(s * 9) * 26 + s * -10, -330 + s * 560];
registerElement('x012_river0', (el, p, t, lt) => {
  const K = (v: any, d: number) => kf(v, p, d);
  const east = c01(K(el.east, 0)), west = c01(K(el.west, 0));
  const eastQ = c01(K(el.eastQ, 0)), westQ = c01(K(el.westQ, 0));
  const flow = c01(K(el.flow, 1)), ds = c01(K(el.ds, 1)), glow = c01(K(el.glow, 0)), extra = c01(K(el.extra, 0));
  const river = Array.from({ length: 41 }, (_, i) => riverPt(i / 40));
  // west pipe leaves the lake to the left and runs south; east pipe leaves the Yarmouk (s = 0.25) to the right
  const wPts: [number, number][] = [[-40, -400], [-260, -400], [-300, -300], [-300, 300]];
  const e0 = riverPt(0.25);
  const ePts: [number, number][] = [[e0[0], e0[1]], [240, e0[1]], [280, e0[1] + 80], [280, 260]];
  const along = (pts: [number, number][], f: number): [number, number] => {
    const L = pts.slice(1).map((q, i) => Math.hypot(q[0] - pts[i][0], q[1] - pts[i][1]));
    let d = f * L.reduce((a, b) => a + b, 0);
    for (let i = 0; i < L.length; i++) {
      if (d <= L[i]) { const u = d / L[i]; return [pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u]; }
      d -= L[i];
    }
    return pts[pts.length - 1];
  };
  const partial = (pts: [number, number][], f: number) => Array.from({ length: 30 }, (_, i) => along(pts, (f * i) / 29));
  const n = 26;
  const g = 1; // the engine fades elements in (an internal fade would restart on carry-overs)
  return S(
    <g opacity={g}>
      <ellipse cx={0} cy={-400} rx={70 + glow * 8} ry={70 + glow * 8} fill={C.lemon} opacity={0.25 * glow} />
      <ellipse cx={0} cy={-400} rx={58} ry={62} fill={WATER} />
      <path d={P(river, false)} fill="none" stroke={WATER} strokeWidth={14} strokeLinecap="round" />
      <path d={P(river, false)} fill="none" stroke={WATER_L} strokeWidth={4} strokeLinecap="round" opacity={0.5} />
      {ds > 0 && <path d="M-40,240 C-70,300 -60,420 -20,470 C20,500 50,430 50,340 C50,270 30,230 -40,240Z" fill={WATER} opacity={ds} />}
      {west > 0 && <path d={P(partial(wPts, west), false)} fill="none" stroke={C.paper} strokeWidth={16} strokeLinecap="round" strokeLinejoin="round" opacity={0.85} />}
      {east > 0 && <path d={P(partial(ePts, east), false)} fill="none" stroke={C.paper} strokeWidth={16} strokeLinecap="round" strokeLinejoin="round" opacity={0.85} />}
      {extra > 0 && [0.45, 0.62, 0.78].map((s, i) => {
        const [x, y] = riverPt(s);
        const dir = i % 2 ? 1 : -1;
        return <line key={i} x1={x} y1={y} x2={x + dir * 120 * c01(extra * 3 - i)} y2={y} stroke={C.paper} strokeWidth={10} strokeLinecap="round" opacity={0.7} />;
      })}
      {Array.from({ length: n }, (_, i) => {
        if (i / n >= flow) return null;
        const u = (t * 0.12 + i / n) % 1;
        const r = rnd(i, 9);
        let pt: [number, number];
        let o = 1;
        if (r < westQ * west) {
          pt = u < 0.08 ? [0, -400] : along(wPts, (u - 0.08) / 0.92);
        } else if (r < westQ * west + eastQ * east) {
          pt = u < 0.25 ? riverPt(u) : along(ePts, (u - 0.25) / 0.75);
        } else {
          pt = riverPt(u);
          o = u > 0.95 ? (1 - u) / 0.05 : 1;
        }
        return <circle key={i} cx={pt[0]} cy={pt[1]} r={9} fill={WATER_L} stroke={C.paper} strokeWidth={2} opacity={o} />;
      })}
    </g>,
  );
});

// ------------------------------------------------------------------ Dead Sea map
/**
 * x012_map: a simple map of the rift. old: 0..1 the 1960s outline (faint ghost); now: 0..1 today's smaller north basin;
 * south: 0..1 water in the shallow south basin; split: 0..1 the waist dries; ponds: 0..1 industrial ponds;
 * lisan: 0..1 the Ice Age lake fills the valley; coast: 0..1 Mediterranean coast and Galilee;
 * pipe: 0..1 dashed pipeline drawn from the Red Sea (bottom); rift: 0..1 the rift line; gulf: 0..1 Red Sea tip.
 * lost: 0..1 tint the area lost since the 1960s. dots: 0..1 sinkhole dots along the shores.
 */
const NORTH_OLD = 'M-10,-250 C40,-250 70,-170 72,-60 C74,20 60,60 52,80 L20,92 C6,94 -8,90 -22,84 C-44,40 -58,-60 -56,-150 C-54,-220 -40,-250 -10,-250Z';
const NORTH_NOW = 'M-8,-232 C34,-232 58,-166 60,-62 C62,8 50,48 40,66 L18,74 C6,76 -6,72 -16,66 C-36,30 -46,-62 -44,-148 C-42,-206 -32,-232 -8,-232Z';
const SOUTH = 'M-24,96 C-10,92 30,92 52,100 C66,140 64,200 40,236 C20,248 0,246 -14,236 C-34,190 -38,130 -24,96Z';
registerElement('x012_map', (el, p, t, lt) => {
  const K = (v: any, d: number) => kf(v, p, d);
  const old = K(el.old, 0), now = K(el.now, 1), south = K(el.south, 0), split = K(el.split, 0), ponds = K(el.ponds, 0);
  const lisan = K(el.lisan, 0), coast = K(el.coast, 0), pipe = K(el.pipe, 0), rift = K(el.rift, 0), gulf = K(el.gulf, 0);
  const lost = K(el.lost, 0), dots = K(el.dots, 0);
  const g = 1; // the engine fades elements in (an internal fade would restart on carry-overs)
  const shore = Array.from({ length: 60 }, (_, i) => {
    const s = i / 59;
    const side = i % 2 ? 1 : -1;
    return [side * (46 + 14 * rnd(i, 2)) + (side > 0 ? 6 : -4), -230 + s * 300] as [number, number];
  });
  const land = K(el.land, 1);
  return S(
    <g opacity={g}>
      {land > 0 && <rect x={-4000} y={-4000} width={8000} height={8000} fill={mix(C.navy, C.tangerine, 0.2)} opacity={land} />}
      {land > 0 && <path d="M-70,-4000 L80,-4000 L90,4000 L-80,4000Z" fill={mix(C.navy, C.tangerine, 0.1)} opacity={land} />}
      {coast > 0 && (
        <g opacity={coast}>
          <path d="M-1500,-1500 L-300,-1500 C-330,-900 -350,-500 -380,-250 C-410,0 -440,200 -470,420 C-500,700 -560,1000 -600,1500 L-1500,1500Z" fill={WATER} opacity={0.75} />
          <path d="M-300,-1500 C-330,-900 -350,-500 -380,-250 C-410,0 -440,200 -470,420 C-500,700 -560,1000 -600,1500" fill="none" stroke={WATER_L} strokeWidth={6} opacity={0.8} />
          <ellipse cx={30} cy={-560} rx={30} ry={46} fill={WATER} />
          <path d={P(Array.from({ length: 30 }, (_, i) => [30 + Math.sin(i * 0.9) * 10 - i * 0.6, -514 + i * 9.4] as [number, number]), false)} fill="none" stroke={WATER} strokeWidth={9} strokeLinecap="round" />
        </g>
      )}
      {rift > 0 && <path d={`M-20,${-760 + 0 * rift} L-20,${-760 + 1500 * rift}`} stroke={C.lemon} strokeWidth={5} strokeDasharray="20 16" opacity={0.7} />}
      {lisan > 0 && (
        <path d="M30,-520 C60,-430 90,-200 85,0 C80,200 70,300 40,330 C10,340 -40,320 -55,240 C-70,120 -70,-120 -40,-300 C-20,-420 0,-520 30,-520Z"
          fill={WATER} opacity={0.85 * lisan} />
      )}
      {old > 0 && <path d={NORTH_OLD} fill={lost > 0 ? mix(C.tangerine, C.deep, 0.3) : 'none'} fillOpacity={lost * 0.7} stroke={C.paper} strokeWidth={5} strokeDasharray="12 10" opacity={old} />}
      {old > 0 && <path d={SOUTH} fill="none" stroke={C.paper} strokeWidth={5} strokeDasharray="12 10" opacity={old} />}
      <path d={NORTH_NOW} fill={WATER} opacity={now} />
      <path d={NORTH_OLD} fill={WATER} opacity={(1 - now) * (1 - lisan)} />
      {south > 0 && <path d={SOUTH} fill={WATER} opacity={south} />}
      {split > 0 && <rect x={-26} y={76} width={84} height={22} rx={8} fill={SAND} opacity={split} />}
      {ponds > 0 && (
        <g opacity={ponds}>
          <path d={SOUTH} fill={mix(C.cobalt, C.aqua, 0.45)} />
          {[136, 176, 212].map((y) => <line key={y} x1={-40} y1={y} x2={70} y2={y} stroke={SAND_L} strokeWidth={5} />)}
          <line x1={14} y1={96} x2={14} y2={244} stroke={SAND_L} strokeWidth={5} />
          <path d={SOUTH} fill="none" stroke={SAND_L} strokeWidth={5} />
        </g>
      )}
      {dots > 0 && shore.map(([x, y], i) => <circle key={i} cx={x} cy={y} r={7} fill={C.deep} stroke={C.lemon} strokeWidth={2.5} opacity={c01(dots * 60 - i)} />)}
      {gulf > 0 && <path d="M-60,980 L-30,700 L10,700 L40,980Z" fill={WATER} opacity={gulf} />}
      {pipe > 0 && <path d={`M-10,700 L-10,${700 - 450 * pipe}`} stroke={C.paper} strokeWidth={10} strokeDasharray="22 14" strokeLinecap="round" />}
    </g>,
  );
});

// ------------------------------------------------------------------ level chart
/**
 * x012_chart: lake level by year. pts: [[year, level], ...]. n: points revealed (keyframed, fractional = drawing).
 * hi: 0..1 highlight of the steepening last part. Axis 1920..2030, -380..-450.
 */
registerElement('x012_chart', (el, p, t, lt) => {
  const K = (v: any, d: number) => kf(v, p, d);
  const W = el.w ?? 1100, H = el.h ?? 560;
  const pts: [number, number][] = el.pts ?? [];
  const X = (y: number) => -W / 2 + ((y - 1920) / 110) * W;
  const Y = (v: number) => -H / 2 + ((-380 - v) / 70) * H;
  const n = K(el.n, pts.length);
  const hi = K(el.hi, 0);
  const shown: [number, number][] = [];
  for (let i = 0; i < pts.length; i++) {
    if (i + 1 <= n) shown.push([X(pts[i][0]), Y(pts[i][1])]);
    else if (i > 0 && n > i) {
      // the segment to point i grows while n goes from i to i + 1
      const u = n - i;
      const a = pts[i - 1], b = pts[i];
      shown.push([X(a[0] + (b[0] - a[0]) * u), Y(a[1] + (b[1] - a[1]) * u)]);
      break;
    }
  }
  const g = 1; // the engine fades elements in (an internal fade would restart on carry-overs)
  return S(
    <g opacity={g}>
      <line x1={-W / 2} y1={H / 2} x2={W / 2} y2={H / 2} stroke={C.paper} strokeWidth={4} opacity={0.6} />
      <line x1={-W / 2} y1={-H / 2} x2={-W / 2} y2={H / 2} stroke={C.paper} strokeWidth={4} opacity={0.6} />
      {[-390, -410, -430, -450].map((v) => (
        <g key={v}>
          <line x1={-W / 2} y1={Y(v)} x2={W / 2} y2={Y(v)} stroke={C.paper} strokeWidth={2} opacity={0.15} />
          <text x={-W / 2 - 16} y={Y(v) + 10} textAnchor="end" fontFamily="Inter" fontWeight={600} fontSize={28} fill={C.paper} opacity={0.7}>{`${v} m`}</text>
        </g>
      ))}
      {[1930, 1970, 2010].map((y) => <text key={y} x={X(y)} y={H / 2 + 42} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={28} fill={C.paper} opacity={0.7}>{y}</text>)}
      {hi > 0 && pts.length > 2 && (
        <path d={P([[X(pts[2][0]), Y(pts[2][1])], [X(pts[pts.length - 1][0]), Y(pts[pts.length - 1][1])]], false)} stroke={C.flamingo} strokeWidth={26} strokeLinecap="round" opacity={0.35 * hi} fill="none" />
      )}
      {shown.length > 1 && <path d={P(shown, false)} fill="none" stroke={C.lemon} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" />}
      {shown.map(([x, y], i) => i < Math.floor(n) && <circle key={i} cx={x} cy={y} r={11} fill={WATER} stroke={C.paper} strokeWidth={4} />)}
      {pts.map(([yr, v], i) => i < Math.floor(n) && (
        <text key={'l' + i} x={X(yr)} y={Y(v) - 22} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={32} fill={C.paper}>{`${v}`}</text>
      ))}
    </g>,
  );
});

// ------------------------------------------------------------------ glass
/** x012_glass: a drinking glass. fill 0..1 water level; salt 0..1 salt pile height; two 0..1 layered drink; mixed 0..1. */
registerElement('x012_glass', (el, p, t, lt) => {
  const K = (v: any, d: number) => kf(v, p, d);
  const w = el.w ?? 200, h = el.h ?? 280;
  const fill = c01(K(el.fill, 0.8)), salt = c01(K(el.salt, 0)), two = K(el.two, 0), mixed = K(el.mixed, 0);
  const yW = h / 2 - h * fill;
  const tw = (y: number) => (w / 2) * (0.82 + 0.18 * ((h / 2 - y) / h));
  const g = 1; // the engine fades elements in (an internal fade would restart on carry-overs)
  const ph = salt * h * 0.7;
  const layerY = yW + (h / 2 - yW) * 0.45;
  return S(
    <g opacity={g}>
      <path d={P([[-tw(yW), yW], [tw(yW), yW], [tw(h / 2), h / 2], [-tw(h / 2), h / 2]])} fill={WATER} opacity={0.75} />
      {two > 0 && <path d={P([[-tw(yW), yW], [tw(yW), yW], [tw(layerY), layerY], [-tw(layerY), layerY]])} fill={WATER_L} opacity={two * (1 - mixed)} />}
      {two > 0 && <path d={P([[-tw(layerY), layerY], [tw(layerY), layerY], [tw(h / 2), h / 2], [-tw(h / 2), h / 2]])} fill={WATER_D} opacity={two * (1 - mixed) * 0.9} />}
      {salt > 0 && <path d={`M${-w * 0.36},${h / 2 - 6} Q0,${h / 2 - 6 - ph * 2} ${w * 0.36},${h / 2 - 6}Z`} fill={SALT} />}
      <path d={P([[-w / 2, -h / 2], [-tw(h / 2), h / 2], [tw(h / 2), h / 2], [w / 2, -h / 2]], false)} fill="none" stroke={C.paper} strokeWidth={7} strokeLinejoin="round" strokeLinecap="round" />
      <line x1={w * 0.3} y1={-h * 0.35} x2={w * 0.26} y2={h * 0.2} stroke={C.paper} strokeWidth={5} opacity={0.35} strokeLinecap="round" />
    </g>,
  );
});

// ------------------------------------------------------------------ building (hotel / 15-floor block)
/** x012_block: building with n floors. wl: 0..1 water level against it, from the bottom. sign: optional text on the roof. */
registerElement('x012_block', (el, p, t, lt) => {
  const K = (v: any, d: number) => kf(v, p, d);
  const n = el.n ?? 6, fw = el.w ?? 260, fh = el.fh ?? 46;
  const H = n * fh;
  const wl = c01(K(el.wl, 0));
  const c = col(el.color ?? 'grape');
  const g = 1; // the engine fades elements in (an internal fade would restart on carry-overs)
  return S(
    <g opacity={g}>
      <rect x={-fw / 2 - 12} y={-H + 10} width={fw} height={H} rx={8} fill={C.deep} opacity={0.35} />
      <rect x={-fw / 2} y={-H} width={fw} height={H} rx={8} fill={c} />
      <rect x={-fw / 2} y={-H} width={fw * 0.35} height={H} rx={8} fill={C.deep} opacity={0.18} />
      {Array.from({ length: n }, (_, i) => Array.from({ length: 4 }, (_, j) => (
        <rect key={i * 4 + j} x={-fw / 2 + 22 + j * ((fw - 44) / 4)} y={-H + 12 + i * fh} width={(fw - 44) / 4 - 14} height={fh - 22} rx={4}
          fill={rnd(i * 4 + j, 4) > 0.6 ? C.lemon : C.paper} opacity={0.75} />
      )))}
      {el.sign && <text x={0} y={-H - 18} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={40} fill={C.paper}>{el.sign}</text>}
      {wl > 0 && <rect x={-fw / 2 - 160} y={-H * wl} width={fw + 320} height={H * wl} fill={WATER} opacity={0.55} />}
      {wl > 0 && <path d={P(surface(-fw / 2 - 160, fw / 2 + 160, -H * wl, t, 4), false)} stroke={WATER_L} strokeWidth={5} fill="none" />}
    </g>,
  );
});

// ------------------------------------------------------------------ broken steps
/** x012_steps: steps going down to the right. water 0..1 (sea at the bottom step), brk 0..1 (cracks, last steps gone). */
registerElement('x012_steps', (el, p, t, lt) => {
  const K = (v: any, d: number) => kf(v, p, d);
  const n = 6, sw = 90, sh = 44;
  const water = c01(K(el.water, 1)), brk = c01(K(el.brk, 0));
  const g = 1; // the engine fades elements in (an internal fade would restart on carry-overs)
  return S(
    <g opacity={g}>
      {Array.from({ length: n }, (_, i) => {
        const gone = i >= n - 2 ? brk : 0;
        return (
          <g key={i} opacity={1 - gone} transform={`translate(${gone * 10},${gone * 40}) rotate(${gone * (i % 2 ? 8 : -6)} ${i * sw} ${i * sh})`}>
            <rect x={i * sw - sw * 3} y={i * sh - sh * 3} width={sw} height={sh * (n - i) + 30} fill={C.paper} opacity={0.85} />
            <rect x={i * sw - sw * 3} y={i * sh - sh * 3} width={sw} height={10} fill={SAND_L} />
          </g>
        );
      })}
      {brk > 0 && <path d={`M${sw * 0},${sh * 0} l20,26 l-14,18 l26,30`} stroke={C.deep} strokeWidth={5} fill="none" opacity={brk} />}
      {water > 0 && <path d={P([...surface(sw * 1.6, sw * 6, sh * 3.4 + (1 - water) * sh * 2.4, t, 4, 14), [sw * 6, sh * 6], [sw * 1.6, sh * 6]])} fill={WATER} opacity={0.9 * Math.min(1, water * 4)} />}
      <rect x={sw * 1.6} y={sh * 3.4 + 12} width={sw * 4.4} height={sh * 3} fill={SAND} opacity={1 - water} />
    </g>,
  );
});

// ------------------------------------------------------------------ sinkhole (seen from above, slightly tilted)
/** x012_hole: a sinkhole opening. k 0..1 (sags open slowly, never pops). r: radius at full size. */
registerElement('x012_hole', (el, p, t, lt) => {
  const K = (v: any, d: number) => kf(v, p, d);
  const k = ez(K(el.k, 1));
  const r = el.r ?? 120;
  if (k <= 0.001) return null;
  return S(
    <g>
      <ellipse rx={r * 1.25 * k} ry={r * 0.42 * k} fill={SAND_D} opacity={0.7} />
      <ellipse rx={r * k} ry={r * 0.33 * k} fill={C.deep} />
      <ellipse cy={r * 0.06 * k} rx={r * 0.8 * k} ry={r * 0.2 * k} fill={C.ink} />
      {Array.from({ length: 6 }, (_, i) => {
        const a = (i / 6) * Math.PI * 2 + 0.4;
        const x0 = Math.cos(a) * r * 1.0 * k, y0 = Math.sin(a) * r * 0.34 * k;
        return <path key={i} d={`M${x0},${y0} l${Math.cos(a) * 26 * k},${Math.sin(a) * 9 * k} l${Math.cos(a + 0.5) * 18 * k},${Math.sin(a + 0.5) * 6 * k}`} stroke={C.deep} strokeWidth={4} fill="none" />;
      })}
    </g>,
  );
});

// ------------------------------------------------------------------ drill core
/** x012_core: a horizontal core of mud bands, a thick salt band and pebbles. k 0..1 drawn from left to right; hi 0..1 glow on the pebbles. */
registerElement('x012_core', (el, p, t, lt) => {
  const K = (v: any, d: number) => kf(v, p, d);
  const w = el.w ?? 1500, h = el.h ?? 90;
  const k = c01(K(el.k, 1)), hi = K(el.hi, 0);
  const x0 = -w / 2, shownW = w * k;
  const bands: [number, number, string][] = [];
  let x = 0, i = 0;
  while (x < w * 0.45) { const bw = 30 + 50 * rnd(i, 1); bands.push([x, bw, i % 2 ? SAND : SAND_D]); x += bw; i++; }
  const saltX = w * 0.47, saltW = w * 0.25, pebX = saltX - w * 0.06, pebW = w * 0.06;
  x = saltX + saltW; i = 40;
  while (x < w) { const bw = 30 + 50 * rnd(i, 1); bands.push([x, bw, i % 2 ? SAND : SAND_D]); x += bw; i++; }
  return S(
    <g>
      <rect x={x0 - 8} y={-h / 2 + 10} width={shownW} height={h} rx={h / 2} fill={C.deep} opacity={0.35} />
      {bands.map(([bx, bw, c], j) => bx < shownW && <rect key={j} x={x0 + bx} y={-h / 2} width={Math.min(bw, shownW - bx)} height={h} fill={c} />)}
      {saltX < shownW && <rect x={x0 + saltX} y={-h / 2} width={Math.min(saltW, shownW - saltX)} height={h} fill={SALT} />}
      {pebX < shownW && <rect x={x0 + pebX} y={-h / 2} width={Math.min(pebW, shownW - pebX)} height={h} fill={SAND_L} />}
      {pebX < shownW && Array.from({ length: 9 }, (_, j) => {
        const px = x0 + pebX + 12 + (j % 3) * (pebW / 3.2), py = -h / 2 + 18 + Math.floor(j / 3) * (h / 3.4);
        return px < x0 + shownW && <ellipse key={j} cx={px} cy={py} rx={13} ry={10} fill={mix(C.paper, C.tangerine, 0.25 + 0.3 * rnd(j, 2))} stroke={C.deep} strokeWidth={2} />;
      })}
      {hi > 0 && <rect x={x0 + pebX - 10} y={-h / 2 - 14} width={pebW + 20} height={h + 28} rx={18} fill="none" stroke={C.lemon} strokeWidth={6} opacity={hi * (0.7 + 0.3 * Math.sin(t * 4))} />}
      <rect x={x0} y={-h / 2} width={shownW} height={h} rx={h / 2} fill="none" stroke={C.paper} strokeWidth={4} opacity={0.6} />
    </g>,
  );
});

// ------------------------------------------------------------------ pools grid
/** x012_pools: cols x rows of tiny swimming pools. k 0..1 rows appear; drain 0..1 a staggered wave empties them (leaving keep share). */
registerElement('x012_pools', (el, p, t, lt) => {
  const K = (v: any, d: number) => kf(v, p, d);
  const cols = el.cols ?? 16, rows = el.rows ?? 6, s = el.s ?? 70;
  const k = K(el.k, 1), drain = K(el.drain, 0), keep = el.keep ?? 0.08;
  const W = cols * s, H = rows * s;
  return S(
    <g>
      {Array.from({ length: cols * rows }, (_, i) => {
        const c = i % cols, r = Math.floor(i / cols);
        const app = ez((k * rows - r) * 1.5 - c / cols);
        if (app <= 0) return null;
        const kept = rnd(i, 6) < keep;
        const dq = kept ? 0 : ez(drain * 2.2 - c / cols - 0.2 * rnd(i, 7));
        const x = -W / 2 + c * s, y = -H / 2 + r * s;
        return (
          <g key={i} opacity={app} transform={`translate(${x + s / 2},${y + s / 2 + (1 - app) * 10})`}>
            <rect x={-s * 0.4} y={-s * 0.28} width={s * 0.8} height={s * 0.56} rx={8} fill={C.paper} opacity={0.85} />
            <rect x={-s * 0.33} y={-s * 0.21 + s * 0.42 * dq} width={s * 0.66} height={s * 0.42 * (1 - dq)} rx={5} fill={WATER} />
          </g>
        );
      })}
    </g>,
  );
});

// ------------------------------------------------------------------ rising vapour / drops held by salt
/** x012_vapor: wavy lines rising from a w-wide surface. rate 0..1. */
registerElement('x012_vapor', (el, p, t, lt) => {
  const rate = c01(kf(el.rate, p, 1));
  const w = el.w ?? 900, n = el.n ?? 10;
  return S(
    <g>
      {Array.from({ length: n }, (_, i) => {
        if (i / n >= rate) return null;
        const u = (t * 0.35 + rnd(i, 1)) % 1;
        const x = -w / 2 + w * ((i + 0.5) / n) + Math.sin(i) * 20;
        const y = -u * 220;
        return <path key={i} d={`M${x},${y} q10,-14 0,-28 q-10,-14 0,-28`} stroke={C.paper} strokeWidth={5} fill="none" strokeLinecap="round" opacity={0.6 * Math.sin(u * Math.PI)} />;
      })}
    </g>,
  );
});

/** x012_hold: water drops on a surface try to rise; salt grains hold more and more of them (hold 0..1). */
registerElement('x012_hold', (el, p, t, lt) => {
  const hold = c01(kf(el.hold, p, 0));
  const w = el.w ?? 900, n = el.n ?? 9;
  return S(
    <g>
      {Array.from({ length: n }, (_, i) => {
        const x = -w / 2 + w * ((i + 0.5) / n);
        const held = (i * 7) % n < hold * n;
        const u = (t * 0.45 + rnd(i, 2)) % 1;
        const y = held ? -18 - Math.abs(Math.sin(t * 3 + i)) * 22 : -u * 260;
        const o = held ? 1 : Math.sin(u * Math.PI);
        return (
          <g key={i}>
            <path d={`M${x},${y - 22} C${x + 14},${y - 4} ${x + 14},${y + 10} ${x},${y + 12} C${x - 14},${y + 10} ${x - 14},${y - 4} ${x},${y - 22}Z`} fill={WATER_L} opacity={o} />
            {held && <line x1={x} y1={y + 12} x2={x} y2={4} stroke={SALT_EDGE} strokeWidth={4} />}
            {held && <rect x={x - 10} y={0} width={20} height={20} rx={4} fill={SALT} transform={`rotate(20 ${x} 10)`} />}
          </g>
        );
      })}
    </g>,
  );
});

// ------------------------------------------------------------------ underwater
/** x012_under: a full-frame underwater wash with drifting light ripples. o 0..1. Place at 960, 540. */
registerElement('x012_under0', (el, p, t, lt) => {
  const o = c01(kf(el.o, p, 1)) ;
  return S(
    <g opacity={o}>
      <rect x={-1100} y={-640} width={2200} height={1280} fill={mix(C.cobalt, C.deep, 0.55)} opacity={0.75} />
      {Array.from({ length: 12 }, (_, i) => {
        const y = -560 + i * 95 + Math.sin(t * 0.5 + i) * 12;
        return <path key={i} d={P(surface(-1100, 1100, y, t * 0.7 + i, 10, 30), false)} stroke={C.paper} strokeWidth={3} fill="none" opacity={0.06 + 0.04 * Math.sin(t + i)} />;
      })}
    </g>,
  );
});

// ------------------------------------------------------------------ heat shimmer
/** x012_heat: soft wavy heat lines over a w-wide area. */
registerElement('x012_heat', (el, p, t, lt) => {
  const w = el.w ?? 1600;
  return S(
    <g opacity={0.5}>
      {[0, 1, 2].map((i) => <path key={i} d={P(surface(-w / 2, w / 2, -i * 50, t * 1.4 + i * 2, 6, 30), false)} stroke={C.lemon} strokeWidth={3} fill="none" opacity={0.25} />)}
    </g>,
  );
});

// ------------------------------------------------------------------ balance
/** x012_balance: a beam scale. tilt -1..1 (keyframed), 0 = level. */
registerElement('x012_balance', (el, p, t, lt) => {
  const tilt = kf(el.tilt, p, 0);
  return S(
    <g>
      <path d="M-40,120 L40,120 L10,-60 L-10,-60Z" fill={C.paper} />
      <g transform={`translate(0,-60) rotate(${tilt * 14})`}>
        <rect x={-220} y={-8} width={440} height={16} rx={8} fill={C.paper} />
        {[-1, 1].map((d) => (
          <g key={d} transform={`translate(${d * 200},0) rotate(${-tilt * 14})`}>
            <line x1={0} y1={0} x2={0} y2={70} stroke={C.paper} strokeWidth={4} />
            <path d="M-70,70 L70,70 Q0,120 -70,70Z" fill={d < 0 ? C.cobalt : C.tangerine} />
          </g>
        ))}
      </g>
    </g>,
  );
});

// ------------------------------------------------------------------ payslip / bill / headline card
/** x012_card: a paper card with a title and a big value (value is a step-keyed string). s scale. color for the value. */
registerElement('x012_card', (el, p, t, lt) => {
  const s = kf(el.s, p, 1);
  const v = step<string>(el.v, p, '');
  // the value changes with a short roll (old value rises away, new one rises in) instead of a snap
  const keys: [number, string][] = Array.isArray(el.v) ? el.v : [];
  let prev = '', a = 1;
  for (let i = 1; i < keys.length; i++) {
    const k0 = keys[i][0];
    if (p >= k0 && p < k0 + 0.035) { prev = keys[i - 1][1]; a = Math.min(1, (p - k0) / 0.035); a = a * a * (3 - 2 * a); }
  }
  const w = (el.w ?? 380) * s, h = (el.h ?? 240) * s;
  return S(
    <g transform={`rotate(${el.tilt ?? -3})`}>
      <rect x={-w / 2 + 10} y={-h / 2 + 12} width={w} height={h} rx={16 * s} fill={C.deep} opacity={0.35} />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={16 * s} fill={C.paper} />
      <text x={0} y={-h / 2 + 52 * s} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={32 * s} fill={C.ink}>{el.title ?? ''}</text>
      {prev !== '' && a < 1 && <text x={0} y={h * 0.22 - 30 * s * a} opacity={1 - a} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={(el.size ?? 84) * s} fill={col(el.color ?? 'ink')}>{prev}</text>}
      <text x={0} y={h * 0.22 + (prev !== '' ? 30 * s * (1 - a) : 0)} opacity={prev !== '' ? a : 1} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={(el.size ?? 84) * s} fill={col(el.color ?? 'ink')}>{v}</text>
    </g>,
  );
});

// ------------------------------------------------------------------ small icons
/**
 * x012_ic: flat icons. k: fish plant crab house tap field sack factory cloud rain pebble pie crystal microbe tower pool umbrella
 * road panel drop room pitch rig dredger pump boat pier scale plant2 rent. s: size (100 = about 100 px). c: keyframed 0..1 extra (rain amount,
 * pie hollow, pier length, umbrella fold, road crack).
 */
registerElement('x012_ic', (el, p, t, lt) => {
  const s = kf(el.s, p, 100) / 100;
  const c = c01(kf(el.c, p, 0));
  const g = (ch: React.ReactNode) => S(<g transform={`scale(${s})`} >{ch}</g>);
  switch (el.k) {
    case 'fish': return g(<><path d="M-40,0 C-20,-28 20,-28 34,0 C20,28 -20,28 -40,0Z" fill={C.tangerine} /><path d="M30,0 L58,-22 L58,22Z" fill={C.tangerine} /><circle cx={-20} cy={-6} r={5} fill={C.ink} /></>);
    case 'plant': return g(<><path d="M0,40 L0,-10" stroke={GREEN} strokeWidth={8} strokeLinecap="round" /><path d="M0,0 C-30,-6 -40,-36 -36,-44 C-14,-40 0,-24 0,0Z" fill={GREEN} /><path d="M0,-10 C28,-18 38,-46 34,-52 C12,-48 0,-34 0,-10Z" fill={GREEN} /></>);
    case 'crab': return g(<><ellipse rx={36} ry={22} fill={C.red} />{[-1, 1].map((d) => <g key={d}><circle cx={d * 46} cy={-24} r={12} fill={C.red} /><path d={`M${d * 28},-10 L${d * 44},-20`} stroke={C.red} strokeWidth={8} /><path d={`M${d * 20},14 L${d * 44},30 M${d * 12},18 L${d * 30},38`} stroke={C.red} strokeWidth={6} strokeLinecap="round" /></g>)}</>);
    case 'house': return g(<><path d="M-50,0 L0,-44 L50,0Z" fill={C.flamingo} /><rect x={-40} y={0} width={80} height={56} fill={C.paper} /><rect x={-12} y={20} width={24} height={36} fill={C.grape} /></>);
    case 'tap': return g(<><rect x={-50} y={-40} width={70} height={22} rx={10} fill={C.paper} /><rect x={6} y={-40} width={22} height={50} rx={8} fill={C.paper} /><rect x={-30} y={-58} width={30} height={12} rx={6} fill={C.paper} /><path d={`M17,14 q6,${10 + 4 * Math.sin(t * 6)} 0,18 q-6,-8 0,-18Z`} fill={WATER_L} /></>);
    case 'field': return g(<>{[0, 1, 2, 3].map((i) => <path key={i} d={`M${-70 + i * 46},40 L${-50 + i * 46},-30`} stroke={GREEN} strokeWidth={14} strokeLinecap="round" />)}<rect x={-80} y={36} width={170} height={16} rx={6} fill={SAND} /></>);
    case 'sack': return g(<><path d="M-40,-30 C-50,10 -48,50 -30,56 L30,56 C48,50 50,10 40,-30 C20,-40 -20,-40 -40,-30Z" fill={SAND_L} /><path d="M-24,-36 L24,-36 L16,-52 L-16,-52Z" fill={SAND_L} /><text x={0} y={22} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={26} fill={C.ink}>K</text></>);
    case 'factory': return g(<><rect x={-70} y={-20} width={140} height={70} fill={mix(C.paper, C.navy, 0.35)} /><path d="M-70,-20 L-40,-46 L-40,-20 L-10,-46 L-10,-20 L20,-46 L20,-20Z" fill={mix(C.paper, C.navy, 0.35)} /><rect x={40} y={-80} width={18} height={60} fill={mix(C.paper, C.navy, 0.45)} />{[0, 1, 2].map((i) => <rect key={i} x={-56 + i * 40} y={6} width={22} height={22} rx={3} fill={C.lemon} opacity={0.8} />)}</>);
    case 'cloud': return g(<><circle cx={-30} cy={0} r={30} fill={C.paper} /><circle cx={6} cy={-14} r={38} fill={C.paper} /><circle cx={40} cy={4} r={26} fill={C.paper} /><rect x={-60} y={0} width={124} height={30} rx={15} fill={C.paper} />
      {c > 0 && Array.from({ length: Math.round(8 * c) }, (_, i) => <line key={i} x1={-48 + i * 14} y1={44 + ((t * 120 + i * 17) % 40)} x2={-52 + i * 14} y2={58 + ((t * 120 + i * 17) % 40)} stroke={WATER_L} strokeWidth={5} strokeLinecap="round" />)}</>);
    case 'pebble': return g(<><ellipse rx={36} ry={26} fill={mix(C.paper, C.tangerine, 0.3)} /><ellipse cx={8} cy={-8} rx={14} ry={8} fill={C.paper} opacity={0.6} /></>);
    case 'pie': return g(<><path d="M-80,10 Q0,-60 80,10Z" fill={SAND_L} /><rect x={-80} y={10} width={160} height={36} rx={10} fill={SAND} /><ellipse cx={0} cy={24} rx={50 * c} ry={10 * c} fill={C.deep} /></>);
    case 'crystal': return g(<path d="M0,-40 L28,-10 L18,36 L-18,36 L-28,-10Z" fill={SALT} stroke={SALT_EDGE} strokeWidth={4} />);
    case 'microbe': return g(<>{Array.from({ length: 30 }, (_, i) => <circle key={i} cx={-80 + rnd(i, 1) * 160} cy={-14 + rnd(i, 2) * 28 + Math.sin(t * 2 + i) * 2} r={5 + 5 * rnd(i, 3)} fill={i % 3 ? C.aqua : GREEN} opacity={0.85} />)}</>);
    case 'tower': return g(<><rect x={-30} y={-180} width={60} height={180} fill={C.paper} opacity={0.85} /><rect x={-20} y={-240} width={40} height={60} fill={C.paper} opacity={0.85} /><rect x={-10} y={-300} width={20} height={60} fill={C.paper} opacity={0.85} /><rect x={-3} y={-370} width={6} height={70} fill={C.paper} opacity={0.85} /><rect x={-50} y={-60} width={100} height={60} fill={C.paper} opacity={0.85} /></>);
    case 'umbrella': return g(<><line x1={0} y1={-40} x2={0} y2={50} stroke={C.paper} strokeWidth={6} /><path d={`M${-60 * (1 - c * 0.85)},-30 Q0,${-80 + c * 30} ${60 * (1 - c * 0.85)},-30Z`} fill={C.flamingo} /></>);
    case 'road': return g(<><rect x={-120} y={-24} width={240} height={48} fill={mix(C.paper, C.navy, 0.6)} />{[0, 1, 2, 3].map((i) => <rect key={i} x={-100 + i * 60} y={-4} width={30} height={8} fill={C.lemon} />)}{c > 0 && <path d={`M-10,-24 l12,16 l-10,10 l14,22`} stroke={C.deep} strokeWidth={6 * c} fill="none" />}</>);
    case 'panel': return g(<><rect x={-60} y={-36} width={120} height={72} rx={6} fill={C.cobalt} transform="skewX(-12)" />{[0, 1, 2].map((i) => <line key={i} x1={-40 + i * 40} y1={-36} x2={-48 + i * 40} y2={36} stroke={C.paper} strokeWidth={3} opacity={0.5} />)}<rect x={-4} y={36} width={8} height={30} fill={C.paper} /></>);
    case 'drop': return g(<path d="M0,-44 C24,-10 30,14 0,36 C-30,14 -24,-10 0,-44Z" fill={WATER_L} />);
    case 'room': return g(<><rect x={-70} y={-50} width={140} height={100} fill="none" stroke={C.paper} strokeWidth={6} strokeDasharray="14 10" /><text x={0} y={12} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={24} fill={C.paper}>room</text></>);
    case 'pitch': return g(<><rect x={-120} y={-70} width={240} height={140} fill={GREEN} opacity={0.4} stroke={C.paper} strokeWidth={5} /><line x1={0} y1={-70} x2={0} y2={70} stroke={C.paper} strokeWidth={4} /><circle r={24} fill="none" stroke={C.paper} strokeWidth={4} /></>);
    case 'rig': return g(<><rect x={-130} y={10} width={260} height={30} rx={8} fill={mix(C.paper, C.navy, 0.4)} /><path d="M-30,10 L0,-140 L30,10" stroke={C.paper} strokeWidth={8} fill="none" /><line x1={-20} y1={-40} x2={20} y2={-40} stroke={C.paper} strokeWidth={6} /><line x1={0} y1={40} x2={0} y2={40 + 260 * c} stroke={C.paper} strokeWidth={6} strokeDasharray="10 8" /></>);
    case 'dredger': return g(<><path d="M-70,0 L70,0 L56,30 L-56,30Z" fill={C.tangerine} /><rect x={-30} y={-30} width={50} height={30} fill={C.paper} /><path d={`M30,-10 L${80 + 10 * Math.sin(t * 2)},${40 + 10 * Math.sin(t * 2)}`} stroke={C.paper} strokeWidth={8} strokeLinecap="round" /></>);
    case 'pump': return g(<><rect x={-50} y={-40} width={100} height={80} rx={10} fill={mix(C.paper, C.navy, 0.35)} /><rect x={50} y={-10} width={70} height={20} fill={C.paper} /><circle r={18} fill={C.lemon} transform={`rotate(${t * 90})`} /><rect x={-4} y={-18} width={8} height={36} fill={C.ink} transform={`rotate(${t * 90})`} /></>);
    case 'boat': return g(<><path d="M-90,0 L90,0 L66,40 L-66,40Z" fill={C.paper} /><rect x={-90} y={0} width={180} height={10} fill={C.tangerine} /><line x1={30} y1={0} x2={30} y2={-70} stroke={C.paper} strokeWidth={6} /></>);
    case 'pier': return g(<>{Array.from({ length: Math.max(1, Math.round(4 + 8 * c)) }, (_, i) => <rect key={i} x={i * 44} y={-10} width={40} height={20} fill={SAND_L} />)}</>);
    case 'scale': return g(<><rect x={-70} y={-10} width={140} height={60} rx={14} fill={C.paper} /><rect x={-80} y={-24} width={160} height={14} rx={7} fill={mix(C.paper, C.navy, 0.3)} /><rect x={-40} y={6} width={80} height={30} rx={6} fill={C.ink} /></>);
    case 'rent': return g(<><rect x={-60} y={-70} width={120} height={140} rx={10} fill={C.paper} /><text x={0} y={-20} textAnchor="middle" fontFamily="Inter" fontWeight={600} fontSize={30} fill={C.ink}>RENT</text><text x={0} y={36} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={40} fill={C.red}>900</text></>);
    default: return null;
  }
});

export const _unused = [React];
