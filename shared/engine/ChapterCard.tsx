// Chapter title card that morphs into a small corner label for the rest of
// the chapter (a morph, not a crossfade).
import React from 'react';
import { interpolate, useCurrentFrame, Easing } from 'remotion';
import { C } from '../brand/palette';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

/** "3. Choose Your Black Hole" -> ["Chapter 3", "Choose Your Black Hole"] */
const split = (t: string) => {
  const m = t.match(/^(\d+)\.\s*(.*)$/);
  return m ? [`Chapter ${m[1]}`, m[2]] : ['', t];
};

export const ChapterCard: React.FC<{ title: string; cardFrames: number }> = ({ title, cardFrames }) => {
  const f = useCurrentFrame();
  const [num, name] = split(title);
  // 0 = full card, 1 = corner label
  const m = cardFrames === 0 ? 1 : interpolate(f, [cardFrames - 14, cardFrames + 4], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const inK = cardFrames === 0 ? 1 : interpolate(f, [0, 14], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
    const x = interpolate(m, [0, 1], [960, 40]);
  const y = interpolate(m, [0, 1], [500, 40]);
  const size = interpolate(m, [0, 1], [104, 26]);
  const sub = interpolate(m, [0, 1], [44, 18]);
  return (
    <div style={{ position: 'absolute', inset: 0 }}>
      {/* the full-screen panel shrinks into the corner label's backing pill (a morph, not a fade) */}
      <div style={{
        position: 'absolute', background: C.navy, opacity: inK * interpolate(m, [0, 0.85, 1], [1, 1, 0.55]),
        left: interpolate(m, [0, 1], [0, 24]), top: interpolate(m, [0, 1], [0, 24]),
        width: interpolate(m, [0, 1], [1920, 420]), height: interpolate(m, [0, 1], [1080, 66]),
        borderRadius: interpolate(m, [0, 1], [0, 14]),
      }} />
      <div style={{
        position: 'absolute', left: x, top: y, transform: m < 1 ? `translate(${-50 * (1 - m)}%, ${-50 * (1 - m)}%)` : undefined,
        textAlign: m < 0.5 ? 'center' : 'left', opacity: inK * interpolate(m, [0, 1], [1, 0.75]),
        fontFamily: 'Fredoka', fontWeight: 600, color: C.paper, whiteSpace: 'nowrap',
      }}>
        {num && <div style={{ fontFamily: 'Inter', fontWeight: 600, fontSize: sub, color: C.lemon, letterSpacing: 2 * (1 - m) }}>{num}</div>}
        <div style={{ fontSize: size, lineHeight: 1.1 }}>{name}</div>
      </div>
    </div>
  );
};
