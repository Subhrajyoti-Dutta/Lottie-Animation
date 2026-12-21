#!/usr/bin/env bash
# Word tests for chosen words: {"job":"pron-test","video":"002","words":["Apep","Tholen"]}
. "$(dirname "$0")/common.sh"
[ -n "$VDIR" ] || die "no folder for video $VID"
mapfile -t W < <(python3 -c "import json,os;[print(w) for w in json.load(open(os.environ['JOB_FILE'])).get('words',[])]")
"$NARRATE" "$VDIR/narration/script.md" --test-words "${W[@]}" --whisper || die "word tests failed"
WT="$(ls -d "$VDIR"/narration/script.narration/word-tests/v* | sort -V | tail -1)"
result word_tests="$WT"
