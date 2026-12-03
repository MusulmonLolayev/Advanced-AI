"""Module 7, Lecture 5, section 11 (Part 1) — why first-stage retrieval is not enough (slide "Why Isn't First-Stage Retrieval Enough?").
Lines 11.67-11.72. Numbers: the crude search's scores for the query D["naive_query"] (D["naive"], D["naive_rank_*"], D["naive_score_*"]), N["project_articles"],
N["first_stage"], N["pass_ratio"] 147.4, D["search_ranked"] / D["gold"] (the recorded search); all asserted in test_l05.py."""
from m7_lecture05_kit import *
from m7_lecture01_kit import article_card


class S11FirstStage(Scene7):
    def construct(self):
        self.section_card(11)
        # 11.67: the first stage scores query and chunk separately, then compares two summaries
        def vec(vals, color):
            return VGroup(*[Rectangle(width=0.35, height=h, stroke_width=0, fill_color=color, fill_opacity=0.8) for h in vals]).arrange(RIGHT, buff=0.08, aligned_edge=DOWN)
        qv = VGroup(vec((0.4, 0.9, 0.6, 0.3), THINK), txt(label("query"), size=22, color=THINK)).arrange(DOWN, buff=0.2)
        cv = VGroup(vec((0.5, 0.8, 0.5, 0.4), GOOD), txt(label("m7l5_chunk"), size=22, color=GOOD)).arrange(DOWN, buff=0.2)
        dot_ = txt("·", size=60, color=HILITE)
        row = VGroup(qv, dot_, cv).arrange(RIGHT, buff=1.0).move_to(UP * 0.5)
        with self.say("11.67") as (tr, t):
            self.cue(tr, t, {"en": "must score every chunk", "uz": "har bir boʻlakka ball qoʻyishi kerak"})
            self.play(FadeIn(cv), run_time=0.6)
            self.cue(tr, t, {"en": "at the query and at the chunk separately", "uz": "soʻrovga va boʻlakka alohida-alohida qaraydi"})
            self.play(FadeIn(qv), run_time=0.7)
            self.cue(tr, t, {"en": "compares the two summaries", "uz": "ikkala xulosani solishtiradi"})
            self.play(FadeIn(dot_), run_time=0.5)
        self.clear_all()

        # 11.68: it loses the interaction: the decoy matches the words and states no limit for the group
        phrase = "48 hours" if UK else "415-moddasi"
        card = article_card(DECOY, phrase, chars=360, width=10.5, size=20).move_to(UP * 0.7)
        note = VGroup(cross(0.16), txt(label("m7l5_no_limit_for_them"), size=26, color=RLRED)).arrange(RIGHT, buff=0.2).next_to(card, DOWN, buff=0.4)
        with self.say("11.68") as (tr, t):
            self.play(FadeIn(card), run_time=0.7)
            self.cue(tr, t, {"en": "precomputed", "uz": "oldindan bajarib qoʻyish mumkin"})
            self.wait(0.3)
            self.cue(tr, t, {"en": "loses the interaction", "uz": "oʻzaro taʼsir yoʻqoladi"})
            self.play(Indicate(card, color=HILITE, scale_factor=1.01), run_time=0.7)
            self.cue(tr, t, {"en": "its limit is the general one", "uz": "modda hech qanday chegarani belgilamasligi"})
            self.play(FadeIn(note), run_time=0.6)
        self.clear_all()

        # 11.69: the crude search's real ranking for that query
        ids = [h["id"] for h in D["naive"]]
        res = ranked([ref(i) for i in ids], size=24, hi={ref(ANSWER), ref(DECOY)}, scores={ref(h["id"]): h["score"] for h in D["naive"]})
        res.move_to(DOWN * 0.3)
        head = mono(f"search[{D['naive_query']}]", size=20, color=GOOD).to_edge(UP, buff=SAFE + 0.4)
        a_tag = txt(label("m7_final"), size=20, color=GOOD).next_to(res[D["naive_rank_answer"] - 1], RIGHT, buff=0.5)
        d_tag = txt(label("m7l5_decoy"), size=20, color=HILITE).next_to(res[D["naive_rank_decoy"] - 1], RIGHT, buff=0.5)
        with self.say("11.69") as (tr, t):
            self.play(FadeIn(head), run_time=0.4)
            self.cue(tr, t, {"en": "Our crude search shows the effect", "uz": "Sodda qidiruvimiz bu taʼsirni koʻrsatadi"})
            self.play(FadeIn(res, lag_ratio=0.15), run_time=1.6)
            self.cue(tr, t, {"en": "it scores", "uz": "oʻn toʻrt"})
            self.play(FadeIn(a_tag), run_time=0.5)
            self.cue(tr, t, {"en": "puts the decoy", "uz": "chalgʻituvchi modda beshinchi oʻringa chiqadi"})
            self.play(FadeIn(d_tag), run_time=0.5)
        self.clear_all()

        # 11.70: two stages: 7,368 passes narrow to 50: about 147 times fewer
        all_ = tagged(tok(N["project_articles"]), label("m7l5_passes"), size=34, value_color=HILITE, value_weight=BOLD).move_to(LEFT * 3.3 + UP * 1.0)
        few = tagged(N["first_stage"], label("m7l5_passes"), size=34, value_color=GOOD, value_weight=BOLD).move_to(RIGHT * 3.3 + UP * 1.0)
        if all_.get_right()[0] > few.get_left()[0] - 1.2:      # a longer Uzbek label: shrink both and push them to the two sides (the English frame is left as it was)
            for m_ in (all_, few):
                m_.scale(0.78)
            all_.shift(RIGHT * (-6.6 - all_.get_left()[0]) + UP * (1.0 - all_.get_center()[1]))
            few.shift(RIGHT * (6.6 - few.get_right()[0]) + UP * (1.0 - few.get_center()[1]))
        arr = Arrow(all_.get_right(), few.get_left(), buff=0.3, color=GREY_B)
        ratio = txt(f"÷ {N['pass_ratio']}", size=44, weight=BOLD, color=HILITE).move_to(DOWN * 1.0)
        with self.say("11.70") as (tr, t):
            self.cue(tr, t, {"en": "retrieve fifty candidates cheaply", "uz": "ellikta nomzodni qidirib topamiz"})
            self.play(FadeIn(all_), run_time=0.6)
            self.cue(tr, t, {"en": "instead of seven thousand", "uz": "yetti ming uch yuz oltmish sakkiz marta emas"})
            self.play(FadeIn(arr), FadeIn(few), run_time=0.8)
            self.cue(tr, t, {"en": "one hundred forty-seven times fewer", "uz": "bir yuz qirq yetti marta kamroq"})
            self.play(FadeIn(ratio), run_time=0.6)
        self.clear_all()

        # 11.71: recall is the first stage's job, precision the second's
        r_ = VGroup(chip(label("recall"), color=GOOD, size=30), Arrow(LEFT * 0.4, RIGHT * 0.4, color=GREY_B), txt(label("first_stage"), size=28)).arrange(RIGHT, buff=0.4)
        p_ = VGroup(chip(label("m7l5_precision"), color=SOFT, size=30), Arrow(LEFT * 0.4, RIGHT * 0.4, color=GREY_B), txt(label("m7l5_second_stage"), size=28)).arrange(RIGHT, buff=0.4)
        both = VGroup(r_, p_).arrange(DOWN, aligned_edge=LEFT, buff=0.8).move_to(UP * 0.3)
        with self.say("11.71") as (tr, t):
            self.cue(tr, t, {"en": "Recall is the first stage's job", "uz": "Toʻliqlik birinchi pogʻonaning vazifasi"})
            self.play(FadeIn(r_), run_time=0.7)
            self.cue(tr, t, {"en": "Precision is the second stage's job", "uz": "Natijalar aniqligi (precision) esa ikkinchi pogʻonaning vazifasi"})
            self.play(FadeIn(p_), run_time=0.7)
        self.clear_all()

        # 11.72: five places against fifty: the recorded search's five, then the wider pool
        five = slots(D["search_ranked"], gold=D["gold"]).move_to(UP * 1.4)
        cells = VGroup(*[Square(side_length=0.3, stroke_color=GREY_D, stroke_width=2) for _ in range(N["first_stage"])]).arrange_in_grid(rows=2, buff=0.08).move_to(DOWN * 0.8)
        with self.say("11.72") as (tr, t):
            self.cue(tr, t, {"en": "in our recorded search", "uz": "yozib olingan qidiruvimizda"})
            self.play(FadeIn(five), run_time=0.7)
            self.cue(tr, t, {"en": "fifty places instead of five", "uz": "ellikta oʻrin berish"})
            self.play(FadeIn(cells), run_time=0.9)
        self.clear_all()


SCENES = ["S11FirstStage"]
