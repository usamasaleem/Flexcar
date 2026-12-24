"""Garnet Brand v1: builds every editable source file from one place.

Run from the repo root (needs fontTools for the outlined wordmark):
    python3 -m pip install fonttools
    python3 docs/brand/build_assets.py

Writes:
    docs/brand/logo/*.svg          master mark, wordmark, lockups, studio lockup
    docs/brand/app-icons/*.svg     iOS 1024 and Android adaptive layers, both apps
    docs/brand/icons/*.svg         24px UI icon set and icons-sprite.svg
    docs/brand/illustration/*.svg  car placeholders and the covered-car reveal
    docs/brand/tokens/garnet.tokens.json   design tokens (W3C draft format)
    docs/brand/tokens/garnet.css           the same tokens as CSS variables
    lib/brand/garnet_theme.dart            Flutter ThemeData, light and dark
"""
import json, math, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
BRAND = ROOT / 'docs' / 'brand'
FONT = BRAND / 'fonts' / 'Manrope[wght].ttf'

# ---------------------------------------------------------------- tokens
PALETTE = {  # core colours, named for what they are
    'garnet':        '#E5333B',  # logo, large display fills
    'garnetAction':  '#D02A33',  # buttons with white labels, red text on light
    'garnetPressed': '#B01F28',
    'garnetOnDark':  '#FF6B70',  # red text on dark surfaces
    'ink':           '#121214',
    'graphite':      '#2A2A2E',
    'showroom':      '#F4F3F1',
    'card':          '#FFFFFF',
    'night':         '#0E0E10',
    'cycWall':       '#ECEAE7',  # studio backdrop, wall
    'cycFloor':      '#D8D5D1',  # studio backdrop, floor
}

LIGHT = {
    'bg': '#F4F3F1', 'surface': '#FFFFFF', 'surfaceSunken': '#ECEBE8', 'surfaceInverse': '#121214',
    'text': '#121214', 'textSecondary': '#55565C', 'textTertiary': '#6E6F75', 'textInverse': '#FFFFFF',
    'border': '#E2E0DC', 'borderStrong': '#C9C7C2',
    'action': '#D02A33', 'onAction': '#FFFFFF', 'actionPressed': '#B01F28', 'accentText': '#C4252E',
    'money': '#121214', 'onMoney': '#FFFFFF',
    'focus': '#2457C5',
    'error': '#A01A58', 'errorContainer': '#FBE8F0',
    'success': '#0E7452', 'successContainer': '#E2F3EB',
    'warning': '#8F5300', 'warningContainer': '#FBEFD9',
    'info': '#2457C5', 'infoContainer': '#E6EDFB',
    'scrim': '#12121466',
}
DARK = {
    'bg': '#0E0E10', 'surface': '#1C1C1F', 'surfaceSunken': '#151517', 'surfaceInverse': '#F4F3F1',
    'text': '#F4F3F1', 'textSecondary': '#A2A3A8', 'textTertiary': '#8C8D93', 'textInverse': '#121214',
    'border': '#2E2E33', 'borderStrong': '#45454B',
    'action': '#D02A33', 'onAction': '#FFFFFF', 'actionPressed': '#E5333B', 'accentText': '#FF6B70',
    'money': '#F4F3F1', 'onMoney': '#121214',
    'focus': '#8AB4FF',
    'error': '#F58BB8', 'errorContainer': '#3A1528',
    'success': '#4FD1A1', 'successContainer': '#0F2C22',
    'warning': '#F5B54A', 'warningContainer': '#33260C',
    'info': '#8AB4FF', 'infoContainer': '#14233F',
    'scrim': '#000000A6',
}
TYPE = [  # name, size, line, weight, tracking(em), use
    ('display', 56, 56, 800, -0.045, 'Model name on the car page hero'),
    ('h1', 40, 42, 800, -0.035, 'Screen titles, poster headlines'),
    ('h2', 28, 32, 800, -0.03, 'Section titles'),
    ('h3', 20, 26, 700, -0.015, 'Card titles'),
    ('title', 17, 22, 700, -0.01, 'List rows, car names in lists'),
    ('body', 16, 24, 500, 0, 'Running text. Never smaller in the apps'),
    ('bodySmall', 14, 20, 500, 0, 'Secondary lines, helper text'),
    ('label', 14, 18, 700, 0, 'Buttons, chips, tabs'),
    ('caption', 12, 16, 600, 0.01, 'Spec tile labels, timestamps'),
    ('eyebrow', 11, 14, 800, 0.08, 'UPPERCASE kicker, e.g. JUST ARRIVED'),
    ('price', 24, 28, 800, -0.02, 'Prices, tabular figures'),
]
SPACE = [0, 2, 4, 8, 12, 16, 20, 24, 32, 40, 56, 72]
RADIUS = {'xs': 8, 'sm': 12, 'md': 16, 'lg': 24, 'xl': 32, 'pill': 999}
ELEVATION = {
    'e0': 'none',
    'e1': '0 1px 2px rgba(18,18,20,.06), 0 4px 12px rgba(18,18,20,.05)',
    'e2': '0 12px 32px rgba(18,18,20,.18)',
    'e3': '0 -8px 40px rgba(18,18,20,.16)',
}
MOTION = {
    'duration': {'instant': 120, 'quick': 200, 'standard': 320, 'reveal': 900},
    'easing': {'standard': [0.2, 0, 0, 1], 'enter': [0.05, 0.7, 0.1, 1], 'exit': [0.3, 0, 1, 1]},
}

# ---------------------------------------------------------------- font outlines
def outline(text, weight, size, tracking_em):
    """Return (svg path d, width, cap/x metrics) for text set in Manrope at a weight."""
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    f = instantiateVariableFont(TTFont(FONT), {'wght': weight})
    upm = f['head'].unitsPerEm; s = size / upm
    gs = f.getGlyphSet(); cmap = f.getBestCmap(); hmtx = f['hmtx']
    pen = SVGPathPen(gs); x = 0
    for i, ch in enumerate(text):
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, 0)))
        x += hmtx[g][0] * s + (tracking_em * size if i < len(text) - 1 else 0)
    return pen.getCommands(), x, f['OS/2'].sxHeight * s, f['hhea'].ascent * s

# ---------------------------------------------------------------- mark
G = 'M31.3 17.9A9.5 9.5 0 1 0 33.4 25.6H24.6'  # stroke 5.5, round caps and joins, on a 48 grid
def mark(bg, fg, dot=None, rx=15):
    d = f'<circle cx="10.5" cy="10.5" r="3" fill="{dot}"/>' if dot else ''
    return (f'<rect width="48" height="48" rx="{rx}" fill="{bg}"/>'
            f'<path d="{G}" fill="none" stroke="{fg}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>{d}')

def svg(w, h, body, title, vb=None):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb or f"0 0 {w} {h}"}" width="{w}" height="{h}" role="img">'
            f'<title>{title}</title>{body}</svg>\n')

def write(rel, text):
    p = ROOT / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text); return p

def build_logos():
    wd, ww, xh, asc = outline('garnet', 800, 36, -0.035)   # x-height is 0.4 of the mark height
    sd, sw, _, _ = outline('studio', 600, 36, -0.02)
    base = round(24 + xh / 2, 2)  # x-height centred on the mark
    out = {}
    out['logo/garnet-mark.svg'] = svg(48, 48, mark(PALETTE['garnet'], '#FFFFFF'), 'Garnet mark')
    out['logo/garnet-mark-ink.svg'] = svg(48, 48, mark(PALETTE['ink'], '#FFFFFF'), 'Garnet mark, one colour ink')
    out['logo/garnet-mark-white.svg'] = svg(48, 48, mark('#FFFFFF', PALETTE['ink']), 'Garnet mark, reversed for dark or red grounds')
    out['logo/garnet-studio-mark.svg'] = svg(48, 48, mark(PALETTE['ink'], '#FFFFFF', PALETTE['garnet']), 'Garnet Studio mark')
    pad = 2
    for name, fill in [('garnet-wordmark', PALETTE['ink']), ('garnet-wordmark-white', '#FFFFFF')]:
        out[f'logo/{name}.svg'] = svg(round(ww + pad * 2, 1), 48, f'<path transform="translate({pad} {base})" fill="{fill}" d="{wd}"/>', 'garnet')
    gap = 12
    def lockup(mk, word_fill, studio=None):
        w = 48 + gap + ww
        body = f'<g>{mk}</g><path transform="translate({48+gap} {base})" fill="{word_fill}" d="{wd}"/>'
        if studio:
            body += f'<path transform="translate({48+gap+ww+8} {base})" fill="{studio}" d="{sd}"/>'; w += 8 + sw
        return round(w + 1, 1), body
    w, b = lockup(mark(PALETTE['garnet'], '#FFFFFF'), PALETTE['ink']); out['logo/garnet-lockup.svg'] = svg(w, 48, b, 'Garnet')
    w, b = lockup(mark(PALETTE['garnet'], '#FFFFFF'), '#FFFFFF'); out['logo/garnet-lockup-reversed.svg'] = svg(w, 48, b, 'Garnet')
    w, b = lockup(mark(PALETTE['ink'], '#FFFFFF', PALETTE['garnet']), PALETTE['ink'], '#6E6F75'); out['logo/garnet-studio-lockup.svg'] = svg(w, 48, b, 'Garnet Studio')
    w, b = lockup(mark('#FFFFFF', PALETTE['ink'], PALETTE['garnet']), '#FFFFFF', '#A2A3A8'); out['logo/garnet-studio-lockup-reversed.svg'] = svg(w, 48, b, 'Garnet Studio')
    # stacked lockup for square spaces: mark above wordmark, centred
    sw_ = max(48, ww); cx = (sw_ - 48) / 2
    out['logo/garnet-stacked.svg'] = svg(round(sw_ + 4, 1), 96, f'<g transform="translate({cx+2} 0)">{mark(PALETTE["garnet"], "#FFFFFF")}</g><path transform="translate({2+(sw_-ww)/2} 86)" fill="{PALETTE["ink"]}" d="{wd}"/>', 'Garnet')
    for k, v in out.items(): write('docs/brand/' + k, v)
    return {'word_d': wd, 'word_w': ww, 'studio_d': sd, 'studio_w': sw, 'xh': xh, 'base': base}

def build_app_icons():
    """iOS: full-bleed 1024 square, the system rounds it. Android: 108dp adaptive layers, G inside the 66dp safe circle."""
    def ios(bg, fg, dot=None):
        # the G spans 24 grid units; scale 20 makes it 47% of the icon
        d = f'<circle cx="10.5" cy="10.5" r="3" fill="{dot}"/>' if dot else ''
        return svg(1024, 1024, f'<rect width="1024" height="1024" fill="{bg}"/><g transform="translate(512 512) scale(20) translate(-24 -24)"><path d="{G}" fill="none" stroke="{fg}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>{d}</g>', 'App icon')
    out = {
        'app-icons/garnet-ios-1024.svg': ios(PALETTE['garnet'], '#FFFFFF'),
        'app-icons/garnet-studio-ios-1024.svg': ios(PALETTE['ink'], '#FFFFFF', PALETTE['garnet']),
    }
    def adaptive_fg(fg, dot=None):
        d = f'<circle cx="10.5" cy="10.5" r="3" fill="{dot}"/>' if dot else ''
        # 108x108 canvas, G spans about 41dp so it stays inside the 66dp safe zone after masking
        return svg(108, 108, f'<g transform="translate(54 54) scale(1.7) translate(-24 -24)"><path d="{G}" fill="none" stroke="{fg}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>{d}</g>', 'Adaptive icon foreground')
    out['app-icons/garnet-android-foreground.svg'] = adaptive_fg('#FFFFFF')
    out['app-icons/garnet-android-background.svg'] = svg(108, 108, f'<rect width="108" height="108" fill="{PALETTE["garnet"]}"/>', 'Adaptive icon background')
    out['app-icons/garnet-android-monochrome.svg'] = adaptive_fg('#000000')
    out['app-icons/garnet-studio-android-foreground.svg'] = adaptive_fg('#FFFFFF', PALETTE['garnet'])
    out['app-icons/garnet-studio-android-background.svg'] = svg(108, 108, f'<rect width="108" height="108" fill="{PALETTE["ink"]}"/>', 'Adaptive icon background')
    out['app-icons/garnet-studio-android-monochrome.svg'] = adaptive_fg('#000000', '#000000')
    out['app-icons/favicon.svg'] = svg(32, 32, mark(PALETTE['garnet'], '#FFFFFF', rx=10), 'Garnet', vb='0 0 48 48')
    for k, v in out.items(): write('docs/brand/' + k, v)

ICONS = {  # 24 grid, 1.75 stroke, round caps and joins, no fills
    'home': ['M4 10.5 12 4l8 6.5V19a1 1 0 0 1-1 1h-4.5v-5.5h-5V20H5a1 1 0 0 1-1-1Z'],
    'search': ['M10.75 17.25a6.5 6.5 0 1 0 0-13 6.5 6.5 0 0 0 0 13Z', 'M15.5 15.5 20 20'],
    'save': ['M12 19.5s-7.5-4.4-7.5-9.6A4.1 4.1 0 0 1 12 7.6a4.1 4.1 0 0 1 7.5 2.3c0 5.2-7.5 9.6-7.5 9.6Z'],
    'visits': ['M6.5 5.5h11A2.5 2.5 0 0 1 20 8v9.5a2.5 2.5 0 0 1-2.5 2.5h-11A2.5 2.5 0 0 1 4 17.5V8a2.5 2.5 0 0 1 2.5-2.5Z', 'M4 10h16M8.5 3.5v4M15.5 3.5v4'],
    'account': ['M12 12a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7Z', 'M5 20c.8-3.6 3.6-5.5 7-5.5s6.2 1.9 7 5.5'],
    'car': ['M5 17v-4l1.9-4.6A2.2 2.2 0 0 1 9 7h6a2.2 2.2 0 0 1 2.1 1.4L19 13v4', 'M4 13h16M5 17h14M6.5 17v2.5M17.5 17v2.5', 'M7.5 15h1M15.5 15h1'],
    'rent': ['M8.5 18.5a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7Z', 'M11 12.5 19 4.5M16 7.5l2.5 2.5M13.8 9.7l2 2'],
    'camera': ['M4 8.5A1.5 1.5 0 0 1 5.5 7h2.3L9.5 5h5l1.7 2h2.3A1.5 1.5 0 0 1 20 8.5v9a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 17.5Z', 'M12 16a3.25 3.25 0 1 0 0-6.5 3.25 3.25 0 0 0 0 6.5Z'],
    'proof': ['M12 3.5 19 6v5.5c0 4.3-3 7.6-7 9-4-1.4-7-4.7-7-9V6Z', 'M8.8 12l2.2 2.2 4.2-4.4'],
    'compare': ['M6 5.5h12A2 2 0 0 1 20 7.5v9a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-9a2 2 0 0 1 2-2Z', 'M12 3v18'],
    'share': ['M12 4v11M8 8l4-4 4 4', 'M6 12v6.5A1.5 1.5 0 0 0 7.5 20h9a1.5 1.5 0 0 0 1.5-1.5V12'],
    'call': ['M7 4h3l1.5 4-2 1.3a9 9 0 0 0 5.2 5.2l1.3-2 4 1.5v3a2 2 0 0 1-2 2A15 15 0 0 1 5 6a2 2 0 0 1 2-2Z'],
    'location': ['M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11Z', 'M12 12.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5Z'],
    'filter': ['M4 7h10M18 7h2M4 17h4M12 17h8', 'M16 9a2 2 0 1 0 0-4 2 2 0 0 0 0 4ZM10 19a2 2 0 1 0 0-4 2 2 0 0 0 0 4Z'],
    'mileage': ['M4.6 17a8 8 0 1 1 14.8 0', 'M12 14l3.5-3.5', 'M12 15.5a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Z'],
    'fuel': ['M5 20V6a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v14M4 20h12M5 11h10', 'M15 9.5h1.5A1.5 1.5 0 0 1 18 11v5a1.5 1.5 0 0 0 3 0V8.5L18.5 6'],
    'gearbox': ['M6 5v14M12 5v14M18 5v7H6'],
    'seats': ['M8 4.5h3a1.5 1.5 0 0 1 1.5 1.6l-.6 7.4H17a2 2 0 0 1 2 2V19H7.5L6.5 6.2A1.5 1.5 0 0 1 8 4.5Z', 'M9 19v1.5M17 19v1.5'],
    'vin-scan': ['M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16', 'M7.5 9v6M10 9v6M13 9v6M16.5 9v6'],
    'upload-queue': ['M7 18.5a4.5 4.5 0 0 1-.6-9A6 6 0 0 1 18 9.6a4.5 4.5 0 0 1-1 8.9Z', 'M12 11.5v5M9.8 13.7 12 11.5l2.2 2.2'],
    'time': ['M12 20.5a8.5 8.5 0 1 0 0-17 8.5 8.5 0 0 0 0 17Z', 'M12 7.5V12l3 2'],
    'error': ['M12 20.5a8.5 8.5 0 1 0 0-17 8.5 8.5 0 0 0 0 17Z', 'M12 7.5V13M12 16.3v.2'],
    'info': ['M12 20.5a8.5 8.5 0 1 0 0-17 8.5 8.5 0 0 0 0 17Z', 'M12 11v5.5M12 7.8v.2'],
    'check': ['M5 12.5l4.5 4.5L19 7.5'],
    'close': ['M6 6l12 12M18 6 6 18'],
    'add': ['M12 5v14M5 12h14'],
    'back': ['M14.5 6l-6 6 6 6'],
    'forward': ['M9.5 6l6 6-6 6'],
}
def icon_svg(paths, size=24, stroke='currentColor'):
    return ''.join(f'<path d="{d}"/>' for d in paths)

def build_icons():
    sprite = []
    for name, paths in ICONS.items():
        body = f'<g fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">{icon_svg(paths)}</g>'
        write(f'docs/brand/icons/{name}.svg', svg(24, 24, body, name))
        sprite.append(f'<symbol id="i-{name}" viewBox="0 0 24 24">{body}</symbol>')
    write('docs/brand/icons/icons-sprite.svg', f'<svg xmlns="http://www.w3.org/2000/svg" style="display:none">{"".join(sprite)}</svg>\n')

# ---------------------------------------------------------------- illustration
SEDAN = 'M28 150C28 128 38 119 70 113C110 105 150 100 187 96C226 67 264 52 326 50C394 48 434 63 480 94C522 98 556 102 568 116C577 129 577 151 568 164L540 169H522A50 50 0 0 0 422 169H190A50 50 0 0 0 90 169L46 168C34 166 28 160 28 150Z'
SUV = 'M30 152C30 130 38 120 66 114L150 104C168 76 188 58 246 56H446C474 56 494 68 520 100C550 104 568 112 572 126V160L540 169H522A50 50 0 0 0 422 169H190A50 50 0 0 0 90 169L46 168C36 166 30 160 30 152Z'
PICKUP = 'M28 152C28 132 36 122 64 116L148 106C166 78 184 62 226 60H316C332 60 342 70 350 102H560C570 102 574 110 574 118V160L548 169H522A50 50 0 0 0 422 169H190A50 50 0 0 0 90 169L46 168C34 166 28 160 28 152Z'
BODIES = {'sedan': SEDAN, 'suv': SUV, 'pickup': PICKUP}
def placeholder(kind, tone='#D8D5D1', wheel='#C4C0BB'):
    return (f'<path d="{BODIES[kind]}" fill="{tone}"/><circle cx="140" cy="169" r="40" fill="{wheel}"/><circle cx="472" cy="169" r="40" fill="{wheel}"/>')
def build_illustrations():
    for k in BODIES:
        write(f'docs/brand/illustration/placeholder-{k}.svg', svg(600, 220, f'<rect width="600" height="220" fill="#ECEAE7"/>{placeholder(k)}', f'{k} placeholder, photo coming', vb='0 20 600 200'))

# ---------------------------------------------------------------- tokens out
def dtcg():
    col = lambda v: {'$type': 'color', '$value': v}
    return {
        '$description': 'Garnet Brand v1 design tokens. Draft for client approval, 2026-12-04.',
        'palette': {k: col(v) for k, v in PALETTE.items()},
        'color': {'light': {k: col(v) for k, v in LIGHT.items()}, 'dark': {k: col(v) for k, v in DARK.items()}},
        'font': {'family': {'$type': 'fontFamily', '$value': ['Manrope', 'system-ui', 'sans-serif']}},
        'type': {n: {'$type': 'typography', '$value': {'fontFamily': 'Manrope', 'fontSize': f'{s}px', 'lineHeight': f'{l}px', 'fontWeight': w, 'letterSpacing': f'{t}em'}, '$description': u} for n, s, l, w, t, u in TYPE},
        'space': {str(v): {'$type': 'dimension', '$value': f'{v}px'} for v in SPACE},
        'radius': {k: {'$type': 'dimension', '$value': f'{v}px'} for k, v in RADIUS.items()},
        'shadow': {k: {'$type': 'shadow', '$value': v} for k, v in ELEVATION.items()},
        'motion': {
            'duration': {k: {'$type': 'duration', '$value': f'{v}ms'} for k, v in MOTION['duration'].items()},
            'easing': {k: {'$type': 'cubicBezier', '$value': v} for k, v in MOTION['easing'].items()},
        },
    }

def kebab(s): return ''.join('-' + c.lower() if c.isupper() else c for c in s)
def css():
    L = [':root {', '  /* Garnet Brand v1 tokens. Generated by docs/brand/build_assets.py. Do not edit by hand. */']
    L += [f'  --g-{kebab(k)}: {v};' for k, v in PALETTE.items()]
    L += [f'  --{kebab(k)}: {v};' for k, v in LIGHT.items()]
    L.append("  --font: 'Manrope', system-ui, -apple-system, 'Segoe UI', sans-serif;")
    for n, s, l, w, t, _ in TYPE:
        L.append(f'  --type-{kebab(n)}: {w} {s}px/{l}px var(--font); --track-{kebab(n)}: {t}em;')
    L += [f'  --space-{v}: {v}px;' for v in SPACE]
    L += [f'  --radius-{k}: {v}px;' for k, v in RADIUS.items()]
    L += [f'  --shadow-{k}: {v};' for k, v in ELEVATION.items()]
    L += [f'  --dur-{k}: {v}ms;' for k, v in MOTION['duration'].items()]
    L += [f'  --ease-{k}: cubic-bezier({",".join(str(x) for x in v)});' for k, v in MOTION['easing'].items()]
    L.append('  color-scheme: light;\n}')
    dark = '\n'.join(f'    --{kebab(k)}: {v};' for k, v in DARK.items())
    L.append(f'@media (prefers-color-scheme: dark) {{\n  :root:not([data-theme="light"]) {{\n{dark}\n    color-scheme: dark;\n  }}\n}}')
    L.append(f':root[data-theme="dark"] {{\n{dark}\n    color-scheme: dark;\n}}')
    return '\n'.join(L) + '\n'

def dart_color(h):
    h = h.lstrip('#'); a = h[6:8] if len(h) == 8 else 'FF'; return f'Color(0x{a.upper()}{h[:6].upper()})'

def flutter():
    fields = list(LIGHT.keys())
    decl = '\n'.join(f'  final Color {k};' for k in fields)
    ctor = '\n'.join(f'    required this.{k},' for k in fields)
    lv = '\n'.join(f'    {k}: {dart_color(v)},' for k, v in LIGHT.items())
    dv = '\n'.join(f'    {k}: {dart_color(v)},' for k, v in DARK.items())
    cw = ', '.join(f'Color? {k}' for k in fields)
    cwb = '\n'.join(f'      {k}: {k} ?? this.{k},' for k in fields)
    lerp = '\n'.join(f'      {k}: Color.lerp({k}, other.{k}, t)!,' for k in fields)
    styles = '\n'.join(
        f'  /// {u}\n  static const TextStyle {n} = TextStyle(fontFamily: family, fontSize: {s}, height: {l}/{s}, fontWeight: FontWeight.w{w}, letterSpacing: {t*s:.2f}{", fontFeatures: [FontFeature.tabularFigures()]" if n=="price" else ""});'
        for n, s, l, w, t, u in TYPE)
    pal = '\n'.join(f'  static const Color {k} = {dart_color(v)};' for k, v in PALETTE.items())
    return f'''// Garnet Brand v1 theme. Generated by docs/brand/build_assets.py; edit the tokens there.
//
// Fonts: bundle docs/brand/fonts/Manrope[wght].ttf as family "Manrope" in pubspec.yaml
// (or use the google_fonts package). Until then the platform sans-serif is used.
//
// Red rule: GarnetColors.action (red) is for browse and booking actions only.
// Money, payment and credit screens use GarnetColors.money (ink) buttons and no red.
// Errors use GarnetColors.error (mulberry) with an icon and words, never red.

import 'package:material_ui/material_ui.dart';

/// Core palette. Prefer the semantic [GarnetColors] in widgets.
abstract final class GarnetPalette {{
{pal}
}}

/// Semantic colours for one brightness. Read with `GarnetColors.of(context)`.
@immutable
class GarnetColors extends ThemeExtension<GarnetColors> {{
  const GarnetColors({{
{ctor}
  }});

{decl}

  static const GarnetColors light = GarnetColors(
{lv}
  );

  static const GarnetColors dark = GarnetColors(
{dv}
  );

  static GarnetColors of(BuildContext context) =>
      Theme.of(context).extension<GarnetColors>() ?? light;

  @override
  GarnetColors copyWith({{{cw}}}) => GarnetColors(
{cwb}
  );

  @override
  GarnetColors lerp(ThemeExtension<GarnetColors>? other, double t) {{
    if (other is! GarnetColors) return this;
    return GarnetColors(
{lerp}
    );
  }}
}}

/// Type scale. Sizes are logical pixels.
abstract final class GarnetType {{
  static const String family = 'Manrope';
{styles}
}}

abstract final class GarnetSpace {{
  {' '.join(f'static const double s{v} = {v};' for v in SPACE)}
}}

abstract final class GarnetRadius {{
  {' '.join(f'static const double {k} = {v};' for k, v in RADIUS.items())}
}}

abstract final class GarnetMotion {{
  static const Duration instant = Duration(milliseconds: {MOTION['duration']['instant']});
  static const Duration quick = Duration(milliseconds: {MOTION['duration']['quick']});
  static const Duration standard = Duration(milliseconds: {MOTION['duration']['standard']});
  static const Duration reveal = Duration(milliseconds: {MOTION['duration']['reveal']});
  static const Curve standardCurve = Cubic({', '.join(str(x) for x in MOTION['easing']['standard'])});
  static const Curve enterCurve = Cubic({', '.join(str(x) for x in MOTION['easing']['enter'])});
  static const Curve exitCurve = Cubic({', '.join(str(x) for x in MOTION['easing']['exit'])});
}}

abstract final class GarnetTheme {{
  static ThemeData light() => _build(Brightness.light, GarnetColors.light);
  static ThemeData dark() => _build(Brightness.dark, GarnetColors.dark);

  static ThemeData _build(Brightness b, GarnetColors c) {{
    final scheme = ColorScheme(
      brightness: b,
      primary: c.action,
      onPrimary: c.onAction,
      secondary: c.money,
      onSecondary: c.onMoney,
      error: c.error,
      onError: c.surface,
      errorContainer: c.errorContainer,
      onErrorContainer: c.text,
      surface: c.surface,
      onSurface: c.text,
      onSurfaceVariant: c.textSecondary,
      surfaceContainerLowest: c.bg,
      surfaceContainerHighest: c.surfaceSunken,
      outline: c.borderStrong,
      outlineVariant: c.border,
      inverseSurface: c.surfaceInverse,
      onInverseSurface: c.textInverse,
      scrim: c.scrim,
    );
    TextStyle t(TextStyle s) => s.copyWith(color: c.text);
    final textTheme = TextTheme(
      displayLarge: t(GarnetType.display),
      headlineLarge: t(GarnetType.h1),
      headlineMedium: t(GarnetType.h2),
      titleLarge: t(GarnetType.h3),
      titleMedium: t(GarnetType.title),
      bodyLarge: t(GarnetType.body),
      bodyMedium: t(GarnetType.bodySmall).copyWith(color: c.textSecondary),
      labelLarge: t(GarnetType.label),
      labelSmall: t(GarnetType.caption).copyWith(color: c.textSecondary),
    );
    const pill = StadiumBorder();
    return ThemeData(
      useMaterial3: true,
      brightness: b,
      colorScheme: scheme,
      fontFamily: GarnetType.family,
      textTheme: textTheme,
      scaffoldBackgroundColor: c.bg,
      extensions: [c],
      appBarTheme: AppBarTheme(backgroundColor: c.bg, foregroundColor: c.text, elevation: 0, scrolledUnderElevation: 0, titleTextStyle: t(GarnetType.title)),
      cardTheme: CardThemeData(color: c.surface, elevation: 0, margin: EdgeInsets.zero, shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(GarnetRadius.md))),
      filledButtonTheme: FilledButtonThemeData(style: FilledButton.styleFrom(backgroundColor: c.action, foregroundColor: c.onAction, minimumSize: const Size(48, 52), padding: const EdgeInsets.symmetric(horizontal: 22), shape: pill, textStyle: GarnetType.label)),
      outlinedButtonTheme: OutlinedButtonThemeData(style: OutlinedButton.styleFrom(foregroundColor: c.text, minimumSize: const Size(48, 52), side: BorderSide(color: c.borderStrong), shape: pill, textStyle: GarnetType.label)),
      textButtonTheme: TextButtonThemeData(style: TextButton.styleFrom(foregroundColor: c.text, textStyle: GarnetType.label)),
      chipTheme: ChipThemeData(backgroundColor: c.surface, selectedColor: c.surfaceInverse, labelStyle: GarnetType.label.copyWith(color: c.text), secondaryLabelStyle: GarnetType.label.copyWith(color: c.textInverse), shape: pill, side: BorderSide.none, padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8)),
      inputDecorationTheme: InputDecorationTheme(
        filled: true, fillColor: c.surface,
        contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 16),
        border: OutlineInputBorder(borderRadius: BorderRadius.circular(GarnetRadius.sm), borderSide: BorderSide(color: c.border)),
        enabledBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(GarnetRadius.sm), borderSide: BorderSide(color: c.border)),
        focusedBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(GarnetRadius.sm), borderSide: BorderSide(color: c.focus, width: 2)),
        errorBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(GarnetRadius.sm), borderSide: BorderSide(color: c.error, width: 2)),
        focusedErrorBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(GarnetRadius.sm), borderSide: BorderSide(color: c.error, width: 2)),
        errorStyle: GarnetType.bodySmall.copyWith(color: c.error),
      ),
      snackBarTheme: SnackBarThemeData(backgroundColor: c.surfaceInverse, contentTextStyle: GarnetType.bodySmall.copyWith(color: c.textInverse), behavior: SnackBarBehavior.floating, shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(GarnetRadius.sm))),
      bottomSheetTheme: BottomSheetThemeData(backgroundColor: c.surface, shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(GarnetRadius.lg)))),
      dividerTheme: DividerThemeData(color: c.border, thickness: 1, space: 1),
      focusColor: c.focus.withValues(alpha: .24),
      splashFactory: InkSparkle.splashFactory,
    );
  }}
}}
'''

if __name__ == '__main__':
    meta = build_logos(); build_app_icons(); build_icons(); build_illustrations()
    write('docs/brand/tokens/garnet.tokens.json', json.dumps(dtcg(), indent=2) + '\n')
    write('docs/brand/tokens/garnet.css', css())
    write('lib/brand/garnet_theme.dart', flutter())
    write('docs/brand/.wordmark.json', json.dumps(meta))  # outline data reused by the guideline builder
    print('ok', round(meta['word_w'], 1), round(meta['xh'], 1))
