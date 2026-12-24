cd "$(dirname "$0")"; python3 build.py
for p in home editor library; do "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=2 --window-size=390,844 --virtual-time-budget=4000 --screenshot=$PWD/$p.png file://$PWD/$p.html 2>/dev/null; done
