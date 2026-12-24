# Contact Strip (concept: strip)

## Rationale
A photographer judges a shoot on a contact strip: frames in a row, each numbered, one circled. Car Studio is the same job (pick the frame, set it, sign it off), so every screen is a horizontal strip and one control does everything: a horizontal tape ruler under a fixed bone index line. The car always sits *in a frame on the strip*, edged by a quiet sprocket row (graphite 4 px squares, not film-stock kitsch) and tick squares at the frame corners. It reads horizontal where the other concepts read vertical (ledger) or radial (dial).

## Interaction
- **Home:** the strip of projects (F01..F04) scrolls sideways with snap; the centre frame is the selected one (full opacity, corner ticks), neighbours at 45%. The tape below scrubs the same list at one major tick per project, which is faster with a thumb than flinging photos. Tap the centre frame to open. Title block: `NEXT FRAME 05 | NEW PHOTO +` (camera or library; background removed on import).
- **Editor:** the frame is fixed; SCENE / SHADOW / LIGHT / REFLECTION tabs pick which value the tape drives. Drag the tape under the index line (1 unit per minor tick, labels every 5, edges fade); haptic per tick. Hero value 64 with ±1 ghost readouts. `WAS 52 · Δ +12` and the in-frame spread dimension measure the real change. Swiping the strip sideways (07 → 07A) steps through passes/versions; Apply title block per D10–D12.
- **Library:** a long tape of scenes; the selected scene expands to near full width and neighbours collapse to slivers. A mini tape of all six reels below is the scrub target, index line marks the current one. Data row (light K, key angle, floor) is scene metadata. Title block: `CYC → MIST BAY | USE SCENE →`.
- States: no change → title block graphite with `NO CHANGE` (per D10); pending → orange datum; pressed → action cell inverts.

## DNA mapping
Palette only the six tokens; orange appears once per screen, as the pending datum in the title block (no orange on the ruler, per D11). Barlow Condensed 800 italic numerals, 700 upright words; Inter Tight 600 secondary text; Martian Mono for frame numbers and data; Instrument Serif italic once (library scene name). Square corners, dashed construction lines (ground line, spread dimension), tick squares on the selected frame, ~large empty margins.

## Known weaknesses
- No 34° hatched protractor drawn; "34°" appears only as data on the library. The editor lacks a light-angle construction.
- Sprocket rows + carbon strip band are the most decorative element; risk of reading as "film" theme if pushed further.
- Home headline "Four frames on the strip" is cute; a real count of projects would scale poorly (it should read the count).
- Editor tabs are an underline style rather than tape logic; Scene tab duplicates the library route.
- Scene metadata (5600 K, 34°, WET) are fixtures, not measured values.
- Empty bottom ~60 px on every screen; the safe-area use is uneven.

## Self-score (honest)
| Criterion | Score |
|---|---|
| Telemetry fidelity (25) | 19 |
| Typography & composition (20) | 15 |
| Originality (20) | 15 |
| Mobile usability (20) | 15 |
| Craft (15) | 10 |
| **Total** | **74 / 100** |

## v2 changes (after CRITIQUE.md, 70/100)
1. **Tape is accurate.** Value 0 is placed so 64 lands exactly under the index (x=195, 8 px per unit). The current value is printed above the index, labels within 12 px of it are hidden, and labels outside 30–360 px are dropped, so none are clipped.
2. **Decoration removed.** Sprocket rows and the Carbon band are gone. Frames are plain plates with tick squares. The home headline is the real count, `04 PROJECTS` (set from the list length), plus `LAST EDIT 2H AGO`.
3. **Gestures.**
   - Home now has one horizontal scrubber, the strip itself. The duplicate project tape is removed.
   - The editor frame is `FRAME LOCKED`, so only the tape drags sideways. Pass is shown as data, not a swipe.
   - Library mini-tape thumbs are 54×46 pt.
   - The footer hint rows are gone.
4. **Visible shadow.** The editor plate is Graphite with a layered shadow: a wide soft ellipse plus a dense contact core. The dimension spans the soft ellipse exactly and reads `SPREAD 322 PX · SOFTNESS 64`.
5. **Orange, angle, plate, space.**
   - Orange is removed from home and appears only on a pending change: the editor's Apply and the library's Use Scene.
   - The library has a 34° hatched protractor next to KEY ANGLE.
   - The home lead frame is greyed and darkened toward near-mono, and its neighbours are at 35% grey.
   - Title blocks sit at y=768, and the space below is cut to about 20 pt.
   - The library hero is now the user's car on a blurred, darkened scene (`PREVIEW · YOUR FRAME 07`), not a photo of another car.

Still weak after v2: the library car's contact shadow is barely visible, so the car floats a little. The scene thumbnails are still photos of other cars. The editor tabs still use an underline. Home has about 40 pt of gap above the strip. The scene data values are fixtures.

Revised self-score: Telemetry 20, Type & comp 16, Originality 14, Mobile 17, Craft 11 = **78/100**.

## v3 changes (after v2 re-score, 77)
v2 files are saved in `../_v2/strip/`.
1. **Home.**
   - The lead frame shows the user's cut-out car in its real red, on a Graphite plate with a Carbon floor band, a dashed `GROUND Y 0` line and a contact shadow. The other car in the hero photo no longer shows through.
   - The headline block is tighter (count only). The strip starts at y=176, so the empty band above it is gone.
   - Plate content and meta rows were shifted to close the gap above the title block.
2. **Library.**
   - The preview car sits on a floor band with a dashed ground line, a wide soft shadow and a dense contact core.
   - The 34° wedge now fits inside the KEY ANGLE cell.
   - The edge slivers are removed, and `◂ S02 · S04 ▸` labels replace them.
   - The mini-tape is left-aligned so all six thumbs fit, including S06; the index moves to the selected thumb.
   - Thumbs are zoomed crops of each plate's upper area, mostly backdrop, with a dashed horizon, so they read more as environments.
3. **Editor.**
   - The underline tabs are replaced by a tape selector: four segments on a tick rail with taller divider ticks.
   - The active segment is filled with dense bone ticks and indexed `02 · ACTIVE`.

Regressions rejected along the way:
- Grading the hero photo with the cut-out on top produced a double car.
- The first thumbnail crops (scale 2.6, blur) were unreadable.

Still weak:
- The library hero background is still a blurred photo of another car.
- Thumbs S04 and S05 are nearly black.
- The home plate's upper half is mostly empty.

Self-score: Telemetry 21, Type & comp 16, Originality 15, Mobile 17, Craft 12 = **81/100**.
