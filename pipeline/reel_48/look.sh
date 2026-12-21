# look.sh out times...   (contact sheet of chosen times)
cd /home/claude/reels-media/pipeline/reel_48; rm -rf stills; o=$1; c=$2; r=$3; w=$4; shift 4
python3 r48.py stills $(echo $@|tr ' ' ',') ; bash sheet.sh $o $c $r $w stills/*.jpg
