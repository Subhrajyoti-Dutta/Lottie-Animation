// Video 012: scenes.json (from make_scenes.py) + narration/timing.json (from the queue's narrate jobs).
import { makeVideo } from '../../shared/engine/VideoTemplate';
import type { MusicName } from '../../shared/audio/SoundLayer';
import scenes from './scenes.json';
import timing from './narration/timing.json';
import thumbs from './thumbs.json';
import './props';

/** Music bed per chapter, index from 0: 'wonder' | 'tension' | 'mystery' | 'outro' (last chapter defaults to outro). */
const music: Record<number, MusicName> = {
  0: 'mystery', // The Sea You Can't Sink In
  1: 'wonder', // The Strangest Lake on Earth
  2: 'wonder', // Where Does the Salt Come From?
  3: 'tension', // Who Turned Off the Tap?
  4: 'mystery', // One Lake, Two Ends
  5: 'tension', // Watching It Fall
  6: 'tension', // The Ground Bites Back
  7: 'wonder', // It Snows Salt
  8: 'mystery', // It Almost Died Before
  9: 'tension', // Will It Disappear?
  10: 'wonder', // Can We Save It?
  11: 'outro', // Down, but Not Gone
};

export const video = makeVideo({ id: '012', scenes: scenes as any, timing: timing as any, music, thumbs: thumbs as any });
