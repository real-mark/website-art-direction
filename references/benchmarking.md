# Benchmark a website

Use this procedure for a benchmark brief or a substantial design task. Start with the feature and visitor task. Choose references for their fit with that task. Include an original visual reference from another field if the design needs it.

1. **Find prior evidence.** Classify the main visitor journey with the [site type guide](site-types.md). Search the [library](../knowledge/README.md) by website category, task, chapter and device. Start with direct sources. Use transfer candidates when they address a gap. Use an applicable verified record if it answers the question. Reopen the source when behavior has changed, the viewport or condition differs, or the decision needs stronger evidence. Record why another capture is useful.
2. **Set comparable conditions.** Use a common entry point and task. Run mobile, Android phone, tablet and desktop profiles unless the brief limits scope. Record the date, browser, actual CSS viewport, input, profile and whether the device was emulated. Compare the profiles. Record why any profile was skipped.
3. **Observe and measure.** Use available Playwright or browser control. Inspect the rendered first screen. Use the accessible name or relevant DOM and computed styles for the selected control. Capture the first state and the meaningful changed states. For scroll effects, record the trigger or threshold, affected properties and end state. Compare reduced motion when it matters. Record keyboard, touch and failure behavior only when you test them. Stop before a real order, reservation, payment or submission of personal data. Respect access barriers.
4. **Compress the result.** Send one screen for context and crop the measured feature or changed state. Record selected measurements and behavior. Keep raw screenshots and traces outside the library. Avoid full markup, stylesheets, repeated screenshots and large logs in an agent handoff. Record the source and evidence limits. Keep measured facts, design inferences and unknowns distinct.
5. **Transfer and verify.** Express each useful finding as a design decision and a Given–When–Then test. Preserve the target site's original identity. Replay the task on the target, then add what worked, failed or had to change to the same library record. Keep different observations if their contexts explain a real difference.

## Capture by feature

- **Appearance.** Capture the opening frame and the selected component. Record the typography hierarchy, grid, gaps, spacing, color roles and crops that explain the composition. Record responsive differences. Measure only properties that inform a design decision.
- **Navigation.** Capture closed, open, pointer inside the panel, keyboard dismissal, and resulting focus where applicable. Compare the mobile and Android touch paths with tablet and desktop behavior. Record unsupported or unreachable states.
- **Motion.** Record the trigger, changed properties and end state. For hover, capture before, pointer inside, and pointer exit. Check keyboard and touch alternatives where applicable. For scroll effects, record actual scroll position and element geometry at the start, change and end. For timed motion, sample a few useful frames and record the timing and capture settings. Check reduced motion when the feature moves or animates.

For a same-tab tour with the user, use [Benchmarking Pro](benchmark-tour.md).

## Device profiles

Use [the profile definitions](../knowledge/profiles.json). Mobile is a representative touch viewport. Android uses a Playwright Pixel profile in Chromium. Tablet is a portrait touch viewport. Desktop uses pointer and keyboard. Record emulation separately from physical-device tests. A mobile width does not establish Safari support. Add landscape or another browser when the decision depends on it.


## Handoff

In the handoff, name the existing record IDs or the proposed new record. Put the target acceptance rule on one line in Given–When–Then form. State which evidence is missing and where to save new observations and future target replay results. For a plan-only brief, describe the expected entry and leave the actual result unverified.

## Playwright

Reuse a working installation first. Read website-art-direction-playwright.txt next to the local source pointer when present. Use the tooling folder it identifies if Node can load Playwright there. If none exists, install the published `playwright` package in an approved tooling folder outside the skill Git repository. Use a supported installed Chrome or Edge channel, or install the Playwright Chromium browser if necessary. Record the versions you used. See [Playwright installation](https://playwright.dev/docs/intro) and [browser channels](https://playwright.dev/docs/browsers).

The optional probe `scripts/benchmark-capture.mjs` runs a small JSON plan. Invoke it with `node scripts/benchmark-capture.mjs <tooling-folder> <plan.json> <evidence-folder>`. Set `url`, `profile`, and a list of named `steps`. Each step uses a unique CSS `target` and at most one `click`, `press`, `hover`, `pointer`, or `scrollY` action. Start with an observation. Use `viewportCapture` to retain the whole view. Use `motion` and `sampleAfterMs` for timed effects. Use `panelVisible` to verify a panel linked by a control. Use browser control if Playwright is unavailable. Mark text-only evidence and leave the interaction unverified.
