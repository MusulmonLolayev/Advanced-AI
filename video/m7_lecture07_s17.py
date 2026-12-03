"""Module 7, Lecture 7, section 17 (Part 1) — choosing an index, and the pause. Lines 17.101-17.106.
Numbers: N["table"] (the slide's thresholds 10^5, 10^7, 10^8 and the index per row), N["pause_corpora"] (50,000 / 2,000,000 / 200,000,000 and their rows), test_l07.py."""
from m7_lecture07_kit import *

SUPS = {7: "10⁷", 8: "10⁸"}


def corpus_cell(r):
    lo, hi = r["low"], r["high"]
    if lo == 0:
        return f"< {num(hi)}"
    if hi is None:
        return f"> {SUPS[8]}"
    return f"{num(lo) if lo not in (10 ** 7, 10 ** 8) else SUPS[round(math.log10(lo))]}–{SUPS[round(math.log10(hi))]}"


class S17Choose(Scene7):
    def construct(self):
        self.section_card(17)
        keys = ["m7l7_why_exact", "m7l7_why_hnsw", "m7l7_why_ivfpq", "m7l7_why_sharded"]
        rows = [[label("corpus"), label("index"), label("m7l7_why")]] + [[corpus_cell(r), label("exact_scan") if r["index"] == "exact scan" else r["index"], label(k)] for r, k in zip(N["table"], keys)]
        tbl = grid_table(rows, [2.3, 2.6, 7.2], size=24, colors=[[HILITE, GOOD, WHITE]] * 4).move_to(UP * 1.4)
        body = tbl[0]
        with self.say("17.101") as (tr, t):
            self.play(FadeIn(body[0]), FadeIn(tbl[1]), run_time=0.6)
            self.cue(tr, t, {"uz": "aniq koʻrib chiqishni tanlaymiz", "en": "an exact scan"})
            self.play(FadeIn(body[1]), run_time=0.7)
            self.cue(tr, t, {"uz": "eych-en-es-dablyu ni tanlaymiz", "en": "HNSW"})
            self.play(FadeIn(body[2]), run_time=0.7)
        with self.say("17.102") as (tr, t):
            self.cue(tr, t, {"uz": "IVFPQ ni tanlaymiz, chunki siqish", "en": "IVFPQ, because compression"})
            self.play(FadeIn(body[3]), run_time=0.7)
            self.cue(tr, t, {"uz": "shardlarga boʻlingan IVFPQ ni tanlaymiz", "en": "IVFPQ, sharded"})
            self.play(FadeIn(body[4]), run_time=0.7)
        with self.say("17.103") as (tr, t):
            self.cue(tr, t, {"uz": "qaysi resurs birinchi tugashiga", "en": "what runs out first"})
            self.wait(0.4)
            self.cue(tr, t, {"uz": "hech narsa tanqis emas", "en": "nothing is scarce"})
            self.play(Indicate(body[1], color=GOOD), run_time=0.8)
            self.cue(tr, t, {"uz": "vaqt tanqis", "en": "time is scarce"})
            self.play(Indicate(body[2], color=HILITE), run_time=0.8)
            self.cue(tr, t, {"uz": "xotira tanqis boʻla boshlaydi", "en": "memory becomes scarce"})
            self.play(Indicate(body[3], color=RLRED), Indicate(body[4], color=RLRED), run_time=0.8)
        self.clear_all()

        stamp = VGroup(txt("recall@10", size=34, color=GREY_B), txt("= ?", size=44, weight=BOLD, color=RLRED)).arrange(RIGHT, buff=0.3).move_to(UP * 0.9)
        pref = txt("?  ≠  ✓", size=48, weight=BOLD, color=HILITE).move_to(DOWN * 1.0)
        with self.say("17.104") as (tr, t):
            self.cue(tr, t, {"uz": "toʻliq qidiruvdan olingan etalonga nisbatan", "en": "exhaustive ground truth on a query sample"})
            self.play(FadeIn(stamp), run_time=0.8)
            self.cue(tr, t, {"uz": "qaror emas, balki shunchaki afzallik", "en": "a preference, not a decision"})
            self.play(FadeIn(pref, lag_ratio=0.3), run_time=1.0)
        self.clear_all()

        corpora = VGroup(*[tagged(num(r["n"]), label("m7l7_vectors"), size=34, value_color=HILITE, value_weight=BOLD) for r in N["pause_corpora"]]).arrange(RIGHT, buff=0.9)
        card = pause_card(label("m7l7_pause_choose"), corpora)
        with self.say("17.105") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        rows = VGroup(*[VGroup(tagged(num(r["n"]), label("m7l7_vectors"), size=32, value_color=HILITE, value_weight=BOLD), txt("→", size=32), txt(label("exact_scan") if r["index"] == "exact scan" else r["index"], size=34, weight=BOLD, color=GOOD)).arrange(RIGHT, buff=0.4)
                        for r in N["pause_corpora"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(UP * 0.4)
        with self.say("17.106") as (tr, t):
            self.cue(tr, t, {"uz": "Yigirma ming vektor uchun aniq koʻrib chiqishni", "en": "Twenty thousand: an exact scan"})
            self.play(FadeIn(rows[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "Ikki million uchun eych-en-es-dablyu ni", "en": "Two million: HNSW"})
            self.play(FadeIn(rows[1]), run_time=0.7)
            self.cue(tr, t, {"uz": "Ikki yuz million uchun", "en": "Two hundred million"})
            self.play(FadeIn(rows[2]), run_time=0.7)
            self.cue(tr, t, {"uz": "birinchi boʻlib tugaydigan resursni", "en": "names the resource running out first"})
            self.play(Indicate(rows, color=WHITE, scale_factor=1.03), run_time=0.7)
        self.clear_all()


SCENES = ["S17Choose"]
