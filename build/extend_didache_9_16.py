#!/usr/bin/env python3
"""
Extend workbook/data/didache_unit1.json from Lessons 1–8 to Lessons 1–16
(completing the ENTIRE Didache, Chapters 1–16).
"""
import json

PATH = "/Users/babble/.gemini/antigravity/scratch/gallicantus-classics/workbook/data/didache_unit1.json"

PROPER = {"Δαυεὶδ", "Δαυείδ", "Ἰησοῦ"}


def norm_tile(w: str) -> str:
    return w if w in PROPER else w.lower()


def tok(ref, pairs):
    return {"ref": ref, "tokens": [{"word": w, "gloss": g, "after": a} for (w, g, a) in pairs]}


def choose(qid, ref, greek, options, answer):
    return {
        "id": qid,
        "kind": "choose",
        "ref": ref,
        "greek": greek,
        "prompt": "Translate into English:",
        "options": options,
        "answer": answer,
        "yes": f"Yes. {greek} = {answer}",
        "no": f"Check the Greek: {greek} = {answer}",
    }


def tiles(qid, ref, english, target, clauses=None):
    nt = [norm_tile(w) for w in target]
    joined = " ".join(target)
    item = {
        "id": qid,
        "kind": "tiles",
        "ref": ref,
        "english": f"“{english}”",
        "prompt": "Translate into Greek:",
        "tiles": list(nt),
        "target": list(nt),
        "yes": f"Yes. {joined}.",
        "no": f"Order: {joined}.",
    }
    if clauses:
        item["clauses"] = [[[norm_tile(w) for w in grp] for grp in cl] for cl in clauses]
    return item


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)

    lessons = data["lessons"]

    lessons["9"] = {
        "id": "9",
        "title": "Μετὰ δὲ τὸ ἐμπλησθῆναι “After being filled”",
        "verses": "Didache 10:1–2",
        "passages": [
            tok("Didache 10:1–2", [
                ("Μετὰ", "after (+ acc.)", " "), ("δὲ", "and, now", " "), ("τὸ", "the [act of]", " "),
                ("ἐμπλησθῆναι", "being filled (aor. pass. inf.)", " "), ("οὕτως", "thus, in this way", " "),
                ("εὐχαριστήσατε", "give thanks! (aor. impv. pl.)", "· "),
                ("Εὐχαριστοῦμέν", "we give thanks (1st pl. pres.)", " "), ("σοι", "to you (dat. sg.)", ", "),
                ("πάτερ", "Father (voc. sg.)", " "), ("ἅγιε", "holy (voc. sg.)", ", "),
                ("ὑπὲρ", "for, on behalf of (+ gen.)", " "), ("τοῦ", "the", " "), ("ἁγίου", "holy", " "),
                ("ὀνόματός", "name (gen. sg.)", " "), ("σου", "your", ", "),
                ("οὗ", "which (gen. sg. attracted)", " "), ("κατεσκήνωσας", "you caused to dwell (2nd sg. aor.)", " "),
                ("ἐν", "in", " "), ("ταῖς", "the", " "), ("καρδίαις", "hearts (dat. pl.)", " "),
                ("ἡμῶν", "our", "."),
            ]),
        ],
        "words": [
            ["μετὰ τό (+ inf.)", "after (doing something) — articular infinitive"],
            ["ἐμπίπλημι (aor. pass. inf. ἐμπλησθῆναι)", "to fill; pass.: to be filled / satisfied"],
            ["εὐχαριστέω", "I give thanks"],
            ["πατήρ, πατρός (voc. πάτερ)", "father"],
            ["κατασκηνόω", "I pitch a tent, cause to dwell, tabernacle"],
            ["καρδία, -ας (ἡ)", "heart"],
        ],
        "chartExtra": [
            {
                "value": "art_inf_d9",
                "label": "The Articular Infinitive (τὸ + Infinitive)",
                "columns": ["Construction", "Meaning"],
                "rows": [
                    ["μετὰ τὸ + inf.", "after doing X (μετὰ τὸ ἐμπλησθῆναι)"],
                    ["εἰς τὸ + inf.", "in order to do X (purpose)"],
                    ["πρὸ τοῦ + inf.", "before doing X"],
                    ["ἐν τῷ + inf.", "while doing X"],
                ],
                "note": "Greek turns any infinitive into a neuter noun by placing the neuter article (τό, τοῦ, τῷ) in front of it.",
            }
        ],
        "rules": [
            {
                "title": "Articular Infinitive with μετά",
                "rule": "Μετὰ τὸ ἐμπλησθῆναι literally means “after the to-be-filled” — i.e., “after you are filled” (after the communal meal).",
            },
            {
                "title": "Attraction of the Relative Pronoun",
                "rule": "In ὑπὲρ τοῦ ἁγίου ὀνόματός σου, οὗ κατεσκήνωσας, the relative pronoun οὗ is attracted into the genitive to match its antecedent ὀνόματος (instead of accusative ὅ).",
            },
        ],
        "practiceTitle": "Didache 10:1–2",
        "practice": [
            choose("d9_1", "Exercise 1.1", "Μετὰ δὲ τὸ ἐμπλησθῆναι οὕτως εὐχαριστήσατε.",
                   ["And after being filled, give thanks in this way.",
                    "Before eating, fast in this way.",
                    "After praying, sit down in this way.",
                    "And while being filled, keep silent."],
                   "And after being filled, give thanks in this way."),
            choose("d9_2", "Exercise 1.2", "Εὐχαριστοῦμέν σοι, πάτερ ἅγιε, ὑπὲρ τοῦ ἁγίου ὀνόματός σου.",
                   ["We give thanks to you, holy Father, for your holy name.",
                    "We pray to you, holy Father, for your kingdom.",
                    "Give thanks to the Father for the bread.",
                    "You gave thanks to us in your holy name."],
                   "We give thanks to you, holy Father, for your holy name."),
            tiles("d9_3", "Exercise 2.1", "We give thanks to you, holy Father.",
                  ["εὐχαριστοῦμέν", "σοι", "πάτερ", "ἅγιε"],
                  [[["εὐχαριστοῦμέν", "σοι"]], [["πάτερ", "ἅγιε"]]]),
            tiles("d9_4", "Exercise 2.2", "In our hearts.",
                  ["ἐν", "ταῖς", "καρδίαις", "ἡμῶν"],
                  [[["ἐν", "ταῖς", "καρδίαις", "ἡμῶν"]]]),
        ],
    }

    lessons["10"] = {
        "id": "10",
        "title": "Ἐλθέτω χάρις · Μαρὰν ἀθά “Let grace come! Maranatha!”",
        "verses": "Didache 10:6",
        "passages": [
            tok("Didache 10:6", [
                ("Ἐλθέτω", "let [it] come! (3rd sg. aor. impv.)", " "), ("χάρις", "grace (nom. sg. fem.)", " "),
                ("καὶ", "and", " "), ("παρελθέτω", "let [it] pass away! (3rd sg. aor. impv.)", " "),
                ("ὁ", "the", " "), ("κόσμος", "world (nom. sg.)", " "), ("οὗτος", "this", ". "),
                ("Ὡσαννὰ", "Hosanna!", " "), ("τῷ", "to the", " "), ("θεῷ", "God (dat. sg.)", " "),
                ("Δαυείδ", "of David", ". "), ("εἴ", "if", " "), ("τις", "anyone (indef.)", " "),
                ("ἅγιός", "holy (nom. sg.)", " "), ("ἐστιν", "is", ", "),
                ("ἐρχέσθω", "let him come! (3rd sg. pres. impv.)", "· "),
                ("εἴ", "if", " "), ("τις", "anyone", " "), ("οὐκ", "not", " "), ("ἔστι", "is", ", "),
                ("μετανοείτω", "let him repent! (3rd sg. pres. impv.)", "· "),
                ("μαρὰν", "our Lord (Aramaic)", " "), ("ἀθά", "come! (Aramaic)", "· "),
                ("ἀμήν", "Amen", "."),
            ]),
        ],
        "words": [
            ["χάρις, -ιτος (ἡ)", "grace, favor"],
            ["παρέρχομαι (aor. impv. παρελθέτω)", "I pass by, pass away"],
            ["κόσμος, -ου (ὁ)", "world, order"],
            ["εἴ τις", "if anyone (indefinite pronoun τις)"],
            ["μετανοέω (impv. μετανοείτω)", "I repent, change my mind"],
            ["μαρὰν ἀθά", "Aramaic: “Our Lord, come!” (cf. 1 Cor 16:22)"],
        ],
        "chartExtra": [
            {
                "value": "impv3_d10",
                "label": "Third-Person Singular Imperative (“Let him/it…”)",
                "columns": ["Voice", "Ending & Example"],
                "rows": [
                    ["Active (Pres. / Aor.)", "-τω : ἐλθέτω (“let come”), μετανοείτω (“let him repent”)"],
                    ["Middle / Deponent", "-σθω : ἐρχέσθω (“let him come”)"],
                    ["Passive (Aorist)", "-θήτω : δεχθήτω (“let him be received”)"],
                ],
                "note": "Greek has a true 3rd-person imperative (-τω / -σθω), translated “let him/it…” — heavily used in the Didache’s liturgical cries and church rules.",
            }
        ],
        "rules": [
            {
                "title": "Third-Person Imperatives (-τω / -σθω)",
                "rule": "Four 3rd-person imperatives drive this famous liturgical verse: ἐλθέτω (“let come”), παρελθέτω (“let pass away”), ἐρχέσθω (“let him come”), and μετανοείτω (“let him repent”).",
            },
            {
                "title": "Aramaic Liturgical Echoes",
                "rule": "Ὡσαννά (“Hosanna”), μαρὰν ἀθά (“Our Lord, come!”), and ἀμήν (“Amen”) preserve the Semitic worship cries of the earliest Jerusalem church inside Greek liturgy.",
            },
        ],
        "practiceTitle": "Didache 10:6",
        "practice": [
            choose("d10_1", "Exercise 1.1", "Ἐλθέτω χάρις καὶ παρελθέτω ὁ κόσμος οὗτος.",
                   ["Let grace come and let this world pass away.",
                    "Grace has come and this world remains.",
                    "Let the world come and let grace pass away.",
                    "May grace guard this world."],
                   "Let grace come and let this world pass away."),
            choose("d10_2", "Exercise 1.2", "Εἴ τις ἅγιός ἐστιν, ἐρχέσθω· εἴ τις οὐκ ἔστι, μετανοείτω.",
                   ["If anyone is holy, let him come; if anyone is not, let him repent.",
                    "Whoever is holy has come; whoever is not has repented.",
                    "If you are holy, come; if not, depart.",
                    "Every holy person comes and repents."],
                   "If anyone is holy, let him come; if anyone is not, let him repent."),
            tiles("d10_3", "Exercise 2.1", "Let grace come and let this world pass away.",
                  ["ἐλθέτω", "χάρις", "καὶ", "παρελθέτω", "ὁ", "κόσμος", "οὗτος"],
                  [[["ἐλθέτω", "χάρις"]], [["καὶ"]], [["παρελθέτω", "ὁ", "κόσμος", "οὗτος"]]]),
            tiles("d10_4", "Exercise 2.2", "If anyone is holy, let him come.",
                  ["εἴ", "τις", "ἅγιός", "ἐστιν", "ἐρχέσθω"],
                  [[["εἴ", "τις", "ἅγιός", "ἐστιν"]], [["ἐρχέσθω"]]]),
        ],
    }

    lessons["11"] = {
        "id": "11",
        "title": "Περὶ τῶν ἀποστόλων καὶ προφητῶν “Concerning apostles and prophets”",
        "verses": "Didache 11:1, 3",
        "passages": [
            tok("Didache 11:1, 3", [
                ("Ὃς", "whoever", " "), ("ἂν", "(indefinite particle)", " "), ("οὖν", "therefore", " "),
                ("ἐλθὼν", "having come (aor. part.)", " "), ("διδάξῃ", "teaches (3rd sg. aor. subj.)", " "),
                ("ὑμᾶς", "you (acc. pl.)", " "), ("ταῦτα", "these things", " "), ("πάντα", "all", " "),
                ("τὰ", "the [things]", " "), ("προειρημένα", "spoken beforehand (perf. pass. part.)", ", "),
                ("δέξασθε", "receive! (2nd pl. aor. mid. impv.)", " "), ("αὐτόν", "him", ". "),
                ("Περὶ", "concerning (+ gen.)", " "), ("δὲ", "and, now", " "), ("τῶν", "the", " "),
                ("ἀποστόλων", "apostles (gen. pl.)", " "), ("καὶ", "and", " "),
                ("προφητῶν", "prophets (gen. pl.)", ", "), ("κατὰ", "according to (+ acc.)", " "),
                ("τὸ", "the", " "), ("δόγμα", "decree / teaching (acc. sg.)", " "),
                ("τοῦ", "of the", " "), ("εὐαγγελίου", "Gospel (gen. sg.)", " "),
                ("οὕτω", "thus, so", " "), ("ποιήσατε", "do! (2nd pl. aor. impv.)", "."),
            ]),
        ],
        "words": [
            ["ὃς ἄν (+ subj.)", "whoever (general/indefinite relative)"],
            ["διδάσκω (aor. subj. διδάξῃ)", "I teach"],
            ["προλέγω (perf. pass. part. προειρημένος)", "I say beforehand"],
            ["δέχομαι (aor. mid. impv. δέξασθε)", "I receive, welcome"],
            ["ἀπόστολος, -ου (ὁ)", "apostle, envoy"],
            ["προφήτης, -ου (ὁ)", "prophet"],
            ["δόγμα, -ατος (τό)", "decree, ordinance, teaching"],
            ["εὐαγγέλιον, -ου (τό)", "good news, Gospel"],
        ],
        "chartExtra": [
            {
                "value": "hos_an_d11",
                "label": "Indefinite Relative Clauses (ὃς ἄν + Subjunctive)",
                "columns": ["Greek", "Meaning"],
                "rows": [
                    ["ὃς ἂν διδάξῃ", "whoever teaches (aor. subj.)"],
                    ["ἐάν τις ἔλθῃ", "if anyone comes (aor. subj.)"],
                    ["ὅσα ἂν θέλωσιν", "whatever things they wish (pres. subj.)"],
                ],
                "note": "The particle ἄν combined with a relative pronoun (ὅς) or εἰ (= ἐάν) always triggers the subjunctive mood for general conditions.",
            }
        ],
        "rules": [
            {
                "title": "Περὶ δέ — Topic Marker",
                "rule": "Throughout Chapters 7–11, the Didache introduces each new church-order topic with Περὶ δὲ + genitive (“Now concerning baptism… concerning the Eucharist… concerning apostles and prophets”), just like Paul in 1 Corinthians.",
            },
            {
                "title": "Aorist Imperatives in Instructions",
                "rule": "Δέξασθε (“receive!” — aorist middle) and ποιήσατε (“do!” — aorist active) give crisp, decisive commands.",
            },
        ],
        "practiceTitle": "Didache 11:1, 3",
        "practice": [
            choose("d11_1", "Exercise 1.1", "Ὃς ἂν οὖν ἐλθὼν διδάξῃ ὑμᾶς ταῦτα πάντα, δέξασθε αὐτόν.",
                   ["Whoever therefore comes and teaches you all these things, receive him.",
                    "Whoever refuses to teach you these things, send him away.",
                    "He who came and taught you has been received.",
                    "Do not receive anyone who teaches these things."],
                   "Whoever therefore comes and teaches you all these things, receive him."),
            choose("d11_2", "Exercise 1.2", "Κατὰ τὸ δόγμα τοῦ εὐαγγελίου οὕτω ποιήσατε.",
                   ["Act thus according to the decree of the Gospel.",
                    "Read the decree of the Gospel aloud.",
                    "Thus the apostles wrote the Gospel.",
                    "Keep the decree of the prophets."],
                   "Act thus according to the decree of the Gospel."),
            tiles("d11_3", "Exercise 2.1", "Now concerning the apostles and prophets.",
                  ["περὶ", "δὲ", "τῶν", "ἀποστόλων", "καὶ", "προφητῶν"],
                  [[["περὶ", "δὲ", "τῶν", "ἀποστόλων", "καὶ", "προφητῶν"]]]),
            tiles("d11_4", "Exercise 2.2", "According to the decree of the Gospel.",
                  ["κατὰ", "τὸ", "δόγμα", "τοῦ", "εὐαγγελίου"],
                  [[["κατὰ", "τὸ", "δόγμα", "τοῦ", "εὐαγγελίου"]]]),
        ],
    }

    lessons["12"] = {
        "id": "12",
        "title": "Πᾶς ὁ ἐρχόμενος ἐν ὀνόματι κυρίου “Hospitality and honest work”",
        "verses": "Didache 12:1, 3",
        "passages": [
            tok("Didache 12:1, 3", [
                ("Πᾶς", "everyone (nom. sg.)", " "), ("δὲ", "and", " "), ("ὁ", "the [one]", " "),
                ("ἐρχόμενος", "coming (pres. part.)", " "), ("ἐν", "in", " "),
                ("ὀνόματι", "name (dat. sg.)", " "), ("κυρίου", "of [the] Lord", " "),
                ("δεχθήτω", "let him be received! (3rd sg. aor. pass. impv.)", ". "),
                ("εἰ", "if", " "), ("δὲ", "but", " "), ("θέλει", "he wishes (3rd sg. pres.)", " "),
                ("πρὸς", "with, beside (+ acc.)", " "), ("ὑμᾶς", "you (acc. pl.)", " "),
                ("καθῆσθαι", "to settle / stay (pres. inf.)", ", "),
                ("τεχνίτης", "craftsman (nom. sg.)", " "), ("ὤν", "being (pres. part. of εἰμί)", ", "),
                ("ἐργαζέσθω", "let him work! (3rd sg. pres. mid. impv.)", " "), ("καὶ", "and", " "),
                ("φαγέτω", "let him eat! (3rd sg. aor. impv.)", "."),
            ]),
        ],
        "words": [
            ["δεχθήτω", "let him be received! (3rd sg. aor. pass. impv. of δέχομαι)"],
            ["θέλω", "I wish, want"],
            ["κάθημαι (inf. καθῆσθαι)", "I sit, dwell, settle"],
            ["τεχνίτης, -ου (ὁ)", "craftsman, artisan"],
            ["ὤν, οὖσα, ὄν", "being (pres. part. of εἰμί)"],
            ["ἐργάζομαι (impv. ἐργαζέσθω)", "I work, labor"],
            ["ἐσθίω (2nd aor. impv. φαγέτω)", "I eat"],
        ],
        "chartExtra": [
            {
                "value": "part_eimi_d12",
                "label": "Present Participle of εἰμί (“being”)",
                "columns": ["Masculine", "Feminine", "Neuter"],
                "rows": [
                    ["Nom. ὤν", "οὖσα", "ὄν"],
                    ["Gen. ὄντος", "οὔσης", "ὄντος"],
                    ["Pl. ὄντες", "οὖσαι", "ὄντα"],
                ],
                "note": "τεχνίτης ὤν = “being a craftsman” (if he has a trade, let him work and eat!).",
            }
        ],
        "rules": [
            {
                "title": "Articular Participle as Noun",
                "rule": "Πᾶς ὁ ἐρχόμενος literally means “every the-one-coming” — i.e., “everyone who comes” in the name of the Lord.",
            },
            {
                "title": "Passive vs. Middle 3rd-Person Imperatives",
                "rule": "Notice the three voices in one passage: passive δεχθήτω (“let him be received”), deponent middle ἐργαζέσθω (“let him work”), and active φαγέτω (“let him eat”).",
            },
        ],
        "practiceTitle": "Didache 12:1, 3",
        "practice": [
            choose("d12_1", "Exercise 1.1", "Πᾶς δὲ ὁ ἐρχόμενος ἐν ὀνόματι κυρίου δεχθήτω.",
                   ["Let everyone who comes in the name of the Lord be received.",
                    "Everyone who comes in the name of the Lord shall teach.",
                    "Do not receive those who come in their own name.",
                    "Every traveler receives the name of the Lord."],
                   "Let everyone who comes in the name of the Lord be received."),
            choose("d12_2", "Exercise 1.2", "Εἰ δὲ θέλει πρὸς ὑμᾶς καθῆσθαι, τεχνίτης ὤν, ἐργαζέσθω καὶ φαγέτω.",
                   ["But if he wishes to settle with you, being a craftsman, let him work and eat.",
                    "If he does not wish to work, let him stay with you anyway.",
                    "Because he is a craftsman, let him depart and work.",
                    "If a craftsman comes to you, give him food without work."],
                   "But if he wishes to settle with you, being a craftsman, let him work and eat."),
            tiles("d12_3", "Exercise 2.1", "Everyone who comes in the name of the Lord.",
                  ["πᾶς", "ὁ", "ἐρχόμενος", "ἐν", "ὀνόματι", "κυρίου"],
                  [[["πᾶς", "ὁ", "ἐρχόμενος"]], [["ἐν", "ὀνόματι", "κυρίου"]]]),
            tiles("d12_4", "Exercise 2.2", "Let him work and let him eat.",
                  ["ἐργαζέσθω", "καὶ", "φαγέτω"],
                  [[["ἐργαζέσθω", "καὶ", "φαγέτω"]]]),
        ],
    }

    lessons["13"] = {
        "id": "13",
        "title": "Ἄξιός ἐστι τῆς τροφῆς αὐτοῦ “Worthy of his food”",
        "verses": "Didache 13:1–2",
        "passages": [
            tok("Didache 13:1–2", [
                ("Πᾶς", "every", " "), ("δὲ", "and", " "), ("προφήτης", "prophet (nom. sg.)", " "),
                ("ἀληθινὸς", "true, genuine (nom. sg.)", " "), ("θέλων", "wishing (pres. part.)", " "),
                ("καθῆσθαι", "to settle (pres. inf.)", " "), ("πρὸς", "with (+ acc.)", " "),
                ("ὑμᾶς", "you", " "), ("ἄξιός", "worthy (nom. sg.)", " "), ("ἐστι", "is", " "),
                ("τῆς", "of the", " "), ("τροφῆς", "food / nourishment (gen. sg.)", " "),
                ("αὐτοῦ", "his", ". "), ("ὡσαύτως", "likewise", " "),
                ("διδάσκαλος", "teacher (nom. sg.)", " "), ("ἀληθινός", "true", " "),
                ("ἐστιν", "is", " "), ("ἄξιος", "worthy", " "), ("καὶ", "also", " "),
                ("αὐτὸς", "himself", " "), ("ὥσπερ", "just as", " "), ("ὁ", "the", " "),
                ("ἐργάτης", "worker (nom. sg.)", " "), ("τῆς", "of the", " "),
                ("τροφῆς", "food (gen. sg.)", " "), ("αὐτοῦ", "his", "."),
            ]),
        ],
        "words": [
            ["ἀληθινός, -ή, -όν", "true, genuine"],
            ["ἄξιος, -α, -ον (+ gen.)", "worthy (of)"],
            ["τροφή, -ῆς (ἡ)", "food, nourishment, support"],
            ["ὡσαύτως", "likewise, in the same way"],
            ["διδάσκαλος, -ου (ὁ)", "teacher"],
            ["ὥσπερ", "just as, even as"],
            ["ἐργάτης, -ου (ὁ)", "worker, laborer"],
        ],
        "chartExtra": [
            {
                "value": "gen_adj_d13",
                "label": "Genitive with Adjectives of Worth (ἄξιος + Gen.)",
                "columns": ["Greek", "English"],
                "rows": [
                    ["ἄξιος τῆς τροφῆς αὐτοῦ", "worthy of his food (cf. Matt 10:10)"],
                    ["ἄξιος τοῦ κυρίου", "worthy of the Lord (Didache 15:1)"],
                    ["μεστὸς ἀγάπης", "full of love"],
                ],
                "note": "Adjectives of worth, fullness, or sharing take the GENITIVE case in Greek without a preposition.",
            }
        ],
        "rules": [
            {
                "title": "Echo of Matthew 10:10",
                "rule": "Ἄξιός ἐστι τῆς τροφῆς αὐτοῦ (“worthy of his food”) directly echoes Jesus’ saying in Matthew 10:10 (ἄξιος γὰρ ὁ ἐργάτης τῆς τροφῆς αὐτοῦ).",
            },
            {
                "title": "Intensive αὐτός",
                "rule": "In καὶ αὐτός (“he himself also”), nominative αὐτός without the article is intensive (“himself”), whereas oblique αὐτοῦ (“of him / his”) is the ordinary 3rd-person pronoun.",
            },
        ],
        "practiceTitle": "Didache 13:1–2",
        "practice": [
            choose("d13_1", "Exercise 1.1", "Πᾶς δὲ προφήτης ἀληθινὸς θέλων καθῆσθαι πρὸς ὑμᾶς ἄξιός ἐστι τῆς τροφῆς αὐτοῦ.",
                   ["Every true prophet wishing to settle with you is worthy of his food.",
                    "Every prophet must bring his own food to you.",
                    "A false prophet is not worthy to stay with you.",
                    "Every true teacher wishes to share food with the prophets."],
                   "Every true prophet wishing to settle with you is worthy of his food."),
            choose("d13_2", "Exercise 1.2", "Ὡσαύτως διδάσκαλος ἀληθινός ἐστιν ἄξιος ὥσπερ ὁ ἐργάτης τῆς τροφῆς αὐτοῦ.",
                   ["Likewise a true teacher is worthy, just as the worker, of his food.",
                    "A worker is greater than a true teacher.",
                    "Likewise every worker should become a teacher.",
                    "The teacher gives food to the worker."],
                   "Likewise a true teacher is worthy, just as the worker, of his food."),
            tiles("d13_3", "Exercise 2.1", "He is worthy of his food.",
                  ["ἄξιός", "ἐστι", "τῆς", "τροφῆς", "αὐτοῦ"],
                  [[["ἄξιός", "ἐστι"]], [["τῆς", "τροφῆς", "αὐτοῦ"]]]),
            tiles("d13_4", "Exercise 2.2", "Just as the worker.",
                  ["ὥσπερ", "ὁ", "ἐργάτης"],
                  [[["ὥσπερ", "ὁ", "ἐργάτης"]]]),
        ],
    }

    lessons["14"] = {
        "id": "14",
        "title": "Κατὰ κυριακὴν κυρίου “On the Lord’s Day”",
        "verses": "Didache 14:1",
        "passages": [
            tok("Didache 14:1", [
                ("Κατὰ", "on, according to (+ acc.)", " "), ("κυριακὴν", "Lord’s [day] (acc. sg. fem.)", " "),
                ("δὲ", "and", " "), ("κυρίου", "of [the] Lord (gen. sg.)", " "),
                ("συναχθέντες", "having been gathered together (aor. pass. part.)", " "),
                ("κλάσατε", "break! (2nd pl. aor. impv.)", " "), ("ἄρτον", "bread (acc. sg.)", " "),
                ("καὶ", "and", " "), ("εὐχαριστήσατε", "give thanks! (2nd pl. aor. impv.)", ", "),
                ("προεξομολογησάμενοι", "having first confessed (aor. mid. part.)", " "),
                ("τὰ", "the", " "), ("παραπτώματα", "transgressions (acc. pl. neut.)", " "),
                ("ὑμῶν", "your", ", "), ("ὅπως", "in order that (+ subj.)", " "),
                ("καθαρὰ", "pure (nom. sg. fem.)", " "), ("ἡ", "the", " "),
                ("θυσία", "sacrifice (nom. sg. fem.)", " "), ("ὑμῶν", "your", " "),
                ("ᾖ", "may be (3rd sg. pres. subj. of εἰμί)", "."),
            ]),
        ],
        "words": [
            ["κυριακή, -ῆς (ἡ)", "the Lord’s Day (Sunday; lit. “belonging to the Lord”)"],
            ["συνάγω (aor. pass. part. συναχθέντες)", "I gather together"],
            ["κλάω (aor. impv. κλάσατε)", "I break (bread)"],
            ["προεξομολογέομαι", "I confess beforehand"],
            ["παράπτωμα, -ατος (τό)", "transgression, trespass, sin"],
            ["ὅπως (+ subj.)", "in order that, so that"],
            ["καθαρός, -ά, -όν", "pure, clean"],
            ["θυσία, -ας (ἡ)", "sacrifice, offering"],
        ],
        "chartExtra": [
            {
                "value": "subj_eimi_d14",
                "label": "Present Subjunctive of εἰμί (“may be”)",
                "columns": ["Singular", "Plural"],
                "rows": [
                    ["1st ὦ", "ὦμεν"],
                    ["2nd ᾖς", "ἦτε"],
                    ["3rd ᾖ (ὅπως καθαρὰ ᾖ)", "ὦσι(ν)"],
                ],
                "note": "In ὅπως καθαρὰ ἡ θυσία ὑμῶν ᾖ (“so that your sacrifice may be pure”), ᾖ is the 3rd-person singular subjunctive of εἰμί.",
            }
        ],
        "rules": [
            {
                "title": "Κατὰ κυριακήν — Earliest Christian Sunday Worship",
                "rule": "Didache 14:1 is one of the earliest surviving descriptions of Sunday Eucharist: gather together (συναχθέντες), break bread (κλάσατε ἄρτον), give thanks (εὐχαριστήσατε), and confess transgressions first.",
            },
            {
                "title": "Purpose Clauses with ὅπως + Subjunctive",
                "rule": "Like ἵνα, the conjunction ὅπως (“in order that”) takes the subjunctive (ᾖ) to express purpose.",
            },
        ],
        "practiceTitle": "Didache 14:1",
        "practice": [
            choose("d14_1", "Exercise 1.1", "Κατὰ κυριακὴν δὲ κυρίου συναχθέντες κλάσατε ἄρτον καὶ εὐχαριστήσατε.",
                   ["On the Lord’s Day, having gathered together, break bread and give thanks.",
                    "Every day of the week, fast and break bread.",
                    "On the Lord’s Day, remain at home and give thanks.",
                    "Having broken bread, gather together on the Lord’s Day."],
                   "On the Lord’s Day, having gathered together, break bread and give thanks."),
            choose("d14_2", "Exercise 1.2", "Ὅπως καθαρὰ ἡ θυσία ὑμῶν ᾖ.",
                   ["So that your sacrifice may be pure.",
                    "Because your sacrifice is pure.",
                    "Your sacrifice was pure.",
                    "Bring a pure sacrifice to the altar."],
                   "So that your sacrifice may be pure."),
            tiles("d14_3", "Exercise 2.1", "Break bread and give thanks.",
                  ["κλάσατε", "ἄρτον", "καὶ", "εὐχαριστήσατε"],
                  [[["κλάσατε", "ἄρτον"]], [["καὶ"]], [["εὐχαριστήσατε"]]]),
            tiles("d14_4", "Exercise 2.2", "So that your sacrifice may be pure.",
                  ["ὅπως", "καθαρὰ", "ἡ", "θυσία", "ὑμῶν", "ᾖ"],
                  [[["ὅπως"]], [["καθαρὰ"]], [["ἡ", "θυσία", "ὑμῶν"]], [["ᾖ"]]]),
        ],
    }

    lessons["15"] = {
        "id": "15",
        "title": "Χειροτονήσατε ἐπισκόπους καὶ διακόνους “Appoint bishops and deacons”",
        "verses": "Didache 15:1–2",
        "passages": [
            tok("Didache 15:1–2", [
                ("Χειροτονήσατε", "appoint / elect! (2nd pl. aor. impv.)", " "), ("οὖν", "therefore", " "),
                ("ἑαυτοῖς", "for yourselves (dat. pl. refl.)", " "),
                ("ἐπισκόπους", "bishops / overseers (acc. pl.)", " "), ("καὶ", "and", " "),
                ("διακόνους", "deacons / servants (acc. pl.)", " "), ("ἀξίους", "worthy (acc. pl.)", " "),
                ("τοῦ", "of the", " "), ("κυρίου", "Lord (gen. sg.)", ", "),
                ("ἄνδρας", "men (acc. pl.)", " "), ("πραεῖς", "meek / gentle (acc. pl.)", " "),
                ("καὶ", "and", " "), ("ἀφιλαργύρους", "not loving money (acc. pl.)", " "),
                ("καὶ", "and", " "), ("ἀληθεῖς", "truthful (acc. pl.)", " "),
                ("καὶ", "and", " "), ("δεδοκιμασμένους", "tested / approved (perf. pass. part.)", ". "),
                ("μὴ", "not", " "), ("οὖν", "therefore", " "),
                ("ὑπερίδητε", "despise / overlook! (2nd pl. aor. subj.)", " "), ("αὐτούς", "them", "."),
            ]),
        ],
        "words": [
            ["χειροτονέω", "I appoint, elect (lit. stretch out the hand to vote)"],
            ["ἑαυτοῖς", "for yourselves (reflexive pronoun, dat. pl.)"],
            ["ἐπίσκοπος, -ου (ὁ)", "overseer, bishop"],
            ["διάκονος, -ου (ὁ)", "servant, minister, deacon"],
            ["πραΰς, πραεῖα, πραΰ", "meek, gentle"],
            ["ἀφιλάργυρος, -ον", "not loving money, free from greed"],
            ["δοκιμάζω (perf. pass. part. δεδοκιμασμένος)", "I test, approve"],
            ["ὑπεροράω (aor. subj. ὑπερίδητε)", "I overlook, despise"],
        ],
        "chartExtra": [
            {
                "value": "perf_part_d15",
                "label": "Perfect Passive Participle (-μένος)",
                "columns": ["Verb", "Perf. Pass. Part. & Meaning"],
                "rows": [
                    ["δοκιμάζω (test)", "δεδοκιμασμένους (“having been tested / approved”)"],
                    ["τιμάω (honor)", "τετιμημένοι (“honored” — Didache 15:2)"],
                    ["προλέγω (say before)", "προειρημένα (“spoken beforehand” — Didache 11:1)"],
                ],
                "note": "Reduplication (δε-, τε-) + -μένος marks a completed action whose resulting state still stands.",
            }
        ],
        "rules": [
            {
                "title": "Prohibition: μή + Aorist Subjunctive",
                "rule": "In μὴ οὖν ὑπερίδητε αὐτούς (“therefore do not despise them”), Greek uses μή + aorist subjunctive (not aorist imperative) to forbid an action.",
            },
            {
                "title": "Compound Adjectives with Alpha Privative",
                "rule": "Ἀ-φιλ-άργυρος breaks down cleanly: ἀ- (“not”) + φιλ- (“loving”) + ἄργυρος (“silver/money”) = “not money-loving.”",
            },
        ],
        "practiceTitle": "Didache 15:1–2",
        "practice": [
            choose("d15_1", "Exercise 1.1", "Χειροτονήσατε οὖν ἑαυτοῖς ἐπισκόπους καὶ διακόνους ἀξίους τοῦ κυρίου.",
                   ["Appoint therefore for yourselves bishops and deacons worthy of the Lord.",
                    "The bishops and deacons appointed you for the Lord.",
                    "Test the bishops and deacons before the Lord.",
                    "Send out bishops and deacons to the churches."],
                   "Appoint therefore for yourselves bishops and deacons worthy of the Lord."),
            choose("d15_2", "Exercise 1.2", "Μὴ οὖν ὑπερίδητε αὐτούς.",
                   ["Therefore do not despise them.",
                    "Therefore obey them in everything.",
                    "Do not appoint them hastily.",
                    "Therefore remember them always."],
                   "Therefore do not despise them."),
            tiles("d15_3", "Exercise 2.1", "Bishops and deacons worthy of the Lord.",
                  ["ἐπισκόπους", "καὶ", "διακόνους", "ἀξίους", "τοῦ", "κυρίου"],
                  [[["ἐπισκόπους", "καὶ", "διακόνους"]], [["ἀξίους", "τοῦ", "κυρίου"]]]),
            tiles("d15_4", "Exercise 2.2", "Therefore do not despise them.",
                  ["μὴ", "οὖν", "ὑπερίδητε", "αὐτούς"],
                  [[["μὴ", "οὖν", "ὑπερίδητε", "αὐτούς"]]]),
        ],
    }

    lessons["16"] = {
        "id": "16",
        "title": "Γρηγορεῖτε · Ἥξει ὁ κύριος “Watch! The Lord will come”",
        "verses": "Didache 16:1, 7–8",
        "passages": [
            tok("Didache 16:1, 7–8", [
                ("Γρηγορεῖτε", "watch / stay awake! (2nd pl. pres. impv.)", " "),
                ("ὑπὲρ", "over, for (+ gen.)", " "), ("τῆς", "the", " "), ("ζωῆς", "life (gen. sg.)", " "),
                ("ὑμῶν", "your", "· "), ("γίνεσθε", "become / be! (2nd pl. pres. impv.)", " "),
                ("ἕτοιμοι", "ready (nom. pl.)", "· "), ("οὐ", "not", " "), ("γὰρ", "for", " "),
                ("οἴδατε", "you know (2nd pl. perf.)", " "), ("τὴν", "the", " "),
                ("ὥραν", "hour (acc. sg.)", ", "), ("ἐν", "in", " "), ("ᾗ", "which (dat. sg. fem.)", " "),
                ("ὁ", "the", " "), ("κύριος", "Lord", " "), ("ἡμῶν", "our", " "),
                ("ἔρχεται", "is coming (3rd sg. pres.)", ". "),
                ("Ἥξει", "will come (3rd sg. fut.)", " "), ("ὁ", "the", " "), ("κύριος", "Lord", " "),
                ("καὶ", "and", " "), ("πάντες", "all", " "), ("οἱ", "the", " "),
                ("ἅγιοι", "holy ones / saints (nom. pl.)", " "), ("μετ’", "with (+ gen.)", " "),
                ("αὐτοῦ", "him", ". "), ("τότε", "then", " "),
                ("ὄψεται", "will see (3rd sg. fut. of ὁράω)", " "), ("ὁ", "the", " "),
                ("κόσμος", "world", " "), ("τὸν", "the", " "), ("κύριον", "Lord (acc. sg.)", " "),
                ("ἐρχόμενον", "coming (pres. part. acc. sg.)", " "), ("ἐπάνω", "upon, above (+ gen.)", " "),
                ("τῶν", "the", " "), ("νεφελῶν", "clouds (gen. pl.)", " "),
                ("τοῦ", "of the", " "), ("οὐρανοῦ", "heaven (gen. sg.)", "."),
            ]),
        ],
        "words": [
            ["γρηγορέω", "I watch, stay awake, keep vigil"],
            ["ἕτοιμος, -η, -ον", "ready, prepared"],
            ["οἶδα (2nd pl. οἴδατε)", "I know (perfect form with present meaning)"],
            ["ὥρα, -ας (ἡ)", "hour, time"],
            ["ἥκω (fut. ἥξει)", "I have come; fut.: I will come"],
            ["ὁράω (fut. ὄψεται)", "I see; fut. deponent: he/it will see"],
            ["ἐπάνω (+ gen.)", "upon, above"],
            ["νεφέλη, -ης (ἡ)", "cloud"],
        ],
        "chartExtra": [
            {
                "value": "fut_d16",
                "label": "Future Tense in the Didache’s Finale",
                "columns": ["Form", "Verb & Meaning"],
                "rows": [
                    ["ἥξει", "ἥκω — “he will come” (3rd sg. fut. act.)"],
                    ["ὄψεται", "ὁράω — “he/it will see” (3rd sg. fut. mid. dep.)"],
                    ["σωθήσονται", "σῴζω — “they will be saved” (3rd pl. fut. pass., 16:5)"],
                    ["φανήσεται", "φαίνω — “will appear” (3rd sg. fut. pass., 16:6)"],
                ],
                "note": "With Didache 16:8, you have read through the entire Didache from “There are two ways” (1:1) to the coming of the Lord on the clouds of heaven (16:8).",
            }
        ],
        "rules": [
            {
                "title": "Οἶδα — Perfect with Present Meaning",
                "rule": "Οὐ γὰρ οἴδατε τὴν ὥραν (“for you do not know the hour”) uses οἶδα (2nd pl. οἴδατε), a perfect-tense verb meaning “I have seen → I know.”",
            },
            {
                "title": "Apocalyptic Finale (Zechariah 14:5 & Daniel 7:13)",
                "rule": "The Didache closes by weaving Zechariah 14:5 (“the Lord will come and all his saints with him”) and Daniel 7:13 / Matthew 24:30 (“coming upon the clouds of heaven”) into one final vision.",
            },
        ],
        "practiceTitle": "Didache 16:1, 7–8",
        "practice": [
            choose("d16_1", "Exercise 1.1", "Γρηγορεῖτε ὑπὲρ τῆς ζωῆς ὑμῶν· γίνεσθε ἕτοιμοι.",
                   ["Watch over your life; be ready.",
                    "Pray for your life and rest in peace.",
                    "Guard your house and be strong.",
                    "Watch the heavens until the hour comes."],
                   "Watch over your life; be ready."),
            choose("d16_2", "Exercise 1.2", "Οὐ γὰρ οἴδατε τὴν ὥραν, ἐν ᾗ ὁ κύριος ἡμῶν ἔρχεται.",
                   ["For you do not know the hour in which our Lord is coming.",
                    "For you know the day on which our Lord came.",
                    "Do not fear the hour when the Lord appears.",
                    "For the hour of our Lord has already arrived."],
                   "For you do not know the hour in which our Lord is coming."),
            choose("d16_3", "Exercise 1.3", "Τότε ὄψεται ὁ κόσμος τὸν κύριον ἐρχόμενον ἐπάνω τῶν νεφελῶν τοῦ οὐρανοῦ.",
                   ["Then the world will see the Lord coming upon the clouds of heaven.",
                    "Then the saints will rise above the clouds of heaven.",
                    "Then the Lord will hide the world beneath the clouds.",
                    "Then the heavens will open and the world will pass away."],
                   "Then the world will see the Lord coming upon the clouds of heaven."),
            tiles("d16_4", "Exercise 2.1", "The Lord will come and all the saints with him.",
                  ["ἥξει", "ὁ", "κύριος", "καὶ", "πάντες", "οἱ", "ἅγιοι", "μετ’", "αὐτοῦ"],
                  [[["ἥξει", "ὁ", "κύριος"]], [["καὶ"]], [["πάντες", "οἱ", "ἅγιοι", "μετ’", "αὐτοῦ"]]]),
            tiles("d16_5", "Exercise 2.2", "Watch over your life.",
                  ["γρηγορεῖτε", "ὑπὲρ", "τῆς", "ζωῆς", "ὑμῶν"],
                  [[["γρηγορεῖτε"]], [["ὑπὲρ", "τῆς", "ζωῆς", "ὑμῶν"]]]),
        ],
    }

    extra_john = [
        {"id": "9", "title": "Lesson 9", "verses": "Didache 10:1–2", "blurb": "After Being Filled — articular infinitive & relative attraction"},
        {"id": "10", "title": "Lesson 10", "verses": "Didache 10:6", "blurb": "Maranatha! — 3rd-person imperatives & liturgical cries"},
        {"id": "11", "title": "Lesson 11", "verses": "Didache 11:1, 3", "blurb": "Apostles & Prophets — ὃς ἄν + subjunctive & περὶ δέ"},
        {"id": "12", "title": "Lesson 12", "verses": "Didache 12:1, 3", "blurb": "Hospitality & Labor — passive/middle imperatives & ὤν"},
        {"id": "13", "title": "Lesson 13", "verses": "Didache 13:1–2", "blurb": "Worthy of His Food — ἄξιος + genitive & intensive αὐτός"},
        {"id": "14", "title": "Lesson 14", "verses": "Didache 14:1", "blurb": "The Lord’s Day — Sunday assembly & ὅπως + subjunctive"},
        {"id": "15", "title": "Lesson 15", "verses": "Didache 15:1–2", "blurb": "Bishops & Deacons — perfect passive participles & prohibitions"},
        {"id": "16", "title": "Lesson 16", "verses": "Didache 16:1, 7–8", "blurb": "Watch! The Lord Will Come — future tense & apocalyptic finale"},
    ]
    extra_map = [
        {"lesson": "IX", "verses": "Didache 10:1–2", "about": "μετὰ τὸ ἐμπλησθῆναι — articular infinitive, thanksgiving for the Name", "status": "Ready"},
        {"lesson": "X", "verses": "Didache 10:6", "about": "ἐλθέτω χάρις · μαρὰν ἀθά — 3rd-person imperatives, liturgical cries", "status": "Ready"},
        {"lesson": "XI", "verses": "Didache 11:1, 3", "about": "περὶ ἀποστόλων καὶ προφητῶν — ὃς ἄν + subjunctive, δέξασθε", "status": "Ready"},
        {"lesson": "XII", "verses": "Didache 12:1, 3", "about": "ὁ ἐρχόμενος ἐν ὀνόματι κυρίου — hospitality, honest labor, ὤν", "status": "Ready"},
        {"lesson": "XIII", "verses": "Didache 13:1–2", "about": "ἄξιός ἐστι τῆς τροφῆς αὐτοῦ — genitive with ἄξιος, Matt 10:10 echo", "status": "Ready"},
        {"lesson": "XIV", "verses": "Didache 14:1", "about": "κατὰ κυριακὴν κυρίου — Sunday Eucharist, ὅπως + subjunctive (ᾖ)", "status": "Ready"},
        {"lesson": "XV", "verses": "Didache 15:1–2", "about": "ἐπισκόπους καὶ διακόνους — perf. pass. participles, μὴ + aor. subj.", "status": "Ready"},
        {"lesson": "XVI", "verses": "Didache 16:1, 7–8", "about": "γρηγορεῖτε · ἥξει ὁ κύριος — οἶδα, future tense, apocalyptic finale", "status": "Ready"},
    ]

    data["johnLessons"] = [str(i) for i in range(1, 17)]
    data["unitMap"] = data["unitMap"][:8] + extra_map
    data["summary"] = "Complete 16-lesson inductive Greek workbook covering the entire Didache (Chapters 1–16)."

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    total_ex = sum(len(l["practice"]) for l in lessons.values())
    total_w = len({w[0] for l in lessons.values() for w in l["words"]})
    print(f"Extended {PATH}: {len(lessons)} lessons, {total_ex} exercises, {total_w} unique vocab words.")


if __name__ == "__main__":
    main()
