"""Module 7, Lecture 4, section 18 (Part 1) — why this matters: only the verifier pays for itself. Lines 18.94-18.98.
Numbers (test_l04.py): N["bill_ratio"] (1.6), N["rel_split"] / N["rel_single"] (0.44 / 0.54), N["p_draft"] (0.80), N["with_verifier"] (0.94),
N["sprint_verifier"] (3), N["sprint_harness"] (4). The third sprint's verifier is recording R3."""
from m7_lecture04_kit import *
from scene_pieces import run_section


class S18Matters(Scene7):
    def construct(self):
        run_section(self, "m7_lecture04", 18)


SCENES = ["S18Matters"]
