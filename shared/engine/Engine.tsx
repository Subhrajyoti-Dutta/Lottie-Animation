// Rough-cut scene engine: turns a scene described as data into animation.
// Times inside a scene are fractions (0..1) of the scene's length, so a
// scene keeps working when the narration is re-recorded with another voice.
import React from 'react';
import { interpolate, spring, useCurrentFrame, useVideoConfig, Easing } from 'remotion';
import { C, col } from '../brand/palette';
import { Character } from '../characters/Character';
import { blendArms, blendExpr, blendMotion, blinkAt, ease as easeK, lookAround, motion as rigMotion } from '../motions/rig';
// @ts-ignore
import { EXPRESSIONS } from '../characters/character.mjs';
import { Background, BlackHole, Icon, W, H } from './primitives';

export type El = Record<string, any> & { t: string };
export type SceneData = {
  id: string;
  bg?: 'grid' | 'space';
  lens?: [number, number];
  lensAt?: [number, number];
  els: El[];
};

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const ease = Easing.inOut(Easing.cubic);

/** Value of a keyframed property: number, or list of [fraction, value]. */
const kf = (v: any, p: number, fallback = 0): number => {
  if (v === undefined) return fallback;
  if (typeof v === 'number') return v;
  const xs = v.map((k: number[]) => k[0]);
  const ys = v.map((k: number[]) => k[1]);
  if (xs.length === 1) return ys[0];
  return interpolate(p, xs, ys, { ...clamp, easing: ease });
};
/** Discrete keyframes: [[fraction, value], ...] -> value active at p. */
const step = <T,>(v: any, p: number, fallback: T): T => {
  if (v === undefined) return fallback;
  if (!Array.isArray(v)) return v;
  let cur = fallback;
  for (const [at, val] of v) if (p >= at) cur = val;
  return cur;
};

/** startAt: frames to wait (e.g. while a chapter card plays) before the scene's elements start. */
/** Identity of an element across scenes: the same thing in the same starting place. */
const sig = (el: El) => {
  const first = (v: any) => (Array.isArray(v) && Array.isArray(v[0]) ? v[0][1] : v);
  return [el.t, el.who ?? el.k ?? el.s ?? '', Math.round(first(el.x) ?? 0), Math.round(first(el.y) ?? 0)].join('|');
};
const lastSig = (el: El) => {
  const last = (v: any) => (Array.isArray(v) && Array.isArray(v[0]) ? v[v.length - 1][1] : v);
  return [el.t, el.who ?? el.k ?? el.s ?? '', Math.round(last(el.x) ?? 0), Math.round(last(el.y) ?? 0)].join('|');
};

/**
 * Smooth hand-over between scenes: elements that carry on into the next scene stay put
 * (no fade out, no fade in), everything else gently fades out at the end and rises in at the start.
 */
export const continuity = (prev: SceneData | undefined, cur: SceneData, next: SceneData | undefined) => {
  const before = new Set((prev?.els ?? []).filter((e) => (e.until ?? 1) >= 1).map(lastSig));
  const after = new Set((next?.els ?? []).filter((e) => (e.at ?? 0) <= 0.01).map(sig));
  return {
    carryIn: cur.els.map((e) => (e.at ?? 0) <= 0.01 && before.has(sig(e))),
    carryOut: cur.els.map((e) => (e.until ?? 1) >= 1 && after.has(lastSig(e))),
  };
};

/** Slow camera move per scene: gentle push-in plus a small drift, direction alternating by scene. */
const camera = (id: string, p: number) => {
  const h = [...id].reduce((a, c) => a + c.charCodeAt(0), 0);
  const e = p * p * (3 - 2 * p);
  const dir = h % 2 ? 1 : -1;
  const z = 1 + 0.06 * e;
  return `scale(${z}) translate(${dir * 22 * e}px, ${(h % 3 - 1) * 10 * e}px)`;
};

/** Frames for entrances and scene-end fades (slow and calm on purpose). */
export const ENTER_FRAMES = 24;
export const EXIT_FRAMES = 18;

export const Scene: React.FC<{ data: SceneData; durationInFrames: number; startAt?: number; carryIn?: boolean[]; carryOut?: boolean[] }> = ({ data, durationInFrames: total, startAt = 0, carryIn, carryOut }) => {
  const frame = useCurrentFrame() - startAt;
  const durationInFrames = Math.max(1, total - startAt);
  const { fps } = useVideoConfig();
  const p = Math.max(0, Math.min(1, frame / Math.max(1, durationInFrames - 1)));
  const t = (frame + startAt) / fps;
  const lens = data.lens ? kf(data.lens.map((v, i) => [i === 0 ? 0 : 1, v]), p) : 0;
  return (
    <div style={{ position: 'absolute', width: W, height: H, overflow: 'hidden' }}>
     <div style={{ position: 'absolute', width: W, height: H, transform: camera(data.id, p), transformOrigin: '50% 45%' }}>
      <Background t={t} stars={data.bg === 'space'} lens={lens} lensX={data.lensAt?.[0]} lensY={data.lensAt?.[1]} />
      {frame >= 0 && data.els.map((el, i) => (
        <Element key={i} el={el} p={p} t={t} frame={frame} fps={fps} dur={durationInFrames} idx={i} carryIn={!!carryIn?.[i]} carryOut={!!carryOut?.[i]} />
      ))}
     </div>
    </div>
  );
};

const Element: React.FC<{ el: El; p: number; t: number; frame: number; fps: number; dur: number; idx: number; carryIn?: boolean; carryOut?: boolean }> = ({ el, p, t, frame, fps, dur, idx, carryIn, carryOut }) => {
  const at = el.at ?? 0;
  const until = el.until ?? 1.01;
  if (p < at || p > until) return null;
  const localFrame = frame - Math.round(at * dur);
  const lt = localFrame / fps; // seconds since this element appeared
  // entrance
  const enter = el.enter ?? 'rise';
  let sc = 1;
  let op = 1;
  let dy = 0;
  // Smooth entrances only (no overshoot "pops"): rise-and-fade, fade, or a soft settle for stamps.
  const k = carryIn ? 1 : interpolate(localFrame, [0, ENTER_FRAMES], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const wordByWord = el.t === 'text' && !el.bg && enter !== 'stamp' && !carryIn;
  if (wordByWord) { /* each word rises on its own (see words()) */ }
  else if (enter === 'rise' || enter === 'pop') { op = k; dy = (1 - k) * 22; }
  if (enter === 'fade') op = k;
  if (enter === 'stamp') { op = k; sc = 1.25 - 0.25 * k; }
  // exit fade in the last 8 frames before `until`
  if (el.until !== undefined) {
    const endF = Math.round(until * dur);
    op *= interpolate(frame, [endF - 16, endF], [1, 0], clamp);
  }
  // calm hand-over to the next scene
  if (!carryOut) op *= interpolate(frame, [dur - EXIT_FRAMES, dur - 1], [1, 0], clamp);
  op *= kf(el.opacity, p, 1);
  // position, with optional keyframes
  let x = kf(el.x, p, W / 2);
  let y = kf(el.y, p, H / 2) + dy;
  let rot = kf(el.rot, p, 0);
  let sx = kf(el.scale, p, 1);
  let sy = sx;
  let filter = '';
  const defMotion = el.t === 'icon' || el.t === 'badge' ? 'drift' : el.t === 'ship' ? 'float' : 'none';
  const motion = el.t === 'char' ? 'none' : step<string>(el.motion, p, defMotion);
  const seed = idx * 1.7;
  switch (motion) {
    case 'idle': y += Math.sin(t * 2 + seed) * 4; break;
    case 'float': y += Math.sin(t * 1.3 + seed) * 14; rot += Math.sin(t * 0.9 + seed) * 4; break;
    case 'bounce': y -= Math.abs(Math.sin(t * 4 + seed)) * 26; sy *= 1 + Math.sin(t * 8 + seed) * 0.03; break;
    case 'shake': x += Math.sin(t * 60) * 5; break;
    case 'rock': rot += Math.sin(t * 5 + seed) * 6; break;
    case 'jump': y -= Math.abs(Math.sin(t * 5)) * 60; break;
    case 'slow': {
      // movement that slows to a stop (time dilation as seen from outside)
      const tt = 3 * Math.log(1 + lt);
      rot += Math.sin(tt * 3) * 8;
      break;
    }
    case 'spin': rot += t * 40; break;
    case 'drift': y += Math.sin(t * 1.6 + seed) * 7; rot += Math.sin(t * 1.1 + seed) * 3.5; sx *= 1 + Math.sin(t * 2.2 + seed) * 0.015; sy = sx; break;
  }
  // headings breathe and float a little once they are on screen
  if (el.t === 'text' && !el.bg && el.enter !== 'stamp') { y += Math.sin(t * 1.2 + seed) * 4; }
  // shape distortions
  const stretch = kf(el.stretch, p, 0); // 0..1
  if (stretch) { sy *= 1 + stretch * 1.8; sx *= 1 - stretch * 0.5; }
  const squash = kf(el.squash, p, 0);
  if (squash) { sy *= 1 - squash * 0.7; sx *= 1 + squash * 1.0; }
  const red = kf(el.redshift, p, 0); // 0..1
  if (red) {
    filter = `sepia(${red}) saturate(${1 + red * 3}) hue-rotate(${-red * 40}deg) brightness(${1 - red * 0.55})`;
  }
  const style: React.CSSProperties = {
    position: 'absolute', left: x, top: y, width: 0, height: 0, opacity: op,
    transform: `rotate(${rot}deg) scale(${sx * sc}, ${sy * sc})`, transformOrigin: '0 0', filter: filter || undefined,
  };
  return <div style={style}>{el.t === 'char' ? drawChar(el, p, t, dur / fps, idx) : draw(el, p, t, lt, dur / fps)}</div>;
};

/** Keyframed value with the previous value and the seconds since it changed (for smooth blends). */
const stepWithPrev = (v: any, p: number, sceneSec: number, fallback: string) => {
  if (v === undefined || v === null) return { cur: fallback, prev: fallback, since: 99, start: 0, prevStart: 0 };
  if (!Array.isArray(v)) return { cur: v ?? fallback, prev: v ?? fallback, since: 99, start: 0, prevStart: 0 };
  let cur = fallback;
  let prev = fallback;
  let at = -1;
  let prevAt = 0;
  for (const [a, val] of v) if (p >= a) { prev = cur; prevAt = Math.max(0, at); cur = val ?? fallback; at = a; }
  return { cur, prev, since: at < 0 ? 99 : (p - at) * sceneSec, start: Math.max(0, at) * sceneSec, prevStart: prevAt * sceneSec };
};

/** A cast member driven by the rig: pose and expression blends, motion, blink, gaze. */
function drawChar(el: El, p: number, t: number, sceneSec: number, idx: number) {
  const seed = idx * 7 + el.who.length;
  const ex = stepWithPrev(el.expr, p, sceneSec, 'neutral');
  const kE = easeK(ex.since / 0.3);
  const E = blendExpr(ex.prev, ex.cur, kE);
  const defPose = (e: string) => (EXPRESSIONS as any)[e]?.pose ?? 'relaxed';
  const po = stepWithPrev(el.pose, p, sceneSec, '');
  const poseCur = po.cur || defPose(ex.cur);
  const posePrev = po.since === 99 ? poseCur : po.prev || defPose(ex.prev);
  const base = blendArms(posePrev, poseCur, easeK(po.since / 0.4));
  const mo = stepWithPrev(el.motion, p, sceneSec, 'idle');
  const tm = p * sceneSec - mo.start;
  // blend out of the previous motion over 0.35 s (no pops between gestures)
  const rCur = rigMotion(mo.cur, tm, t, seed, base);
  const r = mo.since < 0.35 && mo.prev !== mo.cur
    ? blendMotion(rigMotion(mo.prev, p * sceneSec - mo.prevStart, t, seed, base), rCur, easeK(mo.since / 0.35))
    : rCur;
  const gaze: [number, number] = el.look ? el.look : [E.gaze[0] + lookAround(t, seed)[0], 0];
  const hh = kf(el.h, p, 300);
  return (
    <>
      <Character who={el.who} height={hh} hat={el.hat ?? true} E={E} arms={r.arms} feet={r.feet ?? [[0, 0], [0, 0]]}
        gaze={gaze} blink={el.blink === false ? 0 : blinkAt(t, seed)} mouth={r.mouth}
        dx={r.dx} dy={r.dy} rot={r.rot} sx={r.sx} sy={r.sy} />
      {el.helmet && svgLayer(
        <circle cx={0} cy={-hh * 0.6 + (r.dy ?? 0) * (hh / 338)} r={hh * 0.5} fill={C.paper} fillOpacity={0.12} stroke={C.paper} strokeWidth={4} strokeOpacity={0.8} />,
      )}
    </>
  );
}

const text = (s: string, o: { size?: number; color?: string; font?: 'head' | 'body'; align?: string; w?: number; bg?: string; weight?: number }) => {
  const w = o.w ?? 1600;
  return (
    <div style={{
      position: 'absolute', left: o.align === 'left' ? 0 : -w / 2, top: 0, width: w, transform: 'translateY(-50%)',
      textAlign: (o.align as any) ?? 'center', fontFamily: o.font === 'body' ? 'Inter' : 'Fredoka',
      fontWeight: o.weight ?? (o.font === 'body' ? 600 : 600), fontSize: o.size ?? 64, color: col(o.color), lineHeight: 1.1,
      whiteSpace: 'pre-line',
    }}>
      {o.bg ? <span style={{ background: col(o.bg), padding: '6px 18px', borderRadius: 14 }}>{s}</span> : s}
    </div>
  );
};

/** Text that arrives word by word (each word rises and fades in, 0.13 s apart). */
const words = (s: string, o: { size?: number; color?: string; font?: 'head' | 'body'; align?: string; w?: number; weight?: number }, lt: number) => {
  const w = o.w ?? 1600;
  let n = 0;
  return (
    <div style={{
      position: 'absolute', left: o.align === 'left' ? 0 : -w / 2, top: 0, width: w, transform: 'translateY(-50%)',
      textAlign: (o.align as any) ?? 'center', fontFamily: o.font === 'body' ? 'Inter' : 'Fredoka',
      fontWeight: o.weight ?? 600, fontSize: o.size ?? 64, color: col(o.color), lineHeight: 1.1,
    }}>
      {s.split('\n').map((line, li) => (
        <div key={li}>
          {line.split(' ').map((wd, wi) => {
            const k = Math.max(0, Math.min(1, (lt - n++ * 0.13) / 0.6));
            const e = 1 - Math.pow(1 - k, 3);
            return (
              <span key={wi} style={{ display: 'inline-block', opacity: e, transform: `translateY(${(1 - e) * 26}px) rotate(${(1 - e) * -6}deg)`, whiteSpace: 'pre' }}>
                {wd + (wi < line.split(' ').length - 1 ? ' ' : '')}
              </span>
            );
          })}
        </div>
      ))}
    </div>
  );
};

const svgLayer = (children: React.ReactNode) => (
  <svg style={{ position: 'absolute', overflow: 'visible', left: 0, top: 0 }} width={1} height={1}>{children}</svg>
);

function draw(el: El, p: number, t: number, lt: number, sceneSec = 10): React.ReactNode {
  switch (el.t) {
    case 'bh':
      return <BlackHole r={kf(el.r, p, 100)} t={t} lens={el.lens ?? true} spin={el.spin ?? 1} />;
    case 'ship': {
      const s = el.s ?? 1;
      return (
        <>
          {svgLayer(
            <g transform={`scale(${s})`}>
              <rect x={-170} y={-90} width={340} height={180} rx={90} fill={C.grape} />
              <rect x={-170} y={-90} width={340} height={180} rx={90} fill={C.deep} opacity={0.25} transform="translate(-10,8)" />
              <path d="M-170,0 L-230,-50 L-230,50Z" fill={C.flamingo} />
              <circle cx={40} cy={0} r={72} fill={C.navy} stroke={C.paper} strokeWidth={8} />
            </g>,
          )}
          {el.who && (
            <div style={{ position: 'absolute', left: 40 * s - 66 * s, top: -66 * s, width: 132 * s, height: 132 * s, borderRadius: '50%', overflow: 'hidden' }}>
              <div style={{ position: 'absolute', left: 66 * s, top: 190 * s }}>
                {drawChar({ t: 'char', who: el.who, expr: el.expr, pose: el.pose, motion: el.motion ?? 'idle', h: 240 * s }, p, t, sceneSec, 99)}
              </div>
            </div>
          )}
        </>
      );
    }
    case 'text':
      return el.bg || el.enter === 'stamp' ? text(el.s, el as any) : words(el.s, el as any, lt);
    case 'cap':
      return text(el.s, { size: 26, font: 'body', color: 'paper', align: 'left', w: 900, weight: 500 });
    case 'badge':
      return text(el.s ?? 'estimate', { size: 28, font: 'body', color: 'ink', bg: 'lemon', weight: 600, w: 400 });
    case 'counter': {
      const v = kf([[0, el.from], [1, el.to]], Math.min(1, lt / (el.secs ?? 2)));
      const n = v.toLocaleString('en-GB', { minimumFractionDigits: el.dec ?? 0, maximumFractionDigits: el.dec ?? 0 });
      return text(`${el.prefix ?? ''}${n}${el.suffix ?? ''}`, { size: el.size ?? 110, color: el.color ?? 'lemon' });
    }
    case 'icon':
      return <Icon k={el.k} s={kf(el.s, p, 120)} t={t} color={el.color} />;
    case 'circle':
      return svgLayer(<circle r={kf(el.r, p, 50)} fill={el.fill ? col(el.fill) : 'none'} stroke={el.stroke ? col(el.stroke) : 'none'}
        strokeWidth={el.w ?? 4} strokeDasharray={el.dashed ? '18 14' : undefined} opacity={el.o ?? 1} />);
    case 'rect':
      return svgLayer(<rect x={-(el.w ?? 100) / 2} y={-(el.h ?? 100) / 2} width={el.w ?? 100} height={el.h ?? 100} rx={el.rx ?? 12}
        fill={col(el.fill ?? 'grid')} stroke={el.stroke ? col(el.stroke) : 'none'} strokeWidth={el.sw ?? 4} opacity={el.o ?? 1} />);
    case 'line':
      return svgLayer(<line x1={0} y1={0} x2={(el.dx ?? 0) * Math.min(1, lt / 0.6)} y2={(el.dy ?? 0) * Math.min(1, lt / 0.6)} stroke={col(el.color ?? 'paper')}
        strokeWidth={el.w ?? 4} strokeDasharray={el.dashed ? '16 12' : undefined} strokeLinecap="round" />);
    case 'arrow': {
      const dx = el.dx ?? 100;
      const dy = el.dy ?? 0;
      const len = Math.hypot(dx, dy);
      const a = (Math.atan2(dy, dx) * 180) / Math.PI;
      const g = Math.min(1, lt / 0.5);
      return svgLayer(
        <g transform={`rotate(${a})`} stroke={col(el.color ?? 'paper')} fill={col(el.color ?? 'paper')}>
          <line x1={0} y1={0} x2={len * g - 18} y2={0} strokeWidth={el.w ?? 10} strokeLinecap="round" />
          <path d={`M${len * g},0 L${len * g - 30},-18 L${len * g - 30},18Z`} stroke="none" />
        </g>,
      );
    }
    case 'row': {
      const n = el.n ?? 5;
      const r = el.r ?? 30;
      const gap = el.gap ?? r * 2;
      const shown = Math.min(n, Math.floor(lt * (el.rate ?? 12)) + 1);
      return svgLayer(<>{Array.from({ length: shown }, (_, i) => (
        <circle key={i} cx={(i - (n - 1) / 2) * gap} cy={0} r={r} fill={col(el.color ?? 'lemon')} />
      ))}</>);
    }
    case 'orbits':
      return svgLayer(<>{[0.39, 0.72, 1, 1.52, 5.2, 9.5, 19.2, 30].map((au, i) => (
        <circle key={i} r={Math.sqrt(au) * (el.k ?? 30)} fill="none" stroke={C.paper} strokeWidth={2} opacity={0.6} />
      ))}<circle r={6} fill={C.lemon} /></>);
    case 'spiral': {
      const turns = el.turns ?? 2;
      const R = el.r ?? 300;
      const pts: string[] = [];
      for (let i = 0; i <= 200; i++) {
        const f = i / 200;
        const a = f * turns * Math.PI * 2;
        const rr = R * (1 - f * 0.8);
        pts.push(`${(Math.cos(a) * rr).toFixed(1)},${(Math.sin(a) * rr * 0.6).toFixed(1)}`);
      }
      const f = Math.min(1, p);
      const a = f * turns * Math.PI * 2;
      const rr = R * (1 - f * 0.8);
      return svgLayer(<>
        <polyline points={pts.join(' ')} fill="none" stroke={C.paper} strokeWidth={3} strokeDasharray="10 10" opacity={0.6} />
        <circle cx={Math.cos(a) * rr} cy={Math.sin(a) * rr * 0.6} r={14} fill={C.flamingo} />
      </>);
    }
    case 'city':
      return svgLayer(<>{Array.from({ length: 14 }, (_, i) => {
        const w = (el.w ?? 500) / 14;
        const h = 40 + Math.abs(Math.sin(i * 2.3)) * 110;
        return <rect key={i} x={-(el.w ?? 500) / 2 + i * w} y={-h} width={w - 4} height={h} fill={C.grid} />;
      })}</>);
    case 'clock': {
      const r = el.r ?? 110;
      const a = t * 360 * (el.speed ?? 1) * 0.25;
      return <>
        {svgLayer(<>
          <circle r={r} fill={C.paper} stroke={col(el.color ?? 'grape')} strokeWidth={14} />
          {Array.from({ length: 12 }, (_, i) => <line key={i} x1={0} y1={-r * 0.8} x2={0} y2={-r * 0.9} stroke={C.ink} strokeWidth={4} transform={`rotate(${i * 30})`} />)}
          <line x1={0} y1={0} x2={0} y2={-r * 0.75} stroke={C.ink} strokeWidth={6} strokeLinecap="round" transform={`rotate(${a})`} />
          <circle r={8} fill={C.ink} />
        </>)}
        {el.label && <div style={{ position: 'absolute', top: r + 50 }}>{text(el.label, { size: 40, color: el.color ?? 'grape', w: 500 })}</div>}
      </>;
    }
    case 'timeline': {
      const x0 = -760;
      const x1 = 760;
      const yr = (y: number) => x0 + ((y - 1900) / (2030 - 1900)) * (x1 - x0);
      return <>
        {svgLayer(<>
          <line x1={x0} y1={0} x2={x1} y2={0} stroke={C.paper} strokeWidth={6} strokeLinecap="round" />
          {(el.marks ?? []).map((m: any, i: number) => (
            <g key={i} opacity={p >= (m.at ?? 0) ? 1 : 0.0}>
              <circle cx={yr(m.year)} cy={0} r={m.year === el.hi ? 18 : 12} fill={m.year === el.hi ? C.lemon : C.aqua} />
            </g>
          ))}
        </>)}
        {(el.marks ?? []).map((m: any, i: number) => p >= (m.at ?? 0) && (
          <div key={i} style={{ position: 'absolute', left: yr(m.year), top: i % 2 ? 60 : -60 }}>
            {text(`${m.year}${m.label ? '\n' + m.label : ''}`, { size: 34, color: m.year === el.hi ? 'lemon' : 'paper', w: 360 })}
          </div>
        ))}
      </>;
    }
    case 'ripple':
      return svgLayer(<>{[0, 1, 2, 3].map((i) => {
        const r = ((lt * 220 + i * 120) % 600);
        return <circle key={i} r={r} fill="none" stroke={C.aqua} strokeWidth={4} opacity={1 - r / 600} />;
      })}</>);
    case 'merge': {
      const f = Math.min(1, lt / (el.secs ?? 4));
      const d = 160 * (1 - f);
      const a = lt * (3 + f * 10);
      return svgLayer(f < 1 ? <>
        <circle cx={Math.cos(a) * d} cy={Math.sin(a) * d * 0.6} r={40} fill={C.deep} stroke={C.lemon} strokeWidth={5} />
        <circle cx={-Math.cos(a) * d} cy={-Math.sin(a) * d * 0.6} r={46} fill={C.deep} stroke={C.lemon} strokeWidth={5} />
      </> : <circle r={66} fill={C.deep} stroke={C.lemon} strokeWidth={6} />);
    }
    case 'hawking':
      return svgLayer(<>{Array.from({ length: 18 }, (_, i) => {
        const a = i * 2.1;
        const d = (el.r ?? 150) + ((lt * 40 + i * 37) % 260);
        return <circle key={i} cx={Math.cos(a) * d} cy={Math.sin(a) * d} r={5} fill={C.paper} opacity={1 - ((lt * 40 + i * 37) % 260) / 260} />;
      })}</>);
    case 'firewall': {
      const R = el.r ?? 200;
      return svgLayer(<>{Array.from({ length: 28 }, (_, i) => {
        const a = (i / 28) * Math.PI * 2;
        const h = 40 + Math.abs(Math.sin(t * 8 + i)) * 40;
        return <path key={i} d={`M-14,0 L0,${-h} L14,0Z`} fill={i % 2 ? C.tangerine : C.lemon}
          transform={`translate(${Math.cos(a) * R},${Math.sin(a) * R}) rotate(${(a * 180) / Math.PI + 90})`} />;
      })}</>);
    }
    case 'scope':
      // telescope view: everything outside a circle is darkened
      return svgLayer(<path d={`M${-W * 2},${-H * 2} H${W * 2} V${H * 2} H${-W * 2}Z M${el.r ?? 380},0 A${el.r ?? 380},${el.r ?? 380} 0 1 0 ${-(el.r ?? 380)},0 A${el.r ?? 380},${el.r ?? 380} 0 1 0 ${el.r ?? 380},0Z`}
        fill={C.deep} fillRule="evenodd" opacity={0.92} />);
    case 'smoke':
      return svgLayer(<>{Array.from({ length: 10 }, (_, i) => {
        const yy = -((lt * 60 + i * 40) % 300);
        return <circle key={i} cx={Math.sin(i * 1.7 + lt) * 40} cy={yy} r={26 + i * 2} fill="#8A8FA8" opacity={0.5 * (1 + yy / 300)} />;
      })}</>);
    default:
      return null;
  }
}
