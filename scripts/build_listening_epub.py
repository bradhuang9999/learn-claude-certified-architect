#!/usr/bin/env python3
"""Build a narration-first Markdown manuscript and EPUB from the web lessons."""

from __future__ import annotations

import argparse
import re
import subprocess
import zipfile
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "epub"
MANUSCRIPT = OUTPUT_DIR / "claude-architect-listening-edition.md"
EPUB = OUTPUT_DIR / "claude-architect-listening-edition.epub"
CSS = OUTPUT_DIR / "listening.css"


@dataclass(frozen=True)
class Chapter:
    title: str
    source: str
    introduction: str


PARTS: tuple[tuple[str, str, tuple[Chapter, ...]], ...] = (
    (
        "第一部",
        "Basic 基礎準備",
        (
            Chapter(
                "AI Fluency：有效與 AI 協作",
                "docs/BASIC/01-ai-fluency.md",
                "先建立與生成式 AI 合作時最基本的判斷框架，避免只會輸入問題，卻無法評估結果。",
            ),
            Chapter(
                "Claude 101：認識 Claude",
                "docs/BASIC/02-claude-101.md",
                "認識 Claude 的主要使用方式、能力邊界，以及開始後續架構課程前必須具備的共同語言。",
            ),
            Chapter(
                "AI 的能力、限制與風險",
                "docs/BASIC/03-ai-capabilities-limitations.md",
                "理解模型擅長什麼、不擅長什麼，並建立驗證、隱私與風險意識。",
            ),
            Chapter(
                "使用 Claude API 建構應用",
                "docs/BASIC/04-building-with-claude-api.md",
                "依照官方 API 課程順序，建立從請求、評估、工具使用、RAG、MCP 到代理系統的全貌。",
            ),
            Chapter(
                "Claude Code 實戰基礎",
                "docs/BASIC/05-claude-code-in-action.md",
                "把既有的 Claude Code 使用經驗整理成可重複、可驗證的工程工作流程。",
            ),
            Chapter(
                "Model Context Protocol 入門",
                "docs/BASIC/06-introduction-to-mcp.md",
                "理解 MCP 的角色、核心 primitives，以及 client 和 server 如何合作。",
            ),
        ),
    ),
    (
        "第二部",
        "CCAR-F Foundation 認證範圍",
        (
            Chapter(
                "代理式架構與編排",
                "docs/CCAR-F/01-agentic-architecture.md",
                "從 agentic loop 開始，理解單一代理、多代理、工作流程、人工交接與長時間任務。",
            ),
            Chapter(
                "工具整合與 MCP",
                "docs/CCAR-F/02-tools-mcp.md",
                "聚焦工具 schema、錯誤回傳、權限邊界，以及 MCP 的設計和部署判斷。",
            ),
            Chapter(
                "使用 Claude Code 進行開發",
                "docs/CCAR-F/03-claude-code.md",
                "整理 Claude Code 的記憶、規則、Skills、hooks、session 與非互動執行方式。",
            ),
            Chapter(
                "提示設計與結構化輸出",
                "docs/CCAR-F/04-prompt-structured-output.md",
                "學習清楚的提示結構、範例、JSON Schema、工具選擇與輸出驗證。",
            ),
            Chapter(
                "情境管理、可靠性與評估",
                "docs/CCAR-F/05-context-reliability.md",
                "把 context、快取、批次處理、錯誤恢復、評估與可觀測性連成完整可靠性設計。",
            ),
            Chapter(
                "官方平台課程重點",
                "docs/CCAR-F/06-platform-courses.md",
                "補齊官方 Claude Platform 課程中與 Foundation 考試直接相關的知識。",
            ),
            Chapter(
                "CCAR-F 官方備考重點",
                "docs/CCAR-F/07-official-preparation.md",
                "把 Foundation 各領域重新串接，形成考前可快速回想的決策線索。",
            ),
        ),
    ),
    (
        "第三部",
        "CCAR-P Professional 認證範圍",
        (
            Chapter(
                "Claude 平台與解決方案設計",
                "docs/CCAR-P/01-platform-solution-design.md",
                "從需求、模型、架構模式、成本和成功條件出發，設計可辯護的企業級方案。",
            ),
            Chapter(
                "企業整合與生產環境",
                "docs/CCAR-P/02-enterprise-integration-production.md",
                "處理身份、資料、RAG、可靠性、可觀測性、部署與事故應變等生產議題。",
            ),
            Chapter(
                "負責任 AI、安全與風險",
                "docs/CCAR-P/03-responsible-ai-safety-risk.md",
                "把 prompt injection、資料治理、權限、監督與風險分級放進架構決策。",
            ),
            Chapter(
                "利害關係人、生命週期與市場進入",
                "docs/CCAR-P/04-stakeholder-lifecycle-gtm.md",
                "學習如何從探索、試點、衡量、溝通到上線，讓技術方案能被組織採用。",
            ),
            Chapter(
                "團隊賦能與營運生產力",
                "docs/CCAR-P/05-team-enablement.md",
                "建立團隊級 Claude Code 治理、共享設定、採用指標與持續改善方式。",
            ),
            Chapter(
                "CCAR-P Exam Guide 準備重點",
                "docs/CCAR-P/06-exam-guide-preparation.md",
                "以 Professional Exam Guide 為中心，完成最後的範圍核對與備考收束。",
            ),
        ),
    ),
)


NUMBER_WORDS = (
    "零",
    "一",
    "二",
    "三",
    "四",
    "五",
    "六",
    "七",
    "八",
    "九",
    "十",
)


def chinese_number(value: int) -> str:
    if value <= 10:
        return NUMBER_WORDS[value]
    if value < 20:
        return "十" + NUMBER_WORDS[value - 10]
    tens, ones = divmod(value, 10)
    return NUMBER_WORDS[tens] + "十" + (NUMBER_WORDS[ones] if ones else "")


def spoken_term(value: str) -> str:
    replacements = {
        "CLAUDE.md": "CLAUDE dot M D",
        ".claude/rules/": "dot claude 斜線 rules",
        ".claude/commands/": "dot claude 斜線 commands",
        ".mcp.json": "dot M C P dot JSON",
        "tool_use_id": "tool use I D",
        "tool_use": "tool use",
        "tool_result": "tool result",
        "stop_reason": "stop reason",
        "max_tokens": "max tokens",
        "custom_id": "custom I D",
        "request-id": "request I D",
        "retry-after": "retry after",
        "/compact": "compact 指令",
        "/memory": "memory 指令",
        "--print": "print 參數",
        "-p": "p 參數",
    }
    if value in replacements:
        return replacements[value]
    value = value.replace("_", " ")
    value = value.replace("--", "")
    return value


def clean_inline(text: str) -> str:
    text = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"<https?://[^>]+>", "", text)
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"`([^`]+)`", lambda match: spoken_term(match.group(1)), text)
    text = text.replace("**", "").replace("__", "")
    text = re.sub(r"(?<!\w)[*_](?!\w)", "", text)
    text = text.replace("→", "，接著").replace("↔", "，雙向連接，")
    text = re.sub(r"\s+", " ", text)
    text = re.sub(
        r"(?<=[\u3400-\u9fff，。；：、！？）]) (?=[\u3400-\u9fff（])",
        "",
        text,
    )
    text = re.sub(r"\s+([，。；：、！？])", r"\1", text)
    return text.strip(" ｜")


def is_navigation(text: str) -> bool:
    markers = r"(返回 .{0,20}索引|上一課|下一課|上一章|下一章|上一節|下一節|下一篇)"
    return bool(re.search(markers, text) and (text.startswith(("返回", "上一", "下一")) or "｜" in text))


def split_table_row(line: str) -> list[str]:
    return [clean_inline(cell.strip()) for cell in line.strip().strip("|").split("|")]


def is_table_rule(cells: list[str]) -> bool:
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", cell.replace(" ", "")) for cell in cells)


def code_note(language: str, content: list[str]) -> str:
    joined = "\n".join(content)
    if language == "json":
        kind = "JSON 工具定義範例"
    elif "→" in joined or "├" in joined or "└" in joined:
        kind = "流程或架構圖"
    elif language in {"markdown", "yaml", "toml"}:
        kind = "設定檔範例"
    else:
        kind = "程式碼或流程範例"
    return (
        f"聽讀提示：原網站版在此提供一段{kind}。"
        "為避免朗讀器逐字念出符號，這裡省略原始格式；請掌握前後文描述的目的、"
        "輸入、輸出與控制順序。需要實作時，再回到網站版查看原文。"
    )


def render_table(lines: list[str]) -> list[str]:
    parsed = [split_table_row(line) for line in lines]
    parsed = [row for row in parsed if row and not is_table_rule(row)]
    if len(parsed) < 2:
        return []
    headers, rows = parsed[0], parsed[1:]
    output = ["#### 表格的口語整理", ""]
    for index, row in enumerate(rows, 1):
        statements = []
        for column, value in enumerate(row):
            if not value:
                continue
            label = headers[column] if column < len(headers) and headers[column] else f"欄位{column + 1}"
            statements.append(f"{label.rstrip('：，。；')}為{value.rstrip('，。；')}")
        if statements:
            output.append(f"第{chinese_number(index)}列。" + "；".join(statements) + "。")
            output.append("")
    return output


def collect_paragraph(lines: list[str], start: int) -> tuple[str, int]:
    parts: list[str] = []
    index = start
    while index < len(lines):
        line = lines[index]
        if not line.strip():
            break
        if index != start and (
            re.match(r"^#{1,6}\s+", line)
            or line.startswith("```")
            or line.lstrip().startswith("|")
            or re.match(r"^\s*(?:[-*+]|\d+\.)\s+", line)
        ):
            break
        parts.append(line.lstrip("> ").strip())
        index += 1
    return clean_inline(" ".join(parts)), index


def render_lesson(path: Path) -> str:
    lines = path.read_text(encoding="utf-8").splitlines()
    if lines and lines[0].startswith("# "):
        lines = lines[1:]

    output: list[str] = []
    index = 0
    list_number = 0
    while index < len(lines):
        line = lines[index]
        stripped = line.strip()

        if not stripped:
            index += 1
            continue

        if stripped.startswith("```"):
            language = stripped.removeprefix("```").strip()
            index += 1
            content: list[str] = []
            while index < len(lines) and not lines[index].strip().startswith("```"):
                content.append(lines[index])
                index += 1
            index += 1
            output.extend((code_note(language, content), ""))
            continue

        if stripped.startswith("|"):
            table_lines: list[str] = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                table_lines.append(lines[index])
                index += 1
            output.extend(render_table(table_lines))
            continue

        heading = re.match(r"^(#{2,6})\s+(.+)$", stripped)
        if heading:
            level = min(len(heading.group(1)) + 1, 6)
            title = clean_inline(heading.group(2))
            title = {
                "學習成果": "本章學習目標",
                "官方 learning objectives": "官方學習目標",
                "官方完成標準": "官方完成標準",
            }.get(title, title)
            output.extend(("#" * level + " " + title, ""))
            list_number = 0
            index += 1
            continue

        item = re.match(r"^\s*(?:[-*+]|\d+\.)\s+(.+)$", line)
        if item:
            list_number += 1
            parts = [item.group(1).strip()]
            index += 1
            while index < len(lines):
                continuation = lines[index]
                if not continuation.strip():
                    break
                if (
                    re.match(r"^\s*(?:[-*+]|\d+\.)\s+", continuation)
                    or re.match(r"^#{1,6}\s+", continuation)
                    or continuation.strip().startswith(("```", "|"))
                ):
                    break
                if continuation.startswith((" ", "\t")):
                    parts.append(continuation.strip())
                    index += 1
                    continue
                break
            text = clean_inline(" ".join(parts))
            if text and not is_navigation(text):
                output.extend((f"第{chinese_number(list_number)}點，{text}", ""))
            continue

        paragraph, next_index = collect_paragraph(lines, index)
        index = next_index
        list_number = 0
        if paragraph and not is_navigation(paragraph):
            if paragraph.startswith("官方領域名稱："):
                paragraph = "本章定位。" + paragraph
            output.extend((paragraph, ""))

    return "\n".join(output).strip()


def build_manuscript() -> str:
    output = [
        "---",
        'title: "Claude Architect 中文認證課程：聽讀版"',
        'subtitle: "Basic、CCAR-F 與 CCAR-P"',
        'author: "依 Anthropic 官方教材與文件整理"',
        'lang: "zh-TW"',
        'date: "2026-07-30"',
        'identifier: "claude-architect-zh-listening-edition"',
        "---",
        "",
        "# 聽讀版使用說明",
        "",
        "這是以朗讀為主要目標的版本。內容涵蓋 Basic、CCAR-F 與 CCAR-P 三個階段，"
        "並沿用網站教材的知識順序。你不需要一直看著螢幕，也能理解大部分段落。",
        "",
        "技術考試仍會使用英文專有名詞，因此本書保留 Claude、agent、workflow、"
        "context、tool、MCP、RAG 與 JSON Schema 等英文。遇到檔名、指令或欄位名稱時，"
        "朗讀文字會把底線、斜線或點號改成較自然的說法。實際語法與網址請回到網站版查閱。",
        "",
        "表格已轉成逐列敘述，條列已加上順序提示，程式碼與圖形則保留概念、略去不適合"
        "逐字朗讀的符號。每章開頭會先交代目的，結尾提供一個不需要看螢幕的回想方式。",
        "",
        "# 建議的聆聽方式",
        "",
        "第一次聽，以建立全貌為主，不需要暫停背誦。第二次聽，在每章結尾暫停，試著口頭"
        "說出三到五個關鍵判斷。考前複習時，特別留意帶有「何時」、「為什麼」、"
        "「失敗模式」與「架構決策」的段落，因為認證題目通常要求選出最適合情境的做法。",
        "",
    ]

    global_chapter = 0
    for part_index, (part_label, part_title, chapters) in enumerate(PARTS, 1):
        output.extend(
            (
                f"# {part_label}：{part_title}",
                "",
                (
                    "現在開始基礎準備。這一部先建立後續兩張認證共同使用的觀念。"
                    if part_index == 1
                    else "現在進入 Foundation 認證範圍。請開始注意 API 行為、工具協定與實作層的精確差異。"
                    if part_index == 2
                    else "現在進入 Professional 認證範圍。重點會從單一功能擴大到企業架構、治理、採用與營運。"
                ),
                "",
            )
        )
        for local_index, chapter in enumerate(chapters, 1):
            global_chapter += 1
            output.extend(
                (
                    f"## 第{chinese_number(global_chapter)}章：{chapter.title}",
                    "",
                    f"現在進入{part_label}的第{chinese_number(local_index)}個主題。{chapter.introduction}",
                    "",
                    render_lesson(ROOT / chapter.source),
                    "",
                    "### 章末聽讀回想",
                    "",
                    "請先暫停播放，用自己的話回答三件事：這一章要解決什麼問題；"
                    "最重要的架構取捨是什麼；如果做錯，最可能出現哪一種失敗。"
                    "能在不看文字的情況下說清楚，就代表你已經掌握本章主線。",
                    "",
                )
            )
        output.extend(
            (
                f"## {part_label}結束",
                "",
                "這一部分已經完成。繼續播放前，請用一分鐘口頭整理剛才各章之間的關係。"
                "如果某個英文名詞只能認得、卻無法解釋用途，先回到該章重聽，再進入下一部分。",
                "",
            )
        )

    output.extend(
        (
            "# 全書總結",
            "",
            "你已完成 Basic、CCAR-F 與 CCAR-P 的聽讀教材。請注意，聽完不等於能通過考試。"
            "下一輪複習應把每個概念轉成情境判斷：何時使用 workflow，何時使用 agent；"
            "何時只需要 prompt guidance，何時必須由程式強制；何時適合單一模型，"
            "何時值得付出多代理的成本；以及如何用評估、權限、可觀測性與人工監督"
            "讓系統在生產環境中維持可靠。",
            "",
            "當你能不看教材，清楚說出每項選擇的理由、替代方案與失敗風險時，"
            "再進入實作 Lab 與模擬考，會有更好的效果。",
            "",
        )
    )
    return "\n".join(output)


def validate_epub(path: Path) -> None:
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        if not names or names[0] != "mimetype":
            raise RuntimeError("Invalid EPUB: mimetype must be the first ZIP member")
        if archive.read("mimetype") != b"application/epub+zip":
            raise RuntimeError("Invalid EPUB mimetype")
        required_suffixes = (".opf", "nav.xhtml")
        for suffix in required_suffixes:
            if not any(name.endswith(suffix) for name in names):
                raise RuntimeError(f"Invalid EPUB: missing {suffix}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--markdown-only",
        action="store_true",
        help="Generate the listening manuscript without running Pandoc.",
    )
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    MANUSCRIPT.write_text(build_manuscript(), encoding="utf-8")
    print(f"Wrote {MANUSCRIPT.relative_to(ROOT)}")

    if args.markdown_only:
        return

    subprocess.run(
        [
            "pandoc",
            str(MANUSCRIPT),
            "--from=markdown+yaml_metadata_block",
            "--to=epub3",
            "--standalone",
            "--toc",
            "--toc-depth=3",
            "--epub-chapter-level=2",
            f"--css={CSS}",
            f"--output={EPUB}",
        ],
        cwd=ROOT,
        check=True,
    )
    validate_epub(EPUB)
    print(f"Wrote and validated {EPUB.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
