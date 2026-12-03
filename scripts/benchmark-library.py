"""Search and validate the website benchmark knowledge library."""

import argparse
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import urlsplit


KNOWLEDGE = Path(__file__).resolve().parents[1] / "knowledge"
RECORDS = KNOWLEDGE / "records"
PROFILES = json.loads((KNOWLEDGE / "profiles.json").read_text(encoding="utf-8"))
CATEGORIES = json.loads((KNOWLEDGE / "site-categories.json").read_text(encoding="utf-8"))
SOURCE_CATEGORIES = {**CATEGORIES, "design-system": "Design-system reference"}
CHAPTERS = {
    "appearance": "Appearance",
    "components": "Components",
    "navigation": "Navigation",
    "motion": "Motion and interaction",
    "journeys": "Visitor journeys",
}


def key(record):
    url = urlsplit(record["source_url"])
    if url.scheme not in {"http", "https"} or not url.hostname or url.username:
        raise ValueError("Use a public source URL without credentials.")
    task = " ".join(record["task"].casefold().split())
    feature = " ".join(record["feature"].casefold().split())
    return url.hostname.casefold(), url.path.rstrip("/"), task, feature


def records():
    known = {}
    for path in sorted(RECORDS.glob("*.json")):
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
            for field in ("id", "title", "source_url", "task", "feature", "transfer", "acceptance"):
                if not isinstance(record[field], str) or not record[field].strip():
                    raise ValueError(f"Enter a value for {field}.")
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", record["id"]) or record["id"] != path.stem:
                raise ValueError("Match the record ID to its file name.")
            for field in ("tags", "applications", "observations"):
                if not isinstance(record[field], list):
                    raise ValueError(f"Use a list for {field}.")
            if not record["tags"] or not all(isinstance(tag, str) and tag.strip() for tag in record["tags"]):
                raise ValueError("Add searchable tags.")
            if record["chapter"] not in CHAPTERS:
                raise ValueError("Use a catalog chapter.")
            if record["source_site_category"] not in SOURCE_CATEGORIES:
                raise ValueError("Use a source site category.")
            uses = record["applicable_site_categories"]
            if not isinstance(uses, dict) or not uses or not set(uses) <= CATEGORIES.keys() | {"cross-category"}:
                raise ValueError("Use site category IDs or cross-category for applicability.")
            if "cross-category" in uses and len(uses) != 1:
                raise ValueError("Use cross-category by itself.")
            if not all(isinstance(reason, str) and reason.strip() for reason in uses.values()):
                raise ValueError("Explain why each category can use the pattern.")
            identity = key(record)
            if identity in known:
                raise ValueError(f"Update existing record {known[identity]}.")
            known[identity] = record["id"]
            if not record["observations"]:
                raise ValueError("Add evidence.")
            for observation in record["observations"]:
                date.fromisoformat(observation["date"])
                basis = observation["basis"]
                if basis not in {"live-interaction", "rendered", "page-text", "user-demonstrated"}:
                    raise ValueError("Specify the evidence basis.")
                for field in ("result", "limits"):
                    if not isinstance(observation[field], str) or not observation[field].strip():
                        raise ValueError(f"Record the observation {field}.")
                if basis == "user-demonstrated" and observation.get("evidence") not in {
                    "screenshot", "recording", "live-demonstration"
                }:
                    raise ValueError("Record how the user demonstrated the feature.")
                if basis in {"live-interaction", "rendered"} or (
                    basis == "user-demonstrated" and observation.get("profile")
                ):
                    if observation.get("profile") not in PROFILES or observation.get("environment") not in {"emulated", "real-device"}:
                        raise ValueError("Record the profile and whether the device was emulated.")
                    viewport = observation["viewport"]
                    if not (len(viewport) == 2 and all(type(n) is int and n > 0 for n in viewport)
                            and observation["browser"]):
                        raise ValueError("Record the verified viewport and browser.")
                if basis == "live-interaction" and not observation["actions"]:
                    raise ValueError("Record the actions used for live interaction evidence.")
            opinions = record.get("user_opinions", [])
            if not isinstance(opinions, list):
                raise ValueError("Store approved user opinions in a list.")
            for opinion in opinions:
                date.fromisoformat(opinion["date"])
                if not isinstance(opinion["note"], str) or not opinion["note"].strip():
                    raise ValueError("Record the approved user note separately.")
            for application in record["applications"]:
                date.fromisoformat(application["date"])
                if application["status"] not in {"passed", "failed", "unverified"}:
                    raise ValueError("Record the application status.")
                if application.get("profile") not in PROFILES:
                    raise ValueError("Record the application profile.")
                if application.get("site_category") not in CATEGORIES:
                    raise ValueError("Record the application site category.")
                if not application["context"] or not application["result"]:
                    raise ValueError("Record the application context and result.")
            yield record
        except (KeyError, TypeError, ValueError) as error:
            raise ValueError(f"{path.name}: {error}") from error


def observations(entry, profile=None):
    return [item for item in entry["observations"] if profile is None or item.get("profile") == profile]


def category_match(entry, category):
    if category is None:
        return 0, "Any category"
    if entry["source_site_category"] == category:
        return 3, "Direct source"
    uses = entry["applicable_site_categories"]
    if category in uses:
        return 2, "Transfer candidate"
    if "cross-category" in uses:
        return 1, "Cross-category"
    return 0, "Unrelated"


def catalog(entries):
    lines = ["# Website benchmark catalog", "", "Generated from the source records.", "",
             "## Contents", "", "- [Browse by website category](#browse-by-website-category)", ""]
    for chapter, title in CHAPTERS.items():
        anchor = title.lower().replace(" ", "-")
        lines.append(f"- [{title}](#{anchor})")
    lines += ["", "Use the Profile column to find device evidence. "
              "A missing profile remains unverified. A profile uses emulation unless the record states real-device.", ""]
    for chapter, title in CHAPTERS.items():
        lines += [f"## {title}", ""]
        subset = sorted((entry for entry in entries if entry["chapter"] == chapter),
                        key=lambda entry: entry["title"].casefold())
        if not subset:
            lines += ["No records yet.", ""]
            continue
        lines += ["| Record | Profiles with evidence |", "| --- | --- |"]
        for entry in subset:
            coverage = ", ".join(label["label"] for profile, label in PROFILES.items()
                                 if observations(entry, profile)) or "No browser profile"
            name = entry["title"].replace("|", r"\|").replace("\n", " ")
            lines.append(f"| [{name}](records/{entry['id']}.json) | {coverage} |")
        lines.append("")
    lines += ["## Browse by website category", "",
              "Direct source means the observation came from that site type. "
              "Transfer candidates are suggested applications, with evidence from another source type.", ""]
    for category, title in CATEGORIES.items():
        lines += [f"### {title}", ""]
        direct = [entry for entry in entries if category_match(entry, category)[0] == 3]
        transfer = [entry for entry in entries if category_match(entry, category)[0] == 2]
        if not direct:
            lines.append("- No direct source records yet.")
        for records, label in ((direct, "Direct source"), (transfer, "Transfer candidate")):
            for entry in sorted(records, key=lambda item: item["title"].casefold()):
                lines.append(f"- [{entry['title']}](records/{entry['id']}.json) ({label})")
        lines.append("")
    lines += ["### Cross-category patterns", ""]
    for entry in sorted(entries, key=lambda item: item["title"].casefold()):
        if "cross-category" in entry["applicable_site_categories"]:
            lines.append(f"- [{entry['title']}](records/{entry['id']}.json)")
    lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("check")
    modes.add_parser("catalog")
    search = modes.add_parser("search")
    search.add_argument("terms", nargs="*")
    search.add_argument("--limit", type=int, default=6)
    search.add_argument("--chapter", choices=CHAPTERS)
    search.add_argument("--profile", choices=PROFILES)
    search.add_argument("--category", choices=CATEGORIES)
    search.add_argument("--direct-only", action="store_true",
                        help="Return records from the selected source category only.")
    show = modes.add_parser("show")
    show.add_argument("id")
    show.add_argument("--profile", choices=PROFILES)
    args = parser.parse_args()
    if args.mode == "search" and args.direct_only and not args.category:
        parser.error("--direct-only requires --category.")
    try:
        entries = list(records())
    except ValueError as error:
        parser.exit(1, f"{error}\n")
    if args.mode in {"check", "catalog"}:
        index = KNOWLEDGE / "CATALOG.md"
        expected = catalog(entries)
        if args.mode == "catalog":
            index.write_text(expected, encoding="utf-8")
        elif not index.is_file() or index.read_text(encoding="utf-8") != expected:
            parser.exit(1, "Regenerate knowledge/CATALOG.md with the catalog command.\n")
        print(f"Validated {len(entries)} benchmark records and catalog.")
        return
    if args.mode == "show":
        entry = next((item for item in entries if item["id"] == args.id), None)
        if not entry or not observations(entry, args.profile):
            parser.exit(1, "No matching record or profile evidence.\n")
        entry["observations"] = observations(entry, args.profile)
        if args.profile:
            entry["applications"] = [item for item in entry["applications"] if item["profile"] == args.profile]
        print(json.dumps(entry, indent=2))
        return
    terms = [term.casefold() for term in args.terms]
    matches = []
    for entry in entries:
        available = observations(entry, args.profile)
        rank, category_label = category_match(entry, args.category)
        if args.category and (not rank or (args.direct_only and rank != 3)):
            continue
        if not available or (args.chapter and entry["chapter"] != args.chapter):
            continue
        fields = [entry["title"], entry["feature"], entry["task"], entry["transfer"], *entry["tags"]]
        haystack = " ".join(fields).casefold()
        score = sum(term in haystack for term in terms)
        if score or not terms:
            latest = max(available, key=lambda observation: observation["date"])
            matches.append((rank, score, latest["date"], entry["id"], entry, latest["basis"], category_label))
    for _, _, dated, identity, entry, basis, category_label in sorted(matches, reverse=True)[:max(0, args.limit)]:
        coverage = ", ".join(profile for profile in PROFILES if observations(entry, profile))
        print(f"{entry['title']} | {basis} | {dated} | {coverage or 'text'} | knowledge/records/{identity}.json")
        if args.category:
            source = SOURCE_CATEGORIES[entry["source_site_category"]]
            print(f"  {category_label} | Source: {source}")
            use = entry["applicable_site_categories"]
            reason = use.get(args.category) or use.get("cross-category")
            if reason and category_label != "Direct source":
                print(f"  {reason}")
        print(f"  {entry['transfer']}")
    if not matches:
        print("No matching evidence for this search. Benchmark the missing pattern.")


if __name__ == "__main__":
    main()
