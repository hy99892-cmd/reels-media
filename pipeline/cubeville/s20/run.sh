#!/bin/bash
# two render workers, 500-frame chunks, 24 fps
cd /home/claude/reels-media/pipeline
N=$(python3 -c "import json;print(int(json.load(open('cubeville/s20/timeline.json'))['total']*24))")
w(){ for a in "$@"; do b=$((a+500)); [ $b -gt $N ] && b=$N; python3 rchunk.py /home/claude/reels-media/pipeline/cubeville/s20 24 $a $b; done; }
w 0 1000 2000 > cubeville/s20/render.log 2>&1 &
w 500 1500 >> cubeville/s20/render.log 2>&1 &
wait; echo DONE >> cubeville/s20/render.log
