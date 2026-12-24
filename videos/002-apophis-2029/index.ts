// Video 002: scenes.json (from make_scenes.py) + narration/timing.json (from the queue's narrate jobs).
import { makeVideo } from '../../shared/engine/VideoTemplate';
import type { MusicName } from '../../shared/audio/SoundLayer';
import scenes from './scenes.json';
import timing from './narration/timing.json';
import thumbs from './thumbs.json';
import './props';

/** One seamless bed for the whole video (user, 24 Dec 2026: no abrupt music ends or restarts). SoundLayer merges the
 *  run into one loop with a 4 s fade in and a 9 s fade out. */
const music: Record<number, MusicName> = Object.fromEntries(Array.from({ length: 15 }, (_, i) => [i, 'journey' as MusicName]));

export const video = makeVideo({ id: '002', scenes: scenes as any, timing: timing as any, music, thumbs: thumbs as any });
