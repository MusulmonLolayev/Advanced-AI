"""Module 7, Lecture 4, section 8 (Part 0) — why prefix caching inverts the answer. Lines 8.42-8.48.
Numbers (test_l04.py): N["cents_new"], N["cents_cached"], N["price_ratio"], N["single_full"] / N["single_cached"] (6,700 / 40,700), N["sub_full"], N["subs_full"], N["orch_full"],
N["split_full"] / N["split_cached"] (11,700 / 21,300), N["single_cost"] / N["split_cost"] ($0.00113 / $0.00182), N["eval_queries"], N["single_eval"] / N["split_eval"] ($0.56 / $0.91), N["bill_ratio"] (1.6)."""
from m7_lecture04_kit import *
from scene_pieces import run_section


class S08Caching(Scene7):
    def construct(self):
        run_section(self, "m7_lecture04", 8)


SCENES = ["S08Caching"]
