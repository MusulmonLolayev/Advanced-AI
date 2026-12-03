"""Module 7, Lecture 4 — the closing: lines 99-101 (the narration's "Closing" block, keys 18.99-18.101, since it follows section 18) and the outro.
Numbers: none new (the recap rows are words). The closing card names Lecture 5 (retrieval-augmented generation)."""
from m7_lecture04_kit import *
from scene_pieces import run_section


class S19Closing(Scene7):
    def construct(self):
        run_section(self, "m7_lecture04", 19)


SCENES = ["S19Closing"]
