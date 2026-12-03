"""Module 7, Lecture 4, section 9 (Part 0) — more agents means more steps. Lines 9.49-9.53.
Numbers (test_l04.py): N["p_step"] = 0.95, N["single_steps"], N["split_steps"] (16), N["rel_single"] / N["rel_split"] (0.54 / 0.44), N["dylan"] (cited: Dylan et al. 2026 on ALFWorld)."""
from m7_lecture04_kit import *
from scene_pieces import run_section


class S09Steps(Scene7):
    def construct(self):
        run_section(self, "m7_lecture04", 9)


SCENES = ["S09Steps"]
