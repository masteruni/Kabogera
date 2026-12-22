#!/bin/bash
# frames + text layer + audio -> final MP4   (after render_all.sh, node text.cjs txt, audio/build_audio.py)
set -e; cd "$(dirname "$0")"; test "$(ls frames/*.jpg | wc -l)" = 454; test "$(ls txt/*.png | wc -l)" = 454
ffmpeg -v error -y -framerate 24 -i frames/%04d.jpg -framerate 24 -i txt/%04d.png -i audio/mix.wav -filter_complex "[0]scale=1080:1920:flags=lanczos:in_range=pc,unsharp=5:5:0.5,format=gbrp[v];[v][1]overlay=format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[o]" -map "[o]" -map 2:a -c:v libx264 -preset medium -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -shortest -movflags +faststart "out/Kabogera Christmas ribbon - 1080x1920.mp4"; ls -la out
