"""Module 7, Lecture 3 — the opening: what Lecture 2 left (the trace stops fitting) and the two parts of today. Lines 0.0, 0.1."""
from m7_lecture03_kit import *


class S00Opening(Scene7):
    def construct(self):
        card = title_card(label("m7l3_title"), label("m7l3_subtitle"))
        # 0.0: the card, then what the last lecture gave us: a schema, and a constrained shape
        ideas = VGroup(chip(label("tool_schema"), color=GOOD, size=26), chip(label("constrained"), color=HILITE, size=26)
                       ).arrange(RIGHT, buff=0.8).move_to(DOWN * 1.4)
        with self.say("0.0") as (tr, t):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=0.8)
            self.cue(tr, t, {"uz": "Oʻtgan maʼruzada model vositani", "en": "In the last lecture we saw"})
            self.play(card.animate.scale(0.6).to_edge(UP, buff=SAFE + 0.3), run_time=0.7)
            self.cue(tr, t, {"uz": "sxema matn koʻrinishidagi", "en": "a schema turns"})
            self.play(FadeIn(ideas[0], shift=UP * 0.2), run_time=0.5)
            self.cue(tr, t, {"uz": "cheklangan dekodlash", "en": "constrained decoding"})
            self.play(FadeIn(ideas[1], shift=UP * 0.2), run_time=0.5)
        self.clear_all()

        # 0.1: the trace stops fitting; the two parts
        box_ = window_box(3.6, 3.0, name=label("context_window")).move_to(LEFT * 3.6 + UP * 0.2)
        stack = blocks_in(box_[0], 8, color=TRACE)
        stack[-1].set_color(RLRED)
        p0 = chip(label("m7l3_inside"), color=RLBLUE, size=26)
        p1 = chip(label("m7l3_outside"), color=GOOD, size=26)
        VGroup(p0, p1).arrange(DOWN, buff=0.5).move_to(RIGHT * 3.4 + UP * 0.2)
        with self.say("0.1") as (tr, t):
            self.cue(tr, t, {"uz": "iz kontekst oynasiga sigʻmay qoladi", "en": "the trace stops fitting"})
            self.play(FadeIn(box_), LaggedStart(*[FadeIn(b, shift=UP * 0.1) for b in stack], lag_ratio=0.15), run_time=1.6)
            self.cue(tr, t, {"uz": "nolinchi qismda", "en": "in part zero"})
            self.play(FadeIn(p0, shift=LEFT * 0.2), run_time=0.5)
            self.cue(tr, t, {"uz": "birinchi qismda", "en": "in part one"})
            self.play(FadeIn(p1, shift=LEFT * 0.2), run_time=0.5)
        self.clear_all()


SCENES = ["S00Opening"]
