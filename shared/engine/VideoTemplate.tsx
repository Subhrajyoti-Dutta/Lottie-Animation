// Shared video template: the 001 video structure (one background and camera on the video's clock,
// scenes with carry-overs and shape morphs, chapter cards, sound layer, narration) for any video.
// A video folder only provides scenes.json, narration/timing.json, a music plan and its own props.
// Subtitles are NOT burned in; upload narrate's subtitles.srt separately.
import React from 'react';
import { AbsoluteFill, Audio, Easing, Sequence, interpolate, staticFile } from 'remotion';
import { BASE_FPS, useBaseFrame, useK, toReal } from './time';
import { Scene, SceneData, continuity, camera, sceneLens, OVERLAP_FRAMES as XF } from './Engine';
import { Background } from './primitives';
import { GroundContext, GroundPlane } from './ground';
import { MorphBridge, planTransition, EXIT_STAGGER, ENTER_STAGGER, T_LEN, T_MORPH_END } from './transitions';
import { ChapterCard } from './ChapterCard';
import { SoundLayer, MusicName, Cue } from '../audio/SoundLayer';

export const FPS = BASE_FPS;
export const FINAL_FPS = 60;
/** Seconds a chapter's last picture stays after its last word (0.6 s still there + 0.6 s fading out). */
export const CHAPTER_TAIL_SEC = 1.2;

type Para = { scene: string; start: number; end: number; chapter: number };
type Chap = { title: string; start: number; end: number };
export type Timing = { duration: number; paragraphs: Para[]; chapters: Chap[] };
export type Thumb = { scene: string; p?: number; title: string; sub?: string; color?: string; titleY?: number;
  /** poster mode: draw these elements (scene element format) instead of a video frame */
  els?: Record<string, any>[]; bg?: 'space' | 'grid' };
export type VideoConfig = {
  /** three digits, e.g. '002' */
  id: string;
  scenes: SceneData[];
  timing: Timing;
  /** music bed per chapter index (from 0); missing chapters use 'wonder' */
  music?: Record<number, MusicName>;
  /** narration file under public/, default '<id>/narration.wav' */
  narration?: string;
  thumbs?: Thumb[];
  /** false: no drawn ground (default: real ground, see ground.tsx) */
  ground?: boolean;
};

export type BuiltVideo = {
  id: string;
  Full: React.FC;
  Chapter: React.FC<{ from: number }>;
  chapterRanges: () => { index: number; title: string; from: number; len: number }[];
  totalFrames: (fps?: number) => number;
  /** a still of one scene moment (thumbnail background) */
  At: React.FC<{ frame: number }>;
  frameOf: (scene: string, p?: number) => number;
  thumbs: Thumb[];
};

export const makeVideo = (cfg: VideoConfig): BuiltVideo => {
const scenes = cfg.scenes;
const GROUND = cfg.ground !== false;
const T = cfg.timing as unknown as { duration: number; paragraphs: Para[]; chapters: Chap[] };
const MUSIC: Record<number, MusicName> = Object.fromEntries(T.chapters.map((_, i) => [i, cfg.music?.[i] ?? (i === T.chapters.length - 1 ? 'outro' : 'wonder')]));
const NARRATION = cfg.narration ?? `${cfg.id}/narration.wav`;


/**
 * Scene k runs from the end of paragraph k-1's speech to the end of its own,
 * so the pause before a chapter sits at the start of that chapter's first
 * scene, where the chapter card plays.
 * The last scene of a chapter stays a little longer than its words (chapterTail): the picture holds for about half a
 * second, fades, and only then does the next heading appear (creator's review, 25 Dec 2026).
 * tools/scenekit/scenekit.py (chapter_tail) computes the same number: keep the two the same.
 */
const chapterTail = (P: Para[], i: number) => {
  if (i < 0 || i >= P.length - 1 || P[i + 1].chapter === P[i].chapter) return 0;
  return Math.max(0, Math.min(CHAPTER_TAIL_SEC, P[i + 1].start - P[i].end - 2.5)); // never at the cost of the card itself
};
const layout = () => {
  const P = T.paragraphs;
  const f = (s: number) => Math.round(s * FPS);
  return P.map((p, i) => {
    const from = i === 0 ? 0 : f(P[i - 1].end + chapterTail(P, i - 1));
    const to = i === P.length - 1 ? f(T.duration) : f(p.end + chapterTail(P, i));
    const first = i === 0 || P[i - 1].chapter !== p.chapter;
    return { id: p.scene, from, len: to - from, chapter: p.chapter, firstOfChapter: first, speechAt: f(p.start) - from };
  });
};
/** Frames the chapter card covers before the scene starts. */
const cardLen = (speechAt: number) => Math.max(45, speechAt) + 4;

const totalFrames = (fps: number = FPS) => Math.round(T.duration * fps);

/** Chapter cards: one soft pad swell as the card arrives. */
const cardCues = (L: ReturnType<typeof layout>): Cue[] =>
  T.chapters.flatMap((_, i) => {
    if (i === 0) return [];
    const first = L.find((l) => l.chapter === i)!;
    return [{ frame: first.from, fam: 'card', scene: 'card' + i }] as Cue[];
  });

const byId = Object.fromEntries((scenes as SceneData[]).map((s) => [s.id, s]));
const startAtOf = (l: ReturnType<typeof layout>[number]) => (l.firstOfChapter && l.chapter > 0 ? cardLen(l.speechAt) : 0);

/**
 * One background for the whole video, on the video's own clock, so stars and glows never
 * restart at a scene change. When the look changes (grid <-> space, lens on/off) the new
 * look fades in over the old one.
 */
const BackgroundTrack: React.FC<{ L: ReturnType<typeof layout> }> = ({ L }) => {
  const frame = useBaseFrame();
  const t = frame / FPS;
  let i = L.findIndex((l) => frame >= l.from && frame < l.from + l.len);
  if (i < 0) i = L.length - 1;
  const bgAt = (k: number, f: number) => {
    const l = L[k];
    const d = byId[l.id] ?? { id: l.id, els: [] };
    const s = startAtOf(l);
    const p = Math.max(0, Math.min(1, (f - l.from - s) / Math.max(1, l.len - s - 1)));
    return <Background t={t} stars={d.bg === 'space'} lens={sceneLens(d, p)} lensX={d.lensAt?.[0]} lensY={d.lensAt?.[1]} waves={!GROUND} />;
  };
  const hasFloor = (n: number) => (byId[L[n]?.id]?.floor === false ? 0 : 1);
  const into = frame - L[i].from;
  const k = interpolate(into, [0, XF], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return (
    <AbsoluteFill>
      {i > 0 && k < 1 && bgAt(i - 1, frame)}
      <AbsoluteFill style={{ opacity: i > 0 ? k : 1 }}>{bgAt(i, frame)}</AbsoluteFill>
      {GROUND && (() => {
        // the ground slides up from below, or back down, when the next scene has another kind of ground
        const a = i > 0 ? hasFloor(i - 1) : hasFloor(i);
        const g = interpolate(into, [0, 26], [a, hasFloor(i)], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic) });
        return g > 0 && <AbsoluteFill style={{ transform: `translateY(${((1 - g) * 230).toFixed(1)}px)` }}><GroundPlane /></AbsoluteFill>;
      })()}
    </AbsoluteFill>
  );
};

/** Everything under one slow camera that runs on the video's clock (no jumps at cuts). */
const CameraRig: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const frame = useBaseFrame();
  return <AbsoluteFill style={{ transform: camera(frame / FPS), transformOrigin: '50% 45%' }}>{children}</AbsoluteFill>;
};

const Full: React.FC = () => {
  const L = layout();
  const K = useK();
  const R = (x: number) => toReal(x, K);
  return (
    <AbsoluteFill style={{ backgroundColor: '#0F1630', overflow: 'hidden' }}>
     <CameraRig>
      <BackgroundTrack L={L} />
      {L.map((l, i) => {
        const cur = byId[l.id] ?? { id: l.id, els: [] };
        // carry-over only inside a chapter; a chapter card always starts fresh
        const prev = i > 0 && !l.firstOfChapter ? byId[L[i - 1].id] : undefined;
        const nextInChapter = i + 1 < L.length && !L[i + 1].firstOfChapter;
        const next = nextInChapter ? byId[L[i + 1].id] : undefined;
        const pl = prev ? L[i - 1] : undefined;
        const prevTiming = pl ? { t0: (pl.from + startAtOf(pl)) / FPS, sec: (pl.len - startAtOf(pl)) / FPS } : undefined;
        const c = continuity(prev, cur, next, prevTiming);
        const cPrev = prev ? continuity(i > 1 && !L[i - 1].firstOfChapter ? byId[L[i - 2].id] : undefined, prev, cur) : undefined;
        // how this scene arrives (plan in) and how it leaves (plan out)
        const pin = planTransition(prev, cur, c.carryIn, cPrev?.carryOut ?? []);
        const pout = next ? planTransition(cur, next, continuity(cur, next, undefined).carryIn, c.carryOut) : undefined;
        // leaving pieces go one by one, in reading order
        let n = 0;
        // (what the cast stands on, isGround, goes last: nobody is ever left hanging in the air)
        const exitDelay = cur.els.map((e, k) => (c.carryOut[k] || k === pout?.anchorOut ? 0 : e.isGround ? 24 : Math.min(9, EXIT_STAGGER * n++)));
        // arriving pieces wait for the old ones to clear (and for the morph to land), then come one by one
        let m = 0;
        const base = prev ? (pin.anchorIn >= 0 ? T_MORPH_END - 10 : 22) : 0;
        const enterDelay = cur.els.map((e, k) => ((e.at ?? 0) <= 0.01 && !c.carryIn[k] && k !== pin.anchorIn && prev ? base + Math.min(24, ENTER_STAGGER * m++) : 0));
        // inside a chapter each scene stays on into the next while its pieces leave
        const seqLen = l.len + (nextInChapter ? T_LEN : 0);
        const ground = GROUND ? { floor: cur.floor !== false } : null;
        return (
          <React.Fragment key={l.id}>
            {/* the older scene sits ABOVE the newer one: during the overlap it only holds its fading, leaving
                pieces, which must not be covered at once by a carried panel or veil in the new scene (011 QA) */}
            <Sequence from={R(l.from)} durationInFrames={R(l.from + seqLen) - R(l.from)} name={l.id} style={{ zIndex: 2 * (L.length - i) + 2 }}>
              <GroundContext.Provider value={ground}><Scene data={cur} durationInFrames={seqLen} len={l.len} t0={l.from / FPS} startAt={startAtOf(l)}
                carryIn={c.carryIn} carryOut={c.carryOut} morph={c.morph} ownBg={false} ownCamera={false}
                enterDelay={enterDelay} exitDelay={exitDelay} anchorIn={pin.anchorIn} anchorOut={pout?.anchorOut ?? -1} layer="above" /></GroundContext.Provider>
            </Sequence>
            {cur.els.some((e) => e.backdrop) && (
              // its full-frame place, under everything that is still leaving from the scene before
              <Sequence from={R(l.from)} durationInFrames={R(l.from + seqLen) - R(l.from)} name={l.id + ' (place)'} style={{ zIndex: 2 * (L.length - i) }}>
                <GroundContext.Provider value={ground}><Scene data={cur} durationInFrames={seqLen} len={l.len} t0={l.from / FPS} startAt={startAtOf(l)}
                  carryIn={c.carryIn} carryOut={c.carryOut} morph={c.morph} ownBg={false} ownCamera={false}
                  enterDelay={enterDelay} exitDelay={exitDelay} layer="back" /></GroundContext.Provider>
              </Sequence>
            )}
            {nextInChapter && (
              // leaving pieces that sat under a carried piece go under the next scene (011 QA)
              <Sequence from={R(l.from)} durationInFrames={R(l.from + seqLen) - R(l.from)} name={l.id + ' (under next)'} style={{ zIndex: 2 * (L.length - i) - 1 }}>
                <GroundContext.Provider value={ground}><Scene data={cur} durationInFrames={seqLen} len={l.len} t0={l.from / FPS} startAt={startAtOf(l)}
                  carryIn={c.carryIn} carryOut={c.carryOut} morph={c.morph} ownBg={false} ownCamera={false}
                  enterDelay={enterDelay} exitDelay={exitDelay} anchorIn={pin.anchorIn} anchorOut={pout?.anchorOut ?? -1} layer="below" /></GroundContext.Provider>
              </Sequence>
            )}
            {pin.from && pin.to && (
              <Sequence from={R(l.from)} durationInFrames={R(l.from + T_LEN) - R(l.from)} name={'morph ' + l.id} style={{ zIndex: 2 * L.length + 4 }}>
                <MorphBridge from={pin.from} to={pin.to} />
              </Sequence>
            )}
          </React.Fragment>
        );
      })}
     </CameraRig>
      {T.chapters.map((c, i) => {
        const first = L.find((l) => l.chapter === i)!;
        const end = i + 1 < T.chapters.length ? L.find((l) => l.chapter === i + 1)!.from : totalFrames();
        return (
          <Sequence key={'c' + i} from={R(first.from)} durationInFrames={R(end) - R(first.from)} name={'chapter ' + (i + 1)}>
            <ChapterCard title={c.title} cardFrames={i === 0 ? 0 : Math.max(45, first.speechAt)} leaveAt={i + 1 < T.chapters.length ? end - first.from : undefined} />
          </Sequence>
        );
      })}
      <SoundLayer scenes={scenes as SceneData[]} slots={L.map((l) => ({ ...l, startAt: l.firstOfChapter && l.chapter > 0 ? cardLen(l.speechAt) : 0 }))}
        timing={T as any} fps={FPS} total={totalFrames()} music={MUSIC} cardCues={cardCues(L)} k={K} />
      <Audio src={staticFile(NARRATION)} />
    </AbsoluteFill>
  );
};

/** Frame ranges of each chapter, for per-chapter draft renders. */
const chapterRanges = () => {
  const L = layout();
  return T.chapters.map((c, i) => {
    const from = L.find((l) => l.chapter === i)!.from;
    const next = L.find((l) => l.chapter === i + 1);
    return { index: i + 1, title: c.title, from, len: (next ? next.from : totalFrames()) - from };
  });
};

/** One chapter of the video, starting at frame 0. */
const Chapter: React.FC<{ from: number }> = ({ from }) => {
  const K = useK();
  return (
    <Sequence from={-toReal(from, K)}>
      <Full />
    </Sequence>
  );
};

const frameOf = (scene: string, p = 0.6) => {
  const l = layout().find((x) => x.id === scene);
  if (!l) return 0;
  const s = startAtOf(l);
  return Math.round(l.from + s + (l.len - s) * p);
};
const At: React.FC<{ frame: number }> = ({ frame }) => {
  const K = useK();
  return <Sequence from={-toReal(frame, K)}><Full /></Sequence>;
};
return { id: cfg.id, Full, Chapter, chapterRanges, totalFrames, At, frameOf, thumbs: cfg.thumbs ?? [] };
};
