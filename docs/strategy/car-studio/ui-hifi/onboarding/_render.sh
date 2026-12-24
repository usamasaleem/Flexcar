#!/bin/sh
cd "$(dirname "$0")"
for h in s17-splash s17b-ident o01-welcome o02-cutout o03-studio t01-transition t02-landing; do
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=2 --window-size=390,844 --virtual-time-budget=4000 --screenshot="$PWD/$h.png" "file://$PWD/$h.html" 2>/dev/null
done
