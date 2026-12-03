"""Module 7, Lecture 7, section 10 (Part 0) — where each method loses recall, and the pause. Lines 10.59-10.64.
Numbers: N["exp"]["setup"]["queries"] (300 queries: the 'few hundred' of the ground-truth habit). The table is the slide's (words only)."""
from m7_lecture07_kit import *


class S10Loses(Scene7):
    def construct(self):
        self.section_card(10)
        rows = [[label("m7l7_method"), label("m7l7_saves"), label("m7l7_loses_when")],
                ["IVF", label("m7l7_computation"), label("m7l7_loses_ivf")],
                ["PQ", label("memory"), label("m7l7_loses_pq")],
                ["HNSW", label("m7l7_computation"), label("m7l7_loses_hnsw")],
                ["IVFPQ", label("m7l7_both"), label("m7l7_loses_ivfpq")]]
        tbl = grid_table(rows, [1.8, 2.6, 7.4], size=24, colors=[[HILITE, WHITE, WHITE]] * 4).move_to(UP * 1.2)
        body = tbl[0]
        # 10.59: IVF and PQ
        with self.say("10.59") as (tr, t):
            self.play(FadeIn(body[0]), FadeIn(tbl[1]), run_time=0.6)
            self.cue(tr, t, {"uz": "Ay-vi-ef hisoblashni tejaydi", "en": "IVF saves computation"})
            self.play(FadeIn(body[1]), run_time=0.7)
            self.cue(tr, t, {"uz": "Koʻpaytmali kvantlash xotirani tejaydi", "en": "Product quantization saves memory"})
            self.play(FadeIn(body[2]), run_time=0.7)
        with self.say("10.60") as (tr, t):
            self.cue(tr, t, {"uz": "Eych-en-es-dablyu hisoblashni tejaydi", "en": "HNSW saves computation"})
            self.play(FadeIn(body[3]), run_time=0.7)
            self.cue(tr, t, {"uz": "IVFPQ ikkalasini ham tejaydi", "en": "IVFPQ saves both"})
            self.play(FadeIn(body[4]), run_time=0.7)
        self.clear_all()

        # 10.61: none can tell what it missed
        cards = VGroup(*[RoundedRectangle(corner_radius=0.06, width=0.9, height=0.55, stroke_color=KEEP if i < 8 else SKIP, stroke_width=3) for i in range(10)]).arrange(RIGHT, buff=0.15).move_to(UP * 1.4)
        qs = VGroup(*[txt("?", size=30, weight=BOLD, color=RLRED).next_to(cards[i], DOWN, buff=0.2) for i in (8, 9)])
        truth = chip(label("m7l7_exhaustive_truth"), color=GOOD, size=28).move_to(DOWN * 0.6)
        once = txt(label("m7l7_once_on_sample"), size=26, color=GREY_B).next_to(truth, DOWN, buff=0.4)
        with self.say("10.61") as (tr, t):
            self.play(FadeIn(cards), run_time=0.6)
            self.cue(tr, t, {"uz": "nimani oʻtkazib yuborganini", "en": "what they missed"})
            self.play(FadeIn(qs), run_time=0.6)
            self.cue(tr, t, {"uz": "toʻliq qidiruvdan olingan etalonga nisbatan", "en": "exhaustive ground truth"})
            self.play(FadeIn(truth), run_time=0.7)
            self.cue(tr, t, {"uz": "uni bir marta, tanlanmada", "en": "once, on a sample"})
            self.play(FadeIn(once), run_time=0.6)
        self.clear_all()

        # 10.62: pause
        extra = chip(label("m7l7_fast_no_recall"), color=RLRED, size=30)
        card = pause_card(label("m7l7_pause_recall"), extra)
        with self.say("10.62") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 10.63: the answer: recall@10 against exhaustive search on a few hundred queries at a stated efSearch
        qn = N["exp"]["setup"]["queries"]
        items = VGroup(tagged(f"@{N['k']}", label("recall"), after=False, size=32, value_color=HILITE, value_weight=BOLD),
                       tagged(num(qn), label("queries"), size=32, value_color=HILITE, value_weight=BOLD),
                       tagged("efSearch", label("m7l7_stated"), after=False, size=32, value_color=HILITE, value_weight=BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(LEFT * 4.0 + UP * 0.3)
        habit = fit(txt(label("m7l7_whole_selection"), size=30, weight=BOLD, color=GOOD), 5.4).move_to(RIGHT * 3.9 + UP * 0.3)
        with self.say("10.63") as (tr, t):
            self.cue(tr, t, {"uz": "Biz oʻndagi toʻliqlikni soʻraymiz", "en": "recall at ten"})
            self.play(FadeIn(items[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "bir necha yuz soʻrovda", "en": "a few hundred queries"})
            self.play(FadeIn(items[1]), run_time=0.6)
            self.cue(tr, t, {"uz": "ef-search ning aniq koʻrsatilgan qiymatida", "en": "stated setting of ef-search"})
            self.play(FadeIn(items[2]), run_time=0.6)
            self.cue(tr, t, {"uz": "indeks tanlashning butun mohiyatidir", "en": "the whole of index selection"})
            self.play(FadeIn(habit, shift=LEFT * 0.2), run_time=0.7)
        self.clear_all()

        # 10.64: the bridge to part one
        ask = txt(label("m7l7_which_closest"), size=40, weight=BOLD, color=HILITE).move_to(UP * 0.8)
        more = txt(label("m7l7_what_else"), size=32, color=GREY_B).next_to(ask, DOWN, buff=0.6)
        with self.say("10.64") as (tr, t):
            self.cue(tr, t, {"uz": "indeks faqat bitta savolga javob beradi", "en": "an index answers one question only"})
            self.play(FadeIn(ask), run_time=0.8)
            self.cue(tr, t, {"uz": "Birinchi qismda", "en": "In part one"})
            self.play(FadeIn(more), run_time=0.6)
        self.clear_all()


SCENES = ["S10Loses"]
