// Remotion settings for big (4K) renders on the 16 GB laptop. The H.264 encoder keeps many whole frames in memory for
// every thread: at 4K with 16 threads that was 3.5 GB. Four threads and a shorter look-ahead need far less, with the
// same quality setting (CRF). Used by jobs/final4k.sh (--config).
import { Config } from '@remotion/cli/config';

Config.overrideFfmpegCommand(({ args }) => {
  if (!args.includes('libx264')) return args;
  const out = args[args.length - 1];
  return [...args.slice(0, -1), '-x264-params', 'threads=4:lookahead-threads=1:rc-lookahead=20', out];
});
