#!/usr/bin/env python3
"""
Build workbook/data/didache_unit1.json — Reading the Didache (Lessons 1–8:
Chapters 1–9: The Two Ways, Baptism, the Lord's Prayer, and the Eucharist),
Early Christian / Apostolic Fathers Koine Greek.
"""
import json
import os

OUT = "/Users/babble/.gemini/antigravity/scratch/gallicantus-classics/workbook/data/didache_unit1.json"

PROPER = {"Δαυεὶδ", "Ἰησοῦ"}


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
    lessons = {}

    lessons["1"] = {
        "id": "1",
        "title": "Ὁδοὶ δύο εἰσί “There are two ways”",
        "verses": "Didache 1:1",
        "passages": [
            tok("Didache 1:1", [
                ("Ὁδοὶ", "ways (nom. pl. fem.!)", " "), ("δύο", "two", " "), ("εἰσί", "there are (3rd pl. of εἰμί)", ", "),
                ("μία", "one (fem. sg.)", " "), ("τῆς", "of the", " "), ("ζωῆς", "life (gen. sg.)", " "),
                ("καὶ", "and", " "), ("μία", "one (fem. sg.)", " "), ("τοῦ", "of the", " "),
                ("θανάτου", "death (gen. sg.)", ", "), ("διαφορὰ", "difference (nom. sg. fem.)", " "),
                ("δὲ", "and", " "), ("πολλὴ", "great / much (fem. sg.)", " "), ("μεταξὺ", "between (+ gen.)", " "),
                ("τῶν", "the", " "), ("δύο", "two", " "), ("ὁδῶν", "ways (gen. pl.)", "."),
            ]),
        ],
        "words": [
            ["ὁδός, -οῦ (ἡ)", "way, road, path (2nd decl. feminine!)"],
            ["εἰσί(ν)", "they are, there are (3rd pl. of εἰμί)"],
            ["εἷς, μία, ἕν", "one (μία = feminine)"],
            ["ζωή, -ῆς (ἡ)", "life"],
            ["θάνατος, -ου (ὁ)", "death"],
            ["διαφορά, -ᾶς (ἡ)", "difference"],
            ["πολύς, πολλή, πολύ", "much, great, many"],
            ["μεταξύ (+ gen.)", "between, among"],
        ],
        "chartExtra": [
            {
                "value": "hodos_fem2",
                "label": "Feminine Second Declension (ἡ ὁδός, “the way”)",
                "columns": ["Singular", "Plural"],
                "rows": [
                    ["Nom. ἡ ὁδός", "αἱ ὁδοί (Ὁδοὶ δύο)"],
                    ["Gen. τῆς ὁδοῦ", "τῶν ὁδῶν (τῶν δύο ὁδῶν)"],
                    ["Dat. τῇ ὁδῷ", "ταῖς ὁδοῖς"],
                    ["Acc. τὴν ὁδόν", "τὰς ὁδούς"],
                ],
                "note": "Although ὁδός has 2nd-declension (-ος) endings, its gender is FEMININE — so it takes ἡ, αἱ, μία, and αὕτη!",
            }
        ],
        "rules": [
            {
                "title": "Second-Declension Feminine Noun (ἡ ὁδός)",
                "rule": "Most -ος nouns are masculine, but ἡ ὁδός (“way”) is feminine — which is why the Didache uses feminine μία (“one [way]”) and αὕτη (“this [way]”).",
            },
            {
                "title": "The Genitive of Description (μία τῆς ζωῆς καὶ μία τοῦ θανάτου)",
                "rule": "“One of life and one of death” — the famous opening of the Jewish-Christian “Two Ways” catechism (echoing Deut 30:15 & Matt 7:13–14).",
            },
        ],
        "practiceTitle": "Didache 1:1",
        "practice": [
            choose("d1_1", "Exercise 1.1", "Ὁδοὶ δύο εἰσί, μία τῆς ζωῆς καὶ μία τοῦ θανάτου.", [
                "There are two ways, one of life and one of death.",
                "This is the way of life and truth.",
                "Flee from the way of death.",
                "There is no difference between the two ways.",
            ], "There are two ways, one of life and one of death."),
            choose("d1_2", "Exercise 1.2", "διαφορὰ δὲ πολλὴ μεταξὺ τῶν δύο ὁδῶν.", [
                "And there is a great difference between the two ways.",
                "And the way of life is this.",
                "And the two ways lead to life.",
                "And there are two commandments of the teaching.",
            ], "And there is a great difference between the two ways."),
            tiles("d1_3", "Exercise 2.1", "There are two ways.", ["Ὁδοὶ", "δύο", "εἰσί"], [
                [["Ὁδοὶ", "δύο"], ["εἰσί"]],
            ]),
            tiles("d1_4", "Exercise 2.2", "One of life and one of death.", ["μία", "τῆς", "ζωῆς", "καὶ", "μία", "τοῦ", "θανάτου"], [
                [["μία", "τῆς", "ζωῆς"], ["καὶ"], ["μία", "τοῦ", "θανάτου"]],
            ]),
        ],
    }

    lessons["2"] = {
        "id": "2",
        "title": "ἀγαπήσεις τὸν θεόν (The Way of Life)",
        "verses": "Didache 1:2",
        "passages": [
            tok("Didache 1:2", [
                ("Ἡ", "the", " "), ("μὲν", "on one hand", " "), ("οὖν", "therefore", " "),
                ("ὁδὸς", "way", " "), ("τῆς", "of the", " "), ("ζωῆς", "life", " "), ("ἐστιν", "is", " "),
                ("αὕτη", "this (fem. sg.)", ": "), ("πρῶτον", "first", " "), ("ἀγαπήσεις", "you shall love (2nd sg. fut.)", " "),
                ("τὸν", "the", " "), ("θεὸν", "God (acc.)", " "), ("τὸν", "the [one]", " "),
                ("ποιήσαντά", "having made (aor. part. acc.)", " "), ("σε", "you (acc.)", ", "),
                ("δεύτερον", "second", " "), ("τὸν", "the", " "), ("πλησίον", "neighbor (adv. as noun)", " "),
                ("σου", "of you, your", " "), ("ὡς", "as", " "), ("σεαυτόν", "yourself (acc. refl.)", "· "),
                ("πάντα", "all things", " "), ("δὲ", "and", " "), ("ὅσα", "as many as", " "), ("ἐὰν", "ever (+ subj.)", " "),
                ("θελήσῃς", "you may wish (aor. subj.)", " "), ("μὴ", "not", " "), ("γίνεσθαί", "to happen (pres. inf.)", " "),
                ("σοι", "to you (dat.)", ", "), ("καὶ", "also", " "), ("σὺ", "you", " "), ("ἄλλῳ", "to another (dat.)", " "),
                ("μὴ", "do not", " "), ("ποίει", "do! (pres. imp.)", "."),
            ]),
        ],
        "words": [
            ["πρῶτον / δεύτερον", "first / second"],
            ["ἀγαπάω (ἀγαπήσεις)", "to love (ἀγαπήσεις = you shall love)"],
            ["ποιέω (ποιήσαντα / ποίει)", "to make, do"],
            ["ὁ πλησίον", "neighbor (lit. “the one near”)"],
            ["σεαυτόν", "yourself (reflexive pronoun)"],
            ["ὅσος, -η, -ον", "as many as, whatever"],
            ["θέλω (θελήσῃς)", "to wish, will"],
            ["ἄλλος, -η, -ο", "other, another"],
        ],
        "chartExtra": [
            {
                "value": "imperatival_future",
                "label": "The Biblical “Commanding Future” (2nd sg. -σεις)",
                "columns": ["Form in Didache 1–2", "Meaning"],
                "rows": [
                    ["ἀγαπήσεις (ἀγαπάω)", "you shall love!"],
                    ["οὐ φονεύσεις (φονεύω)", "you shall not murder!"],
                    ["οὐ κλέψεις (κλέπτω)", "you shall not steal!"],
                    ["τιμήσεις (τιμάω)", "you shall honor!"],
                ],
                "note": "Borrowed from the Septuagint’s translation of the Hebrew Commandments: 2nd sg. future indicative expresses solemn moral law.",
            }
        ],
        "rules": [
            {
                "title": "Commanding Future (ἀγαπήσεις τὸν θεόν)",
                "rule": "Just like the Septuagint and Gospels, the Didache uses the 2nd sg. future (-σεις) for commandments: “First, you shall love God who made you.”",
            },
            {
                "title": "Substantive Aorist Participle (τὸν ποιήσαντά σε)",
                "rule": "Article + participle = “the one who …”: τὸν θεὸν τὸν ποιήσαντά σε = “God, the one who made you.”",
            },
            {
                "title": "Present Imperative Prohibition (μὴ ποίει)",
                "rule": "μή + present imperative forbids a general habit: καὶ σὺ ἄλλῳ μὴ ποίει (“do not do to another either” — the Golden Rule in negative form!).",
            },
        ],
        "practiceTitle": "Didache 1:2",
        "practice": [
            choose("d2_1", "Exercise 1.1", "πρῶτον ἀγαπήσεις τὸν θεὸν τὸν ποιήσαντά σε.", [
                "First, you shall love God who made you.",
                "Second, love your neighbor as yourself.",
                "This is the way of life.",
                "Honor the Lord day and night.",
            ], "First, you shall love God who made you."),
            choose("d2_2", "Exercise 1.2", "δεύτερον τὸν πλησίον σου ὡς σεαυτόν.", [
                "Second, your neighbor as yourself.",
                "And do not do to another.",
                "First, love God who made you.",
                "Flee from every evil thing.",
            ], "Second, your neighbor as yourself."),
            tiles("d2_3", "Exercise 2.1", "The way of life is this.", ["ἡ", "ὁδὸς", "τῆς", "ζωῆς", "ἐστιν", "αὕτη"], [
                [["ἡ", "ὁδὸς", "τῆς", "ζωῆς"], ["ἐστιν"], ["αὕτη"]],
            ]),
            tiles("d2_4", "Exercise 2.2", "You shall love God.", ["ἀγαπήσεις", "τὸν", "θεὸν"], [
                [["ἀγαπήσεις"], ["τὸν", "θεὸν"]],
            ]),
        ],
    }

    lessons["3"] = {
        "id": "3",
        "title": "Δευτέρα ἐντολὴ τῆς διδαχῆς",
        "verses": "Didache 2:1–2",
        "passages": [
            tok("Didache 2:1–2", [
                ("Δευτέρα", "second (fem. sg.)", " "), ("δὲ", "and", " "), ("ἐντολὴ", "commandment (nom. sg.)", " "),
                ("τῆς", "of the", " "), ("διδαχῆς", "teaching / Didache (gen. sg.)", ": "),
                ("οὐ", "not", " "), ("φονεύσεις", "you shall murder (fut.)", ", "),
                ("οὐ", "not", " "), ("μοιχεύσεις", "you shall commit adultery (fut.)", ", "),
                ("οὐ", "not", " "), ("πορνεύσεις", "you shall commit fornication (fut.)", ", "),
                ("οὐ", "not", " "), ("κλέψεις", "you shall steal (fut.)", ", "),
                ("οὐ", "not", " "), ("φονεύσεις", "you shall kill", " "), ("τέκνον", "a child (acc. sg. neut.)", " "),
                ("ἐν", "in", " "), ("φθορᾷ", "corruption / abortion (dat. sg.)", ", "),
                ("οὐκ", "not", " "), ("ἐπιθυμήσεις", "you shall covet (fut.)", " "), ("τὰ", "the things", " "),
                ("τοῦ", "of your", " "), ("πλησίον", "neighbor", "."),
            ]),
        ],
        "words": [
            ["ἐντολή, -ῆς (ἡ)", "commandment, precept"],
            ["διδαχή, -ῆς (ἡ)", "teaching, instruction (the book’s title!)"],
            ["φονεύω", "to murder, kill"],
            ["μοιχεύω", "to commit adultery"],
            ["κλέπτω (κλέψεις)", "to steal"],
            ["τέκνον, -ου (τό)", "child"],
            ["ἐπιθυμέω", "to desire, covet"],
        ],
        "chartExtra": [
            {
                "value": "future_sigma",
                "label": "Future Tense Stem Changes Before -σ-",
                "columns": ["Present", "Future (2nd sg.)", "Rule"],
                "rows": [
                    ["φονεύ-ω", "φονεύ-σεις", "regular: add -σ-"],
                    ["κλέπτ-ω", "κλέψεις (πτ + σ → ψ)", "labial + σ = ψ"],
                    ["ἐπιθυμέ-ω", "ἐπιθυμή-σεις", "contract ε lengthens to η"],
                ],
                "note": "One tiny verse teaches all three Greek future-tense stem rules!",
            }
        ],
        "rules": [
            {
                "title": "Why It’s Called “The Didache” (διδαχή)",
                "rule": "διδαχή simply means “teaching” — the full ancient title is Διδαχὴ κυρίου διὰ τῶν δώδεκα ἀποστόλων (“The Teaching of the Lord through the Twelve Apostles”).",
            },
            {
                "title": "οὐ vs. οὐκ Before a Vowel",
                "rule": "οὐ φονεύσεις (before a consonant), οὐκ ἐπιθυμήσεις (adds -κ before a smooth-breathing vowel!).",
            },
        ],
        "practiceTitle": "Didache 2:1–2",
        "practice": [
            choose("d3_1", "Exercise 1.1", "Δευτέρα δὲ ἐντολὴ τῆς διδαχῆς.", [
                "And the second commandment of the teaching.",
                "This is the way of life.",
                "First, you shall love God.",
                "Do not stray from this teaching.",
            ], "And the second commandment of the teaching."),
            choose("d3_2", "Exercise 1.2", "οὐ φονεύσεις, οὐ μοιχεύσεις, οὐ κλέψεις.", [
                "You shall not murder, you shall not commit adultery, you shall not steal.",
                "You shall love God and your neighbor.",
                "You shall not covet your neighbor’s goods.",
                "Flee from every evil thing.",
            ], "You shall not murder, you shall not commit adultery, you shall not steal."),
            tiles("d3_3", "Exercise 2.1", "You shall not murder, you shall not steal.", ["οὐ", "φονεύσεις", "οὐ", "κλέψεις"], [
                [["οὐ", "φονεύσεις"], ["οὐ", "κλέψεις"]],
            ]),
        ],
    }

    lessons["4"] = {
        "id": "4",
        "title": "Τέκνον μου, φεῦγε ἀπὸ παντὸς πονηροῦ",
        "verses": "Didache 3:1–2",
        "passages": [
            tok("Didache 3:1–2", [
                ("Τέκνον", "child (voc. sg. neut.)", " "), ("μου", "my (gen.)", ", "),
                ("φεῦγε", "flee! (pres. imp. sg.)", " "), ("ἀπὸ", "from (+ gen.)", " "),
                ("παντὸς", "every (gen. sg. neut.)", " "), ("πονηροῦ", "evil [thing] (gen. sg.)", " "),
                ("καὶ", "and", " "), ("ἀπὸ", "from", " "), ("παντὸς", "every", " "), ("ὁμοίου", "like [thing]", " "),
                ("αὐτοῦ", "of it", ". "), ("μὴ", "do not", " "), ("γίνου", "become! (pres. mid. imp.)", " "),
                ("ὀργίλος", "prone to anger (nom. sg.)", ", "), ("ὁδηγεῖ", "leads (3rd sg. pres.)", " "),
                ("γὰρ", "for (postpositive)", " "), ("ἡ", "the", " "), ("ὀργὴ", "anger (nom. sg.)", " "),
                ("πρὸς", "to / toward (+ acc.)", " "), ("τὸν", "the", " "), ("φόνον", "murder (acc. sg.)", "."),
            ]),
        ],
        "words": [
            ["φεύγω (φεῦγε)", "to flee, run away from"],
            ["πονηρός, -ά, -όν", "evil, wicked"],
            ["ὅμοιος, -α, -ον", "like, similar to"],
            ["ὀργίλος, -η, -ον", "prone to anger, hot-tempered"],
            ["ὁδηγέω", "to lead, guide (lit. lead on a way)"],
            ["ὀργή, -ῆς (ἡ)", "anger, wrath"],
            ["φόνος, -ου (ὁ)", "murder, slaughter"],
        ],
        "chartExtra": [
            {
                "value": "imp_act_mid",
                "label": "Present Imperative: Active (-ε) vs. Middle (-ου)",
                "columns": ["Form in Didache 3", "Voice & Meaning"],
                "rows": [
                    ["φεῦγ-ε (φεύγω)", "Active — flee!"],
                    ["μὴ γίν-ου (γίνομαι)", "Middle/Deponent — do not become!"],
                ],
                "note": "In Koine Greek, active 2nd sg. present imperative ends in -ε; middle/deponent ends in -ου (just like ἔρχου “come!” in John 1:46).",
            }
        ],
        "rules": [
            {
                "title": "Postpositive γάρ (“for”)",
                "rule": "γάρ never stands first in a Greek clause — it sits in second place: ὁδηγεῖ γὰρ ἡ ὀργὴ πρὸς τὸν φόνον (“for anger leads to murder”).",
            },
            {
                "title": "Word-Building: ὁδηγέω (ὁδός + ἄγω)",
                "rule": "Notice how Didache connects back to Chapter 1’s ὁδός (“way”): ὁδηγέω = “lead along a way.”",
            },
        ],
        "practiceTitle": "Didache 3:1–2",
        "practice": [
            choose("d4_1", "Exercise 1.1", "Τέκνον μου, φεῦγε ἀπὸ παντὸς πονηροῦ.", [
                "My child, flee from every evil thing.",
                "My child, remember the one who speaks the word of God.",
                "Do not become prone to anger.",
                "For anger leads to murder.",
            ], "My child, flee from every evil thing."),
            choose("d4_2", "Exercise 1.2", "μὴ γίνου ὀργίλος, ὁδηγεῖ γὰρ ἡ ὀργὴ πρὸς τὸν φόνον.", [
                "Do not become prone to anger, for anger leads to murder.",
                "Do not murder, for murder is evil.",
                "Flee from every evil thing and everything like it.",
                "Seek daily the faces of the saints.",
            ], "Do not become prone to anger, for anger leads to murder."),
            tiles("d4_3", "Exercise 2.1", "My child, flee from every evil thing.", ["Τέκνον", "μου", "φεῦγε", "ἀπὸ", "παντὸς", "πονηροῦ"], [
                [["Τέκνον", "μου"], ["φεῦγε"], ["ἀπὸ", "παντὸς", "πονηροῦ"]],
            ]),
            tiles("d4_4", "Exercise 2.2", "For anger leads to murder.", ["ὁδηγεῖ", "γὰρ", "ἡ", "ὀργὴ", "πρὸς", "τὸν", "φόνον"], [
                [["ὁδηγεῖ", "γὰρ"], ["ἡ", "ὀργὴ"], ["πρὸς", "τὸν", "φόνον"]],
            ]),
        ],
    }

    lessons["5"] = {
        "id": "5",
        "title": "τοῦ λαλοῦντος τὸν λόγον τοῦ θεοῦ",
        "verses": "Didache 4:1–2",
        "passages": [
            tok("Didache 4:1–2", [
                ("Τέκνον", "child", " "), ("μου", "my", ", "), ("τοῦ", "the [one] (gen. sg.)", " "),
                ("λαλοῦντός", "speaking (pres. part. gen.)", " "), ("σοι", "to you (dat.)", " "),
                ("τὸν", "the", " "), ("λόγον", "word (acc.)", " "), ("τοῦ", "of", " "), ("θεοῦ", "God (gen.)", " "),
                ("μνησθήσῃ", "you shall remember (2nd sg. fut. pass. + gen.)", " "),
                ("νυκτὸς", "by night (gen. of time)", " "), ("καὶ", "and", " "), ("ἡμέρας", "by day (gen. of time)", ", "),
                ("τιμήσεις", "you shall honor (fut.)", " "), ("δὲ", "and", " "), ("αὐτὸν", "him", " "),
                ("ὡς", "as", " "), ("κύριον", "the Lord (acc.)", "."),
            ]),
        ],
        "words": [
            ["λαλέω (λαλοῦντος)", "to speak, talk"],
            ["μιμνῄσκομαι (μνησθήσῃ + gen.)", "to remember"],
            ["νύξ, νυκτός (ἡ)", "night (νυκτός = by night)"],
            ["ἡμέρα, -ας (ἡ)", "day (ἡμέρας = by day)"],
            ["τιμάω (τιμήσεις)", "to honor, value"],
            ["κύριος, -ου (ὁ)", "Lord, master"],
        ],
        "chartExtra": [
            {
                "value": "gen_time",
                "label": "Genitive of Time Within Which (νυκτὸς καὶ ἡμέρας)",
                "columns": ["Case", "Time Meaning", "Example"],
                "rows": [
                    ["Genitive", "time within which / by …", "νυκτὸς καὶ ἡμέρας (by night and by day)"],
                    ["Dative", "point of time (on / at)", "δευτέρᾳ σαββάτων (on Monday, Did. 8:1)"],
                    ["Accusative", "duration of time (for)", "καθʼ ἡμέραν (daily, Did. 4:2)"],
                ],
                "note": "Exact Greek counterpart to Latin’s Ablative of Time When vs. Accusative of Duration!",
            }
        ],
        "rules": [
            {
                "title": "Verbs of Remembering Take the Genitive (μνησθήσῃ)",
                "rule": "τοῦ λαλοῦντός σοι … μνησθήσῃ = “you shall remember the one who speaks to you.”",
            },
            {
                "title": "Genitive of Time (νυκτὸς καὶ ἡμέρας)",
                "rule": "Bare genitive νυκτὸς καὶ ἡμέρας means “by night and by day.”",
            },
        ],
        "practiceTitle": "Didache 4:1–2",
        "practice": [
            choose("d5_1", "Exercise 1.1", "τοῦ λαλοῦντός σοι τὸν λόγον τοῦ θεοῦ μνησθήσῃ νυκτὸς καὶ ἡμέρας.", [
                "You shall remember night and day the one who speaks to you the word of God.",
                "Honor the Lord who made heaven and earth.",
                "Seek daily the faces of the saints.",
                "Do not stray from the word of God.",
            ], "You shall remember night and day the one who speaks to you the word of God."),
            choose("d5_2", "Exercise 1.2", "τιμήσεις δὲ αὐτὸν ὡς κύριον.", [
                "And you shall honor him as the Lord.",
                "And you shall love him as yourself.",
                "And remember him night and day.",
                "For where the lordship is spoken, there is the Lord.",
            ], "And you shall honor him as the Lord."),
            tiles("d5_3", "Exercise 2.1", "And you shall honor him as the Lord.", ["τιμήσεις", "δὲ", "αὐτὸν", "ὡς", "κύριον"], [
                [["τιμήσεις", "δὲ"], ["αὐτὸν"], ["ὡς", "κύριον"]],
            ]),
        ],
    }

    lessons["6"] = {
        "id": "6",
        "title": "ὅλον τὸν ζυγὸν τοῦ κυρίου",
        "verses": "Didache 6:1–2",
        "passages": [
            tok("Didache 6:1–2", [
                ("Ὅρα", "see to it! (pres. imp.)", ", "), ("μή", "lest / that not (+ subj.)", " "),
                ("τίς", "anyone (indef. pron.)", " "), ("σε", "you", " "), ("πλανήσῃ", "lead astray (aor. subj.)", " "),
                ("ἀπὸ", "from", " "), ("ταύτης", "this (gen. sg. fem.)", " "), ("τῆς", "the", " "),
                ("ὁδοῦ", "way", " "), ("τῆς", "of the", " "), ("διδαχῆς", "teaching", ". "),
                ("εἰ", "if", " "), ("μὲν", "on one hand", " "), ("γὰρ", "for", " "),
                ("δύνασαι", "you are able (2nd sg. pres.)", " "), ("βαστάσαι", "to bear (aor. inf.)", " "),
                ("ὅλον", "the whole", " "), ("τὸν", "the", " "), ("ζυγὸν", "yoke (acc.)", " "),
                ("τοῦ", "of the", " "), ("κυρίου", "Lord", ", "), ("τέλειος", "perfect / complete", " "),
                ("ἔσῃ", "you will be (2nd sg. fut. of εἰμί)", "· "), ("εἰ", "if", " "), ("δʼ", "but", " "),
                ("οὐ", "not", " "), ("δύνασαι", "you are able", ", "), ("ὃ", "what", " "),
                ("δύνῃ", "you can", ", "), ("τοῦτο", "this", " "), ("ποίει", "do!", "."),
            ]),
        ],
        "words": [
            ["ὁράω (ὅρα)", "to see, beware, see to it"],
            ["πλανάω (πλανήσῃ)", "to lead astray, deceive (cf. English “planet”)"],
            ["δύναμαι (δύνασαι)", "to be able, can"],
            ["βαστάζω (βαστάσαι)", "to bear, carry"],
            ["ὅλος, -η, -ον", "whole, entire"],
            ["ζυγός, -οῦ (ὁ)", "yoke"],
            ["τέλειος, -α, -ον", "perfect, complete, mature"],
        ],
        "chartExtra": [
            {
                "value": "future_eimi",
                "label": "Future of εἰμί (“will be”)",
                "columns": ["Singular", "Plural"],
                "rows": [
                    ["ἔσομαι — I will be", "ἐσόμεθα — we will be"],
                    ["ἔσῃ — you will be (Did. 6:2)", "ἔσεσθε — you (pl.) will be"],
                    ["ἔσται — he/she/it will be", "ἔσονται — they will be"],
                ],
                "note": "Notice εἰμί takes middle-voice endings in the future (ἔσομαι, ἔσῃ, ἔσται)!",
            }
        ],
        "rules": [
            {
                "title": "Warning Clause: Ὅρα, μή + Aorist Subjunctive",
                "rule": "Ὅρα, μή τίς σε πλανήσῃ = “See that no one leads you astray” (exact same idiom as Matt 24:4, Βλέπετε μή τις ὑμᾶς πλανήσῃ!).",
            },
            {
                "title": "Pastoral Realism (ὃ δύνῃ, τοῦτο ποίει)",
                "rule": "“If you can bear the whole yoke of the Lord, you will be perfect; but if you cannot, do what you can.”",
            },
        ],
        "practiceTitle": "Didache 6:1–2",
        "practice": [
            choose("d6_1", "Exercise 1.1", "Ὅρα, μή τίς σε πλανήσῃ ἀπὸ ταύτης τῆς ὁδοῦ τῆς διδαχῆς.", [
                "See that no one leads you astray from this way of the teaching.",
                "Flee from every evil thing and everything like it.",
                "This is the second commandment of the teaching.",
                "Remember the one who teaches you.",
            ], "See that no one leads you astray from this way of the teaching."),
            choose("d6_2", "Exercise 1.2", "εἰ μὲν γὰρ δύνασαι βαστάσαι ὅλον τὸν ζυγὸν τοῦ κυρίου, τέλειος ἔσῃ.", [
                "For if you are able to bear the whole yoke of the Lord, you will be perfect.",
                "If you are not able, do what you can.",
                "Bear one another’s burdens in the Lord.",
                "The yoke of the Lord is easy and light.",
            ], "For if you are able to bear the whole yoke of the Lord, you will be perfect."),
            tiles("d6_3", "Exercise 2.1", "Do what you can.", ["ὃ", "δύνῃ", "τοῦτο", "ποίει"], [
                [["ὃ", "δύνῃ"], ["τοῦτο", "ποίει"]],
            ]),
        ],
    }

    lessons["7"] = {
        "id": "7",
        "title": "Βάπτισμα & Πάτερ ἡμῶν",
        "verses": "Didache 7:1 & 8:2",
        "passages": [
            tok("Didache 7:1", [
                ("Περὶ", "concerning (+ gen.)", " "), ("δὲ", "now", " "), ("τοῦ", "the", " "),
                ("βαπτίσματος", "baptism (gen. sg.)", ", "), ("οὕτω", "thus / in this way", " "),
                ("βαπτίσατε", "baptize! (aor. pl. imp.)", "· "), ("βαπτίσατε", "baptize!", " "),
                ("εἰς", "into", " "), ("τὸ", "the", " "), ("ὄνομα", "name", " "), ("τοῦ", "of the", " "),
                ("πατρὸς", "Father", " "), ("καὶ", "and", " "), ("τοῦ", "of the", " "), ("υἱοῦ", "Son", " "),
                ("καὶ", "and", " "), ("τοῦ", "of the", " "), ("ἁγίου", "Holy", " "), ("πνεύματος", "Spirit", " "),
                ("ἐν", "in", " "), ("ὕδατι", "water (dat. sg.)", " "), ("ζῶντι", "living / running (pres. part. dat.)", "."),
            ]),
            tok("Didache 8:2", [
                ("Πάτερ", "Father (voc. sg.)", " "), ("ἡμῶν", "our", " "), ("ὁ", "the [one]", " "),
                ("ἐν", "in", " "), ("τῷ", "the", " "), ("οὐρανῷ", "heaven (dat. sg.)", ", "),
                ("ἁγιασθήτω", "hallowed be! (3rd sg. aor. pass. imp.)", " "), ("τὸ", "the", " "),
                ("ὄνομά", "name", " "), ("σου", "of you, your", ", "), ("ἐλθέτω", "let come! (3rd sg. aor. imp.)", " "),
                ("ἡ", "the", " "), ("βασιλεία", "kingdom", " "), ("σου", "your", "."),
            ]),
        ],
        "words": [
            ["περί (+ gen.)", "concerning, about"],
            ["βάπτισμα, -ατος (τό)", "baptism"],
            ["βαπτίζω (βαπτίσατε)", "to baptize"],
            ["ὕδωρ, ὕδατος (τό)", "water (ἐν ὕδατι ζῶντι = in living/running water)"],
            ["οὐρανός, -οῦ (ὁ)", "heaven, sky"],
            ["ἁγιάζω (ἁγιασθήτω)", "to make holy, hallow"],
            ["βασιλεία, -ας (ἡ)", "kingdom, reign"],
        ],
        "chartExtra": [
            {
                "value": "imp_3rd_sg",
                "label": "3rd-Person Imperatives (“Let it be …”)",
                "columns": ["Form in Didache 8:2", "Voice & Meaning"],
                "rows": [
                    ["ἁγιασ-θήτω (ἁγιάζω)", "Aor. Passive — let [your name] be hallowed!"],
                    ["ἐλθ-έτω (ἔρχομαι)", "2nd Aor. Active — let [your kingdom] come!"],
                    ["γενη-θήτω (γίνομαι)", "Aor. Passive — let [your will] be done!"],
                ],
                "note": "Spot -τω / -θήτω at the end of a verb — that’s Greek’s 3rd-person imperative (“let X happen / be done”)!",
            }
        ],
        "rules": [
            {
                "title": "“Living Water” (ἐν ὕδατι ζῶντι)",
                "rule": "In ancient Greek and Hebrew, ὕδωρ ζῶν (“living water”) means fresh, flowing water (a stream or spring) as opposed to standing cistern water.",
            },
            {
                "title": "The Lord’s Prayer in the Didache (Did. 8:2)",
                "rule": "The Didache preserves one of the earliest witnesses to the Lord’s Prayer outside the Gospels, using 3rd-person imperatives in -τω / -θήτω (ἁγιασθήτω, ἐλθέτω).",
            },
        ],
        "practiceTitle": "Didache 7:1 & 8:2",
        "practice": [
            choose("d7_1", "Exercise 1.1", "βαπτίσατε εἰς τὸ ὄνομα τοῦ πατρὸς καὶ τοῦ υἱοῦ καὶ τοῦ ἁγίου πνεύματος ἐν ὕδατι ζῶντι.", [
                "Baptize into the name of the Father and of the Son and of the Holy Spirit in living water.",
                "Do not fast with the hypocrites, but pray in this way.",
                "Concerning the Eucharist, give thanks in this way.",
                "If you do not have living water, baptize in other water.",
            ], "Baptize into the name of the Father and of the Son and of the Holy Spirit in living water."),
            choose("d7_2", "Exercise 1.2", "Πάτερ ἡμῶν ὁ ἐν τῷ οὐρανῷ, ἁγιασθήτω τὸ ὄνομά σου, ἐλθέτω ἡ βασιλεία σου.", [
                "Our Father who art in heaven, hallowed be thy name, thy kingdom come.",
                "We give thanks to thee, our Father, for the holy vine of David.",
                "Baptize into the name of the Father and the Son.",
                "To thee be the glory forever.",
            ], "Our Father who art in heaven, hallowed be thy name, thy kingdom come."),
            tiles("d7_3", "Exercise 2.1", "Hallowed be your name.", ["ἁγιασθήτω", "τὸ", "ὄνομά", "σου"], [
                [["ἁγιασθήτω"], ["τὸ", "ὄνομά", "σου"]],
            ]),
            tiles("d7_4", "Exercise 2.2", "Your kingdom come.", ["ἐλθέτω", "ἡ", "βασιλεία", "σου"], [
                [["ἐλθέτω"], ["ἡ", "βασιλεία", "σου"]],
            ]),
        ],
    }

    all_words = []
    seen = set()
    for n in range(1, 8):
        for pair in lessons[str(n)]["words"]:
            if pair[0] not in seen:
                seen.add(pair[0])
                all_words.append(pair)

    lessons["8"] = {
        "id": "8",
        "title": "Εὐχαριστοῦμέν σοι & Review",
        "verses": "Didache 9:1–2 · Review",
        "passages": [
            tok("Didache 9:1–2", [
                ("Περὶ", "concerning", " "), ("δὲ", "now", " "), ("τῆς", "the", " "),
                ("εὐχαριστίας", "Eucharist / thanksgiving (gen. sg.)", ", "), ("οὕτως", "thus", " "),
                ("εὐχαριστήσατε", "give thanks! (aor. pl. imp.)", "· "),
                ("Εὐχαριστοῦμέν", "we give thanks (1st pl. pres.)", " "), ("σοι", "to you (dat.)", ", "),
                ("πάτερ", "Father (voc.)", " "), ("ἡμῶν", "our", ", "), ("ὑπὲρ", "for, on behalf of (+ gen.)", " "),
                ("τῆς", "the", " "), ("ἁγίας", "holy", " "), ("ἀμπέλου", "vine (gen. sg.)", " "),
                ("Δαυεὶδ", "of David", " "), ("τοῦ", "the", " "), ("παιδός", "servant / child (gen.)", " "),
                ("σου", "your", ", "), ("ἧς", "which (gen.)", " "), ("ἐγνώρισας", "you made known (2nd sg. aor.)", " "),
                ("ἡμῖν", "to us (dat.)", " "), ("διὰ", "through (+ gen.)", " "), ("Ἰησοῦ", "Jesus", " "),
                ("τοῦ", "the", " "), ("παιδός", "servant / child", " "), ("σου", "your", "· "),
                ("σοὶ", "to you (dat.)", " "), ("ἡ", "the", " "), ("δόξα", "glory", " "),
                ("εἰς", "unto", " "), ("τοὺς", "the", " "), ("αἰῶνας", "ages / forever (acc. pl.)", "."),
            ]),
        ],
        "words": all_words + [
            ["εὐχαριστία, -ας (ἡ)", "thanksgiving, Eucharist"],
            ["εὐχαριστέω (+ dat.)", "to give thanks"],
            ["ὑπέρ (+ gen.)", "for, on behalf of"],
            ["ἄμπελος, -ου (ἡ)", "vine (another 2nd-decl. feminine!)"],
            ["γνωρίζω (ἐγνώρισας)", "to make known, reveal"],
            ["δόξα, -ης (ἡ)", "glory"],
            ["εἰς τοὺς αἰῶνας", "unto the ages, forever"],
        ],
        "chartExtra": [
            {
                "value": "didache_summary",
                "label": "Didache Ch. 1–9 Grammar Highlights",
                "columns": ["Pattern", "Example from the Didache"],
                "rows": [
                    ["2nd-decl. Feminine (-ος)", "ἡ ὁδός (way) · ἡ ἄμπελος (vine)"],
                    ["Commanding Future (-σεις)", "ἀγαπήσεις · οὐ φονεύσεις · οὐ κλέψεις"],
                    ["Imperatives (2nd & 3rd pers.)", "φεῦγε · μὴ γίνου · βαπτίσατε · ἁγιασθήτω"],
                    ["Doxology (verbless clause)", "σοὶ ἡ δόξα εἰς τοὺς αἰῶνας"],
                ],
                "note": "Continue reading Chapters 10–16 of the Didache in the main Classics Reader!",
            }
        ],
        "rules": [
            {
                "title": "Another Feminine 2nd-Declension Noun (τῆς ἁγίας ἀμπέλου)",
                "rule": "Just like ἡ ὁδός in Lesson 1, ἡ ἄμπελος (“vine”) has -ος endings but feminine gender — taking τῆς ἁγίας!",
            },
            {
                "title": "Doxology Without a Verb (σοὶ ἡ δόξα εἰς τοὺς αἰῶνας)",
                "rule": "Greek liturgical doxologies omit the verb “be”: “To you [be] the glory unto the ages (forever).”",
            },
        ],
        "practiceTitle": "Didache 9 & Review",
        "practice": [
            choose("d8_1", "Exercise 1.1", "Εὐχαριστοῦμέν σοι, πάτερ ἡμῶν, ὑπὲρ τῆς ἁγίας ἀμπέλου Δαυεὶδ τοῦ παιδός σου.", [
                "We give thanks to you, our Father, for the holy vine of David your servant.",
                "Our Father who art in heaven, hallowed be your name.",
                "Baptize into the name of the Father and the Son.",
                "There are two ways, one of life and one of death.",
            ], "We give thanks to you, our Father, for the holy vine of David your servant."),
            choose("d8_2", "Exercise 1.2", "σοὶ ἡ δόξα εἰς τοὺς αἰῶνας.", [
                "To you be the glory forever.",
                "Your kingdom come.",
                "Flee from every evil thing.",
                "You shall love God who made you.",
            ], "To you be the glory forever."),
            tiles("d8_3", "Exercise 2.1", "We give thanks to you, our Father.", ["Εὐχαριστοῦμέν", "σοι", "πάτερ", "ἡμῶν"], [
                [["Εὐχαριστοῦμέν", "σοι"], ["πάτερ", "ἡμῶν"]],
            ]),
            tiles("d8_4", "Exercise 2.2", "To you be the glory forever.", ["σοὶ", "ἡ", "δόξα", "εἰς", "τοὺς", "αἰῶνας"], [
                [["σοὶ"], ["ἡ", "δόξα"], ["εἰς", "τοὺς", "αἰῶνας"]],
            ]),
        ],
    }

    unit_map = [
        {"lesson": "I", "verses": "Didache 1:1", "about": "Ὁδοὶ δύο εἰσί — the Two Ways, feminine 2nd declension ἡ ὁδός", "status": "Ready"},
        {"lesson": "II", "verses": "Didache 1:2", "about": "ἀγαπήσεις τὸν θεόν — commanding future, Golden Rule, μὴ ποίει", "status": "Ready"},
        {"lesson": "III", "verses": "Didache 2:1–2", "about": "Δευτέρα ἐντολή — the Commandments in Koine future, οὐ / οὐκ", "status": "Ready"},
        {"lesson": "IV", "verses": "Didache 3:1–2", "about": "Τέκνον μου, φεῦγε — active vs. middle imperatives, postpositive γάρ", "status": "Ready"},
        {"lesson": "V", "verses": "Didache 4:1–2", "about": "νυκτὸς καὶ ἡμέρας — genitive of time, μνησθήσῃ + genitive", "status": "Ready"},
        {"lesson": "VI", "verses": "Didache 6:1–2", "about": "ὅλον τὸν ζυγὸν τοῦ κυρίου — warning μή + subjunctive, future of εἰμί", "status": "Ready"},
        {"lesson": "VII", "verses": "Didache 7:1 & 8:2", "about": "Baptism in living water & the Lord’s Prayer — 3rd-person imperatives (-θήτω)", "status": "Ready"},
        {"lesson": "VIII", "verses": "Didache 9:1–2", "about": "Εὐχαριστοῦμέν σοι — Eucharistic prayer, doxology & Review", "status": "Ready"},
    ]

    data = {
        "version": 1,
        "lang": "greek",
        "langLabel": "Greek",
        "storageKey": "gc-wb-didache-unit1",
        "title": "Reading the Didache · Early Christian Greek",
        "summary": "Lessons I–VIII covering Chapters 1–9 of the Didache (The Two Ways, Baptism, the Lord’s Prayer, and the Eucharist).",
        "lessonSteps": 1,
        "eimiSteps": 0,
        "lessonQuiz": [],
        "eimiQuiz": [],
        "johnLessons": [str(i) for i in range(1, 9)],
        "unitMap": unit_map,
        "standingCharts": [],
        "standingChartTables": {},
        "glossParse": {},
        "lessons": lessons,
        "eimi": None,
        "sources": {
            "text": "Early Christian Greek text from Open Greek and Latin / First1KGreek (CC BY-SA 4.0). Built as a bridge from New Testament Koine into the Apostolic Fathers.",
            "links": [
                {"title": "Open Greek and Latin — First1KGreek (Didache)", "href": "https://github.com/OpenGreekAndLatin/First1KGreek", "site": "GitHub"},
            ],
        },
    }

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    total_ex = sum(len(l["practice"]) for l in lessons.values())
    print(f"Wrote {OUT} ({os.path.getsize(OUT)} bytes): 8 lessons, {total_ex} exercises, {len(all_words)} vocab words.")


if __name__ == "__main__":
    main()
