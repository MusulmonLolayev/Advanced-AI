"""Module 7, Lecture 5, section 10 (Part 0) — why this matters: chunking is the Sprint 2 lever (slide "Why This Matters: Chunking Is the
Sprint 2 Lever"). Lines 10.61-10.66. Numbers: N["sprint"], D["recall"] / D["recall_fraction"] (the recorded search), the four-row recall@k table is
recording R1 (not built: an empty dashed table)."""
from m7_lecture05_kit import *


def sprint_row(active):
    return VGroup(*[chip(lab, color=HILITE if i == active else GREY_D, size=24)
                    for i, lab in enumerate((label("sprint_1"), label("sprint_2"), label("sprint_3"), label("sprint_4")), 1)]).arrange(RIGHT, buff=0.4)


class S10Lever(Scene7):
    def construct(self):
        self.section_card(10)
        # 10.61: Sprint 2 is scored as recall at k
        sp = sprint_row(N["sprint"]).move_to(UP * 2.0)
        ids = D["search_ranked"]
        s5 = slots(ids, gold=D["gold"]).move_to(UP * 0.2)
        k_ = D["recall_ks"][1]
        fa, fb = D["recall_fraction"][str(k_)]
        rc = txt(f"recall@{k_} = {fa}/{fb}", size=34, color=HILITE).move_to(DOWN * 1.2)
        with self.say("10.61") as (tr, t):
            self.play(FadeIn(sp), run_time=0.6)
            self.cue(tr, t, {"en": "Recall at k asks one thing", "uz": "Key dagi toʻliqlik bitta narsani soʻraydi"})
            self.play(FadeIn(s5), run_time=0.7)
            self.cue(tr, t, {"en": "a gold set of", "uz": "ikkita moddadan iborat etalon toʻplam"})
            self.play(FadeIn(rc), run_time=0.6)
        self.clear_all()

        # 10.62: every later component is bounded by it: the reranker's ceiling is zero when the gold article is not among the k
        nogold = [i for i in ids if i not in D["gold"]]
        row = slots(nogold).move_to(UP * 1.0)
        rr = VGroup(node(label("reranker"), color=SOFT, width=3.0, height=0.9, size=26), Arrow(LEFT * 0.4, RIGHT * 0.4, color=GREY_B), txt("0", size=48, weight=BOLD, color=RLRED)).arrange(RIGHT, buff=0.4).move_to(DOWN * 1.0)
        with self.say("10.62") as (tr, t):
            self.cue(tr, t, {"en": "A cross-encoder reranker reorders", "uz": "Kross-enkoderli qayta saralovchi"})
            self.play(FadeIn(row), run_time=0.6)
            self.cue(tr, t, {"en": "ceiling is zero", "uz": "shifti nolga teng"})
            self.play(FadeIn(rr), run_time=0.8)
        self.clear_all()

        # 10.63: change chunking first: the cheapest edit
        ch = chip(label("chunking"), color=GOOD, size=34).move_to(UP * 1.6)
        costs = VGroup(*[VGroup(tick(0.16), txt(label(k), size=26)).arrange(RIGHT, buff=0.25) for k in ("m7l5_no_model", "no_training", "m7l5_one_rebuild")]).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(DOWN * 0.3)
        up = VGroup(Arrow(DOWN * 0.5, UP * 0.5, color=GOOD), txt(label("ceiling"), size=26, color=GOOD)).arrange(RIGHT, buff=0.2).move_to(RIGHT * 4.2 + DOWN * 0.3)
        with self.say("10.63") as (tr, t):
            self.play(FadeIn(ch), run_time=0.5)
            self.cue(tr, t, {"en": "no model, no training", "uz": "na model, na oʻqitish kerak"})
            self.play(FadeIn(costs, lag_ratio=0.3), run_time=1.0)
            self.cue(tr, t, {"en": "raises the ceiling", "uz": "uni koʻtaradigan yagona oʻzgartirishdir"})
            self.play(FadeIn(up), run_time=0.6)
        self.clear_all()

        # 10.64: measure honestly: four rows (recording needed)
        names = [label(k) for k in ("m7l5_fixed_size", "sentence_chunking", "m7l5_semantic", "m7l5_hierarchical")]
        tab = grid_table([[txt(n, size=24), txt("—", size=24, color=GREY_B)] for n in names], [4.0, 2.4], head=[txt("", size=22), txt("recall@5", size=22)], row_h=0.7)
        tab.move_to(UP * 0.2)
        fr = hypo(tab, note=False)
        with self.say("10.64") as (tr, t):
            self.cue(tr, t, {"en": "We rebuild the index under each strategy", "uz": "Indeksni har bir usul bilan qayta quramiz"})
            self.play(FadeIn(tab), run_time=0.8)
            self.cue(tr, t, {"en": "A table with four rows", "uz": "Toʻrt qatorli jadval"})
            self.play(Create(fr[0]), FadeIn(rec(1)), run_time=0.8)
        self.clear_all()

        # 10.65: the ceiling is set at build time, the floor at query time
        top = Line(LEFT * 5, RIGHT * 5, color=GOOD, stroke_width=5).move_to(UP * 1.3)
        flo = Line(LEFT * 5, RIGHT * 5, color=RLRED, stroke_width=5).move_to(DOWN * 1.0)
        tl = txt(label("ceiling"), size=26, color=GOOD).next_to(top, UP, buff=0.15).align_to(top, LEFT)
        fl = txt(label("m7l5_floor"), size=26, color=RLRED).next_to(flo, DOWN, buff=0.15).align_to(flo, LEFT)
        gap_ = DoubleArrow(top.get_center() + DOWN * 0.1, flo.get_center() + UP * 0.1, buff=0, color=GREY_B)
        with self.say("10.65") as (tr, t):
            self.cue(tr, t, {"en": "a ceiling set when the index is built", "uz": "shifti indeks qurilganda"})
            self.play(Create(top), FadeIn(tl), run_time=0.7)
            self.cue(tr, t, {"en": "a floor set when the query arrives", "uz": "poli esa soʻrov kelganda"})
            self.play(Create(flo), FadeIn(fl), run_time=0.7)
            self.cue(tr, t, {"en": "closing the gap", "uz": "farqni qisqartirishga"})
            self.play(FadeIn(gap_), run_time=0.6)
        self.clear_all()

        # 10.66: part zero recap; the floor next
        chips = VGroup(*[chip(label(k), color=SOFT, size=22) for k in ("m7l5_four_stages", "chunking", "m7l5_hierarchical", "prompt")]).arrange_in_grid(rows=2, buff=0.35).move_to(UP * 0.8)
        flo = txt(label("m7l5_floor"), size=34, weight=BOLD, color=RLRED).move_to(DOWN * 1.5)
        with self.say("10.66") as (tr, t):
            self.cue(tr, t, {"en": "That finishes part zero", "uz": "nolinchi qismni tugatamiz"})
            self.play(FadeIn(chips, lag_ratio=0.2), run_time=1.4)
            self.cue(tr, t, {"en": "Now we turn to the floor", "uz": "Endi polga oʻtamiz"})
            self.play(FadeIn(flo), run_time=0.6)
        self.clear_all()


SCENES = ["S10Lever"]
