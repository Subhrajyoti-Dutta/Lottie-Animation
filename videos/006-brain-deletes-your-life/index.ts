// Video 006: scenes.json (from make_scenes.py) + narration/timing.json (from the queue's narrate jobs).
import { makeVideo } from '../../shared/engine/VideoTemplate';
import type { MusicName } from '../../shared/audio/SoundLayer';
import scenes from './scenes.json';
import timing from './narration/timing.json';
import thumbs from './thumbs.json';
import './props';
import '../../shared/engine/skies';

/** Music bed per chapter, index from 0: 'wonder' | 'tension' | 'mystery' | 'outro' (last chapter defaults to outro). */
const music: Record<number, MusicName> = {
  0: 'mystery',  // The Lost Tuesday
  1: 'wonder',   // The Great Vanishing (Ebbinghaus, diaries)
  2: 'mystery',  // The Missing First Chapter (childhood amnesia)
  3: 'tension',  // The Delete Button (active forgetting)
  4: 'wonder',   // Is Your Brain Full?
  5: 'mystery',  // The People Who Can't Forget
  6: 'tension',  // Memories That Lie
  7: 'wonder',   // The Doorway Effect
  8: 'wonder',   // Forgetting Is the Feature
  9: 'outro',    // Keep What Matters
};

export const video = makeVideo({ id: '006', scenes: scenes as any, timing: timing as any, music, thumbs: thumbs as any });
