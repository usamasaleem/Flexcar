#!/bin/sh
cd "$(dirname "$0")"
for f in ${@:-*.html}; do
  h="${f%.html}"; case "$h" in _*) continue;; esac
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=2 --window-size=390,844 --virtual-time-budget=4000 --screenshot="$PWD/$h.png" "file://$PWD/$h.html" 2>/dev/null
done
