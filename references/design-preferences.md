# Website design preferences and principles

## Work through the checklist in order

For a new site, use the complete list. For a change to an existing site, check the affected items and their dependencies. Keep one checklist in the project brief or handoff. Mark each item **passed**, **partial**, **failed**, **unverified**, or **not applicable**. Give a reason for every item that does not apply. A feature present in the brief or site must pass all its baseline checks. Choose variants for appearance and layout. Preserve required behavior. If an integration or verified business content is missing, record the specific launch blocker.

Complete one stage before moving to the next. After each interaction change, use Playwright to test the new behavior and replay nearby flows. At Review, rerun the full applicable browser checklist. Correct failures and repeat the affected checks. Give the work the time it needs. Record any check you cannot perform and the specific blocker.

- [ ] **Plan.** Identify the visitor's primary task. Confirm the audience, main action, required content, and real destinations for forms, orders, or bookings. Open the master Reference and benchmark the relevant journeys, even when you improve an existing site. Match the applicable quality checks and improve the site-specific task. Use the project’s own imagery, palette and layout.
- [ ] **Prepare publishing.** For a Git-backed Windows site, place the launcher in the actual site checkout before implementation. Confirm the deployment branch and remote.
- [ ] **Compose.** Apply the composition rules. Render the key page at phone and desktop widths. Check the focal point, reading order, main action, safe areas, and viewport fit. Check a narrow phone, a short desktop window, and enlarged text.
- [ ] **Navigate.** Measure each screen-led section against the viewport on phone and desktop. Verify vertical assistance on both. Verify the desktop side section navigator and the position slider for each overflowing horizontal card rail. Exercise native refresh, touch swipes, desktop mouse drag, card landing, thumb reach and focus. Check that fixed navigation covers no control. Fix failures before handoff.
- [ ] **Find.** If the site has a collection, apply search and filtering. Test direct matches, typos, unrelated queries, and clearing the search.
- [ ] **Adapt.** Implement the [language baseline](language-theme-settings.md) on every public build and redesign. Keep the language selector visible and preserve the selected language. Verify each baseline locale, including Arabic reading direction, and test localized content, controls and feedback. Test both themes, image switching and reduced motion.
- [ ] **Compare controls.** Inventory buttons, pop-ups and dropdowns. Compare each family with its equivalent in the master Reference. Reuse its behavior or record what improves and how the browser check proves it.
- [ ] **Connect.** If the site accepts submissions or transactions, test the full journey to the real destination. Check consent, failure, recovery, and alerts where applicable.
- [ ] **Review.** Read every row under **Apply when the feature exists**. Apply relevant patterns. Run the full **Verify before handoff** table. Fix and recheck defects.
- [ ] **Release.** If publishing is authorized, verify the intended revision and key actions on the public URL. Otherwise, verify the approved local build. List any open checks in the handoff.

Open specialist references only when you need more detail. Consult benchmark evidence when a decision is unresolved.

## Composition

- Remove elements that serve no visitor task. Keep type readable and targets easy to tap.
- Give the hero one focal scene, a short promise and one primary action. Apply the [hero image prompt standard](hero-image-prompt.md). Define the desired feeling, real product references, approved palette, subject scale and empty regions before generation. Reserve the upper band and place the compact copy near the lower start edge.
- Use an inset rounded hero on desktop. Add a thin theme-colored outline in Dark. Remove the border in Light. Use a full-bleed hero on compact touch screens. Keep the primary action within the first screen when it fits. Use a compact Browse link with a downward cue at the lower end if visitors need a way to discover the next section.
- Start non-hero mobile sections at the top safe area. Use a clear heading, related controls, then content in reading order. Group related items with consistent spacing. Give content room before adding gaps. Use a leading heading, a grouped content band, and a clear closing action or utility row. Keep the reading order clear in both directions.
- For commerce, show the offer, products, reviews, then supporting details. Keep purchase accessible. Label review groups when applicable. If Reviews is the last section, put the footer inside it. Use compact utility chips in one horizontal row. Use the same compact pill size for mobile category filters and utility links. Use the actual button or link as the visible pill. Put spacing, border, hover, and focus on that control. Use 34 CSS px as the minimum height and width for secondary mobile chips, with a gap between controls. Allow longer labels or larger text to grow. Keep primary actions at least 44 by 44 CSS px. Let long labels scroll horizontally. Hide the native scrollbar on swipeable category rows. Keep keyboard focus visible and provide a partial next chip as a cue where space allows. Center the copyright below the row. Keep links keyboard-accessible and clear of the dock. Calculate the copyright year.

## Navigation and motion

- Put frequent mobile controls within thumb reach. Keep the dock compact. Use one visible rail control. Prefer a slider below the cards and above the dock. Keep swipe and keyboard navigation.
- Add safe-area insets to base padding. Keep text and controls clear of cutouts and fixed navigation.
- Keep language visible. On desktop, anchor Settings to its trigger. On mobile, use the bottom sheet for menus, settings, languages, and button-opened product details when the content needs a panel. For short action lists, consider the [section dock with quick actions](component-variants.md#mobile-option--section-dock-with-quick-actions). Align the sheet with the dock and leave a visible gap. Leave an outside-tap area above. Put a 44 CSS px close button at the lower edge and scroll long content inside the sheet. Close on outside tap or Escape and restore focus to the opener. Honor reduced motion.
- For screen-led mobile pages, follow the finger during a vertical drag. Ease into the adjacent section on release. If the drag is short, ease back. Keep navigation steady. Preserve native pull-to-refresh at the top. Allow free scrolling through long sections. Relax paging on short screens, during text entry, and with reduced motion.
- In image-led desktop hero headers, use transparent controls with readable text and line icons. Show a magnifying glass beside the Search label. Use dark text and controls against light hero imagery, and light text and controls against dark imagery. Keep the image visible without a shading overlay or header gradient. Choose image crops that keep content legible in both themes. Use an underline for hover or expanded state and retain a visible keyboard focus cue.
- Keep search and category chips on one row at phone and desktop widths. Keep the search visible. Let the chip row scroll within its own space if labels do not fit. Fit every screen-led section and its controls to the viewport at normal text size. Let long content or enlarged text reflow. Use proximity snapping to assist the mouse and trackpad near section boundaries. Suspend it while editing, in dialogs, and with reduced motion.
- On section-led pages, use one shared list of destinations and track the current section. On wide desktop, require a slim side rail with section previews on hover and keyboard focus. For every overflowing horizontal card rail, require one synchronized position slider and scroll assistance that settles on a fully readable card. Float the desktop rail above the page without reserving width. Keep it muted at rest and fully visible on hover or focus. Place it clear of primary targets. On mobile, use a More sheet for destinations, current location, and useful actions such as WhatsApp, call, email, or directions. Show actions only when they have a real destination. Use real links, focus the destination heading, and skip smooth jumps with reduced motion.
- If a menu needs depth, show one level at a time within the same panel. Keep Back and Close distinct. Keep the underlying page still while the panel enters, changes level, or exits. Remove the transitions with reduced motion. Use labelled demo contact details only on reference or prototype sites.
- For overflowing image card rails, enable native touch swipes and desktop mouse drag from a non-action part of a photo. Use a grab cue, start scrolling after a small movement threshold, and settle on a whole card or column on release. Synchronize the slider. Keep keyboard browsing and card action buttons independent of the drag. Honor reduced motion on release. Disable the grab cue when all results fit.

## Hover and focus

- On fine pointers, invert hovered buttons and chips with the dark and light shades of the site's brand color. Choose a readable pair from the palette. Keep the compact pill shape and hit area stable. Use an underline for plain text links. Use a distinct visible state for selected and expanded controls. [Anthropic navigation reference](https://www.anthropic.com/)
- For a plus button on a photo tile, use a translucent resting fill and invert its theme foreground and background on hover and keyboard focus. Keep the button size and position stable. If the tile uses a photo zoom, confine it to the square, stop it while dragging, and suppress it in reduced motion.
- Keep the hit area stable. Exclude disabled controls and static content. Keep keyboard focus visible and touch controls understandable with no hover.
- Animate directional icons on hover or press when the movement signals the action. Use a brief press-and-release scale on buttons and clickable pills. Disable decorative hover and press motion when the site or device requests reduced motion. Keep focus, selected states, and validation feedback.

## Search

- Put labeled search beside its category filters, directly below the collection heading. Search names, categories, and useful attributes. Rank direct matches first.
- If no direct match exists, show the closest results and **Improve words for better results**. If there is no useful overlap, label a small set as suggestions. Keep the selected filter visible and keyboard access working.

- When filters change, update the results and count in place. Keep the heading, search, filters, rail, and footer at their existing positions. Reserve room for the tallest card at the current width. Keep the slider slot when too few items remain to scroll. Recalculate the space when the layout or language changes.

- If desktop home needs rapid catalog access, open search in a top panel with a close control, live suggestions, and keyboard focus in the input. Share ranking with the collection search. Preserve the page position on dismiss. [Louis Vuitton search reference](https://us.louisvuitton.com/eng-us/homepage)

## Theme and language

- Provide light and dark themes. Default to dark when the brief allows. Declare the active color scheme. Use central theme tokens for controls, focus, overlays, and errors. Give equivalent inputs the same field and focus tokens across sections. Pair the hero with light and dark images. Switch other paired images with the same theme state. Keep the default image for unpaired assets.
- Use a direct theme toggle. Put short motion choices in one compact row when they fit. Keep full accessible labels, readable text, and usable touch targets. Remove inherited spacing before shrinking controls. Route CSS animations, transitions, and scripted motion through the same reduced-motion policy. Honor device reduced motion.
- Start with English, Spanish, Arabic, French and Simplified Chinese. Include Kiswahili for Uganda and East Africa. Add audience languages from the brief. Translate headings, content, controls, validation, live status, and accessible names. Localize visible research summaries and keep original-source material available. Set the document language and reading direction.

- Define each approved brand swatch once. Derive matching text, focus, accents, and surfaces for both themes. Choose hero images that support the palette and keep the copy readable without shading. The Reference site demonstrates the Luxe palette. Use the client's approved palette for a new site.

## Lead capture and release

- If lead capture is the main action, put the offer inline below the hero promise. Use one contact field. Default to WhatsApp or phone and offer email through a compact switch.
- Give an embedded submit action a distinct theme fill and a clear edge against the field. Check the arrow and button surface in both themes. Require consent for the selected channel. Show themed inline errors for contact and missing consent. Start spam verification only after valid submit. Keep the challenge and its feedback out of the page until needed. Continue submission after it passes. Preserve input on recoverable failure. Confirm success after the destination confirms receipt.
- Identify the owner and form destination early. Keep credentials on the backend. Save the lead before sending an alert. Test storage and alerts separately. For Cloudflare forms, run the [lead setup and digest checks](cloudflare-leads.md).
- Store repeated business facts in the site profile. Reuse the existing project and publishing checkout. Keep working files and approved distribution output distinct. Build approved output through the project release script. If the site uses Git publishing on Windows, place a double-click launcher in its checkout. Verify the revision served by the host.

## Apply when the feature exists

| If the site has | Use this pattern |
| --- | --- |
| Store regions or offers | Keep region separate from language. Show the current region. Give optional offer and region prompts a close control. Provide clear cookie choices and keep settings easy to reopen. (VanMoof, Nothing, Dyson) |
| A large menu | Give the viewport to square photos. Stack two rows on desktop for long results. For small result sets, choose one or two rows to maximize tile size. Keep the toolbar fixed in the layout. Show prices in a labeled detail panel for browsing-first menus. Use the [menu card variants](component-variants.md). |
| A large catalog or many links | Show product categories early. Combine a few product images with text links. Group utility links in a drawer or secondary menu. Give nested panels separate Back and Close actions. (Nothing, Hims, Dyson, Peloton) |
| A planner or booking tool | Put the core inputs and coverage information up front. Use recognizable icons with labels. Keep navigation stationary when it helps repeat tasks. (Oùra, restaurant benchmarks) |
| A purchase decision | Show price, key differences, purchase action, and recurring costs early. Keep the action visible on detailed product pages. Put reviews and product FAQs close to purchase. Summarize genuine delivery, returns, or warranty benefits in a short row. (Dyson, Nothing, Peloton, VanMoof) |
| Product photography or video | Use a consistent background for product cards. Keep hover feedback subtle and provide an equivalent focus cue. Use rounded media below the first screen when applicable. Give video a poster and a pause control. Use scroll-linked scale only when it improves the presentation and reduced motion is respected. (Hims, VanMoof, Peloton) |
| Chat, editorial, or social content | Keep the chat launcher in brand colors and clear of core actions. Give it minimize and close controls. Put editorial and social links below the purchase journey unless they are the purpose of the page. (Peloton, Nothing) |
| A restaurant visit or order | Make Menu, Book, Order, and Directions easy to find where applicable. Put repeatable business details in the site profile. (Restaurant benchmarks) |

The core navigation, form, and scrolling instructions above also reflect Netflix, WhatsApp, TikTok, Instagram Reels, and YouTube Shorts. Use the benchmark library for individual observations and source evidence.

## Verify before handoff

Use the [handoff gate](../scripts/site-handoff.py) for each website implementation or redesign. Run `python <gate> init <checks.json>` outside the site checkout before work. Record a result and evidence for each row. Use `not applicable` only for an absent feature or an unauthorized public release. Use `unverified` for a blocked test. Identify browser, viewport, action and observed result. Distinguish physical devices from emulation. Run `python <gate> check <site-root> <checks.json>` before handoff. For a Git-backed Windows site, add `--git-publish`. Fix failures or report the build as incomplete.

### Award marks

Award one point per applicable row. Read the expected result and verify it against the delivered site. Record what you ran, the observed result and where to review the evidence. Grade each required clause in a row. Award the row one point only when all its required clauses pass.

- **1 — Passed.** Evidence confirms all applicable criteria for the row.
- **0.5 — Partial.** Evidence confirms some criteria. Name what passed and what still needs correction or verification.
- **0 — Failed or unverified.** The behavior failed, no criterion has been verified, or the record is missing.
- **N/A — Excluded from the total.** Give a specific reason tied to the approved scope. A broken or blocked feature earns zero until verified. Physical-device emulation cannot fill the physical-device check. A launcher file check cannot fill the launcher execution check.

Report the marks earned out of the applicable maximum and list all deductions and exclusions. Require full marks for a complete handoff. A high mark on one rule cannot cover a shortfall on another. Recheck the tested result after a fix. If an independent reviewer is available, have them repeat high-impact checks and record who verified them. The script grades the evidence record and checks the publishing files. The reviewer verifies browser behavior.

When you add a standing rule, give it a marking row or add its measurable acceptance criteria to the relevant row in the same task. Split unrelated behaviors into separate rows so deductions identify the exact shortfall.

| Check | Given | When | Then |
| --- | --- | --- | --- |
| plan | Project brief | Review the target journey and compare the applicable parts of the Reference | Record the audience, main task, approved scope, required integrations and chosen design direction. |
| regression | Delivered build | Replay the main journey and the flows affected by each change in Playwright | Record phone and desktop results against the delivered build. Record and retest each defect. |
| publishing | Git-backed Windows site | Verify the launcher in the intended Git checkout | The launcher is present and targets the deployment branch. |
| hero-media | Image-led hero | Review phone and desktop renders in both themes | Subject placement, negative space, theme palette, and legibility follow the approved brief. |
| viewport | Small phone, short screen, desktop, or zoomed text | Open the key view | No horizontal page overflow. Content and controls stay readable and reachable. |
| mobile-scroll | Mobile paging or a card rail | Swipe both ways or use the slider | Sections settle cleanly. A pull from the top can refresh. The slider stays above the dock and receives pointer input. The target card lands fully visible. Reduced motion works. |
| desktop-scroll | Desktop page with three sections | Scroll near the next or previous section | The section settles into view. Text entry, dialogs, and reduced motion suspend the assistance. |
| footer | Footer link strip | Swipe or tab through all links | Links remain reachable above the dock. The copyright stays centered and uses the current year. |
| section-nav | Section navigator | Preview a destination, jump to it, then scroll to another section | The rail and More sheet show the current location. Links update the URL and move focus to the destination. The desktop rail gains visibility without moving content. |
| nested-panel | Nested menu or desktop search | Open, go deeper or search, then go back and close | The panel handles the interaction without moving the page. Search results are relevant. Escape closes the panel. Reduced motion removes transitions. |
| mobile-sheet | Open mobile sheet | Tap the lower close button, tap above the sheet, or press Escape | The sheet closes and focus returns. Confirm the dock gap, the upper outside-tap area, and internal scrolling on a short screen. |
| photo-rail | Image card rail | Drag a photo with a mouse. Repeat with touch and the keyboard slider. Hover and focus the plus button in both themes. Repeat with reduced motion. | The rail follows the drag and settles on a whole card or column. The slider follows. Drag leaves the panel closed. The plus button inverts and opens the details when activated. Reduced motion removes animated settling and photo zoom. |
| controls | Interactive controls | Compare buttons, pop-ups and dropdowns to the Reference. Test open, selected, disabled and error states where applicable. Use hover, press, Tab, Escape and touch in both themes and motion modes | Normal hover uses the paired brand color. The directional arrow and press respond without shifting the layout. The pill border, target, and focus follow one control boundary. Selected and expanded states remain identifiable. Reduced motion suppresses decorative hover. Focus stays visible and touch works without hover. Pop-ups fit the viewport and restore focus. Dropdowns show the selected value and remain operable from the keyboard. |
| collection-search | Searchable collection | Measure search and category alignment on narrow and wide screens. Test a direct match, typo, no overlap, filter, and clear | Search and categories share one row. Only the chip row scrolls when space is tight. Direct matches lead. Fallback feedback appears only without a direct match. Switch between a full and a one-card category. The section controls, rail, and footer stay in place. |
| desktop-header | Desktop hero header | Switch themes, then open Search | Header controls remain transparent and legible. Text follows the theme and the header has no gradient. The Search icon and translated label stay visible. |
| settings | Compact Settings | Open Settings at phone and desktop sizes and change choices by touch and keyboard | Theme and motion stay in compact rows. Labels remain readable, focus is visible, and controls fit. |
| language | Public website | Switch every required locale, reload, and exercise navigation, search and any form | The selector stays available. The chosen locale persists. Arabic uses right-to-left layout. Visible text, labels, errors and search respond to locale. |
| theme | Public website | Switch themes across the site and reload | Theme choice persists. Images and text follow the theme without layout shift. |
| reduced-motion | Public website | Switch device and site motion preferences. Exercise hover, panels and scroll | Reduced motion removes decorative CSS and scripted motion while controls and navigation remain usable. |
| global-settings | Global settings | Compare component colors and focus across both themes | Equivalent fields share theme tokens and focus styling. The submit button is distinct from the field in both themes. |
| connected-form | Connected form | Submit without consent, then with valid consent | Show the inline error. Run the spam check only for valid input. Store only the valid submission. Verify alerts separately. |
| section-fit | Screen-led sections | Measure each section at normal text size on phone and desktop | A section designed as one screen fits the usable viewport with controls visible. Long content and enlarged text can reflow and scroll to the end. |
| safe-areas | Edge-aligned or fixed controls | Check safe-area insets, cutouts, browser chrome, and fixed navigation | Text and controls clear every obstruction at rest and during navigation. Verify that focused targets remain visible. |
| mobile-composition | Non-hero mobile sections | Review reading order and measure space allocation | Heading, controls, and content follow a clear order. Remove avoidable gaps and prioritize the main content. |
| compact-targets | Mobile control or swipeable category strip | Measure actual target boxes and spacing. Swipe and tab through the chips | Frequent actions sit within thumb reach. Secondary chips meet the 34 CSS px baseline and primary actions meet 44 by 44 CSS px. The chip strip scrolls with its native scrollbar hidden and focus visible. |
| hero-framing | Image-led opening | Inspect both themes on desktop and the mobile crop | Dark uses a thin outline and Light has a borderless hero. Mobile is full bleed. Subjects and header controls have clear separation. |
| vertical-motion-quality | Assisted vertical paging | Swipe or scroll forward and backward, then interrupt and release | The page follows input, settles smoothly, and retains control through repeat gestures. Check for flicker, bounce, and abrupt landings. |
| horizontal-rail | Overflowing card rail with or without photos | Swipe or scroll and use the slider by pointer and keyboard. Test the first, middle, and last stops | The target card settles fully visible. The slider follows and can navigate back. The rail responds to interrupted gestures without flicker or abrupt jumps. |
| product-layout | Square photo menu or catalog | Compare long and short results on phone and desktop | Photos remain square and the product stays readable. Use two desktop rows for long menus and adapt short results. On phones, reclaim unused space for extra rows while preserving photo size and dock clearance. Controls keep their positions across filters. |
| product-details | Product details or browsing-first menu | Open and close details by touch and keyboard | Match the selected item and show its price in details before any add-to-order action. Restore focus on close. |
| reviews-footer | Reviews is the final section | Open Reviews on phone and desktop | Reviews and the footer form one closing section. Utility links and copyright remain visible or reachable above the dock. |
| quick-actions | Call, WhatsApp, Email, or Directions links | Activate each displayed action | Each opens the verified recipient or location. Exercise each destination without sending a message or placing a call unless authorized. |
| accessibility | Delivered website | Check keyboard, screen reader, contrast, labels, focus, alt text, target size, and reflow | Record manual and automated evidence separately. Apply the accessibility criteria in the browser and launch guide. |
| performance | Delivered website | Measure representative mobile routes and main interactions under recorded device, network, and cache conditions | Compare loading, responsiveness, and layout stability with the project budgets. Identify lab or field results and any pending measurements. |
| physical-devices | Supported physical phone or tablet | Exercise touch, browser chrome, pull-to-refresh, and both themes. Include Samsung Internet when relevant | Record actual device and browser. Check forced contrast if relevant. Mark unavailable required device coverage unverified. |
| lead-recovery | Live lead capture | Cause a recoverable failure and retry | Preserve contact input. Confirm success after the destination stores the valid lead. |
| lead-digest | Scheduled lead notifications | Verify the configured time and time zone. Test new, previously sent, and empty batches | New leads arrive once in one digest. Previously sent leads stay excluded. Empty batches send nothing. |
| transaction-delivery | Live bookings, orders, or other transactions | Follow success, failure, and retry to the real staff destination | The customer sees the correct state. Staff receive the correct record. Repeated attempts avoid duplicates where applicable. |
| content-integrity | Delivered website | Compare business facts and public assets with their approved sources | Business details and assets have approval or documented rights. Verify any required attribution. |
| release-integrity | Publishable output | Inspect the files served by the host or contained in the distribution | Private data, credentials, work files, and publish tooling stay outside public output. |
| launcher-execution | Git-backed Windows site | Exercise cancellation and a commit-and-push in a temporary checkout against an authorized test remote or verify an authorized live run | The launcher stages the reviewed files, commits and pushes to the expected target, and stops cleanly on cancellation or failure. Record the observed remote commit. |
| public-release | Requested release | Open the public URL | The intended revision and key actions work. |

## Maintain this guide

Update this guide in the same task whenever the user confirms a new standing preference or corrects a reusable pattern. Update the applicable checklist check and master reference or shared component. Verify the rule against the rendered result. A task that changes a standing rule remains open until these updates are complete or a blocker is recorded.

Record the rule once here. Keep benchmark evidence in the library. Keep project-only exceptions in the project. Check that the development and installed guides match after updating either copy.
