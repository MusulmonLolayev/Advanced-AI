"""Module 7, Lecture 6, section 1 (Part 0) — why start with keyword search. Lines 1.2-1.6.
Real: the recorded first step of the class agent's q1_week run (the keyword search of Lecture 1, on the video's law: Labor Code or UK laws) and the
corpus size N[uz|uk]["articles"] (test_l06.py, agents/class_agent/test_class_agent.py). The BM25 index itself is not built: R1 (section 5)."""
from m7_lecture06_kit import *


class S01Keyword(Scene7):
    def construct(self):
        self.section_card(1)
        # 1.2: sparse vs dense; sparse ticked
        sp = VGroup(txt(label("m7l6_sparse"), size=30, weight=BOLD, color=SPARSE),
                    *[VGroup(tick(0.12), txt(w, size=24)).arrange(RIGHT, buff=0.2) for w in
                      (label("no_training", 1), label("m7l6_no_download"))]).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(LEFT * 3.2 + UP * 0.2)
        de = txt(label("m7l6_dense"), size=30, weight=BOLD, color=DENSE).move_to(RIGHT * 3.2 + UP * 0.2)
        with self.say("1.2") as (tr, t):
            self.cue(tr, t, {"uz": "siyrak tayanch natijani tashlab ketish vasvasasi", "en": "tempting to skip the sparse baseline"})
            self.play(FadeIn(de), FadeIn(sp[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "kalit soʻzlar indeksi tez ishlaydi", "en": "a keyword index is fast"})
            self.play(LaggedStart(*[FadeIn(r) for r in sp[1:]], lag_ratio=0.35), run_time=1.6)
            self.cue(tr, t, {"uz": "ortda qoldirish koʻpincha qiyin", "en": "hard to beat"})
            self.play(Indicate(sp[0], color=SPARSE, scale_factor=1.1), run_time=0.6)
        self.clear_all()

        # 1.3: the drafter's formulaic phrases
        phr = VGroup(chip(label("m7l6_working_time"), color=SPARSE, size=30), chip(label("m7l6_hours_per_week"), color=SPARSE, size=30)).arrange(RIGHT, buff=0.6).move_to(UP * 0.4)
        note = tick(0.25).move_to(DOWN * 1.2)
        with self.say("1.3") as (tr, t):
            self.cue(tr, t, {"uz": "maʼlum bir qolip asosida", "en": "formulaic"})
            self.play(FadeIn(phr[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "«ish vaqti», «haftasiga» va «soat»", "en": "hours per week"})
            self.play(FadeIn(phr[1]), run_time=0.6)
            self.cue(tr, t, {"uz": "bir maʼnoli yozishga", "en": "unambiguous"})
            self.play(FadeIn(note), run_time=0.7)
        self.clear_all()

        # 1.4: the class agent's keyword search, as recorded (first step of q1_week)
        first = turns("q1_week")[0]
        head = VGroup(txt(label("m7_q_week"), size=26, weight=BOLD), txt(label("m7_real_run"), size=20, color=GREY_B)).arrange(DOWN, buff=0.1).to_edge(UP, buff=SAFE + 0.3)
        act1 = trace_line("action", first[1], size=22)
        obs = mono(first[2].splitlines()[0], size=22, color=GOOD)
        count = tagged(LN["articles"], label("m7_articles"), size=28, value_color=HILITE, value_weight=BOLD)
        rows = VGroup(act1, obs, count).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(DOWN * 0.3)
        with self.say("1.4") as (tr, t):
            self.play(FadeIn(head), run_time=0.5)
            self.cue(tr, t, {"uz": "allaqachon kalit soʻzlar boʻyicha qidiradi", "en": "already searches by keywords"})
            self.play(FadeIn(act1), run_time=0.7)
            self.cue(tr, t, {"uz": "Yozib olingan yurishda", "en": "In the recorded run"})
            self.play(FadeIn(obs), FadeIn(count), run_time=0.8)
            self.cue(tr, t, {"uz": "qoʻpol sanashni", "en": "crude count"})
            self.play(Indicate(act1, color=HILITE), run_time=0.6)
        self.clear_all()

        # 1.5: BM25 as the number to beat
        bar = Rectangle(width=4.0, height=0.7, stroke_width=0, fill_color=SPARSE, fill_opacity=0.9).move_to(LEFT * 1.8 + UP * 0.2)
        name = txt(NAME["bm25"], size=30, weight=BOLD).move_to(bar)
        line_ = DashedLine(RIGHT * 2.6 + UP * 1.2, RIGHT * 2.6 + DOWN * 0.8, color=WHITE)
        dense = chip(label("m7l6_dense"), color=DENSE, size=26).move_to(RIGHT * 4.6 + DOWN * 0.2)
        with self.say("1.5") as (tr, t):
            self.cue(tr, t, {"uz": "qasddan zaif raqibi emas", "en": "not the straw man"})
            self.play(FadeIn(bar), FadeIn(name), run_time=0.7)
            self.cue(tr, t, {"uz": "ortda qoldirishi kerak boʻlgan sondir", "en": "has to beat"})
            self.play(Create(line_), FadeIn(dense), run_time=0.9)
        self.clear_all()

        # 1.6: build, measure, then decide
        steps = [chip(lab(k), color=c, size=30) for k, c in (("m7l6_build", GOOD), ("m7l6_measure", GOOD), ("m7l6_decide", GREY_B))]
        row = VGroup(steps[0], arrow(LEFT, RIGHT).scale(0.5), steps[1], arrow(LEFT, RIGHT).scale(0.5), steps[2]).arrange(RIGHT, buff=0.35).move_to(UP * 0.2)
        with self.say("1.6") as (tr, t):
            self.cue(tr, t, {"uz": "yarim kunda", "en": "in an afternoon"})
            self.play(FadeIn(row[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "oʻlchab olamiz", "en": "measure it"})
            self.play(FadeIn(row[1:4]), run_time=0.7)
            self.cue(tr, t, {"uz": "kirishishga arziydimi", "en": "worth doing"})
            self.play(FadeIn(row[4]), run_time=0.6)
        self.clear_all()


SCENES = ["S01Keyword"]
