#!/usr/bin/env python3
"""
Build Gallicantus Classics data/ from Perseus & Open Greek and Latin TEI XML files:
1. Julius Caesar — De Bello Gallico (Book I, Ch. 1–29, Latin + English)
2. Marcus Tullius Cicero — In Catilinam I (Speech I, Sec. 1–33, Latin + English)
3. Xenophon — Anabasis (Book I, Ch. 1–10, Greek + English)
4. Plato — Apology (Stephanus 17–42, Greek + English)
5. The Didache (Ch. 1–16, Early Christian Greek)

Tags words using Gallicantus's complete Latin & Greek form indices (lforms + forms),
lexicon headwords (Lewis & Short, Whitaker, LSJ, Abbott-Smith), enclitic stripping,
and conservative Classical suffix-stem matching.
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
    def read_book1(path):
        root = ET.parse(path).getroot()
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
        eng_full = " ".join(t for _, t in eng_ch.get(ch, []))
        rows = []
        for idx, (sn, ltxt) in enumerate(lat_secs):
            etxt = eng_map.get(sn, eng_full if idx == 0 and len(eng_map) == 1 else "")
            rows.append([sn, ltxt, etxt])
        out[ch] = rows
    return out


def parse_cicero_cat1(lat_xml: str, eng_xml: str):
    """Parse Speech 1 of Cicero's In Catilinam, grouped into 7 readable chapters (~5 sections each)."""
    def read_speech1(path):
        root = ET.parse(path).getroot()
        secs = []
        for div in root.iter():
            if div.tag.split("}")[-1] == "div" and div.attrib.get("subtype") == "speech" and div.attrib.get("n") == "1":
                for sdiv in div:
                    if sdiv.tag.split("}")[-1] == "div" and sdiv.attrib.get("subtype") == "section":
                        sn = sdiv.attrib.get("n", str(len(secs) + 1))
                        txt = elem_text(sdiv)
                        if txt:
                            secs.append((sn, txt))
                break
        return secs

    lat_secs = read_speech1(lat_xml)
    eng_map = dict(read_speech1(eng_xml))
    out = {}
    for idx, (sn, ltxt) in enumerate(lat_secs):
        ch = (idx // 5) + 1
        out.setdefault(ch, []).append([sn, ltxt, eng_map.get(sn, "")])
    return out


def parse_xenophon(grc_xml: str, eng_xml: str, max_ch: int = 10):
    def read_book1(path):
        root = ET.parse(path).getroot()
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
        out[ch] = [[sn, gtxt, eng_map.get(sn, "")] for sn, gtxt in grc_ch[ch]]
    return out


def parse_plato_apology(grc_xml: str, eng_xml: str):
    """Parse Plato's Apology (Stephanus sections 17..42), grouped into 9 readable chapters (~3 Stephanus pages each)."""
    def read_secs(path):
        root = ET.parse(path).getroot()
        secs = []
        for div in root.iter():
            if div.tag.split("}")[-1] == "div" and div.attrib.get("subtype") == "section":
                sn = div.attrib.get("n", "")
                if sn.isdigit():
                    txt = elem_text(div)
                    if txt:
                        secs.append((sn, txt))
        return secs

    grc_secs = read_secs(grc_xml)
    eng_map = dict(read_secs(eng_xml))
    out = {}
    for idx, (sn, gtxt) in enumerate(grc_secs):
        ch = (idx // 3) + 1
        out.setdefault(ch, []).append([sn, gtxt, eng_map.get(sn, "")])
    return out


def parse_didache(grc_xml: str):
    root = ET.parse(grc_xml).getroot()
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

    # Index ALL attested Latin forms from lforms (full Vulgate!) by highest count
    form_best = {}  # norm -> (count, li, mi)
    for li_s, rows in lforms.items():
        li = int(li_s)
        if not isinstance(rows, list):
            continue
        for row in rows:
            if not isinstance(row, list) or len(row) < 3:
                continue
            k = lnorm(row[0])
            mi, cnt = row[1], row[2]
            if k and (k not in form_best or cnt > form_best[k][0]):
                form_best[k] = (cnt, li, mi)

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

    # Build conservative stem -> li index from non-PROPN latlex lemmas (min stem len 4)
    stem_to_li = {}
    for li, (lem, pos, lsid) in enumerate(latlex):
        if pos == "PROPN":
            continue
        k = lnorm(lem)
        if len(k) < 5:
            continue
        for suf in ("us", "um", "a", "is", "es", "or", "o", "er", "e"):
            if k.endswith(suf) and len(k) - len(suf) >= 4:
                st = k[:-len(suf)]
                if st not in stem_to_li:
                    stem_to_li[st] = li
                break

    pos_default_mi = {}
    for mi, code in enumerate(latmorph):
        pos = code.split("|")[0]
        if pos not in pos_default_mi or len(code) < len(latmorph[pos_default_mi[pos]]):
            pos_default_mi[pos] = mi

    LAT_ENDINGS = (
        "issimis", "issimos", "issimas", "issimo", "issima", "issimum", "issimus", "issime",
        "erunt", "issent", "isset", "bantur", "batur", "bamus", "batis", "bant", "bat",
        "ntur", "mini", "mur", "tur", "mus", "tis", "nt", "re", "ri",
        "orum", "arum", "ibus", "ium", "um", "os", "as", "is", "es", "ae", "am", "em", "us", "a", "o", "i", "e",
    )

    def lookup_k(k: str):
        if k in form_best:
            _, li, mi = form_best[k]
            return (li, mi)
        if k in lem_to_li:
            li = lem_to_li[k]
            return (li, pos_default_mi.get(latlex[li][1], 0))
        # Conservative stem fallback
        for suf in LAT_ENDINGS:
            if k.endswith(suf) and len(k) - len(suf) >= 4:
                st = k[:-len(suf)]
                if st in stem_to_li:
                    li = stem_to_li[st]
                    return (li, pos_default_mi.get(latlex[li][1], 0))
        return None

    def tag_word(w: str):
        k = lnorm(w)
        if not k:
            return None
        res = lookup_k(k)
        if res is not None:
            return res
        for enc in ("que", "ue", "ne", "cum"):
            if len(k) > len(enc) + 2 and k.endswith(enc):
                res = lookup_k(k[:-len(enc)])
                if res is not None:
                    return res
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

    # Index ALL attested Greek forms from data/forms/*.json (entire LXX + NT!) by highest count
    form_best = {}  # gnorm -> (count, li, mi)
    for li_s, obj in forms.items():
        li = int(li_s)
        rows = obj.get("f", []) if isinstance(obj, dict) else (obj if isinstance(obj, list) else [])
        for row in rows:
            if not isinstance(row, list) or len(row) < 3:
                continue
            k = gnorm(row[0])
            mi, cnt = row[1], row[2]
            if k and (k not in form_best or cnt > form_best[k][0]):
                form_best[k] = (cnt, li, mi)

    lem_to_li = {}
    stem_to_li = {}
    for li_s, row in lexicon.items():
        li = int(li_s)
        k = gnorm(row[0])
        if not k:
            continue
        if k not in lem_to_li:
            lem_to_li[k] = li
        if len(k) >= 5:
            for suf in ("ομαι", "ω", "ος", "ον", "ης", "η", "α"):
                if k.endswith(suf) and len(k) - len(suf) >= 4:
                    st = k[:-len(suf)]
                    if st not in stem_to_li:
                        stem_to_li[st] = li
                    break

    GRC_ENDINGS = (
        "εσθαι", "ονται", "εται", "ομαι", "ομεθα", "ουσιν", "ουσι", "ομεν", "ετε", "ειν", "εις", "ει",
        "ατων", "ασιν", "οις", "αις", "ους", "ας", "ων", "ου", "ον", "ος", "οι", "αι", "αν", "ην", "ης", "α", "η", "ω",
    )

    def tag_word(w: str):
        k = gnorm(w)
        if not k:
            return None
        if k in form_best:
            _, li, mi = form_best[k]
            return (li, mi)
        # Attic ττ -> Koine σσ (e.g. θάλαττα -> θάλασσα, πράττω -> πράσσω)
        if "ττ" in k:
            k2 = k.replace("ττ", "σσ")
            if k2 in form_best:
                _, li, mi = form_best[k2]
                return (li, mi)
        if k in lem_to_li:
            return (lem_to_li[k], 0)
        for suf in GRC_ENDINGS:
            if k.endswith(suf) and len(k) - len(suf) >= 4:
                st = k[:-len(suf)]
                if st in stem_to_li:
                    return (stem_to_li[st], 0)
        return None

    return lexicon, morph, gdict, lsj, etym, desc, forms, tag_word


def tokenize_text(txt: str, is_greek: bool):
    pat = r"([α-ωΑ-Ωἀ-῿ά-ώΆ-Ώ]+)" if is_greek else r"([A-Za-zÀ-ÿæœÆŒ]+)"
    parts = re.split(pat, txt)
    out = []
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
    print("Loading full Gallicantus Latin & Greek form indices...")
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
        print(f"  {work_id:16s}: {len(chaps):2d} chapters, {tagged_w:5d}/{total_w:5d} words tagged ({pct:.1f}%)")
        return sorted(chaps.keys())

    print("Parsing & tagging all 5 works...")
    caesar_ch = build_work("caesar-bg1", parse_caesar("/tmp/caesar_bg_lat.xml", "/tmp/caesar_bg_eng.xml", 29), is_greek=False)
    cicero_ch = build_work("cicero-cat1", parse_cicero_cat1("/tmp/cicero_cat_lat.xml", "/tmp/cicero_cat_eng.xml"), is_greek=False)
    xeno_ch = build_work("xenophon-anab1", parse_xenophon("/tmp/xenophon_anab_grc.xml", "/tmp/xenophon_anab_eng.xml", 10), is_greek=True)
    plato_ch = build_work("plato-apol", parse_plato_apology("/tmp/plato_apol_grc.xml", "/tmp/plato_apol_eng.xml"), is_greek=True)
    didache_ch = build_work("didache", parse_didache("/tmp/didache_grc.xml"), is_greek=True)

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
            "id": "cicero-cat1",
            "title": "In Catilinam I",
            "author": "Marcus Tullius Cicero",
            "lang": "latin",
            "era": "Classical Latin · 63 BC",
            "hasEnglish": True,
            "chapters": cicero_ch,
            "blurb": "“Quo usque tandem abutere, Catilina, patientia nostra?” — Cicero’s iconic first oration against Catiline.",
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
            "id": "plato-apol",
            "title": "Apology of Socrates",
            "author": "Plato",
            "lang": "greek",
            "era": "Classical Greek · c. 399 BC",
            "hasEnglish": True,
            "chapters": plato_ch,
            "blurb": "Socrates’ courtroom defense before the Athenians — clear, vivid Attic prose and a cornerstone of Western philosophy.",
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
            # Keep top 14 attested forms [form, count] for compact display
            out_lforms[str(li)] = [[r[0], r[2]] for r in lforms[str(li)][:14]]
    json.dump({"lex": out_latlex, "morph": latmorph}, open(f"{OUT_DATA}/lex_lat.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    json.dump(out_lforms, open(f"{OUT_DATA}/forms_lat.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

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
            frows = forms[str(li)].get("f", []) if isinstance(forms[str(li)], dict) else []
            if frows:
                out_gforms[str(li)] = [[r[0], r[2]] for r in frows[:14]]
    json.dump({"lex": out_grclex, "morph": morph}, open(f"{OUT_DATA}/lex_grc.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    json.dump(out_gforms, open(f"{OUT_DATA}/forms_grc.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

    print(f"Exported {len(out_latlex)} Latin lemmas ({len(out_lforms)} forms) and {len(out_grclex)} Greek lemmas ({len(out_gforms)} forms).")


if __name__ == "__main__":
    main()
