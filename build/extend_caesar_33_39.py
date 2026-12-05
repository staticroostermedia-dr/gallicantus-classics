#!/usr/bin/env python3
"""
Extend workbook/data/caesar_unit1.json with Batch 2 of the Helvetian War:
Lessons 33–39 (B.G. I.15–21: Cavalry Skirmish, Grain Shortage, Liscus's Speech,
Dumnorix Exposed, Diviciacus's Loyalty & Tearful Plea, and Labienus's Night March).
"""
import json

PATH = "/Users/babble/.gemini/antigravity/scratch/gallicantus-classics/workbook/data/caesar_unit1.json"

PROPER = {
    "Gallia", "Galliae", "Galliam", "Helvetii", "Helvetiis", "Helvetiorum",
    "Helvetios", "Caesar", "Caesarem", "Caesari", "Caesaris", "Haeduos",
    "Haedui", "Haeduorum", "Liscus", "Lisci", "Liscum", "Dumnorigem",
    "Diviciaci", "Diviciacus", "Romanum", "T.", "Labienum",
}


def norm_tile(w: str) -> str:
    return w if w in PROPER else w.lower()


def tok(ref, pairs):
    return {"ref": ref, "tokens": [{"word": w, "gloss": g, "after": a} for (w, g, a) in pairs]}


def choose(qid, ref, latin, options, answer):
    return {
        "id": qid,
        "kind": "choose",
        "ref": ref,
        "greek": latin,
        "prompt": "Translate into English:",
        "options": options,
        "answer": answer,
        "yes": f"Yes. {latin} = {answer}",
        "no": f"Check the Latin: {latin} = {answer}",
    }


def tiles(qid, ref, english, target, clauses=None):
    nt = [norm_tile(w) for w in target]
    joined = " ".join(target)
    item = {
        "id": qid,
        "kind": "tiles",
        "ref": ref,
        "english": f"“{english}”",
        "prompt": "Translate into Latin:",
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

    lessons["33"] = {
        "id": "33",
        "title": "Postero die castra movent “Moving camp & cavalry skirmish”",
        "verses": "B.G. I.15.1–2",
        "passages": [
            tok("B.G. I.15.1–2", [
                ("Postero", "on the following (abl. sg.)", " "), ("die", "day (abl. sg.)", " "),
                ("castra", "camp (acc. pl. neut.!)", " "), ("ex", "from (+ abl.)", " "),
                ("eo", "that", " "), ("loco", "place (abl. sg.)", " "),
                ("movent", "they move (3rd pl. pres.)", ". "),
                ("Idem", "the same thing (acc. sg. neut.)", " "), ("facit", "does (3rd sg. pres.)", " "),
                ("Caesar", "Caesar", " "), ("equitatumque", "and cavalry (acc. sg.)", " "),
                ("omnem", "all", " "), ("praemittit", "he sends ahead (3rd sg. pres.)", ". "),
                ("Quo", "by which (connecting rel.)", " "), ("proelio", "battle", " "),
                ("sublati", "elated / lifted up (perf. pass. part.)", " "), ("Helvetii", "the Helvetii", " "),
                ("audacius", "more boldly (comp. adv.)", " "), ("subsistere", "to halt / make a stand", " "),
                ("et", "and", " "), ("nostros", "our men (acc. pl.)", " "),
                ("lacessere", "to harass / provoke (pres. inf.)", " "),
                ("coeperunt", "they began (3rd pl. perf.)", "."),
            ]),
        ],
        "words": [
            ["posterus, -a, -um", "following, next (postero die = on the next day)"],
            ["castra, -orum (n. pl.)", "military camp (castra movere = to break camp)"],
            ["idem, eadem, idem", "the same"],
            ["equitatus, -us (m.)", "cavalry (4th decl.)"],
            ["praemitto, -ere", "send ahead, dispatch in advance"],
            ["audacter (comp. audacius)", "boldly, daringly"],
            ["lacesso, -ere", "harass, provoke, attack"],
            ["coepi, coepisse (defective)", "began (+ infinitive)"],
        ],
        "chartExtra": [
            {
                "value": "castra_c33",
                "label": "Military Plural Nouns (Always Plural in Form)",
                "columns": ["Latin Plural", "English Singular"],
                "rows": [
                    ["castra, -orum (n.)", "camp (castra movere = break camp)"],
                    ["copiae, -arum (f.)", "forces, troops"],
                    ["impedimenta, -orum (n.)", "baggage train"],
                    ["angustiae, -arum (f.)", "narrow pass"],
                ],
                "note": "Remember: castra is neuter plural even for a single Roman camp.",
            }
        ],
        "rules": [
            {
                "title": "Connecting Relative (Quo proelio)",
                "rule": "Latin loves starting a new sentence with a relative pronoun (Quo proelio sublati = “Elated by this battle”). Translate the sentence-initial relative as “this / that.”",
            },
            {
                "title": "500 Helvetian Horsemen Route 4,000 Roman Allies",
                "rule": "Why did 4,000 Roman-allied cavalry panic before 500 Helvetii? Caesar soon discovers Dumnorix was commanding the Aeduan cavalry and started the flight on purpose!",
            },
        ],
        "practiceTitle": "B.G. I.15.1–2",
        "practice": [
            choose("c33_1", "Exercise 1.1", "Postero die castra ex eo loco movent. Idem facit Caesar.",
                   ["On the following day they move camp from that place. Caesar does the same.",
                    "On the same day Caesar fortified his camp in that place.",
                    "The Helvetii abandoned their camp and fled at night.",
                    "Caesar moved his camp before the Helvetii arrived."],
                   "On the following day they move camp from that place. Caesar does the same."),
            choose("c33_2", "Exercise 1.2", "Quo proelio sublati Helvetii audacius subsistere et nostros lacessere coeperunt.",
                   ["Elated by this battle, the Helvetii began to halt more boldly and harass our men.",
                    "Defeated in this battle, the Helvetii retreated more quickly.",
                    "Our men began to harass the Helvetian camp boldly.",
                    "After this battle the Helvetii refused to fight."],
                   "Elated by this battle, the Helvetii began to halt more boldly and harass our men."),
            tiles("c33_3", "Exercise 2.1", "On the next day they move camp from that place.",
                  ["postero", "die", "castra", "ex", "eo", "loco", "movent"],
                  [[["postero", "die"]], [["castra", "ex", "eo", "loco", "movent"]]]),
            tiles("c33_4", "Exercise 2.2", "Caesar does the same and sends ahead all the cavalry.",
                  ["idem", "facit", "Caesar", "equitatumque", "omnem", "praemittit"],
                  [[["idem", "facit", "Caesar"]], [["equitatumque", "omnem", "praemittit"]]]),
        ],
    }

    lessons["34"] = {
        "id": "34",
        "title": "Cotidie Caesar Haeduos frumentum flagitare “The grain shortage”",
        "verses": "B.G. I.16.1–2",
        "passages": [
            tok("B.G. I.16.1–2", [
                ("Interim", "meanwhile", " "), ("cotidie", "daily, every day", " "),
                ("Caesar", "Caesar", " "), ("Haeduos", "from the Aedui (acc. of person)", " "),
                ("frumentum", "grain (acc. of thing)", ", "), ("quod", "which", " "),
                ("essent", "they had (3rd pl. impf. subj.)", " "), ("publice", "officially / publicly", " "),
                ("polliciti", "promised (perf. dep. part.)", ", "),
                ("flagitare", "kept demanding (historical inf.!)", ". "),
                ("Nam", "for", " "), ("propter", "on account of (+ acc.)", " "),
                ("frigora", "the cold weather (acc. pl. neut.)", " "),
                ("non", "not", " "), ("modo", "only", " "), ("frumenta", "crops / grain (nom. pl.)", " "),
                ("in", "in", " "), ("agris", "the fields (abl. pl.)", " "),
                ("matura", "ripe (nom. pl. neut.)", " "), ("non", "not", " "),
                ("erant", "were", ", "), ("sed", "but", " "), ("ne", "not", " "),
                ("pabuli", "of fodder (gen. sg.)", " "), ("quidem", "even", " "),
                ("satis", "sufficiently / enough", " "), ("magna", "great", " "),
                ("copia", "supply (nom. sg.)", " "), ("suppetebat", "was on hand (3rd sg. impf.)", "."),
            ]),
        ],
        "words": [
            ["interim", "meanwhile"],
            ["cotidie", "every day, daily"],
            ["polliceor, -eri, pollicitus sum", "promise (deponent)"],
            ["flagito, -are", "demand urgently, press for (+ double acc.)"],
            ["frigus, frigoris (n.)", "cold, cold weather"],
            ["maturus, -a, -um", "ripe, mature"],
            ["ne … quidem", "not even (emphasizes the word in between!)"],
            ["pabulum, -i (n.)", "fodder, forage (for horses)"],
            ["suppeto, -ere", "be at hand, be available"],
        ],
        "chartExtra": [
            {
                "value": "hist_inf_c34",
                "label": "The Historical Infinitive (flagitare)",
                "columns": ["Form", "Function"],
                "rows": [
                    ["Caesar Haeduos frumentum flagitare", "Uses infinitive (flagitare) as a vivid IMPERFECT main verb!"],
                    ["Translation", "“Caesar kept demanding the grain from the Aedui every day.”"],
                ],
                "note": "In rapid or tense narration, Latin uses a bare present infinitive with a NOMINATIVE subject (Caesar) to convey repeated, urgent action.",
            }
        ],
        "rules": [
            {
                "title": "Emphatic Framing: ne … quidem (“Not Even”)",
                "rule": "The word emphasized ALWAYS sits right between ne and quidem: ne pabuli quidem (“not even of fodder”).",
            },
            {
                "title": "Double Accusative with Verbs of Demanding",
                "rule": "Flagito (“demand urgently”) takes TWO accusatives: the person asked (Haeduos) AND the thing demanded (frumentum).",
            },
        ],
        "practiceTitle": "B.G. I.16.1–2",
        "practice": [
            choose("c34_1", "Exercise 1.1", "Interim cotidie Caesar Haeduos frumentum, quod essent publice polliciti, flagitare.",
                   ["Meanwhile every day Caesar kept demanding from the Aedui the grain which they had publicly promised.",
                    "Meanwhile the Aedui delivered the promised grain to Caesar every day.",
                    "Caesar promised to give grain to the Aedui every day.",
                    "The Aedui demanded grain from Caesar."],
                   "Meanwhile every day Caesar kept demanding from the Aedui the grain which they had publicly promised."),
            choose("c34_2", "Exercise 1.2", "Non modo frumenta in agris matura non erant, sed ne pabuli quidem satis magna copia suppetebat.",
                   ["Not only were the crops in the fields not ripe, but not even a large enough supply of fodder was on hand.",
                    "Both the crops in the fields and the supply of fodder were abundant.",
                    "Although the crops were ripe, there was no fodder.",
                    "The Helvetii burned all the ripe crops and fodder."],
                   "Not only were the crops in the fields not ripe, but not even a large enough supply of fodder was on hand."),
            tiles("c34_3", "Exercise 2.1", "Meanwhile every day Caesar kept demanding grain from the Aedui.",
                  ["interim", "cotidie", "Caesar", "Haeduos", "frumentum", "flagitare"],
                  [[["interim", "cotidie"]], [["Caesar", "Haeduos", "frumentum", "flagitare"]]]),
            tiles("c34_4", "Exercise 2.2", "Not even a supply of fodder was on hand.",
                  ["ne", "pabuli", "quidem", "copia", "suppetebat"],
                  [[["ne", "pabuli", "quidem"]], [["copia", "suppetebat"]]]),
        ],
    }

    lessons["35"] = {
        "id": "35",
        "title": "Tum demum Liscus proponit “Liscus exposes the saboteurs”",
        "verses": "B.G. I.17.1–2",
        "passages": [
            tok("B.G. I.17.1–2", [
                ("Tum", "then", " "), ("demum", "at last (adv.)", " "),
                ("Liscus", "Liscus [Aeduan chief magistrate]", " "),
                ("oratione", "by the speech (abl. sg.)", " "), ("Caesaris", "of Caesar", " "),
                ("adductus", "influenced / moved (perf. pass. part.)", " "),
                ("quod", "what", " "), ("antea", "previously", " "),
                ("tacuerat", "he had kept silent about (3rd sg. plupf.)", " "),
                ("proponit", "he sets forth / reveals (3rd sg. pres.)", ": "),
                ("esse", "that there are", " "), ("non", "not", " "), ("nullos", "none [= some/several]", ", "),
                ("quorum", "whose (gen. pl.)", " "), ("auctoritas", "influence / authority (nom. sg.)", " "),
                ("apud", "among (+ acc.)", " "), ("plebem", "the common people (acc. sg.)", " "),
                ("plurimum", "most / very greatly (superl. adv.)", " "),
                ("valeat", "is strong (3rd sg. pres. subj.)", ". "),
                ("Hos", "that these men (acc. pl.)", " "), ("seditiosa", "seditious (abl. sg.)", " "),
                ("oratione", "by speech", " "), ("multitudinem", "the populace (acc. sg.)", " "),
                ("deterrere", "are deterring (pres. inf.)", ", "),
                ("ne", "from / lest (+ subj.)", " "), ("frumentum", "grain", " "),
                ("conferant", "they bring in (3rd pl. pres. subj.)", " "),
                ("quod", "which", " "), ("debeant", "they owe (3rd pl. pres. subj.)", "."),
            ]),
        ],
        "words": [
            ["tum demum", "then at last, only then"],
            ["oratio, -onis (f.)", "speech, address"],
            ["taceo, -ere, tacui", "be silent, keep quiet about"],
            ["propono, -ere", "set forth, reveal, explain"],
            ["non nulli", "several, some (lit. “not none”)"],
            ["auctoritas, -tatis (f.)", "influence, prestige, authority"],
            ["plebs, plebis (f.)", "common people, populace"],
            ["deterreo, -ere (+ ne + subj.)", "deter, frighten off (from doing X)"],
            ["debeo, -ere", "owe; ought"],
        ],
        "chartExtra": [
            {
                "value": "litotes_c35",
                "label": "Litotes (Understatement) in Caesar",
                "columns": ["Latin", "Literal → Natural English"],
                "rows": [
                    ["non nulli", "“not none” → “several / quite a few”"],
                    ["non numquam", "“not never” → “sometimes” (I.15)"],
                    ["non longe", "“not far” → “very near” (I.10)"],
                ],
                "note": "Double negation (non + negative word) is a classic Roman rhetorical understatement.",
            }
        ],
        "rules": [
            {
                "title": "Deterreo + ne + Subjunctive",
                "rule": "Verbs of hindering or deterring (deterreo) take ne + subjunctive: multitudinem deterrere, ne frumentum conferant = “they deter the crowd from bringing in the grain.”",
            },
            {
                "title": "Who Is Liscus Talking About?",
                "rule": "Liscus is too afraid to say the name out loud in front of the council — but Caesar immediately knows he means Dumnorix!",
            },
        ],
        "practiceTitle": "B.G. I.17.1–2",
        "practice": [
            choose("c35_1", "Exercise 1.1", "Tum demum Liscus oratione Caesaris adductus quod antea tacuerat proponit.",
                   ["Then at last Liscus, moved by Caesar’s speech, reveals what he had previously kept silent about.",
                    "Liscus remained silent even after Caesar’s speech.",
                    "Caesar moved Liscus to deliver a speech to the Helvetii.",
                    "Before Caesar spoke, Liscus had already revealed everything."],
                   "Then at last Liscus, moved by Caesar’s speech, reveals what he had previously kept silent about."),
            choose("c35_2", "Exercise 1.2", "Hos seditiosa oratione multitudinem deterrere, ne frumentum conferant quod debeant.",
                   ["That these men by seditious speech are deterring the crowd from bringing in the grain which they owe.",
                    "That these men are encouraging the crowd to bring in more grain.",
                    "That the crowd owes no grain to the Romans.",
                    "That Liscus deterred the magistrates from speaking."],
                   "That these men by seditious speech are deterring the crowd from bringing in the grain which they owe."),
            tiles("c35_3", "Exercise 2.1", "Then at last Liscus reveals what he had kept silent about.",
                  ["tum", "demum", "Liscus", "quod", "tacuerat", "proponit"],
                  [[["tum", "demum", "Liscus"]], [["quod", "tacuerat", "proponit"]]]),
            tiles("c35_4", "Exercise 2.2", "Whose influence is very strong among the common people.",
                  ["quorum", "auctoritas", "apud", "plebem", "plurimum", "valeat"],
                  [[["quorum", "auctoritas"]], [["apud", "plebem", "plurimum", "valeat"]]]),
        ],
    }

    lessons["36"] = {
        "id": "36",
        "title": "Concilium dimittit, Liscum retinet “Dumnorix named in secret”",
        "verses": "B.G. I.18.1–2",
        "passages": [
            tok("B.G. I.18.1–2", [
                ("Caesar", "Caesar", " "), ("hac", "by this", " "), ("oratione", "speech", " "),
                ("Lisci", "of Liscus", " "), ("Dumnorigem", "that Dumnorix", ", "),
                ("Diviciaci", "of Diviciacus", " "), ("fratrem", "the brother (acc. sg.)", ", "),
                ("designari", "was being pointed out (pres. pass. inf.)", " "),
                ("sentiebat", "perceived / sensed (3rd sg. impf.)", ", "),
                ("sed", "but", ", "), ("quod", "because", " "),
                ("pluribus", "with too many (abl. abs.)", " "),
                ("praesentibus", "present (pres. part. abl. pl.)", " "),
                ("eas", "these", " "), ("res", "matters", " "),
                ("iactari", "to be discussed publicly (pres. pass. inf.)", " "),
                ("nolebat", "he did not wish (3rd sg. impf. of nolo)", ", "),
                ("celeriter", "quickly", " "), ("concilium", "the council (acc. sg.)", " "),
                ("dimittit", "he dismisses (3rd sg. pres.)", ", "),
                ("Liscum", "Liscus", " "), ("retinet", "he keeps back (3rd sg. pres.)", ". "),
                ("Eadem", "the same things (acc. pl. neut.)", " "),
                ("secreto", "in secret (adv.)", " "), ("ab", "from (+ abl.)", " "),
                ("aliis", "others (abl. pl.)", " "), ("quaerit", "he asks / investigates", "; "),
                ("reperit", "he finds / discovers (3rd sg. pres.)", " "),
                ("esse", "that they are", " "), ("vera", "true (acc. pl. neut.)", "."),
            ]),
        ],
        "words": [
            ["designo, -are", "point out, indicate, mean"],
            ["sentio, -ire, sensi", "feel, perceive, realize"],
            ["nolo, nolle, nolui", "be unwilling, not wish (non + volo)"],
            ["celeriter", "quickly, swiftly"],
            ["concilium, -i (n.)", "council, assembly"],
            ["dimitto, -ere", "dismiss, send away"],
            ["retineo, -ere", "hold back, detain"],
            ["quaero, -ere (+ ab/ex + abl.)", "ask, inquire (from someone)"],
            ["reperio, -ire", "find out, discover"],
        ],
        "chartExtra": [
            {
                "value": "volo_nolo_c36",
                "label": "volo (“wish”) vs. nolo (“not wish”)",
                "columns": ["Tense", "volo", "nolo"],
                "rows": [
                    ["Present (3rd sg.)", "vult (“he wishes”)", "non vult (“he does not wish”)"],
                    ["Imperfect (3rd sg.)", "volebat", "nolebat (“he did not wish”)"],
                    ["Infinitive", "velle", "nolle"],
                ],
                "note": "Nolo is a contraction of non + volo — keep it distinct from malo (“prefer”, magis + volo).",
            }
        ],
        "rules": [
            {
                "title": "Asyndeton for Crisp Action: concilium dimittit, Liscum retinet",
                "rule": "Omitting “and” (asyndeton) highlights Caesar’s sharp political instinct: dismiss the crowd, keep the witness behind, then cross-check the testimony privately with independent informants (secreto ab aliis quaerit).",
            },
            {
                "title": "Dumnorix’s Shadow Empire",
                "rule": "In the rest of Ch. 18, Caesar learns Dumnorix monopolized Aeduan tax-farming, maintained a private cavalry force, married Orgetorix’s daughter, and actively hoped the Helvetii would defeat Rome.",
            },
        ],
        "practiceTitle": "B.G. I.18.1–2",
        "practice": [
            choose("c36_1", "Exercise 1.1", "Caesar hac oratione Lisci Dumnorigem, Diviciaci fratrem, designari sentiebat.",
                   ["Caesar sensed that Dumnorix, the brother of Diviciacus, was being pointed out by this speech of Liscus.",
                    "Caesar thought that Liscus was praising Dumnorix.",
                    "Diviciacus accused Liscus in front of Caesar.",
                    "Dumnorix realized that Caesar was dismissing the council."],
                   "Caesar sensed that Dumnorix, the brother of Diviciacus, was being pointed out by this speech of Liscus."),
            choose("c36_2", "Exercise 1.2", "Celeriter concilium dimittit, Liscum retinet. Eadem secreto ab aliis quaerit; reperit esse vera.",
                   ["He quickly dismisses the council and keeps Liscus back. He asks the same things in secret from others; he finds them to be true.",
                    "He detains the whole council and dismisses Liscus.",
                    "He asks others openly and discovers Liscus was lying.",
                    "He secretly dismisses Liscus and calls another council."],
                   "He quickly dismisses the council and keeps Liscus back. He asks the same things in secret from others; he finds them to be true."),
            tiles("c36_3", "Exercise 2.1", "He quickly dismisses the council, he keeps Liscus back.",
                  ["celeriter", "concilium", "dimittit", "Liscum", "retinet"],
                  [[["celeriter", "concilium", "dimittit"]], [["Liscum", "retinet"]]]),
            tiles("c36_4", "Exercise 2.2", "He finds that they are true.",
                  ["reperit", "esse", "vera"],
                  [[["reperit", "esse", "vera"]]]),
        ],
    }

    lessons["37"] = {
        "id": "37",
        "title": "His omnibus rebus unum repugnabat “Diviciacus’s loyalty”",
        "verses": "B.G. I.19.1–2",
        "passages": [
            tok("B.G. I.19.1–2", [
                ("Quibus", "these (connecting rel.)", " "), ("rebus", "facts / matters (abl. pl.)", " "),
                ("cognitis", "having been learned (abl. abs.)", ", "),
                ("his", "to these", " "), ("omnibus", "all", " "), ("rebus", "things (dat. pl.)", " "),
                ("unum", "one thing (nom. sg. neut.)", " "),
                ("repugnabat", "opposed / stood in the way (3rd sg. impf.)", ", "),
                ("quod", "namely that", " "), ("Diviciaci", "of Diviciacus", " "),
                ("fratris", "his brother (gen. sg.)", " "), ("summum", "highest / utmost (acc. sg.)", " "),
                ("in", "toward (+ acc.)", " "), ("populum", "the people", " "),
                ("Romanum", "Roman", " "), ("studium", "devotion / zeal (acc. sg.)", ", "),
                ("egregiam", "outstanding (acc. sg. fem.)", " "), ("fidem", "loyalty / faith (acc. sg.)", ", "),
                ("iustitiam", "justice (acc. sg.)", ", "), ("temperantiam", "self-control (acc. sg.)", " "),
                ("cognoverat", "he knew (3rd sg. plupf. of cognosco)", "; "),
                ("nam", "for", " "), ("ne", "lest / that (after fear!)", " "),
                ("eius", "his [Dumnorix’s]", " "), ("supplicio", "by execution / punishment (abl. sg.)", " "),
                ("Diviciaci", "of Diviciacus", " "), ("animum", "feelings / mind (acc. sg.)", " "),
                ("offenderet", "he might hurt / offend (3rd sg. impf. subj.)", " "),
                ("verebatur", "he feared (3rd sg. impf. dep.)", "."),
            ]),
        ],
        "words": [
            ["cognosco, -ere, cognovi (plupf. cognoverat)", "learn, find out; perf.: know (plupf.: knew)"],
            ["repugno, -are (+ dat.)", "fight back, oppose, stand in the way of"],
            ["summus, -a, -um", "highest, greatest, utmost"],
            ["studium, -i (n.)", "zeal, devotion, eagerness"],
            ["egregius, -a, -um", "outstanding, remarkable"],
            ["fides, fidei (f.)", "loyalty, good faith, trust (5th decl.)"],
            ["supplicium, -i (n.)", "punishment, execution"],
            ["vereor, -eri (+ ne + subj.)", "fear, dread (deponent)"],
        ],
        "chartExtra": [
            {
                "value": "fear_c37",
                "label": "Clauses of Fearing: vereor ne = “Fear THAT”",
                "columns": ["Latin", "English (Watch the Flip!)"],
                "rows": [
                    ["verebatur ne animum offenderet", "“he feared THAT he might offend his feelings”"],
                    ["verebatur ut veniret", "“he feared that he would NOT come”"],
                ],
                "note": "In Latin fear clauses, ne means “that” (what you hope does NOT happen) and ut means “that … not”!",
            }
        ],
        "rules": [
            {
                "title": "Cognovi = “I Know”; Cognoverat = “He Knew”",
                "rule": "Cognosco means “I get to know / learn”; so its perfect cognovi means “I have learned → I know,” and pluperfect cognoverat means “he knew.”",
            },
            {
                "title": "A Political Dilemma",
                "rule": "By every military rule, Dumnorix deserves execution — yet executing him risks alienating his brother Diviciacus, Rome’s staunchest ally in Gaul. So Caesar summons Diviciacus first.",
            },
        ],
        "practiceTitle": "B.G. I.19.1–2",
        "practice": [
            choose("c37_1", "Exercise 1.1", "His omnibus rebus unum repugnabat, quod Diviciaci fratris egregiam fidem cognoverat.",
                   ["One thing stood in the way of all these considerations: that he knew the outstanding loyalty of his brother Diviciacus.",
                    "Diviciacus opposed all of Caesar’s plans out of disloyalty.",
                    "Caesar knew nothing about the loyalty of Diviciacus.",
                    "All these facts proved that Diviciacus was a traitor."],
                   "One thing stood in the way of all these considerations: that he knew the outstanding loyalty of his brother Diviciacus."),
            choose("c37_2", "Exercise 1.2", "Nam ne eius supplicio Diviciaci animum offenderet verebatur.",
                   ["For he feared that by executing him he might wound the feelings of Diviciacus.",
                    "For he feared that Diviciacus would not punish his brother.",
                    "For Diviciacus feared that Caesar would spare his brother.",
                    "He ordered Dumnorix to be executed without telling Diviciacus."],
                   "For he feared that by executing him he might wound the feelings of Diviciacus."),
            tiles("c37_3", "Exercise 2.1", "When these facts were learned.",
                  ["quibus", "rebus", "cognitis"],
                  [[["quibus", "rebus", "cognitis"]]]),
            tiles("c37_4", "Exercise 2.2", "He feared that he might offend Diviciacus’s feelings.",
                  ["ne", "Diviciaci", "animum", "offenderet", "verebatur"],
                  [[["ne", "Diviciaci", "animum", "offenderet"]], [["verebatur"]]]),
        ],
    }

    lessons["38"] = {
        "id": "38",
        "title": "Multis cum lacrimis obsecrare coepit “Diviciacus pleads in tears”",
        "verses": "B.G. I.20.1–2",
        "passages": [
            tok("B.G. I.20.1–2", [
                ("Diviciacus", "Diviciacus", " "), ("multis", "many", " "),
                ("cum", "with (+ abl.)", " "), ("lacrimis", "tears (abl. pl.)", " "),
                ("Caesarem", "Caesar (acc. sg.)", " "),
                ("complexus", "having embraced (perf. dep. part.)", " "),
                ("obsecrare", "to implore / beg (pres. inf.)", " "),
                ("coepit", "began (3rd sg. perf.)", " "), ("ne", "that not", " "),
                ("quid", "anything (indef. after ne)", " "),
                ("gravius", "too severe (comp. acc. sg. neut.)", " "),
                ("in", "against (+ acc.)", " "), ("fratrem", "his brother", " "),
                ("statueret", "he should decree (3rd sg. impf. subj.)", ": "),
                ("scire", "that he knew (pres. inf.)", " "), ("se", "he himself (acc. refl.)", " "),
                ("illa", "that those charges (acc. pl. neut.)", " "), ("esse", "were", " "),
                ("vera", "true (acc. pl. neut.)", ", "), ("nec", "and not", " "),
                ("quemquam", "anyone (acc. sg.)", " "), ("ex", "from", " "), ("eo", "that", " "),
                ("plus", "more", " "), ("quam", "than", " "), ("se", "himself", " "),
                ("doloris", "of grief / pain (part. gen.)", " "),
                ("capere", "felt / took (pres. inf.)", "."),
            ]),
        ],
        "words": [
            ["lacrima, -ae (f.)", "tear"],
            ["complector, -i, complexus sum", "embrace, clasp (deponent)"],
            ["obsecro, -are", "implore, beseech, beg"],
            ["gravis, -e (comp. neut. gravius)", "heavy, severe (gravius = too severe)"],
            ["statuo, -ere", "decide, decree, pass judgment"],
            ["scio, scire", "know"],
            ["quisquam, quidquam (acc. quemquam)", "anyone (used in negative sentences)"],
            ["dolor, doloris (m.)", "grief, pain, sorrow"],
        ],
        "chartExtra": [
            {
                "value": "abs_comp_c38",
                "label": "Comparative Without quam (“Too …” or “Rather …”)",
                "columns": ["Latin", "Translation"],
                "rows": [
                    ["ne quid gravius statueret", "“that he not decree anything TOO severe”"],
                    ["audacius subsistere", "“to halt RATHER boldly” (I.15)"],
                ],
                "note": "When a comparative has no quam (“than”), translate it as “too …” or “rather …”.",
            }
        ],
        "rules": [
            {
                "title": "Caesar’s Mercy (Clementia) — With a Guard Attached",
                "rule": "Moved by Diviciacus’s tears, Caesar spares Dumnorix’s life for his brother’s sake — but warns Dumnorix sternly and places secret watchers over him so he knows every word Dumnorix speaks.",
            },
            {
                "title": "Nec quisquam (“And No One”)",
                "rule": "In negative clauses, Latin uses quisquam (acc. quemquam) for “anyone”: nec quemquam plus doloris capere = “and that no one felt more grief.”",
            },
        ],
        "practiceTitle": "B.G. I.20.1–2",
        "practice": [
            choose("c38_1", "Exercise 1.1", "Diviciacus multis cum lacrimis Caesarem complexus obsecrare coepit ne quid gravius in fratrem statueret.",
                   ["Diviciacus, embracing Caesar with many tears, began to implore him not to decree anything too severe against his brother.",
                    "Diviciacus angrily demanded that Caesar execute his brother immediately.",
                    "Caesar embraced Diviciacus with tears and pardoned the Helvetii.",
                    "Diviciacus refused to speak to Caesar about his brother."],
                   "Diviciacus, embracing Caesar with many tears, began to implore him not to decree anything too severe against his brother."),
            choose("c38_2", "Exercise 1.2", "Scire se illa esse vera, nec quemquam ex eo plus quam se doloris capere.",
                   ["He said he knew those things were true, and that no one felt more grief from it than himself.",
                    "He said he knew those charges were false and caused him no grief.",
                    "He claimed that Caesar felt more grief than he did.",
                    "He did not know whether the charges were true."],
                   "He said he knew those things were true, and that no one felt more grief from it than himself."),
            tiles("c38_3", "Exercise 2.1", "Not to decree anything too severe against his brother.",
                  ["ne", "quid", "gravius", "in", "fratrem", "statueret"],
                  [[["ne", "quid", "gravius"]], [["in", "fratrem", "statueret"]]]),
            tiles("c38_4", "Exercise 2.2", "He knew that those things were true.",
                  ["scire", "se", "illa", "esse", "vera"],
                  [[["scire", "se"]], [["illa", "esse", "vera"]]]),
        ],
    }

    lessons["39"] = {
        "id": "39",
        "title": "T. Labienum summum iugum ascendere iubet “Labienus’s night march”",
        "verses": "B.G. I.21.1–2",
        "passages": [
            tok("B.G. I.21.1–2", [
                ("Eodem", "on the same (abl. sg.)", " "), ("die", "day", " "),
                ("ab", "by (+ abl.)", " "), ("exploratoribus", "scouts (abl. pl.)", " "),
                ("certior", "informed", " "), ("factus", "having been made", " "),
                ("hostes", "that the enemy (acc. pl.)", " "), ("sub", "at the foot of (+ abl.)", " "),
                ("monte", "a mountain (abl. sg.)", " "),
                ("consedisse", "had encamped (perf. inf.)", " "),
                ("milia", "thousands [of]", " "), ("passuum", "paces [= miles] (gen. pl.)", " "),
                ("octo", "eight", ", "), ("de", "during", " "), ("tertia", "the third", " "),
                ("vigilia", "watch", " "), ("T.", "Titus", " "), ("Labienum", "Labienus (acc. sg.)", " "),
                ("cum", "with", " "), ("duabus", "two (abl. pl. fem.)", " "),
                ("legionibus", "legions (abl. pl.)", " "), ("summum", "the top of (acc. sg.)", " "),
                ("iugum", "ridge (acc. sg. neut.)", " "), ("montis", "of the mountain (gen. sg.)", " "),
                ("ascendere", "to climb / ascend (pres. inf.)", " "),
                ("iubet", "he orders (3rd sg. pres.)", "."),
            ]),
        ],
        "words": [
            ["explorator, -oris (m.)", "scout, reconnaissance soldier"],
            ["hostis, -is (m.)", "enemy (in war; pl. hostes = the enemy)"],
            ["consido, -ere, consedi", "sit down, halt, encamp"],
            ["mille passus (pl. milia passuum)", "one Roman mile (1,000 double paces ≈ 1.48 km)"],
            ["summus mons / summum iugum", "the TOP of the mountain / ridge"],
            ["iugum, -i (n.)", "yoke; mountain ridge"],
            ["ascendo, -ere", "climb, ascend"],
        ],
        "chartExtra": [
            {
                "value": "part_adj_c39",
                "label": "Partitive Adjectives: summus, medius, extremus",
                "columns": ["Latin", "Meaning (Part of the Noun!)"],
                "rows": [
                    ["summum iugum montis", "“the TOP of the mountain ridge” (NOT “the highest ridge”)"],
                    ["in medio colle", "“halfway up the hill” (I.24)"],
                    ["extremum oppidum", "“the edge / farthest town” (I.6)"],
                ],
                "note": "Summus, medius, and extremus often denote a PART of the noun they agree with.",
            }
        ],
        "rules": [
            {
                "title": "Caesar’s Two-Pronged Ambush Plan",
                "rule": "Caesar sends his best deputy Titus Labienus at midnight with two legions to seize the ridge above the Helvetian camp, while Caesar marches straight at their front at dawn — a textbook pincer attack (until Considius panics in Ch. 22!).",
            },
            {
                "title": "Milia passuum octo = “Eight Roman Miles”",
                "rule": "One passus is a double step (~5 Roman feet); mille passus = 1,000 paces = 1 Roman mile (the origin of the English word “mile”!).",
            },
        ],
        "practiceTitle": "B.G. I.21.1–2",
        "practice": [
            choose("c39_1", "Exercise 1.1", "Eodem die ab exploratoribus certior factus hostes sub monte consedisse milia passuum octo.",
                   ["On the same day, informed by scouts that the enemy had encamped at the foot of a mountain eight miles away.",
                    "On the next day the enemy scouts camped on top of the mountain.",
                    "Caesar marched eight miles with his scouts before seeing the mountain.",
                    "The enemy retreated eight miles from the mountain."],
                   "On the same day, informed by scouts that the enemy had encamped at the foot of a mountain eight miles away."),
            choose("c39_2", "Exercise 1.2", "De tertia vigilia T. Labienum cum duabus legionibus summum iugum montis ascendere iubet.",
                   ["During the third watch he orders Titus Labienus with two legions to climb the top of the mountain ridge.",
                    "At dawn Labienus descended from the mountain ridge with two legions.",
                    "He ordered Labienus to guard the camp with two legions.",
                    "During the third watch the enemy climbed the ridge."],
                   "During the third watch he orders Titus Labienus with two legions to climb the top of the mountain ridge."),
            tiles("c39_3", "Exercise 2.1", "The enemy had encamped at the foot of the mountain.",
                  ["hostes", "sub", "monte", "consedisse"],
                  [[["hostes"]], [["sub", "monte", "consedisse"]]]),
            tiles("c39_4", "Exercise 2.2", "He orders Labienus to climb the top of the mountain ridge.",
                  ["Labienum", "summum", "iugum", "montis", "ascendere", "iubet"],
                  [[["Labienum"]], [["summum", "iugum", "montis", "ascendere", "iubet"]]]),
        ],
    }

    extra_map = [
        {"lesson": "XXXIII", "verses": "B.G. I.15.1–2", "about": "castra movent · quo proelio — breaking camp & cavalry skirmish", "status": "Ready"},
        {"lesson": "XXXIV", "verses": "B.G. I.16.1–2", "about": "frumentum flagitare · ne … quidem — historical inf. & grain shortage", "status": "Ready"},
        {"lesson": "XXXV", "verses": "B.G. I.17.1–2", "about": "tum demum Liscus — litotes (non nulli), deterreo + ne", "status": "Ready"},
        {"lesson": "XXXVI", "verses": "B.G. I.18.1–2", "about": "concilium dimittit, Liscum retinet — nolo, Dumnorix named", "status": "Ready"},
        {"lesson": "XXXVII", "verses": "B.G. I.19.1–2", "about": "ne animum offenderet verebatur — fear clauses & Diviciacus’s loyalty", "status": "Ready"},
        {"lesson": "XXXVIII", "verses": "B.G. I.20.1–2", "about": "multis cum lacrimis · ne quid gravius — Diviciacus pleads for his brother", "status": "Ready"},
        {"lesson": "XXXIX", "verses": "B.G. I.21.1–2", "about": "summum iugum montis — Roman miles & Labienus’s night march", "status": "Ready"},
    ]

    data["johnLessons"] = [str(i) for i in range(1, 40)]
    data["unitMap"] = data["unitMap"][:32] + extra_map

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    total_ex = sum(len(l["practice"]) for l in lessons.values())
    total_w = len({w[0] for l in lessons.values() for w in l["words"]})
    print(f"Extended {PATH}: {len(lessons)} lessons, {total_ex} exercises, {total_w} unique vocab words.")


if __name__ == "__main__":
    main()
