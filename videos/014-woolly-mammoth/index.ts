// Video 014: scenes.json (from make_scenes.py) + narration/timing.json (from the queue's narrate jobs).
import { makeVideo } from '../../shared/engine/VideoTemplate';
import type { MusicName } from '../../shared/audio/SoundLayer';
import scenes from './scenes.json';
import timing from './narration/timing.json';
import thumbs from './thumbs.json';
import './props';

/** Music bed per chapter, index from 0: 'wonder' | 'tension' | 'mystery' | 'outro' (last chapter defaults to outro). */
const music: Record<number, MusicName> = {
  0: 'wonder', 1: 'wonder', 2: 'mystery', 3: 'wonder', 4: 'tension', 5: 'tension', 6: 'wonder', 7: 'tension', 8: 'mystery', 9: 'outro',
};

export const video = makeVideo({ id: '014', scenes: scenes as any, timing: timing as any, music, thumbs: thumbs as any });
