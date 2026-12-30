#!/bin/bash
# renders every shot into frames/ with 3 workers (skips finished frames, so it can be restarted)
cd "$(dirname "$0")"
printf '%s\n' "midnight 0 48" "end 0 60" "n4 0 24" "n2 0 24" "n1 0 24" "n5 0 24" "n3 0 24" "intro 0 48" "midnight 48 96" "end 60 120" | xargs -P3 -L1 bash -c 'python3 shots.py $0 --frames $1 $2 2>&1 | grep -E "^F|Error|line "'
echo ALLDONE; ls frames/*/????.jpg | wc -l
