# sheet.sh out.jpg t1,t2,...   render stills + contact sheet
cd "$(dirname "$0")"; bash chk.sh; rm -f stills/*; timeout 580 python3 ../../render.py . stills $2 2>&1 | grep -v GPU | cut -c1-200 | grep -i "err\|console" ; montage stills/t*.jpg -resize ${3:-360}x -tile ${4:-6}x -geometry +4+4 -set label '%t' $1
