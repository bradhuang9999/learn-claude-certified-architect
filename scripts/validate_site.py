#!/usr/bin/env python3
"""Validate the static learning site and its BOOK.md content contract."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
EXPECTED_COUNTS = {
    "第一冊": 6,
    "第二冊": 25,
    "第三冊": 32,
}


def parse_book() -> tuple[dict[str, list[Path]], list[Path]]:
    book = (DOCS / "BOOK.md").read_text(encoding="utf-8")
    sections = {name: [] for name in EXPECTED_COUNTS}
    resources: list[Path] = []
    current = ""

    for line in book.splitlines():
        heading = re.match(r"^##\s+(.+)$", line)
        if heading:
            title = heading.group(1)
            current = next((name for name in EXPECTED_COUNTS if name in title), "")
            if "附錄" in title:
                current = "附錄"
            continue
        link = re.match(r"^\d+\.\s+\[[^\]]+\]\(([^)#]+\.md)", line)
        if not link or not current:
            continue
        path = DOCS / link.group(1)
        if current == "附錄":
            resources.append(path)
        elif path.name.lower() != "readme.md":
            sections[current].append(path)
    return sections, resources


def validate_source() -> list[str]:
    errors: list[str] = []
    required = [
        ROOT / "index.html",
        ROOT / "assets" / "styles.css",
        ROOT / "assets" / "app.js",
        DOCS / "BOOK.md",
        DOCS / "GLOSSARY.md",
    ]
    for path in required:
        if not path.is_file():
            errors.append(f"missing required file: {path.relative_to(ROOT)}")

    sections, resources = parse_book()
    for name, expected in EXPECTED_COUNTS.items():
        actual = len(sections[name])
        if actual != expected:
            errors.append(f"{name}: expected {expected} chapters, found {actual}")
    if len(resources) != 3:
        errors.append(f"appendices: expected 3, found {len(resources)}")

    for path in [*sum(sections.values(), []), *resources]:
        if not path.is_file():
            errors.append(f"BOOK.md target missing: {path.relative_to(ROOT)}")

    book = (DOCS / "BOOK.md").read_text(encoding="utf-8")
    for target in re.findall(r"\[[^\]]+\]\(([^)#]+\.md)", book):
        path = DOCS / target
        if not path.is_file():
            errors.append(f"BOOK.md target missing: {path.relative_to(ROOT)}")

    index = (ROOT / "index.html").read_text(encoding="utf-8")
    for marker in ('id="main-content"', 'id="overlay-root"', 'assets/app.js'):
        if marker not in index:
            errors.append(f"index.html missing marker: {marker}")

    app = (ROOT / "assets" / "app.js").read_text(encoding="utf-8")
    for marker in (
        "anthropicCertifiedLearningV1",
        "#/stage/",
        "#/read/",
        "parseBook",
        "renderMarkdown",
        "buildSearchIndex",
        "parseGlossary",
    ):
        if marker not in app:
            errors.append(f"app.js missing contract: {marker}")

    return errors


def validate_dist(dist: Path) -> list[str]:
    errors: list[str] = []
    for relative in ("index.html", "assets/styles.css", "assets/app.js", "docs/BOOK.md"):
        if not (dist / relative).is_file():
            errors.append(f"distribution missing: {relative}")
    if (dist / "ref").exists():
        errors.append("distribution must not contain ref/")
    if any(dist.rglob("*.pdf")):
        errors.append("distribution must not contain PDF files")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dist", type=Path, help="also validate a packaged static directory")
    args = parser.parse_args()

    errors = validate_source()
    if args.dist:
        errors.extend(validate_dist(args.dist.resolve()))

    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1

    sections, resources = parse_book()
    counts = ", ".join(f"{name}={len(items)}" for name, items in sections.items())
    print(f"PASS: static site contract ({counts}, appendices={len(resources)})")
    if args.dist:
        print(f"PASS: deployable package {args.dist.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
