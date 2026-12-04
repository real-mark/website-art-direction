# Browser critique and launch gates

## Inspect and repeat

Run the project through its preview or dev server. Use the available browser or browser automation to open the rendered route. Capture a first fold and a full page or relevant scroll positions at a representative phone width such as 390 CSS pixels and a desktop width such as 1440. Check narrow reflow around 320 CSS pixels and breakpoint boundaries. Set the viewport through the browser runner or device emulation and record the reported CSS viewport dimensions with each capture. Check the page DOM or browser metrics as well as the PNG size. A command-line window size can produce a narrow, cropped image of a wider layout. If the dimensions disagree, recapture after explicitly setting the viewport. Emulation is evidence for that browser and configuration. Add real devices when available, especially for touch, mobile browser chrome and input behavior.

Wait for fonts and key imagery and choose a stable state before capture. Open the screenshot pixels and compare across sizes. Check what is noticed first, headline wraps, image focal crop, contrast, type rhythm, alignment, CTA visibility, visual density and whether the signature direction survives. Test key flows in the browser, including where appropriate keyboard entry, menu or dialog closure, a failed attempt, recovery and confirmation. Inspect console or network errors when tools permit.

Log route, state, viewport and evidence for each finding. Rank task blockers and accessibility defects alongside the most visible composition defects. Change one or a small related set of issues, then capture the same route, viewport and state and inspect the result. Keep before/after evidence for material fixes. Repeat while clear gains remain within scope. If browser access is unavailable, perform available code and build checks, record the gap and leave visual verification open.

## Determine launch status

- **Primary journey.** Test actual destinations, error recovery and mobile interaction. Validate content, licensing and real integrations where in scope. For a transactional journey, use the [transaction checks](transactions.md#prove-the-action-works) and verify the downstream result. Mark demo behavior and untested production dependencies explicitly.
- **Accessibility.** Target [WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/). Inspect keyboard order, visible and unobscured focus, semantics, labels, error announcements, alt text, contrast, reflow, and touch target size including the criterion's stated exceptions. Test motion preferences and interaction with enlargement. Run automated checks when available and record manual coverage separately. A clean automated report alone cannot establish conformance.
- **Performance.** Measure representative mobile routes under documented device, network and cache settings. Compare against project budgets for critical resources and interactions. Investigate slow hero rendering, layout shifts and main-thread work. Good [Core Web Vitals](https://web.dev/articles/vitals) field targets at the 75th percentile are LCP ≤ 2.5 s, INP ≤ 200 ms and CLS ≤ 0.1. Label lab measurements and proxies as such. Mark field results pending where data is unavailable.
- **Release.** Record each applicable gate as passed, failed or unverified with evidence. Resolve reproducible launch blockers before calling the site ready. Name remaining platform, content or test gaps.

## Project acceptance

For a substantive build, check the project brief and verify its observable outcomes. Match high-value assets to their recorded use, source, permission and accessibility treatment. Record material decisions in the project handoff.

## Viewport and expanded states

Check open panels on a narrow phone, a short landscape screen, and desktop at increased zoom. Compare document width with viewport width. Check both inline edges, keyboard focus and internal panel scrolling. Allow vertical page scroll when text needs more space. Use flexible tracks and wrapping before adding overflow clipping. Use a stable viewport unit for a full-height hero. Use the visible viewport for overlay placement.
