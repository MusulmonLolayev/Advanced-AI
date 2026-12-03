"""Module 7, Lecture 5, section 5 (Part 0) — why chunking decides the ceiling (slide "Why Does Chunking Decide Your Ceiling?"). Lines 5.28-5.33.
The two halves of the clause are the build law's real words (SP["age"], SP["hours"], asserted in test_l05.py to sit in the answering
provision); D["doc_chars"] is the answering provision's length."""
from m7_lecture05_kit import *


class S05Ceiling(Scene7):
    def construct(self):
        self.section_card(5)
        age, hours = SP["age"], SP["hours"]
        # 5.28: the sentence split in two: neither half is scored as containing the answer
        left = mono(age, size=22, color=THINK, width=26)
        right = mono(hours, size=22, color=GOOD)
        pair = VGroup(left, right).arrange(RIGHT, buff=0.7).move_to(UP * 1.2)
        mid = (left.get_right()[0] + right.get_left()[0]) / 2
        cutl = DashedLine([mid, pair.get_top()[1] + 0.2, 0], [mid, pair.get_bottom()[1] - 0.2, 0], color=RLRED)
        scores = VGroup(txt("?", size=36, color=RLRED).next_to(left, DOWN, buff=0.3), txt("?", size=36, color=RLRED).next_to(right, DOWN, buff=0.3))
        rank = VGroup(txt(label("m7l5_ranking"), size=26, color=GREY_B), Arrow(LEFT * 0.4, RIGHT * 0.4, color=GREY_B), txt("∅", size=36, color=RLRED)).arrange(RIGHT, buff=0.3).move_to(DOWN * 1.5)
        with self.say("5.28") as (tr, t):
            self.cue(tr, t, {"en": "split across two chunks", "uz": "ikkita boʻlakka boʻlinib ketgan"})
            self.play(FadeIn(pair), Create(cutl), run_time=0.9)
            self.cue(tr, t, {"en": "neither chunk contains the answer", "uz": "boʻlaklarning hech birida javob yoʻq"})
            self.play(FadeIn(scores), run_time=0.6)
            self.cue(tr, t, {"en": "no ranking function recovers it", "uz": "ball qoʻyib boʻlmaydi"})
            self.play(FadeIn(rank), run_time=0.7)
        self.clear_all()

        # 5.29: a reranker reorders what the first stage found; it cannot conjure the half-clause
        rr = node(label("reranker"), color=SOFT, width=3.2, height=1.0, size=28).move_to(UP * 1.0)
        before = VGroup(chip("1", color=GREY_B, size=22), chip("2", color=GREY_B, size=22)).arrange(RIGHT, buff=0.3).next_to(rr, LEFT, buff=1.2)
        after = VGroup(chip("2", color=GOOD, size=22), chip("1", color=GOOD, size=22)).arrange(RIGHT, buff=0.3).next_to(rr, RIGHT, buff=1.2)
        gone = VGroup(txt(hours, size=22, color=GREY_B), cross(0.16)).arrange(RIGHT, buff=0.2).move_to(DOWN * 1.4)
        with self.say("5.29") as (tr, t):
            self.cue(tr, t, {"en": "A better reranker reorders", "uz": "Yaxshiroq qayta saralovchi"})
            self.play(FadeIn(rr), FadeIn(before), run_time=0.7)
            self.play(FadeIn(after), run_time=0.7)
            self.cue(tr, t, {"en": "cannot conjure a clause", "uz": "yoʻqdan paydo qila olmaydi"})
            self.play(FadeIn(gone), run_time=0.7)
        self.clear_all()

        # 5.30: the fixed tension: small against large
        sm = chip(label("m7l5_small_chunks"), color=THINK, size=34)
        lg = chip(label("m7l5_large_chunks"), color=GOOD, size=34)
        both = VGroup(sm, DoubleArrow(LEFT * 0.8, RIGHT * 0.8, color=GREY_B), lg).arrange(RIGHT, buff=0.6).move_to(UP * 0.4)
        with self.say("5.30") as (tr, t):
            self.cue(tr, t, {"en": "Large chunks are retrieved reliably", "uz": "Katta boʻlaklar ishonchli topiladi"})
            self.play(FadeIn(lg), run_time=0.9)
            self.cue(tr, t, {"en": "Small chunks match precisely", "uz": "Kichik boʻlaklar aniq mos keladi"})
            self.play(FadeIn(sm), FadeIn(both[1]), run_time=0.9)
        self.clear_all()

        # 5.31: the large chunk's second price: window room on every turn
        win = window_like(5.0, 2.4).move_to(LEFT * 3.0 + UP * 0.4)
        big = Rectangle(width=4.6, height=1.4, stroke_width=0, fill_color=ORANGE, fill_opacity=0.5).move_to(win.get_center() + DOWN * 0.3)
        wl = txt(label("context_window"), size=22, color=GREY_B).next_to(win, UP, buff=0.15)
        every = Arrow(LEFT * 0.6, RIGHT * 0.6, color=HILITE).move_to(RIGHT * 3.3 + UP * 0.4)
        with self.say("5.31") as (tr, t):
            self.cue(tr, t, {"en": "takes room in the window on every turn", "uz": "har bir navbatda oynadan joy egallaydi"})
            self.play(FadeIn(win), FadeIn(wl), FadeIn(big), FadeIn(every), run_time=0.9)
            self.cue(tr, t, {"en": "grows with the square", "uz": "uzunlikning kvadrati kabi oʻsadi"})
            self.play(Indicate(every, color=RLRED), run_time=0.7)
        self.clear_all()

        # 5.32: the clause, the two halves coloured, a boundary between them
        left = mono(age, size=24, color=THINK)
        right = mono(hours, size=24, color=GOOD)
        pair = VGroup(left, mono("…", size=24, color=GREY_B), right).arrange(RIGHT, buff=0.3).move_to(UP * 0.8)
        cutl = Line(pair[1].get_top() + UP * 0.3, pair[1].get_bottom() + DOWN * 0.3, color=RLRED, stroke_width=5)
        with self.say("5.32") as (tr, t):
            self.cue(tr, t, {"en": "the two halves of one clause", "uz": "bitta qoidaning ikki yarmi"})
            self.play(FadeIn(left), FadeIn(right), FadeIn(pair[1]), run_time=0.8)
            self.cue(tr, t, {"en": "Put a boundary between them", "uz": "Ularning orasiga chegara qoʻysak"})
            self.play(Create(cutl), run_time=0.6)
        self.clear_all()

        # 5.33: the real article as one long strip
        strip = Rectangle(width=11.0, height=0.8, stroke_color=SOFT, stroke_width=3, fill_color=SOFT, fill_opacity=0.2).move_to(UP * 0.4)
        n = tagged(D["doc_chars"], label("m7l5_characters"), size=32, value_color=HILITE, value_weight=BOLD).next_to(strip, DOWN, buff=0.5)
        nm = mono(ref(ANSWER), size=26, color=GOOD).next_to(strip, UP, buff=0.3)
        with self.say("5.33") as (tr, t):
            self.cue(tr, t, {"en": "cut a real provision", "uz": "haqiqiy moddani"})
            self.play(FadeIn(strip), FadeIn(nm), FadeIn(n), run_time=0.9)
        self.clear_all()


SCENES = ["S05Ceiling"]
