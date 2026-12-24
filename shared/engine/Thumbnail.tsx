// YouTube thumbnail (1280x720 still) in channel style: a real moment of the video (cast and props),
// slightly darkened at the bottom, with a big Fredoka title in Title Case, thick dark outline, no clutter.
import React from 'react';
import { AbsoluteFill, Sequence } from 'remotion';
import { Scene } from './Engine';
import { C, col } from '../brand/palette';
import type { BuiltVideo, Thumb } from './VideoTemplate';

// show the poster well after every entrance (24 frames) and well before the scene-end exit
const POSTER_FRAMES = 300;
const POSTER_AT = 120;

export const Thumbnail: React.FC<{ video: BuiltVideo; thumb: Thumb }> = ({ video, thumb }) => {
  const f = video.frameOf(thumb.scene, thumb.p ?? 0.6);
  const ty = thumb.titleY ?? 800;
  const stroke = (w: number) => ({ WebkitTextStroke: `${w}px ${C.deep}`, paintOrder: 'stroke fill' as any });
  return (
    <AbsoluteFill style={{ backgroundColor: C.navy }}>
      {thumb.els
        // poster mode: a hand-built scene, shown once every element has fully arrived
        ? <Sequence from={-POSTER_AT}><Scene data={{ id: 'thumb', bg: thumb.bg ?? 'space', els: thumb.els as any }} durationInFrames={POSTER_FRAMES} /></Sequence>
        : <video.At frame={f} />}
      <AbsoluteFill style={{ background: `linear-gradient(to bottom, rgba(7,11,28,0) 45%, rgba(7,11,28,0.75) 100%)` }} />
      <div style={{ position: 'absolute', left: 60, right: 60, top: ty, transform: 'translateY(-50%)', textAlign: 'center',
        fontFamily: 'Fredoka', fontWeight: 600, fontSize: 150, lineHeight: 1.0, whiteSpace: 'pre-line', color: col(thumb.color ?? 'lemon'), ...stroke(18) }}>
        {thumb.title}
        {thumb.sub && <div style={{ fontSize: 70, color: C.paper, marginTop: 14, ...stroke(12) }}>{thumb.sub}</div>}
      </div>
    </AbsoluteFill>
  );
};
