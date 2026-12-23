# look.sh out cols w t1 t2 ...  -> contact sheet of stills
cd /home/claude/reels-media/pipeline/reel_52; rm -rf stills; o=$1; c=$2; w=$3; shift 3
python3 r52.py stills $(echo $@|tr ' ' ',') || exit 1
S=/tmp/claude-0/sh52; rm -rf $S; mkdir -p $S; i=0; for f in stills/*.jpg; do cp $f $(printf $S/%03d.jpg $i); i=$((i+1)); done
n=$i; r=$(( (n+c-1)/c ))
ffmpeg -v error -y -framerate 1 -i $S/%03d.jpg -vf "scale=$w:-1,tile=${c}x${r}" -frames:v 1 $o
