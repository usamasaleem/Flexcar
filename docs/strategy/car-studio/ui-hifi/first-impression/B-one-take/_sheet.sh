#!/bin/zsh
# _sheet.sh out.png a.png b.png c.png  -> 3-up contact sheet at 1182x844
D="$(cd "$(dirname "$0")" && pwd)"; out=$1; shift
h="$D/_sheet.html"
{ echo '<html><body style="margin:0;background:#222;display:flex;gap:6px">'; for f in "$@"; do echo "<img src=\"$D/$f\" style=\"width:390px;height:844px\">"; done; echo '</body></html>'; } > "$h"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1182,844 --virtual-time-budget=2000 --screenshot="$D/$out" "file://$h" >/dev/null 2>&1
