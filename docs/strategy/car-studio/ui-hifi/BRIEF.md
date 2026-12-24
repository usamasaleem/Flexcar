# Hi-fi UI exploration brief (shared by all three concept agents)

Project root: /Users/mac/orca/workspaces/Flexcar-usamasaleem/glaucus/docs/strategy/car-studio
Read first: CREATIVE-DIRECTION.md, DECISIONS.md (D1–D12, esp. D8, D10–D12), VISUAL-REFERENCES.md, round-2/index.html, ui-exploration/README.md and ui-exploration/gallery/*.png (prior Bench/Sector/Roll editor studies), ui-exploration/apply-button-concepts.md, telemetry/index.html.

## Product
Car Studio: mobile photo editor for car listings. Journey: Home/Studio (recent projects, start new from photo) → Photo Editor (background removed, controls: Scene, Shadow, Light, Reflection; adjust a value; Apply; export) → Background/Scene Library (choose environment: studio cyc, concrete, salt flat, dusk, etc.).

## Telemetry DNA (non-negotiable)
- Palette only: Void #050506, Carbon #0E0F11, Graphite #2A2C30, Alloy #8B8F96, Bone #E6E7E9, Datum orange #FF4F12 used once per screen max (the single signal). Black-on-white enabled Apply per D12.
- Type: Barlow Condensed (800 italic numerals/values, 700 upright words), Inter Tight 600 for secondary UI text (D12), Martian Mono sparingly for data, Instrument Serif italic at most once.
- Graphic language: dashed construction lines, tick squares at corners, 34° hatched protractor, ±1 ghost readout, ~70% empty space. Square corners. No cards/pills/gradients/glass/glow/neon/HUD clutter. Every annotation must measure something real.
- Apply button = full-width Title block (D10–D12): outlined square two-cell block, mono change cell left, white action cell "APPLY →" black text.

## Frame (identical for all concepts)
Each screen: 390 × 844 CSS px phone frame, rendered at deviceScaleFactor 2 → 780×1688 PNG. Status bar at top (9:41). Touch targets ≥ 44 px.
Imagery: use the same files for all concepts, by relative path from your concept folder:
- Editor car: ../img/cutout-front34.png (also ../img/hero-front34.png, ../img/side-grey.png)
- Home recents: ../img/hero-front34.png, ../img/rear34.png, ../img/side-red.png, ../img/revealed-side.png
- Scene library thumbs: ../img/offer-dusk.png, ../img/rain-overhead.png, ../img/taillight-in-mist.png, ../img/shadowed-performance-car.png, ../img/covered-side.png, ../img/future-tourer.png
Fonts: load from Google Fonts in HTML (Barlow Condensed, Inter Tight, Martian Mono, Instrument Serif). Wait for fonts before screenshot.

## Output (in ui-hifi/<concept-slug>/)
- home.html, editor.html, library.html (each self-contained), and home.png, editor.png, library.png.
- Render with: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=2 --window-size=390,844 --virtual-time-budget=4000 --screenshot=<out.png> file://<abs path>
- CONCEPT.md: name, creative rationale, interaction philosophy (how each screen is navigated and operated, gestures, states), DNA mapping, known weaknesses, self-score on the rubric (Telemetry fidelity 25, typography & composition 20, originality 20, mobile usability 20, craft 15) — honest, not inflated.

## Loop
Build → render → LOOK at the PNG with Read tool → critique against DNA and rubric → refine. Up to 5 iterations; keep the best, reject regressions. Must view every PNG. Do not write Flutter, production assets, or touch files outside your concept folder.
