# Car Studio · Motion study · internal only

Open ../motion.html in current Chrome. Photos are embedded. The typefaces load from Google Fonts. Choose Play sequence for a guided run or Try it yourself to advance manually. Hold the car after cutout for a comparison, drag the ruler or use arrow keys, and release within 3° of 34° to snap. The first-launch prototype ends at the empty Studio. Returning launch opens the populated Studio.

Run python3 motion/build.py from the first-impression directory to rebuild from D-final and motion sources. With Playwright and Chrome available, run node check.cjs and node verify.cjs from motion for touch and desktop checks.

TEMP · Internal only. Uses the same stand-ins as D-final. Canvas reflections follow hand-traced regions on this exact car. The highlights in the original daylight exposure remain. This is a motion study of one image and cannot relight arbitrary cars. No production image processing, haptics or system photo picker.

## Launch timing study · 2026-12-16 · awaiting creative approval

The mark appears while the first photograph decodes. Its corners open over 520 ms. At 320 ms the ground line is gone and the photo starts its 320 ms reveal. The 200 ms overlap keeps the ticks registered as the frame fills. Tap during launch to go straight to the photo. Reduced motion uses a stationary 160 ms dissolve. Returning launch keeps the sequential 90 ms fades through Void. Neither path has a timed hold.

A local Chrome replay measured 647 ms to the photo and 210 ms to the returning home, including frame scheduling. The reduced-motion replay reached the photo in 178 ms. These are observations from a warmed prototype, separate from app startup and asset loading. Physical-device frame pacing remains unverified.
