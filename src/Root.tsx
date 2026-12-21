import React from 'react';
import { Composition } from 'remotion';
import '@fontsource/fredoka/600.css';
import '@fontsource/inter/400.css';
import '@fontsource/inter/500.css';
import '@fontsource/inter/600.css';
import { Scaled } from '../shared/engine/Draft';
import { BASE_FPS } from '../shared/engine/time';
import { Thumbnail } from '../shared/engine/Thumbnail';
import { CastMotionPreview, PREVIEW_SECONDS } from '../shared/previews/CastMotionPreview';
// The video being worked on. tools/video/select.sh NNN writes this file (one video per bundle,
// so one video's half-finished props can never break another video's render).
import { video } from './active.generated';
// 001 keeps its original ids (BlackHole001, -chKK, -60, -60-chKK) so its own scripts keep working.
import { BlackHole001, BlackHole001Chapter, chapterRanges as bh001Chapters, totalFrames as bh001Frames } from '../videos/001-black-hole-fall/Video';

// Ids (NNN = video number):
//   VNNN            full video, 1920x1080, 30 fps
//   VNNN-chKK       one chapter, 854x480, 30 fps (drafts)
//   VNNN-60         full video, 1080p60 (final); 8K60 = the same with --scale=4
//   VNNN-60-chKK    one chapter at 1080p60 (finals are rendered per chapter, then joined)
//   VNNN-thumbK     1280x720 thumbnail stills from thumbs.json
const DRAFT = { width: 854, height: 480 };
const FINAL_FPS = 60;
const K = FINAL_FPS / BASE_FPS;
const pad = (n: number) => String(n).padStart(2, '0');
const V = 'V' + video.id;

export const RemotionRoot: React.FC = () => {
  const { Full, Chapter } = video;
  return (
    <>
      <Composition id="CastMotionPreview" component={() => <Scaled><CastMotionPreview /></Scaled>}
        durationInFrames={PREVIEW_SECONDS * BASE_FPS} fps={BASE_FPS} {...DRAFT} />
      <Composition id="BlackHole001" component={() => <Scaled><BlackHole001 /></Scaled>}
        durationInFrames={bh001Frames()} fps={BASE_FPS} width={1920} height={1080} />
      {bh001Chapters().map((c) => (
        <Composition key={'bh' + c.index} id={`BlackHole001-ch${pad(c.index)}`}
          component={() => <Scaled><BlackHole001Chapter from={c.from} /></Scaled>}
          durationInFrames={c.len} fps={BASE_FPS} {...DRAFT} />
      ))}
      <Composition id="BlackHole001-60" component={() => <Scaled><BlackHole001 /></Scaled>}
        durationInFrames={bh001Frames() * K} fps={FINAL_FPS} width={1920} height={1080} />
      {bh001Chapters().map((c) => (
        <Composition key={'bhf' + c.index} id={`BlackHole001-60-ch${pad(c.index)}`}
          component={() => <Scaled><BlackHole001Chapter from={c.from} /></Scaled>}
          durationInFrames={c.len * K} fps={FINAL_FPS} width={1920} height={1080} />
      ))}
      <Composition id={V} component={() => <Scaled><Full /></Scaled>}
        durationInFrames={video.totalFrames()} fps={BASE_FPS} width={1920} height={1080} />
      {video.chapterRanges().map((c) => (
        <Composition key={c.index} id={`${V}-ch${pad(c.index)}`}
          component={() => <Scaled><Chapter from={c.from} /></Scaled>}
          durationInFrames={c.len} fps={BASE_FPS} {...DRAFT} />
      ))}
      <Composition id={`${V}-60`} component={() => <Scaled><Full /></Scaled>}
        durationInFrames={video.totalFrames() * K} fps={FINAL_FPS} width={1920} height={1080} />
      {video.chapterRanges().map((c) => (
        <Composition key={'f' + c.index} id={`${V}-60-ch${pad(c.index)}`}
          component={() => <Scaled><Chapter from={c.from} /></Scaled>}
          durationInFrames={c.len * K} fps={FINAL_FPS} width={1920} height={1080} />
      ))}
      {video.thumbs.map((t, i) => (
        <Composition key={'t' + i} id={`${V}-thumb${i + 1}`}
          component={() => <Scaled><Thumbnail video={video} thumb={t} /></Scaled>}
          durationInFrames={1} fps={BASE_FPS} width={1280} height={720} />
      ))}
    </>
  );
};
