"""Module 7, Lecture 4, section 4 (Part 0) — worked example: retriever, drafter, verifier. Lines 4.17-4.24.
Real: the recorded single-agent run of the question (Q1: its steps and the five candidates of its first search, from traces/ on this law; N["q1_*"] /
N["uk"]), the provision's real text (article_card). Illustrative (dashed frame, recording needed R1-R3): the retriever's own loop, the drafter's
sentence (the slide's), the verifier's verdict."""
from m7_lecture04_kit import *
from scene_pieces import run_section


class S04Worked(Scene7):
    def construct(self):
        run_section(self, "m7_lecture04", 4)


SCENES = ["S04Worked"]
