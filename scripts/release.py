"""Validate change records, package tagged skill releases, and score reconstructions."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
BASE = "legacy-baseline"
CHANGELOG = "CHANGELOG.md"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def parse(raw):
    return json.loads(raw.decode("utf-8"))


def at(commit, path):
    return git("show", f"{commit}:{path}")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def clean():
    require(not git("status", "--porcelain", "--untracked-files=all").strip(),
            "Commit or move outstanding files before the release check.")


def history(target):
    require(target != git("rev-parse", BASE).decode().strip(),
            "The legacy baseline predates this release process.")
    git("merge-base", "--is-ancestor", BASE, target)
    for commit in git("rev-list", "--reverse", f"{BASE}..{target}").decode().splitlines():
        parents = git("rev-list", "--parents", "-n", "1", commit).decode().split()
        require(len(parents) == 2, f"{commit[:8]}: use a linear change commit.")
        raw = git("diff", "--name-only", "--no-renames", "-z", parents[1], commit)
        paths = set(raw.decode("utf-8").rstrip("\0").split("\0"))
        records = [p for p in paths if re.fullmatch(r"changes/[a-z0-9][a-z0-9-]*\.json", p)]
        require(len(records) == 1 and CHANGELOG in paths,
                f"{commit[:8]}: include one new change record and update {CHANGELOG}.")
        record_path = records[0]
        added = git("diff", "--diff-filter=A", "--name-only", parents[1], commit, "--", record_path)
        require(added.strip(), f"{commit[:8]}: use a new change ID.")
        record = parse(at(commit, record_path))
        change_id = Path(record_path).stem
        require(record["id"] == change_id and
                re.search(rf"(?m)^## {re.escape(change_id)}\r?$", at(commit, CHANGELOG).decode("utf-8")),
                f"{commit[:8]}: add the change ID to the changelog.")
        require(set(record["files"]) == paths, f"{change_id}: file list differs from the commit.")
        ids = set(re.findall(r"(?m)^\| ([A-Z]+-\d+) \|", at(commit, "BLUEPRINT.md").decode("utf-8")))
        require(record["requirements"] and set(record["requirements"]) <= ids,
                f"{change_id}: use valid blueprint requirement IDs.")
        require(all(isinstance(record[k], str) and record[k].strip()
                    for k in ("summary", "reason", "verification")),
                f"{change_id}: document the summary, reason, and verification.")
        require(record["kind"] in {"behavior", "maintenance"}, f"{change_id}: unknown change type.")
        if record["kind"] == "behavior":
            require("BLUEPRINT.md" in paths and any(p.startswith("evals/") for p in paths),
                    f"{change_id}: update the blueprint and evaluation coverage.")
    for path in ("SKILL.md", "BLUEPRINT.md", "AGENTS.md", "evals/reconstruction.json"):
        require(at(target, path).strip(), f"Missing release file: {path}")


def package(tag, output):
    require(re.fullmatch(r"v\d+\.\d+\.\d+", tag), "Use a vMAJOR.MINOR.PATCH tag.")
    target = git("rev-parse", "--verify", f"refs/tags/{tag}^{{commit}}").decode().strip()
    history(target)
    output = output.resolve()
    require(output.suffix == ".skill" and not output.is_relative_to(ROOT),
            "Write the .skill file outside the repository.")
    data = git("archive", "--format=zip", "--prefix=website-art-direction/", target)
    digest = hashlib.sha256(data).hexdigest()
    with tempfile.NamedTemporaryFile(dir=output.parent, delete=False) as handle:
        temporary = Path(handle.name)
        handle.write(data)
    temporary.replace(output)
    receipt = {"tag": tag, "commit": target, "sha256": digest, "package": output.name}
    output.with_suffix(".skill.json").write_text(json.dumps(receipt, indent=2) + "\n",
                                                 encoding="utf-8")
    print(f"{tag} {target[:8]} {digest}")


def score(result_path):
    criteria = parse((ROOT / "evals/reconstruction.json").read_bytes())["criteria"]
    report = parse(result_path.read_bytes())
    for key in ("agent", "release", "date", "environment"):
        require(isinstance(report[key], str) and report[key].strip(), f"Record {key}.")
    results = report["results"]
    require(set(results) == {item["id"] for item in criteria}, "Report every criterion once.")
    total = sum(item["weight"] for item in criteria)
    require(total == 100, "Rubric weights must total 100.")
    points = 0
    critical_failures = []
    for item in criteria:
        entry = results[item["id"]]
        require(type(entry["passed"]) is bool and isinstance(entry["evidence"], str)
                and entry["evidence"].strip(), f"Provide a verdict and evidence for {item['id']}.")
        if entry["passed"]:
            points += item["weight"]
        elif item["critical"]:
            critical_failures.append(item["id"])
    accepted = points > 95 and not critical_failures
    print(json.dumps({"score": points, "critical_failures": critical_failures,
                      "accepted": accepted}, indent=2))
    return 0 if accepted else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check")
    build = commands.add_parser("package")
    build.add_argument("tag")
    build.add_argument("output", type=Path)
    assessment = commands.add_parser("score")
    assessment.add_argument("results", type=Path)
    args = parser.parse_args()
    if args.command == "score":
        return score(args.results)
    clean()
    if args.command == "package":
        package(args.tag, args.output)
    else:
        history(git("rev-parse", "HEAD").decode().strip())
        library = ROOT / "scripts/benchmark-library.py"
        if library.is_file():
            subprocess.run([sys.executable, str(library), "check"], check=True)
        reference = ROOT / "scripts/reference-site.py"
        if reference.exists():
            subprocess.run([sys.executable, str(reference), "--check"], check=True)
        profile_smoke = ROOT / "evals/site-profile-smoke.py"
        if profile_smoke.is_file():
            subprocess.run([sys.executable, str(profile_smoke)], check=True)
        print("Release history passed.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        sys.exit(f"Release check failed: {error}")