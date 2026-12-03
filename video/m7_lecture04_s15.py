"""Module 7, Lecture 4, section 15 (Part 1) — worked example: the verifier must not search. Lines 15.79-15.83.
Illustrative only (the slide's claim; recording needed R5): a verifier with a search tool goes and finds another provision. No numbers."""
from m7_lecture04_kit import *
from scene_pieces import run_section


class S15NoSearch(Scene7):
    def construct(self):
        run_section(self, "m7_lecture04", 15)


SCENES = ["S15NoSearch"]
