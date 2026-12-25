// Video 011: scenes.json (from make_scenes.py) + narration/timing.json (from the queue's narrate jobs).
import { makeVideo } from '../../shared/engine/VideoTemplate';
import type { MusicName } from '../../shared/audio/SoundLayer';
import scenes from './scenes.json';
import timing from './narration/timing.json';
import thumbs from './thumbs.json';
import './props';

/** Music bed per chapter, index from 0: 'wonder' | 'tension' | 'mystery' | 'outro' (last chapter defaults to outro). */
const music: Record<number, MusicName> = {
  0: 'mystery', // The Broken Sun
  1: 'mystery', // The Witnesses
  2: 'wonder', // Dim, Not Dark
  3: 'tension', // A Summer Without Heat
  4: 'wonder', // The Trees Remember
  5: 'wonder', // The Ice Remembers
  6: 'mystery', // The Suspects
  7: 'tension', // The Second Punch
  8: 'tension', // Then Came the Plague
  9: 'mystery', // Three Winters in a Row
  10: 'tension', // Could It Happen Again?
  11: 'outro', // The Case So Far
};

export const video = makeVideo({ id: '011', scenes: scenes as any, timing: timing as any, music, thumbs: thumbs as any });
