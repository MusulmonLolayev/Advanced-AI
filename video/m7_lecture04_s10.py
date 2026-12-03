"""Module 7, Lecture 4, section 10 (Part 0) — when is a second agent worth it? Lines 10.54-10.59.
Numbers (test_l04.py): N["p_draft"] / N["p_catch"] / N["p_retry"] (0.80 / 0.90 / 0.80), N["with_verifier"] (0.94), N["p_catch_pause"] (0.70),
N["with_weaker_verifier"] (0.91; 0.912 exact; derived from the slide's formula), N["questions_before_adding"] (3), N["sprint_verifier"] (3).
The rates are the slide's assumptions; the real verifier is recording R3 (Sprint 3 / Lecture 8's harness)."""
from m7_lecture04_kit import *
from scene_pieces import run_section


class S10Worth(Scene7):
    def construct(self):
        run_section(self, "m7_lecture04", 10)


SCENES = ["S10Worth"]
