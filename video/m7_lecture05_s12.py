"""Module 7, Lecture 5, section 12 (Part 1) — the retrieve-then-rerank funnel (slide "The Retrieve-then-Rerank Funnel"). Lines 12.73-12.78.
Numbers: N["project_articles"] 7,368 -> N["first_stage"] 50 -> N["reranked"] 5 (slide); the pause's 51st place is the slide's argument, no data."""
from m7_lecture05_kit import *


class S12Funnel(Scene7):
    def construct(self):
        self.section_card(12)
        f = funnel().move_to(UP * 1.2)
        names = VGroup(txt(label("first_stage"), size=20, color=GREY_B).next_to(f.arrows[0], UP, buff=0.55),
                       txt(label("cross_encoder"), size=20, color=GREY_B).next_to(f.arrows[1], UP, buff=0.55))
        # 12.73: the whole funnel
        with self.say("12.73") as (tr, t):
            self.cue(tr, t, {"en": "articles enter the first stage", "uz": "yetti ming uch yuz oltmish sakkizta modda kiradi"})
            self.play(FadeIn(f.bands[0]), FadeIn(f.arrows[0]), FadeIn(names[0]), run_time=0.8)
            self.cue(tr, t, {"en": "The top fifty go to a cross-encoder", "uz": "Eng yuqoridagi elliktasi kross-enkoderga oʻtadi"})
            self.play(FadeIn(f.bands[1]), FadeIn(f.arrows[1]), FadeIn(names[1]), run_time=0.8)
            self.cue(tr, t, {"en": "The top five go to the generator", "uz": "Eng yuqoridagi beshtasi esa generatorga boradi"})
            self.play(FadeIn(f.bands[2]), FadeIn(f.bands[3]), FadeIn(f.arrows[2]), run_time=0.8)
        # 12.74: the cost asymmetry
        c1 = chip(label("m7l5_cheap"), color=GOOD, size=22).next_to(f.arrows[0], DOWN, buff=0.5)
        c2 = chip(label("m7l5_expensive"), color=RLRED, size=22).next_to(f.arrows[1], DOWN, buff=0.5)
        with self.say("12.74") as (tr, t):
            self.cue(tr, t, {"en": "must be cheap", "uz": "shuning uchun u arzon boʻlishi shart"})
            self.play(FadeIn(c1), run_time=0.7)
            self.cue(tr, t, {"en": "afford a forward pass", "uz": "modeldan bir marta oʻtkazishga qurbi yetadi"})
            self.play(FadeIn(c2), run_time=0.7)
        # 12.75: recall at the first arrow, precision at the second
        gold = Dot(f.bands[0].get_center() + DOWN * 0.7, radius=0.12, color=HILITE)
        with self.say("12.75") as (tr, t):
            self.cue(tr, t, {"en": "Recall is set at the first arrow", "uz": "Toʻliqlik birinchi oʻqda belgilanadi"})
            self.play(FadeIn(gold), run_time=0.3)
            self.play(gold.animate.move_to(f.bands[1].get_center() + DOWN * 0.7), run_time=0.8)
            self.cue(tr, t, {"en": "Precision is set at the second", "uz": "Natijalar aniqligi esa ikkinchi oʻqda belgilanadi"})
            self.play(gold.animate.move_to(f.bands[2].get_center() + DOWN * 0.7), run_time=0.8)
        self.clear_all()

        # 12.76: why five: the window is scarce and position matters
        top5 = prompt_strip([(f"{i}", GOOD) for i in range(1, N["reranked"] + 1)], width=6.0).move_to(UP * 0.8)
        with self.say("12.76") as (tr, t):
            self.cue(tr, t, {"en": "the generator's window is scarce", "uz": "generatorning oynasi tanqis"})
            self.play(FadeIn(top5), run_time=0.7)
            self.cue(tr, t, {"en": "short, well-ordered context", "uz": "qisqa va yaxshi tartiblangan kontekst"})
            self.play(Indicate(top5, color=HILITE, scale_factor=1.04), run_time=0.6)
        self.clear_all()

        # 12.77: pause: the gold article is 51st
        f2 = funnel().move_to(UP * 1.8)
        out = Dot(f2.bands[1].get_right() + RIGHT * 0.6 + DOWN * 0.9, radius=0.12, color=HILITE)
        n51 = txt(f"#{N['first_stage'] + 1}", size=28, weight=BOLD, color=HILITE).next_to(out, DOWN, buff=0.2)
        card = pause_card(label("m7l5_pause_rescue"))
        card.move_to(DOWN * 0.8)
        with self.say("12.77") as (tr, t):
            self.play(FadeIn(f2), FadeIn(out), FadeIn(n51), run_time=0.7)
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 12.78: no: the reranker can promote what it is given, it cannot add
        f3 = funnel().move_to(UP * 1.4)
        out = Dot(f3.bands[1].get_right() + RIGHT * 0.6 + DOWN * 0.9, radius=0.12, color=HILITE)
        x_ = cross(0.2).next_to(out, RIGHT, buff=0.3)
        with self.say("12.78") as (tr, t):
            self.play(FadeIn(f3), FadeIn(out), run_time=0.6)
            self.cue(tr, t, {"en": "No. The cross-encoder only sees the fifty", "uz": "Yoʻq. Kross-enkoder faqat elliktasini koʻradi"})
            self.play(FadeIn(x_), run_time=0.6)
            self.cue(tr, t, {"en": "It cannot add one", "uz": "Lekin yangisini qoʻsha olmaydi"})
            self.play(Indicate(f3.arrows[1], color=RLRED), run_time=0.6)
        self.clear_all()


SCENES = ["S12Funnel"]
