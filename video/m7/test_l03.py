"""Module 7 Lecture 3: every number the video uses, recomputed another way and checked against the slides, Lecture 1's
numbers, the class agent's corpus and recordings, and the narration.

    uv run python -m unittest discover -s m7 -p 'test_l03.py'      (from video/)
"""
import ast
import json
import math
import os
import re
import string
import sys
import unittest
from pathlib import Path

import yaml

import capture_l01 as L1
import capture_l03 as C
import screen_labels as SL

HERE = Path(__file__).parent
ROOT = HERE.parent.parent
IN_CONTEXT = (ROOT / "agents/lectures/lecture03_incontext_memory.tex").read_text()
EXTERNAL = (ROOT / "agents/lectures/lecture03_external_memory.tex").read_text()
COURSE_MAP = (ROOT / "course-map.md").read_text()
MEMORY_SCRIPT = (ROOT / "agents/scripts/generate_memory_graphics.py").read_text()
NARRATION = (HERE.parent / "narration/m7_lecture03.md").read_text()
N = C.compute()


def flat(tex):
    """The slide's text with TeX number grouping and math marks removed ("$6{,}200$" -> "6200")."""
    return tex.replace("{,}", "").replace("\\times", " times").replace("$", "").replace("\\,", "").replace("\\", "")


SLIDES = flat(IN_CONTEXT + EXTERNAL)

_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def words(n):
    """A whole number as English words (American, no 'and'): 34500 -> 'thirty-four thousand five hundred'."""
    if n < 20:
        return _ONES[n]
    if n < 100:
        return _TENS[n // 10] + ("-" + _ONES[n % 10] if n % 10 else "")
    if n < 1000:
        return _ONES[n // 100] + " hundred" + (" " + words(n % 100) if n % 100 else "")
    return words(n // 1000) + " thousand" + (" " + words(n % 1000) if n % 1000 else "")


def hundreds(n):
    """The other way to say 1,100-1,999: 1200 -> 'twelve hundred'."""
    return words(n // 100) + " hundred" + (" " + words(n % 100) if n % 100 else "")


class Words(unittest.TestCase):
    def test_the_converter(self):
        self.assertEqual(words(34500), "thirty-four thousand five hundred")
        self.assertEqual(words(119000), "one hundred nineteen thousand")
        self.assertEqual(words(7368), "seven thousand three hundred sixty-eight")
        self.assertEqual(words(182), "one hundred eighty-two")
        self.assertEqual(hundreds(1800), "eighteen hundred")


class Files(unittest.TestCase):
    def test_the_json_is_what_the_script_computes(self):
        self.assertEqual(json.loads((HERE / "raw" / "l03_numbers.json").read_text()), N)


class Lecture1Numbers(unittest.TestCase):
    """Reused from Lecture 1, never retyped: recomputed from its own inputs."""
    def test_fixed_part_and_step(self):
        self.assertEqual((N["fixed_part"], N["step"]), (1200, 500))
        self.assertEqual((N["fixed_part"], N["step"]), (L1.S, L1.A))
        l1 = json.loads((HERE / "raw/l01_numbers.json").read_text())
        self.assertEqual(N["fixed_part"], l1["turn_1"])

    def test_the_bill_of_10_and_20_turns_by_summing_every_turn(self):
        for n, key in ((10, "billed_10"), (20, "billed_20")):
            self.assertEqual(N[key], sum(L1.S + (t - 1) * L1.A for t in range(1, n + 1)))
        self.assertEqual((N["billed_10"], N["billed_20"]), (34500, 119000))
        self.assertEqual(N["ratio_20_10"], round(N["billed_20"] / N["billed_10"], 1))
        self.assertEqual(N["ratio_20_10"], 3.4)                                       # "three and four-tenths times"
        self.assertGreater(N["billed_20"] / N["billed_10"], 2)                        # twice as long, more than twice the bill

    def test_the_slide_formula_is_the_bill(self):
        self.assertIn("nS + an(n-1)/2", flat(IN_CONTEXT))
        for n in (10, 20):
            self.assertEqual(n * N["fixed_part"] + N["step"] * n * (n - 1) // 2, N["billed_10" if n == 10 else "billed_20"])

    def test_prices(self):
        self.assertEqual((N["cents_new"], N["cents_cached"]), (15.0, 0.3))           # 0.15 and 0.003 dollars per million
        self.assertEqual((L1.PRICE_IN, L1.PRICE_CACHED), (0.15, 0.003))
        self.assertEqual(N["price_ratio"], 50)
        self.assertEqual(round(0.15 / 0.003), 50)
        self.assertIn("0.003 per million", SLIDES)                                    # the slide's cached rate


class WindowFills(unittest.TestCase):
    """Sections 2-3."""
    def test_inputs_are_the_slides(self):
        self.assertIn("32000-token window, S = 1200", SLIDES)
        self.assertIn("a approx 3000", SLIDES)
        self.assertIn("a = 500", SLIDES)
        self.assertIn("five full articles", SLIDES)
        self.assertEqual((N["window"], N["a_uncapped"], N["a_capped"]), (32000, 3000, 500))
        self.assertEqual(N["articles_per_observation"], 5)
        self.assertEqual(N["room"], 32000 - 1200)

    def test_turns_that_fit_by_counting_turns(self):
        for key, a in (("fits_uncapped", 3000), ("fits_capped", 500), ("fits_pause", 1000)):
            t = 1
            while 1200 + t * a <= 32000:                                              # would turn t + 1 still fit?
                t += 1
            self.assertEqual(N[key], t)
        self.assertEqual((N["fits_uncapped"], N["fits_capped"], N["fits_pause"]), (11, 62, 31))
        self.assertIn("mathbf{11} turns", SLIDES)                                     # the slide's results
        self.assertIn("mathbf{62} turns", SLIDES)

    def test_the_quotients_the_narration_reads(self):
        self.assertEqual(N["room"], 30800)
        self.assertAlmostEqual(N["quot_uncapped"], 30800 / 3000, places=3)           # "a little over ten"
        self.assertEqual(math.floor(N["quot_uncapped"]), 10)
        self.assertAlmostEqual(N["quot_capped"], 61.6)                                # "sixty-one point six"
        self.assertEqual(math.floor(N["quot_capped"]), 61)
        self.assertAlmostEqual(N["quot_pause"], 30.8)                                 # "thirty point eight"
        self.assertEqual(math.floor(N["quot_pause"]), 30)

    def test_the_last_turn_fits_and_the_next_does_not(self):
        self.assertEqual((N["last_sent_uncapped"], N["next_sent_uncapped"]), (31200, 34200))
        self.assertLessEqual(N["last_sent_uncapped"], N["window"])
        self.assertGreater(N["next_sent_uncapped"], N["window"])

    def test_the_occupancy_bars_match_the_slide_fractions(self):
        slide = re.search(r"\\foreach \\row/\\frac/\\lab in \{0/([\d.]+)/\{turn 1\}, 1/([\d.]+)/\{turn 5\}, 2/([\d.]+)/\{turn 11\}\}", IN_CONTEXT).groups()
        for bar, frac in zip(N["bars"], slide):
            self.assertAlmostEqual(bar["sent"] / 32000, float(frac), places=6)
            self.assertAlmostEqual(bar["percent"], 100 * float(frac), places=2)
        self.assertEqual([b["turn"] for b in N["bars"]], [1, 5, 11])
        self.assertEqual([b["percent"] for b in N["bars"]], [3.75, 41.25, 97.5])    # "three and three-quarters ..."
        self.assertEqual(N["bars"][0]["sent"], N["fixed_part"])                       # turn 1 is only the prefix

    def test_capping_buys_5_6_times(self):
        self.assertEqual(N["gain"], round(62 / 11, 1))
        self.assertEqual(N["gain"], 5.6)
        self.assertIn("5.6 times the trajectory length", SLIDES)
        self.assertAlmostEqual(N["fits_pause"] / N["fits_capped"], 0.5, delta=0.02)   # halving the cap roughly doubles the length


class CacheTax(unittest.TestCase):
    """Section 7."""
    def test_inputs_are_the_slides(self):
        s = SLIDES
        self.assertRegex(s, r"turn 11 sends 6200 tokens\s*=\s*5700 cached\s*\+\s*500 new\s*Rightarrow\s*0\.000092")
        self.assertRegex(s, r"4500 tokens of history compressed into a 600-token summary")
        self.assertRegex(s, r"1200 cached\s*\+\s*1100 new\s*Rightarrow\s*0\.000169")
        self.assertRegex(s, r"about 1\.8 times a normal turn")
        self.assertNotRegex(s, r"0\.000270|2\.9 times")
        self.assertRegex(s, r"13% of what the history said")

    def test_the_normal_turn_token_by_token(self):
        prompt_10 = [1] * (1200 + 9 * 500)                       # the previous turn's prompt
        prompt_11 = prompt_10 + [2] * 500                        # this turn's: the same bytes, then 500 new
        cached = sum(1 for a, b in zip(prompt_10, prompt_11) if a == b)
        self.assertEqual((len(prompt_11), cached, len(prompt_11) - cached), (6200, 5700, 500))
        self.assertEqual((N["turn_send"], N["turn_cached"], N["turn_new"]), (6200, 5700, 500))
        dollars = cached * 0.003 / 1e6 + 500 * 0.15 / 1e6
        self.assertAlmostEqual(N["cost_normal"], dollars, places=9)
        self.assertEqual(round(dollars, 6), 0.000092)                                 # the slide's $0.000092
        self.assertEqual(N["micro_normal"], 92)                                       # "ninety-two millionths of a dollar"

    def test_the_rewrite_turn(self):
        """The fixed prefix is before the edit point and stays cached; the summary and the turn's own 500 tokens are new."""
        self.assertEqual((N["history"], N["summary"], N["after_rewrite"]), (4500, 600, 1800))
        self.assertEqual(N["after_rewrite"], 1200 + 600)                              # the fixed part and the summary
        self.assertEqual(N["history_at_turn_10"], 4500)                               # nine steps of 500
        self.assertEqual(N["turn_send"], 1200 + N["history_at_turn_10"] + 500)        # 6,200 = prefix + history + the new step
        self.assertEqual((N["rewrite_cached"], N["rewrite_new"], N["rewrite_send"]), (1200, 1100, 2300))
        self.assertEqual(N["rewrite_new"], 600 + 500)                                 # the summary and the turn's own step
        dollars = 1200 * 0.003 / 1e6 + 1100 * 0.15 / 1e6
        self.assertAlmostEqual(N["cost_rewrite"], dollars, places=9)
        self.assertEqual(round(dollars, 6), 0.000169)                                 # the slide's $0.000169
        self.assertEqual(N["micro_rewrite"], 169)                                     # "one hundred sixty-nine millionths"
        self.assertEqual(N["cost_rewrite_6dp"], 0.000169)

    def test_length_is_inversely_proportional_to_the_step(self):
        """Line 22: the length is ~ (window - S) / a, so halving the step roughly doubles it; the bill is quadratic in the length."""
        self.assertEqual(N["fits_capped"], 2 * N["fits_pause"])                       # a = 500 against a = 1,000: 62 = 2 x 31
        self.assertAlmostEqual(N["quot_pause"] * 2, N["quot_capped"], places=2)       # 30.8 and 61.6
        self.assertRegex(Narration.LINES[22], r"inversely proportional to the size of a step")
        self.assertRegex(SLIDES, r"lose the cache from the edit point on")
        self.assertRegex(SLIDES, r"the cache is lost from there on")

    def test_ratio_and_share(self):
        self.assertEqual(N["rewrite_ratio"], round(0.000169 / 0.000092, 1))
        self.assertEqual(N["rewrite_ratio"], 1.8)                                     # "one and eight-tenths times"
        self.assertEqual(N["kept_percent"], round(100 * 600 / 4500))
        self.assertEqual(N["kept_percent"], 13)                                       # "thirteen percent"


class PositionCurves(unittest.TestCase):
    """Section 4: the schematic, drawn from the formula the slide's figure script states."""
    def test_parameters_are_the_figure_scripts(self):
        found = re.findall(r"\((\d+), ([\d.]+), ([\d.]+), (?:RLGREEN|RLBLUE), ", MEMORY_SCRIPT)
        self.assertEqual([(int(n), float(b), float(d)) for n, b, d in found], C.CURVES)
        self.assertIn("acc(u) = base - depth * sin(pi * u)", MEMORY_SCRIPT)
        self.assertIn("schematic", MEMORY_SCRIPT)
        self.assertIn("lost in the middle", IN_CONTEXT.lower())

    def test_the_shape(self):
        short, long_ = N["curves"]
        for cv in (short, long_):
            acc = cv["acc"]
            self.assertEqual(len(acc), cv["passages"])
            self.assertAlmostEqual(acc[0], cv["base"], places=4)                       # best at the very start ...
            self.assertAlmostEqual(acc[-1], cv["base"], places=4)                      # ... and the very end
            self.assertEqual(acc, acc[::-1])                                           # symmetric
            self.assertEqual(min(acc), acc[len(acc) // 2])                             # the dip is in the middle
            self.assertEqual(cv["ends"], round(cv["base"], 2))
            self.assertEqual(cv["drop"], round(cv["base"] - min(acc), 2))
            u = cv["u"]
            for x, a in zip(u, acc):
                self.assertAlmostEqual(a, cv["base"] - cv["depth"] * math.sin(math.pi * x), places=3)
        self.assertLess(long_["ends"], short["ends"])                                  # "a lower curve ..."
        self.assertGreater(long_["drop"], short["drop"])                               # "... and a deeper dip"
        self.assertLess(min(long_["acc"]), min(short["acc"]))                          # the whole curve drops as the prompt grows
        self.assertEqual((short["passages"], long_["passages"]), (10, 20))            # "ten passages and twenty"

    def test_six_older_observations_and_the_years(self):
        self.assertIn("six older observations", SLIDES)
        self.assertEqual(N["older_observations"], 6)
        self.assertIn("Liu et al.\\ (2023)", IN_CONTEXT)
        self.assertIn("Packer et al.\\ (2023)", EXTERNAL)
        self.assertEqual((N["liu_year"], N["packer_year"]), (2023, 2023))


class ClassAgent(unittest.TestCase):
    def test_581_articles_and_the_course_projects_corpus(self):
        sys.path.insert(0, str(ROOT / "agents/class_agent"))
        import corpus
        self.assertEqual(N["articles"], 581)
        self.assertEqual(sorted(int(a) for a in corpus.ARTICLES), list(range(1, 582)))
        self.assertEqual(N["project_articles"], 7368)                                  # cited: course-map.md and the slide
        self.assertIn("7,368 articles", COURSE_MAP)
        self.assertIn("~971k words", COURSE_MAP)
        self.assertIn("7368 articles", SLIDES)
        self.assertIn("roughly a million words", SLIDES)
        self.assertEqual(N["project_words"], 971_000)
        self.assertEqual(round(N["project_words"], -6), 1_000_000)                     # "roughly a million words"

    def test_the_monday_run(self):
        import corpus
        q1 = json.loads((C.TRACES / "q1_week.json").read_text())
        self.assertEqual(N["q1_steps"], len(q1["trace"]))
        self.assertEqual(N["q1_steps"], 3)                                             # search, fetch, answer
        self.assertEqual(N["q1_fetched"], ["182"])
        self.assertEqual(N["q1_cited"], ["182"])
        self.assertEqual(sorted(set(re.findall(r"\[Art\. (\d+)\]", q1["answer"]))), ["182"])
        self.assertEqual(N["q1_hours"], ["40"])                                        # "forty hours a week"
        self.assertIn("forty hours per week", q1["answer"])
        self.assertTrue(N["art_182_forty"])
        self.assertIn("haftasiga qirq soatdan ortiq", corpus.fetch_article("182"))
        self.assertEqual(N["entry"], {"cited": ["182"], "answered": True})             # the entry made from this run

    def test_183_without_tools_415_with(self):
        self.assertEqual(N["q2_cited_no_tools"], ["182", "183"])
        self.assertEqual(N["q2_cited_with_tools"], ["182", "415"])
        self.assertIn("183", set(N["q2_cited_no_tools"]) - set(N["q2_cited_with_tools"]))   # cited without tools only
        self.assertIn("415", set(N["q2_cited_with_tools"]) - set(N["q2_cited_no_tools"]))

    def test_the_slides_lists(self):
        self.assertEqual(N["kv"], [["preferred_language", "uz"], ["jurisdiction", "UZ"]])
        self.assertIn("preferred\\_language = uz", EXTERNAL)
        self.assertIn("jurisdiction = UZ", EXTERNAL)
        for q in ("overtime", "night work", "rest days"):
            self.assertIn(q, IN_CONTEXT)
        self.assertIn("four answered sub-questions", SLIDES)
        self.assertEqual(N["sub_questions"], 4)
        self.assertIn("Sprint 3", EXTERNAL)
        self.assertEqual(N["sprint"], 3)


class Narration(unittest.TestCase):
    """The spoken numbers are the tested ones. Lines are found by a phrase they hold; every number is spelled from N."""
    LINES = {}
    for m in re.finditer(r"^(\d+)\. \*\*.*\*\*\s*\n\s+\*(.+)\*\s*$", NARRATION, re.M):
        LINES[int(m[1])] = m[2]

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
        self.assertGreaterEqual(len(self.LINES), 115)
        self.assertLessEqual(len(self.LINES), 135)

    def test_the_cost_of_a_longer_window(self):
        self.says("Recall the bill", words(N["billed_10"]), words(N["billed_20"]), "three and four-tenths")

    def test_the_window_fills(self):
        self.says("Let's watch one window fill", words(N["window"]), words(N["a_uncapped"]), "three and three-quarters percent",
                  "forty-one and a quarter percent", "ninety-seven and a half percent")
        self.assertEqual([b["percent"] for b in N["bars"]], [3.75, 41.25, 97.5])
        self.says("The first is the fixed prefix", hundreds(N["fixed_part"]))

    def test_where_the_session_runs_out(self):
        self.says("First case", words(N["window"]), hundreds(N["fixed_part"]), words(N["room"]), words(N["a_uncapped"]), "ten whole steps", "Eleven turns")
        self.says("Turn eleven sends", words(N["last_sent_uncapped"]), words(N["next_sent_uncapped"]))
        self.says("Second case", words(N["a_capped"]), words(N["room"]), "sixty-one point six", "Sixty-two turns")
        self.says("Capping the observation bought", "five and six-tenths")
        self.assertEqual(N["a_pause"], 1000)
        self.says("if the observation is capped at a thousand", "a thousand")
        self.says("thirty point eight", words(N["room"]), "thirty-one turns", "five hundred")

    def test_the_cache_tax(self):
        self.says("Let's count it with our numbers", hundreds(N["fixed_part"]), words(N["step"]), "fifteen cents per million", "three-tenths of a cent", "fifty times")
        self.says("Without a rewrite", words(N["turn"]), words(N["turn_send"]), words(N["turn_cached"]), words(N["turn_new"]), "ninety-two millionths")
        self.says("Now the same turn after a rewrite", words(N["history"]), words(N["summary"]), hundreds(N["rewrite_cached"]), hundreds(N["rewrite_new"]), "one hundred sixty-nine millionths")
        self.says("So the rewrite turn costs", "one and eight-tenths", "thirteen percent")
        self.says("Why? While free space remains", "three-tenths of a cent")

    def test_the_checkpoint_example(self):
        self.says("By turn ten", words(N["history"]), "four answered")
        self.says("The checkpoint is reached", words(N["summary"]), "four exchanges")
        self.says("The first question we have already seen", "one hundred eighty-two", "forty hours", "Three steps")
        self.says("Here is what is kept", "one hundred eighty-two", "forty hours")

    def test_the_corpus(self):
        self.says("The first is: too big to hold", words(N["project_articles"]), "roughly a million words")
        self.says("Our class agent has a smaller corpus", words(N["articles"]))

    def test_the_first_lectures_citations(self):
        self.says("We have already met the cost", "one hundred eighty-three", "four hundred fifteen")
        self.assertIn("183", N["q2_cited_no_tools"])
        self.assertIn("415", N["q2_cited_with_tools"])

    def test_the_papers_and_the_sprint(self):
        self.says("Now the second reason", "twenty twenty-three")
        self.says("The second reason is that attention", "twenty twenty-three")
        self.says("Who moves items", "twenty twenty-three")
        self.says("In the course project this lecture", "third sprint")
        self.says("What to watch", "fourth sprint")
        self.says("Here are two curves", "ten passages", "twenty")
        self.says("The rule: put the retrieved article", "six older observations")
        self.says("Lectures five to seven")
        self.says("Monday's answer is an event", "one hundred eighty-two")


class UKRun(unittest.TestCase):
    """The English video runs on the UK laws (as Lecture 1's does): every UK fact it shows, recomputed from the corpus and
    the recordings in traces/uk/ (the Labor Code's tests above stay: the Uzbek video shows those)."""
    UK = N["uk"]

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(ROOT / "agents/class_agent"))
        import corpus_uk
        cls.corpus = corpus_uk
        cls.q1 = json.loads((ROOT / "agents/class_agent/traces/uk/q1_week.json").read_text())
        cls.no_tools = json.loads((ROOT / "agents/class_agent/traces/uk/q2_under18_notools.json").read_text())
        cls.with_tools = json.loads((ROOT / "agents/class_agent/traces/uk/q2_under18.json").read_text())

    @staticmethod
    def fetched(run):
        return [m[1] for s in run["trace"] if (m := re.search(r"fetch\[(.+)\]\s*$", s["model"]))]

    def test_the_corpus_is_118_provisions_of_two_laws(self):
        self.assertEqual(self.UK["articles"], 118)
        self.assertEqual(sum(1 for _ in (ROOT / "agents/class_agent/data/uk_working_time.jsonl").read_text().splitlines()), 118)
        self.assertIn("118 records", (ROOT / "agents/class_agent/data/SOURCE_UK.md").read_text())
        self.assertEqual(self.UK["law_titles"], ["The Working Time Regulations 1998", "National Minimum Wage Act 1998"])
        self.assertEqual({a["code_title"] for a in self.corpus.ARTICLES.values()}, set(self.UK["law_titles"]))

    def test_the_monday_run_has_five_steps_one_of_them_a_blank_reply(self):
        trace = self.q1["trace"]
        self.assertEqual(self.UK["q1_steps"], len(trace))
        self.assertEqual(self.UK["q1_steps"], 5)                                  # search, fetch, blank reply, fetch, answer
        kinds = [re.search(r"Action:\s*(\w+)\[", s["model"]).group(1) if "Action:" in s["model"] else "blank" for s in trace]
        self.assertEqual(kinds, ["search", "fetch", "blank", "fetch", "answer"])
        self.assertEqual(self.UK["q1_blank_turns"], 1)
        self.assertTrue(trace[2]["observation"].startswith("I could not read an action"))      # what our code answered
        self.assertEqual(self.q1["question"], "What is the maximum weekly working time?")
        self.assertEqual(self.fetched(self.q1), ["WTR 4", "WTR 5A"])
        self.assertEqual(self.UK["q1_fetched"], ["WTR 4", "WTR 5A"])

    def test_the_monday_answer_cites_wtr_4_and_5a_and_says_48_hours(self):
        self.assertEqual(sorted(set(re.findall(r"\[(WTR \d+A?)\]", self.q1["answer"]))), ["WTR 4", "WTR 5A"])
        self.assertEqual(self.UK["q1_cited"], ["WTR 4", "WTR 5A"])
        self.assertEqual(self.UK["q1_hours"][0], "48")                          # "an average of 48 hours for each seven days"
        self.assertIn("an average of 48 hours for each seven days", self.q1["answer"])
        self.assertTrue(self.UK["wtr4_48"])
        self.assertIn("an average of 48 hours for each seven days", self.corpus.fetch_article("WTR 4"))   # the phrase the card lights
        self.assertEqual(self.UK["entry"], {"cited": ["WTR 4", "WTR 5A"], "answered": True})            # the entry made from this run
        self.assertEqual(set(self.UK["q1_cited"]), set(self.fetched(self.q1)))     # every citation was fetched

    def test_without_tools_a_repealed_paragraph_with_tools_only_fetched_provisions(self):
        self.assertEqual(self.UK["q2_cited_no_tools"], ["WTR 2", "WTR 4", "WTR 5", "WTR 5A"])
        self.assertEqual(self.UK["q2_cited_with_tools"], ["WTR 2", "WTR 4", "WTR 5A"])
        self.assertIn("[WTR 5(1)]", self.no_tools["answer"])
        self.assertTrue(self.corpus.ARTICLES["WTR 5"]["text"].startswith("(1) . . . . ."))      # paragraph (1): only dots are left
        self.assertTrue(self.UK["wtr5_1_repealed"])
        self.assertEqual(set(self.UK["q2_cited_no_tools"]) - set(self.UK["q2_cited_with_tools"]), {"WTR 5"})
        self.assertEqual(self.fetched(self.with_tools), ["WTR 4", "WTR 5A", "WTR 2"])
        self.assertTrue(set(self.UK["q2_cited_with_tools"]) <= set(self.fetched(self.with_tools)))   # every one was opened
        self.assertTrue(self.no_tools["no_tools"] and self.no_tools["trace"] == [])      # no tools: no step, only an answer

    def test_the_key_value_example(self):
        self.assertEqual(self.UK["kv"], [["preferred_language", "en"], ["jurisdiction", "GB"]])
        self.assertIn("England, Wales and Scotland", (ROOT / "agents/class_agent/data/SOURCE_UK.md").read_text())   # Great Britain


class UKNarration(unittest.TestCase):
    """narration/m7_lecture03_en.md: what the English video says. Same line ids as the Uzbek file; it differs from the
    gloss only on the lines that state a law fact, and says no Labor Code."""
    EN_TEXT = (HERE.parent / "narration/m7_lecture03_en.md").read_text()
    EN = {int(m[1]): m[2] for m in re.finditer(r"^(\d+)\. (?:⏸\s*)?\*\*(.+)\*\*\s*$", EN_TEXT, re.M)}
    GLOSS = Narration.LINES
    DIFFERS = {14, 18, 20, 31, 32, 59, 60, 61, 62, 63, 67, 72, 73, 77, 78, 86, 89, 90, 91, 92, 96, 97, 102, 111, 112, 114}
    U = N["uk"]

    def line(self, start):
        hits = [t for t in self.EN.values() if t.startswith(start)]
        self.assertEqual(len(hits), 1, start)
        return hits[0]

    def says(self, start, *spoken):
        t = self.line(start)
        for s in spoken:
            self.assertIn(s.lower(), t.lower(), start)

    def test_same_line_ids_and_only_the_law_lines_differ(self):
        self.assertEqual(sorted(self.EN), sorted(self.GLOSS))
        self.assertEqual({k for k in self.EN if self.EN[k] != self.GLOSS[k]}, self.DIFFERS)

    def test_no_labor_code_in_the_english(self):
        for k, text in self.EN.items():
            self.assertNotRegex(text, r"Labor Code|Article|\bArt\b|\b(182|183|415|581|uz|UZ)\b|forty hours a week", f"line {k}")
        self.assertNotRegex(self.EN_TEXT.split("---", 1)[1], r"Article \d|Art\. \d|fetch_article|Labor Code")     # the visuals too
        self.assertIn("seven thousand three hundred sixty-eight articles", self.EN[66])      # the capstone's own corpus (not the class agent's)

    def test_the_monday_run(self):
        self.says("The first question we have already seen", "five steps", "regulation four", "regulation five A", "blank reply",
                  words(self.U["q1_steps"]), "forty-eight hours")
        self.assertEqual(self.U["q1_hours"][0], "48")

    def test_the_checkpoint_example(self):
        self.says("Here is what is kept", "regulation four", words(int(self.U["q1_hours"][0])))
        self.says("Let's stop and think: the user's preferred language", "regulation four")
        self.says("The preferred language goes", "Regulation four is in the document store")

    def test_the_corpus(self):
        self.says("Our class agent has a smaller corpus", words(self.U["articles"]), "Working Time Regulations", "National Minimum Wage Act")
        self.assertEqual(words(118), "one hundred eighteen")

    def test_the_key_value_pairs(self):
        self.says("First, the key-value store", "preferred language equals en", "jurisdiction equals GB")

    def test_the_monday_entry_and_the_recall(self):
        self.says("In the first lecture everything", "regulations four and five A")
        self.says("Now the trap", "regulations four and five A were cited")
        self.says("So before quoting a limit", "retrieves the provision again")
        self.says("From the provision itself", )
        self.assertEqual(self.U["entry"]["cited"], ["WTR 4", "WTR 5A"])

    def test_the_first_lectures_citations(self):
        self.says("We have already met the cost", "regulation five, paragraph one", "repealed", "had opened")
        self.assertIn("WTR 5", set(self.U["q2_cited_no_tools"]) - set(self.U["q2_cited_with_tools"]))


class ScreenText(unittest.TestCase):
    """The words and code on screen are labels (the studio lists them); a $name in a label is data the scene fills.
    LABELS: every Module 7 label Lecture 3 shows (narration/labels.yaml, read off its scenes by screen_labels)."""
    LABELS = SL.shown(3)
    FILES = sorted(HERE.parent.glob("m7_lecture03_s[0-9][0-9].py")) + [HERE.parent / "m7_lecture03_kit.py"]

    @staticmethod
    def placeholders(text):
        return {m["named"] or m["braced"] for m in string.Template.pattern.finditer(text) if m["named"] or m["braced"]}

    def test_a_label_has_the_same_placeholders_in_every_language(self):
        self.assertTrue(self.LABELS)
        for key, forms in self.LABELS.items():
            sets = {lang: self.placeholders(f if isinstance(f, str) else "\n".join(f)) for lang, f in forms.items()}
            self.assertEqual(len({frozenset(s) for s in sets.values()}), 1, f"{key}: {sets}")

    def test_every_label_the_scenes_show_exists(self):
        used = {n.args[0].value for path in self.FILES for n in ast.walk(ast.parse(path.read_text()))
                if isinstance(n, ast.Call) and getattr(n.func, "id", None) == "label" and n.args and isinstance(n.args[0], ast.Constant)}
        self.assertEqual(sorted(k for k in used if k not in SL.BOOK), [])

    def test_every_own_label_is_used(self):
        used = {n.args[0].value for path in self.FILES for n in ast.walk(ast.parse(path.read_text()))
                if isinstance(n, ast.Call) and getattr(n.func, "id", None) == "label" and n.args and isinstance(n.args[0], ast.Constant)}
        self.assertEqual(sorted(k for k in SL.own(3) if k not in used), [])

    def test_a_label_holds_no_digit(self):
        """A label is words only; the number comes from the data (instructor's rule). `_scr_` labels are verbatim screen text."""
        for key, forms in self.LABELS.items():
            if "_scr_" in key or re.match(r"^(Module|Part|Sprint|Lecture) \d", (forms["en"] if isinstance(forms["en"], str) else forms["en"][0])) \
                    or key in ("m7l3_ref_memgpt", "m7l3_ref_liu", "m7l3_groundedness_l8"):     # fixed names keep their number; years of the cited papers
                continue
            text = forms["en"] if isinstance(forms["en"], str) else " ".join(forms["en"])
            self.assertNotRegex(text, r"\d", key)


if __name__ == "__main__":
    unittest.main()
