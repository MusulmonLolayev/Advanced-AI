"""Module 7, Lecture 3, section 1 (Part 0) — why a longer context does not solve memory: cost, attention, finite. Lines 1.2-1.9.
Numbers: N["billed_10"], N["billed_20"], N["ratio_20_10"] (Lecture 1's bill, tested in test_l03.py); N["fixed_part"] for the cache bar."""
from m7_lecture03_kit import *


class S01WhyNot(Scene7):
    def construct(self):
        self.section_card(1)
        # 1.2: the trace is append-only and the window fills up
        box_ = window_box(3.4, 3.4, name=label("context_window")).move_to(LEFT * 3.6 + DOWN * 0.1)
        blocks = blocks_in(box_[0], 9, color=TRACE, height=0.26, gap=0.07)
        kinds = VGroup(*[chip(k, color=c, size=24) for k, c in
                         ((label("m7_thought"), THINK), (label("m7_action"), GOOD), (label("m7_observation"), GREY_B))]).arrange(DOWN, buff=0.35).move_to(RIGHT * 2.6)
        with self.say("1.2") as (tr, t):
            self.play(FadeIn(box_), run_time=0.5)
            self.cue(tr, t, {"uz": "har bir fikr, harakat va kuzatuv", "en": "every thought, action and observation"})
            self.play(FadeIn(kinds, lag_ratio=0.3), LaggedStart(*[FadeIn(b, shift=UP * 0.1) for b in blocks[:4]], lag_ratio=0.2), run_time=1.4)
            self.cue(tr, t, {"uz": "qaytadan yuboriladi", "en": "sent again on every turn"})
            self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.1) for b in blocks[4:7]], lag_ratio=0.2), run_time=0.8)
            self.cue(tr, t, {"uz": "chetiga borib taqalguncha", "en": "presses against the edge"})
            self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.1) for b in blocks[7:]], lag_ratio=0.2), blocks[-1].animate.set_color(RLRED), run_time=0.8)
        self.clear_all()

        # 1.3: the obvious fix is a bigger window; three reasons, the first is cost
        small = window_box(3.0, 2.2, color=GREY_B).move_to(LEFT * 4.2)
        big = window_box(5.6, 3.4, color=RLBLUE).move_to(RIGHT * 0.5)
        reasons = VGroup(*[chip(k, color=c, size=26) for k, c in
                           ((label("m7l3_cost"), HILITE), (label("m7l3_attention"), GREY_D), (label("m7l3_finite"), GREY_D))]).arrange(DOWN, buff=0.3).move_to(RIGHT * 4.8)
        with self.say("1.3") as (tr, t):
            self.cue(tr, t, {"uz": "Eng oddiy yechim — kattaroq oyna", "en": "The obvious fix is a bigger window"})
            self.play(FadeIn(small), run_time=0.5)
            self.play(ReplacementTransform(small.copy(), big), run_time=0.9)
            self.cue(tr, t, {"uz": "uchta sabab", "en": "three reasons"})
            self.play(FadeIn(reasons, lag_ratio=0.3), run_time=1.0)
            self.cue(tr, t, {"uz": "birinchisi — narx", "en": "the first one is cost"})
            self.play(Indicate(reasons[0], color=HILITE, scale_factor=1.1), run_time=0.8)
        self.clear_all()

        # 1.4: the bill of 10 and of 20 turns (Lecture 1's tested numbers), three and four-tenths times as much
        formula = txt("n·S + a·n(n−1)/2", size=34, color=HILITE).to_edge(UP, buff=SAFE + 0.5)
        total = N["billed_20"]
        b10 = bar_with_text([(N["billed_10"], RLBLUE)], left=tagged(10, label("m7l3_turns"), size=26), right=txt(tok(N["billed_10"]), size=24),
                            width=7.2, total=total)
        b20 = bar_with_text([(N["billed_20"], RLRED)], left=tagged(20, label("m7l3_turns"), size=26), right=txt(tok(N["billed_20"]), size=24),
                            width=7.2, total=total)
        rows = VGroup(b10, b20).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to(DOWN * 0.4 + RIGHT * 0.4)
        ratio = tagged(f"× {N['ratio_20_10']}", label("the_bill"), size=34, value_color=RLRED, value_weight=BOLD).next_to(rows, DOWN, buff=0.6)
        with self.say("1.4") as (tr, t):
            self.cue(tr, t, {"uz": "narx doimiy qismni en ga koʻpaytirganimizga", "en": "it is n times the fixed part"})
            self.play(FadeIn(formula), run_time=0.7)
            self.cue(tr, t, {"uz": "Oʻn navbat uchun", "en": "Ten turns billed"})
            self.play(FadeIn(b10), run_time=0.8)
            self.cue(tr, t, {"uz": "Yigirma navbat uchun", "en": "Twenty turns billed"})
            self.play(FadeIn(b20), run_time=0.8)
            self.cue(tr, t, {"uz": "uch butun oʻndan toʻrt marta", "en": "three and four-tenths times"})
            self.play(FadeIn(ratio), run_time=0.6)
        self.clear_all()

        # 1.5: a bigger window raises the ceiling, the slope stays (a sketch of the shape)
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 10, 1], x_length=6.4, y_length=3.4, tips=False,
                  axis_config={"color": GREY_B, "include_ticks": False, "stroke_width": 2}).move_to(UP * 0.2)
        curve = ax.plot(lambda x: 0.09 * x * x + 0.4, x_range=[0, 10], color=RLRED, stroke_width=5)
        ceiling = DashedLine(ax.c2p(0, 4), ax.c2p(10, 4), color=RLBLUE, stroke_width=4)
        ceiling_name = txt(label("ceiling"), size=22, color=RLBLUE).next_to(ceiling, RIGHT, buff=0.15)
        slope_name = txt(label("m7l3_slope"), size=22, color=RLRED).next_to(curve, UP, buff=0.1).shift(LEFT * 0.4)
        axis_names = VGroup(txt(label("m7l3_turns"), size=20, color=GREY_B).next_to(ax.x_axis, DOWN, buff=0.15),
                            txt(label("the_bill"), size=20, color=GREY_B).next_to(ax.y_axis, UP, buff=0.15))
        sketch = hypo(VGroup(ax, curve, ceiling, axis_names), pad=0.35)
        with self.say("1.5") as (tr, t):
            self.play(FadeIn(sketch), run_time=0.8)
            self.cue(tr, t, {"uz": "shiftni koʻtaradi", "en": "raises the ceiling"})
            self.play(FadeIn(ceiling_name), ceiling.animate.shift(UP * 1.6), ceiling_name.animate.shift(UP * 1.6), run_time=1.0)
            self.cue(tr, t, {"uz": "oʻsish qiyaligiga tegmaydi", "en": "does not touch the slope"})
            self.play(FadeIn(slope_name), Indicate(curve, color=RLRED, scale_factor=1.02), run_time=0.8)
        self.clear_all()

        # 1.6: the cache, from Lecture 1: the repeated prefix is billed at the cached rate; a rewrite breaks it
        cached_bar = bar_with_text([(N["fixed_part"] * 8, CACHED), (4000, TRACE)], left=txt(label("m7_cache"), size=26, color=GREY_B),
                                   width=8.0, total=N["fixed_part"] * 8 + 4000 + 2000)
        lost = txt(label("m7_cache_lost"), size=24, color=RLRED).next_to(cached_bar[0][2], DOWN, buff=0.35)
        with self.say("1.6") as (tr, t):
            self.cue(tr, t, {"uz": "bayt-ma-bayt aynan takrorlanadigan prefiks", "en": "a prefix that repeats byte for byte"})
            self.play(FadeIn(cached_bar), run_time=0.9)
            self.cue(tr, t, {"uz": "har bir qayta yozish keshni buzadi", "en": "every rewrite we meet today breaks it"})
            self.play(cached_bar[0][1].animate.set_color(RLRED), FadeIn(lost), run_time=0.9)
        self.clear_all()

        # 1.7: attention is not uniform: the same fact at the start, in the middle, at the end
        def strip(pos):
            cells = VGroup(*[Square(side_length=0.42, stroke_color=GREY_B, stroke_width=2, fill_color=BLACK, fill_opacity=1) for _ in range(9)]).arrange(RIGHT, buff=0.06)
            cells[pos].set_fill(HILITE, opacity=0.95)
            return cells
        rows = VGroup(*[VGroup(txt(k, size=24, color=GREY_B), strip(p)).arrange(RIGHT, buff=0.5)
                        for k, p in ((label("m7l3_first"), 0), (label("m7l3_middle"), 4), (label("m7l3_last"), 8))]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(LEFT * 1.0 + DOWN * 0.1)
        marks = [tick(0.2).next_to(rows[0], RIGHT, buff=0.5), cross(0.2).next_to(rows[1], RIGHT, buff=0.5), tick(0.2).next_to(rows[2], RIGHT, buff=0.5)]
        with self.say("1.7") as (tr, t):
            self.cue(tr, t, {"uz": "eʼtibor bir tekis taqsimlanmaydi", "en": "attention is not uniform"})
            self.play(FadeIn(rows, lag_ratio=0.2), run_time=1.0)
            self.cue(tr, t, {"uz": "uzun promptning oʻrtasida", "en": "in the middle of a long prompt"})
            self.play(FadeIn(marks[1]), rows[1][1][4].animate.set_fill(HILITE, opacity=0.3), run_time=0.8)
            self.play(FadeIn(marks[0]), FadeIn(marks[2]), run_time=0.5)
        self.clear_all()

        # 1.8: finite is still finite; the session ends and the window is gone
        box_ = window_box(3.4, 3.4, name=label("context_window")).move_to(LEFT * 1.5 + DOWN * 0.1)
        blocks = blocks_in(box_[0], 11, color=TRACE, height=0.22, gap=0.07)
        end = txt(label("m7l3_session_end"), size=28, weight=BOLD, color=RLRED).move_to(RIGHT * 3.8)
        with self.say("1.8") as (tr, t):
            self.cue(tr, t, {"uz": "uzun sessiya unga yetib boradi", "en": "a long session reaches it"})
            self.play(FadeIn(box_), LaggedStart(*[FadeIn(b) for b in blocks], lag_ratio=0.1), run_time=1.5)
            self.cue(tr, t, {"uz": "oynadagi hamma narsa yoʻqoladi", "en": "everything in the window is gone"})
            self.play(FadeIn(end), FadeOut(blocks), run_time=0.9)
            self.cue(tr, t, {"uz": "Bu birinchi qismning muammosi", "en": "That is the problem of part one"})
            self.play(Indicate(end, color=RLRED, scale_factor=1.1), run_time=0.7)
        self.clear_all()

        # 1.9: so open the window and look inside
        box_ = window_box(5.0, 2.8, name=label("context_window")).move_to(UP * 0.2)
        q = txt("?", size=80, weight=BOLD, color=HILITE).move_to(box_[0])
        with self.say("1.9") as (tr, t):
            self.play(FadeIn(box_), FadeIn(q), run_time=0.6)
            self.cue(tr, t, {"uz": "ichida aslida nima turganini", "en": "what actually sits in it"})
            self.play(Indicate(box_[0], color=HILITE, scale_factor=1.04), run_time=0.8)
        self.clear_all()


SCENES = ["S01WhyNot"]
