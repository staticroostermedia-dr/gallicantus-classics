#!/usr/bin/env python3
"""
Build workbook/data/caesar_unit1.json — Reading Caesar (Prototype: Lessons 1–5,
De Bello Gallico Book I, Chapter 1), modeled on William Rainey Harper &
Isaac Bronson Burgess, An Inductive Latin Method (1888, public domain).
"""
import json
import os

OUT = "/Users/babble/.gemini/antigravity/scratch/gallicantus-classics/workbook/data/caesar_unit1.json"

PROPER = {
    "Gallia", "Galliae", "Galliam", "Belgae", "Aquitani", "Celtae", "Galli",
    "Garumna", "Matrona", "Sequana", "Germani", "Rhenum", "Helvetii",
    "Rhodano", "Oceano", "Hispaniam",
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


def build():
    lessons = {}

    # Lesson 1: B.G. 1.1.1 — Gallia est omnis divisa in partes tres
    lessons["1"] = {
        "id": "1",
        "title": "Gallia est omnis divisa",
        "verses": "B.G. I.1.1",
        "passages": [
            tok("B.G. I.1.1", [
                ("Gallia", "Gaul (nom. sg. fem.)", " "),
                ("est", "is (3rd sg. pres.)", " "),
                ("omnis", "as a whole, all (nom. sg. fem.)", " "),
                ("divisa", "divided (nom. sg. fem.)", " "),
                ("in", "into (+ accusative)", " "),
                ("partes", "parts (acc. pl. fem.)", " "),
                ("tres", "three (acc. pl. fem.)", ","),
            ]),
        ],
        "words": [
            ["Gallia, -ae (f.)", "Gaul"],
            ["sum, esse, fuī", "to be (est = is)"],
            ["omnis, omne", "all, as a whole, every"],
            ["dīvīsus, -a, -um", "divided"],
            ["in (+ acc.)", "into, onto"],
            ["pars, partis (f.)", "part, region"],
            ["trēs, tria", "three"],
        ],
        "chartExtra": [
            {
                "value": "decl1_gallia",
                "label": "First Declension (Gallia, “Gaul”)",
                "columns": ["Singular", "Plural"],
                "rows": [
                    ["Nom. Galli-a — Gaul (subj.)", "Galli-ae — Gauls"],
                    ["Gen. Galli-ae — of Gaul", "Galli-ārum — of Gauls"],
                    ["Dat. Galli-ae — to/for Gaul", "Galli-īs — to/for Gauls"],
                    ["Acc. Galli-am — Gaul (obj.)", "Galli-ās — Gauls (obj.)"],
                    ["Abl. Galli-ā — in/by/from Gaul", "Galli-īs — in/by/from Gauls"],
                ],
                "note": "Harper & Burgess Lesson I. First-declension nouns are almost all feminine, with nominative singular in -a.",
            }
        ],
        "rules": [
            {
                "title": "No Article & Adjective Agreement",
                "rule": "Latin has no “the” or “a.” Both omnis (“as a whole”) and divisa (“divided”) are feminine nominative singular to agree with Gallia.",
            },
            {
                "title": "in + Accusative (Motion or Division)",
                "rule": "in followed by the accusative means “into”: in partes tres (“into three parts”). Both partes and tres are feminine accusative plural.",
            },
            {
                "title": "Predicate Adjective with est",
                "rule": "est (“is”) links the subject Gallia to its predicate adjective divisa (“Gaul as a whole is divided”).",
            },
        ],
        "practiceTitle": "B.G. I.1.1",
        "practice": [
            choose("c1_1", "Exercise 1.1", "Gallia est omnis divisa in partes tres.", [
                "Gaul as a whole is divided into three parts.",
                "Gaul has three rivers.",
                "All the Gauls live in three parts.",
                "Three parts of Gaul are united.",
            ], "Gaul as a whole is divided into three parts."),
            choose("c1_2", "Exercise 1.2", "In partes tres.", [
                "Into three parts.",
                "In three parts.",
                "From three parts.",
                "Of three parts.",
            ], "Into three parts."),
            choose("c1_3", "Exercise 1.3", "Gallia est divisa.", [
                "Gaul is divided.",
                "Gaul was divided.",
                "Gaul divides.",
                "The parts are divided.",
            ], "Gaul is divided."),
            choose("c1_4", "Exercise 1.4", "Omnis Gallia.", [
                "All Gaul / Gaul as a whole.",
                "Three Gauls.",
                "Part of Gaul.",
                "In Gaul.",
            ], "All Gaul / Gaul as a whole."),
            tiles("c1_5", "Exercise 2.1", "Gaul as a whole is divided into three parts.", ["Gallia", "est", "omnis", "divisa", "in", "partes", "tres"], [
                [["Gallia"], ["est"], ["omnis"], ["divisa"], ["in", "partes", "tres"]],
            ]),
            tiles("c1_6", "Exercise 2.2", "Gaul is divided.", ["Gallia", "est", "divisa"], [
                [["Gallia"], ["est"], ["divisa"]],
            ]),
            tiles("c1_7", "Exercise 2.3", "Into three parts.", ["in", "partes", "tres"], [
                [["in", "partes", "tres"]],
            ]),
        ],
    }

    # Lesson 2: B.G. 1.1.1b — quarum unam incolunt Belgae...
    lessons["2"] = {
        "id": "2",
        "title": "quarum unam incolunt Belgae",
        "verses": "B.G. I.1.1b",
        "passages": [
            tok("B.G. I.1.1b", [
                ("quarum", "of which (gen. pl. fem.)", " "),
                ("unam", "one [part] (acc. sg. fem.)", " "),
                ("incolunt", "inhabit (3rd pl. pres.)", " "),
                ("Belgae", "the Belgae (nom. pl. masc.)", ", "),
                ("aliam", "another [part] (acc. sg. fem.)", " "),
                ("Aquitani", "the Aquitani (nom. pl. masc.)", ", "),
                ("tertiam", "the third [part] (acc. sg. fem.)", " "),
                ("qui", "those who (nom. pl. masc.)", " "),
                ("ipsorum", "of themselves, their own (gen. pl.)", " "),
                ("lingua", "in language (abl. sg. fem.)", " "),
                ("Celtae", "Celts (nom. pl.)", ", "),
                ("nostra", "in our [language] (abl. sg. fem.)", " "),
                ("Galli", "Gauls (nom. pl.)", " "),
                ("appellantur", "are called (3rd pl. pres. pass.)", "."),
            ]),
        ],
        "words": [
            ["quī, quae, quod", "who, which (quarum = of which, fem. pl.)"],
            ["ūnus, -a, -um", "one"],
            ["incolō, -ere, -uī", "to inhabit, dwell in"],
            ["Belgae, -ārum (m. pl.)", "the Belgae"],
            ["alius, -a, -ud", "another, other"],
            ["Aquītānī, -ōrum (m. pl.)", "the Aquitani"],
            ["tertius, -a, -um", "third"],
            ["lingua, -ae (f.)", "tongue, language"],
            ["noster, nostra, nostrum", "our, ours"],
            ["appellō, -āre", "to call, name (appellantur = are called)"],
        ],
        "chartExtra": [
            {
                "value": "pres_act_pass_3",
                "label": "Active (-t / -nt) vs. Passive (-tur / -ntur)",
                "columns": ["Active", "Passive"],
                "rows": [
                    ["incoli-t — he inhabits", "incoli-tur — it is inhabited"],
                    ["incolu-nt — they inhabit", "incolu-ntur — they are inhabited"],
                    ["appella-t — he calls", "appella-tur — he is called"],
                    ["appella-nt — they call", "appella-ntur — they are called"],
                ],
                "note": "Harper & Burgess Lesson II. Spot the passive instantly: -r / -tur / -ntur marks passive voice!",
            }
        ],
        "rules": [
            {
                "title": "Object First, Subject Later (unam incolunt Belgae)",
                "rule": "unam (“one”, acc. sg.) is the direct object, even though it comes first; Belgae (nom. pl.) is the subject: “the Belgae inhabit one [of them].”",
            },
            {
                "title": "Passive Voice in -ntur (appellantur)",
                "rule": "-nt marks 3rd pl. active (incolunt, “they inhabit”); -ntur marks 3rd pl. passive (appellantur, “they are called”).",
            },
            {
                "title": "Ablative of Means / Respect (lingua, nostra)",
                "rule": "ipsorum lingua (“in their own language”) and nostra [lingua] (“in our language”) use the bare ablative without a preposition.",
            },
        ],
        "practiceTitle": "B.G. I.1.1b",
        "practice": [
            choose("c2_1", "Exercise 1.1", "Quarum unam incolunt Belgae.", [
                "One of which the Belgae inhabit.",
                "The Belgae are divided into three parts.",
                "The Belgae are called Gauls.",
                "Another part the Aquitani inhabit.",
            ], "One of which the Belgae inhabit."),
            choose("c2_2", "Exercise 1.2", "Aliam Aquitani incolunt.", [
                "The Aquitani inhabit another.",
                "The Aquitani are called Celts.",
                "The Belgae inhabit the third.",
                "All inhabit Gaul.",
            ], "The Aquitani inhabit another."),
            choose("c2_3", "Exercise 1.3", "Qui ipsorum lingua Celtae, nostra Galli appellantur.", [
                "Who in their own language are called Celts, in ours Gauls.",
                "Who inhabit the third part of Gaul.",
                "Whose language differs from ours.",
                "Who are the bravest of all Gauls.",
            ], "Who in their own language are called Celts, in ours Gauls."),
            choose("c2_4", "Exercise 1.4", "Nostra lingua Galli appellantur.", [
                "In our language they are called Gauls.",
                "In their own language they are called Celts.",
                "Our Gauls inhabit the third part.",
                "They call our language Gallic.",
            ], "In our language they are called Gauls."),
            tiles("c2_5", "Exercise 2.1", "One of which the Belgae inhabit.", ["quarum", "unam", "incolunt", "Belgae"], [
                [["quarum", "unam"], ["incolunt"], ["Belgae"]],
            ]),
            tiles("c2_6", "Exercise 2.2", "In our language they are called Gauls.", ["nostra", "lingua", "Galli", "appellantur"], [
                [["nostra", "lingua"], ["Galli"], ["appellantur"]],
            ]),
            tiles("c2_7", "Exercise 2.3", "The Aquitani inhabit another.", ["aliam", "Aquitani", "incolunt"], [
                [["aliam"], ["Aquitani"], ["incolunt"]],
            ]),
        ],
    }

    # Lesson 3: B.G. 1.1.2 — Hi omnes lingua, institutis, legibus inter se differunt
    lessons["3"] = {
        "id": "3",
        "title": "inter se differunt",
        "verses": "B.G. I.1.2",
        "passages": [
            tok("B.G. I.1.2", [
                ("Hi", "these (nom. pl. masc.)", " "),
                ("omnes", "all (nom. pl. masc.)", " "),
                ("lingua", "in language (abl. sg.)", ", "),
                ("institutis", "in customs / institutions (abl. pl.)", ", "),
                ("legibus", "in laws (abl. pl.)", " "),
                ("inter", "between, among (+ acc.)", " "),
                ("se", "themselves (acc. refl.)", " "),
                ("differunt", "differ (3rd pl. pres.)", ". "),
                ("Gallos", "the Gauls (acc. pl.)", " "),
                ("ab", "from (+ abl.)", " "),
                ("Aquitanis", "the Aquitani (abl. pl.)", " "),
                ("Garumna", "the Garonne (nom. sg.)", " "),
                ("flumen", "river (nom. sg. neut.)", ", "),
                ("a", "from (+ abl.)", " "),
                ("Belgis", "the Belgae (abl. pl.)", " "),
                ("Matrona", "the Marne (nom. sg.)", " "),
                ("et", "and", " "),
                ("Sequana", "the Seine (nom. sg.)", " "),
                ("dividit", "divides (3rd sg. pres.)", "."),
            ]),
        ],
        "words": [
            ["hī (nom. pl. of hic)", "these"],
            ["īnstitūtum, -ī (n.)", "custom, institution, practice"],
            ["lēx, lēgis (f.)", "law"],
            ["inter sē", "from one another, among themselves"],
            ["differō, differre", "to differ"],
            ["ā / ab (+ abl.)", "from, away from"],
            ["flūmen, flūminis (n.)", "river"],
            ["dīvidō, -ere, dīvīsī", "to divide, separate"],
        ],
        "chartExtra": [
            {
                "value": "abl_respect_3decl",
                "label": "Ablative of Specification (1st, 2nd & 3rd Decl.)",
                "columns": ["Form in Caesar", "Declension & Number", "Meaning"],
                "rows": [
                    ["linguā", "1st decl. abl. sg.", "in language"],
                    ["īnstitūtīs", "2nd decl. abl. pl.", "in institutions / customs"],
                    ["lēgibus", "3rd decl. abl. pl.", "in laws"],
                ],
                "note": "One single Caesar sentence displays the ablative endings of all three major Latin declensions (-ā, -īs, -ibus)!",
            }
        ],
        "rules": [
            {
                "title": "Three Ablatives of Specification (lingua, institutis, legibus)",
                "rule": "Latin uses the bare ablative to specify “in respect to what”: these all differ “in language, in customs, in laws” (Allen & Greenough §418).",
            },
            {
                "title": "Reciprocal Idiom: inter se",
                "rule": "inter sē (literally “between themselves”) is standard Latin for “from one another / with each other.”",
            },
            {
                "title": "Compound Subject with Singular Verb (Matrona et Sequana dividit)",
                "rule": "Caesar treats the Marne and Seine together as one geographic boundary, so he uses the singular verb dīvidit (“divides”).",
            },
        ],
        "practiceTitle": "B.G. I.1.2",
        "practice": [
            choose("c3_1", "Exercise 1.1", "Hi omnes lingua, institutis, legibus inter se differunt.", [
                "All these differ from one another in language, customs, and laws.",
                "All these inhabit the same region of Gaul.",
                "The rivers divide these peoples from one another.",
                "These are the bravest of all the Gauls.",
            ], "All these differ from one another in language, customs, and laws."),
            choose("c3_2", "Exercise 1.2", "Gallos ab Aquitanis Garumna flumen dividit.", [
                "The river Garonne separates the Gauls from the Aquitani.",
                "The Gauls dwell near the river Garonne.",
                "The Aquitani differ from the Gauls in laws.",
                "The Marne and Seine separate the Gauls from the Belgae.",
            ], "The river Garonne separates the Gauls from the Aquitani."),
            choose("c3_3", "Exercise 1.3", "A Belgis Matrona et Sequana dividit.", [
                "The Marne and the Seine separate them from the Belgae.",
                "The Belgae inhabit the Marne and the Seine.",
                "The Belgae differ from the Gauls in language.",
                "The Garonne separates the Belgae from the Aquitani.",
            ], "The Marne and the Seine separate them from the Belgae."),
            choose("c3_4", "Exercise 1.4", "Inter se differunt.", [
                "They differ from one another.",
                "They divide themselves.",
                "They wage war with one another.",
                "They inhabit among themselves.",
            ], "They differ from one another."),
            tiles("c3_5", "Exercise 2.1", "All these differ from one another in language.", ["Hi", "omnes", "lingua", "inter", "se", "differunt"], [
                [["Hi", "omnes"], ["lingua"], ["inter", "se"], ["differunt"]],
            ]),
            tiles("c3_6", "Exercise 2.2", "The river Garonne separates the Gauls from the Aquitani.", ["Gallos", "ab", "Aquitanis", "Garumna", "flumen", "dividit"], [
                [["Gallos"], ["ab", "Aquitanis"], ["Garumna", "flumen"], ["dividit"]],
            ]),
        ],
    }

    # Lesson 4: B.G. 1.1.3 — Horum omnium fortissimi sunt Belgae
    lessons["4"] = {
        "id": "4",
        "title": "fortissimi sunt Belgae",
        "verses": "B.G. I.1.3",
        "passages": [
            tok("B.G. I.1.3", [
                ("Horum", "of these (gen. pl. masc.)", " "),
                ("omnium", "of all (gen. pl.)", " "),
                ("fortissimi", "the bravest (superlative nom. pl.)", " "),
                ("sunt", "are (3rd pl. pres.)", " "),
                ("Belgae", "the Belgae (nom. pl.)", ", "),
                ("propterea", "for this reason", " "),
                ("quod", "because", " "),
                ("a", "from (+ abl.)", " "),
                ("cultu", "the civilization (abl. sg. 4th decl.)", " "),
                ("atque", "and", " "),
                ("humanitate", "refinement (abl. sg. 3rd decl.)", " "),
                ("provinciae", "of the Province (gen. sg. fem.)", " "),
                ("longissime", "farthest (superlative adv.)", " "),
                ("absunt", "they are distant (3rd pl. pres.)", "."),
            ]),
        ],
        "words": [
            ["hōrum (gen. pl. of hic)", "of these"],
            ["fortis, forte", "brave, strong (fortissimus = bravest)"],
            ["proptereā quod", "because, for the reason that"],
            ["cultus, -ūs (m., 4th decl.)", "civilization, way of life"],
            ["atque", "and, and also"],
            ["hūmānitās, -tātis (f.)", "refinement, culture"],
            ["prōvincia, -ae (f.)", "the Province (Roman Southern Gaul)"],
            ["longissimē", "farthest, most distantly"],
            ["absum, abesse", "to be away, be distant"],
        ],
        "chartExtra": [
            {
                "value": "superlatives",
                "label": "Superlative Adjectives & Adverbs (-issimus / -issimē)",
                "columns": ["Positive", "Superlative", "Meaning"],
                "rows": [
                    ["fortis (brave)", "fort-issimus, -a, -um", "bravest, very brave"],
                    ["longus (far, long)", "long-issimē (adv.)", "farthest, most distantly"],
                    ["proximus (nearest)", "proximus, -a, -um", "nearest, closest"],
                ],
                "note": "Add -issimus to the adjective stem for “-est / very”, and -issimē for the superlative adverb!",
            }
        ],
        "rules": [
            {
                "title": "Partitive Genitive with Superlative (Horum omnium fortissimi)",
                "rule": "Superlatives take the genitive of the whole group: hōrum omnium fortissimī = “the bravest of all these” (Allen & Greenough §346).",
            },
            {
                "title": "Compound Verb absum (ab + sum)",
                "rule": "absunt = ab (“away”) + sunt (“they are”) → “they are distant.” Notice how Latin prefixes attach cleanly to sum.",
            },
            {
                "title": "Fourth Declension Ablative in -u (a cultu)",
                "rule": "cultus, -ūs (“civilization”) is 4th declension, so its ablative singular ends in -ū (ā cultū atque hūmānitāte).",
            },
        ],
        "practiceTitle": "B.G. I.1.3",
        "practice": [
            choose("c4_1", "Exercise 1.1", "Horum omnium fortissimi sunt Belgae.", [
                "Of all these, the Belgae are the bravest.",
                "All these differ from the Belgae.",
                "The Belgae are nearest to the Province.",
                "The Belgae inhabit one part of Gaul.",
            ], "Of all these, the Belgae are the bravest."),
            choose("c4_2", "Exercise 1.2", "Propterea quod a cultu atque humanitate provinciae longissime absunt.", [
                "Because they are farthest from the civilization and refinement of the Province.",
                "Because they are nearest to the Germans across the Rhine.",
                "Because they wage war continually with the Province.",
                "Because they differ from the Province in language.",
            ], "Because they are farthest from the civilization and refinement of the Province."),
            choose("c4_3", "Exercise 1.3", "A provincia longissime absunt.", [
                "They are farthest distant from the Province.",
                "They are nearest to the Province.",
                "They come from the Province.",
                "The Province is divided from them.",
            ], "They are farthest distant from the Province."),
            tiles("c4_4", "Exercise 2.1", "Of all these, the Belgae are the bravest.", ["Horum", "omnium", "fortissimi", "sunt", "Belgae"], [
                [["Horum", "omnium"], ["fortissimi"], ["sunt"], ["Belgae"]],
            ]),
            tiles("c4_5", "Exercise 2.2", "They are farthest distant from the Province.", ["a", "provincia", "longissime", "absunt"], [
                [["a", "provincia"], ["longissime"], ["absunt"]],
            ]),
        ],
    }

    # Lesson 5: B.G. 1.1.3b — proximique sunt Germanis, qui trans Rhenum incolunt
    lessons["5"] = {
        "id": "5",
        "title": "cum quibus continenter bellum gerunt",
        "verses": "B.G. I.1.3b",
        "passages": [
            tok("B.G. I.1.3b", [
                ("proximique", "and nearest (-que = and)", " "),
                ("sunt", "they are", " "),
                ("Germanis", "to the Germans (dat. pl.)", ", "),
                ("qui", "who (nom. pl.)", " "),
                ("trans", "across (+ accusative)", " "),
                ("Rhenum", "the Rhine (acc. sg.)", " "),
                ("incolunt", "dwell (3rd pl. pres.)", ", "),
                ("quibuscum", "with whom (quibus + cum)", " "),
                ("continenter", "continually (adv.)", " "),
                ("bellum", "war (acc. sg. neut.)", " "),
                ("gerunt", "they wage (3rd pl. pres.)", "."),
            ]),
        ],
        "words": [
            ["proximus, -a, -um (+ dat.)", "nearest, closest to"],
            ["-que (enclitic)", "and (attached to the end of a word)"],
            ["Germānī, -ōrum (m. pl.)", "the Germans"],
            ["trāns (+ acc.)", "across, beyond"],
            ["Rhēnus, -ī (m.)", "the Rhine"],
            ["quibuscum", "with whom (abl. pl. + enclitic cum)"],
            ["continenter", "continually, without interruption"],
            ["bellum, -ī (n.)", "war"],
            ["gerō, gerere, gessī", "to wage, carry on (bellum gerere = wage war)"],
        ],
        "chartExtra": [
            {
                "value": "enclitics_caesar",
                "label": "Enclitics in Caesar (-que & -cum)",
                "columns": ["Form", "Breakdown", "Meaning"],
                "rows": [
                    ["proximīque", "proximī + -que", "and nearest"],
                    ["quibuscum", "quibus + cum", "with whom"],
                    ["mēcum / tēcum / sēcum", "mē/tē/sē + cum", "with me / thee / himself"],
                ],
                "note": "In Latin, -que (“and”) attaches to the word it joins, and cum (“with”) attaches to the end of personal & relative pronouns!",
            }
        ],
        "rules": [
            {
                "title": "Dative with proximus (proximique sunt Germanis)",
                "rule": "Adjectives of nearness take the dative: proximī Germānīs = “nearest to the Germans.”",
            },
            {
                "title": "Enclitics -que (“and”) and -cum (“with”)",
                "rule": "proximīque = et proximī (“and nearest”). With relative and personal pronouns, cum attaches to the end: quibuscum = cum quibus (“with whom”).",
            },
            {
                "title": "Idiom: bellum gerere (“to wage war”)",
                "rule": "Caesar’s single most frequent military phrase: bellum (acc. sg. neut.) + gerō (“carry on, wage”).",
            },
        ],
        "practiceTitle": "B.G. I.1.3b",
        "practice": [
            choose("c5_1", "Exercise 1.1", "Proximique sunt Germanis, qui trans Rhenum incolunt.", [
                "And they are nearest to the Germans, who dwell across the Rhine.",
                "And the Germans dwell in one part of Gaul.",
                "And the Rhine separates the Belgae from the Province.",
                "And the Germans are the bravest of all.",
            ], "And they are nearest to the Germans, who dwell across the Rhine."),
            choose("c5_2", "Exercise 1.2", "Quibuscum continenter bellum gerunt.", [
                "With whom they continually wage war.",
                "With whom they differ in language and laws.",
                "Across the Rhine they dwell continually.",
                "Who are nearest to the Germans.",
            ], "With whom they continually wage war."),
            choose("c5_3", "Exercise 1.3", "Qui trans Rhenum incolunt.", [
                "Who dwell across the Rhine.",
                "Who wage war across the Rhine.",
                "Who are separated by the Rhine.",
                "Who are called Germans.",
            ], "Who dwell across the Rhine."),
            tiles("c5_4", "Exercise 2.1", "And they are nearest to the Germans.", ["proximique", "sunt", "Germanis"], [
                [["proximique"], ["sunt"], ["Germanis"]],
            ]),
            tiles("c5_5", "Exercise 2.2", "Who dwell across the Rhine.", ["qui", "trans", "Rhenum", "incolunt"], [
                [["qui"], ["trans", "Rhenum"], ["incolunt"]],
            ]),
            tiles("c5_6", "Exercise 2.3", "With whom they continually wage war.", ["quibuscum", "continenter", "bellum", "gerunt"], [
                [["quibuscum"], ["continenter"], ["bellum", "gerunt"]],
            ]),
        ],
    }

    unit_map = [
        {"lesson": "I", "verses": "B.G. I.1.1", "about": "Gallia est omnis divisa in partes tres — 1st declension, no article, in + acc.", "status": "Ready"},
        {"lesson": "II", "verses": "B.G. I.1.1b", "about": "quarum unam incolunt Belgae — active (-nt) vs. passive (-ntur), ablative lingua", "status": "Ready"},
        {"lesson": "III", "verses": "B.G. I.1.2", "about": "inter se differunt — ablative of specification (-ā, -īs, -ibus), rivers dividing Gaul", "status": "Ready"},
        {"lesson": "IV", "verses": "B.G. I.1.3", "about": "fortissimi sunt Belgae — superlatives (-issimus), partitive genitive, absum", "status": "Ready"},
        {"lesson": "V", "verses": "B.G. I.1.3b", "about": "quibuscum bellum gerunt — dative with proximus, enclitics -que & -cum, bellum gerere", "status": "Ready"},
    ]

    data = {
        "version": 1,
        "lang": "latin",
        "langLabel": "Latin",
        "storageKey": "gc-wb-caesar-unit1",
        "title": "Reading Caesar · Harper & Burgess (1888)",
        "summary": "Prototype Lessons I–V covering Chapter 1 of Caesar’s De Bello Gallico.",
        "lessonSteps": 1,
        "eimiSteps": 0,
        "lessonQuiz": [],
        "eimiQuiz": [],
        "johnLessons": ["1", "2", "3", "4", "5"],
        "unitMap": unit_map,
        "standingCharts": [],
        "standingChartTables": {},
        "glossParse": {},
        "lessons": lessons,
        "eimi": None,
        "sources": {
            "text": "Modeled on William Rainey Harper & Isaac Bronson Burgess, An Inductive Latin Method (1888, public domain). Latin text from Perseus Digital Library (CC BY-SA 4.0).",
            "links": [
                {"title": "Harper & Burgess — An Inductive Latin Method (1888)", "href": "https://archive.org/details/aninductivelati01burggoog", "site": "Internet Archive"},
                {"title": "Perseus Digital Library — Caesar, De Bello Gallico", "href": "https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.02.0002", "site": "Perseus"},
            ],
        },
    }

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Wrote {OUT} ({os.path.getsize(OUT)} bytes): {len(lessons)} lessons, {sum(len(l['practice']) for l in lessons.values())} exercises.")


if __name__ == "__main__":
    build()
