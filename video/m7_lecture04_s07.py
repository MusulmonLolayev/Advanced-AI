"""Module 7, Lecture 4, section 7 (Part 0) — what does a subagent cost? Lines 7.36-7.41.
Numbers (all recomputed in test_l04.py): N["single_steps"], N["subagents"], N["sub_steps"], N["orch_turns"], N["orch_step"], N["fixed_part"], N["step"],
N["single_fixed_total"], N["single_triangle"], N["single_bill"] (47,400), N["sub_bill"], N["subs_bill"], N["orch_bill"], N["split_bill"] (33,000), N["saving_percent"] (30).
The twelve-step / three-subagent comparison is the slide's model: a measured token count per agent of an orchestrated run is recording R4."""
from m7_lecture04_kit import *
from scene_pieces import run_section


class S07Cost(Scene7):
    def construct(self):
        run_section(self, "m7_lecture04", 7)


SCENES = ["S07Cost"]
