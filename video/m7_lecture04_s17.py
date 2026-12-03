"""Module 7, Lecture 4, section 17 (Part 1) — retry, fallback, escalate, and the human. Lines 17.88-17.93.
Numbers: N["retry_limit"] = 2 (the slide's diagram, test_l04.py). The slide's flow is drawn; a recorded run of it (a rejection, up to two retries, an abstention) is recording R6."""
from m7_lecture04_kit import *
from scene_pieces import run_section


class S17Retry(Scene7):
    def construct(self):
        run_section(self, "m7_lecture04", 17)


SCENES = ["S17Retry"]
