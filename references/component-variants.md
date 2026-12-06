# Component variants

## Select and approve

1. **Identify.** List the components the site needs. Record the main task, content size, device constraints and required destinations.
2. **Compare.** For each applicable component, compare at least two viable variants when the choice can change the visitor's task. Use the table to start. If only one fits, record the reason. Add a candidate when existing choices cannot serve the task.
3. **Select.** Record the variant, device scope and reason in the design brief. Use brand tokens, content and assets from the site. Keep shared behavior in the same implementation where practical.
4. **Verify.** Use Playwright. Test the selected variant in the actual page and replay the adjacent flows. Check short and narrow viewports, long labels, keyboard access, safe areas, theme and reduced motion as applicable.
5. **Approve.** Mark each selected variant as proposed, verified or approved. Use **verified** after the acceptance checks pass. Use **approved** after the designated reviewer accepts it. Record the reviewer and evidence. Approval of a reusable variant still requires checks on each new site.
6. **Maintain.** Add or revise the option, selection criteria and checks in the same task when the team confirms a reusable change. Preserve other viable options.

## Starting options

These are choices to evaluate. Check their status in the project before reuse.

| Component | Options | Select by |
| --- | --- | --- |
| Hero | Full-bleed media, split media and copy, text-led opening | Image importance, text length and main action |
| Desktop navigation | Inline links, compact menu with drawer, inline links plus section rail | Destination count, hierarchy and page depth |
| Mobile navigation | More dock with bottom sheet, section dock with quick actions, labeled bottom tabs for distinct pages | Frequent destinations, action count and available width |
| Settings | Anchored popover, bottom sheet, dedicated settings page | Control count, device and task depth |
| Product collection | Searchable grid, categorized horizontal rails, compact list | Comparison needs, inventory size and scan speed |
| Product details | Inline detail, drawer or sheet, dedicated detail page | Content length, deep links and purchase flow |
| Reviews | Filtered rail, review grid, featured quote with link to all reviews | Evidence volume and reading length |
| Contact or booking | Inline form, dedicated form page, provider handoff | Primary action, field count and who confirms receipt |
| Footer | Compact utility rail, grouped link columns, short essential-link list | Link count, priority and viewport |

## Food menu option — side-by-side cards with square photos

Preserved from The Address restaurant. Select this layout when guests need to read descriptions while browsing.

1. Put the dish name, description and price together. Place its photo beside the text in a square frame. For an edge-to-edge photo panel, let the card clip the outer corners. Keep the square image inside the panel with no separate rounding or edge gap.
2. Fit the whole plate inside the frame. Keep a text-only card when no matching photo exists.
3. Stack two cards per column for a large menu when the viewport fits the cards and controls. Use one row on short screens. Preserve native horizontal swipes and synchronize the position slider with columns.
4. Verify square images, full plate visibility, text legibility and the final card in Playwright. Check the filter and search controls after a category change.

[DoorDash menu reference](https://www.doordash.com/store/kinky-lizard-espresso-east-perth-33168969/)

### Reuse the side-by-side card

Use a two-column card. Give the copy the remaining width and the photo panel about one-third. Let the photo panel stretch to the card height. Center the square photo in that panel. Clip the panel with the card border. Keep name, description and price visible. Span the copy across both columns if no photo exists.

## Food menu option — compact photo tiles with details

1. Use this option for a large menu. Put the name below a square photo. Keep the whole plate visible. For menus that prioritize browsing, show the price in the detail panel.
2. Put a partially translucent plus button in the lower corner. Invert its theme foreground and background on hover or keyboard focus. Keep a clear accessible name that includes the dish name. If the tile uses motion, zoom the photo gently inside its square on hover and keyboard focus. Keep the button and surrounding tile stationary. Suppress the zoom with reduced motion.
3. Open a detail panel with the photo, full description and price. Close with Escape, the close control or an outside tap. Restore focus to the opener.
4. Show two rows on desktop for large result sets. For short result sets, compare one and two rows. Use the layout that gives the photos more space and fits the results without scrolling. Keep the toolbar in position as results change. Preserve the one-row search and category toolbar. Keep a single horizontal slider and align it to whole columns. Support mouse drag from a photo on desktop and native touch swipes. Snap to a column on release. Keep the plus button independent from drag.
5. Test narrow, short and desktop viewports. Verify photos, text-only items, focus return, search and price display.

[DoorDash photo tile reference](https://www.doordash.com/store/kinky-lizard-espresso-east-perth-33168969/)

## Mobile option — section dock with quick actions

**Evidence.** User-supplied Kushan Elevators recording, 6 December 2026. The clip shows a floating dock with a top shortcut, three section links and a menu trigger. The menu changes to an X and opens separate action pills above the trigger. The visible actions are Call, Email Us, Book an Appointment, Share Location Pin and View on Map. The clip shows the mobile layout only. Candidate for reuse. Project tests and approval are pending.

1. **Use** this option on a section-led site with a few short destinations and a small set of verified business actions. If the action list needs nesting or long content, use the More sheet.
2. **Place** the dock inside the bottom safe area. Keep the most frequent control in the easiest reach position. Use the other end for the remaining utility if space permits. Keep section links visible when the actions open.
3. **Mark** the current section. Update the active link after a tap and after a scroll. Use real anchors. Give the top shortcut and More button accessible names.
4. **Open** a vertical stack of labeled actions above the More button. Leave a visible gap. Keep the dock and page stationary. Use the theme palette for pills, icons and focus.
5. **Close** from the same button. Also close on outside tap or Escape. Return keyboard focus to the trigger on dismissal. Keep the expanded state available to assistive technology.
6. **Include** only actions with real destinations. Keep one location action if sharing and viewing do the same job. If the labels or stack cannot fit, use the More sheet. Keep Settings and Language reachable when needed.
7. **Check** a narrow phone, a short viewport and long localized labels. Tap each section. Scroll across a section boundary. Open and close More. Confirm that the dock covers no focused control, page position stays stable, and reduced motion removes the transition.
