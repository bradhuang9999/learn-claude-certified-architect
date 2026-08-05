"use strict";

(() => {
  const DOCS_ROOT = "./docs/";
  const STORAGE_KEY = "anthropicCertifiedLearningV1";
  const STORAGE_VERSION = 1;

  const STAGES = {
    basic: {
      number: "01",
      short: "Basic",
      name: "基礎先修",
      en: "Claude Foundations",
      bookHeading: "第一冊",
      description: "建立 AI 素養、Claude API、Claude Code 與 MCP 的共同基礎，適合第一次系統化學習 Claude 生態系。",
      meta: ["6 CHAPTERS", "FOUNDATION"],
      color: "#5eead4"
    },
    "ccar-f": {
      number: "02",
      short: "CCAR-F",
      name: "架構師基礎認證",
      en: "Claude Certified Architect – Foundations",
      bookHeading: "第二冊",
      description: "掌握代理式架構、工具與 MCP、Claude Code、提示與結構化輸出，以及上下文可靠性的 30 項考綱能力。",
      meta: ["25 CHAPTERS", "30 OBJECTIVES", "5 DOMAINS"],
      color: "#14b8a6"
    },
    "ccar-p": {
      number: "03",
      short: "CCAR-P",
      name: "架構師專業認證",
      en: "Claude Certified Architect – Professional",
      bookHeading: "第三冊",
      description: "從企業解決方案設計、整合、評估與最佳化、治理與風險，到利害關係人生命週期與團隊營運自立的 37 項考綱能力。",
      meta: ["32 CHAPTERS", "37 OBJECTIVES", "7 DOMAINS"],
      color: "#0f766e"
    }
  };

  const app = {
    main: document.querySelector("#main-content"),
    overlay: document.querySelector("#overlay-root"),
    toastRoot: document.querySelector("#toast-root"),
    routeProgress: document.querySelector("#route-progress"),
    curriculum: null,
    pathMap: new Map(),
    routeMap: new Map(),
    content: new Map(),
    searchIndex: [],
    glossary: [],
    activeEntry: null,
    activeHeading: null,
    observer: null,
    scrollFrame: 0,
    state: loadState(),
    searchSelection: 0
  };

  function defaultState() {
    return {
      version: STORAGE_VERSION,
      completed: [],
      positions: {},
      bookmarks: [],
      lastRoute: ""
    };
  }

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return defaultState();
      const parsed = JSON.parse(raw);
      if (!parsed || parsed.version !== STORAGE_VERSION) return defaultState();
      return {
        ...defaultState(),
        ...parsed,
        completed: Array.isArray(parsed.completed) ? parsed.completed : [],
        positions: parsed.positions && typeof parsed.positions === "object" ? parsed.positions : {},
        bookmarks: Array.isArray(parsed.bookmarks) ? parsed.bookmarks : []
      };
    } catch {
      return defaultState();
    }
  }

  function saveState() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(app.state));
      return true;
    } catch {
      toast("瀏覽器無法儲存學習進度");
      return false;
    }
  }

  function escapeHtml(value = "") {
    return String(value)
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;")
      .replaceAll("'", "&#039;");
  }

  function escapeAttr(value = "") {
    return escapeHtml(value).replaceAll("`", "&#096;");
  }

  function safeHref(value = "") {
    const href = String(value).trim();
    if (/^(javascript|data|vbscript):/i.test(href)) return "#";
    return href;
  }

  function normalizePath(path) {
    const parts = [];
    String(path).replaceAll("\\", "/").split("/").forEach((part) => {
      if (!part || part === ".") return;
      if (part === "..") parts.pop();
      else parts.push(part);
    });
    return parts.join("/");
  }

  function dirname(path) {
    const parts = path.split("/");
    parts.pop();
    return parts.join("/");
  }

  function slugify(text) {
    return String(text)
      .toLocaleLowerCase()
      .replace(/<[^>]+>/g, "")
      .replace(/`([^`]*)`/g, "$1")
      .replace(/[^\p{Letter}\p{Number}\s_-]/gu, "")
      .trim()
      .replace(/\s+/g, "-");
  }

  function routeFor(stage, path) {
    if (path.endsWith("/README.md")) return `#/stage/${stage}`;
    if (path === "README.md") return "#/";
    const base = path.split("/").pop().replace(/\.md$/i, "").toLocaleLowerCase();
    return `#/read/${stage}/${encodeURIComponent(base)}`;
  }

  function parseBook(markdown) {
    const stageBuckets = { basic: [], "ccar-f": [], "ccar-p": [] };
    const resources = [];
    const overviewPaths = {};
    let section = "";
    let group = "";

    for (const line of markdown.split(/\r?\n/)) {
      const heading = line.match(/^##\s+(.+)$/);
      if (heading) {
        const title = heading[1];
        if (title.includes("第一冊")) section = "basic";
        else if (title.includes("第二冊")) section = "ccar-f";
        else if (title.includes("第三冊")) section = "ccar-p";
        else if (title.includes("附錄")) section = "resources";
        else section = "";
        group = "";
        continue;
      }
      const subheading = line.match(/^###\s+(.+)$/);
      if (subheading) {
        group = subheading[1].trim();
        continue;
      }
      const link = line.match(/^\d+\.\s+\[([^\]]+)]\(([^)#]+\.md)(?:#[^)]+)?\)/);
      if (!link || !section) continue;
      const item = { title: link[1], path: normalizePath(link[2]) };
      if (section === "resources") {
        const id = item.path.replace(/\.md$/i, "").toLocaleLowerCase();
        resources.push({ ...item, id, stage: "resources", route: `#/read/resources/${id}` });
      } else if (item.path.endsWith("/README.md")) {
        overviewPaths[section] = item.path;
      } else {
        const index = stageBuckets[section].length + 1;
        stageBuckets[section].push({
          ...item,
          index,
          group,
          id: item.path.replace(/\.md$/i, "").toLocaleLowerCase(),
          stage: section,
          route: routeFor(section, item.path)
        });
      }
    }

    const stages = Object.entries(STAGES).map(([id, meta]) => ({
      id,
      ...meta,
      overviewPath: overviewPaths[id],
      chapters: stageBuckets[id]
    }));
    return { stages, resources };
  }

  async function fetchText(path) {
    const response = await fetch(`${DOCS_ROOT}${path}`, { cache: "no-cache" });
    if (!response.ok) throw new Error(`${path}: HTTP ${response.status}`);
    return response.text();
  }

  async function initialize() {
    try {
      const book = await fetchText("BOOK.md");
      app.curriculum = parseBook(book);
      if (app.curriculum.stages.some((stage) => stage.chapters.length === 0)) {
        throw new Error("BOOK.md 無法解析出完整三階段課程");
      }

      for (const stage of app.curriculum.stages) {
        if (stage.overviewPath) {
          const overviewEntry = {
            stage: stage.id,
            route: `#/read/${stage.id}/overview`,
            stageRoute: `#/stage/${stage.id}`,
            title: `${stage.short} 導覽`,
            path: stage.overviewPath,
            isOverview: true
          };
          app.pathMap.set(stage.overviewPath.toLocaleLowerCase(), overviewEntry);
          app.routeMap.set(overviewEntry.route, overviewEntry);
        }
        stage.chapters.forEach((entry) => {
          app.pathMap.set(entry.path.toLocaleLowerCase(), entry);
          app.routeMap.set(entry.route, entry);
        });
      }
      app.pathMap.set("readme.md", { route: "#/", path: "README.md", isOverview: true });
      app.curriculum.resources.forEach((entry) => {
        app.pathMap.set(entry.path.toLocaleLowerCase(), entry);
        app.routeMap.set(entry.route, entry);
      });

      const allEntries = [
        ...app.curriculum.stages.flatMap((stage) => stage.chapters),
        ...app.curriculum.resources
      ];
      const loaded = await Promise.allSettled(
        allEntries.map(async (entry) => {
          const text = await fetchText(entry.path);
          app.content.set(entry.path, text);
          return { entry, text };
        })
      );
      const failures = loaded.filter((result) => result.status === "rejected");
      if (failures.length) {
        console.warn("Some content could not be preloaded:", failures);
      }
      const successful = loaded.filter((result) => result.status === "fulfilled").map((result) => result.value);
      app.searchIndex = buildSearchIndex(successful);
      const glossaryRecord = successful.find(({ entry }) => entry.path === "GLOSSARY.md");
      if (glossaryRecord) app.glossary = parseGlossary(glossaryRecord.text);

      bindGlobalEvents();
      renderRoute();
    } catch (error) {
      console.error(error);
      renderFatal(error);
    }
  }

  function markdownToText(markdown) {
    return String(markdown)
      .replace(/```[\s\S]*?```/g, " ")
      .replace(/`([^`]+)`/g, "$1")
      .replace(/!\[([^\]]*)]\([^)]*\)/g, "$1")
      .replace(/\[([^\]]+)]\([^)]*\)/g, "$1")
      .replace(/^#{1,6}\s+/gm, "")
      .replace(/^>\s?/gm, "")
      .replace(/[*_~|]/g, " ")
      .replace(/\s+/g, " ")
      .trim();
  }

  function buildSearchIndex(records) {
    const index = [];
    records.forEach(({ entry, text }) => {
      let heading = entry.title;
      let buffer = [];
      const flush = () => {
        const body = markdownToText(buffer.join("\n"));
        if (body) {
          index.push({
            entry,
            heading,
            body,
            haystack: `${entry.title} ${heading} ${body}`.toLocaleLowerCase()
          });
        }
        buffer = [];
      };
      for (const line of text.split(/\r?\n/)) {
        const match = line.match(/^#{1,4}\s+(.+)$/);
        if (match) {
          flush();
          heading = markdownToText(match[1]);
        } else {
          buffer.push(line);
        }
      }
      flush();
    });
    return index;
  }

  function parseGlossary(markdown) {
    const terms = [];
    let current = null;
    for (const line of markdown.split(/\r?\n/)) {
      const heading = line.match(/^###\s+(.+)$/);
      if (heading) {
        if (current) {
          current.definition = markdownToText(current.lines.join("\n"));
          terms.push(current);
        }
        current = { term: markdownToText(heading[1]), lines: [] };
      } else if (current && !line.match(/^##\s+/)) {
        current.lines.push(line);
      }
    }
    if (current) {
      current.definition = markdownToText(current.lines.join("\n"));
      terms.push(current);
    }
    return terms.filter((term) => term.definition);
  }

  function parseRoute() {
    const hash = location.hash || "#/";
    const [path, queryString = ""] = hash.slice(1).split("?");
    const parts = path.split("/").filter(Boolean).map(decodeURIComponent);
    const query = new URLSearchParams(queryString);
    if (!parts.length) return { view: "home", hash };
    if (parts[0] === "stage" && STAGES[parts[1]]) return { view: "stage", stage: parts[1], hash };
    if (parts[0] === "glossary") return { view: "glossary", hash };
    if (parts[0] === "read" && parts.length >= 3) {
      const routeKey = `#/read/${parts[1]}/${encodeURIComponent(parts[2])}`;
      return { view: "read", entry: app.routeMap.get(routeKey), section: query.get("section") || "", hash };
    }
    return { view: "not-found", hash };
  }

  function navigate(route) {
    if (location.hash === route) {
      renderRoute();
    } else {
      location.hash = route;
    }
  }

  function renderRoute() {
    closeOverlay();
    disconnectReader();
    const route = parseRoute();
    setActiveNav(route);
    window.scrollTo({ top: 0, behavior: "instant" });

    if (route.view === "home") renderHome();
    else if (route.view === "stage") renderStage(route.stage);
    else if (route.view === "glossary") renderGlossary();
    else if (route.view === "read" && route.entry) renderReader(route.entry, route.section);
    else renderNotFound();

    app.main.focus({ preventScroll: true });
  }

  function setActiveNav(route) {
    document.querySelectorAll(".top-nav [data-route]").forEach((button) => {
      const target = button.dataset.route;
      const active = target === "#/" ? route.view === "home" : target === "#/glossary" && route.view === "glossary";
      if (active) button.setAttribute("aria-current", "page");
      else button.removeAttribute("aria-current");
    });
  }

  function coreEntries() {
    return app.curriculum.stages.flatMap((stage) => stage.chapters);
  }

  function isComplete(entry) {
    return app.state.completed.includes(entry.path);
  }

  function stageProgress(stage) {
    const complete = stage.chapters.filter(isComplete).length;
    return { complete, total: stage.chapters.length, percent: stage.chapters.length ? Math.round(complete / stage.chapters.length * 100) : 0 };
  }

  function overallProgress() {
    const entries = coreEntries();
    const complete = entries.filter(isComplete).length;
    return { complete, total: entries.length, percent: entries.length ? Math.round(complete / entries.length * 100) : 0 };
  }

  function continueEntry() {
    if (app.state.lastRoute) {
      const entry = app.routeMap.get(app.state.lastRoute.split("?")[0]);
      if (entry && entry.stage !== "resources") return entry;
    }
    return coreEntries().find((entry) => !isComplete(entry)) || coreEntries()[0];
  }

  function renderHome() {
    document.title = "Claude Architect 中文學習路徑";
    app.activeEntry = null;
    const overall = overallProgress();
    const next = continueEntry();
    const stageCards = app.curriculum.stages.map((stage) => {
      const progress = stageProgress(stage);
      return `
        <article class="stage-card" style="--stage-color:${stage.color}">
          <div class="stage-index">STAGE ${stage.number}</div>
          <h3>${escapeHtml(stage.short)} · ${escapeHtml(stage.name)}</h3>
          <div class="stage-en">${escapeHtml(stage.en)}</div>
          <p class="stage-description">${escapeHtml(stage.description)}</p>
          <div class="stage-meta">${stage.meta.map((item) => `<span class="pill">${escapeHtml(item)}</span>`).join("")}</div>
          <div class="stage-progress-label"><span>${progress.complete} / ${progress.total} 已完成</span><span>${progress.percent}%</span></div>
          <div class="progress-track"><div class="progress-fill" style="--progress:${progress.percent}%"></div></div>
          <a class="stage-link" href="#/stage/${stage.id}" aria-label="進入 ${escapeAttr(stage.short)} 課程"></a>
        </article>`;
    }).join("");

    const bookmarks = app.state.bookmarks.slice(0, 5);
    const completedStages = app.curriculum.stages.filter((stage) => stageProgress(stage).percent === 100).length;
    app.main.innerHTML = `
      <div class="dashboard-shell">
        <aside class="dashboard-sidebar" aria-label="學習工作區導覽">
          <div class="side-label">LEARNING WORKSPACE</div>
          <a class="dashboard-nav active" href="#/"><span class="dashboard-nav-icon">⌂</span><span>學習總覽</span></a>
          <div class="dashboard-nav-group">
            <div class="side-label">CERTIFICATION PATH</div>
            ${app.curriculum.stages.map((stage) => {
              const progress = stageProgress(stage);
              return `<a class="dashboard-nav" href="#/stage/${stage.id}">
                <span class="dashboard-nav-index">${stage.number}</span>
                <span><strong>${escapeHtml(stage.short)}</strong><small>${escapeHtml(stage.name)}</small></span>
                <span class="dashboard-nav-progress">${progress.percent}%</span>
              </a>`;
            }).join("")}
          </div>
          <div class="dashboard-nav-group">
            <div class="side-label">RESOURCES</div>
            <a class="dashboard-nav" href="#/glossary"><span class="dashboard-nav-icon">A</span><span>中英術語表</span></a>
            <a class="dashboard-nav" href="#/read/resources/coverage"><span class="dashboard-nav-icon">✓</span><span>考綱覆蓋表</span></a>
            <a class="dashboard-nav" href="#/read/resources/sources"><span class="dashboard-nav-icon">↗</span><span>官方來源</span></a>
          </div>
          <div class="dashboard-sidebar-footer">進度只保存在目前瀏覽器</div>
        </aside>

        <section class="dashboard-main">
          <header class="dashboard-header">
            <div><p class="eyebrow">CLAUDE ARCHITECT · 2026</p><h1>學習總覽</h1><p>Basic、CCAR-F、CCAR-P 三階段中文認證課程</p></div>
            <button class="secondary-button dashboard-search" type="button" data-action="open-search">⌕ 搜尋所有教材 <kbd>/</kbd></button>
          </header>

          <section class="dashboard-summary" aria-label="學習摘要">
            <article class="continue-panel">
              <div><span class="summary-label">CONTINUE LEARNING</span><h2>${escapeHtml(next.title)}</h2><p>${escapeHtml(STAGES[next.stage].short)} · ${escapeHtml(next.path)}</p></div>
              <a class="primary-button" href="${next.route}">繼續閱讀 <span aria-hidden="true">→</span></a>
            </article>
            <article class="metric-card"><span class="summary-label">OVERALL</span><strong>${overall.percent}%</strong><span>${overall.complete} / ${overall.total} 章完成</span><div class="progress-track"><div class="progress-fill" style="--progress:${overall.percent}%"></div></div></article>
            <article class="metric-card"><span class="summary-label">STAGES</span><strong>${completedStages} / 3</strong><span>已完成階段</span><div class="metric-note">${overall.total - overall.complete} 章待學習</div></article>
          </section>

          <div class="section-heading"><div><p class="eyebrow">CERTIFICATION PATH</p><h2>三階段課程</h2></div><p>建議依序學習，但不限制進入。</p></div>
          <section class="stage-grid dashboard-stage-grid" aria-label="三階段課程">${stageCards}</section>

          <div class="section-heading"><div><p class="eyebrow">REFERENCE</p><h2>查核與複習資源</h2></div></div>
          <section class="resource-grid">
            <a class="resource-card" href="#/read/resources/coverage"><span class="resource-icon">✓</span><span><strong>考綱覆蓋表</strong><span>CCAR-F 30 項、CCAR-P 37 項</span></span></a>
            <a class="resource-card" href="#/glossary"><span class="resource-icon">A</span><span><strong>中英術語表</strong><span>${app.glossary.length} 個核心術語</span></span></a>
            <a class="resource-card" href="#/read/resources/sources"><span class="resource-icon">↗</span><span><strong>官方來源</strong><span>文件版本與查核紀錄</span></span></a>
          </section>

          ${bookmarks.length ? `
            <div class="section-heading"><div><p class="eyebrow">BOOKMARKS</p><h2>最近書籤</h2></div></div>
            <section class="bookmark-list">${renderBookmarks(bookmarks)}</section>` : ""}

          <div class="home-actions"><button class="secondary-button danger-button" type="button" data-action="reset-progress">重設本機學習資料</button></div>
        </section>
      </div>`;
  }

  function renderBookmarks(bookmarks) {
    return bookmarks.map((bookmark, index) => `
      <div class="bookmark-row">
        <div><a href="${escapeAttr(bookmark.route)}">${escapeHtml(bookmark.label)}</a><span>${escapeHtml(bookmark.chapter)}</span></div>
        <button type="button" data-action="remove-bookmark" data-bookmark-index="${index}" aria-label="移除書籤">×</button>
      </div>`).join("");
  }

  function renderStage(stageId) {
    const stage = app.curriculum.stages.find((item) => item.id === stageId);
    if (!stage) return renderNotFound();
    document.title = `${stage.short} 課程｜Claude Architect`;
    app.activeEntry = null;
    const progress = stageProgress(stage);
    let lastGroup = null;
    const rows = stage.chapters.map((entry) => {
      const complete = isComplete(entry);
      const position = app.state.positions[entry.path]?.ratio || 0;
      const status = complete ? "已完成" : position > 0.02 ? `讀到 ${Math.round(position * 100)}%` : "尚未開始";
      let groupHeader = "";
      if (entry.group && entry.group !== lastGroup) {
        lastGroup = entry.group;
        groupHeader = `<h2 class="chapter-group">${escapeHtml(entry.group)}</h2>`;
      }
      return `${groupHeader}
        <a class="chapter-row ${complete ? "is-complete" : ""}" href="${entry.route}" aria-label="開啟 ${escapeAttr(entry.title)}">
          <div class="chapter-number">${complete ? "✓" : String(entry.index).padStart(2, "0")}</div>
          <div class="chapter-title">${escapeHtml(entry.title)}</div>
          <div class="chapter-status ${complete ? "complete" : ""}">${status}</div>
        </a>`;
    }).join("");
    app.main.innerHTML = `
      <div class="page-shell">
        <div class="breadcrumb"><a href="#/">學習路徑</a><span>/</span><span>${escapeHtml(stage.short)}</span></div>
        <header class="stage-page-header">
          <p class="eyebrow">STAGE ${stage.number} · ${escapeHtml(stage.en)}</p>
          <div class="stage-page-title">
            <div><h1>${escapeHtml(stage.short)} · ${escapeHtml(stage.name)}</h1><p>${escapeHtml(stage.description)}</p></div>
            <div class="stage-stat"><strong>${progress.percent}%</strong><span>${progress.complete} / ${progress.total} 章完成</span></div>
          </div>
        </header>
        <section class="chapter-list" aria-label="${escapeAttr(stage.short)} 章節">${rows}</section>
      </div>`;
  }

  function renderReader(entry, requestedSection = "") {
    const markdown = app.content.get(entry.path);
    if (!markdown) {
      fetchText(entry.path).then((text) => {
        app.content.set(entry.path, text);
        renderReader(entry, requestedSection);
      }).catch((error) => renderContentError(entry, error));
      return;
    }
    app.activeEntry = entry;
    app.state.lastRoute = entry.route;
    saveState();
    document.title = `${entry.title}｜Claude Architect`;

    const rendered = renderMarkdown(markdown);
    const stage = app.curriculum.stages.find((item) => item.id === entry.stage);
    const sequence = entry.stage === "resources" ? app.curriculum.resources : stage.chapters;
    const index = sequence.findIndex((item) => item.path === entry.path);
    const previous = index > 0 ? sequence[index - 1] : null;
    const next = index < sequence.length - 1 ? sequence[index + 1] : null;
    const complete = isComplete(entry);

    app.main.innerHTML = `
      <div class="reader-shell">
        <aside class="reader-sidebar" aria-label="課程目錄">${renderCourseSidebar(entry)}</aside>
        <div class="reader-main">
          <div class="breadcrumb">
            <a href="#/">學習路徑</a><span>/</span>
            <a href="${entry.stage === "resources" ? "#/" : `#/stage/${entry.stage}`}">${escapeHtml(entry.stage === "resources" ? "附錄" : stage.short)}</a>
            <span>/</span><span>${escapeHtml(entry.title)}</span>
          </div>
          <article class="reader-card">
            <div class="reader-toolbar">
              <div class="toolbar-actions">
                <button type="button" data-action="bookmark-position" title="收藏目前段落">☆ <span>書籤</span></button>
                <button type="button" data-action="print-page" title="列印本章">⎙ <span>列印</span></button>
              </div>
            </div>
            <div class="article-content">${rendered.html}</div>
            <footer class="article-footer">
              ${previous ? `<a class="article-nav previous" href="${previous.route}">←<br>${escapeHtml(previous.title)}</a>` : "<span></span>"}
              ${entry.stage !== "resources" && !entry.isOverview ? `<button class="complete-button ${complete ? "completed" : ""}" type="button" data-action="toggle-complete">${complete ? "✓ 已完成" : "標記完成"}</button>` : "<span></span>"}
              ${next ? `<a class="article-nav next" href="${next.route}">→<br>${escapeHtml(next.title)}</a>` : "<span></span>"}
            </footer>
          </article>
        </div>
        <aside class="reader-outline" aria-label="本章大綱">
          <div class="side-label">ON THIS PAGE</div>
          <nav class="outline-list">${renderOutline(rendered.headings, entry)}</nav>
          <div class="outline-tools">
            <button type="button" data-action="bookmark-position">☆ 收藏目前段落</button>
            <button type="button" data-route="#/glossary">A 中英術語表</button>
            <button type="button" data-action="open-search">⌕ 搜尋所有教材</button>
          </div>
        </aside>
      </div>`;

    postProcessArticle(entry, rendered.headings);
    requestAnimationFrame(() => restoreReadingPosition(entry, requestedSection));
  }

  function renderCourseSidebar(activeEntry) {
    let html = `<div class="side-label">COURSE CONTENTS</div>`;
    app.curriculum.stages.forEach((stage) => {
      html += `<section class="side-stage"><button class="side-stage-title" type="button" data-route="#/stage/${stage.id}"><span>${escapeHtml(stage.short)}</span><span>${stageProgress(stage).percent}%</span></button><div class="side-chapters">`;
      let lastGroup = null;
      stage.chapters.forEach((entry) => {
        if (entry.group && entry.group !== lastGroup) {
          lastGroup = entry.group;
          html += `<div class="side-chapter-group">${escapeHtml(entry.group)}</div>`;
        }
        const complete = isComplete(entry);
        html += `<a class="side-chapter ${complete ? "complete" : ""} ${entry.path === activeEntry.path ? "active" : ""}" href="${entry.route}">
          <span class="side-check">${complete ? "●" : "○"}</span><span>${escapeHtml(entry.title)}</span></a>`;
      });
      html += `</div></section>`;
    });
    return html;
  }

  function renderOutline(headings, entry) {
    return headings
      .filter((heading) => heading.level === 2 || heading.level === 3)
      .map((heading) => `<a class="outline-link level-${heading.level}" href="${entry.route}?section=${encodeURIComponent(heading.id)}" data-section="${escapeAttr(heading.id)}">${escapeHtml(heading.text)}</a>`)
      .join("");
  }

  function renderMarkdown(markdown) {
    const lines = markdown.replace(/\r/g, "").split("\n");
    const headings = [];
    const slugCounts = new Map();
    const output = [];
    let paragraph = [];
    let i = 0;

    const flushParagraph = () => {
      if (!paragraph.length) return;
      output.push(`<p>${inlineMarkdown(paragraph.join(" ").trim())}</p>`);
      paragraph = [];
    };

    while (i < lines.length) {
      const line = lines[i];
      if (line.startsWith("```")) {
        flushParagraph();
        const language = line.slice(3).trim() || "text";
        const code = [];
        i += 1;
        while (i < lines.length && !lines[i].startsWith("```")) {
          code.push(lines[i]);
          i += 1;
        }
        output.push(`<div class="code-block"><span class="code-language">${escapeHtml(language)}</span><button class="copy-code" type="button" data-action="copy-code">複製</button><pre><code>${escapeHtml(code.join("\n"))}</code></pre></div>`);
        i += 1;
        continue;
      }

      const heading = line.match(/^(#{1,6})\s+(.+?)\s*#*$/);
      if (heading) {
        flushParagraph();
        const level = heading[1].length;
        const text = markdownToText(heading[2]);
        let id = slugify(text) || `section-${headings.length + 1}`;
        const count = slugCounts.get(id) || 0;
        slugCounts.set(id, count + 1);
        if (count) id = `${id}-${count}`;
        headings.push({ level, text, id });
        output.push(`<h${level} id="${escapeAttr(id)}"><a class="heading-anchor" href="#${escapeAttr(id)}">${inlineMarkdown(heading[2])}</a></h${level}>`);
        i += 1;
        continue;
      }

      if (/^\s*(---+|\*\*\*+)\s*$/.test(line)) {
        flushParagraph();
        output.push("<hr>");
        i += 1;
        continue;
      }

      if (line.trim().startsWith(">")) {
        flushParagraph();
        const quote = [];
        while (i < lines.length && lines[i].trim().startsWith(">")) {
          quote.push(lines[i].replace(/^\s*>\s?/, ""));
          i += 1;
        }
        output.push(`<blockquote><p>${inlineMarkdown(quote.join(" "))}</p></blockquote>`);
        continue;
      }

      if (isTableHeader(lines, i)) {
        flushParagraph();
        const header = splitTableRow(lines[i]);
        i += 2;
        const rows = [];
        while (i < lines.length && /^\s*\|.*\|\s*$/.test(lines[i])) {
          rows.push(splitTableRow(lines[i]));
          i += 1;
        }
        const width = Math.max(header.length, ...rows.map((row) => row.length));
        output.push(`<div class="table-wrap"><table><thead><tr>${Array.from({ length: width }, (_, col) => `<th>${inlineMarkdown(header[col] || "")}</th>`).join("")}</tr></thead><tbody>${rows.map((row) => `<tr>${Array.from({ length: width }, (_, col) => `<td>${inlineMarkdown(row[col] || "")}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`);
        continue;
      }

      const listMatch = line.match(/^(\s*)([-*+]|\d+\.)\s+(.+)$/);
      if (listMatch) {
        flushParagraph();
        const ordered = /\d+\./.test(listMatch[2]);
        const items = [];
        while (i < lines.length) {
          const item = lines[i].match(/^(\s*)([-*+]|\d+\.)\s+(.+)$/);
          if (!item || /\d+\./.test(item[2]) !== ordered) break;
          let text = item[3];
          i += 1;
          while (i < lines.length && lines[i].trim() && !lines[i].match(/^(\s*)([-*+]|\d+\.)\s+/) && !lines[i].match(/^#{1,6}\s+/)) {
            text += ` ${lines[i].trim()}`;
            i += 1;
          }
          items.push(`<li>${inlineMarkdown(text)}</li>`);
        }
        const tag = ordered ? "ol" : "ul";
        output.push(`<${tag}>${items.join("")}</${tag}>`);
        continue;
      }

      if (!line.trim()) {
        flushParagraph();
        i += 1;
        continue;
      }

      paragraph.push(line.trim());
      i += 1;
    }
    flushParagraph();
    return { html: output.join("\n"), headings };
  }

  function inlineMarkdown(text) {
    const codeTokens = [];
    let value = String(text).replace(/`([^`]+)`/g, (_, code) => {
      const token = `\u0000CODE${codeTokens.length}\u0000`;
      codeTokens.push(`<code>${escapeHtml(code)}</code>`);
      return token;
    });
    value = escapeHtml(value);
    value = value.replace(/\[([^\]]+)]\(([^)\s]+)(?:\s+&quot;([^&]*)&quot;)?\)/g, (_, label, href, title) => {
      const titleAttr = title ? ` title="${escapeAttr(title)}"` : "";
      return `<a href="${escapeAttr(safeHref(href))}"${titleAttr}>${label}</a>`;
    });
    value = value
      .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
      .replace(/__([^_]+)__/g, "<strong>$1</strong>")
      .replace(/~~([^~]+)~~/g, "<del>$1</del>")
      .replace(/(^|[\s（(])\*([^*\n]+)\*(?=$|[\s，。；：、）)])/g, "$1<em>$2</em>");
    codeTokens.forEach((html, index) => {
      value = value.replace(`\u0000CODE${index}\u0000`, html);
    });
    return value;
  }

  function isTableHeader(lines, index) {
    return /^\s*\|.*\|\s*$/.test(lines[index] || "") &&
      /^\s*\|?\s*:?-{3,}/.test(lines[index + 1] || "");
  }

  function splitTableRow(line) {
    return line.trim().replace(/^\|/, "").replace(/\|$/, "").split(/(?<!\\)\|/).map((cell) => cell.trim().replaceAll("\\|", "|"));
  }

  function postProcessArticle(entry, headings) {
    const article = document.querySelector(".article-content");
    if (!article) return;
    article.querySelectorAll("a[href]").forEach((link) => {
      const href = link.getAttribute("href");
      if (!href) return;
      if (/^https?:\/\//i.test(href)) {
        link.target = "_blank";
        link.rel = "noopener noreferrer";
        return;
      }
      if (/^mailto:/i.test(href)) return;
      if (href.startsWith("#")) {
        link.addEventListener("click", (event) => {
          const target = document.getElementById(decodeURIComponent(href.slice(1)));
          if (target) {
            event.preventDefault();
            history.replaceState(null, "", `${entry.route}?section=${encodeURIComponent(target.id)}`);
            target.scrollIntoView({ behavior: "smooth" });
          }
        });
        return;
      }
      const [rawPath, fragment = ""] = href.split("#");
      const resolved = normalizePath(`${dirname(entry.path)}/${decodeURIComponent(rawPath)}`);
      const targetEntry = app.pathMap.get(resolved.toLocaleLowerCase());
      if (targetEntry) {
        const route = fragment
          ? `${targetEntry.route}?section=${encodeURIComponent(fragment)}`
          : targetEntry.isOverview && targetEntry.stageRoute
            ? targetEntry.stageRoute
            : targetEntry.route;
        link.setAttribute("href", route);
      }
    });
    setupReaderObservers(entry, headings);
  }

  function restoreReadingPosition(entry, requestedSection) {
    if (requestedSection) {
      const target = document.getElementById(requestedSection);
      if (target) target.scrollIntoView({ behavior: "instant" });
      return;
    }
    const position = app.state.positions[entry.path];
    if (!position?.ratio) return;
    const article = document.querySelector(".reader-card");
    if (!article) return;
    const top = article.getBoundingClientRect().top + window.scrollY;
    const max = Math.max(0, article.offsetHeight - window.innerHeight + 100);
    window.scrollTo({ top: top + max * position.ratio, behavior: "instant" });
  }

  function setupReaderObservers(entry, headings) {
    const elements = headings.map((heading) => document.getElementById(heading.id)).filter(Boolean);
    if ("IntersectionObserver" in window) {
      app.observer = new IntersectionObserver((records) => {
        const visible = records.filter((record) => record.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top);
        if (visible.length) setActiveHeading(visible[0].target.id);
      }, { rootMargin: `-${parseInt(getComputedStyle(document.documentElement).getPropertyValue("--header-height"), 10) + 20}px 0px -72% 0px` });
      elements.forEach((element) => app.observer.observe(element));
    }
    window.addEventListener("scroll", handleReaderScroll, { passive: true });
    handleReaderScroll();
    if (elements.length) app.activeHeading = { id: elements[0].id, text: elements[0].textContent.trim() };
  }

  function setActiveHeading(id) {
    const element = document.getElementById(id);
    if (element) app.activeHeading = { id, text: element.textContent.replace(/\s+#$/, "").trim() };
    document.querySelectorAll(".outline-link").forEach((link) => link.classList.toggle("active", link.dataset.section === id));
  }

  function handleReaderScroll() {
    if (app.scrollFrame) return;
    app.scrollFrame = requestAnimationFrame(() => {
      app.scrollFrame = 0;
      const entry = app.activeEntry;
      const article = document.querySelector(".reader-card");
      if (!entry || !article) return;
      const rect = article.getBoundingClientRect();
      const start = window.scrollY + rect.top;
      const max = Math.max(1, article.offsetHeight - window.innerHeight + 100);
      const ratio = Math.min(1, Math.max(0, (window.scrollY - start) / max));
      app.routeProgress.style.width = `${Math.round(ratio * 100)}%`;
      app.state.positions[entry.path] = {
        ratio: Math.round(ratio * 1000) / 1000,
        heading: app.activeHeading?.id || "",
        updatedAt: Date.now()
      };
      saveState();
    });
  }

  function disconnectReader() {
    if (app.observer) app.observer.disconnect();
    app.observer = null;
    window.removeEventListener("scroll", handleReaderScroll);
    app.routeProgress.style.width = "0";
    app.activeEntry = null;
    app.activeHeading = null;
  }

  function renderGlossary(filter = "") {
    document.title = "中英術語表｜Claude Architect";
    app.activeEntry = null;
    const normalized = filter.trim().toLocaleLowerCase();
    const terms = normalized ? app.glossary.filter((term) => `${term.term} ${term.definition}`.toLocaleLowerCase().includes(normalized)) : app.glossary;
    const letters = [...new Set(app.glossary.map((term) => (term.term.match(/[A-Za-z]/)?.[0] || "#").toUpperCase()))].sort();
    app.main.innerHTML = `
      <div class="page-shell">
        <div class="breadcrumb"><a href="#/">學習路徑</a><span>/</span><span>術語表</span></div>
        <header class="stage-page-header"><p class="eyebrow">GLOSSARY · ${app.glossary.length} TERMS</p><div class="stage-page-title"><div><h1>中英術語表</h1><p>保留官方文件與考試常見英文詞，搭配繁體中文解釋。輸入中文或英文皆可搜尋。</p></div></div></header>
        <div class="glossary-layout">
          <aside class="glossary-panel">
            <label class="field-label" for="glossary-filter">搜尋術語與定義</label>
            <input id="glossary-filter" class="text-input" type="search" value="${escapeAttr(filter)}" placeholder="例如：MCP、最小權限" autocomplete="off">
            <div class="alpha-list">${letters.map((letter) => `<button type="button" data-action="filter-glossary" data-filter="${letter}">${letter}</button>`).join("")}</div>
          </aside>
          <section class="glossary-list" aria-live="polite">
            ${terms.length ? terms.map((term) => `<article class="term-card"><h2>${highlight(term.term, normalized)}</h2><p>${highlight(term.definition, normalized)}</p></article>`).join("") : `<div class="empty-state"><h2>找不到相符術語</h2><p>請改用較短的中文或英文關鍵字。</p></div>`}
          </section>
        </div>
      </div>`;
    const input = document.querySelector("#glossary-filter");
    if (input) {
      input.addEventListener("input", debounce(() => renderGlossary(input.value), 160));
      if (filter) {
        input.focus();
        input.setSelectionRange(filter.length, filter.length);
      }
    }
  }

  function renderContentError(entry, error) {
    document.title = "教材載入失敗｜Claude Architect";
    app.main.innerHTML = `<div class="page-shell"><div class="error-state"><p class="eyebrow">CONTENT ERROR</p><h1>無法載入「${escapeHtml(entry.title)}」</h1><p>${escapeHtml(error.message)}</p><button class="primary-button" type="button" data-route="${entry.route}">重新載入</button></div></div>`;
  }

  function renderNotFound() {
    document.title = "找不到頁面｜Claude Architect";
    app.main.innerHTML = `<div class="page-shell"><div class="error-state"><p class="eyebrow">404 · NOT FOUND</p><h1>找不到這個學習頁面</h1><p>網址可能已變更，請回到三階段學習路徑。</p><button class="primary-button" type="button" data-route="#/">返回首頁</button></div></div>`;
  }

  function renderFatal(error) {
    document.title = "網站載入失敗｜Claude Architect";
    app.main.innerHTML = `<div class="page-shell"><div class="error-state"><p class="eyebrow">INITIALIZATION ERROR</p><h1>學習網站無法啟動</h1><p>${escapeHtml(error.message)}</p><p>請確認網站是透過 HTTP server 開啟，而不是直接使用 file URL。</p><button class="primary-button" type="button" data-action="reload-page">重新載入</button></div></div>`;
  }

  function openSearch(initial = "") {
    app.searchSelection = 0;
    app.overlay.innerHTML = `
      <div class="overlay" data-action="close-overlay">
        <section class="search-dialog" role="dialog" aria-modal="true" aria-label="搜尋所有教材">
          <div class="search-box"><span aria-hidden="true">⌕</span><input id="global-search" type="search" value="${escapeAttr(initial)}" placeholder="搜尋 19 章教材與附錄…" autocomplete="off"><button class="search-close" type="button" data-action="close-overlay" aria-label="關閉搜尋">ESC</button></div>
          <div id="search-results" class="search-results"><div class="search-hint">輸入中文或英文關鍵字；使用 ↑ ↓ 選擇，Enter 開啟。</div></div>
        </section>
      </div>`;
    const input = document.querySelector("#global-search");
    input.focus();
    const update = () => renderSearchResults(input.value);
    input.addEventListener("input", debounce(update, 100));
    input.addEventListener("keydown", handleSearchKeys);
    if (initial) update();
  }

  function renderSearchResults(query) {
    const container = document.querySelector("#search-results");
    if (!container) return;
    const tokens = query.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
    if (!tokens.length) {
      container.innerHTML = `<div class="search-hint">輸入中文或英文關鍵字；使用 ↑ ↓ 選擇，Enter 開啟。</div>`;
      return;
    }
    const results = app.searchIndex
      .map((record) => {
        if (!tokens.every((token) => record.haystack.includes(token))) return null;
        let score = 0;
        const title = `${record.entry.title} ${record.heading}`.toLocaleLowerCase();
        tokens.forEach((token) => {
          if (title.includes(token)) score += 8;
          score += Math.min(5, record.haystack.split(token).length - 1);
        });
        return { ...record, score };
      })
      .filter(Boolean)
      .sort((a, b) => b.score - a.score)
      .slice(0, 20);
    app.searchSelection = Math.min(app.searchSelection, Math.max(0, results.length - 1));
    if (!results.length) {
      container.innerHTML = `<div class="search-hint">找不到「${escapeHtml(query)}」。請縮短關鍵字或改用英文術語。</div>`;
      return;
    }
    container.innerHTML = results.map((result, index) => {
      const snippet = searchSnippet(result.body, tokens);
      const section = slugify(result.heading);
      const route = section ? `${result.entry.route}?section=${encodeURIComponent(section)}` : result.entry.route;
      const stageLabel = result.entry.stage === "resources" ? "附錄" : STAGES[result.entry.stage].short;
      return `<button class="search-result ${index === app.searchSelection ? "active" : ""}" type="button" data-search-route="${escapeAttr(route)}">
        <span class="search-result-meta">${escapeHtml(stageLabel)} · ${escapeHtml(result.entry.title)}</span>
        <strong>${highlight(result.heading, tokens.join(" "))}</strong>
        <p>${highlight(snippet, tokens.join(" "))}</p>
      </button>`;
    }).join("");
  }

  function searchSnippet(body, tokens) {
    const lower = body.toLocaleLowerCase();
    const positions = tokens.map((token) => lower.indexOf(token)).filter((position) => position >= 0);
    const start = positions.length ? Math.max(0, Math.min(...positions) - 55) : 0;
    const snippet = body.slice(start, start + 180);
    return `${start ? "…" : ""}${snippet}${start + 180 < body.length ? "…" : ""}`;
  }

  function highlight(text, query) {
    const safe = escapeHtml(text);
    const tokens = String(query).trim().split(/\s+/).filter(Boolean).map((token) => token.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
    if (!tokens.length) return safe;
    return safe.replace(new RegExp(`(${tokens.join("|")})`, "gi"), "<mark>$1</mark>");
  }

  function handleSearchKeys(event) {
    const results = [...document.querySelectorAll("[data-search-route]")];
    if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      event.preventDefault();
      if (!results.length) return;
      const delta = event.key === "ArrowDown" ? 1 : -1;
      app.searchSelection = (app.searchSelection + delta + results.length) % results.length;
      results.forEach((result, index) => result.classList.toggle("active", index === app.searchSelection));
      results[app.searchSelection].scrollIntoView({ block: "nearest" });
    } else if (event.key === "Enter" && results.length) {
      event.preventDefault();
      navigate(results[app.searchSelection].dataset.searchRoute);
    }
  }

  function toggleCourseDrawer() {
    if (document.querySelector(".mobile-drawer")) {
      closeOverlay();
      return;
    }
    const active = app.activeEntry || {};
    app.overlay.innerHTML = `<div class="drawer-backdrop" data-action="close-overlay"></div><aside class="mobile-drawer" aria-label="課程目錄">${renderCourseSidebar(active)}</aside>`;
    document.querySelector('[data-action="toggle-course-nav"]')?.setAttribute("aria-expanded", "true");
  }

  function closeOverlay() {
    app.overlay.innerHTML = "";
    document.querySelector('[data-action="toggle-course-nav"]')?.setAttribute("aria-expanded", "false");
  }

  function toggleComplete(entry) {
    if (!entry || entry.stage === "resources") return;
    const completed = new Set(app.state.completed);
    if (completed.has(entry.path)) {
      completed.delete(entry.path);
      toast("已取消完成標記");
    } else {
      completed.add(entry.path);
      toast("本章已標記完成");
    }
    app.state.completed = [...completed];
    saveState();
    renderReader(entry, app.activeHeading?.id || "");
  }

  function addBookmark() {
    const entry = app.activeEntry;
    if (!entry) return;
    const heading = app.activeHeading || { id: "", text: entry.title };
    const route = heading.id ? `${entry.route}?section=${encodeURIComponent(heading.id)}` : entry.route;
    const key = `${entry.path}#${heading.id}`;
    const existing = app.state.bookmarks.findIndex((bookmark) => bookmark.key === key);
    if (existing >= 0) {
      app.state.bookmarks.splice(existing, 1);
      toast("已移除這個書籤");
    } else {
      app.state.bookmarks.unshift({
        key,
        route,
        label: heading.text,
        chapter: entry.title,
        createdAt: Date.now()
      });
      app.state.bookmarks = app.state.bookmarks.slice(0, 50);
      toast("已收藏目前段落");
    }
    saveState();
  }

  function resetProgress() {
    if (!confirm("確定要清除所有完成進度、閱讀位置與書籤嗎？此動作無法復原。")) return;
    app.state = defaultState();
    try { localStorage.removeItem(STORAGE_KEY); } catch {}
    toast("本機學習資料已清除");
    renderRoute();
  }

  function toast(message) {
    const element = document.createElement("div");
    element.className = "toast";
    element.textContent = message;
    app.toastRoot.appendChild(element);
    setTimeout(() => element.remove(), 2500);
  }

  async function copyCode(button) {
    const code = button.closest(".code-block")?.querySelector("code")?.textContent || "";
    try {
      await navigator.clipboard.writeText(code);
      button.textContent = "已複製";
      setTimeout(() => { button.textContent = "複製"; }, 1300);
    } catch {
      toast("無法存取剪貼簿");
    }
  }

  function bindGlobalEvents() {
    window.addEventListener("hashchange", renderRoute);
    document.addEventListener("click", (event) => {
      const routeTarget = event.target.closest("[data-route]");
      if (routeTarget) {
        event.preventDefault();
        navigate(routeTarget.dataset.route);
        return;
      }
      const searchTarget = event.target.closest("[data-search-route]");
      if (searchTarget) {
        event.preventDefault();
        navigate(searchTarget.dataset.searchRoute);
        return;
      }
      const actionTarget = event.target.closest("[data-action]");
      if (!actionTarget) return;
      const action = actionTarget.dataset.action;
      if (action === "open-search") openSearch();
      else if (action === "close-overlay" && (event.target === actionTarget || actionTarget.classList.contains("search-close"))) closeOverlay();
      else if (action === "toggle-course-nav") toggleCourseDrawer();
      else if (action === "toggle-complete") toggleComplete(app.activeEntry);
      else if (action === "bookmark-position") addBookmark();
      else if (action === "print-page") window.print();
      else if (action === "copy-code") copyCode(actionTarget);
      else if (action === "reset-progress") resetProgress();
      else if (action === "reload-page") location.reload();
      else if (action === "filter-glossary") renderGlossary(actionTarget.dataset.filter || "");
      else if (action === "remove-bookmark") {
        app.state.bookmarks.splice(Number(actionTarget.dataset.bookmarkIndex), 1);
        saveState();
        renderHome();
      }
    });
    document.addEventListener("keydown", (event) => {
      if (event.key === "/" && !event.ctrlKey && !event.metaKey && !["INPUT", "TEXTAREA"].includes(document.activeElement?.tagName)) {
        event.preventDefault();
        openSearch();
      } else if (event.key === "Escape") {
        closeOverlay();
      }
    });
  }

  function debounce(fn, delay) {
    let timer;
    return (...args) => {
      clearTimeout(timer);
      timer = setTimeout(() => fn(...args), delay);
    };
  }

  initialize();
})();
