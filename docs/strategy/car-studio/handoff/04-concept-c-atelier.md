# Direction C · Atelier

**Tagline:** Every car photo deserves a cover.
**Board:** `../atelier/board.png` · `../atelier/index.html`

## Creative philosophy

Most car photos are taken on a driveway. Atelier treats Car Studio as a coachbuilder's fitting room crossed with the art desk of a motoring magazine. The silver-to-white studio screen from the reference becomes the whole world: a seamless bone cyclorama with ink-black type set like a cover. You bring an ordinary photo. The app lifts the car, sets it on a sweep, lays down a real contact shadow, places the light and hands back something that looks commissioned. Restraint is the luxury: one ink, one paper, one red thread.

**Three roles**
- I. The car is **the Model**: photographed, never decorated.
- II. The edit is **the Styling**: set, shadow, light, grade.
- III. The export is **the Cover**: signed and numbered.

## Visual moodboard (contents)

- A silver car on a grey sweep ("Plate 12").
- A white wall at noon, a study of hard light on form.
- The red thread: a single kept taillight in an otherwise silver image (1% of area).
- Detail crops: a wheel spoke, stitched cabin leather, a rear three-quarter pose ("Plate 03").
- Material swatches: alloy, stock paper, ink, sweep.
- Art director's note: "Red cars arrive red. We grade them to silver, so the only colour left is the one we keep: a taillight, a pin."

## Typography direction

| Role | Typeface | Usage |
|---|---|---|
| Display / numerals | Bodoni Moda, 400 roman and 900 italic, optical size 96 | Mastheads, titles and every big number. Roman for words, black italic for values. |
| Signature | Mrs Saint Delafield 400 | The model name, signed onto the image like a coachbuilder's plaque. One per view, never below 24 px, always beside a roman word. |
| Interface | Schibsted Grotesk 400 / 500 / 600, sentence case | Buttons, lists and instructions. Calm; it never competes with the serif. |
| Folio | IBM Plex Mono 400 / 500, tracked 160, uppercase | Folios, captions and photo metadata, for example "PLATE 07 · 2.39 : 1 · KEY 34° CL". |

Scale: folio numeral 200, masthead 88, signature 60, tool title 38, body 17, folio 10.5. The contrast of scale is 1 : 34. The rule: the biggest thing on a page is a number or the car, never a button.

## Colour palette

| Name | Hex | Share of area | Role |
|---|---|---|---|
| Cyclorama | `#F7F6F3` | 38% | App canvas and every studio set |
| Bone | `#ECE9E3` | 26% | Panels, sheets |
| Paper | `#D8D5CF` | 12% | Hairlines, tape bands, inactive |
| Silver | `#A8A49D` | 7% | Dimmed setup lines |
| Graphite | `#5B5955` | 5% | Captions, script |
| Ink | `#141413` | 11% | All type, one primary action, crop marks |
| Rouge | `#9A1F1A` | 1% | The tape pin, nothing else |

Light mode only, because the studio is always lit. Ink on cyclorama has a 17.9 : 1 contrast ratio.

## Automotive imagery and lighting

The flow from driveway to plate takes five steps:
1. **Lift:** remove the background down to the tyre tread, keeping the mirrors and glass. Smoke the glass so the old background can't show through.
2. **Set:** place the car on a seamless sweep with the horizon on the lower third, never as a visible line.
3. **Shadow:** a tight contact core at 85% under each tyre, plus a soft occlusion pool at 22%. Without the core, cars float.
4. **Light:** key at 34° camera left, a long top softbox that draws one clean highlight along the shoulder, and floor fill.
5. **Grade:** silver by default, with paint colour as a deliberate opt-in.

The floor reflects at 8% and fades within a hand's width.

## Composition and layout principles

- **A · The letterbox.** Heroes are cut to 2.39 : 1. The ground sits on the lower third, and the car spans 62% of the width, centred on its wheelbase.
- **B · The car breaks the masthead.** The type sits behind the car, which covers about the lower third of the word. The word stays legible.
- **C · Folio grid.** Captions hang from the image's bottom edge, and the folio number sits outside the frame.
- **D · Extreme scale.** One giant value next to one small mono caption, with nothing in between.
- **Never:**
  - a dark mode;
  - two scripts in view;
  - cards and pills;
  - a floating car.

## Interface (board mockups)

1. **Shadow:** the header reads "‹ Plates · Plate 07 · Cover" with the status "Lifted · 0.4 s · edges 98%". The canvas is 2.39 : 1 with the "Aurelia" signature and a Before / After toggle. Steps are numbered 01 Set · 02 Shadow · 03 Light · 04 Grade. The value "0.6" is labelled "Softness 60 / 100" and sits on a tape (0–100) with a rouge pin. A Length tape reads 1.4 m. Shadow types: Contact / Long / Softbox / None. The ink button reads "Apply to plate".
2. **Set and light:** "Choose a sweep." Four sets: Bone Cyclorama, Paper Sweep, Concrete Gallery and Graphite Hall. A key-light angle tape runs −90 to 90, set at 34°. Light types: Soft / Hard / Window / Golden hour / Overcast. The button reads "Set Plate 07 here".
3. **Cover export:** a magazine-cover preview reading "Nº 07 Car Studio, Cover, Aurelia". Four layout templates: Cover, Letterbox, Folio and Signature. Formats: 4:5 Feed, 9:16 Story, 2.39 Banner and Listing. The button reads "Export the cover · 4K PNG".

## Distinctive visual characteristics

1. **The car breaks the masthead:** every export can be a cover.
2. **Tailor's-tape sliders with a single rouge pin.**
3. **Plates, folios and script signatures:** a garage of edits reads like a bound edition.
4. **Sweeps, not filters:** each environment is a lit room, previewed with your own car already in it.

## Known weaknesses

It moves furthest from the reference by inverting the black canvas. The fashion-magazine approach is familiar. A light-only interface may struggle in dark car parks and at night shoots. It feels the most premium and is the most distinct of the three.
