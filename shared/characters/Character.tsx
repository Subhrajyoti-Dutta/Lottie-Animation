// Rough-cut character component (pre-Phase 2).
// Wraps the locked Phase 1 SVG generator (cast.mjs / character.mjs) so the
// look is identical to the approved previews. Phase 2 will replace this with
// a proper SVG-parts component; scenes only depend on the props below.
import React, { useMemo } from 'react';
import { useCurrentFrame } from 'remotion';
// @ts-ignore - plain JS module from Phase 1
import { CAST, renderMember } from './cast.mjs';
// @ts-ignore
import { EXPRESSIONS } from './character.mjs';

export type Who = 'stella' | 'bo' | 'reggie' | 'ollie' | 'kiki' | 'tess';
export type Expression =
  | 'neutral' | 'happy' | 'shocked' | 'sad' | 'worried' | 'angry'
  | 'thinking' | 'confused' | 'amazed' | 'excited';

// Closed-eye variants for blinking, derived once from every expression.
for (const [name, e] of Object.entries(EXPRESSIONS as Record<string, any>)) {
  if (name.endsWith('_blink')) continue;
  (EXPRESSIONS as any)[`${name}_blink`] = { ...e, lid: [2.4, 2.4], low: 0, ang: 0 };
}

/** View-box geometry of the Phase 1 generator (legExtra = 48). */
const VB_H = 338; // total height in view-box units
const VB_W = 260;
const FEET_Y = 318; // feet line, measured from the top of the view box

const cache = new Map<string, string>();
const svgFor = (key: string, make: () => string) => {
  let s = cache.get(key);
  if (!s) {
    s = make();
    cache.set(key, s);
  }
  return s;
};

/** Deterministic blink: every 2.5 to 5 s, lasting 4 frames. */
export const isBlinking = (frame: number, seed: number) => {
  let t = 0;
  let i = 0;
  while (t <= frame) {
    const r = Math.abs(Math.sin((seed + 1) * 12.9898 + i * 78.233)) % 1;
    const gap = 75 + Math.floor(r * 75);
    t += gap;
    if (frame >= t && frame < t + 4) return true;
    i++;
  }
  return false;
};

export type CharacterProps = {
  who: Who;
  expression?: Expression;
  pose?: string;
  /** Rendered height in px. */
  height: number;
  hat?: boolean;
  /** Unique per on-screen instance (keeps SVG ids unique). */
  instance?: string;
  blink?: boolean;
};

/** Draws the character with its feet at (0,0) of the parent. */
export const Character: React.FC<CharacterProps> = ({
  who, expression = 'neutral', pose, height, hat = true, instance = 'a', blink = true,
}) => {
  const frame = useCurrentFrame();
  const seed = who.length * 7 + instance.length;
  const closed = blink && isBlinking(frame, seed);
  const expr = closed ? `${expression}_blink` : expression;
  const member = useMemo(() => CAST.find((m: any) => m.id === who), [who]);
  const key = `${who}|${expr}|${pose ?? ''}|${hat}|${instance}`;
  const svg = svgFor(key, () =>
    renderMember(member, {
      expression: expr,
      ...(pose ? { pose } : {}),
      ...(hat ? {} : { hat: null }),
      size: VB_H,
    }),
  );
  const s = height / VB_H;
  return (
    <div
      style={{
        position: 'absolute',
        left: (-VB_W * s) / 2,
        top: -FEET_Y * s,
        width: VB_W * s,
        height: VB_H * s,
      }}
    >
      <div
        style={{ transform: `scale(${s})`, transformOrigin: '0 0', width: VB_W, height: VB_H }}
        dangerouslySetInnerHTML={{ __html: svg }}
      />
    </div>
  );
};
