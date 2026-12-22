#!/bin/bash
# renders all 454 frames at 3/4 size with 3 browsers in parallel; safe to stop and run again (finished frames are skipped)
cd "$(dirname "$0")"; for a in $(seq 0 30 453); do b=$((a+30)); echo "$a $((b>454?454:b))"; done | xargs -P3 -L1 bash -c 'node render.cjs frames --s .75 --range $0 $1 | grep -v "^0" ; true'; echo "done: $(ls frames | grep -c "jpg$") frames"
