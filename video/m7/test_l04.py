"""Module 7 Lecture 4: every number the video uses, recomputed another way and checked against the slides, Lecture 1's
numbers, the class agent's corpus and recording, and the narration.

    uv run python -m unittest discover -s m7 -p 'test_l04.py'      (from video/)
"""
import ast
import itertools
import json
import os
import re
import string
import sys
import unittest
from pathlib import Path

import yaml

import capture_l01 as L1
import capture_l04 as C
import screen_labels as SL
import scene_pieces as SP                 # screen_labels puts video/ on sys.path

HERE = Path(__file__).parent
ROOT = HERE.parent.parent
ORCH = (ROOT / "agents/lectures/lecture04_orchestration.tex").read_text()
FRAMEWORKS = (ROOT / "agents/lectures/lecture04_frameworks_recovery.tex").read_text()
COURSE_MAP = (ROOT / "course-map.md").read_text()
NARRATION = (HERE.parent / "narration/m7_lecture04.md").read_text()
NARRATION_EN = (HERE.parent / "narration/m7_lecture04_en.md").read_text()      # the English video, on UK law
N = C.compute()


def flat(tex):
    """The slide's text with TeX number grouping and math marks removed ("$47{,}400$" -> "47400")."""
    return tex.replace("{,}", "").replace("\\times", " times").replace("$", "").replace("\\,", "").replace("\\", "")


SLIDES = flat(ORCH + FRAMEWORKS)

_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def words(n):
    """A whole number as English words (American, no 'and'): 47400 -> 'forty-seven thousand four hundred'."""
    if n < 20:
        return _ONES[n]
    if n < 100:
        return _TENS[n // 10] + ("-" + _ONES[n % 10] if n % 10 else "")
    if n < 1000:
        return _ONES[n // 100] + " hundred" + (" " + words(n % 100) if n % 100 else "")
    return words(n // 1000) + " thousand" + (" " + words(n % 1000) if n % 1000 else "")


def hundreds(n):
    """The other way to say 1,100-9,999 that end in hundreds: 1200 -> 'twelve hundred', 7800 -> 'seventy-eight hundred'."""
    return words(n // 100) + " hundred" + (" " + words(n % 100) if n % 100 else "")


def digits(p):
    """0.945 -> 'zero point nine four five'."""
    return " ".join(_ONES[int(ch)] if ch != "." else "point" for ch in str(p)).replace("zero point", "zero point").replace(" point ", " point ")


class Words(unittest.TestCase):
    def test_the_converter(self):
        self.assertEqual(words(47400), "forty-seven thousand four hundred")
        self.assertEqual(words(14400), "fourteen thousand four hundred")
        self.assertEqual(words(23400), "twenty-three thousand four hundred")
        self.assertEqual(words(21300), "twenty-one thousand three hundred")
        self.assertEqual(hundreds(7800), "seventy-eight hundred")
        self.assertEqual(hundreds(9600), "ninety-six hundred")
        self.assertEqual(hundreds(2700), "twenty-seven hundred")
        self.assertEqual(digits(0.769), "zero point seven six nine")
        self.assertEqual(digits(0.912), "zero point nine one two")


class Files(unittest.TestCase):
    def test_the_json_is_what_the_script_computes(self):
        self.assertEqual(json.loads((HERE / "raw" / "l04_numbers.json").read_text()), N)


class Inputs(unittest.TestCase):
    """The slides' inputs and Lecture 1's numbers (reused, never retyped)."""
    def test_the_slide_inputs(self):
        s = SLIDES
        self.assertIn("a $12$-step single agent".replace("$", ""), s)
        self.assertIn("orchestrator plus three subagents of 4 steps each", s)
        self.assertIn("S=1200, a=500", s)
        self.assertIn("larger, 800", s)
        self.assertIn("500-query evaluation", s)
        self.assertIn("Three questions before adding an agent", s)
        self.assertIn("retry, le 2", s)                                             # the diagram's "retry, $\le 2$"
        self.assertEqual((N["single_steps"], N["subagents"], N["sub_steps"], N["orch_turns"], N["orch_step"]), (12, 3, 4, 4, 800))
        self.assertEqual((N["eval_queries"], N["retry_limit"], N["questions_before_adding"]), (500, 2, 3))
        self.assertEqual((N["fixed_part"], N["step"]), (L1.S, L1.A))
        l1 = json.loads((HERE / "raw/l01_numbers.json").read_text())
        self.assertEqual(N["fixed_part"], l1["turn_1"])
        self.assertIn("forty retrieved snippets", SLIDES)
        self.assertEqual(N["snippets"], 40)
        self.assertIn("Sprint 3", SLIDES)
        self.assertIn("Sprint 4", SLIDES)
        self.assertEqual((N["sprint_verifier"], N["sprint_harness"]), (3, 4))

    def test_prices(self):
        self.assertEqual((N["cents_new"], N["cents_cached"]), (15.0, 0.3))
        self.assertEqual((L1.PRICE_IN, L1.PRICE_CACHED), (0.15, 0.003))
        self.assertEqual(N["price_ratio"], 50)
        self.assertIn("0.003 rather than", SLIDES)                                  # the slide's cached rate
        self.assertIn("0.15 per million", SLIDES)


class TokenBills(unittest.TestCase):
    """Sections 7-8."""
    def test_the_single_agent_bill(self):
        self.assertEqual(N["single_fixed_total"], 14400)                               # 12 x 1,200
        self.assertEqual(N["single_triangle"], 33000)                                  # 500 x 66
        self.assertEqual(12 * 11 // 2, 66)
        self.assertEqual(N["single_bill"], N["single_fixed_total"] + N["single_triangle"])
        self.assertEqual(N["single_bill"], sum(1200 + 500 * (t - 1) for t in range(1, 13)))   # turn by turn
        self.assertEqual(N["single_bill"], 12 * 1200 + 500 * 12 * 11 // 2)             # the formula nS + a n(n-1)/2
        self.assertEqual(N["single_bill"], 47400)
        self.assertIn("47400", SLIDES)                                                 # the slide's value
        self.assertIn("nS + a\\,\\frac{n(n-1)}{2}".replace("\\,", "").replace("\\", ""), SLIDES)

    def test_the_split_bill(self):
        self.assertEqual((N["sub_fixed_total"], N["sub_triangle"], N["sub_bill"]), (4800, 3000, 7800))
        self.assertEqual(N["sub_bill"], 1200 + 1700 + 2200 + 2700)                      # the four prompts of a subagent
        self.assertEqual(N["subs_bill"], 23400)
        self.assertEqual(N["orch_bill"], 1200 + 2000 + 2800 + 3600)                     # four turns at a step of 800
        self.assertEqual(N["orch_bill"], 9600)
        self.assertEqual(N["split_bill"], 3 * 7800 + 9600)
        self.assertEqual(N["split_bill"], 33000)
        self.assertIn("33000", SLIDES)                                                 # the slide's value

    def test_the_split_is_the_only_reading(self):
        """The slide gives the total (33,000) and the cache split (11,700 / 21,300) only. Of all the orchestrator shapes (1-12 turns,
        a step of 100-2,000 tokens) with three subagents of four steps at 500, exactly one reproduces both."""
        hits = []
        for turns, step in itertools.product(range(1, 13), range(100, 2001, 100)):
            sends = [1200 + (t - 1) * step for t in range(1, turns + 1)]
            bill = 3 * sum(1200 + (t - 1) * 500 for t in range(1, 5)) + sum(sends)
            full = 3 * (1200 + 3 * 500) + sends[0] + (turns - 1) * step
            if bill == 33000 and full == 11700:
                hits.append((turns, step))
        self.assertEqual(hits, [(4, 800)])

    def test_thirty_percent(self):
        self.assertAlmostEqual(1 - 33000 / 47400, 0.3038, places=3)
        self.assertEqual(N["saving_percent"], 30)
        self.assertIn("30% fewer tokens", SLIDES)

    def test_the_cache_split(self):
        """Token by token: a turn's prompt is the previous prompt plus its new step; the shared bytes are cache hits."""
        def split(turns, step):
            full = cached = 0
            prev = []
            for t in range(1, turns + 1):
                prompt = [0] * 1200 + [1] * ((t - 1) * step)
                shared = len(prev)                                                     # the previous prompt, byte for byte
                cached += shared
                full += len(prompt) - shared
                prev = prompt
            return full, cached
        self.assertEqual(split(12, 500), (6700, 40700))
        self.assertEqual((N["single_full"], N["single_cached"]), (6700, 40700))
        self.assertEqual(split(4, 500), (2700, 5100))
        self.assertEqual(N["sub_full"], 2700)
        self.assertEqual(N["subs_full"], 8100)
        self.assertEqual(split(4, 800), (3600, 6000))
        self.assertEqual(N["orch_full"], 3600)
        self.assertEqual((N["split_full"], N["split_cached"]), (8100 + 3600, 15300 + 6000))
        self.assertEqual((N["split_full"], N["split_cached"]), (11700, 21300))
        self.assertEqual(N["split_full"] + N["split_cached"], N["split_bill"])
        for v in ("6700", "40700", "11700", "21300"):
            self.assertIn(v, SLIDES)                                                   # the slide's table

    def test_costs(self):
        single = 6700 * 0.15 / 1e6 + 40700 * 0.003 / 1e6
        split = 11700 * 0.15 / 1e6 + 21300 * 0.003 / 1e6
        self.assertAlmostEqual(single, 0.0011271, places=7)
        self.assertAlmostEqual(split, 0.0018189, places=7)
        self.assertEqual((N["single_cost"], N["split_cost"]), (0.00113, 0.00182))
        self.assertIn("0.00113", SLIDES)
        self.assertIn("0.00182", SLIDES)
        self.assertEqual((N["single_cents"], N["split_cents"]), (0.11, 0.18))           # "eleven / eighteen hundredths of a cent"
        self.assertEqual((N["single_eval"], N["split_eval"]), (0.56, 0.91))
        self.assertEqual((round(500 * single, 2), round(500 * split, 2)), (0.56, 0.91))
        self.assertIn("0.56", SLIDES)
        self.assertIn("0.91", SLIDES)
        self.assertEqual(N["bill_ratio"], 1.6)
        self.assertEqual(round(split / single, 1), 1.6)
        self.assertEqual(round(0.00182 / 0.00113, 1), 1.6)
        self.assertIn("1.6 times the bill", SLIDES)
        self.assertGreater(N["split_cost"], N["single_cost"])                           # fewer tokens, a higher bill
        self.assertLess(N["split_bill"], N["single_bill"])


class Reliability(unittest.TestCase):
    """Sections 9-10 and 16."""
    def test_reliability(self):
        self.assertEqual(N["split_steps"], 12 + 4)
        self.assertEqual((N["rel_single"], N["rel_split"]), (round(0.95 * 0.95 * 0.95 * 0.95 * 0.95 * 0.95 * 0.95 * 0.95 * 0.95 * 0.95 * 0.95 * 0.95, 2), round(0.95 ** 16, 2)))
        self.assertEqual((N["rel_single"], N["rel_split"]), (0.54, 0.44))
        self.assertRegex(SLIDES, r"0\.95\^\{12\} = 0\.54 longrightarrow 0\.95\^\{16\} = 0\.44")
        self.assertLess(N["rel_split"], N["rel_single"])

    def test_the_verifier_gain(self):
        self.assertRegex(SLIDES, r"0\.80 ;longrightarrow; 0\.80 \+ 0\.20\s+times 0\.90\s+times 0\.80 = mathbf\{0\.94\}")
        self.assertAlmostEqual(0.80 + 0.20 * 0.90 * 0.80, 0.944)
        self.assertEqual(N["with_verifier"], 0.94)
        # the same number as a tree: right at once, or wrong and caught and the retry right
        self.assertAlmostEqual(0.80 + (1 - 0.80) * 0.90 * 0.80, 0.80 + 0.144)

    def test_the_weaker_verifier(self):
        self.assertAlmostEqual(0.80 + 0.20 * 0.70 * 0.80, 0.912)
        self.assertEqual(N["with_weaker_verifier_exact"], 0.912)
        self.assertEqual(N["with_weaker_verifier"], 0.91)
        self.assertLess(0.80, N["with_weaker_verifier"])
        self.assertLess(N["with_weaker_verifier"], N["with_verifier"])                  # between the two bars

    def test_the_paper_numbers_are_the_slides(self):
        self.assertIn("Dylan et al.\\ (2026)".replace("\\", ""), SLIDES)
        self.assertIn("0.769 against 0.754, p = 0.80, for 1.8 times the calls", SLIDES)
        self.assertEqual(N["dylan"], {"year": 2026, "team": 0.769, "single": 0.754, "p": 0.8, "calls_ratio": 1.8})
        self.assertGreater(N["dylan"]["team"], N["dylan"]["single"])                    # but the difference is not significant
        self.assertIn("ALFWorld", SLIDES)
        self.assertIn("Park et al.", SLIDES)
        self.assertIn("run $25$ agents".replace("$", ""), SLIDES) if False else self.assertIn("ran 25 agents", SLIDES)
        self.assertEqual(N["park"], {"year": 2023, "agents": 25})
        self.assertIn("Wu et al., 2023", SLIDES)
        self.assertEqual((N["wu_year"], N["park"]["year"]), (2023, 2023))
        self.assertIn("(Park et al., 2023)".replace("(", "").replace(")", "") if False else "Park, O'Brien, Cai, Morris, Liang & Bernstein (2023)", SLIDES.replace("\\&", "&").replace("&", "&"))


class ClassAgent(unittest.TestCase):
    def test_581_articles_and_article_182(self):
        import corpus
        self.assertEqual(N["articles"], 581)
        self.assertEqual(sorted(int(a) for a in corpus.ARTICLES), list(range(1, 582)))
        self.assertIn("haftasiga qirq soatdan ortiq", corpus.fetch_article("182"))
        self.assertTrue(N["art_182_forty"])

    def test_the_recorded_single_run(self):
        q1 = json.loads((C.TRACES / "q1_week.json").read_text())
        self.assertEqual(q1["question"], "What is the maximum normal working week?")
        self.assertEqual(N["q1_steps"], len(q1["trace"]))
        self.assertEqual(N["q1_steps"], 3)                                             # search, fetch, answer
        self.assertEqual(N["q1_candidates"], ["182", "437", "482", "145", "181"])      # five candidates, 182 first
        self.assertEqual(len(N["q1_candidates"]), 5)
        self.assertEqual(N["q1_fetched"], ["182"])
        self.assertEqual(N["q1_cited"], ["182"])
        self.assertEqual(N["q1_hours"], ["40"])
        self.assertIn("forty hours per week", q1["answer"])
        self.assertIn("What is the maximum normal working week?", SLIDES.replace("``", "").replace("''", "").replace("?'", "?"))

    def test_the_sprints_in_the_course_map(self):
        self.assertRegex(COURSE_MAP, r"3\. After L3-L4 — multi-turn memory, and a verifier subagent")
        self.assertRegex(COURSE_MAP, r"4\. After L8 — evaluation harness, abstention behaviour")

    def test_the_recorded_uk_run(self):
        """The English video's run: traces/uk/q1_week.json (the same question set on the two UK laws)."""
        import corpus_uk
        u = N["uk"]
        t = json.loads((C.TRACES / "uk" / "q1_week.json").read_text())
        self.assertEqual(u["question"], "What is the maximum weekly working time?")
        self.assertEqual(u["q1_steps"], len(t["trace"]))
        self.assertEqual(u["q1_steps"], 5)                                             # search, fetch, an empty reply, fetch, answer
        self.assertEqual(u["q1_empty_reply"], [3])
        self.assertEqual(u["q1_candidates"], ["WTR 4", "WTR 5A", "WTR 20", "WTR 11", "WTR 30B"])
        self.assertEqual(corpus_uk.search("maximum weekly working time")[0][0], "WTR 4")
        self.assertEqual(u["q1_fetched"], ["WTR 4", "WTR 5A"])
        self.assertEqual(u["q1_cited"], ["WTR 4", "WTR 5A"])
        self.assertTrue(u["wtr_4_average_48"])
        self.assertIn("an average of 48 hours for each seven days", corpus_uk.fetch_article("WTR 4"))
        self.assertIn("40 hours a week", corpus_uk.fetch_article("WTR 5A"))
        self.assertIn("average of 48 hours", t["answer"])

    def test_the_uk_corpus(self):
        import corpus_uk
        self.assertEqual(N["uk"]["articles"], 118)
        self.assertEqual(len(corpus_uk.ARTICLES), 118)


class Narration(unittest.TestCase):
    """The spoken numbers are the tested ones. Lines are found by a phrase they hold; every number is spelled from N. The Uzbek
    video's file holds the English gloss (Labor Code) under each Uzbek line; NarrationUK below runs the same checks on the
    English video's own file (UK law) with the lines that differ."""
    LINES = {}
    for m in re.finditer(r"^(\d+)\. \*\*.*\*\*\s*\n\s+\*(.+)\*\s*$", NARRATION, re.M):
        LINES[int(m[1])] = m[2]
    UK = False

    def line(self, phrase):
        hits = [t for t in self.LINES.values() if phrase in t]
        self.assertEqual(len(hits), 1, f"{phrase!r}: {len(hits)} lines")
        return hits[0]

    def says(self, phrase, *spoken):
        t = self.line(phrase)
        for s in spoken:
            self.assertIn(s.lower(), t.lower())

    def test_the_line_count(self):
        self.assertEqual(sorted(self.LINES), list(range(len(self.LINES))))
        self.assertGreaterEqual(len(self.LINES), 100)
        self.assertLessEqual(len(self.LINES), 135)

    def test_the_corpus_facts(self):
        if self.UK:
            self.says("Concretely: checking whether regulation 4", "forty-eight hours")
            self.says("The task is the question from the first lecture", "weekly working time", "five steps", "regulations 4 and 5A")
            self.says("The orchestrator needs a grounded sentence", "five candidate provisions", "regulation 4")
            self.says("Now the orchestrator holds one provision", "forty-eight hours", "regulation 4")
            self.says("Last, the orchestrator delegates verification", "regulation 4")
            self.assertEqual((N["uk"]["q1_steps"], len(N["uk"]["q1_candidates"])), (5, 5))
        else:
            self.says("Concretely: checking whether Article 182", "forty hours")
            self.says("The task is the question from the first lecture", "three steps", "Article 182")
            self.says("The orchestrator needs a grounded sentence", "five candidate articles")
            self.says("Now the orchestrator holds one article", "forty hours", "Article 182")
            self.says("Last, the orchestrator delegates verification", "Article 182")
            self.assertEqual((N["q1_steps"], len(N["q1_candidates"])), (3, 5))
            self.assertEqual(N["q1_candidates"][0], "182")

    def test_the_shared_lines(self):
        self.says("Our class agent so far", "one prompt, one trace, one context window")
        self.says("Suppose the drafter", "eighty percent", "ninety percent", "zero point nine four")
        self.says("Let's compare a single agent", "twelve steps", "three subagents of four steps", hundreds(N["fixed_part"]), words(N["step"]), words(N["orch_step"]))

    def test_the_bills(self):
        self.says("The single agent: twelve times", words(N["single_fixed_total"]), words(N["single_triangle"]), words(N["single_bill"]), "sixty-six")
        self.says("Each subagent bills", hundreds(N["sub_bill"]), words(N["subs_bill"]), hundreds(N["orch_bill"]), words(N["split_bill"]), "four turns", "eight hundred")
        self.says("That is thirty percent fewer tokens", f"thirty percent")
        self.assertEqual(N["saving_percent"], 30)

    def test_the_cache(self):
        self.says("Recall the prices", "three-tenths of a cent", "fifteen cents", "fifty times")
        self.says("Count it token by token", words(N["single_full"]), words(N["single_cached"]), hundreds(N["fixed_part"]), "eleven turns")
        self.says("Each subagent pays", hundreds(N["sub_full"]), "eighty-one hundred", hundreds(N["orch_full"]), words(N["split_full"]), words(N["split_cached"]))
        self.assertEqual(N["subs_full"], 8100)
        self.says("The single agent costs about", "eleven hundredths of a cent", "eighteen hundredths of a cent", "one and six-tenths",
                  "five-hundred-query", "fifty-six cents", "ninety-one cents")
        self.assertEqual((round(N["single_cents"] * 100), round(N["split_cents"] * 100)), (11, 18))

    def test_the_reliability(self):
        self.says("In our split", "twelve subagent steps plus four orchestrator turns", "sixteen steps", "zero point nine five", "zero point five four", "zero point four four")
        self.says("This has also been measured", "twenty twenty-six", digits(N["dylan"]["team"]), digits(N["dylan"]["single"]), "zero point eight", "one and eight-tenths")
        self.says("Zero point eight plus zero point two times zero point seven", "zero point nine one two", "zero point nine one")
        self.says("suppose the verifier catches only", "seventy percent")
        self.says("The formula p to the k assumes", "zero point eight to zero point nine four")
        self.says("Part zero measured the two things", "one and six-tenths", "zero point four four", "zero point five four")
        self.says("The verifier still wins", "zero point eight to zero point nine four")

    def test_the_papers_and_the_sprints(self):
        self.says("AutoGen, by Wu and colleagues", "twenty twenty-three")
        self.says("There is a way to coordinate", "twenty twenty-three", "twenty-five agents")
        self.says("Before adding an agent we ask three questions")
        self.says("If all three answers are no", "third sprint")
        self.says("That honest answer is the behaviour", "fourth sprint")
        self.says("This is also why lecture eight", "fourth sprint")
        self.says("In the course project, the third sprint", "third sprint", "verifier")
        self.says("Here is the recovery path", "at most twice")
        self.says("Each subagent has its own down and up")
        self.says("Our drafting step does not need", "forty retrieved snippets")
        self.says("The reading for this lecture", "Wu and colleagues on AutoGen", "Park and colleagues", "Dylan and colleagues")


class NarrationUK(Narration):
    """The English video's file: UK law, no Labor Code, no article numbers."""
    LINES = {}
    for m in re.finditer(r"^(\d+)\. \*\*(.+)\*\*\s*$", NARRATION_EN, re.M):
        LINES[int(m[1])] = m[2]
    UK = True

    def test_no_labor_code_in_the_english_file(self):
        for bad in ("Article 182", "Labor Code", "581", "forty hours", "article", "Art. "):
            self.assertNotIn(bad, NARRATION_EN.split("\n---\n", 1)[1] if "\n---\n" in NARRATION_EN else NARRATION_EN, bad)

    def test_the_same_line_ids_as_the_bilingual_file(self):
        self.assertEqual(sorted(self.LINES), sorted(Narration.LINES))
        differ = [k for k in self.LINES if self.LINES[k] != Narration.LINES[k] and "article" not in Narration.LINES[k].lower() and "working week" not in Narration.LINES[k]]
        self.assertEqual(differ, [])


class ScreenText(unittest.TestCase):
    """The words and code on screen are labels (the studio lists them); a $name in a label is data the scene fills.
    LABELS: every Module 7 label Lecture 4 shows (narration/labels.yaml, read off its scenes by screen_labels)."""
    LABELS = SL.shown(4)
    FILES = (sorted(HERE.parent.glob("m7_lecture04_s[0-9][0-9].py")) + SP.piece_files("m7_lecture04")
             + [HERE.parent / "m7_lecture04_kit.py"])

    @staticmethod
    def placeholders(text):
        return {m["named"] or m["braced"] for m in string.Template.pattern.finditer(text) if m["named"] or m["braced"]}

    @staticmethod
    def used():
        """Every label key a scene names: label("key") calls, and key strings passed along in lists and tuples (label(k))."""
        return {n.value for path in ScreenText.FILES for n in ast.walk(ast.parse(path.read_text()))
                if isinstance(n, ast.Constant) and isinstance(n.value, str) and re.fullmatch(r"m7(l[234])?_[a-z0-9_]+", n.value) and not n.value.startswith("m7_lecture")}

    def test_a_label_has_the_same_placeholders_in_every_language(self):
        self.assertTrue(self.LABELS)
        for key, forms in self.LABELS.items():
            sets = {lang: self.placeholders(f if isinstance(f, str) else "\n".join(f)) for lang, f in forms.items()}
            self.assertEqual(len({frozenset(s) for s in sets.values()}), 1, f"{key}: {sets}")

    def test_every_label_the_scenes_show_exists(self):
        self.assertEqual(sorted(k for k in self.used() if k not in SL.BOOK), [])

    def test_every_own_label_is_used(self):
        used = self.used()
        self.assertEqual(sorted(k for k in SL.own(4) if k not in used), [])

    def test_the_sentence_labels_are_the_provisions_words(self):
        """The retriever's sentence is a quote of regulation 4(1) (UK); the draft restates it (the slide's example, illustrative)."""
        import corpus_uk
        sent = self.LABELS["m7l4_scr_sentence"]["en"]
        self.assertIn(sent, corpus_uk.fetch_article("WTR 4"))
        self.assertIn("an average of 48 hours for each seven days", self.LABELS["m7l4_scr_draft"]["en"])
        self.assertEqual(self.placeholders(self.LABELS["m7l4_scr_draft"]["en"]), {"cite"})

    def test_a_label_holds_no_digit(self):
        """A label is words only; the number comes from the data (instructor's rule). `_scr_` labels are verbatim screen text."""
        for key, forms in self.LABELS.items():
            text = forms["en"] if isinstance(forms["en"], str) else " ".join(forms["en"])
            if "_scr_" in key or re.match(r"^(Module|Part|Sprint|Lecture) \d", text) or key.startswith("m7l4_ref_"):   # fixed names keep their number; years of the cited papers
                continue
            self.assertNotRegex(text, r"\d", key)


if __name__ == "__main__":
    unittest.main()
