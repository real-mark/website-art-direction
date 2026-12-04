# Living website reference

Use the [language, theme and settings defaults](language-theme-settings.md) when adapting reference controls to a new site.

Use [the brief](../knowledge/REFERENCE.md) before you search individual records. Open [the reference site](../knowledge/reference.html) to exercise the shared interactions. Select patterns by visitor task and risk. Use language controls where translations exist. Use commerce controls when the site sells or takes bookings. Use the evidence library for missing categories, conflicting evidence and device details.

For each benchmark library edit, decide whether it adds a candidate, strengthens a selected pattern or changes an existing rule. Keep raw evidence in the existing records. Add or change a selection in [the curated list](../knowledge/reference-picks.json) when the evidence and target task support it. Keep a candidate in the library if evidence is insufficient. Call out which device and interaction remain unverified. Use core only for a broadly supported rule when its feature exists. Label niche patterns optional. Rebuild with `python scripts/reference-site.py`. Then run the release check. The release check rejects stale generated pages when a selected record changes the brief or reference site.

Apply the [thumb-first navigation standard](mobile-navigation.md). The reference moves its utility controls to a lower rail on phone layouts. Quick panels open toward available space.

For a pattern that changes with screen size, record the narrow and wide variants, where the change occurs, and the checks for each. The reference hero uses an edge-to-edge photo and safe-area spacing in compact and touch-first layouts. It adds an inset and rounded corners on wide, pointer-first layouts. Subtract the outer spacing from the first-screen height. Scale the heading and gaps by both width and height. Verify that the main action fits on a normally sized screen. Let content reflow when enlarged text or short viewports need more space. Keep the same heading, actions and reading order. Choose layout by available space and interaction by input capability. Inspect phone, tablet, desktop and the transition between variants.

Update the demo when a selection changes an interaction demonstrated there. Verify the rendered state, keyboard dismissal and mobile layout when applicable. Record the result in the change entry. Keep the reference site small. Use examples without making their appearance mandatory for new brands.
