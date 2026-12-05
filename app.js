(function () {
  "use strict";
  const $ = (s) => document.querySelector(s);
  const state = {
    catalog: [],
    work: null,
    ch: 1,
    mode: "bi", // "orig" | "bi"
    lex: { latin: null, greek: null },
    forms: { latin: null, greek: null },
    activeWord: null,
    cardTab: "dict",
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
    nav.innerHTML = `
      <a class="drawer-link" href="#/">Home &amp; Library</a>
      <div class="drawer-sec">Inductive Workbooks</div>
      <a class="drawer-link" href="workbook/?course=caesar"><span>Reading Caesar</span><small>Lat · 47</small></a>
      <a class="drawer-link" href="workbook/?course=xenophon"><span>Reading Xenophon</span><small>Gk · 20</small></a>
      <a class="drawer-link" href="workbook/?course=didache"><span>Reading the Didache</span><small>Gk · 16</small></a>
      <div class="drawer-sec">Classical &amp; Ecclesiastical Texts</div>
      ${state.catalog.map((w) => `<a class="drawer-link" href="#/read/${w.id}/${w.chapters[0]}"><span>${w.title}</span><small>${w.lang === "latin" ? "Lat" : "Gk"}</small></a>`).join("")}
      <div class="drawer-sec">Info</div>
      <a class="drawer-link" href="#/about">About &amp; Licences</a>
      <a class="drawer-link" href="https://gallicantus.staticroostermedia.com" target="_blank" rel="noopener">Gallicantus Study Bible ↗</a>
    `;
    nav.querySelectorAll("a[href^='#']").forEach((a) => a.addEventListener("click", () => toggleDrawer(false)));
  }

  function renderHome() {
    state.work = null;
    $("#navCenter").hidden = true;
    $("#modeStrip").hidden = true;
    $("#sizeBtn").hidden = true;
    $("#cardPane").hidden = true;

    $("#mainCol").innerHTML = `
      <section class="hero-banner">
        <div class="hero-eyebrow">Static Rooster Media · Prototype</div>
        <h1 class="hero-title">Gallicantus Classics</h1>
        <p class="hero-sub">Classical &amp; Ecclesiastical Greek and Latin — tap any word for meaning, grammar, etymology, and forms.</p>
      </section>

      <div class="sec-h">Inductive Workbooks</div>
      <div class="shelf-grid">
        <article class="work-card">
          <div class="work-era">Classical Latin · 47 Lessons (Complete)</div>
          <h2 class="work-title">Reading Caesar</h2>
          <p class="work-author">Harper &amp; Burgess (1888)</p>
          <p class="work-blurb">Read all 29 chapters of the Helvetian War (<em>De Bello Gallico</em> I.1–29) — from Gaul and Orgetorix to the Battle of Bibracte and the final census.</p>
          <div class="work-actions">
            <a class="btn primary" href="workbook/?course=caesar">Open Workbook →</a>
          </div>
        </article>
        <article class="work-card">
          <div class="work-era">Attic Greek · 20 Lessons</div>
          <h2 class="work-title">Reading Xenophon</h2>
          <p class="work-author">Harper &amp; Waters (1888)</p>
          <p class="work-blurb">Learn Classical Attic Greek inductively from <em>Anabasis</em> I.1–3 (Cyrus’s Preparations, the March Up-Country, and Mutiny at Tarsus).</p>
          <div class="work-actions">
            <a class="btn primary" href="workbook/?course=xenophon">Open Workbook →</a>
          </div>
        </article>
        <article class="work-card">
          <div class="work-era">Early Christian Greek · 16 Lessons (Complete)</div>
          <h2 class="work-title">Reading the Didache</h2>
          <p class="work-author">Inductive Koine Method</p>
          <p class="work-blurb">Read the entire <em>Didache</em> (Chapters 1–16): the Two Ways, Baptism, the Lord’s Prayer, Eucharist, Church Order, and Apocalyptic Finale.</p>
          <div class="work-actions">
            <a class="btn primary" href="workbook/?course=didache">Open Workbook →</a>
          </div>
        </article>
      </div>

      <div class="sec-h">Starter Library</div>
      <div class="shelf-grid">
        ${state.catalog.map((w) => `
          <article class="work-card">
            <div class="work-era">${w.era}</div>
            <h2 class="work-title">${w.title}</h2>
            <p class="work-author">${w.author}</p>
            <p class="work-blurb">${w.blurb}</p>
            <div class="work-actions">
              <a class="btn primary" href="#/read/${w.id}/${w.chapters[0]}">Read Ch. 1</a>
              ${w.workbook ? `<a class="btn ghost" href="workbook/?course=${w.workbook}">Workbook</a>` : ""}
            </div>
          </article>
        `).join("")}
      </div>
    `;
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
      const f = lang === "latin" ? "data/lex_lat.json" : "data/lex_grc.json";
      state.lex[lang] = await getJSON(f);
    }
    return state.lex[lang];
  }
  async function ensureForms(lang) {
    if (!state.forms[lang]) {
      const f = lang === "latin" ? "data/forms_lat.json" : "data/forms_grc.json";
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

    $("#cardLem").textContent = entry.h || entry.l;
    $("#cardTr").textContent = entry.tr || "";
    $("#cardGloss").textContent = entry.g || "";
    $("#cardParse").textContent = `${surface} · ${morphStr || entry.p || ""}`;
    $("#cardPane").hidden = false;
    renderCardBody();
  }

  async function renderCardBody() {
    const aw = state.activeWord;
    if (!aw) return;
    const formsData = await ensureForms(aw.lang);
    const hasForms = !!formsData[String(aw.li)];
    const tabs = [{ id: "dict", label: aw.lang === "latin" ? "Lewis & Short" : "Dictionary" }];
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
      const lblOrig = work.lang === "latin" ? "Latin" : "Greek";
      const lblBi = work.lang === "latin" ? "Latin + English" : "Greek + English";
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

    const rows = await getJSON(`data/works/${work.id}/${state.ch}.json`);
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
  getJSON("data/catalog.json?v=4").then((cat) => {
    state.catalog = cat;
    renderDrawer();
    route();
  });
})();
