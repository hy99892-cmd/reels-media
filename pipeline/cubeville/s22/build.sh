#!/bin/bash
# anim.html = head (town, bell tower, dam) + main_a (faces/particles) + main_b (bricks, wall, water, storm, props, characters, townsfolk) + mid (looks) + shots_a (2D fx) + shots_b (s21 shots) + tail
cd "$(dirname "$0")" && cat head.part main_a.part main_b.part mid.part shots_a.part shots_b.part tail.part > anim.html
