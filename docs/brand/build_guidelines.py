"""Garnet Brand v1: builds the guideline page and the social templates.

Run after build_assets.py, from the repo root:
    python3 docs/brand/build_guidelines.py          # page + template HTML
    python3 docs/brand/build_guidelines.py --render # also renders template PNGs with local Chrome

Writes docs/brand/garnet-brand-guidelines.html and docs/brand/templates/social/*.
"""
import json, math, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
BRAND = ROOT / 'docs' / 'brand'
sys.path.insert(0, str(BRAND))
from build_assets import kebab, PALETTE, LIGHT, DARK, TYPE, SPACE, RADIUS, ELEVATION, MOTION, ICONS, BODIES, G, mark  # noqa: E402

WM = json.loads((BRAND / '.wordmark.json').read_text())
def read(rel): return (BRAND / rel).read_text()
def inline_svg(rel, cls='', label=None):
    s = read(rel)
    head, rest = s.split('>', 1)  # only the root <svg> tag loses its fixed size; CSS sizes it
    head = head.replace('<svg ', f'<svg class="{cls}" ' + (f'aria-label="{label}" ' if label else ''), 1)
    head = head.replace(' width="', ' data-w="', 1).replace(' height="', ' data-h="', 1)
    return head + '>' + rest

# ---------------------------------------------------------------- contrast
def lum(h):
    h = h.lstrip('#')[:6]; c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
def ratio(a, b):
    a, b = lum(a), lum(b); return (max(a, b) + 0.05) / (min(a, b) + 0.05)

PAIRS = [  # fg, bg, need, what
    ('text', 'bg', 4.5, 'Body text on the page'), ('textSecondary', 'bg', 4.5, 'Secondary text'),
    ('textTertiary', 'surface', 4.5, 'Tertiary text on cards'), ('textTertiary', 'bg', 4.5, 'Tertiary text on the page'),
    ('onAction', 'action', 4.5, 'Label on the red button'), ('accentText', 'surface', 4.5, 'Red text on cards'),
    ('accentText', 'bg', 4.5, 'Red text on the page'), ('onMoney', 'money', 4.5, 'Label on the money button'),
    ('error', 'surface', 4.5, 'Error text'), ('error', 'errorContainer', 4.5, 'Error text in a banner'),
    ('success', 'surface', 4.5, 'Success text'), ('success', 'successContainer', 4.5, 'Success text in a banner'),
    ('warning', 'surface', 4.5, 'Warning text'), ('info', 'surface', 4.5, 'Info text'),
    ('action', 'bg', 3.0, 'Red button against the page (shape)'), ('focus', 'bg', 3.0, 'Focus ring'),
    ('borderStrong', 'surface', 1.4, 'Field outline (paired with a label, decorative)'),
]
def contrast_rows():
    rows = []
    for fg, bg, need, what in PAIRS:
        for mode, P in (('Light', LIGHT), ('Dark', DARK)):
            r = ratio(P[fg], P[bg]); ok = r >= need
            rows.append(f'<tr><td>{what}</td><td>{mode}</td><td><span class="pair" style="color:{P[fg]};background:{P[bg]}">Aa</span> <code>{fg}</code> on <code>{bg}</code></td><td class="num">{r:.2f}</td><td class="num">{need:g}</td><td>{"Pass" if ok else "<b>Fail</b>"}</td></tr>')
    r = ratio('#FFFFFF', PALETTE['garnet'])
    rows.append(f'<tr><td>White on logo red, large type only</td><td>Both</td><td><span class="pair" style="color:#fff;background:{PALETTE["garnet"]}">Aa</span> <code>white</code> on <code>garnet</code></td><td class="num">{r:.2f}</td><td class="num">3</td><td>Pass at 24px+ or 19px bold. Use <code>action</code> for buttons.</td></tr>')
    return ''.join(rows)

# ---------------------------------------------------------------- drawings (our own)
DEFS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<linearGradient id="shade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".38" stop-color="#fff" stop-opacity=".08"/><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9fb2c0"/><stop offset=".45" stop-color="#222c36"/><stop offset="1" stop-color="#10161d"/></linearGradient>
<radialGradient id="rim"><stop offset="0" stop-color="#fff"/><stop offset=".75" stop-color="#b8bec5"/><stop offset="1" stop-color="#6d747c"/></radialGradient>
<radialGradient id="floor"><stop offset="0" stop-color="#000" stop-opacity=".34"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<linearGradient id="cloth" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbfbfb"/><stop offset=".6" stop-color="#c4c7ca"/><stop offset="1" stop-color="#8f9397"/></linearGradient>
</defs></svg>'''
def wheel(x):
    sp = ''.join(f'<path d="M{x} 168L{x+29*math.cos(math.radians(a)):.1f} {168+29*math.sin(math.radians(a)):.1f}"/>' for a in range(-90, 270, 36))
    return f'<circle cx="{x}" cy="168" r="43" fill="#15171a"/><circle cx="{x}" cy="168" r="31" fill="url(#rim)"/><circle cx="{x}" cy="168" r="26" fill="#2a2f35"/><g stroke="#d9dde2" stroke-width="5" stroke-linecap="round">{sp}</g><circle cx="{x}" cy="168" r="29" fill="none" stroke="#e8ebee" stroke-width="3"/><circle cx="{x}" cy="168" r="7" fill="#eef0f2"/>'
SEDAN = BODIES['sedan']
def car(cls='', paint=None):
    # AI-generated studio photo when available; the drawing is only a fallback
    red = paint is None or paint.lower() in ('#8d1f26', '#b3222b')
    name = 'side-red' if red else 'side-grey'
    if (BRAND / 'photos' / 'web' / f'{name}.jpg').exists():
        return f'<img class="car pcar {cls}" src="photos/web/{name}.jpg" alt="{"Red" if red else "Grey"} sedan, side view" loading="lazy" decoding="async">'
    return car_drawn(cls, paint)
def car_drawn(cls='', paint=None):
    st = f' style="--paint:{paint}"' if paint else ''
    return f'''<svg class="car {cls}"{st} viewBox="0 30 600 192" role="img" aria-label="Drawing of a sedan, standing in for a photo"><ellipse cx="305" cy="209" rx="296" ry="12" fill="url(#floor)"/>
<path d="{SEDAN}" style="fill:var(--paint,#8d1f26)"/><path d="{SEDAN}" fill="url(#shade)"/>
<path d="M202 97C234 74 266 61 320 59L324 96ZM334 59C388 58 422 69 461 95L337 96Z" fill="url(#glass)"/>
<path d="M58 124C190 108 420 104 562 119" stroke="#fff" stroke-opacity=".55" stroke-width="2.5" fill="none"/><path d="M194 152H420L416 167H196Z" fill="#000" opacity=".38"/>
<path d="M200 100C196 130 198 148 206 160M329 99L331 160M452 99C458 112 458 120 452 128" stroke="#000" stroke-opacity=".35" stroke-width="1.5" fill="none"/>
<path d="M290 112h24M406 112h24" stroke="#fff" stroke-opacity=".7" stroke-width="4" stroke-linecap="round"/><path d="M196 96l-4-11 22-3 3 14Z" style="fill:var(--paint,#8d1f26)"/>
<path d="M33 129L76 118L68 129L35 139Z" fill="#f4fbff"/><path d="M542 108L570 119L571 130L540 119Z" fill="#c9252d"/><path d="M33 152h40l-6 12H42Z" fill="#101215"/>{wheel(140)}{wheel(472)}</svg>'''
def covered(cls=''):
    if (BRAND / 'photos' / 'web' / 'covered-side.jpg').exists():
        return f'<img class="car pcov {cls}" src="photos/web/covered-side.jpg" alt="Sedan under a fitted grey car cover" loading="lazy" decoding="async">'
    return covered_drawn(cls)
def covered_drawn(cls=''):
    return f'''<svg class="car {cls}" viewBox="0 20 600 205" role="img" aria-label="Car under a cover"><ellipse cx="305" cy="210" rx="296" ry="13" fill="url(#floor)"/><circle cx="145" cy="188" r="25" fill="#17191c"/><circle cx="470" cy="188" r="25" fill="#17191c"/>
<path d="M22 196C30 148 52 122 104 110C148 101 172 94 200 79C240 49 292 40 342 43C408 47 446 70 488 91C546 99 574 122 584 196L552 188L530 205L498 183L455 193L420 207L372 188L318 204L262 187L214 206L178 184L120 190L88 207L58 186Z" fill="url(#cloth)"/>
<g stroke="#7f848a" stroke-opacity=".45" stroke-width="3" fill="none" stroke-linecap="round"><path d="M104 113C96 140 92 170 88 202M200 82C196 120 182 155 178 182M262 52C250 100 270 150 262 184M342 46C350 100 318 160 318 200M420 61C405 115 425 165 420 203M488 94C506 130 492 165 498 180M545 115C540 145 536 175 530 201"/></g></svg>'''
def ph(kind, cls='', label=True):
    return (f'<div class="ph {cls}"><svg viewBox="0 20 600 200" class="car" role="img" aria-label="{kind} placeholder"><path d="{BODIES[kind]}" fill="var(--ph-body)"/><circle cx="140" cy="169" r="40" fill="var(--ph-wheel)"/><circle cx="472" cy="169" r="40" fill="var(--ph-wheel)"/></svg>'
            + ('<span>Photo coming</span>' if label else '') + '</div>')
def plan_view():
    return '''<svg class="plan" viewBox="0 0 200 250" role="img" aria-label="Top view line drawing"><g fill="none" stroke="currentColor" stroke-width="1.4"><path d="M70 12C86 4 114 4 130 12C145 22 148 46 148 70V196C148 224 142 238 128 242C110 247 90 247 72 242C58 238 52 224 52 196V70C52 46 55 22 70 12Z"/><path d="M63 80C84 68 116 68 137 80L130 108C110 102 90 102 70 108ZM70 178C90 184 110 184 130 178L136 206C116 214 84 214 64 206ZM70 108V178M130 108V178M52 94L38 98V108L52 106M148 94L162 98V108L148 106"/><rect x="76" y="118" width="19" height="24" rx="6"/><rect x="105" y="118" width="19" height="24" rx="6"/><rect x="76" y="150" width="48" height="22" rx="6"/></g></svg>'''

def ic(name, cls='ic'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">' + ''.join(f'<path d="{d}"/>' for d in ICONS[name]) + '</g></svg>'
def gmark(bg=PALETTE['garnet'], fg='#fff', dot=None, size=28, rx=15):
    d = f'<circle cx="10.5" cy="10.5" r="3" fill="{dot}"/>' if dot else ''
    return f'<svg class="gm" width="{size}" height="{size}" viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" rx="{rx}" fill="{bg}"/><path d="{G}" fill="none" stroke="{fg}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>{d}</svg>'
def word(fill='currentColor', h=24, studio=None):
    w = WM['word_w'] + (8 + WM['studio_w'] if studio else 0)
    s = f'<path transform="translate({WM["word_w"]+8} {WM["base"]})" fill="{studio}" d="{WM["studio_d"]}"/>' if studio else ''
    return f'<svg class="wm" height="{h}" viewBox="0 8 {w+2:.1f} 36" aria-label="garnet{" studio" if studio else ""}"><path transform="translate(0 {WM["base"]})" fill="{fill}" d="{WM["word_d"]}"/>{s}</svg>'
def lockup(h=28, fill='currentColor', studio=None, mk=None):
    return f'<span class="lk">{mk or gmark(size=h)}{word(fill, h*0.78, studio)}</span>'

# ---------------------------------------------------------------- phone screens
def phone(body, caption, theme='lt', nav=None, studio=False):
    n = nav or ''
    if ' rx' in theme:  # reference-matched screens: clean status bar, sample label moves to the caption
        sig = '<b class="sig"><svg viewBox="0 0 18 12" width="17" height="11"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="5.5" width="3" height="6.5" rx="1"/><rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/></svg><svg viewBox="0 0 16 12" width="15" height="11"><path d="M8 11.5 5.6 9a3.4 3.4 0 0 1 4.8 0ZM3.4 6.8a6.5 6.5 0 0 1 9.2 0l-1.4 1.4a4.5 4.5 0 0 0-6.4 0ZM1 4.4a9.9 9.9 0 0 1 14 0l-1.4 1.4a7.9 7.9 0 0 0-11.2 0Z"/></svg><svg viewBox="0 0 26 12" width="24" height="11"><rect x=".5" y=".5" width="22" height="11" rx="3.2" fill="none" stroke="currentColor" opacity=".4"/><rect x="2.2" y="2.2" width="18.6" height="7.6" rx="1.8"/><path d="M24 4v4a2 2 0 0 0 0-4Z" opacity=".4"/></svg></b>'
        return f'<figure class="ph-fig"><div class="phone {theme}"><div class="status"><span>9:41</span>{sig}</div><div class="scr">{body}</div>{n}</div><figcaption>{caption}<small class="smp">Sample data. AI-generated stand-in photos.</small></figcaption></figure>'
    return f'<figure class="ph-fig"><div class="phone {theme}"><div class="status"><span>9:41</span><i></i></div><div class="scr">{body}</div>{n}<span class="sample">Sample data</span></div><figcaption>{caption}</figcaption></figure>'
def navbar(active='Home'):
    items = [('home', 'Home'), ('search', 'Search'), ('visits', 'Visits'), ('save', 'Saved'), ('account', 'Me')]
    return '<nav class="pnav">' + ''.join(f'<span class="{"on" if l == active else ""}">{ic(i)}{l if l == active else ""}</span>' for i, l in items) + '</nav>'
def tiles(items, cls='tiles'):
    return f'<div class="{cls}">' + ''.join(f'<div>{ic(i,"ic s")}<small>{a}</small><b>{b}</b></div>' for i, a, b in items) + '</div>'
SPECS = [('mileage', 'Mileage', '91,522'), ('car', 'Drive', 'RWD'), ('gearbox', 'Gearbox', 'Auto'), ('fuel', 'Fuel', 'Gas'), ('seats', 'Seats', '5'), ('time', 'Engine', '5.7 V8')]

EXTRA = {  # mockup-only glyphs on the same 24 grid
    'bell': ['M6 16v-5a6 6 0 0 1 12 0v5l1.5 2h-15Z', 'M10 20.5a2 2 0 0 0 4 0'],
    'grid': ['M4.5 4.5h5.5v5.5H4.5Z', 'M14 4.5h5.5v5.5H14Z', 'M4.5 14h5.5v5.5H4.5Z', 'M14 14h5.5v5.5H14Z'],
    'shield': ['M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6Z', 'M9 12l2 2 4-4'],
    'flame': ['M12 3c1 3 5 5 5 10a5 5 0 0 1-10 0c0-2.5 1.5-4 2.5-5 0 2 1 3 2 3 0-3-1-5.5.5-8Z'],
    'sparkle': ['M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8Z', 'M18.5 16l.7 1.8 1.8.7-1.8.7-.7 1.8-.7-1.8-1.8-.7 1.8-.7Z'],
    'cube': ['M12 3l8 4.5v9L12 21l-8-4.5v-9Z', 'M4 7.5l8 4.5 8-4.5', 'M12 12v9'],
    'chev-r': ['M9.5 6l6 6-6 6'], 'chev-d': ['M6 9.5l6 6 6-6'],
    'arrow-r': ['M5 12h14', 'M13 6l6 6-6 6'],
    'locate': ['M12 7.5a4.5 4.5 0 1 1 0 9 4.5 4.5 0 0 1 0-9Z', 'M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3'],
    'bolt': ['M13 2.5L5 14h6l-1 7.5 8-11.5h-6Z'],
    'pin': ['M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11Z', 'M12 7.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5Z'],
}
def xi(name, cls='ic s'):
    paths = EXTRA.get(name) or ICONS[name]
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">' + ''.join(f'<path d="{d}"/>' for d in paths) + '</g></svg>'
STAR = '<svg class="ic s" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.2l2.6 5.5 6 .7-4.4 4.1 1.2 5.9L12 16.5l-5.4 2.9 1.2-5.9-4.4-4.1 6-.7Z" fill="#F5B301"/></svg>'
def body(kind, paint='#8d1f26', cls='car'):
    return (f'<svg class="{cls}" viewBox="0 30 600 192" aria-hidden="true"><ellipse cx="305" cy="209" rx="290" ry="11" fill="url(#floor)"/>'
            f'<path d="{BODIES[kind]}" fill="{paint}"/><path d="{BODIES[kind]}" fill="url(#shade)"/>{wheel(140)}{wheel(472)}</svg>')
def _tiny(x, y, r):
    return f'<g transform="translate({x} {y}) rotate({r})"><rect x="-5" y="-9" width="10" height="18" rx="3.5" fill="#fff" stroke="#9aa0a6" stroke-width="1"/><rect x="-3.6" y="-5" width="7.2" height="4" rx="1.4" fill="#7d848b"/><rect x="-3.6" y="3" width="7.2" height="2.6" rx="1" fill="#7d848b"/></g>'
def lv_map():
    # stylised street map around the lot, drawn by hand (not a map-service tile)
    cars = _tiny(120, 132, 8) + _tiny(60, 200, -80) + _tiny(268, 112, 95) + _tiny(18, 176, 0) + _tiny(236, 168, -10)
    return ('<svg class="rx-map" viewBox="0 0 300 230" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
        '<rect width="300" height="230" fill="var(--map-bg)"/>'
        '<path d="M-10 150C40 140 70 160 110 150S170 120 210 130 280 170 320 160V250H-10Z" fill="var(--map-park)" opacity=".75"/>'
        '<path d="M205 20h60v42h-60Z M30 30h44v30H30Z" fill="var(--map-park)"/>'
        '<path d="M230 190c20-12 50-10 80 0v50h-80Z" fill="var(--map-water)"/>'
        '<g stroke="var(--map-road)" stroke-linecap="round" fill="none">'
        '<path d="M-10 92L320 70M-10 200L320 182M60 -10L80 240M150 -10L162 240M250 -10L236 240" stroke-width="9"/>'
        '<path d="M-10 40L320 22M-10 140L320 122M20 -10L36 240M110 -10L120 240M200 -10L196 240M285 -10L276 240M-10 175L320 155" stroke-width="4"/></g>'
        '<path d="M-10 118C60 112 120 100 180 104S270 96 320 92" stroke="var(--map-major)" stroke-width="7" fill="none"/>'
        '<g font-family="Manrope,sans-serif" font-size="6.5" fill="var(--map-label)" font-weight="600"><text x="22" y="141" transform="rotate(-3 22 141)">Spring Mountain Rd</text><text x="170" y="150" transform="rotate(86 170 150)">Wynn Rd</text><text x="214" y="170">Flamingo Rd</text></g>'
        + cars + '</svg>')
def wall_bg():
    return ('<svg class="rx-wall" viewBox="0 0 300 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs>'
        '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7FA9D6"/><stop offset=".55" stop-color="#C9DCEE"/><stop offset="1" stop-color="#EEF3F7"/></linearGradient>'
        '<linearGradient id="arc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".7" stop-color="#ECEBE8"/><stop offset="1" stop-color="#D9D7D3"/></linearGradient>'
        '<linearGradient id="flr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E4E3E0"/><stop offset="1" stop-color="#F4F3F1"/></linearGradient></defs>'
        '<rect width="300" height="300" fill="url(#sky)"/>'
        '<path d="M150 200C190 176 230 168 300 172V215H150Z" fill="#9DB1C2" opacity=".55"/>'
        '<path d="M220 205C245 190 270 186 300 190V215H220Z" fill="#7F96A8" opacity=".5"/>'
        '<path d="M-10 -10H118C132 70 190 128 310 150V215H-10Z" fill="url(#arc)"/>'
        '<path d="M118 -10C132 70 190 128 310 150" stroke="#fff" stroke-width="3" fill="none"/>'
        '<path d="M-10 150C60 140 110 150 160 172V215H-10Z" fill="#D6D4D0" opacity=".6"/>'
        '<path d="M-10 205H310V310H-10Z" fill="url(#flr)"/></svg>')
def interior():
    return '<svg viewBox="0 0 60 44" class="int" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="60" height="44" fill="#1d1f23"/><path d="M0 30C14 24 46 24 60 30V44H0Z" fill="#2d3036"/><circle cx="22" cy="24" r="11" fill="none" stroke="#5a5f66" stroke-width="3"/><circle cx="22" cy="24" r="3" fill="#5a5f66"/><rect x="38" y="12" width="16" height="9" rx="2" fill="#3c6f9a"/></svg>'


PHOTO_DIR = BRAND / 'photos' / 'web'
def photo(name, cls='pic', alt=''):
    """AI-generated stand-in photo, if it has been made; None otherwise."""
    if (PHOTO_DIR / f'{name}.jpg').exists():
        return f'<img class="{cls}" src="photos/web/{name}.jpg" alt="{alt}" loading="lazy" decoding="async">'
    return None

def s_home(theme='lt'):
    cats = [('suv', 'SUV', '6 cars', '#2B2E33'), ('sedan', 'Sedan', '9 cars', '#3A3E44'), ('pickup', 'Truck', '4 cars', '#59626b')]
    b = (lv_map()
        + f'<div class="rx-top"><div><small>Good morning,</small><h3>Find your<br>next drive</h3></div><div class="rx-tr"><span class="rx-gl">{xi("bell")}<i class="dot"></i></span><span class="rx-av">M</span></div></div>'
        + '<div class="rx-pin"><i></i><b>FlexRate Cars</b><span><i></i>23 cars on the lot</span></div>'
        + f'<span class="rx-gl rx-loc">{xi("locate")}</span>'
        + f'<div class="rx-book"><div class="rx-f">{xi("pin")}<div><small>Visit location</small><b>4625 Wynn Rd, Las Vegas</b></div></div><div class="rx-f">{xi("visits")}<div><small>Visit date &amp; time</small><b>Sat, 12 Dec · 10:30 AM</b></div></div><span class="rx-go">{xi("arrow-r")}</span></div>'
        + f'<div class="rx-cats"><div class="on"><span class="bx">{xi("grid")}</span><div><b>All Cars</b><small>23 cars</small></div></div>'
        + ''.join(f'<div>{photo("cat-" + k.replace("pickup", "truck"), "car") or body(k, c)}<b>{n}</b><small>{m}</small></div>' for k, n, m, c in cats) + '</div>'
        + f'<div class="rx-offer">{photo("offer-dusk", "rx-op") or body("sedan", "#1E2126", "car rx-oc")}<small>SPECIAL OFFER</small><span class="rx-lim">{xi("time")}Weekly plans</span><h4>Drive<br>Weekly<br><em>From $289</em></h4><p>Any car on the lot, by the week.</p><span class="rx-ab">{xi("arrow-r")}</span></div>'
        + f'<div class="row rx-h"><b>Available cars</b><small>View all {xi("chev-r")}</small></div>'
        + f'<div class="rx-chips"><i class="on">{xi("sparkle")}Recommended</i><i>Price: Low to High</i><i>Fuel Type{xi("chev-d")}</i></div>'
        + f'<div class="rx-list"><div class="rx-cc"><div class="im"><span class="pop">{xi("flame")}Popular</span><span class="hrt">{xi("save")}</span>{photo("side-red", "rx-ph", "Red sedan, side view") or car(paint="#8d1f26")}</div><div class="row"><b>2019 Dodge Charger R/T</b><span class="rx-ab dk">{xi("arrow-r")}</span></div></div>'
        + f'<div class="rx-cc"><div class="im">{photo("side-grey", "rx-ph", "Grey sedan, side view") or car(paint="#4a525a")}</div><div class="row"><b>2018 Nissan Altima SV</b></div></div></div>')
    nav = f'<nav class="rx-nav"><span class="on">{ic("home")}Home</span><span>{ic("search")}</span><span>{ic("visits")}</span><span>{ic("account")}</span></nav>'
    return phone(b, 'Home' + (' · dark' if theme == 'dk' else ''), theme + ' rx rxh', nav)

RX_SPECS = [('fuel', 'Fuel Type', 'Gasoline'), ('seats', 'Seat Capacity', '5 Seats'), ('bolt', 'Engine', '5.7L V8'),
            ('mileage', 'Mileage', '91,522 mi'), ('gearbox', 'Transmission', 'Automatic'), ('car', 'Drive', 'RWD')]
def s_car(theme='lt'):
    b = (f'<div class="rx-hero{" has-ph" if photo("hero-front34") else ""}">{photo("hero-front34", "rx-wall", "Red sedan in front of a curved white wall") or wall_bg()}<div class="row rx-hb"><span class="rx-gl">{xi("back")}</span><span class="rx-r"><span class="rx-gl">{xi("share")}</span><span class="rx-gl">{xi("save")}</span></span></div>'
        + f'<small class="rx-mk">DODGE</small><h1>Charger</h1><small class="rx-yr">2019 · R/T</small>{"" if photo("hero-front34") else car(paint="#B3222B", cls="rx-hc")}'
        + f'<div class="row rx-rt"><span>{STAR}4.9 <em>(100+ reviews)</em>{xi("chev-r")}</span><span class="rx-360">{xi("cube")}360° View{xi("chev-r")}</span></div></div>'
        + f'<div class="rx-pad"><div class="rx-th"><i class="on">{photo("hero-front34", "tp") or car(paint="#B3222B")}</i><i class="rv">{photo("rear34", "tp") or car(paint="#B3222B")}</i><i class="in">{photo("interior", "tp") or interior()}</i><i class="mo">{photo("side-red", "tp") or car(paint="#B3222B")}<b>+12</b></i></div>'
        + f'<div class="rx-ins"><span class="sh">{xi("shield")}</span><div><b>Vehicle history</b><small>Clean title · 1 owner</small></div><span class="ok">{xi("check")}Verified</span>{xi("chev-r")}</div>'
        + f'<div class="row rx-h"><b>Specifications</b><small>View all {xi("chev-r")}</small></div>'
        + '<div class="rx-sp">' + ''.join(f'<div>{xi(i)}<small>{l}</small><b>{v}</b></div>' for i, l, v in RX_SPECS) + '</div>'
        + f'<div class="rx-pb"><div><small>Cash price</small><strong>$22,900</strong></div><span class="btn">Test drive{xi("arrow-r")}</span></div></div>')
    return phone(b, 'Car page' + (' · dark' if theme == 'dk' else ''), theme + ' rx rxc')
def ref_pair():
    return '<div class="rx-pair">' + s_home() + s_car() + '</div>'

# ---------------------------------------------------------------- Garnet Studio photo app, direction B: one question per screen
BGS = [('show', 'Showroom'), ('white', 'White'), ('ink', 'Studio'), ('dusk', 'Dusk')]
def cut(name='front34'):
    return f'<img class="bf-car" src="photos/cutout/{name}.png" alt="Car with the background removed">'
def bf_prog(n):
    return '<div class="bf-prog">' + ''.join(f'<i class="{"on" if i < n else ""}"></i>' for i in range(4)) + '</div>'
def bf_sw(on):
    return '<div class="bf-sw">' + ''.join(f'<span class="{"on" if k == on else ""}"><i class="bf-{k}"></i>{l}</span>' for k, l in BGS) + '</div>'
def bf_head(n, title, sub):
    return f'{bf_prog(n)}<div class="bf-h"><h3>{title}</h3><small>{sub}</small></div>'
def bf_screen(body, cta, caption, theme):
    return phone(f'<div class="bf-body">{body}</div><div class="bf-cta">{cta}</div>', caption + (' · dark' if theme == 'dk' else ''), theme + ' rx bf')
def b_add(theme='lt'):
    b = (bf_head(1, 'Add a car photo', 'We remove the background for you.')
         + f'<div class="bf-drop"><span class="bx">{ic("camera")}</span><b>Take a photo</b><small>Whole car in frame. Side or front corner works best.</small></div>')
    return bf_screen(b, '<span class="btn wide">Open camera</span><span class="btn ghost wide">Choose from photos</span>', '1 · Add a photo', theme)
def b_check(theme='lt'):
    b = (bf_head(2, 'Check the cut-out', 'Step 2 of 4')
         + f'<div class="bf-cv bf-check">{cut()}</div>'
         + f'<div class="bf-ok">{ic("check","ic s")}Background removed</div>'
         + '<small class="bf-note">Edges look rough? Tap Fix edges and brush over them.</small>')
    return bf_screen(b, '<span class="btn wide">Looks good</span><span class="btn ghost wide">Fix edges</span>', '2 · Check the cut-out', theme)
def b_bg(theme='lt', on='ink'):
    b = (bf_head(3, 'Pick a background', 'Step 3 of 4')
         + f'<div class="bf-cv bf-{on}">{cut("side-red")}</div>' + bf_sw(on))
    return bf_screen(b, '<span class="btn wide">Next</span>', '3 · Pick a background', theme)
def b_post(theme='lt'):
    b = (bf_head(4, 'Make a post?', 'Optional. You can skip this.')
         + f'<div class="bf-post"><div class="bf-cv bf-dusk">{cut()}</div><p><b>Just in: 2019 Dodge Charger R/T.</b> Come see it at FlexRate Cars on Wynn Rd.</p></div>'
         + '<div class="bf-chips"><i class="on">Square</i><i>Story</i><i>Edit text</i></div>')
    return bf_screen(b, '<span class="btn wide">Share post</span><span class="btn ghost wide">Skip, save photo</span>', '4 · Post, or skip', theme)
def bf_flow(theme='lt'):
    return '<div class="phones bf-flow">' + b_add(theme) + b_check(theme) + b_bg(theme) + b_post(theme) + '</div>'

def s_reveal():
    b = f'''<div class="stage-dk"><div class="row"><span class="lk sm">{gmark(size=24)}{word(fill="#F4F3F1", h=16)}</span><span class="plate"><small>STOCK</small>G0151</span></div>
<small class="eb red">NEW ARRIVAL</small><h3 class="hl">Uncovering<br>Friday, 10 AM.</h3><small>4625 Wynn Road, Las Vegas</small><div class="unveil">{covered()}</div>
<div class="two"><div><b>Sedan · 2021</b><small>Make and price on Friday</small></div><div><b>3 days</b><small>until the cover comes off</small></div></div>
<span class="btn wide">Notify me</span><span class="btn ghost wide">Book a Friday visit</span></div>'''
    return phone(b, 'Just arrived reveal', 'dk')
def s_visit():
    days = ''.join(f'<i class="{"on" if d == "Fri" else ""}"><small>{d}</small><b>{n}</b></i>' for d, n in [('Wed', 9), ('Thu', 10), ('Fri', 11), ('Sat', 12), ('Sun', 13)])
    times = ''.join(f'<i class="{"on" if t == "2:00" else ""}">{t}</i>' for t in ['11:00', '12:30', '2:00', '3:30', '5:00', '6:30'])
    b = f'''<div class="row"><span class="cb">{ic("back","ic s")}</span><b>Book a visit</b><span></span></div>
<div class="mini">{car(paint="#8d1f26")}<div><b>2019 Charger R/T</b><small>Stock G0142</small></div></div>
<b>December</b><div class="days">{days}</div><b>Time</b><div class="times">{times}</div>
<div class="sumc"><div class="row"><small>Where</small><b>4625 Wynn Rd</b></div><div class="row"><small>With</small><b>Sales team</b></div><div class="row"><small>Bring</small><b>Driver licence</b></div></div>
<span class="btn wide">Book Friday 2:00</span><small class="c">Free to cancel. We text you a reminder.</small>'''
    return phone(b, 'Book a visit')
def s_money():
    rows = [('Cash price', '$22,900'), ('Documentation fee', '$499'), ('Title and registration', 'about $310'), ('Sales tax, Clark County', 'about $1,915')]
    b = f'''<div class="row"><span class="cb">{ic("back","ic s")}</span><b>Price breakdown</b><span></span></div>
<div class="mini">{car(paint="#8d1f26")}<div><b>2019 Charger R/T</b><small>Stock G0142</small></div></div>
<div class="ledger">{"".join(f'<div class="row"><small>{a}</small><b class="num">{v}</b></div>' for a, v in rows)}<div class="row tot"><b>Estimated total</b><strong class="pr num">$25,624</strong></div></div>
<div class="note-b">{ic("info","ic s")}<span>Estimates. Your final figures are on the buyer's order before you sign.</span></div>
<div class="locked"><b>Monthly payment</b><small>Not shown. Payment and down-payment figures stay off until the disclosure text passes legal review.</small></div>
<span class="btn money wide">Ask about financing</span><span class="btn ghost wide">Book a test drive</span>'''
    return phone(b, 'Money screen: ink, no red')
def s_rent():
    b = f'''<div class="row"><span class="cb">{ic("back","ic s")}</span><b>Rent weekly</b><span></span></div>
<div class="mini">{car(paint="#c9cdd3")}<div><b>2018 Nissan Altima SV</b><small>From $289 a week</small></div></div>
<label class="lab">Pick-up<span class="inp">Mon 15 Dec, 10:00</span></label>
<label class="lab">Return<span class="inp focus">Mon 22 Dec, 10:00</span></label>
<label class="lab err">Driver licence expiry<span class="inp">19 Dec 2026</span><em>{ic("error","ic s")}Your licence expires before the return date. Pick an earlier return or renew first.</em></label>
<div class="ledger"><div class="row"><small>Weekly rate</small><b class="num">$289</b></div><div class="row"><small>Refundable deposit</small><b class="num">$300</b></div></div>
<span class="btn wide">Send request</span><small class="c">Insurance, mileage and deposit terms are confirmed before you pay.</small>'''
    return phone(b, 'Rent request with an error')
def s_capture():
    b = f'''<div class="cam"><div class="row"><span class="chip-d">{ic("close","ic s")}</span><span class="chip-d">3 of 12 · Front three-quarter, left</span></div>
<div class="vf"><svg viewBox="0 20 600 200" class="ghost"><path d="{SEDAN}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="10 8"/></svg>{car(paint="#59626b")}<i class="lvl"></i></div>
<div class="checks"><span class="ok">{ic("check","ic s")}Level</span><span class="ok">{ic("check","ic s")}Whole car</span><span class="warn">{ic("error","ic s")}Glare on bonnet</span></div>
<div class="shut"><span class="thumb">{car(paint="#59626b")}</span><span class="sh"><i></i></span><span class="chip-d">{ic("upload-queue","ic s")} 2 queued</span></div>
<small class="c">Offline. Photos upload when you are back on Wi-Fi.</small></div>'''
    return phone(b, 'Studio · guided capture', 'dk')
def s_proof():
    b = f'''<div class="row"><span class="lk sm">{gmark(bg="#121214", dot="#E5333B", size=24)}{word(h=16, studio="#6E6F75")}</span><small>3 of 12</small></div>
<h3 class="hl sm">Proof view</h3>
<div class="wipe" style="--v:52%"><div class="st studio">{car(paint="#59626b")}</div><div class="st lot">{car(paint="#59626b")}</div><i class="handle"></i><small class="tag l">Studio</small><small class="tag r">Original</small></div>
<div class="proofgrid"><div class="draw">{plan_view()}</div><ul>
<li>{ic("check","ic s")}<span><small>Car pixels</small><b>Unchanged</b></span></li>
<li>{ic("check","ic s")}<span><small>Background</small><b>Replaced</b></span></li>
<li>{ic("check","ic s")}<span><small>Shadow</small><b>Added</b></span></li>
<li>{ic("info","ic s")}<span><small>Plate</small><b>Covered</b></span></li></ul></div>
<div class="badge-ok">{ic("proof","ic s")}Car unchanged · background only</div>
<span class="btn wide">Approve photo</span>'''
    return phone(b, 'Studio · proof view')
def s_pack():
    b = f'''<div class="row"><span class="cb">{ic("back","ic s")}</span><b>Listing pack</b><small class="lnk">Edit</small></div>
<div class="vin">{ic("vin-scan","ic s")}<span><small>VIN</small><b class="num">2C3CDXCT9KH5XXXXX</b></span></div>
<div class="grid12">{"".join(f'<i>{car(paint="#8d1f26")}</i>' for _ in range(8))}</div>
<div class="tiles three"><div><small>Year</small><b>2019</b></div><div><small>Trim</small><b>R/T</b></div><div><small>Engine</small><b>5.7 V8</b></div></div>
<div class="seg sm"><i class="on">English</i><i>Español</i></div>
<p class="desc">2019 Dodge Charger R/T, 91,522 miles, rear-wheel drive, 5.7 V8. Inspected on Wynn Road. Cash price $22,900 plus tax and fees.</p>
<span class="btn wide">Export pack</span>'''
    return phone(b, 'Studio · VIN and listing pack')
def s_post():
    b = f'''<div class="row"><span class="cb">{ic("back","ic s")}</span><b>Post</b><small class="lnk">Size</small></div>
<div class="mini-post"><small class="eb red">JUST ARRIVED</small><b>Charger</b><small>R/T · 2019 · 91,522 mi</small>{car(paint="#8d1f26")}<div class="row"><strong class="num">$22,900</strong><span class="lk xs">{gmark(size=14)}{word(h=9)}</span></div></div>
<div class="chips sm"><i class="on">4:5 feed</i><i>Square</i><i>Story</i><i>Link</i></div>
<div class="share"><div class="row"><b>Instagram</b><i class="sw on"></i></div><div class="row"><b>Facebook Page</b><i class="sw on"></i></div><div class="row"><b>Marketplace</b><small>Share sheet</small></div></div>
<span class="btn wide">Publish to 2</span>'''
    return phone(b, 'Studio · poster and publish')
def s_paywall():
    plans = [('Demo', 'Free', '3 cars, watermark', ''), ('Dealer', '$39 a month', '40 cars, your logo, posts', 'on'), ('Lot', '$99 a month', '150 cars, team of 5', '')]
    b = f'''<div class="row"><span class="cb">{ic("close","ic s")}</span><span class="lk sm">{gmark(bg="#121214", dot="#E5333B", size=24)}{word(h=16, studio="#6E6F75")}</span><span></span></div>
<h3 class="hl sm">Keep shooting.</h3><small>Your 3 demo cars are done. Pick a plan to keep going.</small>
{"".join(f'<div class="plan-c {o}"><div class="row"><b>{n}</b><strong class="num">{p}</strong></div><small>{d}</small></div>' for n, p, d, o in plans)}
<div class="note-b">{ic("info","ic s")}<span>Failed photos never use a credit. Cancel in your phone's subscription settings.</span></div>
<span class="btn money wide">Start Dealer plan</span><small class="c">Sample prices.</small>'''
    return phone(b, 'Studio · plans: money uses ink')

# ---------------------------------------------------------------- social templates
SOCIAL = [
    ('feed-just-arrived', 1080, 1350, 'Feed post 1080 × 1350'),
    ('square-rent-weekly', 1080, 1080, 'Square post 1080 × 1080'),
    ('story-unveil', 1080, 1920, 'Story 1080 × 1920'),
    ('link-card', 1200, 630, 'Link preview 1200 × 630'),
]
SOCIAL_CSS = '''@font-face{font-family:Manrope;src:url("../../fonts/Manrope%5Bwght%5D.ttf") format("truetype");font-weight:200 800}
*{box-sizing:border-box;margin:0}html,body{width:var(--w);height:var(--h);overflow:hidden}
body{font-family:Manrope,system-ui,sans-serif;color:#121214;background:#F4F3F1;-webkit-font-smoothing:antialiased}
.p{position:relative;width:var(--w);height:var(--h);overflow:hidden;display:flex;flex-direction:column}
.cyc{background:linear-gradient(180deg,#ECEAE7 0,#ECEAE7 63%,#D8D5D1 63%,#E2DFDB 100%)}
.eb{font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#C4252E}
.h{font-weight:800;letter-spacing:-.045em;line-height:.92}
.sub{font-weight:600;color:#55565C}
.car{display:block;width:100%;height:auto}
.btn{display:inline-flex;align-items:center;font-weight:700;border-radius:999px;background:#D02A33;color:#fff}
.tiles{display:grid;grid-template-columns:repeat(3,1fr)}.tiles div{background:#fff;border-radius:24px;display:grid}.tiles small{color:#6E6F75;font-weight:600}.tiles b{font-weight:800}
.num{font-variant-numeric:tabular-nums}
.foot{display:flex;justify-content:space-between;align-items:center}
.sample{position:absolute;font-weight:700;color:#6E6F75;letter-spacing:.04em;text-transform:uppercase}
.dk{background:#0E0E10;color:#F4F3F1}.dk .sub{color:#A2A3A8}.dk .eb{color:#FF6B70}
'''
def social_page(key, w, h, body):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Garnet {key}</title>'
            f'<style>:root{{--w:{w}px;--h:{h}px}}{SOCIAL_CSS}</style></head><body>{DEFS}{body}</body></html>\n')
def social_bodies():
    W = lambda h, fill='#121214', studio=None: word(fill, h, studio)
    feed = f'''<div class="p cyc" style="padding:72px 72px 64px">
<div class="foot"><span class="eb" style="font-size:30px">Just arrived</span><span style="display:flex;gap:14px;align-items:center">{gmark(size=64)}{W(54)}</span></div>
<h1 class="h" style="font-size:210px;margin-top:40px">Charger</h1><p class="sub" style="font-size:40px;margin-top:18px">R/T · 2019 · 91,522 miles</p>
<div style="margin:auto -40px 0">{car(paint="#8d1f26")}</div>
<div class="tiles" style="gap:16px;margin-top:28px">{"".join(f'<div style="padding:22px 26px"><small style="font-size:24px">{a}</small><b style="font-size:38px">{b}</b></div>' for a, b in [("Drive", "RWD"), ("Engine", "5.7 V8"), ("Gearbox", "Auto")])}</div>
<div class="foot" style="margin-top:36px"><div><small class="sub" style="font-size:26px">Cash price</small><div class="h num" style="font-size:84px;letter-spacing:-.03em">$22,900</div></div><span class="btn" style="font-size:34px;padding:26px 40px">Book a test drive</span></div>
<p class="sub" style="font-size:24px;margin-top:22px">4625 Wynn Road, Las Vegas · Plus tax, title and fees</p>
<span class="sample" style="font-size:20px;right:72px;bottom:24px">Sample listing</span></div>'''
    square = f'''<div class="p" style="padding:72px;background:#F4F3F1">
<div class="foot"><span style="display:flex;gap:14px;align-items:center">{gmark(size=64)}{W(54)}</span><span class="eb" style="font-size:28px">Rent weekly</span></div>
<h1 class="h" style="font-size:118px;margin-top:44px">A car for<br>the week.</h1>
<div style="margin:24px -30px 0">{car(paint="#c9cdd3")}</div>
<div class="foot" style="margin-top:auto;align-items:flex-end"><div><small class="sub" style="font-size:26px">2018 Nissan Altima SV, from</small><div class="h num" style="font-size:96px;letter-spacing:-.03em">$289<span style="font-size:44px;letter-spacing:0"> / week</span></div></div><span class="btn" style="font-size:32px;padding:24px 38px">Ask for dates</span></div>
<p class="sub" style="font-size:22px;margin-top:22px">Deposit, insurance and mileage terms apply. Ask before you book.</p>
<span class="sample" style="font-size:20px;right:72px;bottom:24px">Sample rate</span></div>'''
    story = f'''<div class="p dk" style="padding:140px 80px 120px;background:radial-gradient(110% 60% at 50% 58%,#2A2A2E 0,#0E0E10 70%)">
<div style="display:flex;gap:16px;align-items:center;justify-content:center">{gmark(size=80)}{W(66, "#F4F3F1")}</div>
<p class="eb" style="font-size:32px;text-align:center;margin-top:120px">New arrival</p>
<h1 class="h" style="font-size:150px;text-align:center;margin-top:24px">Uncovering<br>Friday.</h1>
<p class="sub" style="font-size:40px;text-align:center;margin-top:28px">10 AM · 4625 Wynn Road</p>
<div style="margin:auto -50px 0">{covered()}</div>
<p class="sub" style="font-size:36px;text-align:center;margin-top:60px">A 2021 truck. Make and price on Friday.</p>
<div style="display:flex;justify-content:center;margin-top:56px"><span class="btn" style="font-size:38px;padding:30px 52px">Turn on alerts</span></div>
<span class="sample" style="font-size:22px;left:0;right:0;text-align:center;bottom:48px">Sample post</span></div>'''
    link = f'''<div class="p cyc" style="padding:56px 64px;flex-direction:row;gap:24px">
<div style="display:flex;flex-direction:column;width:46%;min-width:0"><span style="display:flex;gap:12px;align-items:center">{gmark(size=56)}{W(46)}</span>
<span class="eb" style="font-size:22px;margin-top:auto">Just arrived</span><h1 class="h" style="font-size:112px;margin-top:10px">Charger</h1><p class="sub" style="font-size:28px;margin-top:12px">R/T · 2019 · 91,522 mi</p>
<div class="h num" style="font-size:60px;letter-spacing:-.03em;margin-top:22px">$22,900</div><p class="sub" style="font-size:20px;margin-top:6px">Cash price, plus tax and fees</p></div>
<div style="flex:1;display:flex;align-items:center;margin-right:-60px">{car(paint="#8d1f26")}</div>
<span class="sample" style="font-size:16px;right:40px;bottom:20px">Sample listing</span></div>'''
    return {'feed-just-arrived': feed, 'square-rent-weekly': square, 'story-unveil': story, 'link-card': link}

def build_social(render):
    out = BRAND / 'templates' / 'social'; out.mkdir(parents=True, exist_ok=True)
    bodies = social_bodies()
    chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    for key, w, h, _ in SOCIAL:
        f = out / f'{key}.html'; f.write_text(social_page(key, w, h, bodies[key]))
        if render:
            (out / 'png').mkdir(exist_ok=True)
            for scale, suffix in ((1, ''), (2, '@2x')):
                subprocess.run([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                                f'--force-device-scale-factor={scale}', f'--window-size={w},{h}', '--virtual-time-budget=3000',
                                f'--screenshot={out / "png" / f"{key}{suffix}.png"}', f.as_uri()], check=True, capture_output=True)

# ---------------------------------------------------------------- page
# Format: top bar, dark cover with a signature object, sticky numbered contents, numbered two-tone chapters,
# specimen tiles with caption strips, do/don't cards, token cards, AI pack, tokens, audit.
CSS = (BRAND / 'guideline.css').read_text()

def a(u, t): return f'<a href="{u}">{t}</a>'
def eb(t, cls=''): return f'<p class="g-eb {cls}">{t}</p>'
def table(head, rows, cls=''):
    return f'<div class="tscroll {cls}"><table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table></div>'
def cards(items, cols=''):
    """items: (label, title, text)"""
    return f'<div class="g-cards {cols}">' + ''.join(f'<div class="g-card">{eb(l)}<h3>{t}</h3><p>{d}</p></div>' for l, t, d in items) + '</div>'
def spec(inner, left, right='', cls=''):
    return f'<figure class="g-spec {cls}"><div class="g-spec-in">{inner}</div><figcaption><span>{left}</span><span>{right}</span></figcaption></figure>'
def dodont(do, dont):
    li = lambda xs: '<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
    return f'<div class="g-dd"><div class="g-card do">{eb("Do", "ok")}{li(do)}</div><div class="g-card dont">{eb("Don’t", "no")}{li(dont)}</div></div>'
def sub(t): return f'<h3 class="g-sub">{t}</h3>'
def note(t): return f'<p class="note">{t}</p>'

CHAPTERS = []
def chapter(id_, title, dim, bright, lede, body):
    n = len(CHAPTERS) + 1
    CHAPTERS.append((id_, title))
    return (f'<section class="g-ch" id="{id_}">{eb(f"{n:02d} · {title}")}'
            f'<h2>{bright}</h2><p class="g-lede">{lede}</p>{body}</section>')

def on_colour(h):  # pick label colour for text set inside a swatch
    return '#121214' if lum(h) > 0.32 else '#F4F3F1'
def swcard(name, hexv, role, var, use):
    return (f'<div class="g-sw"><div class="g-sw-chip" style="background:{hexv};color:{on_colour(hexv)}"><span>{name}</span><span>{hexv.upper()}</span></div>'
            f'<div class="g-sw-b"><b>{role}</b><code>{var}</code><p>{use}</p></div></div>')

ROLE_USE = {
    'bg': 'Page and app background.', 'surface': 'Cards, tiles, sheets.', 'surfaceSunken': 'Inset areas, code, table heads.',
    'surfaceInverse': 'Selected chips and dates.', 'text': 'All main text.', 'textSecondary': 'Leads and helper lines.',
    'textTertiary': 'Labels, captions, the dim half of headlines.', 'textInverse': 'Text on inverse surfaces.',
    'border': 'Hairlines between rows.', 'borderStrong': 'Field outlines, ghost buttons.',
    'action': 'The one red button per screen.', 'onAction': 'Label on the red button.', 'actionPressed': 'Pressed state of the red button.',
    'accentText': 'Red as text: eyebrows, links in promos.', 'money': 'Buttons on price, payment, credit and plan screens.',
    'onMoney': 'Label on the money button.', 'focus': 'Focus rings and the active field.',
    'error': 'Errors, with an icon and words.', 'errorContainer': 'Error banners.', 'success': 'Done, proof passed.',
    'successContainer': 'Success banners, proof badge.', 'warning': 'Capture warnings like glare.', 'warningContainer': 'Warning banners.',
    'info': 'Estimates and notes.', 'infoContainer': 'Info banners.',
}

def ai_pack():
    L = ['# Garnet brand pack v1 (for AI tools)', '',
         'Garnet is the proposed new name for FlexRate Cars, an independent used car dealer at 4625 Wynn Rd, Las Vegas.',
         'Products: Garnet Studio, the photo app (add a car photo, remove the background, pick a new background, optionally make a social post), and later the website.',
         'Status: draft for owner approval. The name has not been trademark-cleared.', '',
         '## Look',
         f'- Background showroom {LIGHT["bg"]}, white cards {LIGHT["surface"]}, text ink {LIGHT["text"]}. Dark mode: night {DARK["bg"]}, surfaces {DARK["surface"]}, text {DARK["text"]}.',
         f'- One red. Logo red {PALETTE["garnet"]}. Buttons {LIGHT["action"]} with white labels. Red text {LIGHT["accentText"]} (dark mode {DARK["accentText"]}).',
         '- Red is only for browse and booking actions (one red button per screen), the selected tab, the JUST ARRIVED eyebrow and the logo.',
         f'- Never red on money, payment, credit or plan screens: use ink buttons ({LIGHT["money"]}). Prices are always ink.',
         f'- Errors are mulberry {LIGHT["error"]} (dark {DARK["error"]}) with an icon and words, never red.',
         '- Type: Manrope only. Headlines 800 weight, tight tracking (-3% to -5%). Body 500, 16px minimum in apps. Tabular figures for prices and miles.',
         '- Shapes: pill buttons and chips, 12px spec tiles, 16px cards, 24px sheets. Floating ink pill tab bar.',
         '- Logo: white single-stroke G on a red rounded tile, plus lowercase "garnet" wordmark. Never recolour, stretch, outline or uppercase it.',
         '- Garnet Studio: ink tile, white G, small red dot top left.',
         '- Cars: real photos of the real car on a showroom floor (wall #ECEAE7, floor #D8D5D1). Only the background may change. Drawings are placeholders labelled "Photo coming".', '',
         '## Voice',
         '- Quick, upbeat, straight. Say the number: price, miles, time, address. Short sentences. Verbs on buttons.',
         '- English and Spanish (Latin American, tú) on the same level.',
         '- Tagline: "Find your next drive." / "Encuentra tu próximo auto."',
         '- Never: "guaranteed approval", "everyone approved", "no credit check", "cheap", "AI magic", "perfect condition", claims about other dealers.',
         '- Never print monthly payment, down payment or APR without legal-approved disclosures. Mark demo prices "Sample".', '',
         '## Check before using output',
         '- One red action per screen, none on money screens. Errors not red.',
         '- Manrope only, no second typeface. No emoji.',
         '- Every price labelled (cash price, plus tax, title and fees). No payment figures.',
         '- No stock car photos, no other companies\' logos, no people without consent.']
    return '\n'.join(L) + '\n'

def page():
    CHAPTERS.clear()
    S = []
    # 01 idea
    S.append(chapter('idea', 'The idea', '', 'Every car priced before you visit',
        'Garnet is the used car dealer on Wynn Road that puts the whole price, the real car and a real person in front of you before you drive over, in English and Spanish. The brand has to prove that promise on every screen.',
        cards([('Whole price', 'Price first, always.', 'Cash price on every car. Fees and tax as labelled estimates. Payment figures only after legal review.'),
               ('Real car', 'The car you will see.', 'Real photos of the real car. Studio photos change the background only, and the proof view shows it.'),
               ('Two ways to drive', 'Buy or rent weekly.', 'One team for both. Rental terms written down before anyone pays.'),
               ('Two languages', 'English and Spanish.', 'Every screen, message and post ships in both, on the same level.')], 'four')
        + cards([('Who it is for', 'Everyday drivers in Las Vegas.', 'Buyers rebuilding credit, gig drivers who rent by the week, truck and work buyers, enthusiasts who want detail. Hypotheses to check against real sales.'),
                 ('Replaces', 'Sunlane and the FRC mountain logo.', 'Garnet replaces the working identity in docs/strategy and the current navy and bronze FRC mark.')], 'two')
        + '<p class="g-line"><b>Personality:</b> quick, upbeat and straight. The best salesperson on the lot, who answers the question you asked first.</p>'))

    # 02 name
    S.append(chapter('name', 'Name', '', 'Garnet for the dealer, Garnet Studio for the app',
        'Garnet is the brand customers meet: the dealership, its posts and the website. Garnet Studio is the photo app. It removes the background from a car photo, puts in a new one and can turn the result into a social post.',
        f'''<div class="g-grid two">{spec(lockup(40), "Master brand", "Dealer, posts, website")}{spec(lockup(40, studio="var(--text-tertiary)", mk=gmark(bg="#121214", dot="#E5333B", size=40)), "App brand", "Garnet Studio, the photo app")}</div>'''
        + table(['Thing', 'Name', 'Rule'], [
            ['Store listing, studio app', '<b>Garnet Studio: Car Photos</b>', 'Never "AI" in the name.'],
            ['App steps', 'Add photo, Check cut-out, Background, Post', 'Plain words that say what they do.'],
            ['In running text', 'Garnet, Garnet Studio', 'Capital G in sentences. Only the logo is lowercase.'],
            ['Transition', 'Garnet, formerly FlexRate Cars', '12 months on the website, Google profile, signs and receipts.'],
            ['Legal name', 'Unchanged for now', 'Stays until the owner and a lawyer decide. A Clark County fictitious firm name filing is the likely step, to confirm.']])
        + f'''<div class="g-alert">{eb("Name check · not cleared", "no")}<p>No USPTO or Nevada trademark search has been done. <b>A Pennsylvania dealer group already trades as Garnet</b>: Garnet Volkswagen in West Chester, Garnet Audi and VW Reading in Leesport, and a Garnet Ford listing on Cars.com. Same trade, another state. Garnet Studio, sold nationwide, is the more exposed of the two. Get an attorney clearance search before paying for signs, wraps or store listings.</p>
<p class="src">Sources: {a("https://www.kbb.com/dealers/west-chester-pa/1339239/garnet-volkswagen/", "Garnet Volkswagen, KBB")} · {a("https://www.kbb.com/dealers/leesport-pa/74297121/garnet-audi-reading-and-garnet-vw-reading", "Garnet Audi and VW Reading, KBB")} · {a("https://www.cars.com/dealers/107097/garnet-ford/", "Garnet Ford, Cars.com")}. Searched 4 December 2026. drivegarnet.com and garnetdrive.com showed unregistered that day; nothing was registered or bought.</p></div>'''))

    # 03 logo
    misuse = [
        ('Recoloured', f'<svg viewBox="0 0 48 48" width="56"><rect width="48" height="48" rx="15" fill="#2457C5"/><path d="{G}" fill="none" stroke="#fff" stroke-width="5.5" stroke-linecap="round"/></svg>'),
        ('Stretched', f'<svg viewBox="0 0 48 48" width="84" height="48" preserveAspectRatio="none"><rect width="48" height="48" rx="15" fill="#E5333B"/><path d="{G}" fill="none" stroke="#fff" stroke-width="5.5" stroke-linecap="round"/></svg>'),
        ('Rotated', f'<svg viewBox="0 0 48 48" width="56" style="transform:rotate(-14deg)"><rect width="48" height="48" rx="15" fill="#E5333B"/><path d="{G}" fill="none" stroke="#fff" stroke-width="5.5" stroke-linecap="round"/></svg>'),
        ('Outlined', f'<svg viewBox="-4 -4 56 56" width="60"><rect width="48" height="48" rx="15" fill="none" stroke="#E5333B" stroke-width="2"/><path d="{G}" fill="none" stroke="#E5333B" stroke-width="5.5" stroke-linecap="round"/></svg>'),
        ('Uppercase', '<b style="font-size:26px;letter-spacing:.04em">GARNET</b>'),
        ('Red on red', f'<span style="background:#E5333B;padding:8px;border-radius:12px;display:inline-flex">{gmark(size=40)}</span>'),
    ]
    S.append(chapter('logo', 'Logo', '', 'A white G on a garnet tile',
        'The mark is a single-stroke G with round ends on a 48-unit tile with a 15-unit corner. The wordmark is lowercase <b>garnet</b>, Manrope ExtraBold at −3.5% tracking, outlined so it renders the same everywhere.',
        f'''<div class="g-grid logo3">{spec(inline_svg("logo/garnet-lockup.svg", "big", "Garnet logo"), "Primary · on showroom", "garnet-lockup.svg", "lt")}
{spec(inline_svg("logo/garnet-lockup-reversed.svg", "big", "Garnet logo reversed"), "Reversed · on night", "garnet-lockup-reversed.svg", "dk")}
{spec(inline_svg("logo/garnet-mark-white.svg", "m96"), "Mark on red ground · rare", "garnet-mark-white.svg", "rd")}</div>
<div class="g-grid two">{spec(f'<div class="cs">{inline_svg("logo/garnet-lockup.svg", "w260")}</div>', "Clear space = ¼ tile height on every side", "min 96 px wide · 25 mm", "lt")}
{spec(f'<div class="appset"><span class="ios">{inline_svg("app-icons/garnet-ios-1024.svg", "ai")}</span><span class="ios">{inline_svg("app-icons/garnet-studio-ios-1024.svg", "ai")}</span><span class="sizes">{gmark(size=32)}<small>32 px</small>{gmark(size=20, rx=12)}<small>20 px</small></span></div>', "App icons · Garnet and Garnet Studio", "app-icons/*.svg", "lt")}</div>
<div class="g-grid three">{spec(inline_svg("logo/garnet-studio-lockup.svg", "w260"), "Studio lockup · ink tile, red record dot", "garnet-studio-lockup.svg", "lt")}
{spec(inline_svg("logo/garnet-stacked.svg", "w120"), "Stacked · square spaces", "garnet-stacked.svg", "lt")}
{spec(inline_svg("logo/garnet-wordmark.svg", "w200"), "Wordmark alone · mark nearby", "garnet-wordmark.svg", "lt")}</div>
{dodont(["Use the SVG files. Never retype the wordmark.", "Red tile first. Ink tile when one colour is all you have. White tile on dark or on photos.", "Lockup in app headers, website, signs and documents. Mark alone for app icons, avatars and favicons.", "Minimum sizes: mark 20 px or 8 mm, lockup 96 px or 25 mm."],
        ["Recolour, stretch, rotate, outline or shadow the mark.", "Uppercase the wordmark. In running text, write Garnet.", "Put the red tile on red or on a busy photo.", "Add the red dot to anything but Garnet Studio."])}
<div class="misuse">{"".join(f'<div><span class="x">{m}</span><small>{t}</small></div>' for t, m in misuse)}</div>
{table(["Platform", "File", "Rule"], [["iOS", "<code>garnet-ios-1024.svg</code>, <code>garnet-studio-ios-1024.svg</code>", "Full-bleed 1024 square, no transparency or corners. G at 47% of the width."], ["Android adaptive", "<code>*-android-foreground.svg</code> + <code>*-background.svg</code>", "108 dp layers; G inside the 66 dp safe circle."], ["Android themed", "<code>*-android-monochrome.svg</code>", "Android 13+ themed icon layer."], ["Web", "<code>favicon.svg</code>", "Tighter corner for 16 to 32 px."]])}
{note("The Flutter project still has default launcher icons; swapping them is a separate code change.")}'''))

    # 04 colour
    pal = [('garnet', PALETTE['garnet'], 'Logo red', '--g-garnet', 'Logo, large fills, poster eyebrows. White text only at 24 px+.'),
           ('garnet-action', PALETTE['garnetAction'], 'Action red', '--action', 'Buttons with white labels.'),
           ('ink', PALETTE['ink'], 'Ink', '--g-ink', 'Text, money buttons, selected chips.'),
           ('showroom', PALETTE['showroom'], 'Showroom', '--g-showroom', 'App and page background.'),
           ('card', PALETTE['card'], 'Card', '--g-card', 'Cards, tiles, sheets.'),
           ('night', PALETTE['night'], 'Night', '--g-night', 'Dark mode and the reveal stage.'),
           ('cyc-wall', PALETTE['cycWall'], 'Cyc wall', '--g-cyc-wall', 'Studio backdrop, wall.'),
           ('cyc-floor', PALETTE['cycFloor'], 'Cyc floor', '--g-cyc-floor', 'Studio backdrop, floor.')]
    lt_cards = ''.join(swcard(kebab(k), v, k, f'--{kebab(k)}', ROLE_USE.get(k, '')) for k, v in LIGHT.items() if k != 'scrim')
    dk_cards = ''.join(swcard(kebab(k), v, k, f'--{kebab(k)}', ROLE_USE.get(k, '')) for k, v in DARK.items() if k != 'scrim')
    contrast = []
    for fg, bg, need, what in PAIRS:
        for mode, P in (('Light', LIGHT), ('Dark', DARK)):
            r = ratio(P[fg], P[bg])
            contrast.append([f'{what} · {mode.lower()}', f'<span class="pair" style="color:{P[fg]};background:{P[bg]}">Aa 14</span>', f'<span class="num">{r:.2f}:1 {"AA" if r >= 4.5 else ("AA large" if r >= 3 else "")}</span>', f'<code>{fg}</code> on <code>{bg}</code> · needs {need:g}'])
    r = ratio('#FFFFFF', PALETTE['garnet'])
    contrast.append(['White on logo red', f'<span class="pair" style="color:#fff;background:{PALETTE["garnet"]}">Aa 24</span>', f'<span class="num">{r:.2f}:1 AA large</span>', 'Large type only. Buttons use <code>action</code>.'])
    S.append(chapter('colour', 'Colour', '', 'Showroom, ink and one red',
        'Most screens are showroom grey, white cards and ink. Red is for going somewhere. It never touches money or mistakes: price, payment, credit and plan screens use ink buttons, and errors use mulberry with an icon and words.',
        '<div class="g-cards four">' + ''.join(swcard(n, h, r_, v, u) for n, h, r_, v, u in pal) + '</div>'
        + dodont(['One red button per screen for browse and booking: Book a test drive, Notify me, Send request, Approve photo, Publish.', 'Red for the selected tab, the JUST ARRIVED eyebrow and the logo.', 'Ink buttons on price breakdown, financing, deposits and plans.'],
                 ['Red prices, red strike-through prices, red "sale" badges.', 'Red error text, red warnings about credit.', 'Large red fills behind body text.'])
        + sub('Light theme') + f'<div class="g-cards four">{lt_cards}</div>' + sub('Dark theme') + f'<div class="g-cards four">{dk_cards}</div>'
        + sub('Contrast, checked') + note('Computed from the token values with the WCAG 2 formula each time the page is built. Text needs 4.5:1, shapes and focus rings 3:1.')
        + table(['Pair', 'Sample', 'Ratio', 'Use'], contrast, 'ct')))

    # 05 type
    samples = {"display": "Charger", "h1": "Find your next drive.", "h2": "Available now", "h3": "2019 Dodge Charger R/T", "title": "Book a visit", "body": "Inspected on Wynn Road. Cash price shown, tax and fees before you sign.", "bodySmall": "Free to cancel. We text you a reminder.", "label": "Book a test drive", "caption": "Mileage 91,522", "eyebrow": "Just arrived", "price": "$22,900"}
    S.append(chapter('type', 'Type', '', 'Manrope from 500 to 800',
        'Manrope carries every word, 500 to 800. Big model names do the selling. Body text never goes below 16 px in the apps. Labels are Manrope ExtraBold in capitals.',
        '<div class="typescale">' + ''.join(
            f'<div class="ts"><div class="tsm"><b>{n}</b><small>{s}/{l} · {w} · {t:+.3f}em</small><small>{u}</small></div><div class="tss" style="font-size:{min(s,56)}px;line-height:{l/s:.2f};font-weight:{w};letter-spacing:{t}em;{"text-transform:uppercase;color:var(--accent-text);" if n=="eyebrow" else ""}{"font-variant-numeric:tabular-nums;" if n=="price" else ""}">{samples[n]}</div></div>' for n, s, l, w, t, u in TYPE) + '</div>'
        + cards([('Source', 'Manrope, SIL Open Font License.', 'Variable file in <code>docs/brand/fonts/</code>. Google Fonts on the web.'),
                 ('Numbers', 'Tabular figures.', 'Prices, mileage and VINs line up. Write $22,900 and 91,522 mi.'),
                 ('Headlines', 'Grey setup, ink payoff.', 'Setup in tertiary grey, payoff in ink. Left aligned; centre only on stories and the reveal.'),
                 ('Spanish', 'Allow 25% more width.', 'Never shrink type to fit. Let it wrap.')], 'four')))

    # 06 icons
    S.append(chapter('icons', 'Iconography', '', 'Line icons on one 24 grid',
        '28 icons on a 24 px grid with a 1.75 stroke, round ends and joins. They label and point; they never decorate. Filled only for the selected tab.',
        '<div class="iconset">' + ''.join(f'<div>{ic(n,"ic l")}<small>{n}</small></div>' for n in ICONS) + '</div>'
        + cards([('Size', 'Sized for the thumb.', 'Touch target 44 px or more.'), ('Meaning', 'One icon per idea.', 'Same icon everywhere it appears. Always with a label.'), ('Source', 'docs/brand/icons/', 'One SVG per icon plus <code>icons-sprite.svg</code>.')], 'three')))

    # 07 imagery
    S.append(chapter('imagery', 'Imagery', '', 'The real car on a clean floor',
        'Photos sell the car. A studio photo must match the car the buyer finds on the lot. Until real stock is shot, the mockups use AI-generated stand-in photos of unbadged cars; they never go into a live listing.',
        f'''<div class="g-grid three">{spec(f'<div class="stage-cyc">{car(paint="#8d1f26")}</div>', "Showroom light · default", "wall #ECEAE7 · floor #D8D5D1", "bare")}
{spec(f'<div class="stage-cyc dark">{car(paint="#c9cdd3")}</div>', "Showroom dark · arrivals, reveal", "graphite to night", "bare")}
{spec(f'<div class="stage-lot">{car(paint="#59626b")}</div>', "Wynn Road · real lot backdrop", "version 2", "bare")}</div>
<div class="g-grid two"><div class="g-card">{eb("Shot list")}<h3>12 photos, same order every car.</h3><ol class="shots"><li>Front three-quarter, left (hero)</li><li>Side, left</li><li>Rear three-quarter, left</li><li>Rear</li><li>Rear three-quarter, right</li><li>Side, right</li><li>Front three-quarter, right</li><li>Front</li><li>Dashboard and odometer</li><li>Front seats</li><li>Rear seats</li><li>Engine or bed</li></ol></div>
<div class="g-card">{eb("Rules")}<h3>Only the background changes.</h3><ul class="rules"><li>Camera at headlight height, about 0.9 m; 50 to 70 mm equivalent.</li><li>Car fills 80% of the frame width; wheels turned slightly toward camera on the hero.</li><li>No paint, wheel, damage or shape edits. The original is kept for the proof view.</li><li>Show real marks; note them in the listing.</li><li>Plates covered by choice with the Garnet plate cover.</li><li>Only cars on the lot. People only with written consent.</li></ul></div></div>
{sub("Placeholders")}<div class="g-grid three">{spec(ph("sedan"), "Sedan", "placeholder-sedan.svg", "bare")}{spec(ph("suv"), "SUV", "placeholder-suv.svg", "bare")}{spec(ph("pickup"), "Pickup", "placeholder-pickup.svg", "bare")}</div>
{note("The car photos in this guideline are AI-generated stand-ins of unbadged cars, made in Codex (files in docs/brand/photos/). Replace all of them with photos of real FlexRate stock before launch.")}'''))

    # 08 signature elements
    S.append(chapter('elements', 'Signature elements', '', 'Details that repeat on every screen',
        'These make a screen look like Garnet with the logo covered. Each one has a job.',
        f'''<div class="g-grid three">
{spec(f'<div class="stage-cyc" style="padding:20px">{car(paint="#8d1f26")}</div>', "Showroom floor", "the car always stands on it", "bare")}
{spec(f'<div class="revealdemo" id="rd"><div class="stage-cyc dark">{photo("revealed-side", "car rv-car", "Red sedan, uncovered") or car(paint="#c9cdd3")}<div class="cover">{covered()}</div></div><button type="button" id="rdb" class="btn">Lift the cover</button></div>', "The reveal · new arrivals", "900 ms, once per car", "bare")}
{spec(f'<div class="wipe" style="--v:52%;height:170px"><div class="st studio">{car(paint="#59626b")}</div><div class="st lot">{car(paint="#59626b")}</div><i class="handle"></i><small class="tag l">Studio</small><small class="tag r">Original</small></div>', "Proof wipe · Studio", "original always one drag away", "bare")}
{spec(tiles(SPECS[:3]), "Spec tiles", "icon, label, value", "")}
{spec('<span class="plate"><small>STOCK</small>G0142</span>', "Plate tag", "stock numbers only", "")}
{spec(f'<div class="navdemo" style="width:100%">{navbar()}</div>', "Floating pill bar", "ink pill, red selected tab", "")}
{spec('<div style="display:grid;gap:8px;justify-items:start"><span class="tag-red">JUST ARRIVED</span><b style="font-size:34px;letter-spacing:-.05em;line-height:1">Charger</b></div>', "Eyebrow over a big model name", "the one place red is text", "")}
{spec(f'<span class="badge-ok">{ic("proof","ic s")}Car unchanged · background only</span>', "Proof badge", "Studio exports carry it", "")}
{spec('<span class="tag-n">Sample</span>', "Sample tag", "on every demo price or spec", "")}
</div>'''))

    # 09 components
    S.append(chapter('components', 'Components', '', 'The parts every screen is built from',
        'Built in Flutter from <code>lib/brand/garnet_theme.dart</code> and shown here at app size. They follow this page\'s light or dark theme.',
        f'''<div class="comp">
<div class="cbox">{eb("Buttons")}<div class="flexw"><span class="btn">Book a test drive</span><span class="btn money">Ask about financing</span><span class="btn ghost">Call us</span><span class="btn text">See all</span></div><p>Pill, 52 tall, label 14 bold. Red for go, ink for money, outline for the second choice.</p></div>
<div class="cbox">{eb("Chips and segment")}<div class="chips"><i class="on">All</i><i>SUV</i><i>Sedan</i><i>Truck</i></div><div class="seg"><i class="on">Buy</i><i>Rent weekly</i></div><p>Selected chip is ink. The segment's selected half is red, only for Buy and Rent.</p></div>
<div class="cbox">{eb("Car card")}<div class="ccard">{car(paint="#8d1f26")}<div class="row"><b>2019 Dodge Charger R/T</b>{ic("save","ic s")}</div><div class="row"><small>91,522 mi · Automatic</small><strong class="pr">$22,900</strong></div></div></div>
<div class="cbox">{eb("Price bar")}<div class="pbar"><div><small>Cash price</small><strong class="pr">$22,900</strong></div><span class="btn">Book a test drive</span></div><p>Price always ink and labelled. One action.</p></div>
<div class="cbox">{eb("Fields")}<label class="lab">Name<span class="inp">Maria Lopez</span></label><label class="lab">Phone<span class="inp focus">(702) 555-0142</span></label><label class="lab err">Email<span class="inp">maria@</span><em>{ic("error","ic s")}Add the rest of the email, like name@mail.com.</em></label></div>
<div class="cbox">{eb("Messages")}<div class="msg e">{ic("error","ic s")}<span>Upload failed. Your photo is safe; we will retry on Wi-Fi.</span></div><div class="msg s">{ic("check","ic s")}<span>Visit booked for Friday at 2:00.</span></div><div class="msg w">{ic("error","ic s")}<span>Glare on the bonnet. Step left and shoot again.</span></div><div class="msg i">{ic("info","ic s")}<span>Fees are estimates until the buyer's order.</span></div></div>
</div>'''))

    # 10 layout
    S.append(chapter('layout', 'Layout and space', '', 'Soft tiles on a showroom floor',
        'A 4-point scale. Screen gutter 16, card padding 16, gap between cards 12, section gap 32. Cards sit flat; only the tab bar and sheets lift.',
        f'''<div class="g-grid three"><div class="g-card">{eb("Spacing")}<div class="spc">{"".join(f'<div><i style="width:{v}px"></i><small>{v}</small></div>' for v in SPACE[1:])}</div></div>
<div class="g-card">{eb("Radius")}<div class="rad">{"".join(f'<div><i style="border-radius:{min(v,40)}px"></i><small>{k} · {v if v < 999 else "pill"}</small></div>' for k, v in RADIUS.items())}</div><p>12 tiles and fields, 16 cards, 24 sheets and hero cards, pill for buttons, chips and the tab bar.</p></div>
<div class="g-card">{eb("Elevation")}<div class="elv">{"".join(f'<div style="box-shadow:var(--shadow-{k})"><small>{k}</small></div>' for k in ELEVATION)}</div><p>In dark mode, lighter surfaces show height.</p></div></div>'''))

    # 11 motion
    S.append(chapter('motion', 'Motion', '', 'Quick transitions and one slow reveal',
        'Everything responds in 120 to 320 ms. The only slow move is the reveal, when the cover lifts off a new arrival. Try it in chapter 08.',
        f'''<div class="g-grid two"><div class="g-card">{eb("Tokens")}{table(["Token", "Time", "Use"], [["instant", "120 ms", "Press, toggle, chip select"], ["quick", "200 ms", "Tab change, sheet peek, field focus"], ["standard", "320 ms", "Screen push, card to car page"], ["reveal", "900 ms", "Cover lifts off a new arrival, once per car"]])}<p>Easing: standard <code>cubic-bezier(.2,0,0,1)</code>, enter <code>(.05,.7,.1,1)</code>, exit <code>(.3,0,1,1)</code>.</p></div>
<div class="g-card">{eb("Signature moves")}<ul class="rules"><li><b>The reveal.</b> Cover slides up and fades; the car rises 8 px.</li><li><b>Card to hero.</b> The car grows from the list card into the car page; the model name follows.</li><li><b>Proof wipe.</b> The handle follows the finger, no easing.</li><li><b>Tab pill.</b> Red pill slides between tabs in 200 ms.</li><li>Reduced motion: everything becomes a 120 ms crossfade.</li></ul></div></div>'''))

    # 12 voice
    pairs = [('Tagline', 'Find your next drive.', 'Encuentra tu próximo auto.'), ('Just arrived', 'Just arrived', 'Recién llegado'), ('Book a test drive', 'Book a test drive', 'Agenda una prueba de manejo'),
             ('Rent weekly', 'Rent weekly', 'Renta semanal'), ('Price line', 'Cash price. Tax, title and fees before you sign.', 'Precio de contado. Impuestos, título y cargos antes de firmar.'),
             ('Visit booked', 'Booked. See you Friday at 2:00.', 'Listo. Te esperamos el viernes a las 2:00.'), ('Error, upload', 'Upload failed. Your photo is safe; we will retry on Wi-Fi.', 'No se pudo subir. Tu foto está guardada; lo intentamos de nuevo con Wi-Fi.'),
             ('Studio promise', 'Car unchanged. Background only.', 'El auto sin cambios. Solo el fondo.'), ('Reveal', 'Uncovering Friday, 10 AM.', 'Lo descubrimos el viernes a las 10 AM.'), ('Plans', 'Failed photos never use a credit.', 'Las fotos fallidas nunca gastan créditos.')]
    S.append(chapter('voice', 'Voice and copy', '', 'Answer first, then help',
        'Garnet talks like the best salesperson on the lot: quick, upbeat and straight. Say the number. Short sentences. Verbs on buttons. Spanish on the same level as English, never behind a link.',
        cards([('Specific', 'Say the number.', 'Price, miles, time, address.'), ('Short', 'One idea a sentence.', 'Book, Send, Publish.'), ('Upbeat', 'Never pushy.', 'Deadlines only when they are real.'), ('Spanish', 'Tú, Latin American.', 'Written by a native speaker.')], 'four')
        + table(['Moment', 'English', 'Español'], [[f'<b>{m}</b>', e, s] for m, e, s in pairs])
        + dodont(['Name the car exactly.', 'Say what is an estimate.', 'Say what happens next and when.'], ['"Guaranteed approval", "everyone approved", "no credit check" unless literally true and reviewed.', '"Cheap", "AI magic", "perfect condition", claims about other dealers.', 'Payment or down-payment figures without approved disclosures.'])
        + note('Spanish lines are drafts for review by a native speaker from the Las Vegas customer base before launch.')))

    # 13 applying
    S.append(chapter('apply', 'Applying it', '', 'The same rules on every surface',
        'The Garnet Studio photo app, then signs and print. The app does one job in four screens: add a car photo, check the cut-out, pick a background, and post if you want. Each screen asks one thing and has one red button. AI-generated stand-in photos; the caption is a sample.',
        sub('Garnet Studio app') + bf_flow()
        + sub('Dark mode') + '<div class="phones bf-flow">' + b_add('dk') + b_bg('dk', 'show') + '</div>'
        + sub('Signs and print') + f'''<div class="printgrid">
<figure class="fascia"><div>{inline_svg("logo/garnet-lockup-reversed.svg","fl")}<span>Used cars · Rent weekly · Se habla español</span></div><figcaption><b>Fascia sign</b>, 1 : 6. Ink panel, reversed lockup, one line of services. Red only in the tile.</figcaption></figure>
<figure class="sticker"><div><div class="row"><span class="lk sm">{gmark(size=22)}{word(h=14, fill="#121214")}</span><span class="plate"><small>STOCK</small>G0142</span></div><b class="sm-t">2019 Dodge Charger R/T</b><div class="sgrid"><small>Miles</small><b>91,522</b><small>Drive</small><b>RWD</b><small>Engine</small><b>5.7 V8</b></div><small>Cash price</small><strong class="num">$22,900</strong><div class="qr"></div><small>Scan for photos, history and a visit</small></div><figcaption><b>Window price card</b>, A5. Never covers the federal Buyers Guide, which must hang on the window.</figcaption></figure>
<figure class="bcard"><div class="bc f">{inline_svg("logo/garnet-mark.svg","m40")}</div><div class="bc b"><b>Maria Lopez</b><small>Sales</small><small>(702) 623-7897</small><small>4625 Wynn Rd, Las Vegas, NV 89103</small>{inline_svg("logo/garnet-lockup.svg","w90")}</div><figcaption><b>Business card</b>, 3.5 × 2 in. Sample name.</figcaption></figure>
<figure class="frame"><div><span class="pl">NEVADA</span><span class="fr">{word(fill="#fff", h=16)}<small>Las Vegas</small></span></div><figcaption><b>Plate frame</b>, top bar empty so state text shows.</figcaption></figure>
<figure class="keytag"><div>{inline_svg("logo/garnet-mark.svg","m40")}<b>G0142</b></div><figcaption><b>Key tag</b>, mark and stock number.</figcaption></figure></div>'''
        + note('Print: proof Garnet red against a printed swatch; start from CMYK 0 90 75 0. Layouts are sketches for the print vendor to rebuild.')))

    # 14 social
    S.append(chapter('social', 'Social kit', '', 'Templates in four sizes',
        'Lockup, eyebrow, a huge model name, the car on the showroom floor, one price, one action, the address. Garnet Studio fills the same templates from the listing pack.',
        '<div class="social">' + ''.join(
            f'<figure class="so so-{k}"><img src="templates/social/png/{k}.png" alt="{t} template" width="{w}" height="{h}" loading="lazy"><figcaption><span>{t}</span><code>templates/social/{k}.html</code></figcaption></figure>' for k, w, h, t in SOCIAL) + '</div>'
        + dodont(['Cash price with "plus tax, title and fees".', 'Weekly rental with its terms line.', 'Mark demo posts "Sample".'],
                 ['Monthly payment, down payment, APR or "everyone approved" in any template. Under the Truth in Lending rules those figures trigger extra disclosures; any finance post needs legal review of its exact wording.', 'Stock photos or other companies\' logos.'])))

    # 15 AI
    pack = ai_pack()
    (BRAND / 'garnet-brand-ai.md').write_text(pack)
    S.append(chapter('ai', 'Use with AI', '', 'Briefing an AI tool on Garnet',
        'The same rules as plain text, generated from the same tokens: <code>docs/brand/garnet-brand-ai.md</code>. Paste it into ChatGPT, Claude or a design tool before asking for Garnet copy, posts or screens.',
        f'''<div class="g-card aipack"><div class="row">{eb("garnet-brand-ai.md")}<button type="button" class="btn ghost" id="cp">Copy</button></div><pre id="pack">{pack.replace("&", "&amp;").replace("<", "&lt;")}</pre></div>
{sub("Check what comes back")}{cards([("Red", "One red action, none on money.", "Errors in mulberry, prices in ink."), ("Type", "Manrope only.", "Labels in ExtraBold capitals."), ("Prices", "Labelled, no payment figures.", "Cash price, plus tax, title and fees."), ("Images", "Real cars only.", "Cars from the lot and Garnet logos only.")], "four")}'''))

    # 16 tokens
    files = [('docs/brand/logo/', 'Mark (red, ink, white), wordmark, lockups, stacked, studio mark and lockups. Outlined SVG.'),
             ('docs/brand/app-icons/', 'iOS 1024 and Android adaptive layers, favicon.'),
             ('docs/brand/icons/', '28 UI icons and a sprite.'), ('docs/brand/illustration/', 'Sedan, SUV and pickup placeholders.'),
             ('docs/brand/tokens/garnet.tokens.json', 'Design tokens, W3C draft format.'), ('docs/brand/tokens/garnet.css', 'The same tokens as CSS variables, light and dark.'),
             ('lib/brand/garnet_theme.dart', 'Flutter ThemeData, light and dark, plus colour, type, space, radius and motion constants.'),
             ('docs/brand/templates/social/', 'Four HTML templates, PNG renders at 1x and 2x.'),
             ('docs/brand/garnet-brand-ai.md', 'The AI pack in chapter 15.'), ('docs/brand/fonts/', 'Manrope variable font and its licence.')]
    S.append(chapter('tokens', 'Tokens and files', '', 'Token files and where they go',
        'Every value on this page comes from <code>docs/brand/build_assets.py</code>. Change it there, run the two build scripts, and the CSS, JSON, Flutter theme and this page all update.',
        table(['Where', 'What'], [[f'<code>{p}</code>', d] for p, d in files])
        + '<pre class="g-pre">python3 -m pip install fonttools\npython3 docs/brand/build_assets.py\npython3 docs/brand/build_guidelines.py --render</pre>'))

    # 17 audit
    S.append(chapter('audit', 'Audit and open items', '', 'What we checked and what is still open',
        'Brand v1 is a draft for the owner. These are the checks that ran and the decisions that are not ours to make.',
        table(['Item', 'Status'], [
            ['Text contrast, light and dark', 'All pairs in chapter 04 pass. Logo red with white text is for large type only.'],
            ['Flutter theme', '<code>flutter analyze lib/brand</code>: no issues. Not yet applied in main.dart.'],
            ['Rendered review', 'This page checked in light, dark and phone width; social templates rendered with the brand font.'],
            ['<b>Name clearance</b>', '<b>Open.</b> Attorney search for car dealing and software, federal and Nevada. See chapter 02.'],
            ['Credit and payment wording', '<b>Open.</b> Legal review before any payment, down payment or APR figure appears.'],
            ['Spanish copy', '<b>Open.</b> Native speaker review.'],
            ['Real photography', '<b>Open.</b> Shoot three real cars to the shot list; replace the AI stand-in photos in key screens.'],
            ['Print colour', '<b>Open.</b> Proof Garnet red on press.'],
            ['Owner approval', '<b>Open.</b> Mark, red rules and voice.']])))

    toc = ''.join(f'<li><a href="#{i}"><span>{n:02d}</span>{t}</a></li>' for n, (i, t) in enumerate(CHAPTERS, 1))
    glance = f'''<section class="g-hero" id="glance">{eb("The brand at a glance")}<p class="g-lede big">Every value in this guideline comes from the same token file the Flutter app imports. Use it for app screens, the website, social posts, signs and anything else with the Garnet name on it.</p>
<p class="g-meta"><span>Theme · showroom (light) + night (dark)</span><span>Type · Manrope</span><span>Accent · garnet red {PALETTE["garnet"]}</span><span>Replaces · Sunlane, FRC mountain logo</span></p>
<div class="bento">
<div class="b-hero"><div class="stage-cyc dark b-photo"><img class="b-bg" src="photos/web/offer-dusk.jpg" alt="Black sedan at dusk on a desert road"><div class="b-copy">{eb("Garnet Studio")}<h3>Clean car photos in four steps</h3><div class="flexw"><span class="btn">Add a photo</span><span class="btn ghost inv">See the steps</span></div></div></div></div>
<div class="b-icon"><span class="ios">{inline_svg("app-icons/garnet-studio-ios-1024.svg","ai")}</span></div>
<div class="b-red">{eb("Just arrived", "inv")}<b>Friday</b><small>Uncovering at 10 AM</small></div>
<div class="b-price">{eb("Cash price")}<b class="num">$22,900</b><small>Plus tax, title and fees · sample</small></div>
<div class="b-icons">{"".join(ic(n, "ic l") for n in ["search","visits","rent","camera","proof"])}</div>
<div class="b-proof">{"".join(f'<div>{ic("check","ic s")}<span>{t}</span></div>' for t in ["Background removed","New background added","Shadow added"])}<div class="b-live"><i></i><span>Ready to post</span></div></div>
</div></section>'''
    cover = f'''<header class="g-cover"><div class="g-cover-in">
<div class="g-cover-top">{eb("Garnet brand guideline", "inv")}</div>
<div class="g-cover-main"><div><h1><span>Shoot the car.</span><br>Garnet cleans up the rest.</h1>
<p>How Garnet looks, sounds and builds: logo, colour, type, icons, photography, components and voice for the Garnet Studio photo app, social posts and the website. Generated from the same tokens as the Flutter theme.</p>
<div class="flexw"><a class="btn big" href="#glance">Read the guideline ↓</a><a class="btn ghost inv big" href="#tokens">Get the tokens</a></div></div>
<div class="g-cover-shot">{b_bg()}</div></div>
</div></header>'''
    nav = f'<nav class="g-nav" aria-label="Guideline"><div class="g-nav-in">{lockup(30)}<span class="g-mono">BRAND GUIDELINE · V1 · DEC 2026</span></div></nav>'
    scope = lambda P, extra: ';'.join(f'--{kebab(k)}:{v}' for k, v in P.items()) + ';' + extra
    lt_x = '--nav-bg:#121214;--cyc-wall:#ECEAE7;--cyc-floor:#D8D5D1'
    dk_x = '--nav-bg:#26262A;--cyc-wall:#2A2A2E;--cyc-floor:#1C1C1F'
    app_css = (f':root{{{lt_x}}}@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{{dk_x}}}}}:root[data-theme="dark"]{{{dk_x}}}'
               f'.lt{{{scope(LIGHT, lt_x)};color-scheme:light}}.dk{{{scope(DARK, dk_x)};color-scheme:dark}}')
    js = '''const b=document.getElementById('rdb'),r=document.getElementById('rd');b&&b.addEventListener('click',()=>{const o=r.classList.toggle('open');b.textContent=o?'Cover it again':'Lift the cover'});
const cp=document.getElementById('cp');cp&&cp.addEventListener('click',async()=>{const t=document.getElementById('pack').textContent;try{await navigator.clipboard.writeText(t);cp.textContent='Copied'}catch(e){const s=getSelection(),g=document.createRange();g.selectNodeContents(document.getElementById('pack'));s.removeAllRanges();s.addRange(g);cp.textContent='Selected, press copy'}setTimeout(()=>cp.textContent='Copy',2000)});
const links=[...document.querySelectorAll('.g-toc a')],map=new Map(links.map(l=>[l.getAttribute('href').slice(1),l]));
const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){links.forEach(l=>l.classList.remove('on'));const l=map.get(e.target.id);l&&l.classList.add('on')}})},{rootMargin:'-20% 0px -70% 0px'});
document.querySelectorAll('.g-ch').forEach(s=>io.observe(s));'''
    return f'''<title>Garnet Brand v1</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&display=swap">
<style>{read("tokens/garnet.css")}{app_css}{CSS}</style>{DEFS}
{nav}{cover}
<div class="g-body"><aside class="g-toc" aria-label="Contents"><ol>{toc}</ol></aside><main>{glance}{"".join(S)}</main></div>
<footer class="g-foot"><div class="g-foot-in"><span>Garnet · Brand guideline v1 · draft for owner approval</span><span>Generated from docs/brand/build_assets.py</span></div><div class="g-foot-word">{word(fill="currentColor", h=200)}</div></footer>
<script>{js}</script>'''

if __name__ == '__main__':
    build_social('--render' in sys.argv)
    (BRAND / 'garnet-brand-guidelines.html').write_text(page())
    print('ok')
