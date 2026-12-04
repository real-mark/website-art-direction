"""Compile a hand-coded site's public templates into preview/ or dist/."""
import argparse
import html
import json
import re
import shutil
import stat
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
TOKEN = re.compile(r"\{\{site:(?:(url):)?([A-Za-z0-9_.-]+)\}\}")
PUBLIC = {".html", ".css", ".js", ".mjs", ".svg", ".png", ".webp", ".avif",
          ".jpg", ".jpeg", ".gif", ".ico", ".woff", ".woff2", ".mp4", ".webm",
          ".vtt", ".txt", ".xml", ".webmanifest", ".pdf"}
MARKER = ".site-build-output"


def linked(path):
    info = path.lstat()
    return path.is_symlink() or bool(getattr(info, "st_file_attributes", 0)
                                     & stat.FILE_ATTRIBUTE_REPARSE_POINT)


def profile_value(profile, key):
    value = profile
    for part in key.split("."):
        if isinstance(value, list) and part.isdecimal() and int(part) < len(value):
            value = value[int(part)]
        elif isinstance(value, dict) and part in value:
            value = value[part]
        else:
            raise ValueError(f"Profile field is missing: {key}")
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Use nonempty text for profile field: {key}")
    return value


def safe_url(value):
    if any(ch.isspace() or ord(ch) < 32 for ch in value) or "\\" in value:
        raise ValueError("URL contains a space, control character or backslash.")
    parts = urlsplit(value)
    if parts.scheme == "https" and parts.hostname and not parts.username:
        return value
    if parts.scheme in {"tel", "mailto"} and parts.path and not parts.netloc:
        return value
    if not parts.scheme and not parts.netloc and not value.startswith("//"):
        return value
    raise ValueError("Use a relative URL, HTTPS, tel or mailto.")


def render(source, profile):
    def replace(match):
        kind, key = match.groups()
        value = profile_value(profile, key)
        return html.escape(safe_url(value) if kind else value, quote=True)

    result = TOKEN.sub(replace, source)
    if "{{site:" in result:
        raise ValueError("Unresolved or malformed site profile binding.")
    return result


def build(preview):
    profile = json.loads((ROOT / "site-profile.json").read_text(encoding="utf-8-sig"))
    if type(profile.get("schemaVersion")) is not int or profile["schemaVersion"] != 1:
        raise ValueError("Unsupported profile schemaVersion.")
    if profile.get("status") not in {"draft", "ready"}:
        raise ValueError("Set the profile status to draft or ready.")
    if not preview:
        if profile["status"] != "ready":
            raise ValueError("Set status to ready after review before building dist.")
        profile_value(profile, "identity.name")
    source = ROOT / "site"
    if linked(source) or not (source / "index.html").is_file():
        raise ValueError("Use an ordinary site folder with index.html.")
    target = ROOT / ("preview" if preview else "dist")
    backup = ROOT / (target.name + ".previous")
    lock = ROOT / ("." + target.name + ".build-lock")
    lock.mkdir()
    try:
        for path in (target, backup):
            if path.exists() or path.is_symlink():
                if linked(path) or not (path / MARKER).is_file() or any(path.rglob(".git")):
                    raise ValueError(f"Refuse to replace an unmanaged folder or Git checkout: {path.name}")
        if backup.exists():
            if target.exists():
                shutil.rmtree(backup)
            else:
                backup.rename(target)
        with tempfile.TemporaryDirectory(prefix=".site-stage-", dir=ROOT) as temporary:
            stage = Path(temporary) / "output"
            stage.mkdir()
            for path in sorted(source.rglob("*")):
                relative = path.relative_to(source)
                if linked(path) or any(part.startswith(".") for part in relative.parts):
                    raise ValueError(f"Move hidden or linked entries outside site/: {relative}")
                if path.is_dir():
                    continue
                if not path.is_file() or path.suffix.lower() not in PUBLIC:
                    raise ValueError(f"Move unsupported files outside site/: {relative}")
                output = stage / relative
                output.parent.mkdir(parents=True, exist_ok=True)
                if path.suffix.lower() == ".html":
                    output.write_text(render(path.read_text(encoding="utf-8-sig"), profile),
                                      encoding="utf-8", newline="\n")
                else:
                    shutil.copyfile(path, output)
            (stage / MARKER).touch()
            if target.exists():
                target.rename(backup)
            try:
                stage.rename(target)
            except OSError:
                if backup.exists() and not target.exists():
                    backup.rename(target)
                raise
            if backup.exists():
                shutil.rmtree(backup)
    finally:
        lock.rmdir()
    print(f"Built {target.name}/index.html")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", action="store_true", help="Build preview/ without changing dist/.")
    args = parser.parse_args()
    try:
        build(args.preview)
    except (OSError, ValueError, TypeError, AttributeError) as error:
        parser.exit(1, f"Build stopped: {error}\n")


if __name__ == "__main__":
    main()
