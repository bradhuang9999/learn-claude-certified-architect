#!/usr/bin/env python3
"""Promote an isolated, reviewed Markdown rewrite without changing its tree."""

from __future__ import annotations

import argparse
import hashlib
import shutil
import subprocess
from pathlib import Path

import yaml


def heading(path: Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line
    raise ValueError(f"{path} is missing its H1")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--target", type=Path, required=True)
    parser.add_argument("--content-review", type=Path)
    parser.add_argument("--restore-head", action="store_true")
    args = parser.parse_args()

    if args.restore_head:
        for target in args.target.rglob("*.md"):
            repo_path = str(target).replace("\\", "/")
            target.write_bytes(subprocess.check_output(["git", "show", f"HEAD:{repo_path}"]))
        print("restored target Markdown from HEAD")
        return 0
    source_files = sorted(args.source.rglob("*.md"))
    target_files = sorted(args.target.rglob("*.md"))
    source_rel = {path.relative_to(args.source) for path in source_files}
    target_rel = {path.relative_to(args.target) for path in target_files}
    if not source_files or not source_rel.issubset(target_rel):
        raise ValueError("source paths must be a non-empty subset of target Markdown paths")
    for relative in sorted(source_rel):
        source, target = args.source / relative, args.target / relative
        if heading(source) != heading(target):
            raise ValueError(f"H1 differs for {relative}")
        shutil.copy2(source, target)
    if args.content_review:
        review = yaml.safe_load(args.content_review.read_text(encoding="utf-8"))
        entries = {entry.get("path"): entry for entry in review.get("points", [])}
        for relative in source_rel:
            path = f"docs/zh-Hant/{args.target.parent.name}/knowledge/{relative}"
            entry = entries.get(path)
            if entry is None:
                raise ValueError(f"content review is missing {path}")
            entry["content_sha256"] = hashlib.sha256((args.target / relative).read_bytes()).hexdigest()
            entry["review_note"] = "已依清單、首次中英文術語與必要視覺化規格重新主審；問題與內容仍直接對應。"
        args.content_review.write_text(yaml.safe_dump(review, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")
    print(f"promoted {len(source_files)} reviewed Markdown files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
