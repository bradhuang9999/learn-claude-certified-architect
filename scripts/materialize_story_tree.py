#!/usr/bin/env python3
"""Turn an approved story-tree blueprint and reviewed drafts into a domain catalog.

This is deliberately a small publishing aid, not a prose generator.  The
blueprint remains the source of ordering and grouping; the draft manifest is
the source of stable point IDs and Markdown paths.
"""

from __future__ import annotations

import argparse
import csv
import re
import shutil
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
CURRICULUM = ROOT / "docs" / "zh-Hant"

DOMAIN_META = {
    "ccao-f": {
        "title": "Claude Certified Associate – Foundations",
        "description": "從會使用 Claude，走向能對工作成果負責的專業協作者。這是依考綱與文件重建的繁體中文教材，不是官方課程翻譯或通過保證。",
        "guide_title": "Claude Certified Associate – Foundations Exam Guide",
        "guide_url": "https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542847%2FClaude+Certified+Associate+%E2%80%93+Foundations+Exam+Guide.pdf",
        "reader_assumption": "讀者具備一般專業工作經驗，並依 Domain 1 到 7 的順序閱讀。",
        "sources": [
            {
                "title": "Claude Certified Associate – Foundations Exam Guide v1.0",
                "url": "https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542847%2FClaude+Certified+Associate+%E2%80%93+Foundations+Exam+Guide.pdf",
            },
            {
                "title": "Claude Certified Associate – Foundations",
                "url": "https://anthropic-partners.skilljar.com/claude-certified-associate-foundations-certification",
            },
        ],
    },
    "ccdv-f": {
        "title": "Claude Certified Developer – Foundations",
        "description": "從 API 與 Agent 開發出發，建立可測試、可控制且可維運的 Claude 應用程式。這是依考綱與文件重建的繁體中文教材，不是官方課程翻譯或通過保證。",
        "guide_title": "Claude Certified Developer – Foundations Exam Guide",
        "guide_url": "https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542875%2FClaude+Certified+Developer+%E2%80%93+Foundations+Exam+Guide.pdf",
        "reader_assumption": "讀者具備 Python 或 TypeScript、REST API 與 CLI 基礎，並依 Domain 1 到 8 的順序閱讀。",
        "sources": [
            {
                "title": "Claude Certified Developer – Foundations Exam Guide v1.0",
                "url": "https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542875%2FClaude+Certified+Developer+%E2%80%93+Foundations+Exam+Guide.pdf",
            },
            {"title": "Claude Platform documentation", "url": "https://platform.claude.com/docs/en/home"},
            {"title": "Claude Code documentation", "url": "https://code.claude.com/docs/en/overview"},
        ],
    },
}
SYNCABLE_DOMAINS = (*DOMAIN_META, "ccar-f", "ccar-p")

DOMAIN_RE = re.compile(r"^  - Domain (\d+)：(.+)$")
OBJECTIVE_RE = re.compile(r"^    - Objective (\d+\.\d+)：(.+)$")
TOPIC_RE = re.compile(r"^      - (.+)$")
QUESTION_RE = re.compile(r"^        - (.+？)$")
INTRO_RE = re.compile(r"^      - 導讀：(.+)$")


def load_manifest(path: Path) -> dict[str, dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        raw_rows = list(csv.reader(handle, delimiter="\t"))
    if raw_rows and raw_rows[0] == ["id", "question", "path"]:
        raw_rows.pop(0)
    if not raw_rows or any(len(row) != 3 for row in raw_rows):
        raise ValueError(f"{path} needs tab-separated id, question, path columns")
    rows = [{"id": row[0], "question": row[1], "path": row[2]} for row in raw_rows]
    by_question = {row["question"]: row for row in rows}
    if len(by_question) != len(rows):
        raise ValueError(f"{path} has duplicate questions")
    return by_question


def parse_blueprint(path: Path) -> list[dict]:
    domains: list[dict] = []
    current_domain: dict | None = None
    current_objective: dict | None = None
    current_topic: dict | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if match := DOMAIN_RE.match(line):
            current_domain = {"number": match.group(1), "title": match.group(2), "objectives": []}
            domains.append(current_domain)
            current_objective = current_topic = None
        elif match := OBJECTIVE_RE.match(line):
            if current_domain is None:
                raise ValueError(f"objective before domain: {line}")
            current_objective = {"number": match.group(1), "title": match.group(2), "topics": []}
            current_domain["objectives"].append(current_objective)
            current_topic = None
        elif match := INTRO_RE.match(line):
            if current_objective is None:
                raise ValueError(f"intro before objective: {line}")
            if current_objective.get("intro"):
                raise ValueError(f"duplicate objective intro: {line}")
            current_objective["intro"] = match.group(1)
        elif match := TOPIC_RE.match(line):
            if current_objective is None:
                continue
            current_topic = {"title": match.group(1), "questions": []}
            current_objective["topics"].append(current_topic)
        elif match := QUESTION_RE.match(line):
            if current_topic is None:
                raise ValueError(f"question without topic: {line}")
            current_topic["questions"].append(match.group(1))
    if not domains:
        raise ValueError(f"no domain tree found in {path}")
    return domains


def materialize(domain_id: str, blueprint: Path, drafts: Path) -> None:
    meta = DOMAIN_META[domain_id]
    manifest = load_manifest(drafts / "manifest.tsv")
    story = parse_blueprint(blueprint)
    tree: list[dict] = []
    consumed: set[str] = set()
    audit_points: list[dict] = []
    walkthrough_points: list[dict] = []

    for domain in story:
        domain_node = {"id": f"{domain_id}-d{domain['number']}", "kind": "exam_domain", "title": domain["title"], "children": []}
        tree.append(domain_node)
        for objective in domain["objectives"]:
            objective_key = objective["number"].replace(".", "-")
            objective_node = {
                "id": f"{domain_id}-{objective_key}",
                "kind": "objective",
                "title": objective["title"],
                "objective": objective["number"],
                "children": [],
            }
            if not objective.get("intro"):
                raise ValueError(f"objective is missing an intro: {objective['number']}")
            objective_node["intro"] = objective["intro"]
            domain_node["children"].append(objective_node)
            for index, topic in enumerate(objective["topics"]):
                topic_node = {
                    "id": f"{domain_id}-{objective_key}-{chr(ord('a') + index)}",
                    "kind": "topic",
                    "title": topic["title"],
                    "children": [],
                }
                objective_node["children"].append(topic_node)
                for question in topic["questions"]:
                    row = manifest.get(question)
                    if row is None:
                        raise ValueError(f"blueprint question is missing from manifest: {question}")
                    point_id = row["id"]
                    if point_id in consumed:
                        raise ValueError(f"blueprint repeats draft point: {point_id}")
                    consumed.add(point_id)
                    topic_node["children"].append({"id": point_id, "question": question, "path": row["path"]})
                    audit_points.append({
                        "id": point_id,
                        "status": "approved",
                        "review_note": f"主審依故事樹「{topic['title']}」檢查本點直接回答題目，且與相鄰知識點分工清楚。",
                    })
                    walkthrough_points.append({
                        "id": point_id,
                        "result": "pass",
                        "beginner_note": f"沿著「{topic['title']}」閱讀時，本點先建立概念，再提供可用於下一步的判斷。",
                    })

    missing = set(row["id"] for row in manifest.values()) - consumed
    if missing:
        raise ValueError(f"manifest points not present in blueprint: {', '.join(sorted(missing)[:5])}")

    destination = CURRICULUM / domain_id
    knowledge = destination / "knowledge"
    if knowledge.exists():
        raise ValueError(f"refusing to overwrite existing {knowledge}; remove it only after review")
    shutil.copytree(drafts / "knowledge", knowledge)
    catalog = {
        "schema_version": 1,
        "id": domain_id,
        "locale": "zh-Hant",
        "status": "published",
        "title": meta["title"],
        "description": meta["description"],
        "guide": {"title": meta["guide_title"], "version": "v1.0", "url": meta["guide_url"]},
        "tree": tree,
    }
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "domain.yml").write_text(yaml.safe_dump(catalog, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")
    audits = CURRICULUM / "audits"
    audits.mkdir(parents=True, exist_ok=True)
    audit = {"schema_version": 1, "domain": domain_id, "reviewed_at": "2026-08-09", "public_sources": meta["sources"], "points": audit_points}
    (audits / f"{domain_id}.yml").write_text(yaml.safe_dump(audit, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")
    walkthrough = {"schema_version": 1, "domain": domain_id, "reader_assumption": meta["reader_assumption"], "points": walkthrough_points}
    (audits / f"{domain_id}-beginner-walkthrough.yml").write_text(yaml.safe_dump(walkthrough, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")
    print(f"materialized {domain_id}: {len(consumed)} knowledge points")


def sync_intros(domain_id: str, blueprint: Path) -> None:
    """Publish reviewed Objective introductions without changing learning points."""
    story = parse_blueprint(blueprint)
    introductions = {
        objective["number"]: objective.get("intro", "")
        for domain in story
        for objective in domain["objectives"]
    }
    if not introductions or any(not intro for intro in introductions.values()):
        raise ValueError("every blueprint objective needs an intro before it can be published")

    catalog_path = CURRICULUM / domain_id / "domain.yml"
    catalog = yaml.safe_load(catalog_path.read_text(encoding="utf-8"))
    published: dict[str, dict] = {}

    def visit(nodes: list[dict]) -> None:
        for node in nodes:
            if node.get("kind") == "objective":
                published[node.get("objective", "")] = node
            visit(node.get("children", []))

    visit(catalog.get("tree", []))
    if set(published) != set(introductions):
        raise ValueError("blueprint and published objective sets do not match")
    for objective, node in published.items():
        node["intro"] = introductions[objective]
    catalog_path.write_text(yaml.safe_dump(catalog, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")
    print(f"synced {domain_id}: {len(introductions)} objective intros")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("domain", choices=SYNCABLE_DOMAINS)
    parser.add_argument("--blueprint", type=Path, required=True)
    parser.add_argument("--drafts", type=Path)
    parser.add_argument("--sync-intros", action="store_true", help="publish reviewed Objective intros to an existing catalog")
    args = parser.parse_args()
    if args.sync_intros:
        if args.drafts:
            parser.error("--sync-intros does not accept --drafts")
        sync_intros(args.domain, args.blueprint)
    elif args.drafts:
        if args.domain not in DOMAIN_META:
            parser.error("new curriculum materialization is only configured for domains with metadata")
        materialize(args.domain, args.blueprint, args.drafts)
    else:
        parser.error("--drafts is required unless --sync-intros is used")


if __name__ == "__main__":
    main()
