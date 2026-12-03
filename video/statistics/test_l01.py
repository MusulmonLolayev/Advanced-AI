"""Unit tests for the Lecture 1 numbers the video draws beside its labels.

A label is words only (narration/labels.yaml); every number set next to one comes from
raw/l01_numbers.json or raw/v01_numbers.json, written by capture_l01.py / capture_v01.py. Each test
recomputes the value from the raw inputs where it can, and checks it against what the slides
(statistics/lectures/lecture01_*.tex) and the narration (narration/lecture01.md) say.
    uv run python -m unittest discover -s statistics -p 'test_l01.py'
"""
import json
import unittest
from pathlib import Path

import numpy as np

RAW = Path(__file__).parent / "raw"
L = json.loads((RAW / "l01_numbers.json").read_text())
V1 = json.loads((RAW / "v01_numbers.json").read_text())
A = json.loads((RAW / "l01_arrays.json").read_text())
SAL = np.loadtxt(RAW / "v01_salaries.txt")


class Section1Data(unittest.TestCase):
    def test_height_example(self):
        self.assertEqual(L["height_example"], 172.4)          # read off the ruler, then 172.43


class Section2And3Salaries(unittest.TestCase):
    def test_sample_size(self):
        self.assertEqual(len(SAL), 600)
        self.assertEqual(sum(L["hist_counts"]), len(SAL))

    def test_more_than_half(self):
        counts, _ = np.histogram(SAL, bins=L["hist_edges"])
        self.assertEqual(counts.tolist(), L["hist_counts"])
        self.assertEqual(L["hist_counts"][1], 311)             # $40k-$60k: 311 of 600
        self.assertGreater(2 * L["hist_counts"][1], len(SAL))

    def test_hands_on_edge(self):
        self.assertEqual(L["above_80k_edge"], 80_000.0)
        self.assertEqual(L["above_80k"], int((SAL >= L["above_80k_edge"]).sum()))


class Section4Mean(unittest.TestCase):
    def test_nine_below_mean(self):
        nine = V1["nine"]
        self.assertEqual(V1["nine_below"], sum(x < sum(nine) / len(nine) for x in nine))
        self.assertEqual((V1["nine_below"], len(nine)), (6, 9))    # 6/9 earn less than the mean

    def test_people(self):
        self.assertEqual(V1["n_emp"], len(SAL))


class Section5Typo(unittest.TestCase):
    def test_one_typo(self):
        diff = [(a, b) for a, b in zip(L["five"], L["five_typo"]) if a != b]
        self.assertEqual(diff, [(52, 520)])                    # a dropped decimal point


class Section7Bottles(unittest.TestCase):
    def test_settings(self):
        self.assertEqual((L["bottle_target"], L["bottle_tol"], L["bottles"]), (500.0, 5.0, 1000))
        self.assertEqual(L["bottle_sd"], {"A": 2.0, "B": 4.0})
        self.assertEqual(L["bottle_spread_ratio"], 2.0)

    def test_limits_in_standard_deviations(self):
        for m, want in (("A", 2.5), ("B", 1.25)):
            self.assertEqual(L[f"bottle_{m}_limits_sd"], L["bottle_tol"] / L["bottle_sd"][m])
            self.assertEqual(L[f"bottle_{m}_limits_sd"], want)

    def test_rejected(self):
        lo, hi = L["bottle_target"] - L["bottle_tol"], L["bottle_target"] + L["bottle_tol"]
        for m, want in (("A", 11), ("B", 210)):
            f = np.array(A[f"fills_{m}"])
            self.assertEqual(len(f), L["bottles"])
            self.assertEqual(int(((f < lo) | (f > hi)).sum()), want)
            self.assertEqual(L[f"bottle_{m}_rejected"], want)
        self.assertEqual(L["bottle_ratio"], round(210 / 11))   # waste ×19

    def test_teaser_outlier(self):
        self.assertEqual(V1["nine"][-1], 88)                   # with and without 88


class Section8Quartiles(unittest.TestCase):
    def test_no_low_outlier(self):
        self.assertEqual(L["fence_lo"], L["q1"] - 1.5 * L["iqr"])
        self.assertEqual((min(L["nine"]), L["fence_lo"]), (31, 15.25))
        self.assertGreater(min(L["nine"]), L["fence_lo"])

    def test_branch_c_iqr(self):
        c = L["branches"][2]
        self.assertEqual(c["name"], "C")
        self.assertEqual(round(c["q3x"] - c["q1x"], 1), round(c["iqrx"], 1))
        self.assertEqual(round(c["iqrx"], 1), 19.9)


class Section12Birthdays(unittest.TestCase):
    def test_pairs(self):
        self.assertEqual(L["bday_first_over_half"], 23)
        self.assertEqual(L["bday_pairs_23"], 23 * 22 // 2)
        self.assertEqual(L["bday_first_over_half"] - 1, 22)    # me against the 22 others

    def test_hands_on_class(self):
        self.assertEqual(L["bday_class"], 30)
        self.assertGreater(L["bday"]["30"], 0.5)


class Section14Spam(unittest.TestCase):
    def test_training_share(self):
        s = L["spam_train"]
        self.assertEqual((s["spam"], s["emails"]), (9, 10))
        self.assertEqual(round(100 * s["spam"] / s["emails"]), 90)   # the slide's 90 %


class Draft4AddedLines(unittest.TestCase):
    """The lines added for depth (narration draft 4)."""
    def test_mean_above_median(self):                                   # §5 7a
        self.assertEqual((L["sal_mean_k"], L["sal_median_k"]), (51.6, 47.7))
        self.assertGreater(L["sal_mean"], L["sal_median"])

    def test_squares_weigh_more(self):                                  # §6 6a
        self.assertTrue(2 < L["sq_ratio"]["dist"] < 2.5)                # "just over twice"
        self.assertGreater(L["sq_ratio"]["square"], 5)                  # "more than five times"
        self.assertEqual((L["car_sq"][0], L["car_sq"][2]), (144.0, 25.0))

    def test_limits_in_sds(self):                                       # §7 3a, 4a
        self.assertEqual(L["bottle_tol"] / L["bottle_sd"]["A"], 2.5)
        self.assertEqual(L["bottle_tol"] / L["bottle_sd"]["B"], 1.25)

    def test_q3_by_position(self):                                      # §8 6a
        self.assertEqual(L["q3_huge"], L["q3"])

    def test_dice(self):                                                # §10 6a, §11 9a
        self.assertEqual(L["p_three_evens"], "1/8")
        self.assertEqual(round(L["no_six_4"], 2), 0.48)
        self.assertEqual(round(L["at_least_one_six_4"], 2), 0.52)

    def test_birthday_product(self):                                    # §12 5a
        self.assertEqual(L["bday_last_factor_23"], 343)
        p = np.prod([(365 - k) / 365 for k in range(23)])
        self.assertAlmostEqual(1 - p, L["bday"]["23"])

    def test_positions(self):                                           # §5 2a
        self.assertEqual(((5 + 1) // 2, (9 + 1) // 2), (3, 5))


class Draft4Illustrations(unittest.TestCase):
    """§10 6a's strip of rolls and §14 5a's settling share (illustrations from fixed seeds)."""
    def test_roll_strip(self):
        r = L["roll_strip"]
        self.assertEqual(len(r), 24)
        self.assertEqual(L["roll_strip_evens"], sum(x % 2 == 0 for x in r))
        self.assertEqual(L["roll_strip_evens"], len(r) // 2)                # "about half"
        run = best = 0
        for x in r:
            run = run + 1 if x % 2 == 0 else 0
            best = max(best, run)
        self.assertEqual(best, 3)                                            # a run of three evens

    def test_rain_share_settles(self):
        s = L["rain_share"]
        self.assertEqual((s["days"][0], s["days"][-1]), (1, 10_000))
        early = s["share"][s["days"].index(10)]
        self.assertGreater(abs(early - s["p"]), 0.05)                        # ten days: risky
        self.assertLess(abs(s["share"][-1] - s["p"]), 0.01)                  # ten thousand: settled


class AuditSlideNumbers(unittest.TestCase):
    """Slide numbers that had no test (audit 2026-11-12): each is recomputed from the raw inputs."""
    def test_payroll_mean_median(self):                                 # slides "average $52k", "below $48k"
        self.assertEqual(round(SAL.mean()), 51_613)
        self.assertEqual(round(float(np.median(SAL))), 47_697)
        self.assertEqual((round(SAL.mean() / 1000), round(float(np.median(SAL)) / 1000)), (52, 48))
        self.assertEqual((round(SAL.min()), round(SAL.max())), (27_092, 151_117))
        self.assertAlmostEqual((SAL.max() - SAL.min()) / 7, 17_718, delta=1)   # 124/7 ~ 17.7 -> $20k

    def test_class_percentages(self):                                   # the frequency table's "%" column
        counts, _ = np.histogram(SAL, bins=L["hist_edges"])
        self.assertEqual([round(100 * c / 600, 1) for c in counts], [26.0, 51.8, 14.8, 5.3, 1.2, 0.5, 0.3])
        self.assertEqual(round(100 * L["p_40_60k"]), 52)                 # section 14: "about fifty-two percent"

    def test_payroll_total(self):                                       # s3b: "just under thirty-one million"
        self.assertLess(600 * round(SAL.mean(), 0), 31_000_000)
        self.assertGreater(600 * round(SAL.mean(), 0), 30_900_000)

    def test_drinkers(self):                                            # slide "When the mean misleads"
        d = np.loadtxt(RAW / "v01_drinkers.txt")
        self.assertEqual(len(d), 50)
        self.assertEqual((round(d.mean()), round(float(np.median(d)))), (50_627, 47_323))
        after = np.append(d, V1["billionaire"])
        self.assertEqual(round(after.mean()), 2_941_226_105)
        self.assertEqual(round(float(np.median(after))), 47_761)
        # section 4 s5b says "four hundred dollars"; the median really moved by 438
        self.assertEqual(round(float(np.median(after) - np.median(d))), 438)

    def test_anscombe_summary(self):                                    # slide: mean 9.0 / 7.50, var 11.0, r 0.816, y = 3 + 0.5x
        for name, q in L["anscombe"].items():
            x, y = np.array(q["x"]), np.array(q["y"])
            self.assertEqual(len(x), 11)
            self.assertAlmostEqual(x.mean(), 9.0)
            self.assertAlmostEqual(y.mean(), 7.50, places=2)
            self.assertAlmostEqual(x.var(ddof=1), 11.0)
            self.assertAlmostEqual(np.corrcoef(x, y)[0, 1], 0.816, delta=0.001)   # IV is 0.8165
            slope, icpt = np.polyfit(x, y, 1)
            self.assertAlmostEqual(slope, 0.5, places=2)
            self.assertAlmostEqual(icpt, 3.00, places=2)
        x = np.array(L["anscombe"]["I"]["x"])
        self.assertEqual(round(float(np.sqrt(x.var(ddof=1))), 1), 3.3)  # "std = 3.3"
        self.assertEqual(round(0.816 ** 2, 2), 0.67)                    # "R^2 = 0.67"

    def test_branch_medians(self):                                      # section 8 line 10
        for b, want in zip(L["branches"], (11.8, 17.7, 29.5)):
            self.assertEqual(round(float(np.median(A[f"waits_{b['name']}"])), 1), want)
        iqrs = [b["iqrx"] for b in L["branches"]]
        self.assertEqual(iqrs.index(max(iqrs)), 2)                      # C is the most variable

    def test_nine_salaries_by_formula(self):                            # slide: Q1 40, Q3 56.5, IQR 16.5, fence 81.25
        nine = sorted(L["nine"])
        self.assertEqual(sum(nine), 453)
        lo, hi = nine[:4], nine[5:]
        q1, q3 = float(np.median(lo)), float(np.median(hi))
        self.assertEqual((q1, nine[4], q3, q3 - q1), (40.0, 47, 56.5, 16.5))
        self.assertEqual(q3 + 1.5 * (q3 - q1), 81.25)
        self.assertEqual([x for x in nine if x > 81.25], [88])

    def test_commute_variances(self):                                   # slide: 0.5 and 84.5
        for xs, want in ((L["bus"], 0.5), (L["car"], 84.5)):
            self.assertEqual(float(np.var(xs, ddof=1)), want)
            self.assertEqual(float(np.mean(xs)), 30.0)

    def test_birthday_values(self):                                     # slide 0.507; narration 12 / 51 / 97 / 99.9 / 71 %
        def p(n):
            return 1 - float(np.prod([(365 - k) / 365 for k in range(n)]))
        self.assertEqual(round(p(23), 3), 0.507)
        self.assertEqual([round(100 * p(n)) for n in (10, 23, 30, 50)], [12, 51, 71, 97])
        self.assertGreater(p(70), 0.999)
        self.assertEqual(min(n for n in range(1, 100) if p(n) > 0.5), 23)
        self.assertEqual(23 * 22 // 2, 253)

    def test_cards_and_die(self):                                       # slide "sixteen out of fifty-two", "thirty-six out of fifty-two"
        self.assertEqual((13 + 4 - 1, 52 - (13 + 4 - 1)), (16, 36))
        self.assertAlmostEqual(0.5 * (1 / 3), 1 / 6)                    # even x ">4" is independent
        self.assertAlmostEqual(0.5 * (1 / 3), 1 / 6)                    # even x "<3" too

    def test_bottle_theory_vs_run(self):                                # slide shows one run of 1000: 11 and 210 (theory 12.4 and 211)
        from math import erf, sqrt
        def out(k):
            return 1 - erf(k / sqrt(2))
        self.assertEqual((round(1000 * out(2.5), 1), round(1000 * out(1.25), 1)), (12.4, 211.3))
        self.assertAlmostEqual(L["bottle_A_rejected"], 1000 * out(2.5), delta=3)
        self.assertAlmostEqual(L["bottle_B_rejected"], 1000 * out(1.25), delta=10)


if __name__ == "__main__":
    unittest.main()
