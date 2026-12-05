/* Gallicantus workbook UI — vanilla JS, data-driven from GALLICANTUS_DATA. */
(function () {
  "use strict";
  const E = window.GallicantusEngine;
  const $root = document.getElementById("app");

  function el(tag, attrs, ...children) {
    const node = document.createElement(tag);
    if (attrs) {
      for (const [key, value] of Object.entries(attrs)) {
        if (value == null || value === false) continue;
        if (key === "class") node.className = value;
        else if (key === "dataset") Object.assign(node.dataset, value);
        else if (key.startsWith("on") && typeof value === "function") node.addEventListener(key.slice(2).toLowerCase(), value);
        else if (key === "style" && typeof value === "object") Object.assign(node.style, value);
        else if (value === true) node.setAttribute(key, "");
        else node.setAttribute(key, String(value));
      }
    }
    for (const child of children.flat()) {
      if (child == null || child === false) continue;
      node.appendChild(typeof child === "string" ? document.createTextNode(child) : child);
    }
    return node;
  }

  function text(s) { return el("p", null, s); }
  function h2(s) { return el("h2", null, s); }

  function button({ label, variant, onClick, disabled, greek }) {
    const cls = [variant || "", greek ? "greek" : ""].filter(Boolean).join(" ");
    return el("button", { type: "button", class: cls || undefined, disabled: !!disabled, onClick }, label);
  }

  function wrap(...children) {
    return el("div", { class: "wrap" }, ...children);
  }

  function table(columns, rows) {
    const thead = el("thead", null, el("tr", null, ...columns.map((c) => el("th", null, c))));
    const tbody = el(
      "tbody",
      null,
      ...rows.map((row) => el("tr", null, ...row.map((cell) => el("td", null, cell)))),
    );
    return el("table", { class: "data" }, thead, tbody);
  }

  function status(tone, message) {
    return el("div", { class: `status ${tone}`, role: "status" }, message);
  }

  function callout(lead, body) {
    return el("div", { class: "callout info" }, el("div", { class: "lead" }, lead), el("div", null, body));
  }

  function properties(items) {
    return el(
      "div",
      { class: "props" },
      ...items.map((item) =>
        el("div", { class: "row" }, el("div", { class: "label" }, item.label), el("div", { class: "value" }, item.value)),
      ),
    );
  }

  function section({ heading, caption, collapsible, open, children }) {
    if (collapsible) {
      return el(
        "details",
        { class: "section collapsible", open: open ? true : undefined },
        el("summary", null, heading),
        caption ? el("p", { class: "caption" }, caption) : null,
        ...children,
      );
    }
    return el("section", { class: "section" }, heading ? h2(heading) : null, caption ? el("p", { class: "caption" }, caption) : null, ...children);
  }

  function segmented(options, value, onChange) {
    const opts = options.map((opt) => (typeof opt === "string" ? { value: opt, label: opt } : opt));
    const buttons = opts.map((opt) => {
      const btn = button({
        label: opt.label,
        onClick: () => {
          if (opt.value !== value) onChange(opt.value);
        },
      });
      btn.setAttribute("aria-pressed", opt.value === value ? "true" : "false");
      return btn;
    });
    return el("div", { class: "seg", role: "tablist" }, ...buttons);
  }

  function stepper(centerText, onBack, onNext, backDisabled, nextDisabled) {
    return el(
      "div",
      { class: "stepper" },
      button({
        label: "←",
        onClick: onBack,
        disabled: !!backDisabled,
      }),
      el("div", { class: "count" }, centerText),
      button({
        label: "→",
        onClick: onNext,
        disabled: !!nextDisabled,
      }),
    );
  }

  function renderRules(cards) {
    return cards.map((card) =>
      section({
        heading: card.title,
        children: [
          card.rule ? text(card.rule) : null,
          card.columns && card.rows ? table(card.columns, card.rows) : null,
          card.example ? text(`Example: ${card.example}`) : null,
          card.notThis ? text(`Not this: ${card.notThis}`) : null,
          card.useThis ? text(`Use this: ${card.useThis}`) : null,
          card.because ? text(card.because) : null,
        ],
      }),
    );
  }

  const COURSES = {
    "john-grc": {
      id: "john-grc",
      tabLabel: "John Gk · 50",
      shortTitle: "John (Greek)",
      pageTitle: "Reading John (Greek)",
      file: "data/john_greek.json?v=12",
      lead: "Harper & Weidner (1889) · Koine Greek",
      blurb: "Complete 50-lesson inductive New Testament Greek workbook covering the Gospel of John — from Beginner Foundations through Intermediate Narrative & Fluency.",
      doneLead: "All 50 lessons complete!",
      doneBody: "You’ve finished the entire Gospel of John Greek Workbook (Harper & Weidner).",
      units: [
        { start: 1, title: "Unit 1 · Beginner — Foundations", sub: "Lessons I–XV · Article, cases, εἰμί, and the Prologue" },
        { start: 16, title: "Unit 2 · Intermediate — Narrative & Clauses", sub: "Lessons XVI–XXXV · Aorist, participles, subjunctives, and indirect speech" },
        { start: 36, title: "Unit 3 · Upper-Intermediate — Fluency", sub: "Lessons XXXVI–L · Extended passages, optatives, and full-chapter reading" },
      ],
    },
    "john-lat": {
      id: "john-lat",
      tabLabel: "John Lat · 20",
      shortTitle: "John (Latin)",
      pageTitle: "Reading John (Latin)",
      file: "data/john_latin.json?v=12",
      lead: "Vulgate · Ecclesiastical Latin",
      blurb: "Lessons I–XX cover John 1:1–51 (the Prologue, John the Baptist, and the Calling of the First Disciples) in Vulgate Latin.",
      doneLead: "John Chapter 1 complete!",
      doneBody: "You’ve finished Lessons I–XX (all of John 1:1–51) in Vulgate Latin.",
      units: [
        { start: 1, title: "Unit 1 · Beginner — The Prologue", sub: "Lessons I–X · John 1:1–18" },
        { start: 11, title: "Unit 2 · Beginner+ — John the Baptist & First Disciples", sub: "Lessons XI–XX · John 1:19–51" },
      ],
    },
    caesar: {
      id: "caesar",
      tabLabel: "Caesar · 47",
      shortTitle: "Caesar",
      pageTitle: "Reading Caesar",
      file: "data/caesar_unit1.json?v=12",
      lead: "Complete Helvetian War · B.G. I.1–29 (Harper & Burgess, 1888)",
      blurb: "Lessons I–XLVII cover all 29 chapters of the Helvetian War in Julius Caesar’s De Bello Gallico (Book I): from Beginner foundations to the Battle of Bibracte.",
      doneLead: "Helvetian War complete!",
      doneBody: "You’ve finished all 47 lessons covering the entire Helvetian War (De Bello Gallico I.1–29).",
      units: [
        { start: 1, title: "Unit 1 · Beginner — Gaul & Orgetorix", sub: "Lessons I–XV · B.G. I.1–3 · Cases, verbs, and basic syntax" },
        { start: 16, title: "Unit 2 · Intermediate — Geneva, the Rhone & the Arar", sub: "Lessons XVI–XXXII · B.G. I.4–14 · Ablative absolutes, indirect discourse, gerundives" },
        { start: 33, title: "Unit 3 · Upper-Intermediate — Dumnorix & Battle of Bibracte", sub: "Lessons XXXIII–XLVII · B.G. I.15–29 · Historical infinitives, fear clauses, and surrender" },
      ],
    },
    xenophon: {
      id: "xenophon",
      tabLabel: "Xenophon · 20",
      shortTitle: "Xenophon",
      pageTitle: "Reading Xenophon",
      file: "data/xenophon_unit1.json?v=12",
      lead: "Harper & Waters (1888) · Attic Greek",
      blurb: "Lessons I–XX cover Book I, Chapters 1–3 of Xenophon’s Anabasis (Cyrus’s Preparations, the March Up-Country, and the Mutiny at Tarsus).",
      doneLead: "Anabasis I.1–3 complete!",
      doneBody: "You’ve finished Lessons I–XX of Xenophon’s Anabasis (Book I, Chapters 1–3).",
      units: [
        { start: 1, title: "Unit 1 · Beginner — Cyrus’s Preparations", sub: "Lessons I–X · Anabasis I.1 · Core Attic declensions & tenses" },
        { start: 11, title: "Unit 2 · Intermediate — The March & Mutiny at Tarsus", sub: "Lessons XI–XX · Anabasis I.2–3 · Indirect discourse, participles, and Clearchus’s speech" },
      ],
    },
    didache: {
      id: "didache",
      tabLabel: "Didache · 16",
      shortTitle: "Didache",
      pageTitle: "Reading the Didache",
      file: "data/didache_unit1.json?v=15",
      lead: "Complete Early Christian Greek · Ch. 1–16",
      blurb: "Lessons I–XVI cover the entire Didache (Chapters 1–16): the Two Ways, Baptism, Fasting, the Lord’s Prayer, Eucharist, Church Order, and the Apocalyptic Finale.",
      doneLead: "Complete Didache finished!",
      doneBody: "You’ve finished all 16 lessons covering the entire Didache (Chapters 1–16).",
      units: [
        { start: 1, title: "Unit 1 · Beginner — The Two Ways & Baptism", sub: "Lessons I–VIII · Didache Ch. 1–9" },
        { start: 9, title: "Unit 2 · Beginner+ — Eucharist, Church Order & Finale", sub: "Lessons IX–XVI · Didache Ch. 10–16" },
      ],
    },
    "old-english": {
      id: "old-english",
      tabLabel: "Old English · 12",
      shortTitle: "Old English",
      pageTitle: "Reading Old English",
      file: "data/old_english_unit1.json?v=18",
      lead: "Henry Sweet (1882) · West Saxon Anglo-Saxon",
      blurb: "Lessons I–XII guide you through Fæder ūre, West Saxon John 1 & 3:16, Ælfric’s Genesis 1, Psalm 23, and the Beatitudes.",
      doneLead: "Old English Unit 1 complete!",
      doneBody: "You’ve finished all 12 lessons of Old English (Fæder ūre, John 1, Genesis 1, Psalm 23, John 3:16, and the Beatitudes).",
      units: [
        { start: 1, title: "Unit 1 · Beginner — Fæder ūre & West Saxon John 1", sub: "Lessons I–VIII · Old English letters, cases, Middle-earth, and strong/weak verbs" },
        { start: 9, title: "Unit 2 · Beginner+ — Genesis 1, Psalm 23, John 3:16 & Beatitudes", sub: "Lessons IX–XII · Ælfric’s Creation, Paris Psalter, subjunctives, and plurals" },
      ],
    },
  };

  function resolveInitialCourse() {
    try {
      const params = new URLSearchParams(window.location.search);
      const q = (params.get("course") || "").toLowerCase();
      if (COURSES[q]) {
        localStorage.setItem("gc-wb-course", q);
        return q;
      }
      const saved = localStorage.getItem("gc-wb-course");
      if (saved && COURSES[saved]) return saved;
    } catch {}
    return "caesar";
  }

  let activeCourse = resolveInitialCourse();

  function switchCourse(id) {
    if (!COURSES[id] || id === activeCourse) return;
    activeCourse = id;
    try {
      localStorage.setItem("gc-wb-course", id);
      const url = new URL(window.location.href);
      url.searchParams.set("course", id);
      window.history.replaceState(null, "", url.toString());
    } catch {}
    loadCourse();
  }

  function loadCourse() {
    const course = COURSES[activeCourse] || COURSES.caesar;
    document.title = `${course.pageTitle} — Gallicantus Classics`;
    $root.replaceChildren(el("div", { class: "loading" }, `Loading ${course.pageTitle}…`));
    fetch(course.file)
      .then((res) => {
        if (!res.ok) throw new Error("Could not load " + course.file);
        return res.json();
      })
      .then((data) => start(data, course))
      .catch((err) => {
        $root.replaceChildren(
          el("div", { class: "error" }, text("The workbook data did not load."), el("pre", null, String(err))),
        );
      });
  }

  loadCourse();

  const GRAMMAR_GLOSSARY = [
    ["ablative absolute", "Ablative Absolute", "A noun + participle in the ablative case that sets the background time, cause, or condition of a sentence.", "English parallel: “With the bridge cut, the enemy halted.”"],
    ["partitive genitive", "Partitive Genitive", "A genitive noun naming the whole group out of which a part is taken.", "Example: “the bravest OF all these” (hōrum omnium fortissimī)."],
    ["articular infinitive", "Articular Infinitive", "A Greek infinitive with a neuter article (τό, τοῦ, τῷ) in front, turning a verb action into a noun.", "Example: μετὰ τὸ ἐμπλησθῆναι = “after being filled.”"],
    ["historical infinitive", "Historical Infinitive", "A bare Latin infinitive used as a vivid past-tense main verb to show rapid or repeated action.", "Example: Caesar frumentum flagitare = “Caesar kept demanding grain.”"],
    ["historic present", "Historic Present", "Using a present-tense verb to narrate a past event so the scene feels immediate and vivid.", "English parallel: “So he walks in and says…”"],
    ["indirect discourse", "Indirect Discourse", "Reporting what someone said or thought without quotation marks (in Latin/Greek, often using accusative + infinitive).", "Example: “He said that the mountain was held.”"],
    ["indirect statement", "Indirect Statement", "Reporting a statement without direct quotes — Latin and Greek put the subject in the accusative and the verb in the infinitive.", "Example: “He says that they are coming.”"],
    ["indirect question", "Indirect Question", "A question embedded inside a statement — Latin puts its verb in the subjunctive.", "Example: “He asks in which direction the river flows.”"],
    ["purpose clause", "Purpose Clause", "A clause explaining WHY an action is done (“in order that / so that”), usually taking the subjunctive.", "Latin: ut / ne + subjunctive; Greek: ἵνα / ὅπως + subjunctive."],
    ["result clause", "Result Clause", "A clause showing the OUTCOME of an action (“so … that”), taking ut + subjunctive in Latin.", "Example: “It flows so slowly that you cannot tell which way.”"],
    ["relative pronoun", "Relative Pronoun", "A connecting pronoun (“who, which, that”) that links a descriptive clause back to a noun.", "Latin: quī, quae, quod; Greek: ὅς, ἥ, ὅ."],
    ["superlative", "Superlative", "The highest degree of an adjective or adverb (“most …” or “-est”).", "English: “bravest, largest, most quickly.” Latin often ends in -issimus."],
    ["comparative", "Comparative", "The “more …” or “-er” degree of an adjective or adverb, comparing two things.", "English: “braver, easier, more boldly.” Latin: -ior / -ius."],
    ["declension", "Declension", "One of the noun families (1st–5th in Latin; 1st–3rd in Greek) that share the same set of case endings.", "Example: 1st declension Latin nouns mostly end in -a (Gallia, lingua)."],
    ["conjugation", "Conjugation", "One of the verb families (1st–4th in Latin; -ω / -μι in Greek) that share the same pattern of personal endings.", "Example: 1st conjugation Latin verbs have -āre (amāre)."],
    ["nominative", "Nominative Case", "The subject case — marks who or what is doing the action of the verb (or linked by “is”).", "Example: “GALLIA is divided…”"],
    ["genitive", "Genitive Case", "The “of” case — shows possession, origin, or the whole group something belongs to.", "Example: “the territory OF the Helvetii” (Helvetiorum)."],
    ["dative", "Dative Case", "The “to / for” case — marks the indirect object or the person affected by an action.", "Example: “reported TO Caesar” (Caesari)."],
    ["accusative", "Accusative Case", "The direct-object case — marks who or what receives the verb’s action, or motion toward/into.", "Example: “into three PARTS” (in partes tres)."],
    ["ablative", "Ablative Case", "Latin’s “by, with, from, in” case — expresses means, manner, separation, time, or place.", "Example: “in language” (lingua), “by fire” (igni)."],
    ["vocative", "Vocative Case", "The case of direct address — used when calling out to someone by name or title.", "Example: “O holy Father” (πάτερ ἅγιε), “Fellow-soldiers!”"],
    ["locative", "Locative Case", "A special “at / in” case preserved for city names and domus (“home”).", "Example: domī = “at home”, Rōmae = “in Rome.”"],
    ["aorist", "Aorist Tense", "Greek’s simple past tense viewing an action as a single, whole event (without stressing duration).", "English parallel: “he came, he saw, he spoke.”"],
    ["imperfect", "Imperfect Tense", "A past tense showing ongoing, repeated, or background action (“was doing / used to do”).", "Example: “they were ravaging the fields” (populabantur)."],
    ["pluperfect", "Pluperfect Tense", "The “past-before-the-past” tense, translated with “had …”", "Example: “what they HAD decided” (constituerant)."],
    ["subjunctive", "Subjunctive Mood", "The mood of possibility, purpose, wish, doubt, or indirect speech — rather than bare fact.", "Example: “so that he MIGHT stop them” (prohibere possit)."],
    ["imperative", "Imperative Mood", "The command mood — used for orders, requests, or liturgical cries.", "Example: “Watch!” (γρηγορεῖτε), “Let grace come!” (ἐλθέτω)."],
    ["optative", "Optative Mood", "Greek’s mood of wish (“may it be!”) and polite/secondary possibility.", "Example: μὴ γένοιτο = “May it never be!”"],
    ["indicative", "Indicative Mood", "The mood of straightforward statements of fact and direct questions.", "Example: “Gaul is divided into three parts.”"],
    ["infinitive", "Infinitive", "The basic “to …” form of a verb (e.g., “to go, to speak”), often completing another verb.", "Example: “they try TO go out” (exire conantur)."],
    ["participle", "Participle", "A verbal adjective (“-ing” or “having been -ed”) that describes a noun while still carrying verb action.", "Example: “having heard these things” (ταῦτα ἀκούσαντες)."],
    ["deponent", "Deponent Verb", "A verb that looks passive/middle in form, but translates ACTIVELY.", "Example: Latin conantur = “they try” (not “they are tried”)."],
    ["middle", "Middle Voice", "A Greek verb voice where the subject acts on or for themselves (often reflexive or deponent).", "Example: πείθομαι = “I persuade myself → I obey.”"],
    ["passive", "Passive Voice", "The verb voice where the subject RECEIVES the action rather than doing it.", "Example: “the bridge is ordered to be cut down” (rescindi)."],
    ["gerundive", "Gerundive", "A Latin verbal adjective in -ndus expressing necessity or purpose (“to be done”).", "Example: pontem faciendum curat = “he has a bridge built.”"],
    ["gerund", "Gerund", "A Latin verbal noun in -ndum (“-ing”), often used with ad to show purpose.", "Example: ad deliberandum = “for deliberating.”"],
    ["supine", "Supine", "A Latin verbal noun ending in -um used after verbs of motion to express purpose.", "Example: mittunt rogatum auxilium = “they send to ask for help.”"],
    ["enclitic", "Enclitic", "A short word that leans onto the end of the word before it (often shifting its accent).", "Latin: -que (“and”), -ne; Greek: τε, τις, ἐστιν."],
    ["reflexive", "Reflexive Pronoun", "A pronoun pointing back to the subject of its own clause (“himself, herself, themselves”).", "Latin: sē, sibi, suus; Greek: ἑαυτόν."],
    ["antecedent", "Antecedent", "The earlier noun that a pronoun (like “who” or “which”) refers back to.", "Example: “the river WHICH flows” → “river” is the antecedent."],
    ["augment", "Augment", "The ἐ- prefix (or lengthened opening vowel) added to Greek verbs to mark past tenses (imperfect & aorist).", "Example: λύω (“I loose”) → ἔλυον (“I was loosing”)."],
    ["reduplication", "Reduplication", "Repeating a verb’s opening consonant to form the perfect stem (common in Greek, rare in Latin).", "Greek: δέ-δωκα; Latin: posco → po-posci."],
    ["impersonal", "Impersonal Verb", "A verb used only in the 3rd-person singular with “it” as subject (no personal actor).", "Example: oportebat (“it was necessary”), pugnatum est (“fighting went on”)."],
    ["litotes", "Litotes", "Deliberate understatement using a double negative to make a point more strongly.", "Example: non nulli (“not none”) = “quite a few / several.”"],
    ["asyndeton", "Asyndeton", "Omitting “and” between items or clauses for speed, punch, and dramatic impact.", "Example: “Veni, vidi, vici” or “obsides, arma, servos poposcit.”"],
    ["polysyndeton", "Polysyndeton", "Repeating “and” (καί / et) before every item for solemnity or emphasis.", "Example: “both fatherland AND friends AND allies.”"],
    ["prohibition", "Prohibition", "A negative command (“do not …”). Greek uses μή + present imperative or aorist subjunctive.", "Example: μὴ θαυμάζετε = “do not wonder!”"],
  ];

  const GRAMMAR_MAP = new Map();
  const GRAMMAR_PATTERNS = [];
  for (const [key, title, def, ex] of GRAMMAR_GLOSSARY) {
    GRAMMAR_MAP.set(key, { key, title, def, ex });
    GRAMMAR_PATTERNS.push(key.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "s?");
  }
  const GRAMMAR_RE = new RegExp(`\\b(${GRAMMAR_PATTERNS.join("|")})\\b`, "gi");

  function start(data, course) {
    const storage = typeof localStorage !== "undefined" ? localStorage : null;
    let progress = E.readStore(data, storage) || E.emptyProgress(data);
    let storageOn = E.writeStore(data, progress, storage);
    let needAnswer = false;
    let drafts = {};
    let opened = null;
    let openedTerm = null;
    let chart = "present";
    let ruleView = "here";
    let practiceDraft = [];
    let practicePairs = {};
    let matchPick = null;
    let showModel = false;

    function richText(str) {
      if (!str) return [];
      const out = [];
      let last = 0;
      GRAMMAR_RE.lastIndex = 0;
      let m;
      while ((m = GRAMMAR_RE.exec(str)) !== null) {
        if (m.index > last) out.push(str.slice(last, m.index));
        const raw = m[0];
        const low = raw.toLowerCase();
        const entry = GRAMMAR_MAP.get(low) || (low.endsWith("s") ? GRAMMAR_MAP.get(low.slice(0, -1)) : null);
        if (entry) {
          out.push(
            el(
              "button",
              {
                type: "button",
                class: "g-term" + (openedTerm === entry.key ? " on" : ""),
                title: `Tap to define "${entry.title}"`,
                onClick: (ev) => {
                  ev.stopPropagation();
                  openedTerm = openedTerm === entry.key ? null : entry.key;
                  render();
                },
              },
              raw,
            ),
          );
        } else {
          out.push(raw);
        }
        last = GRAMMAR_RE.lastIndex;
      }
      if (last < str.length) out.push(str.slice(last));
      return out;
    }

    function firstLessonForTerm(termKey) {
      const re = new RegExp(`\\b${termKey.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}s?\\b`, "i");
      const ids = Object.keys(data.lessons || {}).sort((a, b) => Number(a) - Number(b));
      for (const id of ids) {
        const les = data.lessons[id];
        const titles = [
          ...(les.rules || []).map((r) => r.title || ""),
          ...(les.chartExtra || []).map((c) => c.label || ""),
        ].join(" ");
        if (re.test(titles)) return id;
      }
      return null;
    }

    function termCard() {
      if (!openedTerm) return null;
      const entry = GRAMMAR_MAP.get(openedTerm);
      if (!entry) return null;
      const refId = firstLessonForTerm(entry.key);
      const canJump = refId && refId !== progress.lessonId && lessonUnlocked(refId);
      return el(
        "div",
        { class: "gram-card", role: "note" },
        el(
          "div",
          null,
          el(
            "div",
            { class: "gram-head" },
            el("span", { class: "gram-title" }, entry.title),
            el("span", { class: "gram-tag" }, "Grammar Term"),
          ),
          el("div", { class: "gram-def" }, entry.def),
          entry.ex ? el("div", { class: "gram-ex" }, entry.ex) : null,
          canJump
            ? el(
                "div",
                { class: "gram-jump" },
                button({
                  label: `Review in Lesson ${refId} →`,
                  variant: "quiet",
                  onClick: () => openLesson(refId),
                }),
              )
            : null,
        ),
        button({ label: "×", variant: "quiet", onClick: () => { openedTerm = null; render(); } }),
      );
    }

    const setProgress = (next) => {
      progress = typeof next === "function" ? next(progress) : next;
      storageOn = E.writeStore(data, progress, storage);
      render();
    };

    const FREE_MAX_LESSON = 50;
    const BETA_OPEN_ALL = true;
    const PASS_RATE = 0.7;

    function lessonPassed(id) {
      if (id === "eimi") return !!progress.eimi?.finalized;
      const p = progress.practice[id];
      const total = E.practiceFor(data, id).length;
      return total > 0 && !!p && p.bestScore / total >= PASS_RATE;
    }

    function lessonUnlocked(id) {
      const n = Number(id);
      if (!data.lessons[id] || !Number.isFinite(n) || n < 1 || n > FREE_MAX_LESSON) return false;
      if (BETA_OPEN_ALL || n === 1) return true;
      return lessonPassed(String(n - 1));
    }

    function chartOptions() {
      const inEimi = progress.view === "eimi";
      if (inEimi) {
        return data.standingCharts.filter((c) => c.value === "present" || c.value === "imperfect");
      }
      const built = builtLesson();
      const extras = built?.chartExtra || [];
      return extras.map((x) => ({ value: x.value, label: x.label }));
    }

    if (progress.view === "lesson" && !lessonUnlocked(progress.lessonId)) {
      progress = { ...progress, view: "map", tab: "Lesson", lessonId: "1" };
    }

    // Support direct ?lesson=N deep-linking (e.g. "Start Intermediate (L.16) →")
    try {
      const qLesson = new URLSearchParams(window.location.search).get("lesson");
      if (qLesson && lessonUnlocked(qLesson)) {
        const extra = data.lessons[qLesson].chartExtra || [];
        chart = extra[0]?.value ?? "present";
        progress = { ...progress, tab: "Lesson", view: "lesson", lessonId: String(qLesson) };
        const url = new URL(window.location.href);
        url.searchParams.delete("lesson");
        window.history.replaceState(null, "", url.toString());
      }
    } catch {}

    function readyIds() {
      return E.readyLessonIds(data);
    }

    function builtLesson() {
      return data.lessons[progress.lessonId];
    }

    function lessonState() {
      return progress.view === "eimi" ? progress.eimi : progress.lessons[progress.lessonId];
    }

    function lessonSteps() {
      const les = builtLesson();
      if (progress.view === "eimi") return data.eimiSteps;
      if (les && les.kind === "review" && les.steps) return les.steps;
      return 1;
    }

    function quizKeys() {
      if (progress.view === "eimi") return data.eimiQuiz;
      const les = builtLesson();
      if (les && les.quizKeys) return les.quizKeys;
      return [];
    }

    function practiceKey() {
      return progress.view === "eimi" ? "eimi" : progress.lessonId;
    }

    function items() {
      return E.practiceFor(data, practiceKey());
    }

    function pack() {
      return progress.practice[practiceKey()];
    }

    function setTab(value) {
      needAnswer = false;
      openedTerm = null;
      setProgress((current) => ({ ...current, tab: value }));
    }

    function setLessonState(updater) {
      setProgress((current) => {
        if (current.view === "eimi") return { ...current, eimi: updater(current.eimi) };
        return { ...current, lessons: { ...current.lessons, [current.lessonId]: updater(current.lessons[current.lessonId]) } };
      });
    }

    function setPractice(updater) {
      const key = progress.view === "eimi" ? "eimi" : progress.lessonId;
      setProgress((current) => ({
        ...current,
        practice: { ...current.practice, [key]: updater(current.practice[key]) },
      }));
    }

    function quizKey() {
      const step = lessonState().step;
      if (progress.view === "eimi") return step === 4 ? "s0" : null;
      return null;
    }

    function canAdvance() {
      const step = lessonState().step;
      const key = quizKey();
      return step === lessonSteps() || key === null || lessonState().answers[key] !== undefined;
    }

    function canAdvancePractice() {
      const p = pack();
      const list = items();
      const screens = list.length + 1;
      const practiceItem = p.step <= list.length ? list[p.order[p.step - 1]] : null;
      return p.step >= screens || (practiceItem !== null && p.answers[practiceItem.id] !== undefined);
    }

    function goToStep(next) {
      const step = lessonState().step;
      const total = lessonSteps();
      if (next > total) {
        if (!canAdvance()) {
          needAnswer = true;
          render();
          return;
        }
        needAnswer = false;
        opened = null;
        const opts = chartOptions();
        if (opts.length) {
          chart = opts[0].value;
          setProgress((current) => ({ ...current, tab: "Forms" }));
        } else {
          setProgress((current) => ({ ...current, tab: "Words" }));
        }
        return;
      }
      const target = E.clamp(next, total);
      if (target === step) return;
      if (target > step && !canAdvance()) {
        needAnswer = true;
        render();
        return;
      }
      needAnswer = false;
      opened = null;
      setLessonState((current) => {
        const done = [...current.done];
        if (target > step) done[step - 1] = true;
        return { ...current, step: target, done };
      });
    }

    function goToPracticeStep(next) {
      const p = pack();
      const list = items();
      const screens = list.length + 1;
      if (next < 1) {
        needAnswer = false;
        setProgress((current) => ({ ...current, tab: "Words" }));
        return;
      }
      if (next > screens) {
        const key = practiceKey();
        const nextId = String(Number(key) + 1);
        if (key !== "eimi" && (BETA_OPEN_ALL || lessonPassed(key)) && lessonUnlocked(nextId)) {
          openLesson(nextId);
        }
        return;
      }
      const target = E.clamp(next, screens);
      if (target === p.step) return;
      if (target > p.step && !canAdvancePractice()) {
        needAnswer = true;
        render();
        return;
      }
      needAnswer = false;
      practiceDraft = [];
      practicePairs = {};
      matchPick = null;
      showModel = false;
      setPractice((current) => {
        const nextState = { ...current, step: target };
        if (target === screens) return E.finalizePractice(nextState, list);
        return nextState;
      });
    }

    function lockAnswer(key, pick, correct) {
      needAnswer = false;
      setLessonState((current) => {
        if (current.answers[key]) return current;
        const done = [...current.done];
        done[current.step - 1] = true;
        return { ...current, done, answers: { ...current.answers, [key]: { pick, correct } } };
      });
    }

    function lockPractice(id, pick, correct) {
      needAnswer = false;
      setPractice((current) => {
        if (current.answers[id]) return current;
        return { ...current, answers: { ...current.answers, [id]: { pick, correct } } };
      });
    }

    function reveal() {
      const keys = quizKeys();
      const steps = lessonSteps();
      setLessonState((current) => {
        const done = [...current.done];
        done[steps - 1] = true;
        return E.finalize({ ...current, done, revealed: true }, keys, steps);
      });
    }

    function redoLesson() {
      needAnswer = false;
      drafts = {};
      opened = null;
      const steps = lessonSteps();
      setLessonState((current) => ({
        ...E.emptyLesson(steps),
        bestScore: current.bestScore,
        lastScore: current.lastScore,
        firstCompletedAt: current.firstCompletedAt,
        lastCompletedAt: current.lastCompletedAt,
        attempts: current.attempts,
      }));
    }

    function redoPractice() {
      needAnswer = false;
      practiceDraft = [];
      practicePairs = {};
      matchPick = null;
      showModel = false;
      const list = items();
      setPractice((current) => ({
        ...E.emptyPractice(list.length),
        order: E.shuffledOrder(list.length),
        bestScore: current.bestScore,
        lastScore: current.lastScore,
        firstCompletedAt: current.firstCompletedAt,
        lastCompletedAt: current.lastCompletedAt,
        attempts: current.attempts,
      }));
    }

    function openMap() {
      needAnswer = false;
      opened = null;
      setProgress((current) => ({ ...current, tab: "Lesson", view: "map" }));
    }

    function openLesson(id) {
      if (!lessonUnlocked(id)) return;
      needAnswer = false;
      opened = null;
      openedTerm = null;
      drafts = {};
      practiceDraft = [];
      practicePairs = {};
      matchPick = null;
      showModel = false;
      const extra = data.lessons[id].chartExtra || [];
      chart = extra[0]?.value ?? "present";
      setProgress((current) => ({ ...current, tab: "Lesson", view: "lesson", lessonId: id }));
    }

    function openEimi() {
      needAnswer = false;
      opened = null;
      setProgress((current) => ({ ...current, tab: "Lesson", view: "eimi" }));
    }

    function tapTokens(tokens, offset, verseNum) {
      const nodes = [];
      if (verseNum) nodes.push(el("span", { class: "vn" }, verseNum));
      tokens.forEach((token, index) => {
        const id = offset + index;
        nodes.push(
          el(
            "button",
            {
              type: "button",
              class: "w-tok" + (opened === id ? " on" : ""),
              onClick: () => {
                opened = opened === id ? null : id;
                render();
              },
            },
            E.tokenLabel(token),
          ),
        );
      });
      return el("p", { class: "passage-flow" }, ...nodes);
    }

    const GREEK_TR = {
      α: "a", β: "b", γ: "g", δ: "d", ε: "e", ζ: "z", η: "ē", θ: "th",
      ι: "i", κ: "k", λ: "l", μ: "m", ν: "n", ξ: "x", ο: "o", π: "p",
      ρ: "r", σ: "s", ς: "s", τ: "t", υ: "u", φ: "ph", χ: "ch", ψ: "ps", ω: "ō",
    };

    function translitGreek(word) {
      if (!word) return "";
      const out = [];
      for (const ch of String(word).normalize("NFD")) {
        if (/\p{Mn}/u.test(ch)) {
          if (ch === "\u0314" && out.length) {
            const last = out[out.length - 1];
            if (last === "r" || last === "R") out[out.length - 1] = last + "h";
            else out[out.length - 1] = last === last.toLowerCase() ? "h" + last : "H" + last.toLowerCase();
          }
          continue;
        }
        const lo = ch.toLowerCase();
        if (GREEK_TR[lo]) {
          const t = GREEK_TR[lo];
          out.push(ch !== lo ? t[0].toUpperCase() + t.slice(1) : t);
        }
      }
      return out.join("");
    }

    function glossCard(groups) {
      if (opened === null) return null;
      let cursor = 0;
      let token;
      for (const group of groups) {
        if (opened < cursor + group.length) {
          token = group[opened - cursor];
          break;
        }
        cursor += group.length;
      }
      if (!token) return null;
      const info = E.enrich(token, data.glossParse);
      const pron = window.GallicantusPronounce
        ? window.GallicantusPronounce.forWord(info.word, data.lang)
        : (data.lang === "greek" ? translitGreek(info.word) : "");
      const tr = pron ? `(${pron})` : "";
      const loose = (s) =>
        String(s || "")
          .normalize("NFD")
          .replace(/[\u0300-\u036f\u1fbd\u1fbf\u1ffe\u02bc’']/g, "")
          .toLowerCase()
          .replace(/ς/g, "σ")
          .replace(/[^α-ω]/g, "");
      const showFrom = info.lemma && loose(info.lemma) !== loose(info.word);
      const metaParts = [info.parse, showFrom ? `from ${info.lemma}` : ""].filter(Boolean);
      return el(
        "div",
        { class: "gloss" },
        el(
          "div",
          null,
          el(
            "div",
            { class: "word-row" },
            el("span", { class: "word" }, info.word),
            tr ? el("span", { class: "tr" }, tr) : null,
          ),
          el("div", { class: "meaning" }, info.meaning),
          metaParts.length ? el("div", { class: "meta" }, metaParts.join(" · ")) : null,
        ),
        button({ label: "×", variant: "quiet", onClick: () => { opened = null; render(); } }),
      );
    }

    function writeScreen(item) {
      const lesson = lessonState();
      const locked = lesson.answers[item.key];
      const builtWords = locked ? locked.pick.split(" ") : drafts[item.key] ?? [];
      const tileList = E.shuffleTiles(item.tiles, item.target, `${item.key}:tiles:${lesson.attempts}`);
      const remaining = tileList.filter((tile) => {
        const used = builtWords.filter((word) => word === tile).length;
        const total = item.tiles.filter((word) => word === tile).length;
        return used < total;
      });
      return section({
        heading: "Build the sentence",
        children: [
          el("div", { class: "prompt-card" }, item.english),
          el(
            "div",
            { class: "answer-tray" + (builtWords.length ? "" : " empty") },
            ...builtWords.map((word, index) =>
              button({
                label: word,
                variant: "primary",
                greek: true,
                onClick: () => {
                  if (locked) return;
                  drafts = { ...drafts, [item.key]: (drafts[item.key] ?? []).filter((_, i) => i !== index) };
                  render();
                },
              }),
            ),
          ),
          remaining.length && !locked
            ? wrap(
                ...remaining.map((tile, index) =>
                  button({
                    label: tile,
                    greek: true,
                    onClick: () => {
                      drafts = { ...drafts, [item.key]: [...(drafts[item.key] ?? []), tile] };
                      render();
                    },
                  }),
                ),
              )
            : null,
          !locked
            ? wrap(
                button({
                  label: "Check",
                  variant: "primary",
                  disabled: builtWords.length !== item.target.length,
                  onClick: () => {
                    if (builtWords.length !== item.target.length) return;
                    lockAnswer(item.key, builtWords.join(" "), E.sameWords(builtWords, item.target));
                  },
                }),
                button({
                  label: "Clear",
                  onClick: () => {
                    drafts = { ...drafts, [item.key]: [] };
                    render();
                  },
                }),
              )
            : null,
          locked?.correct ? status("success", `Yes. ${item.target.join(" ")}`) : null,
          locked && !locked.correct ? status("warning", `The sentence is ${item.target.join(" ")}.`) : null,
        ],
      });
    }

    function choiceScreen(item) {
      const lesson = lessonState();
      const picked = lesson.answers[item.key];
      return section({
        heading: "Choose the English",
        children: [
          text(item.greek),
          text(item.prompt),
          wrap(
            ...E.permute(item.options, `${item.key}:${lesson.attempts}`).map((opt) =>
              button({
                label: opt,
                variant: picked?.pick === opt ? "primary" : "quiet",
                onClick: () => lockAnswer(item.key, opt, opt === item.answer),
              }),
            ),
          ),
          picked?.correct ? status("success", item.yes) : null,
          picked && !picked.correct ? status("warning", item.no) : null,
        ],
      });
    }

    function recordBlock(state, keys, outOf, title) {
      const rows = [
        { label: "Lesson", value: state.finalized ? `Complete: ${title}` : "In progress" },
        { label: "This try", value: `${state.finalized ? state.lastScore : E.scoreOf(state, keys)} of ${outOf}` },
      ];
      if (state.bestScore > 0 || state.finalized) rows.push({ label: "Best score", value: `${state.bestScore} of ${outOf}` });
      if (state.attempts > 0) rows.push({ label: "Times completed", value: String(state.attempts) });
      if (state.firstCompletedAt) rows.push({ label: "First completed", value: E.formatStamp(state.firstCompletedAt) });
      if (state.lastCompletedAt) rows.push({ label: "Last completed", value: E.formatStamp(state.lastCompletedAt) });
      return [
        state.finalized ? status("success", `Lesson complete: ${title}.`) : null,
        properties(rows),
        text("You can redo this lesson at any time. Your first completed date and your best score stay in the record."),
        button({ label: "Redo lesson", variant: "primary", onClick: redoLesson }),
      ];
    }

    function johnBody() {
      const built = builtLesson();
      let offset = 0;
      const blocks = [];
      for (const passage of built.passages) {
        const vm = String(passage.ref || "").match(/:(\d+[a-z]?)$/);
        const vnum = vm ? vm[1] : "";
        blocks.push(tapTokens(passage.tokens, offset, vnum));
        offset += passage.tokens.length;
      }
      return section({
        children: [
          ...blocks,
          glossCard(built.passages.map((p) => p.tokens)),
          built.rules && built.rules.length
            ? el(
                "div",
                { class: "obs-box" },
                h2("Observations"),
                el("ol", { class: "obs-list" }, ...built.rules.map((r) => el("li", null, ...richText(r.rule)))),
                termCard(),
              )
            : null,
        ],
      });
    }

    function eimiBody() {
      const eimi = data.eimi;
      const lesson = lessonState();
      const step = lesson.step;
      if (step === 1) {
        return section({
          heading: eimi.passages[0].ref,
          children: [
            text(eimi.intro),
            tapTokens(eimi.passages[0].tokens, 0),
            glossCard([eimi.passages[0].tokens]),
            text(eimi.holdText),
          ],
        });
      }
      if (step === 2) {
        return section({
          heading: eimi.pattern.heading,
          children: [text(eimi.pattern.text), table(["Greek", "English"], eimi.pattern.rows)],
        });
      }
      if (step === 3) {
        return section({
          heading: "Why these forms?",
          children: [text(eimi.whyIntro), ...renderRules(eimi.rules)],
        });
      }
      if (step === 4) {
        const picked = lesson.answers.s0;
        const ask = eimi.ask;
        return section({
          heading: "Other forms of to be",
          children: [
            ...ask.greekLines.map((line) => text(line)),
            text(ask.prompt),
            wrap(
              ...E.permute(ask.options, `s0:${lesson.attempts}`).map((opt) =>
                button({
                  label: opt,
                  variant: picked?.pick === opt ? "primary" : "quiet",
                  onClick: () => lockAnswer("s0", opt, opt === ask.answer),
                }),
              ),
            ),
            picked?.correct ? status("success", ask.yes) : null,
            picked && !picked.correct ? status("warning", ask.no) : null,
          ],
        });
      }
      return section({
        heading: "The verses again",
        children: [
          ...eimi.look.greek.map((line) => text(line)),
          !lesson.revealed ? button({ label: "Show the English", variant: "primary", onClick: reveal }) : null,
          lesson.revealed
            ? [
                ...eimi.look.english.map((line) => text(line)),
                ...recordBlock(lesson, data.eimiQuiz, data.eimiQuiz.length, "ἐστίν, present to be"),
                button({ label: "Back to the unit map", variant: "primary", onClick: openMap }),
              ]
            : null,
        ].flat(),
      });
    }

    function mapStatus(entry, index) {
      const roman = entry.lesson;
      const nums = "0 I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII XXIII XXIV XXV XXVI XXVII XXVIII XXIX XXX XXXI XXXII XXXIII XXXIV XXXV XXXVI XXXVII XXXVIII XXXIX XL XLI XLII XLIII XLIV XLV XLVI XLVII XLVIII XLIX L".split(" ");
      const n = String(nums.indexOf(roman));
      if (data.lessons[n]) return progress.lessons[n]?.finalized ? "Complete" : "Ready";
      if (roman === "I" || roman === "II" || roman === "III" || roman === "IV") {
        /* fallback */
      }
      return entry.status;
    }

    function mapBody() {
      const freeIds = readyIds().filter((id) => Number(id) <= FREE_MAX_LESSON);
      const readyDone = freeIds.filter((id) => lessonPassed(id)).length;
      const nums = "0 I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII XXIII XXIV XXV XXVI XXVII XXVIII XXIX XXX XXXI XXXII XXXIII XXXIV XXXV XXXVI XXXVII XXXVIII XXXIX XL XLI XLII XLIII XLIV XLV XLVI XLVII XLVIII XLIX L".split(" ");
      const unitByStart = new Map((course.units || []).map((u) => [u.start, u]));
      const items = [];
      data.unitMap.forEach((row) => {
        const nNum = nums.indexOf(row.lesson);
        const n = String(nNum);
        const u = unitByStart.get(nNum);
        if (u) {
          items.push(
            el(
              "div",
              { class: "toc-unit-head" },
              el("div", { class: "toc-unit-title" }, u.title),
              u.sub ? el("div", { class: "toc-unit-sub" }, u.sub) : null,
            ),
          );
        }
        const done = lessonPassed(n);
        const unlocked = lessonUnlocked(n);
        items.push(
          el(
            "button",
            {
              type: "button",
              class: "toc-row" + (done ? " done" : "") + (!unlocked ? " locked" : ""),
              disabled: !unlocked,
              onClick: () => unlocked && openLesson(n),
            },
            el("span", { class: "toc-num" }, row.lesson + (done ? " ✓" : "")),
            el(
              "span",
              { class: "toc-main" },
              el("span", { class: "toc-verses" }, row.verses),
              el("span", { class: "toc-about" }, row.about),
            ),
            el("span", { class: "toc-go", "aria-hidden": "true" }, unlocked ? "›" : "🔒"),
          ),
        );
      });
      return section({
        heading: "Contents",
        children: [
          segmented(
            Object.values(COURSES).map((c) => ({ value: c.id, label: c.tabLabel })),
            course.id,
            switchCourse,
          ),
          callout(course.lead, course.blurb),
          readyDone > 0 ? status("success", `${readyDone} of ${freeIds.length} lessons complete.`) : null,
          el("div", { class: "toc-list" }, ...items),
        ],
      });
    }

    function chartsBody() {
      const inEimi = progress.view === "eimi";
      const built = builtLesson();
      const extras = inEimi ? [] : built?.chartExtra || [];
      const opts = chartOptions();
      if (!opts.length) return [];
      const chartValue = opts.some((o) => o.value === chart) ? chart : opts[0].value;
      const extra = extras.find((item) => item.value === chartValue);
      const standing = !extra ? data.standingChartTables[chartValue] : null;
      const heading = opts.length === 1 ? opts[0].label : "Forms";
      return [
        section({
          heading,
          children: [
            opts.length > 1
              ? segmented(opts, chartValue, (v) => {
                  chart = v;
                  render();
                })
              : null,
            extra ? table(extra.columns, extra.rows) : null,
            extra?.note ? el("p", null, ...richText(extra.note)) : null,
            standing ? table(standing.columns, standing.rows) : null,
            standing?.note ? el("p", null, ...richText(standing.note)) : null,
            termCard(),
          ],
        }),
      ];
    }

    function wordsBody() {
      const inEimi = progress.view === "eimi";
      const built = builtLesson();
      const heading = inEimi ? "Words in this lesson" : `Words in ${built.verses}`;
      const rows = inEimi ? data.eimi.words : built.words;
      const langCol = data.langLabel || "Greek";
      return section({
        heading,
        children: [
          table([langCol, "Meaning"], rows),
          !inEimi && built.phrases
            ? [h2("Phrases"), table([langCol, "English"], built.phrases)]
            : null,
        ].flat(),
      });
    }

    function practiceTiles(item, picked) {
      const target = item.target ?? [];
      const tileList = E.shuffleTiles(item.tiles ?? [], target, `${item.id}:tiles:${pack().attempts}`);
      const builtWords = picked ? picked.pick.split(" ") : practiceDraft;
      const remaining = tileList.filter((tile) => {
        const used = builtWords.filter((word) => word === tile).length;
        const total = tileList.filter((word) => word === tile).length;
        return used < total;
      });
      const greekish = !target[0] || /[ἀ-ὠἈ-Ὡά-ώΆ-Ώῖῦῆᾶῆΐΰᾳῃῳ]/.test(target.join(" ")) || /[Ͱ-Ͽἀ-῿]/.test(target.join(""));
      const tray = el("div", { class: "answer-tray" + (builtWords.length ? "" : " empty") });
      builtWords.forEach((word, index) => {
        let suppressClick = false;
        const btn = button({
          label: word,
          variant: "primary",
          greek: greekish,
          onClick: () => {
            if (picked || suppressClick) return;
            practiceDraft = practiceDraft.filter((_, i) => i !== index);
            render();
          },
        });
        btn.classList.add("tray-tile");
        if (!picked && builtWords.length > 1) {
          btn.style.touchAction = "none";
          btn.addEventListener("pointerdown", (e) => {
            if (e.pointerType === "mouse" && e.button !== 0) return;
            const startX = e.clientX;
            const startY = e.clientY;
            const rect = btn.getBoundingClientRect();
            const offsetX = startX - rect.left;
            const offsetY = startY - rect.top;
            let dragging = false;
            let ghost = null;
            let dropSlot = null;

            const clearMarkers = () => {
              tray.querySelectorAll(".tray-tile").forEach((t) => {
                t.classList.remove("drop-before", "drop-after");
              });
            };

            const onMove = (ev) => {
              if (!dragging) {
                if (Math.hypot(ev.clientX - startX, ev.clientY - startY) < 6) return;
                dragging = true;
                suppressClick = true;
                btn.classList.add("dragging");
                ghost = btn.cloneNode(true);
                ghost.classList.remove("dragging");
                ghost.classList.add("tray-ghost");
                ghost.style.width = `${rect.width}px`;
                ghost.style.height = `${rect.height}px`;
                ghost.style.left = `${ev.clientX - offsetX}px`;
                ghost.style.top = `${ev.clientY - offsetY}px`;
                document.body.appendChild(ghost);
              }
              ghost.style.left = `${ev.clientX - offsetX}px`;
              ghost.style.top = `${ev.clientY - offsetY}px`;

              clearMarkers();
              const tiles = Array.from(tray.querySelectorAll(".tray-tile"));
              let bestIdx = -1;
              let bestDist = Infinity;
              tiles.forEach((t, ti) => {
                const r = t.getBoundingClientRect();
                const cx = r.left + r.width / 2;
                const cy = r.top + r.height / 2;
                const dy = Math.abs(ev.clientY - cy);
                const dx = Math.abs(ev.clientX - cx);
                const dist = dy * 3 + dx;
                if (dist < bestDist) {
                  bestDist = dist;
                  bestIdx = ti;
                }
              });
              if (bestIdx >= 0) {
                const r = tiles[bestIdx].getBoundingClientRect();
                const before = ev.clientX < r.left + r.width / 2;
                dropSlot = before ? bestIdx : bestIdx + 1;
                tiles[bestIdx].classList.add(before ? "drop-before" : "drop-after");
              }
            };

            const cleanup = (ev) => {
              btn.removeEventListener("pointermove", onMove);
              btn.removeEventListener("pointerup", cleanup);
              btn.removeEventListener("pointercancel", cleanup);
              if (btn.hasPointerCapture(e.pointerId)) btn.releasePointerCapture(e.pointerId);
              clearMarkers();
              btn.classList.remove("dragging");
              if (ghost) {
                ghost.remove();
                ghost = null;
              }
              if (dragging) {
                if (ev.type === "pointerup" && dropSlot !== null) {
                  const insertAt = dropSlot > index ? dropSlot - 1 : dropSlot;
                  if (insertAt !== index) {
                    const next = [...practiceDraft];
                    const [moved] = next.splice(index, 1);
                    next.splice(insertAt, 0, moved);
                    practiceDraft = next;
                    render();
                    return;
                  }
                }
                setTimeout(() => { suppressClick = false; }, 0);
              }
            };

            btn.setPointerCapture(e.pointerId);
            btn.addEventListener("pointermove", onMove);
            btn.addEventListener("pointerup", cleanup);
            btn.addEventListener("pointercancel", cleanup);
          });
        }
        tray.appendChild(btn);
      });
      return [
        item.english ? el("div", { class: "prompt-card" }, item.english) : null,
        tray,
        remaining.length && !picked
          ? wrap(
              ...remaining.map((tile) =>
                button({
                  label: tile,
                  greek: greekish,
                  onClick: () => {
                    practiceDraft = [...practiceDraft, tile];
                    render();
                  },
                }),
              ),
            )
          : null,
        !picked
          ? wrap(
              button({
                label: "Check",
                variant: "primary",
                disabled: builtWords.length !== target.length,
                onClick: () => {
                  if (builtWords.length !== target.length) return;
                  lockPractice(item.id, builtWords.join(" "), E.matchesTarget(builtWords, item));
                },
              }),
              button({
                label: "Clear",
                onClick: () => {
                  practiceDraft = [];
                  render();
                },
              }),
            )
          : null,
      ];
    }

    function practiceMatch(item, picked) {
      const pairs = item.pairs ?? [];
      const asId = (key, side) => {
        if (pairs.some((pair) => pair.id === key)) return key;
        return pairs.find((pair) => (side === "left" ? pair.greek === key : pair.english === key))?.id;
      };
      const labelOf = (id, side) => {
        const pair = pairs.find((p) => p.id === id);
        if (!pair) return id;
        return side === "left" ? pair.greek : pair.english;
      };
      let draft = practicePairs;
      if (picked) {
        try {
          const parsed = JSON.parse(picked.pick);
          const next = {};
          if (parsed && typeof parsed === "object") {
            for (const [key, value] of Object.entries(parsed)) {
              if (typeof value !== "string") continue;
              const left = asId(key, "left");
              const right = asId(value, "right");
              if (left && right) next[left] = right;
            }
          }
          draft = next;
        } catch {
          draft = {};
        }
      }
      const lefts = pairs;
      const rights = E.derange(pairs, `${item.id}:${pack().attempts}`, (a, b) => a.id === b.id);
      const usedL = new Set(Object.keys(draft));
      const usedR = new Set(Object.values(draft));
      const onLeft = (value) => {
        if (picked) return;
        if (usedL.has(value)) {
          const next = { ...draft };
          delete next[value];
          practicePairs = next;
          matchPick = null;
          render();
          return;
        }
        if (matchPick?.side === "right") {
          practicePairs = { ...draft, [value]: matchPick.value };
          matchPick = null;
          render();
          return;
        }
        matchPick = { side: "left", value };
        render();
      };
      const onRight = (value) => {
        if (picked) return;
        if (usedR.has(value)) {
          const next = { ...draft };
          for (const key of Object.keys(next)) if (next[key] === value) delete next[key];
          practicePairs = next;
          matchPick = null;
          render();
          return;
        }
        if (matchPick?.side === "left") {
          practicePairs = { ...draft, [matchPick.value]: value };
          matchPick = null;
          render();
          return;
        }
        matchPick = { side: "right", value };
        render();
      };
      const allPaired = pairs.every((pair) => !!draft[pair.id]);
      const allCorrect = pairs.every((pair) => draft[pair.id] === pair.id);
      return [
        Object.keys(draft).length
          ? wrap(
              ...Object.entries(draft).map(([leftId, rightId]) =>
                button({
                  label: `${labelOf(leftId, "left")} — ${labelOf(rightId, "right")}`,
                  variant: "primary",
                  onClick: () => onLeft(leftId),
                }),
              ),
            )
          : null,
        el(
          "div",
          { class: "row-2" },
          el(
            "div",
            null,
            ...lefts
              .filter((pair) => !usedL.has(pair.id))
              .map((pair) =>
                button({
                  label: pair.greek,
                  variant: matchPick?.side === "left" && matchPick.value === pair.id ? "primary" : "quiet",
                  greek: true,
                  onClick: () => onLeft(pair.id),
                }),
              ),
          ),
          el(
            "div",
            null,
            ...rights
              .filter((pair) => !usedR.has(pair.id))
              .map((pair) =>
                button({
                  label: pair.english,
                  variant: matchPick?.side === "right" && matchPick.value === pair.id ? "primary" : "quiet",
                  onClick: () => onRight(pair.id),
                }),
              ),
          ),
        ),
        !picked
          ? button({
              label: "Check",
              variant: "primary",
              disabled: !allPaired,
              onClick: () => {
                if (!allPaired) return;
                lockPractice(item.id, JSON.stringify(draft), allCorrect);
              },
            })
          : null,
      ];
    }

    function practiceBody() {
      const key = practiceKey();
      const list = items();
      const p = pack();
      const heading =
        key === "eimi" ? `Practice · Related · ${data.eimi.practiceTitle}` : `Practice · Lesson ${key} · ${data.lessons[key].practiceTitle}`;
      const recordRows = [{ label: "This try", value: `${p.finalized ? p.lastScore : E.practiceScore(p, list)} of ${list.length}` }];
      if (p.bestScore > 0 || p.finalized) recordRows.push({ label: "Best score", value: `${p.bestScore} of ${list.length}` });
      if (p.attempts > 0) recordRows.push({ label: "Times completed", value: String(p.attempts) });
      if (p.firstCompletedAt) recordRows.push({ label: "First completed", value: E.formatStamp(p.firstCompletedAt) });
      if (p.lastCompletedAt) recordRows.push({ label: "Last completed", value: E.formatStamp(p.lastCompletedAt) });
      const practiceItem = p.step <= list.length ? list[p.order[p.step - 1]] : null;
      if (!practiceItem) {
        const score = p.finalized ? p.lastScore : E.practiceScore(p, list);
        const pct = list.length ? Math.round((score / list.length) * 100) : 0;
        const passedThisTry = list.length > 0 && score / list.length >= PASS_RATE;
        const passedEver = lessonPassed(key);
        const nextId = String(Number(key) + 1);
        const hasNextFree = key !== "eimi" && Number(nextId) <= FREE_MAX_LESSON && !!data.lessons[nextId];
        const canGoNext = (BETA_OPEN_ALL || passedEver) && hasNextFree;
        return section({
          heading,
          children: [
            passedThisTry
              ? status("success", `Passed! ${score} of ${list.length} (${pct}%).`)
              : status(
                  "warning",
                  BETA_OPEN_ALL
                    ? `${score} of ${list.length} (${pct}%). Aim for 70%+ to master this lesson.`
                    : `${score} of ${list.length} (${pct}%). Score at least 70% to unlock the next lesson.`,
                ),
            properties(recordRows),
            passedEver && key === String(data.johnLessons.length)
              ? callout(course.doneLead, course.doneBody)
              : null,
            wrap(
              canGoNext
                ? button({ label: `Next lesson (Lesson ${nextId}) →`, variant: "primary", onClick: () => openLesson(nextId) })
                : null,
              button({ label: "Practice again", variant: canGoNext ? "quiet" : "primary", onClick: redoPractice }),
            ),
          ],
        });
      }
      const picked = p.answers[practiceItem.id];
      const kind = practiceItem.kind ?? "choose";
      const hideGreek =
        practiceItem.greek &&
        practiceItem.greek.replace(/[*.]/g, "").trim() === (practiceItem.answer ?? "").replace(/\./g, "").trim();
      return section({
        heading,
        children: [
          text(practiceItem.ref),
          practiceItem.greek && !hideGreek ? text(practiceItem.greek) : null,
          text(practiceItem.prompt),
          kind === "choose"
            ? wrap(
                ...E.permute(practiceItem.options ?? [], `${practiceItem.id}:${p.attempts}`).map((opt) =>
                  button({
                    label: opt,
                    variant: picked?.pick === opt ? "primary" : "quiet",
                    onClick: () => lockPractice(practiceItem.id, opt, opt === practiceItem.answer),
                  }),
                ),
              )
            : null,
          kind === "tiles" || kind === "capstone" ? practiceTiles(practiceItem, picked) : null,
          kind === "match" ? practiceMatch(practiceItem, picked) : null,
          picked?.correct ? status("success", practiceItem.yes) : null,
          picked && !picked.correct ? status("warning", practiceItem.no) : null,
          kind === "capstone" && picked
            ? showModel
              ? text(`Model: ${practiceItem.model}`)
              : button({ label: "Show a model translation", onClick: () => { showModel = true; render(); } })
            : null,
        ].flat(),
      });
    }

    function header() {
      if (progress.view === "eimi") {
        return section({
          heading: data.eimi.heading,
          children: [
            text(data.eimi.blurb),
            progress.eimi.finalized ? status("success", "ἐστίν lesson complete.") : null,
          ],
        });
      }
      const built = builtLesson();
      const lesson = lessonState();
      return section({
        heading: `Lesson ${progress.lessonId}: ${built.title}`,
        children: [
          text(built.verses),
          lesson.finalized ? status("success", "Lesson complete.") : null,
        ],
      });
    }

    function sourcesBlock() {
      return section({
        heading: "Sources",
        collapsible: true,
        open: false,
        caption: storageOn
          ? "Your place and score are saved on this device."
          : "This browser would not save your place. Progress lasts only while the page is open.",
        children: [
          text(data.sources.text),
          el(
            "div",
            { class: "links" },
            ...data.sources.links.map((link) =>
              el("div", null, el("a", { href: link.href, target: "_blank", rel: "noopener noreferrer" }, link.title), el("span", { class: "site" }, link.site)),
            ),
          ),
        ],
      });
    }

    function render() {
      const { tab, view } = progress;
      const inLesson = view !== "map";
      const lesson = lessonState();
      const p = pack();
      const list = items();

      const hasCharts = inLesson && chartOptions().length > 0;
      const normTab = tab === "Charts" ? "Forms" : tab;
      const activeTab = normTab === "Forms" && !hasCharts ? "Lesson" : normTab;

      const body = [];
      if (inLesson) {
        const tabs = hasCharts ? ["Lesson", "Forms", "Words", "Practice"] : ["Lesson", "Words", "Practice"];
        body.push(segmented(tabs, activeTab, setTab));
      }
      if (activeTab === "Lesson" && view === "map") body.push(mapBody());
      if (activeTab === "Lesson" && view === "lesson") body.push(header(), johnBody());
      if (activeTab === "Lesson" && view === "eimi") body.push(header(), eimiBody());
      if (activeTab === "Forms" && hasCharts) body.push(...chartsBody());
      if (activeTab === "Words") body.push(wordsBody());
      if (activeTab === "Practice") body.push(practiceBody());
      if (inLesson) body.push(el("div", { class: "stepper-space", "aria-hidden": "true" }));

      const float = [];
      if (inLesson && activeTab === "Lesson") {
        const total = lessonSteps();
        const curStep = Math.min(lesson.step, total);
        const label = view === "eimi" ? E.eimiSectionLabel(curStep) : E.sectionLabel(curStep);
        float.push(
          el(
            "div",
            { class: "floating" },
            el(
              "div",
              { class: "floating-inner" },
              el("div", { class: "step-label" }, `Lesson · ${label}`),
              stepper(
                `Step ${curStep} of ${total}`,
                () => goToStep(curStep - 1),
                () => goToStep(curStep + 1),
                curStep <= 1,
                false,
              ),
            ),
          ),
        );
      } else if (inLesson && activeTab === "Forms" && hasCharts) {
        const opts = chartOptions();
        const curIdx = Math.max(0, opts.findIndex((o) => o.value === chart));
        const curOpt = opts[curIdx] || opts[0];
        float.push(
          el(
            "div",
            { class: "floating" },
            el(
              "div",
              { class: "floating-inner" },
              el("div", { class: "step-label" }, `Forms · ${curOpt ? curOpt.label : ""}`),
              stepper(
                opts.length > 1 ? `Form ${curIdx + 1} of ${opts.length}` : "Forms",
                () => {
                  if (curIdx > 0) {
                    chart = opts[curIdx - 1].value;
                    render();
                  } else {
                    setLessonState((c) => ({ ...c, step: lessonSteps() }));
                    setTab("Lesson");
                  }
                },
                () => {
                  if (curIdx < opts.length - 1) {
                    chart = opts[curIdx + 1].value;
                    render();
                  } else {
                    setTab("Words");
                  }
                },
                false,
                false,
              ),
            ),
          ),
        );
      } else if (inLesson && activeTab === "Words") {
        const opts = chartOptions();
        float.push(
          el(
            "div",
            { class: "floating" },
            el(
              "div",
              { class: "floating-inner" },
              el("div", { class: "step-label" }, "Words"),
              stepper(
                "Vocabulary",
                () => {
                  if (opts.length) {
                    chart = opts[opts.length - 1].value;
                    setTab("Forms");
                  } else {
                    setLessonState((c) => ({ ...c, step: lessonSteps() }));
                    setTab("Lesson");
                  }
                },
                () => {
                  setPractice((c) => ({ ...c, step: 1 }));
                  setTab("Practice");
                },
                false,
                false,
              ),
            ),
          ),
        );
      } else if (inLesson && activeTab === "Practice") {
        const screens = list.length + 1;
        const key = practiceKey();
        const nextId = String(Number(key) + 1);
        const canNextLesson = p.step >= screens && key !== "eimi" && lessonPassed(key) && lessonUnlocked(nextId);
        float.push(
          el(
            "div",
            { class: "floating" },
            el(
              "div",
              { class: "floating-inner" },
              el("div", { class: "step-label" }, p.step <= list.length ? `Practice · Question ${p.step} of ${list.length}` : "Practice · Score"),
              stepper(
                p.step <= list.length ? `Practice ${p.step} of ${list.length}` : "Score",
                () => goToPracticeStep(p.step - 1),
                () => goToPracticeStep(p.step + 1),
                false,
                p.step >= screens && !canNextLesson,
              ),
            ),
          ),
        );
      }

      const pageTitle =
        view === "lesson"
          ? `${course.shortTitle} · Lesson ${progress.lessonId}`
          : course.pageTitle;

      $root.replaceChildren(
        el(
          "header",
          { class: "page-header" },
          el(
            "div",
            { class: "page-header-row" },
            view !== "map" ? button({ label: "‹ Contents", variant: "quiet toc-back", onClick: openMap }) : null,
            el("h1", null, pageTitle),
          ),
        ),
        ...body,
        ...float,
      );
    }

    render();
    window.__gallicantus = { data, getProgress: () => progress, openLesson, openEimi, openMap, setTab };
  }
})();
