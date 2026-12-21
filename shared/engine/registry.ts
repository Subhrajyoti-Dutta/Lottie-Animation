// Per-video props: a video registers its own element types here (videos/NNN-*/props.tsx),
// so videos never edit the shared engine. Types must be prefixed with the video number,
// for example 'x002_rock', so two videos can never collide.
import React from 'react';
import type { El } from './Engine';

/** el: the element (keyframed values still raw), p: scene progress 0..1, t: video seconds,
 *  lt: seconds since the element appeared, sceneSec: scene length in seconds. */
export type ElementDraw = (el: El, p: number, t: number, lt: number, sceneSec: number) => React.ReactNode;

const REG: Record<string, ElementDraw> = {};

export const registerElement = (type: string, draw: ElementDraw) => {
  if (!/^x\d{3}_[A-Za-z0-9_]+$/.test(type)) throw new Error(`video element types look like x002_rock, got ${type}`);
  REG[type] = draw;
};

export const drawRegistered = (el: El, p: number, t: number, lt: number, sceneSec: number): React.ReactNode | undefined =>
  REG[el.t] ? REG[el.t](el, p, t, lt, sceneSec) : undefined;
