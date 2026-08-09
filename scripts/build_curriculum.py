#!/usr/bin/env python3
"""Validate domain catalogs and compile the browser curriculum index."""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
CURRICULUM = ROOT / "docs" / "zh-Hant"
MANIFEST = CURRICULUM / "curriculum.yml"
OUTPUT = CURRICULUM / "curriculum.json"
AUDITS = CURRICULUM / "audits"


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


def answer_text(path: Path) -> str:
    """Return the answer body, without the question H1, for quality checks."""
    lines = path.read_text(encoding="utf-8").splitlines()
    for index, line in enumerate(lines):
        if line.startswith("# "):
            return "\n".join(lines[index + 1 :]).strip()
    raise ValueError(f"{path.relative_to(ROOT)} has no H1 question")


def normalized_answer(markdown: str) -> str:
    """Normalise enough to catch accidental copied answers, not conceptual overlap."""
    text = markdown_to_text(markdown).lower()
    return re.sub(r"[\s\W_]+", "", text, flags=re.UNICODE)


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


def points_in(nodes: list[dict]) -> list[dict]:
    output: list[dict] = []
    for node in nodes:
        if "path" in node:
            output.append(node)
        output.extend(points_in(node.get("children", [])))
    return output


def validate_quality_audit(domain_id: str, catalog: dict, domain_dir: Path, errors: list[str]) -> None:
    """Require an explicit, per-point editorial approval for every published domain."""
    audit_path = AUDITS / f"{domain_id}.yml"
    if not audit_path.is_file():
        errors.append(f"{domain_id}: missing per-point quality audit {audit_path.relative_to(ROOT)}")
        return
    audit = load_yaml(audit_path)
    if audit.get("schema_version") != 1 or audit.get("domain") != domain_id:
        errors.append(f"{audit_path.relative_to(ROOT)}: invalid schema_version or domain")
    reviewed_at = audit.get("reviewed_at")
    if not isinstance(reviewed_at, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", reviewed_at):
        errors.append(f"{audit_path.relative_to(ROOT)}: reviewed_at must be YYYY-MM-DD")
    sources = audit.get("public_sources")
    if not isinstance(sources, list) or not sources or not all(isinstance(source, dict) and isinstance(source.get("url"), str) and source["url"].startswith("https://") for source in sources):
        errors.append(f"{audit_path.relative_to(ROOT)}: public_sources must contain at least one HTTPS public source")
    entries = audit.get("points")
    if not isinstance(entries, list):
        errors.append(f"{audit_path.relative_to(ROOT)}: points must be a list")
        return
    point_ids = {point["id"] for point in points_in(catalog["tree"])}
    approved: dict[str, dict] = {}
    for entry in entries:
        if not isinstance(entry, dict) or not isinstance(entry.get("id"), str):
            errors.append(f"{audit_path.relative_to(ROOT)}: invalid audit point entry")
            continue
        point_id = entry["id"]
        if point_id in approved:
            errors.append(f"{audit_path.relative_to(ROOT)}: duplicate audit id {point_id}")
        approved[point_id] = entry
        if entry.get("status") != "approved":
            errors.append(f"{audit_path.relative_to(ROOT)}: {point_id} is not approved")
        note = entry.get("review_note")
        if not isinstance(note, str) or len(note.strip()) < 12:
            errors.append(f"{audit_path.relative_to(ROOT)}: {point_id} needs a substantive review_note")
    if point_ids != set(approved):
        errors.append(f"{audit_path.relative_to(ROOT)}: audit ids must exactly match current knowledge points")


def validate_beginner_walkthrough(domain_id: str, catalog: dict, errors: list[str]) -> None:
    """Require a persisted sequential-read audit for every published domain."""
    walkthrough_path = AUDITS / f"{domain_id}-beginner-walkthrough.yml"
    if not walkthrough_path.is_file():
        errors.append(f"{domain_id}: missing beginner walkthrough {walkthrough_path.relative_to(ROOT)}")
        return
    walkthrough = load_yaml(walkthrough_path)
    if walkthrough.get("schema_version") != 1 or walkthrough.get("domain") != domain_id:
        errors.append(f"{walkthrough_path.relative_to(ROOT)}: invalid schema_version or domain")
    entries = walkthrough.get("points")
    if not isinstance(entries, list):
        errors.append(f"{walkthrough_path.relative_to(ROOT)}: points must be a list")
        return
    point_ids = {point["id"] for point in points_in(catalog["tree"])}
    reviewed: set[str] = set()
    result_keys = ("verdict", "result", "status")
    note_keys = ("beginner_note", "note", "walkthrough_note")
    for entry in entries:
        if not isinstance(entry, dict) or not isinstance(entry.get("id"), str):
            errors.append(f"{walkthrough_path.relative_to(ROOT)}: invalid walkthrough point entry")
            continue
        point_id = entry["id"]
        if point_id in reviewed:
            errors.append(f"{walkthrough_path.relative_to(ROOT)}: duplicate walkthrough id {point_id}")
        reviewed.add(point_id)
        result = next((entry[key] for key in result_keys if key in entry), None)
        if result not in {"pass", "passed"}:
            errors.append(f"{walkthrough_path.relative_to(ROOT)}: {point_id} is not passed")
        note = next((entry[key] for key in note_keys if key in entry), None)
        if not isinstance(note, str) or len(note.strip()) < 12:
            errors.append(f"{walkthrough_path.relative_to(ROOT)}: {point_id} needs a substantive walkthrough note")
    if point_ids != reviewed:
        errors.append(f"{walkthrough_path.relative_to(ROOT)}: walkthrough ids must exactly match current knowledge points")


def validate_content_review(domain_id: str, catalog: dict, domain_dir: Path, errors: list[str]) -> None:
    """Pin a manual post-rewrite review to the exact Markdown that was reviewed."""
    if domain_id not in {"ccao-f", "ccdv-f"}:
        return
    review_path = AUDITS / f"{domain_id}-content-review.yml"
    if not review_path.is_file():
        errors.append(f"{domain_id}: missing post-rewrite content review {review_path.relative_to(ROOT)}")
        return
    review = load_yaml(review_path)
    if review.get("schema_version") != 1 or review.get("domain") != domain_id:
        errors.append(f"{review_path.relative_to(ROOT)}: invalid schema_version or domain")
        return
    entries = review.get("points")
    if not isinstance(entries, list):
        errors.append(f"{review_path.relative_to(ROOT)}: points must be a list")
        return
    expected: dict[str, Path] = {}
    for point in points_in(catalog["tree"]):
        relative = str(point["path"])
        expected[f"docs/zh-Hant/{domain_id}/{relative}"] = domain_dir / relative
    reviewed: dict[str, dict] = {}
    for entry in entries:
        if not isinstance(entry, dict) or not isinstance(entry.get("path"), str):
            errors.append(f"{review_path.relative_to(ROOT)}: invalid review point entry")
            continue
        path = entry["path"]
        if path in reviewed:
            errors.append(f"{review_path.relative_to(ROOT)}: duplicate review path {path}")
        reviewed[path] = entry
        if entry.get("result", entry.get("status")) not in {"pass", "passed"}:
            errors.append(f"{review_path.relative_to(ROOT)}: {path} is not passed")
        note = entry.get("review_note", entry.get("reason"))
        if not isinstance(note, str) or len(note.strip()) < 12:
            errors.append(f"{review_path.relative_to(ROOT)}: {path} needs a substantive review note")
        digest = entry.get("content_sha256")
        target = expected.get(path)
        if target is not None:
            actual = hashlib.sha256(target.read_bytes()).hexdigest()
            if digest != actual:
                errors.append(f"{review_path.relative_to(ROOT)}: {path} content hash no longer matches reviewed Markdown")
    if set(reviewed) != set(expected):
        errors.append(f"{review_path.relative_to(ROOT)}: review paths must exactly match current knowledge points")


def validate_point_quality(domain_id: str, catalog: dict, domain_dir: Path, errors: list[str]) -> None:
    """Catch objective-breaking mechanical regressions before editorial review."""
    answers: dict[str, list[str]] = {}
    questions: dict[str, list[str]] = {}
    banned = ("課程介紹", "本單元完成標準", "學習成果", "章末摘要")
    for point in points_in(catalog["tree"]):
        point_id, question = point["id"], str(point.get("question", ""))
        if any(term in question for term in banned):
            errors.append(f"{domain_id}: {point_id} has a legacy navigation question")
        if question.startswith(".") or re.search(r"[A-Za-z0-9]是什麼", question):
            errors.append(f"{domain_id}: {point_id} has malformed question spacing or punctuation")
        questions.setdefault(question, []).append(point_id)
        path = domain_dir / point["path"]
        answer = answer_text(path)
        if len(markdown_to_text(answer)) < 100:
            errors.append(f"{domain_id}: {point_id} answer is under 100 characters")
        normalized = normalized_answer(answer)
        if normalized:
            answers.setdefault(normalized, []).append(point_id)
    for question, ids in questions.items():
        if len(ids) > 1:
            errors.append(f"{domain_id}: duplicate question {question!r}: {', '.join(ids)}")
    for ids in answers.values():
        if len(ids) > 1:
            errors.append(f"{domain_id}: duplicate answer body: {', '.join(ids)}")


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
        if domain_id == "ccao-f" and len(objectives) != 30:
            errors.append(f"ccao-f: expected 30 objectives, found {len(objectives)}")
        if domain_id == "ccdv-f" and len(objectives) != 25:
            errors.append(f"ccdv-f: expected 25 objectives, found {len(objectives)}")
        if catalog.get("status") == "published":
            validate_point_quality(domain_id, catalog, catalog_path.parent, errors)
            validate_quality_audit(domain_id, catalog, catalog_path.parent, errors)
            validate_beginner_walkthrough(domain_id, catalog, errors)
            validate_content_review(domain_id, catalog, catalog_path.parent, errors)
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
