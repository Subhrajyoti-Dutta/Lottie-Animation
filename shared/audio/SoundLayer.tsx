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
  | 'whoosh' | 'whoosh_b' | 'whoosh_long' | 'swish' | 'pop' | 'pop_soft' | 'boing' | 'boing_small' | 'thud' | 'boom'
  | 'rumble_loop' | 'riser' | 'sparkle' | 'ding' | 'tick' | 'slide' | 'slide_down' | 'wobble' | 'step' | 'stretch' | 'zap'
  | 'air_1' | 'air_2' | 'air_3' | 'mallet_c' | 'mallet_e' | 'mallet_g' | 'mallet_a' | 'mallet_d'
  | 'bloop' | 'bloop_low' | 'chime_hi' | 'chime_lo' | 'swell' | 'click' | 'click_lo';
export type MusicName = 'wonder' | 'tension' | 'mystery' | 'outro';

/** Level of each effect relative to the narrator (1.0). Pure tones sit lower. */
export const SFX_GAIN: Record<SfxName, number> = {
  whoosh: 0.24, whoosh_b: 0.24, whoosh_long: 0.3, swish: 0.15, pop: 0.2, pop_soft: 0.16, boing: 0.16, boing_small: 0.13,
  thud: 0.34, boom: 0.45, rumble_loop: 0.2, riser: 0.2, sparkle: 0.17, ding: 0.13, tick: 0.07,
  slide: 0.06, slide_down: 0.06, wobble: 0.06, step: 0.12, stretch: 0.22, zap: 0.16,
  air_1: 0.22, air_2: 0.2, air_3: 0.18, mallet_c: 0.13, mallet_e: 0.13, mallet_g: 0.13, mallet_a: 0.12, mallet_d: 0.11,
  bloop: 0.12, bloop_low: 0.14, chime_hi: 0.1, chime_lo: 0.12, swell: 0.3, click: 0.1, click_lo: 0.1,
};

/**
 * Sound families. A cue asks for a family; the mixer picks a member so that the same
 * sound never plays twice in a row and each family rotates through its variety.
 */
const FAMILY = {
  appear: ['mallet_c', 'bloop', 'mallet_g', 'pop_soft', 'mallet_e', 'bloop_low', 'mallet_a', 'mallet_d', 'pop'],
  move: ['air_1', 'air_2', 'air_3'],
  fast: ['whoosh', 'whoosh_b'],
  reveal: ['chime_lo', 'sparkle', 'chime_hi'],
  impact: ['thud'],
  big: ['boom'],
  jump: ['boing', 'boing_small'],
  step: ['step'],
  tick: ['tick', 'click', 'click_lo'],
  fear: ['wobble'],
  glide_up: ['slide'],
  glide_down: ['slide_down'],
  stretch: ['stretch'],
  zap: ['zap'],
  rise: ['riser'],
  card: ['swell'],
  rumble: ['rumble_loop'],
} as const satisfies Record<string, readonly SfxName[]>;
type Family = keyof typeof FAMILY;
/** Important sounds that always play; everything else obeys spacing and the per-scene budget. */
const ALWAYS: Family[] = ['impact', 'big', 'card', 'rumble', 'stretch'];
/** Families that may repeat quickly (footsteps, counter ticks). */
const RHYTHM: Family[] = ['step', 'tick'];
const MIN_GAP_SEC = 1.2;
const SCENE_BUDGET = 3;

/** Music level while the narrator talks, and in pauses. */
const MUSIC_UNDER_VOICE = 0.11;
const MUSIC_IN_GAPS = 0.3;

export type SceneSlot = { id: string; from: number; len: number; startAt: number; chapter: number; firstOfChapter: boolean };
export type Cue = { frame: number; fam: Family; gain?: number; len?: number; scene?: string; prio?: number };
type Played = { frame: number; sfx: SfxName; gain: number; len?: number };
type Timing = { paragraphs: { sentences: { start: number; end: number }[] }[] };

const fr = (slot: SceneSlot, at: number) => {
  const dur = Math.max(1, slot.len - slot.startAt);
  return slot.from + slot.startAt + Math.ceil(Math.max(0, at) * (dur - 1));
};
const keys = (v: any): [number, any][] => (Array.isArray(v) && Array.isArray(v[0]) ? v : [[0, v]]);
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

/**
 * Sound cues for one scene, derived from what appears and moves in it. Deliberately sparse:
 * only real events (a thing arrives, something big moves, a character jumps or walks).
 * prio: higher wins when the scene budget is full.
 */
export const sceneCues = (scene: SceneData, slot: SceneSlot, fps: number): Cue[] => {
  const out: Cue[] = [];
  const add = (at: number, fam: Family, prio = 1, gain?: number) => out.push({ frame: fr(slot, at), fam, prio, gain, scene: scene.id });
  const sec = (slot.len - slot.startAt) / fps;
  const hasBigHole = scene.els.some((e) => e.t === 'bh' && (e.r ?? 100) >= 60);
  if (scene.bg === 'space' && hasBigHole) out.push({ frame: slot.from, fam: 'rumble', len: slot.len, scene: scene.id, prio: 9 });

  let appears = 0;
  for (const el of scene.els as El[]) {
    const at = el.at ?? 0;
    const late = at > 0.02;
    // large travel on screen: a soft air, or a real whoosh for something falling fast
    for (const prop of ['x', 'y'] as const) {
      for (const [a, d] of segments(el[prop])) {
        if (Math.abs(d) < 400 || a < at - 0.001) continue;
        const walking = el.t === 'char' && keys(el.motion).some(([, m]) => m === 'walk');
        if (!walking) add(a, el.t === 'char' && prop === 'y' && d > 0 ? 'fast' : 'move', 2);
      }
    }
    for (const prop of ['r', 'h', 's'] as const) {
      for (const [a, d] of segments(el[prop])) if (Math.abs(d) > 150 && a >= at - 0.001) add(a, d > 0 ? 'glide_up' : 'glide_down', 1);
    }
    // hand-placed sounds for acted-out moments: sfx = [[fraction, family, priority], ...]
    for (const [a, fam, prio] of (el.sfx ?? []) as [number, Family, number?][]) if (fam in FAMILY) add(a, fam, prio ?? 4);
    switch (el.t) {
      case 'text':
        if (el.enter === 'stamp') add(at, 'impact', 5);
        else if ((el.size ?? 64) >= 100 && late) add(at, 'reveal', 3);
        break;
      case 'icon':
        if (appears++ < 2) add(at, 'appear', 2);
        break;
      case 'badge': add(at, 'reveal', 1); break;
      case 'counter': {
        const n = Math.min(6, Math.round((el.secs ?? 2) * 3));
        for (let i = 0; i < n; i++) add(at + (i / 3) / sec, 'tick', 1);
        break;
      }
      case 'bh': if (late) add(at, (el.r ?? 100) >= 100 ? 'big' : 'appear', 4); break;
      case 'merge': add(at + 3.6 / sec, 'big', 5); break;
      case 'ripple': add(at, 'rise', 3); break;
      case 'hawking': add(at, 'reveal', 3); break;
      case 'firewall': add(at, 'zap', 3); break;
      case 'spiral': add(at, 'move', 2); break;
      case 'timeline': add(at, 'tick', 1); break;
      case 'char': charCues(el, at, sec, add); break;
    }
  }
  return out;
};

function charCues(el: El, at: number, sec: number, add: (at: number, f: Family, prio?: number, g?: number) => void) {
  for (const [a, v] of keys(el.stretch)) if (a > 0 && Number(v) > 1.2) add(a, 'stretch', 6);
  const mk = keys(el.motion ?? 'idle');
  let jumped = false;
  mk.forEach(([a, m], i) => {
    const end = i + 1 < mk.length ? mk[i + 1][0] : 1;
    const len = (end - a) * sec;
    const start = Math.max(a, at);
    switch (m) {
      case 'jump': case 'celebrate': case 'cheer':
        if (!jumped) { add(start + 0.2 / sec, 'jump', 3); jumped = true; }
        break;
      case 'walk': {
        const n = Math.min(8, Math.floor(len / (Math.PI / 8)));
        for (let k = 0; k < n; k++) add(start + (k * Math.PI / 8) / sec, 'step', 1, 0.8);
        break;
      }
      case 'shake': add(start, 'fear', 2); break;
      case 'slow': add(start, 'glide_down', 2); break;
    }
  });
}

/**
 * Turns cues into sounds: keeps at most SCENE_BUDGET effects per scene, at least
 * MIN_GAP_SEC between effects, and never the same sound twice in a row.
 */
export const mix = (cues: Cue[], fps: number): Played[] => {
  // budget per scene: keep the highest-priority events
  const byScene: Record<string, Cue[]> = {};
  for (const c of cues) (byScene[c.scene ?? ''] ??= []).push(c);
  const kept: Cue[] = [];
  for (const list of Object.values(byScene)) {
    const special = list.filter((c) => ALWAYS.includes(c.fam) || RHYTHM.includes(c.fam));
    const rest = list.filter((c) => !special.includes(c)).sort((a, b) => (b.prio ?? 1) - (a.prio ?? 1)).slice(0, SCENE_BUDGET);
    kept.push(...special, ...rest);
  }
  kept.sort((a, b) => a.frame - b.frame);
  const out: Played[] = [];
  const turn: Partial<Record<Family, number>> = {};
  let lastFrame = -1e9;
  let lastSfx = '';
  for (const c of kept) {
    const rhythm = RHYTHM.includes(c.fam);
    const always = ALWAYS.includes(c.fam);
    if (!rhythm && !always && c.frame - lastFrame < MIN_GAP_SEC * fps) continue;
    const members = FAMILY[c.fam] as readonly SfxName[];
    let pick = members[(turn[c.fam] ?? 0) % members.length];
    if (pick === lastSfx && !rhythm && members.length > 1) { turn[c.fam] = (turn[c.fam] ?? 0) + 1; pick = members[(turn[c.fam] ?? 0) % members.length]; }
    if (pick === lastSfx && !rhythm && !always) continue; // a one-member family would repeat: skip it
    turn[c.fam] = (turn[c.fam] ?? 0) + 1;
    out.push({ frame: c.frame, sfx: pick, gain: SFX_GAIN[pick] * (c.gain ?? 1), len: c.len });
    if (c.fam !== 'rumble') { lastFrame = c.frame; if (!rhythm) lastSfx = pick; }
  }
  return out;
};

/**
 * House rule: the music only swells in a pause longer than this. Shorter pauses
 * (between sentences and paragraphs) keep it ducked under the voice.
 */
export const MUSIC_SWELL_MIN_GAP_SEC = 2.5;
/** Seconds the music takes to rise into a long pause and to settle back before the voice. */
const SWELL_RAMP_SEC = 0.8;

/** 0..1 for each frame: 1 while the narrator talks or pauses briefly, 0 only inside long pauses. */
const speechCurve = (timing: Timing, fps: number) => {
  const raw = timing.paragraphs.flatMap((p) => p.sentences.map((s) => [s.start * fps, s.end * fps] as [number, number]))
    .sort((x, y) => x[0] - y[0]);
  // bridge every pause shorter than the threshold, so only long pauses are left open
  const spans: [number, number][] = [];
  for (const sp of raw) {
    const last = spans[spans.length - 1];
    if (last && sp[0] - last[1] < MUSIC_SWELL_MIN_GAP_SEC * fps) last[1] = Math.max(last[1], sp[1]);
    else spans.push([...sp]);
  }
  const ramp = SWELL_RAMP_SEC * fps;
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
  /** real frames per frame of `fps` (2 when 30 fps cue data plays in a 60 fps render) */
  k?: number;
}> = ({ scenes, slots, timing, fps, total, music, cardCues = [], k = 1 }) => {
  const R = (x: number) => Math.round(x * k);
  const byId = Object.fromEntries(scenes.map((s) => [s.id, s]));
  const cues = mix([...slots.flatMap((sl) => (byId[sl.id] ? sceneCues(byId[sl.id], sl, fps) : [])), ...cardCues], fps);
  const talk = speechCurve(timing, fps);
  // music: one bed per chapter, 1.5 s fades at chapter edges
  const chapters = [...new Set(slots.map((s) => s.chapter))];
  const fadeF = Math.round(2.5 * fps);
  return (
    <>
      {chapters.map((c) => {
        const from = slots.find((s) => s.chapter === c)!.from;
        const nxt = slots.find((s) => s.chapter === c + 1);
        const to = Math.min(total, (nxt ? nxt.from : total) + fadeF);
        const name = music[c];
        if (!name) return null;
        return (
          <Sequence key={'m' + c} from={R(from)} durationInFrames={R(to) - R(from)} name={'music ' + name}>
            <Audio loop src={staticFile(`music/${name}.wav`)} volume={(fr) => {
              const f = fr / k;
              const edge = interpolate(f, [0, fadeF, to - from - fadeF, to - from], [0, 1, 1, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
              const v = talk(from + f);
              return edge * (MUSIC_IN_GAPS + (MUSIC_UNDER_VOICE - MUSIC_IN_GAPS) * v);
            }} />
          </Sequence>
        );
      })}
      {cues.map((c, i) => {
        const g = c.gain;
        const len = c.len ?? Math.round(4.5 * fps);
        return (
          <Sequence key={'s' + i} from={R(c.frame)} durationInFrames={R(len)} name={c.sfx}>
            <Audio src={staticFile(`sfx/${c.sfx}.wav`)} loop={c.sfx === 'rumble_loop'} volume={(fr) => {
              const f = fr / k;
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
