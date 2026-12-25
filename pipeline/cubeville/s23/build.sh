#!/bin/bash
# anim.html = head_top (materials, house/tree/lamp) + head_set (river town, bridge, school, water) + main_a (faces/particles) + main_b (characters, shadows, props, roots) + folk + mid (looks) + shots_a (2D fx) + shots_b (s23 shots) + tail
cd "$(dirname "$0")" && cat head_top.part head_set.part main_a.part main_b.part folk.part mid.part shots_a.part shots_b.part tail.part > anim.html
