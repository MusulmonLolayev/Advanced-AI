"""Module 7, Lecture 5, section 15 (Part 1) — worked example: fusing two rankings (slide "Worked Example: Fusing Two Rankings"). Lines 15.90-15.96.
The ranks are the slide's (C.LIST_A, C.LIST_B), with this video's law's provisions in the slide's roles (SPEC[...]["rrf_ids"]); not a run (recording R4).
Scores: D["rrf_score"], D["rrf_order"], D["one_first_vs_two_middling"], N["first_in_both"]; asserted in test_l05.py."""
from m7_lecture05_kit import *

ROLES = ("first_only", "decoy", "answer", "other")


class S15Fusion(Scene7):
    def construct(self):
        self.section_card(15)
        ids = SP["rrf_ids"]
        rk = D["rrf_ranks"]
        cell = lambda v: txt("–" if v is None else str(v), size=24, color=GREY_B if v is None else WHITE)
        rows = [[mono(ref(ids[r]), size=22, color=GOOD if r == "answer" else WHITE), cell(rk[r]["a"]), cell(rk[r]["b"])] for r in ROLES]
        tab = grid_table(rows, [2.2, 1.6, 1.6], head=[txt("", size=20), txt(label("m7l5_list_a"), size=22), txt(label("m7l5_list_b"), size=22)], row_h=0.8)
        tab.move_to(LEFT * 3.2 + UP * 0.5)
        score_txt = {
            "first_only": f"1/{N['rrf_k'] + 1} = {D['rrf_score']['first_only']}",
            "decoy": f"1/{N['rrf_k'] + 2} + 1/{N['rrf_k'] + 3} = {D['rrf_score']['decoy']:.4f}",
            "answer": f"1/{N['rrf_k'] + 3} + 1/{N['rrf_k'] + 1} = {D['rrf_score']['answer']}",
            "other": f"1/{N['rrf_k'] + 4} + 1/{N['rrf_k'] + 2} = {D['rrf_score']['other']}"}
        scores = {r: txt(score_txt[r], size=22, color=GOOD if r == "answer" else WHITE) for r in ROLES}
        for i, r in enumerate(ROLES):
            scores[r].next_to(tab, RIGHT, buff=0.8).align_to(scores[r], LEFT).set_y(tab[i + 1][0].get_center()[1])
        sh = txt(label("m7l5_rrf_score"), size=22, color=GREY_B).next_to(scores["first_only"], UP, buff=0.55).align_to(scores["first_only"], LEFT)
        # 15.90: the table (the slide's ranks)
        with self.say("15.90") as (tr, t):
            self.play(FadeIn(tab[0]), run_time=0.4)
            self.cue(tr, t, {"en": "List A ranks", "uz": "Ey roʻyxatida"})
            self.play(FadeIn(tab[1:]), run_time=1.2)
            self.cue(tr, t, {"en": "is not in list B", "uz": "Ikki yuz ellik sakkizinchi modda bi roʻyxatida yoʻq"})
            fr = hypo(tab, note=True)
            self.play(Create(fr[0]), FadeIn(fr[2]), FadeIn(rec(4)), run_time=0.7)
        # 15.91: the first-only article: one term
        with self.say("15.91") as (tr, t):
            self.cue(tr, t, {"en": "appears once", "uz": "bir marta uchraydi"})
            self.play(FadeIn(scores["first_only"]), FadeIn(sh), run_time=0.7)
        # 15.92: the other three
        with self.say("15.92") as (tr, t):
            self.cue(tr, t, {"en": "Regulation four scores", "uz": "Bir yuz sakson uchinchi modda oltmish ikkidan bir"})
            self.play(FadeIn(scores["decoy"]), run_time=0.7)
            self.cue(tr, t, {"en": "Regulation five A scores", "uz": "Toʻrt yuz oʻn beshinchi modda oltmish uchdan bir"})
            self.play(FadeIn(scores["answer"]), run_time=0.7)
            self.cue(tr, t, {"en": "regulation two scores", "uz": "Bir yuz sakson ikkinchi modda esa oltmish toʻrtdan bir"})
            self.play(FadeIn(scores["other"]), run_time=0.7)
        self.clear_all()

        # 15.93: the first-only article finishes last: one first place is about half of two middling places
        order = D["rrf_order"]
        top = max(D["rrf_score"].values())
        bars = VGroup(*[VGroup(mono(ref(ids[r]), size=20), Rectangle(width=8.0 * D["rrf_score"][r] / top, height=0.45, stroke_width=0, fill_color=GOOD if r == "answer" else (ORANGE if r == "first_only" else GREY_B), fill_opacity=0.8),
                               txt(f"{D['rrf_score'][r]:.4f}", size=20)).arrange(RIGHT, buff=0.3) for r in order]).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(UP * 0.4)
        half = txt(f"{D['rrf_score']['first_only']:.4f} / {D['rrf_score']['decoy']:.4f} ≈ {D['one_first_vs_two_middling']}", size=30, color=HILITE).move_to(DOWN * 2.0)
        with self.say("15.93") as (tr, t):
            self.play(FadeIn(bars, lag_ratio=0.2), run_time=1.4)
            self.cue(tr, t, {"en": "finishes last", "uz": "oxirgi oʻrinda qoladi"})
            self.play(Indicate(bars[-1], color=ORANGE), run_time=0.7)
            self.cue(tr, t, {"en": "about half of two middling places", "uz": "bitta birinchi oʻrin esa ikkita oʻrtaroq oʻrinning taxminan yarmiga teng"})
            self.play(FadeIn(half), run_time=0.6)
        # 15.94: the answer was never first in list A and wins
        with self.say("15.94") as (tr, t):
            self.cue(tr, t, {"en": "was never first in list A, and it wins", "uz": "ey roʻyxatida hech qachon birinchi boʻlmagan, lekin u gʻolib chiqadi"})
            self.play(Indicate(bars[0], color=GOOD), run_time=0.8)
            self.cue(tr, t, {"en": "that agreement is what fusion rewards", "uz": "birlashtirish esa aynan shu kelishuvni ragʻbatlantiradi"})
            self.wait(0.3)
        self.clear_all()

        # 15.95-15.96: pause: first in both lists
        card = pause_card(label("m7l5_pause_first_both"))
        with self.say("15.95") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()
        top2 = N["first_in_both"]
        b2 = VGroup(mono("1 + 1", size=26), txt(f"2/{N['rrf_k'] + 1} = {top2}", size=34, color=HILITE), txt(f"> {D['rrf_score']['answer']}", size=34, color=GOOD)).arrange(RIGHT, buff=0.6).move_to(UP * 0.4)
        with self.say("15.96") as (tr, t):
            self.cue(tr, t, {"en": "Two over sixty-one", "uz": "Oltmish birdan ikki"})
            self.play(FadeIn(b2[:2]), run_time=0.8)
            self.cue(tr, t, {"en": "but not by much", "uz": "lekin unchalik koʻp emas"})
            self.play(FadeIn(b2[2]), run_time=0.7)
        self.clear_all()


SCENES = ["S15Fusion"]
