#!/usr/bin/env python3
"""
Extend workbook/data/caesar_unit1.json with Batch 1 of the remaining Helvetian War:
Lessons 26–32 (B.G. I.8–14: Rhone Wall, Dumnorix, Santones, Aeduan Appeal,
Battle of the Arar, Divico's Embassy, and Caesar's Reply).
"""
import json

PATH = "/Users/babble/.gemini/antigravity/scratch/gallicantus-classics/workbook/data/caesar_unit1.json"

PROPER = {
    "Gallia", "Galliae", "Galliam", "Belgae", "Aquitani", "Celtae", "Galli",
    "Garumna", "Matrona", "Sequana", "Helvetii", "Helvetiis", "Helvetiorum",
    "Helvetios", "Germani", "Germanis", "Rhenus", "Rhenum", "Orgetorix",
    "Orgetoricem", "Orgetorigis", "Rhodanus", "Rhodanum", "Iura", "Iuram",
    "Sequanos", "Sequanis", "Sequanorum", "Allobrogum", "Allobrogibus",
    "Genava", "Genavam", "Caesari", "Caesar", "Caesarem", "Dumnorigem",
    "Haeduum", "Haedui", "Haeduorum", "Santonum", "Arar", "Arari", "Ararim",
    "Romani", "Divico", "XX",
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

    lessons["26"] = {
        "id": "26",
        "title": "Eo opere perfecto praesidia disponit “The 19-mile Rhone wall”",
        "verses": "B.G. I.8.2",
        "passages": [
            tok("B.G. I.8.2", [
                ("Eo", "this", " "), ("opere", "work / fortification (abl. sg. neut.)", " "),
                ("perfecto", "having been completed (abl. abs.)", " "),
                ("praesidia", "garrisons (acc. pl. neut.)", " "),
                ("disponit", "he stations at intervals (3rd sg. pres.)", ", "),
                ("castella", "redoubts / forts (acc. pl. neut.)", " "),
                ("communit", "he fortifies strongly (3rd sg. pres.)", ", "),
                ("quo", "so that (with comparative)", " "), ("facilius", "more easily (comp. adv.)", ", "),
                ("si", "if", " "), ("se", "himself (abl. abs.)", " "),
                ("invito", "unwilling (abl. sg.)", " "), ("transire", "to cross (pres. inf.)", " "),
                ("conentur", "they should try (3rd pl. pres. dep. subj.)", ", "),
                ("prohibere", "to stop / prevent (pres. inf.)", " "),
                ("possit", "he might be able (3rd sg. pres. subj.)", "."),
            ]),
        ],
        "words": [
            ["opus, operis (n.)", "work, engineering fortification"],
            ["perficio, -ere, -feci, -fectus", "finish, complete"],
            ["praesidium, -i (n.)", "garrison, guard post"],
            ["dispono, -ere", "station at intervals, post"],
            ["castellum, -i (n.)", "fort, redoubt"],
            ["invitus, -a, -um", "unwilling (se invito = against his will)"],
            ["prohibeo, -ere", "keep off, prevent, stop"],
        ],
        "chartExtra": [
            {
                "value": "quo_comp_c26",
                "label": "Purpose with Comparative: quo + Comparative + Subjunctive",
                "columns": ["Standard Purpose", "With a Comparative"],
                "rows": [
                    ["ut prohibere possit", "“so that he may be able to stop them”"],
                    ["quo facilius prohibere possit", "“so that he may MORE EASILY stop them”"],
                ],
                "note": "Whenever a purpose clause contains a comparative (like facilius), Latin replaces ut with quo (“by which the more easily”).",
            }
        ],
        "rules": [
            {
                "title": "Ablative Absolute Without a Participle (se invito)",
                "rule": "Because Latin has no present participle of sum, two nouns or a pronoun + adjective form an ablative absolute on their own: se invito = “with himself unwilling” → “against his will.”",
            },
            {
                "title": "Roman Military Engineering",
                "rule": "In under two weeks, Caesar’s single legion built a 19-mile wall 16 feet high with a ditch from Lake Geneva to Mount Jura — completely sealing the Rhone route.",
            },
        ],
        "practiceTitle": "B.G. I.8.2",
        "practice": [
            choose("c26_1", "Exercise 1.1", "Eo opere perfecto praesidia disponit, castella communit.",
                   ["When this work was completed, he stations garrisons and fortifies redoubts.",
                    "Before finishing the work, he withdrew his garrisons from the forts.",
                    "The Helvetii destroyed his work and captured the redoubts.",
                    "He ordered the garrisons to abandon the fortifications."],
                   "When this work was completed, he stations garrisons and fortifies redoubts."),
            choose("c26_2", "Exercise 1.2", "Quo facilius, si se invito transire conentur, prohibere possit.",
                   ["So that he might more easily stop them if they should try to cross against his will.",
                    "So that they might more easily cross the river with his permission.",
                    "Because he was unable to prevent them from crossing.",
                    "If they crossed against his will, he would retreat to the forts."],
                   "So that he might more easily stop them if they should try to cross against his will."),
            tiles("c26_3", "Exercise 2.1", "When this work was completed, he stations garrisons.",
                  ["eo", "opere", "perfecto", "praesidia", "disponit"],
                  [[["eo", "opere", "perfecto"]], [["praesidia", "disponit"]]]),
            tiles("c26_4", "Exercise 2.2", "If they try to cross against his will.",
                  ["si", "se", "invito", "transire", "conentur"],
                  [[["si"]], [["se", "invito"]], [["transire", "conentur"]]]),
        ],
    }

    lessons["27"] = {
        "id": "27",
        "title": "Una per Sequanos via · Dumnorix “The narrow pass & Dumnorix”",
        "verses": "B.G. I.9.1–2",
        "passages": [
            tok("B.G. I.9.1–2", [
                ("Relinquebatur", "there remained (3rd sg. impf. pass.)", " "), ("una", "one [only]", " "),
                ("per", "through (+ acc.)", " "), ("Sequanos", "the Sequani", " "),
                ("via", "road / route (nom. sg. fem.)", ", "), ("qua", "by which (abl. sg. fem.)", " "),
                ("Sequanis", "the Sequani (abl. abs.)", " "), ("invitis", "unwilling (abl. pl.)", " "),
                ("propter", "on account of (+ acc.)", " "), ("angustias", "the narrow pass (acc. pl.)", " "),
                ("ire", "to go (pres. inf. of eo)", " "), ("non", "not", " "),
                ("poterant", "they were able (3rd pl. impf.)", ". "),
                ("His", "these [Sequani] (dat. pl.)", " "), ("cum", "since (+ subj.)", " "),
                ("sua", "of their own", " "), ("sponte", "accord (abl. sg.)", " "),
                ("persuadere", "to persuade (+ dat.)", " "), ("non", "not", " "),
                ("possent", "they could (3rd pl. impf. subj.)", ", "),
                ("legatos", "envoys", " "), ("ad", "to", " "), ("Dumnorigem", "Dumnorix (acc. sg.)", " "),
                ("Haeduum", "the Aeduan (acc. sg.)", " "), ("mittunt", "they send", "."),
            ]),
        ],
        "words": [
            ["relinquo, -ere (pass. relinquebatur)", "leave behind; pass.: remain"],
            ["via, -ae (f.)", "way, road, route"],
            ["angustiae, -arum (f. pl.)", "narrow pass, defile"],
            ["eo, ire, ii", "go"],
            ["sua sponte", "by their own influence / on their own"],
            ["impetro, -are", "obtain a request, get permission"],
        ],
        "chartExtra": [
            {
                "value": "cum_causal_c27",
                "label": "Causal cum + Subjunctive (“Since / Because”)",
                "columns": ["Latin", "Meaning"],
                "rows": [
                    ["cum persuadere non possent", "“since they could not persuade them”"],
                    ["cum se defendere non possent", "“since they could not defend themselves” (I.11)"],
                ],
                "note": "Cum + subjunctive often expresses CAUSE (“since”) as well as time (“when”).",
            }
        ],
        "rules": [
            {
                "title": "Blocked at the Rhone, Plan B Begins",
                "rule": "With Caesar’s wall blocking the southern road, only the narrow pass through the Sequani remained (una per Sequanos via) — so the Helvetii hire Dumnorix, a powerful Aeduan noble married to Orgetorix’s daughter, to broker passage.",
            },
            {
                "title": "Persuadeo + Dative (His persuadere)",
                "rule": "Remember: persuadeo takes the DATIVE of the person persuaded (his = “the Sequani”), never the accusative.",
            },
        ],
        "practiceTitle": "B.G. I.9.1–2",
        "practice": [
            choose("c27_1", "Exercise 1.1", "Relinquebatur una per Sequanos via, qua Sequanis invitis ire non poterant.",
                   ["There remained only one route through the Sequani, by which they could not go against the Sequani’s will.",
                    "Two easy roads remained through the Sequani.",
                    "The Sequani opened one route willingly for the Helvetii.",
                    "They abandoned the route through the Sequani."],
                   "There remained only one route through the Sequani, by which they could not go against the Sequani’s will."),
            choose("c27_2", "Exercise 1.2", "His cum sua sponte persuadere non possent, legatos ad Dumnorigem Haeduum mittunt.",
                   ["Since they could not persuade them on their own, they send envoys to Dumnorix the Aeduan.",
                    "Because Dumnorix persuaded them, they sent envoys to Caesar.",
                    "Since they persuaded the Sequani, they dismissed Dumnorix.",
                    "Dumnorix sent envoys to the Helvetii on his own accord."],
                   "Since they could not persuade them on their own, they send envoys to Dumnorix the Aeduan."),
            tiles("c27_3", "Exercise 2.1", "There remained one route through the Sequani.",
                  ["relinquebatur", "una", "per", "Sequanos", "via"],
                  [[["relinquebatur"]], [["una", "per", "Sequanos", "via"]]]),
            tiles("c27_4", "Exercise 2.2", "They send envoys to Dumnorix the Aeduan.",
                  ["legatos", "ad", "Dumnorigem", "Haeduum", "mittunt"],
                  [[["legatos"]], [["ad", "Dumnorigem", "Haeduum"]], [["mittunt"]]]),
        ],
    }

    lessons["28"] = {
        "id": "28",
        "title": "Caesari renuntiatur “Helvetian threat & five legions”",
        "verses": "B.G. I.10.1–2",
        "passages": [
            tok("B.G. I.10.1–2", [
                ("Caesari", "to Caesar (dat. sg.)", " "),
                ("renuntiatur", "it is reported back (3rd sg. pres. pass.)", " "),
                ("Helvetiis", "to the Helvetii (dat. of possessor)", " "),
                ("esse", "that there is (pres. inf.)", " "), ("in", "in", " "),
                ("animo", "mind (abl. sg.)", " "), ("iter", "a march (acc. sg.)", " "),
                ("in", "into (+ acc.)", " "), ("Santonum", "of the Santones (gen. pl.)", " "),
                ("fines", "territories (acc. pl.)", " "), ("facere", "to make", ". "),
                ("Id", "this (nom. sg.)", " "), ("si", "if", " "),
                ("fieret", "should happen (3rd sg. impf. subj. of fio)", ", "),
                ("intellegebat", "he realized (3rd sg. impf.)", " "),
                ("magno", "great", " "), ("cum", "with (+ abl.)", " "),
                ("periculo", "danger (abl. sg.)", " "), ("provinciae", "to the province (gen./dat.)", " "),
                ("futurum", "that it would be (fut. inf. of sum)", "."),
            ]),
        ],
        "words": [
            ["renuntio, -are", "report back, bring back word"],
            ["esse in animo (+ dat.)", "to intend, have in mind"],
            ["fio, fieri (impf. subj. fieret)", "happen, become, be made"],
            ["intellego, -ere", "understand, realize"],
            ["futurum [esse]", "that it would be (future infinitive of sum)"],
            ["bellicosus, -a, -um", "warlike, fierce in war"],
        ],
        "chartExtra": [
            {
                "value": "in_animo_c28",
                "label": "Idiom: mihi est in animo (“I Intend”)",
                "columns": ["Direct Form", "Indirect Discourse (I.10.1)"],
                "rows": [
                    ["Helvetiis est in animo iter facere", "Helvetiis esse in animo iter facere"],
                    ["“The Helvetii intend to march”", "“(that) the Helvetii intend to march”"],
                ],
                "note": "Notice the dative of possessor (Helvetiis) + esse in animo + infinitive (iter facere) = “intend to march.”",
            }
        ],
        "rules": [
            {
                "title": "Why Caesar Escalates the War",
                "rule": "The Santones live on the Atlantic coast near Bordeaux — right next to the fertile Roman grain lands around Toulouse. Caesar argues this poses magno cum periculo provinciae, and immediately races to Italy to fetch 5 more legions!",
            },
            {
                "title": "Future Infinitive of sum: futurum [esse]",
                "rule": "After past-tense intellegebat (“he realized”), futurum [esse] expresses future-in-the-past (“that it would be with great danger to the province”).",
            },
        ],
        "practiceTitle": "B.G. I.10.1–2",
        "practice": [
            choose("c28_1", "Exercise 1.1", "Caesari renuntiatur Helvetiis esse in animo iter in Santonum fines facere.",
                   ["It is reported to Caesar that the Helvetii intend to march into the territory of the Santones.",
                    "Caesar reports to the Santones that the Helvetii have surrendered.",
                    "The Santones inform Caesar that they will march against the Helvetii.",
                    "It is reported that the Helvetii have already settled among the Santones."],
                   "It is reported to Caesar that the Helvetii intend to march into the territory of the Santones."),
            choose("c28_2", "Exercise 1.2", "Id si fieret, intellegebat magno cum periculo provinciae futurum.",
                   ["If this should happen, he realized it would be with great danger to the province.",
                    "Because this happened, the province suffered no danger.",
                    "He knew that the province could easily defeat them.",
                    "If they turned back, there would be great danger to the province."],
                   "If this should happen, he realized it would be with great danger to the province."),
            tiles("c28_3", "Exercise 2.1", "It is reported to Caesar that the Helvetii intend to march.",
                  ["Caesari", "renuntiatur", "Helvetiis", "esse", "in", "animo", "iter", "facere"],
                  [[["Caesari", "renuntiatur"]], [["Helvetiis", "esse", "in", "animo", "iter", "facere"]]]),
            tiles("c28_4", "Exercise 2.2", "If this should happen.",
                  ["id", "si", "fieret"],
                  [[["id", "si", "fieret"]]]),
        ],
    }

    lessons["29"] = {
        "id": "29",
        "title": "Legatos ad Caesarem mittunt rogatum auxilium “The Aedui beg for help”",
        "verses": "B.G. I.11.1–2",
        "passages": [
            tok("B.G. I.11.1–2", [
                ("Helvetii", "the Helvetii", " "), ("iam", "already", " "), ("per", "through", " "),
                ("angustias", "the narrow pass", " "), ("suas", "their own", " "),
                ("copias", "forces / troops (acc. pl. fem.)", " "),
                ("traduxerant", "had led across (3rd pl. plupf.)", " "), ("et", "and", " "),
                ("in", "into", " "), ("Haeduorum", "of the Aedui (gen. pl.)", " "),
                ("fines", "territories", " "), ("pervenerant", "had arrived (3rd pl. plupf.)", " "),
                ("eorumque", "and their", " "), ("agros", "fields / lands (acc. pl.)", " "),
                ("populabantur", "were ravaging (3rd pl. impf. dep.)", ". "),
                ("Haedui", "the Aedui", ", "), ("cum", "since", " "),
                ("se", "themselves", " "), ("suaque", "and their property (acc. pl. neut.)", " "),
                ("ab", "from (+ abl.)", " "), ("iis", "them", " "),
                ("defendere", "to defend (pres. inf.)", " "), ("non", "not", " "),
                ("possent", "could", ", "), ("legatos", "envoys", " "), ("ad", "to", " "),
                ("Caesarem", "Caesar", " "), ("mittunt", "send", " "),
                ("rogatum", "to ask for (supine in -um!)", " "), ("auxilium", "help (acc. sg.)", "."),
            ]),
        ],
        "words": [
            ["copiae, -arum (f. pl.)", "troops, military forces (sg. copia = abundance)"],
            ["traduco, -ere, -duxi", "lead across, bring through"],
            ["pervenio, -ire, -veni", "arrive, reach"],
            ["ager, agri (m.)", "field, territory, countryside"],
            ["populor, -ari", "ravage, lay waste, plunder (deponent)"],
            ["rogatum (supine of rogo)", "in order to ask (purpose after a verb of motion!)"],
            ["auxilium, -i (n.)", "help, aid, reinforcements"],
        ],
        "chartExtra": [
            {
                "value": "supine_c29",
                "label": "The Accusative Supine (-um) for Purpose",
                "columns": ["Verb of Motion + Supine", "Meaning"],
                "rows": [
                    ["legatos mittunt rogatum auxilium", "“they send envoys to ask for help”"],
                    ["venerunt pacem petitum", "“they came to seek peace”"],
                ],
                "note": "After a verb of motion (mittunt, veniunt), the supine in -um (identical to the neuter 4th principal part) expresses PURPOSE concisely — and can even take a direct object (auxilium)!",
            }
        ],
        "rules": [
            {
                "title": "Substantive Neuter Plural: sua (“Their Possessions”)",
                "rule": "In se suaque (“themselves and their possessions”), neuter plural sua stands alone as a noun meaning “their property / belongings.”",
            },
            {
                "title": "Caesar’s Legal Pretext for Intervention",
                "rule": "The Aedui had been officially named “Brothers and Kinsmen” by the Roman Senate. Their urgent plea gives Caesar the exact diplomatic cover he needs to attack.",
            },
        ],
        "practiceTitle": "B.G. I.11.1–2",
        "practice": [
            choose("c29_1", "Exercise 1.1", "In Haeduorum fines pervenerant eorumque agros populabantur.",
                   ["They had arrived in the territory of the Aedui and were ravaging their fields.",
                    "They marched peacefully through the fields of the Aedui.",
                    "The Aedui crossed into Helvetian territory and ravaged their fields.",
                    "They bought grain from the fields of the Aedui."],
                   "They had arrived in the territory of the Aedui and were ravaging their fields."),
            choose("c29_2", "Exercise 1.2", "Haedui, cum se suaque ab iis defendere non possent, legatos ad Caesarem mittunt rogatum auxilium.",
                   ["The Aedui, since they could not defend themselves and their property from them, send envoys to Caesar to ask for help.",
                    "The Aedui defended their fields and sent envoys to thank Caesar.",
                    "Caesar sent envoys to the Aedui to ask for troops.",
                    "Because they could not help Caesar, the Aedui surrendered."],
                   "The Aedui, since they could not defend themselves and their property from them, send envoys to Caesar to ask for help."),
            tiles("c29_3", "Exercise 2.1", "They send envoys to Caesar to ask for help.",
                  ["legatos", "ad", "Caesarem", "mittunt", "rogatum", "auxilium"],
                  [[["legatos", "ad", "Caesarem", "mittunt"]], [["rogatum", "auxilium"]]]),
            tiles("c29_4", "Exercise 2.2", "They were ravaging their fields.",
                  ["eorum", "agros", "populabantur"],
                  [[["eorum", "agros", "populabantur"]]]),
        ],
    }

    lessons["30"] = {
        "id": "30",
        "title": "Flumen est Arar · Incredibili lenitate “Crossing the Saône”",
        "verses": "B.G. I.12.1–2",
        "passages": [
            tok("B.G. I.12.1–2", [
                ("Flumen", "a river", " "), ("est", "there is", " "), ("Arar", "the Arar [Saône]", ", "),
                ("quod", "which", " "), ("in", "into", " "), ("Rhodanum", "the Rhone", " "),
                ("influit", "flows (3rd sg. pres.)", ", "),
                ("incredibili", "with unbelievable (abl. sg.)", " "),
                ("lenitate", "smoothness / slowness (abl. sg.)", ", "),
                ("ita", "so", " "), ("ut", "that (+ subj. result)", " "),
                ("oculis", "by the eyes (abl. pl.)", " "), ("in", "in", " "),
                ("utram", "which (of two) (acc. sg. fem.)", " "), ("partem", "direction (acc. sg.)", " "),
                ("fluat", "it flows (3rd sg. pres. subj.)", " "),
                ("iudicari", "be judged (pres. pass. inf.)", " "), ("non", "not", " "),
                ("possit", "can (3rd sg. pres. subj.)", ". "),
                ("Ubi", "when", " "), ("Caesar", "Caesar", " "), ("certior", "informed", " "),
                ("factus", "was made", " "), ("est", "(aux.)", " "),
                ("tres", "three", " "), ("partes", "parts", " "), ("copiarum", "of their forces", " "),
                ("Helvetios", "that the Helvetii", " "), ("traduxisse", "had led across (perf. inf.)", ", "),
                ("de", "at / during (+ abl.)", " "), ("tertia", "the third", " "),
                ("vigilia", "watch [midnight–3 AM] (abl. sg.)", " "),
                ("profectus", "having set out (perf. dep. part.)", " "), ("est", "(aux.)", "."),
            ]),
        ],
        "words": [
            ["Arar, Araris (m., acc. Ararim)", "the Arar (modern Saône River)"],
            ["influo, -ere", "flow into"],
            ["incredibilis, -e", "unbelievable, extraordinary"],
            ["lenitas, -tatis (f.)", "gentleness, slowness of current"],
            ["oculus, -i (m.)", "eye"],
            ["uter, utra, utrum", "which (of two)?"],
            ["iudico, -are", "judge, determine"],
            ["vigilia, -ae (f.)", "night watch (Roman night had 4 watches; 3rd = ~midnight to 3 AM)"],
        ],
        "chartExtra": [
            {
                "value": "result_c30",
                "label": "Result Clause (ita ut + Subjunctive) & Indirect Question",
                "columns": ["Clause", "Grammar"],
                "rows": [
                    ["ita ut … iudicari non possit", "Result clause (“so that it cannot be judged”)"],
                    ["in utram partem fluat", "Indirect question (“in which direction it flows” — subj. fluat!)"],
                ],
                "note": "Two subjunctives nested in one famous sentence: possit (result) and fluat (indirect question).",
            }
        ],
        "rules": [
            {
                "title": "Caesar Strikes While the Army Is Split",
                "rule": "Three-quarters of the Helvetii had crossed the sluggish Saône on rafts; Caesar marched out at midnight (de tertia vigilia) with 3 legions and annihilated the remaining quarter — the Tigurini, the very clan that had defeated a Roman consul 50 years earlier.",
            },
            {
                "title": "Ablative of Description (incredibili lenitate)",
                "rule": "Incredibili lenitate (“of unbelievable slowness”) describes the river using a noun + adjective in the ablative.",
            },
        ],
        "practiceTitle": "B.G. I.12.1–2",
        "practice": [
            choose("c30_1", "Exercise 1.1", "Flumen est Arar, quod in Rhodanum influit, incredibili lenitate.",
                   ["There is a river, the Arar, which flows into the Rhone with unbelievable slowness.",
                    "The Arar is a rapid river that flows out of the Rhone.",
                    "The Rhone flows slowly into the Arar.",
                    "Caesar bridged the swift Arar with great speed."],
                   "There is a river, the Arar, which flows into the Rhone with unbelievable slowness."),
            choose("c30_2", "Exercise 1.2", "Ita ut oculis in utram partem fluat iudicari non possit.",
                   ["So that it cannot be judged by the eyes in which direction it flows.",
                    "So that everyone can see which way it flows.",
                    "In order that the Helvetii might cross unseen at night.",
                    "So that the river could not be crossed without bridges."],
                   "So that it cannot be judged by the eyes in which direction it flows."),
            tiles("c30_3", "Exercise 2.1", "There is a river, the Arar, which flows into the Rhone.",
                  ["flumen", "est", "Arar", "quod", "in", "Rhodanum", "influit"],
                  [[["flumen", "est", "Arar"]], [["quod", "in", "Rhodanum", "influit"]]]),
            tiles("c30_4", "Exercise 2.2", "He set out during the third watch.",
                  ["de", "tertia", "vigilia", "profectus", "est"],
                  [[["de", "tertia", "vigilia"]], [["profectus", "est"]]]),
        ],
    }

    lessons["31"] = {
        "id": "31",
        "title": "Pontem in Arari faciendum curat “One day vs. twenty days”",
        "verses": "B.G. I.13.1–2",
        "passages": [
            tok("B.G. I.13.1–2", [
                ("Hoc", "this", " "), ("proelio", "battle (abl. sg. neut.)", " "),
                ("facto", "having been fought (abl. abs.)", ", "),
                ("reliquas", "remaining (acc. pl. fem.)", " "), ("copias", "forces", " "),
                ("Helvetiorum", "of the Helvetii", " "), ("ut", "so that", " "),
                ("consequi", "to overtake (pres. dep. inf.)", " "),
                ("posset", "he might be able", ", "), ("pontem", "a bridge (acc. sg.)", " "),
                ("in", "over (+ abl.)", " "), ("Arari", "the Arar (abl. sg.)", " "),
                ("faciendum", "to be built (gerundive acc.)", " "),
                ("curat", "he sees to / has built (3rd sg. pres.)", " "), ("atque", "and", " "),
                ("ita", "thus", " "), ("exercitum", "the army (acc. sg.)", " "),
                ("traducit", "he leads across", ". "),
                ("Helvetii", "the Helvetii", " "), ("repentino", "sudden (abl. sg.)", " "),
                ("eius", "his", " "), ("adventu", "by arrival (abl. sg.)", " "),
                ("commoti", "alarmed / shaken (perf. pass. part.)", ", "),
                ("cum", "since", " "), ("id", "that", " "), ("quod", "which", " "),
                ("ipsi", "they themselves", " "), ("diebus", "in days (abl. of time within)", " "),
                ("XX", "twenty", " "), ("aegerrime", "with the greatest difficulty (superl. adv.)", " "),
                ("confecerant", "had accomplished (3rd pl. plupf.)", ", "),
                ("illum", "that he [Caesar]", " "), ("uno", "in one", " "),
                ("die", "day (abl. sg.)", " "), ("fecisse", "had done (perf. inf.)", " "),
                ("intellegerent", "realized (3rd pl. impf. subj.)", ", "),
                ("legatos", "envoys", " "), ("ad", "to", " "), ("eum", "him", " "),
                ("mittunt", "they send", "."),
            ]),
        ],
        "words": [
            ["proelium, -i (n.)", "battle, engagement"],
            ["consequor, -i", "overtake, catch up with (deponent)"],
            ["curo, -are (+ acc. + gerundive)", "see to it that X is done, have X built"],
            ["exercitus, -us (m.)", "army (4th decl.)"],
            ["repentinus, -a, -um", "sudden, unexpected"],
            ["commoveo, -ere, -movi, -motus", "alarm, disturb, shake"],
            ["aegerrime (superl. of aegre)", "with the utmost difficulty"],
        ],
        "chartExtra": [
            {
                "value": "curo_ger_c31",
                "label": "curo + Gerundive (“Have Something Done”)",
                "columns": ["Latin", "English"],
                "rows": [
                    ["pontem faciendum curat", "“he has a bridge built” (lit. “sees to a bridge-to-be-built”)"],
                    ["naves aedificandas curat", "“he has ships constructed”"],
                ],
                "note": "This gerundive idiom with curo is classic military Latin — Caesar didn’t hammer the planks himself; he saw to it that his engineers built the bridge in a single day!",
            }
        ],
        "rules": [
            {
                "title": "Psychological Warfare: 20 Days vs. 1 Day",
                "rule": "It took the Helvetii twenty days (diebus XX) to ferry across the Saône; Caesar’s legions bridged it and crossed in one day (uno die) — shocking the Helvetii into sending their veteran general Divico to negotiate.",
            },
            {
                "title": "Ablative of Time Within Which (diebus XX / uno die)",
                "rule": "Latin uses the bare ablative (no preposition!) to show the time within which an action is completed: diebus XX (“in 20 days”), uno die (“in 1 day”).",
            },
        ],
        "practiceTitle": "B.G. I.13.1–2",
        "practice": [
            choose("c31_1", "Exercise 1.1", "Hoc proelio facto, pontem in Arari faciendum curat atque ita exercitum traducit.",
                   ["After this battle was fought, he has a bridge built over the Arar and thus leads his army across.",
                    "Before the battle, he destroyed the bridge over the Arar.",
                    "After this battle, the Helvetii built a bridge over the Arar.",
                    "He led his army across the Arar on rafts after the battle."],
                   "After this battle was fought, he has a bridge built over the Arar and thus leads his army across."),
            choose("c31_2", "Exercise 1.2", "Id quod ipsi diebus XX aegerrime confecerant, illum uno die fecisse intellegerent.",
                   ["They realized that he had done in one day what they themselves had barely accomplished in twenty days.",
                    "They realized that Caesar needed twenty days to cross the river.",
                    "They boasted that they had crossed the river in one day.",
                    "They feared that the bridge would collapse after twenty days."],
                   "They realized that he had done in one day what they themselves had barely accomplished in twenty days."),
            tiles("c31_3", "Exercise 2.1", "He has a bridge built over the Arar.",
                  ["pontem", "in", "Arari", "faciendum", "curat"],
                  [[["pontem", "in", "Arari"]], [["faciendum", "curat"]]]),
            tiles("c31_4", "Exercise 2.2", "After this battle was fought.",
                  ["hoc", "proelio", "facto"],
                  [[["hoc", "proelio", "facto"]]]),
        ],
    }

    lessons["32"] = {
        "id": "32",
        "title": "His Caesar ita respondit “Caesar’s defiant reply to Divico”",
        "verses": "B.G. I.14.1, 6",
        "passages": [
            tok("B.G. I.14.1, 6", [
                ("His", "to these [envoys] (dat. pl.)", " "), ("Caesar", "Caesar", " "),
                ("ita", "thus / as follows", " "), ("respondit", "replied (3rd sg. perf.)", ": "),
                ("eo", "for this reason / the", " "), ("sibi", "to himself (dat. refl.)", " "),
                ("minus", "less", " "), ("dubitationis", "of hesitation (part. gen.)", " "),
                ("dari", "was given (pres. pass. inf.)", ", "), ("quod", "because", " "),
                ("eas", "those", " "), ("res", "events (acc. pl.)", " "),
                ("quas", "which", " "), ("legati", "envoys", " "),
                ("commemorassent", "had recalled (3rd pl. plupf. subj.)", " "),
                ("memoria", "in memory (abl. sg.)", " "),
                ("teneret", "he held (3rd sg. impf. subj.)", ". "),
                ("Tamen", "nevertheless", ", "), ("si", "if", " "),
                ("obsides", "hostages (acc. pl.)", " "), ("ab", "from (+ abl.)", " "),
                ("iis", "them", " "), ("sibi", "to himself", " "),
                ("dentur", "should be given (3rd pl. pres. pass. subj.)", ", "),
                ("sese", "that he (emphatic refl.)", " "), ("cum", "with (+ abl.)", " "),
                ("iis", "them", " "), ("pacem", "peace (acc. sg.)", " "),
                ("esse", "(aux.)", " "), ("facturum", "would make (fut. act. inf.)", "."),
            ]),
        ],
        "words": [
            ["dubitatio, -onis (f.)", "hesitation, doubt"],
            ["commemoro, -are", "mention, recall, remind of"],
            ["memoria tenere", "to remember (lit. “hold in memory”)"],
            ["tamen", "nevertheless, yet, still"],
            ["obses, obsidis (m./f.)", "hostage"],
            ["pax, pacis (f.)", "peace (pacem facere = to make peace)"],
        ],
        "chartExtra": [
            {
                "value": "sync_c32",
                "label": "Syncopated (Shortened) Perfect Forms",
                "columns": ["Full Form", "Shortened Form in Caesar"],
                "rows": [
                    ["commemoravissent", "commemorassent (“they had mentioned”)"],
                    ["amavisse", "amasse (“to have loved”)"],
                ],
                "note": "In 1st-conjugation perfects (-av-), Latin frequently drops -vi- before s (commemoravissent → commemorassent).",
            }
        ],
        "rules": [
            {
                "title": "Indirect Discourse (Oratio Obliqua)",
                "rule": "Caesar reports his entire diplomatic speech in indirect discourse: main statements take accusative + infinitive (sese … pacem esse facturum), while subordinate clauses (quod … teneret, si … dentur) shift into the SUBJUNCTIVE.",
            },
            {
                "title": "Divico’s Famous Retort",
                "rule": "Divico haughtily refuses Caesar’s demand for hostages — answering that the Helvetii are accustomed to RECEIVE hostages, not give them — and marches away!",
            },
        ],
        "practiceTitle": "B.G. I.14.1, 6",
        "practice": [
            choose("c32_1", "Exercise 1.1", "Eas res quas legati commemorassent memoria teneret.",
                   ["He held in memory those events which the envoys had recalled.",
                    "He had forgotten the events which the envoys mentioned.",
                    "The envoys remembered the events Caesar described.",
                    "He ordered the envoys to write down those events."],
                   "He held in memory those events which the envoys had recalled."),
            choose("c32_2", "Exercise 1.2", "Si obsides ab iis sibi dentur, sese cum iis pacem esse facturum.",
                   ["If hostages should be given to him by them, he would make peace with them.",
                    "If he gave hostages to them, they would make peace.",
                    "Even without hostages, he promised to make peace with them.",
                    "Because they gave hostages, he made peace immediately."],
                   "If hostages should be given to him by them, he would make peace with them."),
            tiles("c32_3", "Exercise 2.1", "To these Caesar replied as follows.",
                  ["his", "Caesar", "ita", "respondit"],
                  [[["his", "Caesar", "ita", "respondit"]]]),
            tiles("c32_4", "Exercise 2.2", "He would make peace with them.",
                  ["sese", "cum", "iis", "pacem", "esse", "facturum"],
                  [[["sese"]], [["cum", "iis"]], [["pacem", "esse", "facturum"]]]),
        ],
    }

    extra_map = [
        {"lesson": "XXVI", "verses": "B.G. I.8.2", "about": "eo opere perfecto · se invito — Rhone wall, quo + comparative", "status": "Ready"},
        {"lesson": "XXVII", "verses": "B.G. I.9.1–2", "about": "una per Sequanos via — causal cum, Dumnorix the Aeduan", "status": "Ready"},
        {"lesson": "XXVIII", "verses": "B.G. I.10.1–2", "about": "esse in animo · futurum — Santones threat & five legions", "status": "Ready"},
        {"lesson": "XXIX", "verses": "B.G. I.11.1–2", "about": "rogatum auxilium — supine of purpose, Aeduan appeal", "status": "Ready"},
        {"lesson": "XXX", "verses": "B.G. I.12.1–2", "about": "flumen est Arar — result clause, indirect question, night march", "status": "Ready"},
        {"lesson": "XXXI", "verses": "B.G. I.13.1–2", "about": "pontem faciendum curat — curo + gerundive, 20 days vs. 1 day", "status": "Ready"},
        {"lesson": "XXXII", "verses": "B.G. I.14.1, 6", "about": "memoria teneret · obsides — indirect discourse & Divico’s embassy", "status": "Ready"},
    ]

    data["johnLessons"] = [str(i) for i in range(1, 33)]
    data["unitMap"] = data["unitMap"][:25] + extra_map

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    total_ex = sum(len(l["practice"]) for l in lessons.values())
    total_w = len({w[0] for l in lessons.values() for w in l["words"]})
    print(f"Extended {PATH}: {len(lessons)} lessons, {total_ex} exercises, {total_w} unique vocab words.")


if __name__ == "__main__":
    main()
