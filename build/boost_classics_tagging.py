#!/usr/bin/env python3
"""
Pass 2 Morphology Linker for Gallicantus Classics:
Boosts Greek & Latin word-level tagging across all works by handling:
  - Greek contract-verb aorist/future stems (-ήσα- -> -έω/-άω, -ώσα- -> -όω)
  - Greek participles (-σαντας, -σαντες, -σας, -μενος, -οντες, -ουντες, -θεις...)
  - Greek augmented verbs & compound preverbs (κατέπαυσεν -> καταπαύω, περιέμενεν -> περιμένω)
  - Latin perfect/supine/gerundive/comparative stems
Merges all newly matched lemmas into lex_grc.json / lex_lat.json.
"""
import glob
import json
import os
import sys

sys.path.insert(0, "/Users/babble/.gemini/antigravity/scratch/gallicantus-classics/build")
import build_classics as bc

OUT_DATA = bc.OUT_DATA
GAL_DATA = bc.GAL_DATA


def build_enhanced_greek_matcher(lexicon):
    # Map normalized lemma -> li (preferring non-proper, lower li)
    lem_to_li = {}
    stem_to_li = {}
    for li_str, row in lexicon.items():
        li = int(li_str)
        lem = row[0]
        k = bc.gnorm(lem)
        if not k:
            continue
        if k not in lem_to_li:
            lem_to_li[k] = li
        # Build verb & noun stems (min len 4)
        for suf in ("εω", "αω", "οω", "ευω", "ιζω", "αζω", "ομαι", "μαι", "ω", "ος", "ον", "ης", "ας", "ις", "υς", "η", "α"):
            if k.endswith(suf) and len(k) - len(suf) >= 4:
                st = k[:-len(suf)]
                if st not in stem_to_li:
                    stem_to_li[st] = li
                # Contract verb lengthened stems: μαρτυρέω -> μαρτυρησ-
                if suf == "εω":
                    stem_to_li.setdefault(st + "ησ", li)
                    stem_to_li.setdefault(st + "ηθ", li)
                    stem_to_li.setdefault(st + "ηκ", li)
                    stem_to_li.setdefault(st + "ουντ", li)
                    stem_to_li.setdefault(st + "ουμ", li)
                elif suf == "αω":
                    stem_to_li.setdefault(st + "ησ", li)
                    stem_to_li.setdefault(st + "ασ", li)
                    stem_to_li.setdefault(st + "ωμ", li)
                elif suf == "οω":
                    stem_to_li.setdefault(st + "ωσ", li)
                    stem_to_li.setdefault(st + "ωθ", li)
                elif suf in ("ιζω", "αζω"):
                    stem_to_li.setdefault(st + "ισ", li)
                    stem_to_li.setdefault(st + "ασ", li)
                break

    GRC_ENDINGS = tuple(e.replace("ς", "σ") for e in (
        "θησονται", "θησεται", "θησομαι", "θηναι", "θεντας", "θεντες", "θεντος", "θεντων", "θεισα", "θεις",
        "σαντας", "σαντες", "σαντος", "σαντων", "σαντι", "σαντα", "σασα", "σασαι", "σαμεν", "σατε", "σασθαι", "σαι", "σας", "σεν", "σε", "σα",
        "μενοις", "μενους", "μενων", "μενος", "μενον", "μενου", "μενω", "μενη", "μενην", "μενης", "μενοι", "μενα",
        "οντας", "οντες", "οντος", "οντων", "οντι", "οντα", "ουσας", "ουσαι", "ουσης", "ουσα", "ουντας", "ουντες", "ουντων",
        "εσθαι", "ονται", "εται", "ομαι", "ομεν", "ετε", "ουσι", "ουσιν", "ειν", "εις", "ει",
        "ων", "ους", "οις", "αις", "ας", "ος", "ον", "ου", "ης", "ην", "αν", "ιν", "υν", "α", "η", "ω", "ι",
    ))
    PREVERBS = ("κατα", "παρα", "περι", "μετα", "υπο", "απο", "επι", "δια", "ανα", "αντι", "προσ", "συν", "προ", "εισ", "εκ", "εν", "υπερ")

    def try_match(k: str):
        if k in lem_to_li:
            return lem_to_li[k]
        # Direct stem match after stripping inflectional endings
        for end in GRC_ENDINGS:
            if k.endswith(end) and len(k) - len(end) >= 4:
                st = k[:-len(end)]
                if st in stem_to_li:
                    return stem_to_li[st]
                # Try with sigma kept (e.g. μαρτυρησ + αντας -> μαρτυρησ)
                if end.startswith("σ") and (st + "σ") in stem_to_li:
                    return stem_to_li[st + "σ"]
        # Strip syllabic augment ε- (e.g. εγραψαμεν -> γραψαμεν)
        if k.startswith("ε") and len(k) >= 6:
            res = try_match(k[1:])
            if res is not None:
                return res
        # Strip compound preverb + internal augment (e.g. κατεπαυσεν -> κατα + παυσεν, περιεμενεν -> περι + μενεν)
        for pv in PREVERBS:
            if k.startswith(pv) and len(k) - len(pv) >= 5:
                rest = k[len(pv):]
                if rest.startswith("ε") and len(rest) >= 5:
                    # Try full compound unaugmented: pv + rest[1:]
                    cand = pv + rest[1:]
                    for end in GRC_ENDINGS:
                        if cand.endswith(end) and len(cand) - len(end) >= 5:
                            st = cand[:-len(end)]
                            if st in stem_to_li:
                                return stem_to_li[st]
                    # Also try elided preverb vowel (κατε- -> κατα-)
                # Check elided preverb + ε (κατεπαυσεν -> κατ + ε + παυσεν)
            if len(pv) >= 3 and pv[-1] in "αεο" and k.startswith(pv[:-1] + "ε") and len(k) - len(pv) >= 4:
                cand = pv + k[len(pv):]
                for end in GRC_ENDINGS:
                    if cand.endswith(end) and len(cand) - len(end) >= 5:
                        st = cand[:-len(end)]
                        if st in stem_to_li:
                            return stem_to_li[st]
        return None

    return try_match


def build_enhanced_latin_matcher(latlex):
    stem_to_li = {}
    for li, (lem, pos, lsid) in enumerate(latlex):
        if pos == "PROPN":
            continue
        k = bc.lnorm(lem)
        if len(k) < 4:
            continue
        for suf in ("are", "ere", "ire", "ari", "eri", "iri", "us", "um", "a", "is", "es", "or", "o", "er", "e"):
            if k.endswith(suf) and len(k) - len(suf) >= 3:
                st = k[:-len(suf)]
                stem_to_li.setdefault(st, li)
                break

    LAT_ENDINGS = (
        "averunt", "avisset", "avisse", "atibus", "ionibus", "issimis", "issimos", "issimas", "issimus",
        "bantur", "batur", "bamus", "batis", "erunt", "issent", "isset", "erant", "erat",
        "andum", "endum", "andos", "endos", "andis", "endis", "ioris", "iorem", "iores", "iorum",
        "atus", "atum", "atos", "atas", "atis", "atae", "ata", "ato", "ati",
        "ntur", "mini", "mur", "tur", "mus", "tis", "nt", "re", "ri",
        "orum", "arum", "ibus", "ium", "um", "os", "as", "is", "es", "ae", "am", "em", "us", "a", "o", "i", "e",
    )

    def try_match(k: str):
        for end in LAT_ENDINGS:
            if k.endswith(end) and len(k) - len(end) >= 3:
                st = k[:-len(end)]
                if st in stem_to_li:
                    return stem_to_li[st]
        return None

    return try_match


def main():
    lexicon = json.load(open(f"{GAL_DATA}/lexicon.json", encoding="utf-8"))
    latlex = json.load(open(f"{GAL_DATA}/latlex.json", encoding="utf-8"))
    gdict, lsj, etym, desc, forms = {}, {}, {}, {}, {}
    for p in glob.glob(f"{GAL_DATA}/dict/*.json"): gdict.update(json.load(open(p, encoding="utf-8")))
    for p in glob.glob(f"{GAL_DATA}/lsj/*.json"): lsj.update(json.load(open(p, encoding="utf-8")))
    for p in glob.glob(f"{GAL_DATA}/etym/*.json"): etym.update(json.load(open(p, encoding="utf-8")))
    for p in glob.glob(f"{GAL_DATA}/desc/*.json"): desc.update(json.load(open(p, encoding="utf-8")))
    for p in glob.glob(f"{GAL_DATA}/forms/*.json"): forms.update(json.load(open(p, encoding="utf-8")))

    ls, letym, ldesc, lforms = {}, {}, {}, {}
    for p in glob.glob(f"{GAL_DATA}/ls/*.json"): ls.update(json.load(open(p, encoding="utf-8")))
    for p in glob.glob(f"{GAL_DATA}/letym/*.json"): letym.update(json.load(open(p, encoding="utf-8")))
    for p in glob.glob(f"{GAL_DATA}/ldesc/*.json"): ldesc.update(json.load(open(p, encoding="utf-8")))
    for p in glob.glob(f"{GAL_DATA}/lforms/*.json"): lforms.update(json.load(open(p, encoding="utf-8")))

    lex_grc_obj = json.load(open(f"{OUT_DATA}/lex_grc.json", encoding="utf-8"))
    forms_grc_obj = json.load(open(f"{OUT_DATA}/forms_grc.json", encoding="utf-8"))
    lex_lat_obj = json.load(open(f"{OUT_DATA}/lex_lat.json", encoding="utf-8"))
    forms_lat_obj = json.load(open(f"{OUT_DATA}/forms_lat.json", encoding="utf-8"))

    match_grc = build_enhanced_greek_matcher(lexicon)
    match_lat = build_enhanced_latin_matcher(latlex)

    cat = json.load(open(f"{OUT_DATA}/catalog.json", encoding="utf-8"))
    new_grc_li = set()
    new_lat_li = set()
    total_boosted = 0

    for w in cat:
        if w["lang"] not in ("greek", "latin"):
            continue
        is_grc = w["lang"] == "greek"
        wdir = f"{OUT_DATA}/works/{w['id']}"
        boosted = 0
        total_w = 0
        tagged_w = 0
        for ch in w["chapters"]:
            fpath = f"{wdir}/{ch}.json"
            rows = json.load(open(fpath, encoding="utf-8"))
            changed = False
            for row in rows:
                for tok in row[1]:
                    total_w += 1
                    if len(tok) >= 4:
                        tagged_w += 1
                        continue
                    k = bc.gnorm(tok[0]) if is_grc else bc.lnorm(tok[0])
                    if not k or len(k) < 3:
                        continue
                    li = match_grc(k) if is_grc else match_lat(k)
                    if li is not None:
                        tok.extend([li, 0])
                        boosted += 1
                        tagged_w += 1
                        changed = True
                        if is_grc: new_grc_li.add(li)
                        else: new_lat_li.add(li)
            if changed:
                json.dump(rows, open(fpath, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        total_boosted += boosted
        if boosted:
            print(f"  {w['id']:18s}: +{boosted:4d} words linked -> {tagged_w}/{total_w} ({100*tagged_w/total_w:.1f}%)")

    # Merge any newly referenced lemmas
    for li in sorted(new_grc_li):
        k = str(li)
        if k not in lex_grc_obj["lex"] and k in lexicon:
            row = lexicon[k]
            et = etym.get(k, {})
            lex_grc_obj["lex"][k] = {
                "l": row[0], "tr": row[3] if len(row) > 3 else "", "p": row[2] if len(row) > 2 else "",
                "g": row[1] if len(row) > 1 else "",
                "as": gdict.get(k) if isinstance(gdict.get(k), (str, list)) else "",
                "lsj": lsj.get(k) if isinstance(lsj.get(k), (str, list)) else "",
                "e": et.get("t", "") if isinstance(et, dict) else (et if isinstance(et, str) else ""),
                "d": desc.get(k, [])[:8] if isinstance(desc.get(k, []), list) else [],
            }
        if k not in forms_grc_obj and k in forms and isinstance(forms[k], dict) and forms[k].get("f"):
            forms_grc_obj[k] = [[r[0], r[2]] for r in forms[k]["f"][:14]]

    for li in sorted(new_lat_li):
        k = str(li)
        if k not in lex_lat_obj["lex"]:
            lem, pos, lsid = latlex[li]
            ls_e = ls.get(str(lsid)) if lsid != -1 else None
            et = letym.get(k, {})
            lex_lat_obj["lex"][k] = {
                "l": lem, "h": ls_e[0] if ls_e else lem, "p": pos, "g": ls_e[1] if ls_e else "",
                "e": et.get("t", "") if isinstance(et, dict) else (et if isinstance(et, str) else ""),
                "d": ldesc.get(k, [])[:8] if isinstance(ldesc.get(k, []), list) else [],
            }
        if k not in forms_lat_obj and k in lforms:
            forms_lat_obj[k] = [[r[0], r[2]] for r in lforms[k][:14]]

    json.dump(lex_grc_obj, open(f"{OUT_DATA}/lex_grc.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    json.dump(forms_grc_obj, open(f"{OUT_DATA}/forms_grc.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    json.dump(lex_lat_obj, open(f"{OUT_DATA}/lex_lat.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    json.dump(forms_lat_obj, open(f"{OUT_DATA}/forms_lat.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(f"TOTAL BOOSTED: +{total_boosted} words across all Classics works!")


if __name__ == "__main__":
    main()
