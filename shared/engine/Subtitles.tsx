// Sentence-level subtitles (word-level comes with the whisperX step later).
import React from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import { C } from '../brand/palette';

export type Sub = { start: number; end: number; text: string };

export const Subtitles: React.FC<{ subs: Sub[] }> = ({ subs }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const s = subs.find((x) => t >= x.start && t < x.end + 0.2);
  if (!s) return null;
  return (
    <div style={{ position: 'absolute', left: 260, right: 260, bottom: 56, textAlign: 'center' }}>
      <span style={{
        fontFamily: 'Inter', fontWeight: 600, fontSize: 38, lineHeight: 1.45, color: C.paper,
        background: 'rgba(7,11,28,0.78)', padding: '6px 16px', borderRadius: 12,
        boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone',
      }}>{s.text}</span>
    </div>
  );
};
