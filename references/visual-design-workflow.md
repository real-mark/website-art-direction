# Visual design workflow

Use this procedure for new sites and redesigns that change the opening or the visual system. For a small change, use the steps that apply to the affected view. Use the project brief and asset record. Record each decision once.

## Plan the opening

1. Write one sentence that names the visitor, the intended feeling, and the primary action.
2. Compare relevant visual references. For a substantial design, compare two different concepts before selecting one.
3. Select one primary composition reference. Record its source and the principle to use. Design the final layout, copy, and imagery for the project.
4. Choose the main visual before fixing the layout. Prefer approved project media. Use rights-cleared original or generated media where appropriate. If suitable media is unavailable, design an opening led by typography.
5. Mark the subject, copy area, and crop on phone and desktop. For an image-led opening, record the light and dark treatment and keep the subject clear of the header and copy.
6. Record the headline and body sizes, spacing, color roles, and control shapes. Start with a small set of values. Change them when content, contrast, or touch targets require it.
7. Choose one detail that makes the opening distinctive. Use the image, typography, layout, or a relevant interaction. Record its purpose and fallback. If it is interactive, record how to use it by touch, pointer, and keyboard.
8. Show the first screen at phone and desktop widths. Keep the headline and main action clear. Move secondary information below the opening when it competes for space. Keep the applicable Reference behaviors.

## Build the fallback

1. Set the initial page background to match the approved opening. Check for a flash at first paint.
2. Make the headline and main action visible before animation starts. Preserve the main journey when script, fonts, or media fail.
3. If decorative video is used, provide a still or poster. Use it when the video fails or when reduced motion is active. Stop decorative playback when reduced motion becomes active. For long autoplay alongside content, give the visitor a pause, stop, or hide control.
4. If motion is needed, use it to clarify sequence or state. Keep it interruptible. Use the least costly effect that serves the purpose. Check real content and both themes where applicable.

## Inspect, correct, and repeat

1. Capture early and settled phone and desktop views. For an existing design, capture the same views before changing it.
2. Open the screenshots. Check the focal point, clarity of the primary action, typography, spacing, and media placement. Check clipping, overflow, missing media, missing fonts, and browser errors.
3. Compare normal and reduced motion. Block the opening media and verify the fallback and primary action. Include the smallest supported viewport.
4. Record which visual criteria need work. Correct every blocker. Correct the two weakest visual areas that need an improvement within scope. Record the exact change.
5. Capture the same views again. Compare the results. Run the affected browser and handoff checks. Require full marks for all applicable checks.

Use [browser critique and launch gates](browser-and-launch.md) for the full review. To capture an early viewport frame and diagnostics with [benchmark-capture.mjs](../scripts/benchmark-capture.mjs), serve the preview over HTTP and set `earlyCapture` to `true` in the capture plan. Run a phone plan and a desktop plan. Open `early.png`, the settled screenshots, and `evidence.json`. An early screenshot samples the page after the document has loaded. Use a browser recording when exact first-paint timing matters.
