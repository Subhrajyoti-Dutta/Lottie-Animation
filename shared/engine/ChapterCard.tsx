// Chapter title card that morphs into a small corner label for the rest of
// the chapter (a morph, not a crossfade).
import React from 'react';
import { interpolate, Easing } from 'remotion';
import { useBaseFrame } from './time';
import { C } from '../brand/palette';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

/** "3. Choose Your Black Hole" -> ["Chapter 3", "Choose Your Black Hole"] */
const split = (t: string) => {
  const m = t.match(/^(\d+)\.\s*(.*)$/);
  return m ? [`Chapter ${m[1]}`, m[2]] : ['', t];
};

export const ChapterCard: React.FC<{ title: string; cardFrames: number }> = ({ title, cardFrames }) => {
  const f = useBaseFrame();
  const [num, name] = split(title);
  // 0 = full card, 1 = corner label
  const m = cardFrames === 0 ? 1 : interpolate(f, [cardFrames - 26, cardFrames + 18], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const inK = cardFrames === 0 ? 1 : interpolate(f, [0, 24], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const push = cardFrames === 0 ? 0 : interpolate(f, [0, cardFrames], [0, 1], clamp);
  const line = cardFrames === 0 ? 0 : interpolate(f, [12, 50], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const x = interpolate(m, [0, 1], [960, 40]);
  const y = interpolate(m, [0, 1], [500, 40]);
  const size = interpolate(m, [0, 1], [104, 26]);
  const sub = interpolate(m, [0, 1], [44, 18]);
  return (
    <div style={{ position: 'absolute', inset: 0 }}>
      {/* the full-screen panel shrinks into the corner label's backing pill (a morph, not a fade) */}
      <div style={{
        // slightly see-through, so the living background keeps moving behind the card (nothing freezes)
        position: 'absolute', background: C.navy, opacity: inK * interpolate(m, [0, 0.85, 1], [0.8, 0.8, 0]),
        left: interpolate(m, [0, 1], [0, 24]), top: interpolate(m, [0, 1], [0, 24]),
        width: interpolate(m, [0, 1], [1920, 420]), height: interpolate(m, [0, 1], [1080, 66]),
        borderRadius: interpolate(m, [0, 1], [0, 14]),
      }} />
      <div style={{
        position: 'absolute', left: x, top: y, transformOrigin: '0 0',
        // a slow push-in while the card is up, so the title is never perfectly still
        transform: m < 1 ? `scale(${1 + 0.035 * push * (1 - m)}) translate(${-50 * (1 - m)}%, ${-50 * (1 - m)}%)` : undefined,
        textAlign: m < 0.5 ? 'center' : 'left', opacity: inK * interpolate(m, [0, 1], [1, 0.75]),
        fontFamily: 'Fredoka', fontWeight: 600, color: C.paper, whiteSpace: 'nowrap',
      }}>
        {num && <div style={{ fontFamily: 'Inter', fontWeight: 600, fontSize: sub, color: C.lemon, letterSpacing: 2 * (1 - m) }}>{num}</div>}
        <div style={{ fontSize: size, lineHeight: 1.1 }}>{name}</div>
        {/* an underline that draws itself, then melts away as the card becomes the corner label */}
        {m < 0.5 && <div style={{ height: 6, borderRadius: 3, background: C.lemon, margin: '18px auto 0', width: 260 * line, opacity: 1 - m * 2 }} />}
      </div>
    </div>
  );
};
