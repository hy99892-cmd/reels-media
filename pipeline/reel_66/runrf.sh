# keep restarting a range until complete
a=$1; b=$2
for k in 1 2 3 4 5 6 7 8; do timeout 900 python3 rf.py $a $b >> rf_$a.log 2>&1; n=$(python3 -c "import os;s=set(int(f[1:6]) for f in os.listdir('frames'));print(sum(1 for i in range($a,$b) if i not in s))"); [ "$n" = "0" ] && break; done
