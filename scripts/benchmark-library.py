"""Search and validate the website benchmark knowledge library."""

import argparse
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import urlsplit


RECORDS = Path(__file__).resolve().parents[1] / "knowledge" / "records"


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
            identity = key(record)
            if identity in known:
                raise ValueError(f"Update existing record {known[identity]}.")
            known[identity] = record["id"]
            if not record["observations"]:
                raise ValueError("Add evidence.")
            for observation in record["observations"]:
                date.fromisoformat(observation["date"])
                basis = observation["basis"]
                if basis not in {"live-interaction", "rendered", "page-text"}:
                    raise ValueError("Specify the evidence basis.")
                for field in ("result", "limits"):
                    if not isinstance(observation[field], str) or not observation[field].strip():
                        raise ValueError(f"Record the observation {field}.")
                if basis != "page-text":
                    viewport = observation["viewport"]
                    if not (len(viewport) == 2 and all(type(n) is int and n > 0 for n in viewport)
                            and observation["browser"]):
                        raise ValueError("Record the verified viewport and browser.")
                if basis == "live-interaction" and not observation["actions"]:
                    raise ValueError("Record the actions used for live interaction evidence.")
            for application in record["applications"]:
                date.fromisoformat(application["date"])
                if application["status"] not in {"passed", "failed", "unverified"}:
                    raise ValueError("Record the application status.")
                if not application["context"] or not application["result"]:
                    raise ValueError("Record the application context and result.")
            yield record
        except (KeyError, TypeError, ValueError) as error:
            raise ValueError(f"{path.name}: {error}") from error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("check")
    search = modes.add_parser("search")
    search.add_argument("terms", nargs="+")
    search.add_argument("--limit", type=int, default=6)
    args = parser.parse_args()
    try:
        entries = list(records())
    except ValueError as error:
        parser.exit(1, f"{error}\n")
    if args.mode == "check":
        print(f"Validated {len(entries)} benchmark records.")
        return
    terms = [term.casefold() for term in args.terms]
    matches = []
    for entry in entries:
        fields = [entry["title"], entry["feature"], entry["task"], entry["transfer"], *entry["tags"]]
        haystack = " ".join(fields).casefold()
        score = sum(term in haystack for term in terms)
        if score:
            latest = max(entry["observations"], key=lambda observation: observation["date"])
            matches.append((score, latest["date"], entry["id"], entry, latest["basis"]))
    for _, dated, identity, entry, basis in sorted(matches, reverse=True)[:max(0, args.limit)]:
        print(f"{entry['title']} | {basis} | {dated} | knowledge/records/{identity}.json")
        print(f"  {entry['transfer']}")
    if not matches:
        print("No matching records. Benchmark the missing pattern.")


if __name__ == "__main__":
    main()
