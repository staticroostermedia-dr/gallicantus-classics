#!/usr/bin/env python3
"""
Import the complete Gospel of John (Greek + Vulgate Latin, all 21 chapters,
100% morphologically tagged + English) and both Workbooks (50-lesson Greek
Harper & Weidner + 20-lesson Latin) from Gallicantus into Gallicantus Classics.
"""
import glob
import json
import os
import re
import shutil

GAL_ROOT = "/Users/babble/.gemini/antigravity/scratch/septuagint-workbook"
GAL_DATA = f"{GAL_ROOT}/data"
CLS_ROOT = "/Users/babble/.gemini/antigravity/scratch/gallicantus-classics"
OUT_DATA = f"{CLS_ROOT}/data"


def attach_punct(full_str: str, toks_raw):
    """Attach trailing punctuation from full_str onto [[word, li, mi], ...] -> [[word, after, li, mi], ...]."""
    out = []
    pos = 0
    n = len(full_str)
    for idx, item in enumerate(toks_raw):
        w = item[0]
        li = item[1] if len(item) > 1 else -1
        mi = item[2] if len(item) > 2 else 0
        found = full_str.find(w, pos)
        if found != -1:
            end = found + len(w)
            # Capture trailing non-letter punctuation + whitespace
            m = re.match(r"[^A-Za-zÀ-ÿæœÆŒα-ωΑ-Ωἀ-῿ά-ώΆ-Ώ]*", full_str[end:])
            after = m.group(0) if m else (" " if idx < len(toks_raw) - 1 else "")
            pos = end + len(after)
        else:
            after = " " if idx < len(toks_raw) - 1 else ""
        if li is not None and li >= 0:
            out.append([w, after, li, mi])
        else:
            out.append([w, after])
    return out


def main():
    print("Loading Gallicantus lexicon & forms...")
    latlex = json.load(open(f"{GAL_DATA}/latlex.json", encoding="utf-8"))
    ls = {}
    for p in glob.glob(f"{GAL_DATA}/ls/*.json"):
        ls.update(json.load(open(p, encoding="utf-8")))
    letym = {}
    for p in glob.glob(f"{GAL_DATA}/letym/*.json"):
        letym.update(json.load(open(p, encoding="utf-8")))
    ldesc = {}
    for p in glob.glob(f"{GAL_DATA}/ldesc/*.json"):
        ldesc.update(json.load(open(p, encoding="utf-8")))
    lforms = {}
    for p in glob.glob(f"{GAL_DATA}/lforms/*.json"):
        lforms.update(json.load(open(p, encoding="utf-8")))

    lexicon = json.load(open(f"{GAL_DATA}/lexicon.json", encoding="utf-8"))
    gdict = {}
    for p in glob.glob(f"{GAL_DATA}/dict/*.json"):
        gdict.update(json.load(open(p, encoding="utf-8")))
    lsj = {}
    for p in glob.glob(f"{GAL_DATA}/lsj/*.json"):
        lsj.update(json.load(open(p, encoding="utf-8")))
    etym = {}
    for p in glob.glob(f"{GAL_DATA}/etym/*.json"):
        etym.update(json.load(open(p, encoding="utf-8")))
    desc = {}
    for p in glob.glob(f"{GAL_DATA}/desc/*.json"):
        desc.update(json.load(open(p, encoding="utf-8")))
    forms = {}
    for p in glob.glob(f"{GAL_DATA}/forms/*.json"):
        forms.update(json.load(open(p, encoding="utf-8")))

    lex_lat_obj = json.load(open(f"{OUT_DATA}/lex_lat.json", encoding="utf-8"))
    forms_lat_obj = json.load(open(f"{OUT_DATA}/forms_lat.json", encoding="utf-8"))
    lex_grc_obj = json.load(open(f"{OUT_DATA}/lex_grc.json", encoding="utf-8"))
    forms_grc_obj = json.load(open(f"{OUT_DATA}/forms_grc.json", encoding="utf-8"))

    used_grc_li = set()
    used_lat_li = set()

    # 1. Gospel of John (Greek + English, Ch. 1–21)
    os.makedirs(f"{OUT_DATA}/works/john-grc", exist_ok=True)
    grc_words = 0
    for ch in range(1, 22):
        rows = json.load(open(f"{GAL_DATA}/John/{ch}.json", encoding="utf-8"))
        out_rows = []
        for vrow in rows:
            vn = str(vrow[0])
            toks_raw = vrow[1]
            eng = vrow[2] if len(vrow) > 2 else ""
            toks = []
            for idx, t in enumerate(toks_raw):
                w = t[0]
                after = " " if idx < len(toks_raw) - 1 else ""
                li = t[1] if len(t) > 1 else None
                mi = t[2] if len(t) > 2 else 0
                grc_words += 1
                if li is not None and li >= 0:
                    used_grc_li.add(li)
                    toks.append([w, after, li, mi])
                else:
                    toks.append([w, after])
            out_rows.append([vn, toks, eng])
        json.dump(out_rows, open(f"{OUT_DATA}/works/john-grc/{ch}.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(f"  john-grc: 21 chapters, {grc_words} words imported.")

    # 2. Gospel of John (Vulgate Latin + English, Ch. 1–21)
    os.makedirs(f"{OUT_DATA}/works/john-lat", exist_ok=True)
    lat_words = 0
    for ch in range(1, 22):
        rows = json.load(open(f"{GAL_DATA}/vul/JHN/{ch}.json", encoding="utf-8"))
        out_rows = []
        for vrow in rows:
            vn = str(vrow[0])
            full_lat = vrow[1]
            eng = vrow[2] if len(vrow) > 2 else ""
            toks_raw = vrow[3] if len(vrow) > 3 else []
            toks = attach_punct(full_lat, toks_raw)
            for t in toks:
                lat_words += 1
                if len(t) >= 4:
                    used_lat_li.add(t[2])
            out_rows.append([vn, toks, eng])
        json.dump(out_rows, open(f"{OUT_DATA}/works/john-lat/{ch}.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(f"  john-lat: 21 chapters, {lat_words} words imported.")

    # 3. Merge newly used lemmas
    added_grc = 0
    for li in sorted(used_grc_li):
        k = str(li)
        if k not in lex_grc_obj["lex"]:
            row = lexicon.get(k)
            if not row:
                continue
            lem = row[0]
            gloss = row[1] if len(row) > 1 else ""
            pos = row[2] if len(row) > 2 else ""
            tr = row[3] if len(row) > 3 else ""
            d_entry = gdict.get(k)
            lsj_entry = lsj.get(k)
            et = etym.get(k, {})
            et_txt = et.get("t", "") if isinstance(et, dict) else (et if isinstance(et, str) else "")
            de = desc.get(k, [])
            lex_grc_obj["lex"][k] = {
                "l": lem, "tr": tr, "p": pos, "g": gloss,
                "as": d_entry if isinstance(d_entry, (str, list)) else "",
                "lsj": lsj_entry if isinstance(lsj_entry, (str, list)) else "",
                "e": et_txt,
                "d": de[:8] if isinstance(de, list) else [],
            }
            added_grc += 1
        if k not in forms_grc_obj and k in forms:
            frows = forms[k].get("f", []) if isinstance(forms[k], dict) else []
            if frows:
                forms_grc_obj[k] = [[r[0], r[2]] for r in frows[:14]]

    added_lat = 0
    for li in sorted(used_lat_li):
        k = str(li)
        if k not in lex_lat_obj["lex"]:
            lem, pos, lsid = latlex[li]
            ls_entry = ls.get(str(lsid)) if lsid != -1 else None
            head = ls_entry[0] if ls_entry else lem
            gloss = ls_entry[1] if ls_entry else ""
            et = letym.get(k, {})
            et_txt = et.get("t", "") if isinstance(et, dict) else (et if isinstance(et, str) else "")
            de = ldesc.get(k, [])
            lex_lat_obj["lex"][k] = {"l": lem, "h": head, "p": pos, "g": gloss, "e": et_txt, "d": de[:8] if isinstance(de, list) else []}
            added_lat += 1
        if k not in forms_lat_obj and k in lforms:
            forms_lat_obj[k] = [[r[0], r[2]] for r in lforms[k][:14]]

    json.dump(lex_lat_obj, open(f"{OUT_DATA}/lex_lat.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    json.dump(forms_lat_obj, open(f"{OUT_DATA}/forms_lat.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    json.dump(lex_grc_obj, open(f"{OUT_DATA}/lex_grc.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    json.dump(forms_grc_obj, open(f"{OUT_DATA}/forms_grc.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(f"Merged +{added_grc} Greek lemmas and +{added_lat} Latin lemmas.")

    # 4. Copy both John workbooks
    shutil.copyfile(f"{GAL_ROOT}/workbook/data/unit1.json", f"{CLS_ROOT}/workbook/data/john_greek.json")
    shutil.copyfile(f"{GAL_ROOT}/workbook/data/latin_unit1.json", f"{CLS_ROOT}/workbook/data/john_latin.json")
    print("Copied john_greek.json (50 lessons) and john_latin.json (20 lessons).")

    # 5. Update catalog.json (place John Greek & Latin right on the Beginner shelf!)
    cat_path = f"{OUT_DATA}/catalog.json"
    catalog = json.load(open(cat_path, encoding="utf-8"))
    catalog = [w for w in catalog if w["id"] not in ("john-grc", "john-lat")]
    john_entries = [
        {
            "id": "john-grc",
            "title": "Gospel of John (Greek)",
            "author": "St. John the Evangelist",
            "lang": "greek",
            "era": "Koine Greek · 1st c. AD",
            "hasEnglish": True,
            "chapters": list(range(1, 22)),
            "blurb": "The classic gateway to New Testament Greek — all 21 chapters paired with Harper & Weidner’s complete 50-lesson Inductive Workbook.",
            "level": "beginner",
            "genre": "Scripture",
            "workbook": "john-grc",
            "workbookLessons": 50,
            "workbookComplete": True,
        },
        {
            "id": "john-lat",
            "title": "Gospel of John (Vulgate Latin)",
            "author": "St. Jerome (Vulgate)",
            "lang": "latin",
            "era": "Ecclesiastical Latin · 4th c. AD",
            "hasEnglish": True,
            "chapters": list(range(1, 22)),
            "blurb": "“In principio erat Verbum” — all 21 chapters in clear Ecclesiastical Latin paired with a 20-lesson Inductive Workbook (John 1:1–51).",
            "level": "beginner",
            "genre": "Scripture",
            "workbook": "john-lat",
            "workbookLessons": 20,
            "workbookComplete": False,
        },
    ]
    catalog = john_entries + catalog
    json.dump(catalog, open(cat_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"Updated catalog.json: {len(catalog)} total works.")


if __name__ == "__main__":
    main()
