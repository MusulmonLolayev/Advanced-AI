"""Module 7, Lecture 5, section 19 (Part 1) — why this matters: recall@k is the score (slide "Why This Matters: recall@k Is the Score"). Lines 19.118-19.122
(the closing's lines 19.123-19.125 are m7_lecture05_s20.py). N["sprint"] 2; the ablation table is recording R1 (an empty dashed table)."""
from m7_lecture05_kit import *
from m7_lecture05_s10 import sprint_row


class S19Score(Scene7):
    def construct(self):
        self.section_card(19)
        # 19.118: Sprint 2 reports recall@k; each technique moves a different term
        sp = sprint_row(N["sprint"]).move_to(UP * 2.0)
        techs = VGroup(*[chip(label(k), color=SOFT, size=22) for k in ("chunking", "fusion", "m7l5_hyde", "m7l5_reranking", "m7l5_multi_hop")]).arrange(RIGHT, buff=0.3).move_to(DOWN * 0.3)
        fit(techs, 12.4)
        with self.say("19.118") as (tr, t):
            self.play(FadeIn(sp), run_time=0.6)
            self.cue(tr, t, {"en": "recall at k against the sprint one baseline", "uz": "Ikkinchi bosqichda key dagi toʻliqlik"})
            self.play(Indicate(sp[1], color=HILITE), run_time=0.6)
            self.cue(tr, t, {"en": "moves a different term", "uz": "ballning boshqa-boshqa tarkibiy qismini oʻzgartiradi"})
            self.play(FadeIn(techs, lag_ratio=0.2), run_time=1.2)
        self.clear_all()

        # 19.119: three terms of the score
        rows = VGroup(*[VGroup(chip(k, color=c, size=24), Arrow(LEFT * 0.3, RIGHT * 0.3, color=GREY_B), txt(label(w), size=26)).arrange(RIGHT, buff=0.4)
                        for k, w, c in ((label("chunking"), "ceiling", GOOD), (f"{label('fusion')} + {label('m7l5_hyde')}", "recall", SOFT), (label("m7l5_reranking"), "m7l5_precision", HILITE))])
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(UP * 0.3)
        with self.say("19.119") as (tr, t):
            self.cue(tr, t, {"en": "Chunking raises the ceiling", "uz": "Boʻlaklarga ajratish shiftni koʻtaradi"})
            self.play(FadeIn(rows[0]), run_time=0.7)
            self.cue(tr, t, {"en": "Fusion and HyDE raise first-stage recall", "uz": "Birlashtirish va HyDE birinchi pogʻonadagi toʻliqlikni oshiradi"})
            self.play(FadeIn(rows[1]), run_time=0.7)
            self.cue(tr, t, {"en": "Reranking raises precision", "uz": "Qayta saralash natijalar aniqligini oshiradi"})
            self.play(FadeIn(rows[2]), run_time=0.7)
        self.clear_all()

        # 19.120: multi-hop needs its own evaluation set
        ev = chip(label("m7l5_multi_hop"), color=GOOD, size=30).move_to(UP * 0.6)
        with self.say("19.120") as (tr, t):
            self.cue(tr, t, {"en": "its own evaluation set", "uz": "alohida baholash toʻplami"})
            self.play(FadeIn(ev), run_time=0.8)
        self.clear_all()

        # 19.121: an ablation, not a story: one row per configuration, recall@5 and recall@50 side by side (recording R1)
        names = (label("m7l5_fixed_size"), label("m7l5_hierarchical"), f"{label('m7l5_hierarchical')} + {label('fusion')}", f"{label('m7l5_hierarchical')} + {label('fusion')} + {label('m7l5_reranking')}")
        tab = grid_table([[txt(n, size=22), txt("—", size=22, color=GREY_B), txt("—", size=22, color=GREY_B)] for n in names], [4.8, 2.0, 2.0],
                         head=[txt("", size=20), txt("recall@5", size=20), txt("recall@50", size=20)], row_h=0.7)
        tab.move_to(UP * 0.5)
        fr = hypo(tab, note=False)
        gap_ = DoubleArrow(LEFT * 1.2, RIGHT * 1.2, color=HILITE).next_to(tab, DOWN, buff=0.5)
        with self.say("19.121") as (tr, t):
            self.cue(tr, t, {"en": "one row per configuration", "uz": "har bir konfiguratsiya uchun bitta qator"})
            self.play(FadeIn(tab), Create(fr[0]), FadeIn(rec(1)), run_time=1.0)
            self.cue(tr, t, {"en": "The gap between those two columns", "uz": "Shu ikki ustun orasidagi farq"})
            self.play(FadeIn(gap_), run_time=0.7)
        self.clear_all()

        # 19.122: the class agent's steps: Lectures 5, 6, 7
        steps = VGroup(*[VGroup(txt(n, size=26, color=GREY_B), chip(label(k), color=c, size=26)).arrange(RIGHT, buff=0.5)
                         for n, k, c in ((label("lecture_5"), "chunking", GOOD), (label("lecture_6"), "first_stage", SOFT), (label("lecture_7"), "index", HILITE))]).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(UP * 0.2)
        with self.say("19.122") as (tr, t):
            self.cue(tr, t, {"en": "In the course project this is the second sprint", "uz": "Kurs loyihasida bu ikkinchi bosqich"})
            self.play(FadeIn(sprint_row(N["sprint"]).to_edge(UP, buff=SAFE + 0.3)), run_time=0.6)
            self.cue(tr, t, {"en": "chunking in this lecture", "uz": "boʻlaklarga ajratishni"})
            self.play(FadeIn(steps[0]), run_time=0.6)
            self.cue(tr, t, {"en": "the first stage in the next", "uz": "keyingisida birinchi pogʻonani"})
            self.play(FadeIn(steps[1]), run_time=0.6)
            self.cue(tr, t, {"en": "the index after that", "uz": "undan keyingisida esa indeksni"})
            self.play(FadeIn(steps[2]), run_time=0.6)
        self.clear_all()


SCENES = ["S19Score"]
