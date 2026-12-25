// Video 010: scenes.json (from make_scenes.py) + narration/timing.json (from the queue's narrate jobs).
import { makeVideo } from '../../shared/engine/VideoTemplate';
import type { MusicName } from '../../shared/audio/SoundLayer';
import scenes from './scenes.json';
import timing from './narration/timing.json';
import thumbs from './thumbs.json';
import './props';

/** Music bed per chapter, index from 0: 'wonder' | 'tension' | 'mystery' | 'outro' (last chapter defaults to outro). */
const music: Record<number, MusicName> = {
  0: 'mystery', // The Thing Under Her Feet
  1: 'wonder', // The Volcano You Can't See
  2: 'tension', // Three Giant Eruptions
  3: 'mystery', // What Is Really Down There
  4: 'wonder', // Three Myths
  5: 'tension', // What If It Woke Up?
  6: 'tension', // The Ash
  7: 'mystery', // The Cold Years
  8: 'mystery', // Is It the End of Us?
  9: 'wonder', // What Is Really Coming
  10: 'wonder', // Can We Switch It Off?
  11: 'outro', // Asleep, and Breathing
};

export const video = makeVideo({ id: '010', scenes: scenes as any, timing: timing as any, music, thumbs: thumbs as any });
