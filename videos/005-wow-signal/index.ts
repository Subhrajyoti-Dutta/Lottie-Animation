// Video 005: scenes.json (from make_scenes.py) + narration/timing.json (from the queue's narrate jobs).
import { makeVideo } from '../../shared/engine/VideoTemplate';
import type { MusicName } from '../../shared/audio/SoundLayer';
import scenes from './scenes.json';
import timing from './narration/timing.json';
import thumbs from './thumbs.json';
import './props';

/** Music bed per chapter, index from 0: 'wonder' | 'tension' | 'mystery' | 'outro' (the calm closing track, last chapter). */
const music: Record<number, MusicName> = {
  0: 'mystery', 1: 'wonder', 2: 'mystery', 3: 'wonder', 4: 'tension', 5: 'mystery',
  6: 'tension', 7: 'wonder', 8: 'tension', 9: 'outro',
};

export const video = makeVideo({ id: '005', scenes: scenes as any, timing: timing as any, music, thumbs: thumbs as any });
