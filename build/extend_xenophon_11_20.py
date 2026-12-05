#!/usr/bin/env python3
"""
Extend workbook/data/xenophon_unit1.json from Lessons 1–10 (Anabasis I.1)
to Lessons 1–20 (Anabasis I.1–3: The March Up-Country & Mutiny at Tarsus).
"""
import json

PATH = "/Users/babble/.gemini/antigravity/scratch/gallicantus-classics/workbook/data/xenophon_unit1.json"

PROPER = {
    "Δαρείου", "Δαρεῖος", "Δαρεῖον", "Παρυσάτιδος", "Ἀρταξέρξης", "Ἀρταξέρξου",
    "Κῦρος", "Κῦρον", "Κύρου", "Κύρῳ", "Τισσαφέρνην", "Τισσαφέρνης", "Τισσαφέρνους",
    "Παρύσατις", "Κλέαρχος", "Κλέαρχον", "Πισίδας", "Σάρδεις", "Σάρδεων",
    "Φρυγίας", "Κολοσσάς", "Κελαινάς", "Λυδίας", "Ἑλλάδος",
}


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

    lessons["11"] = {
        "id": "11",
        "title": "Ἐπεὶ δ’ ἐδόκει πορεύεσθαι ἄνω “The march up-country begins”",
        "verses": "Anabasis I.2.1",
        "passages": [
            tok("Anabasis I.2.1", [
                ("Ἐπεὶ", "when", " "), ("δ’", "and, now", " "), ("ἐδόκει", "it seemed good (3rd sg. impf.)", " "),
                ("ἤδη", "now, already", " "), ("πορεύεσθαι", "to march (pres. mid. inf.)", " "),
                ("αὐτῷ", "to him (dat. sg.)", " "), ("ἄνω", "up-country / inland (adv.)", ", "),
                ("τὴν", "the", " "), ("μὲν", "on the one hand", " "), ("πρόφασιν", "pretext (acc. sg.)", " "),
                ("ἐποιεῖτο", "he was making (3rd sg. impf. mid.)", " "), ("ὡς", "as if / on the ground that", " "),
                ("Πισίδας", "the Pisidians (acc. pl.)", " "), ("βουλόμενος", "wishing (pres. part.)", " "),
                ("ἐκβαλεῖν", "to drive out (2nd aor. inf.)", " "), ("παντάπασιν", "altogether, completely", " "),
                ("ἐκ", "out of (+ gen.)", " "), ("τῆς", "the", " "), ("χώρας", "country / land (gen. sg.)", "."),
            ]),
        ],
        "words": [
            ["δοκεῖ (+ dat. + inf.)", "it seems good (to someone, to do X)"],
            ["πορεύομαι", "I march, journey (deponent)"],
            ["ἄνω", "upward, inland, up-country (hence Ἀνάβασις!)"],
            ["πρόφασις, -εως (ἡ)", "pretext, alleged reason"],
            ["ὡς (+ participle)", "on the alleged ground that, pretending that"],
            ["ἐκβάλλω (2nd aor. inf. ἐκβαλεῖν)", "I cast out, expel, drive out"],
            ["παντάπασιν", "altogether, wholly"],
        ],
        "chartExtra": [
            {
                "value": "dokei_x11",
                "label": "Impersonal δοκεῖ (“It seems good”)",
                "columns": ["Tense", "Form & Example"],
                "rows": [
                    ["Present", "δοκεῖ αὐτῷ πορεύεσθαι — “it seems good to him to march”"],
                    ["Imperfect", "ἐδόκει αὐτῷ πορεύεσθαι — “he decided / it seemed time to march”"],
                    ["Aorist", "ἔδοξε τῇ βουλῇ — “it was resolved by the council”"],
                ],
                "note": "In Attic prose, δοκεῖ + dative + infinitive is the standard idiom for making a decision.",
            }
        ],
        "rules": [
            {
                "title": "Why the Book Is Called Ἀνάβασις",
                "rule": "Πορεύεσθαι ἄνω means “to march up-country” (inland from the Aegean coast into the Persian interior) — literally the ἀνά-βασις (“going up”).",
            },
            {
                "title": "Alleged Cause: ὡς + Participle",
                "rule": "ὡς Πισίδας βουλόμενος ἐκβαλεῖν (“as if wishing to expel the Pisidians”) marks Cyrus’s stated reason as a pretext, not the real target (the Great King).",
            },
        ],
        "practiceTitle": "Anabasis I.2.1",
        "practice": [
            choose("x11_1", "Exercise 1.1", "Ἐπεὶ δ’ ἐδόκει ἤδη πορεύεσθαι αὐτῷ ἄνω.",
                   ["When it now seemed time to him to march up-country.",
                    "When he returned down to the sea.",
                    "Because he refused to march up-country.",
                    "When the King decided to march against him."],
                   "When it now seemed time to him to march up-country."),
            choose("x11_2", "Exercise 1.2", "Τὴν μὲν πρόφασιν ἐποιεῖτο ὡς Πισίδας βουλόμενος ἐκβαλεῖν ἐκ τῆς χώρας.",
                   ["He made the pretext that he wished to drive the Pisidians out of the country.",
                    "He made an alliance with the Pisidians in the country.",
                    "He drove the Pisidians out of the country without a pretext.",
                    "The Pisidians wished to march into his country."],
                   "He made the pretext that he wished to drive the Pisidians out of the country."),
            tiles("x11_3", "Exercise 2.1", "It seemed good to him to march up-country.",
                  ["ἐδόκει", "αὐτῷ", "πορεύεσθαι", "ἄνω"],
                  [[["ἐδόκει", "αὐτῷ"]], [["πορεύεσθαι", "ἄνω"]]]),
            tiles("x11_4", "Exercise 2.2", "Out of the country.",
                  ["ἐκ", "τῆς", "χώρας"],
                  [[["ἐκ", "τῆς", "χώρας"]]]),
        ],
    }

    lessons["12"] = {
        "id": "12",
        "title": "Τισσαφέρνης πορεύεται ὡς βασιλέα “Tissaphernes warns the King”",
        "verses": "Anabasis I.2.4",
        "passages": [
            tok("Anabasis I.2.4", [
                ("Τισσαφέρνης", "Tissaphernes (nom. sg.)", " "), ("δὲ", "but, meanwhile", " "),
                ("κατανοήσας", "having observed / noted (aor. part.)", " "), ("ταῦτα", "these things", ", "),
                ("καὶ", "and", " "), ("μείζονα", "greater / too large (comp. acc. sg. fem.)", " "),
                ("ἡγησάμενος", "having considered (aor. mid. part.)", " "), ("εἶναι", "to be", " "),
                ("ἢ", "than", " "), ("ὡς", "as (for)", " "), ("ἐπὶ", "against (+ acc.)", " "),
                ("Πισίδας", "Pisidians", " "), ("τὴν", "the", " "),
                ("παρασκευήν", "preparation / armament (acc. sg. fem.)", ", "),
                ("πορεύεται", "marches / rides (hist. pres.)", " "), ("ὡς", "to [a person] (+ acc.)", " "),
                ("βασιλέα", "the King (acc. sg.)", "."),
            ]),
        ],
        "words": [
            ["κατανοέω (aor. part. κατανοήσας)", "I observe, notice, realize"],
            ["μείζων, μεῖζον (acc. fem. μείζονα)", "greater, larger (comp. of μέγας)"],
            ["ἡγέομαι (aor. part. ἡγησάμενος)", "I lead; I consider, believe"],
            ["παρασκευή, -ῆς (ἡ)", "preparation, armament, force"],
            ["ὡς (+ acc. of person)", "to (a person) — Attic preposition!"],
        ],
        "chartExtra": [
            {
                "value": "hos_person_x12",
                "label": "Preposition ὡς + Accusative of Person",
                "columns": ["Greek", "Usage"],
                "rows": [
                    ["πορεύεται ὡς βασιλέα", "he travels TO the King (person)"],
                    ["παρεγένετο εἰς Σάρδεις", "he arrived AT Sardis (place)"],
                ],
                "note": "Attic Greek uses εἰς for motion to a PLACE, and ὡς (+ accusative) for motion to a PERSON.",
            }
        ],
        "rules": [
            {
                "title": "Comparative + ἢ ὡς (“Too Great For”)",
                "rule": "Μείζονα … ἢ ὡς ἐπὶ Πισίδας (“greater than as for Pisidians”) is the crisp Attic way to say “too extensive to be merely against the Pisidians.”",
            },
            {
                "title": "Historic Present (πορεύεται)",
                "rule": "Just as in I.1.1 (γίγνονται), Xenophon switches into the vivid present tense πορεύεται (“he rides to the King”) at a turning point in the plot.",
            },
        ],
        "practiceTitle": "Anabasis I.2.4",
        "practice": [
            choose("x12_1", "Exercise 1.1", "Τισσαφέρνης δὲ κατανοήσας ταῦτα πορεύεται ὡς βασιλέα.",
                   ["Meanwhile Tissaphernes, having observed these things, travels to the King.",
                    "Tissaphernes ignored these things and remained in Sardis.",
                    "The King observed Tissaphernes and marched against him.",
                    "Tissaphernes sent a letter to the Pisidians."],
                   "Meanwhile Tissaphernes, having observed these things, travels to the King."),
            choose("x12_2", "Exercise 1.2", "Μείζονα ἡγησάμενος εἶναι ἢ ὡς ἐπὶ Πισίδας τὴν παρασκευήν.",
                   ["Considering the preparation to be too large to be against the Pisidians.",
                    "Considering the Pisidians to be stronger than Cyrus.",
                    "Believing that his own preparation was sufficient.",
                    "Thinking that the march against the Pisidians would be short."],
                   "Considering the preparation to be too large to be against the Pisidians."),
            tiles("x12_3", "Exercise 2.1", "Tissaphernes travels to the King.",
                  ["Τισσαφέρνης", "πορεύεται", "ὡς", "βασιλέα"],
                  [[["Τισσαφέρνης"]], [["πορεύεται"]], [["ὡς", "βασιλέα"]]]),
            tiles("x12_4", "Exercise 2.2", "Having observed these things.",
                  ["κατανοήσας", "ταῦτα"],
                  [[["κατανοήσας", "ταῦτα"]]]),
        ],
    }

    lessons["13"] = {
        "id": "13",
        "title": "Κῦρος ὡρμᾶτο ἀπὸ Σάρδεων “Counter-preparations & departure”",
        "verses": "Anabasis I.2.5",
        "passages": [
            tok("Anabasis I.2.5", [
                ("Καὶ", "and", " "), ("βασιλεὺς", "the King", " "), ("μὲν", "on the one hand", " "),
                ("δὴ", "indeed, then", " "), ("ἐπεὶ", "when", " "), ("ἤκουσε", "he heard (3rd sg. aor.)", " "),
                ("Τισσαφέρνους", "from Tissaphernes (gen. sg.)", " "), ("τὸν", "the", " "),
                ("Κύρου", "of Cyrus (gen. sg.)", " "), ("στόλον", "expedition / array (acc. sg.)", ", "),
                ("ἀντιπαρεσκευάζετο", "began making counter-preparations (3rd sg. impf. mid.)", ". "),
                ("Κῦρος", "Cyrus", " "), ("δὲ", "and, meanwhile", " "), ("ὡρμᾶτο", "set out (3rd sg. impf. mid.)", " "),
                ("ἀπὸ", "from (+ gen.)", " "), ("Σάρδεων", "Sardis (gen. pl.)", "· "),
                ("καὶ", "and", " "), ("ἐξελαύνει", "marches forth (3rd sg. pres.)", " "),
                ("διὰ", "through (+ gen.)", " "), ("τῆς", "the", " "), ("Λυδίας", "Lydia (gen. sg.)", "."),
            ]),
        ],
        "words": [
            ["ἀκούω (+ gen. of person, acc. of thing)", "I hear (something, from someone)"],
            ["στόλος, -ου (ὁ)", "expedition, armament, march"],
            ["ἀντιπαρασκευάζομαι", "I make counter-preparations"],
            ["ὁρμάομαι (impf. ὡρμᾶτο)", "I set out, start (on a march)"],
            ["Σάρδεις, -εων (αἱ)", "Sardis (capital of Lydia — plural noun!)"],
            ["ἐξελαύνω", "I march forth, advance (lit. drive out)"],
        ],
        "chartExtra": [
            {
                "value": "akouo_x13",
                "label": "Case Frame of ἀκούω (“Hear”)",
                "columns": ["Case", "Role in Sentence"],
                "rows": [
                    ["Genitive (Τισσαφέρνους)", "Person heard / source (“from Tissaphernes”)"],
                    ["Accusative (τὸν Κύρου στόλον)", "Fact or thing heard (“about Cyrus’s expedition”)"],
                ],
                "note": "Attic Greek distinguishes the person you hear from (genitive) from the news you hear (accusative).",
            }
        ],
        "rules": [
            {
                "title": "Double Compound Verb: ἀντι-παρα-σκευάζετο",
                "rule": "Notice how Greek stacks prefixes: ἀντι- (“against / in return”) + παρα- (“beside / ready”) + σκευάζομαι (“equip oneself”) = “he began preparing in opposition.”",
            },
            {
                "title": "Plural City Names (Σάρδεις)",
                "rule": "Many Greek city names are grammatically plural — Σάρδεις (gen. Σάρδεων), Ἀθῆναι (Athens), Θῆβαι (Thebes).",
            },
        ],
        "practiceTitle": "Anabasis I.2.5",
        "practice": [
            choose("x13_1", "Exercise 1.1", "Ἐπεὶ ἤκουσε Τισσαφέρνους τὸν Κύρου στόλον, ἀντιπαρεσκευάζετο.",
                   ["When he heard from Tissaphernes of Cyrus’s expedition, he began making counter-preparations.",
                    "When Tissaphernes heard Cyrus’s speech, he fled.",
                    "The King dismissed Tissaphernes and marched to Sardis.",
                    "When Cyrus heard of the King’s expedition, he stopped."],
                   "When he heard from Tissaphernes of Cyrus’s expedition, he began making counter-preparations."),
            choose("x13_2", "Exercise 1.2", "Κῦρος δὲ ὡρμᾶτο ἀπὸ Σάρδεων καὶ ἐξελαύνει διὰ τῆς Λυδίας.",
                   ["Cyrus set out from Sardis and marches forth through Lydia.",
                    "Cyrus returned to Sardis from Lydia.",
                    "The King marched through Lydia to Sardis.",
                    "Cyrus remained in Sardis with the Lydians."],
                   "Cyrus set out from Sardis and marches forth through Lydia."),
            tiles("x13_3", "Exercise 2.1", "Cyrus set out from Sardis.",
                  ["Κῦρος", "ὡρμᾶτο", "ἀπὸ", "Σάρδεων"],
                  [[["Κῦρος"]], [["ὡρμᾶτο"]], [["ἀπὸ", "Σάρδεων"]]]),
            tiles("x13_4", "Exercise 2.2", "He marches forth through Lydia.",
                  ["ἐξελαύνει", "διὰ", "τῆς", "Λυδίας"],
                  [[["ἐξελαύνει"]], [["διὰ", "τῆς", "Λυδίας"]]]),
        ],
    }

    lessons["14"] = {
        "id": "14",
        "title": "Σταθμὸν ἕνα παρασάγγας ὀκτώ “Stages, parasangs & Colossae”",
        "verses": "Anabasis I.2.6",
        "passages": [
            tok("Anabasis I.2.6", [
                ("Τοῦτον", "this [river] (acc. sg.)", " "), ("διαβὰς", "having crossed (2nd aor. part.)", " "),
                ("ἐξελαύνει", "he marches forth", " "), ("διὰ", "through (+ gen.)", " "),
                ("Φρυγίας", "Phrygia (gen. sg.)", " "), ("σταθμὸν", "stage / day’s march (acc. sg.)", " "),
                ("ἕνα", "one (acc. sg. masc.)", " "), ("παρασάγγας", "parasangs (acc. pl.)", " "),
                ("ὀκτὼ", "eight", " "), ("εἰς", "to / into (+ acc.)", " "),
                ("Κολοσσάς", "Colossae (acc. pl.)", ", "), ("πόλιν", "a city (acc. sg.)", " "),
                ("οἰκουμένην", "inhabited (pres. pass. part.)", " "), ("καὶ", "and", " "),
                ("εὐδαίμονα", "prosperous / fortunate (acc. sg.)", " "), ("καὶ", "and", " "),
                ("μεγάλην", "great / large (acc. sg. fem.)", ". "),
                ("ἐνταῦθα", "there", " "), ("ἔμεινεν", "he remained (3rd sg. aor.)", " "),
                ("ἡμέρας", "days (acc. pl. of duration)", " "), ("ἑπτά", "seven", "."),
            ]),
        ],
        "words": [
            ["διαβαίνω (2nd aor. part. διαβάς)", "I cross over (a river)"],
            ["σταθμός, -οῦ (ὁ)", "stage, day’s march (halting-place)"],
            ["παρασάγγης, -ου (ὁ)", "parasang (Persian measure ≈ 3.5 miles / 5.5 km)"],
            ["οἰκέω (pres. pass. part. οἰκουμένη)", "I inhabit; pass.: inhabited"],
            ["εὐδαίμων, -ον", "prosperous, wealthy, fortunate"],
            ["ἐνταῦθα", "there, thereupon"],
            ["μένω (aor. ἔμεινε)", "I remain, stay"],
            ["ἡμέρα, -ας (ἡ)", "day"],
        ],
        "chartExtra": [
            {
                "value": "acc_extent_x14",
                "label": "Accusative of Extent of Space & Time",
                "columns": ["Type", "Xenophon’s Formula"],
                "rows": [
                    ["Space (distance)", "σταθμὸν ἕνα παρασάγγας ὀκτώ (“one stage, eight parasangs”)"],
                    ["Time (duration)", "ἔμεινεν ἡμέρας ἑπτά (“he stayed for seven days”)"],
                ],
                "note": "No preposition (“for”) is needed in Greek — the bare accusative expresses how far you marched or how long you stayed.",
            }
        ],
        "rules": [
            {
                "title": "Xenophon’s Signature Travel Formula",
                "rule": "Throughout Book I, Xenophon logs the march with military precision: ἐξελαύνει σταθμοὺς X παρασάγγας Y εἰς [πόλιν] οἰκουμένην καὶ εὐδαίμονα καὶ μεγάλην — “he marches X stages, Y parasangs, to an inhabited, prosperous, and large city.”",
            },
            {
                "title": "Colossae in Phrygia",
                "rule": "The very same Κολοσσαί that Cyrus marches through in 401 BC is the city to which Paul later writes his Epistle to the Colossians!",
            },
        ],
        "practiceTitle": "Anabasis I.2.6",
        "practice": [
            choose("x14_1", "Exercise 1.1", "Ἐξελαύνει διὰ Φρυγίας σταθμὸν ἕνα παρασάγγας ὀκτὼ εἰς Κολοσσάς.",
                   ["He marches through Phrygia one stage, eight parasangs, to Colossae.",
                    "He stays in Phrygia eight days before reaching Colossae.",
                    "He marches eight stages through Colossae to Phrygia.",
                    "He crosses Phrygia in one day with eight hoplites."],
                   "He marches through Phrygia one stage, eight parasangs, to Colossae."),
            choose("x14_2", "Exercise 1.2", "Ἐνταῦθα ἔμεινεν ἡμέρας ἑπτά.",
                   ["There he remained seven days.",
                    "From there he marched seven stages.",
                    "On the seventh day he departed.",
                    "There seven soldiers remained."],
                   "There he remained seven days."),
            tiles("x14_3", "Exercise 2.1", "There he remained seven days.",
                  ["ἐνταῦθα", "ἔμεινεν", "ἡμέρας", "ἑπτά"],
                  [[["ἐνταῦθα"]], [["ἔμεινεν"]], [["ἡμέρας", "ἑπτά"]]]),
            tiles("x14_4", "Exercise 2.2", "An inhabited and prosperous and large city.",
                  ["πόλιν", "οἰκουμένην", "καὶ", "εὐδαίμονα", "καὶ", "μεγάλην"],
                  [[["πόλιν"]], [["οἰκουμένην", "καὶ", "εὐδαίμονα", "καὶ", "μεγάλην"]]]),
        ],
    }

    lessons["15"] = {
        "id": "15",
        "title": "Κύρῳ βασίλεια ἦν καὶ παράδεισος “Cyrus’s palace & paradise”",
        "verses": "Anabasis I.2.7",
        "passages": [
            tok("Anabasis I.2.7", [
                ("Ἐντεῦθεν", "from there, thence", " "), ("ἐξελαύνει", "he marches forth", " "),
                ("σταθμοὺς", "stages (acc. pl.)", " "), ("τρεῖς", "three", " "),
                ("παρασάγγας", "parasangs", " "), ("εἴκοσιν", "twenty", " "),
                ("εἰς", "to", " "), ("Κελαινάς", "Celaenae (acc. pl.)", ". "),
                ("ἐνταῦθα", "there", " "), ("Κύρῳ", "to Cyrus (dat. of possessor)", " "),
                ("βασίλεια", "palace (nom. pl. neut.!)", " "), ("ἦν", "was (3rd sg. impf. of εἰμί!)", " "),
                ("καὶ", "and", " "), ("παράδεισος", "park / hunting-ground (nom. sg.)", " "),
                ("μέγας", "large / great (nom. sg.)", " "), ("ἀγρίων", "wild (gen. pl.)", " "),
                ("θηρίων", "beasts (gen. pl.)", " "), ("πλήρης", "full (+ gen.)", "."),
            ]),
        ],
        "words": [
            ["ἐντεῦθεν", "from there, thence"],
            ["εἴκοσι(ν)", "twenty"],
            ["βασίλεια, -ων (τά)", "palace, royal residence (neuter plural)"],
            ["παράδεισος, -ου (ὁ)", "enclosed park, Persian hunting-park (→ English “paradise”)"],
            ["ἄγριος, -α, -ον", "wild, untamed"],
            ["θηρίον, -ου (τό)", "wild beast, animal"],
            ["πλήρης, -ες (+ gen.)", "full (of)"],
        ],
        "chartExtra": [
            {
                "value": "neut_pl_sg_x15",
                "label": "Neuter Plural Subject + Singular Verb (Attic Rule!)",
                "columns": ["Subject (Neut. Pl.)", "Verb (3rd Sg.)"],
                "rows": [
                    ["βασίλεια (a palace / royal halls)", "ἦν (“was”)"],
                    ["τὰ θηρία (the beasts)", "τρέχει (“run”)"],
                ],
                "note": "In Attic Greek, a NEUTER PLURAL subject regularly takes a SINGULAR verb! Notice βασίλεια ἦν (“there was a palace”).",
            }
        ],
        "rules": [
            {
                "title": "Dative of the Possessor (Κύρῳ … ἦν)",
                "rule": "Ἐνταῦθα Κύρῳ βασίλεια ἦν literally means “there was to Cyrus a palace” — i.e., “Cyrus had a palace there.”",
            },
            {
                "title": "Old Persian Loanword: παράδεισος",
                "rule": "Xenophon introduced the Persian word pairidaēza (“walled garden/park”) into Greek as παράδεισος — later adopted by the Septuagint for the Garden of Eden and by English as “paradise.”",
            },
        ],
        "practiceTitle": "Anabasis I.2.7",
        "practice": [
            choose("x15_1", "Exercise 1.1", "Ἐντεῦθεν ἐξελαύνει σταθμοὺς τρεῖς παρασάγγας εἴκοσιν εἰς Κελαινάς.",
                   ["From there he marches three stages, twenty parasangs, to Celaenae.",
                    "From Celaenae he marches twenty stages in three days.",
                    "There he stayed three days in Celaenae.",
                    "He sent twenty soldiers three stages ahead to Celaenae."],
                   "From there he marches three stages, twenty parasangs, to Celaenae."),
            choose("x15_2", "Exercise 1.2", "Ἐνταῦθα Κύρῳ βασίλεια ἦν καὶ παράδεισος μέγας ἀγρίων θηρίων πλήρης.",
                   ["There Cyrus had a palace and a large park full of wild beasts.",
                    "There the King built a palace near Cyrus’s park.",
                    "Cyrus hunted wild beasts outside the palace.",
                    "There was a large river full of fish beside the palace."],
                   "There Cyrus had a palace and a large park full of wild beasts."),
            tiles("x15_3", "Exercise 2.1", "There Cyrus had a palace.",
                  ["ἐνταῦθα", "Κύρῳ", "βασίλεια", "ἦν"],
                  [[["ἐνταῦθα"]], [["Κύρῳ", "βασίλεια", "ἦν"]]]),
            tiles("x15_4", "Exercise 2.2", "A large park full of wild beasts.",
                  ["παράδεισος", "μέγας", "ἀγρίων", "θηρίων", "πλήρης"],
                  [[["παράδεισος", "μέγας"]], [["ἀγρίων", "θηρίων", "πλήρης"]]]),
        ],
    }

    lessons["16"] = {
        "id": "16",
        "title": "Οἱ στρατιῶται οὐκ ἔφασαν ἰέναι “Mutiny at Tarsus!”",
        "verses": "Anabasis I.3.1",
        "passages": [
            tok("Anabasis I.3.1", [
                ("Ἐνταῦθα", "there [at Tarsus]", " "), ("ἔμεινεν", "remained", " "),
                ("ὁ", "the", " "), ("Κῦρος", "Cyrus", " "), ("καὶ", "and", " "),
                ("ἡ", "the", " "), ("στρατιὰ", "army (nom. sg.)", " "),
                ("ἡμέρας", "days (acc. pl.)", " "), ("εἴκοσιν", "twenty", "· "),
                ("οἱ", "the", " "), ("γὰρ", "for", " "), ("στρατιῶται", "soldiers (nom. pl.)", " "),
                ("οὐκ", "not", " "), ("ἔφασαν", "said (3rd pl. impf. of φημί)", " "),
                ("ἰέναι", "to go (pres. inf. of εἶμι)", " "), ("τοῦ", "of the", " "),
                ("πρόσω", "forward (adv.)", "· "), ("ὑπώπτευον", "they suspected (3rd pl. impf.)", " "),
                ("γὰρ", "for", " "), ("ἤδη", "now, already", " "), ("ἐπὶ", "against (+ acc.)", " "),
                ("βασιλέα", "the King", " "), ("ἰέναι", "to be going", "."),
            ]),
        ],
        "words": [
            ["στρατιά, -ᾶς (ἡ)", "army"],
            ["στρατιώτης, -ου (ὁ)", "soldier"],
            ["οὐ φημί (impf. οὐκ ἔφασαν)", "I say not, refuse, deny"],
            ["εἶμι (inf. ἰέναι)", "I will go / am going (distinct from εἰμί “I am”!)"],
            ["τοῦ πρόσω", "farther forward (gen. of place)"],
            ["ὑποπτεύω", "I suspect"],
        ],
        "chartExtra": [
            {
                "value": "eimi_go_x16",
                "label": "εἰμί (“be”) vs. εἶμι (“go”)",
                "columns": ["Form", "εἰμί (“to be”)", "εἶμι (“to go”)"],
                "rows": [
                    ["1st sg. pres.", "εἰμί (“I am”)", "εἶμι (“I will go”)"],
                    ["Infinitive", "εἶναι (“to be”)", "ἰέναι (“to go”)"],
                    ["Participle", "ὤν (“being”)", "ἰών (“going”)"],
                ],
                "note": "Watch the breathing and stem! εἶναι = “to be”; ἰέναι = “to go.”",
            }
        ],
        "rules": [
            {
                "title": "Οὐ φημί = “Refuse / Say That … Not”",
                "rule": "In Greek, οἱ στρατιῶται οὐκ ἔφασαν ἰέναι does NOT mean “they did not say to go” — it means “they said they would NOT go,” i.e., “they refused to go!”",
            },
            {
                "title": "Indirect Discourse with Infinitive",
                "rule": "Ὑπώπτευον γὰρ ἤδη ἐπὶ βασιλέα ἰέναι (“for they suspected that they were now marching against the King”) omits the subject pronoun because the subject of ἰέναι is the same as the subject of ὑπώπτευον.",
            },
        ],
        "practiceTitle": "Anabasis I.3.1",
        "practice": [
            choose("x16_1", "Exercise 1.1", "Οἱ γὰρ στρατιῶται οὐκ ἔφασαν ἰέναι τοῦ πρόσω.",
                   ["For the soldiers refused to go any farther.",
                    "For the soldiers asked to march farther.",
                    "For the soldiers did not speak while marching.",
                    "For Cyrus refused to lead the soldiers forward."],
                   "For the soldiers refused to go any farther."),
            choose("x16_2", "Exercise 1.2", "Ὑπώπτευον γὰρ ἤδη ἐπὶ βασιλέα ἰέναι.",
                   ["For they suspected that they were already going against the King.",
                    "For they knew that the King was fleeing.",
                    "For they suspected that Cyrus was returning to Sardis.",
                    "For they wanted to march against the King."],
                   "For they suspected that they were already going against the King."),
            tiles("x16_3", "Exercise 2.1", "The soldiers refused to go forward.",
                  ["οἱ", "στρατιῶται", "οὐκ", "ἔφασαν", "ἰέναι", "τοῦ", "πρόσω"],
                  [[["οἱ", "στρατιῶται"]], [["οὐκ", "ἔφασαν", "ἰέναι", "τοῦ", "πρόσω"]]]),
            tiles("x16_4", "Exercise 2.2", "Against the King.",
                  ["ἐπὶ", "βασιλέα"],
                  [[["ἐπὶ", "βασιλέα"]]]),
        ],
    }

    lessons["17"] = {
        "id": "17",
        "title": "Κλέαρχος συνήγαγεν ἐκκλησίαν “Clearchus calls an assembly”",
        "verses": "Anabasis I.3.2",
        "passages": [
            tok("Anabasis I.3.2", [
                ("Κλέαρχος", "Clearchus", " "), ("δὲ", "and", " "), ("ὕστερον", "afterwards", " "),
                ("ἐπεὶ", "when", " "), ("ἔγνω", "he realized / knew (3rd sg. 2nd aor.)", " "),
                ("ὅτι", "that", " "), ("οὐ", "not", " "), ("δυνήσεται", "he will be able (3rd sg. fut. dep.)", " "),
                ("βιάσασθαι", "to compel / use force (aor. mid. inf.)", ", "),
                ("συνήγαγεν", "he called together (3rd sg. 2nd aor.)", " "),
                ("ἐκκλησίαν", "an assembly (acc. sg. fem.)", " "), ("τῶν", "of the", " "),
                ("αὑτοῦ", "his own (refl. gen.)", " "), ("στρατιωτῶν", "soldiers (gen. pl.)", "."),
            ]),
        ],
        "words": [
            ["ὕστερον", "later, afterwards"],
            ["γιγνώσκω (2nd aor. ἔγνω)", "I come to know, realize"],
            ["δύναμαι (fut. δυνήσεται)", "I am able, can"],
            ["βιάζομαι (aor. inf. βιάσασθαι)", "I force, compel"],
            ["συνάγω (2nd aor. συνήγαγε)", "I gather together, convene"],
            ["ἐκκλησία, -ας (ἡ)", "assembly (later “church” in NT Greek!)"],
        ],
        "chartExtra": [
            {
                "value": "egnw_x17",
                "label": "Root Aorist ἔγνων (γιγνώσκω, “know / realize”)",
                "columns": ["Singular", "Plural"],
                "rows": [
                    ["1st ἔγνων", "ἔγνωμεν"],
                    ["2nd ἔγνως", "ἔγνωτε"],
                    ["3rd ἔγνω (“he realized”)", "ἔγνωσαν"],
                ],
                "note": "Like ἔβην (βαίνω), ἔγνων is a root aorist with no thematic vowel — long ω throughout the indicative.",
            }
        ],
        "rules": [
            {
                "title": "Classical vs. Christian ἐκκλησία",
                "rule": "In Classical Attic, ἐκκλησία is a civic or military assembly called out (ἐκ + καλέω) to vote or hear a speech. Later, the Septuagint and New Testament adopted the exact same word for “church.”",
            },
            {
                "title": "Vivid Retention of Future in Indirect Discourse",
                "rule": "After past-tense ἔγνω (“he realized”), Greek often retains the original tense of Clearchus’s thought: οὐ δυνήσεται (“I will not be able” → “he would not be able”).",
            },
        ],
        "practiceTitle": "Anabasis I.3.2",
        "practice": [
            choose("x17_1", "Exercise 1.1", "Ἐπεὶ ἔγνω ὅτι οὐ δυνήσεται βιάσασθαι, συνήγαγεν ἐκκλησίαν.",
                   ["When he realized that he could not force them, he called an assembly.",
                    "When he decided to force them, he dismissed the assembly.",
                    "Because he was able to compel them, he marched forward.",
                    "The soldiers called an assembly without Clearchus."],
                   "When he realized that he could not force them, he called an assembly."),
            choose("x17_2", "Exercise 1.2", "Συνήγαγεν ἐκκλησίαν τῶν αὑτοῦ στρατιωτῶν.",
                   ["He convened an assembly of his own soldiers.",
                    "He led his own soldiers out of the camp.",
                    "He praised the assembly of the Persians.",
                    "His own soldiers left the assembly."],
                   "He convened an assembly of his own soldiers."),
            tiles("x17_3", "Exercise 2.1", "He convened an assembly of his own soldiers.",
                  ["συνήγαγεν", "ἐκκλησίαν", "τῶν", "αὑτοῦ", "στρατιωτῶν"],
                  [[["συνήγαγεν"]], [["ἐκκλησίαν", "τῶν", "αὑτοῦ", "στρατιωτῶν"]]]),
            tiles("x17_4", "Exercise 2.2", "He realized that he would not be able to use force.",
                  ["ἔγνω", "ὅτι", "οὐ", "δυνήσεται", "βιάσασθαι"],
                  [[["ἔγνω"]], [["ὅτι", "οὐ", "δυνήσεται", "βιάσασθαι"]]]),
        ],
    }

    lessons["18"] = {
        "id": "18",
        "title": "Ἄνδρες στρατιῶται “Fellow-soldiers, do not wonder!”",
        "verses": "Anabasis I.3.3",
        "passages": [
            tok("Anabasis I.3.3", [
                ("Ἄνδρες", "men / fellow- (voc. pl.)", " "), ("στρατιῶται", "soldiers (voc. pl.)", ", "),
                ("μὴ", "do not", " "), ("θαυμάζετε", "wonder! (2nd pl. pres. impv.)", " "),
                ("ὅτι", "that", " "), ("χαλεπῶς", "hardly / with distress (adv.)", " "),
                ("φέρω", "I bear (1st sg. pres.)", " "), ("τοῖς", "at the", " "),
                ("παροῦσι", "present (dat. pl. part. of πάρειμι)", " "),
                ("πράγμασιν", "affairs / situation (dat. pl.)", ". "),
                ("ἐμοὶ", "to me (emphatic dat.)", " "), ("γὰρ", "for", " "),
                ("ξένος", "guest-friend (nom. sg.)", " "), ("Κῦρος", "Cyrus", " "),
                ("ἐγένετο", "became (3rd sg. 2nd aor.)", "."),
            ]),
        ],
        "words": [
            ["ἄνδρες στρατιῶται", "fellow-soldiers! (standard Attic speech opening)"],
            ["θαυμάζω", "I wonder, am surprised"],
            ["χαλεπῶς φέρω (+ dat.)", "I take it hard, am distressed at"],
            ["πάρειμι (dat. pl. part. παροῦσι)", "I am present (τὰ παρόντα = present circumstances)"],
            ["πρᾶγμα, -ατος (τό)", "deed, affair, circumstance"],
            ["ξένος, -ου (ὁ)", "guest-friend, host, stranger"],
        ],
        "chartExtra": [
            {
                "value": "prohib_x18",
                "label": "Prohibitions in Attic Greek",
                "columns": ["Form", "Nuance & Example"],
                "rows": [
                    ["μή + Present Imperative", "Stop doing / don’t keep doing (μὴ θαυμάζετε = “do not wonder”)"],
                    ["μή + Aorist Subjunctive", "Don’t start / don’t do (single act)"],
                ],
                "note": "Greek uses μή (not οὐ) with imperatives and subjunctives.",
            }
        ],
        "rules": [
            {
                "title": "Idiom: χαλεπῶς φέρω (“Take It Hard”)",
                "rule": "Literally “I bear hardly / heavily” — Clearchus opens his masterclass in rhetoric by weeping first and then asking his men not to be surprised at his distress.",
            },
            {
                "title": "Xenia (ξένος): Sacred Guest-Friendship",
                "rule": "Calling Cyrus his ξένος (“guest-friend”) invokes a sacred Greek bond of reciprocal loyalty and hospitality — explaining why Clearchus feels torn between Cyrus and his men.",
            },
        ],
        "practiceTitle": "Anabasis I.3.3",
        "practice": [
            choose("x18_1", "Exercise 1.1", "Ἄνδρες στρατιῶται, μὴ θαυμάζετε ὅτι χαλεπῶς φέρω τοῖς παροῦσι πράγμασιν.",
                   ["Fellow-soldiers, do not wonder that I am distressed at the present situation.",
                    "Fellow-soldiers, rejoice at the present circumstances.",
                    "Soldiers, do not fear the coming battle.",
                    "Men, I wonder why you are distressed at these affairs."],
                   "Fellow-soldiers, do not wonder that I am distressed at the present situation."),
            choose("x18_2", "Exercise 1.2", "Ἐμοὶ γὰρ ξένος Κῦρος ἐγένετο.",
                   ["For Cyrus became a guest-friend to me.",
                    "For Cyrus was a stranger to me.",
                    "For I became a general for Cyrus.",
                    "For Cyrus sent guest-friends to me."],
                   "For Cyrus became a guest-friend to me."),
            tiles("x18_3", "Exercise 2.1", "Fellow-soldiers, do not wonder.",
                  ["ἄνδρες", "στρατιῶται", "μὴ", "θαυμάζετε"],
                  [[["ἄνδρες", "στρατιῶται"]], [["μὴ", "θαυμάζετε"]]]),
            tiles("x18_4", "Exercise 2.2", "For Cyrus became a guest-friend to me.",
                  ["ἐμοὶ", "γὰρ", "ξένος", "Κῦρος", "ἐγένετο"],
                  [[["ἐμοὶ", "γὰρ"]], [["ξένος", "Κῦρος", "ἐγένετο"]]]),
        ],
    }

    lessons["19"] = {
        "id": "19",
        "title": "Ὑμᾶς ἐμοὶ εἶναι πατρίδα καὶ φίλους “You are my fatherland”",
        "verses": "Anabasis I.3.6",
        "passages": [
            tok("Anabasis I.3.6", [
                ("Ἀλλ’", "but", " "), ("ἐπεὶ", "since", " "), ("ὑμεῖς", "you (nom. pl.)", " "),
                ("ἐμοὶ", "me (dat. sg. with πείθομαι)", " "), ("οὐ", "not", " "),
                ("θέλετε", "you wish (2nd pl. pres.)", " "), ("πείθεσθαι", "to obey (pres. mid. inf.)", ", "),
                ("ἐγὼ", "I", " "), ("σὺν", "with (+ dat.)", " "), ("ὑμῖν", "you (dat. pl.)", " "),
                ("ἕψομαι", "I will follow (1st sg. fut. dep.)", ". "),
                ("νομίζω", "I consider (1st sg. pres.)", " "), ("γὰρ", "for", " "),
                ("ὑμᾶς", "you (acc. pl. subject of inf.)", " "), ("ἐμοὶ", "to me", " "),
                ("εἶναι", "to be", " "), ("καὶ", "both", " "), ("πατρίδα", "fatherland (acc. sg.)", " "),
                ("καὶ", "and", " "), ("φίλους", "friends (acc. pl.)", " "), ("καὶ", "and", " "),
                ("συμμάχους", "allies (acc. pl.)", "."),
            ]),
        ],
        "words": [
            ["πείθομαι (+ dat.)", "I obey, trust (middle of πείθω “persuade”)"],
            ["ἕπομαι (fut. ἕψομαι, + σὺν / dat.)", "I follow"],
            ["νομίζω (+ acc. + inf.)", "I consider, think, believe"],
            ["πατρίς, -ίδος (ἡ)", "fatherland, native country"],
            ["φίλος, -ου (ὁ)", "friend"],
            ["σύμμαχος, -ου (ὁ)", "ally (lit. “fighting-with”)"],
        ],
        "chartExtra": [
            {
                "value": "acc_inf_x19",
                "label": "Accusative + Infinitive after νομίζω (“Think / Consider”)",
                "columns": ["Element", "Greek"],
                "rows": [
                    ["Verb of thinking", "νομίζω (“I consider”)"],
                    ["Accusative subject", "ὑμᾶς (“that you”)"],
                    ["Infinitive", "εἶναι (“are”)"],
                    ["Predicate accusatives", "πατρίδα καὶ φίλους καὶ συμμάχους"],
                ],
                "note": "In Greek indirect statement after νομίζω, both the subject (ὑμᾶς) and the predicate nouns (πατρίδα, φίλους, συμμάχους) go into the ACCUSATIVE.",
            }
        ],
        "rules": [
            {
                "title": "Active πείθω vs. Middle πείθομαι",
                "rule": "Active πείθω (+ acc.) means “I persuade someone.” Middle πείθομαι (+ dat.) means “I persuade myself → I obey someone” (ἐμοὶ πείθεσθαι = “to obey me”).",
            },
            {
                "title": "Polysyndeton: καὶ … καὶ … καὶ",
                "rule": "Repeating καί (“both fatherland and friends and allies”) gives Clearchus’s climax emotional weight — winning the mutinous soldiers completely back to his side.",
            },
        ],
        "practiceTitle": "Anabasis I.3.6",
        "practice": [
            choose("x19_1", "Exercise 1.1", "Ἐπεὶ ὑμεῖς ἐμοὶ οὐ θέλετε πείθεσθαι, ἐγὼ σὺν ὑμῖν ἕψομαι.",
                   ["Since you do not wish to obey me, I will follow along with you.",
                    "Because you obeyed me, I will lead you home.",
                    "If you do not follow me, I will return to Cyrus.",
                    "Since I cannot obey you, follow me."],
                   "Since you do not wish to obey me, I will follow along with you."),
            choose("x19_2", "Exercise 1.2", "Νομίζω γὰρ ὑμᾶς ἐμοὶ εἶναι καὶ πατρίδα καὶ φίλους καὶ συμμάχους.",
                   ["For I consider you to be to me both fatherland and friends and allies.",
                    "For you consider me to be your fatherland and friend.",
                    "For I left behind my fatherland, friends, and allies.",
                    "For our allies are friends of our fatherland."],
                   "For I consider you to be to me both fatherland and friends and allies."),
            tiles("x19_3", "Exercise 2.1", "I will follow with you.",
                  ["ἐγὼ", "σὺν", "ὑμῖν", "ἕψομαι"],
                  [[["ἐγὼ"]], [["σὺν", "ὑμῖν"]], [["ἕψομαι"]]]),
            tiles("x19_4", "Exercise 2.2", "Both fatherland and friends and allies.",
                  ["καὶ", "πατρίδα", "καὶ", "φίλους", "καὶ", "συμμάχους"],
                  [[["καὶ", "πατρίδα"]], [["καὶ", "φίλους"]], [["καὶ", "συμμάχους"]]]),
        ],
    }

    lessons["20"] = {
        "id": "20",
        "title": "Οἱ στρατιῶται ἐπῄνεσαν · Κῦρος ἠπόρει “Applause & secret diplomacy”",
        "verses": "Anabasis I.3.7–8",
        "passages": [
            tok("Anabasis I.3.7–8", [
                ("Ταῦτα", "these things", " "), ("εἶπεν", "he said (3rd sg. 2nd aor.)", "· "),
                ("οἱ", "the", " "), ("δὲ", "and", " "), ("στρατιῶται", "soldiers", " "),
                ("ταῦτα", "these things", " "), ("ἀκούσαντες", "having heard (aor. part.)", " "),
                ("ἐπῄνεσαν", "applauded / praised (3rd pl. aor.)", ". "),
                ("Κῦρος", "Cyrus", " "), ("δὲ", "but", " "), ("τούτοις", "at these things (dat. pl.)", " "),
                ("ἀπορῶν", "being perplexed (pres. part.)", " "), ("τε", "both", " "), ("καὶ", "and", " "),
                ("λυπούμενος", "grieving / distressed (pres. pass. part.)", " "),
                ("μετεπέμπετο", "kept sending for (3rd sg. impf. mid.)", " "),
                ("τὸν", "the", " "), ("Κλέαρχον", "Clearchus (acc. sg.)", "."),
            ]),
        ],
        "words": [
            ["εἶπον (3rd sg. εἶπεν)", "I said (2nd aorist of λέγω)"],
            ["ἐπαινέω (aor. ἐπῄνεσαν)", "I praise, applaud, approve"],
            ["ἀπορέω (part. ἀπορῶν)", "I am at a loss, perplexed (cf. English “aporia”)"],
            ["λυπέομαι (part. λυπούμενος)", "I am grieved, distressed"],
            ["μεταπέμπομαι (impf. μετεπέμπετο)", "I send for, summon"],
        ],
        "chartExtra": [
            {
                "value": "impf_conative_x20",
                "label": "Repeated / Conative Imperfect (μετεπέμπετο)",
                "columns": ["Tense", "Meaning in Context"],
                "rows": [
                    ["Aorist (μετεπέμψατο)", "He sent for him (once, completed)"],
                    ["Imperfect (μετεπέμπετο)", "He kept sending for him / tried to summon him repeatedly"],
                ],
                "note": "Xenophon chooses the imperfect μετεπέμπετο because Clearchus kept refusing to come in public while secretly sending Cyrus reassuring messages!",
            }
        ],
        "rules": [
            {
                "title": "Ταῦτα εἶπεν — Classic Attic Speech-Closer",
                "rule": "After a direct speech, Xenophon closes with ταῦτα εἶπεν (“he spoke these things”) and immediately shows the audience’s reaction with a circumstantial participle (ταῦτα ἀκούσαντες ἐπῄνεσαν).",
            },
            {
                "title": "Dative of Cause with Emotion Verbs",
                "rule": "Τούτοις ἀπορῶν τε καὶ λυπούμενος (“perplexed and distressed at these events”) uses the bare dative τούτοις to show the cause of Cyrus’s emotion.",
            },
        ],
        "practiceTitle": "Anabasis I.3.7–8",
        "practice": [
            choose("x20_1", "Exercise 1.1", "Ταῦτα εἶπεν· οἱ δὲ στρατιῶται ταῦτα ἀκούσαντες ἐπῄνεσαν.",
                   ["He said these things; and the soldiers, having heard these things, applauded.",
                    "He said these things, and the soldiers grew angry.",
                    "The soldiers spoke these things and Clearchus applauded.",
                    "Having heard these things, Cyrus praised the soldiers."],
                   "He said these things; and the soldiers, having heard these things, applauded."),
            choose("x20_2", "Exercise 1.2", "Κῦρος δὲ τούτοις ἀπορῶν τε καὶ λυπούμενος μετεπέμπετο τὸν Κλέαρχον.",
                   ["But Cyrus, perplexed and distressed at these things, kept sending for Clearchus.",
                    "Cyrus rejoiced at these things and rewarded Clearchus.",
                    "Clearchus, being perplexed, sent for Cyrus.",
                    "Cyrus dismissed Clearchus in anger."],
                   "But Cyrus, perplexed and distressed at these things, kept sending for Clearchus."),
            tiles("x20_3", "Exercise 2.1", "The soldiers, having heard these things, applauded.",
                  ["οἱ", "στρατιῶται", "ταῦτα", "ἀκούσαντες", "ἐπῄνεσαν"],
                  [[["οἱ", "στρατιῶται"]], [["ταῦτα", "ἀκούσαντες"]], [["ἐπῄνεσαν"]]]),
            tiles("x20_4", "Exercise 2.2", "Cyrus kept sending for Clearchus.",
                  ["Κῦρος", "μετεπέμπετο", "τὸν", "Κλέαρχον"],
                  [[["Κῦρος"]], [["μετεπέμπετο"]], [["τὸν", "Κλέαρχον"]]]),
        ],
    }

    extra_map = [
        {"lesson": "XI", "verses": "Anab. I.2.1", "about": "πορεύεσθαι ἄνω — impersonal δοκεῖ, pretext ὡς + participle", "status": "Ready"},
        {"lesson": "XII", "verses": "Anab. I.2.4", "about": "πορεύεται ὡς βασιλέα — ὡς + acc. of person, comparative ἢ ὡς", "status": "Ready"},
        {"lesson": "XIII", "verses": "Anab. I.2.5", "about": "ὡρμᾶτο ἀπὸ Σάρδεων — ἀκούω + gen./acc., counter-preparations", "status": "Ready"},
        {"lesson": "XIV", "verses": "Anab. I.2.6", "about": "σταθμὸν ἕνα παρασάγγας ὀκτώ — acc. of extent & Colossae", "status": "Ready"},
        {"lesson": "XV", "verses": "Anab. I.2.7", "about": "Κύρῳ βασίλεια ἦν καὶ παράδεισος — neut. pl. + sg. verb, dat. of possessor", "status": "Ready"},
        {"lesson": "XVI", "verses": "Anab. I.3.1", "about": "οὐκ ἔφασαν ἰέναι — mutiny at Tarsus, οὐ φημί, εἰμί vs. εἶμι", "status": "Ready"},
        {"lesson": "XVII", "verses": "Anab. I.3.2", "about": "συνήγαγεν ἐκκλησίαν — root aorist ἔγνω, future deponent δυνήσεται", "status": "Ready"},
        {"lesson": "XVIII", "verses": "Anab. I.3.3", "about": "ἄνδρες στρατιῶται — prohibitions, χαλεπῶς φέρω, ξένος", "status": "Ready"},
        {"lesson": "XIX", "verses": "Anab. I.3.6", "about": "ὑμᾶς ἐμοὶ εἶναι πατρίδα — acc. + inf. after νομίζω, πείθομαι", "status": "Ready"},
        {"lesson": "XX", "verses": "Anab. I.3.7–8", "about": "ταῦτα εἶπεν · μετεπέμπετο — repeated imperfect, dative of cause", "status": "Ready"},
    ]

    data["johnLessons"] = [str(i) for i in range(1, 21)]
    data["unitMap"] = data["unitMap"][:10] + extra_map
    data["summary"] = "20-lesson inductive Attic Greek workbook covering Xenophon’s Anabasis I.1–3 (Harper & Waters, 1888)."

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    total_ex = sum(len(l["practice"]) for l in lessons.values())
    total_w = len({w[0] for l in lessons.values() for w in l["words"]})
    print(f"Extended {PATH}: {len(lessons)} lessons, {total_ex} exercises, {total_w} unique vocab words.")


if __name__ == "__main__":
    main()
