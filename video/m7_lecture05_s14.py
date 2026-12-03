"""Module 7, Lecture 5, section 14 (Part 1) — reciprocal rank fusion (slide "Reciprocal Rank Fusion"; Cormack, Clarke & Buettcher, 2009).
Lines 14.84-14.89. Numbers: N["rrf_k"] 60, N["first_alone"] 1/61 = 0.0164 and N["third_alone"] 1/63 = 0.0159 (asserted in test_l05.py)."""
from m7_lecture05_kit import *


class S14Rrf(Scene7):
    def construct(self):
        self.section_card(14)
        # 14.84: two retrievers, two ordered lists
        a = VGroup(txt(label("m7l5_keyword"), size=24, color=GREY_B), *[chip(str(i), color=GREY_B, size=20) for i in (1, 2, 3, 4)]).arrange(DOWN, buff=0.2)
        b = VGroup(txt(label("m7l5_dense"), size=24, color=GREY_B), *[chip(str(i), color=GREY_B, size=20) for i in (1, 2, 3, 4)]).arrange(DOWN, buff=0.2)
        lists = VGroup(a, b).arrange(RIGHT, buff=1.8).move_to(LEFT * 2.5 + UP * 0.2)
        squeeze(lists, right=2.0)                                    # a longer Uzbek heading: the lists stay left of the question mark
        q = txt("?", size=72, weight=BOLD, color=HILITE).move_to(RIGHT * 3.0 + UP * 0.2)
        arr = Arrow(lists.get_right(), q.get_left(), buff=0.3, color=GREY_B)
        with self.say("14.84") as (tr, t):
            self.cue(tr, t, {"en": "two retrievers rank the same corpus", "uz": "ikkita qidirib topuvchi bitta korpusni tartiblaydi"})
            self.play(FadeIn(a), run_time=0.6)
            self.cue(tr, t, {"en": "a dense one", "uz": "zich qidirib topuvchi"})
            self.play(FadeIn(b), run_time=0.6)
            self.cue(tr, t, {"en": "How do we merge them", "uz": "Ularni qanday birlashtiramiz"})
            self.play(FadeIn(arr), FadeIn(q), run_time=0.6)
        self.clear_all()

        # 14.85: ranks, not scores
        s1 = txt("0.83 · 0.71 · 0.64", size=26, color=GREY_A)
        s2 = txt("14.2 · 9.7 · 3.1", size=26, color=GREY_A)
        scores = VGroup(s1, s2).arrange(RIGHT, buff=2.0).move_to(UP * 1.0)
        ranks = txt("1 · 2 · 3", size=36, color=GOOD).move_to(DOWN * 1.0)
        hyp = hypo(scores, note=True, pad=0.2)
        with self.say("14.85") as (tr, t):
            self.cue(tr, t, {"en": "incomparable scales", "uz": "bir-biri bilan solishtirib boʻlmaydigan shkalalardagi"})
            self.play(FadeIn(hyp), run_time=0.9)
            self.cue(tr, t, {"en": "Ranks need no calibration", "uz": "Oʻrinlarni esa kalibrlash shart emas"})
            self.play(FadeIn(ranks), run_time=0.6)
        self.clear_all()

        # 14.86: the formula
        f = MathTex(r"\mathrm{RRF}(d) \;=\; \sum_{\ell \in \text{lists}} \frac{1}{k + \mathrm{rank}_{\ell}(d)}", font_size=56).move_to(UP * 0.5)
        kk = txt(f"k = {N['rrf_k']}", size=40, color=HILITE).move_to(DOWN * 1.5)
        with self.say("14.86") as (tr, t):
            self.cue(tr, t, {"en": "the sum, over every list it appears in", "uz": "hujjat uchragan har bir roʻyxatda"})
            self.play(FadeIn(f), run_time=1.0)
            self.cue(tr, t, {"en": "sixty by convention", "uz": "oltmishga teng qilib olinadi"})
            self.play(FadeIn(kk), run_time=0.6)
        self.clear_all()

        # 14.87: why the + k: it flattens the top
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 0.02, 0.005], x_length=7.0, y_length=3.0, tips=False, axis_config={"color": GREY_B, "include_ticks": False, "stroke_width": 2}).move_to(LEFT * 1.5 + UP * 0.4)
        pts = [ax.c2p(r, 1 / (N["rrf_k"] + r)) for r in range(1, 11)]
        curve = VGroup(VMobject(color=GOOD, stroke_width=5).set_points_smoothly(pts), *[Dot(p, radius=0.06, color=GOOD) for p in pts])
        first = VGroup(txt(f"1/{N['rrf_k'] + 1} = {N['first_alone']}", size=26, color=HILITE)).move_to(RIGHT * 4.0 + UP * 1.2)
        third = VGroup(txt(f"1/{N['rrf_k'] + 3} = {N['third_alone']}", size=26, color=THINK)).move_to(RIGHT * 4.0 + UP * 0.3)
        with self.say("14.87") as (tr, t):
            self.play(FadeIn(ax), run_time=0.6)
            self.cue(tr, t, {"en": "It flattens the top", "uz": "U roʻyxatning yuqori qismini tekislaydi"})
            self.play(Create(curve[0]), FadeIn(curve[1:]), run_time=1.2)
            self.cue(tr, t, {"en": "First place gives", "uz": "Birinchi oʻrin oltmish birdan birni"})
            self.play(FadeIn(first), Indicate(curve[1], color=HILITE), run_time=0.8)
            self.cue(tr, t, {"en": "third place gives", "uz": "uchinchi oʻrin esa oltmish uchdan birni"})
            self.play(FadeIn(third), Indicate(curve[3], color=THINK), run_time=0.8)
        self.clear_all()

        # 14.88: agreement beats dominance
        tall = Rectangle(width=1.0, height=1.6, stroke_width=0, fill_color=ORANGE, fill_opacity=0.7)
        two = VGroup(Rectangle(width=1.0, height=1.0, stroke_width=0, fill_color=GOOD, fill_opacity=0.7), Rectangle(width=1.0, height=1.0, stroke_width=0, fill_color=GOOD, fill_opacity=0.7)).arrange(UP, buff=0.0)
        bars = VGroup(tall, two).arrange(RIGHT, buff=1.5, aligned_edge=DOWN).move_to(UP * 0.2)
        nm = VGroup(Dot(radius=0.01).next_to(tall, DOWN, buff=0.1), Dot(radius=0.01).next_to(two, DOWN, buff=0.1))
        with self.say("14.88") as (tr, t):
            self.cue(tr, t, {"en": "agreement across lists", "uz": "roʻyxatlar orasidagi kelishuv"})
            self.play(FadeIn(two), FadeIn(nm[1]), run_time=0.8)
            self.cue(tr, t, {"en": "only one of them loves", "uz": "faqat bittasi juda yaxshi koʻrgan hujjatdan"})
            self.play(FadeIn(tall), FadeIn(nm[0]), run_time=0.8)
        self.clear_all()

        # 14.89: numbers: four provisions
        four = VGroup(*[mono(ref(i), size=26) for i in (C.SPEC["uk" if UK else "uz"]["rrf_ids"][r] for r in ("first_only", "decoy", "answer", "other"))]).arrange(RIGHT, buff=0.6).move_to(UP * 0.4)
        with self.say("14.89") as (tr, t):
            self.cue(tr, t, {"en": "numbers on it", "uz": "sonlar bilan koʻrsataylik"})
            self.play(FadeIn(four, lag_ratio=0.3), run_time=1.0)
        self.clear_all()


SCENES = ["S14Rrf"]
