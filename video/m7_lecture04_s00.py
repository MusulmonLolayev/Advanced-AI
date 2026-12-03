"""Module 7, Lecture 4 — the opening: what Lecture 3 left (one agent is not enough) and the two parts of today. Lines 0.0, 0.1."""
from m7_lecture04_kit import *
from scene_pieces import run_section


class S00Opening(Scene7):
    def construct(self):
        run_section(self, "m7_lecture04", 0)


SCENES = ["S00Opening"]
