#!/usr/bin/env python3
"""Mechanical checks for Uzbek (Latin) narration lines. Stdlib only.

Usage:
    python3 check_uz.py FILE [--field out] [--en-field en] [--quiet] [--summary]

FILE is JSON or JSONL:
  - a list of objects with an id and the Uzbek text under --field (default: out, then uz, then text),
  - or a dict {id: text}, or {id: {"uz": ...}}.
The English line is not needed; if the objects carry it (--en-field, default en) a digit check
is skipped when the English has digits that appear in backticks on screen.
Prints one line per violation, then a count per code. Exit code 1 if anything was found.

What it cannot do: judge meaning or naturalness. It finds the mistakes a regex can find. Every
hit is a flag for a human or a reviewer pass, not a verdict (e.g. «maʼlumot» is right when it
means information).
"""
import json, re, sys, argparse, collections

O, TUTUQ = "ʻ", "ʼ"
AP = "'‘’`´ʹ"          # wrong apostrophe-like characters

# viewer-addressed imperatives: known verb stems + -ing/-ingiz/-ang/-angiz/-nglar forms
IMP_STEMS = ("qar|koʻr|ol|ber|qil|tanla|yoz|hisobla|oʻyla|esla|ayt|top|chiz|yech|tekshir|oʻqi|kirit|"
             "bajar|tuz|ishlat|taqqosla|sana|toʻxtat|eʼtibor ber|tasavvur qil|yodda tut|aniqla|belgila|"
             "tushun|isbotla|koʻpaytir|ayir|qoʻsh|boʻl|yuklab ol|ishga tushir|urinib koʻr|sinab koʻr|"
             "diqqat qil|oʻylab koʻr|qaytar|toping|yozing").split("|")
IMP_RE = re.compile(r"\b(?:%s)(?:ing|ingiz|ang|angiz|nglar|inglar)\b" % "|".join(re.escape(s) for s in IMP_STEMS), re.I)
IMP_FORMS = re.compile(r"\b(bering|koʻring|qiling|oling|tanlang|yozing|hisoblang|toping|qarang|qaranglar|"
                       r"oʻylang|eslang|chizing|yeching|tekshiring|oʻqing|kiriting|bajaring|tuzing|ishlating|"
                       r"taqqoslang|sanang|toʻxtating|ayting|belgilang|aniqlang)\b", re.I)

EN_STOP = set("the and of is are to we you with for that this in on it as be at by from or not an a if "
              "then when what how why which our your their his her but so do does did can will would "
              "should could have has had was were there here also only just very more most than into "
              "over about after before between because while where who whom whose".split())
EN_STOP -= {"a", "in", "on", "so", "do", "an", "or", "be", "as", "at", "it", "is", "to", "if", "by"}  # clash with Uzbek / noise
EN_STOP |= {"the", "and", "of", "are", "we", "you", "with", "for", "that", "this", "from", "not",
            "then", "when", "what", "how", "why", "which", "our", "your", "but", "does", "can", "will",
            "should", "have", "has", "was", "were", "there", "here", "also", "only", "just", "than",
            "about", "after", "before", "between", "because", "while", "where"}

RULES = [  # (code, regex, message)
    ("maqola", r"\bmaqola", "law article is «modda» (maqola = journal article)"),
    ("malumot", r"\bma[ʼ'’]?lumot", "«maʼlumot» means information; data is «berilganlar»"),
    ("tavsifiy", r"\btavsifiy", "descriptive is «tavsiflovchi»"),
    ("moda", r"\bmoda(?:si|ni|ga|da|dan|ning)?\b", "mode is «mod», not «moda»"),
    ("siljimagan", r"\bsiljimagan|\bsiljigan baho", "unbiased is «tarafkash boʻlmagan»"),
    ("konveyer", r"\bkonveyer", "pipeline stays «pipeline» (instructor)"),
    ("toplam_action", r"harakatlar\s+toʻplami", "action space is «harakatlar fazosi»"),
    ("bosh_majmua", r"\bbosh majmua|\bnamuna\b", "population/sample are «bosh toʻplam / tanlanma»"),
    ("tasodifiy_ozgaruvchi", r"tasodifiy oʻzgaruvchi", "random variable is «tasodifiy miqdor»"),
    ("maqola_kodeks", r"\bMehnat Kodeksi|\bmehnat kodeksi", "write «Mehnat kodeksi»"),
    ("ellipsis", r"\b(?:Bizniki|Bizniklar|Uniki|Buniki|Ularniki)\b", "conversational ellipsis; name what is meant"),
    ("calque_ega", r"maʼnoga ega|\bkoʻrinishga ega|\bxususiyatga ega", "calque («maʼnosi yoʻq» style)"),
    ("you_form", r"\bsiz\b|\bsizning\b|\bsizga\b|\bsiz(?:ni|da|dan)\b", "viewer-addressed «siz»; use «biz» forms"),
]

def load(path, field, enf):
    txt = open(path, encoding="utf-8").read()
    try:
        data = json.loads(txt)
    except json.JSONDecodeError:
        data = [json.loads(l) for l in txt.splitlines() if l.strip()]
    rows = []
    if isinstance(data, dict):
        for k, v in data.items():
            rows.append((k, v if isinstance(v, str) else (v.get(field) or v.get("uz") or v.get("out") or ""), "" if isinstance(v, str) else v.get(enf, "")))
    else:
        for i, o in enumerate(data):
            if isinstance(o, str): rows.append((str(i), o, ""))
            else:
                rows.append((str(o.get("id", i)), o.get(field) or o.get("out") or o.get("uz") or o.get("text") or "", o.get(enf, "")))
    return rows

def check(text, en=""):
    """Return a list of (code, message, snippet)."""
    out = []
    plain = re.sub(r"`[^`]*`", " ", text)           # code names on screen are exempt
    seen = set()
    def add(code, msg, m):
        if (code, m.start()) in seen: return
        seen.add((code, m.start()))
        s = max(0, m.start() - 12); out.append((code, msg, plain[s:m.end() + 12].replace("\n", " ")))
    for m in re.finditer(r"[Ѐ-ӿıİşŞğĞ]", plain):
        add("script", "Cyrillic/Turkish letter", m)
    for m in re.finditer("([oOgG])[" + re.escape(AP) + TUTUQ + "]", plain):
        add("apos_og", "oʻ/gʻ must use U+02BB (ʻ)", m)
    for m in re.finditer("([a-zA-Z])[" + re.escape(AP) + O + "](?=[a-zA-Z])", plain):
        if m.group(1) not in "oOgG": add("apos_tutuq", "tutuq belgisi must be U+02BC (ʼ)", m)
    for m in re.finditer(r"[oOgG]ʼ", plain):
        add("apos_og", "oʻ/gʻ written with U+02BC", m)
    for m in re.finditer(r"\d", plain):
        add("digit", "digit left; numbers are spelled out (unless a code/screen label)", m); break
    for m in re.finditer(r"(?<![A-Za-zʻʼ])(?![uU](?![A-Za-zʻʼ]))[A-Za-z](?![A-Za-zʻʼ])", plain):
        add("latin_letter", "single Latin letter; say its name (eks, en, ey ...)", m); break
    for m in re.finditer(r"\b[A-Z]{2,}\b", plain):
        add("acronym", "acronym in narration; voice says the term", m)
    for w in re.finditer(r"\b[A-Za-z]+\b", plain):
        if w.group(0).lower() in EN_STOP:
            add("english", "English word left", w)
    for m in IMP_RE.finditer(plain):
        add("imperative", "viewer-addressed imperative; use «biz» forms", m)
    for m in IMP_FORMS.finditer(plain):
        add("imperative", "viewer-addressed imperative; use «biz» forms", m)
    if re.search(r"Videoni toʻxtating", plain):     # the pause card is the one allowed address
        out = [o for o in out if o[0] != "imperative"]
    if en:
        dig = "zero|one|two|three|four|five|six|seven|eight|nine"
        want = sorted({1: "oʻndan", 2: "yuzdan", 3: "mingdan", 4: "oʻn mingdan"}.get(len(re.findall(dig, m.group(1))), "?")
                      for m in re.finditer(r"\bpoint((?:\s+(?:%s))+)" % dig, en))
        got = sorted(m.group(1) for m in re.finditer(r"butun\s+(oʻn mingdan|oʻndan|yuzdan|mingdan)", plain))
        if want and want != got:
            out.append(("decimal", "decimal denominator differs from the English (want %s, got %s)" % (want, got), plain[:30]))
    for m in re.finditer(r"\b(?:ottiz|otmish|oqish|oqitish|orta|ozi|oz|ogil|oʻn ikki ming)\b", plain):
        if m.group(0) in ("ottiz", "otmish", "oqish", "oqitish", "orta", "ogil"):
            add("missing_okina", "oʻ written without ʻ", m)
    for code, rx, msg in RULES:
        for m in re.finditer(rx, plain, re.I if code in ("calque_ega", "you_form") else 0):
            add(code, msg, m)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file"); ap.add_argument("--field", default="out"); ap.add_argument("--en-field", default="en")
    ap.add_argument("--quiet", action="store_true", help="only the summary"); a = ap.parse_args()
    cnt = collections.Counter(); lines_bad = 0; rows = load(a.file, a.field, a.en_field)
    for i, t, en in rows:
        v = check(t, en)
        if v: lines_bad += 1
        for code, msg, sn in v:
            cnt[code] += 1
            if not a.quiet: print(f"{i}\t{code}\t…{sn}…\t{msg}")
    print(f"\n{len(rows)} lines, {lines_bad} with flags, {sum(cnt.values())} flags")
    for c, n in cnt.most_common(): print(f"  {c}: {n}")
    sys.exit(1 if cnt else 0)

if __name__ == "__main__":
    main()
