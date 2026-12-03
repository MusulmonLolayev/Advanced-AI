"""Module 7, Lecture 3, section 4 (Part 0) — why position in the context matters: lost in the middle (Liu et al., 2023). Lines 4.25-4.29.
Numbers: N["curves"] (the slide's two schematic curves, drawn from acc(u) = base - depth sin(pi u): a sketch of the reported shape,
never their data; asserted in test_l03.py against agents/scripts/generate_memory_graphics.py)."""
from m7_lecture03_kit import *


class S04Position(Scene7):
    def construct(self):
        self.section_card(4)
        # 4.25: one passage that answers a question, put at every possible position of a long prompt
        cells = VGroup(*[Square(side_length=0.62, stroke_color=GREY_B, stroke_width=2, fill_color=BLACK, fill_opacity=1) for _ in range(10)]).arrange(RIGHT, buff=0.1).move_to(UP * 0.6)
        passage = Square(side_length=0.62, stroke_width=0, fill_color=HILITE, fill_opacity=0.95).move_to(cells[0])
        q = chip(label("m7_question"), color=RLBLUE, size=24).move_to(DOWN * 1.2 + LEFT * 2.0)
        verdict = VGroup(tick(0.22), cross(0.22)).arrange(RIGHT, buff=0.3).next_to(q, RIGHT, buff=0.6)
        with self.say("4.25") as (tr, t):
            self.play(FadeIn(cells), run_time=0.6)
            self.cue(tr, t, {"uz": "savolga javob beradigan yagona parchani", "en": "the one passage that answers a question"})
            self.play(FadeIn(passage), run_time=0.5)
            self.cue(tr, t, {"uz": "har bir mumkin boʻlgan oʻringa", "en": "every possible position"})
            for i in (3, 6, 9):
                self.play(passage.animate.move_to(cells[i]), run_time=0.45)
            self.cue(tr, t, {"uz": "javob toʻgʻri chiqqan yoki chiqmaganini", "en": "whether the answer came out right"})
            self.play(FadeIn(q), FadeIn(verdict), run_time=0.6)
        self.clear_all()

        # 4.26-4.28: the schematic curve; then the sketch caveat; then two curves
        ax = curve_axes(8.2, 3.4).move_to(UP * 0.3 + LEFT * 0.4)
        xs = VGroup(*[txt(k, size=22, color=GREY_B).next_to(ax.c2p(u, 0.3), DOWN, buff=0.15) for k, u in ((label("m7l3_first"), 0), (label("m7l3_middle"), 0.5), (label("m7l3_last"), 1))])
        ylab = txt(label("m7l3_accuracy"), size=22, color=GREY_B).next_to(ax.y_axis, UP, buff=0.15).shift(RIGHT * 0.5)
        short_, long_ = N["curves"]
        g10 = curve_graph(ax, short_, GOOD)
        with self.say("4.26") as (tr, t):
            self.play(FadeIn(ax), FadeIn(xs), FadeIn(ylab), run_time=0.8)
            self.cue(tr, t, {"uz": "eng boshida yoki eng oxirida", "en": "the very start or the very end"})
            self.play(Create(g10[0]), FadeIn(g10[1]), run_time=1.6)
            self.cue(tr, t, {"uz": "oʻrtada esa pasayib ketadi", "en": "sags in the middle"})
            mid = Dot(ax.c2p(0.5, short_["middle"]), radius=0.11, color=RLRED)
            self.play(FadeIn(mid), Indicate(g10[0], color=RLRED, scale_factor=1.02), run_time=0.8)
            self.cue(tr, t, {"uz": "«oʻrtada yoʻqolish»", "en": "the lost in the middle effect"})
            name = txt(label("m7l3_lost_middle"), size=28, weight=BOLD, color=RLRED).next_to(mid, DOWN, buff=0.35)
            self.play(FadeIn(name), run_time=0.6)
        formula = mono(label("m7l3_scr_formula"), size=22, color=GREY_B).to_edge(DOWN, buff=SAFE + 0.9)
        sketch_note = txt(label("hypothetical"), size=24, color=HILITE).next_to(ax, UP, buff=0.35).align_to(ax, LEFT)
        with self.say("4.27") as (tr, t):
            self.cue(tr, t, {"uz": "taxminiy chizmasi", "en": "a sketch of the shape"})
            self.play(FadeIn(sketch_note), run_time=0.6)
            self.cue(tr, t, {"uz": "oddiy formuladan chizilgan", "en": "drawn from a simple formula"})
            self.play(FadeIn(formula), run_time=0.7)
        g20 = curve_graph(ax, long_, RLBLUE)
        key = VGroup(tagged(short_["passages"], label("m7l3_passages"), size=22, color=GOOD), tagged(long_["passages"], label("m7l3_passages"), size=22, color=RLBLUE)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(RIGHT * 5.6 + UP * 1.0)
        with self.say("4.28") as (tr, t):
            self.play(FadeOut(name), FadeOut(formula), FadeOut(sketch_note), FadeIn(key[0]), run_time=0.5)
            self.cue(tr, t, {"uz": "ikkinchisi yigirmata parcha uchun", "en": "one for twenty"})
            self.play(Create(g20[0]), FadeIn(g20[1]), FadeIn(key[1]), run_time=1.4)
            self.cue(tr, t, {"uz": "pastroq, undagi botiqlik esa chuqurroq", "en": "a lower curve and a deeper dip"})
            self.play(Indicate(g20[0], color=RLBLUE, scale_factor=1.02), run_time=0.8)
        self.clear_all()

        # 4.29: a longer window is not a better use of it
        pair = VGroup(chip(label("m7l3_longer_window"), color=RLBLUE, size=30), txt("≠", size=56, weight=BOLD, color=RLRED), chip(label("m7l3_better_use"), color=GOOD, size=30)
                      ).arrange(RIGHT, buff=0.5).move_to(UP * 0.3)
        with self.say("4.29") as (tr, t):
            self.cue(tr, t, {"uz": "avtomatik ravishda yaxshiroq foydalanmaydi", "en": "not automatically better at using it"})
            self.play(FadeIn(pair, lag_ratio=0.3), run_time=1.0)
            self.cue(tr, t, {"uz": "Fakt qayerda turishi", "en": "Where a fact sits"})
            self.play(Indicate(pair[1], color=RLRED, scale_factor=1.2), run_time=0.7)
        self.clear_all()


SCENES = ["S04Position"]
