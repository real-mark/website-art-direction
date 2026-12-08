"""Create and validate a website handoff record against the current design guide."""

import argparse
import json
from pathlib import Path
import re
import subprocess


GUIDE = Path(__file__).resolve().parents[1] / "references/design-preferences.md"
LAUNCHER = "Commit and push.cmd"
MARKS = {"passed": 1, "partial": 0.5, "failed": 0, "unverified": 0}
REQUIRED = {
    "plan", "viewport", "controls", "global-settings", "regression", "language",
    "theme", "reduced-motion", "accessibility", "performance", "content-integrity",
    "native-semantics", "document-navigation", "focus-indicators", "text-resilience",
    "typography-copy", "native-theme",
}
GIT_REQUIRED = {"publishing", "launcher-execution"}


def check_ids():
    table = GUIDE.read_text(encoding="utf-8").split("## Verify before handoff\n")[1]
    table = table.split("\n## ", 1)[0]
    rows = [line for line in table.splitlines() if line.startswith("|")][2:]
    ids = []
    for row in rows:
        match = re.fullmatch(r"\| ([a-z][a-z-]+) \|[^|]+\|[^|]+\|[^|]+\|", row)
        if not match:
            raise ValueError(f"Invalid marking row: {row}")
        ids.append(match[1])
    if not (REQUIRED | GIT_REQUIRED) <= set(ids) or len(ids) != len(set(ids)):
        raise ValueError("The handoff table needs unique IDs and all required checks.")
    return ids


def git(site, *args):
    result = subprocess.run(["git", "-C", str(site), *args], capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else ""


def validate(site, record, ids, git_publish):
    if not site.is_dir() or not isinstance(record, dict):
        raise ValueError("Supply a site directory and a JSON object of check results.")
    checkout = git(site, "rev-parse", "--show-toplevel")
    site_is_root = bool(checkout) and Path(checkout).resolve() == site
    remote = git(site, "remote") if site_is_root else ""
    git_publish = git_publish or bool(remote)
    problems = []
    grades = {}
    for check in ids:
        grades[check] = 0
        entry = record.get(check)
        if not isinstance(entry, dict):
            problems.append(f"{check}: missing result.")
            continue
        status = entry.get("status")
        evidence = entry.get("evidence")
        if not isinstance(evidence, str) or not evidence.strip():
            problems.append(f"{check}: supply evidence or an applicability reason.")
            continue
        if status == "not applicable":
            if check in REQUIRED or (check in GIT_REQUIRED and git_publish):
                problems.append(f"{check}: required for this implementation.")
            else:
                grades[check] = None
            continue
        if isinstance(status, str) and status in MARKS:
            grades[check] = MARKS[status]
        if status != "passed":
            problems.append(f"{check}: {status or 'missing status'}.")
    for unknown in sorted(record.keys() - set(ids)):
        problems.append(f"{unknown}: unknown check ID. Use the current guide.")
    if git_publish:
        publishing_problems = []
        if not site_is_root:
            publishing_problems.append("publishing: the site directory must be the Git root.")
        if not remote:
            publishing_problems.append("publishing: configure the deployment remote.")
        launcher = site / LAUNCHER
        if not launcher.is_file() or launcher.stat().st_size == 0:
            publishing_problems.append(f"publishing: missing or empty launcher in the site root ({LAUNCHER}).")
        if publishing_problems:
            grades["publishing"] = 0
            problems.extend(publishing_problems)
    return grades, problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("init").add_argument("record", type=Path)
    check = commands.add_parser("check")
    check.add_argument("site", type=Path)
    check.add_argument("record", type=Path)
    check.add_argument("--git-publish", action="store_true")
    args = parser.parse_args()
    try:
        ids = check_ids()
        if args.command == "init":
            record = {item: {"status": "unverified", "evidence": ""} for item in ids}
            with args.record.open("x", encoding="utf-8") as handle:
                json.dump(record, handle, indent=2)
                handle.write("\n")
            print(f"Created {len(ids)} checks in {args.record}.")
            return 0
        record = json.loads(args.record.read_text(encoding="utf-8-sig"))
        grades, problems = validate(args.site.resolve(), record, ids, args.git_publish)
    except (OSError, ValueError) as exc:
        print(f"Handoff incomplete. {exc}")
        return 1
    for check, grade in grades.items():
        if grade is None:
            print(f"{check}: N/A ({record[check]['evidence']})")
        else:
            print(f"{check}: {grade:g}/1")
    awarded = [grade for grade in grades.values() if grade is not None]
    print(f"Score: {sum(awarded):g}/{len(awarded)}. Full marks required.")
    if problems:
        print("Handoff incomplete.")
        for problem in problems:
            print(f"- {problem}")
        return 1
    print(f"Handoff record complete for {len(ids)} checks. Review the recorded evidence.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
