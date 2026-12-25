// Chapter title card whose words glide into a small corner label for the rest of
// the chapter (a morph, not a crossfade). Only the text moves: no panel or backing box.
import React from 'react';
import { interpolate, Easing } from 'remotion';
import { useBaseFrame } from './time';
import { C } from '../brand/palette';

/** Corner label position (design pixels, 1920 x 1080). */
export const CORNER_X = 96;
export const CORNER_Y = 56;

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

/** "3. Choose Your Black Hole" -> ["Chapter 3", "Choose Your Black Hole"] */
const split = (t: string) => {
  const m = t.match(/^(\d+)\.\s*(.*)$/);
  return m ? [`Chapter ${m[1]}`, m[2]] : ['', t];
};

/** leaveAt: frame at which the chapter ends; the corner label drifts up and fades just before it, never in one frame. */
export const ChapterCard: React.FC<{ title: string; cardFrames: number; leaveAt?: number }> = ({ title, cardFrames, leaveAt }) => {
  const f = useBaseFrame();
  const [num, name] = split(title);
  // 0 = full card, 1 = corner label
  const m = cardFrames === 0 ? 1 : interpolate(f, [cardFrames - 26, cardFrames + 18], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const inK = cardFrames === 0 ? 1 : interpolate(f, [0, 24], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const push = cardFrames === 0 ? 0 : interpolate(f, [0, cardFrames], [0, 1], clamp);
  const line = cardFrames === 0 ? 0 : interpolate(f, [12, 50], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const out = leaveAt === undefined ? 0 : interpolate(f, [leaveAt - 26, leaveAt - 3], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  // the corner label sits inside the title-safe margin (never at the very edge)
  const x = interpolate(m, [0, 1], [960, CORNER_X]);
  const y = interpolate(m, [0, 1], [500, CORNER_Y]);
  const size = interpolate(m, [0, 1], [104, 26]);
  const sub = interpolate(m, [0, 1], [44, 18]);
  return (
    <div style={{ position: 'absolute', inset: 0 }}>
      <div style={{
        position: 'absolute', left: x, top: y - 14 * out, transformOrigin: '0 0',
        // a slow push-in while the card is up, so the title is never perfectly still
        transform: m < 1 ? `scale(${1 + 0.035 * push * (1 - m)}) translate(${-50 * (1 - m)}%, ${-50 * (1 - m)}%)` : undefined,
        opacity: inK * interpolate(m, [0, 1], [1, 0.75]) * (1 - out),
        fontFamily: 'Fredoka', fontWeight: 600, color: C.paper, whiteSpace: 'nowrap',
        // no panel behind the card (creator's rule): only the words travel; a soft shadow keeps them readable
        textShadow: '0 4px 18px rgba(7,11,28,0.85), 0 0 3px rgba(7,11,28,0.6)',
      }}>
        {/* "Chapter N" slides from centred (card) to left-aligned (corner) continuously, never a jump */}
        {num && <div style={{ fontFamily: 'Inter', fontWeight: 600, fontSize: sub, color: C.lemon, letterSpacing: 2 * (1 - m) }}>
          <span style={{ display: 'inline-block', marginLeft: `${50 * (1 - m)}%`, transform: `translateX(${-50 * (1 - m)}%)` }}>{num}</span>
        </div>}
        <div style={{ fontSize: size, lineHeight: 1.1 }}>{name}</div>
        {/* an underline that draws itself, then melts away as the card becomes the corner label */}
        {m < 0.5 && <div style={{ height: 6, borderRadius: 3, background: C.lemon, margin: '18px auto 0', width: 260 * line, opacity: 1 - m * 2 }} />}
      </div>
    </div>
  );
};
