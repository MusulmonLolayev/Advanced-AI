"""Module 7, Lecture 2, section 10 (Part 1) — why "reply in JSON" is not enough. Lines 10.70-10.76.
Numbers: N["p_good"] = 0.95, N["k_long"] = 10, N["p_good_k_long"] = 0.599 (Lecture 1's compounding curve, reused;
test_l02.py). Nothing else on screen is a number: q and k are symbols."""
from m7_lecture02_kit import *


def bar(retry=False):
    """The prompt as Lecture 1 drew it, uncached (white): the fixed block then four turns; a retry adds a red turn."""
    fixed = Rectangle(width=2.2, height=0.7, stroke_width=0, fill_color=RLBLUE, fill_opacity=0.9)
    blocks = [Rectangle(width=1.0, height=0.7, stroke_width=0, fill_color=WHITE, fill_opacity=0.9) for _ in range(4)]
    if retry:
        blocks.append(Rectangle(width=1.0, height=0.7, stroke_width=0, fill_color=RLRED, fill_opacity=0.9))
    return VGroup(fixed, *blocks).arrange(RIGHT, buff=0.06)


class S10Json(Scene7):
    def construct(self):
        self.section_card(10)
        # 70: asking works most of the time ... that is the problem
        ask = slip(label("m7l2_reply_json"), width=3.0, size=22).move_to(LEFT * 5.4 + UP * 0.6)
        model = node(label("model"), color=THINK, width=2.0).move_to(LEFT * 2.0 + UP * 0.6)
        a1 = Arrow(ask.get_right(), model.get_left(), buff=0.08, color=WHITE)
        outs = VGroup()
        for i in range(5):
            if i == 3:
                body = txt(label("m7l2_scr_prose_prefix"), size=22, color=RLRED)
                mark = cross(0.18)
            else:
                body = code([label("m7l2_scr_query_obj")], size=22, color=GOOD)[0]
                mark = tick(0.18)
            outs.add(VGroup(body, mark).arrange(RIGHT, buff=0.3))
        outs.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.4 + UP * 0.6)
        for row in outs:
            row.add(Line(ORIGIN, ORIGIN, stroke_width=0))   # keep rows the same type
        with self.say("10.70") as (tr, t):
            self.cue(tr, t, {"uz": "Xoʻsh, model buni qanchalik", "en": "How exactly"})
            self.play(FadeIn(model), run_time=0.6)
            self.cue(tr, t, {"uz": "«Javobni Jeyson", "en": "Asking \"reply in JSON\""})
            self.play(FadeIn(ask), GrowArrow(a1), run_time=0.7)
            self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for i, r in enumerate(outs) if i != 3], lag_ratio=0.3), run_time=1.6)
            self.play(Indicate(outs[:3], color=GOOD, scale_factor=1.02), run_time=0.5)
            self.cue(tr, t, {"uz": "Lekin aynan shu", "en": "But \"most of the time\""})
            self.play(FadeIn(outs[3], shift=LEFT * 0.2), Indicate(outs[3], color=RLRED, scale_factor=1.05), run_time=0.8)
        self.clear_all()

        # 71: a run is several outputs; the whole run is right with the product of the probabilities
        chips = VGroup(*[VGroup(chip(label("m7l2_output"), color=GOOD, size=22),
                                MathTex("q", font_size=40, color=HILITE)).arrange(DOWN, buff=0.3) for _ in range(4)])
        dots = MathTex(r"\cdots", font_size=48)
        row = VGroup(*chips, dots).arrange(RIGHT, buff=0.5).move_to(UP * 1.5)
        prod = MathTex(label("m7l2_scr_p_run"), font_size=56, color=HILITE).move_to(DOWN * 1.1)
        same = chip(label("lecture_1"), color=RLBLUE, size=22).move_to(DOWN * 2.4)
        with self.say("10.71") as (tr, t):
            self.cue(tr, t, {"uz": "Chunki yurish", "en": "Because a run"})
            self.play(LaggedStart(*[FadeIn(c) for c in chips], lag_ratio=0.2), FadeIn(dots), run_time=1.0)
            self.cue(tr, t, {"uz": "Agar har bir chiqish", "en": "If each output"})
            self.play(Indicate(VGroup(*[c[1] for c in chips]), color=HILITE), run_time=0.5)
            self.cue(tr, t, {"uz": "butun yurish shu", "en": "the whole run comes out right"})
            self.play(Write(prod), run_time=1.2)
            self.cue(tr, t, {"uz": "Bu aynan birinchi", "en": "This is exactly"})
            self.play(FadeIn(same, shift=UP * 0.2), run_time=0.5)
        self.clear_all()

        # 72: Lecture 1's curve p^k, relabelled for format
        P, K = N["p_good"], N["k_long"]
        ax = Axes(x_range=[0, 20, 5], y_range=[0, 1, 0.25], x_length=9, y_length=4.4, tips=False,
                  axis_config={"include_numbers": True, "font_size": 24}).move_to(UP * 0.3 + LEFT * 0.6)
        xl = txt(label("m7l2_number_of_outputs"), size=22, color=GREY_B).next_to(ax.x_axis, DOWN, buff=0.4)
        yl = txt(label("m7l2_all_formats_right"), size=22, color=GREY_B).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.45)
        curve = ax.plot(lambda k: P ** k, x_range=[0, 20], color=GOOD)
        legend = VGroup(MathTex(f"p = {P}", font_size=32, color=GOOD),
                        txt(label("m7l2_format_per_output"), size=20, color=GREY_B)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        legend.to_corner(UR, buff=SAFE + 0.5)
        dot = Dot(ax.c2p(K, N["p_good_k_long"]), color=HILITE, radius=0.09)
        val = MathTex(f"{N['p_good_k_long']}", font_size=40, color=HILITE).next_to(dot, UR, buff=0.12)
        kmark = MathTex(f"k = {K}", font_size=30, color=HILITE).next_to(dot, DL, buff=0.25)
        with self.say("10.72") as (tr, t):
            self.cue(tr, t, {"uz": "Eslaylik: birinchi", "en": "Let's recall"})
            self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.8)
            self.play(Create(curve), FadeIn(legend), run_time=1.0)
            self.cue(tr, t, {"uz": "oʻn qadamdan keyin", "en": "after ten steps"})
            self.play(FadeIn(dot, scale=1.5), FadeIn(val), FadeIn(kmark), run_time=0.7)
            self.cue(tr, t, {"uz": "Format uchun ham", "en": "It is the same for format"})
            self.play(Indicate(curve, color=HILITE), run_time=0.8)
        self.clear_all()

        # 73: a failure is not free: a retry re-sends the whole prefix at the uncached price
        first = bar().move_to(UP * 1.5)
        x = cross(0.3).next_to(first, RIGHT, buff=0.4)
        t1 = txt(label("m7l2_failed_turn"), size=22, color=GREY_B).next_to(first, UP, buff=0.3)
        again = bar(retry=True).move_to(DOWN * 0.5)
        t2 = txt(label("retry"), size=22, color=RLRED).next_to(again, UP, buff=0.3)
        cost = txt(label("m7l2_uncached_price"), size=24, color=HILITE).next_to(again, DOWN, buff=0.35)
        nothing = txt(label("m7l2_no_new_info"), size=26, color=RLRED, weight=BOLD).move_to(DOWN * 2.6)
        with self.say("10.73") as (tr, t):
            self.cue(tr, t, {"uz": "Har bir muvaffaqiyatsizlik", "en": "Every failure"})
            self.play(FadeIn(first), FadeIn(t1), FadeIn(x), run_time=0.7)
            self.cue(tr, t, {"uz": "Qayta urinishda butun", "en": "A retry sends"})
            self.play(FadeIn(again), FadeIn(t2), run_time=0.8)
            self.play(FadeIn(cost), run_time=0.4)
            self.cue(tr, t, {"uz": "va bu navbat", "en": "and that turn"})
            self.play(FadeIn(nothing), run_time=0.5)
        self.clear_all()

        # 74: the bitterest part: the run did nothing wrong
        tiles = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.1, width=1.4, height=1.0, stroke_color=GOOD, stroke_width=3),
                                tick(0.2)) for _ in range(5)],
                       VGroup(RoundedRectangle(corner_radius=0.1, width=1.4, height=1.0, stroke_color=RLRED, stroke_width=3),
                              cross(0.2))).arrange(RIGHT, buff=0.3).move_to(UP * 0.9)
        for g in tiles:
            g[1].move_to(g[0])
        bad = chip(label("m7l2_format_error"), color=RLRED, size=26).next_to(tiles[5], DOWN, buff=0.5)
        with self.say("10.74") as (tr, t):
            self.cue(tr, t, {"uz": "Eng alamlisi", "en": "The bitterest"})
            self.play(LaggedStart(*[FadeIn(g) for g in tiles[:5]], lag_ratio=0.15), run_time=1.2)
            self.cue(tr, t, {"uz": "u faqat formatlashda", "en": "it just fell over"})
            self.play(FadeIn(tiles[5], shift=DOWN * 0.2), FadeIn(bad), run_time=0.7)
        self.clear_all()

        # 75: pause: the three levers
        card = pause([label("m7l2_pause_levers")]).move_to(UP * 1.0)
        levers = VGroup(*[chip(w, color=c, size=24) for w, c in
                          ((label("m7_fewer"), RLBLUE), (label("m7_better"), GOOD),
                           (label("m7l2_lever_retry"), RLORANGE))]
                        ).arrange(RIGHT, buff=0.6).move_to(DOWN * 1.8)
        with self.say("10.75") as (tr, t):
            self.play(FadeIn(card), FadeIn(levers), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 76: now: how to get rid of this error
        q = txt(label("m7l2_scr_prose_prefix"), size=40, weight=BOLD, color=RLRED)
        x = cross(0.6).next_to(q, UP, buff=0.5)
        with self.say("10.76") as (tr, t):
            self.play(FadeIn(x), FadeIn(q), run_time=0.7)
        self.clear_all()


SCENES = ["S10Json"]
