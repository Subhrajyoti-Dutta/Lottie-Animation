// Video 013: scenes.json (from make_scenes.py) + narration/timing.json (from the queue's narrate jobs).
import { makeVideo } from '../../shared/engine/VideoTemplate';
import type { MusicName } from '../../shared/audio/SoundLayer';
import scenes from './scenes.json';
import timing from './narration/timing.json';
import thumbs from './thumbs.json';
import './props';
import './places';
import '../011-536-dark-sky/props';
import '../009-fall-survival/places';
import '../010-yellowstone-supervolcano/places';
import '../../shared/engine/skies';

/** Music bed per chapter, index from 0: 'wonder' | 'tension' | 'mystery' | 'outro' (last chapter defaults to outro).
 *  The blister, history and resistance are 'mystery', the hospital and the warning 'tension', the way out 'wonder'. */
const music: Record<number, MusicName> = {
  0: 'mystery', 1: 'wonder', 2: 'tension', 3: 'tension', 4: 'mystery', 5: 'tension',
  6: 'mystery', 7: 'tension', 8: 'mystery', 9: 'wonder', 10: 'wonder',
};

export const video = makeVideo({ id: '013', scenes: scenes as any, timing: timing as any, music, thumbs: thumbs as any });
