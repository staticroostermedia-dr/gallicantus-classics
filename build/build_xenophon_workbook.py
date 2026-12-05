#!/usr/bin/env python3
"""
Build workbook/data/xenophon_unit1.json — Reading Xenophon (Lessons 1–10:
Anabasis Book I, Chapter 1), modeled on William Rainey Harper & William E. Waters,
An Inductive Greek Method (1888, public domain).
"""
import json
import os

OUT = "/Users/babble/.gemini/antigravity/scratch/gallicantus-classics/workbook/data/xenophon_unit1.json"

PROPER = {
    "Δαρείου", "Δαρεῖος", "Παρυσάτιδος", "Παρύσατις", "Ἀρταξέρξης", "Ἀρταξέρξην",
    "Κῦρος", "Κῦρον", "Κύρῳ", "Τισσαφέρνης", "Τισσαφέρνην", "Τισσαφέρνει",
    "Ἑλληνικὴν", "Μιλήτῳ", "Μίλητον", "Κλέαρχος", "Λακεδαιμόνιος",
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
    lessons = {}

    lessons["1"] = {
        "id": "1",
        "title": "γίγνονται παῖδες δύο",
        "verses": "Anab. I.1.1a",
        "passages": [
            tok("Anab. I.1.1a", [
                ("Δαρείου", "of Darius (gen. sg.)", " "), ("καὶ", "and", " "), ("Παρυσάτιδος", "of Parysatis (gen. sg.)", " "),
                ("γίγνονται", "are born (3rd pl. hist. pres. dep.)", " "), ("παῖδες", "sons / children (nom. pl.)", " "),
                ("δύο", "two", ", "), ("πρεσβύτερος", "the elder (comp. adj.)", " "), ("μὲν", "on the one hand", " "),
                ("Ἀρταξέρξης", "Artaxerxes", ", "), ("νεώτερος", "the younger (comp. adj.)", " "),
                ("δὲ", "on the other hand / and", " "), ("Κῦρος", "Cyrus", "·"),
            ]),
        ],
        "words": [
            ["Δαρεῖος, -ου (ὁ)", "Darius (King of Persia)"],
            ["Παρύσατις, -ιδος (ἡ)", "Parysatis (Queen of Persia)"],
            ["γίγνομαι (Attic for γίνομαι)", "to be born, become (γίγνονται = are born)"],
            ["παῖς, παιδός (ὁ/ἡ)", "child, son, boy"],
            ["δύο", "two"],
            ["πρεσβύτερος, -α, -ον", "elder, older"],
            ["μὲν … δέ", "on the one hand … on the other (balance particles)"],
            ["νεώτερος, -α, -ον", "younger"],
            ["Κῦρος, -ου (ὁ)", "Cyrus"],
        ],
        "chartExtra": [
            {
                "value": "attic_comp",
                "label": "Comparatives in -τερος & Attic γίγνομαι",
                "columns": ["Positive", "Comparative (-τερος)"],
                "rows": [
                    ["πρέσβυς (old)", "πρεσβύ-τερος — older / elder"],
                    ["νέος (young)", "νεώ-τερος — younger"],
                ],
                "note": "Harper & Waters Lesson I. Notice Attic γίγνομαι keeps the second γ (later Koine in the NT simplifies it to γίνομαι).",
            }
        ],
        "rules": [
            {
                "title": "Historical Present (γίγνονται = “were born”)",
                "rule": "Xenophon opens his narrative vividly in the present tense: Δαρείου καὶ Παρυσάτιδος γίγνονται παῖδες δύο (“To Darius and Parysatis are born two sons”).",
            },
            {
                "title": "The Greek Balance Pair μέν … δέ",
                "rule": "μέν signals that a contrasting δέ is coming: πρεσβύτερος μὲν Ἀρταξέρξης, νεώτερος δὲ Κῦρος (“the elder Artaxerxes, the younger Cyrus”).",
            },
            {
                "title": "Genitive of Parentage (Δαρείου καὶ Παρυσάτιδος)",
                "rule": "Greek uses the bare genitive with γίγνομαι to state whose children someone is.",
            },
        ],
        "practiceTitle": "Anab. I.1.1a",
        "practice": [
            choose("x1_1", "Exercise 1.1", "Δαρείου καὶ Παρυσάτιδος γίγνονται παῖδες δύο.", [
                "To Darius and Parysatis are born two sons.",
                "Darius and Parysatis had two daughters.",
                "Darius sent for his two sons.",
                "Cyrus was the elder son of Darius.",
            ], "To Darius and Parysatis are born two sons."),
            choose("x1_2", "Exercise 1.2", "πρεσβύτερος μὲν Ἀρταξέρξης, νεώτερος δὲ Κῦρος.", [
                "The elder Artaxerxes, and the younger Cyrus.",
                "The younger Artaxerxes, and the elder Cyrus.",
                "Artaxerxes was king, and Cyrus was satrap.",
                "Both Artaxerxes and Cyrus were present.",
            ], "The elder Artaxerxes, and the younger Cyrus."),
            tiles("x1_3", "Exercise 2.1", "Two sons are born to Darius.", ["Δαρείου", "γίγνονται", "παῖδες", "δύο"], [
                [["Δαρείου"], ["γίγνονται"], ["παῖδες", "δύο"]],
            ]),
            tiles("x1_4", "Exercise 2.2", "The elder Artaxerxes, the younger Cyrus.", ["πρεσβύτερος", "μὲν", "Ἀρταξέρξης", "νεώτερος", "δὲ", "Κῦρος"], [
                [["πρεσβύτερος", "μὲν", "Ἀρταξέρξης"]],
                [["νεώτερος", "δὲ", "Κῦρος"]],
            ]),
        ],
    }

    lessons["2"] = {
        "id": "2",
        "title": "τὼ παῖδε ἀμφοτέρω (The Attic Dual)",
        "verses": "Anab. I.1.1b",
        "passages": [
            tok("Anab. I.1.1b", [
                ("ἐπεὶ", "when, since", " "), ("δὲ", "and, now", " "), ("ἠσθένει", "was sick (3rd sg. impf.)", " "),
                ("Δαρεῖος", "Darius", " "), ("καὶ", "and", " "), ("ὑπώπτευε", "suspected (3rd sg. impf.)", " "),
                ("τελευτὴν", "the end (acc. sg.)", " "), ("τοῦ", "of the", " "), ("βίου", "life (gen. sg.)", ", "),
                ("ἐβούλετο", "he wished (3rd sg. impf. dep.)", " "), ("τὼ", "the [two] (acc. dual!)", " "),
                ("παῖδε", "sons (acc. dual!)", " "), ("ἀμφοτέρω", "both (acc. dual!)", " "),
                ("παρεῖναι", "to be present (pres. inf.)", "."),
            ]),
        ],
        "words": [
            ["ἐπεί", "when, after, since"],
            ["ἀσθενέω", "to be weak, be sick (ἠσθένει = was sick)"],
            ["ὑποπτεύω", "to suspect, apprehend"],
            ["τελευτή, -ῆς (ἡ)", "end, death"],
            ["βίος, -ου (ὁ)", "life"],
            ["βούλομαι", "to wish, want (ἐβούλετο = wished)"],
            ["ἀμφότερος, -α, -ον", "both (ἀμφοτέρω = dual)"],
            ["πάρειμι (παρά + εἰμί)", "to be present (παρεῖναι = to be present)"],
        ],
        "chartExtra": [
            {
                "value": "attic_dual",
                "label": "The Attic Dual Number (Pairs of Two)",
                "columns": ["Singular", "Dual (Pair)", "Plural"],
                "rows": [
                    ["ὁ / τὸν παῖδα", "τὼ παῖδε (the two sons)", "οἱ / τοὺς παῖδας"],
                    ["ἀμφότερος", "ἀμφοτέρω (both)", "ἀμφότεροι"],
                ],
                "note": "Attic Greek preserves a special Dual number for natural pairs (two eyes, two hands, two brothers). By NT Koine, the Dual had disappeared!",
            }
        ],
        "rules": [
            {
                "title": "The Attic Dual (τὼ παῖδε ἀμφοτέρω)",
                "rule": "Classical Attic has three numbers: singular, dual (for pairs of two), and plural. τὼ παῖδε ἀμφοτέρω = “both of his two sons.”",
            },
            {
                "title": "Imperfect Augment (ἠσθένει, ἐβούλετο)",
                "rule": "Past tenses add an augment at the start: ἐ- before a consonant (βούλομαι → ἐβούλετο), or lengthening α → η before a vowel (ἀσθενέω → ἠσθένει).",
            },
            {
                "title": "Accusative + Infinitive with βούλομαι",
                "rule": "ἐβούλετο τὼ παῖδε … παρεῖναι = “he wished both sons to be present.”",
            },
        ],
        "practiceTitle": "Anab. I.1.1b",
        "practice": [
            choose("x2_1", "Exercise 1.1", "ἐπεὶ δὲ ἠσθένει Δαρεῖος καὶ ὑπώπτευε τελευτὴν τοῦ βίου.", [
                "And when Darius was sick and suspected the end of his life.",
                "And after Darius died, Artaxerxes became king.",
                "And Darius sent for Cyrus from his province.",
                "And the elder son happened to be present.",
            ], "And when Darius was sick and suspected the end of his life."),
            choose("x2_2", "Exercise 1.2", "ἐβούλετο τὼ παῖδε ἀμφοτέρω παρεῖναι.", [
                "He wished both his sons to be present.",
                "Both sons wished to be king.",
                "He sent both sons away.",
                "Two sons were born to him.",
            ], "He wished both his sons to be present."),
            tiles("x2_3", "Exercise 2.1", "He wished both sons to be present.", ["ἐβούλετο", "τὼ", "παῖδε", "ἀμφοτέρω", "παρεῖναι"], [
                [["ἐβούλετο"], ["τὼ", "παῖδε", "ἀμφοτέρω"], ["παρεῖναι"]],
            ]),
            tiles("x2_4", "Exercise 2.2", "When Darius was sick.", ["ἐπεὶ", "ἠσθένει", "Δαρεῖος"], [
                [["ἐπεὶ"], ["ἠσθένει"], ["Δαρεῖος"]],
            ]),
        ],
    }

    lessons["3"] = {
        "id": "3",
        "title": "παρὼν ἐτύγχανε · τυγχάνω + Participle",
        "verses": "Anab. I.1.2a",
        "passages": [
            tok("Anab. I.1.2a", [
                ("ὁ", "the", " "), ("μὲν", "on the one hand", " "), ("οὖν", "therefore, now", " "),
                ("πρεσβύτερος", "elder [son]", " "), ("παρὼν", "being present (pres. part.)", " "),
                ("ἐτύγχανε", "happened (3rd sg. impf.)", "· "), ("Κῦρον", "Cyrus (acc.)", " "), ("δὲ", "but", " "),
                ("μεταπέμπεται", "he sends for (3rd sg. pres. mid.)", " "), ("ἀπὸ", "from (+ gen.)", " "),
                ("τῆς", "the", " "), ("ἀρχῆς", "province / command (gen. sg.)", " "), ("ἧς", "of which (attracted gen.!)", " "),
                ("αὐτὸν", "him (acc.)", " "), ("σατράπην", "satrap (acc.)", " "), ("ἐποίησε", "he had made (3rd sg. aor.)", "."),
            ]),
        ],
        "words": [
            ["οὖν", "therefore, now (postpositive)"],
            ["τυγχάνω (+ part.)", "to happen to (παρὼν ἐτύγχανε = happened to be present)"],
            ["μεταπέμπομαι (mid.)", "to send for, summon"],
            ["ἀρχή, -ῆς (ἡ)", "command, rule, province (also “beginning”)"],
            ["σατράπης, -ου (ὁ)", "satrap (Persian provincial governor)"],
            ["ποιέω (ἐποίησε)", "to make, appoint, do"],
        ],
        "chartExtra": [
            {
                "value": "tugchano_idiom",
                "label": "Attic Idiom: τυγχάνω + Supplementary Participle",
                "columns": ["Greek Phrase", "Meaning"],
                "rows": [
                    ["παρὼν ἐτύγχανε (I.1.2)", "he happened to be present"],
                    ["ξένος ὢν ἐτύγχανεν (I.1.10)", "he happened to be a guest-friend"],
                ],
                "note": "In Greek, τυγχάνω + a participle (agreeing with the subject) translates as “happened to [do X].”",
            }
        ],
        "rules": [
            {
                "title": "τυγχάνω + Participle (παρὼν ἐτύγχανε)",
                "rule": "The main verb ἐτύγχανε (“happened”) carries the tense, while the participle παρών (“being present”) carries the real action: “the elder happened to be present.”",
            },
            {
                "title": "Middle Voice for Self-Interest (μεταπέμπεται)",
                "rule": "πέμπω = “send”; μεταπέμπομαι (middle) = “send for [to come to oneself], summon.”",
            },
            {
                "title": "Aorist as Pluperfect in Relative Clauses (ἐποίησε)",
                "rule": "In a subordinate clause (ἧς αὐτὸν σατράπην ἐποίησε), Greek often uses the simple aorist where English uses “had”: “of which he had made him satrap.”",
            },
        ],
        "practiceTitle": "Anab. I.1.2a",
        "practice": [
            choose("x3_1", "Exercise 1.1", "ὁ μὲν οὖν πρεσβύτερος παρὼν ἐτύγχανε.", [
                "Now the elder son happened to be present.",
                "Now the younger son was far away.",
                "Therefore Darius sent for his elder son.",
                "The elder son wished to be king.",
            ], "Now the elder son happened to be present."),
            choose("x3_2", "Exercise 1.2", "Κῦρον δὲ μεταπέμπεται ἀπὸ τῆς ἀρχῆς ἧς αὐτὸν σατράπην ἐποίησε.", [
                "But he sends for Cyrus from the province of which he had made him satrap.",
                "But Cyrus marched up from his province with Tissaphernes.",
                "And he appointed Cyrus general of all the troops.",
                "And Darius gave the province to Tissaphernes.",
            ], "But he sends for Cyrus from the province of which he had made him satrap."),
            tiles("x3_3", "Exercise 2.1", "The elder happened to be present.", ["ὁ", "πρεσβύτερος", "παρὼν", "ἐτύγχανε"], [
                [["ὁ", "πρεσβύτερος"], ["παρὼν"], ["ἐτύγχανε"]],
            ]),
            tiles("x3_4", "Exercise 2.2", "He sends for Cyrus from the province.", ["Κῦρον", "μεταπέμπεται", "ἀπὸ", "τῆς", "ἀρχῆς"], [
                [["Κῦρον"], ["μεταπέμπεται"], ["ἀπὸ", "τῆς", "ἀρχῆς"]],
            ]),
        ],
    }

    lessons["4"] = {
        "id": "4",
        "title": "ἀναβαίνει ὁ Κῦρος “Cyrus marches up”",
        "verses": "Anab. I.1.2b",
        "passages": [
            tok("Anab. I.1.2b", [
                ("ἀναβαίνει", "marches up-country (3rd sg. pres.)", " "), ("οὖν", "therefore", " "),
                ("ὁ", "the", " "), ("Κῦρος", "Cyrus", " "), ("λαβὼν", "taking (2nd aor. part.)", " "),
                ("Τισσαφέρνην", "Tissaphernes (acc.)", " "), ("ὡς", "as", " "), ("φίλον", "a friend (acc.)", ", "),
                ("καὶ", "and", " "), ("τῶν", "of the", " "), ("Ἑλλήνων", "Greeks (gen. pl.)", " "),
                ("δὲ", "also", " "), ("ἔχων", "having (pres. part.)", " "), ("ὁπλίτας", "hoplites (acc. pl.)", " "),
                ("ἀνέβη", "he marched up (3rd sg. 2nd aor.)", " "), ("τριακοσίους", "three hundred (acc. pl.)", "."),
            ]),
        ],
        "words": [
            ["ἀναβαίνω (2nd aor. ἀνέβη)", "to go up, march inland (hence Anabasis!)"],
            ["λαμβάνω (2nd aor. part. λαβών)", "to take, receive"],
            ["ὡς (+ noun)", "as, in the character of"],
            ["φίλος, -ου (ὁ)", "friend"],
            ["Ἕλλην, -ηνος (ὁ)", "a Greek"],
            ["ὁπλίτης, -ου (ὁ)", "hoplite (heavy-armed Greek foot soldier)"],
            ["τριακόσιοι, -αι, -α", "three hundred"],
        ],
        "chartExtra": [
            {
                "value": "aor_vs_pres_part",
                "label": "Present vs. Aorist Participle in I.1.2b",
                "columns": ["Participle", "Tense & Meaning"],
                "rows": [
                    ["λαβών (λαμβάνω)", "2nd Aorist — having taken / taking (prior/simple)"],
                    ["ἔχων (ἔχω)", "Present — having / with (ongoing accompaniment)"],
                ],
                "note": "Notice ἀναβαίνω (“go up inland from the coast”) gives the entire work its title: Ἀνάβασις (“The March Up-Country”).",
            }
        ],
        "rules": [
            {
                "title": "Why the Book Is Called the Anabasis (ἀναβαίνει / ἀνέβη)",
                "rule": "For Greeks, traveling from the Aegean coast into the Persian interior was “going up” (ἀναβαίνω). Note present ἀναβαίνει vs. 2nd aorist ἀνέβη (“went up”).",
            },
            {
                "title": "Circumstantial Participles (λαβών, ἔχων)",
                "rule": "Greek loves packing actions into participles: λαβὼν Τισσαφέρνην (“taking Tissaphernes”) and ἔχων ὁπλίτας (“with hoplites”).",
            },
            {
                "title": "ὡς + Noun (ὡς φίλον = “as a friend”)",
                "rule": "ὡς before a noun often hints at appearance or intention — tragic irony here, since Tissaphernes is about to betray Cyrus in the very next sentence!",
            },
        ],
        "practiceTitle": "Anab. I.1.2b",
        "practice": [
            choose("x4_1", "Exercise 1.1", "ἀναβαίνει οὖν ὁ Κῦρος λαβὼν Τισσαφέρνην ὡς φίλον.", [
                "So Cyrus marches up-country, taking Tissaphernes as a friend.",
                "So Tissaphernes slandered Cyrus to his brother.",
                "So Cyrus gathered an army of three hundred Greeks.",
                "So Artaxerxes marched up with Tissaphernes.",
            ], "So Cyrus marches up-country, taking Tissaphernes as a friend."),
            choose("x4_2", "Exercise 1.2", "τῶν Ἑλλήνων ἔχων ὁπλίτας ἀνέβη τριακοσίους.", [
                "He marched up with three hundred Greek hoplites.",
                "Three hundred hoplites marched against Cyrus.",
                "He gave three hundred darics to the Greeks.",
                "The Greeks gathered in the plain of Castolus.",
            ], "He marched up with three hundred Greek hoplites."),
            tiles("x4_3", "Exercise 2.1", "So Cyrus marches up-country.", ["ἀναβαίνει", "οὖν", "ὁ", "Κῦρος"], [
                [["ἀναβαίνει"], ["οὖν"], ["ὁ", "Κῦρος"]],
            ]),
            tiles("x4_4", "Exercise 2.2", "Taking Tissaphernes as a friend.", ["λαβὼν", "Τισσαφέρνην", "ὡς", "φίλον"], [
                [["λαβὼν", "Τισσαφέρνην"], ["ὡς", "φίλον"]],
            ]),
        ],
    }

    lessons["5"] = {
        "id": "5",
        "title": "ὡς ἐπιβουλεύοι (The Attic Optative)",
        "verses": "Anab. I.1.3",
        "passages": [
            tok("Anab. I.1.3", [
                ("ἐπεὶ", "when", " "), ("δὲ", "and", " "), ("ἐτελεύτησε", "died (3rd sg. aor.)", " "),
                ("Δαρεῖος", "Darius", " "), ("καὶ", "and", " "), ("κατέστη", "became established (3rd sg. 2nd aor.)", " "),
                ("εἰς", "into / upon", " "), ("τὴν", "the", " "), ("βασιλείαν", "kingdom / throne (acc.)", " "),
                ("Ἀρταξέρξης", "Artaxerxes", ", "), ("Τισσαφέρνης", "Tissaphernes", " "),
                ("διαβάλλει", "slanders / accuses (hist. pres.)", " "), ("τὸν", "the", " "), ("Κῦρον", "Cyrus", " "),
                ("πρὸς", "to", " "), ("τὸν", "the", " "), ("ἀδελφὸν", "brother (acc.)", " "),
                ("ὡς", "that (allegedly)", " "), ("ἐπιβουλεύοι", "he was plotting (3rd sg. pres. optative!)", " "),
                ("αὐτῷ", "against him (dat.)", ". "), ("ὁ", "he (Artaxerxes)", " "), ("δὲ", "and", " "),
                ("πείθεται", "is persuaded / believes", " "), ("καὶ", "and", " "), ("συλλαμβάνει", "arrests / seizes", " "),
                ("Κῦρον", "Cyrus", " "), ("ὡς", "intending to", " "), ("ἀποκτενῶν", "kill (fut. part. of purpose!)", "."),
            ]),
        ],
        "words": [
            ["τελευτάω (ἐτελεύτησε)", "to finish, end [life], die"],
            ["καθίστημι (κατέστη)", "to set down; (2nd aor.) become established"],
            ["βασιλεία, -ας (ἡ)", "kingdom, royal power"],
            ["διαβάλλω", "to slander, accuse falsely (cf. English “diabolical”)"],
            ["ἐπιβουλεύω (+ dat.)", "to plot against"],
            ["πείθω / πείθομαι", "to persuade / (mid.-pass.) be persuaded, believe"],
            ["συλλαμβάνω", "to arrest, seize"],
            ["ἀποκτείνω (fut. part. ἀποκτενῶν)", "to kill, put to death"],
        ],
        "chartExtra": [
            {
                "value": "attic_optative",
                "label": "The Attic Optative Mood (-οι-)",
                "columns": ["Indicative", "Optative (Indirect / Secondary)"],
                "rows": [
                    ["ἐπιβουλεύ-ει (he plots)", "ἐπιβουλεύ-οι (that he was plotting)"],
                    ["ἔχ-ουσι (they have)", "ἔχ-οιεν (might be disposed, I.1.5)"],
                    ["εἰσί (they are)", "εἴησαν (might be, I.1.5)"],
                ],
                "note": "In Attic Greek, after a past (or historical present) verb, indirect statements and purpose clauses shift into the Optative mood (spotted by -οι- or -η-)!",
            }
        ],
        "rules": [
            {
                "title": "Optative in Indirect Discourse (ὡς ἐπιβουλεύοι αὐτῷ)",
                "rule": "διαβάλλει … ὡς ἐπιβουλεύοι αὐτῷ (“accuses him [saying] that he is plotting against him”). Notice the -οι- optative marker!",
            },
            {
                "title": "ὡς + Future Participle = Purpose (ὡς ἀποκτενῶν)",
                "rule": "συλλαμβάνει Κῦρον ὡς ἀποκτενῶν = “he arrests Cyrus with the intention of putting him to death.”",
            },
            {
                "title": "Subject Shift with ὁ δέ (“and he”)",
                "rule": "ὁ δέ at the start of a new clause switches the subject to the person just mentioned (here Artaxerxes): “and he believes it and arrests Cyrus.”",
            },
        ],
        "practiceTitle": "Anab. I.1.3",
        "practice": [
            choose("x5_1", "Exercise 1.1", "Τισσαφέρνης διαβάλλει τὸν Κῦρον πρὸς τὸν ἀδελφὸν ὡς ἐπιβουλεύοι αὐτῷ.", [
                "Tissaphernes slanders Cyrus to his brother, saying that he is plotting against him.",
                "Cyrus slanders Tissaphernes before Darius.",
                "Artaxerxes plots against Cyrus and Tissaphernes.",
                "Tissaphernes became a friend to Cyrus’s brother.",
            ], "Tissaphernes slanders Cyrus to his brother, saying that he is plotting against him."),
            choose("x5_2", "Exercise 1.2", "ὁ δὲ πείθεται καὶ συλλαμβάνει Κῦρον ὡς ἀποκτενῶν.", [
                "And he is persuaded and arrests Cyrus with the intention of killing him.",
                "And Cyrus escapes and marches back to his province.",
                "And their mother begs him off and sends him away.",
                "And Darius died and Artaxerxes became king.",
            ], "And he is persuaded and arrests Cyrus with the intention of killing him."),
            tiles("x5_3", "Exercise 2.1", "When Darius died.", ["ἐπεὶ", "ἐτελεύτησε", "Δαρεῖος"], [
                [["ἐπεὶ"], ["ἐτελεύτησε"], ["Δαρεῖος"]],
            ]),
            tiles("x5_4", "Exercise 2.2", "And he arrests Cyrus intending to kill him.", ["καὶ", "συλλαμβάνει", "Κῦρον", "ὡς", "ἀποκτενῶν"], [
                [["καὶ"], ["συλλαμβάνει", "Κῦρον"], ["ὡς", "ἀποκτενῶν"]],
            ]),
        ],
    }

    lessons["6"] = {
        "id": "6",
        "title": "βουλεύεται ὅπως … βασιλεύσει",
        "verses": "Anab. I.1.4",
        "passages": [
            tok("Anab. I.1.4", [
                ("ὁ", "he (Cyrus)", " "), ("δʼ", "and", " "), ("ὡς", "when", " "), ("ἀπῆλθε", "departed (2nd aor.)", " "),
                ("κινδυνεύσας", "having been in danger (aor. part.)", " "), ("καὶ", "and", " "),
                ("ἀτιμασθείς", "having been dishonored (aor. pass. part.)", ", "),
                ("βουλεύεται", "he plans (pres. mid.)", " "), ("ὅπως", "how / that", " "), ("μήποτε", "never", " "),
                ("ἔτι", "any longer", " "), ("ἔσται", "he will be (fut. of εἰμί)", " "), ("ἐπὶ", "in the power of (+ dat.)", " "),
                ("τῷ", "the", " "), ("ἀδελφῷ", "brother (dat.)", ", "), ("ἀλλά", "but", ", "), ("ἢν", "if (= ἐάν + subj.)", " "),
                ("δύνηται", "he is able (pres. subj.)", ", "), ("βασιλεύσει", "he will be king (3rd sg. fut.)", " "),
                ("ἀντʼ", "instead of (+ gen.)", " "), ("ἐκείνου", "him (gen.)", "."),
            ]),
        ],
        "words": [
            ["ἀπέρχομαι (ἀπῆλθε)", "to depart, go away"],
            ["κινδυνεύω", "to be in danger, run a risk"],
            ["ἀτιμάζω (ἀτιμασθείς)", "to dishonor, disgrace"],
            ["βουλεύομαι (mid.)", "to plan, deliberate"],
            ["ὅπως (+ fut. ind.)", "how, that (object clause of effort)"],
            ["ἐπί (+ dat.)", "in the power of, dependent on"],
            ["ἤν (= ἐάν + subj.)", "if (Attic contraction of ἐάν)"],
            ["βασιλεύω", "to be king, rule (βασιλεύσει = will be king)"],
            ["ἀντί (+ gen.)", "instead of, in place of"],
        ],
        "chartExtra": [
            {
                "value": "aor_pass_part",
                "label": "Aorist Active vs. Aorist Passive Participle",
                "columns": ["Form in I.1.4", "Voice & Meaning"],
                "rows": [
                    ["κινδυνεύ-σας", "Aor. Active — having run into danger"],
                    ["ἀτιμασ-θείς", "Aor. Passive (-θείς) — having been dishonored"],
                ],
                "note": "Spot -θείς / -θεῖσα / -θέν and you immediately recognize an Aorist Passive Participle!",
            }
        ],
        "rules": [
            {
                "title": "Effort Clause: βουλεύεται ὅπως + Future Indicative",
                "rule": "Verbs of planning/striving take ὅπως + future indicative: βουλεύεται ὅπως μήποτε ἔτι ἔσται … ἀλλὰ … βασιλεύσει (“plans how he will never again be … but will be king”).",
            },
            {
                "title": "Attic ἤν = ἐάν (“if”) + Subjunctive",
                "rule": "ἢν δύνηται (“if he can”) is the standard Attic Future More Vivid condition (ἤν + subjunctive, future indicative in main clause).",
            },
            {
                "title": "Idiom: εἶναι ἐπί + Dative (“to be in the power of”)",
                "rule": "ἐπὶ τῷ ἀδελφῷ = “in the power of his brother.”",
            },
        ],
        "practiceTitle": "Anab. I.1.4",
        "practice": [
            choose("x6_1", "Exercise 1.1", "ὁ δʼ ὡς ἀπῆλθε κινδυνεύσας καὶ ἀτιμασθείς.", [
                "And when he departed, having been in danger and dishonored.",
                "And when Darius died, Artaxerxes became king.",
                "And he plotted against his brother in secret.",
                "And Parysatis loved Cyrus more than Artaxerxes.",
            ], "And when he departed, having been in danger and dishonored."),
            choose("x6_2", "Exercise 1.2", "βουλεύεται ὅπως μήποτε ἔτι ἔσται ἐπὶ τῷ ἀδελφῷ, ἀλλά, ἢν δύνηται, βασιλεύσει ἀντʼ ἐκείνου.", [
                "He plans how he will never again be in his brother’s power, but if he can, will be king in his place.",
                "He begs his brother never to dishonor him again.",
                "He plans to remain satrap under his brother.",
                "He gathers Greek mercenaries to fight Tissaphernes.",
            ], "He plans how he will never again be in his brother’s power, but if he can, will be king in his place."),
            tiles("x6_3", "Exercise 2.1", "If he can, he will be king in his place.", ["ἢν", "δύνηται", "βασιλεύσει", "ἀντʼ", "ἐκείνου"], [
                [["ἢν", "δύνηται"], ["βασιλεύσει"], ["ἀντʼ", "ἐκείνου"]],
            ]),
        ],
    }

    lessons["7"] = {
        "id": "7",
        "title": "ὥστε φίλους εἶναι (Result Clauses)",
        "verses": "Anab. I.1.5",
        "passages": [
            tok("Anab. I.1.5", [
                ("ὅστις", "whoever", " "), ("δʼ", "and", " "), ("ἀφικνεῖτο", "arrived (impf. dep.)", " "),
                ("τῶν", "of those", " "), ("παρὰ", "from (+ gen.)", " "), ("βασιλέως", "the King (no article!)", " "),
                ("πρὸς", "to", " "), ("αὐτὸν", "him", " "), ("πάντας", "all (acc. pl.)", " "), ("οὕτω", "so / in such a way", " "),
                ("διατιθεὶς", "disposing (pres. part.)", " "), ("ἀπεπέμπετο", "he sent back (impf. mid.)", " "),
                ("ὥστε", "so that (+ inf. — result clause!)", " "), ("αὐτῷ", "to himself (dat.)", " "),
                ("μᾶλλον", "more", " "), ("φίλους", "friendly (acc. pl.)", " "), ("εἶναι", "to be", " "),
                ("ἢ", "than", " "), ("βασιλεῖ", "to the King (dat.)", "."),
            ]),
        ],
        "words": [
            ["ὅστις", "whoever, anyone who"],
            ["ἀφικνέομαι", "to arrive, come to"],
            ["βασιλεύς, -έως (ὁ)", "king (without article = the Persian Great King!)"],
            ["οὕτω(ς)", "so, thus, in such a way"],
            ["διατίθημι", "to dispose, treat, arrange"],
            ["ἀποπέμπομαι", "to send away / back"],
            ["ὥστε (+ inf.)", "so that, with the result that"],
            ["μᾶλλον … ἤ", "more … than, rather … than"],
        ],
        "chartExtra": [
            {
                "value": "basileus_decl3",
                "label": "Attic 3rd Declension in -εύς (βασιλεύς, “king”)",
                "columns": ["Case", "Form in Anabasis I.1"],
                "rows": [
                    ["Nom. sg.", "βασιλεύς"],
                    ["Gen. sg.", "βασιλέως (παρὰ βασιλέως)"],
                    ["Dat. sg.", "βασιλεῖ (φίλους ἢ βασιλεῖ)"],
                    ["Acc. sg.", "βασιλέα (λάβοι βασιλέα)"],
                ],
                "note": "In Xenophon, βασιλεύς WITHOUT the article always means “the Great King of Persia” (Artaxerxes)!",
            }
        ],
        "rules": [
            {
                "title": "Result Clause: οὕτω … ὥστε + Infinitive",
                "rule": "οὕτω (“so”) sets up ὥστε + infinitive (“so that they were more friendly to him than to the King”).",
            },
            {
                "title": "βασιλεύς Without the Article = The Great King",
                "rule": "Just as English says “Parliament” or “Congress” without “the,” Attic Greek treats βασιλεύς (“the King of Persia”) like a proper name!",
            },
            {
                "title": "Repeated Past Action in the Imperfect (ἀφικνεῖτο, ἀπεπέμπετο)",
                "rule": "Both verbs are imperfect because this happened over and over: “whoever kept arriving … he kept sending back.”",
            },
        ],
        "practiceTitle": "Anab. I.1.5",
        "practice": [
            choose("x7_1", "Exercise 1.1", "πάντας οὕτω διατιθεὶς ἀπεπέμπετο ὥστε αὐτῷ μᾶλλον φίλους εἶναι ἢ βασιλεῖ.", [
                "He sent them all back so disposed that they were more friendly to him than to the King.",
                "He arrested all who came from the King.",
                "He sent messengers to the King asking for friendship.",
                "The barbarians were ready to wage war for the King.",
            ], "He sent them all back so disposed that they were more friendly to him than to the King."),
            choose("x7_2", "Exercise 1.2", "τῶν παρὰ βασιλέως πρὸς αὐτόν.", [
                "Of those from the King to him.",
                "Of those beside him against the King.",
                "Of the Greeks with Cyrus.",
                "Of the cities in his province.",
            ], "Of those from the King to him."),
            tiles("x7_3", "Exercise 2.1", "More friendly to him than to the King.", ["αὐτῷ", "μᾶλλον", "φίλους", "εἶναι", "ἢ", "βασιλεῖ"], [
                [["αὐτῷ"], ["μᾶλλον", "φίλους"], ["εἶναι"], ["ἢ", "βασιλεῖ"]],
            ]),
        ],
    }

    lessons["8"] = {
        "id": "8",
        "title": "ὡς μάλιστα · ὅτι ἀπαρασκευότατον",
        "verses": "Anab. I.1.6",
        "passages": [
            tok("Anab. I.1.6", [
                ("τὴν", "the", " "), ("δὲ", "and", " "), ("Ἑλληνικὴν", "Greek (acc. sg. fem.)", " "),
                ("δύναμιν", "force / army (acc. sg.)", " "), ("ἥθροιζεν", "he was gathering (impf.)", " "),
                ("ὡς", "as … as possible", " "), ("μάλιστα", "most (superl. adv.)", " "), ("ἐδύνατο", "he could (impf.)", " "),
                ("ἐπικρυπτόμενος", "concealing himself (pres. mid. part.)", ", "), ("ὅπως", "in order that", " "),
                ("ὅτι", "as … as possible (+ superl.)", " "), ("ἀπαρασκευότατον", "most unprepared (superl.)", " "),
                ("λάβοι", "he might catch (2nd aor. optative!)", " "), ("βασιλέα", "the King (acc. sg.)", "."),
            ]),
        ],
        "words": [
            ["Ἑλληνικός, -ή, -όν", "Greek, Hellenic"],
            ["δύναμις, -εως (ἡ)", "force, army, power"],
            ["ἁθροίζω (ἥθροιζεν)", "to gather, muster"],
            ["ὡς / ὅτι + superlative", "as … as possible (just like Latin quam + superl.!)"],
            ["ἐπικρύπτομαι", "to conceal, act secretly"],
            ["ἀπαράσκευος, -ον", "unprepared (ἀπαρασκευότατον = most unprepared)"],
            ["λάβοι (2nd aor. opt. of λαμβάνω)", "he might catch / take"],
        ],
        "chartExtra": [
            {
                "value": "superl_possible",
                "label": "“As … As Possible” in Greek & Latin",
                "columns": ["Greek (Xenophon)", "Latin Parallel (Caesar)"],
                "rows": [
                    ["ὡς μάλιστα ἐδύνατο — as much as he could", "quam māximum numerum — as large a number as possible"],
                    ["ὅτι ἀπαρασκευότατον — as unprepared as possible", "quam māximās — as great as possible"],
                    ["ὅτι πλείστους (I.1.11) — as many as possible", "quam celerrimē — as quickly as possible"],
                ],
                "note": "Exact parallel between your two workbooks: Greek ὡς / ὅτι + superlative = Latin quam + superlative!",
            }
        ],
        "rules": [
            {
                "title": "ὡς / ὅτι + Superlative (“as … as possible”)",
                "rule": "ὅτι ἀπαρασκευότατον = “as unprepared as possible”; ὡς μάλιστα ἐδύνατο = “as secretly/much as he possibly could.”",
            },
            {
                "title": "Purpose Clause in Secondary Sequence: ὅπως + Optative",
                "rule": "After past-tense ἥθροιζεν (“was gathering”), the purpose clause uses the 2nd aorist optative: ὅπως … λάβοι βασιλέα (“so that he might catch the King”).",
            },
        ],
        "practiceTitle": "Anab. I.1.6",
        "practice": [
            choose("x8_1", "Exercise 1.1", "τὴν δὲ Ἑλληνικὴν δύναμιν ἥθροιζεν ὡς μάλιστα ἐδύνατο ἐπικρυπτόμενος.", [
                "And he was gathering the Greek force as secretly as he possibly could.",
                "And he sent the Greek force openly to the King.",
                "And the Greeks gathered in Miletus.",
                "And Tissaphernes concealed his Greek troops.",
            ], "And he was gathering the Greek force as secretly as he possibly could."),
            choose("x8_2", "Exercise 1.2", "ὅπως ὅτι ἀπαρασκευότατον λάβοι βασιλέα.", [
                "In order that he might catch the King as unprepared as possible.",
                "Because the King was unprepared for war.",
                "So that he might send as many Greeks as possible.",
                "Until the King noticed his plot.",
            ], "In order that he might catch the King as unprepared as possible."),
            tiles("x8_3", "Exercise 2.1", "He was gathering the Greek force.", ["τὴν", "Ἑλληνικὴν", "δύναμιν", "ἥθροιζεν"], [
                [["τὴν", "Ἑλληνικὴν", "δύναμιν"], ["ἥθροιζεν"]],
            ]),
            tiles("x8_4", "Exercise 2.2", "So that he might catch the King as unprepared as possible.", ["ὅπως", "ὅτι", "ἀπαρασκευότατον", "λάβοι", "βασιλέα"], [
                [["ὅπως"], ["ὅτι", "ἀπαρασκευότατον"], ["λάβοι"], ["βασιλέα"]],
            ]),
        ],
    }

    lessons["9"] = {
        "id": "9",
        "title": "τοὺς μὲν … τοὺς δέ (Clearchus & Miletus)",
        "verses": "Anab. I.1.7–9",
        "passages": [
            tok("Anab. I.1.7", [
                ("ἐν", "in", " "), ("Μιλήτῳ", "Miletus (dat.)", " "), ("δὲ", "and", " "),
                ("Τισσαφέρνης", "Tissaphernes", " "), ("τοὺς", "some (acc. pl.)", " "), ("μὲν", "on one hand", " "),
                ("αὐτῶν", "of them", " "), ("ἀπέκτεινε", "killed (aor.)", " "), ("τοὺς", "others", " "), ("δʼ", "and", " "),
                ("ἐξέβαλεν", "banished / cast out (2nd aor.)", "."),
            ]),
            tok("Anab. I.1.9", [
                ("Κλέαρχος", "Clearchus", " "), ("Λακεδαιμόνιος", "a Spartan", " "), ("φυγὰς", "an exile (nom. sg.)", " "),
                ("ἦν", "was", "· "), ("τούτῳ", "with him (dat.)", " "), ("συγγενόμενος", "having met (2nd aor. mid. part.)", " "),
                ("ὁ", "the", " "), ("Κῦρος", "Cyrus", " "), ("ἠγάσθη", "admired (aor. pass. dep.)", " "), ("τε", "both", " "),
                ("αὐτὸν", "him", " "), ("καὶ", "and", " "), ("δίδωσιν", "gives (hist. pres.)", " "), ("αὐτῷ", "to him", " "),
                ("μυρίους", "ten thousand", " "), ("δαρεικούς", "darics (Persian gold coins)", "."),
            ]),
        ],
        "words": [
            ["τοὺς μὲν … τοὺς δέ", "some … others"],
            ["ἐκβάλλω (ἐξέβαλεν)", "to drive out, banish"],
            ["φυγάς, -άδος (ὁ)", "exile, fugitive"],
            ["συγγίγνομαι (+ dat.)", "to meet with, associate with"],
            ["ἄγαμαι (ἠγάσθη)", "to admire, wonder at"],
            ["δίδωμι (δίδωσιν)", "to give"],
            ["μύριοι, -αι, -α", "ten thousand"],
            ["δαρεικός, -οῦ (ὁ)", "daric (Persian gold coin)"],
        ],
        "chartExtra": [
            {
                "value": "ho_men_ho_de",
                "label": "The Article as Pronoun (ὁ μέν … ὁ δέ)",
                "columns": ["Greek", "Meaning"],
                "rows": [
                    ["ὁ μὲν … ὁ δέ", "the one … the other"],
                    ["τοὺς μὲν … τοὺς δέ (I.1.7)", "some of them … others"],
                    ["ὁ δέ (without μέν, I.1.3)", "and he (switches subject!)"],
                ],
                "note": "Originally the Greek article was a demonstrative pronoun — Attic keeps that older usage in ὁ μέν … ὁ δέ!",
            }
        ],
        "rules": [
            {
                "title": "τοὺς μὲν … τοὺς δέ (“some … others”)",
                "rule": "τοὺς μὲν αὐτῶν ἀπέκτεινε τοὺς δʼ ἐξέβαλεν = “some of them he killed, and others he banished.”",
            },
            {
                "title": "-μι Verb Present (δίδωσιν = “he gives”)",
                "rule": "δίδωμι is a -μι verb: 3rd sg. present ends in -σι(ν) (δίδωσιν, “gives”), used as a vivid historical present.",
            },
        ],
        "practiceTitle": "Anab. I.1.7–9",
        "practice": [
            choose("x9_1", "Exercise 1.1", "τοὺς μὲν αὐτῶν ἀπέκτεινε τοὺς δʼ ἐξέβαλεν.", [
                "Some of them he killed, and others he banished.",
                "He gathered all of them into Miletus.",
                "Some fled to Cyrus, and others to the King.",
                "He gave them ten thousand darics.",
            ], "Some of them he killed, and others he banished."),
            choose("x9_2", "Exercise 1.2", "Κλέαρχος Λακεδαιμόνιος φυγὰς ἦν· … καὶ δίδωσιν αὐτῷ μυρίους δαρεικούς.", [
                "Clearchus was a Spartan exile … and he gives him ten thousand darics.",
                "Clearchus was satrap of Miletus … and he gave Cyrus an army.",
                "Clearchus was banished by Cyrus.",
                "Clearchus marched up with three hundred hoplites.",
            ], "Clearchus was a Spartan exile … and he gives him ten thousand darics."),
            tiles("x9_3", "Exercise 2.1", "Clearchus was a Spartan exile.", ["Κλέαρχος", "Λακεδαιμόνιος", "φυγὰς", "ἦν"], [
                [["Κλέαρχος"], ["Λακεδαιμόνιος", "φυγὰς"], ["ἦν"]],
            ]),
            tiles("x9_4", "Exercise 2.2", "And he gives him ten thousand darics.", ["καὶ", "δίδωσιν", "αὐτῷ", "μυρίους", "δαρεικούς"], [
                [["καὶ"], ["δίδωσιν"], ["αὐτῷ"], ["μυρίους", "δαρεικούς"]],
            ]),
        ],
    }

    all_words = []
    seen = set()
    for n in range(1, 10):
        for pair in lessons[str(n)]["words"]:
            if pair[0] not in seen:
                seen.add(pair[0])
                all_words.append(pair)

    lessons["10"] = {
        "id": "10",
        "title": "Review of Anabasis I.1",
        "verses": "Anab. I.1.1–11",
        "passages": [
            tok("Anab. I.1.1", [(t["word"], t["gloss"], t["after"]) for t in lessons["1"]["passages"][0]["tokens"]]),
            tok("Anab. I.1.3", [(t["word"], t["gloss"], t["after"]) for t in lessons["5"]["passages"][0]["tokens"][10:]]),
        ],
        "words": all_words,
        "chartExtra": [
            {
                "value": "attic_vs_koine",
                "label": "Attic Greek (Xenophon) vs. Koine Greek (John)",
                "columns": ["Attic Feature in Anabasis I.1", "Example"],
                "rows": [
                    ["The Dual Number", "τὼ παῖδε ἀμφοτέρω (both two sons)"],
                    ["Optative Mood (-οι-)", "ὡς ἐπιβουλεύοι · ὅπως λάβοι"],
                    ["τυγχάνω + Participle", "παρὼν ἐτύγχανε (happened to be present)"],
                    ["Attic γίγνομαι / ἤν", "γίγνονται (Koine γίνονται) · ἤν (Koine ἐάν)"],
                ],
                "note": "If you already read Koine Greek in Gallicantus Study Bible, these four features unlock Classical Attic prose!",
            }
        ],
        "rules": [
            {
                "title": "1. Attic Highlights Mastered in Chapter 1",
                "rule": "The Dual (τὼ παῖδε), the Optative (ἐπιβουλεύοι, λάβοι), τυγχάνω + participle, and ὡς/ὅτι + superlative.",
            },
            {
                "title": "2. Narrative Pace in Xenophon",
                "rule": "Historical presents (γίγνονται, διαβάλλει, δίδωσιν), μέν … δέ balance, and ὁ δέ subject-switches give Xenophon his famous clarity.",
            },
        ],
        "practiceTitle": "Review · Anabasis I.1",
        "practice": [
            choose("x10_1", "Review 1.1", "Δαρείου καὶ Παρυσάτιδος γίγνονται παῖδες δύο.", [
                "To Darius and Parysatis are born two sons.",
                "Darius wished both sons to be present.",
                "Artaxerxes was established in the kingdom.",
                "Cyrus marched up with three hundred Greeks.",
            ], "To Darius and Parysatis are born two sons."),
            choose("x10_2", "Review 1.2", "ὁ μὲν οὖν πρεσβύτερος παρὼν ἐτύγχανε.", [
                "Now the elder happened to be present.",
                "Now the elder became king.",
                "Now Cyrus happened to be in Miletus.",
                "Now Darius was sick.",
            ], "Now the elder happened to be present."),
            choose("x10_3", "Review 1.3", "ὅπως ὅτι ἀπαρασκευότατον λάβοι βασιλέα.", [
                "So that he might catch the King as unprepared as possible.",
                "So that they might be more friendly to him than to the King.",
                "So that he might never again be in his brother’s power.",
                "Because Tissaphernes slandered him to the King.",
            ], "So that he might catch the King as unprepared as possible."),
            tiles("x10_4", "Review 2.1", "He wished both sons to be present.", ["ἐβούλετο", "τὼ", "παῖδε", "ἀμφοτέρω", "παρεῖναι"], [
                [["ἐβούλετο"], ["τὼ", "παῖδε", "ἀμφοτέρω"], ["παρεῖναι"]],
            ]),
            tiles("x10_5", "Review 2.2", "So Cyrus marches up-country.", ["ἀναβαίνει", "οὖν", "ὁ", "Κῦρος"], [
                [["ἀναβαίνει"], ["οὖν"], ["ὁ", "Κῦρος"]],
            ]),
        ],
    }

    unit_map = [
        {"lesson": "I", "verses": "Anab. I.1.1a", "about": "Δαρείου … γίγνονται παῖδες δύο — historical present, μέν…δέ, comparatives", "status": "Ready"},
        {"lesson": "II", "verses": "Anab. I.1.1b", "about": "τὼ παῖδε ἀμφοτέρω — the Attic Dual, imperfect augments, παρεῖναι", "status": "Ready"},
        {"lesson": "III", "verses": "Anab. I.1.2a", "about": "παρὼν ἐτύγχανε — τυγχάνω + participle, middle μεταπέμπεται", "status": "Ready"},
        {"lesson": "IV", "verses": "Anab. I.1.2b", "about": "ἀναβαίνει ὁ Κῦρος — title word ἀναβαίνω, aorist part. λαβών, ὡς φίλον", "status": "Ready"},
        {"lesson": "V", "verses": "Anab. I.1.3", "about": "ὡς ἐπιβουλεύοι — Attic Optative in indirect discourse, ὡς ἀποκτενῶν", "status": "Ready"},
        {"lesson": "VI", "verses": "Anab. I.1.4", "about": "βουλεύεται ὅπως … βασιλεύσει — effort clauses, Attic ἤν + subj., aor. pass. part.", "status": "Ready"},
        {"lesson": "VII", "verses": "Anab. I.1.5", "about": "ὥστε φίλους εἶναι — result clause ὥστε + inf., βασιλεύς (the Great King)", "status": "Ready"},
        {"lesson": "VIII", "verses": "Anab. I.1.6", "about": "ὅτι ἀπαρασκευότατον λάβοι — ὡς/ὅτι + superlative, purpose ὅπως + optative", "status": "Ready"},
        {"lesson": "IX", "verses": "Anab. I.1.7–9", "about": "τοὺς μὲν … τοὺς δέ — Clearchus, -μι verb δίδωσιν, 10,000 darics", "status": "Ready"},
        {"lesson": "X", "verses": "Anab. I.1.1–11", "about": "Review of Anabasis Chapter 1 (Attic vs. Koine Toolkit)", "status": "Ready"},
    ]

    data = {
        "version": 1,
        "lang": "greek",
        "langLabel": "Greek",
        "storageKey": "gc-wb-xenophon-unit1",
        "title": "Reading Xenophon · Harper & Waters (1888)",
        "summary": "Lessons I–X covering Chapter 1 of Xenophon’s Anabasis (Attic Greek).",
        "lessonSteps": 1,
        "eimiSteps": 0,
        "lessonQuiz": [],
        "eimiQuiz": [],
        "johnLessons": [str(i) for i in range(1, 11)],
        "unitMap": unit_map,
        "standingCharts": [],
        "standingChartTables": {},
        "glossParse": {},
        "lessons": lessons,
        "eimi": None,
        "sources": {
            "text": "Modeled on William Rainey Harper & William E. Waters, An Inductive Greek Method (1888, public domain). Greek text from Perseus Digital Library (CC BY-SA 4.0).",
            "links": [
                {"title": "Harper & Waters — An Inductive Greek Method (1888)", "href": "https://archive.org/details/aninductivegree00wategoog", "site": "Internet Archive"},
                {"title": "Perseus Digital Library — Xenophon, Anabasis", "href": "https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.01.0201", "site": "Perseus"},
            ],
        },
    }

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    total_ex = sum(len(l["practice"]) for l in lessons.values())
    print(f"Wrote {OUT} ({os.path.getsize(OUT)} bytes): 10 lessons, {total_ex} exercises, {len(all_words)} vocab words.")


if __name__ == "__main__":
    main()
