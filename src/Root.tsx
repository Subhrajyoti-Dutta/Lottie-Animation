import React from 'react';
import { Composition } from 'remotion';
import '@fontsource/fredoka/600.css';
import '@fontsource/inter/400.css';
import '@fontsource/inter/500.css';
import '@fontsource/inter/600.css';
import { BlackHole001, FPS, totalFrames } from '../videos/001-black-hole-fall/Video';

export const RemotionRoot: React.FC = () => (
  <Composition id="BlackHole001" component={BlackHole001} durationInFrames={totalFrames()} fps={FPS} width={1920} height={1080} />
);
