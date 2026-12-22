#!/bin/bash
# renders every shot into frames/ with 3 workers (skips finished frames, so it can be restarted)
cd "$(dirname "$0")"
printf '%s\n' "box 0 44" "final 0 54" "soap 0 42" "essence 0 42" "serum 0 42" "uv 0 42" "cream 0 42" "box 44 90" "final 54 108" "final 108 160" | xargs -P3 -L1 bash -c 'python3 shots.py $0 --frames $1 $2 2>&1 | grep -E "^F|Error|line "'
echo ALLDONE; ls frames/* | grep -c jpg
