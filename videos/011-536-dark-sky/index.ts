// Video 011: scenes.json (from make_scenes.py) + narration/timing.json (from the queue's narrate jobs).
import { makeVideo } from '../../shared/engine/VideoTemplate';
import type { MusicName } from '../../shared/audio/SoundLayer';
import scenes from './scenes.json';
import timing from './narration/timing.json';
import thumbs from './thumbs.json';
import './props';

/** Music bed per chapter, index from 0: 'wonder' | 'tension' | 'mystery' | 'outro' (last chapter defaults to outro). */
const music: Record<number, MusicName> = {
  0: 'mystery', 1: 'mystery', 2: 'wonder', 3: 'tension', 4: 'wonder', 5: 'wonder', 6: 'mystery',
  7: 'tension', 8: 'tension', 9: 'mystery', 10: 'tension', 11: 'mystery', 12: 'outro',
};

export const video = makeVideo({ id: '011', scenes: scenes as any, timing: timing as any, music, thumbs: thumbs as any });
