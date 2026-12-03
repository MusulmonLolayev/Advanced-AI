"""Module 7, Lecture 8 — the opening: Lecture 7's closing promise (does any of this work?) and the two parts of today. Lines 0.0, 0.1."""
from m7_lecture08_kit import *


class S00Opening(Scene7):
    def construct(self):
        card = title_card(label("m7l8_title"), label("m7l8_subtitle"))
        # 0.0: the card, then Lecture 7: exact scan, and three indexes that trade recall
        exact = chip(label("exact_scan"), color=GOOD, size=26)
        idx = VGroup(*[chip(k, color=RLBLUE, size=26) for k in ("IVF", "PQ", "HNSW")]).arrange(RIGHT, buff=0.5)
        VGroup(exact, idx).arrange(DOWN, buff=0.6).move_to(DOWN * 1.5)
        with self.say("0.0") as (tr, t):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=0.8)
            self.cue(tr, t, {"uz": "Oʻtgan maʼruzada", "en": "In the last lecture we compared"})
            self.play(card.animate.scale(0.6).to_edge(UP, buff=SAFE + 0.3), run_time=0.7)
            self.cue(tr, t, {"uz": "aniq qidiruv aniq natija beradi", "en": "exact search is exact"})
            self.play(FadeIn(exact, shift=UP * 0.2), run_time=0.5)
            self.cue(tr, t, {"uz": "ay-vi-ef, koʻpaytmali kvantlash va eych-en-es-dablyu", "en": "IVF, PQ and HNSW"})
            self.play(FadeIn(idx, lag_ratio=0.3), run_time=0.8)
        self.clear_all()

        # 0.1: the question the last lecture left, and the two parts
        q = txt(label("m7l8_does_it_work"), size=44, weight=BOLD, color=HEAD_BLUE).move_to(UP * 1.8)
        p0 = chip(label("m7l8_measure_it"), color=RLBLUE, size=30)
        p1 = chip(label("m7l8_attack_it"), color=RLRED, size=30)
        VGroup(p0, p1).arrange(RIGHT, buff=1.0).move_to(DOWN * 0.8)
        with self.say("0.1") as (tr, t):
            self.cue(tr, t, {"uz": "bir savol bilan yakunlangan", "en": "ended with a question"})
            self.play(FadeIn(q, shift=UP * 0.2), run_time=0.8)
            self.cue(tr, t, {"uz": "Nolinchi qismda agentni oʻlchaymiz", "en": "In part zero we measure the agent"})
            self.play(FadeIn(p0), run_time=0.6)
            self.cue(tr, t, {"uz": "Birinchi qismda esa", "en": "In part one we ask"})
            self.play(FadeIn(p1), run_time=0.6)
        self.clear_all()


SCENES = ["S00Opening"]
