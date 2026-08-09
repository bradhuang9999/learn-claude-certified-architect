"use strict";

(() => {
  const DATA_URL = "./docs/zh-Hant/curriculum.json";
  const STORAGE_KEY = "knowledgeDomainCurriculumV1";
  const LEGACY_STORAGE_KEY = "claudeKnowledgeCurriculumV1";
  const CURRICULUM_DISCLAIMER = "這是依考綱與文件重建的繁體中文教材，不是官方課程翻譯或通過保證。";
  const app = {
    main: document.querySelector("#main-content"),
    overlay: document.querySelector("#overlay-root"),
    toastRoot: document.querySelector("#toast-root"),
    data: null,
    domains: new Map(),
    points: new Map(),
    content: new Map(),
    state: loadState(),
  };

  function loadState() {
    try {
      const value = JSON.parse(localStorage.getItem(STORAGE_KEY) || localStorage.getItem(LEGACY_STORAGE_KEY) || "{}");
      const fontScale = [0.9, 1, 1.12, 1.25].includes(value.fontScale) ? value.fontScale : 1;
      return { mastered: Array.isArray(value.mastered) ? value.mastered : [], fontScale };
    } catch { return { mastered: [], fontScale: 1 }; }
  }

  function saveState() { localStorage.setItem(STORAGE_KEY, JSON.stringify(app.state)); }
  function applyFontScale() {
    document.documentElement.style.setProperty("--font-scale", app.state.fontScale);
    document.querySelectorAll("[data-font-scale]").forEach((button) => button.setAttribute("aria-pressed", String(Number(button.dataset.fontScale) === app.state.fontScale)));
  }
  function esc(value = "") { return String(value).replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;").replaceAll('"', "&quot;").replaceAll("'", "&#039;"); }
  function safeHref(value = "") { return /^(javascript|data|vbscript):/i.test(value) ? "#" : value; }

  async function initialize() {
    try {
      const response = await fetch(DATA_URL, { cache: "no-cache" });
      if (!response.ok) throw new Error(`curriculum index: HTTP ${response.status}`);
      app.data = await response.json();
      app.data.domains.forEach((domain) => {
        app.domains.set(domain.id, domain);
        indexNodes(domain, domain.tree);
      });
      applyFontScale();
      bindEvents();
      renderRoute();
    } catch (error) {
      app.main.innerHTML = `<section class="fatal"><p class="eyebrow">LOAD ERROR</p><h1>無法載入課程目錄</h1><p>${esc(error.message)}</p><p>請透過 HTTP server 開啟本網站。</p></section>`;
    }
  }

  function indexNodes(domain, nodes, parents = []) {
    nodes.forEach((node) => {
      const lineage = [...parents, node];
      if (node.path) app.points.set(node.id, { ...node, domain, parents: lineage.slice(0, -1) });
      indexNodes(domain, node.children || [], lineage);
    });
  }

  function route() {
    const [path, query = ""] = (location.hash || "#/").slice(1).split("?");
    const parts = path.split("/").filter(Boolean).map(decodeURIComponent);
    const params = new URLSearchParams(query);
    if (parts[0] === "domain" && app.domains.has(parts[1])) return { view: "domain", domain: app.domains.get(parts[1]), point: params.get("point") || "" };
    if (parts[0] === "glossary") return { view: "glossary" };
    return { view: "home" };
  }

  function navigate(hash) { location.hash = hash; }

  function renderRoute() {
    closeOverlay();
    window.scrollTo({ top: 0, behavior: "instant" });
    const current = route();
    document.querySelectorAll("[data-route]").forEach((element) => element.toggleAttribute("aria-current", element.dataset.route === (location.hash || "#/")));
    if (current.view === "domain") renderDomain(current.domain, current.point);
    else if (current.view === "glossary") renderGlossary();
    else renderHome();
    app.main.focus({ preventScroll: true });
  }

  function domainPoints(domain) { return [...app.points.values()].filter((point) => point.domain.id === domain.id); }
  function progress(domain) {
    const points = domainPoints(domain);
    const count = points.filter((point) => app.state.mastered.includes(point.id)).length;
    return { count, total: points.length, percent: points.length ? Math.round(count / points.length * 100) : 0 };
  }
  function nodeProgress(node) {
    const points = collect(node.children || [], (child) => Boolean(child.path));
    const count = points.filter((point) => app.state.mastered.includes(point.id)).length;
    return { count, total: points.length, mastered: points.length > 0 && count === points.length };
  }
  function learningDescription(domain) { return domain.description.replace(CURRICULUM_DISCLAIMER, "").trim(); }

  function renderHome() {
    document.title = "知識地圖｜問答式學習";
    app.main.innerHTML = `<section class="hero home-hero">
      <p class="eyebrow">ZH-HANT · KNOWLEDGE DOMAINS</p>
      <h1>選擇一個 domain，從問題開始學習。</h1>
    </section>
    <section class="domain-grid" aria-label="已發布 domain">
      ${app.data.domains.map((domain) => card(domain)).join("")}
    </section>`;
  }

  function card(domain) {
    const value = progress(domain);
    const resume = value.count ? `<span class="card-progress">已掌握 ${value.percent}%</span>` : "";
    const cardDescription = learningDescription(domain);
    return `<article class="domain-card"><p class="card-kicker">${esc(domain.id.toUpperCase())}</p><h2>${esc(domain.title)}</h2><p>${esc(cardDescription)}</p><div class="card-footer"><span>開啟知識樹 →</span>${resume}</div><a href="#/domain/${encodeURIComponent(domain.id)}" aria-label="開啟 ${esc(domain.title)}"></a></article>`;
  }

  function renderDomain(domain, activePoint) {
    document.title = `${domain.title}｜知識地圖`;
    const value = progress(domain);
    app.main.innerHTML = `<section class="domain-head"><a class="back-link" href="#/">← 所有課程</a><p class="eyebrow">${esc(domain.id.toUpperCase())}</p><h1>${esc(domain.title)}</h1><p>${esc(learningDescription(domain))}</p><div class="domain-progress"><span>已掌握 ${value.count} / ${value.total}</span><div class="progress-track"><span style="width:${value.percent}%"></span></div><strong>${value.percent}%</strong></div></section><section class="knowledge-tree" aria-label="${esc(domain.title)} 知識樹">${renderNodes(domain.tree, activePoint)}</section>`;
    if (activePoint && app.points.has(activePoint)) openPoint(activePoint, true);
  }

  function renderNodes(nodes, activePoint, depth = 0, parentIndex = "") {
    return nodes.map((node, position) => {
      const index = depth < 2 ? [parentIndex, position + 1].filter(Boolean).join(".") : "";
      if (node.path) {
        const done = app.state.mastered.includes(node.id);
        return `<details class="knowledge-point ${done ? "mastered" : ""}" data-point="${esc(node.id)}" ${node.id === activePoint ? "open" : ""}><summary><span class="question-index">Q</span><span>${esc(node.question)}</span><span class="mastered-mark" aria-label="${done ? "已掌握" : "尚未標記"}">${done ? "✓" : ""}</span></summary><div class="answer" data-answer="${esc(node.id)}"><p class="answer-loading">展開後載入答案…</p></div></details>`;
      }
      const label = node.title || (node.objective ? `學習目標 ${node.objective}` : node.id);
      const indexedLabel = index ? `<span class="tree-index" aria-hidden="true">${index}</span><span class="tree-label">${esc(label)}</span>` : `<span class="tree-label">${esc(label)}</span>`;
      const intro = node.intro ? `<p class="tree-intro">${esc(node.intro)}</p>` : "";
      const value = nodeProgress(node);
      const status = value.mastered ? `<span class="group-mastered" aria-label="已掌握">✓ 已掌握</span>` : `<span class="group-count">已掌握 ${value.count} / ${value.total}</span>`;
      return `<details class="tree-group depth-${depth} ${value.mastered ? "mastered" : ""}" ${depth === 0 && position === 0 ? "open" : ""}><summary><span class="tree-group-label">${indexedLabel}</span>${status}</summary>${intro}<div class="tree-children">${renderNodes(node.children || [], activePoint, depth + 1, index || parentIndex)}</div></details>`;
    }).join("");
  }

  async function openPoint(id, scroll) {
    const details = document.querySelector(`[data-point="${CSS.escape(id)}"]`);
    const point = app.points.get(id);
    if (!details || !point) return;
    details.open = true;
    let ancestor = details.parentElement.closest("details");
    while (ancestor) { ancestor.open = true; ancestor = ancestor.parentElement.closest("details"); }
    const answer = details.querySelector("[data-answer]");
    if (!app.content.has(id)) {
      try {
        const response = await fetch(`./docs/zh-Hant/${point.domain.id}/${point.path}`, { cache: "no-cache" });
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        app.content.set(id, await response.text());
      } catch (error) {
        answer.innerHTML = `<p class="load-failed">無法載入答案：${esc(error.message)}</p>`;
        return;
      }
    }
    answer.innerHTML = `<button type="button" class="copy-link-icon" data-action="copy-point-link" data-point-id="${esc(id)}" aria-label="複製此題連結" title="複製此題連結"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 8h8a3 3 0 0 1 3 3v7a3 3 0 0 1-3 3h-8a3 3 0 0 1-3-3v-7a3 3 0 0 1 3-3Z"></path><path d="M16 8V6a3 3 0 0 0-3-3H7a3 3 0 0 0-3 3v7a3 3 0 0 0 2 2.83"></path></svg></button>${renderMarkdown(app.content.get(id))}<div class="answer-actions"><button type="button" class="master-button" data-action="toggle-mastered" data-point-id="${esc(id)}">${app.state.mastered.includes(id) ? "取消已掌握" : "標記為已掌握"}</button></div>`;
    renderDiagrams(answer);
    if (scroll) setTimeout(() => details.scrollIntoView({ block: "start", behavior: "smooth" }), 40);
  }

  function renderMarkdown(markdown) {
    const lines = markdown.replace(/\r/g, "").split("\n");
    const out = []; let index = 0;
    while (index < lines.length) {
      const line = lines[index];
      const heading = line.match(/^(#{1,4})\s+(.+)$/);
      if (heading) { out.push(`<h${heading[1].length}>${inline(heading[2])}</h${heading[1].length}>`); index++; continue; }
      if (line.startsWith("```")) {
        const language = line.slice(3).trim(); const code = []; index++;
        while (index < lines.length && !lines[index].startsWith("```")) code.push(lines[index++]);
        index++;
        if (language === "mermaid") out.push(`<pre class="mermaid">${esc(code.join("\n"))}</pre>`);
        else out.push(`<div class="code-block"><span class="code-language">${esc(language || "code")}</span><button class="copy-code" type="button" data-action="copy-code">複製</button><pre><code>${esc(code.join("\n"))}</code></pre></div>`);
        continue;
      }
      if (/^\s*[-*+]\s+/.test(line)) {
        const items = []; while (index < lines.length && /^\s*[-*+]\s+/.test(lines[index])) items.push(`<li>${inline(lines[index++].replace(/^\s*[-*+]\s+/, ""))}</li>`);
        out.push(`<ul>${items.join("")}</ul>`); continue;
      }
      if (/^\s*\d+\.\s+/.test(line)) {
        const items = []; while (index < lines.length && /^\s*\d+\.\s+/.test(lines[index])) items.push(`<li>${inline(lines[index++].replace(/^\s*\d+\.\s+/, ""))}</li>`);
        out.push(`<ol>${items.join("")}</ol>`); continue;
      }
      if (line.startsWith("|")) {
        const table = []; while (index < lines.length && lines[index].startsWith("|")) table.push(lines[index++]);
        out.push(renderTable(table)); continue;
      }
      if (!line.trim()) { index++; continue; }
      const para = []; while (index < lines.length && lines[index].trim() && !/^(#{1,4}\s+|```|\||\s*[-*+]\s+|\s*\d+\.\s+)/.test(lines[index])) para.push(lines[index++]);
      out.push(`<p>${inline(para.join(" "))}</p>`);
    }
    return out.join("");
  }

  function inline(value) {
    return esc(value).replace(/`([^`]+)`/g, "<code>$1</code>").replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>").replace(/\[([^\]]+)\]\(([^)]+)\)/g, (_, text, href) => `<a href="${esc(safeHref(href))}" target="_blank" rel="noreferrer">${text}</a>`);
  }

  function renderTable(lines) {
    const rows = lines.filter((line) => !/^\|?\s*:?-{3,}/.test(line)).map((line) => line.replace(/^\||\|$/g, "").split("|").map((cell) => cell.trim()));
    if (!rows.length) return "";
    const [head, ...body] = rows;
    return `<div class="table-wrap"><table><thead><tr>${head.map((cell) => `<th>${inline(cell)}</th>`).join("")}</tr></thead><tbody>${body.map((row) => `<tr>${row.map((cell) => `<td>${inline(cell)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
  }

  function renderDiagrams(root) {
    if (!window.mermaid) return;
    const blocks = root.querySelectorAll("pre.mermaid");
    if (blocks.length) window.mermaid.run({ nodes: blocks }).catch(() => blocks.forEach((block) => block.classList.add("diagram-unavailable")));
  }

  async function renderGlossary() {
    document.title = "術語表｜知識地圖";
    app.main.innerHTML = `<section class="domain-head"><a class="back-link" href="#/">← 所有課程</a><p class="eyebrow">GLOSSARY</p><h1>中文／英文術語表</h1><div class="glossary-content"><p>正在載入術語表…</p></div></section>`;
    try {
      const response = await fetch("./docs/zh-Hant/GLOSSARY.md", { cache: "no-cache" });
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      document.querySelector(".glossary-content").innerHTML = renderMarkdown(await response.text());
    } catch (error) { document.querySelector(".glossary-content").innerHTML = `<p>無法載入術語表：${esc(error.message)}</p>`; }
  }

  function collect(nodes, predicate) { return nodes.flatMap((node) => [node, ...collect(node.children || [], predicate)]).filter(predicate); }
  function closeOverlay() { app.overlay.innerHTML = ""; }
  function toast(message) { const item = document.createElement("div"); item.className = "toast"; item.textContent = message; app.toastRoot.append(item); setTimeout(() => item.remove(), 2400); }

  function openSearch() {
    app.overlay.innerHTML = `<div class="overlay" data-action="close-overlay"><section class="search-dialog" role="dialog" aria-modal="true" aria-label="搜尋知識點"><input id="search-input" type="search" placeholder="搜尋問題、術語與答案" autocomplete="off"><button type="button" data-action="close-overlay">關閉</button><div id="search-results"><p>輸入關鍵字開始搜尋。</p></div></section></div>`;
    const input = document.querySelector("#search-input"); input.focus(); input.addEventListener("input", () => search(input.value));
  }

  function search(value) {
    const target = document.querySelector("#search-results");
    const tokens = value.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
    if (!tokens.length) { target.innerHTML = "<p>輸入關鍵字開始搜尋。</p>"; return; }
    const results = [...app.points.values()].filter((point) => tokens.every((token) => `${point.question} ${point.search_text}`.toLocaleLowerCase().includes(token))).slice(0, 30);
    target.innerHTML = results.length ? results.map((point) => `<a class="search-result" href="#/domain/${encodeURIComponent(point.domain.id)}?point=${encodeURIComponent(point.id)}"><small>${esc(point.domain.title)}</small><strong>${esc(point.question)}</strong><span>${esc((point.search_text || "").slice(0, 140))}…</span></a>`).join("") : `<p>找不到「${esc(value)}」。</p>`;
  }

  function toggleMastered(id) {
    const value = new Set(app.state.mastered);
    if (value.has(id)) { value.delete(id); toast("已取消已掌握標記"); } else { value.add(id); toast("已標記為已掌握"); }
    app.state.mastered = [...value]; saveState();
    const point = app.points.get(id); renderDomain(point.domain, id); setTimeout(() => openPoint(id, false), 0);
  }

  async function copyPointLink(id) {
    const point = app.points.get(id);
    if (!point) return;
    const url = `${location.origin}${location.pathname}#/domain/${encodeURIComponent(point.domain.id)}?point=${encodeURIComponent(id)}`;
    try {
      if (navigator.clipboard?.writeText) await navigator.clipboard.writeText(url);
      else {
        const input = document.createElement("textarea"); input.value = url; input.style.position = "fixed"; input.style.opacity = "0";
        document.body.append(input); input.select(); const copied = document.execCommand("copy"); input.remove();
        if (!copied) throw new Error("copy failed");
      }
      toast("已複製此題連結");
    } catch { toast("無法自動複製，請從網址列複製連結"); }
  }

  async function copyCode(button) {
    const code = button.closest(".code-block")?.querySelector("code")?.textContent || "";
    try {
      if (navigator.clipboard?.writeText) await navigator.clipboard.writeText(code);
      else {
        const input = document.createElement("textarea"); input.value = code; input.style.position = "fixed"; input.style.opacity = "0";
        document.body.append(input); input.select(); const copied = document.execCommand("copy"); input.remove();
        if (!copied) throw new Error("copy failed");
      }
      button.textContent = "已複製";
      setTimeout(() => { button.textContent = "複製"; }, 1300);
    } catch { toast("無法自動複製程式碼"); }
  }

  function setFontSize(scale) {
    if (![0.9, 1, 1.12, 1.25].includes(scale)) return;
    app.state.fontScale = scale;
    applyFontScale(); saveState();
    toast(`字體大小：${Math.round(scale * 100)}%`);
  }

  function bindEvents() {
    window.addEventListener("hashchange", renderRoute);
    document.addEventListener("click", (event) => {
      const action = event.target.closest("[data-action]");
      if (action) {
        if (action.dataset.action === "open-search") openSearch();
        if (action.dataset.action === "set-font-size") setFontSize(Number(action.dataset.fontScale));
        if (action.dataset.action === "close-overlay") closeOverlay();
        if (action.dataset.action === "toggle-mastered") toggleMastered(action.dataset.pointId);
        if (action.dataset.action === "copy-point-link") copyPointLink(action.dataset.pointId);
        if (action.dataset.action === "copy-code") copyCode(action);
        return;
      }
      const details = event.target.closest("details[data-point]");
      if (details && event.target.closest("summary")) setTimeout(() => { if (details.open) openPoint(details.dataset.point, false); }, 0);
    });
    document.addEventListener("keydown", (event) => { if (event.key === "/" && !["INPUT", "TEXTAREA"].includes(document.activeElement.tagName)) { event.preventDefault(); openSearch(); } if (event.key === "Escape") closeOverlay(); });
  }

  initialize();
})();
