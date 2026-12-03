"""Module 7, Lecture 4, section 16 (Part 1) — why do we need failure recovery? Lines 16.84-16.87.
Numbers (test_l04.py): N["p_draft"] (0.80) and N["with_verifier"] (0.94), as in section 10."""
from m7_lecture04_kit import *
from scene_pieces import run_section


class S16Recovery(Scene7):
    def construct(self):
        run_section(self, "m7_lecture04", 16)


SCENES = ["S16Recovery"]
