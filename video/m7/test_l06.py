"""Module 7 Lecture 6: every number the video uses, recomputed another way and checked against the slides, the figure script, the class agent's corpora
and recordings (Uzbek: Labor Code, English: UK laws), and the narration of both laws.

    uv run python -m unittest discover -s m7 -p 'test_l06.py'      (from video/)   or   cd video/m7 && python3 -m unittest test_l06
"""
import ast
import json
import math
import os
import re
import string
import sys
import unicodedata
import unittest
from collections import Counter
from pathlib import Path

import yaml

import capture_l06 as C
import screen_labels as SL

HERE = Path(__file__).parent
ROOT = HERE.parent.parent
VIDEO = HERE.parent
sys.path.insert(0, str(VIDEO))
import corpus                       # noqa: E402  Labor Code
import corpus_uk                    # noqa: E402  UK laws

BI = (ROOT / "agents/lectures/lecture06_bi_encoders.tex").read_text()
HYBRID = (ROOT / "agents/lectures/lecture06_hybrid_retrieval.tex").read_text()
LECTURE5 = (ROOT / "agents/lectures/lecture05_retrieval_quality.tex").read_text()
SCRIPT = (ROOT / "agents/scripts/generate_retrieval_graphics.py").read_text()
COURSE_MAP = (ROOT / "course-map.md").read_text()
NARR_BI = (VIDEO / "narration/m7_lecture06.md").read_text()
NARR_EN = (VIDEO / "narration/m7_lecture06_en.md").read_text()
N = C.compute()
UZ, UK = N["uz"], N["uk"]


def parse_bilingual(md):
    """{'sec.n': {'uz', 'en'}}, {sec: heading}: the bilingual file (Uzbek bold line, English italic gloss under it)."""
    lines, heads, sec, rows = {}, {}, None, md.splitlines()
    for i, row in enumerate(rows):
        if row.startswith("## Lecture opening"):
            sec = 0
        m = re.match(r"### (\d+)-boʻlim · Section \d+ — (.+?) · (.+?)$", row)
        if m:
            sec = int(m[1])
            heads[sec] = {"uz": m[2], "en": m[3]}
            continue
        m = re.match(r"\s*(\d+)\.\s+\*\*(.+)\*\*\s*$", row)
        if m and sec is not None:
            en = rows[i + 1].strip()
            assert en.startswith("*") and en.endswith("*"), (sec, m[1])
            lines[f"{sec}.{m[1]}"] = {"uz": m[2], "en": en[1:-1]}
    return lines, heads


def parse_single(md):
    """The English file: '### Section N — Title', 'N. **text**'."""
    lines, heads, sec = {}, {}, None
    for row in md.splitlines():
        if row.startswith("## Lecture opening"):
            sec = 0
            continue
        m = re.match(r"### [^\d\n]*(\d+)[^\d\n—–-]*[—–-]\s*(.*?)\s*$", row)
        if m:
            sec = int(m[1])
            heads[sec] = {"en": m[2]}
            continue
        m = re.match(r"\s*(\d+)\.\s+\*\*(.+)\*\*\s*$", row)
        if m and sec is not None:
            lines[f"{sec}.{m[1]}"] = {"en": m[2]}
    return lines, heads


def flat(tex):
    """The slide's text with TeX number grouping and math marks removed ("$7{,}368$" -> "7368")."""
    return tex.replace("{,}", "").replace("\\,", "").replace("$", "").replace("\\times", " times").replace("\\", "").replace("{", "").replace("}", "")


SLIDES = flat(BI + HYBRID)

_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def words(n):
    """A whole number as English words (American, no 'and')."""
    if n < 20:
        return _ONES[n]
    if n < 100:
        return _TENS[n // 10] + ("-" + _ONES[n % 10] if n % 10 else "")
    if n < 1000:
        return _ONES[n // 100] + " hundred" + (" " + words(n % 100) if n % 100 else "")
    return words(n // 1000) + " thousand" + (" " + words(n % 1000) if n % 1000 else "")


def decimal(x, places):
    """A decimal as spoken: 5.85 -> 'five point eight five' (digit by digit after the point)."""
    s = f"{x:.{places}f}".rstrip("0") if places > 0 else str(x)
    i, _, f = s.partition(".")
    return words(int(i)) + (" point " + " ".join(_ONES[int(c)] for c in f) if f else "")


def bm25_by_hand(query_terms, docs, k1=1.2, b=0.75):
    """A second BM25: per document and term, straight from the formula (no helper functions shared with capture_l06)."""
    toks = {d: re.findall(r"\w+", t.lower()) for d, t in docs.items()}
    avgdl = sum(map(len, toks.values())) / len(toks)
    out = {}
    for d, tk in toks.items():
        total = 0.0
        for q in query_terms:
            n = sum(q in t for t in toks.values())
            f = tk.count(q)
            if n and f:
                total += math.log(1 + (len(toks) - n + 0.5) / (n + 0.5)) * f * (k1 + 1) / (f + k1 * (1 - b + b * len(tk) / avgdl))
        out[d] = total
    return out


class Words(unittest.TestCase):
    def test_the_converters(self):
        self.assertEqual(words(7368), "seven thousand three hundred sixty-eight")
        self.assertEqual(words(971000), "nine hundred seventy-one thousand")
        self.assertEqual(decimal(5.85, 2), "five point eight five")
        self.assertEqual(decimal(4.5, 2), "four point five")
        self.assertEqual(decimal(0.539, 3), "zero point five three nine")


class Files(unittest.TestCase):
    def test_the_json_is_what_the_script_computes(self):
        self.assertEqual(json.loads((HERE / "raw" / "l06_numbers.json").read_text()), N)


class SlideInputs(unittest.TestCase):
    """The slides, the figure script, the capture and the video agree (the slides were corrected on 2026-11-12)."""
    @staticmethod
    def script_literal(name):
        for n in ast.parse(SCRIPT).body:
            if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == name:
                return ast.literal_eval(n.value)

    def test_the_figure_script_runs_on_the_same_sample(self):
        self.assertEqual(self.script_literal("SAMPLE_IDS"), C.UZ_IDS)
        self.assertEqual(self.script_literal("Q_PARA"), C.UZ_Q_PARA)
        self.assertIn("class_agent", SCRIPT)
        self.assertIn("traces\" / \"q1_week.json", SCRIPT.replace("'", '"'))                    # the query is the recorded first search
        self.assertIn("K1_DEFAULT, B_DEFAULT = 1.2, 0.75", SCRIPT)
        self.assertEqual((C.K1, C.B), (1.2, 0.75))

    def test_the_slides_print_the_real_sample(self):
        for s in ("ish vaqtining normal davomiyligi", "57.6 tokens", "6.73", "3.29", "1.386", "0.875", "24 tokens against 126", "haftalik chegara",
                  "Three articles score exactly 0", "only in Article 182", "in 1 of 5 articles"):
            self.assertTrue(s in SLIDES, s)
        self.assertEqual(f"{UZ['ranking'][0][1]:.2f}", "6.73")
        self.assertEqual(f"{UZ['ranking'][1][1]:.2f}", "3.29")
        self.assertEqual(UZ["avgdl"], 57.6)
        self.assertEqual((UZ["terms"]["normal"]["idf"], UZ["terms"]["ish"]["idf"]), (1.386, 0.875))
        for old in ("5.85", "4.53", "1.46", "0.54", "Article 241", "working time hours per week", "how long is the standard workweek", "0.46"):
            self.assertFalse(old in SLIDES, old)

    def test_the_slides_say_what_the_data_say(self):
        self.assertTrue("the first occurrence buys $0.45$ of the maximum" in BI)
        self.assertEqual(N["sat_2dp"], {"1": 0.45, "2": 0.63, "3": 0.71, "10": 0.89})
        self.assertTrue("second takes it to $0.63$" in BI and "tenth only to $0.89$" in BI)
        self.assertTrue("typically 1.2--2.0" in SLIDES and "typically 0.75" in SLIDES)
        self.assertEqual(C.K1_RANGE, (1.2, 2.0))
        self.assertTrue("ten times" in SLIDES)
        self.assertEqual(C.REPEATS, 10)
        self.assertTrue("971000 times 1.4 approx 1359400" in " ".join(SLIDES.split()))                           # the 1.4 tokens per word, stated
        self.assertEqual(round(971_000 * 1.4), 1_359_400)
        self.assertTrue("an estimate; not measured here" in HYBRID and "also an estimate" in HYBRID)


class Bm25(unittest.TestCase):
    """Sections 2-5, both laws. The Uzbek video's sample is the slide's; the English video's is five real UK provisions."""
    UK_DOCS = {i: corpus_uk.ARTICLES[i]["title"] + ". " + corpus_uk.ARTICLES[i]["text"] for i in C.UK_IDS}

    UZ_DOCS = {i: corpus.ARTICLES[i]["title"] + ". " + corpus.ARTICLES[i]["text"] for i in C.UZ_IDS}

    def test_the_uzbek_sample_is_five_real_articles(self):
        self.assertEqual(UZ["ids"], ["182", "183", "77", "105", "109"])
        self.assertEqual(corpus.ARTICLES["182"]["title"], "Ish vaqtining normal davomiyligi")
        self.assertEqual(corpus.ARTICLES["183"]["title"], "Ish vaqtining qisqartirilgan davomiyligi")
        self.assertIn("haftasiga qirq soatdan ortiq", corpus.ARTICLES["182"]["text"])
        q1 = json.loads((ROOT / "agents/class_agent/traces/q1_week.json").read_text())
        self.assertEqual(q1["trace"][0]["model"].splitlines()[-1], "Action: search[ish vaqtining normal davomiyligi]")   # the recorded first search
        self.assertEqual(UZ["q_rank"], "ish vaqtining normal davomiyligi")

    def test_the_uzbek_ranking_by_hand(self):
        sc = bm25_by_hand(re.findall(r"\w+", UZ["q_rank"]), self.UZ_DOCS)
        self.assertEqual([(a, round(s, 2)) for a, s in sorted(sc.items(), key=lambda kv: -kv[1])], [("182", 6.73), ("183", 3.29), ("77", 0.0), ("105", 0.0), ("109", 0.0)])
        self.assertEqual(UZ["scores"], {a: round(s, 2) for a, s in sc.items()})
        self.assertEqual(UZ["zero_ids"], ["105", "109", "77"])
        toks = {a: re.findall(r"\w+", t.lower()) for a, t in self.UZ_DOCS.items()}
        self.assertEqual(UZ["avgdl"], 57.6)
        self.assertEqual(sum(map(len, toks.values())) / 5, 57.6)
        self.assertEqual(UZ["lengths"], {a: len(t) for a, t in toks.items()})
        self.assertEqual((UZ["lengths"]["182"], UZ["lengths"]["183"]), (24, 126))
        self.assertLess(24 / 126, 0.2)                                                         # "under a fifth of the length"
        t = UZ["terms"]
        self.assertEqual((t["normal"]["n"], t["ish"]["n"], t["vaqtining"]["n"], t["davomiyligi"]["n"]), (1, 2, 2, 2))
        self.assertEqual((t["normal"]["idf"], t["ish"]["idf"]), (1.386, round(math.log(2.4), 3)))
        self.assertEqual(UZ["kw_ranking"][0], ["182", 6.73])

    def test_the_uzbek_paraphrase_scores_zero(self):
        self.assertEqual(UZ["q_para"], "haftalik chegara")
        toks = {a: re.findall(r"\w+", t.lower()) for a, t in self.UZ_DOCS.items()}
        self.assertTrue(all(w not in t for t in toks.values() for w in ("haftalik", "chegara")))
        self.assertEqual(set(UZ["paraphrase_scores"].values()), {0.0})
        self.assertEqual(UZ["paraphrase_content"], ["haftalik", "chegara"])

    def test_the_uk_sample_is_five_real_provisions(self):
        self.assertEqual(UK["ids"], ["WTR 4", "WTR 5A", "WTR 13", "WTR 19", "NMWA 9"])
        self.assertEqual(corpus_uk.ARTICLES["WTR 4"]["title"], "Maximum weekly working time")
        self.assertEqual(corpus_uk.ARTICLES["WTR 5A"]["title"], "Maximum working time for young workers")
        self.assertEqual(corpus_uk.ARTICLES["WTR 19"]["title"], "Domestic service")
        self.assertIn("employers", corpus_uk.ARTICLES["NMWA 9"]["title"].lower())
        self.assertIn("48 hours", corpus_uk.ARTICLES["WTR 4"]["text"])
        self.assertIn("40 hours a week", corpus_uk.ARTICLES["WTR 5A"]["text"])

    def test_the_uk_ranking_by_hand(self):
        sc = bm25_by_hand(re.findall(r"\w+", C.UK_Q_RANK), self.UK_DOCS)
        self.assertEqual([(a, round(s, 2)) for a, s in sorted(sc.items(), key=lambda kv: -kv[1])][:2], [("WTR 4", 4.5), ("WTR 5A", 4.16)])
        self.assertEqual([round(sc[a], 2) for a in ("WTR 13", "WTR 19", "NMWA 9")], [0.0, 0.0, 0.0])
        self.assertEqual(UK["scores"], {a: round(s, 2) for a, s in sc.items()})
        self.assertEqual(UK["zero_ids"], ["NMWA 9", "WTR 13", "WTR 19"])
        toks = {a: re.findall(r"\w+", t.lower()) for a, t in self.UK_DOCS.items()}
        self.assertEqual(UK["avgdl"], round(sum(map(len, toks.values())) / 5, 1))
        self.assertEqual(UK["avgdl"], 274.6)

    def test_the_uk_idf_and_length(self):
        t = UK["terms"]
        self.assertEqual((t["weekly"]["n"], t["working"]["n"], t["time"]["n"], t["maximum"]["n"]), (1, 2, 2, 2))
        self.assertEqual((t["weekly"]["idf"], t["working"]["idf"]), (round(math.log(4), 3), round(math.log(1 + 2.5 / 2.5 + 0.0) if False else math.log(1 + (5 - 2 + 0.5) / (2 + 0.5)), 3)))
        self.assertEqual(t["weekly"]["idf"], 1.386)
        self.assertEqual(t["working"]["idf"], 0.875 if round(math.log(2.4), 3) == 0.875 else round(math.log(2.4), 3))
        self.assertEqual(UK["lengths"]["WTR 4"], 491)
        self.assertEqual(UK["lengths"]["WTR 5A"], 141)
        self.assertEqual(UK["length_ratio"], round(141 / 491, 2))
        self.assertLess(UK["length_ratio"], 1 / 3)                              # "under a third of the length"
        self.assertLess(UK["scores"]["WTR 4"] - UK["scores"]["WTR 5A"], 0.5)    # "only narrowly"

    def test_the_uk_paraphrase_scores_zero(self):
        toks = {a: re.findall(r"\w+", t.lower()) for a, t in self.UK_DOCS.items()}
        self.assertTrue(all(w not in t for t in toks.values() for w in ("standard", "workweek")))
        self.assertEqual(set(UK["paraphrase_scores"].values()), {0.0})
        self.assertEqual(UK["kw_ranking"][0], ["WTR 4", 4.5])

    def test_saturation(self):
        sat = lambda f: f / (f + 1.2)
        half_up = lambda x, p: math.floor(x * 10 ** p + 0.5) / 10 ** p
        self.assertEqual({k: round(v, 4) for k, v in {"1": sat(1), "2": sat(2), "3": sat(3), "10": sat(10)}.items()}, N["sat"])
        self.assertEqual((half_up(sat(1), 2), half_up(sat(2), 2), half_up(sat(10), 2)), (0.45, 0.63, 0.89))     # 1/2.2 = 0.4545, 0.625, 0.8929
        self.assertEqual(half_up(half_up(sat(1), 3), 2), 0.46)                                                   # what rounding twice (the old slide) gave
        self.assertEqual({k: v for k, v in N["sat_2dp"].items() if k != "3"}, {"1": 0.45, "2": 0.63, "10": 0.89})

    def test_the_pause_saturation(self):
        self.assertEqual(N["sat_pause"], 0.71)
        self.assertEqual(round(3 / 4.2, 2), 0.71)
        self.assertEqual(N["sat_pause_gain"], 0.09)
        self.assertEqual(round(3 / 4.2 - 2 / 3.2, 2), 0.09)
        self.assertLess(3 / 4.2 - 2 / 3.2, 2 / 3.2 - 1 / 2.2)                  # each repeat adds less than the one before


class Apostrophe(unittest.TestCase):
    def test_codepoints_and_categories(self):
        self.assertEqual(N["codepoints"], {"okina": "U+02BB", "tutuq": "U+02BC", "ascii": "U+0027", "curly": "U+2019"})
        self.assertEqual((unicodedata.category("ʻ"), unicodedata.category("ʼ"), unicodedata.category("'"), unicodedata.category("’")), ("Lm", "Lm", "Po", "Pf"))
        self.assertEqual(N["categories"], {"okina": "Lm", "tutuq": "Lm", "ascii": "Po", "curly": "Pf"})

    def test_the_apostrophe_on_the_labor_code(self):
        self.assertEqual(N["split"], {"corpus": ["oʻrtacha"], "typed": ["o", "rtacha"], "pasted": ["o", "rtacha"]})
        self.assertTrue(all(N["normal_forms_keep"].values()))
        for f in ("NFC", "NFD", "NFKC", "NFKD"):
            self.assertEqual(unicodedata.normalize(f, "oʻrtacha"), "oʻrtacha")
        self.assertEqual(UZ["articles"], 581)
        self.assertEqual(len(corpus.ARTICLES), 581)
        with_word = [k for k, a in corpus.ARTICLES.items() if "oʻrtacha" in re.findall(r"\w+", (a["title"] + " " + a["text"]).lower())]
        self.assertEqual(len(with_word), 56)
        self.assertEqual(UZ["articles_with_word"], 56)
        found = [k for k, a in corpus.ARTICLES.items() if {"o", "rtacha"} & set(re.findall(r"\w+", (a["title"] + " " + a["text"]).lower()))]
        self.assertEqual(found, [])
        self.assertEqual(UZ["articles_found_by_typed"], 0)

    def test_the_class_agent_folds_both_sides(self):
        self.assertEqual(corpus.words("o'rtacha"), corpus.words("oʻrtacha"))
        self.assertEqual(corpus.words("o’rtacha"), ["oʻrtacha"])
        self.assertTrue(UZ["class_agent_folds"])
        self.assertEqual(corpus_uk.words("worker's agreement"), corpus_uk.words("worker’s agreement"))
        self.assertTrue(UK["class_agent_folds"])
        self.assertIn("APOSTROPHES", (ROOT / "agents/class_agent/corpus.py").read_text())

    def test_the_apostrophe_on_the_uk_laws(self):
        self.assertEqual(UK["articles"], 118)
        self.assertEqual(len(corpus_uk.ARTICLES), 118)
        self.assertEqual(UK["split"], {"corpus": ["worker’s"], "typed": ["worker's"]})
        self.assertEqual(re.findall(r"\w+", "worker’s"), ["worker", "s"])           # what \w+ alone would do to either spelling
        tok = lambda a: set(re.findall(r"[\w’']+", (a["title"] + " " + a["text"]).lower()))
        self.assertEqual(sum("worker’s" in tok(a) for a in corpus_uk.ARTICLES.values()), 39)
        self.assertEqual(sum("worker's" in tok(a) for a in corpus_uk.ARTICLES.values()), 1)
        self.assertEqual((UK["articles_with_curly"], UK["articles_with_ascii"]), (39, 1))
        self.assertTrue(all(UK["normal_forms_keep"].values()))
        for f in ("NFC", "NFD", "NFKC", "NFKD"):
            self.assertEqual(unicodedata.normalize(f, "worker’s"), "worker’s")


class TheRecordedRun(unittest.TestCase):
    def test_the_uzbek_run(self):
        q1 = json.loads((ROOT / "agents/class_agent/traces/q1_week.json").read_text())
        self.assertEqual(UZ["q1_steps"], 3)
        self.assertEqual(UZ["q1_cited"], ["182"])
        self.assertEqual(UZ["q1_hours"], ["40"])
        self.assertTrue(UZ["art_182_forty"])
        self.assertTrue(q1["trace"][0]["observation"].startswith("Art. 182:"))                  # the keyword search put Article 182 first
        self.assertIn("haftasiga qirq soatdan ortiq", corpus.fetch_article("182"))

    def test_the_recorded_search_on_the_uk_laws(self):
        q1 = json.loads((ROOT / "agents/class_agent/traces/uk/q1_week.json").read_text())
        self.assertEqual(q1["trace"][0]["model"].splitlines()[-1], "Action: search[maximum weekly working time]")
        self.assertEqual(UK["q1_first_action"], "search[maximum weekly working time]")
        self.assertTrue(q1["trace"][0]["observation"].startswith("WTR 4:"))
        self.assertEqual(UK["q1_first_hit"], "WTR 4")
        self.assertEqual(UK["q1_cited"], ["WTR 4", "WTR 5A"])
        self.assertEqual(UK["q1_hours"], ["48", "8", "40"])
        self.assertEqual(C.UK_Q_RANK, "maximum weekly working time")


class Encoders(unittest.TestCase):
    """Sections 7-11."""
    def test_passes(self):
        self.assertTrue("7368 model passes" in SLIDES, "7368 model passes")
        self.assertTrue("7368" in SLIDES, "7368")
        self.assertTrue("7,368 articles" in COURSE_MAP, "7,368 articles")
        self.assertEqual((N["project_articles"], N["passes_cross"], N["passes_bi"]), (7368, 7368, 1))
        self.assertTrue("a million articles" in SLIDES, "a million articles")
        self.assertEqual(N["million"], 1_000_000)
        self.assertEqual(N["growth"], round(1_000_000 / 7368))
        self.assertEqual(N["growth"], 136)
        self.assertAlmostEqual(1_000_000 / 7368, 135.7, places=1)

    def test_batches(self):
        self.assertTrue("batch of 64" in SLIDES, "batch of 64")
        self.assertTrue("63 others" in SLIDES, "63 others")
        self.assertTrue("128 encoder passes" in SLIDES, "128 encoder passes")
        self.assertEqual((N["batch"], N["passes_batch"], N["negatives"]), (64, 2 * 64, 64 - 1))
        self.assertEqual((N["batch_pause"], N["passes_batch_pause"], N["negatives_pause"]), (128, 256, 127))

    def test_dpr(self):
        self.assertTrue("9--19 points" in SLIDES, "9--19 points")
        self.assertEqual(N["dpr_points"], [9, 19])
        self.assertIn("Karpukhin et al. (2020)", flat(BI)) if "Karpukhin et al.\\ (2020)" not in BI else self.assertTrue("Karpukhin et al.\\ (2020)" in BI, "Karpukhin et al.\\ (2020)")
        self.assertEqual(N["years"]["karpukhin"], 2020)

    def test_candidates_are_lecture_5s(self):
        self.assertTrue("only ever sees $50$ candidates" in LECTURE5, "only ever sees $50$ candidates")
        self.assertEqual(N["candidates"], 50)


class ModelFamilies(unittest.TestCase):
    def test_years_and_facts_are_the_slides(self):
        self.assertTrue("Wang et al., 2022" in HYBRID, "Wang et al., 2022")
        self.assertTrue("Li et al., 2023" in HYBRID, "Li et al., 2023")
        self.assertTrue("Chen et al., 2024" in HYBRID, "Chen et al., 2024")
        self.assertTrue("Muennighoff et al., 2022" in HYBRID, "Muennighoff et al., 2022")
        self.assertTrue("Khattab \\& Zaharia, 2020" in HYBRID, "Khattab \\& Zaharia, 2020")
        self.assertTrue("Santhanam et al., 2022" in HYBRID, "Santhanam et al., 2022")
        self.assertTrue("Robertson \\& Zaragoza, 2009" in BI, "Robertson \\& Zaragoza, 2009")
        self.assertEqual(N["years"], {"karpukhin": 2020, "e5": 2022, "gte": 2023, "bge_m3": 2024, "mteb": 2022, "colbert": 2020, "colbertv2": 2022, "robertson": 2009})

    def test_mteb_facts(self):
        self.assertTrue("eight task families" in SLIDES, "eight task families")
        self.assertTrue("512 tokens" in SLIDES, "512 tokens")
        self.assertTrue("over a hundred languages" in SLIDES, "over a hundred languages")
        self.assertTrue("four times the dimension costs four times the index memory" in SLIDES, "four times the dimension costs four times the index memory")
        self.assertEqual((N["mteb_families"], N["seq_limit"], N["languages_bge"], N["dim_factor"]), (8, 512, 100, 4))
        self.assertEqual(4 * 1024 * 7368 * 2, 4 * (1024 * 7368 * 2))                # four times the dimension, four times the bytes

    def test_the_recall_columns_are_lecture_5s(self):
        self.assertTrue("recall@$5$ and recall@$50$" in LECTURE5, "recall@$5$ and recall@$50$")
        self.assertEqual(N["k_values"], [5, 50])
        self.assertTrue("Sprint 2" in SLIDES, "Sprint 2")
        self.assertEqual(N["sprint"], 2)


class LateInteraction(unittest.TestCase):
    def test_late_interaction_arithmetic(self):
        self.assertTrue("about $971{,}000$ words" in HYBRID, "about $971{,}000$ words")
        self.assertTrue("~971k words" in COURSE_MAP, "~971k words")
        self.assertEqual(round(971_000 / 7368), 132)
        self.assertEqual(N["words_per_article"], 132)
        self.assertEqual(7368 * 1024 * 2, 15_089_664)
        self.assertEqual(N["article_bytes"], 15_089_664)
        self.assertEqual(N["article_mb"], 15)
        self.assertTrue("15\\,MB" in HYBRID, "15\\,MB")
        self.assertTrue("$d = 1024$" in HYBRID, "$d = 1024$")
        self.assertTrue("float16" in HYBRID, "float16")

    def test_the_slides_per_token_figures_need_1_4_tokens_per_word(self):
        self.assertTrue("1.4$ million vectors" in HYBRID, "1.4$ million vectors")
        self.assertTrue("2.8\\,GB" in HYBRID, "2.8\\,GB")
        self.assertTrue("$185\\times$" in HYBRID, "$185\\times$")
        self.assertEqual(N["tokens_per_word"], 1.4)
        self.assertEqual(N["tokens"], 1_359_400)
        self.assertEqual(round(N["tokens"], -5), 1_400_000)
        self.assertEqual(N["tokens_millions"], 1.4)
        self.assertEqual(N["token_bytes"], 1_359_400 * 1024 * 2)
        self.assertEqual(N["token_gb"], 2.8)
        self.assertEqual(N["ratio"], 185)
        self.assertAlmostEqual(1_359_400 / 7368, 184.5, places=1)
        # the other reading: taking the slide's rounded 1.4 million literally gives 190 times and 2.87 GB, not the slide's 185 and 2.8
        self.assertEqual(round(1_400_000 / 7368), 190)
        self.assertEqual(round(1_400_000 * 2048 / 1e9, 2), 2.87)

    def test_the_pause_doubled_dimension(self):
        self.assertEqual(N["dim_pause"], 2048)
        self.assertEqual((N["article_mb_pause"], N["token_gb_pause"], N["ratio_pause"]), (30, 5.6, 185))
        self.assertEqual(round(7368 * 2048 * 2 / 1e6), 30)
        self.assertEqual(round(1_359_400 * 2048 * 2 / 1e9, 1), 5.6)
        self.assertEqual(N["ratio_pause"], N["ratio"])                              # d cancels

    def test_the_slides_unmeasured_claims_are_the_slides(self):
        self.assertTrue("roughly an hour on a laptop CPU" in SLIDES, "roughly an hour on a laptop CPU")
        self.assertTrue("should cost cents" in SLIDES, "should cost cents")


class Narration(unittest.TestCase):
    BI_LINES, BI_HEADS = parse_bilingual(NARR_BI)
    EN_LINES, EN_HEADS = parse_single(NARR_EN)
    DIFFERENT = {"1.4", "2.11", "3.12", "3.13", "3.14", "3.15", "5.22", "5.23", "5.24", "5.26", "6.27", "6.28", "6.29", "6.30", "6.31", "8.38", "11.56", "15.81", "17.92"}

    def uz(self, key):                                  # the Uzbek video's English gloss (Labor Code)
        return self.BI_LINES[key]["en"]

    def en(self, key):                                  # the English video's narration (UK law)
        return self.EN_LINES[key]["en"]

    def key_of(self, phrase, lines, lang):
        hits = [k for k, v in lines.items() if phrase.lower() in v[lang].lower()]
        self.assertEqual(len(hits), 1, (phrase, hits))
        return hits[0]

    def says(self, phrase, *spoken, law=None):
        """The line holding `phrase` (in the file(s) of `law`: None = both, in each) says every one of `spoken`."""
        for name, lines in (("uz", self.BI_LINES), ("uk", self.EN_LINES)):
            if law not in (None, name):
                continue
            k = self.key_of(phrase, lines, "en")
            t = lines[k]["en"].lower()
            for s in spoken:
                self.assertIn(s.lower(), t, (name, k, s))

    def test_the_structure(self):
        for lines, heads in ((self.BI_LINES, self.BI_HEADS), (self.EN_LINES, self.EN_HEADS)):
            self.assertEqual(sorted(heads), list(range(1, 19)))
            nums = sorted(int(k.split(".")[1]) for k in lines)
            self.assertEqual(nums, list(range(109)))
            self.assertIn("0.0", lines)
            self.assertIn("0.1", lines)
            self.assertIn("18.106", lines)
            self.assertIn("18.108", lines)
        self.assertEqual(set(self.BI_LINES), set(self.EN_LINES))
        self.assertGreaterEqual(len(self.BI_LINES), 100)
        self.assertLessEqual(len(self.BI_LINES), 130)

    def test_the_uzbek_lines_are_drafted(self):
        # stage 2: every Uzbek line and section title is written (the draft of 2026-11-13); none is the TODO-UZ mark
        self.assertTrue(all(v["uz"].strip() and "TODO-UZ" not in v["uz"] for v in self.BI_LINES.values()))
        self.assertTrue(all(h["uz"].strip() and "TODO-UZ" not in h["uz"] for h in self.BI_HEADS.values()))

    def test_the_two_laws_differ_only_where_the_law_does(self):
        diff = {k for k in self.BI_LINES if self.uz(k) != self.en(k)}
        self.assertEqual(diff, self.DIFFERENT)

    def test_the_english_video_never_shows_the_uzbek_corpus(self):
        body = NARR_EN.split("## Lecture opening")[1]
        for bad in ("Labor Code", "Mehnat", "581", "182", "183", "oʻ", "gʻ", "ish vaqti", "Art. "):
            self.assertNotIn(bad, body)
        self.assertIsNone(re.search(r"\bArticle\b", body))

    def test_the_lecture_opening_picks_up_lecture_5(self):
        self.assertTrue("what the first stage actually is" in LECTURE5, "what the first stage actually is")
        self.assertTrue("bi-encoders, contrastive training" in LECTURE5, "bi-encoders, contrastive training")
        self.says("The last lecture ended with a promise", "what the first stage actually is", "bi-encoders and contrastive training", "BM25")
        self.says("Hello, dear friends", "sixth lecture", "fifty candidates")

    def test_the_class_agent_search(self):
        self.says("already searches by keywords", law="uz")
        self.assertIn(words(581), self.uz("1.4"))
        self.assertIn("Article one hundred eighty-two first", self.uz("1.4"))
        self.assertIn(words(118), self.en("1.4"))
        self.assertIn("regulation four of the Working Time Regulations first", self.en("1.4"))
        self.assertIn("maximum weekly working time", self.en("1.4"))

    def test_the_uzbek_ranking_is_spoken(self):
        t = self.uz("3.13")
        for a, v in ((182, UZ["scores"]["182"]), (183, UZ["scores"]["183"])):
            self.assertIn(words(a), t)
            self.assertIn(decimal(v, 2), t)
        for a in (77, 105, 109):
            self.assertIn(words(a), t)
        self.assertIn(decimal(UZ["avgdl"], 1), self.uz("3.12"))
        self.assertIn("ish vaqtining normal davomiyligi", self.uz("3.12"))
        self.assertIn(decimal(UZ["terms"]["normal"]["idf"], 3), self.uz("3.14"))
        self.assertIn(decimal(UZ["terms"]["ish"]["idf"], 3), self.uz("3.14"))
        self.assertIn("two of the five", self.uz("3.14"))
        self.assertIn("under a fifth", self.uz("3.14"))
        self.assertIn(f"{words(77)}, {words(105)} and {words(109)}", self.uz("3.15"))
        self.assertIn(decimal(UZ["kw_ranking"][0][1], 2), self.uz("5.22"))
        self.assertIn("haftalik chegara", self.uz("5.23"))
        self.assertIn(decimal(UZ["scores"]["183"], 2), self.uz("11.56"))
        for stand_in in ("five point eight five", "one point four six", "four point five three"):          # the slide's stand-in numbers are not spoken
            self.assertNotIn(stand_in, NARR_BI)

    def test_the_uk_ranking_is_spoken(self):
        t = self.en("3.13")
        self.assertIn(decimal(UK["scores"]["WTR 4"], 2), t)
        self.assertIn(decimal(UK["scores"]["WTR 5A"], 2), t)
        self.assertIn("regulation five A", t)
        self.assertIn(decimal(UK["avgdl"], 1), self.en("3.12"))
        self.assertIn(decimal(UK["terms"]["weekly"]["idf"], 3), self.en("3.14"))
        self.assertIn(decimal(UK["terms"]["working"]["idf"], 3), self.en("3.14"))
        self.assertIn("two of the five", self.en("3.14"))
        self.assertIn("under a third", self.en("3.14"))
        self.assertIn("Three provisions", self.en("3.15"))
        self.assertIn(decimal(UK["kw_ranking"][0][1], 2), self.en("5.22"))
        self.assertIn(decimal(UK["scores"]["WTR 5A"], 2), self.en("11.56"))

    def test_the_saturation_is_spoken(self):
        self.says("So the k one term saturates", "one point two", "zero point four five", "zero point six three", "zero point eight nine")
        self.says("Three over three plus one point two", decimal(N["sat_pause"], 2), "nine hundredths")

    def test_the_apostrophe_is_spoken(self):
        self.assertIn(words(UZ["articles_with_word"]), self.uz("6.29"))
        self.assertIn(words(UZ["articles"]), self.uz("6.29"))
        self.assertIn("finds none of them", self.uz("6.29"))
        for t in (self.uz("6.27"),):
            self.assertIn("zero-two-B-B", t)
            self.assertIn("zero-two-B-C", t)
            self.assertIn("zero-zero-two-seven", t)
        self.assertIn(words(UK["articles_with_curly"]), self.en("6.29"))
        self.assertIn(words(UK["articles"]), self.en("6.29"))
        self.assertIn(f"just {words(UK['articles_with_ascii'])}", self.en("6.29"))
        self.assertIn("two-zero-one-nine", self.en("6.27"))
        self.assertIn("zero-zero-two-seven", self.en("6.27"))
        self.says("Normalisation does not fix this", "NFC, NFD, NFKC and NFKD")

    def test_passes_and_batches_are_spoken(self):
        self.says("For the capstone corpus", words(N["passes_cross"]))
        self.says("At seven thousand three hundred sixty-eight articles", words(N["passes_cross"]), "a million")
        self.says("For the bi-encoder, nothing changes", "a million passes", words(N["passes_cross"]), "one hundred thirty-six times")
        self.says("In-batch negatives make everything else free", words(N["batch"]), words(N["negatives"]))
        self.says("So a batch of sixty-four", words(N["passes_batch"]), words(N["batch"]))
        self.says("Let's stop and think: if we double the batch", words(N["batch_pause"]))
        self.says("Two hundred fifty-six passes", words(N["passes_batch_pause"]), words(N["negatives_pause"]))
        self.says("Karpukhin and colleagues trained", "twenty twenty", "nine to nineteen", "top-twenty")

    def test_the_families_and_mteb_are_spoken(self):
        self.says("E5, from Wang", "twenty twenty-two")
        self.says("GTE, from Li", "twenty twenty-three")
        self.says("BGE-M3, from Chen", "twenty twenty-four")
        self.says("MTEB, the Massive", "twenty twenty-two", "eight task families")
        self.says("We check the sequence limit", words(N["seq_limit"]))
        self.says("And we check the cost of a point", "four times the dimension", "four times the index memory")
        self.says("Second, the language gap", "over a hundred languages")

    def test_late_interaction_is_spoken(self):
        self.says("ColBERT, by Khattab", "twenty twenty")
        self.says("Let's do the arithmetic", words(N["project_articles"]), words(N["project_words"]), words(N["words_per_article"]))
        self.says("per article, with d equal to", "one thousand twenty-four", "two bytes", "fifteen megabytes", words(N["project_articles"]))
        self.says("on the same corpus and the same d", "one point four million", "one point four tokens", "two point eight gigabytes", words(N["ratio"]))
        self.says("That is the trade in one line", "ColBERTv2", "twenty twenty-two")
        self.says("Let's stop and think: if we doubled d", "two thousand forty-eight")
        self.says("Both sizes double", "thirty megabytes", "five point six gigabytes", words(N["ratio_pause"]))

    def test_the_capstone_lines(self):
        self.says("Sprint two of the capstone", "sprint one")
        self.says("Local is viable", words(N["project_articles"]), "one point four million", "roughly an hour", "estimate", "have not measured")
        self.says("A hosted embedding API", "cents", "estimate")
        self.says("In the class agent, this is the step")
        self.says("In part one we saw", words(N["ratio"]))
        self.says("The reading for this lecture", "Robertson and Zaragoza", "Karpukhin", "Khattab and Zaharia", "Chen", "Muennighoff", "HNSW, IVF and product quantization")

    def test_every_cue_is_a_phrase_of_its_line_in_both_texts(self):
        import cuescan
        lines_bi, lines_en = self.BI_LINES, self.EN_LINES
        found = 0
        for c in cuescan.cues("m7_lecture06"):
            k = c["k"]
            self.assertIsNotNone(c["key"], c)
            if k is None:                                   # a cue built in a loop over a list (the recaps): its phrases are checked below
                continue
            phrase = k["en"] if isinstance(k, dict) else k
            for name, lines in (("uz-law gloss", lines_bi), ("uk", lines_en)):
                self.assertIn(phrase, lines[c["key"]]["en"], (name, c))
            found += 1
        self.assertGreater(found, 250)

    def test_cues_run_in_the_order_of_the_line(self):
        import cuescan
        by_line = {}
        for c in cuescan.cues("m7_lecture06"):
            by_line.setdefault((c["file"], c["key"]), []).append(c)
        for (f, key), cs in by_line.items():
            for lines in (self.BI_LINES, self.EN_LINES):
                text = lines[key]["en"]
                pos = [text.find(c["k"]["en"]) for c in cs if isinstance(c["k"], dict)]
                self.assertEqual(pos, sorted(pos), (f, key))


class ScreenText(unittest.TestCase):
    """Screen words are labels; a number on screen comes from the data.
    LABELS: every Module 7 label Lecture 6 shows (narration/labels.yaml, read off its scenes by screen_labels)."""
    LABELS = SL.shown(6)
    FILES = sorted(VIDEO.glob("m7_lecture06_s[0-9][0-9].py")) + [VIDEO / "m7_lecture06_kit.py"]

    def used(self):
        out = set()
        for path in self.FILES:
            for n in ast.walk(ast.parse(path.read_text())):
                if isinstance(n, ast.Constant) and isinstance(n.value, str) and n.value in SL.BOOK:
                    out.add(n.value)
        return out

    def test_every_label_the_scenes_show_exists(self):
        direct = {n.args[0].value for path in self.FILES for n in ast.walk(ast.parse(path.read_text()))
                  if isinstance(n, ast.Call) and getattr(n.func, "id", None) == "label" and n.args and isinstance(n.args[0], ast.Constant)}
        self.assertEqual(sorted(k for k in direct if k not in SL.BOOK), [])

    def test_every_own_label_is_used(self):
        self.assertEqual(sorted(k for k in SL.own(6) if k not in self.used()), [])

    def test_the_label_count(self):
        own = SL.own(6)
        self.assertGreaterEqual(len(own), 80)
        self.assertLessEqual(len(own), 150)

    def test_a_label_holds_no_digit(self):
        names = ("BM25", "M3-Embedding")
        for key, forms in self.LABELS.items():
            text = re.sub("|".join(names), "", forms["en"])
            if key in ("m7l6_title", "m7l6_part_0", "m7l6_part_1", "m7l6_next") or key.startswith("m7l6_ref_"):    # fixed names keep their number; years of cited papers
                continue
            self.assertNotRegex(text, r"\d", key)


if __name__ == "__main__":
    unittest.main()
