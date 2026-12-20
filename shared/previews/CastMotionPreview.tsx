// Preview of the character rig and motion library: every cast member runs
// through the motions, with the motion's name shown under them.
import React from 'react';
import { Scene, SceneData } from '../engine/Engine';

export const PREVIEW_SECONDS = 30;

// [motion, pose, expression] in order; each step lasts the same time
const STEPS: [string, string | null, string][] = [
  ['idle', null, 'neutral'],
  ['wave', 'wave', 'happy'],
  ['walk', null, 'happy'],
  ['jump', 'armsUp', 'excited'],
  ['shrug', 'shrug', 'confused'],
  ['point', 'point', 'thinking'],
  ['talk', null, 'happy'],
  ['shake', 'hug', 'worried'],
  ['think', 'chin', 'thinking'],
  ['celebrate', 'armsUp', 'excited'],
  ['float', 'wide', 'amazed'],
  ['nod', null, 'happy'],
];

const who = ['stella', 'bo', 'reggie', 'ollie', 'kiki', 'tess'];

const kfs = (i: number) => STEPS.map((s, k) => [k / STEPS.length, s[i]]);

export const previewScene: SceneData = {
  id: 'preview',
  els: [
    ...who.map((w, i) => ({
      t: 'char', who: w, x: 210 + i * 300, y: 640, h: 330, enter: 'fade',
      motion: kfs(0), pose: kfs(1), expr: kfs(2),
    })),
    ...STEPS.map((s, k) => ({
      t: 'text', s: s[0][0].toUpperCase() + s[0].slice(1), x: 960, y: 860, size: 64, color: 'lemon',
      at: k / STEPS.length, until: (k + 1) / STEPS.length - 0.002, enter: 'fade',
    })),
    { t: 'text', s: 'Cast Motion Preview', x: 960, y: 140, size: 72, color: 'paper' },
  ],
};

export const CastMotionPreview: React.FC = () => <Scene data={previewScene} durationInFrames={PREVIEW_SECONDS * 30} />;
