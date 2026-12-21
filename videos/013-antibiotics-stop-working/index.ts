// Video 013: scenes.json (from make_scenes.py) + narration/timing.json (from the queue's narrate jobs).
import { makeVideo } from '../../shared/engine/VideoTemplate';
import type { MusicName } from '../../shared/audio/SoundLayer';
import scenes from './scenes.json';
import timing from './narration/timing.json';
import thumbs from './thumbs.json';
import './props';

/** Music bed per chapter, index from 0: 'wonder' | 'tension' | 'mystery' | 'outro' (last chapter defaults to outro).
 *  Hook and history are 'mystery', the hospital and resistance chapters 'tension', the fightback 'wonder'. */
const music: Record<number, MusicName> = {
  0: 'mystery', 1: 'wonder', 2: 'tension', 3: 'tension', 4: 'mystery', 5: 'tension',
  6: 'mystery', 7: 'tension', 8: 'wonder', 9: 'wonder',
};

export const video = makeVideo({ id: '013', scenes: scenes as any, timing: timing as any, music, thumbs: thumbs as any });
