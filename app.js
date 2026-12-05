(function () {
  "use strict";
  const $ = (s) => document.querySelector(s);
  const state = {
    catalog: [],
    work: null,
    ch: 1,
    mode: "bi", // "orig" | "bi"
    lex: { latin: null, greek: null, ang: null, sga: null, wlm: null },
    forms: { latin: null, greek: null, ang: null, sga: null, wlm: null },
    activeWord: null,
    cardTab: "dict",
    filterLang: localStorage.getItem("gc-flt-lang") || "all",
    filterLevel: localStorage.getItem("gc-flt-lvl") || "all",
    filterCol: localStorage.getItem("gc-flt-col") || "all",
    onlyWorkbook: localStorage.getItem("gc-flt-wb") === "1",
  };

  const cache = {};
  function getJSON(url) {
    if (!cache[url]) cache[url] = fetch(url).then((r) => { if (!r.ok) throw new Error(url); return r.json(); });
    return cache[url];
  }

  // Theme & text size
  const savedTheme = localStorage.getItem("gc-theme") || "light";
  document.documentElement.dataset.theme = savedTheme;
  const SIZES = { sm: "1.06rem", md: "1.24rem", lg: "1.42rem", xl: "1.64rem" };
  let curSize = localStorage.getItem("gc-size") || "md";
  document.documentElement.style.setProperty("--fs", SIZES[curSize] || SIZES.md);

  $("#themeBtn").addEventListener("click", () => {
    const nxt = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
    document.documentElement.dataset.theme = nxt;
    localStorage.setItem("gc-theme", nxt);
  });

  $("#sizeBtn").addEventListener("click", (e) => {
    e.stopPropagation();
    $("#sizePop").hidden = !$("#sizePop").hidden;
  });
  $("#sizePop").addEventListener("click", (e) => {
    const b = e.target.closest("button[data-sz]");
    if (!b) return;
    curSize = b.dataset.sz;
    localStorage.setItem("gc-size", curSize);
    document.documentElement.style.setProperty("--fs", SIZES[curSize]);
    $("#sizePop").querySelectorAll("button").forEach((x) => x.classList.toggle("on", x === b));
    $("#sizePop").hidden = true;
  });
  document.addEventListener("click", () => { $("#sizePop").hidden = true; });

  // Drawer
  function toggleDrawer(open) {
    $("#drawer").classList.toggle("open", open);
    $("#drawer").setAttribute("aria-hidden", String(!open));
    $("#scrim").hidden = !open;
  }
  $("#menuBtn").addEventListener("click", () => toggleDrawer(true));
  $("#closeDrawer").addEventListener("click", () => toggleDrawer(false));
  $("#scrim").addEventListener("click", () => toggleDrawer(false));

  // Chapter modal
  $("#chPicker").addEventListener("click", () => {
    if (!state.work) return;
    $("#chModalTitle").textContent = state.work.title + " — Chapters";
    const grid = $("#chGrid");
    grid.innerHTML = "";
    state.work.chapters.forEach((c) => {
      const b = document.createElement("button");
      b.textContent = c;
      if (c === state.ch) b.className = "on";
      b.addEventListener("click", () => {
        $("#chModal").hidden = true;
        location.hash = `#/read/${state.work.id}/${c}`;
      });
      grid.appendChild(b);
    });
    $("#chModal").hidden = false;
  });
  $("#closeChModal").addEventListener("click", () => { $("#chModal").hidden = true; });
  $("#chModal").addEventListener("click", (e) => { if (e.target === $("#chModal")) $("#chModal").hidden = true; });
  $("#prevCh").addEventListener("click", () => {
    if (!state.work) return;
    const i = state.work.chapters.indexOf(state.ch);
    if (i > 0) location.hash = `#/read/${state.work.id}/${state.work.chapters[i - 1]}`;
  });
  $("#nextCh").addEventListener("click", () => {
    if (!state.work) return;
    const i = state.work.chapters.indexOf(state.ch);
    if (i >= 0 && i < state.work.chapters.length - 1) location.hash = `#/read/${state.work.id}/${state.work.chapters[i + 1]}`;
  });
  $("#closeCard").addEventListener("click", () => {
    $("#cardPane").hidden = true;
    document.querySelectorAll(".w.on").forEach((el) => el.classList.remove("on"));
  });

  function renderDrawer() {
    const nav = $("#drawerNav");
    const beginners = state.catalog.filter((w) => w.level === "beginner");
    const inter = state.catalog.filter((w) => w.level !== "beginner");
    const langShort = (l) => l === "latin" ? "Lat" : l === "ang" ? "OE" : l === "sga" ? "OIr" : l === "wlm" ? "MWel" : "Gk";
    const itemHtml = (w) =>
      `<a class="drawer-link" href="#/read/${w.id}/${w.chapters[0]}"><span>${w.title}</span><small>${langShort(w.lang)}${w.workbookLessons ? ` · ${w.workbookLessons}L` : ""}</small></a>`;
    nav.innerHTML = `
      <a class="drawer-link" href="#/">Home &amp; Bookstore</a>
      <div class="drawer-sec">Beginner Shelf</div>
      ${beginners.map(itemHtml).join("")}
      <div class="drawer-sec">Intermediate Shelf</div>
      ${inter.map(itemHtml).join("")}
      <div class="drawer-sec">Workbooks</div>
      <a class="drawer-link" href="workbook/?course=john-grc"><span>Reading John (Greek)</span><small>Gk · 50</small></a>
      <a class="drawer-link" href="workbook/?course=john-lat"><span>Reading John (Latin)</span><small>Lat · 20</small></a>
      <a class="drawer-link" href="workbook/?course=caesar"><span>Reading Caesar</span><small>Lat · 47</small></a>
      <a class="drawer-link" href="workbook/?course=xenophon"><span>Reading Xenophon</span><small>Gk · 20</small></a>
      <a class="drawer-link" href="workbook/?course=didache"><span>Reading the Didache</span><small>Gk · 16</small></a>
      <a class="drawer-link" href="workbook/?course=old-english"><span>Reading Old English</span><small>OE · 12</small></a>
      <div class="drawer-sec">Info</div>
      <a class="drawer-link" href="#/about">About &amp; Licences</a>
      <a class="drawer-link" href="https://gallicantus.staticroostermedia.com" target="_blank" rel="noopener">Gallicantus Study Bible ↗</a>
    `;
    nav.querySelectorAll("a[href^='#']").forEach((a) => a.addEventListener("click", () => toggleDrawer(false)));
  }

  const SHELVES = [
    {
      id: "beginner",
      title: "Beginner — Foundations & Guided Reading",
      sub: "Start here. Clear prose paired with step-by-step inductive workbooks (Lesson · Forms · Words · Practice).",
    },
    {
      id: "intermediate",
      title: "Intermediate — Rhetoric & Philosophy",
      sub: "Richer classical syntax, courtroom speeches, and philosophical dialogue in tap-to-parse bilingual editions.",
    },
  ];

  const UPCOMING = [
    {
      title: "Fables (Graded Reader)",
      author: "Aesop",
      lang: "greek",
      level: "beginner",
      era: "Classical Greek · Graded",
      blurb: "Short 3–6 sentence stories — ideal first Greek reading practice.",
    },
    {
      title: "De Imitatione Christi (Book I)",
      author: "Thomas à Kempis",
      lang: "latin",
      level: "beginner",
      era: "Christian Latin · c. 1418",
      blurb: "Short, rhythmic, crystal-clear devotional chapters — a beloved gateway to Christian Latin.",
    },
    {
      title: "Iliad (Book I)",
      author: "Homer",
      lang: "advanced",
      langReal: "greek",
      level: "advanced",
      era: "Homeric Greek · c. 750 BC",
      blurb: "Paired with Clyde Pharr’s classic Homeric Greek inductive workbook.",
    },
  ];

  function renderWorkCard(w, shelfId) {
    const langLabel = w.lang === "latin" ? "Latin" : w.lang === "ang" ? "Old English" : w.lang === "sga" ? "Old Irish" : w.lang === "wlm" ? "Middle Welsh" : "Greek";
    const lvls = w.levels || [w.level];
    const isMulti = lvls.length > 1;
    const lvlLabel = isMulti
      ? "Beginner → Intermediate"
      : w.level === "beginner"
        ? "Beginner"
        : w.level === "intermediate"
          ? "Intermediate"
          : "Advanced";
    const lvlClass = shelfId === "intermediate" ? "intermediate" : w.level;
    const wbBadge = w.workbook
      ? `<span class="badge wb">Workbook · ${w.workbookLessons} Lessons${w.workbookComplete ? " ✓" : ""}</span>`
      : "";
    const jumpInter = shelfId === "intermediate" && w.workbook && w.intermediateLesson;
    const wbHref = jumpInter
      ? `workbook/?course=${w.workbook}&lesson=${w.intermediateLesson}`
      : `workbook/?course=${w.workbook}`;
    const wbBtnLabel = jumpInter
      ? `Start Intermediate (L.${w.intermediateLesson}) →`
      : "Open Workbook →";
    return `
      <article class="work-card">
        <div class="badge-row">
          <span class="badge ${w.lang}">${langLabel}</span>
          <span class="badge ${lvlClass}">${lvlLabel}</span>
          ${wbBadge}
        </div>
        <div class="work-era">${w.era}</div>
        <h2 class="work-title">${w.title}</h2>
        <p class="work-author">${w.author}</p>
        <p class="work-blurb">${w.blurb}</p>
        <div class="work-actions">
          ${w.workbook
            ? `<a class="btn primary" href="${wbHref}">${wbBtnLabel}</a>
               <a class="btn ghost" href="#/read/${w.id}/${w.chapters[0]}">Read Ch. 1</a>`
            : `<a class="btn primary" href="#/read/${w.id}/${w.chapters[0]}">Read Ch. 1 →</a>`}
        </div>
      </article>
    `;
  }

  function renderHome() {
    state.work = null;
    $("#navCenter").hidden = true;
    $("#modeStrip").hidden = true;
    $("#sizeBtn").hidden = true;
    $("#cardPane").hidden = true;

    const filtered = state.catalog.filter((w) => {
      const lvls = w.levels || [w.level];
      if (state.filterLang !== "all" && w.lang !== state.filterLang) return false;
      if (state.filterLevel !== "all" && !lvls.includes(state.filterLevel)) return false;
      if (state.filterCol !== "all" && w.collection !== state.filterCol) return false;
      if (state.onlyWorkbook && !w.workbook) return false;
      return true;
    });

    const shelvesToShow = state.filterLevel === "all"
      ? SHELVES
      : SHELVES.filter((sh) => sh.id === state.filterLevel);

    const shelvesHtml = shelvesToShow.map((sh) => {
      const books = filtered.filter((w) => {
        const lvls = w.levels || [w.level];
        if (state.filterLevel === "all") return w.level === sh.id;
        return lvls.includes(sh.id);
      });
      if (!books.length) return "";
      return `
        <section class="shelf-section">
          <div class="shelf-head">
            <div>
              <h2 class="shelf-title">${sh.title}</h2>
              <p class="shelf-sub">${sh.sub}</p>
            </div>
            <span class="shelf-count">${books.length} ${books.length === 1 ? "Title" : "Titles"}</span>
          </div>
          <div class="shelf-grid">${books.map((w) => renderWorkCard(w, sh.id)).join("")}</div>
        </section>
      `;
    }).join("");

    const showUpcoming = !state.onlyWorkbook && (state.filterLevel === "all" || state.filterLevel === "advanced");
    const upFiltered = UPCOMING.filter((u) => state.filterLang === "all" || (u.langReal || u.lang) === state.filterLang);
    const upcomingHtml = showUpcoming && upFiltered.length ? `
      <section class="shelf-section">
        <div class="shelf-head">
          <div>
            <h2 class="shelf-title">On the Roadmap — Expanding the Shelves</h2>
            <p class="shelf-sub">Next public-domain texts &amp; inductive workbooks planned for the library.</p>
          </div>
          <span class="shelf-count">Coming Soon</span>
        </div>
        <div class="shelf-grid">
          ${upFiltered.map((u) => `
            <article class="work-card upcoming">
              <div class="badge-row">
                <span class="badge ${u.langReal || u.lang}">${(u.langReal || u.lang) === "latin" ? "Latin" : "Greek"}</span>
                <span class="badge ${u.level}">${u.level}</span>
              </div>
              <div class="work-era">${u.era}</div>
              <h2 class="work-title">${u.title}</h2>
              <p class="work-author">${u.author}</p>
              <p class="work-blurb">${u.blurb}</p>
            </article>
          `).join("")}
        </div>
      </section>
    ` : "";

    $("#mainCol").innerHTML = `
      <section class="hero-banner">
        <div class="hero-eyebrow">Static Rooster Media · Classical Library</div>
        <h1 class="hero-title">Gallicantus Classics</h1>
        <p class="hero-sub">Browse by language and level — tap any word for meaning &amp; grammar, or study step-by-step with inductive workbooks.</p>
      </section>

      <div class="lib-filters" role="region" aria-label="Filter library">
        <div class="filter-group">
          <span class="filter-label">Language</span>
          <button type="button" class="filter-pill ${state.filterLang === "all" ? "on" : ""}" data-lang="all">All</button>
          <button type="button" class="filter-pill ${state.filterLang === "greek" ? "on" : ""}" data-lang="greek">Greek</button>
          <button type="button" class="filter-pill ${state.filterLang === "latin" ? "on" : ""}" data-lang="latin">Latin</button>
          <button type="button" class="filter-pill ${state.filterLang === "ang" ? "on" : ""}" data-lang="ang">Old English</button>
          <button type="button" class="filter-pill ${state.filterLang === "sga" ? "on" : ""}" data-lang="sga">Old Irish</button>
          <button type="button" class="filter-pill ${state.filterLang === "wlm" ? "on" : ""}" data-lang="wlm">Middle Welsh</button>
        </div>
        <div class="filter-group">
          <span class="filter-label">Level</span>
          <button type="button" class="filter-pill ${state.filterLevel === "all" ? "on" : ""}" data-lvl="all">All Levels</button>
          <button type="button" class="filter-pill ${state.filterLevel === "beginner" ? "on" : ""}" data-lvl="beginner">Beginner</button>
          <button type="button" class="filter-pill ${state.filterLevel === "intermediate" ? "on" : ""}" data-lvl="intermediate">Intermediate</button>
          <button type="button" class="filter-pill ${state.onlyWorkbook ? "on" : ""}" data-wb="1">Workbooks Only</button>
        </div>
        <div class="filter-group">
          <span class="filter-label">Shelf</span>
          <button type="button" class="filter-pill ${state.filterCol === "all" ? "on" : ""}" data-col="all">All</button>
          <button type="button" class="filter-pill ${state.filterCol === "christian" ? "on" : ""}" data-col="christian">Scripture &amp; Christian</button>
          <button type="button" class="filter-pill ${state.filterCol === "classical" ? "on" : ""}" data-col="classical">Classical</button>
        </div>
      </div>

      ${shelvesHtml || `<div class="lib-empty">No titles match these filters yet. Try switching to <strong>All Levels</strong> or turning off <strong>Workbooks Only</strong>.</div>`}
      ${upcomingHtml}
    `;

    $("#mainCol").querySelectorAll("button[data-lang]").forEach((b) => b.addEventListener("click", () => {
      state.filterLang = b.dataset.lang;
      localStorage.setItem("gc-flt-lang", state.filterLang);
      renderHome();
    }));
    $("#mainCol").querySelectorAll("button[data-lvl]").forEach((b) => b.addEventListener("click", () => {
      state.filterLevel = b.dataset.lvl;
      localStorage.setItem("gc-flt-lvl", state.filterLevel);
      renderHome();
    }));
    $("#mainCol").querySelectorAll("button[data-col]").forEach((b) => b.addEventListener("click", () => {
      state.filterCol = b.dataset.col;
      localStorage.setItem("gc-flt-col", state.filterCol);
      renderHome();
    }));
    $("#mainCol").querySelectorAll("button[data-wb]").forEach((b) => b.addEventListener("click", () => {
      state.onlyWorkbook = !state.onlyWorkbook;
      localStorage.setItem("gc-flt-wb", state.onlyWorkbook ? "1" : "0");
      renderHome();
    }));
  }

  function renderAbout() {
    state.work = null;
    $("#navCenter").hidden = true;
    $("#modeStrip").hidden = true;
    $("#sizeBtn").hidden = true;
    $("#cardPane").hidden = true;

    $("#mainCol").innerHTML = `
      <article class="about-box">
        <h1>About Gallicantus Classics</h1>
        <p><strong>Gallicantus Classics</strong> is the sibling app to <a href="https://gallicantus.staticroostermedia.com">Gallicantus (Greek–Latin Study Bible)</a>, bringing the same calm tap-any-word reading experience and Harper inductive workbooks to Classical and Ecclesiastical literature.</p>
        <h3>Sources &amp; Open Licences</h3>
        <ul>
          <li><strong>Julius Caesar, <em>De Bello Gallico</em> (Book I) &amp; Xenophon, <em>Anabasis</em> (Book I):</strong> Perseus Digital Library (CC BY-SA 4.0) with public-domain English translations.</li>
          <li><strong>The <em>Didache</em>:</strong> Open Greek and Latin / First1KGreek (CC BY-SA 4.0).</li>
          <li><strong>Inductive Workbooks:</strong> Based on William Rainey Harper &amp; Isaac Bronson Burgess, <em>An Inductive Latin Method</em> (1888) and William Rainey Harper &amp; William E. Waters, <em>An Inductive Greek Method</em> (1888, public domain).</li>
          <li><strong>Dictionaries &amp; Etymologies:</strong> Lewis &amp; Short, Whitaker’s Words, LSJ, Abbott-Smith, Dodson, and Wiktionary via kaikki.org (CC BY-SA 4.0).</li>
          <li><strong>Font:</strong> Gentium Plus (SIL Open Font License 1.1).</li>
        </ul>
      </article>
    `;
  }

  async function ensureLex(lang) {
    if (!state.lex[lang]) {
      const f = lang === "latin" ? "data/lex_lat.json" : lang === "ang" ? "data/lex_ang.json" : lang === "sga" ? "data/lex_sga.json" : lang === "wlm" ? "data/lex_wlm.json" : "data/lex_grc.json";
      state.lex[lang] = await getJSON(f);
    }
    return state.lex[lang];
  }
  async function ensureForms(lang) {
    if (!state.forms[lang]) {
      const f = lang === "latin" ? "data/forms_lat.json" : lang === "ang" ? "data/forms_ang.json" : lang === "sga" ? "data/forms_sga.json" : lang === "wlm" ? "data/forms_wlm.json" : "data/forms_grc.json";
      state.forms[lang] = await getJSON(f);
    }
    return state.forms[lang];
  }

  function formatMorph(code, lang) {
    if (!code) return "";
    if (lang === "latin") {
      return code.replace(/\|/g, " · ").replace(/([A-Za-z]+)=/g, "").replace(/ · $/, "");
    }
    return code;
  }

  async function openCard(wordEl, surface, li, mi, lang) {
    document.querySelectorAll(".w.on").forEach((el) => el.classList.remove("on"));
    wordEl.classList.add("on");
    const lexData = await ensureLex(lang);
    const entry = lexData.lex[String(li)];
    if (!entry) return;
    const morphStr = formatMorph(lexData.morph[mi] || "", lang);
    state.activeWord = { surface, li, mi, lang, entry, morphStr };
    state.cardTab = "dict";

    const head = entry.h || entry.l;
    const pron = window.GallicantusPronounce ? window.GallicantusPronounce.forWord(head, lang) : (entry.tr || "");
    const surfPron = window.GallicantusPronounce ? window.GallicantusPronounce.forWord(surface, lang) : "";
    const surfPart = surfPron && surfPron.toLowerCase() !== pron.toLowerCase() ? `${surface} (${surfPron})` : surface;

    $("#cardLem").textContent = head;
    $("#cardTr").textContent = pron ? `(${pron})` : "";
    $("#cardGloss").textContent = entry.g || "";
    $("#cardParse").textContent = `${surfPart} · ${morphStr || entry.p || ""}`;
    $("#cardPane").hidden = false;
    renderCardBody();
  }

  async function renderCardBody() {
    const aw = state.activeWord;
    if (!aw) return;
    const formsData = await ensureForms(aw.lang);
    const hasForms = !!formsData[String(aw.li)];
    const tabs = [{ id: "dict", label: aw.lang === "latin" ? "Lewis & Short" : aw.lang === "ang" ? "Anglo-Saxon" : aw.lang === "sga" ? "Old Irish" : aw.lang === "wlm" ? "Middle Welsh" : "Dictionary" }];
    if (hasForms) tabs.push({ id: "forms", label: "Forms" });

    $("#cardTabs").innerHTML = tabs.map((t) => `<button class="${state.cardTab === t.id ? "on" : ""}" data-tab="${t.id}">${t.label}</button>`).join("");
    $("#cardTabs").querySelectorAll("button").forEach((b) => b.addEventListener("click", () => {
      state.cardTab = b.dataset.tab;
      renderCardBody();
    }));

    const body = $("#cardBody");
    if (state.cardTab === "forms" && hasForms) {
      const f = formsData[String(aw.li)];
      body.innerHTML = renderFormsHtml(f);
    } else {
      const e = aw.entry;
      let html = "";
      if (aw.lang === "greek") {
        if (e.as) html += `<h4>Abbott-Smith</h4><p>${Array.isArray(e.as) ? e.as.join("; ") : e.as}</p>`;
        if (e.lsj) html += `<h4>LSJ</h4><p>${Array.isArray(e.lsj) ? e.lsj.join("; ") : e.lsj}</p>`;
      } else {
        html += `<p>${e.g || "Classical Latin entry."}</p>`;
      }
      if (e.e) html += `<h4>Etymology</h4><p>${e.e}</p>`;
      if (e.d && e.d.length) html += `<h4>Descendants</h4><p>${e.d.map((x) => Array.isArray(x) ? x.join(": ") : x).join(" · ")}</p>`;
      const q = encodeURIComponent(e.l);
      html += `<div class="ext-links">
        <a href="https://logeion.uchicago.edu/${q}" target="_blank" rel="noopener">Logeion</a>
        <a href="https://en.wiktionary.org/wiki/${q}#${aw.lang === "latin" ? "Latin" : "Ancient_Greek"}" target="_blank" rel="noopener">Wiktionary</a>
      </div>`;
      body.innerHTML = html;
    }
  }

  function renderFormsHtml(f) {
    if (!f || !Array.isArray(f) || !f.length) return "<p>No attested forms available.</p>";
    return `<table><thead><tr><th>Form</th><th>Freq.</th></tr></thead><tbody>${f.map((r) => `<tr><td>${r[0]}</td><td>${r[1]}×</td></tr>`).join("")}</tbody></table>`;
  }

  function openFallbackCard(wordEl, surface, lang) {
    document.querySelectorAll(".w.on").forEach((el) => el.classList.remove("on"));
    wordEl.classList.add("on");
    state.activeWord = null;
    const pron = window.GallicantusPronounce ? window.GallicantusPronounce.forWord(surface, lang) : "";
    $("#cardLem").textContent = surface;
    $("#cardTr").textContent = pron ? `(${pron})` : "";
    $("#cardGloss").textContent = "Not in local lexicon yet";
    $("#cardParse").textContent = `${lang === "latin" ? "Latin" : lang === "ang" ? "Old English" : "Greek"} · lookup online`;
    $("#cardTabs").innerHTML = "";
    const q = encodeURIComponent(surface.replace(/[^\p{L}]/gu, ""));
    const wiktLang = lang === "latin" ? "Latin" : lang === "ang" ? "Old_English" : "Ancient_Greek";
    $("#cardBody").innerHTML = `
      <p>This form (often a proper name or rare classical inflection) isn’t in our offline dictionary yet. Look it up directly:</p>
      <div class="ext-links">
        ${lang !== "ang" ? `<a href="https://logeion.uchicago.edu/${q}" target="_blank" rel="noopener">Logeion ↗</a>` : ""}
        ${lang !== "ang" ? `<a href="https://www.perseus.tufts.edu/hopper/morph?l=${q}&la=${lang === "latin" ? "la" : "greek"}" target="_blank" rel="noopener">Perseus Morph ↗</a>` : ""}
        <a href="https://en.wiktionary.org/wiki/${q}#${wiktLang}" target="_blank" rel="noopener">Wiktionary ↗</a>
      </div>
    `;
    $("#cardPane").hidden = false;
  }

  async function renderChapter(workId, chNum) {
    const work = state.catalog.find((w) => w.id === workId);
    if (!work) { renderHome(); return; }
    state.work = work;
    state.ch = work.chapters.includes(chNum) ? chNum : work.chapters[0];
    if (!work.hasEnglish) state.mode = "orig";

    $("#navCenter").hidden = false;
    $("#sizeBtn").hidden = false;
    $("#chPicker").textContent = `${work.title.split(" (")[0]} · Ch. ${state.ch}`;
    const idx = work.chapters.indexOf(state.ch);
    $("#prevCh").disabled = idx <= 0;
    $("#nextCh").disabled = idx >= work.chapters.length - 1;

    // Mode strip
    if (work.hasEnglish) {
      $("#modeStrip").hidden = false;
      const lblOrig = work.lang === "latin" ? "Latin" : work.lang === "ang" ? "Old English" : "Greek";
      const lblBi = work.lang === "latin" ? "Latin + English" : work.lang === "ang" ? "Old English + Modern" : "Greek + English";
      $("#modePills").innerHTML = `
        <button class="${state.mode === "orig" ? "on" : ""}" data-m="orig">${lblOrig}</button>
        <button class="${state.mode === "bi" ? "on" : ""}" data-m="bi">${lblBi}</button>
      `;
      $("#modePills").querySelectorAll("button").forEach((b) => b.addEventListener("click", () => {
        state.mode = b.dataset.m;
        renderChapter(work.id, state.ch);
      }));
    } else {
      $("#modeStrip").hidden = true;
    }

    const rows = await getJSON(`data/works/${work.id}/${state.ch}.json?v=16`);
    const showBi = work.hasEnglish && state.mode === "bi";
    const col = $("#mainCol");
    col.innerHTML = `
      <div class="ch-head">
        <div class="ch-kicker">${work.author} · ${work.era}</div>
        <h1>${work.title} — Chapter ${state.ch}</h1>
      </div>
    `;

    rows.forEach(([sn, toks, eng]) => {
      const div = document.createElement("div");
      div.className = "sec-row" + (showBi ? " bilingual" : "");

      const src = document.createElement("div");
      src.className = "src-text";
      const num = document.createElement("span");
      num.className = "sec-num";
      num.textContent = sn;
      src.appendChild(num);

      toks.forEach((t) => {
        const span = document.createElement("span");
        span.textContent = t[0];
        if (t.length >= 4) {
          span.className = "w";
          span.addEventListener("click", () => openCard(span, t[0], t[2], t[3], work.lang));
        } else {
          span.className = "w untagged";
          span.addEventListener("click", () => openFallbackCard(span, t[0], work.lang));
        }
        src.appendChild(span);
        if (t[1]) src.appendChild(document.createTextNode(t[1]));
      });
      div.appendChild(src);

      if (showBi) {
        const en = document.createElement("div");
        en.className = "eng-text";
        en.textContent = eng || "";
        div.appendChild(en);
      }
      col.appendChild(div);
    });
    window.scrollTo({ top: 0 });
  }

  function route() {
    const h = location.hash || "#/";
    const m = h.match(/^#\/read\/([^/]+)\/(\d+)/);
    if (m) return renderChapter(m[1], Number(m[2]));
    if (h === "#/about") return renderAbout();
    renderHome();
  }

  window.addEventListener("hashchange", route);
  getJSON("data/catalog.json?v=15").then((cat) => {
    state.catalog = cat;
    renderDrawer();
    route();
  });
})();
