"""Module 7, Lecture 4, section 12 (Part 1) — three frameworks, three abstractions. Lines 12.65-12.70.
Numbers: N["wu_year"] = 2023 (Wu et al.; the slide's reference, test_l04.py). Our pipeline's shape is the slide's (retriever, drafter, verifier, retry edge)."""
from m7_lecture04_kit import *
from scene_pieces import run_section


class S12Three(Scene7):
    def construct(self):
        run_section(self, "m7_lecture04", 12)


SCENES = ["S12Three"]
