#!/bin/bash
cd "$(dirname "$0")"
while pgrep -f "bash ./render_all.sh" >/dev/null; do sleep 5; done
./render_all.sh > media/render_all2.txt 2>&1
export PATH=~/venvs/manim/bin:$PATH
python compose.py silent && python compose.py voice && echo COMPOSED
