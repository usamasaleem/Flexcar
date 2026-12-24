"""EXPERIMENT: orange = what has changed or is live. Builds orange/*-o.html from the approved screens.
Source screens are read, never written. Run: python3 _build.py"""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
ED, FL = H.parent / "editor", H.parent / "flow"
O = "#FF4F12"

CSS = f"""<style id="orange-exp">
/* EXPERIMENT orange-o: orange = what has changed or is live. Not approved. */
span.nc.no.pd{{position:relative}}
span.nc.no.pd:before{{content:'';position:absolute;left:-11px;top:50%;margin-top:-3px;width:5px;height:5px;background:{O}}}
</style></head>"""

def rep(s, a, b, n=1):
    c = s.count(a)
    assert c == n, (a[:80], c)
    return s.replace(a, b)

def base(s, label):
    s = rep(s, "</style></head>", "</style>" + CSS.replace("</head>", "") + "</head>")
    s = re.sub(r"<title>(.*?)</title>", r"<title>\1 · EXPERIMENT orange</title>", s)
    return s

def ruler(s, x0, was, thumb, sq):
    # bone fill up to was, orange segment was->thumb (the amount changed), orange thumb
    s = rep(s, f'<line x1="68" y1="22.25" x2="{thumb}" y2="22.25" stroke="#E6E7E9" stroke-width="1"/>',
            f'<line x1="68" y1="22.25" x2="{was}" y2="22.25" stroke="#E6E7E9" stroke-width="1"/>'
            f'<line x1="{was}" y1="22.25" x2="{thumb}" y2="22.25" stroke="{O}" stroke-width="2"/>')
    s = rep(s, f'<line x1="{thumb}" y1="-2" x2="{thumb}" y2="26" stroke="#E6E7E9" stroke-width="2"/>',
            f'<line x1="{thumb}" y1="-2" x2="{thumb}" y2="26" stroke="{O}" stroke-width="2"/>')
    s = rep(s, sq, sq.replace('fill="#E6E7E9"', f'fill="{O}"'))
    return s

def pend(s, nums):
    for n in nums:
        for cls in ("nc no", "nc on no"):
            a = f'<span class="{cls}">{n}</span>'
            if a in s:
                s = rep(s, a, f'<span class="{cls} pd">{n}</span>'); break
        else:
            raise AssertionError(n)
    return s

def plate_ray(s):
    s = rep(s, '<line x1="2" y1="48" x2="40.8" y2="4.9" stroke="#E6E7E9"/>',
            f'<line x1="2" y1="48" x2="40.8" y2="4.9" stroke="{O}" stroke-width="1.5"/>')
    s = rep(s, 'font-size:20px;z-index:4">48°', f'font-size:20px;z-index:4;color:{O}">48°')
    return s

out = {}
e02 = base((ED / "e02-shadow.html").read_text(), "e02")
e02 = ruler(e02, 68, "227.1", "263.8", '<rect x="259.8" y="-9.0" width="8" height="8" fill="#E6E7E9"/>')
e02 = pend(e02, ["02"])
out["e02-shadow-o"] = e02
out["e02-shadow-o2"] = rep(e02, '<span class="n v">64<u>%</u>', f'<span class="n v" style="color:{O}">64<u>%</u>')

e03 = base((ED / "e03-light.html").read_text(), "e03")
e03 = ruler(e03, 68, "183.6", "231.2", '<rect x="228.2" y="-7.0" width="6" height="6" fill="#E6E7E9"/>')
e03 = plate_ray(pend(e03, ["02", "03"]))
out["e03-light-o"] = e03

e04 = base((ED / "e04-reflection.html").read_text(), "e04")
e04 = ruler(e04, 68, "104.7", "141.4", '<rect x="138.4" y="-7.0" width="6" height="6" fill="#E6E7E9"/>')
e04 = pend(e04, ["02", "03", "04"])
out["e04-reflection-o"] = e04

e07 = base((ED / "e07-undone.html").read_text(), "e07")
e07 = rep(e07, '<span class="tm" style="width:70%">', f'<span class="tm" style="width:70%;height:2px;top:-.5px;background:{O}">')
out["e07-undone-o"] = e07

out["e01-ready-o"] = base((ED / "e01-ready.html").read_text(), "e01")  # control: no orange

p01 = base((FL / "p01-processing.html").read_text(), "p01")
p01 = rep(p01, 'Step <b>2/4</b> · Cutout · <b>00:05</b>',
          f'Step <b>2/4</b> · Cutout · <span style="display:inline-block;width:5px;height:5px;background:{O};margin:0 1px 1px 0"></span><b style="color:{O}">00:05</b>')
out["p01-processing-o"] = p01

p05 = base((FL / "p05-library.html").read_text(), "p05")
p05 = rep(p05, '<span class="nc on no">01</span>', '<span class="nc on no pd">01</span>')
p05 = rep(p05, "</style><style id=\"orange-exp\">", f".s.on .sw:after{{border-color:{O}!important}}\n.s.on span.nc.no.pd:before{{left:-9px}}\n</style><style id=\"orange-exp\">")
out["p05-library-o"] = p05

for k, v in out.items():
    (H / f"{k}.html").write_text(v)
    print(k)
