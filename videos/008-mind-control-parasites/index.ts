// Video 008: scenes.json (from make_scenes.py) + narration/timing.json (from the queue's narrate jobs).
import { makeVideo } from '../../shared/engine/VideoTemplate';
import type { MusicName } from '../../shared/audio/SoundLayer';
import scenes from './scenes.json';
import timing from './narration/timing.json';
import thumbs from './thumbs.json';
import './props';

/** Music bed per chapter, index from 0: 'wonder' | 'tension' | 'mystery' | 'outro' (last chapter defaults to outro). */
const music: Record<number, MusicName> = {
  0: 'mystery', 1: 'wonder', 2: 'wonder', 3: 'mystery', 4: 'tension', 5: 'mystery', 6: 'tension',
  7: 'mystery', 8: 'wonder', 9: 'wonder', 10: 'mystery', 11: 'wonder',
};

export const video = makeVideo({ id: '008', scenes: scenes as any, timing: timing as any, music, thumbs: thumbs as any });
