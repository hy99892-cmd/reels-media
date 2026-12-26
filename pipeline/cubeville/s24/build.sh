#!/bin/bash
# anim.html = head_top + head_set (town plaza, fountain, sign-up board, river) + hill (Thunder Hill set) + main_a (faces/particles) + main_b (s24 characters/props/2D) + folk + mid (looks) + shots_a (2D fx) + shots_b (s24 shots) + tail
cd "$(dirname "$0")" && cat head_top.part head_set.part hill.part main_a.part main_b.part folk.part mid.part shots_a.part shots_b.part tail.part > anim.html
