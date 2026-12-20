// Draws a 1920x1080 design at any output size (e.g. 854x480 drafts).
import React from 'react';
import { AbsoluteFill, useVideoConfig } from 'remotion';

export const Scaled: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { width, height } = useVideoConfig();
  const s = Math.min(width / 1920, height / 1080);
  return (
    <AbsoluteFill style={{ backgroundColor: '#0F1630', overflow: 'hidden' }}>
      <div style={{ position: 'absolute', width: 1920, height: 1080, left: (width - 1920 * s) / 2, top: (height - 1080 * s) / 2, transform: `scale(${s})`, transformOrigin: '0 0' }}>
        {children}
      </div>
    </AbsoluteFill>
  );
};
