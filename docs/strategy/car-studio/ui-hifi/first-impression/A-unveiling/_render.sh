#!/bin/zsh
# Render every NN-*.html in this folder to PNG (390x844 @2x), then the contact sheets.
D=${0:A:h}
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for f in $D/[0-9][0-9]-*.html; do
  "$C" --headless=new --hide-scrollbars --force-device-scale-factor=2 --window-size=390,844 --virtual-time-budget=4000 --screenshot=${f:r}.png file://$f >/dev/null 2>&1
done
for s in $D/_sheet*.html(N); do
  "$C" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1182,844 --virtual-time-budget=4000 --screenshot=${s:r}.png file://$s >/dev/null 2>&1
done
