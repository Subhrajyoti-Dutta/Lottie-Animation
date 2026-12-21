// The engine thinks in "base frames" at 30 fps: every frame constant (morphs,
// staggers, fades, chapter cards) was tuned at 30 fps. A 60 fps render runs
// the same timings on a finer clock: base frames become fractional, so the
// motion is identical, only smoother.
import { useCurrentFrame, useVideoConfig } from 'remotion';

export const BASE_FPS = 30;

/** Real frames per base frame (1 at 30 fps, 2 at 60 fps). */
export const useK = () => useVideoConfig().fps / BASE_FPS;

/** The current frame in base (30 fps) units, fractional above 30 fps. */
export const useBaseFrame = () => useCurrentFrame() / useK();

/** Base frames -> whole real frames, for Sequence from / durationInFrames. */
export const toReal = (baseFrames: number, k: number) => Math.round(baseFrames * k);
