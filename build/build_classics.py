#!/usr/bin/env python3
"""
Build Gallicantus Classics data/ from Perseus & Open Greek and Latin TEI XML files,
reusing Gallicantus's verified Latin (Lewis & Short, Whitaker, Wiktionary) and
Greek (LSJ, Abbott-Smith, Dodson, Wiktionary) lexicons, forms, and etymologies.
"""
import glob
import json
import os
import re
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

GAL_DATA = "/Users/babble/.gemini/antigravity/scratch/septuagint-workbook/data"
OUT_DATA = "/Users/babble/.gemini/antigravity/scratch/gallicantus-classics/data"


def lnorm(s: str) -> str:
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.lower().replace("æ", "ae").replace("œ", "oe").replace("j", "i").replace("v", "u")
    return re.sub(r"[^a-z]", "", s)


def gnorm(s: str) -> str:
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.lower().replace("ς", "σ")
    return re.sub(r"[^α-ω]", "", s)


def clean_ws(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "")).strip()


def elem_text(el) -> str:
    """Extract clean text from a TEI element, skipping <note>, <bibl>, <head>, <milestone>."""
    parts = []
    if el.text:
        parts.append(el.text)
    for child in el:
        tag = child.tag.split("}")[-1]
        if tag not in ("note", "bibl", "head", "fw", "del"):
            parts.append(elem_text(child))
        if child.tail:
            parts.append(child.tail)
    return clean_ws("".join(parts))


def parse_caesar(lat_xml: str, eng_xml: str, max_ch: int = 29):
    """Parse Book 1, Chapters 1..max_ch of Caesar De Bello Gallico (Latin + English)."""
    def read_book1(path):
        tree = ET.parse(path)
        root = tree.getroot()
        chaps = {}
        for div in root.iter():
            if div.tag.split("}")[-1] == "div" and div.attrib.get("subtype") == "book" and div.attrib.get("n") == "1":
                for cdiv in div:
                    if cdiv.tag.split("}")[-1] == "div" and cdiv.attrib.get("subtype") == "chapter":
                        cn = cdiv.attrib.get("n", "")
                        if not cn.isdigit() or int(cn) > max_ch:
                            continue
                        secs = []
                        for sdiv in cdiv:
                            if sdiv.tag.split("}")[-1] == "div" and sdiv.attrib.get("subtype") == "section":
                                sn = sdiv.attrib.get("n", str(len(secs) + 1))
                                txt = elem_text(sdiv)
                                if txt:
                                    secs.append((sn, txt))
                        if not secs:
                            txt = elem_text(cdiv)
                            if txt:
                                secs.append(("1", txt))
                        chaps[int(cn)] = secs
                break
        return chaps

    lat_ch = read_book1(lat_xml)
    eng_ch = read_book1(eng_xml)
    out = {}
    for ch in sorted(lat_ch.keys()):
        lat_secs = lat_ch[ch]
        eng_map = dict(eng_ch.get(ch, []))
        # If English isn't section-split, attach full chapter English to section 1
        eng_full = " ".join(t for _, t in eng_ch.get(ch, []))
        rows = []
        for idx, (sn, ltxt) in enumerate(lat_secs):
            etxt = eng_map.get(sn, eng_full if idx == 0 and len(eng_map) == 1 else "")
            rows.append([sn, ltxt, etxt])
        out[ch] = rows
    return out


def parse_xenophon(grc_xml: str, eng_xml: str, max_ch: int = 10):
    """Parse Book 1, Chapters 1..max_ch of Xenophon Anabasis (Greek + English)."""
    def read_book1(path):
        tree = ET.parse(path)
        root = tree.getroot()
        chaps = {}
        for div in root.iter():
            if div.tag.split("}")[-1] == "div" and div.attrib.get("subtype") == "book" and div.attrib.get("n") == "1":
                for cdiv in div:
                    if cdiv.tag.split("}")[-1] == "div" and cdiv.attrib.get("subtype") == "chapter":
                        cn = cdiv.attrib.get("n", "")
                        if not cn.isdigit() or int(cn) > max_ch:
                            continue
                        secs = []
                        for sdiv in cdiv:
                            if sdiv.tag.split("}")[-1] == "div" and sdiv.attrib.get("subtype") == "section":
                                sn = sdiv.attrib.get("n", str(len(secs) + 1))
                                txt = elem_text(sdiv)
                                if txt:
                                    secs.append((sn, txt))
                        chaps[int(cn)] = secs
                break
        return chaps

    grc_ch = read_book1(grc_xml)
    eng_ch = read_book1(eng_xml)
    out = {}
    for ch in sorted(grc_ch.keys()):
        eng_map = dict(eng_ch.get(ch, []))
        rows = []
        for sn, gtxt in grc_ch[ch]:
            rows.append([sn, gtxt, eng_map.get(sn, "")])
        out[ch] = rows
    return out


def parse_didache(grc_xml: str):
    """Parse Chapters 1..16 of The Didache (Greek)."""
    tree = ET.parse(grc_xml)
    root = tree.getroot()
    chaps = {}
    for div in root.iter():
        if div.tag.split("}")[-1] == "div" and div.attrib.get("subtype") == "chapter":
            cn = div.attrib.get("n", "")
            if not cn.isdigit():
                continue
            secs = []
            for sdiv in div:
                if sdiv.tag.split("}")[-1] == "div" and sdiv.attrib.get("subtype") == "section":
                    sn = sdiv.attrib.get("n", str(len(secs) + 1))
                    txt = elem_text(sdiv)
                    if txt:
                        secs.append([sn, txt, ""])
            if secs:
                chaps[int(cn)] = secs
    return chaps


def build_latin_tagger():
    latlex = json.load(open(f"{GAL_DATA}/latlex.json", encoding="utf-8"))
    latmorph = json.load(open(f"{GAL_DATA}/latmorph.json", encoding="utf-8"))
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

    # Index Vulgate tagged forms -> most common (li, mi)
    form_counts = defaultdict(Counter)
    for p in glob.glob(f"{GAL_DATA}/vul/*/*.json"):
        for row in json.load(open(p, encoding="utf-8")):
            for t in row[3] or ():
                if len(t) >= 3:
                    k = lnorm(t[0])
                    if k:
                        form_counts[k][(t[1], t[2])] += 1
    vul_best = {k: cnt.most_common(1)[0][0] for k, cnt in form_counts.items()}

    lem_to_li = {}
    for li, (lem, pos, lsid) in enumerate(latlex):
        k = lnorm(lem)
        if not k:
            continue
        if k not in lem_to_li or (latlex[lem_to_li[k]][1] == "PROPN" and pos != "PROPN"):
            lem_to_li[k] = li
        if lsid != -1 and str(lsid) in ls:
            hk = lnorm(re.sub(r"[-^]", "", ls[str(lsid)][0]))
            if hk and hk not in lem_to_li:
                lem_to_li[hk] = li

    pos_default_mi = {}
    for mi, code in enumerate(latmorph):
        pos = code.split("|")[0]
        if pos not in pos_default_mi or len(code) < len(latmorph[pos_default_mi[pos]]):
            pos_default_mi[pos] = mi

    def tag_word(w: str):
        k = lnorm(w)
        if not k:
            return None
        if k in vul_best:
            return vul_best[k]
        if k in lem_to_li:
            li = lem_to_li[k]
            return (li, pos_default_mi.get(latlex[li][1], 0))
        for enc in ("que", "ue", "ne"):
            if len(k) > len(enc) + 2 and k.endswith(enc):
                base = k[:-len(enc)]
                if base in vul_best:
                    return vul_best[base]
                if base in lem_to_li:
                    li = lem_to_li[base]
                    return (li, pos_default_mi.get(latlex[li][1], 0))
        return None

    return latlex, latmorph, ls, letym, ldesc, lforms, tag_word


def build_greek_tagger():
    lexicon = json.load(open(f"{GAL_DATA}/lexicon.json", encoding="utf-8"))
    morph = json.load(open(f"{GAL_DATA}/morph.json", encoding="utf-8"))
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

    # Index NT + LXX books for form -> (li, mi)
    form_counts = defaultdict(Counter)
    for book in ("John", "Matt", "Mark", "Luke", "Acts", "Rom", "1Cor", "2Cor", "Heb", "Gen", "Exod", "Ps", "Isa", "1Macc", "2Macc", "3Macc", "4Macc", "Wis", "Sir"):
        for p in glob.glob(f"{GAL_DATA}/{book}/*.json"):
            d = json.load(open(p, encoding="utf-8"))
            if not isinstance(d, list):
                continue
            for row in d:
                if not isinstance(row, list) or len(row) < 2 or not isinstance(row[1], list):
                    continue
                for t in row[1]:
                    if isinstance(t, list) and len(t) >= 3 and isinstance(t[1], int):
                        k = gnorm(t[0])
                        if k:
                            form_counts[k][(t[1], t[2])] += 1
    grc_best = {k: cnt.most_common(1)[0][0] for k, cnt in form_counts.items()}

    lem_to_li = {}
    for li_s, row in lexicon.items():
        k = gnorm(row[0])
        if k and k not in lem_to_li:
            lem_to_li[k] = int(li_s)

    def tag_word(w: str):
        k = gnorm(w)
        if not k:
            return None
        if k in grc_best:
            return grc_best[k]
        if k in lem_to_li:
            return (lem_to_li[k], 0)
        return None

    return lexicon, morph, gdict, lsj, etym, desc, forms, tag_word


def tokenize_text(txt: str, is_greek: bool):
    """Split text into [(surface_word, after_punct_ws), ...] preserving exact punctuation."""
    pat = r"([α-ωΑ-Ωἀ-῿ά-ώΆ-Ώ]+)" if is_greek else r"([A-Za-zÀ-ÿæœÆŒ]+)"
    parts = re.split(pat, txt)
    out = []
    # Leading punctuation before first word
    lead = parts[0] if parts else ""
    i = 1
    while i < len(parts):
        word = parts[i]
        after = parts[i + 1] if i + 1 < len(parts) else ""
        if lead and not out:
            word = lead + word
            lead = ""
        out.append((word, after))
        i += 2
    return out


def main():
    os.makedirs(OUT_DATA, exist_ok=True)
    print("Loading Gallicantus Latin & Greek lexicons...")
    latlex, latmorph, ls, letym, ldesc, lforms, tag_lat = build_latin_tagger()
    lexicon, morph, gdict, lsj, etym, desc, forms, tag_grc = build_greek_tagger()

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
                for w, after in tokenize_text(src_txt, is_greek):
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
        print(f"  {work_id}: {len(chaps)} chapters, {tagged_w}/{total_w} words tagged ({pct:.1f}%)")
        return sorted(chaps.keys())

    print("Parsing & tagging works...")
    caesar_ch = build_work("caesar-bg1", parse_caesar("/tmp/caesar_bg_lat.xml", "/tmp/caesar_bg_eng.xml", 29), is_greek=False)
    xeno_ch = build_work("xenophon-anab1", parse_xenophon("/tmp/xenophon_anab_grc.xml", "/tmp/xenophon_anab_eng.xml", 10), is_greek=True)
    didache_ch = build_work("didache", parse_didache("/tmp/didache_grc.xml"), is_greek=True)

    # Export compact library catalog
    catalog = [
        {
            "id": "caesar-bg1",
            "title": "De Bello Gallico (Book I)",
            "author": "Julius Caesar",
            "lang": "latin",
            "era": "Classical Latin · 58 BC",
            "hasEnglish": True,
            "chapters": caesar_ch,
            "blurb": "The Helvetian campaign — paired directly with Harper & Burgess’s Inductive Latin Workbook.",
            "workbook": "caesar",
        },
        {
            "id": "xenophon-anab1",
            "title": "Anabasis (Book I)",
            "author": "Xenophon",
            "lang": "greek",
            "era": "Classical Greek · c. 370 BC",
            "hasEnglish": True,
            "chapters": xeno_ch,
            "blurb": "The march of the Ten Thousand up-country — the classic Attic prose gateway.",
        },
        {
            "id": "didache",
            "title": "The Didache",
            "author": "Teaching of the Twelve Apostles",
            "lang": "greek",
            "era": "Early Christian Greek · 1st–2nd c. AD",
            "hasEnglish": False,
            "chapters": didache_ch,
            "blurb": "The earliest surviving Christian church manual — a natural bridge from New Testament Koine to the Church Fathers.",
        },
    ]
    json.dump(catalog, open(f"{OUT_DATA}/catalog.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    # Export compact referenced Latin lexicon + forms
    out_latlex = {}
    out_lforms = {}
    for li in sorted(used_lat_li):
        lem, pos, lsid = latlex[li]
        ls_entry = ls.get(str(lsid)) if lsid != -1 else None
        head = ls_entry[0] if ls_entry else lem
        gloss = ls_entry[1] if ls_entry else ""
        et = letym.get(str(li), {})
        et_txt = et.get("t", "") if isinstance(et, dict) else (et if isinstance(et, str) else "")
        de = ldesc.get(str(li), [])
        out_latlex[str(li)] = {"l": lem, "h": head, "p": pos, "g": gloss, "e": et_txt, "d": de[:8] if isinstance(de, list) else []}
        if str(li) in lforms:
            out_lforms[str(li)] = lforms[str(li)]
    json.dump({"lex": out_latlex, "morph": latmorph}, open(f"{OUT_DATA}/lex_lat.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    json.dump(out_lforms, open(f"{OUT_DATA}/forms_lat.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

    # Export compact referenced Greek lexicon + forms
    out_grclex = {}
    out_gforms = {}
    for li in sorted(used_grc_li):
        row = lexicon.get(str(li))
        if not row:
            continue
        lem = row[0]
        gloss = row[1] if len(row) > 1 else ""
        pos = row[2] if len(row) > 2 else ""
        tr = row[3] if len(row) > 3 else ""
        d_entry = gdict.get(str(li))
        lsj_entry = lsj.get(str(li))
        et = etym.get(str(li), {})
        et_txt = et.get("t", "") if isinstance(et, dict) else (et if isinstance(et, str) else "")
        de = desc.get(str(li), [])
        out_grclex[str(li)] = {
            "l": lem,
            "tr": tr,
            "p": pos,
            "g": gloss,
            "as": d_entry if isinstance(d_entry, (str, list)) else "",
            "lsj": lsj_entry if isinstance(lsj_entry, (str, list)) else "",
            "e": et_txt,
            "d": de[:8] if isinstance(de, list) else [],
        }
        if str(li) in forms:
            out_gforms[str(li)] = forms[str(li)]
    json.dump({"lex": out_grclex, "morph": morph}, open(f"{OUT_DATA}/lex_grc.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    json.dump(out_gforms, open(f"{OUT_DATA}/forms_grc.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

    print(f"Exported {len(out_latlex)} Latin lemmas ({len(out_lforms)} forms) and {len(out_grclex)} Greek lemmas ({len(out_gforms)} forms).")


if __name__ == "__main__":
    main()
