"""Module 7, Lecture 8, section 7 (Part 0) — how many queries is enough? Lines 7.50-7.56.
Numbers: N["ci"] (the 95 % interval 1.96 sqrt(p (1 - p) / n) at p = 0.20 for the figure script's sizes), N["ci_study"], N["improvement"], N["pause_n"]:
test_l08.py: test_intervals."""
from m7_lecture08_kit import *


class S07Queries(Scene7):
    def construct(self):
        self.section_card(7)
        # 7.50: the interval's formula
        f = txt("1.96 · √( p · (1 − p) / n )", size=48, color=HILITE).move_to(UP * 1.2)
        name = txt(label("m7l8_half_width"), size=28, color=GREY_B).next_to(f, UP, buff=0.4)
        with self.say("7.50") as (tr, t):
            self.cue(tr, t, {"uz": "standart xatosi bor baho", "en": "an estimate with a standard error"})
            self.play(FadeIn(f), run_time=0.7)
            self.cue(tr, t, {"uz": "toʻqson besh foizlik ishonch oraligʻi", "en": "ninety-five percent interval"})
            self.play(FadeIn(name), run_time=0.9)
        self.clear_all()

        # 7.51: twenty queries
        iv = interval(20).move_to(UP * 0.3)
        rate = txt(f"p = {N['p_hat']}", size=26, color=HILITE).move_to(DOWN * 1.4)
        cant = cross(0.3).move_to(DOWN * 2.3)
        with self.say("7.51") as (tr, t):
            self.cue(tr, t, {"uz": "yigirma foiz atrofida", "en": "near twenty percent"})
            self.play(FadeIn(iv[0:2]), FadeIn(iv[3]), FadeIn(rate), run_time=0.8)
            self.cue(tr, t, {"uz": "plyus-minus oʻn yetti yarim foiz punktini", "en": "plus or minus seventeen and a half"})
            self.play(FadeIn(iv[2]), FadeIn(iv[4]), FadeIn(iv[5]), run_time=0.9)
            self.cue(tr, t, {"uz": "zoʻr agentni buzuq agentdan ajrata olmaydi", "en": "cannot tell an excellent agent"})
            self.play(FadeIn(cant), run_time=0.7)
        self.clear_all()

        # 7.52: two hundred queries
        a = interval(20).move_to(UP * 1.6)
        b = interval(200).move_to(DOWN * 0.1)
        study = tagged(N["study_queries"], label("queries"), size=26, value_color=HILITE, value_weight=BOLD).move_to(DOWN * 2.1)
        with self.say("7.52") as (tr, t):
            self.play(FadeIn(a), run_time=0.6)
            self.cue(tr, t, {"uz": "Ikki yuz soʻrov esa", "en": "Two hundred queries"})
            self.play(FadeIn(b), run_time=0.9)
            self.cue(tr, t, {"uz": "Ikki yuz ikki soʻrovlik tadqiqot", "en": "the two-hundred-two-query study"})
            self.play(FadeIn(study), run_time=0.7)
        self.clear_all()

        # 7.53: a 0.3-point improvement is noise
        iv = interval(200, name=False).move_to(UP * 0.4)
        x = lambda v: iv[0].get_left()[0] + 9.0 * v / 100
        a_ = Line([x(20), 0.5, 0], [x(20), 0.95, 0], color=GOOD, stroke_width=5)
        b_ = Line([x(20 + N["improvement"]), 0.5, 0], [x(20 + N["improvement"]), 0.95, 0], color=HILITE, stroke_width=5)
        gap = tagged(N["improvement"], label("m7l8_points"), size=30, value_color=HILITE, value_weight=BOLD).move_to(DOWN * 1.2)
        noise = cross(0.4).move_to(DOWN * 2.2)
        with self.say("7.53") as (tr, t):
            self.play(FadeIn(iv), run_time=0.6)
            self.cue(tr, t, {"uz": "ikki yurishi orasidagi", "en": "between two runs"})
            self.play(FadeIn(a_), FadeIn(b_), FadeIn(gap), run_time=0.9)
            self.cue(tr, t, {"uz": "Bu shovqin", "en": "It is noise"})
            self.play(FadeIn(noise), run_time=0.7)
        self.clear_all()

        # 7.54: the curve: half-width against the number of queries (the slide's six sizes)
        rows = N["ci"]
        top = rows[0]["half"]
        xs = [-5 + 2.0 * i for i in range(len(rows))]
        ys = [-1.6 + 3.6 * r["half"] / top for r in rows]
        pts = [[x_, y_, 0] for x_, y_ in zip(xs, ys)]
        axis = Line([-5.6, -1.9, 0], [5.6, -1.9, 0], color=GREY_B, stroke_width=2)
        curve = VMobject(color=RLBLUE, stroke_width=5).set_points_smoothly(pts)
        dts = VGroup(*[Dot(p, radius=0.08, color=RLBLUE) for p in pts])
        ns = VGroup(*[txt(str(r["n"]), size=22, color=GREY_B).move_to([x_, -2.3, 0]) for x_, r in zip(xs, rows)])
        hs = VGroup(*[txt(f"±{r['half']}", size=22, color=HILITE).next_to(p, UP, buff=0.15) for p, r in zip(pts, rows)])
        xl = txt(label("queries"), size=22, color=GREY_B).move_to([0, -2.85, 0])
        with self.say("7.54") as (tr, t):
            self.play(FadeIn(axis), FadeIn(ns), FadeIn(xl), run_time=0.6)
            self.cue(tr, t, {"uz": "Yarim kenglik", "en": "The half-width falls"})
            self.play(Create(curve), FadeIn(dts), run_time=1.2)
            self.cue(tr, t, {"uz": "har bir keyingi yutuq avvalgisidan qimmatroq tushadi", "en": "costs more than the last"})
            self.play(FadeIn(hs, lag_ratio=0.2), run_time=1.0)
        self.clear_all()

        # 7.55: pause
        card = pause_card(label("m7l8_pause_how_many"), tagged(N["pause_half"], label("m7l8_points"), size=34, value_color=HILITE, value_weight=BOLD))
        with self.say("7.55") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 7.56: the answer
        ans = tagged(N["pause_n"], label("queries"), size=60, value_color=HILITE, value_weight=BOLD).move_to(UP * 0.8)
        cmp_ = VGroup(tagged(N["study_queries"], label("queries"), size=28, color=GREY_B), txt("→", size=28), tagged(N["pause_n"], label("queries"), size=28, color=HILITE)).arrange(RIGHT, buff=0.4).move_to(DOWN * 1.0)
        pre = tagged(N["pause_half"], label("m7l8_points"), size=28, color=HEAD_BLUE).move_to(DOWN * 2.2)
        with self.say("7.56") as (tr, t):
            self.cue(tr, t, {"uz": "Taxminan toʻqqiz yuz sakson toʻrtta", "en": "About nine hundred eighty-four"})
            self.play(FadeIn(ans), run_time=0.8)
            self.cue(tr, t, {"uz": "ikki yuz soʻrovdan qariyb besh baravar koʻp", "en": "the two hundred of the study"})
            self.play(FadeIn(cmp_), run_time=0.8)
            self.cue(tr, t, {"uz": "bizga qanday oraliq kerakligini tanlab olamiz", "en": "choose the interval we need"})
            self.play(FadeIn(pre), run_time=0.7)
        self.clear_all()


SCENES = ["S07Queries"]
