"""Module 7, Lecture 8, section 1 (Part 0) — why does a working demo prove nothing? Lines 1.2-1.7.
Numbers: N["p_step"], N["k_demo"], N["p_demo"] (0.599, Lecture 1's), N["flawless_in_5"], N["fail_in_5"] (test_l08.py: test_the_demo)."""
import random

from m7_lecture08_kit import *


class S01Demo(Scene7):
    def construct(self):
        self.section_card(1)
        # 1.2: a demo is one sampled trajectory
        rng = random.Random(8)
        paths = VGroup()
        for i in range(16):
            ys = [rng.uniform(-1.6, 1.6) for _ in range(6)]
            paths.add(VMobject(color=GREY_D, stroke_width=3).set_points_smoothly([[-5 + 2 * k, y + 0.3, 0] for k, y in enumerate(ys)]))
        demo = VMobject(color=OKC, stroke_width=8).set_points_smoothly([[-5 + 2 * k, y, 0] for k, y in enumerate([0.2, 0.7, 1.1, 0.9, 1.3, 1.5])])
        name = txt(label("m7l8_demo"), size=30, color=OKC).next_to(demo, UP, buff=0.2).shift(RIGHT * 1.5)
        with self.say("1.2") as (tr, t):
            self.cue(tr, t, {"uz": "bitta traektoriya", "en": "one sampled trajectory"})
            self.play(FadeIn(paths, lag_ratio=0.1), run_time=1.4)
            self.cue(tr, t, {"uz": "voqeadan keyin tanlab olingan", "en": "chosen after the fact"})
            self.play(Create(demo), FadeIn(name), run_time=1.0)
            self.cue(tr, t, {"uz": "eng kam axborot beradiganidir", "en": "the least informative"})
            self.play(Indicate(demo, color=HILITE), run_time=0.8)
        self.clear_all()

        # 1.3: p^k, and five demo tiles
        f1 = txt(f"p = {N['p_step']}    k = {N['k_demo']}", size=34).move_to(UP * 2.3)
        f2 = txt(f"p^k = {N['p_step']}^{N['k_demo']} = {N['p_demo']}", size=44, color=HILITE).move_to(UP * 1.0)
        tiles = tile_row(N["flawless_in_5"], N["fail_in_5"]).move_to(DOWN * 1.2)
        with self.say("1.3") as (tr, t):
            self.cue(tr, t, {"uz": "key qadamdan iborat traektoriya", "en": "a trajectory of k steps"})
            self.play(FadeIn(f1), run_time=0.6)
            self.cue(tr, t, {"uz": "nol butun mingdan besh yuz toʻqson toʻqqizni", "en": "zero point five nine nine"})
            self.play(FadeIn(f2), run_time=0.8)
            self.cue(tr, t, {"uz": "beshta namoyishdan taxminan uchtasi", "en": "roughly three demos in five"})
            self.play(FadeIn(tiles, lag_ratio=0.2), run_time=1.0)
            self.cue(tr, t, {"uz": "besh martadan ikki marta xato qiladi", "en": "fails two times in five"})
            self.play(*[Indicate(x, color=BADC) for x in tiles[N["flawless_in_5"]:]], run_time=0.8)
        self.clear_all()

        # 1.4: we chose which demo to show
        tiles = tile_row(N["flawless_in_5"], N["fail_in_5"]).move_to(UP * 0.4)
        hidden = VGroup(*[SurroundingRectangle(x, buff=0.05, color=GREY_D, fill_color=BLACK, fill_opacity=1) for x in tiles[N["flawless_in_5"]:]])
        with self.say("1.4") as (tr, t):
            self.play(FadeIn(tiles), run_time=0.6)
            self.cue(tr, t, {"uz": "qaysi namoyishni koʻrsatishni oʻzimiz tanladik", "en": "we chose which demo to show"})
            self.play(FadeIn(hidden), run_time=0.8)
            self.cue(tr, t, {"uz": "hech narsani oʻlchamagan", "en": "measured nothing"})
            self.play(Indicate(tiles[:N["flawless_in_5"]], color=HILITE), run_time=0.8)
        self.clear_all()

        # 1.5: the deliverable is the harness
        agent_ = node(label("agent"), color=GREY_B, width=3.0, height=1.1, size=30).move_to(LEFT * 3.5)
        harness = node(label("m7l8_harness"), color=GOOD, width=3.6, height=1.1, size=30).move_to(RIGHT * 3.2)
        a = arrow(agent_.get_right(), harness.get_left())
        with self.say("1.5") as (tr, t):
            self.cue(tr, t, {"uz": "agentning oʻzi emas", "en": "not the agent"})
            self.play(FadeIn(agent_), run_time=0.6)
            self.cue(tr, t, {"uz": "balki baholash muhitidir", "en": "It is the harness"})
            self.play(GrowArrow(a), FadeIn(harness), Indicate(harness, color=HILITE), run_time=1.0)
            self.cue(tr, t, {"uz": "hech kim qoʻlda tanlab olmagan", "en": "nobody hand-picked"})
            self.play(Indicate(a, color=HILITE), run_time=0.8)
        self.clear_all()

        # 1.6: pause: ten runs at these numbers
        card = pause_card(label("m7l8_pause_ten_runs"))
        with self.say("1.6") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 1.7: the answer: about six, but one batch of ten says little
        six = round(10 * N["p_demo"])
        calc_ = txt(f"10 × {N['p_demo']} = {10 * N['p_demo']:.2f} ≈ {six}", size=38, color=HILITE).move_to(UP * 1.4)
        spread = VGroup(*[tile_row(g, 10 - g, size=0.45, gap=0.1) for g in (4, six, 8)]).arrange(DOWN, buff=0.3).move_to(DOWN * 0.7)
        with self.say("1.7") as (tr, t):
            self.cue(tr, t, {"uz": "Taxminan oltita", "en": "About six"})
            self.play(FadeIn(calc_), run_time=0.7)
            self.cue(tr, t, {"uz": "oltita osongina toʻrtta yoki sakkizta boʻlib chiqishi mumkin", "en": "the six could easily be four or eight"})
            self.play(FadeIn(spread, lag_ratio=0.3), run_time=1.2)
            self.cue(tr, t, {"uz": "haqiqiy tadqiqot", "en": "a real study found"})
            self.play(Indicate(spread, color=HILITE), run_time=0.6)
        self.clear_all()


SCENES = ["S01Demo"]
