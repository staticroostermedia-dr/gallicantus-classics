#!/usr/bin/env python3
"""
Extend workbook/data/caesar_unit1.json with Batch 3 (Grand Finale):
Lessons 40–47 (B.G. I.22–29: Considius's Blunder, Turning to Bibracte,
Triplex Acies, Battle of Bibracte, Night Fight at the Wagons, Surrender,
Return Home, and the Greek-Letter Census Tablets).
Completes ALL 29 chapters of the Helvetian War (B.G. I.1–29)!
"""
import json

PATH = "/Users/babble/.gemini/antigravity/scratch/gallicantus-classics/workbook/data/caesar_unit1.json"

PROPER = {
    "Gallia", "Galliae", "Galliam", "Helvetii", "Helvetiis", "Helvetiorum",
    "Helvetios", "Caesar", "Caesarem", "Caesari", "Caesaris", "Haeduos",
    "Haedui", "Haeduorum", "Labieno", "Labienus", "Labienum", "Considius",
    "Gallicis", "Bibracte", "Romanos", "Allobrogibus", "Graecis",
    "CCCLXVIII", "C", "X",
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

    lessons["40"] = {
        "id": "40",
        "title": "Prima luce · Considius equo admisso “Considius’s false alarm”",
        "verses": "B.G. I.22.1–3",
        "passages": [
            tok("B.G. I.22.1–3", [
                ("Prima", "at first (abl. sg. fem.)", " "), ("luce", "light / dawn (abl. sg. fem.)", ", "),
                ("cum", "when", " "), ("summus", "the top of", " "), ("mons", "the mountain", " "),
                ("a", "by (+ abl.)", " "), ("Labieno", "Labienus", " "),
                ("teneretur", "was being held (3rd sg. impf. pass. subj.)", ", "),
                ("Considius", "Considius", " "), ("equo", "horse (abl. abs.)", " "),
                ("admisso", "at full gallop (perf. pass. part.)", " "), ("ad", "to", " "),
                ("eum", "him", " "), ("accurrit", "gallops up (3rd sg. pres.)", ", "),
                ("dicit", "he says", " "), ("montem", "that the mountain", " "),
                ("ab", "by", " "), ("hostibus", "the enemy", " "),
                ("teneri", "is being held (pres. pass. inf.)", ". "),
                ("Caesar", "Caesar", " "), ("suas", "his own", " "), ("copias", "troops", " "),
                ("in", "onto (+ acc.)", " "), ("proximum", "the nearest", " "),
                ("collem", "hill (acc. sg.)", " "), ("subducit", "leads up / withdraws (3rd sg. pres.)", ", "),
                ("aciem", "battle line (acc. sg. fem.)", " "), ("instruit", "draws up (3rd sg. pres.)", "."),
            ]),
        ],
        "words": [
            ["prima luce", "at daybreak, at dawn (lux, lucis = light)"],
            ["equo admisso", "at full gallop (lit. “with horse let go”)"],
            ["accurro, -ere", "run up, gallop up to"],
            ["collis, -is (m.)", "hill"],
            ["subduco, -ere", "lead up, withdraw to higher ground"],
            ["acies, aciei (f.)", "battle line, line of battle (5th decl.)"],
            ["instruo, -ere, instruxi", "draw up, arrange (troops)"],
        ],
        "chartExtra": [
            {
                "value": "blunder_c40",
                "label": "Active vs. Passive Infinitive in Indirect Statement",
                "columns": ["Form", "Example in I.22"],
                "rows": [
                    ["Present Active Inf. (-re)", "tenere (“to hold”)"],
                    ["Present Passive Inf. (-ri)", "dicit montem ab hostibus teneri (“says the mountain is HELD by the enemy”)"],
                ],
                "note": "In 2nd conjugation (teneo), changing -e to -i turns active tenere into passive teneri.",
            }
        ],
        "rules": [
            {
                "title": "The Fog of War: Considius’s Panicked Blunder",
                "rule": "Labienus had actually captured the ridge right on schedule — but the veteran scout Considius panicked, mistook Roman-allied Gallic helmets for Helvetians, and reported what he hadn’t seen as fact, ruining Caesar’s ambush!",
            },
            {
                "title": "Military Idiom: aciem instruere",
                "rule": "Acies (5th declension) means both “sharp edge” and “battle line.” Aciem instruere (“to draw up the battle line”) is one of Caesar’s most frequent combat phrases.",
            },
        ],
        "practiceTitle": "B.G. I.22.1–3",
        "practice": [
            choose("c40_1", "Exercise 1.1", "Considius equo admisso ad eum accurrit, dicit montem ab hostibus teneri.",
                   ["Considius gallops up to him at full gallop and says that the mountain is held by the enemy.",
                    "Considius reports that Labienus has captured the mountain.",
                    "Considius leads his horse up the mountain against the enemy.",
                    "Caesar sends Considius at full gallop to warn Labienus."],
                   "Considius gallops up to him at full gallop and says that the mountain is held by the enemy."),
            choose("c40_2", "Exercise 1.2", "Caesar suas copias in proximum collem subducit, aciem instruit.",
                   ["Caesar leads his troops up onto the nearest hill and draws up the battle line.",
                    "Caesar retreats from the nearest hill and breaks camp.",
                    "Caesar sends his cavalry down from the hill to attack.",
                    "Labienus draws up the battle line on the nearest hill."],
                   "Caesar leads his troops up onto the nearest hill and draws up the battle line."),
            tiles("c40_3", "Exercise 2.1", "At dawn, when the top of the mountain was held by Labienus.",
                  ["prima", "luce", "cum", "summus", "mons", "a", "Labieno", "teneretur"],
                  [[["prima", "luce"]], [["cum", "summus", "mons", "a", "Labieno", "teneretur"]]]),
            tiles("c40_4", "Exercise 2.2", "He draws up the battle line.",
                  ["aciem", "instruit"],
                  [[["aciem", "instruit"]]]),
        ],
    }

    lessons["41"] = {
        "id": "41",
        "title": "Iter ad Bibracte avertit “Turning toward Bibracte”",
        "verses": "B.G. I.23.1, 3",
        "passages": [
            tok("B.G. I.23.1, 3", [
                ("Postridie", "on the day after (+ gen.)", " "), ("eius", "that", " "),
                ("diei", "day (gen. sg.)", ", "), ("quod", "because", " "),
                ("a", "from (+ abl.)", " "), ("Bibracte", "Bibracte [Aeduan capital]", ", "),
                ("oppido", "the town (abl. sg.)", " "), ("Haeduorum", "of the Aedui", " "),
                ("longe", "by far (with superl.)", " "), ("maximo", "largest (superl. abl.)", " "),
                ("et", "and", " "), ("copiosissimo", "richest / best-supplied (superl.)", ", "),
                ("non", "not", " "), ("amplius", "more (than)", " "),
                ("milibus", "miles (abl. of comp.)", " "), ("passuum", "of paces", " "),
                ("aberat", "he was distant", ", "), ("iter", "his march", " "),
                ("ab", "from", " "), ("Helvetiis", "the Helvetii", " "),
                ("avertit", "he turns aside (3rd sg. perf.)", ". "),
                ("Helvetii", "the Helvetii", ", "), ("quod", "because", " "),
                ("timore", "with fear (abl. sg.)", " "),
                ("perterritos", "thoroughly terrified (perf. pass. part.)", " "),
                ("Romanos", "that the Romans", " "), ("discedere", "were retreating (pres. inf.)", " "),
                ("existimarent", "they thought (3rd pl. impf. subj.)", ", "),
                ("nostros", "our men", " "), ("insequi", "to pursue (pres. dep. inf.)", " "),
                ("coeperunt", "they began", "."),
            ]),
        ],
        "words": [
            ["postridie eius diei", "on the next day (lit. “on the day after that day”)"],
            ["longe (+ superlative)", "by far (longe maximo = by far the largest)"],
            ["copiosus, -a, -um", "well-supplied, wealthy, abundant"],
            ["averto, -ere", "turn away, divert"],
            ["timor, timoris (m.)", "fear, dread"],
            ["perterreo, -ere (part. perterritus)", "terrify thoroughly, panic"],
            ["discedo, -ere", "depart, withdraw, retreat"],
            ["insequor, -i", "follow closely, pursue (deponent)"],
        ],
        "chartExtra": [
            {
                "value": "longe_c41",
                "label": "Intensifying Superlatives: longe + Superlative",
                "columns": ["Latin", "English"],
                "rows": [
                    ["longe maximo et copiosissimo", "“by far the largest and best-supplied”"],
                    ["longe nobilissimus", "“by far the noblest” (I.2)"],
                ],
                "note": "In Classical Latin, longe (not multo) intensifies a superlative; multo intensifies a comparative (multo facilius).",
            }
        ],
        "rules": [
            {
                "title": "Subjunctive of Alleged Reason (quod … existimarent)",
                "rule": "Caesar puts existimarent in the subjunctive because it was the HELVETII’S mistaken belief (not Caesar’s fact) that the Romans were fleeing in terror — luring the Helvetii into turning around to attack him!",
            },
            {
                "title": "Running Out of Grain Forces the Turning Point",
                "rule": "With only two days of grain left, Caesar breaks off pursuit to resupply at Bibracte — and the overconfident Helvetii take the bait and chase him straight onto ground of his choosing.",
            },
        ],
        "practiceTitle": "B.G. I.23.1, 3",
        "practice": [
            choose("c41_1", "Exercise 1.1", "A Bibracte, oppido Haeduorum longe maximo et copiosissimo, iter ab Helvetiis avertit.",
                   ["From Bibracte, by far the largest and richest town of the Aedui, he turned his march away from the Helvetii.",
                    "He marched away from Bibracte to pursue the Helvetii.",
                    "The Helvetii captured Bibracte, the smallest town of the Aedui.",
                    "Caesar burned Bibracte so the Helvetii could not take its grain."],
                   "From Bibracte, by far the largest and richest town of the Aedui, he turned his march away from the Helvetii."),
            choose("c41_2", "Exercise 1.2", "Helvetii, quod timore perterritos Romanos discedere existimarent, nostros insequi coeperunt.",
                   ["The Helvetii, because they thought the Romans were retreating terrified with fear, began to pursue our men.",
                    "Terrified with fear, the Helvetii began to retreat from the Romans.",
                    "Because the Romans pursued them, the Helvetii fled to Bibracte.",
                    "The Helvetii realized Caesar was marching for grain and refused to follow."],
                   "The Helvetii, because they thought the Romans were retreating terrified with fear, began to pursue our men."),
            tiles("c41_3", "Exercise 2.1", "He turns his march away from the Helvetii.",
                  ["iter", "ab", "Helvetiis", "avertit"],
                  [[["iter", "ab", "Helvetiis", "avertit"]]]),
            tiles("c41_4", "Exercise 2.2", "They began to pursue our men.",
                  ["nostros", "insequi", "coeperunt"],
                  [[["nostros", "insequi", "coeperunt"]]]),
        ],
    }

    lessons["42"] = {
        "id": "42",
        "title": "In colle medio triplicem aciem instruxit “The triple battle line”",
        "verses": "B.G. I.24.1–2",
        "passages": [
            tok("B.G. I.24.1–2", [
                ("Postquam", "after", " "), ("id", "this", " "),
                ("animum", "mind (acc.)", " "), ("advertit", "he noticed (3rd sg. perf.)", ", "),
                ("copias", "troops", " "), ("suas", "his own", " "), ("Caesar", "Caesar", " "),
                ("in", "onto", " "), ("proximum", "the nearest", " "), ("collem", "hill", " "),
                ("subduxit", "led up (3rd sg. perf.)", " "),
                ("equitatumque", "and cavalry", ", "), ("qui", "who / to (+ subj. purpose)", " "),
                ("sustineret", "might check / hold off (3rd sg. impf. subj.)", " "),
                ("hostium", "of the enemy", " "), ("impetum", "the attack (acc. sg.)", ", "),
                ("misit", "he sent (3rd sg. perf.)", ". "),
                ("Ipse", "he himself", " "), ("interim", "meanwhile", " "),
                ("in", "on (+ abl.)", " "), ("colle", "hill (abl. sg.)", " "),
                ("medio", "halfway up (abl. sg.)", " "), ("triplicem", "triple (acc. sg.)", " "),
                ("aciem", "battle line", " "), ("instruxit", "he drew up (3rd sg. perf.)", " "),
                ("legionum", "of legions (gen. pl.)", " "), ("quattuor", "four", " "),
                ("veteranarum", "veteran (gen. pl. fem.)", "."),
            ]),
        ],
        "words": [
            ["animum adverto (= animadverto)", "notice, observe"],
            ["sustineo, -ere", "withstand, hold off, check"],
            ["impetus, -us (m.)", "attack, charge, onslaught (4th decl.)"],
            ["triplex, triplicis", "triple, threefold (triplex acies = 3-line formation)"],
            ["veteranus, -a, -um", "veteran, battle-hardened"],
        ],
        "chartExtra": [
            {
                "value": "rel_purp_c42",
                "label": "Relative Clause of Purpose (qui + Subjunctive)",
                "columns": ["Latin", "English"],
                "rows": [
                    ["equitatum misit, qui sustineret impetum", "“he sent the cavalry TO check the attack”"],
                    ["legatos mittunt, qui dicerent", "“they send envoys TO say” (I.7)"],
                ],
                "note": "Instead of ut + subjunctive, Latin often uses qui/quae/quod + subjunctive after mitto (“send”) to express purpose.",
            }
        ],
        "rules": [
            {
                "title": "The Roman Triplex Acies",
                "rule": "Caesar deploys his four veteran legions halfway up the slope (in colle medio) in three lines (4 cohorts in front, 3 in the middle, 3 in reserve) — giving his men the uphill gravity advantage for throwing javelins!",
            },
            {
                "title": "Postquam + Perfect Indicative",
                "rule": "Unlike narrative cum (+ subjunctive), postquam (“after”) takes the simple PERFECT INDICATIVE (Postquam id animum advertit).",
            },
        ],
        "practiceTitle": "B.G. I.24.1–2",
        "practice": [
            choose("c42_1", "Exercise 1.1", "Equitatumque, qui sustineret hostium impetum, misit.",
                   ["And he sent the cavalry to check the attack of the enemy.",
                    "And the enemy cavalry checked Caesar’s attack.",
                    "He withdrew his cavalry before the enemy attacked.",
                    "The cavalry refused to withstand the enemy’s charge."],
                   "And he sent the cavalry to check the attack of the enemy."),
            choose("c42_2", "Exercise 1.2", "Ipse interim in colle medio triplicem aciem instruxit legionum quattuor veteranarum.",
                   ["He himself meanwhile drew up halfway up the hill a triple battle line of four veteran legions.",
                    "He placed four new legions at the bottom of the hill.",
                    "He led three veteran legions down the hill to meet them.",
                    "He drew up four battle lines on top of the mountain."],
                   "He himself meanwhile drew up halfway up the hill a triple battle line of four veteran legions."),
            tiles("c42_3", "Exercise 2.1", "He sent the cavalry to check the enemy’s attack.",
                  ["equitatum", "qui", "sustineret", "hostium", "impetum", "misit"],
                  [[["equitatum"]], [["qui", "sustineret", "hostium", "impetum"]], [["misit"]]]),
            tiles("c42_4", "Exercise 2.2", "He drew up a triple battle line halfway up the hill.",
                  ["in", "colle", "medio", "triplicem", "aciem", "instruxit"],
                  [[["in", "colle", "medio"]], [["triplicem", "aciem", "instruxit"]]]),
        ],
    }

    lessons["43"] = {
        "id": "43",
        "title": "Remotis equis · Pilis missis “Battle of Bibracte: javelins & swords”",
        "verses": "B.G. I.25.1–2",
        "passages": [
            tok("B.G. I.25.1–2", [
                ("Caesar", "Caesar", " "), ("primum", "first", " "), ("suo", "his own [horse]", ", "),
                ("deinde", "then", " "), ("omnium", "of all [officers]", " "),
                ("ex", "out of", " "), ("conspectu", "sight (abl. sg.)", " "),
                ("remotis", "having been removed (abl. abs.)", " "), ("equis", "horses (abl. pl.)", ", "),
                ("ut", "so that", " "), ("aequato", "having been equalized (abl. abs.)", " "),
                ("omnium", "of all", " "), ("periculo", "danger (abl. sg.)", " "),
                ("spem", "hope (acc. sg.)", " "), ("fugae", "of flight (gen. sg.)", " "),
                ("tolleret", "he might remove (3rd sg. impf. subj.)", ", "),
                ("cohortatus", "having encouraged (perf. dep. part.)", " "), ("suos", "his men", " "),
                ("proelium", "battle", " "), ("commisit", "he joined / began (3rd sg. perf.)", ". "),
                ("Milites", "the soldiers", " "), ("loco", "from position", " "),
                ("superiore", "higher (comp. abl.)", " "), ("pilis", "javelins (abl. abs.)", " "),
                ("missis", "having been hurled (abl. abs.)", " "), ("facile", "easily", " "),
                ("hostium", "of the enemy", " "), ("phalangem", "phalanx / dense formation (acc. sg.)", " "),
                ("perfregerunt", "they shattered (3rd pl. perf.)", ". "),
                ("Ea", "it [the phalanx]", " "), ("disiecta", "having been scattered (abl. abs.)", " "),
                ("gladiis", "swords (abl. abs.)", " "), ("destrictis", "having been drawn (abl. abs.)", " "),
                ("in", "against", " "), ("eos", "them", " "), ("impetum", "a charge", " "),
                ("fecerunt", "they made (3rd pl. perf.)", "."),
            ]),
        ],
        "words": [
            ["removeo, -ere, -movi, -motus", "move back, remove, send away"],
            ["aequo, -are", "make equal, equalize"],
            ["fuga, -ae (f.)", "flight, retreat"],
            ["cohortor, -ari", "encourage, rally (deponent)"],
            ["proelium committere", "to join battle, begin the fight"],
            ["pilum, -i (n.)", "heavy Roman throwing javelin (soft iron tip bends on impact!)"],
            ["perfringo, -ere, -fregi", "break through, shatter"],
            ["gladius, -i (m.)", "short Roman stabbing sword"],
            ["destringo, -ere, -strinxi, -strictus", "draw (a sword)"],
        ],
        "chartExtra": [
            {
                "value": "abl_abs_chain_c43",
                "label": "Caesar’s Rapid-Fire Ablative Absolutes in Combat",
                "columns": ["Ablative Absolute", "Meaning"],
                "rows": [
                    ["remotis equis", "with the horses sent out of sight"],
                    ["aequato omnium periculo", "with everyone’s danger made equal"],
                    ["pilis missis", "after hurling their javelins"],
                    ["ea disiecta, gladiis destrictis", "with it scattered, drawing their swords"],
                ],
                "note": "Five ablative absolutes in three sentences! This compressed syntax mirrors the rapid, disciplined sequence of Roman legionary combat.",
            }
        ],
        "rules": [
            {
                "title": "Leadership by Example (Primum suo…)",
                "rule": "Caesar sends away HIS OWN horse first — showing every soldier that the commander shares the exact same risk on foot and nobody is running away.",
            },
            {
                "title": "Why the Roman Pilum Broke the Helvetian Phalanx",
                "rule": "The heavy pilum’s soft iron shank pierced two overlapping Gallic shields at once and bent — locking them together so the Helvetii had to drop their shields and fight unprotected against drawn Roman gladii!",
            },
        ],
        "practiceTitle": "B.G. I.25.1–2",
        "practice": [
            choose("c43_1", "Exercise 1.1", "Ut aequato omnium periculo spem fugae tolleret, cohortatus suos proelium commisit.",
                   ["So that, with everyone’s danger made equal, he might remove all hope of flight, having rallied his men he joined battle.",
                    "Because he feared flight, he kept his horse ready behind the line.",
                    "He ordered his officers to ride ahead and begin the battle.",
                    "Having removed the danger, he allowed his men to rest."],
                   "So that, with everyone’s danger made equal, he might remove all hope of flight, having rallied his men he joined battle."),
            choose("c43_2", "Exercise 1.2", "Milites loco superiore pilis missis facile hostium phalangem perfregerunt.",
                   ["The soldiers, hurling their javelins from higher ground, easily shattered the enemy’s phalanx.",
                    "The enemy threw javelins uphill and broke the Roman line.",
                    "The soldiers charged downhill without throwing their javelins.",
                    "The Helvetian phalanx easily withstood the Roman javelins."],
                   "The soldiers, hurling their javelins from higher ground, easily shattered the enemy’s phalanx."),
            tiles("c43_3", "Exercise 2.1", "Having rallied his men, he joined battle.",
                  ["cohortatus", "suos", "proelium", "commisit"],
                  [[["cohortatus", "suos"]], [["proelium", "commisit"]]]),
            tiles("c43_4", "Exercise 2.2", "Drawing their swords, they made a charge against them.",
                  ["gladiis", "destrictis", "in", "eos", "impetum", "fecerunt"],
                  [[["gladiis", "destrictis"]], [["in", "eos", "impetum", "fecerunt"]]]),
        ],
    }

    lessons["44"] = {
        "id": "44",
        "title": "Diu atque acriter pugnatum est “Fighting until late at night”",
        "verses": "B.G. I.26.1–3",
        "passages": [
            tok("B.G. I.26.1–3", [
                ("Ita", "thus", " "), ("ancipiti", "double / two-front (abl. sg.)", " "),
                ("proelio", "in battle (abl. sg.)", " "), ("diu", "for a long time", " "),
                ("atque", "and", " "), ("acriter", "fiercely (adv.)", " "),
                ("pugnatum", "it was fought [= the battle raged] (impers. pass.)", " "),
                ("est", "(aux.)", ". "), ("Nam", "for", " "), ("hoc", "in this", " "),
                ("toto", "whole", " "), ("proelio", "battle", ", "),
                ("cum", "although (+ subj.)", " "), ("ab", "from", " "),
                ("hora", "hour (abl. sg.)", " "), ("septima", "seventh [~1 PM]", " "),
                ("ad", "until (+ acc.)", " "), ("vesperum", "evening (acc. sg.)", " "),
                ("pugnatum", "it was fought", " "), ("sit", "(3rd sg. perf. subj.)", ", "),
                ("aversum", "turned away / fleeing (perf. pass. part.)", " "),
                ("hostem", "enemy (acc. sg.)", " "), ("videre", "to see", " "),
                ("nemo", "no one (nom. sg.)", " "), ("potuit", "was able (3rd sg. perf.)", ". "),
                ("Ad", "until (+ acc.)", " "), ("multam", "late (acc. sg. fem.)", " "),
                ("noctem", "night (acc. sg. fem.)", " "), ("etiam", "also / even", " "),
                ("ad", "at (+ acc.)", " "), ("impedimenta", "the baggage train (acc. pl.)", " "),
                ("pugnatum", "it was fought", " "), ("est", "(aux.)", "."),
            ]),
        ],
        "words": [
            ["anceps, ancipitis", "two-headed, double, on two fronts"],
            ["diu", "for a long time"],
            ["acriter", "fiercely, sharply, bitterly"],
            ["pugnatum est (impers. pass.)", "fighting went on, they fought"],
            ["vesper, vesperi (m.)", "evening"],
            ["aversus, -a, -um", "turned away, in flight (aversum hostem = an enemy’s back)"],
            ["nemo, neminis", "no one, nobody"],
            ["ad multam noctem", "until late at night"],
        ],
        "chartExtra": [
            {
                "value": "impers_pass_c44",
                "label": "Impersonal Passive of Intransitive Verbs (pugnatum est)",
                "columns": ["Latin", "Literal → Idiomatic English"],
                "rows": [
                    ["diu atque acriter pugnatum est", "“it was fought” → “they fought long and fiercely”"],
                    ["ad multam noctem pugnatum est", "“the fighting raged until late at night”"],
                ],
                "note": "Because pugno (“fight”) has no direct object, its passive is IMPERSONAL neuter singular (pugnatum est) — putting the spotlight on the intensity of the action itself.",
            }
        ],
        "rules": [
            {
                "title": "Caesar’s Respect for a Courageous Foe",
                "rule": "From 1 PM (hora septima) to sundown, not a single Roman saw an enemy’s back (aversum hostem videre nemo potuit) — and the Helvetii kept fighting behind their wagon fortress until late at night!",
            },
            {
                "title": "Concessive cum (“Although”)",
                "rule": "Cum ab hora septima ad vesperum pugnatum sit (“although fighting lasted from the seventh hour until evening”) uses cum + subjunctive with a concessive sense.",
            },
        ],
        "practiceTitle": "B.G. I.26.1–3",
        "practice": [
            choose("c44_1", "Exercise 1.1", "Ita ancipiti proelio diu atque acriter pugnatum est.",
                   ["Thus they fought long and fiercely in a two-front battle.",
                    "Thus the battle ended quickly with little fighting.",
                    "The Romans refused to fight on two fronts.",
                    "The Helvetii surrendered before the battle began."],
                   "Thus they fought long and fiercely in a two-front battle."),
            choose("c44_2", "Exercise 1.2", "Nam hoc toto proelio aversum hostem videre nemo potuit.",
                   ["For in this whole battle no one was able to see an enemy turned in flight.",
                    "In this battle the enemy fled immediately at the first charge.",
                    "No one could see the enemy because of the darkness.",
                    "The Romans turned their backs during the battle."],
                   "For in this whole battle no one was able to see an enemy turned in flight."),
            tiles("c44_3", "Exercise 2.1", "They fought long and fiercely.",
                  ["diu", "atque", "acriter", "pugnatum", "est"],
                  [[["diu", "atque", "acriter"]], [["pugnatum", "est"]]]),
            tiles("c44_4", "Exercise 2.2", "No one was able to see a fleeing enemy.",
                  ["aversum", "hostem", "videre", "nemo", "potuit"],
                  [[["aversum", "hostem", "videre"]], [["nemo", "potuit"]]]),
        ],
    }

    lessons["45"] = {
        "id": "45",
        "title": "Legatos de deditione miserunt “The Helvetii surrender”",
        "verses": "B.G. I.27.1–3",
        "passages": [
            tok("B.G. I.27.1–3", [
                ("Helvetii", "the Helvetii", " "), ("omnium", "of all", " "),
                ("rerum", "things (gen. pl.)", " "), ("inopia", "by lack / want (abl. sg.)", " "),
                ("adducti", "compelled / driven (perf. pass. part.)", " "),
                ("legatos", "envoys", " "), ("de", "concerning (+ abl.)", " "),
                ("deditione", "surrender (abl. sg.)", " "), ("ad", "to", " "),
                ("eum", "him", " "), ("miserunt", "they sent (3rd pl. perf.)", ". "),
                ("Qui", "these [envoys]", " "), ("seque", "and themselves", " "),
                ("ad", "at", " "), ("pedes", "his feet (acc. pl.)", " "),
                ("proiecissent", "had thrown (3rd pl. plupf. subj.)", " "),
                ("flentes", "weeping (pres. part. nom. pl.)", " "), ("pacem", "peace", " "),
                ("petissent", "had begged for (3rd pl. plupf. subj.)", ", "),
                ("paruerunt", "they obeyed (3rd pl. perf.)", ". "),
                ("Eo", "there / to that place (adv.)", " "), ("postquam", "after", " "),
                ("Caesar", "Caesar", " "), ("pervenit", "arrived (3rd sg. perf.)", ", "),
                ("obsides", "hostages (acc. pl.)", ", "), ("arma", "weapons (acc. pl. neut.)", ", "),
                ("servos", "runaway slaves (acc. pl.)", " "),
                ("poposcit", "he demanded (3rd sg. perf. of posco)", "."),
            ]),
        ],
        "words": [
            ["inopia, -ae (f.)", "lack, scarcity, want"],
            ["deditio, -onis (f.)", "surrender, capitulation"],
            ["pes, pedis (m.)", "foot (ad pedes = at his feet)"],
            ["proicio, -ere, -ieci", "throw forward, cast down"],
            ["fleo, flere (part. flentes)", "weep, cry"],
            ["pareo, -ere, parui (+ dat.)", "obey"],
            ["posco, poscere, poposci", "demand, require (reduplicated perfect!)"],
        ],
        "chartExtra": [
            {
                "value": "redup_c45",
                "label": "Reduplicated Perfects in Latin (posco → poposci)",
                "columns": ["Present", "Reduplicated Perfect"],
                "rows": [
                    ["posco (“demand”)", "poposci (poposcit = “he demanded”)"],
                    ["do (“give”)", "dedi"],
                    ["sto (“stand”)", "steti"],
                    ["cado (“fall”)", "cecidi"],
                ],
                "note": "A small group of ancient Latin verbs doubles the first consonant to form the perfect stem — just like Greek perfect reduplication!",
            }
        ],
        "rules": [
            {
                "title": "Three Demands of Unconditional Surrender",
                "rule": "Notice the crisp asyndeton (no “and”) in Caesar’s terms: obsides, arma, servos … poposcit (“he demanded hostages, weapons, and runaway slaves”).",
            },
            {
                "title": "Syncopated Pluperfect: petissent",
                "rule": "Just like commemorassent in I.14, petissent is the shortened form of petivissent (“they had begged for”).",
            },
        ],
        "practiceTitle": "B.G. I.27.1–3",
        "practice": [
            choose("c45_1", "Exercise 1.1", "Helvetii omnium rerum inopia adducti legatos de deditione ad eum miserunt.",
                   ["The Helvetii, driven by lack of all supplies, sent envoys to him concerning surrender.",
                    "The Helvetii sent envoys to demand supplies from Caesar.",
                    "Having abundant supplies, the Helvetii refused to surrender.",
                    "Caesar sent envoys to offer surrender terms to the Helvetii."],
                   "The Helvetii, driven by lack of all supplies, sent envoys to him concerning surrender."),
            choose("c45_2", "Exercise 1.2", "Eo postquam Caesar pervenit, obsides, arma, servos poposcit.",
                   ["After Caesar arrived there, he demanded hostages, weapons, and runaway slaves.",
                    "Before Caesar arrived, the Helvetii surrendered their weapons and slaves.",
                    "Caesar returned the hostages and weapons to the Helvetii.",
                    "After arriving there, Caesar demanded grain and horses."],
                   "After Caesar arrived there, he demanded hostages, weapons, and runaway slaves."),
            tiles("c45_3", "Exercise 2.1", "They sent envoys to him concerning surrender.",
                  ["legatos", "de", "deditione", "ad", "eum", "miserunt"],
                  [[["legatos", "de", "deditione"]], [["ad", "eum", "miserunt"]]]),
            tiles("c45_4", "Exercise 2.2", "He demanded hostages, weapons, and slaves.",
                  ["obsides", "arma", "servos", "poposcit"],
                  [[["obsides", "arma", "servos"]], [["poposcit"]]]),
        ],
    }

    lessons["46"] = {
        "id": "46",
        "title": "In fines suos reverti iussit “Sent home to rebuild”",
        "verses": "B.G. I.28.2–3",
        "passages": [
            tok("B.G. I.28.2–3", [
                ("Reliquos", "the remaining", " "), ("omnes", "all", " "),
                ("obsidibus", "hostages (abl. abs.)", ", "), ("armis", "weapons (abl. abs.)", ", "),
                ("perfugis", "deserters (abl. abs.)", " "),
                ("traditis", "having been handed over (abl. abs.)", " "),
                ("in", "into", " "), ("deditionem", "surrender (acc. sg.)", " "),
                ("accepit", "he accepted / received (3rd sg. perf.)", ". "),
                ("Helvetios", "the Helvetii", " "), ("in", "into", " "),
                ("fines", "territories", " "), ("suos", "their own", ", "),
                ("unde", "from where / whence", " "), ("erant", "they had", " "),
                ("profecti", "set out (plupf. dep.)", ", "),
                ("reverti", "to return (pres. dep. inf.)", " "),
                ("iussit", "he ordered (3rd sg. perf.)", ", "), ("et", "and", " "),
                ("Allobrogibus", "the Allobroges (dat. pl.)", " "),
                ("imperavit", "he ordered (3rd sg. perf.)", " "), ("ut", "that", " "),
                ("iis", "to them (dat. pl.)", " "), ("frumenti", "of grain", " "),
                ("copiam", "a supply (acc. sg.)", " "),
                ("facerent", "they should provide (3rd pl. impf. subj.)", "."),
            ]),
        ],
        "words": [
            ["perfuga, -ae (m.)", "deserter, fugitive"],
            ["trado, -ere, tradidi, traditus", "hand over, surrender"],
            ["in deditionem accipere", "to accept in surrender"],
            ["unde", "from where, whence"],
            ["copiam facere (+ gen.)", "to furnish a supply (of)"],
            ["fames, famis (f.)", "hunger, famine"],
            ["restituo, -ere", "restore, rebuild"],
        ],
        "chartExtra": [
            {
                "value": "iubeo_impero2_c46",
                "label": "iubeo vs. impero Side by Side Again!",
                "columns": ["Verb", "Exact Construction in I.28.3"],
                "rows": [
                    ["iussit", "Helvetios … reverti iussit (ACC. + INF.)"],
                    ["imperavit", "Allobrogibus imperavit ut … facerent (DAT. + UT + SUBJ.)"],
                ],
                "note": "Compare both in the same sentence: iubeo takes accusative + infinitive, while impero takes dative + ut + subjunctive.",
            }
        ],
        "rules": [
            {
                "title": "Why Caesar Rebuilt the Helvetian Homeland",
                "rule": "Caesar did not want empty Swiss lands — if the Helvetian valleys stayed vacant, Germanic tribes from across the Rhine would pour in and become neighbors to the Roman province. So he fed the Helvetii and ordered them to rebuild their 12 towns and 400 villages!",
            },
            {
                "title": "Pluperfect Deponent: erant profecti",
                "rule": "Deponent verbs form the pluperfect with the perfect participle + eram/eras/erat: unde erant profecti = “from where they had set out.”",
            },
        ],
        "practiceTitle": "B.G. I.28.2–3",
        "practice": [
            choose("c46_1", "Exercise 1.1", "Reliquos omnes obsidibus, armis, perfugis traditis in deditionem accepit.",
                   ["Once hostages, weapons, and deserters were handed over, he accepted all the rest in surrender.",
                    "He refused to accept the rest in surrender even after they handed over their weapons.",
                    "The deserters handed over the hostages to the Allobroges.",
                    "He executed all the remaining Helvetii after taking their weapons."],
                   "Once hostages, weapons, and deserters were handed over, he accepted all the rest in surrender."),
            choose("c46_2", "Exercise 1.2", "Helvetios in fines suos, unde erant profecti, reverti iussit.",
                   ["He ordered the Helvetii to return to their own territories, from where they had set out.",
                    "He forbade the Helvetii to return to their own territories.",
                    "He settled the Helvetii inside the Roman province.",
                    "The Helvetii asked to march onward to the Santones."],
                   "He ordered the Helvetii to return to their own territories, from where they had set out."),
            tiles("c46_3", "Exercise 2.1", "He ordered the Helvetii to return to their own territories.",
                  ["Helvetios", "in", "fines", "suos", "reverti", "iussit"],
                  [[["Helvetios"]], [["in", "fines", "suos", "reverti", "iussit"]]]),
            tiles("c46_4", "Exercise 2.2", "He accepted all the rest in surrender.",
                  ["reliquos", "omnes", "in", "deditionem", "accepit"],
                  [[["reliquos", "omnes"]], [["in", "deditionem", "accepit"]]]),
        ],
    }

    lessons["47"] = {
        "id": "47",
        "title": "Tabulae litteris Graecis · CCCLXVIII → CX “The final census”",
        "verses": "B.G. I.29.1, 3",
        "passages": [
            tok("B.G. I.29.1, 3", [
                ("In", "in", " "), ("castris", "the camp (abl. pl.)", " "),
                ("Helvetiorum", "of the Helvetii", " "),
                ("tabulae", "tablets / lists (nom. pl. fem.)", " "),
                ("repertae", "found (perf. pass. part.)", " "), ("sunt", "were", " "),
                ("litteris", "in letters / script (abl. pl.)", " "),
                ("Graecis", "Greek (abl. pl.)", " "),
                ("confectae", "written out / compiled (perf. pass. part.)", " "),
                ("et", "and", " "), ("ad", "to", " "), ("Caesarem", "Caesar", " "),
                ("relatae", "brought back (perf. pass. part. of refero)", ". "),
                ("Summa", "the total (nom. sg. fem.)", " "), ("omnium", "of all", " "),
                ("fuerunt", "was / amounted to (3rd pl. perf.)", " "), ("ad", "about", " "),
                ("milia", "thousands", " "), ("CCCLXVIII", "368 [= 368,000]", ". "),
                ("Eorum", "of those (gen. pl.)", " "), ("qui", "who", " "),
                ("domum", "home (acc. no prep.)", " "),
                ("redierunt", "returned (3rd pl. perf. of redeo)", " "),
                ("censu", "a census (abl. abs.)", " "), ("habito", "having been held (abl. abs.)", ", "),
                ("repertus", "found (perf. pass. part.)", " "), ("est", "was", " "),
                ("numerus", "the number (nom. sg.)", " "), ("milium", "of thousands (gen. pl.)", " "),
                ("C", "100", " "), ("et", "and", " "), ("X", "10 [= 110,000]", "."),
            ]),
        ],
        "words": [
            ["tabula, -ae (f.)", "writing tablet, official list, record"],
            ["litterae, -arum (f. pl.)", "letters of the alphabet; a letter / dispatch"],
            ["refero, referre, rettuli, relatus", "bring back, report"],
            ["summa, -ae (f.)", "total, sum"],
            ["redeo, redire, redii", "go back, return"],
            ["census, -us (m.)", "census, official count (censu habito = when a census was held)"],
        ],
        "chartExtra": [
            {
                "value": "numerals_c47",
                "label": "Roman Numerals in Caesar’s Final Tally",
                "columns": ["Numeral", "Value (× milia = 1,000)"],
                "rows": [
                    ["CCCLXVIII", "368 → 368,000 set out from Switzerland"],
                    ["C et X", "110 → 110,000 returned home after the war"],
                ],
                "note": "Congratulations! With B.G. I.29.3 you have read the entire Helvetian War — from “Gallia est omnis divisa in partes tres” (I.1.1) to the sobering census tablets (I.29.3).",
            }
        ],
        "rules": [
            {
                "title": "Why Were Helvetian Lists Written in Greek Letters?",
                "rule": "The Celtic Gauls had no alphabet of their own, so through trade with the Greek colony of Massilia (modern Marseille) they wrote the Gaulish language using the GREEK alphabet (litteris Graecis)!",
            },
            {
                "title": "The Stark Finale of the Helvetian War",
                "rule": "Caesar ends Part 1 of Book I without a word of boasting — just two cold numbers: 368,000 set out; 110,000 went home.",
            },
        ],
        "practiceTitle": "B.G. I.29.1, 3",
        "practice": [
            choose("c47_1", "Exercise 1.1", "In castris Helvetiorum tabulae repertae sunt litteris Graecis confectae et ad Caesarem relatae.",
                   ["In the camp of the Helvetii tablets written in Greek letters were found and brought to Caesar.",
                    "Caesar wrote tablets in Greek letters and sent them to the Helvetian camp.",
                    "Tablets written in Latin were burned in the Helvetian camp.",
                    "The Helvetii brought Greek letters to Caesar before the battle."],
                   "In the camp of the Helvetii tablets written in Greek letters were found and brought to Caesar."),
            choose("c47_2", "Exercise 1.2", "Eorum qui domum redierunt censu habito repertus est numerus milium C et X.",
                   ["When a census was held of those who returned home, the number was found to be 110,000.",
                    "Only 110 soldiers returned home after the census.",
                    "A census showed that 368,000 returned home.",
                    "Caesar forbade a census of those who returned home."],
                   "When a census was held of those who returned home, the number was found to be 110,000."),
            tiles("c47_3", "Exercise 2.1", "Tablets written in Greek letters were found in the camp.",
                  ["in", "castris", "tabulae", "repertae", "sunt", "litteris", "Graecis", "confectae"],
                  [[["in", "castris"]], [["tabulae", "repertae", "sunt"]], [["litteris", "Graecis", "confectae"]]]),
            tiles("c47_4", "Exercise 2.2", "When a census was held of those who returned home.",
                  ["eorum", "qui", "domum", "redierunt", "censu", "habito"],
                  [[["eorum", "qui", "domum", "redierunt"]], [["censu", "habito"]]]),
        ],
    }

    extra_map = [
        {"lesson": "XL", "verses": "B.G. I.22.1–3", "about": "prima luce · equo admisso — Considius’s false alarm & fog of war", "status": "Ready"},
        {"lesson": "XLI", "verses": "B.G. I.23.1, 3", "about": "iter ad Bibracte avertit — longe + superl., Helvetii take the bait", "status": "Ready"},
        {"lesson": "XLII", "verses": "B.G. I.24.1–2", "about": "in colle medio triplicem aciem — relative of purpose & triple line", "status": "Ready"},
        {"lesson": "XLIII", "verses": "B.G. I.25.1–2", "about": "remotis equis · pilis missis — Battle of Bibracte, javelins & swords", "status": "Ready"},
        {"lesson": "XLIV", "verses": "B.G. I.26.1–3", "about": "diu atque acriter pugnatum est — impersonal passive, fighting till night", "status": "Ready"},
        {"lesson": "XLV", "verses": "B.G. I.27.1–3", "about": "legatos de deditione · poposcit — Helvetian surrender & terms", "status": "Ready"},
        {"lesson": "XLVI", "verses": "B.G. I.28.2–3", "about": "in fines suos reverti iussit — sent home to rebuild, iubeo vs. impero", "status": "Ready"},
        {"lesson": "XLVII", "verses": "B.G. I.29.1, 3", "about": "tabulae litteris Graecis — the final census (368,000 → 110,000)", "status": "Ready"},
    ]

    data["johnLessons"] = [str(i) for i in range(1, 48)]
    data["unitMap"] = data["unitMap"][:39] + extra_map
    data["summary"] = "Complete 47-lesson inductive Classical Latin workbook covering the entire Helvetian War (De Bello Gallico I.1–29)."

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    total_ex = sum(len(l["practice"]) for l in lessons.values())
    total_w = len({w[0] for l in lessons.values() for w in l["words"]})
    print(f"Extended {PATH}: {len(lessons)} lessons, {total_ex} exercises, {total_w} unique vocab words.")


if __name__ == "__main__":
    main()
