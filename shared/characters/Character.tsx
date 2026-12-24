// Character component (Phase 2, first version).
// Draws a cast member from the locked Phase 1 geometry (cast.mjs /
// character.mjs), driven every frame by a rig state: arm and foot positions,
// blended expression, gaze, blink, mouth, plus a body transform for bob,
// lean and squash-and-stretch. Motions live in shared/motions/rig.ts.
import React from 'react';
// @ts-ignore - plain JS module from Phase 1
import { CAST, renderMember } from './cast.mjs';
import { Arm, V } from '../motions/rig';

export type Who = 'stella' | 'bo' | 'reggie' | 'ollie' | 'kiki' | 'tess';

/** View-box geometry of the generator (legExtra = 48). */
const VB_H = 338;
const VB_W = 260;
const FEET_Y = 318; // feet line from the top of the view box

export type CharacterProps = {
  who: Who;
  /** Rendered height in px. */
  height: number;
  hat?: boolean;
  /** Blended expression object (see blendExpr). */
  E: any;
  arms: [Arm, Arm];
  feet: [V, V];
  gaze: V;
  blink: number;
  mouth?: string;
  /** Body transform, in view-box units (dx, dy) and degrees. */
  dx?: number;
  dy?: number;
  rot?: number;
  sx?: number;
  sy?: number;
  /** false: no ground shadow (e.g. standing on a prop such as the Sun, not on the floor). */
  shadow?: boolean;
};

const round = (n: number) => Math.round(n * 10) / 10;

export const Character: React.FC<CharacterProps> = ({ who, height, hat = true, E, arms, feet, gaze, blink, mouth, dx = 0, dy = 0, rot = 0, sx = 1, sy = 1, shadow = true }) => {
  const member = CAST.find((m: any) => m.id === who);
  // closing lids: push both lids towards fully closed (2.4 = closed at lidScale 0.45)
  const lid = [E.lid[0] + (2.4 - E.lid[0]) * blink, E.lid[1] + (2.4 - E.lid[1]) * blink];
  const e = blink > 0.05 ? { ...E, lid, low: E.low * (1 - blink) } : E;
  const svg: string = renderMember(member, {
    E: e,
    arms: arms.map((a) => ({ c: [round(a.c[0]), round(a.c[1])], h: [round(a.h[0]), round(a.h[1])], front: a.front })),
    feet: feet.map((f) => [round(f[0]), round(f[1])]),
    gaze: [round(gaze[0]), round(gaze[1])],
    ...(mouth ? { mouth } : {}),
    ...(hat ? {} : { hat: null }),
    ...(shadow ? {} : { shadow: false }),
    size: VB_H,
  });
  const s = height / VB_H;
  return (
    <div style={{ position: 'absolute', left: (-VB_W * s) / 2, top: -FEET_Y * s, width: VB_W * s, height: VB_H * s }}>
      <div
        style={{
          width: VB_W, height: VB_H, transformOrigin: '0 0',
          // squash/stretch from the feet, lean around the hips
          transform: `scale(${s}) translate(${dx}px, ${dy}px) translate(130px, ${FEET_Y}px) rotate(${rot}deg) scale(${sx}, ${sy}) translate(-130px, ${-FEET_Y}px)`,
        }}
        dangerouslySetInnerHTML={{ __html: svg }}
      />
    </div>
  );
};
