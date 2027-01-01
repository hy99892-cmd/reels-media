#!/bin/bash
# anim.html = head_top + head_set (river town plaza, NO MUSIC sign, kettle table, cake table) + main_a (faces/particles) + main_b (s26 characters/props/rats/2D) + folk + mid (looks) + shots_a (2D fx) + shots_b (s26 shots) + tail
cd "$(dirname "$0")" && cat head_top.part head_set.part main_a.part main_b.part giant.part main_c.part folk.part mid.part shots_a.part shots_b.part tail.part > anim.html
