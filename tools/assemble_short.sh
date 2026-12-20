#!/bin/sh
# Assemble the 10 s vertical short from downloaded GitHub artifacts (out/<run>/<shot>-<i>/renders/v7/tNN/####.png).
# Usage (from the project folder):  sh tools/assemble_short.sh <artifact dir> <fps 60|30> <output.mp4>
# Frames are renumbered per shot, so a step-2 preview (odd frames only) plays at 30 fps with the same timing.
set -e
SRC=${1:-out/final}; FPS=${2:-60}; OUT=${3:-out/short_et_si_1000lb.mp4}
rm -rf out/frames; mkdir -p out/frames
for s in t01 t02 t03; do
  mkdir -p out/frames/$s; i=1
  for f in $(ls $SRC/$s-*/renders/v7/$s/*.png | sort -t/ -k6); do
    cp "$f" "out/frames/$s/$(printf %04d $i).png"; i=$((i+1))
  done
  echo "$s: $((i-1)) frames"
done
[ -f out/short_sfx.wav ] || python tools/sfx_short.py out/short_sfx.wav
ffmpeg -loglevel error -y \
  -framerate $FPS -i out/frames/t01/%04d.png -framerate $FPS -i out/frames/t02/%04d.png \
  -framerate $FPS -i out/frames/t03/%04d.png -i out/short_sfx.wav \
  -filter_complex "[0][1][2]concat=n=3:v=1:a=0,format=yuv420p[v]" -map "[v]" -map 3:a \
  -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -shortest "$OUT"
echo "OK $OUT"
