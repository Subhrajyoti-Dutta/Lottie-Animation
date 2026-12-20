// Video 001: scenes.json (visuals) + narration/timing.json (from tools/narrate).
// Subtitles are NOT burned in; upload narrate's subtitles.srt separately.
import React from 'react';
import { AbsoluteFill, Audio, Sequence, staticFile } from 'remotion';
import { Scene, SceneData, continuity } from '../../shared/engine/Engine';
import { ChapterCard } from '../../shared/engine/ChapterCard';
import { SoundLayer, MusicName, Cue } from '../../shared/audio/SoundLayer';
import scenes from './scenes.json';
import timing from './narration/timing.json';

export const FPS = 30;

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

export const totalFrames = () => Math.round(T.duration * FPS);

/** Music bed per chapter (index from 0): mood follows the story. */
const MUSIC: Record<number, MusicName> = {
  0: 'mystery', 1: 'wonder', 2: 'wonder', 3: 'tension', 4: 'tension', 5: 'tension', 6: 'mystery', 7: 'mystery', 8: 'wonder', 9: 'outro',
};
/** Chapter cards: one soft pad swell as the card arrives. */
const cardCues = (L: ReturnType<typeof layout>): Cue[] =>
  T.chapters.flatMap((_, i) => {
    if (i === 0) return [];
    const first = L.find((l) => l.chapter === i)!;
    return [{ frame: first.from, fam: 'card', scene: 'card' + i }] as Cue[];
  });

export const BlackHole001: React.FC = () => {
  const L = layout();
  const byId = Object.fromEntries((scenes as SceneData[]).map((s) => [s.id, s]));
  return (
    <AbsoluteFill style={{ backgroundColor: '#0F1630' }}>
      {L.map((l, i) => {
        const cur = byId[l.id] ?? { id: l.id, els: [] };
        // carry-over only inside a chapter; a chapter card always starts fresh
        const prev = i > 0 && !l.firstOfChapter ? byId[L[i - 1].id] : undefined;
        const next = i + 1 < L.length && !L[i + 1].firstOfChapter ? byId[L[i + 1].id] : undefined;
        const c = continuity(prev, cur, next);
        return (
          <Sequence key={l.id} from={l.from} durationInFrames={l.len} name={l.id}>
            <Scene data={cur} durationInFrames={l.len} startAt={l.firstOfChapter && l.chapter > 0 ? cardLen(l.speechAt) : 0} carryIn={c.carryIn} carryOut={c.carryOut} />
          </Sequence>
        );
      })}
      {T.chapters.map((c, i) => {
        const first = L.find((l) => l.chapter === i)!;
        const end = i + 1 < T.chapters.length ? L.find((l) => l.chapter === i + 1)!.from : totalFrames();
        return (
          <Sequence key={'c' + i} from={first.from} durationInFrames={end - first.from} name={'chapter ' + (i + 1)}>
            <ChapterCard title={c.title} cardFrames={i === 0 ? 0 : Math.max(45, first.speechAt)} />
          </Sequence>
        );
      })}
      <SoundLayer scenes={scenes as SceneData[]} slots={L.map((l) => ({ ...l, startAt: l.firstOfChapter && l.chapter > 0 ? cardLen(l.speechAt) : 0 }))}
        timing={T as any} fps={FPS} total={totalFrames()} music={MUSIC} cardCues={cardCues(L)} />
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
export const BlackHole001Chapter: React.FC<{ from: number }> = ({ from }) => (
  <Sequence from={-from}>
    <BlackHole001 />
  </Sequence>
);
