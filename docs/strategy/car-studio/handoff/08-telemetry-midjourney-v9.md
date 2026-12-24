# 08 Telemetry: Midjourney V9 visual discovery

For moodboarding and visual discovery only. These prompts produce no app screens, no production assets and no code. Each prompt is self-contained and ready to paste after `/imagine`.

## Telemetry DNA (keep in every image)

| Keep | Why |
|---|---|
| Black, graphite, alloy and bone monochrome | The world is metal and void |
| **One** signal orange `#FF4F12`, tiny | The datum: it marks the one thing being measured |
| Condensed bold italic numerals, with ±1 ghosts | Numbers are the hero |
| Dashed construction lines, tick squares, 34° arcs | Measure, don't decorate: every line carries a value |
| One raking key light | Light has an angle |
| At least 70% empty space; the car is the only object | Silence is the luxury |

**Unexplored territory this round:**
- aerodynamics and wind-tunnel smoke;
- machined metal as type;
- light as a measuring instrument;
- the shadow and the tyre as data;
- the absence of the car;
- precision tools as still life.

**Avoid in every image:** generic racing liveries and chequered flags, gaming or cockpit HUDs, meaningless annotation, cyberpunk, neon, clutter, SaaS UI, real car brands and logos.

## Parameter notes

- `--v 9` assumes V9 is selected by version number. If your account sets the version in settings, drop the flag. I couldn't verify V9's exact parameter set, so check `--style raw`, `--chaos` and `--no` against the current docs before a long run.
- Stylize rises by level: 100 for foundational, 250 for experimental, 400 for boundary-pushing. Chaos is added only at the boundary level.
- Text: Midjourney handles short quoted strings. Every prompt uses at most two, so re-roll if the text garbles. Text accuracy is not part of the evaluation.

## How to evaluate each image

Score 1–5 on each criterion, keeping what scores at least 4 on criteria 1 and 3:
1. **DNA:** is it monochrome with at most one tiny orange, and does it feel measured?
2. **Originality:** is it unlike typical racing or car-ad imagery?
3. **Precision:** do lines and numbers read as meaningful, not decorative?
4. **Editorial composition:** negative space, hierarchy, a strong crop.
5. **Premium automotive:** material, light and form feel expensive.

Each prompt below also has its own specific checks.

---

## Level 1 · Foundational: the DNA, perfected

### F1 · Plan view

**Intention:** the baseline Telemetry image. The car seen as a specimen on a drawing sheet. Its job is to confirm the DNA renders cleanly before pushing further.
**Aspect:** 2:3

```
overhead plan view shot straight down of an unbadged silver sports coupe parked on wet black asphalt at night, fine rain beads on the paint, one soft light source from the upper left, crushed blacks, cool graphite monochrome grade, thin bone-white engineering dimension lines measuring wheelbase and track with tiny tick squares at the line ends, a single hatched protractor arc at the nose marked "34°", one tiny signal-orange square as the only colour, seventy percent empty black space, homologation drawing meets automotive editorial photography, razor sharp, medium format --ar 2:3 --v 9 --style raw --s 100 --no neon, logos, licence plate, HUD, text clutter, people, racing stripes
```

**Specific checks:** dimension lines align with the real wheels; the orange stays at 1% of the area or less; the rain texture is visible without noise.

### F2 · Raking key

**Intention:** light has an angle. A single 34° key light carves the car out of the void, with only the shoulder line glowing. This tests how much darkness the direction can hold.
**Aspect:** 16:9

```
a black unbadged grand touring car in a pitch black studio, lit by one long narrow strip light from camera left at a low raking 34 degree angle, only the shoulder line, wheel arch edge and one headlight contour catch light, everything else falls into deep shadow, faint graphite floor with a soft contact shadow, a single fine dashed construction line crossing the frame at the horizon, cinematic automotive photography, monochrome, high contrast, minimal, premium car launch still --ar 16:9 --v 9 --style raw --s 100 --no neon, logos, licence plate, smoke, lens flare, people, text
```

**Specific checks:** the car reads from at most three highlights; the blacks are rich, not muddy; the construction line feels intentional.

### F3 · Numerals as image

**Intention:** numbers are the hero. A typographic poster where an odometer-style value is the subject. This explores the numerical hierarchy without any car.
**Aspect:** 4:5

```
typographic poster, an enormous condensed extra bold italic numeral "64" in bone white on a near black field, the numerals directly above and below it rendered as thin hairline outlines cropped by the frame edge like a rolling odometer dial, a tiny signal-orange square beside the 64 as the only colour, a fine dashed grid with small solid tick squares at intersections, tiny uppercase monospace label in the corner, swiss engineering precision, extreme scale contrast, generous negative space, printed on matte black stock --ar 4:5 --v 9 --s 100 --no neon, gradients, glow, logos, racing flag, extra numbers, clutter
```

**Specific checks:** the condensed italic weight feels engineered, not sporty-cheap; the outline neighbours stay legible but quiet; no extra numbers appear.

### F4 · Homologation sheet

**Intention:** the engineering drawing as an editorial object. A side elevation drawing on carbon-black paper with one photographic fragment set into it, bridging drawing and photography.
**Aspect:** 3:2

```
a technical side elevation drawing of an unbadged modern sports sedan in fine bone-white lines on carbon black drafting paper, precise dimension lines and leader lines, a small title block in the lower right corner, a rectangular window cut into the drawing revealing a real photograph of the car's front wheel and fender in dramatic studio light, the drawing lines continue across the photo, hatched section areas at 45 degrees, one tiny orange datum square, archival engineering document meets luxury automotive print, matte paper texture, high precision --ar 3:2 --v 9 --style raw --s 100 --no blueprint blue, neon, logos, coffee stains, clutter, people
```

**Specific checks:** the line weight is consistent; the photo-to-drawing join is seamless; it doesn't turn into a cyan blueprint.

---

## Level 2 · Experimental: new territory, same DNA

### E1 · Wind tunnel

**Intention:** motorsport without the clichés. Aerodynamics made visible: smoke streams become measured data lines flowing over the bodywork.
**Aspect:** 21:9

```
a black unbadged low sports car in a dark wind tunnel, thin parallel streams of white smoke flowing over the bonnet, roof and rear wing like precise data lines, the streams bending exactly around the body contours, one cold overhead light, the tunnel walls dissolved into black, a faint measuring scale etched along the floor, a single tiny orange marker on one smoke stream at the point of separation, monochrome, scientific photography meets automotive editorial, long exposure, ultra clean --ar 21:9 --v 9 --style raw --s 250 --no neon, colourful smoke, logos, people, sponsor decals, HUD, text
```

**Specific checks:** the smoke lines are parallel and orderly, like data, not fog; the orange marker means something (the separation point); the car silhouette stays readable.

### E2 · Machined numerals

**Intention:** industrial materials as typography. Condensed italic numerals milled out of billet aluminium, so the type becomes an engineered part.
**Aspect:** 1:1

```
the condensed italic numeral "34" precision milled out of a solid block of bead-blasted aluminium, visible CNC tool paths and crisp chamfered edges, sitting on a black anodised plate engraved with a fine ruler scale and tick marks, a knurled steel dial edge entering the frame, one hard raking light from the upper left creating long shadows inside the milled grooves, a single tiny orange anodised set screw as the only colour, macro product photography, industrial design, monochrome metal, extreme detail --ar 1:1 --v 9 --style raw --s 250 --no neon, rust, logos, gears, steampunk, clutter, text other than 34
```

**Specific checks:** the metal reads as real (tool paths, chamfers); it isn't steampunk; the numeral stays condensed and italic.

### E3 · Light as an instrument

**Intention:** data visualization through photography. A long-exposure light trace measures the car's silhouette, so the light itself becomes the measuring line.
**Aspect:** 16:9

```
long exposure photograph in a pitch black hall, a thin precise white light line traced around the exact profile of a stationary unbadged sports car like a measurement contour, the car itself barely visible in shadow, a second dashed light line marking the ground plane, small regular light dots at fixed intervals along the contour like sample points, one single orange point at the highest point of the roof, monochrome, scientific, calm, editorial automotive art photography --ar 16:9 --v 9 --style raw --s 250 --no neon colours, rainbow, light painting swirls, people, logos, smoke
```

**Specific checks:** the line is one disciplined trace, not playful light-painting; the sample dots are evenly spaced; the car is "measured" rather than shown.

### E4 · Shadow as data

**Intention:** Car Studio's own subject, the contact shadow, made into the hero and measured like a test result.
**Aspect:** 4:5

```
low angle close view of the rear wheel and tyre of a black unbadged sports car on polished graphite concrete, hard single light from the left casting a long sharp shadow across the floor, steel gauge blocks and a precision vernier caliper laid on the floor measuring the length of the shadow, fine engraved scale lines on the floor, a dense dark contact line where the tyre meets the ground, one tiny orange gauge block among silver ones, monochrome, precise, editorial still life meets automotive photography --ar 4:5 --v 9 --style raw --s 250 --no neon, garage clutter, oil stains, logos, people, text
```

**Specific checks:** the shadow is the clear subject; the measuring tools are believable and few; the composition stays calm.

---

## Level 3 · Boundary-pushing: stretch the identity, keep the core

### B1 · Contact patch

**Intention:** abstraction from the tyre. The car reduced to where it touches the ground, a pressure imprint read like a data chart. It tests whether Telemetry survives without a recognisable car.
**Aspect:** 3:4

```
abstract macro photograph of a performance tyre's contact patch imprint pressed onto a sheet of matte black pressure-sensitive film, the tread pattern revealed as fine graded silver tones like a heat map in monochrome, a precise dashed measuring grid overlaid with small tick squares, one thin orange line marking the peak pressure zone, extreme detail, scientific specimen meets fine art print, lots of black negative space --ar 3:4 --v 9 --style raw --s 400 --chaos 15 --no rainbow heat map colours, neon, logos, brand names, text clutter
```

**Specific checks:** it reads as automotive within two seconds; it is strictly monochrome apart from one orange line; the result is beautiful as a print.

### B2 · Laser section

**Intention:** the car as topography. Horizontal planes of light slice the body into contour lines, like a 3D scanner or a model being sectioned.
**Aspect:** 21:9

```
a black unbadged coupe in a completely dark hall, sliced by dozens of thin perfectly horizontal planes of white laser light, each plane drawing a crisp contour line around the car's body like topographic map lines, the rest of the car invisible in black, a faint dashed ground grid in perspective, one contour line in signal orange at exactly the wheel-centre height, minimalist, precise, sculptural, cinematic automotive art --ar 21:9 --v 9 --style raw --s 400 --chaos 20 --no neon colours, cyberpunk, smoke, rain, sci-fi city, logos, people
```

**Specific checks:** the contours stay crisp and evenly spaced, not a Tron look; the form reads from the lines alone; it is not cyberpunk.

### B3 · The absent car

**Intention:** Telemetry by absence. No car, only the evidence of one: its shadow, reflection and measurements on a polished floor. This is the most restrained image of the set.
**Aspect:** 2:3

```
an empty polished graphite studio floor seen from above at a steep angle, the sharp shadow and faint mirror reflection of a sports car that is outside the frame, the car itself not visible, fine engraved ruler scales and dimension lines on the floor measuring the shadow's length and angle, a hatched protractor arc marked "34°", one tiny orange square at the shadow's tip, vast black negative space, conceptual minimalist automotive photography, quiet and precise --ar 2:3 --v 9 --style raw --s 400 --chaos 15 --no car visible, neon, logos, people, clutter
```

**Specific checks:** the car is clearly implied but not shown; the measurement reads as meaningful; it's a "stop and look" image.

### B4 · Instrument still life

**Intention:** Telemetry as an object culture. Precision tools and a 1:18 scale model arranged like a museum still life: the brand world beyond screens.
**Aspect:** 4:5

```
museum-grade still life on a black steel surface, a 1:18 scale model of an unbadged silver sports car beside precision instruments arranged in a strict grid: vernier calipers, steel gauge blocks, a machinist's square, a small protractor set to 34 degrees, a knurled aluminium dial, every object perfectly aligned with equal spacing, one single small orange enamel datum marker among them, a single soft overhead light with crisp shadows, monochrome metals, Dieter Rams precision, editorial product photography, large empty black margins --ar 4:5 --v 9 --style raw --s 400 --chaos 10 --no clutter, toys, packaging, logos, brand names, rust, workshop mess, neon
```

**Specific checks:** the grid is strict and the spacing equal; it reads as museum, not toy shop; the model car looks premium.

---

## After the run

- **Keep:** the two or three strongest images per level. Note which DNA traits each one stretches.
- **Re-run:** the variations of anything scoring at least 4 on originality and DNA.
- **Return to the concept:** what survives goes back into `02-concept-a-telemetry.md` as new moodboard material. Telemetry is the selected direction; Darkroom and Atelier stay on file.
