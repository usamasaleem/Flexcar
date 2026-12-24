# Flexratecar onboarding — spacing review, review only

Ten static screen states are retained in their original sequence. Open `sequence.html` for the rendered sequence, or an individual numbered HTML file for editable source. The companion PDF is `/Users/mac/.hermes/cache/scratch/flexratecar-spacing-review.pdf`. `screens/` contains 2× PNG exports and `contact-sheet.png` provides an overview. Assets and fonts are local copies. No production or project files were changed.

## Spacing adjustments

The preceding typography-review sizes and content are retained. Two-line onboarding headlines use a 48px line-height instead of 42px. Light-beat support lines use a 36px line-height and move up 2px. Metadata rail gaps, top-label tracking, action icon gaps and bottom-navigation label gaps are adjusted. The returning ledger gives row numbers and titles more separation, rebalances row columns and increases the title/subtitle gap. All changes are isolated in `spacing-review-v1` style blocks.

## Verification and limitations

All 10 states were rendered in Chromium at a 390 × 844 CSS pixel viewport with 2× screenshots. Font loading and image completion were checked for each state. The 10-screen contact sheet and individual denser screens (03–06, 08–10) were visually inspected for spacing/collisions; no unintended clipping was observed. The PDF was reopened with PDFKit and contains 10 pages, one rendered image per page. It is image based and text is not selectable.

Screen 08 intentionally retains the partially revealed masthead of the previous intermediate animation state; screen 02 is intentionally faint. This is a static review, not an implementation, motion prototype, responsive or accessibility validation. Approval is pending; nothing has been published.
