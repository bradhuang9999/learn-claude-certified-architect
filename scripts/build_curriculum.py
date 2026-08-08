#!/usr/bin/env python3
"""Validate domain catalogs and compile the browser curriculum index."""

from __future__ import annotations

import argparse
import copy
import json
import re
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
CURRICULUM = ROOT / "docs" / "zh-Hant"
MANIFEST = CURRICULUM / "curriculum.yml"
OUTPUT = CURRICULUM / "curriculum.json"


def load_yaml(path: Path) -> dict:
    value = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.relative_to(ROOT)} must contain a YAML mapping")
    return value


def h1(path: Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    raise ValueError(f"{path.relative_to(ROOT)} has no H1 question")


def flatten(nodes: list[dict], domain_dir: Path, seen: set[str], errors: list[str], objective_ids: list[str]) -> list[dict]:
    output: list[dict] = []
    for node in nodes:
        node_id = node.get("id")
        if not isinstance(node_id, str) or not node_id:
            errors.append("tree node is missing a stable id")
            continue
        if node_id in seen:
            errors.append(f"duplicate id: {node_id}")
        seen.add(node_id)
        if node.get("kind") == "objective":
            objective = node.get("objective")
            if not isinstance(objective, str):
                errors.append(f"{node_id}: objective node needs objective")
            else:
                objective_ids.append(objective)
        children = node.get("children", [])
        if not isinstance(children, list):
            errors.append(f"{node_id}: children must be a list")
            continue
        if "path" in node:
            relative = Path(str(node["path"]))
            target = (domain_dir / relative).resolve()
            if domain_dir.resolve() not in target.parents or not target.is_file():
                errors.append(f"{node_id}: missing or unsafe path {relative}")
            else:
                actual_h1 = h1(target)
                if actual_h1 != node.get("question"):
                    errors.append(f"{node_id}: catalog question does not match {relative} H1")
            if children:
                errors.append(f"{node_id}: knowledge point cannot also have children")
        elif not children:
            errors.append(f"{node_id}: non-knowledge node has no children")
        output.append(node)
        flatten(children, domain_dir, seen, errors, objective_ids)
    return output


def build() -> tuple[dict, list[str]]:
    errors: list[str] = []
    manifest = load_yaml(MANIFEST)
    if manifest.get("schema_version") != 1:
        errors.append("curriculum.yml: unsupported schema_version")
    catalogs = []
    domain_ids: set[str] = set()
    for item in manifest.get("domains", []):
        domain_id = item.get("id")
        catalog_path = CURRICULUM / str(item.get("path", ""))
        if not isinstance(domain_id, str) or domain_id in domain_ids:
            errors.append(f"invalid or duplicate manifest domain id: {domain_id}")
            continue
        domain_ids.add(domain_id)
        if not catalog_path.is_file():
            errors.append(f"missing domain catalog: {catalog_path.relative_to(ROOT)}")
            continue
        catalog = load_yaml(catalog_path)
        if catalog.get("id") != domain_id:
            errors.append(f"{catalog_path.relative_to(ROOT)}: id does not match manifest")
        if catalog.get("locale") != "zh-Hant":
            errors.append(f"{domain_id}: expected zh-Hant locale")
        if catalog.get("status") not in {"published", "planned"}:
            errors.append(f"{domain_id}: invalid status")
        tree = catalog.get("tree")
        if not isinstance(tree, list):
            errors.append(f"{domain_id}: tree must be a list")
            tree = []
        seen: set[str] = set()
        objectives: list[str] = []
        flatten(tree, catalog_path.parent, seen, errors, objectives)
        if catalog.get("status") == "planned" and tree:
            errors.append(f"{domain_id}: planned domain must have an empty tree")
        if domain_id == "ccar-f" and len(objectives) != 30:
            errors.append(f"ccar-f: expected 30 objectives, found {len(objectives)}")
        if domain_id == "ccar-p" and len(objectives) != 37:
            errors.append(f"ccar-p: expected 37 objectives, found {len(objectives)}")
        catalogs.append(catalog)
    published = [catalog for catalog in catalogs if catalog.get("status") == "published"]
    data = {
        "schema_version": 1,
        "default_locale": "zh-Hant",
        "domains": [catalog_for_browser(catalog, CURRICULUM / catalog["id"]) for catalog in published],
    }
    return data, errors


def markdown_to_text(markdown: str) -> str:
    text = markdown
    text = re.sub(r"```[\s\S]*?```", " ", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"^#{1,6}\s+", "", text, flags=re.M)
    return re.sub(r"\s+", " ", text).strip()


def catalog_for_browser(catalog: dict, domain_dir: Path) -> dict:
    output = copy.deepcopy(catalog)

    def visit(nodes: list[dict]) -> None:
        for node in nodes:
            if "path" in node:
                node["search_text"] = markdown_to_text((domain_dir / node["path"]).read_text(encoding="utf-8"))
            visit(node.get("children", []))

    visit(output["tree"])
    return output


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="fail if curriculum.json is not current")
    args = parser.parse_args()
    try:
        data, errors = build()
    except (OSError, ValueError, yaml.YAMLError) as error:
        print(f"FAIL: {error}")
        return 1
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    rendered = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding="utf-8") != rendered:
            print("FAIL: docs/zh-Hant/curriculum.json is not generated from current YAML/Markdown")
            return 1
    else:
        OUTPUT.write_text(rendered, encoding="utf-8")
    points = sum(1 for domain in data["domains"] for _ in walk_points(domain["tree"]))
    print(f"PASS: curriculum ({len(data['domains'])} published domains, {points} knowledge points)")
    return 0


def walk_points(nodes: list[dict]):
    for node in nodes:
        if "path" in node:
            yield node
        yield from walk_points(node.get("children", []))


if __name__ == "__main__":
    sys.exit(main())
