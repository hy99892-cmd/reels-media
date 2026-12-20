#!/bin/bash
# anim.html = head + main (a: faces/particles from s18, b: s19 sets/net/mirror/characters, c: confetti/crowd) + mid + shots (a: helpers, b: s19 shots) + tail
cd "$(dirname "$0")" && cat head.part main_a.part main_b.part main_c.part mid.part shots_a.part shots_b.part tail.part > anim.html
