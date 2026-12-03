"""Module 7, Lecture 7, section 14 (Part 1) — why filtering has no universal answer: selectivity. Lines 14.88-14.92. Words only."""
from m7_lecture07_kit import *


class S14Selectivity(Scene7):
    def construct(self):
        self.section_card(14)
        line_ = Line(LEFT * 5.5, RIGHT * 5.5, color=GREY_B, stroke_width=4).move_to(DOWN * 0.2)
        ends = VGroup(txt(label("m7l7_keeps_almost_nothing"), size=22, color=GREY_B).next_to(line_.get_left(), UP, buff=0.3).align_to(line_, LEFT),
                      txt(label("m7l7_keeps_almost_everything"), size=22, color=GREY_B).next_to(line_.get_right(), UP, buff=0.3).align_to(line_, RIGHT))
        zones = [Rectangle(width=3.5, height=0.6, stroke_width=0, fill_color=c, fill_opacity=0.35).move_to(line_.get_center() + RIGHT * x + DOWN * 0.0) for c, x in ((GOOD, -3.7), (HILITE, 0.0), (RLBLUE, 3.7))]
        names = [txt(label(k), size=26, weight=BOLD, color=c).next_to(z, DOWN, buff=0.4) for k, c, z in (("m7l7_pre_filter", GOOD, zones[0]), ("m7l7_filtered_search", HILITE, zones[1]), ("m7l7_post_filter", RLBLUE, zones[2]))]
        with self.say("14.88") as (tr, t):
            self.cue(tr, t, {"uz": "selektivlikka bogʻliq", "en": "depends on selectivity"})
            self.play(Create(line_), FadeIn(ends), run_time=0.9)
            self.cue(tr, t, {"uz": "soʻrovning xususiyatidir", "en": "a property of the query"})
            self.play(Indicate(line_, color=HILITE), run_time=0.8)
        with self.say("14.89") as (tr, t):
            self.cue(tr, t, {"uz": "bitta modda yoki bitta bobni", "en": "a single article or one chapter"})
            self.play(FadeIn(zones[0]), FadeIn(names[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "birga teng toʻliqlikni tekin", "en": "recall one for free"})
            self.play(FadeIn(txt(f"{label('recall')} = 1.0", size=24, color=GOOD).next_to(names[0], DOWN, buff=0.2)), run_time=0.6)
        with self.say("14.90") as (tr, t):
            self.cue(tr, t, {"uz": "deyarli selektiv boʻlmaganda", "en": "barely selective"})
            self.play(FadeIn(zones[2]), FadeIn(names[2]), run_time=0.8)
            self.cue(tr, t, {"uz": "kam narsa behuda ketadi", "en": "little is wasted"})
            self.play(Indicate(zones[2], color=RLBLUE), run_time=0.6)
        warn = txt(label("m7l7_measure_recall"), size=24, color=RLRED).next_to(names[1], DOWN, buff=0.2)
        with self.say("14.91") as (tr, t):
            self.cue(tr, t, {"uz": "real soʻrovlarning koʻpchiligi", "en": "most real queries"})
            self.play(FadeIn(zones[1]), FadeIn(names[1]), run_time=0.8)
            self.cue(tr, t, {"uz": "toʻliqlikni albatta oʻlchashimiz kerak", "en": "must measure the recall"})
            self.play(FadeIn(warn), run_time=0.6)
        self.clear_all()

        planner = node(label("m7l7_planner"), color=GOOD, width=3.4, height=1.0, size=26).move_to(LEFT * 3.0 + UP * 0.2)
        counts = txt(label("m7l7_stored_counts"), size=24, color=GREY_B).next_to(planner, UP, buff=0.4)
        outs = VGroup(*[chip(label(k), color=c, size=22) for k, c in (("m7l7_pre_filter", GOOD), ("m7l7_filtered_search", HILITE), ("m7l7_post_filter", RLBLUE))]).arrange(DOWN, buff=0.35).move_to(RIGHT * 3.4 + UP * 0.2)
        arrs = VGroup(*[Arrow(planner.get_right(), o.get_left(), buff=0.15, color=WHITE, stroke_width=3) for o in outs])
        with self.say("14.92") as (tr, t):
            self.cue(tr, t, {"uz": "saqlangan sanoqlardan", "en": "from stored counts at query time"})
            self.play(FadeIn(planner), FadeIn(counts), run_time=0.8)
            self.cue(tr, t, {"uz": "har bir soʻrov uchun alohida strategiya", "en": "a strategy per query"})
            self.play(FadeIn(outs), FadeIn(arrs), run_time=1.0)
            self.cue(tr, t, {"uz": "soʻrovni rejalashtirish", "en": "query planning"})
            self.play(Indicate(planner, color=GOOD), run_time=0.7)
        self.clear_all()


SCENES = ["S14Selectivity"]
