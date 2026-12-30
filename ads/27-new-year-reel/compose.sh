#!/bin/bash
# 3D frames + light bloom + text layer + audio -> final MP4.   ./compose.sh   (after render_all.sh, text.cjs txt, audio/build_audio.py)
set -e; cd "$(dirname "$0")"; rm -rf seq; mkdir seq; i=0
for s in intro:48 n5:24 n4:24 n3:24 n2:24 n1:24 midnight:96 end:120; do n=${s%:*}; c=${s#*:}; for ((f=0;f<c;f++)); do ln -s "$PWD/frames/$n/$(printf %04d $f).jpg" seq/$(printf %04d $i).jpg; test -s seq/$(printf %04d $i).jpg; i=$((i+1)); done; done; echo "$i frames"
ffmpeg -v error -y -framerate 24 -i seq/%04d.jpg -framerate 24 -i txt/%04d.png -i audio/mix.wav -filter_complex "[0]scale=1080:1920:flags=lanczos:in_range=pc,unsharp=5:5:0.5,format=gbrp,split[a][b];[b]scale=270:480,curves=all='0/0 0.78/0 1/1',gblur=sigma=9,scale=1080:1920,format=gbrp[g];[a][g]blend=all_mode=screen:all_opacity=0.35[v];[v][1]overlay=format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[o]" -map "[o]" -map 2:a -c:v libx264 -preset medium -crf 16 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -shortest -movflags +faststart "out/Kabogera Happy New Year 2027 - 1080x1920.mp4"
rm -rf seq; ls -la out
