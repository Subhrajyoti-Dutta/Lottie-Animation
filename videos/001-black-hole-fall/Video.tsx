// Video 001 rough cut: scenes.json (visuals) + narration/timing.json (audio timing).
import React from 'react';
import { AbsoluteFill, Audio, Sequence, staticFile } from 'remotion';
import { Scene, SceneData } from '../../shared/engine/Engine';
import { Subtitles, Sub } from '../../shared/engine/Subtitles';
import scenes from './scenes.json';
import timing from './narration/timing.json';

export const FPS = 30;

type T = { id: string; duration: number; subs: Sub[] };
const T = timing as T[];

/** Scene start frames and lengths, from the narration timing. */
export const layout = () => {
  let f = 0;
  return T.map((x) => {
    const len = Math.round(x.duration * FPS);
    const o = { id: x.id, from: f, len, subs: x.subs.map((s) => ({ ...s, start: s.start + f / FPS, end: s.end + f / FPS })) };
    f += len;
    return o;
  });
};
export const totalFrames = () => layout().reduce((a, b) => a + b.len, 0);

export const BlackHole001: React.FC<{ only?: string }> = () => {
  const L = layout();
  const byId = Object.fromEntries((scenes as SceneData[]).map((s) => [s.id, s]));
  const subs = L.flatMap((l) => l.subs);
  return (
    <AbsoluteFill style={{ backgroundColor: '#0F1630' }}>
      {L.map((l) => (
        <Sequence key={l.id} from={l.from} durationInFrames={l.len} name={l.id}>
          <Scene data={byId[l.id] ?? { id: l.id, els: [] }} durationInFrames={l.len} />
        </Sequence>
      ))}
      <Audio src={staticFile('001/narration.wav')} />
      <Subtitles subs={subs} />
    </AbsoluteFill>
  );
};
