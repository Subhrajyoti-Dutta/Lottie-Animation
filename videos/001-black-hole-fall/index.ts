// Video 001 in the shared video interface (its own Video.tsx stays the approved original).
import { BlackHole001, BlackHole001Chapter, chapterRanges, totalFrames, layout } from './Video';
import React from 'react';
import { Sequence } from 'remotion';
import { useK, toReal } from '../../shared/engine/time';
import type { BuiltVideo, Thumb } from '../../shared/engine/VideoTemplate';
import thumbs from './thumbs.json';

const frameOf = (scene: string, p = 0.6) => {
  const l = layout().find((x) => x.id === scene);
  return l ? Math.round(l.from + l.len * p) : 0;
};
const At: React.FC<{ frame: number }> = ({ frame }) => {
  const K = useK();
  return React.createElement(Sequence, { from: -toReal(frame, K) }, React.createElement(BlackHole001));
};
export const video: BuiltVideo = {
  id: '001', Full: BlackHole001, Chapter: BlackHole001Chapter, chapterRanges, totalFrames, At, frameOf, thumbs: thumbs as Thumb[],
};
