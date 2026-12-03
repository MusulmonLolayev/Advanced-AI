"""Module 7, Lecture 8, section 9 (Part 0) — why this matters: grade the harness, not the demo. Lines 9.65-9.69.
Numbers: N["magesh"] (17-33 %), N["sprint"] = 4 (course-map.md and the slide). The harness table has no run behind it (recording R2): an empty dashed skeleton."""
from m7_lecture08_kit import *


class S09Harness(Scene7):
    def construct(self):
        self.section_card(9)
        M = N["magesh"]
        # 9.65: graded on the harness as heavily as on the agent
        a = node(label("agent"), color=GREY_B, width=3.4, height=1.4, size=32)
        h = node(label("m7l8_harness"), color=GOOD, width=3.4, height=1.4, size=32)
        eq = VGroup(a, txt("=", size=44), h).arrange(RIGHT, buff=0.6).move_to(UP * 0.5)
        with self.say("9.65") as (tr, t):
            self.cue(tr, t, {"uz": "Kurs loyihasida baholash muhiti", "en": "The capstone is graded"})
            self.play(FadeIn(a), run_time=0.6)
            self.cue(tr, t, {"uz": "agentning oʻzi kabi jiddiy baholanadi", "en": "as heavily as on the agent"})
            self.play(FadeIn(eq[1:], lag_ratio=0.3), run_time=1.0)
        self.clear_all()

        # 9.66: two teams
        t1 = VGroup(chip(label("m7l8_harness"), color=GOOD, size=30), tick(0.4)).arrange(DOWN, buff=0.4)
        t2 = VGroup(chip(label("m7l8_demo"), color=RLRED, size=30), cross(0.4)).arrange(DOWN, buff=0.4)
        VGroup(t1, t2).arrange(RIGHT, buff=1.6).move_to(UP * 0.4)
        with self.say("9.66") as (tr, t):
            self.cue(tr, t, {"uz": "Modeli zaifroq, lekin baholash muhiti puxta boʻlgan jamoa", "en": "weaker model and a rigorous harness"})
            self.play(FadeIn(t1, lag_ratio=0.3), run_time=1.0)
            self.cue(tr, t, {"uz": "Eng ilgʻor modeli va bitta namoyishi bor jamoa", "en": "frontier model and a demo"})
            self.play(FadeIn(t2, lag_ratio=0.3), run_time=1.0)
        self.clear_all()

        # 9.67: Magesh as the proof
        ax = Line(LEFT * 4, RIGHT * 4, color=GREY_B, stroke_width=3).move_to(DOWN * 0.6)
        x = lambda v: ax.get_left()[0] + 8 * v / 40
        band = Rectangle(width=x(M["high"]) - x(M["low"]), height=0.5, stroke_width=0, fill_color=BADC, fill_opacity=0.8).move_to([(x(M["low"]) + x(M["high"])) / 2, -0.1, 0])
        rng = txt(f"{M['low']}–{M['high']} %", size=34, weight=BOLD, color=BADC).next_to(band, UP, buff=0.2)
        tools = VGroup(*[chip(label("m7_tool") + f" {c}", color=RLBLUE, size=20, pad=0.12) for c in "ABC"]).arrange(RIGHT, buff=0.3).move_to(UP * 2.5)
        with self.say("9.67") as (tr, t):
            self.cue(tr, t, {"uz": "bozorga chiqqan uchta mahsulot", "en": "three shipping products"})
            self.play(FadeIn(tools, lag_ratio=0.3), run_time=0.9)
            self.cue(tr, t, {"uz": "javoblarning uchdan bir qismigacha", "en": "up to a third"})
            self.play(FadeIn(ax), FadeIn(band), FadeIn(rng), run_time=0.9)
        self.clear_all()

        # 9.68: the fourth sprint's deliverable: the harness table, which does not exist for our agent yet
        sp = sprint_row(N["sprint"], size=22).move_to(UP * 2.9)
        head = VGroup(txt(label("m7l8_rate"), size=22, color=GREY_B), txt(label("m7l8_interval"), size=22, color=GREY_B)).arrange(RIGHT, buff=1.2)
        r1 = VGroup(txt(label("m7l8_intact_set"), size=22), txt("—", size=22, color=GREY_B), txt("—", size=22, color=GREY_B))
        r2 = VGroup(txt(label("m7l8_deleted_set"), size=22), txt("—", size=22, color=GREY_B), txt("—", size=22, color=GREY_B))
        cols = [-3.0, 0.6, 3.4]
        for r in (r1, r2):
            for c, m in zip(cols, r):
                m.move_to([c, 0, 0])
        r1.move_to([0, 0.4, 0]); r2.move_to([0, -0.3, 0])
        for r in (r1, r2):
            for c, m in zip(cols, r):
                m.set_x(c)
        head.move_to([0, 1.2, 0]); head[0].set_x(cols[1]); head[1].set_x(cols[2])
        table = hypo(VGroup(head, r1, r2), pad=0.35).move_to(DOWN * 0.3)
        with self.say("9.68") as (tr, t):
            self.cue(tr, t, {"uz": "Toʻrtinchi bosqichda", "en": "In the fourth sprint"})
            self.play(FadeIn(sp), run_time=0.7)
            self.cue(tr, t, {"uz": "tiyilish koʻrsatkichlari", "en": "the abstention numbers"})
            self.play(FadeIn(table), run_time=1.0)
            self.cue(tr, t, {"uz": "hali mavjud emas", "en": "does not exist for our class agent yet"})
            self.play(FadeIn(rec(2)), run_time=0.6)
        self.clear_all()

        # 9.69: the next part
        p0 = chip(label("m7l8_measure_it"), color=GREY_D, size=30)
        p1 = chip(label("m7l8_attack_it"), color=RLRED, size=30)
        VGroup(p0, p1).arrange(RIGHT, buff=1.0).move_to(UP * 0.3)
        with self.say("9.69") as (tr, t):
            self.play(FadeIn(p0), run_time=0.5)
            self.cue(tr, t, {"uz": "kimdir agentni xato ishlashga majbur qilishga urinsa", "en": "what happens when someone is trying to make it fail"})
            self.play(FadeIn(p1), Indicate(p1, color=HILITE), run_time=0.9)
        self.clear_all()


SCENES = ["S09Harness"]
