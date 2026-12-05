#!/usr/bin/env python3
"""
Extend workbook/data/caesar_unit1.json from Lessons 1–15 (B.G. I.1–3)
to Lessons 1–25 (B.G. I.1–7: Orgetorix's Death, the Burning of Towns,
the Two Routes, and Caesar's Arrival at Geneva).
"""
import json

PATH = "/Users/babble/.gemini/antigravity/scratch/gallicantus-classics/workbook/data/caesar_unit1.json"

PROPER = {
    "Gallia", "Galliae", "Galliam", "Belgae", "Aquitani", "Celtae", "Galli",
    "Garumna", "Matrona", "Sequana", "Helvetii", "Helvetiis", "Helvetiorum",
    "Helvetios", "Germani", "Germanis", "Rhenus", "Rhenum", "Orgetorix",
    "Orgetoricem", "Orgetorigis", "Rhodanus", "Rhodanum", "Iura", "Iuram",
    "Sequanos", "Allobrogum", "Allobrogibus", "Genava", "Genavam", "Caesari",
    "Caesar", "Id.", "April.",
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

    lessons["16"] = {
        "id": "16",
        "title": "Ea res est Helvetiis enuntiata “The conspiracy betrayed”",
        "verses": "B.G. I.4.1",
        "passages": [
            tok("B.G. I.4.1", [
                ("Ea", "this (nom. sg. fem.)", " "), ("res", "matter / plot (nom. sg. fem.)", " "),
                ("est", "was / has been", " "), ("Helvetiis", "to the Helvetii (dat. pl.)", " "),
                ("per", "through (+ acc.)", " "), ("indicium", "informers / disclosure (acc. sg.)", " "),
                ("enuntiata", "reported (perf. pass. part. fem.)", ". "),
                ("Moribus", "by customs (abl. pl.)", " "), ("suis", "their own", " "),
                ("Orgetoricem", "Orgetorix (acc. sg.)", " "), ("ex", "from / in (+ abl.)", " "),
                ("vinculis", "chains (abl. pl.)", " "), ("causam", "case / defense (acc. sg.)", " "),
                ("dicere", "to plead / speak (pres. inf.)", " "),
                ("coegerunt", "they compelled (3rd pl. perf. of cogo)", "; "),
                ("damnatum", "if condemned (perf. pass. part. acc.)", " "),
                ("poenam", "punishment (acc. sg.)", " "), ("sequi", "to follow (pres. dep. inf.)", " "),
                ("oportebat", "it was required (3rd sg. impf.)", ", "),
                ("ut", "namely that", " "), ("igni", "by fire (abl. sg.)", " "),
                ("cremaretur", "he should be burned (3rd sg. impf. pass. subj.)", "."),
            ]),
        ],
        "words": [
            ["enuntio, -are", "report, disclose, reveal"],
            ["indicium, -i (n.)", "disclosure, information (per indicium = through informers)"],
            ["mos, moris (m.)", "custom, manner (moribus suis = according to their custom)"],
            ["vinculum, -i (n.)", "chain, bond (ex vinculis = in chains)"],
            ["causam dicere", "to plead one’s case (stand trial)"],
            ["cogo, cogere, coegi, coactus", "compel, force; collect, gather"],
            ["oportet, oportere (impers.)", "it is right, necessary, required"],
            ["ignis, -is (m., abl. igni)", "fire"],
            ["cremo, -are", "burn (to death)"],
        ],
        "chartExtra": [
            {
                "value": "perf_pass_c16",
                "label": "Perfect Passive Indicative (est enuntiata)",
                "columns": ["Form", "Breakdown & Meaning"],
                "rows": [
                    ["est enuntiata", "perf. pass. part. (fem. sg.) + est = “was reported”"],
                    ["coactus est", "perf. pass. part. (masc. sg.) + est = “was compelled”"],
                    ["facti sunt", "perf. pass. part. (masc. pl.) + sunt = “were made”"],
                ],
                "note": "In Latin, the perfect passive is a 2-word verb: 4th principal part (agreeing in gender/number with the subject) + sum.",
            }
        ],
        "rules": [
            {
                "title": "Idiom: ex vinculis causam dicere",
                "rule": "Literally “to speak his case out of chains” — under Helvetian law, a treason suspect had to stand trial in chains, and if convicted (damnatum) was burned at the stake (ut igni cremaretur).",
            },
            {
                "title": "Impersonal oportebat",
                "rule": "Oportebat (“it was required by law”) takes an accusative + infinitive: poenam sequi damnatum (“that punishment follow the condemned man”).",
            },
        ],
        "practiceTitle": "B.G. I.4.1",
        "practice": [
            choose("c16_1", "Exercise 1.1", "Ea res est Helvetiis per indicium enuntiata.",
                   ["This matter was reported to the Helvetii through informers.",
                    "The Helvetii announced this plan to the Romans.",
                    "Orgetorix revealed this matter to the Helvetii.",
                    "This plan was kept secret from the Helvetii."],
                   "This matter was reported to the Helvetii through informers."),
            choose("c16_2", "Exercise 1.2", "Moribus suis Orgetoricem ex vinculis causam dicere coegerunt.",
                   ["According to their custom they compelled Orgetorix to plead his case in chains.",
                    "They freed Orgetorix from chains according to their custom.",
                    "Orgetorix forced the Helvetii to speak in chains.",
                    "By their custom they banished Orgetorix without a trial."],
                   "According to their custom they compelled Orgetorix to plead his case in chains."),
            tiles("c16_3", "Exercise 2.1", "This matter was reported to the Helvetii.",
                  ["ea", "res", "est", "Helvetiis", "enuntiata"],
                  [[["ea", "res"]], [["est", "Helvetiis", "enuntiata"]]]),
            tiles("c16_4", "Exercise 2.2", "To plead his case in chains.",
                  ["ex", "vinculis", "causam", "dicere"],
                  [[["ex", "vinculis"]], [["causam", "dicere"]]]),
        ],
    }

    lessons["17"] = {
        "id": "17",
        "title": "Die constituta · Ad hominum milia decem “Orgetorix packs the court”",
        "verses": "B.G. I.4.2",
        "passages": [
            tok("B.G. I.4.2", [
                ("Die", "on the day (abl. sg. fem.)", " "),
                ("constituta", "appointed (perf. pass. part. abl. sg. fem.)", " "),
                ("causae", "of the case (gen. sg.)", " "), ("dictionis", "of pleading (gen. sg.)", " "),
                ("Orgetorix", "Orgetorix", " "), ("ad", "to (+ acc.)", " "),
                ("iudicium", "the trial (acc. sg.)", " "), ("omnem", "all (acc. sg.)", " "),
                ("suam", "his own", " "), ("familiam", "household / retainers (acc. sg.)", ", "),
                ("ad", "about / up to (+ acc.)", " "), ("hominum", "of men (part. gen. pl.)", " "),
                ("milia", "thousands (acc. pl. neut.)", " "), ("decem", "ten", ", "),
                ("undique", "from all sides (adv.)", " "), ("coegit", "gathered (3rd sg. perf.)", "."),
            ]),
        ],
        "words": [
            ["dies, diei (m./f.)", "day (feminine when meaning an appointed date!)"],
            ["constituo, -ere, -ui, -utus", "appoint, fix, decide"],
            ["iudicium, -i (n.)", "trial, court, judgment"],
            ["familia, -ae (f.)", "household, clan, body of retainers"],
            ["milia, milium (n. pl.)", "thousands (+ partitive genitive: hominum milia decem)"],
            ["undique", "from all sides, from everywhere"],
        ],
        "chartExtra": [
            {
                "value": "mille_c17",
                "label": "mille (“1,000”) vs. milia (“thousands”)",
                "columns": ["Form", "Grammar & Example"],
                "rows": [
                    ["Singular: mille (indecl. adj.)", "mille homines (“a thousand men”)"],
                    ["Plural: milia, milium (noun + gen.)", "hominum milia decem (“ten thousand [of] men”)"],
                ],
                "note": "In the plural, milia is a neuter noun taking a partitive genitive — literally “ten thousands of men.”",
            }
        ],
        "rules": [
            {
                "title": "Feminine dies for an Appointed Date",
                "rule": "Dies is usually masculine, but in the singular it becomes FEMININE (die constituta) when it refers to a fixed or appointed day (like a trial date).",
            },
            {
                "title": "Two Meanings of cogo",
                "rule": "In I.4.1, coegerunt meant “they compelled” (+ infinitive). Here in I.4.2, coegit means “he gathered together” (his 10,000 retainers) — both come from co- + ago (“drive together”).",
            },
        ],
        "practiceTitle": "B.G. I.4.2",
        "practice": [
            choose("c17_1", "Exercise 1.1", "Die constituta causae dictionis Orgetorix ad iudicium omnem suam familiam coegit.",
                   ["On the appointed day for pleading his case, Orgetorix gathered his entire household to the trial.",
                    "On the appointed day Orgetorix fled from the trial with his family.",
                    "The magistrates appointed a day for Orgetorix’s family to leave.",
                    "Orgetorix dismissed his entire household before the trial."],
                   "On the appointed day for pleading his case, Orgetorix gathered his entire household to the trial."),
            choose("c17_2", "Exercise 1.2", "Ad hominum milia decem undique coegit.",
                   ["He gathered about ten thousand men from all sides.",
                    "Ten men came from every side to accuse him.",
                    "He marched ten miles with his men.",
                    "About ten thousand men fled in all directions."],
                   "He gathered about ten thousand men from all sides."),
            tiles("c17_3", "Exercise 2.1", "On the appointed day.",
                  ["die", "constituta"],
                  [[["die", "constituta"]]]),
            tiles("c17_4", "Exercise 2.2", "He gathered about ten thousand men from all sides.",
                  ["ad", "hominum", "milia", "decem", "undique", "coegit"],
                  [[["ad", "hominum", "milia", "decem"]], [["undique", "coegit"]]]),
        ],
    }

    lessons["18"] = {
        "id": "18",
        "title": "Orgetorix mortuus est “Orgetorix’s mysterious death”",
        "verses": "B.G. I.4.3–4",
        "passages": [
            tok("B.G. I.4.3–4", [
                ("Cum", "when / while (+ subj.)", " "), ("civitas", "the state (nom. sg.)", " "),
                ("ob", "on account of (+ acc.)", " "), ("eam", "this", " "), ("rem", "thing (acc. sg.)", " "),
                ("incitata", "aroused / angered (perf. pass. part.)", " "),
                ("armis", "by arms (abl. pl.)", " "), ("ius", "right / authority (acc. sg. neut.)", " "),
                ("suum", "its own", " "), ("exequi", "to enforce (pres. dep. inf.)", " "),
                ("conaretur", "was trying (3rd sg. impf. dep. subj.)", ", "),
                ("Orgetorix", "Orgetorix", " "), ("mortuus", "died (perf. dep. part.)", " "),
                ("est", "(aux.)", "; "), ("neque", "and not", " "), ("abest", "is absent", " "),
                ("suspicio", "suspicion (nom. sg.)", ", "), ("ut", "as", " "),
                ("Helvetii", "the Helvetii", " "), ("arbitrantur", "believe (3rd pl. pres. dep.)", ", "),
                ("quin", "that (+ subj.)", " "), ("ipse", "he himself", " "),
                ("sibi", "for himself (dat. refl.)", " "), ("mortem", "death (acc. sg.)", " "),
                ("consciverit", "decreed / inflicted (3rd sg. perf. subj.)", "."),
            ]),
        ],
        "words": [
            ["cum (+ impf./plupf. subj.)", "when, since (narrative cum-clause)"],
            ["ob (+ acc.)", "on account of, because of"],
            ["ius, iuris (n.)", "right, law, authority"],
            ["conor, conari, conatus sum", "try, attempt (deponent)"],
            ["morior, mori, mortuus sum", "die (deponent)"],
            ["arbitror, -ari", "think, judge, believe (deponent)"],
            ["quin (+ subj. after neg. doubt)", "that"],
            ["mortem sibi consciscere", "to commit suicide (lit. “decree death for oneself”)"],
        ],
        "chartExtra": [
            {
                "value": "dep_c18",
                "label": "Deponent Verbs in This Passage",
                "columns": ["Deponent (Passive Form)", "Active Meaning"],
                "rows": [
                    ["exequi (inf.)", "to enforce, carry out"],
                    ["conaretur (impf. subj.)", "was trying"],
                    ["mortuus est (perf.)", "died (NOT “was died”)"],
                    ["arbitrantur (pres.)", "they think / believe"],
                ],
                "note": "Four deponent verbs in one sentence! Deponents look passive in form but translate actively.",
            }
        ],
        "rules": [
            {
                "title": "Narrative cum + Imperfect Subjunctive",
                "rule": "Cum civitas … exequi conaretur (“while the state was trying to enforce its authority”) uses cum + imperfect subjunctive to set the dramatic background for Orgetorix’s sudden death.",
            },
            {
                "title": "Quin + Subjunctive After Negative Doubt",
                "rule": "Neque abest suspicio quin ipse sibi mortem consciverit (“nor is suspicion lacking that he took his own life”) uses quin + perfect subjunctive after a negated expression of doubt.",
            },
        ],
        "practiceTitle": "B.G. I.4.3–4",
        "practice": [
            choose("c18_1", "Exercise 1.1", "Cum civitas armis ius suum exequi conaretur, Orgetorix mortuus est.",
                   ["While the state was trying to enforce its authority by arms, Orgetorix died.",
                    "After Orgetorix died, the state laid down its arms.",
                    "When the state surrendered its rights, Orgetorix fled.",
                    "Orgetorix tried to seize the state by arms and died in battle."],
                   "While the state was trying to enforce its authority by arms, Orgetorix died."),
            choose("c18_2", "Exercise 1.2", "Neque abest suspicio, ut Helvetii arbitrantur, quin ipse sibi mortem consciverit.",
                   ["Nor is suspicion lacking, as the Helvetii think, that he took his own life.",
                    "The Helvetii have no suspicion about how he died.",
                    "The Helvetii believe that his enemies killed him.",
                    "There is suspicion that he escaped from the Helvetii."],
                   "Nor is suspicion lacking, as the Helvetii think, that he took his own life."),
            tiles("c18_3", "Exercise 2.1", "Orgetorix died.",
                  ["Orgetorix", "mortuus", "est"],
                  [[["Orgetorix", "mortuus", "est"]]]),
            tiles("c18_4", "Exercise 2.2", "Nor is suspicion lacking, as the Helvetii think.",
                  ["neque", "abest", "suspicio", "ut", "Helvetii", "arbitrantur"],
                  [[["neque", "abest", "suspicio"]], [["ut", "Helvetii", "arbitrantur"]]]),
        ],
    }

    lessons["19"] = {
        "id": "19",
        "title": "Post eius mortem nihilo minus “Nevertheless, the march goes on”",
        "verses": "B.G. I.5.1",
        "passages": [
            tok("B.G. I.5.1", [
                ("Post", "after (+ acc.)", " "), ("eius", "his (gen. sg.)", " "),
                ("mortem", "death (acc. sg.)", " "), ("nihilo", "by nothing (abl. of degree)", " "),
                ("minus", "less (comp. adv.)", " "), ("Helvetii", "the Helvetii", " "),
                ("id", "that [thing] (acc. sg. neut.)", " "), ("quod", "which (acc. sg. neut.)", " "),
                ("constituerant", "they had decided (3rd pl. plupf.)", " "),
                ("facere", "to do (pres. inf.)", " "), ("conantur", "they attempt (3rd pl. pres. dep.)", ", "),
                ("ut", "namely that", " "), ("e", "out of (+ abl.)", " "),
                ("finibus", "territories (abl. pl.)", " "), ("suis", "their own", " "),
                ("exeant", "they may go forth (3rd pl. pres. subj. of exeo)", "."),
            ]),
        ],
        "words": [
            ["post (+ acc.)", "after"],
            ["nihilo minus", "nevertheless, nonetheless (lit. “less by nothing”)"],
            ["constituerant", "they had decided / resolved (pluperfect of constituo)"],
            ["facio, facere, feci, factus", "do, make"],
            ["exeo, exire (pres. subj. exeant)", "go out, depart, migrate"],
        ],
        "chartExtra": [
            {
                "value": "plupf_c19",
                "label": "Pluperfect Active Indicative (“had …”) — constituerant",
                "columns": ["Singular", "Plural"],
                "rows": [
                    ["1st constitueram", "constitueramus"],
                    ["2nd constitueras", "constitueratis"],
                    ["3rd constituerat", "constituerant (“they had decided”)"],
                ],
                "note": "Perfect stem (constitu-) + imperfect of sum (-eram, -eras, -erat, -eramus, -eratis, -erant) = Pluperfect (“had …”).",
            }
        ],
        "rules": [
            {
                "title": "Nihilo minus — Ablative of Degree of Difference",
                "rule": "Nihilo minus literally means “less by nothing” — i.e., “nonetheless / nevertheless.” Even with Orgetorix dead, the Helvetii push ahead with the migration.",
            },
            {
                "title": "Substantive Clause Explaining id",
                "rule": "Ut e finibus suis exeant (“namely, to depart from their territories”) unpacks what id quod constituerant (“that which they had decided”) refers to.",
            },
        ],
        "practiceTitle": "B.G. I.5.1",
        "practice": [
            choose("c19_1", "Exercise 1.1", "Post eius mortem nihilo minus Helvetii id quod constituerant facere conantur.",
                   ["After his death the Helvetii nevertheless try to do what they had decided.",
                    "After his death the Helvetii abandoned what they had decided.",
                    "Before his death Orgetorix decided to stay in their territory.",
                    "After his death the Helvetii feared to leave their borders."],
                   "After his death the Helvetii nevertheless try to do what they had decided."),
            choose("c19_2", "Exercise 1.2", "Ut e finibus suis exeant.",
                   ["Namely, to go forth from their own territories.",
                    "So that they might defend their own borders.",
                    "That they might return to their own territories.",
                    "In order to expand their own borders."],
                   "Namely, to go forth from their own territories."),
            tiles("c19_3", "Exercise 2.1", "After his death, nevertheless.",
                  ["post", "eius", "mortem", "nihilo", "minus"],
                  [[["post", "eius", "mortem"]], [["nihilo", "minus"]]]),
            tiles("c19_4", "Exercise 2.2", "To go forth from their own territories.",
                  ["ut", "e", "finibus", "suis", "exeant"],
                  [[["ut", "e", "finibus", "suis", "exeant"]]]),
        ],
    }

    lessons["20"] = {
        "id": "20",
        "title": "Oppida sua omnia incendunt “Burning their towns & grain”",
        "verses": "B.G. I.5.2–3",
        "passages": [
            tok("B.G. I.5.2–3", [
                ("Oppida", "towns (acc. pl. neut.)", " "), ("sua", "their own", " "),
                ("omnia", "all", ", "), ("numero", "in number (abl. of spec.)", " "),
                ("ad", "about (+ acc.)", " "), ("duodecim", "twelve", ", "),
                ("vicos", "villages (acc. pl.)", " "), ("ad", "about", " "),
                ("quadringentos", "four hundred", " "), ("incendunt", "they set fire to (3rd pl. pres.)", "; "),
                ("frumentum", "grain (acc. sg. neut.)", " "), ("omne", "all", ", "),
                ("praeter", "except (+ acc.)", " "), ("quod", "what", " "),
                ("secum", "with themselves", " "), ("portaturi", "about to carry (fut. act. part.)", " "),
                ("erant", "they were", ", "), ("comburunt", "they burn up (3rd pl. pres.)", ", "),
                ("ut", "so that (+ subj.)", " "), ("domum", "homeward (acc. no prep.)", " "),
                ("reditionis", "of returning (gen. sg.)", " "), ("spe", "hope (abl. sg.)", " "),
                ("sublata", "having been removed (abl. abs. of tollo)", " "),
                ("paratiores", "more ready (comp. nom. pl.)", " "), ("ad", "for (+ acc.)", " "),
                ("omnia", "all", " "), ("pericula", "dangers (acc. pl.)", " "),
                ("subeunda", "to be undergone (gerundive)", " "), ("essent", "they might be (3rd pl. impf. subj.)", "."),
            ]),
        ],
        "words": [
            ["oppidum, -i (n.)", "fortified town"],
            ["vicus, -i (m.)", "village"],
            ["incendo, -ere", "set fire to, burn"],
            ["frumentum, -i (n.)", "grain, corn"],
            ["comburo, -ere", "burn up completely"],
            ["spes, spei (f.)", "hope (spe sublata = with hope removed)"],
            ["tollo, tollere, sustuli, sublatus", "lift up; remove, take away"],
            ["periculum, -i (n.)", "danger, peril"],
            ["subeo, subire", "go under, undergo, face"],
        ],
        "chartExtra": [
            {
                "value": "abl_abs_c20",
                "label": "The Ablative Absolute (spe sublata)",
                "columns": ["Latin", "Literal → Natural English"],
                "rows": [
                    ["spe sublata", "“with hope removed” → “once hope was taken away”"],
                    ["die constituta", "“with the day fixed” → “on the appointed day”"],
                    ["data facultate", "“with opportunity given” → “if given the chance”"],
                ],
                "note": "A noun + participle in the ABLATIVE case forms an Ablative Absolute — Caesar’s favorite compact way to express time, cause, or condition.",
            }
        ],
        "rules": [
            {
                "title": "Scorched Earth: Burn the Boats!",
                "rule": "Burning 12 towns, 400 villages, and all leftover grain removes any hope of returning home (domum reditionis spe sublata) so every Helvetian will fight to the finish.",
            },
            {
                "title": "Active Periphrastic: portaturi erant",
                "rule": "Future active participle (-urus) + sum expresses intention: quod secum portaturi erant = “which they were going to carry with them.”",
            },
        ],
        "practiceTitle": "B.G. I.5.2–3",
        "practice": [
            choose("c20_1", "Exercise 1.1", "Oppida sua omnia, numero ad duodecim, vicos ad quadringentos incendunt.",
                   ["They set fire to all their towns, about twelve in number, and about four hundred villages.",
                    "They fortified twelve towns and four hundred villages against Caesar.",
                    "The Romans burned twelve Helvetian towns and four hundred villages.",
                    "They marched past twelve towns and four hundred villages."],
                   "They set fire to all their towns, about twelve in number, and about four hundred villages."),
            choose("c20_2", "Exercise 1.2", "Ut domum reditionis spe sublata paratiores ad omnia pericula subeunda essent.",
                   ["So that, with the hope of returning home removed, they might be more ready to face all dangers.",
                    "Because they hoped to return home after facing all dangers.",
                    "So that they might avoid all dangers and return home safely.",
                    "Although hope of returning home was gone, they feared the dangers."],
                   "So that, with the hope of returning home removed, they might be more ready to face all dangers."),
            tiles("c20_3", "Exercise 2.1", "They set fire to all their towns.",
                  ["oppida", "sua", "omnia", "incendunt"],
                  [[["oppida", "sua", "omnia"]], [["incendunt"]]]),
            tiles("c20_4", "Exercise 2.2", "With the hope of returning home removed.",
                  ["domum", "reditionis", "spe", "sublata"],
                  [[["domum", "reditionis"]], [["spe", "sublata"]]]),
        ],
    }

    lessons["21"] = {
        "id": "21",
        "title": "Erant omnino itinera duo “Two routes out of Switzerland”",
        "verses": "B.G. I.6.1",
        "passages": [
            tok("B.G. I.6.1", [
                ("Erant", "there were (3rd pl. impf.)", " "), ("omnino", "in all, altogether", " "),
                ("itinera", "routes / roads (nom. pl. neut.)", " "), ("duo", "two", ", "),
                ("quibus", "by which (abl. pl.)", " "), ("itineribus", "routes (abl. pl.)", " "),
                ("domo", "from home (abl. of separation, no prep.)", " "),
                ("exire", "to go out (pres. inf.)", " "),
                ("possent", "they could (3rd pl. impf. subj.)", ": "),
                ("unum", "one (nom. sg. neut.)", " "), ("per", "through (+ acc.)", " "),
                ("Sequanos", "the Sequani (acc. pl.)", ", "), ("angustum", "narrow (neut.)", " "),
                ("et", "and", " "), ("difficile", "difficult (neut.)", ", "),
                ("inter", "between (+ acc.)", " "), ("montem", "Mount (acc. sg.)", " "),
                ("Iuram", "Jura (acc. sg.)", " "), ("et", "and", " "),
                ("flumen", "the river (acc. sg.)", " "), ("Rhodanum", "Rhone (acc. sg.)", "."),
            ]),
        ],
        "words": [
            ["omnino", "altogether, in all, only"],
            ["iter, itineris (n., pl. itinera)", "road, route, march, journey"],
            ["domus, -us (f.; domo = from home)", "home, house"],
            ["possum, posse, potui", "be able, can"],
            ["angustus, -a, -um", "narrow, cramped"],
            ["difficilis, -e", "difficult, hard"],
        ],
        "chartExtra": [
            {
                "value": "domus_c21",
                "label": "Special Prepositionless Cases of domus (“home”)",
                "columns": ["Form", "Meaning (No Preposition!)"],
                "rows": [
                    ["domum (acc.)", "homeward / to home (I.5.3)"],
                    ["domo (abl.)", "from home (I.6.1)"],
                    ["domi (locative)", "at home"],
                ],
                "note": "Like city names (Romae, Romam, Roma), domus drops prepositions for motion to, from, or rest at home.",
            }
        ],
        "rules": [
            {
                "title": "Caesar’s Repetition of the Antecedent (itinera … quibus itineribus)",
                "rule": "Caesar frequently repeats the noun inside the relative clause (itinera duo, quibus itineribus…) for crystal-clear legal/military precision.",
            },
            {
                "title": "Irregular Neuter: iter, itineris",
                "rule": "Watch the stem change: nom./acc. singular iter, but genitive itineris and nominative/accusative plural itinera (source of English “itinerary”).",
            },
        ],
        "practiceTitle": "B.G. I.6.1",
        "practice": [
            choose("c21_1", "Exercise 1.1", "Erant omnino itinera duo, quibus itineribus domo exire possent.",
                   ["There were in all two routes by which they could leave home.",
                    "There were two rivers which blocked their way home.",
                    "They built two roads in order to return home.",
                    "Only two tribes could depart from home."],
                   "There were in all two routes by which they could leave home."),
            choose("c21_2", "Exercise 1.2", "Unum per Sequanos, angustum et difficile, inter montem Iuram et flumen Rhodanum.",
                   ["One through the Sequani, narrow and difficult, between Mount Jura and the Rhone River.",
                    "One through the Sequani, wide and easy, across the Rhone.",
                    "One beyond Mount Jura into the territory of the Belgae.",
                    "The Sequani guarded the narrow bridge over the Rhone."],
                   "One through the Sequani, narrow and difficult, between Mount Jura and the Rhone River."),
            tiles("c21_3", "Exercise 2.1", "There were in all two routes.",
                  ["erant", "omnino", "itinera", "duo"],
                  [[["erant", "omnino", "itinera", "duo"]]]),
            tiles("c21_4", "Exercise 2.2", "Between Mount Jura and the Rhone River.",
                  ["inter", "montem", "Iuram", "et", "flumen", "Rhodanum"],
                  [[["inter", "montem", "Iuram"]], [["et", "flumen", "Rhodanum"]]]),
        ],
    }

    lessons["22"] = {
        "id": "22",
        "title": "Alterum per provinciam nostram · Genava “The easier road & Geneva”",
        "verses": "B.G. I.6.2–3",
        "passages": [
            tok("B.G. I.6.2–3", [
                ("Alterum", "the other [route] (nom. sg. neut.)", " "),
                ("per", "through (+ acc.)", " "), ("provinciam", "province (acc. sg.)", " "),
                ("nostram", "our [Roman]", ", "), ("multo", "by much (abl. of degree)", " "),
                ("facilius", "easier (comp. neut.)", " "), ("atque", "and", " "),
                ("expeditius", "more unobstructed (comp. neut.)", ". "),
                ("Extremum", "the farthest (nom. sg. neut.)", " "),
                ("oppidum", "town (nom. sg. neut.)", " "),
                ("Allobrogum", "of the Allobroges (gen. pl.)", " "), ("est", "is", " "),
                ("proximumque", "and nearest (+ dat.)", " "),
                ("Helvetiorum", "of the Helvetii (gen. pl.)", " "),
                ("finibus", "to the borders (dat. pl.)", " "), ("Genava", "Geneva (nom. sg.)", ". "),
                ("Ex", "from (+ abl.)", " "), ("eo", "that", " "), ("oppido", "town (abl. sg.)", " "),
                ("pons", "a bridge (nom. sg.)", " "), ("ad", "to (+ acc.)", " "),
                ("Helvetios", "the Helvetii (acc. pl.)", " "), ("pertinet", "extends / reaches (3rd sg. pres.)", "."),
            ]),
        ],
        "words": [
            ["alter, altera, alterum", "the other (of two)"],
            ["multo (+ comparative)", "much (more) — ablative of degree of difference"],
            ["facilis, -e (comp. neut. facilius)", "easy"],
            ["expeditus, -a, -um (comp. expeditius)", "unencumbered, open, unobstructed"],
            ["extremus, -a, -um", "farthest, outermost"],
            ["Genava, -ae (f.)", "Geneva"],
            ["pons, pontis (m.)", "bridge"],
        ],
        "chartExtra": [
            {
                "value": "comp_neut_c22",
                "label": "Neuter Comparative Adjectives (-ius)",
                "columns": ["Positive", "Neuter Comparative (with iter)"],
                "rows": [
                    ["facilis (easy)", "facilius (“easier”)"],
                    ["expeditus (open)", "expeditius (“more unobstructed”)"],
                    ["multo facilius", "“easier by much” → “much easier”"],
                ],
                "note": "Masculine/feminine comparatives end in -ior; NEUTER singular comparatives end in -ius (agreeing with neuter iter).",
            }
        ],
        "rules": [
            {
                "title": "Unum … Alterum (“The One … The Other”)",
                "rule": "Latin distinguishes alius (“another of many”) from alter (“the other of two”) — matching itinera duo (“two routes”).",
            },
            {
                "title": "Strategic Geography: The Bridge at Geneva",
                "rule": "In 11 words (Ex eo oppido pons ad Helvetios pertinet), Caesar sets up the exact chokepoint he is about to destroy in the very next chapter!",
            },
        ],
        "practiceTitle": "B.G. I.6.2–3",
        "practice": [
            choose("c22_1", "Exercise 1.1", "Alterum per provinciam nostram, multo facilius atque expeditius.",
                   ["The other route was through our province, much easier and more unobstructed.",
                    "The other route through our province was narrower and harder.",
                    "Both routes ran through our Roman province.",
                    "The Allobroges closed the easier route through our province."],
                   "The other route was through our province, much easier and more unobstructed."),
            choose("c22_2", "Exercise 1.2", "Ex eo oppido pons ad Helvetios pertinet.",
                   ["From that town a bridge extends to the Helvetii.",
                    "The Helvetii built a bridge into that town.",
                    "Outside that town the bridge collapsed.",
                    "A road runs from the bridge to our province."],
                   "From that town a bridge extends to the Helvetii."),
            tiles("c22_3", "Exercise 2.1", "Much easier and more unobstructed.",
                  ["multo", "facilius", "atque", "expeditius"],
                  [[["multo", "facilius", "atque", "expeditius"]]]),
            tiles("c22_4", "Exercise 2.2", "From that town a bridge extends to the Helvetii.",
                  ["ex", "eo", "oppido", "pons", "ad", "Helvetios", "pertinet"],
                  [[["ex", "eo", "oppido"]], [["pons", "ad", "Helvetios", "pertinet"]]]),
        ],
    }

    lessons["23"] = {
        "id": "23",
        "title": "Caesari cum id nuntiatum esset “Enter Julius Caesar!”",
        "verses": "B.G. I.7.1",
        "passages": [
            tok("B.G. I.7.1", [
                ("Caesari", "to Caesar (dat. sg.)", " "), ("cum", "when (+ subj.)", " "),
                ("id", "this (nom. sg. neut.)", " "), ("nuntiatum", "reported (perf. pass. part.)", " "),
                ("esset", "had been (3rd sg. plupf. subj.)", ", "),
                ("eos", "that they (acc. pl. subject of inf.)", " "), ("per", "through", " "),
                ("provinciam", "province", " "), ("nostram", "our", " "),
                ("iter", "march / journey (acc. sg.)", " "), ("facere", "to make (pres. inf.)", " "),
                ("conari", "were attempting (pres. dep. inf.)", ", "),
                ("maturat", "he hastens (3rd sg. hist. pres.)", " "), ("ab", "from (+ abl.)", " "),
                ("urbe", "the city [Rome] (abl. sg.)", " "),
                ("proficisci", "to set out (pres. dep. inf.)", " "), ("et", "and", " "),
                ("quam", "as … as possible", " "), ("maximis", "greatest (superl. abl. pl.)", " "),
                ("potest", "he can (3rd sg. pres.)", " "), ("itineribus", "by marches (abl. pl.)", " "),
                ("in", "into (+ acc.)", " "), ("Galliam", "Gaul (acc. sg.)", " "),
                ("ulteriorem", "Farther [Transalpine] (comp. acc.)", " "),
                ("contendit", "he hurries / presses on (3rd sg. pres.)", "."),
            ]),
        ],
        "words": [
            ["nuntio, -are", "report, announce"],
            ["iter facere", "to march, make a journey"],
            ["maturo, -are (+ inf.)", "hasten, hurry (to do X)"],
            ["urbs, urbis (f.)", "city (ab urbe = from Rome!)"],
            ["proficiscor, proficisci, profectus sum", "set out, depart (deponent)"],
            ["quam + superlative (+ possum)", "as … as possible (quam maximis potest itineribus)"],
            ["ulterior, ulterius", "farther (Gallia ulterior = Transalpine Gaul)"],
            ["contendo, -ere", "hurry, press on, strive"],
        ],
        "chartExtra": [
            {
                "value": "quam_superl_c23",
                "label": "quam + Superlative (“As … As Possible”)",
                "columns": ["Latin", "English"],
                "rows": [
                    ["quam maximis potest itineribus", "by the longest marches he can (forced marches)"],
                    ["quam maximum potest numerum", "as large a number as possible (I.7.2)"],
                    ["quam celerrime", "as quickly as possible"],
                ],
                "note": "Quam + superlative (with or without a form of possum) is Caesar’s signature idiom for maximum speed or scale.",
            }
        ],
        "rules": [
            {
                "title": "Caesar Speaks of Himself in the Third Person",
                "rule": "Here in I.7.1 is the very first mention of Caesar himself in the Gallic War — placed dramatically as the first word of the sentence (Caesari) in the objective 3rd person!",
            },
            {
                "title": "Ab urbe = “From Rome”",
                "rule": "For a Roman, urbs without a name always means Rome. Plutarch records that Caesar covered ~700 miles from Rome to Geneva in just eight days!",
            },
        ],
        "practiceTitle": "B.G. I.7.1",
        "practice": [
            choose("c23_1", "Exercise 1.1", "Caesari cum id nuntiatum esset, maturat ab urbe proficisci.",
                   ["When this had been reported to Caesar, he hastens to set out from Rome.",
                    "When Caesar reported this, the senate set out from the city.",
                    "Before this was reported, Caesar had already reached Rome.",
                    "Caesar delayed setting out from the city when he heard the news."],
                   "When this had been reported to Caesar, he hastens to set out from Rome."),
            choose("c23_2", "Exercise 1.2", "Et quam maximis potest itineribus in Galliam ulteriorem contendit.",
                   ["And by the longest marches he can, he hurries into Farther Gaul.",
                    "And he marched slowly through Farther Gaul.",
                    "And he sent the largest army possible out of Gaul.",
                    "And he remained in Nearer Gaul for as long as possible."],
                   "And by the longest marches he can, he hurries into Farther Gaul."),
            tiles("c23_3", "Exercise 2.1", "He hastens to set out from Rome.",
                  ["maturat", "ab", "urbe", "proficisci"],
                  [[["maturat"]], [["ab", "urbe", "proficisci"]]]),
            tiles("c23_4", "Exercise 2.2", "He hurries into Farther Gaul.",
                  ["in", "Galliam", "ulteriorem", "contendit"],
                  [[["in", "Galliam", "ulteriorem"]], [["contendit"]]]),
        ],
    }

    lessons["24"] = {
        "id": "24",
        "title": "Pontem iubet rescindi “One legion — cut the bridge!”",
        "verses": "B.G. I.7.2",
        "passages": [
            tok("B.G. I.7.2", [
                ("Provinciae", "upon the province (dat. sg.)", " "), ("toti", "whole (dat. sg.)", " "),
                ("quam", "as … as possible", " "), ("maximum", "largest (superl. acc.)", " "),
                ("potest", "he can", " "), ("militum", "of soldiers (gen. pl.)", " "),
                ("numerum", "number (acc. sg.)", " "), ("imperat", "he levies / orders (3rd sg. pres.)", " "),
                ("(erat", "(there was", " "), ("omnino", "in all", " "), ("in", "in", " "),
                ("Gallia", "Gaul", " "), ("ulteriore", "Farther (abl. sg.)", " "),
                ("legio", "legion (nom. sg. fem.)", " "), ("una),", "one),", " "),
                ("pontem", "the bridge (acc. sg.)", ", "), ("qui", "which", " "),
                ("erat", "was", " "), ("ad", "at / near (+ acc.)", " "),
                ("Genavam", "Geneva (acc. sg.)", ", "), ("iubet", "he orders (3rd sg. pres.)", " "),
                ("rescindi", "to be cut down / destroyed (pres. pass. inf.)", "."),
            ]),
        ],
        "words": [
            ["totus, -a, -um (dat. toti)", "whole, entire (irregular -ius/-i declension)"],
            ["miles, militis (m.)", "soldier"],
            ["impero, -are (+ dat. + acc.)", "order, levy, demand (something from someone)"],
            ["legio, legionis (f.)", "legion (~4,000–5,000 Roman infantry)"],
            ["iubeo, iubere (+ acc. + inf.)", "order, command"],
            ["rescindo, -ere (pass. inf. rescindi)", "cut down, tear down, destroy"],
        ],
        "chartExtra": [
            {
                "value": "iubeo_impero_c24",
                "label": "impero vs. iubeo (“Order”)",
                "columns": ["Verb", "Construction in I.7.2"],
                "rows": [
                    ["impero", "+ DATIVE (provinciae toti) + ACCUSATIVE (numerum)"],
                    ["iubeo", "+ ACCUSATIVE (pontem) + INFINITIVE (rescindi)"],
                ],
                "note": "Both mean “order,” right next to each other in one sentence — impero takes dative, while iubeo takes accusative + infinitive!",
            }
        ],
        "rules": [
            {
                "title": "Present Passive Infinitive (-i in 3rd Conjugation)",
                "rule": "Active rescindere (“to cut down”) becomes passive rescindi (“to be cut down”) — pontem iubet rescindi literally means “he orders the bridge to be cut down.”",
            },
            {
                "title": "Irregular -ius / -i Adjectives (totus)",
                "rule": "Nine common adjectives (UNUS NAUTA: unus, nullus, ullus, solus, neuter, alius, uter, totus, alter) have genitive -ius and dative -i in all genders — hence provinciae toti.",
            },
        ],
        "practiceTitle": "B.G. I.7.2",
        "practice": [
            choose("c24_1", "Exercise 1.1", "Erat omnino in Gallia ulteriore legio una.",
                   ["There was in all only one legion in Farther Gaul.",
                    "Every legion in Farther Gaul was stationed at Geneva.",
                    "There was one Helvetian legion in Gaul.",
                    "Caesar brought one legion across the Alps."],
                   "There was in all only one legion in Farther Gaul."),
            choose("c24_2", "Exercise 1.2", "Pontem, qui erat ad Genavam, iubet rescindi.",
                   ["He orders the bridge which was at Geneva to be cut down.",
                    "He orders a new bridge to be built at Geneva.",
                    "He crosses the bridge which was at Geneva.",
                    "The Helvetii ordered the bridge at Geneva to be burned."],
                   "He orders the bridge which was at Geneva to be cut down."),
            tiles("c24_3", "Exercise 2.1", "There was in all one legion in Farther Gaul.",
                  ["erat", "omnino", "in", "Gallia", "ulteriore", "legio", "una"],
                  [[["erat", "omnino"]], [["in", "Gallia", "ulteriore"]], [["legio", "una"]]]),
            tiles("c24_4", "Exercise 2.2", "He orders the bridge to be cut down.",
                  ["pontem", "iubet", "rescindi"],
                  [[["pontem", "iubet", "rescindi"]]]),
        ],
    }

    lessons["25"] = {
        "id": "25",
        "title": "Diem se ad deliberandum sumpturum “Stalling until the Ides of April”",
        "verses": "B.G. I.7.3, 5",
        "passages": [
            tok("B.G. I.7.3, 5", [
                ("Ubi", "when", " "), ("de", "concerning (+ abl.)", " "), ("eius", "his", " "),
                ("adventu", "arrival (abl. sg.)", " "), ("Helvetii", "the Helvetii", " "),
                ("certiores", "more certain (comp. nom. pl.)", " "),
                ("facti", "made (perf. pass. part.)", " "), ("sunt", "were", ", "),
                ("legatos", "envoys (acc. pl.)", " "), ("ad", "to (+ acc.)", " "),
                ("eum", "him", " "), ("mittunt", "they send (3rd pl. pres.)", ". "),
                ("Legatis", "to the envoys (dat. pl.)", " "),
                ("respondit", "he replied (3rd sg. perf.)", " "), ("diem", "time / a day (acc. sg.)", " "),
                ("se", "that he (refl. acc.)", " "), ("ad", "for (+ acc.)", " "),
                ("deliberandum", "deliberating (gerund acc.)", " "),
                ("sumpturum", "would take (fut. act. inf., esse omitted)", ": "),
                ("si", "if", " "), ("quid", "anything (indef. after si)", " "),
                ("vellent", "they wanted (3rd pl. impf. subj. of volo)", ", "),
                ("ad", "by / on (+ acc.)", " "), ("Id.", "the Ides [13th]", " "),
                ("April.", "of April", " "),
                ("reverterentur", "they should return (3rd pl. impf. dep. subj.)", "."),
            ]),
        ],
        "words": [
            ["adventus, -us (m.)", "arrival, approach (4th decl.)"],
            ["certiorem facere (pass. certior fieri)", "to inform (pass.: to be informed)"],
            ["legatus, -i (m.)", "envoy, ambassador; lieutenant"],
            ["respondeo, -ere, respondi", "reply, answer"],
            ["delibero, -are (gerund: ad deliberandum)", "deliberate, consider"],
            ["sumo, sumere, sumpsi, sumptus", "take (diem sumere = take time)"],
            ["revertor, reverti", "return, come back (deponent)"],
        ],
        "chartExtra": [
            {
                "value": "si_quis_c25",
                "label": "The “Ali-” Rule: si quid = “if anything”",
                "columns": ["Phrase", "Meaning"],
                "rows": [
                    ["si quis / si quid", "if anyone / if anything (aliquis drops ali-!)"],
                    ["nisi quid", "unless anything"],
                    ["ne quid", "lest anything"],
                ],
                "note": "Classic Latin mnemonic: “After si, nisi, num, and ne, all the ali-’s go away!” So si quid vellent = “if they wanted anything.”",
            }
        ],
        "rules": [
            {
                "title": "Idiom: certiores facti sunt (“Were Informed”)",
                "rule": "Literally “were made more certain” — Caesar’s most frequent idiom for receiving intelligence (de eius adventu certiores facti sunt = “they were informed of his arrival”).",
            },
            {
                "title": "Caesar Buys Two Weeks of Time",
                "rule": "With only one legion at Geneva, Caesar tells the envoys he will take time to deliberate (diem se ad deliberandum sumpturum [esse]) and tells them to return on April 13 — using those two weeks to fortify the entire 19-mile Rhone bank!",
            },
        ],
        "practiceTitle": "B.G. I.7.3, 5",
        "practice": [
            choose("c25_1", "Exercise 1.1", "Ubi de eius adventu Helvetii certiores facti sunt, legatos ad eum mittunt.",
                   ["When the Helvetii were informed of his arrival, they send envoys to him.",
                    "When Caesar arrived, he sent envoys to the Helvetii.",
                    "The Helvetii did not know of his arrival until the envoys returned.",
                    "Because they feared his arrival, the Helvetii fled from Geneva."],
                   "When the Helvetii were informed of his arrival, they send envoys to him."),
            choose("c25_2", "Exercise 1.2", "Legatis respondit diem se ad deliberandum sumpturum.",
                   ["He replied to the envoys that he would take time to deliberate.",
                    "The envoys replied that they had no time to deliberate.",
                    "He promised the envoys a day of safe passage.",
                    "He refused to reply to the envoys before April."],
                   "He replied to the envoys that he would take time to deliberate."),
            tiles("c25_3", "Exercise 2.1", "They send envoys to him.",
                  ["legatos", "ad", "eum", "mittunt"],
                  [[["legatos", "ad", "eum", "mittunt"]]]),
            tiles("c25_4", "Exercise 2.2", "He replied that he would take time for deliberating.",
                  ["respondit", "diem", "se", "ad", "deliberandum", "sumpturum"],
                  [[["respondit"]], [["diem", "se", "ad", "deliberandum", "sumpturum"]]]),
        ],
    }

    extra_map = [
        {"lesson": "XVI", "verses": "B.G. I.4.1", "about": "ea res est enuntiata — perf. passive, ex vinculis, oportebat", "status": "Ready"},
        {"lesson": "XVII", "verses": "B.G. I.4.2", "about": "die constituta · milia decem — feminine dies, partitive genitive", "status": "Ready"},
        {"lesson": "XVIII", "verses": "B.G. I.4.3–4", "about": "Orgetorix mortuus est — narrative cum, deponents, quin + subj.", "status": "Ready"},
        {"lesson": "XIX", "verses": "B.G. I.5.1", "about": "post eius mortem nihilo minus — pluperfect, ut + exeant", "status": "Ready"},
        {"lesson": "XX", "verses": "B.G. I.5.2–3", "about": "oppida sua incendunt — ablative absolute (spe sublata), gerundive", "status": "Ready"},
        {"lesson": "XXI", "verses": "B.G. I.6.1", "about": "erant omnino itinera duo — iter/itinera, domo without prep.", "status": "Ready"},
        {"lesson": "XXII", "verses": "B.G. I.6.2–3", "about": "multo facilius · Genava — neuter comparatives, the bridge", "status": "Ready"},
        {"lesson": "XXIII", "verses": "B.G. I.7.1", "about": "Caesari cum id nuntiatum esset — enter Caesar, quam + superlative", "status": "Ready"},
        {"lesson": "XXIV", "verses": "B.G. I.7.2", "about": "pontem iubet rescindi — impero vs. iubeo, passive infinitive", "status": "Ready"},
        {"lesson": "XXV", "verses": "B.G. I.7.3, 5", "about": "certiores facti sunt · ad deliberandum — gerund, si quid, stalling", "status": "Ready"},
    ]

    data["johnLessons"] = [str(i) for i in range(1, 26)]
    data["unitMap"] = data["unitMap"][:15] + extra_map
    data["summary"] = "25-lesson inductive Classical Latin workbook covering Julius Caesar’s De Bello Gallico I.1–7 (Harper & Burgess, 1888)."

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    total_ex = sum(len(l["practice"]) for l in lessons.values())
    total_w = len({w[0] for l in lessons.values() for w in l["words"]})
    print(f"Extended {PATH}: {len(lessons)} lessons, {total_ex} exercises, {total_w} unique vocab words.")


if __name__ == "__main__":
    main()
