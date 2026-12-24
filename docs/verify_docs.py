"""Check local Markdown targets and CITATION.cff from the repository root."""

import argparse
import hashlib
import json
import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

import jsonschema
import yaml

# https://raw.githubusercontent.com/citation-file-format/citation-file-format/1.2.0/schema.json
SCHEMA_SHA256 = "0b8d22140da702d766df318dcff3a91af2f39521298dcf36d76315fd99cc169b"


class Document(HTMLParser):
    def __init__(self, path: Path) -> None:
        super().__init__()
        self.links: list[str] = []
        self.anchors: set[str] = set()
        self.heading: list[str] | None = None
        # Keep raw HTML for parsing only. Never display or execute it.
        self.feed(
            subprocess.check_output(
                [
                    "cmark-gfm",
                    "--unsafe",
                    "-e",
                    "table",
                    "-e",
                    "strikethrough",
                    str(path),
                ],
                encoding="utf-8",
            )
        )
        self.close()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for key, value in attrs:
            if not value:
                continue
            if key in ("href", "src", "poster"):
                self.links.append(value)
            elif key == "id" or (tag == "a" and key == "name"):
                self.anchors.add(value)
        if re.fullmatch("h[1-6]", tag):
            self.heading = []

    def handle_data(self, data: str) -> None:
        if self.heading is not None:
            self.heading.append(data)

    def handle_endtag(self, tag: str) -> None:
        if self.heading is not None and re.fullmatch("h[1-6]", tag):
            text = "".join(self.heading).strip().lower()
            base = re.sub(r"[^\w -]", "", text).replace(" ", "-")
            slug = base
            suffix = 0
            while slug in self.anchors:
                suffix += 1
                slug = f"{base}-{suffix}"
            self.anchors.add(slug)
            self.heading = None


def broken_links(root: Path) -> list[str]:
    files = (
        subprocess.check_output(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            cwd=root,
        )
        .decode()
        .split("\0")
    )
    docs = {
        root / f: Document(root / f)
        for f in files
        if f.lower().endswith((".md", ".markdown")) and (root / f).is_file()
    }
    errors = []
    for source, doc in docs.items():
        for link in doc.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            path = unquote(url.path)
            base = root if path.startswith("/") else source.parent
            target = (base / path.lstrip("/")).resolve() if path else source
            if not target.is_relative_to(root) or not target.exists():
                errors.append(f"{source.relative_to(root)}: missing target {link}")
            elif (
                url.fragment
                and target in docs
                and unquote(url.fragment) not in docs[target].anchors
            ):
                errors.append(f"{source.relative_to(root)}: missing anchor {link}")
    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("schema", type=Path, help="local copy of the CFF 1.2.0 schema")
    schema = parser.parse_args().schema.read_bytes()
    if hashlib.sha256(schema).hexdigest() != SCHEMA_SHA256:
        raise SystemExit("Unexpected CFF schema checksum")
    errors = broken_links(Path.cwd())
    try:
        citation = yaml.safe_load(Path("CITATION.cff").read_text(encoding="utf-8"))
        jsonschema.validate(
            citation, json.loads(schema), format_checker=jsonschema.FormatChecker()
        )
    except jsonschema.ValidationError as exc:
        errors.append(f"CITATION.cff {exc.json_path}: {exc.message[:240]}")
    except yaml.YAMLError as exc:
        errors.append(f"CITATION.cff: {exc}")
    if errors:
        raise SystemExit("\n".join(errors))
    print("Local Markdown links and CITATION.cff passed.")


if __name__ == "__main__":
    main()
