# Direction B · Darkroom

**Tagline:** Develop, not edit.
**Board:** `../darkroom/board.png` · `../darkroom/index.html`

## Creative philosophy

Car Studio is a darkroom, not a dashboard. An ordinary photo arrives like a latent image: the car is there, but a car park, a bad sky or a phone flash hides it. The app brings the car up out of black the way a print appears in the developer tray. The interface borrows darkroom tools people can read at a glance:
- the **test strip**, for choosing a value;
- the **contact sheet**, for comparing frames;
- the **grease pencil**, for marking a decision.

**Principles**
- **I · Choose, don't slide.** Every control is a test strip. You see seven real results side by side and pick one. You never drag blind.
- **II · Black is the material.** The canvas is developer black, not a grey UI. Light is what the app adds.
- **III · The hand decides.** A selection is a grease-pencil mark, never a blue highlight.
- **IV · One safelight.** Red appears only while the app is working. If it's lit, don't touch.

**Process as five baths:**
1. **Expose:** Import.
2. **Develop:** Lift, which is background removal.
3. **Stop:** Place, which means choosing the environment.
4. **Tone:** Light and shadow.
5. **Fix:** Print, which is export from the contact sheet.

## Visual moodboard (contents)

- A light table with pinned prints and crops.
- A strip of 35 mm safety film with sprocket rows and edge codes ("CS 400 ▸ 16A").
- An 8×12 fibre print of a car lit from above, with the roof dodged.
- A safelight detail and an edge-light detail on the bodywork.
- Surface swatches: silver grain ISO 400, fibre base, warm tone, matt fibre paper.
- A 7-zone warm step wedge.
- A "latent image": the car barely visible in black before it is developed.

## Typography direction

| Role | Typeface | Usage |
|---|---|---|
| Value / numeral | Archivo 850 italic, width 62 | Huge, up to 280 px, for example "16s". |
| Display | Archivo 850 italic, width 62 | About 104 px. |
| Headline | Archivo 700, width 72 | 38 / 0.98. |
| Body / UI | Archivo 400 | 16 / 1.5. |
| Edge code | IBM Plex Mono 500 | 11 px, caps, +14% tracking, for example "CS 400 ▸ 16 16A F/8 · 1/125 FRAME 16/36". |
| Grease pencil | Caveat Brush | 26–64 px, rotated −2° to −5°. At most one per section; in the app, only "this one". |

The signature headline splits a word in tone: "DEV" dimmed and "ELOP" in fibre white, followed by the hand-written note "not edit."

## Colour palette

| Name | Hex | Share of area | Role |
|---|---|---|---|
| Developer black | `#0B0A09` | 52% | Canvas, the space around the car |
| Tray | `#161411` | (sub-surface) | Sheets |
| Selenium | `#2E2A25` | 16% | Rules, inactive steps |
| Fixer | `#8C857A` | 11% | Secondary text |
| Baryta | `#CFC8BA` | 8% | Body copy |
| Fibre | `#EEEAE1` | 11% | Type, marks, primary button |
| Safelight | `#D2301E` | 1% | Only while processing, or one full stop per screen |

Never pure white and never pure black: the paper always carries some warmth. Red is light, not paint.

## Automotive imagery and lighting

The car moves from "negative" (as shot on a phone, in colour, on a forecourt) to "print" (lifted, placed and toned). There is one key light, soft, at 30° above the car. The shadow starts with a dense contact line where tyre meets floor and fades softly over about 40% of the car's length, so cars never float. Tone is warm monochrome: grayscale plus 18% sepia and +8% contrast. Shadows hold at #0B0A09 or above, and tyres and glass keep their detail. Grain is 4% and is never put on the car body. Colour returns on export only if the user asks.

## Composition and layout principles

- **A light table, not a poster.** Layouts are off-centre, stepped and marked by hand.
- **Two-thirds print, one-third strip.** The image sits left on the thirds line, and supporting crops stack on the right.
- **Rails frame, steps decide.** Film-edge rails open and close groups. Any value that can be chosen is a row of hard-edged steps, with the chosen one circled.
- **Crop marks instead of containers.** Four L-shaped crop marks and an easel margin hold each image, with no cards and no rounded panels.

## Interface (board mockups)

1. **Develop / shadow strip:** "Frame 16A, Sweep Nº 4 · 4:5". Tabs read Lift · Place · Shadow · Light. The value "16s" is labelled "Shadow density · Soft, sits on the floor". A 7-step test strip (2 / 4 / 6 / 8 / 12 / 16 / 24) has 16 circled, with "this one ↗". Buttons: Compare and Fix shadow. Progress reads ✓ Lifted · ✓ Sweep Nº 4 · ● Shadow · ○ Light.
2. **Lift / background removal:** "Developing · Lifting the car · Out of the car park, onto black". A latent-to-developed wipe sits beside "64%". The note reads "Edges found around mirrors and wheels. Reflections in the paint are kept. About 8 seconds left." The safelight dot is on.
3. **Contact sheet / export:** Roll 14 shows 9 environments (Sweep, Wet, Cyc, Dusk, Beam, Hall, Mist, Concrete, Daylight), with 2 marked with grease pencil. Formats: 4:5, 1:1, 16:9, 9:16 and TIFF · 4K. Buttons: Compare 2 and Print 2 frames.

## Distinctive visual characteristics

1. **Test-strip stepper:** replaces sliders with seven hard-edged steps of the real image.
2. **Edge-code rails:** sprocket rows and frame numbers act as section headers, so every export keeps a frame ID.
3. **Grease-pencil states:** select, reject and approve are drawn marks.
4. **Safelight state:** red appears only while processing.
5. **Split-tone headline:** a dimmed setup word, then a bright payoff, then a hand-written note.

## Known weaknesses

The handwriting can tip into a craft or vintage feel. The warm sepia drifts from the reference's cool metal. A test strip needs seven real renders per control, which costs compute, which is a product risk to check, not a visual one. It has the strongest product idea of the three.
