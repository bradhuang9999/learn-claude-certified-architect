#!/usr/bin/env python3
"""Validate the generated knowledge-point curriculum and static website contract."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


def validate_source() -> list[str]:
    required = [
        ROOT / "index.html",
        ROOT / "assets" / "styles.css",
        ROOT / "assets" / "app.js",
        ROOT / "docs" / "zh-Hant" / "curriculum.yml",
        ROOT / "docs" / "zh-Hant" / "curriculum.json",
        ROOT / "docs" / "zh-Hant" / "GLOSSARY.md",
    ]
    errors = [f"missing required file: {path.relative_to(ROOT)}" for path in required if not path.is_file()]
    result = subprocess.run([sys.executable, "scripts/build_curriculum.py", "--check"], cwd=ROOT, capture_output=True, text=True)
    if result.returncode:
        errors.extend(line.removeprefix("FAIL: ") for line in result.stdout.splitlines() if line)
    try:
        index = json.loads((ROOT / "docs" / "zh-Hant" / "curriculum.json").read_text(encoding="utf-8"))
        ids = {item.get("id") for item in index.get("domains", [])}
        manifest = yaml.safe_load((ROOT / "docs" / "zh-Hant" / "curriculum.yml").read_text(encoding="utf-8"))
        expected = set()
        for item in manifest.get("domains", []):
            catalog_path = ROOT / "docs" / "zh-Hant" / item["path"]
            catalog = yaml.safe_load(catalog_path.read_text(encoding="utf-8"))
            if catalog.get("status") == "published":
                expected.add(item["id"])
        if ids != expected:
            errors.append(f"published domain ids must match curriculum manifest; found {sorted(ids)}, expected {sorted(expected)}")
    except (OSError, json.JSONDecodeError) as error:
        errors.append(f"invalid curriculum.json: {error}")
    app = (ROOT / "assets" / "app.js").read_text(encoding="utf-8") if (ROOT / "assets" / "app.js").is_file() else ""
    for marker in ("curriculum.json", "knowledge-point", "toggle-mastered", "openSearch", "renderGlossary"):
        if marker not in app:
            errors.append(f"app.js missing knowledge curriculum contract: {marker}")
    return errors


def validate_dist(dist: Path) -> list[str]:
    errors = []
    for relative in ("index.html", "assets/styles.css", "assets/app.js", "docs/zh-Hant/curriculum.json"):
        if not (dist / relative).is_file():
            errors.append(f"distribution missing: {relative}")
    for forbidden in ("epub", "scripts/build_listening_epub.py", "docs/BOOK.md"):
        if (dist / forbidden).exists():
            errors.append(f"distribution contains removed legacy artifact: {forbidden}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dist", type=Path)
    args = parser.parse_args()
    errors = validate_source()
    if args.dist:
        errors.extend(validate_dist(args.dist.resolve()))
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    index = json.loads((ROOT / "docs" / "zh-Hant" / "curriculum.json").read_text(encoding="utf-8"))
    print(f"PASS: knowledge curriculum ({len(index['domains'])} published domains)")
    if args.dist:
        print(f"PASS: deployable package {args.dist.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
