"""Module 7, Lecture 3, section 8 (Part 0) — when to summarise: the checkpoint rule (rewrite when the window binds, not the bill).
Lines 8.51-8.57. Numbers: N["cents_cached"] = 0.3 cents per million (the cached rate; Lecture 1, tested in test_l03.py)."""
from m7_lecture03_kit import *


class S08Checkpoint(Scene7):
    def construct(self):
        self.section_card(8)
        # 8.51: the rule
        win = VGroup(tick(0.26), chip(label("m7l3_window_binds"), color=GOOD, size=34)).arrange(RIGHT, buff=0.35)
        bill = VGroup(cross(0.26), chip(label("m7l3_bill_binds"), color=RLRED, size=34)).arrange(RIGHT, buff=0.35)
        VGroup(win, bill).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to(UP * 0.3)
        with self.say("8.51") as (tr, t):
            self.cue(tr, t, {"uz": "Qoida shunday", "en": "when the window binds"})
            self.play(FadeIn(win), run_time=0.7)
            self.cue(tr, t, {"uz": "narx koʻtarilganda emas", "en": "not when the bill does"})
            self.play(FadeIn(bill), run_time=0.7)
        self.clear_all()

        # 8.52: why: appending is nearly free (a cache hit); summarising costs a call plus the full rate on what follows
        append = VGroup(txt(label("m7l3_append"), size=28, weight=BOLD, color=GOOD),
                        seg_bar([(N["turn_cached"], CACHED), (N["turn_new"], NEWTOK)], width=7.5, total=N["turn_send"]),
                        tagged(f"{N['cents_cached']:g}", label("cents_per_million"), size=24, value_color=GOOD)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        summ = VGroup(txt(label("m7l3_summarisation"), size=28, weight=BOLD, color=RLRED),
                      VGroup(chip(label("m7l3_model_call"), color=RLRED, size=22), seg_bar([(N["rewrite_cached"], CACHED), (N["rewrite_new"], NEWTOK)], width=3.2, total=N["turn_send"])).arrange(RIGHT, buff=0.3),
                      tagged(f"{N['cents_new']:g}", label("cents_per_million"), size=24, value_color=RLRED)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        both = VGroup(append, summ).arrange(DOWN, aligned_edge=LEFT, buff=0.8).move_to(UP * 0.3)
        backwards = cross(0.3).move_to(DOWN * 2.6)
        with self.say("8.52") as (tr, t):
            self.cue(tr, t, {"uz": "oxiriga qoʻshish deyarli bepul", "en": "appending is nearly free"})
            self.play(FadeIn(append), run_time=0.9)
            self.cue(tr, t, {"uz": "xulosalash esa bitta model chaqiruviga", "en": "Summarising them costs a model call"})
            self.play(FadeIn(summ), run_time=0.9)
            self.cue(tr, t, {"uz": "teskari mantiq", "en": "backwards"})
            self.play(FadeIn(backwards), run_time=0.6)
        self.clear_all()

        # 8.53 + 8.54: a natural boundary: after a finished sub-question; not in the middle of a thought; like saving a game
        groups = VGroup(*[VGroup(*[Rectangle(width=0.9, height=0.5, stroke_width=0, fill_color=TRACE, fill_opacity=0.85) for _ in range(3)]).arrange(RIGHT, buff=0.06) for _ in range(3)])
        groups.arrange(RIGHT, buff=0.7).move_to(UP * 0.5)
        boundary = DashedLine(groups[1].get_right() + RIGHT * 0.35 + UP * 0.7, groups[1].get_right() + RIGHT * 0.35 + DOWN * 0.7, color=HILITE, stroke_width=4)
        b_name = txt(label("m7l3_checkpoint"), size=26, color=HILITE).next_to(boundary, UP, buff=0.1)
        half = VGroup(Rectangle(width=0.9, height=0.5, stroke_color=GREY_B, stroke_width=2), Rectangle(width=0.9, height=0.5, stroke_color=GREY_B, stroke_width=2)).arrange(RIGHT, buff=0.06)
        half_cap = cross(0.25)
        VGroup(half, half_cap).arrange(DOWN, buff=0.25).move_to(DOWN * 1.7)
        with self.say("8.53") as (tr, t):
            self.play(FadeIn(groups), run_time=0.6)
            self.cue(tr, t, {"uz": "Tabiiy chegarada", "en": "a natural boundary"})
            self.play(FadeIn(boundary), FadeIn(b_name), run_time=0.8)
            self.cue(tr, t, {"uz": "yarim argumentning xulosasi", "en": "a précis of half an argument"})
            self.play(FadeIn(half), FadeIn(half_cap), run_time=0.8)
        save = VGroup(tick(0.24), txt(label("m7l3_checkpoint"), size=28, color=GOOD)).arrange(RIGHT, buff=0.25).move_to(DOWN * 0.7)
        with self.say("8.54") as (tr, t):
            self.cue(tr, t, {"uz": "Bu oʻyinni saqlashga oʻxshaydi", "en": "saving a game"})
            self.play(FadeOut(half), FadeOut(half_cap), FadeIn(save), run_time=0.8)
        self.clear_all()

        # 8.55: what never gets summarised
        prefix = Rectangle(width=2.6, height=0.9, stroke_width=0, fill_color=FIXED, fill_opacity=0.9)
        pname = txt(label("m7_fixed_part"), size=24, color=WHITE).move_to(prefix)
        pf = VGroup(prefix, pname).move_to(LEFT * 3.4 + UP * 0.3)
        rest = VGroup(*[Rectangle(width=1.0, height=0.9, stroke_width=0, fill_color=TRACE, fill_opacity=0.85) for _ in range(4)]).arrange(RIGHT, buff=0.08).next_to(pf, RIGHT, buff=0.08)
        never = VGroup(cross(0.22), txt(label("m7l3_never_summarised"), size=28, color=RLRED)).arrange(RIGHT, buff=0.25).next_to(pf, DOWN, buff=0.7).align_to(pf, LEFT)
        only = txt(label("m7_cache"), size=26, color=GREY_B).next_to(never, DOWN, buff=0.3).align_to(never, LEFT)
        with self.say("8.55") as (tr, t):
            self.play(FadeIn(pf), FadeIn(rest), run_time=0.7)
            self.cue(tr, t, {"uz": "tizim koʻrsatmasi va vositalar sxemalaridir", "en": "the system prompt and the tool schemas"})
            self.play(FadeIn(never), run_time=0.7)
            self.cue(tr, t, {"uz": "keshlanishi kafolatlangan", "en": "guaranteed cacheable"})
            self.play(FadeIn(only), run_time=0.6)
        self.clear_all()

        # 8.56: pause
        card = pause_card([label("m7l3_pause_free_space"), label("m7l3_pause_bill_up")])
        with self.say("8.56") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 8.57: no: the window does not bind; wait for the checkpoint
        bar = seg_bar([(N["fixed_part"], FIXED), (N["turn_cached"] - N["fixed_part"], TRACE)], width=10.0, height=0.7).move_to(UP * 0.6)
        no = VGroup(tick(0.24), txt(label("m7l3_wait"), size=34, weight=BOLD, color=GOOD)).arrange(RIGHT, buff=0.3).move_to(DOWN * 1.0)
        with self.say("8.57") as (tr, t):
            self.cue(tr, t, {"uz": "Oyna tor kelmayapti", "en": "The window does not bind"})
            self.play(FadeIn(bar), run_time=0.7)
            self.cue(tr, t, {"uz": "Biz nazorat nuqtasini kutamiz", "en": "We wait for the checkpoint"})
            self.play(FadeIn(no), run_time=0.7)
        self.clear_all()


SCENES = ["S08Checkpoint"]
