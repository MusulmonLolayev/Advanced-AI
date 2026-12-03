"""Module 7, Lecture 6, section 2 (Part 0) — BM25: rarity times damped frequency. Lines 2.7-2.11.
Numbers: LN["terms"] (n articles containing a query term, its IDF), N["k1_range"], N["b"] (slide), LN["ids"] (the five-article sample): test_l06.py."""
from m7_lecture06_kit import *


class S02Formula(Scene7):
    def construct(self):
        self.section_card(2)
        # 2.7: score = sum over query terms of rarity x frequency
        f = txt(NAME["scr_score"], size=40, color=WHITE).move_to(UP * 1.2)
        rare = VGroup(txt(label("m7l6_how_rare"), size=28, color=SPARSE), txt(NAME["scr_idf_short"], size=26, color=GREY_B)).arrange(DOWN, buff=0.15)
        often = VGroup(txt(label("m7l6_how_often"), size=28, color=DENSE), txt(NAME["scr_tf_short"], size=26, color=GREY_B)).arrange(DOWN, buff=0.15)
        VGroup(rare, often).arrange(RIGHT, buff=2.0).move_to(DOWN * 1.0)
        with self.say("2.7") as (tr, t):
            self.cue(tr, t, {"uz": "soʻrovdagi har bir soʻz uchun ikki narsani hisobga olib, ularni qoʻshib boradi", "en": "adding up, for each query term"})
            self.play(FadeIn(f), run_time=0.8)
            self.cue(tr, t, {"uz": "bu soʻz korpusda qanchalik noyob", "en": "how rare the term is"})
            self.play(FadeIn(rare), run_time=0.6)
            self.cue(tr, t, {"uz": "necha marta uchraydi", "en": "how often it appears"})
            self.play(FadeIn(often), run_time=0.6)
        self.clear_all()

        # 2.8: the IDF formula; a rare and a common term
        f = fit(txt(NAME["scr_idf"], size=30), 12.4).move_to(UP * 2.0)
        terms = sorted(LN["terms"].items(), key=lambda kv: kv[1]["n"])
        rare_t, common_t = terms[0], terms[-1]
        pair = bars([(f"{w}  ({d['n']}/{len(LN['ids'])})", d["idf"], c) for (w, d), c in ((rare_t, SPARSE), (common_t, GREY_B))], vmax=1.5, width=5.0, height=2.0)
        pair.move_to(DOWN * 0.9)
        with self.say("2.8") as (tr, t):
            self.cue(tr, t, {"uz": "teskari hujjat chastotasi", "en": "the inverse document frequency"})
            self.play(FadeIn(f), run_time=0.9)
            self.cue(tr, t, {"uz": "ulardan nechtasida shu soʻz uchrashini", "en": "how many of them contain the term"})
            self.play(FadeIn(pair), run_time=1.0)
        self.clear_all()

        # 2.9: the frequency part and the length factor
        f = fit(txt(NAME["scr_tf"], size=30), 12.4).move_to(UP * 1.0)
        box_ = SurroundingRectangle(f, buff=0.25, corner_radius=0.1, color=GREY_B, stroke_width=2)
        lf = VGroup(txt(label("m7l6_length_factor"), size=26, color=GOOD), txt(NAME["scr_lenfac"], size=30)).arrange(DOWN, buff=0.2).move_to(DOWN * 1.5)
        with self.say("2.9") as (tr, t):
            self.cue(tr, t, {"uz": "soʻzning shu hujjatda necha marta uchrashi", "en": "the number of times the term occurs here"})
            self.play(FadeIn(f), Create(box_), run_time=1.0)
            self.cue(tr, t, {"uz": "Uzunlik koeffitsiyenti esa", "en": "The length factor"})
            self.play(FadeIn(lf), run_time=0.8)
        self.clear_all()

        # 2.10: the two knobs
        k1 = VGroup(txt(NAME["scr_k1"], size=44, weight=BOLD, color=SPARSE), txt(label("m7l6_k1_does"), size=26),
                    tagged(f"{N['k1_range'][0]}–{N['k1_range'][1]}", label("m7l6_typically"), after=False, size=26, value_color=HILITE)).arrange(DOWN, buff=0.25)
        k1 = fit(k1, 6.4).move_to(LEFT * 3.4)          # a long Uzbek caption shrinks to its half of the frame; English is narrower, unchanged
        bb = VGroup(txt(NAME["scr_b"], size=44, weight=BOLD, color=DENSE), txt(label("m7l6_b_does"), size=26),
                    tagged(N["b"], label("m7l6_typically"), after=False, size=26, value_color=HILITE)).arrange(DOWN, buff=0.25)
        bb = fit(bb, 6.4).move_to(RIGHT * 3.4)
        with self.say("2.10") as (tr, t):
            self.cue(tr, t, {"uz": "takrorlar qanchalik tez foyda bermay qolishini", "en": "how fast repeats stop helping"})
            self.play(FadeIn(k1), run_time=0.9)
            self.cue(tr, t, {"uz": "uzun hujjatlarni qanchalik jazolashimizni", "en": "punish long documents"})
            self.play(FadeIn(bb), run_time=0.9)
        self.clear_all()

        # 2.11: the five-provision sample (the slide's stand-in text for Uzbek, real UK provisions for English)
        slips = VGroup(*[doc_slip(i, width=3.2) for i in LN["ids"]])
        slips[:3].arrange(RIGHT, buff=0.3)
        slips[3:].arrange(RIGHT, buff=0.3)
        VGroup(slips[:3], slips[3:]).arrange(DOWN, buff=0.4).move_to(UP * 0.4)
        cap = txt(label("m7l6_real_provisions"), size=22, color=GREY_B).next_to(slips, DOWN, buff=0.4)
        with self.say("2.11") as (tr, t):
            self.cue(tr, t, {"uz": "beshta haqiqiy moddasidan iborat tanlanma olamiz", "en": "we take a sample of five"})
            self.play(LaggedStart(*[FadeIn(s) for s in slips], lag_ratio=0.2), FadeIn(cap), run_time=1.6)
            self.cue(tr, t, {"uz": "beshta moddaning hammasini tartiblab chiqaylik", "en": "Let's rank all five"})
            self.play(Indicate(slips[0], color=HILITE, scale_factor=1.05), run_time=0.7)
        self.clear_all()


SCENES = ["S02Formula"]
