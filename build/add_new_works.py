#!/usr/bin/env python3
"""
Incrementally add 5 new original-language Christian & Classical texts into Gallicantus Classics:
  1. Martyrdom of Polycarp (Early Christian Greek, Beginner, Ch. 1–22)
  2. Ignatius of Antioch — Letter to the Romans (Early Christian Greek, Beginner, Ch. 1–10)
  3. Epistle to Diognetus (Early Christian Greek, Intermediate, Ch. 1–12)
  4. Epictetus — Enchiridion / Handbook (Koine Greek + English, Beginner, 11 grouped chapters)
  5. St. Augustine — Confessions, Book I (Patristic Latin, Intermediate, 7 grouped chapters)

Reuses Gallicantus's full Latin & Greek form indices and merges new lemmas into lex_*.json / forms_*.json.
"""
import json
import os
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, "/Users/babble/.gemini/antigravity/scratch/gallicantus-classics/build")
import build_classics as bc

OUT_DATA = bc.OUT_DATA


def parse_ch_sec(xml_path: str, epistle_n: str = None):
    root = ET.parse(xml_path).getroot()
    scope = root
    if epistle_n is not None:
        for d in root.iter():
            if d.tag.split("}")[-1] == "div" and d.attrib.get("subtype") == "epistle" and d.attrib.get("n") == epistle_n:
                scope = d
                break

    chaps = {}
    for cdiv in scope.iter():
        if cdiv.tag.split("}")[-1] == "div" and cdiv.attrib.get("subtype") == "chapter":
            cn = cdiv.attrib.get("n", "")
            if cn == "praef":
                continue
            if not cn.isdigit():
                continue
            ch_num = int(cn)
            secs = []
            for sdiv in cdiv:
                if sdiv.tag.split("}")[-1] == "div" and sdiv.attrib.get("subtype") == "section":
                    sn = sdiv.attrib.get("n", str(len(secs) + 1))
                    txt = bc.elem_text(sdiv)
                    if txt:
                        secs.append([sn, txt, ""])
            if not secs:
                txt = bc.elem_text(cdiv)
                if txt:
                    secs.append(["1", txt, ""])
            if secs:
                chaps[ch_num] = secs
    return chaps


def parse_epictetus(grc_xml: str, eng_xml: str):
    """Parse Epictetus's Enchiridion (53 short chapters) grouped into 11 readable chapters (~5 each)."""
    def read_chaps(path):
        root = ET.parse(path).getroot()
        out = {}
        for d in root.iter():
            if d.tag.split("}")[-1] == "div" and d.attrib.get("subtype") == "chapter":
                n = d.attrib.get("n", "")
                if n.isdigit():
                    txt = bc.elem_text(d)
                    if txt:
                        out[int(n)] = txt
        return out

    grc = read_chaps(grc_xml)
    eng = read_chaps(eng_xml)
    grouped = {}
    for num in sorted(grc.keys()):
        gch = ((num - 1) // 5) + 1
        grouped.setdefault(gch, []).append([str(num), grc[num], eng.get(num, "")])
    return grouped


def parse_augustine_book1(lat_xml: str):
    """Parse Book I of Augustine's Confessions (31 sections) grouped into 7 readable chapters (~5 each)."""
    root = ET.parse(lat_xml).getroot()
    secs = []
    for d in root.iter():
        if d.tag.split("}")[-1] == "div" and d.attrib.get("subtype") == "book" and d.attrib.get("n") == "1":
            for sdiv in d:
                if sdiv.tag.split("}")[-1] == "div" and sdiv.attrib.get("subtype") == "section":
                    sn = sdiv.attrib.get("n", str(len(secs) + 1))
                    txt = bc.elem_text(sdiv)
                    if txt:
                        secs.append((sn, txt))
            break
    grouped = {}
    for idx, (sn, txt) in enumerate(secs):
        ch = (idx // 5) + 1
        grouped.setdefault(ch, []).append([sn, txt, ""])
    return grouped


def main():
    print("Loading Gallicantus Latin & Greek taggers...")
    latlex, latmorph, ls, letym, ldesc, lforms, tag_lat = bc.build_latin_tagger()
    lexicon, morph, gdict, lsj, etym, desc, forms, tag_grc = bc.build_greek_tagger()

    lex_lat_obj = json.load(open(f"{OUT_DATA}/lex_lat.json", encoding="utf-8"))
    forms_lat_obj = json.load(open(f"{OUT_DATA}/forms_lat.json", encoding="utf-8"))
    lex_grc_obj = json.load(open(f"{OUT_DATA}/lex_grc.json", encoding="utf-8"))
    forms_grc_obj = json.load(open(f"{OUT_DATA}/forms_grc.json", encoding="utf-8"))

    used_lat_li = set()
    used_grc_li = set()

    def build_work(work_id, chaps, is_greek):
        wdir = f"{OUT_DATA}/works/{work_id}"
        os.makedirs(wdir, exist_ok=True)
        total_w = 0
        tagged_w = 0
        for ch, rows in sorted(chaps.items()):
            out_rows = []
            for sn, src_txt, eng_txt in rows:
                toks = []
                for w, after in bc.tokenize_text(src_txt, is_greek):
                    total_w += 1
                    res = tag_grc(w) if is_greek else tag_lat(w)
                    if res is not None:
                        li, mi = res
                        tagged_w += 1
                        if is_greek:
                            used_grc_li.add(li)
                        else:
                            used_lat_li.add(li)
                        toks.append([w, after, li, mi])
                    else:
                        toks.append([w, after])
                out_rows.append([sn, toks, eng_txt])
            json.dump(out_rows, open(f"{wdir}/{ch}.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        pct = 100 * tagged_w / max(total_w, 1)
        print(f"  {work_id:18s}: {len(chaps):2d} chapters, {tagged_w:5d}/{total_w:5d} words tagged ({pct:.1f}%)")
        return sorted(chaps.keys())

    print("Tagging 5 new works...")
    poly_ch = build_work("polycarp", parse_ch_sec("/tmp/classics_new/polycarp.xml"), is_greek=True)
    ign_ch = build_work("ignatius-rom", parse_ch_sec("/tmp/classics_new/ignatius.xml", epistle_n="4"), is_greek=True)
    diog_ch = build_work("diognetus", parse_ch_sec("/tmp/classics_new/diognetus.xml"), is_greek=True)
    epic_ch = build_work("epictetus-ench", parse_epictetus("/tmp/classics_new/epictetus_grc.xml", "/tmp/classics_new/epictetus_eng.xml"), is_greek=True)
    aug_ch = build_work("augustine-conf1", parse_augustine_book1("/tmp/classics_new/augustine_conf.xml"), is_greek=False)

    # Merge newly used Latin lemmas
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

    # Merge newly used Greek lemmas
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

    json.dump(lex_lat_obj, open(f"{OUT_DATA}/lex_lat.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    json.dump(forms_lat_obj, open(f"{OUT_DATA}/forms_lat.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    json.dump(lex_grc_obj, open(f"{OUT_DATA}/lex_grc.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    json.dump(forms_grc_obj, open(f"{OUT_DATA}/forms_grc.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(f"Merged +{added_lat} Latin lemmas and +{added_grc} Greek lemmas.")

    # Update catalog.json
    cat_path = f"{OUT_DATA}/catalog.json"
    catalog = json.load(open(cat_path, encoding="utf-8"))
    new_ids = {"polycarp", "ignatius-rom", "diognetus", "epictetus-ench", "augustine-conf1"}
    catalog = [w for w in catalog if w["id"] not in new_ids]
    catalog.extend([
        {
            "id": "polycarp",
            "title": "Martyrdom of Polycarp",
            "author": "Church of Smyrna",
            "lang": "greek",
            "era": "Early Christian Greek · c. 155 AD",
            "hasEnglish": False,
            "chapters": poly_ch,
            "blurb": "The earliest surviving Christian martyrdom narrative — vivid, clear Koine Greek written by eyewitnesses in Smyrna.",
            "level": "beginner",
            "genre": "Early Christian",
        },
        {
            "id": "ignatius-rom",
            "title": "Letter to the Romans",
            "author": "St. Ignatius of Antioch",
            "lang": "greek",
            "era": "Early Christian Greek · c. 107 AD",
            "hasEnglish": False,
            "chapters": ign_ch,
            "blurb": "Written in chains on the road to Rome — “I am the wheat of God, ground by the teeth of wild beasts.”",
            "level": "beginner",
            "genre": "Early Christian",
        },
        {
            "id": "epictetus-ench",
            "title": "Enchiridion (Handbook)",
            "author": "Epictetus",
            "lang": "greek",
            "era": "Koine Greek · c. 125 AD",
            "hasEnglish": True,
            "chapters": epic_ch,
            "blurb": "53 bite-sized Stoic chapters in crisp, memorable Koine Greek — paired with English translation.",
            "level": "beginner",
            "genre": "Philosophy",
        },
        {
            "id": "diognetus",
            "title": "Epistle to Diognetus",
            "author": "Anonymous Apologist",
            "lang": "greek",
            "era": "Early Christian Greek · 2nd c. AD",
            "hasEnglish": False,
            "chapters": diog_ch,
            "blurb": "One of the finest jewels of early Christian Greek prose — “What the soul is in the body, Christians are in the world.”",
            "level": "intermediate",
            "genre": "Early Christian",
        },
        {
            "id": "augustine-conf1",
            "title": "Confessions (Book I)",
            "author": "St. Augustine of Hippo",
            "lang": "latin",
            "era": "Patristic Latin · 397 AD",
            "hasEnglish": False,
            "chapters": aug_ch,
            "blurb": "“Fecisti nos ad te et inquietum est cor nostrum, donec requiescat in te” — Augustine’s spiritual autobiography in original Latin.",
            "level": "intermediate",
            "genre": "Patristic",
        },
    ])
    json.dump(catalog, open(cat_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"Updated catalog.json: {len(catalog)} total works.")


if __name__ == "__main__":
    main()
