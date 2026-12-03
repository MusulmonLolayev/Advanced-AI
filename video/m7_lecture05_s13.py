"""Module 7, Lecture 5, section 13 (Part 1) — two ways to score a query against a chunk (slide "Two Ways to Score a Query Against a Chunk";
Nogueira & Cho, 2019). Lines 13.79-13.83. The cross-encoder's scores are recording R3 (not built); what is shown is only which candidate's real text speaks
of the group in the question (checked in test_l05.py by string search)."""
from m7_lecture05_kit import *


class S13TwoWays(Scene7):
    def construct(self):
        self.section_card(13)
        # 13.79: the first-stage retriever: independent encodings, chunk side precomputed
        q = node(label("query"), color=THINK, width=2.2, height=0.8, size=24)
        c = node(label("m7l5_chunk"), color=GOOD, width=2.2, height=0.8, size=24)
        enc = VGroup(VGroup(q, node(label("encoder"), color=GREY_B, width=2.4, height=0.8, size=22)).arrange(RIGHT, buff=0.5),
                     VGroup(c, node(label("encoder"), color=GREY_B, width=2.4, height=0.8, size=22)).arrange(RIGHT, buff=0.5)).arrange(DOWN, buff=0.7).move_to(LEFT * 2.5 + UP * 0.6)
        cmp_ = VGroup(Arrow(LEFT * 0.4, RIGHT * 0.4, color=GREY_B), txt("·", size=54, color=HILITE)).arrange(RIGHT, buff=0.3).next_to(enc, RIGHT, buff=0.5)
        pre = txt(label("m7l5_precomputed"), size=22, color=GOOD).next_to(enc[1], DOWN, buff=0.3)
        with self.say("13.79") as (tr, t):
            self.cue(tr, t, {"en": "encodes the query and each chunk independently", "uz": "soʻrovni va har bir boʻlakni bir-biridan mustaqil ravishda kodlaydi"})
            self.play(FadeIn(enc), run_time=0.9)
            self.cue(tr, t, {"en": "computed once", "uz": "Boʻlaklar tomoni bir marta hisoblanadi"})
            self.play(FadeIn(pre), FadeIn(cmp_), run_time=0.7)
        self.clear_all()

        # 13.80: the cross-encoder: one sequence, one score, a pass for every pair
        seq = mono("query [SEP] chunk", size=24, color=WHITE)
        box = node(label("cross_encoder"), color=SOFT, width=3.6, height=0.9, size=24)
        score = txt("…", size=36, color=HILITE)
        flow = VGroup(seq, Arrow(LEFT * 0.3, RIGHT * 0.3, color=GREY_B), box, Arrow(LEFT * 0.3, RIGHT * 0.3, color=GREY_B), score).arrange(RIGHT, buff=0.3).move_to(UP * 0.8)
        fit(flow, 12.4)
        passes = hypo(VGroup(*[mono(f"query [SEP] chunk {i}", size=20, color=GREY_A) for i in (1, 2, 3)]).arrange(DOWN, buff=0.15), note=True).move_to(DOWN * 1.4)
        with self.say("13.80") as (tr, t):
            self.cue(tr, t, {"en": "together, as one sequence", "uz": "bitta ketma-ketlik sifatida"})
            self.play(FadeIn(flow), run_time=1.0)
            self.cue(tr, t, {"en": "Nothing can be precomputed", "uz": "hech narsani oldindan hisoblab boʻlmaydi"})
            self.play(FadeIn(passes), run_time=0.7)
        self.clear_all()

        # 13.81: two people who summarise separately, one who reads side by side
        ic = VGroup(chip(label("m7l5_bi_encoder"), color=GOOD, size=26), chip(label("cross_encoder"), color=SOFT, size=26)).arrange(DOWN, buff=0.8).move_to(UP * 0.4)
        two = ic
        with self.say("13.81") as (tr, t):
            self.cue(tr, t, {"en": "each summarise a page separately", "uz": "har biri oʻz sahifasini alohida xulosa qiladi"})
            self.play(FadeIn(ic[0]), run_time=0.8)
            self.cue(tr, t, {"en": "reads the question and the page side by side", "uz": "savol bilan sahifani yonma-yon qoʻyib oʻqiydi"})
            self.play(FadeIn(ic[1]), run_time=0.8)
        self.clear_all()

        # 13.82: our two candidates: only one speaks of the group in the question (the real text; no scores invented)
        q = slip(label("m7l5_scr_query"), size=26, width=6.5).move_to(UP * 2.0)
        who = "young" if UK else SP["hours"]                    # UK: the text speaks of young workers; Labor Code: only Art. 415 holds the hours
        cands = []
        for cid in (DECOY, ANSWER):
            ok = who in ARTICLES[cid]["text"]
            row = VGroup(mono(ref(cid), size=24, color=WHITE), tick(0.2) if ok else cross(0.2)).arrange(RIGHT, buff=0.5)
            cands.append(row)
        cc = VGroup(*cands).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(DOWN * 0.1)
        lab = squeeze(txt(label("m7l5_speaks_of_group"), size=24, color=GREY_B).next_to(cc, RIGHT, buff=0.8))
        with self.say("13.82") as (tr, t):
            self.play(FadeIn(q), run_time=0.5)
            self.cue(tr, t, {"en": "the first stage proposes", "uz": "birinchi pogʻona bir yuz sakson uchinchi"})
            self.play(FadeIn(cc, lag_ratio=0.4), run_time=1.0)
            self.cue(tr, t, {"en": "only regulation five A", "uz": "faqat toʻrt yuz oʻn beshinchi moddada son borligini"})
            self.play(FadeIn(lab), FadeIn(rec(3)), run_time=0.6)
        self.clear_all()

        # 13.83: the reference
        ref_ = txt(label("m7l5_ref_nogueira"), size=32).move_to(UP * 0.3)
        with self.say("13.83") as (tr, t):
            self.play(FadeIn(ref_), run_time=0.6)
            self.cue(tr, t, {"en": "the standard second stage", "uz": "ikkinchi pogʻonaning standart usuli"})
            self.play(Indicate(ref_, color=HILITE, scale_factor=1.03), run_time=0.6)
        self.clear_all()


SCENES = ["S13TwoWays"]
