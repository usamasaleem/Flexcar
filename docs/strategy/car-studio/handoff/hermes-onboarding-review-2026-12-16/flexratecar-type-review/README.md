# Flexratecar onboarding typography v2 — review only

This is a separately copied exploration of the D-final ten-screen sequence. The approved project files were not edited. Start with `sequence.html` or the accompanying PDF, which shows one complete rendered screen per phone-proportioned page. Open an individual `01-launch.html`–`10-returning.html` file to inspect its edited source. `screens/` contains the corresponding 2× PNG exports. The original image assets and the three existing type families are copied locally for offline use. These are static design states, not a working app or motion prototype.

## Type changes (CSS px at the original 390 × 844 frame)

| Element | D-final | Review |
|---|---:|---:|
| Launch / ident bottom mark label | 11 | 13 |
| Onboarding top label / Skip | 11 | 12 |
| Metadata rail (01–09) | 11 | 12 |
| Returning metadata rail (10) | 9 | 12 |
| Plate captions | 11 | 12 |
| Two-line onboarding headlines | 42 / 40 line-height | 46 / 42 line-height |
| Light-beat supporting headlines | 28 / 28 | 30 / 30 |
| Title-block data labels | 10 | 12 |
| Title-block actions | 22 | 24 |
| Studio masthead secondary count label | 12 | 13 |
| Studio helper line | 15 / 20 | 16 / 22 |
| Bottom navigation text labels | 12 | 13 |
| Settle / empty Studio first-entry label | 11 | 12 |
| Returning Studio in-progress status | 11 | 12 |
| Returning Studio entry subtitle / table header / list metadata | 9 | 11 |
| Returning Studio list dates | 12 | 13 |

Tracking on compact mono metadata was tightened to fit the established columns. The masthead and large AUTO, 18°, 34°, and ledger numerals retain their original sizes. Grid, imagery, colors, and state-specific content were retained. Overrides reside in each review HTML's `type-review-v2` style block; inline label adjustments are present in 01, 02, 08, and 09.

## Verification and limits

All ten HTML files were rendered in Chromium at 390 × 844 CSS pixels with 2× PNG output. Local fonts and all referenced images loaded. Browser checks found no horizontal overflow in the typography elements checked; all ten screenshots were visually inspected. The PDF was opened with PDFKit: 10 pages, one rendered screen per page, with pages 3, 8, and 10 additionally rasterized and visually checked.

The 08 settle frame deliberately shows its partially uncovered masthead: it is an intermediate animation state, not an accidental clipping fix. As in D-final, 02 is a faint transition frame; some very small ruler SVG labels and deliberately dim inactive labels remain unchanged. Contrast accessibility, real-device dynamic type, responsive resizing, gestures, and motion were not validated. The 390 × 844 compositions are fixed-size static designs; the PDF is raster-image based, so its text is not selectable. Revisions to 09 and 10 intentionally no longer match the approved Studio source pixel-for-pixel. D-final describes the car imagery and lighting treatment as temporary/faked; this review does not address those limitations.
