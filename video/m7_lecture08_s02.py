"""Module 7, Lecture 8, section 2 (Part 0) — what did Magesh and colleagues measure? Lines 2.8-2.12.
Numbers: N["magesh"] (202 queries, 17-33 %, 2024, three tools): the slide (test_l08.py: test_magesh)."""
from m7_lecture08_kit import *


class S02Magesh(Scene7):
    def construct(self):
        self.section_card(2)
        M = N["magesh"]
        # 2.8: three tools, marketed as having eliminated hallucination
        tools = VGroup(*[node(label("m7_tool") + f" {c}", color=RLBLUE, width=3.4, height=1.1, size=26) for c in "ABC"]).arrange(RIGHT, buff=0.6).move_to(UP * 0.4)
        zeros = VGroup(*[txt("0 %", size=28, color=OKC).next_to(t_, DOWN, buff=0.3) for t_ in tools])
        with self.say("2.8") as (tr, t):
            self.cue(tr, t, {"uz": "uchta tijoriy vosita", "en": "Three commercial legal research tools"})
            self.play(FadeIn(tools, lag_ratio=0.3), run_time=1.2)
            self.cue(tr, t, {"uz": "qidirib topishga asoslangan", "en": "retrieval-augmented"})
            self.play(Indicate(tools, color=HILITE), run_time=0.6)
            self.cue(tr, t, {"uz": "gallyutsinatsiyani butunlay yoʻq qilgan", "en": "eliminated hallucination"})
            self.play(FadeIn(zeros), run_time=0.9)
        self.clear_all()

        # 2.9: 202 queries, hand-scored by experts
        q = tagged(M["queries"], label("queries"), size=40, value_color=HILITE, value_weight=BOLD).move_to(LEFT * 3.8 + UP * 0.8)
        box_ = node(label("m7_tool") + "s", color=RLBLUE, width=3.4, height=1.2, size=26).move_to(RIGHT * 0.8 + UP * 0.8)
        expert = Circle(0.35, color=GOOD, stroke_width=3).move_to(RIGHT * 4.3 + UP * 0.8)
        pre = txt(str(M["year"]), size=28, color=GREY_B).move_to(DOWN * 1.4)
        with self.say("2.9") as (tr, t):
            self.cue(tr, t, {"uz": "tadqiqotni oldindan roʻyxatdan oʻtkazdilar", "en": "preregistered a study"})
            self.play(FadeIn(pre), run_time=0.6)
            self.cue(tr, t, {"uz": "ikki yuz ikkita huquqiy soʻrov", "en": "two hundred two legal queries"})
            self.play(FadeIn(q), GrowArrow(arrow(q.get_right(), box_.get_left())), FadeIn(box_), run_time=1.0)
            self.cue(tr, t, {"uz": "mutaxassislar qoʻlda baholadi", "en": "hand-scored by experts"})
            self.play(GrowArrow(arrow(box_.get_right(), expert.get_left())), FadeIn(expert), run_time=0.9)
        self.clear_all()

        # 2.10: 17-33 % against the claim of zero
        ax = Line(LEFT * 5, RIGHT * 5, color=GREY_B, stroke_width=3).move_to(DOWN * 0.3)
        x = lambda v: ax.get_left()[0] + 10 * v / 40
        band = Rectangle(width=x(M["high"]) - x(M["low"]), height=0.6, stroke_width=0, fill_color=BADC, fill_opacity=0.8).move_to([(x(M["low"]) + x(M["high"])) / 2, -0.3 + 0.45, 0])
        zero = VGroup(Dot([x(0), -0.3, 0], color=OKC), txt("0 %", size=22, color=OKC).move_to([x(0) + 0.5, -0.9, 0]))
        marks = VGroup(*[txt(f"{v} %", size=20, color=GREY_B).move_to([x(v), -0.65, 0]) for v in (0, 10, 20, 30, 40)])
        rng = txt(f"{M['low']}–{M['high']} %", size=36, weight=BOLD, color=BADC).next_to(band, UP, buff=0.25)
        with self.say("2.10") as (tr, t):
            self.play(FadeIn(ax), FadeIn(marks), run_time=0.6)
            self.cue(tr, t, {"uz": "oʻn yetti foizidan oʻttiz uch foizigacha", "en": "seventeen to thirty-three percent"})
            self.play(FadeIn(band), FadeIn(rng), run_time=0.9)
            self.cue(tr, t, {"uz": "daʼvo qilingan natijaga umuman oʻxshamaydi", "en": "nothing like the claim"})
            self.play(FadeIn(zero), run_time=0.8)
        self.clear_all()

        # 2.11: retrieval reduces it, it does not remove it
        lo = chip(label("m7_no_tools"), color=GREY_B, size=26)
        mid = chip(label("m7_with_tools"), color=RLBLUE, size=26)
        zero_ = chip("0 %", color=OKC, size=26)
        row = VGroup(lo, txt("→", size=40), mid, txt("↛", size=40, color=BADC), zero_).arrange(RIGHT, buff=0.4).move_to(UP * 0.3)
        with self.say("2.11") as (tr, t):
            self.cue(tr, t, {"uz": "qidirib topish gallyutsinatsiyani kamaytiradi", "en": "retrieval reduces hallucination"})
            self.play(FadeIn(row[:3], lag_ratio=0.3), run_time=1.0)
            self.cue(tr, t, {"uz": "lekin uni yoʻq qilmaydi", "en": "it does not remove it"})
            self.play(FadeIn(row[3:]), run_time=0.8)
            self.cue(tr, t, {"uz": "kuchliroq daʼvo", "en": "stronger claim"})
            self.play(Indicate(zero_, color=HILITE), run_time=0.8)
        self.clear_all()

        # 2.12: two words
        w = VGroup(chip(label("m7l8_correct"), color=OKC, size=40, pad=0.3), txt("?", size=44), chip(label("m7l8_grounded"), color=RLBLUE, size=40, pad=0.3)).arrange(RIGHT, buff=0.6).move_to(UP * 0.2)
        with self.say("2.12") as (tr, t):
            self.cue(tr, t, {"uz": "nima gallyutsinatsiya hisoblanadi", "en": "what exactly counts"})
            self.play(FadeIn(w[1]), run_time=0.5)
            self.cue(tr, t, {"uz": "oson chalkashtirib yuboriladigan ikkita soʻz", "en": "two words that are easy to confuse"})
            self.play(FadeIn(w[0]), FadeIn(w[2]), run_time=0.8)
        self.clear_all()


SCENES = ["S02Magesh"]
