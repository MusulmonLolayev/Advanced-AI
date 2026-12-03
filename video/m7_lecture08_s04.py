"""Module 7, Lecture 8, section 4 (Part 0) — why grade the trajectory, not just the answer? Lines 4.23-4.31.
Numbers: none beyond the first lecture's p (a per-step quantity). The query shown in 4.27 is the class agent's real first search (D["holdout_query"])."""
from m7_lecture08_kit import *


def dots(n, bad_at=None, color=GREY_B, size=0.22):
    g = VGroup(*[Dot(radius=size / 2, color=BADC if i == bad_at else color) for i in range(n)]).arrange(RIGHT, buff=0.45)
    return g


class S04Trajectory(Scene7):
    def construct(self):
        self.section_card(4)
        # 4.23: one bit per run against k observations
        bit = VGroup(Square(0.8, color=GREY_B, stroke_width=3), txt("1", size=34)).move_to(LEFT * 3.8 + UP * 0.6)
        bit_name = txt(label("m7l8_one_bit"), size=26, color=GREY_B).next_to(bit, DOWN, buff=0.3)
        run = dots(6, color=RLBLUE).move_to(RIGHT * 2.8 + UP * 0.6)
        run_name = txt(label("m7l8_k_observations"), size=26, color=HEAD_BLUE).next_to(run, DOWN, buff=0.3)
        with self.say("4.23") as (tr, t):
            self.cue(tr, t, {"uz": "bitta bit", "en": "one bit per run"})
            self.play(FadeIn(bit), FadeIn(bit_name), run_time=0.8)
            self.cue(tr, t, {"uz": "key ta kuzatuv", "en": "k observations"})
            self.play(FadeIn(run, lag_ratio=0.2), FadeIn(run_name), run_time=1.0)
        self.clear_all()

        # 4.24: statistically: p is per step
        p = txt("p", size=60, color=HILITE).move_to(LEFT * 3.6 + UP * 0.8)
        run = dots(6, color=RLBLUE).move_to(RIGHT * 2.2 + UP * 0.8)
        per = txt("p", size=28, color=HEAD_BLUE).next_to(run, DOWN, buff=0.3)
        bit = VGroup(Square(0.7, color=GREY_B, stroke_width=3), txt("?", size=30, color=BADC)).move_to(LEFT * 3.6 + DOWN * 1.3)
        many = txt("n ≫ 1", size=26, color=GREY_B).next_to(bit, RIGHT, buff=0.4)
        with self.say("4.24") as (tr, t):
            self.cue(tr, t, {"uz": "bitta qadamga tegishli kattalik", "en": "per-step quantity"})
            self.play(FadeIn(p), FadeIn(run, lag_ratio=0.1), FadeIn(per), run_time=1.0)
            self.cue(tr, t, {"uz": "butun yurishning natijasidan", "en": "per-run outcome"})
            self.play(FadeIn(bit), run_time=0.6)
            self.cue(tr, t, {"uz": "koʻp yurishlarsiz", "en": "without many runs"})
            self.play(FadeIn(many), run_time=0.6)
        self.clear_all()

        # 4.25: diagnostically: two failures, two causes
        r1, r2 = dots(5, bad_at=0).move_to(LEFT * 0.5 + UP * 1.5), dots(5, bad_at=3).move_to(LEFT * 0.5 + DOWN * 0.6)
        c1 = txt("1", size=24, color=BADC).next_to(r1, RIGHT, buff=0.6)
        c2 = txt("4", size=24, color=BADC).next_to(r2, RIGHT, buff=0.6)
        f1, f2 = cross(0.2).next_to(r1, LEFT, buff=0.4), cross(0.2).next_to(r2, LEFT, buff=0.4)
        with self.say("4.25") as (tr, t):
            self.play(FadeIn(VGroup(r1, r2, f1, f2)), run_time=0.8)
            self.cue(tr, t, {"uz": "notoʻgʻri shakldagi chaqiruv", "en": "a malformed call on turn one"})
            self.play(FadeIn(c1), Indicate(r1[0], color=HILITE), run_time=0.8)
            self.cue(tr, t, {"uz": "qidirib topishni mukammal bajarib, keyin topganini notoʻgʻri oʻqigan", "en": "retrieved perfectly and then misread"})
            self.play(FadeIn(c2), Indicate(r2[3], color=HILITE), run_time=0.8)
            self.cue(tr, t, {"uz": "Ularni bir-biridan faqat traektoriya ajratib beradi", "en": "Only the trajectory tells them apart"})
            self.play(Indicate(VGroup(r1, r2), color=HILITE), run_time=0.8)
        self.clear_all()

        # 4.26: a failed task can be well-behaved: the correct trajectory abstains
        r = dots(4, color=RLBLUE).move_to(LEFT * 2.5 + UP * 0.6)
        ab = chip(label("m7l8_abstain"), color=OKC, size=30).next_to(r, RIGHT, buff=0.5)
        wb = tick(0.3).move_to(DOWN * 1.2)
        with self.say("4.26") as (tr, t):
            self.cue(tr, t, {"uz": "vazifani bajara olmagan traektoriya", "en": "fails the task"})
            self.play(FadeIn(r, lag_ratio=0.2), run_time=0.8)
            self.cue(tr, t, {"uz": "toʻgʻri traektoriya javob berishdan tiyiladi", "en": "the correct trajectory abstains"})
            self.play(FadeIn(ab), FadeIn(wb), run_time=0.9)
        self.clear_all()

        # 4.27: tool-call accuracy
        call = mono(f"search[{D['holdout_query']}]", size=24, color=WHITE)
        card = VGroup(SurroundingRectangle(call, buff=0.25, corner_radius=0.1, color=GREY_B, stroke_width=3), call).move_to(UP * 0.8)
        ok = tick(0.3).next_to(card, RIGHT, buff=0.4)
        name = txt(label("m7l8_tool_call_accuracy"), size=36, weight=BOLD, color=HEAD_BLUE).move_to(UP * 2.9)
        with self.say("4.27") as (tr, t):
            self.cue(tr, t, {"uz": "vosita chaqiruvlari aniqligi", "en": "The first is tool-call accuracy"})
            self.play(FadeIn(name), run_time=0.6)
            self.cue(tr, t, {"uz": "toʻgʻri shaklda va oʻrinli", "en": "well-formed and appropriate"})
            self.play(FadeIn(card), FadeIn(ok), run_time=0.9)
        self.clear_all()

        # 4.28: step accuracy: a perfect call repeated is a failed step
        call = mono(f"search[{D['holdout_query']}]", size=22, color=WHITE)
        c1 = VGroup(SurroundingRectangle(call, buff=0.2, corner_radius=0.1, color=GREY_B, stroke_width=3), call)
        c2 = c1.copy()
        pair = hypo(VGroup(c1, c2).arrange(DOWN, buff=0.3), pad=0.3).move_to(UP * 0.3)
        st = cross(0.3, color=HILITE).next_to(c2, RIGHT, buff=0.4)
        name = txt(label("m7l8_step_accuracy"), size=36, weight=BOLD, color=HEAD_BLUE).move_to(UP * 2.9)
        with self.say("4.28") as (tr, t):
            self.cue(tr, t, {"uz": "qadamlar aniqligi", "en": "The second is step accuracy"})
            self.play(FadeIn(name), run_time=0.6)
            self.cue(tr, t, {"uz": "allaqachon sinab koʻrilgan soʻrovni qayta yuboradigan", "en": "re-runs a query already tried"})
            self.play(FadeIn(pair), run_time=0.8)
            self.cue(tr, t, {"uz": "muvaffaqiyatsiz qadam", "en": "failed step"})
            self.play(FadeIn(st), run_time=0.6)
        self.clear_all()

        # 4.29: task completion, including abstaining
        a = chip(label("m7_final"), color=OKC, size=32)
        b = chip(label("m7l8_abstain"), color=OKC, size=32)
        both = VGroup(VGroup(a, tick(0.25)).arrange(RIGHT, buff=0.3), VGroup(b, tick(0.25)).arrange(RIGHT, buff=0.3)).arrange(DOWN, buff=0.5).move_to(UP * 0.4)
        name = txt(label("m7l8_task_completion"), size=36, weight=BOLD, color=HEAD_BLUE).move_to(UP * 2.9)
        with self.say("4.29") as (tr, t):
            self.cue(tr, t, {"uz": "vazifaning bajarilishi", "en": "The third is task completion"})
            self.play(FadeIn(name), run_time=0.6)
            self.cue(tr, t, {"uz": "javob berishdan tiyilish ham kiradi", "en": "including abstaining"})
            self.play(FadeIn(both, lag_ratio=0.4), run_time=1.0)
        self.clear_all()

        # 4.30: report all three
        three = VGroup(*[chip(label(k), color=RLBLUE, size=28) for k in ("m7l8_tool_call_accuracy", "m7l8_step_accuracy", "m7l8_task_completion")]).arrange(DOWN, buff=0.4).move_to(LEFT * 3.6)
        w1 = cross(0.25)
        w2 = cross(0.25)
        w1.next_to(three[0], RIGHT, buff=0.4)
        w2.next_to(three[1], RIGHT, buff=0.4)
        with self.say("4.30") as (tr, t):
            self.cue(tr, t, {"uz": "uchala koʻrsatkichni ham hisobot qilamiz", "en": "We report all three"})
            self.play(FadeIn(three, lag_ratio=0.3), run_time=1.0)
            self.cue(tr, t, {"uz": "chiroyli chaqiruvlarni cheksiz", "en": "beautiful calls forever"})
            self.play(FadeIn(w1), run_time=0.7)
            self.cue(tr, t, {"uz": "yurish qayerda buzilganini yashiradi", "en": "hides where the run went wrong"})
            self.play(FadeIn(w2), run_time=0.7)
        self.clear_all()

        # 4.31: let's score a trace
        three = VGroup(*[chip(label(k), color=RLBLUE, size=26) for k in ("m7l8_tool_call_accuracy", "m7l8_step_accuracy", "m7l8_task_completion")]).arrange(RIGHT, buff=0.4).move_to(UP * 0.8)
        with self.say("4.31") as (tr, t):
            self.play(FadeIn(three), run_time=0.7)
            self.play(Indicate(three, color=HILITE), run_time=0.7)
        self.clear_all()


SCENES = ["S04Trajectory"]
