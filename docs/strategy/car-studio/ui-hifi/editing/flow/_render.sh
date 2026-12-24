#!/bin/zsh
D=${0:A:h}
for f in $D/p0*.html; do
 "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=2 --window-size=390,844 --virtual-time-budget=4000 --screenshot=${f:r}.png file://$f 2>/dev/null &
done; wait; ls -la $D/*.png
