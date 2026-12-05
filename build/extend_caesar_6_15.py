#!/usr/bin/env python3
"""
Extend workbook/data/caesar_unit1.json with Lessons 6–15 (De Bello Gallico
Book I, Chapters 1.4 through 3.7 + Chapter 1–3 Review).
"""
import json

PATH = "/Users/babble/.gemini/antigravity/scratch/gallicantus-classics/workbook/data/caesar_unit1.json"

PROPER = {
    "Gallia", "Galliae", "Galliam", "Galli", "Gallos", "Belgae", "Belgarum", "Belgis",
    "Aquitani", "Aquitania", "Aquitanis", "Celtae", "Garumna", "Matrona", "Sequana",
    "Sequanis", "Sequano", "Germani", "Germanis", "Rhenum", "Rheni", "Rheno",
    "Helvetii", "Helvetios", "Helvetium", "Helvetiis", "Rhodano", "Oceano", "Oceani",
    "Pyrenaeos", "Hispaniam", "Orgetorix", "Orgetorigis", "Messala", "Pisone",
    "Iura", "Lemanno", "Castico", "Romani", "Dumnorigi", "Haeduo", "Diviciaci",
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
    data = json.load(open(PATH, encoding="utf-8"))
    lessons = data["lessons"]

    # ── LESSON 6: B.G. I.1.4 ──────────────────────────────────────────────────
    lessons["6"] = {
        "id": "6",
        "title": "virtute praecedunt",
        "verses": "B.G. I.1.4",
        "passages": [
            tok("B.G. I.1.4", [
                ("Qua", "which (abl. sg. fem.)", " "), ("de", "for, from (+ abl.)", " "), ("causa", "reason (abl. sg.)", " "),
                ("Helvetii", "the Helvetii (nom. pl.)", " "), ("quoque", "also", " "), ("reliquos", "the rest of (acc. pl.)", " "),
                ("Gallos", "the Gauls (acc. pl.)", " "), ("virtute", "in valor / courage (abl. of respect)", " "),
                ("praecedunt", "surpass (3rd pl. pres.)", ", "), ("quod", "because", " "), ("fere", "almost", " "),
                ("cotidianis", "daily (abl. pl.)", " "), ("proeliis", "in battles (abl. pl.)", " "), ("cum", "with (+ abl.)", " "),
                ("Germanis", "the Germans (abl. pl.)", " "), ("contendunt", "they contend / fight", ", "),
                ("cum", "when", " "), ("aut", "either", " "), ("suis", "their own (abl. pl.)", " "),
                ("finibus", "from [their] territory (abl. of separation)", " "), ("eos", "them (acc. pl.)", " "),
                ("prohibent", "they keep off", " "), ("aut", "or", " "), ("ipsi", "they themselves", " "),
                ("in", "in", " "), ("eorum", "their (gen. pl.)", " "), ("finibus", "territory (abl. pl.)", " "),
                ("bellum", "war", " "), ("gerunt", "they wage", "."),
            ]),
        ],
        "words": [
            ["quā dē causā", "for this reason, wherefore"],
            ["Helvētiī, -ōrum (m. pl.)", "the Helvetii (Swiss Celtic tribe)"],
            ["quoque", "also, too (placed after the word it emphasizes)"],
            ["reliquus, -a, -um", "remaining, the rest of"],
            ["virtūs, virtūtis (f.)", "courage, valor, manliness"],
            ["praecēdō, -ere", "to surpass, go before"],
            ["cotīdiānus, -a, -um", "daily"],
            ["proelium, -ī (n.)", "battle"],
            ["contendō, -ere", "to fight, contend, hasten"],
            ["fīnis, -is (m.)", "end, border; (pl. fīnēs) territory"],
            ["prohibeō, -ēre", "to keep off, prevent, restrain"],
            ["aut … aut", "either … or"],
        ],
        "chartExtra": [
            {
                "value": "abl_types_bg1",
                "label": "Three Uses of the Ablative in B.G. I.1.4",
                "columns": ["Phrase in Caesar", "Ablative Type & Meaning"],
                "rows": [
                    ["virtūte praecēdunt", "Respect — surpass in valor"],
                    ["cotīdiānīs proeliīs", "Means — by/in daily battles"],
                    ["suīs fīnibus prohibent", "Separation — keep off from their territory"],
                ],
                "note": "Notice how fīnis (sg. “border”) means “territory” in the plural (fīnēs / fīnibus).",
            }
        ],
        "rules": [
            {
                "title": "Connecting Relative (Qua de causa = “For this reason”)",
                "rule": "Latin loves opening a new sentence with a relative pronoun referring back to the previous sentence: Quā dē causā = “And for this reason.”",
            },
            {
                "title": "Ablative of Separation (suis finibus eos prohibent)",
                "rule": "Verbs of keeping away (prohibeō) take the bare ablative of separation: suīs fīnibus eōs prohibent (“they keep them out of their own territory”).",
            },
            {
                "title": "Reflexive suis vs. Non-Reflexive eorum",
                "rule": "suīs fīnibus = “their own territory” (the Helvetii’s); eōrum fīnibus = “their territory” (the Germans’!).",
            },
        ],
        "practiceTitle": "B.G. I.1.4",
        "practice": [
            choose("c6_1", "Exercise 1.1", "Qua de causa Helvetii quoque reliquos Gallos virtute praecedunt.", [
                "For this reason the Helvetii also surpass the rest of the Gauls in valor.",
                "For this reason the Belgae are the bravest of all Gauls.",
                "Because the Helvetii inhabit the mountains near the Germans.",
                "Therefore the Gauls wage war with the Helvetii.",
            ], "For this reason the Helvetii also surpass the rest of the Gauls in valor."),
            choose("c6_2", "Exercise 1.2", "Quod fere cotidianis proeliis cum Germanis contendunt.", [
                "Because they contend with the Germans in almost daily battles.",
                "Because they dwell across the Rhine near the Germans.",
                "Because they are farthest from the Roman Province.",
                "Because they differ from the Germans in laws.",
            ], "Because they contend with the Germans in almost daily battles."),
            choose("c6_3", "Exercise 1.3", "Aut suis finibus eos prohibent aut ipsi in eorum finibus bellum gerunt.", [
                "Either they keep them from their own territory, or they themselves wage war in theirs.",
                "Either they cross the Rhine, or the Germans invade Gaul.",
                "They both defend their borders and make peace with the Germans.",
                "Neither the Gauls nor the Germans cross the borders.",
            ], "Either they keep them from their own territory, or they themselves wage war in theirs."),
            tiles("c6_4", "Exercise 2.1", "The Helvetii surpass the rest of the Gauls in valor.", ["Helvetii", "reliquos", "Gallos", "virtute", "praecedunt"], [
                [["Helvetii"], ["reliquos", "Gallos"], ["virtute"], ["praecedunt"]],
            ]),
            tiles("c6_5", "Exercise 2.2", "They contend with the Germans in daily battles.", ["cotidianis", "proeliis", "cum", "Germanis", "contendunt"], [
                [["cotidianis", "proeliis"], ["cum", "Germanis"], ["contendunt"]],
            ]),
            tiles("c6_6", "Exercise 2.3", "They keep them from their own territory.", ["suis", "finibus", "eos", "prohibent"], [
                [["suis", "finibus"], ["eos"], ["prohibent"]],
            ]),
        ],
    }

    # ── LESSON 7: B.G. I.1.5–7 ────────────────────────────────────────────────
    lessons["7"] = {
        "id": "7",
        "title": "initium capit “takes its beginning”",
        "verses": "B.G. I.1.5–7",
        "passages": [
            tok("B.G. I.1.5", [
                ("Eorum", "of them (gen. pl.)", " "), ("una", "one", " "), ("pars", "part", ", "),
                ("quam", "which (acc. sg. fem.)", " "), ("Gallos", "the Gauls (acc. subj. of inf.)", " "),
                ("obtinere", "to hold / occupy (pres. inf.)", " "), ("dictum", "said", " "), ("est", "has been", ", "),
                ("initium", "beginning (acc. sg. neut.)", " "), ("capit", "takes (3rd sg. pres.)", " "),
                ("a", "from", " "), ("flumine", "the river (abl. sg.)", " "), ("Rhodano", "Rhone", ", "),
                ("continetur", "is bounded (3rd sg. pres. pass.)", " "), ("Garumna", "Garonne", " "), ("flumine", "by the river", ", "),
                ("Oceano", "by the Ocean", ", "), ("finibus", "by the borders", " "), ("Belgarum", "of the Belgae", "."),
            ]),
            tok("B.G. I.1.6–7", [
                ("Belgae", "the Belgae", " "), ("ab", "from", " "), ("extremis", "the farthest (abl. pl.)", " "),
                ("Galliae", "of Gaul", " "), ("finibus", "borders", " "), ("oriuntur", "rise / begin (3rd pl. deponent)", "; "),
                ("Aquitania", "Aquitania", " "), ("a", "from", " "), ("Garumna", "Garonne", " "), ("flumine", "river", " "),
                ("ad", "to", " "), ("Pyrenaeos", "Pyrenees", " "), ("montes", "mountains (acc. pl.)", " "), ("pertinet", "extends", "."),
            ]),
        ],
        "words": [
            ["obtineō, -ēre", "to hold, occupy, possess"],
            ["initium, -ī (n.)", "beginning (initium capere = begin)"],
            ["capiō, capere, cēpī", "to take, seize, capture"],
            ["contineō, -ēre", "to hold together, bound, hem in"],
            ["extrēmus, -a, -um", "outermost, farthest, end of"],
            ["orior, orīrī, ortus sum", "to rise, begin (deponent)"],
            ["mōns, montis (m.)", "mountain"],
            ["pertineō, -ēre", "to extend, reach, pertain to"],
        ],
        "chartExtra": [
            {
                "value": "flumen_decl3",
                "label": "Third Declension Neuter (flūmen, “river”)",
                "columns": ["Singular", "Plural"],
                "rows": [
                    ["Nom. flūmen", "flūmin-a"],
                    ["Gen. flūmin-is", "flūmin-um"],
                    ["Dat. flūmin-ī", "flūmin-ibus"],
                    ["Acc. flūmen", "flūmin-a"],
                    ["Abl. flūmin-e (ā flūmine Rhodanō)", "flūmin-ibus"],
                ],
                "note": "Exact same pattern as nōmen (name) and lūmen (light): nom. = acc., plural in -a.",
            }
        ],
        "rules": [
            {
                "title": "Passive continetur (“is bounded by”) + Ablative of Means",
                "rule": "continetur (3rd sg. pres. pass. of contineō) takes the bare ablative of the boundaries: Garumnā flūmine, Ōceanō, fīnibus Belgārum.",
            },
            {
                "title": "First Taste of Accusative + Infinitive (quam Gallos obtinere dictum est)",
                "rule": "Literally “which it has been said that the Gauls hold.” In indirect statement, the subject of the infinitive (Gallōs) goes into the accusative!",
            },
            {
                "title": "Deponent orior (Belgae … oriuntur)",
                "rule": "oriuntur looks passive (-ntur) but is deponent: “the Belgae begin / rise from the farthest borders of Gaul.”",
            },
        ],
        "practiceTitle": "B.G. I.1.5–7",
        "practice": [
            choose("c7_1", "Exercise 1.1", "Una pars initium capit a flumine Rhodano.", [
                "One part begins at the river Rhone.",
                "One part is divided by the river Rhone.",
                "The Rhone flows into the Ocean.",
                "The Belgae inhabit the river Rhone.",
            ], "One part begins at the river Rhone."),
            choose("c7_2", "Exercise 1.2", "Continetur Garumna flumine, Oceano, finibus Belgarum.", [
                "It is bounded by the river Garonne, the Ocean, and the borders of the Belgae.",
                "It extends from the Garonne to the Pyrenees.",
                "The Belgae hold the borders of the Ocean.",
                "The Garonne separates the Belgae from the Ocean.",
            ], "It is bounded by the river Garonne, the Ocean, and the borders of the Belgae."),
            choose("c7_3", "Exercise 1.3", "Aquitania a Garumna flumine ad Pyrenaeos montes pertinet.", [
                "Aquitania extends from the river Garonne to the Pyrenees mountains.",
                "Aquitania is bounded by the Rhine and the Ocean.",
                "The Pyrenees separate the Belgae from Spain.",
                "Aquitania begins at the borders of Gaul.",
            ], "Aquitania extends from the river Garonne to the Pyrenees mountains."),
            tiles("c7_4", "Exercise 2.1", "One part begins at the river Rhone.", ["una", "pars", "initium", "capit", "a", "flumine", "Rhodano"], [
                [["una", "pars"], ["initium", "capit"], ["a", "flumine", "Rhodano"]],
            ]),
            tiles("c7_5", "Exercise 2.2", "Aquitania extends to the Pyrenees mountains.", ["Aquitania", "ad", "Pyrenaeos", "montes", "pertinet"], [
                [["Aquitania"], ["ad", "Pyrenaeos", "montes"], ["pertinet"]],
            ]),
        ],
    }

    # ── LESSON 8: B.G. I.2.1 ──────────────────────────────────────────────────
    lessons["8"] = {
        "id": "8",
        "title": "Orgetorix · Ablative Absolute",
        "verses": "B.G. I.2.1",
        "passages": [
            tok("B.G. I.2.1", [
                ("Apud", "among (+ acc.)", " "), ("Helvetios", "the Helvetii", " "), ("longe", "by far (adv.)", " "),
                ("nobilissimus", "most noble (superl.)", " "), ("fuit", "was (perf. of sum)", " "), ("et", "and", " "),
                ("ditissimus", "richest (superl. of dīves)", " "), ("Orgetorix", "Orgetorix", ". "),
                ("Is", "he (nom. sg.)", " "), ("Messala", "Messala (abl.)", ", "), ("Pisone", "Piso (abl.)", " "),
                ("consulibus", "being consuls (abl. pl. — Ablative Absolute!)", " "), ("regni", "of royal power (gen. sg.)", " "),
                ("cupiditate", "by desire (abl. sg.)", " "), ("inductus", "led on / induced (perf. pass. part.)", " "),
                ("coniurationem", "a conspiracy (acc. sg.)", " "), ("nobilitatis", "of the nobility (gen. sg.)", " "),
                ("fecit", "made (3rd sg. perf. of faciō)", " "), ("et", "and", " "), ("civitati", "the state (dat. sg.)", " "),
                ("persuasit", "persuaded (3rd sg. perf.)", " "), ("ut", "that (+ subj.)", " "), ("de", "from", " "),
                ("finibus", "borders / territory", " "), ("suis", "their own", " "), ("cum", "with", " "),
                ("omnibus", "all", " "), ("copiis", "forces / resources (abl. pl.)", " "), ("exirent", "they should go forth (3rd pl. impf. subj.)", "."),
            ]),
        ],
        "words": [
            ["apud (+ acc.)", "among, with"],
            ["longē", "by far"],
            ["nōbilis, -e", "noble, high-born (nōbilissimus = noblest)"],
            ["dīves (dītissimus)", "rich, wealthy (richest)"],
            ["cōnsul, cōnsulis (m.)", "consul (chief Roman magistrate)"],
            ["rēgnum, -ī (n.)", "kingdom, royal power"],
            ["cupiditās, -tātis (f.)", "desire, eagerness"],
            ["indūcō, -ere, -dūxī, -ductus", "to lead on, induce"],
            ["coniūrātiō, -ōnis (f.)", "conspiracy, plot"],
            ["cīvitās, -tātis (f.)", "state, tribe, citizenship"],
            ["persuādeō, -ēre, -suāsī (+ dat.)", "to persuade"],
            ["cōpiae, -ārum (f. pl.)", "troops, forces, supplies"],
            ["exeō, exīre, exiī", "to go out, march forth"],
        ],
        "chartExtra": [
            {
                "value": "abl_abs",
                "label": "The Ablative Absolute (Caesar’s Signature Construction)",
                "columns": ["Latin Example", "Literal", "Natural English"],
                "rows": [
                    ["Messālā, Pīsōne cōnsulibus", "Messala & Piso [being] consuls", "in the consulship of Messala and Piso (61 BC)"],
                    ["rēgnō occupātō (I.3.7)", "royal power having been seized", "once they have seized royal power"],
                ],
                "note": "Allen & Greenough §419. Two words in the ablative (noun + noun/participle) set the time or circumstance of the main clause!",
            }
        ],
        "rules": [
            {
                "title": "Ablative Absolute for Roman Dates (Messala, Pisone consulibus)",
                "rule": "Romans named years by their two consuls using an Ablative Absolute (no participle needed with sum): “in the consulship of Messala and Piso” (61 BC).",
            },
            {
                "title": "persuadeo + Dative + ut + Subjunctive",
                "rule": "persuādeō governs the dative of the person (cīvitātī persuāsit) followed by ut + imperfect subjunctive (ut … exīrent, “that they should march out”).",
            },
            {
                "title": "copia (sg. “supply”) vs. copiae (pl. “troops / resources”)",
                "rule": "Just like fīnis/fīnēs, cōpia changes meaning in the plural: cum omnibus cōpiīs = “with all their forces / resources.”",
            },
        ],
        "practiceTitle": "B.G. I.2.1",
        "practice": [
            choose("c8_1", "Exercise 1.1", "Apud Helvetios longe nobilissimus fuit et ditissimus Orgetorix.", [
                "Among the Helvetii, Orgetorix was by far the noblest and richest.",
                "Orgetorix was chosen consul among the Helvetii.",
                "The Helvetii were the bravest of all the Gauls.",
                "Orgetorix waged war against the Helvetii.",
            ], "Among the Helvetii, Orgetorix was by far the noblest and richest."),
            choose("c8_2", "Exercise 1.2", "Regni cupiditate inductus coniurationem nobilitatis fecit.", [
                "Induced by desire for royal power, he formed a conspiracy of the nobility.",
                "He persuaded the nobility to defend the kingdom.",
                "He seized royal power among the Sequani.",
                "Driven from his kingdom, he fled to Gaul.",
            ], "Induced by desire for royal power, he formed a conspiracy of the nobility."),
            choose("c8_3", "Exercise 1.3", "Et civitati persuasit ut de finibus suis cum omnibus copiis exirent.", [
                "And he persuaded the state to march out of their territory with all their forces.",
                "And he ordered the state to remain within their borders.",
                "And the state persuaded Orgetorix to lead the troops.",
                "And they marched out against the Roman Province.",
            ], "And he persuaded the state to march out of their territory with all their forces."),
            tiles("c8_4", "Exercise 2.1", "He formed a conspiracy of the nobility.", ["coniurationem", "nobilitatis", "fecit"], [
                [["coniurationem", "nobilitatis"], ["fecit"]],
            ]),
            tiles("c8_5", "Exercise 2.2", "He persuaded the state to march out.", ["civitati", "persuasit", "ut", "exirent"], [
                [["civitati"], ["persuasit"], ["ut", "exirent"]],
            ]),
            tiles("c8_6", "Exercise 2.3", "From their own territory with all their forces.", ["de", "finibus", "suis", "cum", "omnibus", "copiis"], [
                [["de", "finibus", "suis"], ["cum", "omnibus", "copiis"]],
            ]),
        ],
    }

    # ── LESSON 9: B.G. I.2.2 ──────────────────────────────────────────────────
    lessons["9"] = {
        "id": "9",
        "title": "totius Galliae imperio potiri",
        "verses": "B.G. I.2.2",
        "passages": [
            tok("B.G. I.2.2", [
                ("perfacile", "very easy (nom./acc. sg. neut.)", " "), ("esse", "to be (pres. inf. — indirect speech!)", ", "),
                ("cum", "since, because (+ subj.)", " "), ("virtute", "in valor (abl. of respect)", " "),
                ("omnibus", "all (dat. pl. with praestō)", " "), ("praestarent", "they excelled (3rd pl. impf. subj.)", ", "),
                ("totius", "of all / the whole (gen. sg.)", " "), ("Galliae", "of Gaul (gen. sg.)", " "),
                ("imperio", "command / sovereignty (abl. sg. with potior)", " "), ("potiri", "to gain possession of (deponent pres. inf.)", "."),
            ]),
        ],
        "words": [
            ["perfacilis, -e", "very easy (per- intensifies adjectives)"],
            ["cum (+ subj.)", "since, because; when; although"],
            ["praestō, -āre (+ dat.)", "to excel, surpass, stand before"],
            ["tōtus, -a, -um (gen. tōtīus)", "whole, entire, all"],
            ["imperium, -ī (n.)", "command, rule, supreme power, empire"],
            ["potior, potīrī (+ abl.)", "to gain possession of, master (deponent)"],
        ],
        "chartExtra": [
            {
                "value": "ius_genitive",
                "label": "Irregular -īus Genitive Adjectives (tōtus, ūnus, alius)",
                "columns": ["Nom. sg.", "Gen. sg. (-īus)", "Dat. sg. (-ī)"],
                "rows": [
                    ["tōtus, -a, -um (whole)", "tōtīus (tōtīus Galliae)", "tōtī"],
                    ["ūnus, -a, -um (one)", "ūnīus", "ūnī"],
                    ["alius, -a, -ud (other)", "alterīus", "aliī"],
                ],
                "note": "Allen & Greenough §113. Nine common pronominal adjectives take -īus in the genitive and -ī in the dative across all genders!",
            }
        ],
        "rules": [
            {
                "title": "Indirect Statement (Oratio Obliqua): perfacile esse … potiri",
                "rule": "Caesar reports Orgetorix’s pitch without a verb of saying: “[saying that] it was very easy (perfacile esse) to gain sovereignty over all Gaul (totius Galliae imperio potiri).”",
            },
            {
                "title": "cum Causal + Subjunctive (cum virtute omnibus praestarent)",
                "rule": "cum (“since”) always takes the subjunctive: “since they excelled everyone in valor.” Note that praestō takes the dative (omnibus).",
            },
            {
                "title": "Deponent potior + Ablative (imperio potiri)",
                "rule": "Five common deponent verbs (ūtor, fruor, fungor, potior, vescor) take their direct object in the ablative: imperiō potīrī = “to gain control of sovereignty.”",
            },
        ],
        "practiceTitle": "B.G. I.2.2",
        "practice": [
            choose("c9_1", "Exercise 1.1", "Perfacile esse totius Galliae imperio potiri.", [
                "That it was very easy to gain sovereignty over all Gaul.",
                "That all Gaul was divided into three parts.",
                "That the Helvetii were bounded by the Rhine.",
                "That Orgetorix had seized the kingdom.",
            ], "That it was very easy to gain sovereignty over all Gaul."),
            choose("c9_2", "Exercise 1.2", "Cum virtute omnibus praestarent.", [
                "Since they excelled everyone in valor.",
                "When they fought with the Germans.",
                "Although they were hemmed in by mountains.",
                "Because they were farthest from the Province.",
            ], "Since they excelled everyone in valor."),
            tiles("c9_3", "Exercise 2.1", "Since they excelled everyone in valor.", ["cum", "virtute", "omnibus", "praestarent"], [
                [["cum"], ["virtute"], ["omnibus"], ["praestarent"]],
            ]),
            tiles("c9_4", "Exercise 2.2", "To gain sovereignty over all Gaul.", ["totius", "Galliae", "imperio", "potiri"], [
                [["totius", "Galliae"], ["imperio"], ["potiri"]],
            ]),
        ],
    }

    # ── LESSON 10: B.G. I.2.3 ─────────────────────────────────────────────────
    lessons["10"] = {
        "id": "10",
        "title": "undique loci natura continentur",
        "verses": "B.G. I.2.3",
        "passages": [
            tok("B.G. I.2.3", [
                ("Id", "this (acc. sg. neut.)", " "), ("hoc", "on this account (abl. of cause)", " "),
                ("facilius", "more easily (comp. adv.)", " "), ("iis", "them (dat. pl.)", " "), ("persuasit", "he persuaded", ", "),
                ("quod", "because", " "), ("undique", "on all sides", " "), ("loci", "of the place (gen. sg.)", " "),
                ("natura", "by the nature (abl. sg.)", " "), ("Helvetii", "the Helvetii", " "), ("continentur", "are hemmed in", ": "),
                ("una", "one", " "), ("ex", "on / from", " "), ("parte", "side (abl. sg.)", " "),
                ("flumine", "by the river", " "), ("Rheno", "Rhine", " "), ("latissimo", "very wide (superl.)", " "),
                ("atque", "and", " "), ("altissimo", "very deep (superl.)", ", "), ("altera", "on a second", " "),
                ("ex", "from / on", " "), ("parte", "side", " "), ("monte", "by mountain (abl. sg.)", " "), ("Iura", "Jura", " "),
                ("altissimo", "very high", "; "), ("tertia", "on the third", " "), ("lacu", "by Lake (abl. sg. 4th decl.)", " "),
                ("Lemanno", "Geneva / Leman", " "), ("et", "and", " "), ("flumine", "river", " "), ("Rhodano", "Rhone", "."),
            ]),
        ],
        "words": [
            ["facilius (comp. adv.)", "more easily"],
            ["undique", "on all sides, from everywhere"],
            ["locus, -ī (m.)", "place, position"],
            ["nātūra, -ae (f.)", "nature, character"],
            ["lātus, -a, -um", "wide, broad (lātissimus = very wide)"],
            ["altus, -a, -um", "high, deep (altissimus = very deep / very high)"],
            ["lacus, -ūs (m., 4th decl.)", "lake (lacū Lemannō = Lake Geneva)"],
        ],
        "chartExtra": [
            {
                "value": "altus_meaning",
                "label": "Superlative Intensives in Caesar (“very …”)",
                "columns": ["Form", "Two Meanings of Superlative"],
                "rows": [
                    ["lātissimus", "widest OR very wide"],
                    ["altissimus", "highest/deepest OR very high / very deep"],
                    ["fortissimus", "bravest OR very brave"],
                ],
                "note": "In Latin, superlatives without a comparison group mean “very …” (flūmine lātissimō atque altissimō = “a very wide and very deep river”).",
            }
        ],
        "rules": [
            {
                "title": "altus Means Both “High” and “Deep”!",
                "rule": "In the same sentence, Caesar calls the Rhine altissimō (“very deep”) and Mount Jura altissimō (“very high”) — Latin views vertical distance in either direction as altus.",
            },
            {
                "title": "Preposition Between Adjective & Noun (una ex parte)",
                "rule": "Latin regularly tucks a monosyllabic preposition between an adjective and its noun: ūnā ex parte (“on one side”), quā dē causā (“for which reason”).",
            },
            {
                "title": "Fourth Declension lacu Lemanno",
                "rule": "lacus, -ūs (“lake”) is 4th declension, giving ablative singular lacū (matching cultū in Lesson 4).",
            },
        ],
        "practiceTitle": "B.G. I.2.3",
        "practice": [
            choose("c10_1", "Exercise 1.1", "Id hoc facilius iis persuasit, quod undique loci natura Helvetii continentur.", [
                "He persuaded them of this the more easily because the Helvetii are hemmed in on all sides by the nature of the place.",
                "He persuaded them to cross the Rhine because it was very narrow.",
                "The Helvetii hemmed in the Germans on all sides.",
                "Because the terrain was open, they marched out easily.",
            ], "He persuaded them of this the more easily because the Helvetii are hemmed in on all sides by the nature of the place."),
            choose("c10_2", "Exercise 1.2", "Una ex parte flumine Rheno latissimo atque altissimo.", [
                "On one side by the very wide and very deep river Rhine.",
                "On the third side by Lake Geneva and the Rhone.",
                "On the other side by the very high Jura mountain.",
                "Across the Rhine where the Germans dwell.",
            ], "On one side by the very wide and very deep river Rhine."),
            tiles("c10_3", "Exercise 2.1", "The Helvetii are hemmed in on all sides by the nature of the place.", ["undique", "loci", "natura", "Helvetii", "continentur"], [
                [["undique"], ["loci", "natura"], ["Helvetii"], ["continentur"]],
            ]),
            tiles("c10_4", "Exercise 2.2", "On one side by the river Rhine.", ["una", "ex", "parte", "flumine", "Rheno"], [
                [["una", "ex", "parte"], ["flumine", "Rheno"]],
            ]),
        ],
    }

    # ── LESSON 11: B.G. I.2.4–6 ───────────────────────────────────────────────
    lessons["11"] = {
        "id": "11",
        "title": "magno dolore adficiebantur",
        "verses": "B.G. I.2.4–6",
        "passages": [
            tok("B.G. I.2.4–5", [
                ("His", "by these", " "), ("rebus", "things (abl. pl. 5th decl.)", " "), ("fiebat", "it came about (3rd sg. impf. of fīō)", " "),
                ("ut", "that (+ subj. — result clause)", " "), ("et", "both", " "), ("minus", "less", " "),
                ("late", "widely", " "), ("vagarentur", "they could roam (3rd pl. impf. subj. dep.)", " "), ("et", "and", " "),
                ("minus", "less", " "), ("facile", "easily", " "), ("finitimis", "upon their neighbors (dat. pl.)", " "),
                ("bellum", "war", " "), ("inferre", "to bring / wage (pres. inf.)", " "), ("possent", "they could (3rd pl. impf. subj.)", "; "),
                ("qua", "on which", " "), ("ex", "from", " "), ("parte", "score / account", " "), ("homines", "men", " "),
                ("bellandi", "of waging war (gen. gerund)", " "), ("cupidi", "desirous, eager (nom. pl.)", " "),
                ("magno", "with great", " "), ("dolore", "grief / vexation (abl. sg.)", " "), ("adficiebantur", "they were afflicted (3rd pl. impf. pass.)", "."),
            ]),
        ],
        "words": [
            ["rēs, reī (f., 5th decl.)", "thing, matter, affair (hīs rēbus = by these things)"],
            ["fīō, fierī (fīēbat)", "to happen, come about, be made"],
            ["minus", "less"],
            ["vagor, -ārī", "to roam, wander (deponent)"],
            ["fīnitimus, -a, -um", "neighboring (fīnitimī = neighbors)"],
            ["īnferō, īnferre (+ dat.)", "to bring upon, wage (war) against"],
            ["possum, posse", "to be able (possent = they could)"],
            ["bellō, -āre", "to wage war (bellandī = of waging war, gerund)"],
            ["cupidus, -a, -um (+ gen.)", "eager for, desirous of"],
            ["dolor, dolōris (m.)", "pain, grief, vexation"],
            ["adficiō, -ere", "to affect, afflict (adficiēbantur = were afflicted)"],
        ],
        "chartExtra": [
            {
                "value": "decl5_res",
                "label": "Fifth Declension (rēs, “thing, matter”)",
                "columns": ["Singular", "Plural"],
                "rows": [
                    ["Nom. rēs", "rēs"],
                    ["Gen. reī", "rērum"],
                    ["Dat. reī", "rēbus"],
                    ["Acc. rem", "rēs"],
                    ["Abl. rē", "rēbus (hīs rēbus)"],
                ],
                "note": "rēs and diēs are the two 5th-declension workhorses of Latin — master them and you know 90% of all 5th-declension occurrences!",
            }
        ],
        "rules": [
            {
                "title": "Substantive Result Clause (His rebus fiebat ut … possent)",
                "rule": "After fīēbat (“it happened / came about”), ut + imperfect subjunctive expresses the result: “from these circumstances it came about that they could roam less widely.”",
            },
            {
                "title": "The Gerund (homines bellandi cupidi)",
                "rule": "A gerund is a verbal noun in -nd- (“-ing”): bellandī (genitive) depends on cupidī (“men eager for waging war”).",
            },
            {
                "title": "Imperfect Passive (-bātur / -bantur: adficiebantur)",
                "rule": "Combine the imperfect marker -ba- with passive -ntur: adficiēbantur = “they were continually afflicted / vexed.”",
            },
        ],
        "practiceTitle": "B.G. I.2.4–5",
        "practice": [
            choose("c11_1", "Exercise 1.1", "His rebus fiebat ut minus late vagarentur.", [
                "From these things it came about that they could roam less widely.",
                "Because of these things they decided to stay at home.",
                "They wandered far and wide across Gaul.",
                "They waged war easily upon their neighbors.",
            ], "From these things it came about that they could roam less widely."),
            choose("c11_2", "Exercise 1.2", "Homines bellandi cupidi magno dolore adficiebantur.", [
                "Men eager for waging war were afflicted with great vexation.",
                "Men eager for peace persuaded the neighbors.",
                "The Helvetii afflicted their neighbors with great grief.",
                "They had narrow borders for their multitude.",
            ], "Men eager for waging war were afflicted with great vexation."),
            tiles("c11_3", "Exercise 2.1", "Men eager for waging war.", ["homines", "bellandi", "cupidi"], [
                [["homines"], ["bellandi", "cupidi"]],
            ]),
            tiles("c11_4", "Exercise 2.2", "They were afflicted with great grief.", ["magno", "dolore", "adficiebantur"], [
                [["magno", "dolore"], ["adficiebantur"]],
            ]),
        ],
    }

    # ── LESSON 12: B.G. I.3.1–2 ───────────────────────────────────────────────
    lessons["12"] = {
        "id": "12",
        "title": "pacem et amicitiam confirmare",
        "verses": "B.G. I.3.1–2",
        "passages": [
            tok("B.G. I.3.1–2", [
                ("His", "by these", " "), ("rebus", "things", " "), ("adducti", "led on / influenced (perf. part.)", " "),
                ("constituerunt", "they decided (3rd pl. perf.)", " "), ("iumentorum", "of pack-animals (gen. pl.)", " "),
                ("et", "and", " "), ("carrorum", "of wagons (gen. pl.)", " "), ("quam", "as … as possible", " "),
                ("maximum", "greatest (superl.)", " "), ("numerum", "number (acc. sg.)", " "), ("coemere", "to buy up (pres. inf.)", ", "),
                ("cum", "with", " "), ("proximis", "nearest", " "), ("civitatibus", "states (abl. pl.)", " "),
                ("pacem", "peace (acc. sg.)", " "), ("et", "and", " "), ("amicitiam", "friendship (acc. sg.)", " "),
                ("confirmare", "to establish (pres. inf.)", ". "), ("Ad", "for (+ acc.)", " "), ("eas", "these", " "),
                ("res", "things", " "), ("conficiendas", "to be accomplished (gerundive!)", " "),
                ("biennium", "two years (acc. sg.)", " "), ("sibi", "for themselves (dat.)", " "), ("satis", "enough", " "),
                ("esse", "to be", " "), ("duxerunt", "they reckoned / thought (3rd pl. perf.)", "."),
            ]),
        ],
        "words": [
            ["addūcō, -ere, -dūxī, -ductus", "to lead on, influence"],
            ["cōnstituō, -ere, -stituī", "to decide, determine"],
            ["iūmentum, -ī (n.)", "pack-animal, beast of burden"],
            ["carrus, -ī (m.)", "wagon, cart"],
            ["quam + superlative", "as … as possible (quam maximum = as great as possible)"],
            ["coemō, -ere", "to buy up"],
            ["pāx, pācis (f.)", "peace"],
            ["amīcitia, -ae (f.)", "friendship"],
            ["cōnfirmō, -āre", "to establish, strengthen, confirm"],
            ["cōnficiō, -ere", "to finish, accomplish"],
            ["biennium, -ī (n.)", "a period of two years"],
            ["dūcō, -ere, dūxī", "to lead; to consider, reckon"],
        ],
        "chartExtra": [
            {
                "value": "ad_gerundive",
                "label": "ad + Gerundive = Purpose (“for doing X”)",
                "columns": ["Phrase in Caesar", "Meaning"],
                "rows": [
                    ["ad eās rēs cōnficiendās", "for accomplishing these things"],
                    ["ad effēminandōs animōs (I.1.3)", "for weakening minds / spirits"],
                    ["ad proficīscendum (I.3.1, gerund)", "for setting out"],
                ],
                "note": "One of Caesar’s favorite shortcuts for purpose: ad + accusative noun + gerundive (-ndus, -nda, -ndum) agreeing with it!",
            }
        ],
        "rules": [
            {
                "title": "quam + Superlative (quam maximum numerum)",
                "rule": "quam before a superlative means “as … as possible”: quam maximum numerum = “as large a number as possible.”",
            },
            {
                "title": "ad + Gerundive of Purpose (Ad eas res conficiendas)",
                "rule": "cōnficiendās is a gerundive (verbal adjective in -nd-) agreeing with eās rēs: “for accomplishing these things.”",
            },
            {
                "title": "duco = “consider / reckon” + Indirect Statement",
                "rule": "dūxērunt here means “they considered” (not “led”), introducing indirect statement: biennium sibi satis esse (“that two years was enough for them”).",
            },
        ],
        "practiceTitle": "B.G. I.3.1–2",
        "practice": [
            choose("c12_1", "Exercise 1.1", "Cum proximis civitatibus pacem et amicitiam confirmare constituerunt.", [
                "They decided to establish peace and friendship with the nearest states.",
                "They decided to wage war against the nearest states.",
                "The nearest states established peace with Orgetorix.",
                "They bought up wagons from the nearest states.",
            ], "They decided to establish peace and friendship with the nearest states."),
            choose("c12_2", "Exercise 1.2", "Ad eas res conficiendas biennium sibi satis esse duxerunt.", [
                "They considered two years enough for themselves to accomplish these things.",
                "They accomplished all these things in two years.",
                "They led their troops out for two years.",
                "In the third year they confirmed the departure by law.",
            ], "They considered two years enough for themselves to accomplish these things."),
            tiles("c12_3", "Exercise 2.1", "To establish peace and friendship.", ["pacem", "et", "amicitiam", "confirmare"], [
                [["pacem", "et", "amicitiam"], ["confirmare"]],
            ]),
            tiles("c12_4", "Exercise 2.2", "For accomplishing these things.", ["ad", "eas", "res", "conficiendas"], [
                [["ad", "eas", "res", "conficiendas"]],
            ]),
        ],
    }

    # ── LESSON 13: B.G. I.3.3–4 ───────────────────────────────────────────────
    lessons["13"] = {
        "id": "13",
        "title": "Orgetorix deligitur",
        "verses": "B.G. I.3.3–4",
        "passages": [
            tok("B.G. I.3.3–4", [
                ("Ad", "for", " "), ("eas", "these", " "), ("res", "things", " "), ("conficiendas", "to be accomplished", " "),
                ("Orgetorix", "Orgetorix", " "), ("deligitur", "is chosen (hist. pres. pass.)", ". "),
                ("Is", "he", " "), ("sibi", "upon himself (dat.)", " "), ("legationem", "an embassy (acc. sg.)", " "),
                ("ad", "to", " "), ("civitates", "the states (acc. pl.)", " "), ("suscipit", "undertakes (hist. pres.)", ". "),
                ("In", "on", " "), ("eo", "that", " "), ("itinere", "journey (abl. sg. of iter)", " "),
                ("persuadet", "he persuades", " "), ("Castico", "Casticus (dat.)", ", "), ("cujus", "whose", " "),
                ("pater", "father", " "), ("regnum", "royal power", " "), ("in", "among", " "), ("Sequanis", "the Sequani", " "),
                ("multos", "for many (acc. of duration)", " "), ("annos", "years (acc. pl.)", " "),
                ("obtinuerat", "had held (3rd sg. plupf.)", " "), ("et", "and", " "), ("a", "by", " "),
                ("senatu", "the Senate (abl. sg. 4th decl.)", " "), ("populi", "of the people", " "), ("Romani", "Roman", " "),
                ("amicus", "friend (nom. sg.)", " "), ("appellatus", "called", " "), ("erat", "had been (plupf. pass.)", ", "),
                ("ut", "that", " "), ("regnum", "royal power", " "), ("in", "in", " "), ("civitate", "state", " "),
                ("sua", "his own", " "), ("occuparet", "he should seize (impf. subj.)", "."),
            ]),
        ],
        "words": [
            ["dēligō, -ere", "to choose, select (dēligitur = is chosen)"],
            ["lēgātiō, -ōnis (f.)", "embassy, diplomatic mission"],
            ["suscipiō, -ere", "to undertake, take up"],
            ["iter, itineris (n.)", "journey, march, road (itinere = abl. sg.)"],
            ["annus, -ī (m.)", "year (multōs annōs = for many years)"],
            ["senātus, -ūs (m., 4th decl.)", "the Senate"],
            ["populus, -ī (m.)", "people, nation"],
            ["amīcus, -ī (m.)", "friend, ally"],
            ["occupō, -āre", "to seize, take possession of"],
        ],
        "chartExtra": [
            {
                "value": "plupf_act_pass",
                "label": "Pluperfect Active vs. Pluperfect Passive",
                "columns": ["Active (had …ed)", "Passive (had been …ed)"],
                "rows": [
                    ["obtinuerat — he had held", "appellātus erat — he had been called"],
                    ["fēcerat — he had made", "dēlēctus erat — he had been chosen"],
                ],
                "note": "Perfect stem + erat = Pluperfect Active; Perfect Passive Participle + erat = Pluperfect Passive.",
            }
        ],
        "rules": [
            {
                "title": "Historical Present (deligitur, suscipit, persuadet)",
                "rule": "Caesar switches to present-tense verbs right in the middle of past narrative to make the action vivid — translate them in the past (“was chosen, undertook, persuaded”).",
            },
            {
                "title": "Accusative of Duration of Time (multos annos)",
                "rule": "While “time when” uses the ablative, “how long” uses the bare accusative: multōs annōs obtinuerat = “he had held for many years” (Allen & Greenough §423).",
            },
            {
                "title": "Irregular Third Declension iter, itineris",
                "rule": "iter (“journey, march”) looks short in the nominative, but its stem is itiner-: in eō itinere (“on that journey”).",
            },
        ],
        "practiceTitle": "B.G. I.3.3–4",
        "practice": [
            choose("c13_1", "Exercise 1.1", "Ad eas res conficiendas Orgetorix deligitur.", [
                "Orgetorix is chosen to accomplish these things.",
                "Orgetorix chooses two years to accomplish these things.",
                "The Senate chooses Orgetorix as a friend.",
                "Orgetorix persuades the states to choose him.",
            ], "Orgetorix is chosen to accomplish these things."),
            choose("c13_2", "Exercise 1.2", "Cujus pater regnum in Sequanis multos annos obtinuerat.", [
                "Whose father had held royal power among the Sequani for many years.",
                "Whose father seized royal power from the Sequani.",
                "Who had been called a friend by the Sequani.",
                "Whose brother held leadership in the state.",
            ], "Whose father had held royal power among the Sequani for many years."),
            choose("c13_3", "Exercise 1.3", "Et a senatu populi Romani amicus appellatus erat.", [
                "And had been called a friend by the Senate of the Roman people.",
                "And persuaded the Senate of the Roman people.",
                "And undertook an embassy to the Roman Senate.",
                "And waged war against the Roman people.",
            ], "And had been called a friend by the Senate of the Roman people."),
            tiles("c13_4", "Exercise 2.1", "Orgetorix is chosen for accomplishing these things.", ["ad", "eas", "res", "conficiendas", "Orgetorix", "deligitur"], [
                [["ad", "eas", "res", "conficiendas"], ["Orgetorix"], ["deligitur"]],
            ]),
            tiles("c13_5", "Exercise 2.2", "He had been called a friend by the Senate.", ["a", "senatu", "amicus", "appellatus", "erat"], [
                [["a", "senatu"], ["amicus"], ["appellatus", "erat"]],
            ]),
        ],
    }

    # ── LESSON 14: B.G. I.3.5–7 ───────────────────────────────────────────────
    lessons["14"] = {
        "id": "14",
        "title": "fidem et ius iurandum dant",
        "verses": "B.G. I.3.5–7",
        "passages": [
            tok("B.G. I.3.5–7", [
                ("Perfacile", "very easy", " "), ("factu", "to do (supine in -ū!)", " "), ("esse", "to be", " "),
                ("illis", "to them (dat.)", " "), ("probat", "he proves / shows", " "), ("conata", "attempts (acc. pl. neut.)", " "),
                ("perficere", "to complete (pres. inf.)", ". "), ("Hac", "by this", " "), ("oratione", "speech (abl. sg.)", " "),
                ("adducti", "won over (perf. part.)", " "), ("inter", "among", " "), ("se", "themselves", " "),
                ("fidem", "pledge of loyalty (acc. sg. 5th decl.)", " "), ("et", "and", " "), ("ius", "oath (lit. right)", " "),
                ("iurandum", "to be sworn (iūs iūrandum = oath)", " "), ("dant", "they give (3rd pl. pres.)", " "),
                ("et", "and", " "), ("regno", "royal power (abl.)", " "), ("occupato", "having been seized (Abl. Abs.!)", " "),
                ("per", "through", " "), ("tres", "three", " "), ("potentissimos", "most powerful (superl.)", " "),
                ("populos", "peoples (acc. pl.)", " "), ("totius", "of all", " "), ("Galliae", "Gaul", " "),
                ("sese", "themselves (emphatic sē)", " "), ("potiri", "to gain control", " "), ("posse", "to be able", " "),
                ("sperant", "they hope (3rd pl. pres.)", "."),
            ]),
        ],
        "words": [
            ["factū (supine of faciō)", "to do (perfacile factū = very easy to do)"],
            ["probō, -āre", "to prove, show, approve"],
            ["cōnātum, -ī (n.)", "attempt, undertaking"],
            ["perficiō, -ere", "to finish, carry through"],
            ["ōrātiō, -ōnis (f.)", "speech, address"],
            ["fidēs, fideī (f., 5th decl.)", "faith, pledge, loyalty"],
            ["iūs iūrandum (n.)", "oath (lit. right to be sworn)"],
            ["potēns, -entis", "powerful (potentissimus = most powerful)"],
            ["spērō, -āre", "to hope, expect"],
        ],
        "chartExtra": [
            {
                "value": "bg_ch3_idioms",
                "label": "High-Frequency Caesar Idioms (B.G. I.1–3)",
                "columns": ["Latin Idiom", "Meaning"],
                "rows": [
                    ["bellum gerere / īnferre", "to wage war / to make war upon (+ dat.)"],
                    ["fidem et iūs iūrandum dare", "to exchange a pledge and oath"],
                    ["perfacile factū", "very easy to do (ablative supine)"],
                    ["inter sē", "with / from one another"],
                ],
                "note": "Memorize these four idioms and you’ll recognize them dozens of times across all eight books of Caesar!",
            }
        ],
        "rules": [
            {
                "title": "The Ablative Supine in -u (perfacile factu)",
                "rule": "After adjectives like facilis (“easy”) or mīrābilis (“wonderful”), Latin uses a tiny verbal noun ending in -ū: perfacile factū = “very easy to do” (Allen & Greenough §510).",
            },
            {
                "title": "Ablative Absolute with a Participle (regno occupato)",
                "rule": "rēgnō occupātō (lit. “royal power having been seized”) translates smoothly as “once they have seized royal power.”",
            },
            {
                "title": "Indirect Statement After sperant (sese potiri posse sperant)",
                "rule": "spērō (“hope”) takes accusative + infinitive: “they hope that they themselves (sēsē) can (posse) gain mastery (potīrī) over all Gaul.”",
            },
        ],
        "practiceTitle": "B.G. I.3.5–7",
        "practice": [
            choose("c14_1", "Exercise 1.1", "Hac oratione adducti inter se fidem et ius iurandum dant.", [
                "Won over by this speech, they exchange a pledge and oath with one another.",
                "Because of this speech, they chose Orgetorix as king.",
                "They gave an oath to the Roman Senate.",
                "They differed from one another in speech and laws.",
            ], "Won over by this speech, they exchange a pledge and oath with one another."),
            choose("c14_2", "Exercise 1.2", "Regno occupato totius Galliae sese potiri posse sperant.", [
                "Once royal power is seized, they hope they can gain mastery over all Gaul.",
                "After seizing royal power, they marched across the Rhine.",
                "They hope to establish peace across all Gaul.",
                "They feared that Orgetorix would seize royal power.",
            ], "Once royal power is seized, they hope they can gain mastery over all Gaul."),
            tiles("c14_3", "Exercise 2.1", "They exchange a pledge and oath with one another.", ["inter", "se", "fidem", "et", "ius", "iurandum", "dant"], [
                [["inter", "se"], ["fidem", "et", "ius", "iurandum"], ["dant"]],
            ]),
            tiles("c14_4", "Exercise 2.2", "Once royal power is seized.", ["regno", "occupato"], [
                [["regno", "occupato"]],
            ]),
        ],
    }

    # ── LESSON 15: Review of Chapters 1–3 ─────────────────────────────────────
    all_words = []
    seen = set()
    for n in range(1, 15):
        for pair in lessons[str(n)]["words"]:
            if pair[0] not in seen:
                seen.add(pair[0])
                all_words.append(pair)

    lessons["15"] = {
        "id": "15",
        "title": "Review of B.G. I.1–3",
        "verses": "B.G. I.1–3",
        "passages": [
            tok("B.G. I.1.1", [(t["word"], t["gloss"], t["after"]) for t in lessons["1"]["passages"][0]["tokens"]]),
            tok("B.G. I.2.1", [(t["word"], t["gloss"], t["after"]) for t in lessons["8"]["passages"][0]["tokens"][:15]]),
            tok("B.G. I.3.7", [(t["word"], t["gloss"], t["after"]) for t in lessons["14"]["passages"][0]["tokens"][7:]]),
        ],
        "words": all_words,
        "chartExtra": [
            {
                "value": "caesar_syntax_summary",
                "label": "Caesar B.G. I.1–3 Syntax Toolkit",
                "columns": ["Construction", "Signature Example from B.G. I.1–3"],
                "rows": [
                    ["Ablative Absolute", "Messālā, Pīsōne cōnsulibus · rēgnō occupātō"],
                    ["Indirect Statement (Acc. + Inf.)", "perfacile esse … potīrī · sēsē potīrī posse spērant"],
                    ["Purpose & Result (ut + Subj.)", "persuāsit ut exīrent · fīēbat ut vagārentur"],
                    ["ad + Gerundive (Purpose)", "ad eās rēs cōnficiendās"],
                    ["Deponent Verbs", "oriuntur · potīrī · vagārentur"],
                ],
                "note": "You have now mastered the core grammar of Julius Caesar’s De Bello Gallico — keep reading Chapter 4+ in the main Classics Reader!",
            }
        ],
        "rules": [
            {
                "title": "1. All Five Declensions in Action",
                "rule": "1st (Gallia, lingua), 2nd (rēgnum, proelium, populus), 3rd (lēx, flūmen, cīvitās, iter), 4th (cultus, lacus, senātus), 5th (rēs, fidēs).",
            },
            {
                "title": "2. Caesar’s Top Four Clause Patterns",
                "rule": "Ablative Absolute (rēgnō occupātō), Indirect Statement (Acc. + Inf.), ut + Subjunctive (purpose & result), and ad + Gerundive (ad eās rēs cōnficiendās).",
            },
            {
                "title": "3. Ready for Continuous Reading",
                "rule": "Return to the main Classics Reader to read Chapters 4–29 of De Bello Gallico Book I with tap-to-parse Lewis & Short definitions!",
            },
        ],
        "practiceTitle": "Review · B.G. I.1–3",
        "practice": [
            choose("c15_1", "Review 1.1", "Gallia est omnis divisa in partes tres.", [
                "Gaul as a whole is divided into three parts.",
                "All Gaul differs in language and laws.",
                "Three rivers divide Gaul.",
                "Gaul extends to the Rhine.",
            ], "Gaul as a whole is divided into three parts."),
            choose("c15_2", "Review 1.2", "Horum omnium fortissimi sunt Belgae.", [
                "Of all these, the Belgae are the bravest.",
                "The Helvetii surpass all in valor.",
                "The Belgae are nearest to the Province.",
                "The Aquitani inhabit the third part.",
            ], "Of all these, the Belgae are the bravest."),
            choose("c15_3", "Review 1.3", "Civitati persuasit ut de finibus suis cum omnibus copiis exirent.", [
                "He persuaded the state to march out of their territory with all their forces.",
                "They decided to establish peace with the nearest states.",
                "They were hemmed in on all sides by the nature of the place.",
                "He formed a conspiracy of the nobility.",
            ], "He persuaded the state to march out of their territory with all their forces."),
            choose("c15_4", "Review 1.4", "Ad eas res conficiendas Orgetorix deligitur.", [
                "Orgetorix is chosen to accomplish these things.",
                "Two years was considered enough to accomplish these things.",
                "Orgetorix undertook an embassy to the Roman Senate.",
                "Orgetorix proved it was very easy to do.",
            ], "Orgetorix is chosen to accomplish these things."),
            tiles("c15_5", "Review 2.1", "Gaul as a whole is divided into three parts.", ["Gallia", "est", "omnis", "divisa", "in", "partes", "tres"], [
                [["Gallia"], ["est"], ["omnis"], ["divisa"], ["in", "partes", "tres"]],
            ]),
            tiles("c15_6", "Review 2.2", "For accomplishing these things.", ["ad", "eas", "res", "conficiendas"], [
                [["ad", "eas", "res", "conficiendas"]],
            ]),
            tiles("c15_7", "Review 2.3", "They exchange a pledge and oath with one another.", ["inter", "se", "fidem", "et", "ius", "iurandum", "dant"], [
                [["inter", "se"], ["fidem", "et", "ius", "iurandum"], ["dant"]],
            ]),
        ],
    }

    unit_map_extra = [
        {"lesson": "VI", "verses": "B.G. I.1.4", "about": "virtute praecedunt — ablative of respect & separation, suis vs. eorum", "status": "Ready"},
        {"lesson": "VII", "verses": "B.G. I.1.5–7", "about": "initium capit — passive continetur, 3rd decl. flumen, deponent oriuntur", "status": "Ready"},
        {"lesson": "VIII", "verses": "B.G. I.2.1", "about": "Orgetorix — Ablative Absolute (consulibus), persuadeo + dat. + ut", "status": "Ready"},
        {"lesson": "IX", "verses": "B.G. I.2.2", "about": "totius Galliae imperio potiri — indirect statement, cum causal, potior + abl.", "status": "Ready"},
        {"lesson": "X", "verses": "B.G. I.2.3", "about": "undique continentur — superlatives (latissimo, altissimo), 4th decl. lacu", "status": "Ready"},
        {"lesson": "XI", "verses": "B.G. I.2.4–6", "about": "magno dolore adficiebantur — result clause (fiebat ut), gerund bellandi, 5th decl. res", "status": "Ready"},
        {"lesson": "XII", "verses": "B.G. I.3.1–2", "about": "pacem confirmare — quam + superlative, ad + gerundive (conficiendas)", "status": "Ready"},
        {"lesson": "XIII", "verses": "B.G. I.3.3–4", "about": "Orgetorix deligitur — historical present, pluperfect, duration (multos annos)", "status": "Ready"},
        {"lesson": "XIV", "verses": "B.G. I.3.5–7", "about": "fidem et ius iurandum dant — supine factu, Ablative Absolute regno occupato", "status": "Ready"},
        {"lesson": "XV", "verses": "B.G. I.1–3", "about": "Review of Chapters 1–3 (Geography of Gaul & Orgetorix’s Conspiracy)", "status": "Ready"},
    ]

    data["johnLessons"] = [str(i) for i in range(1, 16)]
    data["unitMap"] = data["unitMap"][:5] + unit_map_extra
    data["summary"] = "Lessons I–XV covering Chapters 1–3 of Julius Caesar’s De Bello Gallico."

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    total_ex = sum(len(lessons[str(i)]["practice"]) for i in range(1, 16))
    print(f"Extended {PATH}: 15 lessons (B.G. I.1-3), {total_ex} exercises, {len(all_words)} unique vocab words.")


if __name__ == "__main__":
    main()
