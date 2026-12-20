import React from 'react';
import { Composition } from 'remotion';
import '@fontsource/fredoka/600.css';
import '@fontsource/inter/400.css';
import '@fontsource/inter/500.css';
import '@fontsource/inter/600.css';
import { Scaled } from '../shared/engine/Draft';
import { CastMotionPreview, PREVIEW_SECONDS } from '../shared/previews/CastMotionPreview';
import { BlackHole001, BlackHole001Chapter, FPS, chapterRanges, totalFrames } from '../videos/001-black-hole-fall/Video';

// Drafts are 854x480 at 30 fps (standing rule); designs are drawn at 1920x1080.
const DRAFT = { width: 854, height: 480 };

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="CastMotionPreview" component={() => <Scaled><CastMotionPreview /></Scaled>}
      durationInFrames={PREVIEW_SECONDS * FPS} fps={FPS} {...DRAFT} />
    <Composition id="BlackHole001" component={() => <Scaled><BlackHole001 /></Scaled>}
      durationInFrames={totalFrames()} fps={FPS} width={1920} height={1080} />
    {chapterRanges().map((c) => (
      <Composition key={c.index} id={`BlackHole001-ch${String(c.index).padStart(2, '0')}`}
        component={() => <Scaled><BlackHole001Chapter from={c.from} /></Scaled>}
        durationInFrames={c.len} fps={FPS} {...DRAFT} />
    ))}
  </>
);
