"""Module 7, Lecture 6, section 9 (Part 0) — the cost of each design. Lines 9.42-9.47.
Numbers: N["passes_cross"] 7,368; N["passes_cross_million"] 1,000,000; N["passes_bi"] 1; N["growth"] 136 = 1,000,000 / 7,368 (test_l06.py)."""
from m7_lecture06_kit import *


class S09Cost(Scene7):
    def construct(self):
        self.section_card(9)
        # 9.42: the bi-encoder: N passes once, then one pass plus N dot products per query
        r1 = VGroup(txt(label("m7l6_offline"), size=26, color=GOOD), tagged("N", label("m7l6_passes"), size=34, value_color=HILITE)).arrange(RIGHT, buff=0.8)
        r2 = VGroup(txt(label("m7l6_per_query"), size=26, color=DENSE), VGroup(tagged(1, label("m7l6_pass"), size=34, value_color=HILITE), txt("+", size=34), tagged("N", label("m7l6_dot_products"), size=34, value_color=HILITE)).arrange(RIGHT, buff=0.3)).arrange(RIGHT, buff=0.8)
        rows = VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to(UP * 0.3)
        hd = txt(label("m7l6_bi_encoder"), size=34, weight=BOLD, color=DENSE).next_to(rows, UP, buff=0.6)
        with self.say("9.42") as (tr, t):
            self.play(FadeIn(hd), run_time=0.4)
            self.cue(tr, t, {"uz": "bir marta, oflayn", "en": "once, offline"})
            self.play(FadeIn(r1), run_time=0.7)
            self.cue(tr, t, {"uz": "modeldan bir marta oʻtkazish va en ta skalyar koʻpaytmani", "en": "one pass plus N dot products"})
            self.play(FadeIn(r2), run_time=0.7)
            self.cue(tr, t, {"uz": "model emas, oddiy arifmetika", "en": "arithmetic, not a model"})
            self.play(Indicate(r2[1], color=HILITE), run_time=0.6)
        self.clear_all()

        # 9.43: the cross-encoder: N passes for every query
        hd = txt(label("cross_encoder"), size=34, weight=BOLD, color=DENSE).move_to(UP * 2.2)
        qrows = VGroup(*[VGroup(txt(label("m7l6_per_query"), size=24, color=LIGHT_RED), tagged("N", label("m7l6_passes"), size=30, value_color=HILITE)).arrange(RIGHT, buff=0.6) for _ in range(3)]).arrange(DOWN, buff=0.35).move_to(UP * 0.2)
        more = txt("…", size=40, color=GREY_B).next_to(qrows, DOWN, buff=0.2)
        with self.say("9.43") as (tr, t):
            self.play(FadeIn(hd), run_time=0.4)
            self.cue(tr, t, {"uz": "har bir soʻrov uchun", "en": "per query"})
            self.play(LaggedStart(*[FadeIn(r) for r in qrows], lag_ratio=0.4), FadeIn(more), run_time=1.4)
            self.cue(tr, t, {"uz": "cheksiz takrorlanadi", "en": "forever"})
            self.play(Indicate(qrows, color=RLRED), run_time=0.6)
        self.clear_all()

        # 9.44: passes per query against corpus size (log scale), at 7,368 and a million
        ax = Axes(x_range=[1, 6.3, 1], y_range=[-0.3, 6.3, 1], x_length=7.0, y_length=3.4, tips=False, axis_config={"color": GREY_B, "include_ticks": False, "stroke_width": 2}).move_to(UP * 0.2)
        cross_l = ax.plot(lambda x: x, x_range=[1, 6.2], color=RLRED, stroke_width=5)
        bi_l = ax.plot(lambda x: 0, x_range=[1, 6.2], color=DENSE, stroke_width=5)
        x1, x2 = math.log10(N["passes_cross"]), math.log10(N["million"])
        m1 = VGroup(DashedLine(ax.c2p(x1, -0.3), ax.c2p(x1, x1), color=GREY_B), Dot(ax.c2p(x1, x1), color=RLRED), tagged(tok(N["passes_cross"]), label("m7l6_passes"), size=22, value_color=RLRED).next_to(ax.c2p(x1, x1), UL, buff=0.1))
        m2 = VGroup(DashedLine(ax.c2p(x2, -0.3), ax.c2p(x2, x2), color=GREY_B), Dot(ax.c2p(x2, x2), color=RLRED), tagged(tok(N["million"]), label("m7l6_passes"), size=22, value_color=RLRED).next_to(ax.c2p(x2, x2), LEFT, buff=0.15))
        names = VGroup(txt(label("cross_encoder"), size=22, color=LIGHT_RED).move_to(ax.c2p(2.3, 3.7)), txt(label("m7l6_bi_encoder"), size=22, color=DENSE).move_to(ax.c2p(2.3, 0.35)))
        one = tagged(N["passes_bi"], label("m7l6_pass"), size=22, value_color=DENSE).next_to(ax.c2p(5.4, 0), UP, buff=0.12)
        with self.say("9.44") as (tr, t):
            self.play(FadeIn(ax), FadeIn(names), Create(bi_l), Create(cross_l), FadeIn(one), run_time=1.4)
            self.cue(tr, t, {"uz": "Yetti ming uch yuz oltmish sakkizta moddada", "en": "At seven thousand three hundred sixty-eight articles"})
            self.play(FadeIn(m1), run_time=0.8)
            self.cue(tr, t, {"uz": "Million moddada", "en": "At a million articles"})
            self.play(FadeIn(m2), run_time=0.8)
        self.clear_all()

        # 9.45: use both: the bi-encoder retrieves, the cross-encoder reorders only those
        a = node(label("m7l6_bi_encoder"), color=DENSE, width=3.0, height=0.9, size=24)
        k_ = txt(label("m7l6_top_few_dozen"), size=24, color=GREY_A)
        b_ = node(label("cross_encoder"), color=DENSE, width=3.0, height=0.9, size=24)
        f = tick(0.2, color=GOLD)
        row = VGroup(a, k_, b_, f).arrange(RIGHT, buff=0.55).move_to(UP * 0.4)
        ar = VGroup(arrow(a.get_right(), k_.get_left(), buff=0.05), arrow(k_.get_right(), b_.get_left(), buff=0.05), arrow(b_.get_right(), f.get_left(), buff=0.05))
        with self.say("9.45") as (tr, t):
            self.cue(tr, t, {"uz": "Shuning uchun ikkalasidan ham foydalanamiz", "en": "So we use both"})
            self.play(FadeIn(a), run_time=0.6)
            self.cue(tr, t, {"uz": "eng yuqoridagi bir necha oʻnta moddani topadi", "en": "retrieves the top few dozen"})
            self.play(FadeIn(k_), FadeIn(ar[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "faqat ularni qayta tartiblaydi", "en": "reorders only those"})
            self.play(FadeIn(b_), FadeIn(ar[1]), FadeIn(f), FadeIn(ar[2]), run_time=1.0)
            self.cue(tr, t, {"uz": "bizga maqbul boʻlgan joyda", "en": "affordable"})
            self.play(Indicate(b_, color=HILITE), run_time=0.6)
        self.clear_all()

        # 9.46: pause
        card = pause_card(label("m7l6_pause_growth"), VGroup(tagged(tok(N["passes_cross"]), label("articles"), size=30, value_color=HILITE), txt("→", size=30),
                                                              tagged(tok(N["million"]), label("articles"), size=30, value_color=HILITE)).arrange(RIGHT, buff=0.4))
        with self.say("9.46") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 9.47: the answer: the bi-encoder still one pass; the cross-encoder a million, 136 times more
        bi = VGroup(txt(label("m7l6_bi_encoder"), size=28, color=DENSE), txt(f"{N['passes_bi']} → {N['passes_bi']}", size=36, weight=BOLD), tagged(N["passes_bi"], label("m7l6_pass"), size=22, color=GREY_B)).arrange(DOWN, buff=0.25)
        cr = VGroup(txt(label("cross_encoder"), size=28, color=LIGHT_RED), txt(f"{tok(N['passes_cross'])} → {tok(N['passes_cross_million'])}", size=36, weight=BOLD),
                    txt(f"× {N['growth']}", size=44, weight=BOLD, color=HILITE)).arrange(DOWN, buff=0.25)
        VGroup(bi, cr).arrange(RIGHT, buff=2.0).move_to(UP * 0.2)
        with self.say("9.47") as (tr, t):
            self.cue(tr, t, {"uz": "hech narsa oʻzgarmaydi", "en": "nothing changes"})
            self.play(FadeIn(bi), run_time=0.8)
            self.cue(tr, t, {"uz": "million marta oʻtkazish", "en": "a million passes instead of"})
            self.play(FadeIn(cr[:2]), run_time=0.8)
            self.cue(tr, t, {"uz": "taxminan bir yuz oʻttiz olti baravar koʻproq", "en": "about one hundred thirty-six times more"})
            self.play(FadeIn(cr[2]), run_time=0.7)
        self.clear_all()


SCENES = ["S09Cost"]
