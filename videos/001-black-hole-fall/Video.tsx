// Video 001: scenes.json (visuals) + narration/timing.json (from tools/narrate).
// Subtitles are NOT burned in; upload narrate's subtitles.srt separately.
import React from 'react';
import { AbsoluteFill, Audio, Sequence, interpolate, staticFile } from 'remotion';
import { BASE_FPS, useBaseFrame, useK, toReal } from '../../shared/engine/time';
import { Scene, SceneData, continuity, camera, sceneLens, OVERLAP_FRAMES as XF } from '../../shared/engine/Engine';
import { Background } from '../../shared/engine/primitives';
import { MorphBridge, planTransition, EXIT_STAGGER, ENTER_STAGGER, T_LEN, T_MORPH_END } from '../../shared/engine/transitions';
import { ChapterCard } from '../../shared/engine/ChapterCard';
import { SoundLayer, MusicName, Cue } from '../../shared/audio/SoundLayer';
import scenes from './scenes.json';
import timing from './narration/timing.json';

/** Base clock: every frame number in this file is a 30 fps frame (see shared/engine/time.ts). */
export const FPS = BASE_FPS;
/** Frame rates a composition may run at (30 = drafts, 60 = finals). */
export const FINAL_FPS = 60;

type Para = { scene: string; start: number; end: number; chapter: number };
type Chap = { title: string; start: number; end: number };
const T = timing as unknown as { duration: number; paragraphs: Para[]; chapters: Chap[] };

/**
 * Scene k runs from the end of paragraph k-1's speech to the end of its own,
 * so the pause before a chapter sits at the start of that chapter's first
 * scene, where the chapter card plays.
 */
export const layout = () => {
  const P = T.paragraphs;
  const f = (s: number) => Math.round(s * FPS);
  return P.map((p, i) => {
    const from = i === 0 ? 0 : f(P[i - 1].end);
    const to = i === P.length - 1 ? f(T.duration) : f(p.end);
    const first = i === 0 || P[i - 1].chapter !== p.chapter;
    return { id: p.scene, from, len: to - from, chapter: p.chapter, firstOfChapter: first, speechAt: f(p.start) - from };
  });
};
/** Frames the chapter card covers before the scene starts. */
const cardLen = (speechAt: number) => Math.max(45, speechAt) + 4;

export const totalFrames = (fps: number = FPS) => Math.round(T.duration * fps);

/** Music: one long seamless bed for the whole video (creator's note, 24 Dec 2026: the per-chapter beds ended
 * and restarted abruptly). It fades in at the start and out at the end (shared/audio/SoundLayer.tsx). */
const MUSIC: Record<number, MusicName> = Object.fromEntries(T.chapters.map((_, i) => [i, 'journey' as MusicName]));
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
    return <Background t={t} stars={d.bg === 'space'} lens={sceneLens(d, p)} lensX={d.lensAt?.[0]} lensY={d.lensAt?.[1]} />;
  };
  const into = frame - L[i].from;
  const k = interpolate(into, [0, XF], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return (
    <AbsoluteFill>
      {i > 0 && k < 1 && bgAt(i - 1, frame)}
      <AbsoluteFill style={{ opacity: i > 0 ? k : 1 }}>{bgAt(i, frame)}</AbsoluteFill>
    </AbsoluteFill>
  );
};

/** Everything under one slow camera that runs on the video's clock (no jumps at cuts). */
const CameraRig: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const frame = useBaseFrame();
  return <AbsoluteFill style={{ transform: camera(frame / FPS), transformOrigin: '50% 45%' }}>{children}</AbsoluteFill>;
};

export const BlackHole001: React.FC = () => {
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
        const exitDelay = cur.els.map((e, k) => (c.carryOut[k] || k === pout?.anchorOut ? 0 : Math.min(9, EXIT_STAGGER * n++)));
        // arriving pieces wait for the old ones to clear (and for the morph to land), then come one by one
        let m = 0;
        const base = prev ? (pin.anchorIn >= 0 ? T_MORPH_END - 10 : 22) : 0;
        const enterDelay = cur.els.map((e, k) => ((e.at ?? 0) <= 0.01 && !c.carryIn[k] && k !== pin.anchorIn && prev ? base + Math.min(24, ENTER_STAGGER * m++) : 0));
        // inside a chapter each scene stays on into the next while its pieces leave
        const seqLen = l.len + (nextInChapter ? T_LEN : 0);
        return (
          <React.Fragment key={l.id}>
            {/* the older scene sits ABOVE the newer one: during the overlap it only holds its fading, leaving
                pieces, which must not be covered at once by a carried panel or telescope shade in the new scene
                (creator's note 24 Dec 2026: at 10:06 the pieces looked as if they went behind a grey curtain) */}
            <Sequence from={R(l.from)} durationInFrames={R(l.from + seqLen) - R(l.from)} name={l.id} style={{ zIndex: 2 * (L.length - i) + 2 }}>
              <Scene data={cur} durationInFrames={seqLen} len={l.len} t0={l.from / FPS} startAt={startAtOf(l)}
                carryIn={c.carryIn} carryOut={c.carryOut} morph={c.morph} ownBg={false} ownCamera={false}
                enterDelay={enterDelay} exitDelay={exitDelay} anchorIn={pin.anchorIn} anchorOut={pout?.anchorOut ?? -1} layer="above" />
            </Sequence>
            {nextInChapter && (
              // leaving pieces that sat under a carried piece go under the next scene
              <Sequence from={R(l.from)} durationInFrames={R(l.from + seqLen) - R(l.from)} name={l.id + ' (under next)'} style={{ zIndex: 2 * (L.length - i) - 1 }}>
                <Scene data={cur} durationInFrames={seqLen} len={l.len} t0={l.from / FPS} startAt={startAtOf(l)}
                  carryIn={c.carryIn} carryOut={c.carryOut} morph={c.morph} ownBg={false} ownCamera={false}
                  enterDelay={enterDelay} exitDelay={exitDelay} anchorIn={pin.anchorIn} anchorOut={pout?.anchorOut ?? -1} layer="below" />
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
            <ChapterCard title={c.title} cardFrames={i === 0 ? 0 : Math.max(45, first.speechAt)} />
          </Sequence>
        );
      })}
      <SoundLayer scenes={scenes as SceneData[]} slots={L.map((l) => ({ ...l, startAt: l.firstOfChapter && l.chapter > 0 ? cardLen(l.speechAt) : 0 }))}
        timing={T as any} fps={FPS} total={totalFrames()} music={MUSIC} cardCues={cardCues(L)} k={K} />
      <Audio src={staticFile('001/narration.wav')} />
    </AbsoluteFill>
  );
};

/** Frame ranges of each chapter, for per-chapter draft renders. */
export const chapterRanges = () => {
  const L = layout();
  return T.chapters.map((c, i) => {
    const from = L.find((l) => l.chapter === i)!.from;
    const next = L.find((l) => l.chapter === i + 1);
    return { index: i + 1, title: c.title, from, len: (next ? next.from : totalFrames()) - from };
  });
};

/** One chapter of the video, starting at frame 0. */
export const BlackHole001Chapter: React.FC<{ from: number }> = ({ from }) => {
  const K = useK();
  return (
    <Sequence from={-toReal(from, K)}>
      <BlackHole001 />
    </Sequence>
  );
};
