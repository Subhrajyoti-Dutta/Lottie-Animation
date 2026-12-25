// Video 003: scenes.json (from make_scenes.py) + narration/timing.json (from the queue's narrate jobs).
import { makeVideo } from '../../shared/engine/VideoTemplate';
import type { MusicName } from '../../shared/audio/SoundLayer';
import scenes from './scenes.json';
import timing from './narration/timing.json';
import thumbs from './thumbs.json';
import './places';
import './bodies';
import './props';

/** Music bed per chapter, index from 0: 'wonder' | 'tension' | 'mystery' | 'outro' (last chapter defaults to outro). */
const music: Record<number, MusicName> = {
  0: 'tension', // A Dead Star Is Coming
  1: 'wonder', // A Star That Died
  2: 'wonder', // Heavier Than the Sun
  3: 'mystery', // Could One Come for Us?
  4: 'tension', // The Countdown
  5: 'mystery', // The Tides Arrive
  6: 'tension', // The Last Day
  7: 'tension', // Zero Hour
  8: 'mystery', // It Doesn't Even Need to Hit
  9: 'wonder', // The Gold Connection
  10: 'outro', // The Whole Story
};

export const video = makeVideo({ id: '003', scenes: scenes as any, timing: timing as any, music, thumbs: thumbs as any });
