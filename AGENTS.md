# Maintain Website Art Direction

Use the [blueprint](BLUEPRINT.md) and [controlled English](references/communication.md). Read the relevant requirement and tests before you change a file in this skill. Use the canonical Git repository. If you start from an installed or extracted copy, find the repository or restore it from its Git bundle before you edit.

1. Inspect `git status`. Keep other changes intact.
2. Select a unique change ID. Add one section with this ID to [CHANGELOG.md](CHANGELOG.md). State what changed and why. Add `changes/<id>.json` using the example in the initial change. Include the exact changed paths, including the change record and changelog, applicable blueprint IDs, and verification.
3. If behavior changes, update the blueprint and a behavioral evaluation or reconstruction case in the same commit. For a wording or tooling-only edit, record the change and its check without duplicating unchanged requirements.
4. Commit the change with its record. Use one record per commit. Run `python scripts/release.py check`. If a check fails, correct the record or the change and repeat. Use a clean working tree.
5. To release, tag the checked commit with a unique `vMAJOR.MINOR.PATCH` tag. Run `python scripts/release.py package <tag> <output.skill>`. The command validates the commit history through that tag and writes a SHA-256 receipt. Install from that verified package through the supported installation method. Keep the editable repository, package, and receipt.
6. Preserve the history. To restore an earlier release, package its tag to a different output filename, verify the receipt, and install the selected package. To share a recoverable copy of the Git history, run `git bundle create <backup.bundle> --all`. Restore it with `git clone <backup.bundle> <new-directory>`. Re-run the release check after restoration.

Keep work files and generated archives outside this repository. Keep private eval prompts outside the reconstruction input. Report any release check that you cannot run.

On Windows, double-click [push-to-github.cmd](scripts/push-to-github.cmd) after you configure the GitHub upstream. The launcher checks the committed change history before it pushes. Push release tags separately.


For every benchmark change, review the selections in the [living reference](references/living-reference.md) and run python scripts/reference-site.py. Record a changed selection or why the new evidence stays in the library. Include any changed generated files in the change record.

For a library-only change, update the existing observation or add a distinct record. Run python scripts/benchmark-library.py catalog, then run python scripts/benchmark-library.py check. Use a maintenance change record unless the workflow or behavior changes.
