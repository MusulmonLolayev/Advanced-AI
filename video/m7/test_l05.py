"""Module 7 Lecture 5: every number the video uses, recomputed another way and checked against the slides, the class agent's two corpora and
recorded runs, Lectures 1 and 3's numbers, and the narration (the English video on UK law, the glosses of the bilingual file on the Labor Code).

    uv run python -m unittest discover -s m7 -p 'test_l05.py'      (from video/)
"""
import ast
import json
import os
import re
import string
import sys
import unittest
from fractions import Fraction
from pathlib import Path

import yaml

import capture_l03 as L3
import capture_l05 as C
import screen_labels as SL

HERE = Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "agents/class_agent"))
import corpus                                               # noqa: E402  the Labor Code
import corpus_uk as uk                                      # noqa: E402  the UK laws

PIPELINE = (ROOT / "agents/lectures/lecture05_rag_pipeline.tex").read_text()
QUALITY = (ROOT / "agents/lectures/lecture05_retrieval_quality.tex").read_text()
COURSE_MAP = (ROOT / "course-map.md").read_text()
NARRATION_UZ = (HERE.parent / "narration/m7_lecture05.md").read_text()          # bilingual: the Uzbek draft + the English gloss (Labor Code)
NARRATION_EN = (HERE.parent / "narration/m7_lecture05_en.md").read_text()       # the English video, UK law
N = C.compute()
TRACES = ROOT / "agents/class_agent/traces"


def flat(tex):
    """The slide's text with TeX number grouping and math marks removed ("$7{,}368$" -> "7368")."""
    return tex.replace("{,}", "").replace("\\times", " times").replace("$", "").replace("\\,", "").replace("\\", "")


SLIDES = flat(PIPELINE + QUALITY)

_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def words(n):
    """A whole number as English words (American, no 'and'): 7368 -> 'seven thousand three hundred sixty-eight'."""
    if n < 20:
        return _ONES[n]
    if n < 100:
        return _TENS[n // 10] + ("-" + _ONES[n % 10] if n % 10 else "")
    if n < 1000:
        return _ONES[n // 100] + " hundred" + (" " + words(n % 100) if n % 100 else "")
    return words(n // 1000) + " thousand" + (" " + words(n % 1000) if n % 1000 else "")


def digits(s):
    """A decimal read digit by digit: '0.0164' -> 'zero point zero one six four'."""
    return " ".join("point" if c == "." else _ONES[int(c)] for c in s)


def trace(name):
    return json.loads((TRACES / f"{name}.json").read_text())


def cited_uz(text):
    return sorted(set(re.findall(r"Art\. (\d+)", text)), key=int)


def cited_uk(text):
    return {" ".join(m.split()) for m in re.findall(r"\[((?:WTR|NMWA) \d+[A-Z]?)", text)}


class Words(unittest.TestCase):
    def test_the_converters(self):
        self.assertEqual(words(7368), "seven thousand three hundred sixty-eight")
        self.assertEqual(words(581), "five hundred eighty-one")
        self.assertEqual(words(3006), "three thousand six")
        self.assertEqual(digits("0.0164"), "zero point zero one six four")


class Files(unittest.TestCase):
    def test_the_json_is_what_the_script_computes(self):
        self.assertEqual(json.loads((HERE / "raw" / "l05_numbers.json").read_text()), N)


class SlideInputs(unittest.TestCase):
    """The numbers the slides state, checked against the slide text, then used by the capture."""
    def test_the_funnel(self):
        self.assertIn("7368 articles", SLIDES)
        self.assertRegex(SLIDES, r"Retrieve 50 candidates cheaply, then rescore those 50 expensively")
        self.assertIn("top 50", SLIDES)
        self.assertIn("top 5", SLIDES)
        self.assertEqual((N["project_articles"], N["first_stage"], N["reranked"]), (7368, 50, 5))
        self.assertEqual(N["pass_ratio"], round(7368 / 50, 1))
        self.assertEqual(N["pass_ratio"], 147.4)                                       # "about one hundred forty-seven times fewer"
        self.assertEqual(round(7368 / 50), 147)

    def test_the_corpus_sizes_of_the_course_project(self):
        self.assertIn("7,368 articles", COURSE_MAP)
        self.assertIn("~971k words", COURSE_MAP)
        self.assertEqual((N["project_articles"], N["project_words"]), (7368, 971_000))

    def test_k_small_and_large(self):
        self.assertIn("With $k$ around $5$ this is small; at $k = 50$ it is not", PIPELINE)
        self.assertEqual((N["k_small"], N["k_large"]), (5, 50))

    def test_fid_figures_are_the_slides(self):
        self.assertIn("$100$ passages reaching $51.4\\%$ exact match on Natural Questions, against $44.5\\%$", QUALITY)
        self.assertIn("Izacard \\& Grave, Table~1", QUALITY)
        self.assertNotIn("47.5", QUALITY)
        self.assertEqual({k: v for k, v in N["fid"].items() if k != "source"}, {"passages": 100, "em": 51.4, "rag_seq_em": 44.5})

    def test_fid_figures_are_the_papers_table_1(self):
        """Pinned as the cited source values (checked by hand against the papers, 2026-11-12; not recomputable offline):
        Izacard & Grave (2021) Table 1, https://arxiv.org/html/2007.01282v2: Fusion-in-Decoder (large) NQ 51.4 and RAG (Lewis et al.) NQ 44.5;
        Lewis et al. (2020) Table 1, https://arxiv.org/html/2005.11401v4: RAG-Sequence NQ 44.5."""
        src = N["fid"]["source"]
        self.assertEqual(src["izacard_grave_2021_table_1"], {"fid_large_nq": 51.4, "rag_nq": 44.5})
        self.assertEqual(src["lewis_2020_table_1"], {"rag_sequence_nq": 44.5})
        self.assertEqual(N["fid"]["em"], src["izacard_grave_2021_table_1"]["fid_large_nq"])
        self.assertEqual(N["fid"]["rag_seq_em"], src["izacard_grave_2021_table_1"]["rag_nq"])
        self.assertEqual(N["fid"]["rag_seq_em"], src["lewis_2020_table_1"]["rag_sequence_nq"])

    def test_years_and_sprint(self):
        self.assertIn("Lewis et al.\\ (2020)", PIPELINE)
        self.assertIn("Nogueira \\& Cho (2019)", QUALITY)
        self.assertIn("Cormack, Clarke \\& Buettcher, 2009", QUALITY)
        self.assertIn("Gao et al., 2022", QUALITY)
        self.assertIn("Asai et al., 2023", QUALITY)
        self.assertIn("Izacard \\& Grave, 2021", QUALITY)
        self.assertIn("Liu et al.\\ (2023)", PIPELINE)
        self.assertEqual(N["years"], {"lewis": 2020, "nogueira": 2019, "cormack": 2009, "gao": 2022, "asai": 2023, "izacard": 2021, "liu": 2023})
        self.assertIn("Sprint~2 is scored as \\textbf{recall@$k$}", PIPELINE)
        self.assertEqual(N["sprint"], 2)

    def test_lecture_3_numbers(self):
        l3 = L3.compute()
        self.assertEqual((N["turns_uncapped"], N["turns_capped"], N["gain"]), (11, 62, 5.6))
        self.assertEqual((l3["fits_uncapped"], l3["fits_capped"]), (11, 62))
        self.assertEqual(round(62 / 11, 1), 5.6)


class Rrf(unittest.TestCase):
    """Reciprocal rank fusion: the slide's table, with Fractions."""
    A = {"first_only": 1, "decoy": 2, "answer": 3, "other": 4}
    B = {"answer": 1, "other": 2, "decoy": 3}

    def score(self, role):
        return sum(Fraction(1, 60 + r[role]) for r in (self.A, self.B) if role in r)

    def test_the_slide_table(self):
        s = SLIDES
        self.assertRegex(s, r"Art\.~258 .*?1/61 = 0\.0164")
        self.assertRegex(s, r"Art\.~183 .*?1/62 \+ 1/63 = 0\.0320")
        self.assertIn("1/63 + 1/61 = 0.0323", s)
        self.assertIn("1/64 + 1/62 = 0.0318", s)
        self.assertIn("with $k = 60$", PIPELINE + QUALITY)
        self.assertEqual((C.LIST_A, C.LIST_B), (self.A, self.B))
        self.assertEqual(N["rrf_k"], 60)

    def test_the_scores_for_both_laws(self):
        want = {"first_only": "0.0164", "decoy": "0.0320", "answer": "0.0323", "other": "0.0318"}
        for law in ("uz", "uk"):
            for role, w in want.items():
                self.assertEqual(f"{float(self.score(role)):.4f}", w)
                self.assertEqual(f"{N[law]['rrf_score'][role]:.4f}", w)
            self.assertEqual(N[law]["rrf_order"], ["answer", "decoy", "other", "first_only"])     # 415 / WTR 5A wins, the first-only one is last

    def test_the_roles_are_this_laws_provisions(self):
        self.assertEqual(N["uz"]["rrf_ids"], {"first_only": "258", "decoy": "183", "answer": "415", "other": "182"})
        self.assertEqual(N["uk"]["rrf_ids"], {"first_only": "WTR 6A", "decoy": "WTR 4", "answer": "WTR 5A", "other": "WTR 2"})
        for i in N["uz"]["rrf_ids"].values():
            self.assertIn(i, corpus.ARTICLES)
        for i in N["uk"]["rrf_ids"].values():
            self.assertIn(i, uk.ARTICLES)

    def test_half_of_two_middling_places(self):
        self.assertEqual(N["uz"]["one_first_vs_two_middling"], round(float(Fraction(1, 61) / self.score("decoy")), 2))
        self.assertEqual(N["uz"]["one_first_vs_two_middling"], 0.51)                   # "about half"
        self.assertEqual((N["first_alone"], N["third_alone"]), (0.0164, 0.0159))      # 1/61 and 1/63
        self.assertEqual(f"{float(Fraction(1, 61)):.4f}", "0.0164")
        self.assertEqual(f"{float(Fraction(1, 63)):.4f}", "0.0159")
        self.assertEqual(N["first_in_both"], 0.0328)                                  # 2/61
        self.assertEqual(f"{float(Fraction(2, 61)):.4f}", "0.0328")
        self.assertGreater(Fraction(2, 61), self.score("answer"))                     # above 415's score, "but not by much"
        self.assertLess(float(Fraction(2, 61) - self.score("answer")), 0.0006)
        self.assertGreater(self.score("answer"), self.score("decoy"))                 # the winner leads the decoy by 0.0003
        self.assertEqual(round(float(self.score("answer") - self.score("decoy")), 4), 0.0003)


class Layout(unittest.TestCase):
    """The layout of the under-18 answer in each corpus: string checks on the corpus text."""
    def test_labor_code(self):
        a = corpus.ARTICLES
        self.assertIn("qirq soat", a["182"]["text"])                                  # forty hours
        self.assertNotRegex(a["183"]["text"], r"oʻttiz olti|yigirma toʻrt|qirq soat")  # 183 states no number of hours
        self.assertIn("415-moddasi", a["183"]["text"])                                # and points to 415
        self.assertIn("oʻn sakkiz yoshga toʻlmagan xodimlarga", a["183"]["text"])     # among the categories: under eighteen
        self.assertIn("sakkiz soat", a["185"]["text"])                                # eight hours (five-day week)
        self.assertIn("besh kunlik ish haftasida — sakkiz soatdan", a["185"]["text"])
        self.assertIn("oʻttiz olti soat", a["415"]["text"])                           # thirty-six
        self.assertIn("yigirma toʻrt soat", a["415"]["text"])                         # twenty-four
        self.assertNotRegex(a["416"]["text"], r"oʻttiz olti soat")                    # 416 is the daily limit
        self.assertEqual([t["id"] for t in N["uz"]["table"]], ["182", "183", "185", "415"])
        for t in N["uz"]["table"]:
            self.assertTrue(all(t["marks"].values()), t)
            for m in t["marks"]:
                self.assertIn(m, a[t["id"]]["text"])

    def test_uk(self):
        a = uk.ARTICLES
        self.assertIn("an average of 48 hours for each seven days", a["WTR 4"]["text"])
        self.assertNotIn("young", a["WTR 4"]["text"].lower())                         # the general limit says nothing of young workers
        self.assertIn("attained the age of 15 but not the age of 18", a["WTR 2"]["text"])   # the definition: no hours
        self.assertNotIn("40 hours", a["WTR 2"]["text"])
        self.assertEqual(a["WTR 6A"]["text"].strip(), "An employer shall ensure that no young worker employed by him works during the restricted period.")
        self.assertNotRegex(a["WTR 6A"]["text"], r"\d+ hours")                        # night work: no weekly hours
        self.assertIn("(a) eight hours a day, or\n(b) 40 hours a week.", a["WTR 5A"]["text"])
        self.assertEqual([t["id"] for t in N["uk"]["table"]], ["WTR 4", "WTR 2", "WTR 6A", "WTR 5A"])
        for t in N["uk"]["table"]:
            self.assertTrue(all(t["marks"].values()), t)
            for m in t["marks"]:
                self.assertIn(m, a[t["id"]]["text"])

    def test_where_the_answer_lives(self):
        self.assertEqual(N["uz"]["distance"], 415 - 182)
        self.assertEqual(N["uz"]["distance"], 233)                                    # "two hundred thirty-three articles after"
        self.assertEqual((N["uz"]["where_general"], N["uz"]["where_answer"]), ("13-bob", "25-bob"))
        self.assertTrue(corpus.ARTICLES["182"]["chapter"].startswith("13-bob"))
        self.assertTrue(corpus.ARTICLES["415"]["chapter"].startswith("25-bob"))
        self.assertTrue(uk.ARTICLES["WTR 2"]["part"].startswith("PART I "))           # the definition: Part One
        self.assertTrue(uk.ARTICLES["WTR 5A"]["part"].startswith("PART II "))         # the limit: Part Two
        self.assertEqual((N["uk"]["where_general"], N["uk"]["where_answer"]), ("PART I", "PART II"))
        self.assertTrue(uk.ARTICLES["WTR 4"]["part"].startswith("PART II "))          # next door to the general rule in regulation four

    def test_corpus_sizes(self):
        self.assertEqual((N["uz"]["articles"], N["uk"]["articles"]), (581, 118))
        self.assertEqual(len(corpus.ARTICLES), 581)
        self.assertEqual(len(uk.ARTICLES), 118)


class RecordedRuns(unittest.TestCase):
    """The class agent's recorded under-18 run of each law: the first search, the gold set, the recall."""
    def test_labor_code_search_and_recall(self):
        t = trace("q2_under18")
        ranked = re.findall(r"^Art\. (\d+):", t["trace"][0]["observation"], re.M)
        self.assertEqual(ranked, ["182", "184", "397", "415", "427"])
        self.assertEqual(N["uz"]["search_ranked"], ranked)
        self.assertEqual(N["uz"]["search_query"], "ish haftasining davomiyligi")
        self.assertEqual(ranked.index("415") + 1, 4)                                  # "the answer came fourth"
        gold = cited_uz(t["answer"])
        self.assertEqual(gold, ["182", "415"])
        self.assertEqual(N["uz"]["gold"], gold)
        self.assertEqual([len([g for g in gold if g in ranked[:k]]) for k in (3, 5)], [1, 2])
        self.assertEqual(N["uz"]["recall"], {"3": 0.5, "5": 1.0})                     # "one half" and "one"
        self.assertEqual(N["uz"]["recall_fraction"], {"3": [1, 2], "5": [2, 2]})
        self.assertEqual(N["uz"]["lost_at_small"], ["415"])
        self.assertEqual(N["uz"]["fetched"], ["182", "415"])
        self.assertEqual(N["uz"]["steps"], 4)
        self.assertEqual(N["uz"]["notools_cited"], ["182", "183"])                    # right hours, cited to 183
        self.assertIn("36 hours", trace("q2_under18_notools")["answer"])
        self.assertIn("24 hours", trace("q2_under18_notools")["answer"])

    def test_uk_search_and_recall(self):
        t = trace("uk/q2_under18")
        ranked = re.findall(r"^(WTR \d+[A-Z]?|NMWA \d+[A-Z]?): ", t["trace"][0]["observation"], re.M)
        self.assertEqual(ranked, ["WTR 4", "WTR 5A", "WTR 20", "WTR 11", "WTR 30B"])
        self.assertEqual(N["uk"]["search_ranked"], ranked)
        self.assertEqual(N["uk"]["search_query"], "maximum weekly working time")
        self.assertEqual(ranked.index("WTR 5A") + 1, 2)                               # "came second"
        gold = cited_uk(t["answer"])
        self.assertEqual(gold, {"WTR 2", "WTR 4", "WTR 5A"})                          # "regulations two, four and five A"
        self.assertEqual(N["uk"]["gold"], sorted(gold, key=lambda x: (int(re.search(r"\d+", x)[0]), x)))
        self.assertEqual([len(gold & set(ranked[:k])) for k in (1, 5)], [1, 2])
        self.assertEqual(N["uk"]["recall_fraction"], {"1": [1, 3], "5": [2, 3]})       # "one third" and "two thirds"
        self.assertEqual(N["uk"]["recall"], {"1": 0.33, "5": 0.67})
        self.assertEqual(sorted(N["uk"]["lost_at_small"]), ["WTR 2", "WTR 5A"])        # "regulation five A and regulation two"
        # regulation two is in neither search; the agent fetched it by its number
        second = re.findall(r"^(WTR \d+[A-Z]?): ", t["trace"][3]["observation"], re.M)
        self.assertEqual(t["trace"][3]["model"].splitlines()[-1], "Action: search[young worker]")
        self.assertNotIn("WTR 2", second)
        self.assertNotIn("WTR 2", ranked)
        self.assertEqual(N["uk"]["fetched"], ["WTR 4", "WTR 5A", "WTR 2"])
        self.assertEqual(t["trace"][4]["model"].splitlines()[-1], "Action: fetch[WTR 2]")
        self.assertEqual(N["uk"]["steps"], 6)                                         # "the run took six steps"
        self.assertIn("I should confirm the definition", t["trace"][3]["model"])      # hop two's thought

    def test_the_uk_no_tools_run(self):
        t = trace("uk/q2_under18_notools")
        self.assertEqual(cited_uk(t["answer"]) | set(), {"WTR 2", "WTR 4", "WTR 5", "WTR 5A"})
        self.assertIn("[WTR 5(1)]", t["answer"])                                      # "paragraph one of regulation five for the opt-out"
        self.assertIn("40 hours", t["answer"])                                        # the right young worker limit
        self.assertEqual(N["uk"]["notools_cited"], ["WTR 2", "WTR 4", "WTR 5", "WTR 5A"])
        first = uk.ARTICLES["WTR 5"]["text"].split("\n")[0]
        self.assertRegex(first, r"^\(1\) (\. ){5,}")                                  # "in our corpus that paragraph is blank"
        self.assertNotRegex(first, r"[A-Za-z]")
        self.assertEqual(cited_uk(trace("uk/q2_under18")["answer"]), {"WTR 2", "WTR 4", "WTR 5A"})   # "cited regulations four, two and five A"

    def test_the_hop_of_the_uk_run(self):
        steps = trace("uk/q2_under18")["trace"]
        actions = [s["model"].splitlines()[-1] for s in steps]
        self.assertEqual(actions[:5], ["Action: search[maximum weekly working time]", "Action: fetch[WTR 4]", "Action: fetch[WTR 5A]",
                                       "Action: search[young worker]", "Action: fetch[WTR 2]"])
        self.assertIn("Action: answer[", steps[5]["model"])


class CrudeSearch(unittest.TestCase):
    def test_the_crude_search_ranks(self):
        hits = corpus.search("oʻn sakkiz yoshgacha xodimlar qisqartirilgan ish vaqti", k=8)
        ids = [h[0] for h in hits]
        self.assertEqual(ids.index("415") + 1, 1)
        self.assertEqual(ids.index("183") + 1, 5)
        self.assertEqual((dict((h[0], h[2]) for h in hits)["415"], dict((h[0], h[2]) for h in hits)["183"]), (14, 10))
        self.assertEqual((N["uz"]["naive_rank_decoy"], N["uz"]["naive_score_decoy"], N["uz"]["naive_score_answer"]), (5, 10, 14))
        hits = uk.search("young worker working time hours", k=8)
        sc = dict((h[0], h[2]) for h in hits)
        ids = [h[0] for h in hits]
        self.assertEqual((ids[0], ids[1]), ("WTR 5A", "WTR 4"))                       # "puts the decoy second"
        self.assertEqual((sc["WTR 5A"], sc["WTR 4"]), (9, 6))                         # "nine, and regulation four six", a margin of three
        self.assertEqual(sc["WTR 5A"] - sc["WTR 4"], 3)
        self.assertEqual((N["uk"]["naive_rank_decoy"], N["uk"]["naive_score_decoy"], N["uk"]["naive_score_answer"]), (2, 6, 9))


class Cuts(unittest.TestCase):
    """The answering provision cut four ways: recomputed from the character positions of the two halves of the clause."""
    def setUp(self):
        self.info = {"uz": (corpus.fetch_article("415"), "oʻn oltidan oʻn sakkiz yoshgacha", "oʻttiz olti soat"),
                     "uk": (uk.fetch_article("WTR 5A"), "A young worker’s working time shall not exceed", "40 hours a week")}

    def spans(self, law):
        doc, age, hours = self.info[law]
        a0, h0 = doc.index(age), doc.index(hours)
        return doc, (a0, a0 + len(age)), (h0, h0 + len(hours))

    @staticmethod
    def answers(chunk, a, h):
        """chunk = (start, end): holds both halves when it covers both spans."""
        return chunk[0] <= a[0] and a[1] <= chunk[1] and chunk[0] <= h[0] and h[1] <= chunk[1]

    def test_sizes_and_positions(self):
        self.assertEqual((N["uz"]["doc_chars"], N["uz"]["heading_chars"]), (579, 91))     # "five hundred seventy-nine characters"
        self.assertEqual((N["uk"]["doc_chars"], N["uk"]["heading_chars"]), (815, 97))     # "eight hundred fifteen characters"
        for law in ("uz", "uk"):
            doc, a, h = self.spans(law)
            self.assertEqual(len(doc), N[law]["doc_chars"])
            self.assertEqual(len(doc.split("\n", 1)[0]), N[law]["heading_chars"])
            self.assertLess(a[1], h[0])                                                   # the age half comes before the hours half
        self.assertEqual(self.spans("uk")[1:], ((102, 148), (180, 195)))
        self.assertEqual(self.spans("uz")[1:], ((118, 150), (184, 200)))

    def test_fixed_size_150(self):
        for law, count in (("uz", 4), ("uk", 6)):
            doc, a, h = self.spans(law)
            n = N[law]["fixed_n"]
            self.assertEqual(n, 150)
            chunks = [(i, min(i + n, len(doc))) for i in range(0, len(doc), n)]
            self.assertEqual(len(chunks), count)                                          # "four chunks" / "six chunks"
            self.assertEqual([self.answers(c, a, h) for c in chunks], [False] * count)    # none answers alone
            self.assertEqual([c["answers"] for c in N[law]["fixed"]], [False] * count)
            self.assertEqual([c[1] - c[0] for c in chunks], [c["chars"] for c in N[law]["fixed"]])
            self.assertTrue(chunks[0][0] <= a[0] and a[1] <= chunks[0][1])               # "the first holds the age band"
            self.assertTrue(chunks[1][0] <= h[0] and h[1] <= chunks[1][1])               # "the second holds the hours"

    def test_sentence_cut(self):
        for law, count in (("uz", 3), ("uk", 5)):
            doc, a, h = self.spans(law)
            ends = N[law]["sentence_ends"]
            starts = [0] + [e + 1 for e in ends[:-1]]                                     # a newline between chunks
            chunks = list(zip(starts, ends))
            self.assertEqual(len(chunks), count)                                          # "three chunks" / "five chunks"
            self.assertEqual([self.answers(c, a, h) for c in chunks], [False, True] + [False] * (count - 2))   # only paragraph 1 answers
            self.assertEqual([c["answers"] for c in N[law]["sentence"]], [False, True] + [False] * (count - 2))
            self.assertEqual(chunks[0][1], N[law]["heading_chars"])                       # the heading alone
            self.assertEqual(chunks[-1][1], len(doc))

    def test_semantic_and_hierarchical_and_parent(self):
        for law in ("uz", "uk"):
            sem, hier = N[law]["semantic"], N[law]["hier"]
            self.assertTrue(sem[0]["answers"] and not any(c["answers"] for c in sem[1:]))
            self.assertTrue(hier[0]["answers"] and not any(c["answers"] for c in hier[1:]))
            self.assertTrue(N[law]["parent"]["answers"])
            self.assertEqual(sem[0]["chars"], N[law]["heading_chars"] + 1 + N[law]["sentence"][1]["chars"])    # heading + newline + paragraph 1
            self.assertEqual(hier[0]["chars"], sem[0]["chars"])
            self.assertEqual(len(hier), N[law]["paragraphs_answer"])
        self.assertEqual((N["uz"]["paragraphs_answer"], N["uk"]["paragraphs_answer"]), (2, 4))   # "two paragraphs" / "four numbered paragraphs"

    def test_which_cuts_leave_the_answer_in_one_chunk(self):
        for law in ("uz", "uk"):
            ok = [any(c["answers"] for c in N[law][k]) for k in ("fixed", "sentence", "semantic", "hier")]
            self.assertEqual(ok, [False, True, True, True])        # "sentence, semantic and hierarchical do ... fixed-size does not"

    def test_overlap_and_sizes(self):
        for law, no, yes in (("uz", [100, 110, 200], [100, 130, 140, 150, 160, 200]), ("uk", [100, 200], [100, 130, 140, 150, 200])):
            doc, a, h = self.spans(law)
            self.assertEqual(N[law]["sizes"], list(range(100, 201, 10)))                  # 11 sizes
            for ov, want, key in ((0, no, "sizes_ok"), (50, yes, "sizes_ok_overlap")):
                got = [n for n in range(100, 201, 10)
                       if any(self.answers((i, min(i + n, len(doc))), a, h) for i in range(0, len(doc), n - ov))]
                self.assertEqual(got, want)
                self.assertEqual(N[law][key], want)
            self.assertEqual((len(N[law]["sizes_ok"]), len(N[law]["sizes_ok_overlap"])), (len(no), len(yes)))
            # at size 150 the overlap rescues the fixed cut: the second window [100, 250) holds both halves
            self.assertTrue(self.answers((100, 250), a, h))
            self.assertEqual(N[law]["overlap"], 50)
            self.assertEqual([c["answers"] for c in N[law]["overlap_chunk"]][:3], [False, True, False])
        self.assertEqual((len(N["uz"]["sizes_ok"]), len(N["uz"]["sizes_ok_overlap"]), len(N["uk"]["sizes_ok"]), len(N["uk"]["sizes_ok_overlap"])), (3, 6, 2, 5))


class Structure(unittest.TestCase):
    def test_paragraph_counts(self):
        uz_count = sum(1 for a in corpus.ARTICLES.values() for line in a["text"].split("\n") if line.strip())
        self.assertEqual(N["uz"]["paragraphs"], uz_count)
        self.assertEqual(uz_count, 3006)                                              # "three thousand six paragraphs"
        uk_count = 0
        for a in uk.ARTICLES.values():
            marks = len(re.findall(r"(?m)^\((?:[A-Z]\d+|\d+[A-Z]?)\) ", a["text"]))
            uk_count += marks or 1                                                    # a provision with no numbered paragraph is one
        self.assertEqual(N["uk"]["paragraphs"], uk_count)
        self.assertEqual(uk_count, 524)                                               # "five hundred twenty-four numbered paragraphs"

    def test_fields(self):
        row = next(iter(corpus.ARTICLES.values()))
        for k in N["uz"]["fields"]:
            self.assertIn(k, row)
        row = next(iter(uk.ARTICLES.values()))
        for k in N["uk"]["fields"]:
            self.assertIn(k, row)
        self.assertNotIn("cross_references", next(iter(corpus.ARTICLES.values())))   # the class agent's data has no such field
        self.assertNotIn("cross_references", next(iter(uk.ARTICLES.values())))
        self.assertIn("cross_references", COURSE_MAP)                                 # the course project's corpus has it

    def test_references(self):
        uz_refs = {k: list(dict.fromkeys(re.findall(r"(\d+)-modda", a["text"]))) for k, a in corpus.ARTICLES.items()}
        self.assertEqual(N["uz"]["refs_decoy"], ["415", "427", "477", "184", "397"])
        self.assertEqual(N["uz"]["refs_decoy"], uz_refs["183"])
        self.assertEqual((N["uz"]["citing_articles"], N["uz"]["references"]), (sum(1 for v in uz_refs.values() if v), sum(len(v) for v in uz_refs.values())))
        self.assertEqual((N["uz"]["citing_articles"], N["uz"]["references"]), (118, 216))
        uk_refs = {k: list(dict.fromkeys(re.findall(r"(?:regulation|section) (\d+[A-Z]*)", a["text"]))) for k, a in uk.ARTICLES.items()}
        self.assertEqual(N["uk"]["refs_decoy"], ["23", "21", "13"])                  # "regulations twenty-three, twenty-one and thirteen"
        self.assertEqual(N["uk"]["refs_decoy"], uk_refs["WTR 4"])
        self.assertIn("regulation 23(b)", uk.ARTICLES["WTR 4"]["text"])
        self.assertEqual(N["uk"]["refs_answer"], [])
        self.assertEqual((N["uk"]["citing_articles"], N["uk"]["references"]), (sum(1 for v in uk_refs.values() if v), sum(len(v) for v in uk_refs.values())))
        self.assertEqual((N["uk"]["citing_articles"], N["uk"]["references"]), (76, 187))   # "seventy-six of the one hundred eighteen ... one hundred eighty-seven"

    def test_the_register_gap(self):
        para = re.split(r"\n(?=\(\d+[A-Z]?\) )", uk.ARTICLES["WTR 5A"]["text"])[0].lower()      # paragraph (1), with its list
        query = "how many hours may a 17-year-old work"
        tok = lambda s: set(re.findall(r"[a-z0-9’]+", s))
        self.assertEqual(tok(query) & tok(para) - {"a"}, {"hours"})                   # "share a single word stem, hours"
        self.assertEqual(N["uk"]["statute_shared_stems"], ["hour"])


class SlideCorrections(unittest.TestCase):
    """The slides (corrected 2026-11-12) state what the corpus, the recorded runs and the papers give; the video says the same."""
    def test_the_worked_example_follows_the_recorded_runs(self):
        self.assertNotIn("abstain", PIPELINE)
        self.assertIn("With no tools the same model gave the right hours (36 and 24) but cited Article~183", PIPELINE)
        self.assertIn("five candidates (182, 184, 397, 415, 427), fetched 182 and 415, and cited 415", PIPELINE)
        ranked = [int(x) for x in N["uz"]["search_ranked"]]
        self.assertEqual(ranked, [182, 184, 397, 415, 427])                             # the recorded search the slide quotes
        self.assertEqual(N["uz"]["fetched"], ["182", "415"])
        self.assertEqual(N["uz"]["notools_cited"], ["182", "183"])
        self.assertEqual(N["uz"]["gold"], ["182", "415"])

    def test_the_layout_table(self):
        self.assertIn("Art.~183 & lists who gets reduced hours (under 18 too); points to Art.~415 & no number", PIPELINE)
        self.assertIn("415-moddasi", corpus.ARTICLES["183"]["text"])
        self.assertNotRegex(corpus.ARTICLES["183"]["text"], r"oʻttiz olti|yigirma toʻrt|qirq soat")
        self.assertNotIn("Art.~415--416", PIPELINE)
        self.assertIn("Art.~416 gives the \\emph{daily} limit", PIPELINE)
        self.assertNotRegex(corpus.ARTICLES["416"]["text"], r"oʻttiz olti soat")        # 416 states the daily hours, not the weekly 36
        self.assertNotIn("names no category", PIPELINE)

    def test_the_cuts_figure_is_the_real_article(self):
        self.assertIn("a heading and two paragraphs, 579 characters; fixed-size cuts every 150", PIPELINE)
        u = N["uz"]
        self.assertEqual((u["doc_chars"], u["fixed_n"], u["paragraphs_answer"]), (579, 150, 2))
        scale = 10.4 / u["doc_chars"]                                                    # the figure's widths are proportional to characters
        fig = PIPELINE[PIPELINE.index("the article itself"):PIPELINE.index("parent: the whole article")]
        def width(label, y):
            m = re.search(r"minimum width=([\d.]+)cm\] at \(([\d.]+)cm,%s\)\s+\{%s" % (re.escape(y), re.escape(label)), fig)
            self.assertTrue(m, label)
            return float(m[1])
        ends = u["sentence_ends"]                                                       # heading, paragraph 1, paragraph 2 (character positions)
        for label, chars in (("heading", u["heading_chars"]), (r"\P1: 16", ends[1] - ends[0] - 1), (r"\P2: students", ends[2] - ends[1] - 1)):
            self.assertAlmostEqual(width(label, "2.6"), chars * scale, delta=0.02)
        self.assertEqual([round(c["chars"] * scale, 2) for c in u["fixed"]], [2.69, 2.69, 2.69, 2.32])
        self.assertEqual(sum(1 for m in re.finditer(r"minimum width=2.69cm", fig)), 3)
        self.assertEqual(len(re.findall(r"minimum width=2.32cm", fig)), 1)
        self.assertNotIn("3. students", PIPELINE)
        self.assertNotIn("cl.~3", PIPELINE)

    def test_the_funnel_counts_articles_not_chunks(self):
        self.assertIn("{$7{,}368$ articles}", QUALITY)
        self.assertNotIn("$7{,}368$ chunks", QUALITY)
        self.assertIn("a hierarchical index has more", QUALITY)
        self.assertGreater(N["uz"]["paragraphs"], N["uz"]["articles"])                  # 3,006 paragraphs of 581 articles: more chunks than articles

    def test_cross_references_belong_to_the_project_corpus(self):
        self.assertIn("the course project's corpus stores \\texttt{cross\\_references} (the class agent's Labor Code data does not", QUALITY)
        self.assertNotIn("cross_references", next(iter(corpus.ARTICLES.values())))
        self.assertIn("cross_references", COURSE_MAP)


class Narration(unittest.TestCase):
    """The spoken numbers are the tested ones. UK lines (the English video) and the Labor Code glosses are found by a phrase they hold."""
    @staticmethod
    def lines_of(text, gloss):
        out = {}
        if gloss:
            for m in re.finditer(r"^(\d+)\. \*\*.+\*\*\s*\n\s+\*(.+)\*\s*$", text, re.M):
                out[int(m[1])] = m[2]
        else:
            for m in re.finditer(r"^(\d+)\. \*\*(.+)\*\*\s*$", text, re.M):
                out[int(m[1])] = m[2]
        return out

    UZ, UK = lines_of.__func__(NARRATION_UZ, True), lines_of.__func__(NARRATION_EN, False)

    def line(self, lines, phrase):
        hits = [t for t in lines.values() if phrase in t]
        self.assertEqual(len(hits), 1, f"{phrase!r}: {len(hits)} lines")
        return hits[0]

    def says(self, lines, phrase, *spoken):
        t = self.line(lines, phrase)
        for s in spoken:
            self.assertIn(s.lower(), t.lower())

    def test_the_line_count_and_ids(self):
        for lines in (self.UZ, self.UK):
            self.assertEqual(sorted(lines), list(range(126)))
        self.assertGreaterEqual(len(self.UK), 100)
        self.assertLessEqual(len(self.UK), 130)
        self.assertEqual(len(re.findall(r"^### ", NARRATION_UZ, re.M)), 19)
        self.assertEqual(len(re.findall(r"^### ", NARRATION_EN, re.M)), 19)

    def test_generic_lines_are_the_same_in_both(self):
        same = sum(1 for k in range(126) if self.UZ[k].replace("article", "provision").replace("Article", "Provision").replace("articles", "provisions") == self.UK[k])
        self.assertGreater(same, 60)                                                  # the rest state a corpus fact and differ by law

    def test_the_corpus_sizes(self):
        self.says(self.UZ, "Recall the three stores", words(N["project_articles"]), words(N["uz"]["articles"]))
        self.says(self.UK, "Recall the three stores", words(N["project_articles"]), words(N["uk"]["articles"]), "provisions")

    def test_the_layout_and_the_runs_uz(self):
        L = self.UZ
        self.says(L, "The first lecture left a loose end", "one hundred eighty-three", "four hundred fifteen", "thirty-six and twenty-four")
        self.says(L, "Here is the actual layout", "one hundred eighty-two", "forty hours", "one hundred eighty-three", "one hundred eighty-five", "eight hours", "four hundred fifteen", "thirty-six hours", "twenty-four")
        self.says(L, "The answer is not in the working-time chapter", words(N["uz"]["distance"]), "twenty-five", "thirteen")
        self.says(L, "Now the search itself", "one hundred eighty-two", "one hundred eighty-four", "three ninety-seven", "four fifteen", "four twenty-seven", "fourth")
        self.says(L, "We would have lost", "four fifteen", "one half", "at five it is one")

    def test_the_layout_and_the_runs_uk(self):
        L = self.UK
        self.says(L, "The first lecture left a loose end", "forty hours a week", "paragraph one of regulation five", "six steps", "four, two and five A")
        self.says(L, "Here is the actual layout", "regulation four", "forty-eight hours", "seven days", "fifteen but not eighteen", "regulation six A", "regulation five A", "eight hours a day", "forty hours a week")
        self.says(L, "The answer comes in two pieces", "Part Two", "regulation four", "regulation two", "Part One")
        self.says(L, "Regulation four is the decoy", "forty-eight hours")
        self.says(L, "Now the search itself", "regulation four, five A, twenty, eleven and thirty B", "second")
        self.says(L, "We would have lost", "regulation five A", "regulation two", "one third", "two thirds")
        self.says(L, "That position matters", "regulations two, four and five A")

    def test_the_cuts(self):
        self.says(self.UZ, "Here is Article four fifteen", words(N["uz"]["doc_chars"]), "two paragraphs")
        self.says(self.UK, "Here is regulation five A as the corpus stores it", words(N["uk"]["doc_chars"]), "four numbered paragraphs")
        for L, law, n_fixed, n_sent in ((self.UZ, "uz", "four chunks", "three chunks"), (self.UK, "uk", "six chunks", "five chunks")):
            self.says(L, "First, fixed-size", words(N[law]["fixed_n"]), n_fixed)
            self.says(L, "Second, sentence", n_sent)
            self.says(L, "share fifty characters", words(N[law]["overlap"]))
            self.says(L, "Try sizes from one hundred to two hundred", words(len(N[law]["sizes_ok"])) + " of the eleven", words(len(N[law]["sizes_ok_overlap"])) + " of the eleven")

    def test_the_structure_counts(self):
        self.says(self.UZ, "On our corpus the paragraphs", words(N["uz"]["articles"]), words(N["uz"]["paragraphs"]))
        self.says(self.UK, "On our corpus the paragraphs", words(N["uk"]["articles"]), words(N["uk"]["paragraphs"]))
        self.says(self.UZ, "And there is free ground truth", words(N["uz"]["citing_articles"]), words(N["uz"]["articles"]), words(N["uz"]["references"]))
        self.says(self.UK, "And there is free ground truth", words(N["uk"]["citing_articles"]), words(N["uk"]["articles"]), words(N["uk"]["references"]))
        self.says(self.UK, "The links are in the text too", "twenty-three, twenty-one and thirteen")
        self.says(self.UZ, "The link is in the text", "five articles", "four fifteen")

    def test_the_funnel_and_recall(self):
        for L in (self.UZ, self.UK):
            self.says(L, "So we use two stages", words(N["first_stage"]), words(N["project_articles"]), "one hundred forty-seven")
            self.says(L, "Here is the whole funnel", words(N["project_articles"]), "fifty", "five")
            self.says(L, "the gold provision ranks fifty-first" if L is self.UK else "the gold article ranks fifty-first", "fifty-first")
            self.says(L, "Second, order deliberately", "twenty twenty-three", "k around five", "k equal to fifty")
        self.says(self.UK, "Our crude search shows the effect", "nine", "six", "second", "three")
        self.says(self.UZ, "Our crude search shows the effect", "fourteen", "ten", "fifth")
        self.says(self.UK, "Recall from the first part", "two of the three", "regulation two", "fifty")
        self.says(self.UZ, "Recall from the first part", "fourth of five", "fifty")

    def test_the_rrf_lines(self):
        for L, ids in ((self.UZ, ("two fifty-eight", "one eighty-three", "four fifteen", "one eighty-two")), (self.UK, ("six A", "four", "five A", "two"))):
            self.says(L, "Two retrievers rank four candidate", *ids)
        for L in (self.UZ, self.UK):
            self.says(L, "appears once, so it scores one over sixty-one", digits("0.0164"))
            self.says(L, "scores one over sixty-two plus one over sixty-three", digits("0.0320"))
            self.says(L, "scores one over sixty-three plus one over sixty-one", digits("0.0323"))
            self.says(L, "scores one over sixty-four plus one over sixty-two", digits("0.0318"))
            self.says(L, "one first place is worth about half", digits("0.0164"), digits("0.0320"))
            self.says(L, "Two over sixty-one", digits("0.0328"), digits("0.0323"))
            self.says(L, "Why the plus k", "sixty-one", digits("0.0164"), "sixty-three", digits("0.0159"))
            self.says(L, "Reciprocal rank fusion gives each document", "sixty", "two thousand nine")

    def test_the_papers_the_figures_and_the_sprint(self):
        for L in (self.UZ, self.UK):
            self.says(L, "Lewis and colleagues, in twenty twenty,", "twenty twenty")
            self.says(L, "Nogueira and Cho introduced", "twenty nineteen")
            self.says(L, "HyDE, from Gao and colleagues", "twenty twenty-two")
            self.says(L, "Self-RAG, from Asai and colleagues", "twenty twenty-three")
            self.says(L, "Fusion-in-Decoder, from Izacard and Grave", "twenty twenty-one")
            self.says(L, "They report Fusion-in-Decoder", "one hundred passages", "fifty-one point four percent", "forty-four point five percent")
            self.says(L, "Sprint two is scored")
            self.says(L, "Second, order deliberately", "twenty twenty-three")
            self.says(L, "Third, budget the window", "eleven turns", "sixty-two", "five and six-tenths")
        self.assertEqual((N["fid"]["em"], N["fid"]["rag_seq_em"]), (51.4, 44.5))

    def test_the_visuals_notes_name_only_real_or_recording_needed_beats(self):
        notes = re.findall(r"REC R(\d)", NARRATION_UZ)
        self.assertEqual(sorted(set(notes)), ["1", "2", "3", "4", "5", "6"])


class ScreenText(unittest.TestCase):
    """The words on screen are labels (the studio lists them); a $name in a label is data the scene fills.
    LABELS: every Module 7 label Lecture 5 shows (narration/labels.yaml, read off its scenes by screen_labels)."""
    LABELS = SL.shown(5)
    FILES = sorted(HERE.parent.glob("m7_lecture05_s[0-9][0-9].py")) + [HERE.parent / "m7_lecture05_kit.py"]

    @staticmethod
    def used():
        out = set()
        for path in ScreenText.FILES:
            for n in ast.walk(ast.parse(path.read_text())):
                if isinstance(n, ast.Constant) and isinstance(n.value, str) and re.fullmatch(r"m7[a-z0-9]*_[a-z0-9_]+", n.value) and n.value != "m7_lecture05":
                    out.add(n.value)
        return out

    @staticmethod
    def placeholders(text):
        return {m["named"] or m["braced"] for m in string.Template.pattern.finditer(text) if m["named"] or m["braced"]}

    def test_a_label_has_the_same_placeholders_in_every_language(self):
        self.assertTrue(self.LABELS)
        for key, forms in self.LABELS.items():
            sets = {lang: self.placeholders(f if isinstance(f, str) else "\n".join(f)) for lang, f in forms.items()}
            self.assertEqual(len({frozenset(s) for s in sets.values()}), 1, f"{key}: {sets}")

    def test_every_label_the_scenes_show_exists(self):
        self.assertEqual(sorted(k for k in self.used() if k not in SL.BOOK), [])

    def test_every_own_label_is_used(self):
        self.assertEqual(sorted(k for k in SL.own(5) if k not in self.used()), [])

    def test_a_label_holds_no_digit(self):
        """A label is words only; the number comes from the data (instructor's rule). Fixed names keep their number; the cited papers' years."""
        fixed = ("m7l5_title", "m7l5_part_0", "m7l5_part_1", "m7l5_next", "m7l5_ref_lewis", "m7l5_ref_izacard", "m7l5_ref_gao", "m7l5_ref_asai", "m7l5_ref_nogueira")
        for key, forms in self.LABELS.items():
            if key in fixed or "_scr_" in key or re.match(r"^(Sprint|Lecture) \d", forms["en"] if isinstance(forms["en"], str) else forms["en"][0]):   # fixed names keep their number
                continue
            text = forms["en"] if isinstance(forms["en"], str) else " ".join(forms["en"])
            self.assertNotRegex(text, r"\d", key)

    def test_the_label_count(self):
        self.assertGreaterEqual(len(SL.own(5)), 80)
        self.assertLessEqual(len(self.LABELS), 150)                    # every label the lecture shows, its own and the shared ones (instructor: at most 150)


if __name__ == "__main__":
    unittest.main()
