// Rough-cut scene engine: turns a scene described as data into animation.
// Times inside a scene are fractions (0..1) of the scene's length, so a
// scene keeps working when the narration is re-recorded with another voice.
import React from 'react';
import { interpolate, spring, Easing } from 'remotion';
import { BASE_FPS, useBaseFrame } from './time';
import { C, col } from '../brand/palette';
import { Character } from '../characters/Character';
import { blendArms, blendExpr, blendExprState, blendMotion, blinkAt, ease as easeK, lookAround, mixArms, motion as rigMotion } from '../motions/rig';
// @ts-ignore
import { EXPRESSIONS } from '../characters/character.mjs';
import { Background, BlackHole, Icon, W, H } from './primitives';
import { clamp, ease, kf, step } from './kf';
import { drawProp } from './props';
import { drawProp2, lin } from './props2';
import { drawRegistered } from './registry';
import { GroundContext, onRound } from './ground';
import { EXIT_FRAMES_EACH, T_ANCHOR_IN, T_ANCHOR_OUT } from './transitions';

export type El = Record<string, any> & { t: string };
export type SceneData = {
  id: string;
  bg?: 'grid' | 'space';
  lens?: [number, number];
  lensAt?: [number, number];
  /** ask for a shape morph between non-carried pieces even when something carries over */
  morph?: boolean;
  /** false: no ground in this scene (it floats in space or brings its own, like a giant Earth); see ground.tsx */
  floor?: boolean;
  els: El[];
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

/** What an element is, regardless of where it stands: the same cast member, black hole, ship or icon. */
const ident = (el: El): string =>
  el.ident ? String(el.ident) : el.t === 'char' ? 'char|' + el.who : el.t === 'bh' ? 'bh' : el.t === 'ship' ? 'ship|' + (el.who ?? '') : el.t === 'icon' ? 'icon|' + el.k
    : el.t === 'sun' || el.t === 'globe' ? el.t : el.t === 'photo' ? 'photo|' + (el.kind ?? '') : el.t === 'paper' ? 'paper|' + (el.title ?? '') : '';
/** The property that sets an element's size, so it can grow or shrink while it moves. */
const SIZE_KEY: Record<string, string> = { char: 'h', bh: 'r', ship: 's', icon: 's', sun: 'r', globe: 'r', photo: 's' };
/** How an element looked at the end of the previous scene, so the next scene can carry on from it. */
export type Morph = { x: number; y: number; size?: number; o: number; src?: El; srcSec?: number; lens?: number };
export type SceneTiming = { t0: number; sec: number };
const endState = (e: El, tm?: SceneTiming): Morph => {
  const k = SIZE_KEY[e.t];
  const m: Morph = { x: kf(e.x, 1, W / 2), y: e.on ? onRound(kf(e.x, 1, W / 2), e.on).y : kf(e.y, 1, H / 2), size: k && e[k] !== undefined ? kf(e[k], 1, 0) : undefined, o: kf(e.opacity, 1, 1) };
  if (e.t === 'char') { m.src = e; m.srcSec = tm?.sec ?? 10; }
  if (e.t === 'bh') m.lens = e.lens === false ? 0 : 1;
  return m;
};
const startXY = (e: El) => [kf(e.x, 0, W / 2), kf(e.y, 0, H / 2)];

/**
 * Smooth hand-over between scenes. The same thing in the same place stays put. The same
 * cast member, black hole, ship or icon somewhere else glides (and resizes) from its old place
 * to its new one instead of cutting. Everything else crossfades.
 */
export const continuity = (prev: SceneData | undefined, cur: SceneData, next: SceneData | undefined, prevTiming?: SceneTiming) => {
  const pair = (a: El[], b: El[]) => {
    // a: elements still on screen at the end of the earlier scene; b: elements there at the start of the later one
    const used = new Set<number>();
    return b.map((eb) => {
      let best = -1;
      let bestD = Infinity;
      a.forEach((ea, i) => {
        if (used.has(i)) return;
        const same = lastSig(ea) === sig(eb);
        const id = ident(eb);
        if (!same && (!id || ident(ea) !== id)) return;
        // a shared ident pairs only things of the same type (a snow field must not swap into a cross-section
        // in one frame); set swapType: true on the later element to allow it on purpose
        if (!same && ea.t !== eb.t && !eb.swapType) return;
        const e = endState(ea);
        const [x, y] = startXY(eb);
        const d = same ? -1 : Math.hypot(e.x - x, e.y - y);
        if (d < bestD) { bestD = d; best = i; }
      });
      if (best >= 0) used.add(best);
      return best;
    });
  };
  const live = (els: El[]) => els.map((e, i) => [e, i] as const).filter(([e]) => (e.until ?? 1) >= 1);
  const born = (els: El[]) => els.map((e, i) => [e, i] as const).filter(([e]) => (e.at ?? 0) <= 0.01);
  const carryIn: boolean[] = cur.els.map(() => false);
  const morph: (Morph | undefined)[] = cur.els.map(() => undefined);
  if (prev) {
    const A = live(prev.els);
    const B = born(cur.els);
    pair(A.map(([e]) => e), B.map(([e]) => e)).forEach((ai, bi) => {
      if (ai < 0) return;
      const [eb, i] = B[bi];
      carryIn[i] = true;
      if (lastSig(A[ai][0]) !== sig(eb) || SIZE_KEY[eb.t]) morph[i] = endState(A[ai][0], prevTiming);
    });
  }
  const carryOut: boolean[] = cur.els.map(() => false);
  if (next) {
    const A = live(cur.els);
    pair(A.map(([e]) => e), born(next.els).map(([e]) => e)).forEach((ai) => { if (ai >= 0) carryOut[A[ai][1]] = true; });
  }
  return { carryIn, carryOut, morph };
};

/**
 * Slow camera that never stops and never jumps: it depends only on the video's clock,
 * so it flows straight through scene changes. Small enough that edge captions stay on screen.
 */
export const camera = (t: number) => {
  const z = 1.025 + 0.02 * Math.sin(t * 0.11);
  return `scale(${z}) translate(${12 * Math.sin(t * 0.07)}px, ${7 * Math.sin(t * 0.09 + 1)}px)`;
};
/** Frames a moving cast member takes to glide to its place in the next scene. */
export const MORPH_FRAMES = 36;
/** Frames two scenes overlap while one fades out and the next fades in. */
export const OVERLAP_FRAMES = 24;

/** Frames for entrances and scene-end fades (slow and calm on purpose). */
export const ENTER_FRAMES = 24;
export const EXIT_FRAMES = 18;

/** A scene's lens strength at fraction p (for the background). */
export const sceneLens = (data: SceneData, p: number) => (data.lens ? kf(data.lens.map((v, i) => [i === 0 ? 0 : 1, v]), p) : 0);

/**
 * len: the scene's own length; the Sequence may run OVERLAP_FRAMES longer so this scene
 * fades out while the next one fades in (a crossfade, never a hard cut).
 * t0: the video clock (seconds) at the Sequence start, so motion and stars never jump.
 * ownBg / ownCamera: false when the video draws one continuous background and camera itself.
 */
export const Scene: React.FC<{ data: SceneData; durationInFrames: number; len?: number; t0?: number; startAt?: number; carryIn?: boolean[]; carryOut?: boolean[]; morph?: (Morph | undefined)[]; ownBg?: boolean; ownCamera?: boolean; enterDelay?: number[]; exitDelay?: number[]; anchorIn?: number; anchorOut?: number; layer?: 'above' | 'below' | 'back' }> = ({ data, durationInFrames: total, len, t0 = 0, startAt = 0, carryIn, carryOut, morph, ownBg = true, ownCamera = true, enterDelay, exitDelay, anchorIn = -1, anchorOut = -1, layer }) => {
  // all frame numbers here are base (30 fps) frames, see time.ts
  const frame = useBaseFrame() - startAt;
  const durationInFrames = Math.max(1, (len ?? total) - startAt);
  const overlap = (len ?? total) < total;
  const fps = BASE_FPS;
  const p = Math.max(0, Math.min(1, frame / Math.max(1, durationInFrames - 1)));
  const t = t0 + (frame + startAt) / fps;
  const lens = sceneLens(data, p);
  // While the next scene starts (the tail), leaving pieces keep their depth against whatever carries over:
  // pieces that sat mostly under carried pieces draw in the 'below' copy (under the next scene),
  // the rest in the 'above' copy (over it). Without a layer everything draws here (001, single renders).
  const tail = overlap && frame >= durationInFrames;
  // a leaving piece goes below when more carried pieces sat above it than below it (011 QA: a title between
  // a carried veil and a carried character must stay above the veil)
  // A full-frame place (el.backdrop) is drawn in its own 'back' copy, under the leaving pieces of the scene before,
  // so a place that carries over never covers what is still fading out in front of it (003 QA).
  const back = (i: number) => !!data.els[i].backdrop;
  const carried = (i: number) => !!carryOut?.[i] && !back(i);
  const nCarried = data.els.filter((_, i) => carried(i)).length;
  const carriedBelow = (i: number) => data.els.slice(0, i).filter((_, j) => carried(j)).length;
  const isBelow = (i: number) => !carryOut?.[i] && (back(i) || nCarried - carriedBelow(i) > carriedBelow(i));
  if (layer === 'below' && !tail) return null;
  if (layer === 'back' && (tail || !data.els.some((e) => e.backdrop))) return null;
  const shown = (i: number) => (!layer ? true : layer === 'back' ? back(i) : !tail ? !back(i) : layer === 'below' ? isBelow(i) : !isBelow(i));
  return (
    <div style={{ position: 'absolute', width: W, height: H, overflow: ownCamera ? 'hidden' : 'visible' }}>
     <div style={{ position: 'absolute', width: W, height: H, transform: ownCamera ? camera(t) : undefined, transformOrigin: '50% 45%' }}>
      {ownBg && <Background t={t} stars={data.bg === 'space'} lens={lens} lensX={data.lensAt?.[0]} lensY={data.lensAt?.[1]} />}
      {frame >= 0 && data.els.map((el, i) => !shown(i) ? null : (
        <Element key={i} el={el} p={p} t={t} frame={frame} fps={fps} dur={durationInFrames} idx={i} carryIn={!!carryIn?.[i]} carryOut={!!carryOut?.[i]} morph={morph?.[i]} overlap={overlap} enterDelay={enterDelay?.[i] ?? 0} exitDelay={exitDelay?.[i] ?? 0} anchor={i === anchorIn ? 'in' : i === anchorOut ? 'out' : undefined} />
      ))}
     </div>
    </div>
  );
};

const Element: React.FC<{ el: El; p: number; t: number; frame: number; fps: number; dur: number; idx: number; carryIn?: boolean; carryOut?: boolean; morph?: Morph; overlap?: boolean; enterDelay?: number; exitDelay?: number; anchor?: 'in' | 'out' }> = ({ el: el0, p, t, frame, fps, dur, idx, carryIn, carryOut, morph, overlap, enterDelay = 0, exitDelay = 0, anchor }) => {
  const ground = React.useContext(GroundContext);
  let el = el0;
  const at = el.at ?? 0;
  const until = el.until ?? 1.01;
  if (p < at || p > until) return null;
  // a carried-over element hands over to the next scene's copy the moment that scene starts
  if (carryOut && overlap && frame >= dur) return null;
  // glide from where it stood in the previous scene to its new place and size
  if (morph && frame < MORPH_FRAMES) {
    const m = Easing.inOut(Easing.cubic)(Math.max(0, frame) / MORPH_FRAMES);
    const L = (a: number, b: number) => a + (b - a) * m;
    const k = SIZE_KEY[el.t];
    el = { ...el, x: L(morph.x, kf(el.x, p, W / 2)), y: L(morph.y, el.on ? onRound(kf(el.x, p, W / 2), el.on).y : kf(el.y, p, H / 2)), opacity: L(morph.o, kf(el.opacity, p, 1)) };
    if (k && morph.size !== undefined && el0[k] !== undefined) el[k] = L(morph.size, kf(el0[k], p, morph.size));
    if (el.t === 'bh' && morph.lens !== undefined) el.lens = L(morph.lens, Array.isArray(el0.lens) ? kf(el0.lens, p, 1) : el0.lens === false ? 0 : 1);
  }
  // pieces that start with the scene wait their turn (staggered), the key shape waits for the morph
  const delay = anchor === 'in' ? T_ANCHOR_IN : at <= 0.01 && !carryIn ? enterDelay : 0;
  if (frame < delay) return null;
  const localFrame = frame - Math.round(at * dur) - delay;
  const lt = localFrame / fps; // seconds since this element appeared
  // entrance
  const enter = el.enter ?? 'rise';
  let sc = 1;
  let op = 1;
  let dy = 0;
  // Smooth entrances only (no overshoot "pops"): rise-and-fade, fade, or a soft settle for stamps.
  const k = carryIn ? 1 : interpolate(localFrame, [0, ENTER_FRAMES], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  // a heading that carries over stays written (it does not type itself again)
  const wordByWord = el.t === 'text' && !el.bg && enter !== 'stamp' && !carryIn;
  if (wordByWord) { /* each word rises on its own (see words()) */ }
  else if (enter === 'rise' || enter === 'pop') { op = k; dy = (1 - k) * 22; }
  if (enter === 'fade') op = k;
  if (enter === 'stamp') { op = k; sc = 1.25 - 0.25 * k; }
  // the new key shape grows out of the morphing shape
  if (anchor === 'in') { const g = interpolate(localFrame, [0, 16], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) }); op = g; sc = 0.75 + 0.25 * g; dy = 0; }
  // exit fade in the last 8 frames before `until`
  if (el.until !== undefined) {
    const endF = Math.round(until * dur);
    op *= interpolate(frame, [endF - 16, endF], [1, 0], clamp);
  }
  // calm hand-over to the next scene: fade out while the next scene fades in (overlap),
  // or, before a chapter card, fade out in the scene's last frames
  if (!carryOut && overlap) {
    if (anchor === 'out') {
      // the key shape melts into the flat morph shape
      const g = interpolate(frame, [dur, dur + T_ANCHOR_OUT], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
      op *= 1 - g; sc *= 1 - 0.2 * g;
    } else {
      // everything else leaves one by one: a small eased sink and fade
      const g = interpolate(frame, [dur + exitDelay, dur + exitDelay + EXIT_FRAMES_EACH], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
      op *= 1 - g; dy += g * 24;
    }
  } else if (!carryOut) op *= interpolate(frame, [dur - EXIT_FRAMES, dur - 1], [1, 0], clamp);
  op *= kf(el.opacity, p, 1);
  // on real ground the cast fades where it stands: no rising out of, or sinking into, the floor
  if (ground && el.t === 'char') dy = 0;
  // position, with optional keyframes
  let x = kf(el.x, p, W / 2);
  // a cast member on a round surface: feet on the curve wherever they are, leaning with it (ground.tsx)
  const round = el.t === 'char' && el.on ? onRound(x, el.on) : null;
  const gliding = !!morph && frame < MORPH_FRAMES;
  // px per second of that glide (the derivative of the in-out cubic above), so the legs can step along
  const gu = gliding ? Math.max(0, frame) / MORPH_FRAMES : 0;
  const glide = gliding && el.t === 'char' ? ((kf(el0.x, p, W / 2) - morph!.x) * 12 * Math.min(gu, 1 - gu) ** 2 * fps) / MORPH_FRAMES : 0;
  let y = (round && !gliding ? round.y : kf(el.y, p, H / 2)) + dy;
  let rot = kf(el.rot, p, 0) + (round ? round.tilt : 0);
  let sx = kf(el.scale, p, 1);
  let sy = sx;
  let filter = '';
  const defMotion = el.t === 'icon' || el.t === 'badge' ? 'drift' : el.t === 'ship' ? 'float' : 'none';
  const motion = el.t === 'char' ? 'none' : step<string>(el.motion, p, defMotion);
  const id0 = ident(el);
  const seed = id0 ? ([...id0].reduce((a, c) => a + c.charCodeAt(0), 0) % 53) * 0.37 : idx * 1.7;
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
  return <div style={style}>{el.t === 'char' ? drawChar(el, p, t, dur / fps, idx, morph, Math.max(0, frame) / fps, glide) : draw(el, p, t, carryIn ? lt + 60 : lt, dur / fps)}</div>;
};

/** Keyframed value with the previous value and the seconds since it changed (for smooth blends). */
function stepWithPrev(v: any, p: number, sceneSec: number, fallback: string) {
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
/** Seconds over which limbs, faces and body motions ease from one state to the next. */
const EXPR_BLEND = 0.5;
const POSE_BLEND = 0.8;
const MOTION_BLEND = 0.7;
const ENTRY_BLEND = 0.9; // a carried-over cast member eases from how they stood at the end of the last scene

/** The rig state of a cast member at one moment (exported for frame-by-frame checks). */
/** Travel of a cast member for the walk cycle: speed along x as -1..1 (sign = direction, 1 = a full stride). */
const goOf = (pxPerSec: number, h: number) => Math.max(-1, Math.min(1, pxPerSec / Math.max(1, h * 1.1)));
const speedX = (el: El, p: number, sceneSec: number) => {
  if (!Array.isArray(el.x) || !Array.isArray(el.x[0])) return 0;
  const d = 1 / 60 / Math.max(0.1, sceneSec);
  return (kf(el.x, p + d, 0) - kf(el.x, p - d, 0)) * 30;
};

export function charRig(el: El, p: number, t: number, sceneSec: number, entry?: Morph, inScene = 99, glide = 0) {
  const go = goOf(speedX(el, p, sceneSec), kf(el.h, p, 300));
  const seed = [...String(el.who)].reduce((a, c) => a + c.charCodeAt(0), 0) % 97;
  const defPose = (e: string) => (EXPRESSIONS as any)[e]?.pose ?? 'relaxed';
  const ex = stepWithPrev(el.expr, p, sceneSec, 'neutral');
  const E = blendExpr(ex.prev, ex.cur, easeK(ex.since / EXPR_BLEND));
  const po = stepWithPrev(el.pose, p, sceneSec, '');
  // the arms a face asks for by default, eased whenever the face changes
  const fromFace = blendArms(defPose(ex.prev), defPose(ex.cur), easeK(ex.since / POSE_BLEND));
  let base;
  if (po.since === 99 && !po.cur) {
    base = fromFace; // no pose keys
  } else {
    // a pose key of "none" hands the arms back to the face (still eased, never a snap)
    const named = (n: string) => (n ? blendArms(n, n, 1) : fromFace);
    const cur = named(po.cur);
    base = po.since === 99 ? cur : mixArms(named(po.prev), cur, easeK(po.since / POSE_BLEND));
  }
  // motions chain: each new motion eases in from whatever the body was doing at that moment,
  // even if the previous change hasn't finished blending yet (no snaps on quick changes)
  const now = p * sceneSec;
  const keys: [number, string][] = Array.isArray(el.motion)
    ? (el.motion as [number, string][]).filter(([a]) => a * sceneSec <= now + 1e-6).map(([a, m]) => [a * sceneSec, m ?? 'idle'])
    : [[0, el.motion ?? 'idle']];
  if (!keys.length) keys.push([0, 'idle']);
  let first = 0;
  for (let j = keys.length - 1; j > 0; j--) if (now - keys[j][0] >= MOTION_BLEND) { first = j; break; }
  let r = rigMotion(keys[first][1], now - keys[first][0], t, seed, base, go);
  for (let j = first + 1; j < keys.length; j++) {
    r = blendMotion(r, rigMotion(keys[j][1], now - keys[j][0], t, seed, base, go), easeK((now - keys[j][0]) / MOTION_BLEND));
  }
  // el.turn (degrees or keyframes): leans or lies down around the feet, e.g. -75 = floating on the back
  if (el.turn !== undefined) r = { ...r, rot: (r.rot ?? 0) + kf(el.turn, p, 0) };
  let Ef = E;
  if (entry?.src && inScene < ENTRY_BLEND) {
    // carry on exactly from the last scene (its body keeps doing what it was doing), then ease into this scene's
    const sec = entry.srcSec ?? 10;
    const A = charRig(entry.src, 1 + inScene / sec, t, sec);
    const k = easeK(inScene / ENTRY_BLEND);
    r = blendMotion(A.r, r, k);
    Ef = blendExprState(A.E, E, k);
  }
  // gliding to a new place between two scenes: they step there instead of sliding on still legs
  const step = goOf(glide, kf(el.h, p, 300));
  if (step && !el.helmet && !['float', 'swim', 'drift'].includes(keys[keys.length - 1][1])) r = blendMotion(r, rigMotion('walk', t, t, seed, base, step), Math.min(1, Math.abs(step) * 2));
  return { r, E: Ef, seed };
}

function drawChar(el: El, p: number, t: number, sceneSec: number, idx: number, entry?: Morph, inScene = 99, glide = 0) {
  const { r, E, seed } = charRig(el, p, t, sceneSec, entry, inScene, glide);
  // el.lid (number or keyframes, 0..1): closes both upper lids that fraction of the way
  // (0 = the face's own lids, 1 = fully shut), so tiredness can creep up slowly without changing faces
  const extraLid = el.lid === undefined ? 0 : Math.max(0, Math.min(1, kf(el.lid, p, 0)));
  const Ef = extraLid ? { ...E, lid: E.lid.map((v: number) => v + (2.4 - v) * extraLid) as [number, number] } : E;
  const gaze: [number, number] = el.look ? el.look : [E.gaze[0] + lookAround(t, seed)[0], 0];
  const hh = kf(el.h, p, 300);
  // Costume props worn by the cast (wear=[{t:'x008_antennae', at:'head', scale:1, dx:0, dy:0, wrot:0, flip:false, behind:false}];
  // show (keyframes 0..1) puts it on or takes it off softly;
  // k works as the type too, and t:'icon' + k:'rock' draws a shared icon):
  // drawn inside the character's own body transform, so they bob, lean and squash with it.
  // Units are the character's view box (260 x 338, feet at y 318); anchors: head, face, body, back, feet.
  const wearLayer = (behind: boolean) => (el.wear ?? []).filter((w: any) => !!w.behind === behind).map((w: any, i: number) => {
    const A: Record<string, [number, number]> = { head: [130, 70], face: [130, 120], body: [130, 190], back: [130, 190], feet: [130, 318] };
    const [ax, ay] = A[w.at ?? 'body'] ?? A.body;
    const sc = hh / 338;
    return (
      <div key={(behind ? 'b' : 'f') + i} style={{ position: 'absolute', left: -130 * sc, top: -318 * sc, width: 260 * sc, height: 338 * sc, pointerEvents: 'none' }}>
        <div style={{ position: 'absolute', width: 260, height: 338, transformOrigin: '0 0',
          transform: `scale(${sc}) translate(${r.dx ?? 0}px, ${r.dy ?? 0}px) translate(130px, 318px) rotate(${r.rot ?? 0}deg) scale(${r.sx ?? 1}, ${r.sy ?? 1}) translate(-130px, -318px)` }}>
          <div style={{ position: 'absolute', opacity: w.show === undefined ? 1 : kf(w.show, p, 1), marginTop: w.show === undefined ? 0 : -34 * (1 - kf(w.show, p, 1)), left: ax + (w.dx ?? 0), top: ay + (w.dy ?? 0), transform: `scale(${(w.scale ?? 1) * (w.flip ? -1 : 1)}, ${w.scale ?? 1}) rotate(${w.wrot ?? 0}deg)` }}>
            {draw({ ...w, t: w.t ?? w.k }, p, t, t, sceneSec)}
          </div>
        </div>
      </div>
    );
  });
  return (
    <>
      {wearLayer(true)}
      <Character who={el.who} height={hh} hat={el.hat ?? true} E={Ef} arms={r.arms} feet={r.feet ?? [[0, 0], [0, 0]]}
        gaze={gaze} blink={el.blink === false ? 0 : blinkAt(t, seed)} mouth={r.mouth}
        dx={r.dx} dy={r.dy} rot={r.rot} sx={r.sx} sy={r.sy} shadow={false} />
      {el.helmet && svgLayer(
        <circle cx={0} cy={-hh * 0.6 + (r.dy ?? 0) * (hh / 338)} r={hh * 0.5} fill={C.paper} fillOpacity={0.12} stroke={C.paper} strokeWidth={4} strokeOpacity={0.8} />,
      )}
      {wearLayer(false)}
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

/** A number whose digits roll like a mileage counter, so a small change (1.6 to 2.7) glides instead of jumping. */
const RollingNumber: React.FC<{ v: number; dec: number; prefix?: string; suffix?: string; size: number; color: string }> = ({ v, dec, prefix = '', suffix = '', size, color }) => {
  const q = Math.max(0, v) * 10 ** dec; // in units of the last digit
  const cols = Math.max(dec + 1, Math.floor(Math.log10(Math.max(1, q + 1e-6))) + 1);
  const H = size * 1.16;
  const digit = (pos: number) => {
    // the last digit rolls all the time; the others turn over while the digit after them goes from 9 to 0
    const x = q / 10 ** pos;
    const low = pos === 0 ? 0 : (q / 10 ** (pos - 1)) % 10;
    const val = pos === 0 ? x : Math.floor(x + 1e-9) + Math.max(0, low - 9);
    const near = Math.round(val);
    const s = val - near; // rest on whole digits a little: soft at both ends of each turn
    const y = near + Math.sign(s) * 0.5 * (2 * Math.abs(s)) ** 2;
    const b = Math.floor(y);
    return (
      <span key={pos} style={{ display: 'inline-block', position: 'relative', width: '0.62em', height: H, overflow: 'hidden', verticalAlign: 'top',
        WebkitMaskImage: 'linear-gradient(transparent, #000 14%, #000 86%, transparent)', maskImage: 'linear-gradient(transparent, #000 14%, #000 86%, transparent)' }}>
        {[b, b + 1].map((n) => <span key={n} style={{ position: 'absolute', left: 0, width: '100%', textAlign: 'center', top: (n - y) * H }}>{((n % 10) + 10) % 10}</span>)}
      </span>
    );
  };
  return (
    <div style={{ position: 'absolute', left: -800, top: 0, width: 1600, transform: 'translateY(-50%)', textAlign: 'center', whiteSpace: 'pre',
      fontFamily: 'Fredoka', fontWeight: 600, fontSize: size, color, lineHeight: `${H}px`, height: H }}>
      {prefix}{Array.from({ length: cols }, (_, i) => cols - 1 - i).map((pos) => (
        <React.Fragment key={pos}>{digit(pos)}{pos === dec && dec > 0 && '.'}</React.Fragment>
      ))}{suffix}
    </div>
  );
};

const svgLayer = (children: React.ReactNode) => (
  <svg style={{ position: 'absolute', overflow: 'visible', left: 0, top: 0 }} width={1} height={1}>{children}</svg>
);

function draw(el: El, p: number, t: number, lt: number, sceneSec = 10): React.ReactNode {
  switch (el.t) {
    case 'bh':
      return <BlackHole r={kf(el.r, p, 100)} t={t} lens={Array.isArray(el.lens) ? kf(el.lens, p, 1) : el.lens ?? true} spin={el.spin ?? 1} />;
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
      // v: keyframes over the scene. Use it when the number carries over from the last scene: a carried element is
      // already "old", so from/to would start at its end value and the number would jump.
      const v = el.v !== undefined ? kf(el.v, p, 0) : kf([[0, el.from], [1, el.to]], Math.min(1, lt / (el.secs ?? 2)));
      if (el.roll) return <RollingNumber v={v} dec={el.dec ?? 0} prefix={el.prefix} suffix={el.suffix} size={kf(el.size, p, 110)} color={col(el.color ?? 'lemon')} />;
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
      return svgLayer(<line x1={0} y1={0} x2={(el.dx ?? 0) * easeK(lt / (el.secs ?? 0.6))} y2={(el.dy ?? 0) * easeK(lt / (el.secs ?? 0.6))} stroke={col(el.color ?? 'paper')}
        strokeWidth={el.w ?? 4} strokeDasharray={el.dashed ? '16 12' : undefined} strokeLinecap="round" />);
    case 'arrow': {
      const dx = kf(el.dx, p, 100);
      const dy = kf(el.dy, p, 0);
      const len = Math.hypot(dx, dy);
      const a = (Math.atan2(dy, dx) * 180) / Math.PI;
      const g = Math.min(1, lt / 0.5);
      return svgLayer(
        // a short arrow shrinks as a whole (shaft and head together), so it is never a lone head
        <g transform={`rotate(${a}) scale(${Math.min(1, (len * g) / 60)})`} stroke={col(el.color ?? 'paper')} fill={col(el.color ?? 'paper')}>
          <line x1={0} y1={0} x2={Math.max(60, len * g) - 24} y2={0} strokeWidth={el.w ?? 10} strokeLinecap="round" />
          <path d={`M${Math.max(60, len * g)},0 l-32,-20 l0,40Z`} stroke="none" />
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
    case 'orbits': {
      // the planets' orbits: rings draw on from the inside out, each with its planet going round
      const cols = [C.paper, C.tangerine, C.cobalt, C.red, C.tangerine, C.lemon, C.aqua, C.cobalt];
      return svgLayer(<>{[0.39, 0.72, 1, 1.52, 5.2, 9.5, 19.2, 30].map((au, i) => {
        const R = Math.sqrt(au) * (el.k ?? 30);
        const g = easeK((lt - i * 0.14) / 0.7);
        const a = t * (1.6 / Math.sqrt(au)) + i * 1.7;
        return g > 0 && (
          <g key={i} opacity={g}>
            <circle r={R * g} fill="none" stroke={C.paper} strokeWidth={2} opacity={0.55} />
            <circle cx={Math.cos(a) * R * g} cy={Math.sin(a) * R * g} r={i > 3 ? 8 : 5} fill={cols[i]} />
          </g>
        );
      })}<circle r={7} fill={C.lemon} /></>);
    }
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
      const f = Math.min(1, el.f !== undefined ? kf(el.f, p, 0) : p);
      const a = f * turns * Math.PI * 2;
      const rr = R * (1 - f * 0.8);
      return svgLayer(<>
        <polyline points={pts.slice(0, Math.max(2, Math.ceil(pts.length * easeK(lt / 1.6)))).join(' ')} fill="none" stroke={C.paper} strokeWidth={3} strokeDasharray="10 10" opacity={0.6} />
        <circle cx={Math.cos(a) * rr} cy={Math.sin(a) * rr * 0.6} r={22 + Math.sin(t * 6) * 3} fill={C.flamingo} opacity={0.25} />
        <circle cx={Math.cos(a) * rr} cy={Math.sin(a) * rr * 0.6} r={14} fill={C.flamingo} />
      </>);
    }
    case 'city':
      return svgLayer(<>{Array.from({ length: 14 }, (_, i) => {
        const w = (el.w ?? 500) / 14;
        const h = (40 + Math.abs(Math.sin(i * 2.3)) * 110) * easeK((lt - i * 0.05) / 0.5) * (el.hk ?? 1);
        return <g key={i}><rect x={-(el.w ?? 500) / 2 + i * w} y={-h} width={w - 4} height={h} fill={col(el.fill ?? 'grid')} stroke={C.paper} strokeWidth={2} strokeOpacity={0.35} />
          {h > 30 && <rect x={-(el.w ?? 500) / 2 + i * w + w * 0.3} y={-h + 12} width={w * 0.3} height={8} fill={C.lemon} opacity={0.5 + 0.4 * Math.sin(t * 2 + i)} />}</g>;
      })}</>);
    case 'clock': {
      const r = el.r ?? 110;
      // speed: constant (quarter turn per second at 1); rate: keyframed speed, added up evenly so the hand
      // slows down smoothly; tick: a second hand that steps once a second
      let a = t * 360 * (el.speed ?? 1) * 0.25;
      if (el.rate !== undefined) {
        const N = 48;
        let acc = 0;
        for (let i = 0; i < N; i++) acc += lin(el.rate, (p * (i + 0.5)) / N, 1);
        a = (acc / N) * p * sceneSec * 90;
      }
      if (el.tick) { const u = lt; a = (Math.floor(u) + easeK((u % 1) / 0.18)) * 6 * (el.tick === true ? 1 : el.tick); }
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
      // A line of years. It draws itself on (unless `drawn`), marks ease in at their moment,
      // and `sweep` (keyframed year) sends a glowing dot travelling through time.
      const x0 = -760;
      const x1 = 760;
      const yr = (y: number) => x0 + ((y - 1900) / (2030 - 1900)) * (x1 - x0);
      const g = el.drawn ? 1 : easeK(lt / 1.1);
      const shown = (m: any) => easeK(((p - (m.at ?? 0)) * sceneSec) / 0.5);
      const lab = (m: any) => (m.quiet ? 0 : shown(m) * (m.off === undefined ? 1 : 1 - easeK(((p - m.off) * sceneSec) / 0.5)));
      const sw = Array.isArray(el.sweep) ? el.sweep as number[][] : null;
      const swOn = sw ? easeK(((p - sw[0][0]) * sceneSec) / 0.4) * (1 - easeK(((p - sw[sw.length - 1][0]) * sceneSec - 0.5) / 0.5)) : 0;
      const swYear = sw ? kf(sw, p) : 0;
      return <>
        {svgLayer(<>
          <line x1={x0} y1={0} x2={x0 + (x1 - x0) * g} y2={0} stroke={C.paper} strokeWidth={6} strokeLinecap="round" />
          {Array.from({ length: 14 }, (_, i) => {
            const x = yr(1900 + i * 10);
            return <line key={'t' + i} x1={x} y1={-9} x2={x} y2={9} stroke={C.paper} strokeWidth={3} strokeLinecap="round" opacity={x <= x0 + (x1 - x0) * g ? 0.45 : 0} />;
          })}
          {(el.marks ?? []).map((m: any, i: number) => {
            const k = shown(m);
            const hot = lab(m);
            return k > 0 && <circle key={i} cx={yr(m.year)} cy={0} r={(11 + 7 * hot) * k} fill={hot > 0.5 ? C.lemon : C.aqua} />;
          })}
          {swOn > 0 && <g opacity={swOn}>
            <circle cx={yr(swYear)} cy={0} r={26 + Math.sin(t * 6) * 4} fill={C.lemon} opacity={0.25} />
            <circle cx={yr(swYear)} cy={0} r={12} fill={C.lemon} />
          </g>}
        </>)}
        {(el.marks ?? []).map((m: any, i: number) => lab(m) > 0 && (
          <div key={i} style={{ position: 'absolute', left: yr(m.year), top: -66, opacity: lab(m) }}>
            {text(`${m.year}${m.label ? '\n' + m.label : ''}`, { size: 34, color: 'lemon', w: 420 })}
          </div>
        ))}
        {swOn > 0 && (
          <div style={{ position: 'absolute', left: yr(swYear), top: 52, opacity: swOn }}>
            {text(String(Math.round(swYear)), { size: 34, color: 'paper', w: 200 })}
          </div>
        )}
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
    case 'scope': {
      // telescope view: the world outside the lens is softly shaded (a feathered edge, not a hard black mask),
      // with a thin rim. Draw it right after the far-away things it shades (the black hole), and the
      // pieces that must stay bright (Stella, her light, labels) after it.
      const r = el.r ?? 380;
      const id = 'scopeFade' + Math.round(r);
      return svgLayer(<>
        <defs>
          <radialGradient id={id} cx={0} cy={0} r={r * 1.5} gradientUnits="userSpaceOnUse">
            <stop offset={0.62} stopColor={C.deep} stopOpacity={0} />
            <stop offset={0.7} stopColor={C.deep} stopOpacity={0.55} />
            <stop offset={1} stopColor={C.deep} stopOpacity={0.72} />
          </radialGradient>
        </defs>
        <rect x={-W * 2} y={-H * 2} width={W * 4} height={H * 4} fill={`url(#${id})`} />
        <circle r={r * 0.97} fill="none" stroke={C.paper} strokeOpacity={0.22} strokeWidth={4} />
      </>);
    }
    case 'smoke':
      return svgLayer(<>{Array.from({ length: 10 }, (_, i) => {
        const yy = -((lt * 60 + i * 40) % 300);
        return <circle key={i} cx={Math.sin(i * 1.7 + lt) * 40} cy={yy} r={26 + i * 2} fill="#8A8FA8" opacity={0.5 * (1 + yy / 300)} />;
      })}</>);
    default:
      return drawProp(el, p, t, lt, sceneSec) ?? drawProp2(el, p, t, lt, sceneSec) ?? drawRegistered(el, p, t, lt, sceneSec) ?? null;
  }
}
