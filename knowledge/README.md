# Website benchmark library

Start with the [website reference brief](REFERENCE.md) or [interactive reference site](reference.html). Browse the [curated reference shelves](collections/README.md) to find sites by primary website type and industry. Open the [generated table of contents](CATALOG.md). Use its chapters and profile column to find evidence. The source records carry the detailed observations.

- Run `python scripts/benchmark-library.py search mega menu --chapter navigation --profile android`.
- Run `python scripts/benchmark-library.py show <id> --profile tablet` to load only tablet observations and application results.
- File a distinct feature and task under `records/`. Set the chapter to `appearance`, `components`, `navigation`, `motion`, or `journeys`. Append new observations to the same record with a date, profile, environment, and result.
- Use `mobile`, `android`, `tablet`, or `desktop` for browser observations and project results. Keep a missing profile unverified. Keep physical and emulated evidence distinct.
- Run `python scripts/benchmark-library.py catalog` after adding or updating a record. Run `python scripts/benchmark-library.py check`. The release check rejects an outdated catalog.


Start with `python scripts/benchmark-library.py search <terms>` from the skill folder. Search by task, site type, theme, or feature. The tool returns only a short list of matching records and their file paths. Open the relevant record files. Run `python scripts/benchmark-library.py check` to validate all records.

The **canonical Git repository** holds the living library. The Codex installation holds its tagged snapshot. If the canonical repository is available, search there first. When starting from an installed skill, read website-art-direction-source.txt in CODEX_HOME, or in the user's .codex directory when CODEX_HOME is unset. Verify that the directory in that file is the skill Git repository before using it. Record new evidence and application results there, using the skill maintenance procedure. If the source repository is unavailable, search the installed snapshot and save a record proposal with the project handoff for later import. Do not report it as saved in the canonical library. Do not publish the repository automatically.

Use one JSON file per site, feature and visitor task under `records/`. Use the same ID when you check the same pattern again. Append a dated observation with the conditions and result. Use a new ID for a genuinely different feature or task. Add project results in `applications` on the original record. Keep prior observations and conflicting evidence. Limit each record to one transferable design choice. Use the record's `basis` field to distinguish live interaction, rendered inspection and text evidence. Screenshot files and raw browser traces stay outside the repository. Keep a concise evidence summary, selected measurements and the public source URL in Git so that future sessions can use the finding without those files.

## Browse by website category

Choose the website category from the main visitor task. Use the [12 category IDs](site-categories.json) and the [site type guide](../references/site-types.md). Classify each journey in a hybrid site before searching.

- Search with `python scripts/benchmark-library.py search mega --category marketplace-directory --chapter navigation --profile android`.
- Use `--direct-only` with `--category` to find evidence from that site type. Without it, search lists direct sources first, then category-specific transfer candidates, then cross-category patterns. Use the source label when you cite a finding.
- Set `source_site_category` to the category of the page or journey observed. Use `design-system` for a component demo. Set `applicable_site_categories` to category IDs with a reason for each, or use `cross-category` with one reason for a general pattern.
- Record the target site's `site_category` when adding a project application. A project application does not change the original source category.
- If direct evidence for the selected category and profile is missing, record the gap. Benchmark that gap when it can change the design. Keep one source record and regenerate the catalog after editing it.

For a [Benchmarking Pro tour](../references/benchmark-tour.md), file approved opinions separately from observations. Use user-demonstrated evidence for a shared view that the agent did not independently test.
