"""Module 7, Lecture 6, section 3 (Part 0) — worked example: ranking five articles. Lines 3.12-3.16.
Numbers: LN["avgdl"], LN["ranking"], LN["terms"], LN["zero_ids"] (and LN["lengths"], LN["length_ratio"] for the UK sample): BM25 computed in capture_l06.py,
recomputed another way in test_l06.py. Uzbek video: the slide's five stand-in sentences; English video: five real UK provisions, the query of the recorded UK run."""
from m7_lecture06_kit import *

QUERY = LN["q_rank"]


def score_bars(width=9.0):
    return bars([(sid(a), s, GOLD if a == TARGET else (SPARSE if s else GREY_B)) for a, s in LN["ranking"]], vmax=max(s for _, s in LN["ranking"]) * 1.15, width=width, height=2.6)


class S03Ranking(Scene7):
    def construct(self):
        self.section_card(3)
        # 3.12: the sample and the query
        q = slip(QUERY, size=26, width=5.4, color=SPARSE).move_to(UP * 2.4)
        slips = VGroup(*[doc_slip(i, width=3.9, size=20) for i in LN["ids"]])
        slips[:3].arrange(RIGHT, buff=0.25)
        slips[3:].arrange(RIGHT, buff=0.25)
        VGroup(slips[:3], slips[3:]).arrange(DOWN, buff=0.3).move_to(DOWN * 0.1)
        avg = tagged(LN["avgdl"], label("m7l6_avg_len"), size=26, value_color=HILITE, value_weight=BOLD).move_to(DOWN * 2.3)
        with self.say("3.12") as (tr, t):
            self.cue(tr, t, {"uz": "beshta haqiqiy moddasidan", "en": "Our sample is five"})
            self.play(LaggedStart(*[FadeIn(s) for s in slips], lag_ratio=0.15), run_time=1.2)
            self.cue(tr, t, {"uz": "oʻrtacha uzunligi", "en": "average length"})
            self.play(FadeIn(avg), run_time=0.6)
            self.cue(tr, t, {"uz": "Soʻrov esa", "en": "the query is"})
            self.play(FadeIn(q), run_time=0.7)
        self.clear_all()

        # 3.13: the scores, as bars (the top two or three)
        ch = score_bars()
        ch.move_to(DOWN * 0.1)
        cols = ch[1]
        with self.say("3.13") as (tr, t):
            self.play(FadeIn(ch[0]), run_time=0.4)
            self.cue(tr, t, {"uz": "Birinchi oʻrinda", "en": "First,"})
            self.play(FadeIn(cols[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "Ikkinchi oʻrinda", "en": "Second,"})
            self.play(FadeIn(cols[1]), run_time=0.7)
            self.play(FadeIn(cols[2:]), run_time=0.8)
        self.clear_all()

        # 3.14: why: rarity, not counts (and, for the UK sample, length)
        terms = sorted(LN["terms"].items(), key=lambda kv: -kv[1]["idf"])
        pair = bars([(f"{w}  ({d['n']}/{len(LN['ids'])})", d["idf"], c) for (w, d), c in zip((terms[0], terms[-1]), (SPARSE, GREY_B))], vmax=1.6, width=4.6, height=2.0)
        pair.move_to(LEFT * 3.4 + DOWN * 0.3)
        idf_name = txt(label("m7l6_idf"), size=26, color=GREY_B).next_to(pair, UP, buff=0.4)
        ln_ = LN["lengths"]
        longest = max(ln_[TARGET], ln_[SECOND])
        lb = VGroup(*[VGroup(Rectangle(width=max(3.6 * ln_[i] / longest, 0.08), height=0.35, stroke_width=0, fill_color=c, fill_opacity=0.9),
                             txt(f"{sid(i)}  {ln_[i]}", size=22)).arrange(RIGHT, buff=0.2) for i, c in ((TARGET, GOLD), (SECOND, SPARSE))]).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        extra = VGroup(txt(label("m7l6_length_tokens"), size=26, color=GREY_B), lb).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.4 + DOWN * 0.3)
        with self.say("3.14") as (tr, t):
            self.cue(tr, t, {"uz": "Nega bir yuz sakson ikkinchi modda yutadi", "en": "Why does"})
            self.play(FadeIn(idf_name), run_time=0.5)
            self.cue(tr, t, {"uz": "Yana noyoblik tufayli", "en": "Rarity"})
            self.play(FadeIn(pair), run_time=1.0)
            self.cue(tr, t, {"uz": "teskari hujjat chastotasi bir butun mingdan uch yuz sakson olti", "en": "IDF of"})
            self.play(FadeIn(extra), run_time=1.0)
        self.clear_all()

        # 3.15: the zero scores: the index never sees them
        ch = score_bars().move_to(DOWN * 0.1)
        zeros = [g for a, g in zip([a for a, _ in LN["ranking"]], ch[1]) if a in LN["zero_ids"]]
        nv = txt(label("m7l6_never_sees"), size=28, color=LIGHT_RED).to_edge(UP, buff=SAFE + 0.5)
        with self.say("3.15") as (tr, t):
            self.play(FadeIn(ch), run_time=0.5)
            self.cue(tr, t, {"uz": "ularda soʻrovdagi birorta ham soʻz yoʻq", "en": "share no query term at all"})
            self.play(*[Indicate(z, color=RLRED, scale_factor=1.15) for z in zeros], run_time=0.9)
            self.cue(tr, t, {"uz": "U ularni umuman koʻrmaydi", "en": "It never sees them"})
            self.play(FadeIn(nv), run_time=0.7)
        self.clear_all()

        # 3.16: the next question
        q2 = txt("?", size=96, weight=BOLD, color=HILITE).move_to(RIGHT * 3.0 + UP * 0.2)
        zz = VGroup(txt(label("m7l6_zero_score"), size=24, color=GREY_B),
                    *[VGroup(txt(sid(i), size=26, weight=BOLD, color=HILITE), txt("0.00", size=28, color=LIGHT_RED)).arrange(RIGHT, buff=0.4) for i in LN["zero_ids"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(LEFT * 4.3 + UP * 0.2)
        with self.say("3.16") as (tr, t):
            self.cue(tr, t, {"uz": "keyingi boʻlimning asosiy gʻoyasi", "en": "the heart of the next section"})
            self.play(FadeIn(zz), run_time=0.6)
            self.cue(tr, t, {"uz": "nega BM25 takrorlangan soʻzlarni susaytiradi", "en": "damp repeated terms"})
            self.play(FadeIn(q2), run_time=0.8)
        self.clear_all()


SCENES = ["S03Ranking"]
