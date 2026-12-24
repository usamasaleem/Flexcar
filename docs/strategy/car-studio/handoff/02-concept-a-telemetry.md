# Direction A · Telemetry

**Tagline:** Editing is calibration.
**Board:** `../telemetry/board.png` · `../telemetry/index.html`

## Creative philosophy

A car photo is a specimen on a homologation drawing. Every edit is a measurement: light has an azimuth, a shadow has a fall-off and a backdrop has a colour temperature. Nothing is a "filter". Every control reads out a number you could hand to a photographer. The interface is the construction around the car, like a wind tunnel or a drawing board, and never sits on top of it.

**Principles**
- **P.01 · Measure, don't decorate.** Lines exist only where they carry a value.
- **P.02 · The car is the only object.** UI is construction around it.
- **P.03 · One signal.** Orange marks the value you are adjusting, and nothing else.
- **P.04 · Numbers are the hero.** Values are set huge and labels stay quiet.

## Visual moodboard (contents)

- A top-down plan view of a silver sports car on wet black asphalt in rain.
- A black performance car lit by a single raking key light at 34°.
- Ruled light: one thin horizontal line of light across a dark bodywork panel.
- The single warm hue: an orange light streak in a motion blur.
- A type crop: condensed italic 800 numerals bleeding off the frame.
- A dimensioned elevation drawing (wheelbase 3 040).
- Texture swatches: 45° hatch, a 12-unit datum grid, a knurled dial edge.
- Treatment for all images: grayscale, contrast +18, crushed blacks, overlays at 35% bone.

## Typography direction

| Role | Typeface | Usage |
|---|---|---|
| Values / numerals | Barlow Condensed 800 italic | Huge, for example 120–280 px. Ghost ±1 neighbours in 300 weight as outlines, like a rolling dial. |
| Words / titles | Barlow Condensed 700 upright | Tool names and headings. |
| Labels / data | Martian Mono, width 75–80, 400 weight, tracked +14% | Always uppercase, never larger than 11 px (minimum 10 px in the app). |
| Annotation | Instrument Serif italic | The engineer's hand: one per view at most, for example "approved". |

Scale is 1.333 on a 13 px mobile base. The rule: values are italic, words are upright.

## Colour palette

| Name | Hex | Share of area | Role |
|---|---|---|---|
| Void | `#050506` | 62% | Canvas, phone chrome |
| Carbon | `#0E0F11` | 18% | Panels, sheets |
| Graphite | `#2A2C30` | 9% | Hairlines, studio cyclorama |
| Alloy | `#8B8F96` | 6% | Labels, ghost values |
| Bone | `#E6E7E9` | 4.5% | Values, primary action |
| Datum orange | `#FF4F12` | 0.5% | Marks the active value only |

## Automotive imagery and lighting

The cutout is edge-aware and keeps the antennae, mirrors and tyre-sidewall texture. There is one raking key at 34° azimuth, 18.5° elevation and 5600 K, and highlights follow the shoulder line. The contact shadow is built in three passes (occlusion, core and soft fall-off), with fall-off 1.8 m and opacity 0.71. The floor reflection is 12%. The default backdrop is "Studio 04", a graphite cyclorama. Boards show cars in graphite proof mode (grayscale), while the app keeps true paint colour.

## Composition and layout principles

- **6-column datum grid.** The centre axis is sacred, and tick squares mark the intersections that hold content.
- **Ground at 62%.** The horizon sits on the golden line, with the wheelbase centred on the axis.
- **Annotate, don't box.** Values hang from leader lines. No cards, no pills, no containers.
- **70 / 30 silence.** At least 70% of any frame is empty.

## Interface (board mockups)

1. **Editor:** the background is removed and the car sits on Studio 04. A huge "64%" readout shows shadow softness, with Pass 02/03, fall-off 1.8 m and opacity 0.71. A ruler slider runs Hard 0 to Soft 100. The tool rail reads Light · Shadow · Floor · Env · Mask.
2. **Environment:** sets are specified rather than given mood names, for example "Graphite cyc · Studio 04 · 5600K · Gloss 0.10" and "Wet asphalt, night · Ext · 4300K · Refl 0.22". A batch action reads "Apply to 14 photos".
3. **Compare and export:** a split A/B view with a change log (34° key azimuth, +0.4 EV, 64 softness, 5600 K). Presets: Listing 2400×1600 JPG, Social 1080×1350, Print 6000×4000 TIFF.

## Distinctive visual characteristics

1. **Rolling readout:** the active value in italic 800, with its ±1 neighbours as outlined ghosts.
2. **Hatched protractor:** the light angle is set with an on-canvas hatched sector gizmo.
3. **Crop marks and coordinates:** every image is a plate with registration corners and pixel coordinates.
4. **Tolerance ruler:** sliders are engraved scales with a major tick every 5, fading at the ends.
5. **The datum:** a 6 px orange square marks what you are touching. It is the only colour.

## Known weaknesses

It stays closest to the reference, so it's the safest and least original direction. The ghost numerals can disappear at small sizes. The grayscale proof mode hides paint colour, a core selling point for car listings.
