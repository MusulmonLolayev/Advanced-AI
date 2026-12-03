"""Module 7, Lecture 6, section 5 (Part 0) — real event: the query that returns nothing. Lines 5.22-5.26.
Numbers: LN["kw_ranking"] (the keyword query's scores), LN["paraphrase_content"] / ["paraphrase_scores"] / ["paraphrase_in_sample"] (all zero): capture_l06.py,
recomputed in test_l06.py. The BM25 run on the class agent's real corpus does not exist: recording R1 (lines 5.25-5.26)."""
from m7_lecture06_kit import *

Q_KW = LN["q_kw"]


class S05Gap(Scene7):
    def construct(self):
        self.section_card(5)
        # 5.22: two queries with the same meaning; the first ranks the target first
        q1 = slip(Q_KW, size=26, width=5.2, color=SPARSE)
        q2 = slip(LN["q_para"], size=26, width=5.2, color=GREY_B)
        VGroup(q1, q2).arrange(DOWN, buff=0.5).move_to(LEFT * 3.6 + UP * 0.2)
        ch = bars([(sid(a), s, GOLD if a == TARGET else (SPARSE if s else GREY_B)) for a, s in LN["kw_ranking"]], vmax=max(s for _, s in LN["kw_ranking"]) * 1.2, width=5.4, height=2.4).move_to(RIGHT * 3.3 + DOWN * 0.2)
        with self.say("5.22") as (tr, t):
            self.cue(tr, t, {"uz": "maʼnosi bir xil boʻlgan ikkita soʻrovni", "en": "two queries with the same meaning"})
            self.play(FadeIn(q1), FadeIn(q2), run_time=0.9)
            self.cue(tr, t, {"uz": "Birinchisi", "en": "The first is"})
            self.play(Indicate(q1, color=SPARSE, scale_factor=1.04), run_time=0.5)
            self.cue(tr, t, {"uz": "birinchi oʻrinda turadi", "en": "comes first"})
            self.play(FadeIn(ch), run_time=1.0)
        self.clear_all()

        # 5.23: the paraphrase: stopwords out, two content words, neither in the sample, all zero
        words_ = LN["q_para"].split()
        ws = VGroup(*[txt(w_, size=36, color=(GREY_B if w_ in C.STOPWORDS else HILITE), weight=(NORMAL if w_ in C.STOPWORDS else BOLD)) for w_ in words_]).arrange(RIGHT, buff=0.35).move_to(UP * 1.8)
        strikes = VGroup(*[Line(w_.get_left() + LEFT * 0.03, w_.get_right() + RIGHT * 0.03, color=RLRED, stroke_width=3) for w_, s in zip(ws, words_) if s in C.STOPWORDS])
        zeros = bars([(sid(a), LN["paraphrase_scores"][a], GREY_B) for a in LN["ids"]], vmax=1.0, width=7.0, height=1.6).move_to(DOWN * 1.2)
        with self.say("5.23") as (tr, t):
            self.play(FadeIn(ws), run_time=0.6)
            self.cue(tr, t, {"uz": "mazmunli soʻzlar", "en": "content words"})
            if len(strikes):
                self.play(Create(strikes), run_time=0.8)
            else:
                self.wait(0.8)
            self.cue(tr, t, {"uz": "hech biri tanlanmaning hech bir joyida uchramaydi", "en": "Neither appears anywhere"})
            self.play(Indicate(VGroup(*[w_ for w_ in ws if w_.text not in C.STOPWORDS]), color=HILITE, scale_factor=1.12), run_time=0.8)
            self.cue(tr, t, {"uz": "har bir modda aynan nol ball oladi", "en": "every article scores exactly zero"})
            self.play(FadeIn(zeros), run_time=0.9)
        self.clear_all()

        # 5.24: the target is unreachable: behind a wall; no threshold, reranker or k helps
        tgt = doc_slip(TARGET, width=3.8).move_to(RIGHT * 2.6 + UP * 0.2)
        wall = Rectangle(width=0.35, height=3.0, stroke_width=0, fill_color=RLRED, fill_opacity=0.85).move_to(LEFT * 0.4 + UP * 0.2)
        keys = VGroup(*[VGroup(chip(lab(k), color=GREY_B, size=22), cross(0.14)).arrange(RIGHT, buff=0.15) for k in ("m7l6_threshold", "reranker", "k")]).arrange(DOWN, buff=0.3).move_to(LEFT * 4.2 + UP * 0.2)
        with self.say("5.24") as (tr, t):
            self.play(FadeIn(tgt), run_time=0.5)
            self.cue(tr, t, {"uz": "yomon tartiblangani yoʻq", "en": "is not ranked badly here"})
            self.play(FadeIn(wall), run_time=0.6)
            self.cue(tr, t, {"uz": "Unga umuman yetib boʻlmaydi", "en": "It is unreachable"})
            self.play(Indicate(tgt, color=RLRED, scale_factor=1.06), run_time=0.6)
            self.cue(tr, t, {"uz": "chegara qiymat", "en": "no threshold"})
            self.play(LaggedStart(*[FadeIn(k) for k in keys], lag_ratio=0.4), run_time=1.4)
        self.clear_all()

        # 5.25: the first stage owns recall; what it misses nothing later repairs
        first = node(label("first_stage"), color=SPARSE, width=3.0, height=0.9, size=24)
        rer = node(label("cross_encoder"), color=DENSE, width=3.0, height=0.9, size=24)
        row = VGroup(first, rer).arrange(RIGHT, buff=2.4).move_to(UP * 0.6)
        miss = VGroup(arrow(first.get_right(), rer.get_left(), color=GREY_B), cross(0.2).move_to(row.get_center() + UP * 0.1))
        own = txt(label("m7l6_owns_recall"), size=26, color=SPARSE).next_to(first, DOWN, buff=0.4)
        with self.say("5.25") as (tr, t):
            self.cue(tr, t, {"uz": "yagona, lekin halokatli kamchiligi", "en": "the one fatal gap"})
            self.play(FadeIn(row), run_time=0.7)
            self.cue(tr, t, {"uz": "toʻliqlik uchun javob beradi", "en": "owns recall"})
            self.play(FadeIn(own), run_time=0.6)
            self.cue(tr, t, {"uz": "keyingi hech bir pogʻona uni tuzata olmaydi", "en": "nothing later can repair"})
            self.play(FadeIn(miss), run_time=0.8)
        self.clear_all()

        # 5.26: the run on the real corpus does not exist yet: recording R1
        frame = DashedVMobject(Rectangle(width=9.0, height=2.6, color=GREY_B, stroke_width=2), num_dashes=60).move_to(UP * 0.4)
        with self.say("5.26") as (tr, t):
            self.cue(tr, t, {"uz": "agentda BM25 indeksi yoʻq", "en": "has no BM25 index"})
            self.play(FadeIn(frame), run_time=0.7)
            self.cue(tr, t, {"uz": "biz yozib olishimiz kerak boʻlgan birinchi yozuv", "en": "the first recording we need"})
            self.play(FadeIn(rec(1)), run_time=0.6)
        self.clear_all()


SCENES = ["S05Gap"]
