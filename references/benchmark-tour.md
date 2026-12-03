# Benchmarking Pro guided tour

Use a tour when the user wants to show a website, compare opinions, and take turns with the agent. Ask for the source, feature, device context and first driver. Either person can choose the site. Agree on one useful visitor task or feature before you capture evidence.

## Share control

- **User drives.** Ask the user to open or navigate the designated tab in the dedicated Chrome window. Wait for an explicit handoff before any agent browser operation. Accept a typed note or a transcript the user submits through their client. Record only the part they approve and associate it with the public page they nominate. Do not start a microphone or continuous recording.
- **Agent drives.** Confirm the handoff and the agreed action. Attach to the approved tab. Use tabs and select if the user opened a different tab. Inspect a selected element, take a focused screenshot, or run a short check. Leave the tab in a useful state. Report the result and return control when agreed. The user can request control at any time.
- Use a public page and the site's normal browsing flow. If the site shows a challenge, waits for a login, or opens a personal page, stop agent capture. Give control to the user. Continue only on an agreed page that can be inspected. Do not submit forms, orders, bookings, payments, personal data, or consent choices during a reference tour.
- Use the dedicated window for the tour. Keep everyday sessions and credentials separate. Open additional public websites in new tabs in the same dedicated window. If browser sharing is unavailable, use an approved screenshot or short recording and mark it as user-demonstrated evidence.

## User-led companion mode

If the dedicated browser is blocked, the user can open the public page in a regular browser and drive. Keep normal browser settings. Do not alter automation fingerprints or work around access controls. An access-denied page does not identify its cause. If the normal browser is also denied, record the limit and use another public reference.

Use a public tab the user explicitly shares through supported browser controls, or use a screenshot or short recording the user sends. Inspect only the approved public view. Do not attach a debugger to the user's everyday Chrome profile. Record screenshots and narrated actions as user-demonstrated until the agent independently checks the behavior. Use this mode with voice or text notes.

## Use the tour tool

Use Node, installed Chrome or Chromium, and a working Playwright installation. The tool reads the local Playwright pointer described in [benchmarking](benchmarking.md). Set WEBSITE_TOUR_PLAYWRIGHT to a tooling folder if a pointer is unavailable. Set WEBSITE_TOUR_CHROME to an executable path if the browser is in a custom location. Use a new session folder outside the skill Git repository for each tour. Keep browser profiles and journals local.

Run the commands below through `node scripts/benchmark-tour.mjs <session-folder> <command>`.

| Command | Operation |
| --- | --- |
| `start <public-url> user` or `start <public-url> agent` | Open a visible Chrome window with a new profile. Mark the first driver. |
| `status` | Read the recorded driver without attaching to Chrome. |
| `tabs` | With approval, list tabs in the dedicated window without inspecting page content. |
| `watch [seconds]` | With approval, observe public tab URL changes for up to 30 seconds. Omit query strings and fragments. This does not record the pointer, screen, or keystrokes. |
| `select <tab-id>` | On the agent's turn, select the approved public tab for inspection without reloading it. |
| `note <approved-note.txt> <public-url>` | Save a typed note or approved speech transcript in the local journal. Available during either turn. |
| `handoff agent` or `handoff user` | Change the driver after an explicit agreement. The tool serializes operations and blocks browser commands on the user's turn. |
| `capture <css-selector> [screenshot] [rules]` | Inspect computed style, dimensions, expanded state, focus and linked panel visibility in the designated tab. Save a crop or inspect up to six matching page CSS selectors only when requested. |
| `check <plan.json>` | Run a short sequence of agreed observations and compare actual states with expected states. |
| `go <public-url>` | Open an agreed public page in the same tab on the agent's turn. |
| `end` | Close the dedicated browser on the agent's turn after the user agrees to end. Keep the local journal. The user may also close the window directly. |

Use one to six steps in a check plan. Set a unique CSS target for each step. Use at most one of click, hover, press, or scrollY. Use a public disclosure or navigation control outside forms for click. Set expanded, focused, or panel in `expect` to verify a result. A check without expected outcomes produces an observation. An unmet expectation produces a failed check. Where a site uses a timed transition, inspect the agreed state after it settles.

Example of testing a disclosure and its close action:

```json
{
  "steps": [
    {"target":"#topics","click":"#topics","expect":{"expanded":"true","panel":true}},
    {"target":"#topics","press":"Escape","expect":{"expanded":"false","panel":false,"focused":true}}
  ]
}
```

## File a finding

Search the library before you create a record. Keep the source category, industry tag and device evidence. Append to the existing record for the same source, task and feature. File only the evidence the user agrees to retain.

- Save an approved taste note in `user_opinions`. Keep it separate from verified behavior.
- Use `user-demonstrated` when the evidence is an approved screenshot, recording, or demonstration that the agent did not independently test. Record the evidence kind and the limits. If the device is only reported by the user, put it in the limits rather than claiming a measured browser profile.
- Use `rendered` for the agent's screen and style inspection. Use `live-interaction` when the agent performed and observed the action. State specific verified, failed or unverified outcomes.
- Add a transferable design rule and a Given–When–Then check. Keep the journal, session profile and screenshots outside Git. Regenerate and validate the catalog after filing.

A browser reveals the rendered page, selected computed properties and browser-visible states. Treat explanations about hidden source files and server behavior as hypotheses. Use the local tour for shared inspection and the separate device runner for cross-device comparison.

Run node evals/tour-browser-smoke.mjs to test a local fixture in a visible Chrome window. It verifies ownership, same-tab state, note attribution, capture, and close.
