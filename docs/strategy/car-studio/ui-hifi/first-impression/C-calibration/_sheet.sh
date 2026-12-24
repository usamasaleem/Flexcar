#!/bin/sh
# usage: _sheet.sh out.png a.png b.png c.png
cd "$(dirname "$0")"; out=$1; shift
html="$PWD/_sheet.html"
{ echo '<html><body style="margin:0;background:#1a1a1c;display:flex;gap:6px;width:1182px;height:844px">'; for p in "$@"; do echo "<img src=\"$p\" style=\"width:390px;height:844px\">"; done; echo '</body></html>'; } > "$html"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1182,844 --screenshot="$PWD/$out" "file://$html" 2>/dev/null
