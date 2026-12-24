# LEDGER — the app as a precision measurement log

## Rationale
Every car photo is an entry in a numbered log (No. 0042). The car plate bleeds full width at large scale. Everything else is a ruled ledger: numbered rows, a quiet label on the left, a big Barlow 800 italic value on the right. It reads top to bottom like an editorial spec sheet. It has no dial and no horizontal filmstrip. Navigation is a bottom index strip of numbered sections: 01 Studio / 02 Edit / 03 Scenes.

## Interaction philosophy
- **Home (01 Studio):** the masthead shows the entry count. The newest entry is a full-bleed lead plate with its No. and a one-line spec. Below it, recents are ledger rows: number, thumbnail plate, entry, date. Tap a row to open it in Edit; swipe left on a row to archive it. The title block "NEW ENTRY +" opens the photo picker. Its mono cell previews the next number.
- **Editor (02 Edit):** the plate sits on top with crop marks, a 62% ground line, the centre axis and a 34° protractor. Below it are ledger rows 01 Scene / 02 Shadow / 03 Light / 04 Reflection. Only one row is expanded at a time, like an accordion. The open row shows the rolling readout (±1 ghosts) and a tolerance ruler. Drag horizontally anywhere on the expanded row to scrub; tap the ghosts to step ±1. Tap another row to collapse this one and open that one. The full-width title block (D10–D12) commits the change. Its orange datum shows while a change is pending. Long-press the plate to see the before image.
- **Scenes (03 Scenes):** a numbered specimen list. Each row has an outlined numeral, a name, measured Kelvin and floor reflection, and a swatch plate. Tapping a row previews that scene behind the car in the top plate. It does not commit it. The row's number fills in bone, it gets a left bar, and the orange datum marks it. Sort is by measured value (Kelvin).

## DNA mapping
Palette is limited to Void, Carbon, Graphite, Alloy and Bone. Orange appears only for pending or active state: the pending datum on Apply and the selected specimen. In v2, nothing on home is orange. Values are Barlow 800 italic and words are Barlow 700 upright. Secondary text is Inter Tight 600. Martian Mono is used only for plate captions, the column header and title-block cells. Instrument Serif appears once ("in progress", on home). Dashed construction lines, crop marks and corner tick squares are used. Corners are square, with no cards, pills or gradients. Every row value measures something.

## Known weaknesses
- The scene plates are still borrowed car photos cropped to their environments. Mist hall still shows a taillight streak, and salt flat still shows a car edge.
- With only one row expanded, there is no side-by-side comparison of values.
- The home lead plate still crops the car tightly.
- The contact shadow is two CSS layers, not a rendered three-pass shadow.
- The library has no plate thumbnail with the car on it per row, so the scene is judged without the subject.

## Self-score (out of 100): v1 77 (critic 75) → v2 81
Telemetry fidelity 21/25 · Typography & composition 17/20 · Originality 14/20 · Mobile usability 18/20 · Craft 11/15

Source: build.py generates the three HTML files. render.sh renders the PNGs.

## v2 changes
1. **Library preview.** The dusk photo with a second car behind is replaced by a built cyc: a blurred, darkened crop of only the dusk sky, a Graphite floor band below a dashed ground line, and a layered contact shadow. Thumbnails are cropped to the environment area (sky, asphalt, cyc, concrete), not to the cars. The caption no longer collides with the crop mark.
2. **Home lead plate.** It is graded close to monochrome (grayscale 0.9, brightness 0.5, contrast 1.25), and the thumbnails are muted to match. Entry numbers now use a single 4-digit format everywhere (0042, 0041, 0040, 0039, next 0043), and the "No." prefix is dropped.
3. **Editor.** Collapsed rows are shorter: 44 px instead of 50 px, with values at 26 px. A Graphite floor band sits under the car. The contact shadow is two layers: a tight occlusion line plus a soft spread. "Hard ← → Soft" is replaced by an explicit "⇠ drag ⇢" cue.
4. **Orange.** It is removed from home's New entry block, which now reads "Next · 0043" in Alloy. Orange appears only for pending or active state (Apply pending, selected specimen).
5. **Touch targets.** The header back and action controls have a 44 px minimum height. The dead space at the bottom is filled: the lead plate is taller on home, and the preview and rows are taller in the library.

The v1 PNGs are in ../_v1/ledger/ for comparison. I compared each screen against v1 and found no regressions.
