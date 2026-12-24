# Hi-fi UI critique: Ledger, Protractor, Strip

Independent critic. Inputs: BRIEF.md, DECISIONS.md D8–D12, each CONCEPT.md, and all nine PNGs (780×1688; coordinates below are PNG pixels, so divide by 2 for CSS points). The scores are strict and target 90. No winner is picked (O8 stays open).

## Scores

| Concept | Telemetry /25 | Type & comp /20 | Originality /20 | Mobile /20 | Craft /15 | **Total** | Self-score |
|---|---|---|---|---|---|---|---|
| Ledger | 19 | 16 | 13 | 17 | 10 | **75** | 77 |
| Protractor | 18 | 14 | 17 | 13 | 9 | **71** | 75 |
| Strip | 17 | 15 | 14 | 15 | 9 | **70** | 74 |

None is close to 90. Each self-score is 2–4 points high.

## Problems shared by all three
- **The home lead photo breaks the Void mood.** `hero-front34.png` (white wall, blue sky) is the largest and brightest area on every home screen. It is the opposite of the 70%-dark Telemetry plate.
- **No shadow, but a dimension measures one.** Protractor's editor says "SHADOW SPREAD 2.31 M" and Strip's says "SHADOW SPREAD 284 PX", but no shadow is visible under either car. Ledger shows only a faint ellipse. This is an annotation that measures nothing visible, which breaks the DNA rule.
- **The library never shows the user's car on the scene,** except in Ledger, which composites it badly. The scene thumbnails are photos of other cars (`future-tourer`, `taillight-in-mist`), so they read as a car gallery, not as environments.
- The bottom 60–160 px is dead on most screens.

---

## Ledger: 75/100

**Telemetry 19/25.** Positives: the editor plate has crop marks, a dashed centre axis, a dashed ground line at about y=585, and a 34° hatched wedge whose value matches the "03 Light 34°" row, so it measures something. The ±1 ghosts 63/65 sit around the 64% hero. The title block follows D12 exactly (mono "Δ SOFTNESS 52 → 64", white "APPLY →"). Deductions:
- On home, orange appears on "NO. 043 · FROM PHOTO" (x≈54, y≈1308) with no pending change. That weakens orange's meaning as the "pending" signal (D10/D11).
- The editor is dense (plate, four rows, ruler, sub-values, title block and nav), so the ~70% empty rule is not met.
- Library tick squares are replaced by corner brackets only.

**Type & composition 16/20.** "STUDIO / LEDGER" uses a bone/alloy two-tone masthead. The 64% hero is the strongest numeral of the three concepts. Deductions:
- The entry number is inconsistent: "No. 042" on home, "NO. 0042" in the editor and library.
- On home, the mono row "SEDAN · STUDIO 04 · SHADOW 64%" is cramped against the "No. 042" baseline.
- The library caption "SPECIMEN 01 ON NO. 0042 · PREVIEW" collides with the top-left corner bracket (y≈205).

**Originality 13/20.** A ruled spec sheet with an accordion is a sound idea but a familiar one (a settings list with a big value). The outlined numerals 02–06 in the library are the one new element.

**Mobile 17/20.** Ledger rows are about 56 pt tall, the bottom index strip has 3 × 130 pt targets, and the title block is 55 pt tall. Deductions:
- The back chevron "‹" in "‹ NO. 0042" is a roughly 10 pt glyph, and its hit area is unclear.
- "Hard ← → Soft" is too small to read as a control.
- Scrubbing works by dragging anywhere on the expanded row, but nothing on screen shows that.

**Craft 10/15.** Deductions:
- **Compositing error in the library:** a second black car (part of `offer-dusk.png`) shows behind the red car at the right edge (x≈700–780, y≈330–520).
- The top-left of the home lead plate's crop bracket is missing.
- There is about 120 px of dead space between the title block and the nav on home.

**DNA violations:** orange on home without a pending change; library double-car compositing; small back-chevron target; inconsistent No. 042/0042.

**Top 3 fixes**
1. Fix the library preview: use a clean scene plate (no baked-in car) behind the cutout, and replace the car-photo thumbnails with car-on-scene or empty-scene plates.
2. Darken or replace the home lead plate with a cutout on Carbon or the last applied scene, and use one entry-number format everywhere.
3. Give the editor room: collapse rows 01/03/04 to about 44 pt, drop "Length/Opacity" or move it into the change cell, and show a real contact shadow whose softness matches 64.

---

## Protractor: 71/100

**Telemetry 18/25.** Positives: the editor has the strongest construction language. A measured ground line with ticks (y≈732), a hatched 34° light wedge at the ground's end labelled "LIGHT 34°", a dashed spread dimension, a quarter-arc dial with 0/50/100, and a "63 · 64 · 65" ghost readout. Home has no orange, which is correct discipline. Deductions:
- The home 34° wedge (x≈30–100, y≈1250–1400) measures nothing on that screen. The concept itself calls it an orphan. This is a meaningless annotation.
- In the library, the hatched wedge under the centre thumb is drawn at about 30° but labelled 12°, so the drawing contradicts its data.
- The spread is measured with no visible shadow.

**Type & composition 14/20.** Deductions:
- About 200 px of empty space above the car in the editor (y≈250–460), while the controls are crammed below.
- The parameter values (64, 34°, 20) are tiny mono, about 10 pt, next to 36 pt Barlow labels. The hierarchy is inverted.
- The home index's stepped rake reads as misalignment, not as an angle. Names start at three different x positions (400/432/464).
- There is a dead band from y≈980 to 1070 in the library.

**Originality 17/20.** This is the most distinctive concept. Value-as-angle dial and a scene picker ordered by sun elevation make the protractor the control grammar, not decoration.

**Mobile 13/20.** Deductions:
- The arc thumb (about 50 pt rotated square) works for the right thumb only. It conflicts with left-handed use and with the system back-swipe on the right edge.
- The "100" label (x≈755) sits on the screen edge.
- The edge-peek scene thumbs at y≈1400–1515 touch the title block, a high risk of mis-taps.
- The export "↥" glyph is about 6 pt inside a 44 pt box, so it is unreadable as an icon.
- There is no global navigation to move between Home, Editor and Library.

**Craft 9/15.** Deductions:
- No shadow is rendered under the car.
- The library hero shows a different car (rear of a black sedan), not the user's car on the scene.
- The peeking thumbs are cropped against both edges and the title block, so they look like clipping, not a carousel.
- The home tick squares are invisible on the white photo (top-left of the plate).

**DNA violations:** meaningless 34° wedge on home; wrong 12°/30° wedge in the library; clipped "100"; thumbs colliding with the title block; tiny export glyph; the dial's right-edge position conflicts with the back gesture.

**Top 3 fixes**
1. Make every angle true. Draw the library wedge at the scene's real elevation, remove the home wedge or tie it to the lead project's light angle, and render the real shadow that the spread measures.
2. Rebalance the editor. Move the car up into the dead band, make parameter values Barlow 800 italic at about 20 pt, and let the dial span the full width (a semicircle) so it can be used with either hand and clears the edge gesture.
3. Library: preview the user's cutout on the selected scene, lift the rotary above the title block with a 16 pt gap, and drop the clipped edge thumbs.

---

## Strip: 70/100

**Telemetry 17/25.** Positives: the horizontal tape ruler with a fixed index line is a clean, honest instrument. "WAS 52 · Δ +12" measures the real change. The title block follows D12, with tick squares on the selected frame. Deductions:
- **The tape contradicts the value.** The index line sits at x≈390, between 60 (x≈325) and 65 (x≈429), which is about 62, while the hero reads 64.
- No 34° protractor appears anywhere (the concept admits this).
- The sprocket rows and Carbon film band are decorative theme, not measurement.
- Home orange on "NEXT FRAME 05" has no pending change.
- The library's 5600 K / 34° / WET values are fixtures.

**Type & composition 15/20.** Positives: the editor hero 64 with ghosts is well scaled, and the library "SCENE 03 / Mist bay" makes good single use of Instrument Serif. Deductions:
- "FOUR FRAMES ON THE STRIP" is copy-as-decoration and takes about 20% of the home screen.
- The editor tabs are a web-style underline.
- There are two rows of tiny mono footers ("CAMERA OR LIBRARY…", "PASS 02 / 03 … UNDO ◂ SWIPE TAPE") below the primary action.

**Originality 14/20.** One tape control on every screen is coherent. But a contact-strip carousel with a ruler scrubber is a common photo-app pattern, and the sprockets push it toward a film theme.

**Mobile 15/20.** Positives: a single horizontal scrub is easy to use with a thumb, and the tabs are about 44 pt. Deductions:
- The library mini-tape thumbs are about 54 × 34 pt, below 44 pt in height.
- On home, the tape and the frame carousel are two horizontal scrubbers for the same list, and they invite gesture conflict.
- The editor's sideways strip swipe (07 → 07A) conflicts with the tape drag directly below it.
- "UNDO ◂ SWIPE TAPE" is not a real target.

**Craft 9/15.** Deductions:
- Clipped tape labels: a lone "3" at the left edge (x≈10, y≈1217) is a cut "40", and "85" fades into the edge.
- The neighbour frames on home are not at the 45% opacity the concept specifies; they look full opacity.
- The library hero is a tail-light close-up of another car, not a scene.
- The left sliver frame in the library is unreadable noise.
- The bottom ~100 px is empty on every screen.

**DNA violations:** tape and value mismatch (the index is not at 64); clipped "3"/"85" labels; home orange without a pending change; sprocket decoration; mini thumbs under 44 pt; no protractor.

**Top 3 fixes**
1. Make the tape true. Centre the index exactly on the current value and render the tape from the value, so labels never clip mid-glyph.
2. Remove the sprockets and Carbon band, and make the frame the plate (Void + tick squares). Replace the home headline with the real count, for example "04 projects".
3. Resolve the gesture conflicts. One horizontal scrubber per screen, mini-tape thumbs at least 44 pt tall, and the footer mono hints moved into the title block's change cell or removed.

---

## How distinct are the three?

- **Genuinely distinct in control grammar:** Ledger is vertical and row-based, Protractor is radial and angle-based, and Strip is horizontal and tape-based. That difference is real, and each grammar carries through all three screens.
- **Not distinct in surface:** all three share the same title block, the same home lead photo, the same Barlow masthead treatment, the same plate-with-ticks framing and the same missing shadow. Shown as thumbnails, home screens would be hard to tell apart except for Strip's sprockets.
- **Overall:** Protractor is the furthest from the others and from generic mobile patterns. Ledger and Strip are closer to known list and carousel patterns, with Telemetry styling on top.

## v2 re-score

I re-inspected all nine current PNGs and read the "v2 changes" section of each CONCEPT.md. The rubric and strictness are the same as v1. Coordinates are PNG pixels. No winner is picked.

| Concept | Telemetry /25 | Type & comp /20 | Originality /20 | Mobile /20 | Craft /15 | **v2** | v1 | Self v2 |
|---|---|---|---|---|---|---|---|---|
| Ledger | 21 | 16 | 13 | 17 | 11 | **78** | 75 | n/a |
| Protractor | 21 | 15 | 16 | 14 | 11 | **77** | 71 | 79 |
| Strip | 20 | 15 | 14 | 17 | 11 | **77** | 70 | 78 |

All three now sit in a 77–78 band, still about 12 points short of 90. The biggest gains were in truthfulness: angles, tape position, a visible shadow plane, and orange used only for a pending change.

### Shared v2 problem
- **The near-mono grade turns the red car into a muddy maroon-black on every home screen.** This affects the Ledger lead plate at y≈330–830, the Protractor lead plate at y≈300–760, the Strip F02 frame and all list thumbnails. It fixed the bright white wall, but in a product for selling cars the listing photo no longer shows the car's real colour. The better fix is to grade the background only, or to use the cutout on Carbon.

### Ledger: 78 (+3)
- **Telemetry 21.** Home no longer uses orange; "NEXT · 0043" is in Alloy. Entry numbers use one format, 0042, everywhere. The library preview is a built cyc with a dashed ground line, a Graphite floor and no stray car, so the v1 compositing error is fixed. The editor floor band gives the shadow a plane. Still dense: the editor has no ~70% empty space.
- **Type & comp 16.** The masthead and the 64% hero are unchanged and still strong. The home "42 entries" and the "0042" hero now agree.
- **Originality 13.** No change.
- **Mobile 17.** Header controls are 44 pt. "⇠ drag ⇢" makes the scrub discoverable. Row 06 of the library is now cut by the nav (see regressions).
- **Craft 11.** The library rework is clean. The new environment thumbs, however, are almost black: 04 Graphite cyc and 05 Concrete bay at y≈1145–1380 are indistinguishable.
- **Remaining DNA violations:** row 06 clipped by the nav; illegible dark thumbs; editor density.

### Protractor: 77 (+6)
- **Telemetry 21.** The library has a 12° hatched wedge on a real horizon line, labelled "HORIZON · SUN 12°", and the drawing now matches the data. The orphan home wedge is gone. The editor's spread dimension spans a visible floor-band shadow. The scene plates "CYC" and "MIST" are honest environment plates, but every plate has the same horizon, so the plates are not angle-true per scene.
- **Type & comp 15.** In the editor, the values (CYC, 64, 34°, 20) are now Barlow italic, which fixes the hierarchy. The right half between y≈700 and 1000 is still empty beside the rows. The dead bands remain: home y≈1340–1520 and library y≈1450–1520.
- **Originality 16 (−1).** Home is now a plain list with no protractor idea left, so the concept's signature lives on two screens, not three.
- **Mobile 14.** "100" is no longer clipped, and the export arrow is now readable. The dial is still right-thumb only.
- **Craft 11.** The library cutout floats on the dusk road with no contact shadow, and its studio lighting does not match the dusk light (y≈460–680). The "SALT" edge plate at x≈720–780 and the left edge plate are clipped by the screen.
- **Remaining DNA violations:** clipped edge plates; car floating with no contact shadow in the library; identical plate horizons; right-hand-only dial.

### Strip: 77 (+7)
- **Telemetry 20.** The tape is now true: the index line sits on "64" at x≈390, and no labels are cut. The sprockets and the film band are gone. The editor plate shows a visible layered shadow, and "SPREAD 322 PX · SOFTNESS 64" measures it. Home has no orange. The new 34° wedge in the library sits under the FLOOR/WET column at x≈410–505, not under KEY ANGLE, so it is misplaced. The scene data are still fixtures.
- **Type & comp 15.** The "04 PROJECTS" two-tone headline is good. Home has a new dead band at y≈300–450, and the editor has one between the hero and the tape at y≈1170–1320. The editor tabs still use an underline.
- **Originality 14.** No change.
- **Mobile 17.** There is now one scrubber per screen, "FRAME LOCKED" removes the gesture conflict, and the mini-tape thumbs are about 46 pt tall. "F01 F02 F03 F04" at y≈1435 looks tappable but is only about 9 pt type.
- **Craft 11.** The library preview has no ground and no shadow, so the car floats on a blur. The thumbs S01–S06 are still photos of other cars. S06 is clipped at the right edge, and the left sliver frame is still noise.
- **Remaining DNA violations:** misplaced 34° wedge; floating library car; car-photo scene thumbs; S06 and the slivers clipped; underline tabs.

### Regressions vs v1
1. **All three · home:** the grade turns the red car muddy maroon-black, so the listing photo misrepresents the car's colour.
2. **Ledger · library:** row 06 (Salt flat) and its thumbnail are cut by the bottom nav at y≈1515.
3. **Ledger · library:** thumbs 04 and 05 are near-black and illegible. In v1 they were legible, though they showed the wrong subject.
4. **Protractor · home:** the protractor idea is removed entirely, and the dead band between the index and the title block grows to y≈1340–1520.
5. **Strip · home:** a new empty band of about 75 pt sits above the strip (y≈300–450).
6. **Strip · library:** the hero preview lost its ground plane, so the car floats on a blurred backdrop. v1's photo was the wrong subject but was grounded.

### One-line verdicts
- **Ledger, 78:** the most complete and usable. It has shed its errors but is still the least original, and its library thumbs and row 06 need repair.
- **Protractor, 77:** the editor and library angles are now honest and distinctive. Home has lost the concept, and the composited library car floats.
- **Strip, 77:** the largest gain, with an accurate tape and no film kitsch. The library preview and scene thumbnails remain its weak point.

### Distinctness after v2
The difference in control grammar is intact. The surfaces have converged further: every home is now a desaturated lead plate, a list or strip, and the same title block. Protractor's home is now nearly interchangeable with Ledger's.

## v3 final score

I inspected all nine current PNGs with the same rubric and strictness, and compared them against `_v2/`. Coordinates are PNG pixels. No winner is picked.

| Concept | Telemetry /25 | Type & comp /20 | Originality /20 | Mobile /20 | Craft /15 | **v3** | v2 | v1 |
|---|---|---|---|---|---|---|---|---|
| Ledger | 22 | 17 | 14 | 17 | 12 | **82** | 78 | 75 |
| Protractor | 22 | 15 | 17 | 15 | 11 | **80** | 77 | 71 |
| Strip | 21 | 16 | 15 | 17 | 12 | **81** | 77 | 70 |

None reaches 90. All three fixed the colour problem from v2: the home lead plate is now the red cutout on Carbon with a ground line, which restores the true car colour.

### Ledger: 82 (+4)
- **Telemetry 22.** There is a new mono telemetry rail on every screen: "0042 · SC 5600K · SH 64 · LT 34° · RF 12" (home y≈350, editor y≈200). On the library it becomes "SC 5600→3200K · RF 12→18 · PENDING", which measures the real pending change. This is the strongest new element in round 3.
- **Type & comp 17.** The rail gives each screen a datum. The editor is still dense: about 30% of the screen is empty, not 70%.
- **Originality 14.** The rail adds an identity; the rest is still a spec list.
- **Mobile 17.** Unchanged and solid. Row 06 now fits above the nav.
- **Craft 12.** The library swatches are legible flat environment plates. But the 06 Salt flat swatch is a bright white block (y≈1390–1435), the brightest thing on the screen. The home list thumbs are back to colour white-wall photos (y≈1010–1330), which clashes with the dark lead plate.
- **Remaining violations:** bright Salt flat swatch; mixed thumbnail treatment; editor density.
- **Strengths:** the most complete and usable flow, and the telemetry rail turns every value into a measured readout.
- **Weaknesses:** the least original, close to a settings list. The editor is dense, and the thumbnails are inconsistent.

### Protractor: 80 (+3)
- **Telemetry 22.** The protractor is back on home and now honest: each project row carries a wedge for its own light angle (22°, 48°, 8°), and the lead plate has a hatched wedge on its ground line. The library edge plates now show their own angle wedges. The car on the dusk scene still has studio lighting and only a faint ground.
- **Type & comp 15.** There is still dead space on home (y≈1430–1520) and in the library (y≈1340–1520). The empty band right of the editor rows (y≈700–1000) remains.
- **Originality 17.** The strongest signature: angle as data and as control on all three screens.
- **Mobile 15.** A new "DIAL HAND LEFT / RIGHT" toggle (y≈1335–1420) addresses handedness. But it sits against the dial arc at x≈270, so the two targets nearly touch.
- **Craft 11.** The library's WET and SALT plates are now detached at the top corners (y≈940–1035). They sit outside the arc and clip at the screen edges.
- **Remaining violations:** displaced and clipped edge plates; the toggle crowding the dial; colour photo thumbs on home; the composited car's lighting.
- **Strengths:** the most original concept. Angles are both the data and the control, and every wedge now matches its number.
- **Weaknesses:** the weakest layout, with dead bands and stray carousel plates. The dial is crowded, and the library composite is not convincing.

### Strip: 81 (+4)
- **Telemetry 21.** The editor tabs are now a tape ruler with "02 · ACTIVE" (y≈925–970), so one control grammar runs through the screen. The library's 34° wedge now sits under KEY ANGLE, and the preview has a dashed ground line. The scene values are still fixtures.
- **Type & comp 16.** "04 PROJECTS" and the editor hierarchy are strong. On home, the car is small inside a tall frame with an empty floor (y≈990–1190). The editor's dead band between the hero and the tape remains (y≈1170–1320).
- **Originality 15.** The tape-as-tabs idea lifts it, and it reads as its own system now.
- **Mobile 17.** One scrubber per screen, no gesture conflict, thumbs about 46 pt. "F01–F04" still looks tappable at about 9 pt.
- **Craft 12.** The library thumbs are now abstracted scene plates and S06 fits. The library car's shadow is faint, so it still floats slightly. Home neighbour frames are still greyscale photos.
- **Remaining violations:** faint library shadow; fixture data; empty floor on home; small "F01–F04" index.
- **Strengths:** the most consistent single control grammar (the tape), accurate readouts, and clean gestures.
- **Weaknesses:** vertical rhythm with dead bands, a small car on home, and a library preview that still looks pasted on.

### Regressions vs v2
1. **Protractor · library:** the WET and SALT edge plates moved off the arc into the top corners (y≈940–1035). They are clipped and read as stray elements.
2. **Protractor · editor:** the new LEFT/RIGHT toggle crowds the dial arc at x≈270.
3. **Ledger and Protractor · home:** the list thumbnails are back to bright colour white-wall photos. They clash with the new dark cutout lead plate.
4. **Ledger · library:** the Salt flat swatch is a pure-bright block and pulls the eye away from the selected row.
5. **Strip · home:** the cutout is small in a tall frame, leaving about 100 pt of empty floor.

### Distinctness (final)
The control grammars are clearly distinct and now carried through every screen: Ledger is a rail plus rows, Protractor is angles, and Strip is the tape. Their surfaces are still close (the same title block, cutout-on-Carbon plates and mastheads). The differences show in the controls, not the look.
