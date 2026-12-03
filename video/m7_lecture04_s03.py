"""Module 7, Lecture 4, section 3 (Part 0) — the orchestrator and subagent pattern (the slide's diagram). Lines 3.13-3.16. No numbers."""
from m7_lecture04_kit import *
from scene_pieces import run_section


class S03Pattern(Scene7):
    def construct(self):
        run_section(self, "m7_lecture04", 3)


SCENES = ["S03Pattern"]
