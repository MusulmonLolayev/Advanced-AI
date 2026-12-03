"""Module 7, Lecture 4, section 13 (Part 1) — generative agents: memory as the coordination substrate. Lines 13.71-13.74.
Numbers: N["park"] = {"year": 2023, "agents": 25} (Park et al.; the slide's text, test_l04.py). The slide's mechanism (three scores, reflection) is drawn, not measured."""
from m7_lecture04_kit import *
from scene_pieces import run_section


class S13Generative(Scene7):
    def construct(self):
        run_section(self, "m7_lecture04", 13)


SCENES = ["S13Generative"]
