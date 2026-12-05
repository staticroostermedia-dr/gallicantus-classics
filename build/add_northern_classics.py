#!/usr/bin/env python3
"""Add Beowulf (Old English), Old Irish Gateway (Pangur Bán & St. Patrick's Breastplate),
and Middle Welsh Gateway (Mabinogion — Pwyll opening) to Gallicantus Classics.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

def load_lex(lang):
    p = os.path.join(DATA, f"lex_{lang}.json")
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"lex": {}, "morph": [""]}

def save_lex(lang, obj):
    with open(os.path.join(DATA, f"lex_{lang}.json"), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
    fp = os.path.join(DATA, f"forms_{lang}.json")
    if not os.path.exists(fp):
        with open(fp, "w", encoding="utf-8") as f:
            json.dump({}, f)

def add_entries(lex_obj, items):
    by_l = {v["l"].lower(): int(k) for k, v in lex_obj["lex"].items()}
    nxt = max([int(k) for k in lex_obj["lex"].keys()] + [0]) + 1
    ids = {}
    for key, head, gloss, pos, etym in items:
        if head.lower() in by_l:
            ids[key] = by_l[head.lower()]
        else:
            lex_obj["lex"][str(nxt)] = {"l": head, "h": head, "g": gloss, "p": pos, "e": etym}
            by_l[head.lower()] = nxt
            ids[key] = nxt
            nxt += 1
    return ids

def add_morph(lex_obj, m):
    if m not in lex_obj["morph"]:
        lex_obj["morph"].append(m)
    return lex_obj["morph"].index(m)

def make_tokens(lex_obj, ids, pairs):
    out = []
    for surf, key, m in pairs:
        mi = add_morph(lex_obj, m)
        out.append([surf, ids[key], mi])
    return out

# ── 1. BEOWULF OPENING (Old English) ────────────────────────────────────────
ang_lex = load_lex("ang")
beo_ids = add_entries(ang_lex, [
    ("hwæt", "hwæt", "Lo! Listen! Hark!", "interjection", "Famous opening call of Old English heroic poetry ('What! / Listen!')."),
    ("wē", "wē", "we", "pronoun", "Modern English 'we'."),
    ("gārdena", "Gār-Dene", "Spear-Danes", "noun", "Compound of gār ('spear') + Dene ('Danes')."),
    ("in", "in", "in", "preposition", "Modern English 'in'."),
    ("ġēardagum", "ġēar-dæġ", "days of yore, days of old", "noun", "ġēar ('year') + dæġ ('day'); dat. pl. -um."),
    ("þēodcyninga", "þēod-cyning", "people-king, nation-king", "noun", "þēod ('people') + cyning ('king'); gen. pl. -a."),
    ("þrym", "þrymm", "glory, might, renown", "noun", "Heroic glory or majesty."),
    ("ġefrūnon", "ġefriġnan", "to hear of, learn by asking", "verb", "Past 1pl. ġefrūnon = 'we have heard of'."),
    ("hū", "hū", "how", "adverb", "Modern English 'how'."),
    ("þā", "þā", "the, those", "pronoun", "Plural demonstrative/article."),
    ("æþelingas", "æþeling", "prince, nobleman", "noun", "From æþele ('noble')."),
    ("ellen", "ellen", "courage, valor, heroic deed", "noun", "Key Old English poetic word for valor."),
    ("fremedon", "fremman", "to perform, accomplish, do", "verb", "Past 3pl. fremedon = 'performed'."),
    ("oft", "oft", "often", "adverb", "Modern English 'often / oft'."),
    ("scyld", "Scyld Scēfing", "Scyld Scefing (mythic Danish king)", "noun", "Literally 'Shield, son of Sheaf'."),
    ("sceaþena", "sceaþa", "foe, enemy, harmer", "noun", "Related to Modern English 'scathe / unscathed'."),
    ("þrēatum", "þrēat", "troop, band, host", "noun", "Modern English 'threat' (originally 'crowd/pressure')."),
    ("monegum", "maniġ", "many", "adjective", "Modern English 'many'."),
    ("mǣġþum", "mǣġþ", "tribe, kindred, nation", "noun", "From mǣġ ('kinsman')."),
    ("meodosetla", "meodu-setl", "mead-bench, hall-seat", "noun", "meodu ('mead') + setl ('seat')."),
    ("oftēah", "oftēon", "to wrest away, deprive of", "verb", "Past 3sg. of oftēon."),
    ("egsode", "egsian", "to terrify, awe", "verb", "Related to eġe ('awe')."),
    ("eorlas", "eorl", "warrior, nobleman, earl", "noun", "Modern English 'earl'."),
    ("þæt", "þæt", "that", "pronoun", "Modern English 'that'."),
    ("wæs", "wesan", "was", "verb", "Modern English 'was'."),
    ("gōd", "gōd", "good", "adjective", "Modern English 'good'."),
    ("cyning", "cyning", "king", "noun", "Modern English 'king'."),
])
save_lex("ang", ang_lex)

beo_dir = os.path.join(DATA, "works", "beowulf-open")
os.makedirs(beo_dir, exist_ok=True)
beo_ch1 = {
    "id": "beowulf-open", "ch": 1, "title": "Beowulf — Opening (Lines 1–11)",
    "lang": "ang",
    "sections": [
        {
            "n": "1–3",
            "t": make_tokens(ang_lex, beo_ids, [
                ("Hwæt!", "hwæt", "interj."), ("Wē", "wē", "nom. pl."), ("Gār-Dena", "gārdena", "gen. pl."),
                ("in", "in", "prep."), ("ġēardagum,", "ġēardagum", "dat. pl."),
                ("þēodcyninga,", "þēodcyninga", "gen. pl."), ("þrym", "þrym", "acc. sg."),
                ("ġefrūnon,", "ġefrūnon", "past 1pl."), ("hū", "hū", "adv."),
                ("þā", "þā", "nom. pl."), ("æþelingas", "æþelingas", "nom. pl."),
                ("ellen", "ellen", "acc. sg."), ("fremedon.", "fremedon", "past 3pl."),
            ]),
            "en": "Lo! We have heard of the glory of the Spear-Danes in days of yore, of the nation-kings — how those princes performed deeds of valor."
        },
        {
            "n": "4–6",
            "t": make_tokens(ang_lex, beo_ids, [
                ("Oft", "oft", "adv."), ("Scyld", "scyld", "nom. sg."), ("Scēfing", "scyld", "nom. sg."),
                ("sceaþena", "sceaþena", "gen. pl."), ("þrēatum,", "þrēatum", "dat. pl."),
                ("monegum", "monegum", "dat. pl."), ("mǣġþum,", "mǣġþum", "dat. pl."),
                ("meodosetla", "meodosetla", "gen. pl."), ("oftēah,", "oftēah", "past 3sg."),
                ("egsode", "egsode", "past 3sg."), ("eorlas.", "eorlas", "acc. pl."),
            ]),
            "en": "Often Scyld Scefing wrested mead-benches away from troops of foes, from many tribes; he terrified the warriors."
        },
        {
            "n": "11",
            "t": make_tokens(ang_lex, beo_ids, [
                ("Þæt", "þæt", "nom. sg."), ("wæs", "wæs", "past 3sg."),
                ("gōd", "gōd", "nom. sg."), ("cyning!", "cyning", "nom. sg."),
            ]),
            "en": "That was a good king!"
        },
    ]
}
with open(os.path.join(beo_dir, "1.json"), "w", encoding="utf-8") as f:
    json.dump(beo_ch1, f, ensure_ascii=False, separators=(",", ":"))

# ── 2. OLD IRISH GATEWAY (Pangur Bán & St. Patrick's Breastplate) ───────────
sga_lex = load_lex("sga")
sga_ids = add_entries(sga_lex, [
    ("messe", "messe", "I (emphatic)", "pronoun", "Emphatic 1st sg. pronoun in Old Irish."),
    ("ocus", "ocus", "and", "conjunction", "Ancestor of Modern Irish agus ('and')."),
    ("pangur", "Pangur Bán", "Pangur Bán ('White Pangur', the monk's cat)", "noun", "bán = 'white' (Old Irish)."),
    ("cechtar", "cechtar", "each of the two", "pronoun", "cechtar nathar = 'each of us two'."),
    ("nathar", "nathar", "of us two", "pronoun", "1st person dual genitive pronoun."),
    ("fri", "fri", "at, toward, against", "preposition", "Standard Old Irish preposition."),
    ("a", "a", "his, its", "pronoun", "Possessive pronoun."),
    ("saindán", "sain-dán", "special art, craft, calling", "noun", "sain ('special') + dán ('art, poem, craft')."),
    ("bíth", "bíid", "is wont to be, habitually is", "verb", "Habitual present of the substantive verb attá."),
    ("menma", "menmae", "mind, thought, attention", "noun", "Cognate with Latin mēns, English 'mind'."),
    ("seilgg", "selg", "hunting, chase", "noun", "Dative sg. seilgg = 'at hunting'."),
    ("mu", "mo", "my", "pronoun", "Possessive 1sg."),
    ("chēin", "cían", "own, self (in mu menma céin)", "pronoun", "Emphasizes 'my own mind'."),
    ("saincheird", "sain-cherd", "special craft, skill", "noun", "sain + cerd ('craft')."),
    ("caraim", "caraid", "to love", "verb", "1sg. caraim = 'I love'; cognate with Latin cārus ('dear')."),
    ("fós", "foss", "rest, quiet, stillness", "noun", "Stillness of the monastery study."),
    ("ferr", "ferr", "better", "adjective", "Comparative of maith ('good')."),
    ("cach", "cach", "every, all", "pronoun", "cach clú = 'every fame'."),
    ("clú", "clú", "fame, renown", "noun", "Cognate with Greek κλέος (kleos), Latin inclutus!"),
    ("oc", "oc", "at, by, with", "preposition", "Ancestor of Modern Irish ag."),
    ("mu_lebran", "lebor", "little book, manuscript", "noun", "Diminutive lebrán from Latin liber ('book')."),
    ("léir", "léir", "diligent, clear, attentive", "adjective", "lér-ingnu = 'diligent understanding'."),
    ("atomriug", "ad-érig", "I bind myself, I arise", "verb", "Opening word of St. Patrick's Breastplate (Lorica): 'I arise today!'"),
    ("indiu", "indiu", "today", "adverb", "Ancestor of Modern Irish inniu ('today')."),
    ("niurt", "nert", "strength, power, might", "noun", "Dative sg. niurt = 'through strength'; cognate with Greek ἀνήρ / Welsh nerth."),
    ("trén", "trén", "mighty, strong", "adjective", "niurt trén = 'through a mighty strength'."),
    ("togairm", "to-gairm", "invocation, calling upon", "noun", "From gairm ('call, cry')."),
    ("trínoite", "Trínóit", "Trinity", "noun", "Loanword from Latin Trīnitās."),
    ("críst", "Críst", "Christ", "noun", "From Latin Chrīstus / Greek Χριστός."),
    ("limm", "la", "with me", "preposition", "Conjugated preposition: la + 1sg. = limm ('with me')."),
    ("rium", "re", "before me", "preposition", "Conjugated preposition: re + 1sg. = rium."),
    ("im_degaid", "i ndegaid", "behind me", "preposition", "Compound preposition."),
    ("indium", "i", "within me", "preposition", "Conjugated preposition: i + 1sg. = indium."),
])
save_lex("sga", sga_lex)

sga_dir = os.path.join(DATA, "works", "old-irish-gateway")
os.makedirs(sga_dir, exist_ok=True)
sga_ch1 = {
    "id": "old-irish-gateway", "ch": 1, "title": "Pangur Bán (9th c. AD, Stanza 1–2)",
    "lang": "sga",
    "sections": [
        {
            "n": "1",
            "t": make_tokens(sga_lex, sga_ids, [
                ("Messe", "messe", "pron. 1sg."), ("ocus", "ocus", "conj."),
                ("Pangur", "pangur", "nom. sg."), ("Bán,", "pangur", "adj."),
                ("cechtar", "cechtar", "pron."), ("nathar", "nathar", "gen. dual"),
                ("fri", "fri", "prep."), ("a", "a", "poss."), ("saindán:", "saindán", "acc. sg."),
                ("bíth", "bíth", "pres. hab. 3sg."), ("a", "a", "poss."),
                ("menma-sam", "menma", "nom. sg."), ("fri", "fri", "prep."),
                ("seilgg,", "seilgg", "dat. sg."), ("mu", "mu", "poss. 1sg."),
                ("menma", "menma", "nom. sg."), ("céin", "chēin", "pron."),
                ("im", "indium", "prep."), ("saincheird.", "saincheird", "dat. sg."),
            ]),
            "en": "I and Pangur Bán, each of us two at his special art: his mind is set on hunting, my own mind on my special craft (scholarship)."
        },
        {
            "n": "2",
            "t": make_tokens(sga_lex, sga_ids, [
                ("Caraim-se", "caraim", "pres. 1sg."), ("fos,", "fós", "acc. sg."),
                ("ferr", "ferr", "comp. adj."), ("cach", "cach", "pron."),
                ("clú,", "clú", "nom. sg."), ("oc", "oc", "prep."),
                ("mu", "mu", "poss. 1sg."), ("lebrán", "mu_lebran", "dat. sg."),
                ("léir.", "léir", "adj."),
            ]),
            "en": "I love quiet — better than all fame — diligently over my little book."
        },
    ]
}
sga_ch2 = {
    "id": "old-irish-gateway", "ch": 2, "title": "St. Patrick’s Breastplate (Lorica, 8th c. AD)",
    "lang": "sga",
    "sections": [
        {
            "n": "1",
            "t": make_tokens(sga_lex, sga_ids, [
                ("Atomriug", "atomriug", "pres. 1sg."), ("indiu", "indiu", "adv."),
                ("niurt", "niurt", "dat. sg."), ("trén,", "trén", "adj."),
                ("togairm", "togairm", "dat. sg."), ("Trínoite.", "trínoite", "gen. sg."),
            ]),
            "en": "I arise today through a mighty strength, the invocation of the Trinity."
        },
        {
            "n": "2",
            "t": make_tokens(sga_lex, sga_ids, [
                ("Críst", "críst", "nom. sg."), ("limm,", "limm", "prep. 1sg."),
                ("Críst", "críst", "nom. sg."), ("rium,", "rium", "prep. 1sg."),
                ("Críst", "críst", "nom. sg."), ("im degaid,", "im_degaid", "prep. 1sg."),
                ("Críst", "críst", "nom. sg."), ("indium.", "indium", "prep. 1sg."),
            ]),
            "en": "Christ with me, Christ before me, Christ behind me, Christ within me."
        },
    ]
}
with open(os.path.join(sga_dir, "1.json"), "w", encoding="utf-8") as f:
    json.dump(sga_ch1, f, ensure_ascii=False, separators=(",", ":"))
with open(os.path.join(sga_dir, "2.json"), "w", encoding="utf-8") as f:
    json.dump(sga_ch2, f, ensure_ascii=False, separators=(",", ":"))

# ── 3. MIDDLE WELSH GATEWAY (Mabinogion — Pwyll, Prince of Dyfed) ───────────
wlm_lex = load_lex("wlm")
wlm_ids = add_entries(wlm_lex, [
    ("pwyll", "Pwyll", "Pwyll (lit. 'wisdom, prudence')", "noun", "Hero of the First Branch of the Mabinogion."),
    ("pendeuic", "pendefig", "prince, chief, lord", "noun", "Old/Middle Welsh word for a sovereign prince."),
    ("dyuet", "Dyfed", "Dyfed (kingdom in southwest Wales)", "noun", "Ancient Welsh kingdom."),
    ("a", "a", "who / (preverbal particle)", "particle", "Links a fronted subject to its verb in Middle Welsh."),
    ("oed", "oedd", "was (imperfect 3sg. of bod)", "verb", "Standard Middle Welsh past of 'to be'."),
    ("yn", "yn", "(predicative particle)", "particle", "Links 'was' to a noun or adjective."),
    ("arglwyd", "arglwydd", "lord, master", "noun", "Middle/Modern Welsh word for 'lord'."),
    ("ar", "ar", "over, upon", "preposition", "Standard Welsh preposition."),
    ("seith", "saith", "seven", "numeral", "Cognate with Latin septem, Greek ἑπτά, English 'seven'."),
    ("cantref", "cantref", "hundred-townships (administrative district)", "noun", "cant ('hundred') + tref ('town/homestead')."),
    ("a_conj", "a / ac", "and", "conjunction", "Standard Welsh conjunction."),
    ("treigylgweith", "treigylgweith", "once upon a time, on a certain occasion", "adverb", "Classic Middle Welsh story opener."),
    ("yd", "yd", "(preverbal particle)", "particle", "Introduces a verb after an adverbial phrase."),
    ("yn_in", "yn", "in, at", "preposition", "Causes nasal mutation in Welsh."),
    ("arberth", "Arberth", "Narberth (royal court of Dyfed)", "noun", "Main palace of Pwyll."),
    ("prif", "prif", "chief, principal", "adjective", "Borrowed from Latin prīmus ('first')."),
    ("lys", "llys", "court, palace", "noun", "Mutated from llys → lys; cognate with Old Irish less."),
    ("idaw", "iddo", "to him, his", "preposition", "Conjugated preposition i ('to') + 3ms."),
    ("medwl", "meddwl", "thought, mind", "noun", "daeth yn ei feddwl = 'it came into his mind'."),
    ("mynet", "myned", "to go", "verb", "Verbal noun ('going / to go')."),
    ("hely", "hela", "to hunt, hunting", "verb", "Verbal noun ('hunting')."),
])
save_lex("wlm", wlm_lex)

wlm_dir = os.path.join(DATA, "works", "mabinogion-pwyll")
os.makedirs(wlm_dir, exist_ok=True)
wlm_ch1 = {
    "id": "mabinogion-pwyll", "ch": 1, "title": "Pwyll, Prince of Dyfed — Opening (Mabinogion)",
    "lang": "wlm",
    "sections": [
        {
            "n": "1",
            "t": make_tokens(wlm_lex, wlm_ids, [
                ("Pwyll", "pwyll", "name"), ("Pendeuic", "pendeuic", "noun"),
                ("Dyuet", "dyuet", "name"), ("a", "a", "part."),
                ("oed", "oed", "impf. 3sg."), ("yn", "yn", "part."),
                ("arglwyd", "arglwyd", "noun"), ("ar", "ar", "prep."),
                ("seith", "seith", "num."), ("cantref", "cantref", "noun"),
                ("Dyuet.", "dyuet", "name"),
            ]),
            "en": "Pwyll, Prince of Dyfed, was lord over the seven cantrefs of Dyfed."
        },
        {
            "n": "2",
            "t": make_tokens(wlm_lex, wlm_ids, [
                ("A", "a_conj", "conj."), ("threigylgweith", "treigylgweith", "adv."),
                ("yd", "yd", "part."), ("oed", "oed", "impf. 3sg."),
                ("yn", "yn_in", "prep."), ("Arberth,", "arberth", "name"),
                ("prif", "prif", "adj."), ("lys", "lys", "noun"),
                ("idaw,", "idaw", "prep. 3ms"), ("ac", "a_conj", "conj."),
                ("yn", "yn", "part."), ("y", "a", "poss."),
                ("medwl", "medwl", "noun"), ("mynet", "mynet", "v.n."),
                ("y", "a", "prep."), ("hely.", "hely", "v.n."),
            ]),
            "en": "And once upon a time he was at Arberth, his chief court, and it came into his mind to go hunting."
        },
    ]
}
with open(os.path.join(wlm_dir, "1.json"), "w", encoding="utf-8") as f:
    json.dump(wlm_ch1, f, ensure_ascii=False, separators=(",", ":"))

# ── UPDATE catalog.json ─────────────────────────────────────────────────────
cat_path = os.path.join(DATA, "catalog.json")
with open(cat_path, "r", encoding="utf-8") as f:
    cat = json.load(f)

existing = {w["id"] for w in cat}
new_works = [
    {
        "id": "beowulf-open",
        "title": "Beowulf (Opening)",
        "author": "Anonymous Anglo-Saxon Poet",
        "lang": "ang",
        "era": "Old English · c. 700–1000 AD",
        "level": "intermediate",
        "collection": "classical",
        "blurb": "“Hwæt! Wē Gār-Dena…” — The famous opening of the greatest Old English epic, with every word linked to its dictionary form and plain-English pronunciation.",
        "chapters": [1],
        "hasEnglish": True
    },
    {
        "id": "old-irish-gateway",
        "title": "Old Irish Gateway (Pangur Bán & St. Patrick)",
        "author": "Reichenau Monk & St. Patrick’s Lorica",
        "lang": "sga",
        "era": "Old Irish · 8th–9th c. AD",
        "level": "beginner",
        "collection": "classical",
        "blurb": "Two beloved gems of early medieval Ireland: the 9th-century monk’s poem to his white cat Pangur Bán, and the opening of St. Patrick’s Breastplate.",
        "chapters": [1, 2],
        "hasEnglish": True
    },
    {
        "id": "mabinogion-pwyll",
        "title": "The Mabinogion: Pwyll, Prince of Dyfed",
        "author": "White Book of Rhydderch",
        "lang": "wlm",
        "era": "Middle Welsh · c. 11th–12th c. AD",
        "level": "beginner",
        "collection": "classical",
        "blurb": "The opening of the First Branch of the Mabinogion — Wales’s earliest prose masterpiece, tap-to-parse with etymologies and English translation.",
        "chapters": [1],
        "hasEnglish": True
    }
]
for nw in new_works:
    if nw["id"] not in existing:
        cat.append(nw)

# Update Old English workbook lesson count in catalog if present
for w in cat:
    if w["id"] == "oe-gateway":
        w["workbookLessons"] = 12

with open(cat_path, "w", encoding="utf-8") as f:
    json.dump(cat, f, ensure_ascii=False, indent=2)

print(f"Added 3 Northern European classics (Beowulf, Old Irish, Middle Welsh). Catalog now has {len(cat)} titles.")
