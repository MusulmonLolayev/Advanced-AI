"""Module 7, Lecture 6 — the opening: what Lecture 5 left (the first stage hands over fifty candidates) and the two parts of today. Lines 0.0, 0.1.
Numbers: N["candidates"] 50 (Lecture 5's slides; test_l06.py)."""
from m7_lecture06_kit import *


def pipeline(lit=True):
    first = node(label("first_stage"), color=SPARSE if lit else GREY_B, width=3.0, height=0.9, size=24)
    mid = tagged(N["candidates"], label("m7l6_candidates"), size=24, color=GREY_A, value_color=HILITE)
    cross_ = node(label("cross_encoder"), color=DENSE, width=3.0, height=0.9, size=24)
    row = VGroup(first, mid, cross_).arrange(RIGHT, buff=0.9)
    arrows = VGroup(arrow(first.get_right(), mid.get_left()), arrow(mid.get_right(), cross_.get_left()))
    return VGroup(row, arrows)


class S00Opening(Scene7):
    def construct(self):
        card = title_card(label("m7l6_title"), label("m7l6_subtitle"))
        pipe = pipeline().move_to(DOWN * 1.4)
        with self.say("0.0") as (tr, t):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=0.8)
            self.cue(tr, t, {"uz": "Oʻtgan maʼruzada", "en": "In the last lecture we saw"})
            self.play(card.animate.scale(0.6).to_edge(UP, buff=SAFE + 0.3), run_time=0.7)
            self.cue(tr, t, {"uz": "kross-enkoder ellikta nomzodni qayta tartiblaydi", "en": "a cross-encoder reorders the fifty candidates"})
            self.play(FadeIn(pipe[0][1:]), FadeIn(pipe[1]), run_time=0.8)
            self.cue(tr, t, {"uz": "birinchi pogʻona bor, degan farazga", "en": "All of it assumed a first stage"})
            self.play(FadeIn(pipe[0][0]), Indicate(pipe[0][0], color=SPARSE, scale_factor=1.1), run_time=0.8)
        self.clear_all()

        # 0.1: the promise: what the first stage is; the two parts
        stage = node(label("first_stage"), color=SPARSE, width=3.4, height=0.9, size=26).move_to(LEFT * 4.3 + UP * 0.9)
        chips = VGroup(chip(NAME["bm25"], color=SPARSE, size=26), chip(label("m7l6_bi_encoder"), color=DENSE, size=26),
                       chip(label("contrastive"), color=GOLD, size=26)).arrange(DOWN, buff=0.35).move_to(RIGHT * 3.2 + UP * 0.9)
        parts = VGroup(chip(label("m7l6_part_0"), color=RLBLUE, size=24), chip(label("m7l6_part_1"), color=GOOD, size=24)).arrange(DOWN, buff=0.35).move_to(DOWN * 2.0)
        with self.say("0.1") as (tr, t):
            self.cue(tr, t, {"uz": "birinchi pogʻona aslida nimadan iborat", "en": "what the first stage actually is"})
            self.play(FadeIn(stage), run_time=0.6)
            self.cue(tr, t, {"uz": "Bi-enkoderlar va kontrastiv oʻqitish bilan tanishamiz", "en": "We meet bi-encoders and contrastive training"})
            self.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.2) for c in chips], lag_ratio=0.4), run_time=1.4)
            self.cue(tr, t, {"uz": "nolinchi qismda", "en": "in part zero we build the bi-encoder"})
            self.play(FadeIn(parts[0]), run_time=0.5)
            self.cue(tr, t, {"uz": "birinchi qismda esa model oilalarini solishtiramiz", "en": "in part one we compare the model families"})
            self.play(FadeIn(parts[1]), run_time=0.5)
        self.clear_all()


SCENES = ["S00Opening"]
