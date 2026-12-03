#!/bin/bash
# Usage: tools/minhhoa/shot.sh interactives/chapterCC/name.html  -> $HOME/.cache/minhhoa_shots/name.png and JS console errors
f=$(realpath "$1"); n=$(basename "$f" .html); mkdir -p $HOME/.cache/minhhoa_shots
timeout 40 google-chrome --headless=new --disable-gpu --no-sandbox --hide-scrollbars --window-size=${W:-900},${H:-760} --virtual-time-budget=6000 \
  --enable-logging=stderr --v=0 --screenshot=$HOME/.cache/minhhoa_shots/$n.png "file://$f" 2>&1 | grep -i "console\|uncaught\|error" | grep -v "dbus\|gpu\|GCM\|ssl\|Fontconfig\|sandbox" | head -5
echo "$HOME/.cache/minhhoa_shots/$n.png"
