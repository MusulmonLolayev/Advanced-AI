"""Module 7, Lecture 4, section 11 (Part 1) — why do we need a framework at all? Lines 11.60-11.64. The slide's four points; no numbers."""
from m7_lecture04_kit import *
from scene_pieces import run_section


class S11Framework(Scene7):
    def construct(self):
        run_section(self, "m7_lecture04", 11)


SCENES = ["S11Framework"]
