#!/bin/bash
# Usage: qa_contact_sheet.sh <video.mp4> <out_sheet.png>
# Builds a 5x2 contact sheet of 10 evenly spaced frames for blind fresh-eyes QA.
# Remember: sheets undersample. Frame 1 is often pre-animation black and the last
# sample usually lands BEFORE the end card. Verify agent findings against the film.
set -euo pipefail
VIDEO="$1"; OUT="$2"
FRAMES=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of default=noprint_wrappers=1:nokey=1 "$VIDEO")
STEP=$((FRAMES / 10))
ffmpeg -y -i "$VIDEO" -vf "select='not(mod(n,$STEP))',scale=478:269,tile=5x2" -frames:v 1 "$OUT" -loglevel error
echo "sheet: $OUT (every ${STEP}th frame of $FRAMES)"
