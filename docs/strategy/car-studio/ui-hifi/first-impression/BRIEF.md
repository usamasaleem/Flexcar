# First Impression · shared brief (Phase FI, 2026-12-16)

Root: `docs/strategy/car-studio/` (call it ROOT). Work only inside your own folder `ui-hifi/first-impression/<your-folder>/`. Never edit files outside it.

## Read first (skim, ~3 min)
- `ROOT/CREATIVE-DIRECTION.md` (Telemetry DNA, palette, principles; note D17: NO serif italic anywhere).
- `ROOT/DECISIONS.md` D10–D17 (title block, one-orange → D16 orange rule, D17 no serif italic).
- `ROOT/ui-hifi/ledger-evo/final/SPEC.md` + `home.html` / `editor.html` / `library.html` and their PNGs: the approved Ledger Refined Final. Reuse its CSS vocabulary (fonts, rails, rows, title block, index, plate ticks).
- `ROOT/ux/04-UX-ARCHITECTURE.md` §4 F-01 and §8 ST-01 (empty Studio), plus the O13 amendment.
- Baseline to beat: `ROOT/ui-hifi/onboarding/` (O13 concept: a conventional 3-slide intro). Its PNGs are the "before".

## Hard rules
- Identity is LOCKED (Ledger Refined Final, D14). Do not redesign it; extend it. Palette only: Void #050506, Carbon #0E0F11, Graphite #2A2C30, Alloy #8B8F96, Bone #E6E7E9, Datum orange #FF4F12.
- Type: Barlow Condensed 700 upright (words), Barlow Condensed 800 italic (numerals only), Inter Tight 600, Martian Mono 400/500 (uppercase, .12em). Google Fonts import: `https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,700;1,800&family=Inter+Tight:wght@400;600&family=Martian+Mono:wght@400;500&display=block`. **No serif, no serif italic (D17).**
- D16 orange: orange = what is changing or live; max 3 marks per screen, all about the same thing; never decoration, never selection, never large fills.
- Square corners, no glass/blur cards, no decorative gradients (a photo's own light is fine; a scrim only if text legibility truly needs it, and say why). 70/30 silence.
- No account and no permission prompt before the first photo (approved architecture: system photo picker needs none; camera asks at first use). Skip available on anything longer than one beat; no slow unskippable motion; returning users go straight to Studio.
- Landing state must be the empty Studio ST-01: masthead `STUDIO / LEDGER`, `00 entries`, empty plate `NO ENTRIES · PLATE 00`, line "Photograph a car. We do the studio.", title block `NEXT · 0001 | NEW ENTRY +` at y 692–748, index 01 Studio / 02 Edit (disabled) / 03 Scenes (disabled) at y 764. You may refine how you arrive there, not its content.
- No predictable 3-slide carousel. No illustrations. No meaningless telemetry (every number/line must mean something true).
- No readable plates, logos or brand marks. Everything is **internal only**. Mark every stand-in image you use as "TEMP · needs final image generation" in your NOTES.

## Images (ROOT/img/, reference from your folder as `../../../img/<file>`)
Brand-safe stand-ins: `shadowed-performance-car.png` (portrait, dark, raking light), `taillight-in-mist.png` (portrait, rear detail), `covered-side.png` + `revealed-side.png` (same red car under a cover / revealed, dark studio, landscape), `hero-front34.png` (red sedan as shot outdoors, square) + `cutout-front34.png` (same car, cut out, black bg baked), `side-grey.png`, `side-red.png`, `future-tourer.png`, `interior.png`, `rear34.png`. Avoid `rain-overhead.png` (recognisable silhouette), `offer-dusk.png` (plate), `reference.png` (third-party UI). Use CSS crops / object-position / filters (grayscale, contrast) freely; never edit the files.

## Screens to produce (390×844, one HTML each, rendered to PNG)
1. Native launch screen (static; must be buildable as iOS LaunchScreen / Android 12 splash: solid Void + centred mark ≤ 160 dp safe circle + optional bottom branding).
2. Branded splash / animated brand introduction: 2–3 keyframes.
3. Welcome.
4. Walkthrough / feature introduction (the story of the product: photo → cutout → scene/light). NOT a 3-slide carousel; find a stronger narrative device. As few screens as the story needs.
5. Get Started moment.
6. First-time transition into Studio: 1–2 keyframes + the landing ST-01.
7. Returning-user launch: one frame or a note (splash → approved home.png).
Keyframes count as screens; aim for 8–12 PNGs total.

## Render
`"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=2 --window-size=390,844 --virtual-time-budget=4000 --screenshot=<ABS png> file://<ABS html>`
View every PNG with the Read tool. Make a contact sheet by writing a small HTML that shows 3 PNGs at 390 px each and screenshotting it at 1182×844. Iterate at least twice: render → inspect → fix. Check text overflow, alignment to the 16 pt margins / 4 pt grid, orange count, legibility over photos.

## Deliver in your folder
- `NN-name.html` + `NN-name.png` for each screen, numbered in journey order.
- `NOTES.md` (≤ 60 lines): the narrative device in one sentence; screen list with one line each; motion direction per transition (ms, easing, what moves, reduced-motion fallback); orange marks per screen; temp images needing final generation with a one-line generation spec each (subject, framing, light, aspect, no text/logos/plates); your honest self-score on the gate (craft 25, originality 20, Ledger fidelity 20, cinematic story & motion 20, usability 15) with visual reasons.
Budget: ~12 minutes. Do not write Flutter or app code.
