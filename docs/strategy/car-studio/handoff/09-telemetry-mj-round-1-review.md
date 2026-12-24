# 09 Telemetry: Midjourney round 1 review

These are the 12 images from the prompts in `08`, saved in `../midjourney/round-1/`. I matched each image to its prompt by what it shows, because the order received was F1–F4, E1, E4, E2, E3, B1–B4.

Each image is scored 1–5 on the rubric from `08`: DNA, Originality, Precision, Editorial composition and Premium. The maximum is 25.

| ID | Image | DNA | Orig. | Prec. | Edit. | Prem. | **Total** | Verdict |
|---|---|---|---|---|---|---|---|---|
| F1 | Plan view | 5 | 3 | 4 | 5 | 5 | **22** | Keep. The best image of the round. |
| F3 | "64." numerals | 5 | 4 | 3 | 5 | 4 | **21** | Keep. A new idea: the datum used as a full stop. |
| E2 | Machined "34" | 4 | 4 | 4 | 4 | 5 | **21** | Keep. |
| E3 | Light as instrument | 5 | 4 | 4 | 4 | 4 | **21** | Keep. |
| B4 | Instrument still life | 4 | 4 | 4 | 4 | 5 | **21** | Keep, but the brand crest has to go. |
| E4 | Shadow as data | 4 | 4 | 4 | 4 | 4 | **20** | Keep. |
| B1 | Contact patch | 3 | 5 | 4 | 4 | 3 | **19** | Re-roll with a cool grade. Most original image. |
| F2 | Raking key | 4 | 2 | 3 | 4 | 4 | **17** | Reference only, too generic. |
| B2 | Laser section | 3 | 3 | 3 | 4 | 4 | **17** | Re-roll. It drifts toward synthwave. |
| E1 | Wind tunnel | 4 | 1 | 2 | 4 | 4 | **15** | Re-roll. The smoke was ignored. |
| B3 | Absent car | 4 | 3 | 2 | 3 | 3 | **15** | Re-roll. The car isn't implied. |
| F4 | Homologation sheet | 2 | 3 | 1 | 2 | 3 | **11** | Re-roll. Cluttered and full of fake text. |

## What each image shows

- **F1 · Plan view (22).** Wet silver paint, a 34° hatched arc on the nose, dimension lines with tick squares, and the orange square dead centre on the roof. It is the purest Telemetry image so far.
  - *Issues:* the car is clearly a 911, with model script on the tail. The dimension lines run past the bodywork rather than meeting it.
- **F3 · "64." (21).** The orange square became the **full stop** of "64.", which is a better use of the datum than the brief asked for.
  - *Issues:* the ghost numerals repeat "64" instead of showing 63 and 65. The micro-labels are gibberish ("SWISS ENGINEERING").
- **E2 · Machined "34" (21).** Real tool paths, bead-blasted metal and a knurled dial.
  - *Issues:* the numeral is upright and wide, not condensed italic. The set screw came out copper rather than signal orange.
- **E3 · Light as instrument (21).** A single rim-light trace with evenly spaced sample points and one orange dot on the roof, which shows the car being measured rather than shown.
  - *Issues:* it sits close to F2 and E1, so three images in this set are near-identical silhouettes.
- **B4 · Still life (21).** A Dieter Rams-like grid of precision tools beside a model car, with one orange block.
  - *Issues:* a **visible manufacturer crest** on the bonnet means it can't be shown outside the team. The spacing in the grid isn't equal.
- **E4 · Shadow as data (20).** Gauge blocks with one orange block, a caliper and engraved floor scales. It's believable and calm.
  - *Issues:* the light band, not the car's shadow, is the subject. There's gibberish text on the sidewall.
- **B1 · Contact patch (19).** The most surprising image: a tyre imprint read like a specimen.
  - *Issues:* the grade went warm sepia, which belongs to Darkroom. It reads as a fossil or spine for a moment before it reads as a tyre.
- **F2 · Raking key (17).** Good blacks and highlights only on the shoulder and roof. It looks like a generic launch teaser, and the dashed line cuts through the body for no reason.
- **B2 · Laser section (17).** The orange line at wheel-centre height is strong.
  - *Issues:* the light lines sit behind the car rather than contouring it, and the perspective floor grid brings it close to the synthwave and cyberpunk look we wanted to avoid. It's also a recognisable 911.
- **E1 · Wind tunnel (15).** No smoke streams at all, only a silhouette. The prompt failed, so this can't be judged as wind tunnel.
- **B3 · Absent car (15).** The atmosphere, the ruler and the 34° arc work, but the shadows read as pillars, not a car, so the idea doesn't land.
- **F4 · Homologation (11).** Dozens of unreadable annotations and extra red lines break "measure, don't decorate" and the single-signal rule. The photo inset of the front wheel is the one idea worth keeping.

## What round 1 taught us

1. **The datum works best as an object or punctuation:** the full stop in F3, the gauge block in E4, the enamel block in B4 and the sample point in E3. A floating UI square is weaker. This is a candidate rule for the concept, not adopted yet.
2. **The material track is the freshest territory.** E2, E4 and B4 move Telemetry from screen graphics into physical instruments, which no car app owns.
3. **Silhouettes converge.** F2, E1 and E3 are the same dark side profile. Keep one (E3) and push the others away from the "teaser" look.
4. **Midjourney defaults to recognisable cars.** F1, B2 and B4 came out as 911s, with logos in F1 and B4. Fine for internal mood, but not for anything shared. Add brand negatives and describe a different body shape.
5. **Text is unreliable.** Fake annotations ruin F4 and add noise to F3 and E4. Generate without text and set type afterwards.
6. **Grade drift.** B1 went warm and sepia, which needs an explicit cool, neutral grade.

## Round 2 re-roll prompts

These carry the round 1 lessons: brand negatives, no free text, and the datum as an object.

### F4 · Homologation sheet (simplified)

```
a technical side elevation line drawing of an unbadged modern four-door sports sedan in fine bone-white hairlines on matte carbon-black paper, only four dimension lines with small solid square tick marks at their ends, no written annotations, a single rectangular window cut into the drawing revealing a real photograph of the front wheel and fender in dramatic studio light, the drawing lines continue precisely across the photo edge, one small signal-orange square placed on the wheel centre, vast empty black margins, archival engineering print, restrained --ar 3:2 --v 9 --style raw --s 100 --no text, letters, numbers, labels, annotations, red lines, blueprint blue, logos, emblem, crest, porsche, clutter
```

### E1 · Wind tunnel (smoke made explicit)

```
wind tunnel aerodynamic test photograph, twelve thin perfectly parallel white smoke streams flowing horizontally from left to right and bending smoothly over the bonnet, windscreen and roof of a black unbadged low sports car, the smoke streams are the main subject and clearly visible against a pitch black background, the car is a dark shape defined by the smoke, one stream separates from the rear edge of the roof where a single tiny orange marker sits, cold top light, scientific aerodynamics documentation, monochrome --ar 21:9 --v 9 --style raw --s 250 --no fog, haze, colourful smoke, neon, logos, emblem, people, text
```

### B1 · Contact patch (cool grade)

```
macro overhead photograph of a single performance tyre's contact patch imprint on matte black film, clearly the rectangular footprint of a car tyre with tread blocks and grooves, rendered in cool neutral silver and graphite tones like a pressure map in monochrome, a precise thin dashed measuring grid with small plus-shaped tick marks, one thin signal-orange line marking the zone of peak pressure, scientific specimen photograph, cool grade, clean, lots of black negative space --ar 3:4 --v 9 --style raw --s 400 --chaos 10 --no sepia, warm tones, brown, grunge, paper texture, rainbow heat map, logos, text
```

### B2 · Laser section (contours on the body)

```
a black unbadged mid-engine coupe in a completely dark space, scanned by thin horizontal laser lines that wrap around and follow the car's own body surface like topographic contour lines, the lines exist only on the bodywork and stop at its edges, nothing in the background, the car's form is read only through these evenly spaced contour lines, one contour line in signal orange at wheel-centre height, no floor grid, sculptural, minimal, precise --ar 21:9 --v 9 --style raw --s 400 --chaos 15 --no background lines, perspective grid, synthwave, cyberpunk, neon, glow, retro, porsche, 911, logos, emblem
```

### B3 · Absent car (shadow made explicit)

```
top-down view of an empty polished graphite studio floor, the long sharp shadow of a sports car with clearly recognisable car silhouette, roofline, wheels and mirrors cast across the floor by a single low light, the car itself is outside the frame and not visible, a faint mirror-like reflection of the car's underside edge at the frame border, fine engraved ruler lines on the floor measuring the shadow's length, a small hatched protractor arc at the shadow's nose, one tiny orange square at the shadow's tip, vast dark negative space, conceptual automotive photography --ar 2:3 --v 9 --style raw --s 400 --chaos 10 --no car visible, pillars, columns, windows, neon, logos, people, text
```

### Brand-safe variants of the keepers

Use these when an image needs to go beyond internal mood. Append the brand negatives below to F1 and B4, and replace "sports coupe" with this body description:

> an unbadged contemporary mid-engine coupe with a smooth canopy, short nose and wide rear haunches

```
--no porsche, 911, logos, emblem, crest, badge, model script, licence plate
```

### Datum-as-object exploration (new, from lesson 1)

```
minimal editorial still life on matte black anodised aluminium, a single precision-machined signal-orange steel cube sitting exactly on the intersection of two finely engraved hairlines, beside it the silver edge of a sports car wheel rim entering the frame from the right, one soft raking light from the upper left with long crisp shadows, vast empty black space, the orange cube is the only colour, industrial design photography --ar 4:5 --v 9 --style raw --s 250 --no text, logos, emblem, clutter, neon, people
```

## Candidate moodboard for Telemetry v2

- **Hero:** F1, after a brand-safe re-roll.
- **Type:** F3, the datum as full stop.
- **Material:** E2, E4 and B4, brand-safe.
- **Light:** E3.
- **Experiment:** B1, after a cool re-roll.

These are candidates only. Nothing in `02-concept-a-telemetry.md` changes until you approve the new rules, especially the datum-as-object rule.
