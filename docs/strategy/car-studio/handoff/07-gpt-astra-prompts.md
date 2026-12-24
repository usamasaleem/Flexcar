# 07 GPT Astra image-generation prompts

Fifteen prompts: five for each direction. Each one is self-contained, so copy the text inside the code block and run it on its own.

| ID | Image | Aspect | Run order |
|---|---|---|---|
| A1 · B1 · C1 | Shared comparison screen, flat UI render | 9:19.5 portrait | Run first |
| A2 · B2 · C2 | Shared comparison screen in its presentation world | 2:3 portrait | Run second |
| A3 · B3 · C3 | Hero / cover poster | 2:3 portrait | |
| A4 · B4 · C4 | Moodboard sheet | 3:2 landscape | |
| A5 · B5 · C5 | Imagery treatment, before / after | 16:9 landscape | |

Rules that apply to every run:
- **Text:** in-image text is limited to the exact quoted strings. If the model garbles text, re-run, or ask for the same image with text removed and set the type afterwards.
- **Reference and safety:** these are exploration images. None of them may show a real brand, logo, licence plate or real person.

---

## Direction A · Telemetry

### A1 · Shared screen, flat UI render

```text
A high-fidelity mobile app UI design, a single iPhone screen shown flat and front-on, full bleed, portrait 1179x2556 (aspect 9:19.5). No hand, no perspective, no device frame beyond the screen's rounded corners and dynamic island. The app is "Car Studio", a premium automotive photo-editing app that removes the background from a car photo, places the car in a studio, adds a realistic shadow and sets the light. This is the editor screen while the user adjusts the car's shadow.

Visual language "Telemetry": the interface is an engineering drawing board, like a homologation sheet or wind-tunnel instrument. Near-black canvas #050506 with carbon #0E0F11 surfaces, graphite #2A2C30 hairlines, alloy grey #8B8F96 labels, bone white #E6E7E9 values. Exactly one accent colour: a tiny 6-pixel signal-orange #FF4F12 square marking the active value; no other colour anywhere. Thin dashed construction lines at low opacity and small solid white tick squares at grid intersections frame the photo, like registration marks. No cards, no pill buttons, no rounded containers, no gradients, no glass blur. Values hang from fine leader lines. At least two-thirds of the UI is empty black.

Typography: huge condensed bold italic numerals (like Barlow Condensed ExtraBold Italic) for values; condensed bold upright for words; very small uppercase wide-set monospace labels with wide letter-spacing.

Layout top to bottom, exact text only:
1. Status bar "9:41" with signal, wifi, battery icons in bone white.
2. Top bar: left "‹ Library", centre "Frame 07 · Sedan", right "Export" as plain text.
3. Tiny mono status line: "Background removed · edges 98%".
4. Photo canvas filling the top half edge to edge: a car on a seamless graphite-grey studio cyclorama. The car: a modern unbadged four-door sports sedan, fastback roofline, short overhangs, slim full-width LED light bars, flush door handles, 20-inch dark multi-spoke wheels, deep graphite-black metallic paint, no logos, no badges, no readable licence plate, no people. Front three-quarter view, nose pointing to the lower left, camera at headlight height, 50mm lens, wheels on the ground, front wheels straight. One soft key light from camera left at 34 degrees, high, drawing a clean highlight along the shoulder line; dense contact shadow under each tyre fading into a soft pool behind the car; faint floor reflection. The image is graded cool and near-monochrome. In the canvas top-left, a small hatched protractor arc labelled "34°". In the canvas bottom-left, small text toggle "Before / After". Crop-mark corners at the canvas edges.
5. Tool title "Shadow" in condensed bold.
6. The biggest element on the screen: the value "64" in enormous condensed bold italic, with a small "%" and the label "Softness"; faint outlined ghost numerals "63" above and "65" below it like a rolling odometer; the tiny orange square beside it.
7. A horizontal engraved tolerance ruler slider from 0 to 100, major tick every 5, ticks fading at both ends, the indicator at 64; end labels "Hard" on the left and "Soft" on the right.
8. One small line: "Length 1.4 m · Opacity 0.71".
9. Tool row of five small uppercase mono labels with thin line icons: "Cut-out", "Scene", "Shadow", "Light", "Grade"; "Shadow" is active, in bone white, the others grey.
10. Primary action "Apply" as a full-width bone-white bar with black text, square corners.
11. Home indicator.

Style: crisp, precise, premium automotive product design, Dribbble/Behance concept quality, sharp vector UI, photographic car. Avoid: generic SaaS dashboard, multiple accent colours, rounded cards, pills, glassmorphism, neon, gradients, sci-fi HUD clutter, lorem ipsum, any brand logo, any extra text.
```

### A2 · Shared screen in presentation

```text
A premium concept-presentation poster, portrait 2:3, for a car photo-editing app called "Car Studio" in the visual direction "Telemetry". Pure black background. A single iPhone shown front-on in the exact centre, upright, displaying the app's editor screen. Behind the phone, a huge darkened side view of a car fades into the black at about 12% visibility, like atmosphere. Thin dashed white construction lines at 30% opacity form a loose grid across the poster: two verticals bordering the phone, three horizontals, two long diagonals; small solid white squares at some intersections like registration ticks. A hatched protractor arc beside the phone labelled "34°". Below the phone, a small white engineering-drawing title block overlapping the phone's lower edge reads "CALIBRATED" in condensed bold italic with tiny mono text "DWG CS-TLM-01". At the top centre, small text "CAR STUDIO"; at the bottom centre "2026©".

The phone screen: near-black UI #050506 with thin dashed construction lines. Top bar "‹ Library", "Frame 07 · Sedan", "Export". Tiny status line "Background removed · edges 98%". Top half: a photo of a modern unbadged four-door sports sedan, fastback roofline, slim full-width LED light bars, 20-inch dark multi-spoke wheels, deep graphite-black metallic paint, no logos or plates, front three-quarter view with the nose to the lower left, camera at headlight height, on a graphite studio cyclorama, soft key light from camera left at 34 degrees, dense contact shadow under the tyres, faint floor reflection, cool near-monochrome grade. Below: title "Shadow", an enormous condensed bold italic "64" with "%" and label "Softness", faint outlined ghost numerals above and below, a tiny 6-pixel signal-orange #FF4F12 square beside it (the only colour in the whole poster), an engraved ruler slider 0 to 100 set at 64 with "Hard" and "Soft" at its ends, small text "Length 1.4 m · Opacity 0.71", a tool row "Cut-out  Scene  Shadow  Light  Grade" with Shadow active, and a bone-white square-cornered "Apply" bar.

Mood: precise, cinematic, monochrome, like a supercar launch poster crossed with a technical drawing. Generous negative space. Avoid: colour besides the single orange square, rounded cards, pills, glass, gradients, real car brands, logos, extra text.
```

### A3 · Hero / cover poster

```text
A cinematic portrait poster, 2:3, for "Car Studio", an automotive photo-editing app, in the "Telemetry" style: editing as calibration. Overhead plan view, shot straight down, of a modern unbadged silver sports car parked on wet black asphalt at night in light rain, lit by one soft source, water beads on the paint, reflections in puddles, deep crushed blacks, cool grayscale grade with slight contrast. Over the photo, a precise engineering drawing in thin bone-white lines: dimension lines measuring the wheelbase with the label "WB 3 040" and the track "TRACK 1 486", crop-mark corners, small coordinates "X 0412  Y 0880" in tiny uppercase monospace, a hatched protractor arc labelled "34°" at the front of the car. On the left, an enormous condensed bold italic numeral "64" with a small "%", faint outlined numerals "63" above and "65" below like an odometer, and a tiny label "SHADOW · SOFTNESS". A single 6-pixel signal-orange square #FF4F12 next to the 64, the only colour in the image. Top centre small text "CAR STUDIO", beneath it in small serif italic "telemetry, for the photographed car". Bottom centre "2026©". At least 65% of the frame is dark negative space. Style: premium car-launch poster, technical and editorial, razor sharp. Avoid: neon, sci-fi HUD clutter, glowing blue lines, extra colours, logos, licence plates, people, extra text.
```

### A4 · Moodboard

```text
A curated art-direction moodboard sheet, landscape 3:2, for a car photo-editing app's visual direction called "Telemetry" (editing as calibration, the engineering drawing board). Near-black #050506 background with a fine dashed grid. Arranged on a strict 6-column grid with generous gaps and tiny uppercase monospace captions under each tile (A, B, C...). Tiles: A, overhead plan view of a silver sports car on wet black asphalt in rain, grayscale; B, a black performance car in a dark studio lit by a single raking key light at 34 degrees, only the shoulder line glowing; C, a single thin horizontal line of light across dark car bodywork; D, a long-exposure motion blur of a car with one orange light streak, the only warm colour on the sheet; E, a crop of enormous condensed bold italic numerals "34°" bleeding off the tile; F, a technical side elevation drawing of a sedan with dimension lines and "WHEELBASE 3 040"; G, three texture swatches: 45-degree hatch, a fine datum grid, a knurled metal dial edge; H, a row of colour chips: #050506, #0E0F11, #2A2C30, #8B8F96, #E6E7E9 and a tiny #FF4F12. Title top-left in condensed bold "TELEMETRY" with small mono "DIRECTION A · MOODBOARD". All photos share a cool grayscale grade with crushed blacks. Style: premium agency presentation, restrained, precise. Avoid: colourful images, logos, brand names, people, rounded cards, drop shadows, clutter.
```

### A5 · Imagery treatment, before / after

```text
A side-by-side before/after comparison, landscape 16:9, showing what a car photo-editing app called "Car Studio" does, in the "Telemetry" style. Left half labelled in tiny uppercase monospace "A · SOURCE": an ordinary smartphone photo of a modern unbadged four-door sports sedan with deep graphite-black metallic paint, front three-quarter view, parked on a sunlit forecourt at midday, flat harsh top light, clutter behind it (a wall, a bin, parked cars), slightly crooked framing. Right half labelled "B · CALIBRATED": the exact same car in the exact same pose, background removed and placed on a seamless graphite-grey studio cyclorama, one soft key light from camera left at 34 degrees drawing a clean highlight along the shoulder line, a dense contact shadow under each tyre fading into a soft pool, a 12% floor reflection, cool near-monochrome proof grade. A thin vertical dashed line divides the halves. Over the right half, fine bone-white annotations with leader lines: a hatched protractor arc "34°", "KEY 5600K", "CONTACT SHADOW ×3", "FLOOR REFLECT. 12%", crop-mark corners. Black #050506 frame around both images, a tiny 6-pixel orange #FF4F12 square beside "B · CALIBRATED". Avoid: logos, licence plates, people, colourful backgrounds on the right, extra text, sci-fi effects.
```

---

## Direction B · Darkroom

### B1 · Shared screen, flat UI render

```text
A high-fidelity mobile app UI design, a single iPhone screen shown flat and front-on, full bleed, portrait 1179x2556 (aspect 9:19.5). No hand, no perspective, no device frame beyond the screen's rounded corners and dynamic island. The app is "Car Studio", a premium automotive photo-editing app that removes the background from a car photo, places the car in a studio, adds a realistic shadow and sets the light. This is the editor screen while the user adjusts the car's shadow.

Visual language "Darkroom": the app is a photographic darkroom, not a dashboard; editing is developing a print. Warm developer-black canvas #0B0A09, warm dark-brown rules #2E2A25, warm grey secondary text #8C857A, warm paper-grey body #CFC8BA, fibre-white type #EEEAE1. Never pure white, never pure black. No red on this screen. Warm silver-gelatin monochrome image grade with subtle film grain on the background only. No cards, no pills, no rounded panels, no gradients, no glass; images are held by four L-shaped crop marks.

Typography: a narrow heavy italic grotesk (like Archivo Black at narrow width) for the big value; a regular grotesk for UI; a small uppercase typewriter-style monospace for film edge codes; one rough grease-pencil handwritten note.

Layout top to bottom, exact text only:
1. Status bar "9:41" with signal, wifi, battery icons in fibre white.
2. Top bar: left "‹ Library", centre "Frame 07 · Sedan", right "Export" as plain text.
3. Tiny mono status line: "Background removed · edges 98%".
4. A thin 35mm film-edge rail above the photo: a row of small rectangular sprocket holes and the edge code "CS 400 ▸ 07A" in tiny mono.
5. Photo canvas filling the top half edge to edge, held by crop marks: a car on a seamless black studio sweep. The car: a modern unbadged four-door sports sedan, fastback roofline, short overhangs, slim full-width LED light bars, flush door handles, 20-inch dark multi-spoke wheels, deep graphite-black metallic paint, no logos, no badges, no readable licence plate, no people. Front three-quarter view, nose pointing to the lower left, camera at headlight height, 50mm lens, wheels on the ground, front wheels straight. One soft key light from camera left at 34 degrees, high, drawing a clean highlight along the shoulder line; dense contact shadow under each tyre fading into a soft pool behind the car; faint floor reflection. Rendered in warm silver-gelatin monochrome like a fibre print emerging from black. In the canvas top-left a small thin angle mark "34°". In the canvas bottom-left small text "Before / After".
6. Tool title "Shadow".
7. The biggest element on the screen: the value "64" in enormous narrow heavy italic, small "%", label "Softness".
8. A test strip instead of a slider: seven hard-edged rectangular steps side by side, edge to edge with no gaps, each showing the same car's tyre and shadow at increasing softness, labelled underneath in tiny mono "10  25  40  52  64  78  90"; the "64" step circled by a rough white grease-pencil ellipse with the handwritten note "this one". Tiny labels "Hard" at the left end, "Soft" at the right end.
9. One small line: "Length 1.4 m · Opacity 0.71".
10. Tool row of five labels: "Cut-out", "Scene", "Shadow", "Light", "Grade"; "Shadow" is active and underlined with a short hand-drawn stroke, the others warm grey.
11. Primary action "Apply" as a full-width fibre-white bar with black text, square corners.
12. Home indicator.

Style: tactile but 2026-premium, silver gelatin, quiet and confident, Dribbble/Behance concept quality. Avoid: sepia kitsch, scratches and dust, fake vintage, cool blue tones, red, multiple colours, rounded cards, pills, glassmorphism, sliders, lorem ipsum, logos, extra text.
```

### B2 · Shared screen in presentation

```text
A premium concept-presentation image, portrait 2:3, for a car photo-editing app called "Car Studio" in the visual direction "Darkroom". The scene is a darkroom light table seen from directly above: warm near-black surface #0B0A09. Off-centre on the left third, an iPhone lies flat, front-on, showing the app's editor screen. Around it, arranged like a working table: a strip of 35mm film negatives with sprocket holes and edge code "CS 400 ▸ 07A", a small fibre-paper test-strip print of a car in seven stepped exposures, two loose 8x10 warm-tone silver prints of the same car partly overlapping, a white grease pencil, and crop-mark L-brackets. One small red safelight dot glowing in the top-right corner, the only colour. Soft overhead light, deep shadows.

The phone screen: warm black UI. Top bar "‹ Library", "Frame 07 · Sedan", "Export"; tiny line "Background removed · edges 98%"; a film-edge rail with sprocket holes. Top half: a modern unbadged four-door sports sedan, fastback roofline, slim full-width LED light bars, 20-inch dark multi-spoke wheels, deep graphite-black paint, no logos or plates, front three-quarter view with the nose to the lower left, camera at headlight height, on a black studio sweep, soft key light from camera left at 34 degrees, dense contact shadow under the tyres, rendered in warm silver-gelatin monochrome. Below: title "Shadow", an enormous narrow heavy italic "64" with "%" and label "Softness", a seven-step test strip "10 25 40 52 64 78 90" with the 64 step circled in white grease pencil and the note "this one", small text "Length 1.4 m · Opacity 0.71", tool row "Cut-out  Scene  Shadow  Light  Grade" with Shadow active, and a fibre-white square-cornered "Apply" bar.

Mood: quiet, crafted, premium, photographic. Avoid: sepia kitsch, dust and scratches, colourful objects, logos, people's hands, clutter, extra text.
```

### B3 · Hero / cover poster

```text
A cinematic landscape-cropped hero inside a portrait 2:3 poster for "Car Studio", an automotive photo-editing app, in the "Darkroom" style: develop, not edit. Background warm developer black #0B0A09. In the upper two-thirds, a side-profile photograph of a modern unbadged four-door sports sedan with a fastback roofline, deep black paint, 20-inch multi-spoke wheels, no logos or plates, on a black studio sweep with one soft key light from above. The image is printed as a darkroom test strip: seven vertical bands across the car, each a step brighter from left to right, as if exposed for 2s, 4s, 6s, 8s, 12s, 16s, 24s, with those labels in tiny typewriter mono along the top; the "16s" band circled by a rough white grease-pencil ellipse. Warm silver-gelatin monochrome, fine grain in the background only. A 35mm film-edge rail with sprocket holes and "CS 400 ▸ 16A" runs above the print. Below the image, a huge narrow heavy italic headline "DEVELOP" where "DEV" is dimmed warm grey #8C857A and "ELOP" is fibre white #EEEAE1, followed by a handwritten grease-pencil note "not edit." Small top-left text "CAR STUDIO", bottom-right "2026©". One tiny red full stop #D2301E is the only colour. Style: premium, tactile, 2026 photographic editorial. Avoid: sepia kitsch, fake scratches, vintage clichés, multiple colours, logos, people, extra text.
```

### B4 · Moodboard

```text
A curated art-direction moodboard, landscape 3:2, for a car photo-editing app's visual direction "Darkroom" (editing as developing a silver print). Laid out like a photographer's light table: warm near-black surface, asymmetric arrangement, items pinned or overlapping, with tiny typewriter-mono captions. Items: a strip of 35mm film negatives with sprocket holes and edge codes "CS 400 ▸ 21A"; an 8x12 warm-tone fibre print of a black car lit from directly above, the roof dodged lighter; a close crop of red safelight glow on a darkroom wall; a close crop of a thin edge light along car bodywork; a contact sheet of nine small frames of the same car on different backdrops, two circled in white grease pencil and one crossed out; surface swatches labelled "Silver grain · ISO 400", "Fibre base", "Warm tone", "Matt fibre"; a seven-zone warm grey step wedge; a nearly black "latent image" print where the car is barely visible; colour chips #0B0A09, #2E2A25, #8C857A, #CFC8BA, #EEEAE1 and a tiny #D2301E. Title top-left in narrow heavy italic "DARKROOM" with small mono "DIRECTION B · MOODBOARD". All photographs warm silver-gelatin monochrome. Style: premium, quiet, crafted. Avoid: kitsch vintage, scratches, colourful photos, logos, people, clutter.
```

### B5 · Imagery treatment, before / after

```text
A side-by-side before/after comparison, landscape 16:9, showing what a car photo-editing app called "Car Studio" does, in the "Darkroom" style. Both halves are shown as prints on a warm near-black surface with L-shaped crop marks at their corners. Left print labelled in tiny typewriter mono "NEGATIVE · AS SHOT ON A PHONE": an ordinary full-colour smartphone photo of a modern unbadged four-door sports sedan with deep graphite-black metallic paint, front three-quarter view, on a sunlit forecourt with clutter behind, flat harsh light. Right print labelled "PRINT · LIFTED, PLACED, TONED": the exact same car and pose, background removed, placed on a seamless black studio sweep, one soft key light from above at 30 degrees shaping the bodywork, a dense contact line under each tyre fading softly over about 40% of the car's length, rendered in warm silver-gelatin monochrome, blacks holding detail in the tyres and glass, fine grain in the background only. A thin hand-drawn white grease-pencil arrow from left to right with the note "contact shadow" pointing at the tyres. A 35mm film-edge rail with sprocket holes runs along the top. Avoid: sepia kitsch, scratches, logos, licence plates, people, extra text.
```

---

## Direction C · Atelier

### C1 · Shared screen, flat UI render

```text
A high-fidelity mobile app UI design, a single iPhone screen shown flat and front-on, full bleed, portrait 1179x2556 (aspect 9:19.5). No hand, no perspective, no device frame beyond the screen's rounded corners and dynamic island. The app is "Car Studio", a premium automotive photo-editing app that removes the background from a car photo, places the car in a studio, adds a realistic shadow and sets the light. This is the editor screen while the user adjusts the car's shadow.

Visual language "Atelier": a light, editorial, fashion-magazine interface, like the art desk of a luxury motoring magazine crossed with a coachbuilder's fitting room. Light mode only. Canvas is warm studio-cyclorama off-white #F7F6F3, panels bone #ECE9E3, hairlines paper grey #D8D5CF, dimmed text silver #A8A49D, captions graphite #5B5955, all type ink black #141413. Exactly one accent: a small deep rouge red #9A1F1A pin on the slider; no other colour. Structure comes from hairlines and generous white space, not boxes. No cards, no pills, no rounded containers, no gradients, no glass.

Typography: a high-contrast Didone serif (like Bodoni Moda) with a black italic for the big numeral; a flowing elegant script (like Mrs Saint Delafield) used once for the car's name; a calm plain grotesk for UI text; tiny uppercase tracked monospace for folios.

Layout top to bottom, exact text only:
1. Status bar "9:41" with signal, wifi, battery icons in ink black.
2. Top bar: left "‹ Library", centre "Frame 07 · Sedan", right "Export" as plain text.
3. Tiny mono status line: "Background removed · edges 98%".
4. Photo canvas filling the top half edge to edge: a car on a seamless bone-white studio cyclorama, no visible horizon line. The car: a modern unbadged four-door sports sedan, fastback roofline, short overhangs, slim full-width LED light bars, flush door handles, 20-inch dark multi-spoke wheels, deep graphite-black metallic paint, smoked dark glass, no logos, no badges, no readable licence plate, no people. Front three-quarter view, nose pointing to the lower left, camera at headlight height, 50mm lens, wheels on the ground, front wheels straight. One soft key light from camera left at 34 degrees, high, a long top softbox drawing a clean highlight along the shoulder line; a tight dark contact shadow core under each tyre and a soft occlusion pool; an 8% floor reflection fading quickly. On the canvas, top-right, the script signature "Aurelia" in graphite. Top-left a fine thin angle mark "34°". Bottom-left small text "Before / After". Under the canvas a tiny mono folio "PLATE 07".
5. Tool title "Shadow" in roman Didone serif.
6. The biggest element on the screen: the value "64" in enormous black-italic Didone serif, with a small "%" and a small grotesk label "Softness".
7. A tailor's measuring tape as the slider: a thin horizontal paper-coloured band with fine ink ticks and small numbers 0, 20, 40, 60, 80, 100, and a single rouge-red pin standing at 64; tiny labels "Hard" at the left end and "Soft" at the right end.
8. One small line: "Length 1.4 m · Opacity 0.71".
9. Tool row of five words in small grotesk: "Cut-out", "Scene", "Shadow", "Light", "Grade"; "Shadow" in ink with a fine underline, the others in silver grey.
10. Primary action "Apply" as a full-width ink-black bar with off-white text, square corners.
11. Home indicator.

Style: luxurious, calm, editorial, magazine-cover quality, Dribbble/Behance concept quality. Avoid: dark mode, more than one script, colour besides the rouge pin, rounded cards, pills, glassmorphism, gradients, generic fashion clichés, lorem ipsum, logos, extra text.
```

### C2 · Shared screen in presentation

```text
A premium concept-presentation image, portrait 2:3, for a car photo-editing app called "Car Studio" in the visual direction "Atelier". The whole image is a bright seamless bone-white photography cyclorama #F7F6F3 with soft daylight. An iPhone stands upright, front-on, slightly right of centre, showing the app's editor screen, with a soft natural contact shadow on the floor beneath it. Behind it, an enormous high-contrast Didone serif masthead "Atelier" in ink black #141413 runs across the upper third, and the phone overlaps only the lower third of the last letters, so the word stays legible. Very faint thin dashed construction lines and small square corner ticks in ink at low opacity. A small tag card leans against the phone's foot reading "The Cover Issue" in Didone with a script line beneath. Tiny mono folio "Nº 07 · WINTER 2026" top-right, "2026©" bottom-centre.

The phone screen: light off-white UI. Top bar "‹ Library", "Frame 07 · Sedan", "Export"; tiny line "Background removed · edges 98%". Top half: a modern unbadged four-door sports sedan, fastback roofline, slim full-width LED light bars, 20-inch dark multi-spoke wheels, deep graphite-black metallic paint, smoked glass, no logos or plates, front three-quarter view with the nose to the lower left, camera at headlight height, on a bone cyclorama, soft key light from camera left at 34 degrees, tight contact shadow under the tyres, faint floor reflection, script signature "Aurelia". Below: title "Shadow", an enormous black-italic Didone "64" with "%" and label "Softness", a tailor's-tape slider 0 to 100 with a single small rouge-red #9A1F1A pin at 64 (the only colour in the image) and "Hard" and "Soft" at its ends, small text "Length 1.4 m · Opacity 0.71", tool row "Cut-out  Scene  Shadow  Light  Grade" with Shadow active, and an ink-black square-cornered "Apply" bar.

Mood: luxury magazine cover, calm, lit, expensive. Avoid: dark backgrounds, extra colours, logos, people, clutter, extra text.
```

### C3 · Hero / cover poster

```text
A luxury motoring-magazine cover, portrait 2:3, for "Car Studio", an automotive photo-editing app, in the "Atelier" style: every car photo deserves a cover. Bright seamless bone-white studio cyclorama #F7F6F3, soft daylight. Across the top, an enormous high-contrast Didone serif masthead "Atelier" in ink black #141413. In front of it, a modern unbadged four-door sports sedan with a fastback roofline, deep graphite-black metallic paint, smoked glass, slim full-width LED light bars, 20-inch dark multi-spoke wheels, no logos or plates, in front three-quarter view with the nose to the lower left, camera at headlight height. The car's roofline overlaps only the lower third of the letters "ier", so the whole word stays readable. A long top softbox draws one clean highlight along the shoulder line, a tight contact shadow sits under each tyre, and an 8% floor reflection fades within a hand's width. Top-right, the script signature "Aurelia" in graphite. Left, a large thin outlined Didone italic numeral "07". Small mono folio top-left "CAR STUDIO · ISSUE Nº 07 · WINTER 2026". Bottom-left a short caption in small grotesk: "Photographed on a driveway at 16:40. Lifted, set on a bone cyclorama, key light 34° camera left." Bottom-right a small ink label card "The Cover Issue". Optional: one tiny rouge-red #9A1F1A detail, nothing else coloured. Very faint thin dashed construction lines and corner ticks in ink at low opacity. Style: commissioned editorial car photography, restrained luxury. Avoid: dark mode, multiple colours, fashion-model people, logos, licence plates, extra text.
```

### C4 · Moodboard

```text
A curated art-direction moodboard, landscape 3:2, for a car photo-editing app's visual direction "Atelier" (light, editorial, couture; the car is the model, the edit is the styling, the export is the cover). Warm bone background #ECE9E3, laid out like a magazine art desk with generous white space, hairline rules and tiny tracked uppercase monospace captions ("PLATE 12 — FORM", "LIGHT", "THE RED THREAD", "DETAIL — SPOKE", "MATERIAL"). Items: a silver car in side profile on a pale grey seamless sweep; a white wall in hard noon sun casting crisp shadows; a black-and-white car rear three-quarter photo where only the taillight is kept deep red (the only colour, about 1% of the sheet); a tight crop of a multi-spoke wheel; a crop of stitched black leather; four material swatches labelled "Alloy", "Stock", "Ink", "Sweep"; a typography specimen showing a huge Didone serif "Plate" and a script "Aurelia GT"; colour chips #F7F6F3, #ECE9E3, #D8D5CF, #A8A49D, #5B5955, #141413 and a tiny #9A1F1A. A handwritten-style art director's note card: "Red cars arrive red. We grade them to silver." Title top-left in Didone "Atelier" with mono "DIRECTION C · MOODBOARD". All photos graded silver and neutral. Style: luxury editorial, calm, precise. Avoid: dark backgrounds, saturated colour, people, logos, clutter.
```

### C5 · Imagery treatment, before / after

```text
A side-by-side before/after comparison, landscape 16:9, showing what a car photo-editing app called "Car Studio" does, in the "Atelier" style, laid out like a magazine spread on warm bone paper #ECE9E3 with hairline rules and tiny mono captions. Left image captioned "BEFORE — AS SHOT · PHONE · HARD NOON SUN · BUSY WALL": an ordinary smartphone photo of a modern unbadged four-door sports sedan with deep graphite-black metallic paint, front three-quarter view, parked on a driveway in harsh midday sun with a cluttered wall behind it, slightly crooked. Right image captioned "AFTER — PLATE 07 · SWEEP BONE · KEY 34° CL", cropped to a 2.39:1 letterbox: the exact same car and pose, background removed, glass smoked dark so no old background shows through, placed on a seamless bone-white cyclorama with no visible horizon, a long top softbox drawing one clean highlight along the shoulder, a tight dark contact shadow core under each tyre plus a soft occlusion pool, an 8% floor reflection fading quickly, neutral silver grade. Under the right image, the script signature "Aurelia" in graphite and small grotesk "Sedan · four-door · 2026". A large thin outlined Didone numeral "07" in the margin. Avoid: logos, licence plates, people, colour casts, dark mode, extra text.
```
