"""Module 7 Lecture 2: every number the video uses, recomputed another way and checked against the class agent's
recordings, Lecture 1's numbers, the slides and the narration.

    uv run python -m unittest discover -s m7 -p 'test_l02.py'      (from video/)
"""
import ast
import json
import os
import re
import string
import sys
import unittest
from pathlib import Path

import yaml

import capture_l01 as L1
import capture_l02 as C
import screen_labels as SL
from screen_labels import LB

HERE = Path(__file__).parent
ROOT = HERE.parent.parent
FUNCTION_CALLING = (ROOT / "agents/lectures/lecture02_function_calling.tex").read_text()
STRUCTURED = (ROOT / "agents/lectures/lecture02_structured_outputs.tex").read_text()
NARRATION = (HERE.parent / "narration/m7_lecture02.md").read_text()
NARRATION_EN = (HERE.parent / "narration/m7_lecture02_en.md").read_text()            # the English video: UK law
EN_BODY = NARRATION_EN.split("\n---\n", 1)[1]                                          # the lines, without the file's header note
N = C.compute()


def ids_of(text):
    return re.findall(r"^Art\. (\d+):", text, re.M)


class Files(unittest.TestCase):
    def test_the_json_is_what_the_script_computes(self):
        self.assertEqual(json.loads((HERE / "raw" / "l02_numbers.json").read_text()), N)


class Lecture1Numbers(unittest.TestCase):
    """Reused from Lecture 1, never retyped: the same values, recomputed from Lecture 1's own inputs."""
    def test_the_fixed_part(self):
        self.assertEqual(N["fixed_part"], L1.S)                                       # 1,200 tokens (line 63)
        self.assertEqual(N["fixed_part"], json.loads((HERE / "raw/l01_numbers.json").read_text())["turn_1"])

    def test_the_cache_ratio(self):
        full = L1.billed(10) * L1.PRICE_IN
        fresh = L1.S + L1.A * 9
        cached = fresh * L1.PRICE_IN + (L1.billed(10) - fresh) * L1.PRICE_CACHED
        self.assertEqual(N["cache_ratio"], round(full / cached, 1))
        self.assertEqual(N["cache_ratio"], 5.5)                                        # "besh yarim marta" (line 65)

    def test_format_probability_is_lecture_1s_compounding(self):
        p = 1.0
        for _ in range(10):
            p *= 0.95
        self.assertAlmostEqual(N["p_good_k_long"], p, places=3)                        # 0.599 (line 72)
        self.assertEqual((N["p_good"], N["k_long"]), (0.95, 10))


class ClassAgent(unittest.TestCase):
    def test_581_articles_and_the_ones_that_do_not_exist(self):
        sys.path.insert(0, str(ROOT / "agents/class_agent"))
        import corpus
        self.assertEqual(N["articles"], 581)                                           # line 30
        self.assertEqual(sorted(int(a) for a in corpus.ARTICLES), list(range(1, 582)))  # numbered 1-581
        for missing in ("1182", "999"):
            self.assertNotIn(missing, corpus.ARTICLES)
        self.assertFalse(N["art_1182_exists"])                                         # line 59
        self.assertFalse(N["art_999_exists"])                                          # line 112
        self.assertIn("there is no article 1182", corpus.MISSING.format("1182"))

    def test_the_first_search_of_the_under_18_run_lists_182_and_415(self):
        q2 = json.loads((C.TRACES / "q2_under18.json").read_text())
        first = q2["trace"][0]["observation"]
        self.assertEqual(N["q2_listed"], ids_of(first))
        self.assertIn("182", N["q2_listed"])
        self.assertIn("415", N["q2_listed"])                                           # line 50: both visible at once
        self.assertEqual(N["q2_fetched"], [182, 415])                                  # the two fetches
        self.assertEqual(N["q2_fetch_steps"], [2, 3])                                  # "steps two and three"
        for fetched in N["q2_fetched"]:
            self.assertIn(str(fetched), first.replace("Art. ", ""))                    # nothing waited on a fetch result

    def test_the_two_fetches_do_not_depend_on_each_other(self):
        q2 = json.loads((C.TRACES / "q2_under18.json").read_text())
        step1_ids = set(ids_of(q2["trace"][0]["observation"]))
        later = [re.search(r"fetch_article\[(\d+)\]", s["model"])[1] for s in q2["trace"][1:] if "fetch_article[" in s["model"]]
        self.assertTrue(set(later) <= step1_ids)

    def test_without_tools_183_with_tools_415(self):
        self.assertEqual(N["q2_cited_no_tools"], ["182", "183"])                       # lines 43, 115
        self.assertEqual(N["q2_cited_with_tools"], ["182", "415"])
        import corpus
        self.assertIn("415-moddasi", corpus.fetch_article("183"))                      # 183 exists and points to 415
        self.assertNotRegex(corpus.fetch_article("183"), r"oʻttiz olti|yigirma toʻrt")  # ... and states no hours

    def test_the_minimum_wage_run_has_seven_steps(self):
        self.assertEqual(N["q3_steps"], len(json.loads((C.TRACES / "q3_min_wage.json").read_text())["trace"]))
        self.assertEqual(N["q3_steps"], 7)                                             # "yetti qadamli" (line 54)


class SearchSchema(unittest.TestCase):
    def test_only_the_query_is_required(self):
        props = C.SEARCH_TOOL["parameters"]["properties"]
        self.assertEqual(N["required"], ["query"])                                     # line 19
        self.assertEqual(N["optional"], ["code"])
        self.assertEqual(set(props), {"query", "code"})
        self.assertIn('"required": ["query"]', FUNCTION_CALLING)                       # the slide's schema
        self.assertIn('"enum": ["constitution", "labor", "tax", ...]', FUNCTION_CALLING)

    def test_the_three_impossible_calls_and_the_legal_one(self):                      # line 20
        self.assertEqual(N["call_problems"]["ok"], [])
        self.assertEqual(len([k for k, v in N["call_problems"].items() if v]), 3)
        self.assertEqual(C.check_call(C.SEARCH_TOOL, {}), ["query is required"])
        self.assertEqual(C.check_call(C.SEARCH_TOOL, {"query": 5}), ["query must be a string"])
        self.assertEqual(C.check_call(C.SEARCH_TOOL, {"query": "x", "code": "labour"}),
                         ["code must be one of the listed values"])
        self.assertEqual(C.check_call(C.SEARCH_TOOL, {"query": "x", "code": "labor"}), [])
        self.assertIn("a missing \\texttt{query}, a numeric \\texttt{query}, a \\texttt{code} outside", FUNCTION_CALLING)

    def test_the_spellings_and_the_routes(self):
        self.assertEqual((N["spellings"], N["spellings_known"]), (4, 1))               # line 25: four, one recognised
        self.assertEqual(N["spellings_en"], 3)                                         # the English line: three, misses two
        self.assertEqual(C.SPELLINGS_EN, ["Labor Code", "Labour Code", "LC"])
        for s in C.SPELLINGS:
            self.assertIn(s, FUNCTION_CALLING)
        self.assertIn("four spellings of one document, three of which your lookup will miss", FUNCTION_CALLING)
        self.assertEqual(N["routes"], 3)                                               # line 32
        self.assertIn("Three routes", FUNCTION_CALLING)
        self.assertEqual(N["parallel_calls"], 3)                                       # the fan: "three calls, one turn"
        self.assertIn("Parallel} -- three calls, one turn", FUNCTION_CALLING)


class ConstrainedDecoding(unittest.TestCase):
    def test_five_candidates_two_survive(self):                                        # line 89
        self.assertEqual(N["candidates"], 5)
        self.assertEqual(N["survivors"], ["2", '"'])
        self.assertEqual(N["masked"], [" the", "}", " Article"])
        self.assertEqual(len(N["survivors"]) + len(N["masked"]), N["candidates"])

    def test_scores_are_the_slides(self):
        rows = re.findall(r"\\texttt\{(.*?)\}\s*&\s*\$(-[\d.]+)\$\s*&\s*\$(-[\d.]+|-\\infty)\$", STRUCTURED.replace("\\}", "}"))
        slide = {t.replace("\\ ", "").strip(): (float(a), b) for t, a, b in rows}
        self.assertEqual(len(slide), 5)
        for tok, score in C.CANDIDATES:
            before, after = slide[tok.strip()]
            self.assertEqual(before, score)
            # after the mask the survivors keep their score, the rest are -infinity
            self.assertEqual(after, str(score) if C.LEGAL_NEXT.fullmatch(tok) else "-\\infty")

    def test_the_prefix_is_eighteen(self):
        self.assertTrue(C.PREFIX.endswith('"18'))


class CitedFigures(unittest.TestCase):
    def test_apibench_adds_up(self):
        self.assertEqual(N["apibench_total"], 94 + 626 + 925)
        self.assertEqual(N["apibench_total"], 1645)
        for n in ("$94$", "$626$", "$925$", "$1{,}645$"):
            self.assertIn(n, FUNCTION_CALLING)

    def test_format_reliability_example(self):
        self.assertEqual(N["q_format_k"], round(0.98 ** 10, 2))
        self.assertAlmostEqual(0.98 ** 10, 0.8171, places=3)
        self.assertIn("$q = 0.98$", STRUCTURED)
        self.assertIn(f"$0.98^{{10}} = {N['q_format_k']}$", STRUCTURED)

    def test_sprint_frame_uses_the_cache_ratio(self):
        self.assertIn(f"about ${N['cache_ratio']}\\times$ as much", FUNCTION_CALLING)

    def test_schema_cost_example(self):
        self.assertEqual(N["schema_billed"], 400 * 10)
        self.assertIn("$400$-token schema block over a $10$-step", FUNCTION_CALLING)
        self.assertIn("$4{,}000$ billed input tokens", FUNCTION_CALLING)

    def test_magesh_range_and_vocabulary(self):
        self.assertIn(f"${C.MAGESH['low_percent']}$--${C.MAGESH['high_percent']}\\%$ hallucination", STRUCTURED)
        self.assertIn("past $100{,}000$ tokens", STRUCTURED)
        self.assertEqual(C.VOCAB_OVER, 100000)

    def test_project_corpus_size_is_course_maps(self):
        course_map = (ROOT / "course-map.md").read_text()
        self.assertIn(f"{C.PROJECT_ARTICLE_IDS:,} articles", course_map)
        self.assertIn(f"$\\{C.PROJECT_DOCUMENTS}$".replace("\\", ""), FUNCTION_CALLING)   # "$25$ documents"


class Automaton(unittest.TestCase):
    """Sections 13-14: the machine for an article identifier, its index, and the nesting a stack remembers."""
    PATTERN = re.compile(r'"[0-9]+"')

    def legal_by_regex(self, prefix, token):
        """Another way: a token is legal if prefix+token can still be completed to a full match of "digits"."""
        return any(self.PATTERN.fullmatch(prefix + token + tail) for tail in ("", '"', "0", '0"', "00", '00"'))

    PREFIX_OF = {"q0": "", "q1": '"', "q2": '"18', "q3": '"18"'}

    def test_states_are_the_text_so_far(self):                                         # lines 96, 97
        for q, prefix in self.PREFIX_OF.items():
            self.assertEqual(C.dfa_run(prefix), q)
        self.assertEqual(N["dfa_walk"], ["q0", "q1", "q2", "q2", "q2", "q3"])           # "182" walked: stays in q2 on digits
        self.assertEqual(N["after_18"], "q2")                                          # line 88: after "18" we are in q2

    def test_allowed_sets(self):                                                       # lines 97, 102
        self.assertEqual(N["dfa_allowed"], {"q0": ['"'], "q1": ["digit"], "q2": ['"', "digit"], "q3": []})
        for q, prefix in self.PREFIX_OF.items():
            for d in "0123456789":
                self.assertEqual("digit" in N["dfa_allowed"][q], self.legal_by_regex(prefix, d), (q, d))
            self.assertEqual('"' in N["dfa_allowed"][q], self.legal_by_regex(prefix, '"'), q)

    def test_accepts(self):
        for w, ok in N["dfa_accepts"].items():
            self.assertEqual(ok, bool(self.PATTERN.fullmatch(w)), w)
        self.assertEqual(N["dfa_accepts"], {'"182"': True, '"': False, '""': False, '"18': False})

    def test_the_index_is_a_lookup_per_state(self):                                    # line 99
        for q, prefix in self.PREFIX_OF.items():
            self.assertEqual(N["toy_index"][q], [t for t in C.TOY_VOCAB if self.legal_by_regex(prefix, t)], q)
        self.assertEqual(N["toy_index"]["q3"], [])
        # the state's set is the same however the state was reached (line 97): '"18' and '"7' are both q2
        self.assertEqual(C.dfa_run('"7'), C.dfa_run('"18'))

    def test_the_mask_depends_on_what_was_written(self):                               # line 86
        for q in ("q1", "q2"):
            want = [int(self.legal_by_regex(self.PREFIX_OF[q], t)) for t, _ in C.CANDIDATES]
            self.assertEqual(N["masks"][q], want, q)
        self.assertEqual(N["masks"]["q2"], [1, 1, 0, 0, 0])                            # lines 89: two survive after "18"
        self.assertEqual(N["masks"]["q1"], [1, 0, 0, 0, 0])                            # right after the opening quote the closing one is illegal
        self.assertNotEqual(N["masks"]["q1"], N["masks"]["q2"])
        self.assertEqual([t for (t, _), m in zip(C.CANDIDATES, N["masks"]["q2"]) if m], N["survivors"])

    def test_nesting_needs_a_stack(self):                                              # lines 104-107
        text = C.NEST
        self.assertEqual(json.loads(text), {"a": {"b": [1, 2]}})                        # valid JSON, nested three deep
        stacks, pairs = N["nest_stacks"], N["nest_pairs"]
        depth, expect = 0, []
        for ch in text:
            depth += ch in "{[" ; depth -= ch in "}]"
            expect.append(depth)
        self.assertEqual([len(x) for x in stacks], expect)
        self.assertEqual(N["nest_depth"], max(expect))
        self.assertEqual(N["nest_depth"], 3)
        self.assertEqual(stacks[-1], "")                                               # everything closed
        self.assertEqual(len(pairs), 3)
        for i, j in pairs:
            self.assertEqual({text[i], text[j]} in ({"{", "}"}, {"[", "]"}), True)
        # the pairs are nested, not crossing: the first-opened is closed last
        self.assertEqual([i for i, _ in pairs], sorted(i for i, _ in pairs))
        self.assertEqual(pairs[0][1], len(text) - 1)

    def test_years(self):
        self.assertEqual(N["willard_year"], 2023)
        self.assertEqual(N["magesh_year"], 2024)


class Citations(unittest.TestCase):
    """Sections 15-16."""
    def test_the_perfect_json_that_cites_nothing(self):                                # line 112
        import corpus
        self.assertFalse(N["art_999_exists"])
        self.assertEqual(N["articles"], 581)
        self.assertEqual(json.loads('{"article_id": "999", "quote": "..."}')["article_id"], "999")
        self.assertNotIn("999", corpus.ARTICLES)

    def test_article_183_exists_but_states_no_hours(self):                             # line 115
        import corpus
        text = corpus.fetch_article("183")
        self.assertTrue(N["art_183_exists"])
        self.assertEqual(N["notools_hours"], ["24", "36"])                              # the claim made with 183
        for h in N["notools_hours"]:
            self.assertNotRegex(text, rf"\b{h}\b")
        self.assertIn("Art. 183", N["notools_claim"])
        self.assertTrue(all(h in N["notools_claim"] for h in N["notools_hours"]))
        answer = json.loads((C.TRACES / "q2_under18_notools.json").read_text())["answer"]
        self.assertIn(N["notools_claim"], answer.replace("**", ""))

    def test_the_enum_is_all_the_identifiers(self):                                    # lines 113, 120, 121
        import corpus
        e = N["enum_ids"]
        self.assertEqual(e["count"], 581)
        self.assertEqual((e["first"], e["last"]), (["1", "2", "3"], "581"))
        self.assertEqual(sorted(corpus.ARTICLES, key=int)[:3], e["first"])
        self.assertEqual(max(int(a) for a in corpus.ARTICLES), 581)


class Narration(unittest.TestCase):
    """The spoken numbers are the tested ones."""
    def line(self, n):
        return re.search(rf"^{n}\. \*\*(.+)\*\*\s*$", NARRATION, re.M)[1]

    def test_spoken_numbers(self):
        self.assertIn("besh yuz sakson bir modda", self.line(30))                      # 581
        self.assertIn("bir ming ikki yuz token", self.line(63))                        # 1,200
        self.assertIn("besh yarim marta", self.line(65))                               # 5.5
        self.assertIn("yetti qadamli", self.line(54))                                  # 7
        self.assertIn("bir ming bir yuz sakson ikkinchi", self.line(59))               # 1182
        self.assertIn("toʻqqiz yuz toʻqson toʻqqiz", self.line(112))                   # 999
        self.assertIn("nol butun mingdan besh yuz toʻqson toʻqqiz", self.line(72))     # 0.599
        self.assertIn("ikki ming yigirma uchinchi", self.line(94))                     # 2023
        self.assertIn("ikki ming yigirma toʻrtinchi", self.line(122).lower())                  # 2024
        self.assertIn("besh yuz sakson bir", self.line(112))                           # 581
        self.assertIn("bir ming bir yuz sakson ikkinchi", self.line(59))


class UKLaw(unittest.TestCase):
    """The English video runs on UK law (instructor, 2026-10-17): every UK number and id it says or shows, recomputed from the
    UK corpus and the UK recorded runs, and the spoken words of narration/m7_lecture02_en.md."""
    U = N["uk"]

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(ROOT / "agents/class_agent"))
        import corpus_uk
        import agent
        cls.corpus, cls.agent = corpus_uk, agent
        cls.runs = {n: json.loads((C.TRACES_UK / f"{n}.json").read_text()) for n in ("q1_week", "q2_under18", "q2_under18_notools", "q3_min_wage")}

    def line(self, n):
        return re.search(rf"^{n}\. \*\*(.+)\*\*\s*$", EN_BODY, re.M)[1]

    def test_118_provisions_and_the_one_that_does_not_exist(self):
        self.assertEqual(self.U["articles"], 118)                                        # lines 30, 112
        self.assertEqual(self.U["articles"], len(self.corpus.ARTICLES))
        self.assertEqual(len((ROOT / "agents/class_agent/data/uk_working_time.jsonl").read_text(encoding="utf-8").splitlines()), 118)
        self.assertNotIn(self.U["missing_id"], self.corpus.ARTICLES)                     # WTR 99: the WTR ends well before 99
        self.assertFalse(self.U["art_1182_exists"] or self.U["art_999_exists"])
        reply = self.agent.act(self.corpus.FETCH, self.U["missing_id"], self.corpus)     # line 59: the real failure reply
        self.assertEqual(reply, "there is no provision WTR 99")
        self.assertIn("one hundred eighteen provisions", self.line("30"))
        self.assertIn("one hundred eighteen provisions", self.line("112"))
        self.assertIn("there is no regulation ninety-nine", self.line("59"))
        self.assertIn('"there is no provision WTR 99"', self.line("59"))
        self.assertIn("regulation ninety-nine", self.line("112"))

    def test_the_first_search_of_the_under_18_run_lists_wtr_4_and_wtr_5a(self):         # line 50
        q2 = self.runs["q2_under18"]["trace"]
        listed = re.findall(r"^((?:WTR|NMWA) \w+):", q2[0]["observation"], re.M)
        self.assertEqual(self.U["q2_listed"], listed)
        self.assertEqual(listed[:2], ["WTR 4", "WTR 5A"])
        fetches = [(s["step"], re.search(r"fetch\[(.*)\]", s["model"])[1]) for s in q2 if "Action: fetch[" in s["model"]]
        self.assertEqual(fetches, [(2, "WTR 4"), (3, "WTR 5A"), (5, "WTR 2")])           # the third fetch came after a search
        self.assertEqual((self.U["q2_fetched"], self.U["q2_fetch_steps"]), (["WTR 4", "WTR 5A"], [2, 3]))
        self.assertTrue(set(self.U["q2_fetched"]) <= set(listed))                        # nothing waited on a fetch result
        self.assertNotIn("WTR 2", listed)                                                # the later one did depend on a search
        line = self.line("50")
        self.assertIn("steps two and three", line)
        self.assertIn("regulation four and regulation five A", line)

    def test_without_tools_wtr_5_with_tools_wtr_5a(self):                                # lines 43, 115
        nt, wt = self.runs["q2_under18_notools"]["answer"], self.runs["q2_under18"]["answer"]
        self.assertEqual(self.U["q2_cites_no_tools"], ["WTR 4(1)", "WTR 4(2)", "WTR 5(1)", "WTR 2", "WTR 5A(1)"])
        self.assertEqual(self.U["q2_cited_no_tools"], ["WTR 2", "WTR 4", "WTR 5", "WTR 5A"])
        self.assertEqual(self.U["q2_cited_with_tools"], ["WTR 2", "WTR 4", "WTR 5A"])
        self.assertIn("WTR 5A(1)", wt)
        self.assertNotIn("WTR 5", re.sub(r"WTR 5A", "", wt))                              # the agent that read never cited regulation five
        self.assertEqual(self.U["notools_hours"], ["48", "40"])                          # the numbers were right
        self.assertEqual(self.U["notools_claim"], "written agreement to opt out")
        self.assertIn("**written agreement to opt out** [WTR 5(1)]", nt)                  # the opt-out is backed by 5(1)
        self.assertEqual((self.U["notools_bad"], self.U["notools_bad_cite"]), ("WTR 5", "WTR 5(1)"))

    def test_regulation_5_paragraph_1_is_repealed_it_exists_and_states_nothing(self):    # line 115
        self.assertTrue(self.U["art_183_exists"])
        self.assertIn("WTR 5", self.corpus.ARTICLES)
        first = self.corpus.ARTICLES["WTR 5"]["text"].splitlines()[0]
        self.assertRegex(first, r"^\(1\)( \.)+$")                                         # only dots
        line = self.line("115")
        self.assertIn("regulation five, paragraph one", line)
        self.assertIn("only dots are left", line)
        self.assertIn("regulation five A", self.line("43"))
        self.assertIn("cited regulation five,", self.line("43"))

    def test_the_minimum_wage_run_has_four_steps(self):                                  # line 54
        self.assertEqual(self.U["q3_steps"], len(self.runs["q3_min_wage"]["trace"]))
        self.assertEqual(self.U["q3_steps"], 4)
        self.assertIn("four-step minimum-wage run", self.line("54"))

    def test_the_first_search_and_the_weekly_limit(self):                                # lines 6, 57, 3
        q1 = self.runs["q1_week"]
        self.assertEqual(self.U["q1_first_query"], "maximum weekly working time")
        self.assertIn(f'query "{self.U["q1_first_query"]}"', self.line("6"))
        self.assertEqual(C.CALLS_UK["ok"]["query"], self.U["q1_first_query"])
        self.assertEqual(self.U["week_hours"], "48")
        self.assertIn("average of 48 hours", q1["answer"])
        self.assertIn("forty-eight hours", self.line("57"))
        self.assertIn("regulation four", self.line("3"))
        self.assertIn("fetch[WTR 4]", q1["trace"][1]["model"])
        self.assertIn("WTR 4", self.corpus.ARTICLES)

    def test_the_document_list_and_the_spellings(self):                                  # lines 21, 25
        self.assertEqual(C.DOCS_SHOWN_UK, ["WTR", "NMWA"])
        self.assertEqual(C.DOCS_SHOWN_UK, sorted({a["code"] for a in self.corpus.ARTICLES.values()}, key=lambda c: -ord(c[0])))
        self.assertEqual(self.U["call_problems"], {"ok": [], "no_query": ["query is required"], "query_is_number": ["query must be a string"],
                                                   "code_off_list": ["code must be one of the listed values"]})
        self.assertEqual((self.U["spellings_en"], self.U["spellings_known"]), (3, 1))     # three spellings, one recognised: "misses two"
        for sp in C.SPELLINGS_UK:
            self.assertIn(f'"{sp}"', self.line("25"))
        self.assertEqual(C.KNOWN_SPELLING_UK, "WTR")
        self.assertIn("recognises only one and misses two", self.line("25"))

    def test_the_identifiers_of_the_list(self):                                          # lines 113, 120
        ids = list(self.corpus.ARTICLES)
        self.assertEqual(self.U["enum_ids"], {"count": 118, "first": ["WTR 1", "WTR 2", "WTR 3"], "last": "NMWA 56"})
        self.assertEqual((ids[:3], ids[-1], len(ids)), (self.U["enum_ids"]["first"], "NMWA 56", 118))

    def test_the_token_step_walks_a_regulation_number(self):                             # lines 88, 89, 92, 96
        self.assertEqual(C.PREFIX_UK, '{"regulation": "11')
        self.assertEqual(self.U["after_18"], "q2")                                       # inside a digit string
        self.assertEqual(self.U["dfa_walk"], ["q0", "q1", "q2", "q2", "q3"])             # "11" then the closing quote
        self.assertEqual(self.U["dfa_accepts"], {'"11"': True, '"': False, '""': False, '"1': False})
        self.assertEqual(self.U["regs_after_prefix"], ["WTR 11"])                         # no id continues "11": the list leaves only the quote
        self.assertEqual([i for i in self.corpus.ARTICLES if re.fullmatch(r"WTR 11\d+", i)], [])
        self.assertEqual(self.corpus.ARTICLES["WTR 11"]["title"], "Weekly rest period")
        self.assertEqual(self.U["survivors"], ["2", '"'])
        self.assertEqual(self.U["masked"], [" the", "}", " Regulation"])
        self.assertEqual([c[2] for c in self.U["candidate_scores"]], [-0.4, -1.9, "-inf", "-inf", "-inf"])   # scores are the slide's
        self.assertEqual(self.U["toy_index"], {"q0": ['"'], "q1": ["2", "11"], "q2": ['"', "2", "11"], "q3": []})
        self.assertIn('written "eleven"', self.line("88"))
        self.assertIn('after "eleven"', self.line("92"))
        self.assertIn('the word "Regulation"', self.line("89"))
        self.assertIn("a regulation number", self.line("96"))

    def test_the_english_file_has_the_same_lines_and_no_labor_code(self):
        ids = lambda t: re.findall(r"^(\d+[a-z]?)\. \*\*", t, re.M)
        self.assertEqual(ids(EN_BODY), ids(NARRATION))                                   # one video, the same line numbers
        self.assertEqual(len(ids(EN_BODY)), 127)
        spoken = "\n".join(re.findall(r"^\d+[a-z]?\. \*\*(.+)\*\*\s*$", EN_BODY, re.M))
        for word in ("Art.", "Article", "article", "Labor", "Labour Code", "182", "581", "415", "183", "1182", "Mehnat", "modda"):
            self.assertNotIn(word, spoken, word)
        for word in ("Art.", "Article", "Labor", "182", "581", "415", "183", "1182", "999", "Mehnat", "modda", "traces/q"):   # the visual notes too
            self.assertNotIn(word, EN_BODY, word)


class ScreenText(unittest.TestCase):
    """The words and code on screen are labels (the studio lists them); a $name in a label is data the scene fills.
    LABELS: every Module 7 label this lecture shows (narration/labels.yaml, read off its scenes by screen_labels)."""
    LABELS = SL.shown(2)
    FILES = sorted(HERE.parent.glob("m7_lecture02_s[0-9][0-9].py")) + [HERE.parent / "m7_lecture02_kit.py"]

    @staticmethod
    def placeholders(text):
        return {m["named"] or m["braced"] for m in string.Template.pattern.finditer(text) if m["named"] or m["braced"]}

    # Code snippets that show a Labor Code id in Uzbek (the form is left as written) and the UK id in English: the English form
    # takes the id as a placeholder the scene fills from FACT; the Uzbek form has none (it is the Labor Code's literal).
    UK_ONLY = LB.LABOR_CODE_LITERAL                                # the one list; labels.py checks it too

    def test_a_label_has_the_same_placeholders_in_every_language(self):
        self.assertTrue(self.LABELS)
        for key, forms in self.LABELS.items():
            sets = {lang: self.placeholders(f if isinstance(f, str) else "\n".join(f)) for lang, f in forms.items()}
            if key in self.UK_ONLY:                                    # the Uzbek form's placeholders are a subset of the English form's
                self.assertTrue(sets["uz"] <= sets["en"], f"{key}: {sets}")
                continue
            self.assertEqual(len({frozenset(s) for s in sets.values()}), 1, f"{key}: {sets}")

    def test_a_label_with_placeholders_is_filled_with_exactly_those(self):
        seen = 0
        for path in self.FILES:
            tree = ast.parse(path.read_text())
            filled = {}                                           # id of the label() call -> keywords the fill passes
            for n in ast.walk(tree):
                if isinstance(n, ast.Call) and getattr(n.func, "id", None) == "fill":
                    lab = n.args[0]
                    self.assertTrue(isinstance(lab, ast.Call) and getattr(lab.func, "id", None) == "label"
                                    and isinstance(lab.args[0], ast.Constant), f"{path.name}:{n.lineno}: fill() of a computed label")
                    self.assertTrue(all(k.arg for k in n.keywords), f"{path.name}:{n.lineno}: fill(**...)")
                    key = lab.args[0].value
                    self.assertIn(key, self.LABELS, f"{path.name}:{n.lineno}: {key}")
                    want = self.placeholders(self.LABELS[key]["en"])
                    self.assertEqual({k.arg for k in n.keywords}, want, f"{path.name}:{n.lineno}: fill({key})")
                    filled[id(lab)] = key
                    seen += 1
            for n in ast.walk(tree):
                if isinstance(n, ast.Call) and getattr(n.func, "id", None) == "label" and n.args \
                        and isinstance(n.args[0], ast.Constant) and n.args[0].value in self.LABELS:
                    key = n.args[0].value
                    if self.placeholders(self.LABELS[key]["en"]):
                        self.assertIn(id(n), filled, f"{path.name}:{n.lineno}: {key} has placeholders but is not filled")
        self.assertGreater(seen, 10)

    def test_every_screen_label_is_used(self):
        used = {n.args[0].value for path in self.FILES for n in ast.walk(ast.parse(path.read_text()))
                if isinstance(n, ast.Call) and getattr(n.func, "id", None) == "label" and n.args and isinstance(n.args[0], ast.Constant)}
        self.assertEqual(sorted(k for k in SL.own(2) if k.startswith("m7l2_scr_") and k not in used), [])


if __name__ == "__main__":
    unittest.main()
