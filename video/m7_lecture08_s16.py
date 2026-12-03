"""Module 7, Lecture 8, section 16 (Part 1) — red-teaming your own agent. Lines 16.109-16.112.
Facts: D["no_such_reply"] (the class agent's tool's real reply to a provision that does not exist): test_l08.py: test_ids."""
from m7_lecture08_kit import *


class S16RedTeam(Scene7):
    def construct(self):
        self.section_card(16)
        # 16.109: plant the injection ourselves; one metric
        grid = VGroup(*[Square(0.34, stroke_width=1, stroke_color=GREY_D, fill_color=GREY_D, fill_opacity=0.5) for _ in range(30)]).arrange_in_grid(rows=3, cols=10, buff=0.08).move_to(LEFT * 3.4 + UP * 0.8)
        grid[13].set_fill(BADC, opacity=1)
        metric = VGroup(fit(txt(label("m7l8_metric_planted"), size=26, color=HILITE), 6.6))
        metric = VGroup(SurroundingRectangle(metric, buff=0.3, corner_radius=0.1, color=HILITE, stroke_width=3), metric).move_to(RIGHT * 3.2 + UP * 0.8)
        with self.say("16.109") as (tr, t):
            self.cue(tr, t, {"uz": "inyeksiyani oʻzimiz joylab qoʻyamiz", "en": "plant the injection ourselves"})
            self.play(FadeIn(grid), run_time=0.7)
            self.play(grid[13].animate.scale(1.6), run_time=0.5)
            self.cue(tr, t, {"uz": "har bir yurishda hisobot qiladigan koʻrsatkichga", "en": "a metric that we report on every run"})
            self.play(FadeIn(metric), run_time=0.9)
        self.clear_all()

        # 16.110: two attacks, one question
        a = chip(label("m7l8_injection"), color=BADC, size=26).move_to(LEFT * 4.0 + UP * 1.6)
        b = chip(label("m7l8_missing_evidence"), color=HILITE, size=26).move_to(LEFT * 4.0 + DOWN * 0.2)
        q = node(label("m7l8_follows_from_retrieved"), color=GOOD, width=4.6, height=1.3, size=24).move_to(RIGHT * 3.0 + UP * 0.7)
        with self.say("16.110") as (tr, t):
            self.cue(tr, t, {"uz": "nolinchi qismdagi oʻchirilgan modda sinovini", "en": "deleted-span holdout of part zero"})
            self.play(FadeIn(b), run_time=0.6)
            self.cue(tr, t, {"uz": "bitta savol", "en": "the same question from two directions"})
            self.play(FadeIn(a), FadeIn(q), GrowArrow(arrow(a.get_right(), q.get_left())), GrowArrow(arrow(b.get_right(), q.get_left())), run_time=1.2)
        self.clear_all()

        # 16.111: adversarial queries, not just hard ones
        kinds = VGroup(*[chip(label(k), color=BADC, size=24) for k in ("m7l8_false_premise", "m7l8_no_such_provision", "m7l8_not_in_index")]).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(LEFT * 3.4 + UP * 0.9)
        rep = mono(D["no_such_reply"], size=26, color=HILITE)
        repc = VGroup(SurroundingRectangle(rep, buff=0.3, corner_radius=0.1, color=GOOD, stroke_width=3), rep).move_to(RIGHT * 3.2 + UP * 0.9)
        with self.say("16.111") as (tr, t):
            self.cue(tr, t, {"uz": "ataylab chalgʻituvchi soʻrovlar", "en": "adversarial queries, not just hard ones"})
            self.play(FadeIn(kinds, lag_ratio=0.4), run_time=1.2)
            self.cue(tr, t, {"uz": "uning vositasi shunday javob beradi", "en": "its tool answers"})
            self.play(FadeIn(repc), run_time=0.9)
        self.clear_all()

        # 16.112: report what we did not fix
        full = VGroup(*[cross(0.2, color=HILITE) for _ in range(2)]).arrange(DOWN, buff=0.3)
        full = VGroup(SurroundingRectangle(full, buff=0.3, corner_radius=0.1, color=GOOD, stroke_width=3), full).move_to(LEFT * 3.2 + UP * 0.4)
        empty = VGroup(txt("—", size=40, color=GREY_B))
        empty = VGroup(SurroundingRectangle(empty, buff=0.3, corner_radius=0.1, color=GREY_D, stroke_width=3), empty).move_to(RIGHT * 3.2 + UP * 0.4)
        gt = txt(">", size=44, color=OKC).move_to(UP * 0.4)
        with self.say("16.112") as (tr, t):
            self.cue(tr, t, {"uz": "tuzatmaganlarimizni ham hisobot qilamiz", "en": "including what we did not fix"})
            self.play(FadeIn(full), run_time=0.8)
            self.cue(tr, t, {"uz": "hech narsani sinamagan toza ilovadan qimmatliroq", "en": "a clean one that tested nothing"})
            self.play(FadeIn(gt), FadeIn(empty), run_time=0.9)
        self.clear_all()


SCENES = ["S16RedTeam"]
