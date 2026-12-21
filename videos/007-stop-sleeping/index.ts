// Video 007: scenes.json (from make_scenes.py) + narration/timing.json (from the queue's narrate jobs).
import { makeVideo } from '../../shared/engine/VideoTemplate';
import type { MusicName } from '../../shared/audio/SoundLayer';
import scenes from './scenes.json';
import timing from './narration/timing.json';
import thumbs from './thumbs.json';
import './props';

/** Music bed per chapter, index from 0: 'wonder' | 'tension' | 'mystery' | 'outro' (last chapter defaults to outro). */
// Calm for the setup, tense from the brain naps to the hallucinations, warm for Randy's story,
// serious for "can no sleep kill you", hopeful for the end (screenplay.md, standing choices).
const music: Record<number, MusicName> = {
  0: 'mystery', 1: 'wonder', 2: 'wonder', 3: 'tension', 4: 'tension', 5: 'mystery',
  6: 'wonder', 7: 'mystery', 8: 'tension', 9: 'wonder', 10: 'outro',
};

export const video = makeVideo({ id: '007', scenes: scenes as any, timing: timing as any, music, thumbs: thumbs as any });
