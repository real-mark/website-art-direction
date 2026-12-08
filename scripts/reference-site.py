"""Build a compact brief and an offline reference site from curated records."""
import argparse
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE = ROOT / "knowledge"

def render():
    cards = json.loads((KNOWLEDGE / "reference-picks.json").read_text(encoding="utf-8"))
    if len({card["id"] for card in cards}) != len(cards):
        raise ValueError("Use one reference card per ID.")
    brief = ["# Website reference brief", "", "Apply core patterns when their feature exists. Select optional patterns by visitor task.", ""]
    markup = []
    for card in cards:
        record = json.loads((KNOWLEDGE / "records" / (card["record"] + ".json")).read_text(encoding="utf-8"))
        if card["status"] not in {"core", "optional"}:
            raise ValueError("Use core or optional.")
        title = card["title"]
        status = card["status"]
        transfer = record["transfer"]
        summary = transfer.split(". ", 1)[0].rstrip(".") + "."
        check = record["acceptance"]
        source = record["source_url"]
        evidence = ", ".join(sorted({item["basis"] for item in record["observations"]}))
        examples = []
        for example in card.get("examples", []):
            path = Path(example["path"])
            if path.name != str(path) or not (KNOWLEDGE / path).is_file():
                raise ValueError(f"Example asset missing or invalid: {path}")
            width, height = example["width"], example["height"]
            if any(type(value) is not int or value <= 0 for value in (width, height)):
                raise ValueError(f"Example needs positive image dimensions: {path}")
            examples.append(
                f'<figure class="pattern-example" lang="en" dir="ltr">'
                f'<img src="{escape(path.name, quote=True)}" width="{width}" height="{height}" '
                f'loading="lazy" decoding="async" alt="">'
                f'<figcaption>{escape(example["caption"])}</figcaption></figure>'
            )
        attribution = (
            '<p>The Address Restaurant · Chromium viewport evidence</p>'
            if card.get("local_application")
            else f'<p>{escape(evidence)} · <a href="{escape(source, quote=True)}">Original reference</a></p>'
        )
        brief.append(f"- **{title} ({status}, {card['topic']})**. {transfer} Record: `{record['id']}`.")
        markup.append(
            f'<article class="pattern-card" lang="en" dir="ltr" id="pattern-{escape(card["id"])}" data-topic="{escape(card["topic"])}">'
            f'<p class="kicker">{escape(status)} / {escape(card["topic"])}</p>'
            f'<h3>{escape(title)}</h3><p>{escape(summary)}</p>'
            f'<button type="button" data-pattern-detail aria-haspopup="dialog">Acceptance and evidence &rarr;</button>'
            f'<template><p>{escape(transfer)}</p><p>{escape(check)}</p>'
            f'{attribution}{"".join(examples)}'
            f'<code>{escape(record["id"])}</code></template></article>'
        )
    template = (KNOWLEDGE / "reference-template.html").read_text(encoding="utf-8")
    return {"REFERENCE.md": "\n".join(brief) + "\n", "reference.html": template.replace("<!-- REFERENCE CARDS -->", "\n".join(markup))}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for name, content in render().items():
        target = KNOWLEDGE / name
        if args.check:
            if not target.exists() or target.read_text(encoding="utf-8") != content:
                parser.exit(1, f"Refresh {name} with scripts/reference-site.py.\n")
        else:
            target.write_text(content, encoding="utf-8", newline="\n")
    print("Reference brief and website are current.")

if __name__ == "__main__":
    main()
