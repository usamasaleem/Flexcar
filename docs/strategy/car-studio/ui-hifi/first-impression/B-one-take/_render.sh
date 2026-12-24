#!/bin/zsh
# Render every NN-*.html in this folder to PNG at 2x.
D="$(cd "$(dirname "$0")" && pwd)"
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for h in "$D"/[0-9][0-9]-*.html; do
  p="${h%.html}.png"
  "$C" --headless=new --hide-scrollbars --force-device-scale-factor=2 --window-size=390,844 --virtual-time-budget=4000 --allow-file-access-from-files --screenshot="$p" "file://$h" >/dev/null 2>&1
done
ls "$D"/*.png
