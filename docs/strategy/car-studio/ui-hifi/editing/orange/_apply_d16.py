"""D16: apply 'orange = what has changed or is live' (max 3 marks) to the real screens in editor/ and flow/.
Reads the backups in _r2-one-orange/ so it can be re-run safely."""
import pathlib
E = pathlib.Path(__file__).resolve().parent.parent
B = E / "_r2-one-orange"
O = "#FF4F12"
def rep(s, a, b):
    assert s.count(a) == 1, (a[:70], s.count(a)); return s.replace(a, b)
def ruler(s, was, thumb, sq):
    s = rep(s, f'<line x1="68" y1="22.25" x2="{thumb}" y2="22.25" stroke="#E6E7E9" stroke-width="1"/>',
        f'<line x1="68" y1="22.25" x2="{was}" y2="22.25" stroke="#E6E7E9" stroke-width="1"/>'
        f'<line x1="{was}" y1="22.25" x2="{thumb}" y2="22.25" stroke="{O}" stroke-width="2"/>')
    s = rep(s, f'<line x1="{thumb}" y1="-2" x2="{thumb}" y2="26" stroke="#E6E7E9" stroke-width="2"/>',
        f'<line x1="{thumb}" y1="-2" x2="{thumb}" y2="26" stroke="{O}" stroke-width="2"/>')
    return rep(s, sq, sq.replace('fill="#E6E7E9"', f'fill="{O}"'))
def live(s, t):
    return rep(s, f'Cutout · <b>{t}</b>', f'Cutout · <span style="display:inline-block;width:5px;height:5px;background:{O};margin:0 1px 1px 0"></span><b style="color:{O}">{t}</b>')
R = lambda p: (B / p).read_text()
out = {}
out["editor/e02-shadow.html"] = ruler(R("editor/e02-shadow.html"), "227.1", "263.8", '<rect x="259.8" y="-9.0" width="8" height="8" fill="#E6E7E9"/>')
e03 = ruler(R("editor/e03-light.html"), "183.6", "231.2", '<rect x="228.2" y="-7.0" width="6" height="6" fill="#E6E7E9"/>')
e03 = rep(e03, '<line x1="2" y1="48" x2="40.8" y2="4.9" stroke="#E6E7E9"/>', f'<line x1="2" y1="48" x2="40.8" y2="4.9" stroke="{O}" stroke-width="1.5"/>')
e03 = rep(e03, 'font-size:20px;z-index:4">48°', f'font-size:20px;z-index:4;color:{O}">48°')
out["editor/e03-light.html"] = e03
for f in ("editor/e04-reflection.html", "editor/e05-compare.html"):
    out[f] = ruler(R(f), "104.7", "141.4", '<rect x="138.4" y="-7.0" width="6" height="6" fill="#E6E7E9"/>')
out["editor/e07-undone.html"] = rep(R("editor/e07-undone.html"), '<span class="tm" style="width:70%">', f'<span class="tm" style="width:70%;height:2px;top:-.5px;background:{O}">')
out["flow/p01-processing.html"] = live(R("flow/p01-processing.html"), "00:05")
out["flow/p02-slow.html"] = live(R("flow/p02-slow.html"), "00:12")
p05 = R("flow/p05-library.html")
p05 = rep(p05, '<span class="nc on no">01</span>', '<span class="nc on no pd">01</span>')
p05 = rep(p05, '</style></head>', f'</style><style id="d16">/* D16: row mark on the previewed (pending) scene */\nspan.nc.no.pd{{position:relative}}\nspan.nc.no.pd:before{{content:\'\';position:absolute;left:-9px;top:50%;margin-top:-3px;width:5px;height:5px;background:{O}}}\n</style></head>')
out["flow/p05-library.html"] = p05
for k, v in out.items():
    (E / k).write_text(v); print(k)
