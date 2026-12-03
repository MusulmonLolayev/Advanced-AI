"""Module 7 Lecture 7: every number the video uses, recomputed another way and checked against the slides, the class
agent's two corpora (Labor Code for the Uzbek video, UK laws for the English one) and the narration.

    uv run python -m unittest discover -s m7 -p 'test_l07.py'      (from video/; the experiment takes about 25 s)
"""
import json
import math
import re
import sys
import unittest
from pathlib import Path

import numpy as np

import capture_l07 as C

HERE = Path(__file__).parent
ROOT = HERE.parent.parent
ANN = (ROOT / "agents/lectures/lecture07_ann_algorithms.tex").read_text()
DB = (ROOT / "agents/lectures/lecture07_vector_databases.tex").read_text()
LECTURE6 = (ROOT / "agents/lectures/lecture06_hybrid_retrieval.tex").read_text()
COURSE_MAP = (ROOT / "course-map.md").read_text()
EN = (HERE.parent / "narration/m7_lecture07_en.md").read_text()
BI = (HERE.parent / "narration/m7_lecture07.md").read_text()
N = C.compute()


def flat(tex):
    """The slide's text with TeX number grouping and math marks removed ("$7{,}368$" -> "7368")."""
    return (tex.replace("{,}", "").replace("\\times", "x").replace("$", "").replace("\\,", "").replace("\\%", "%")
            .replace("\\", "").replace("{", "").replace("}", ""))


SLIDES = flat(ANN + DB)
SQ = re.sub(r"\s+", "", SLIDES)                     # the same without any space: "30.2\,MB" and "30.2 MB" are one thing

_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def words(n):
    """A whole number as English words (no 'and'): 4096 -> 'four thousand ninety-six'."""
    if n < 20:
        return _ONES[n]
    if n < 100:
        return _TENS[n // 10] + ("-" + _ONES[n % 10] if n % 10 else "")
    if n < 1000:
        return _ONES[n // 100] + " hundred" + (" " + words(n % 100) if n % 100 else "")
    if n < 1_000_000:
        return words(n // 1000) + " thousand" + (" " + words(n % 1000) if n % 1000 else "")
    return words(n // 1_000_000) + " million" + (" " + words(n % 1_000_000) if n % 1_000_000 else "")


def en_lines(md):
    """{key: text} of the English file: '## Lecture opening' lines are 0.k, then 'N. **text**' by section."""
    out, sec = {}, None
    for row in md.splitlines():
        if row.startswith("## Lecture opening"):
            sec = 0
        m = re.match(r"### Section (\d+)", row)
        if m:
            sec = int(m[1])
        m = re.match(r"(\d+)\. \*\*(.+)\*\*\s*$", row)
        if m and sec is not None:
            out[f"{sec}.{m[1]}"] = m[2]
    return out


def gloss_lines(md):
    """{key: text} of the bilingual file's English gloss (the Labor Code wording)."""
    out, sec, rows = {}, None, md.splitlines()
    for i, row in enumerate(rows):
        if row.startswith("## Lecture opening"):
            sec = 0
        m = re.match(r"### (\d+)-bo", row)
        if m:
            sec = int(m[1])
        m = re.match(r"(\d+)\. \*\*(.+)\*\*\s*$", row)
        if m and sec is not None:
            out[f"{sec}.{m[1]}"] = rows[i + 1].strip().strip("*")
    return out


UK, UZ = en_lines(EN), gloss_lines(BI)


class Words(unittest.TestCase):
    def test_the_converter(self):
        self.assertEqual(words(4096), "four thousand ninety-six")
        self.assertEqual(words(7368), "seven thousand three hundred sixty-eight")
        self.assertEqual(words(54173), "fifty-four thousand one hundred seventy-three")
        self.assertEqual(words(62500), "sixty-two thousand five hundred")


class Files(unittest.TestCase):
    def test_the_json_is_what_the_script_computes(self):
        self.assertEqual(json.loads((HERE / "raw" / "l07_numbers.json").read_text()), N)

    def test_the_fast_part_is_what_the_kit_checks(self):
        self.assertEqual({k: v for k, v in N.items() if k != "exp"}, json.loads(json.dumps(C.compute(full=False))))


class SlideInputs(unittest.TestCase):
    """A slide input in capture_l07.py is the slide's own text."""
    def test_scale_wall(self):
        for s in ("D = 1024", "7368 vectors", "30 ms at 105", "300 ms at 106", "about 2 ms"):
            self.assertIn(re.sub(r"\s+", "", s.replace("105", "10^5").replace("106", "10^6")), SQ, s)
        self.assertEqual((C.D, C.SIZES, C.MS), (1024, [7368, 100000, 1000000], [2, 30, 300]))
        self.assertIn('"10 ms budget"', (ROOT / "agents/scripts/generate_ann_graphics.py").read_text())
        self.assertEqual(C.BUDGET_MS, 10)

    def test_worked_corpus(self):
        for s in ("30.2 MB", "recall = 1.000", "0.3 ms", "1.7 ms", "below roughly 33000 vectors (the 10 ms line above), scan exhaustively"):
            self.assertIn(re.sub(r"\s+", "", s), SQ, s)

    def test_definitions(self):
        self.assertIn("recall@10 = 0.9", SLIDES)
        self.assertIn("nine of the ten correct articles", SLIDES)

    def test_ivf_pq_hnsw_inputs(self):
        for s in ("N = 10^6: 1000 cells of 1000 vectors", "nprobe = 8", "1000 + 8000 = 9000", "about a 110x saving",
                  "64 bytes", "a 64x reduction", "4096 GB down to 64 GB", "1 MiB", "a 64 x 256 table of 64 KB",
                  "M = 16, N = 10^6: log_16(10^6) = 4.98", "62500 nodes on layer", "about 33 links per node",
                  "roughly 132 bytes", "0.13 GB on top of 4.10 GB", "about 3% overhead", "2M links"):
            self.assertIn(re.sub(r"\s+", "", s), SQ, s)

    def test_filtering_and_table(self):
        for s in ("keeps 5% of the corpus", "10 x 0.05 = 0.5", "Over-fetching to 200", "368 vectors", "50 million"):
            self.assertIn(s, SLIDES, s)
        self.assertEqual([(r["low"], r["high"]) for r in N["table"][:2]], [(0, 33_000), (33_000, 10**7)])
        self.assertIn("$< 33{,}000$ & exact scan", flat(DB).replace("$", "$") if False else DB)
        self.assertIn("$33{,}000$--$10^7$ & HNSW", DB)

    def test_capstone(self):
        for s in ("971000 words", "48550 vectors", "54173 rows", "7.4x", "Sprint 2"):
            self.assertIn(s, SLIDES, s)
        self.assertIn("7,368 articles", COURSE_MAP)
        self.assertIn("971k words", COURSE_MAP)
        self.assertIn("54,173 article rows", COURSE_MAP)

    def test_lecture_6_ends_with_this_lectures_promise(self):
        tail = flat(LECTURE6[LECTURE6.rindex("Next lecture"):])
        for s in ("search a million of them in milliseconds", "HNSW, IVF and product quantization"):
            self.assertIn(s, tail)


class ScaleWall(unittest.TestCase):
    def test_per_vector_cost_is_constant(self):
        # the three measurements are one line through the origin: 0.27, 0.30, 0.30 microseconds per vector
        self.assertEqual(N["us_per_vector"], [round(ms * 1000 / n, 3) for ms, n in zip(C.MS, C.SIZES)])
        self.assertTrue(all(0.25 < u < 0.31 for u in N["us_per_vector"]))
        self.assertEqual(N["rate_us"], 0.3)

    def test_budget_crossing(self):
        # 10 ms at 0.3 us per vector: 33,333 vectors, "about thirty-three thousand"
        self.assertAlmostEqual(10_000 / 0.3, 33_333.3, 1)
        self.assertEqual(N["budget_n"], 33_000)
        self.assertEqual(words(int(N["budget_n"])), "thirty-three thousand")
        self.assertGreater(N["ms"][1], N["budget_ms"])                       # the 100,000 rule of thumb is a 30 ms limit

    def test_the_ratio_of_the_two_largest(self):
        self.assertEqual((N["wall_ratio"], N["time_ratio"]), (10, 10))
        self.assertEqual(N["flops_per_query"], [n * 1024 for n in (7368, 100000, 1000000)])


class OurCorpus(unittest.TestCase):
    def test_project_corpus_bytes(self):
        self.assertEqual(N["project_bytes"], 7368 * 1024 * 4)
        self.assertEqual(N["project_bytes"], 30_179_328)
        self.assertEqual(N["project_mb"], 30.2)
        self.assertEqual(N["saved_ms"], round(2 - 0.3, 1))
        self.assertEqual(N["headroom_project"], round(33_000 / 7368, 1))   # 4.48
        self.assertEqual(N["headroom_project"], 4.5)

    def test_the_two_corpora_have_the_slides_five_percent_neighbours(self):
        # (not a slide number: the class agent's own sizes, both laws)
        import corpus
        import corpus_uk
        self.assertEqual((len(corpus.ARTICLES), len(corpus_uk.ARTICLES)), (581, 118))
        self.assertEqual((N["agent"]["uz"]["articles"], N["agent"]["uk"]["articles"]), (581, 118))


class TheClassAgentsCorpora(unittest.TestCase):
    """The Uzbek video's corpus (Labor Code) and the English video's (the two UK laws), recounted from the raw records."""
    @classmethod
    def setUpClass(cls):
        d = ROOT / "agents/class_agent/data"
        cls.uz = [json.loads(l) for l in (d / "mehnat_kodeksi.jsonl").read_text(encoding="utf-8").splitlines()]
        cls.uk = [json.loads(l) for l in (d / "uk_working_time.jsonl").read_text(encoding="utf-8").splitlines()]

    def test_sizes_and_bytes(self):
        self.assertEqual((len(self.uz), len(self.uk)), (581, 118))
        self.assertEqual(N["agent"]["uz"]["bytes"], 581 * 4096)
        self.assertEqual(N["agent"]["uk"]["bytes"], 118 * 4096)
        self.assertEqual((N["agent"]["uz"]["megabytes"], N["agent"]["uk"]["megabytes"]), (2.4, 0.5))
        self.assertEqual(round(581 * 4096 / 1e6, 2), 2.38)
        self.assertEqual(round(118 * 4096 / 1e6, 2), 0.48)              # "about half a megabyte"

    def test_headroom_below_the_rule_of_thumb(self):
        self.assertEqual((N["agent"]["uz"]["headroom"], N["agent"]["uk"]["headroom"]), (57, 280))
        self.assertEqual(round(33_000 / 581, 1), 56.8)                  # said as "about fifty-seven"
        self.assertEqual(round(33_000 / 118, 1), 279.7)                 # said as "about two hundred eighty"

    def test_where_the_week_provision_sits(self):
        # Article 182 is the 182nd record (index position 181 counting from zero); WTR 4 the 4th (position 3)
        self.assertEqual([r["article_id"] for r in self.uz].index("182"), 181)
        self.assertEqual(self.uz[181]["seq"], 182)
        self.assertEqual([r["article_id"] for r in self.uk].index("WTR 4"), 3)
        self.assertEqual(self.uk[3]["title"], "Maximum weekly working time")
        self.assertEqual((N["agent"]["uz"]["week_position"], N["agent"]["uk"]["week_position"]), (181, 3))

    def test_the_labor_code_chapter_of_article_182(self):
        chap = self.uz[181]["chapter"]
        self.assertEqual(chap, "13-bob. Ish vaqti")
        n = sum(r["chapter"] == chap for r in self.uz)
        self.assertEqual(n, 20)
        self.assertEqual(N["agent"]["uz"]["group_count"], 20)
        self.assertEqual(round(n / 581, 4), 0.0344)                      # "about three percent"
        self.assertAlmostEqual(10 * n / 581, 0.344, 3)                   # "about a third of a result"
        self.assertEqual(round(10 / (n / 581)), 290)                     # "about two hundred ninety" (290.5)
        self.assertEqual(N["agent"]["uz"]["overfetch_for_ten"], 290)
        self.assertEqual({r["code"] for r in self.uz}, {"mehnat_kodeksi"})   # "search only the Labor Code" keeps everything

    def test_the_uk_part_and_law_of_wtr_4(self):
        part = self.uk[3]["part"]
        self.assertTrue(part.startswith("PART II"))
        n = sum(r["part"] == part for r in self.uk)
        self.assertEqual(n, 26)                                          # "twenty-six of the one hundred eighteen"
        self.assertEqual(round(n / 118, 4), 0.2203)                      # "about twenty-two percent"
        self.assertAlmostEqual(10 * n / 118, 2.2, 1)                     # "about two results"
        self.assertEqual(round(10 / (n / 118)), 45)                      # "about forty-five"
        wtr = sum(r["code"] == "WTR" for r in self.uk)
        self.assertEqual((wtr, sum(r["code"] == "NMWA" for r in self.uk)), (64, 54))
        self.assertEqual(round(wtr / 118, 4), 0.5424)                    # "about fifty-four percent"
        self.assertEqual({k: N["agent"]["uk"][k] for k in ("group_count", "law_count", "overfetch_for_ten")},
                         {"group_count": 26, "law_count": 64, "overfetch_for_ten": 45})


class Definitions(unittest.TestCase):
    def test_recall_example(self):
        self.assertEqual(N["found_of_k"], 9)
        self.assertEqual(N["found_of_k"] / N["k"], N["recall_example"])


class IVF(unittest.TestCase):
    def test_cells_and_cost(self):
        nlist = int(math.sqrt(10**6))
        self.assertEqual((N["ivf"]["nlist"], N["ivf"]["per_cell"]), (1000, 1000))
        self.assertEqual(N["ivf"]["nlist"], nlist)
        self.assertEqual(N["ivf"]["cost"], 1000 + 8 * 1000)
        self.assertEqual(N["ivf"]["cost"], 9000)
        self.assertAlmostEqual(10**6 / 9000, 111.11, 2)                 # "about 110x" on the slide, "one hundred eleven" in the pause answer
        self.assertEqual(N["ivf"]["saving_rounded"], 110)

    def test_the_pause(self):
        self.assertEqual(N["ivf"]["cost_pause"], 1000 + 16 * 1000)
        self.assertEqual(N["ivf"]["cost_pause"], 17_000)
        self.assertEqual(round(10**6 / 17_000, 1), 58.8)
        self.assertEqual(N["ivf"]["saving_pause"], 59)
        self.assertEqual(words(17_000), "seventeen thousand")


class PQ(unittest.TestCase):
    def test_memory(self):
        pq = N["pq"]
        self.assertEqual(1024 // 64, pq["sub_dims"])
        self.assertEqual((pq["bytes_full"], pq["bytes_code"], pq["reduction"]), (4096, 64, 64))
        self.assertEqual((pq["gb_full"], pq["gb_code"]), (4096, 64))
        self.assertEqual(10**9 * 4096 / 10**9, 4096)                     # gigabytes (decimal)
        self.assertEqual(256, 2 ** 8)                                    # one byte names a centroid

    def test_codebooks_and_table(self):
        pq = N["pq"]
        self.assertEqual(pq["codebook_bytes"], 64 * 256 * 16 * 4)
        self.assertEqual(pq["codebook_bytes"], 2 ** 20)                  # one mebibyte
        self.assertEqual(pq["table_entries"], 64 * 256)
        self.assertEqual(pq["table_bytes"], 64 * 256 * 4)
        self.assertEqual(pq["table_bytes"], 2 ** 16)                     # "sixty-four kilobytes"
        self.assertEqual(pq["lookups"], 64)


class Experiment(unittest.TestCase):
    """The slide's recall experiment, rerun in numpy (own seed, own k-means). Tolerances: 0.02 on the points that are
    reproduced; the slide now states these values (SlideAgrees)."""
    def setUp(self):
        self.ivf = {r["nprobe"]: r for r in N["exp"]["ivf"]}
        self.pq = {r["shortlist"]: r for r in N["exp"]["pq"]}

    def test_setup_is_the_slides(self):
        self.assertEqual(N["exp"]["setup"], {"n": 20000, "queries": 300, "k": 10, "nlist": 141, "m_sub": 16})
        self.assertIn("20000 synthetic clustered vectors, 300 queries", SLIDES)
        self.assertEqual(N["exp"]["compression"], 32)                    # 128 x 4 bytes / 16 bytes
        self.assertEqual(141, round(math.sqrt(20000)))                   # nlist ~ sqrt(N)

    def test_ivf_points(self):
        self.assertAlmostEqual(self.ivf[16]["recall"], 0.94, delta=0.02)
        self.assertAlmostEqual(self.ivf[16]["scanned"], 0.11, delta=0.01)

    def test_ivf_is_monotone_and_exhaustive_at_the_end(self):
        rs = [r["recall"] for r in N["exp"]["ivf"]]
        sc = [r["scanned"] for r in N["exp"]["ivf"]]
        self.assertEqual(rs, sorted(rs))
        self.assertEqual(sc, sorted(sc))
        self.assertGreater(self.ivf[64]["recall"], 0.99)

    def test_pq_alone_recovers_about_a_quarter(self):
        self.assertAlmostEqual(self.pq[10]["recall"], 0.25, delta=0.04)

    def test_pq_with_two_and_a_half_percent_reranked(self):
        self.assertEqual(self.pq[500]["reranked"], 0.025)
        self.assertEqual(500 / 20000, 0.025)
        self.assertAlmostEqual(self.pq[500]["recall"], 0.94, delta=0.02)

    def test_a_shortlist_of_ten_is_a_shortlist_of_ten_percent_of_one_thousandth(self):
        self.assertEqual(self.pq[10]["reranked"], round(10 / 20000, 4))


class SlideAgrees(unittest.TestCase):
    """The slide text, the slide's figure (same code: agents/scripts/generate_ann_graphics.py imports capture_l07.experiment) and
    the video give the same recomputed values."""
    def setUp(self):
        self.ivf = {r["nprobe"]: r for r in N["exp"]["ivf"]}
        self.pq = {r["shortlist"]: r for r in N["exp"]["pq"]}

    def test_nprobe_1_and_16_in_the_slide_text(self):
        a, b = self.ivf[1], self.ivf[16]
        self.assertEqual((a["scanned"], a["recall"]), (0.0064, 0.248))
        self.assertIn(f"scans {100 * a['scanned']:.1f}% of the corpus and recovers only {100 * a['recall']:.0f}%", SLIDES)
        self.assertIn(f"scans {100 * b['scanned']:.0f}% and recovers {100 * b['recall']:.0f}%", SLIDES)

    def test_pq_in_the_slide_text(self):
        self.assertIn("recovers about a quarter", SLIDES)
        self.assertAlmostEqual(self.pq[10]["recall"], 0.25, delta=0.03)
        self.assertEqual(self.pq[500]["reranked"], 0.025)
        self.assertIn(f"Re-ranking {100 * self.pq[500]['reranked']:.1f}% of the corpus exactly recovers {100 * self.pq[500]['recall']:.0f}%", SLIDES)
        self.assertIn("exact vectors stay stored, on slower storage", SLIDES)

    def test_the_figure_script_draws_from_the_same_experiment(self):
        script = (ROOT / "agents/scripts/generate_ann_graphics.py").read_text()
        self.assertIn("capture_l07.py", script)
        self.assertIn("_cap.experiment()", script)
        self.assertNotIn("KMeans", script)


class OneThreshold(unittest.TestCase):
    """The 10 ms line and the rule of thumb are one threshold: 10 ms / 0.3 microsecond per vector = about 33,000 vectors."""
    def test_the_arithmetic_and_the_slides(self):
        self.assertEqual(N["scan_limit"], 33_000)
        self.assertEqual(round(N["budget_ms"] * 1000 / N["rate_us"], -3), 33_000)
        self.assertEqual(round(N["rate_us"] * 33_000 / 1000), 10)                  # a 33,000-vector scan takes 10 ms
        self.assertIn("10msbudgetlineiscrossedwhere10mathrmmsdiv0.3mumathrmsapprox33000vectors", SQ)
        self.assertNotIn("10^5 vectors, scan", SLIDES)
        self.assertNotIn("below roughly 10^5", SLIDES)
        self.assertNotIn("Below 10^5", SLIDES)

    def test_sprint_2_sizes_cross_the_line(self):
        self.assertEqual((N["sentences"], N["sentences_ms"], N["lex_uz_ms"]), (48_550, 15, 16))
        self.assertAlmostEqual(48_550 * 0.3 / 1000, 14.565, 3)
        self.assertAlmostEqual(54_173 * 0.3 / 1000, 16.252, 3)
        self.assertGreater(48_550, N["scan_limit"])
        self.assertGreater(54_173, N["scan_limit"])
        for s in ("about 48{,}550 vectors", "about 15", "an estimate from the measured rate", "about 16", "by the same estimate"):
            self.assertIn(s.replace("{,}", ""), SLIDES.replace("\\,", "").replace("ms", "ms"), s)

    def test_the_filter_discussion_is_in_part_1(self):
        self.assertIn("Where Part~1 earns its place in the capstone: the \\emph{filter} discussion", DB)
        self.assertIn("Why Metadata Filtering Is Harder Than It Looks", DB)
        self.assertNotIn("Metadata Filtering", ANN)

    def test_ten_times_larger_costs_ten_times_more(self):
        self.assertIn("a corpus 10x larger costs 10x more", SLIDES)
        self.assertEqual((N["wall_ratio"], N["time_ratio"]), (10, 10))


class HNSW(unittest.TestCase):
    def test_geometric_layers(self):
        h = N["hnsw"]
        mL = 1 / math.log(16)
        self.assertAlmostEqual(h["mL"], mL, 4)
        # P(l >= j) = P(U <= e^(-j/mL)) = e^(-j/mL) = 16^(-j), for m_L = 1 / ln 16
        for j in range(5):
            self.assertAlmostEqual(math.exp(-j / mL), 16.0 ** (-j), 12)
        self.assertEqual(h["sizes"], [10**6 // 16 ** j for j in range(5)])
        self.assertEqual(h["layer1"], 62_500)
        self.assertEqual(h["sizes"][2:], [3906, 244, 15])

    def test_the_number_of_layers(self):
        self.assertAlmostEqual(math.log(10**6) / math.log(16), 4.983, 3)
        self.assertEqual(N["hnsw"]["layers_exact"], 4.98)

    def test_simulated_layers(self):
        sim = N["hnsw"]["simulated"]
        self.assertEqual(sim[0], 10**6)                                  # every node is on layer 0
        for j in (1, 2, 3):
            self.assertAlmostEqual(sim[j] / 16 ** -j / 1e6, 1.0, delta=0.1 if j < 3 else 0.35)
        ratios = [sim[j] / sim[j + 1] for j in range(3)]
        self.assertTrue(all(10 < r < 24 for r in ratios), ratios)        # "falls by a factor of about sixteen"
        # independent draw: a different generator and seed gives the same pyramid within noise
        u = np.random.default_rng(99).random(10**6)
        lv = np.floor(-np.log(1 - u) / math.log(16))
        self.assertAlmostEqual((lv >= 1).sum() / 62_500, 1.0, delta=0.05)

    def test_memory(self):
        h = N["hnsw"]
        self.assertAlmostEqual(32 + 16 / 15, 33.0667, 3)
        self.assertEqual(h["links_per_node"], 33.07)
        self.assertEqual(h["bytes_per_node"], 132)                       # 33.07 x 4 = 132.3
        self.assertEqual(h["graph_gb"], 0.13)
        self.assertEqual(h["vectors_gb"], 4.1)
        self.assertEqual(h["overhead_pct"], 3)
        self.assertAlmostEqual(0.132 / 4.096, 0.0322, 4)

    def test_references(self):
        h = N["hnsw"]
        self.assertEqual((h["malkov_year"], h["faiss_year"], h["guo_year"]), (2018, 2019, 2020))
        for s in ("Malkov \\& Yashunin (2018)", "Johnson, Douze \\& J\\'egou (2019)", "Guo, Sun, Lindgren, Geng, Simcha, Chern \\& Kumar (2020)"):
            self.assertIn(s, DB, s)


class Filtering(unittest.TestCase):
    def test_post_filter(self):
        f = N["filter"]
        self.assertEqual((f["survivors"], f["overfetched_survivors"]), (0.5, 10.0))
        self.assertEqual(round(10 * 0.05, 2), 0.5)
        self.assertEqual(200 * 0.05, 10)
        self.assertEqual(f["narrow_overfetched"], 2.0)                   # a narrower code (1 %): the 200 trick gives two

    def test_pre_filter(self):
        f = N["filter"]
        self.assertEqual(f["project_matching"], 368)
        self.assertAlmostEqual(7368 * 0.05, 368.4, 1)
        self.assertEqual(f["billion_matching"], 50_000_000)
        self.assertEqual(words(368), "three hundred sixty-eight")

    def test_the_pause(self):
        f = N["filter"]
        self.assertAlmostEqual(f["pause_survivors"], 0.1)
        self.assertEqual(f["pause_overfetch"], 1000)


class TableAndSprint(unittest.TestCase):
    def test_the_table(self):
        self.assertEqual([r["index"] for r in N["table"]], ["exact scan", "HNSW", "IVFPQ", "IVFPQ, sharded"])
        self.assertEqual([(r["low"], r["high"]) for r in N["table"]], [(0, 33_000), (33_000, 10**7), (10**7, 10**8), (10**8, None)])
        for s in ("exact scan", "HNSW", "IVFPQ, sharded"):
            self.assertIn(s, DB)

    def test_the_pause_corpora(self):
        self.assertEqual([(r["n"], r["index"]) for r in N["pause_corpora"]],
                         [(20_000, "exact scan"), (2_000_000, "HNSW"), (200_000_000, "IVFPQ, sharded")])

    def test_sprint_2(self):
        self.assertEqual(N["sentences"], 48_550)                         # 971,000 / 20 = 48,550, above the 33,000 line
        self.assertEqual(round(971_000 / 20, -3), 49_000)
        self.assertGreater(N["sentences"], N["scan_limit"])
        self.assertEqual(N["lex_uz_ratio"], 7.4)
        self.assertAlmostEqual(54_173 / 7_368, 7.352, 3)
        self.assertEqual(N["sprint"], 2)


class Narration(unittest.TestCase):
    """The numbers the narration speaks, asserted against the tested ones (the English file is the UK video's; the
    bilingual file's gloss is the Uzbek video's)."""
    def has(self, key, *phrases, src=None):
        text = (src or UK)[key].lower()
        for p in phrases:
            self.assertIn(p.lower(), text, f"line {key}: {p!r}")

    def test_structure(self):
        for src in (UK, UZ):
            self.assertEqual(len(src), 114)
            self.assertIn("0.0", src)
            self.assertIn("18.113", src)
        self.assertEqual(set(UK), set(UZ))
        self.assertEqual(len(re.findall(r"^### ", EN, re.M)), 18)

    def test_both_files_say_the_same_unless_they_name_the_corpus(self):
        differ = sorted(k for k in UK if UK[k] != UZ[k])
        self.assertEqual(differ, sorted(["1.2", "11.66", "11.67", "13.77", "13.84", "13.85", "18.110", "2.14", "2.13", "2.9", "3.15"]))
        for k in differ:
            self.assertNotIn("Labor Code", UK[k].replace("search only the Labor Code", ""), k)

    def test_the_english_video_never_names_the_uzbek_corpus(self):
        for k, t in UK.items():
            for bad in ("Labor Code", "Article 182", "581", "Mehnat", "Uzbek"):
                self.assertNotIn(bad, t, f"{k}: {bad}")

    def test_scale_wall(self):
        self.has("1.4", words(7368), "two milliseconds", "thirty milliseconds", "three hundred milliseconds", words(1024))
        self.has("1.6", words(int(N["budget_n"])), "ten milliseconds", "three tenths of a microsecond")

    def test_our_corpus(self):
        self.has("2.8", "thirty point two megabytes", words(7368), words(1024))
        self.has("2.9", "one hundred eighteen provisions", "about half a megabyte")
        self.has("2.9", "five hundred eighty-one articles", "two point four megabytes", src=UZ)
        self.has("2.10", "two milliseconds", "recall exactly one")
        self.has("2.11", "three tenths of a millisecond", "one point seven milliseconds")
        self.has("2.12", "thirty-three thousand")
        self.has("2.14", words(N["agent"]["uk"]["headroom"]), "four and a half", words(N["scan_limit"]))
        self.has("2.14", words(N["agent"]["uz"]["headroom"]), "four and a half", words(N["scan_limit"]), src=UZ)

    def test_exact_and_approximate(self):
        self.has("3.17", "nought point nine", "nine of the ten")

    def test_ivf(self):
        self.has("4.22", "one thousand cells of one thousand")
        self.has("4.23", "nine thousand", "one hundred ten times")
        self.has("4.26", words(N["ivf"]["cost_pause"]), words(N["ivf"]["saving_pause"]), "one hundred eleven")

    def test_pq(self):
        self.has("5.28", "sixty-four", "sixteen")
        self.has("5.29", "two hundred fifty-six")
        self.has("5.30", words(4096), "sixty-four times smaller", words(4096) + " gigabytes")
        self.has("5.31", "one mebibyte")
        self.has("5.32", "sixty-four kilobytes", "two hundred fifty-six")

    def test_experiment(self):
        self.has("6.34", "twenty thousand", "three hundred queries")
        self.has("6.35", "nought point six percent", "twenty-five percent", "eleven percent", "ninety-four percent")
        self.has("6.36", "thirty-two times", "a quarter")
        self.has("6.37", "two and a half percent", "ninety-five percent", "thirty-second")
        self.has("6.39", "twenty nineteen")

    def test_hnsw(self):
        self.has("8.49", "four point nine eight", words(62_500), "sixteen", "million")
        self.has("8.51", "twenty eighteen")
        self.has("9.52", "thirty-three", "one hundred thirty-two")
        self.has("9.53", "four point one gigabytes", "three percent", "one thousand twenty-four")
        self.has("9.57", "twenty twenty")

    def test_filtering(self):
        self.has("13.80", "five percent", "half a result")
        self.has("13.81", "two hundred")
        self.has("13.82", words(368), words(7368), "fifty million")
        self.has("13.84", "twenty-six", "one hundred eighteen", "twenty-two percent", "sixty-four", "fifty-four percent")
        self.has("13.84", "twenty of the five hundred eighty-one", "three percent", src=UZ)
        self.has("13.85", "two results", "forty-five")
        self.has("13.85", "third of a result", "two hundred ninety", src=UZ)
        self.has("13.86", "one percent")
        self.has("13.87", "a tenth of a result", "a thousand")

    def test_placement_and_choice(self):
        self.has("11.66", "regulation four", "index position three")
        self.has("11.66", "index position one hundred eighty-one", "article 182", src=UZ)
        self.has("17.105", "twenty thousand", "two million", "two hundred million")
        self.has("17.106", "exact scan", "hnsw", "ivfpq, sharded")

    def test_sprint(self):
        self.has("18.107", "sprint two")
        self.has("18.109", "nine hundred seventy-one thousand", "forty-eight thousand five hundred fifty", "fifteen milliseconds", "ten-millisecond line")
        self.has("18.110", "sixteen milliseconds")
        self.has("18.110", words(54173), "seven point four")


if __name__ == "__main__":
    unittest.main()
