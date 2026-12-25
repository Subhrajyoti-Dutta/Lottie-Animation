// Sound layer shared by every video: music beds per chapter (ducked under the
// narrator) and sound effects that are timed automatically from the scene data,
// so a sound always lands on the frame where its picture appears.
//
// The WAV files are built by tools/sound/make_sounds.py into public/sfx and
// public/music (laptop only, never in Git). See shared/audio/LICENSES.md.
import React from 'react';
import { Audio, Easing, Sequence, interpolate, staticFile } from 'remotion';
import type { SceneData, El } from '../engine/Engine';
import CHORDS from './chords.json';

export type SfxName =
  | 'whoosh' | 'whoosh_b' | 'whoosh_long' | 'swish' | 'pop' | 'pop_soft' | 'boing' | 'boing_small' | 'thud' | 'boom'
  | 'rumble_loop' | 'riser' | 'sparkle' | 'ding' | 'tick' | 'slide' | 'slide_down' | 'wobble' | 'step' | 'stretch' | 'zap'
  | 'air_1' | 'air_2' | 'air_3' | 'mallet' | 'chime'
  | 'bloop' | 'bloop_low' | 'card_air' | 'click' | 'click_lo';
/** 'voyage' is one long bed for a whole video; 'journey' is the older one, kept for video 001. */
export type MusicName = 'wonder' | 'tension' | 'mystery' | 'outro' | 'journey' | 'voyage';

/** Level of each effect relative to the narrator (1.0). Pure tones sit lower. */
export const SFX_GAIN: Record<SfxName, number> = {
  whoosh: 0.24, whoosh_b: 0.24, whoosh_long: 0.3, swish: 0.15, pop: 0.2, pop_soft: 0.16, boing: 0.16, boing_small: 0.13,
  thud: 0.34, boom: 0.45, rumble_loop: 0.2, riser: 0.2, sparkle: 0.17, ding: 0.13, tick: 0.07,
  slide: 0.06, slide_down: 0.06, wobble: 0.06, step: 0.12, stretch: 0.22, zap: 0.16,
  air_1: 0.22, air_2: 0.2, air_3: 0.18, mallet: 0.12, chime: 0.11,
  bloop: 0.12, bloop_low: 0.14, card_air: 0.26, click: 0.1, click_lo: 0.1,
};

/**
 * Sound families. A cue asks for a family; the mixer picks a member so that the same
 * sound never plays twice in a row and each family rotates through its variety.
 */
const FAMILY = {
  appear: ['mallet', 'bloop', 'pop_soft', 'mallet', 'bloop_low', 'pop'],
  move: ['air_1', 'air_2', 'air_3'],
  fast: ['whoosh', 'whoosh_b'],
  reveal: ['chime'],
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
  card: ['card_air'],
  rumble: ['rumble_loop'],
} as const satisfies Record<string, readonly SfxName[]>;
type Family = keyof typeof FAMILY;
/** Important sounds that always play; everything else obeys spacing and the per-scene budget. */
const ALWAYS: Family[] = ['impact', 'big', 'card', 'rumble', 'stretch'];
/** Families that may repeat quickly (footsteps, counter ticks). */
const RHYTHM: Family[] = ['step', 'tick'];
const MIN_GAP_SEC = 1.2;
const SCENE_BUDGET = 3;

/**
 * Sounds that are a clear note play in the key of the music (creator's review, 25 Dec 2026: "multiple parts of the
 * music one over each other"): one file per note of the scale, and the mixer picks a note of the chord the bed is
 * playing at that moment. chords.json is written by tools/sound/make_sounds.py together with the beds.
 */
const TUNED: SfxName[] = ['mallet', 'chime'];
const chordNote = (bed: MusicName | undefined, sec: number, turn: number): number => {
  const b = bed && (CHORDS as unknown as Record<string, { seg: number; chords: number[][] }>)[bed];
  if (!b) return 0;
  const n = b.chords.length;
  const at = (sec / b.seg) % n;
  const i = Math.floor(at);
  const now = b.chords[i];
  const next = b.chords[(i + 1) % n];
  // the note rings for about a second: near a chord change take a note that both chords share
  const left = (1 - (at - i)) * b.seg;
  const both = now.filter((p) => next.includes(p));
  const pool = left > 1.2 ? now : both.length ? both : next;
  return pool[turn % pool.length];
};

/** Music level while the narrator talks, and in pauses. */
const MUSIC_UNDER_VOICE = 0.11;
const MUSIC_IN_GAPS = 0.27;
/** Seconds for a change of bed (first half: the old one fades out, second half: the new one fades in), and of the whole-video fade in / fade out. */
export const MUSIC_CHANGE_SEC = 6;
export const MUSIC_FADE_IN_SEC = 4;
export const MUSIC_FADE_OUT_SEC = 9;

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
/**
 * Creator's review (25 Dec 2026): the music must not jump up the moment the narrator stops. It stays low for a
 * breath, rises slowly, and is already back down when the voice returns.
 */
const SWELL_HOLD_SEC = 0.7;
const SWELL_RISE_SEC = 2.4;
const SWELL_SETTLE_SEC = 1.3;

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
  const hold = SWELL_HOLD_SEC * fps;
  const rise = SWELL_RISE_SEC * fps;
  const settle = SWELL_SETTLE_SEC * fps;
  const soft = (x: number) => { const c = Math.max(0, Math.min(1, x)); return (1 - Math.cos(Math.PI * c)) / 2; };
  return (frame: number) => {
    // open = how far the music may rise at this moment; the pause before and after each stretch of speech limits it
    let open = 1;
    for (const [a, b] of spans) {
      if (frame >= a && frame <= b) return 1;
      open *= frame > b ? soft((frame - b - hold) / rise) : soft((a - frame) / settle);
    }
    return 1 - open;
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
  // music (creator's rule, 24 Dec 2026: never an abrupt end or restart): chapters that share a bed are one
  // unbroken run; at a change of bed the old one fades out completely before the new one
  // fades in, around the chapter card, so two beds never play over each other (25 Dec 2026); every bed
  // plays on the video's own clock (so a chapter render starts mid-bed, exactly as in the full video);
  // the music fades in at the very start and fades out over the last seconds of the video
  const chapters = [...new Set(slots.map((s) => s.chapter))];
  const runs: { name: MusicName; from: number; to: number }[] = [];
  for (const c of chapters) {
    const name = music[c];
    const from = slots.find((s) => s.chapter === c)!.from;
    if (!name) continue;
    const last = runs[runs.length - 1];
    if (last && last.name === name) continue;
    if (last) last.to = from;
    runs.push({ name, from, to: total });
  }
  const XF = Math.round(MUSIC_CHANGE_SEC * fps);
  const bedAt = (f: number) => [...runs].reverse().find((r) => f >= r.from)?.name;
  const fadeIn = Math.round(MUSIC_FADE_IN_SEC * fps);
  const fadeOut = Math.round(MUSIC_FADE_OUT_SEC * fps);
  return (
    <>
      {runs.map((run, i) => {
        const from = i === 0 ? 0 : run.from;
        const to = i === runs.length - 1 ? total : run.to;
        if (to <= from) return null;
        return (
          // loopVolumeCurveBehavior="extend": the volume curve keeps counting frames across loops (Remotion's
          // default restarts it on every loop, which dipped the bed to silence every 168 s)
          // the Sequence starts at the video's frame 0 (silent until the run begins), so the bed loops on the
          // video's own clock and a chapter render hears exactly what the full video plays at that moment
          <Sequence key={'m' + i} from={0} durationInFrames={R(to)} name={'music ' + run.name}>
            <Audio loop loopVolumeCurveBehavior="extend" src={staticFile(`music/${run.name}.wav`)} volume={(fr) => {
              const f = fr / k; // video frame
              if (f < from) return 0;
              const cl = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
              // out before the change, in after it: never two beds at once
              const xin = i === 0 ? 1 : Easing.inOut(Easing.sin)(interpolate(f, [from, from + XF / 2], [0, 1], cl));
              const xout = i === runs.length - 1 ? 1 : Easing.inOut(Easing.sin)(interpolate(f, [to - XF / 2, to], [1, 0], cl));
              // whole-video fade in and fade out (eased)
              const edge = Easing.inOut(Easing.sin)(interpolate(f, [0, fadeIn], [0, 1], cl)) * Easing.inOut(Easing.sin)(interpolate(f, [total - fadeOut, total], [1, 0], cl));
              const v = talk(f);
              // moves evenly in loudness (decibels), not in amplitude, so the start of the rise isn't a jump
              return xin * xout * edge * MUSIC_IN_GAPS * (MUSIC_UNDER_VOICE / MUSIC_IN_GAPS) ** v;
            }} />
          </Sequence>
        );
      })}
      {cues.map((c, i) => {
        const g = c.gain;
        const len = c.len ?? Math.round(4.5 * fps);
        const file = TUNED.includes(c.sfx) ? `${c.sfx}_n${chordNote(bedAt(c.frame), c.frame / fps, i)}` : c.sfx;
        return (
          <Sequence key={'s' + i} from={R(c.frame)} durationInFrames={R(len)} name={c.sfx}>
            <Audio src={staticFile(`sfx/${file}.wav`)} loop={c.sfx === 'rumble_loop'} loopVolumeCurveBehavior="extend" volume={(fr) => {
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
