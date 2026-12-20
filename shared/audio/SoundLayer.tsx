// Sound layer shared by every video: music beds per chapter (ducked under the
// narrator) and sound effects that are timed automatically from the scene data,
// so a sound always lands on the frame where its picture appears.
//
// The WAV files are built by tools/sound/make_sounds.py into public/sfx and
// public/music (laptop only, never in Git). See shared/audio/LICENSES.md.
import React from 'react';
import { Audio, Sequence, interpolate, staticFile } from 'remotion';
import type { SceneData, El } from '../engine/Engine';

export type SfxName =
  | 'whoosh' | 'whoosh_long' | 'swish' | 'pop' | 'pop_soft' | 'boing' | 'boing_small' | 'thud' | 'boom'
  | 'rumble_loop' | 'riser' | 'sparkle' | 'ding' | 'tick' | 'slide' | 'slide_down' | 'wobble' | 'step' | 'stretch' | 'zap';
export type MusicName = 'wonder' | 'tension' | 'mystery' | 'outro';

/** Level of each effect relative to the narrator (1.0). Pure tones sit lower. */
export const SFX_GAIN: Record<SfxName, number> = {
  whoosh: 0.32, whoosh_long: 0.38, swish: 0.2, pop: 0.26, pop_soft: 0.2, boing: 0.2, boing_small: 0.16,
  thud: 0.4, boom: 0.5, rumble_loop: 0.22, riser: 0.24, sparkle: 0.2, ding: 0.16, tick: 0.1,
  slide: 0.07, slide_down: 0.07, wobble: 0.07, step: 0.16, stretch: 0.26, zap: 0.2,
};
/** Music level while the narrator talks, and in pauses. */
const MUSIC_UNDER_VOICE = 0.11;
const MUSIC_IN_GAPS = 0.32;

export type SceneSlot = { id: string; from: number; len: number; startAt: number; chapter: number; firstOfChapter: boolean };
export type Cue = { frame: number; sfx: SfxName; gain?: number; len?: number };
type Timing = { paragraphs: { sentences: { start: number; end: number }[] }[] };

const fr = (slot: SceneSlot, at: number) => {
  const dur = Math.max(1, slot.len - slot.startAt);
  return slot.from + slot.startAt + Math.ceil(Math.max(0, at) * (dur - 1));
};
const keys = (v: any): [number, any][] => (Array.isArray(v) && Array.isArray(v[0]) ? v : [[0, v]]);
const moves = (v: any) => {
  const k = keys(v);
  return k.length > 1 && Math.abs(Number(k[k.length - 1][1]) - Number(k[0][1])) > 150 ? k[0][0] : null;
};

/** Start fraction and size of each change in a keyframed number list. */
const segments = (v: any): [number, number][] => {
  if (!Array.isArray(v) || !Array.isArray(v[0])) return [];
  const out: [number, number][] = [];
  for (let i = 1; i < v.length; i++) {
    const d = Number(v[i][1]) - Number(v[i - 1][1]);
    if (Number.isFinite(d) && d !== 0) out.push([v[i - 1][0], d]);
  }
  return out;
};

/** Sound cues for one scene, derived from what appears and moves in it. */
export const sceneCues = (scene: SceneData, slot: SceneSlot, fps: number): Cue[] => {
  const out: Cue[] = [];
  const add = (at: number, sfx: SfxName, gain?: number) => out.push({ frame: fr(slot, at), sfx, gain });
  const sec = (slot.len - slot.startAt) / fps;
  // scene change inside a chapter: a soft swish (chapter cards have their own whoosh)
  if (!slot.firstOfChapter) out.push({ frame: slot.from, sfx: 'swish', gain: 0.7 });
  const hasBigHole = scene.els.some((e) => e.t === 'bh' && (e.r ?? 100) >= 60);
  if (scene.bg === 'space' && hasBigHole) out.push({ frame: slot.from, sfx: 'rumble_loop', len: slot.len });

  for (const el of scene.els as El[]) {
    const at = el.at ?? 0;
    const late = at > 0.02;
    // anything that travels or changes size on screen gets a whoosh or a glide
    for (const prop of ['x', 'y', 'r', 'h', 's'] as const) {
      for (const [a, d] of segments(el[prop])) {
        const big = prop === 'x' || prop === 'y' ? Math.abs(d) > 180 : Math.abs(d) > 60;
        if (!big || a < at - 0.001) continue;
        if (prop === 'x' || prop === 'y') { if (el.t !== 'char' || !keys(el.motion).some(([, m]) => m === 'walk')) add(a, 'whoosh', 0.8); }
        else add(a, d > 0 ? 'slide' : 'slide_down', 1.2);
      }
    }
    switch (el.t) {
      case 'text':
        if (el.enter === 'stamp') add(at, 'thud');
        else if ((el.size ?? 64) >= 100) add(at, 'whoosh');
        else if (late) add(at, 'swish');
        break;
      case 'icon':
        add(at, 'pop');
        if (moves(el.x) !== null || moves(el.y) !== null) add(Math.max(at, moves(el.x) ?? moves(el.y) ?? 0) + 0.01, 'whoosh', 0.8);
        break;
      case 'badge': add(at, 'ding'); break;
      case 'counter': {
        add(at, 'riser', 0.8);
        const n = Math.min(14, Math.round((el.secs ?? 2) * 6));
        for (let i = 0; i < n; i++) add(at + (i / 6) / sec, 'tick');
        break;
      }
      case 'bh': if (late) add(at, (el.r ?? 100) >= 100 ? 'boom' : 'whoosh'); break;
      case 'merge': add(at + 3.6 / sec, 'boom'); break;
      case 'ripple': add(at, 'riser'); break;
      case 'hawking': add(at, 'sparkle'); break;
      case 'firewall': add(at, 'zap'); break;
      case 'spiral': add(at, 'whoosh_long'); break;
      case 'ship': if (late) add(at, 'whoosh'); break;
      case 'timeline': add(at, 'slide', 1.2); break;
      case 'arrow': add(at, 'swish', 0.8); break;
      case 'circle': case 'rect': if (late) add(at, 'pop_soft', 0.7); break;
      case 'char': charCues(el, at, sec, add); break;
    }
  }
  return out;
};

function charCues(el: El, at: number, sec: number, add: (at: number, s: SfxName, g?: number) => void) {
  if (at > 0.02) add(at, 'pop_soft');
  // stretch keyframes (spaghettification)
  for (const [a, v] of keys(el.stretch)) if (a > 0 && Number(v) > 1.2) add(a, 'stretch');
  const mk = keys(el.motion ?? 'idle');
  mk.forEach(([a, m], i) => {
    const end = i + 1 < mk.length ? mk[i + 1][0] : 1;
    const len = (end - a) * sec;
    const start = Math.max(a, at);
    switch (m) {
      case 'jump': case 'celebrate': case 'cheer': {
        const n = Math.max(1, Math.min(3, Math.floor(len / 0.9)));
        for (let k = 0; k < n; k++) add(start + (0.2 + k * 0.9) / sec, 'boing', m === 'jump' ? 1 : 0.8);
        if (m !== 'jump') add(start, 'sparkle', 0.7);
        break;
      }
      case 'hop': add(start, 'boing_small'); break;
      case 'walk': {
        // footfalls every half cycle of the walk (phase speed 8 rad/s)
        const n = Math.min(12, Math.floor(len / (Math.PI / 8)));
        for (let k = 0; k < n; k++) add(start + (k * Math.PI / 8) / sec, 'step', 0.8);
        break;
      }
      case 'shake': add(start, 'wobble'); break;
      case 'shrug': add(start, 'slide_down', 0.8); break;
      case 'tumble': add(start, 'whoosh', 0.7); break;
      case 'bounce': add(start, 'boing_small', 0.6); break;
      case 'slow': add(start, 'slide_down'); break;
    }
  });
}

/** Keeps the mix clean: drops repeats of the same effect within 5 frames and limits pile-ups. */
const thin = (cues: Cue[]) => {
  const sorted = [...cues].sort((a, b) => a.frame - b.frame);
  const last: Record<string, number> = {};
  const out: Cue[] = [];
  for (const c of sorted) {
    if (c.sfx !== 'tick' && c.sfx !== 'step' && (last[c.sfx] ?? -99) > c.frame - 5) continue;
    const crowd = out.filter((o) => o.frame > c.frame - 4 && o.sfx !== 'rumble_loop').length;
    if (crowd >= 3 && c.sfx !== 'thud' && c.sfx !== 'boom') continue;
    last[c.sfx] = c.frame;
    out.push(c);
  }
  return out;
};

/** 0..1 for each frame: 1 while the narrator talks (smoothed over 0.3 s). */
const speechCurve = (timing: Timing, fps: number) => {
  const spans = timing.paragraphs.flatMap((p) => p.sentences.map((s) => [s.start * fps, s.end * fps] as const));
  const ramp = 0.3 * fps;
  return (frame: number) => {
    let v = 0;
    for (const [a, b] of spans) {
      if (frame < a - ramp || frame > b + ramp) continue;
      v = Math.max(v, Math.min(1, (frame - (a - ramp)) / ramp, ((b + ramp) - frame) / ramp));
    }
    return v;
  };
};

export const SoundLayer: React.FC<{
  scenes: SceneData[]; slots: SceneSlot[]; timing: Timing; fps: number; total: number;
  music: Record<number, MusicName>; cardCues?: Cue[];
}> = ({ scenes, slots, timing, fps, total, music, cardCues = [] }) => {
  const byId = Object.fromEntries(scenes.map((s) => [s.id, s]));
  const cues = thin([...slots.flatMap((sl) => (byId[sl.id] ? sceneCues(byId[sl.id], sl, fps) : [])), ...cardCues]);
  const talk = speechCurve(timing, fps);
  // music: one bed per chapter, 1.5 s fades at chapter edges
  const chapters = [...new Set(slots.map((s) => s.chapter))];
  const fadeF = Math.round(1.5 * fps);
  return (
    <>
      {chapters.map((c) => {
        const from = slots.find((s) => s.chapter === c)!.from;
        const nxt = slots.find((s) => s.chapter === c + 1);
        const to = Math.min(total, (nxt ? nxt.from : total) + fadeF);
        const name = music[c];
        if (!name) return null;
        return (
          <Sequence key={'m' + c} from={from} durationInFrames={to - from} name={'music ' + name}>
            <Audio loop src={staticFile(`music/${name}.wav`)} volume={(f) => {
              const edge = interpolate(f, [0, fadeF, to - from - fadeF, to - from], [0, 1, 1, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
              const k = talk(from + f);
              return edge * (MUSIC_IN_GAPS + (MUSIC_UNDER_VOICE - MUSIC_IN_GAPS) * k);
            }} />
          </Sequence>
        );
      })}
      {cues.map((c, i) => {
        const g = SFX_GAIN[c.sfx] * (c.gain ?? 1);
        const len = c.len ?? Math.round(4.5 * fps);
        return (
          <Sequence key={'s' + i} from={c.frame} durationInFrames={len} name={c.sfx}>
            <Audio src={staticFile(`sfx/${c.sfx}.wav`)} loop={c.sfx === 'rumble_loop'} volume={(f) => {
              const duck = 1 - 0.35 * talk(c.frame + f);
              const edge = c.sfx === 'rumble_loop' ? interpolate(f, [0, 20, len - 20, len], [0, 1, 1, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }) : 1;
              return g * duck * edge;
            }} />
          </Sequence>
        );
      })}
    </>
  );
};
