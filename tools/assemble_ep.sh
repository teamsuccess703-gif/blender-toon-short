#!/bin/sh
# Assemble an episode lot from downloaded GitHub artifacts (<src>/<shot>-<i>/renders/v7/<shot>/####.png).
# Usage (from the project folder):  sh tools/assemble_ep.sh <src dir> <fps 60|30> <audio.wav> <out.mp4> e01 e02 ...
# Frames are renumbered per shot in order, so a step-2 preview plays at 30 fps with the right timing.
set -e
SRC=$1; FPS=$2; WAV=$3; OUT=$4; shift 4
rm -rf out/frames_ep; mkdir -p out/frames_ep
: > out/frames_ep/list.txt; DUR=$(python -c "print(1/$FPS)")
for s in "$@"; do
  for f in $(ls $SRC/$s-*/renders/v7/$s/*.png | sort -t/ -k6); do
    echo "file '$(pwd -W)/$f'" >> out/frames_ep/list.txt
    echo "duration $DUR" >> out/frames_ep/list.txt
  done
  echo "$s ok"
done
ffmpeg -loglevel error -y -f concat -safe 0 -i out/frames_ep/list.txt -i "$WAV" \
  -vf "fps=$FPS,format=yuv420p" -map 0:v -map 1:a -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 192k -shortest "$OUT"
echo "OK $OUT"
