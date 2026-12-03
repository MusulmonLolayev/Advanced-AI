"""Module 7, Lecture 4, section 1 (Part 0) — why do we need a second agent? Lines 1.2-1.7.
Numbers: N["snippets"] = 40 (the slide's forty retrieved snippets; tested in test_l04.py); the provision and its words come from FACT."""
from m7_lecture04_kit import *
from scene_pieces import run_section


class S01Why(Scene7):
    def construct(self):
        run_section(self, "m7_lecture04", 1)


SCENES = ["S01Why"]
