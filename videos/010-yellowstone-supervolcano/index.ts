// Video 010: scenes.json (from make_scenes.py) + narration/timing.json (from the queue's narrate jobs).
import { makeVideo } from '../../shared/engine/VideoTemplate';
import type { MusicName } from '../../shared/audio/SoundLayer';
import scenes from './scenes.json';
import timing from './narration/timing.json';
import thumbs from './thumbs.json';
import './props';

/** Music bed per chapter, index from 0: 'wonder' | 'tension' | 'mystery' | 'outro' (last chapter defaults to outro). */
const music: Record<number, MusicName> = {
  0: 'mystery', // Hook
  1: 'wonder', // A volcano you can drive through
  2: 'tension', // The three giant eruptions
  3: 'mystery', // What's really down there
  4: 'wonder', // Three myths
  5: 'tension', // What if it woke up?
  6: 'tension', // The flows and the ash
  7: 'mystery', // The cold years
  8: 'mystery', // Is it the end of humanity?
  9: 'wonder', // What's actually coming
  10: 'wonder', // Could we switch it off?
};

export const video = makeVideo({ id: '010', scenes: scenes as any, timing: timing as any, music, thumbs: thumbs as any });
