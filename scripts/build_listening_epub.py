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
                "領域 1：代理式架構與編排（概覽）",
                "docs/CCAR-F/01-agentic-architecture/1-0-overview.md",
                "領域 1 概覽：學習成果、考試權重與子章地圖。",
            ),
            Chapter(
                "1.1 代理基礎：迴圈、工具與架構選型",
                "docs/CCAR-F/01-agentic-architecture/1-1-agent-fundamentals.md",
                "代理 vs 工作流程 vs 聊天機器人、工具使用生命週期、感知–推理–行動–觀察迴圈、迴圈控制與架構選型。",
            ),
            Chapter(
                "1.2 任務拆解",
                "docs/CCAR-F/01-agentic-architecture/1-2-task-decomposition.md",
                "把目標拆成子任務、階層/循序/平行拆解、自適應規劃與處理模糊需求。",
            ),
            Chapter(
                "1.3 多代理編排",
                "docs/CCAR-F/01-agentic-architecture/1-3-orchestration.md",
                "協調代理角色、子代理設計、拓撲選擇、訊息結構描述、交接協定與狀態延續。",
            ),
            Chapter(
                "1.4 可靠性與升級",
                "docs/CCAR-F/01-agentic-architecture/1-4-reliability-escalation.md",
                "多代理成本、錯誤分類、偵測、重試、備援、程式化強制執行與升級審查。",
            ),
            Chapter(
                "領域 2：工具設計與 MCP 整合（概覽）",
                "docs/CCAR-F/02-tools-mcp/2-0-overview.md",
                "領域 2 概覽：工具設計與 MCP 的學習成果與子章地圖。",
            ),
            Chapter(
                "2.1 工具設計與選擇",
                "docs/CCAR-F/02-tools-mcp/2-1-tool-design.md",
                "描述如何驅動路由、輸入結構描述、嚴格工具使用、有用錯誤、重試、工具範圍與 tool_choice。",
            ),
            Chapter(
                "2.2 MCP 基礎",
                "docs/CCAR-F/02-tools-mcp/2-2-mcp-fundamentals.md",
                "MCP 是什麼與為何存在、三個原語與控制權、用 Python 建立伺服器、暴露工具與資源、提示模板與用戶端。",
            ),
            Chapter(
                "2.3 MCP 傳輸與正式環境",
                "docs/CCAR-F/02-tools-mcp/2-3-mcp-transport-production.md",
                "STDIO 與 StreamableHTTP 傳輸、取樣、通知與進度、最小權限、認證/版本/可靠性與內建 vs 自訂工具。",
            ),
            Chapter(
                "領域 3：Claude Code 設定與工作流程（概覽）",
                "docs/CCAR-F/03-claude-code/3-0-overview.md",
                "領域 3 概覽：Claude Code 的學習成果與子章地圖。",
            ),
            Chapter(
                "3.1 Claude Code 基礎",
                "docs/CCAR-F/03-claude-code/3-1-claude-code-basics.md",
                "規劃迴圈、工具系統、上手程式碼庫與 /init、上下文管理與權限模式。",
            ),
            Chapter(
                "3.2 CLAUDE.md 階層與設定",
                "docs/CCAR-F/03-claude-code/3-2-claude-md-hierarchy.md",
                "三層階層、優先順序與衝突解決、子目錄範圍限定、排除檔案、指令設計與團隊模式。",
            ),
            Chapter(
                "3.3 命令、技能與子代理",
                "docs/CCAR-F/03-claude-code/3-3-commands-skills-subagents.md",
                "自訂斜線命令、命令設計與散布、Agent Skills、自訂子代理與計畫模式。",
            ),
            Chapter(
                "3.4 Hooks、SDK 與 CI/CD",
                "docs/CCAR-F/03-claude-code/3-4-hooks-sdk-cicd.md",
                "四種 Hook 事件、實作與陷阱、真實應用、Claude Agent SDK 與非互動模式。",
            ),
            Chapter(
                "領域 4：提示工程與結構化輸出（概覽）",
                "docs/CCAR-F/04-prompt-structured-output/4-0-overview.md",
                "領域 4 概覽：提示與結構化輸出的學習成果與子章地圖。",
            ),
            Chapter(
                "4.1 提示基礎",
                "docs/CCAR-F/04-prompt-structured-output/4-1-prompt-fundamentals.md",
                "清晰度與具體性、指令分解與約束、系統提示、角色與人格、XML 標籤與多文件結構。",
            ),
            Chapter(
                "4.2 範例、推理與輸出引導",
                "docs/CCAR-F/04-prompt-structured-output/4-2-examples-reasoning-sampling.md",
                "為何範例有效、設計 few-shot、思維鏈、擴展思考、輸出引導（預填棄用）、取樣參數與多輪互動。",
            ),
            Chapter(
                "4.3 結構化輸出與評估",
                "docs/CCAR-F/04-prompt-structured-output/4-3-structured-output-eval.md",
                "JSON 模式與 schema 約束、擷取 schema、用工具定義擷取、驗證迴圈與閘門、多階段審查與評估工作流程。",
            ),
            Chapter(
                "領域 5：上下文管理與可靠性（概覽）",
                "docs/CCAR-F/05-context-reliability/5-0-overview.md",
                "領域 5 概覽：上下文與可靠性的學習成果與子章地圖。",
            ),
            Chapter(
                "5.1 上下文視窗管理",
                "docs/CCAR-F/05-context-reliability/5-1-context-window.md",
                "視窗機制與經濟學、context rot、摘要遺失事實、持久事實區塊、記憶工具與工具輸出修剪。",
            ),
            Chapter(
                "5.2 錯誤升級與傳播",
                "docs/CCAR-F/05-context-reliability/5-2-error-propagation.md",
                "升級觸發、交接承載、本地復原 vs 向上傳遞、傳播契約與靜默錯誤消歧。",
            ),
            Chapter(
                "5.3 Scratchpad 與委派",
                "docs/CCAR-F/05-context-reliability/5-3-scratchpad-delegation.md",
                "Scratchpad 模式與維護、委派探索給子代理、長對話一致性、壓縮與伺服器端壓縮。",
            ),
            Chapter(
                "5.4 信心與引用",
                "docs/CCAR-F/05-context-reliability/5-4-confidence-citation.md",
                "每欄位信心、以驗證集校準、分層抽樣、低信心審查佇列、宣告–來源對應與衝突標註。",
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
                "領域 1 概覽：解決方案設計與架構",
                "docs/CCAR-P/01-solution-design/1-0-overview.md",
                "考試權重最高的領域，先建立成果→指標→模式→模型的順序紀律。",
            ),
            Chapter(
                "從業務問題到可衡量目標",
                "docs/CCAR-P/01-solution-design/1-1-problem-to-solution.md",
                "把模糊需求轉成可測試的成功標準，並用五大價值支柱決定該追哪張成績單。",
            ),
            Chapter(
                "端到端架構解剖與增強型 LLM",
                "docs/CCAR-P/01-solution-design/1-2-architecture-anatomy.md",
                "四階段路徑、回饋迴路、處理核心三層，以及參考架構如何配合問題形態。",
            ),
            Chapter(
                "工作流程模式與代理抉擇",
                "docs/CCAR-P/01-solution-design/1-3-workflow-or-agent.md",
                "用「誰擁有控制流程」區分工作流程與代理，並走完五種工作流程模式。",
            ),
            Chapter(
                "多代理編排與問題拆解",
                "docs/CCAR-P/01-solution-design/1-4-multi-agent-decomposition.md",
                "協調者–工作者的設計、多代理何時划算，以及拆解粒度的判斷規則。",
            ),
            Chapter(
                "領域 2 概覽：模型、提示與上下文",
                "docs/CCAR-P/02-model-prompt-context/2-0-overview.md",
                "停在夠用的最低模型層級，並把上下文視窗當成有限資源來預算。",
            ),
            Chapter(
                "模型選型、路由與大規模成本",
                "docs/CCAR-P/02-model-prompt-context/2-1-model-selection-routing.md",
                "四個模型層級、effort 槓桿、三車道路由，以及 tokenizer 改變的預算陷阱。",
            ),
            Chapter(
                "系統提示、防護與注入防禦",
                "docs/CCAR-P/02-model-prompt-context/2-2-system-prompt-guardrails.md",
                "系統提示的分層順序、提示層與程式化防護的界線，以及提示注入的四層防禦。",
            ),
            Chapter(
                "提示技術與迭代精進",
                "docs/CCAR-P/02-model-prompt-context/2-3-prompting-techniques.md",
                "零樣本、少樣本與延伸思考的取捨，以及把提示當程式碼的調校迴圈。",
            ),
            Chapter(
                "上下文預算、快取與提示重用",
                "docs/CCAR-P/02-model-prompt-context/2-4-context-budget-reuse.md",
                "壓縮與清除的差別、子代理隔離，以及快取、模組化區塊與技能三種重用策略。",
            ),
            Chapter(
                "領域 3 概覽：整合",
                "docs/CCAR-P/03-integration/3-0-overview.md",
                "權重最高的領域，同時承載成本、安全與正確性三種風險。",
            ),
            Chapter(
                "工具面、最小權限與整合邊界",
                "docs/CCAR-P/03-integration/3-1-tool-surface-least-privilege.md",
                "能力膨脹的診斷與修正、最小權限與 MCP 授權，以及正式環境規模估算。",
            ),
            Chapter(
                "RAG 分塊、檢索與索引設計",
                "docs/CCAR-P/03-integration/3-2-rag-chunking-retrieval.md",
                "分塊槓桿、脈絡化檢索、混合搜尋與重排序，以及用 recall@k 歸因失敗。",
            ),
            Chapter(
                "整合路徑、MCP 與 A2A",
                "docs/CCAR-P/03-integration/3-3-integration-path-mcp-a2a.md",
                "四種整合機制的選擇、MCP 兩種傳輸，以及漸進式探索的架構決策。",
            ),
            Chapter(
                "追蹤與可觀測性",
                "docs/CCAR-P/03-integration/3-4-tracing-observability.md",
                "OpenTelemetry 三種訊號、跨度階層與工作階段，以及規模化下的取樣與隱私預設。",
            ),
            Chapter(
                "領域 4 概覽：評估、測試與最佳化",
                "docs/CCAR-P/04-evaluation-optimization/4-0-overview.md",
                "把成功標準變成可反覆執行的關卡，並在動手前先歸因。",
            ),
            Chapter(
                "成功指標與評估維度",
                "docs/CCAR-P/04-evaluation-optimization/4-1-success-metrics.md",
                "SMART 標準、指標三家族，以及多維度取捨的三種處理方式。",
            ),
            Chapter(
                "評估資料集與評分方法",
                "docs/CCAR-P/04-evaluation-optimization/4-2-eval-dataset-grading.md",
                "資料集三原則、評分方法三層級，以及讓 LLM 評審可信的做法。",
            ),
            Chapter(
                "A/B 測試與故障診斷",
                "docs/CCAR-P/04-evaluation-optimization/4-3-ab-testing-diagnosis.md",
                "受控 A/B 與現任–挑戰者迴圈，以及提示、模型、檢索的歸因順序。",
            ),
            Chapter(
                "延遲、成本與正式環境監控",
                "docs/CCAR-P/04-evaluation-optimization/4-4-latency-cost-monitoring.md",
                "砍延遲的順序、快取與批次經濟，以及正式環境該監控的三個指標家族。",
            ),
            Chapter(
                "領域 5 概覽：治理、安全與風險",
                "docs/CCAR-P/05-governance-safety-risk/5-0-overview.md",
                "防護降低風險但無法設定上限，真正成立的是環境硬邊界與人工閘門。",
            ),
            Chapter(
                "分層防護、注入防禦與輸出篩檢",
                "docs/CCAR-P/05-governance-safety-risk/5-1-layered-guardrails-screening.md",
                "縱深防禦四層、共同責任分層，以及輸出分類器的四種介入。",
            ),
            Chapter(
                "故障模式、模型限制與人在迴圈",
                "docs/CCAR-P/05-governance-safety-risk/5-2-failure-modes-human-loop.md",
                "LLM 與代理式故障分類、能力邊界的判讀，以及何時必須要求人工審查。",
            ),
            Chapter(
                "合規邊界、偏誤與透明度",
                "docs/CCAR-P/05-governance-safety-risk/5-3-compliance-bias-transparency.md",
                "GDPR、HIPAA、FedRAMP 的邊界劃法，以及偏誤管理與可解釋性的義務。",
            ),
            Chapter(
                "領域 6 概覽：利害關係人與生命週期",
                "docs/CCAR-P/06-stakeholder-lifecycle/6-0-overview.md",
                "讓組織接受方案，並在你離開後仍能繼續營運它。",
            ),
            Chapter(
                "結構化探索與需求引出",
                "docs/CCAR-P/06-stakeholder-lifecycle/6-1-discovery-requirements.md",
                "把「什麼」與「如何」分開，並挖出沒有人說出口的真正需求。",
            ),
            Chapter(
                "架構取捨溝通與服務等級",
                "docs/CCAR-P/06-stakeholder-lifecycle/6-2-tradeoffs-slo-release-gates.md",
                "決策矩陣、ATAM、主管翻譯模式，以及 SLI／SLO／SLA 與錯誤預算。",
            ),
            Chapter(
                "決策紀錄、交接與生命週期",
                "docs/CCAR-P/06-stakeholder-lifecycle/6-3-adr-handoff-lifecycle.md",
                "ADR 的五個標題、可交接的三種產物，以及監控、迭代與汰除。",
            ),
            Chapter(
                "領域 7 概覽：開發人員生產力",
                "docs/CCAR-P/07-developer-productivity/7-0-overview.md",
                "塑造一個共享環境，而不是許多私人環境。",
            ),
            Chapter(
                "團隊推行、共用設定與權限政策",
                "docs/CCAR-P/07-developer-productivity/7-1-team-rollout-shared-config.md",
                "設定優先順序鏈、引導與強制的界線，以及支出控制與推行模式。",
            ),
            Chapter(
                "開發者工作流程、除錯與營運分流",
                "docs/CCAR-P/07-developer-productivity/7-2-dev-workflow-triage.md",
                "探索–規劃–執行循環、根因除錯四步，以及事故中的工作階段紀律。",
            ),
            Chapter(
                "CCAR-P 考試指南準備重點",
                "docs/CCAR-P/08-exam-guide-preparation.md",
                "官方準備建議、三題樣題的判斷原則，以及練習考的檢討方法。",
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
