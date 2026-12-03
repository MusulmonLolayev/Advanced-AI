"""Module 7, Lecture 3, section 2 (Part 0) — what actually sits in the window: fixed prefix, trace, free space. Lines 2.10-2.16.
Numbers: N["fixed_part"] = 1,200; N["window"] = 32,000; N["a_uncapped"] = 3,000; N["bars"] (turn 1, 5, 11: tokens sent and percent full,
from the slide's occupancy picture; tested in test_l03.py). The bars are the slide's model, not a recorded run (recording R1)."""
from m7_lecture03_kit import *


class S02Window(Scene7):
    def construct(self):
        self.section_card(2)
        # 2.10: the window as a desk: pinned note, a pile, bare wood
        desk = Rectangle(width=9.0, height=2.6, stroke_color=GREY_B, stroke_width=3).move_to(UP * 0.3)
        pinned = Rectangle(width=1.6, height=1.6, stroke_width=0, fill_color=FIXED, fill_opacity=0.9).move_to(desk.get_left() + RIGHT * 1.2)
        pile = VGroup(*[Rectangle(width=1.4, height=0.3, stroke_width=0, fill_color=TRACE, fill_opacity=0.85).shift(UP * 0.2 * i + RIGHT * 0.05 * (i % 2)) for i in range(5)])
        pile.move_to(desk.get_center() + RIGHT * 0.3)
        names = VGroup(txt(label("m7_fixed_part"), size=22, color=FIXED).next_to(desk, DOWN, buff=0.3).align_to(pinned, LEFT),
                       txt(label("m7l3_trace"), size=22, color=TRACE).next_to(desk, DOWN, buff=0.3).align_to(pile, LEFT),
                       txt(label("m7l3_free"), size=22, color=GREY_B).next_to(desk, DOWN, buff=0.3).align_to(desk, RIGHT).shift(LEFT * 1.0))
        with self.say("2.10") as (tr, t):
            self.play(FadeIn(desk), run_time=0.5)
            self.cue(tr, t, {"uz": "unga bir nechta koʻrsatma qadab qoʻyilgan", "en": "some instructions pinned to it"})
            self.play(FadeIn(pinned), run_time=0.6)
            self.cue(tr, t, {"uz": "qogʻozlar uyilib boryapti", "en": "papers piling up"})
            self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.1) for p in pile], lag_ratio=0.2), run_time=1.0)
            self.cue(tr, t, {"uz": "stolning bir qismi esa hali boʻsh", "en": "some bare wood left"})
            self.play(FadeIn(names), run_time=0.6)
        self.clear_all()

        # 2.11-2.13: the three parts as one bar; each line lights its part
        bar = seg_bar([(N["fixed_part"], FIXED), (0, TRACE), (0, GREY_D)], width=11.0, height=0.8).move_to(UP * 0.5)
        frame = bar[0]
        pre = seg_bar([(N["fixed_part"], FIXED)], width=11.0, height=0.8).move_to(frame)[1]
        tag_pre = VGroup(txt(label("m7_fixed_part"), size=24, color=FIXED),
                         tagged(tok(N["fixed_part"]), label("tokens"), size=24, value_color=HILITE)).arrange(DOWN, buff=0.1)
        tag_pre.next_to(pre, DOWN, buff=0.45).align_to(pre, LEFT)
        with self.say("2.11") as (tr, t):
            self.play(FadeIn(frame), run_time=0.4)
            self.cue(tr, t, {"uz": "doimiy prefiks", "en": "the fixed prefix"})
            self.play(FadeIn(pre), FadeIn(tag_pre), run_time=0.7)
            self.cue(tr, t, {"uz": "bayt-ma-bayt keshlash", "en": "cached byte for byte"})
            self.play(Indicate(pre, color=HILITE, scale_factor=1.05), run_time=0.6)
        grow = seg_bar([(N["fixed_part"], FIXED), (6000, TRACE)], width=11.0, height=0.8).move_to(frame)[2]
        grow.align_to(pre, LEFT).shift(RIGHT * pre.width)
        grow.move_to([pre.get_right()[0] + grow.width / 2, frame.get_center()[1], 0])
        a_tag = VGroup(txt(label("m7l3_trace"), size=24, color=TRACE), txt("a", size=24, color=HILITE)).arrange(RIGHT, buff=0.15).next_to(grow, UP, buff=0.35)
        with self.say("2.12") as (tr, t):
            self.cue(tr, t, {"uz": "har bir fikr, harakat va kuzatuv", "en": "every thought, action and observation so far"})
            self.play(FadeIn(grow), FadeIn(a_tag), run_time=0.8)
            self.cue(tr, t, {"uz": "har bir navbat unga", "en": "each turn adds"})
            self.play(Indicate(grow, color=HILITE, scale_factor=1.03), run_time=0.7)
        free_w = 11.0 - pre.width - grow.width
        free = Rectangle(width=free_w, height=0.8, stroke_width=0, fill_color=GREY_D, fill_opacity=0.5)
        free.move_to([grow.get_right()[0] + free_w / 2, frame.get_center()[1], 0])
        free_tag = txt(label("m7l3_free"), size=24, color=GREY_B).next_to(free, DOWN, buff=0.45)
        stop = VGroup(cross(0.25), txt(label("run_stops"), size=26, color=RLRED)).arrange(RIGHT, buff=0.2).to_edge(DOWN, buff=SAFE + 1.2)
        with self.say("2.13") as (tr, t):
            self.cue(tr, t, {"uz": "qolgan hamma joy", "en": "whatever is left"})
            self.play(FadeIn(free), FadeIn(free_tag), run_time=0.7)
            self.cue(tr, t, {"uz": "U nolga tushganda", "en": "When it reaches zero"})
            self.play(free.animate.set_fill(RLRED, opacity=0.9), FadeIn(stop), run_time=0.9)
        self.clear_all()

        # 2.14: the slide's three bars: turn 1, 5, 11 of a 32,000-token window with 3,000 tokens a turn
        bars = VGroup(*[seg_bar([(N["fixed_part"], FIXED), (b["sent"] - N["fixed_part"], TRACE)], width=9.0, height=0.55) for b in N["bars"]])
        bars.arrange(DOWN, buff=0.55).move_to(DOWN * 0.1)
        rows = VGroup()
        for b, bar in zip(N["bars"], bars):
            name = tagged(b["turn"], label("m7_turn"), after=False, size=24, color=GREY_B).next_to(bar[0], LEFT, buff=0.3)
            pct = tagged(f"{b['percent']:g} %", label("m7l3_full"), size=24, value_color=HILITE, value_weight=BOLD).next_to(bar[0], RIGHT, buff=0.3)
            rows.add(VGroup(name, bar, pct))
        head = tagged(tok(N["window"]), label("tokens"), size=26, value_color=HILITE).to_edge(UP, buff=SAFE + 0.5)
        with self.say("2.14") as (tr, t):
            self.play(FadeIn(head), run_time=0.6)
            self.cue(tr, t, {"uz": "Birinchi navbatda oynada faqat doimiy prefiks bor", "en": "At turn one there is only the fixed prefix"})
            self.play(FadeIn(rows[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "Beshinchi navbatda", "en": "At turn five"})
            self.play(FadeIn(rows[1]), run_time=0.7)
            self.cue(tr, t, {"uz": "Oʻn birinchi navbatda", "en": "At turn eleven"})
            self.play(FadeIn(rows[2]), run_time=0.7)
        with self.say("2.15") as (tr, t):
            self.cue(tr, t, {"uz": "Koʻk blok hech qachon siljimaydi", "en": "The blue block never moves"})
            self.play(*[Indicate(r[1][1], color=FIXED, scale_factor=1.05) for r in rows], run_time=0.8)
            self.cue(tr, t, {"uz": "yashil blok", "en": "the green one grows"})
            self.play(*[Indicate(r[1][2], color=TRACE, scale_factor=1.03) for r in rows], run_time=0.8)
        self.clear_all()

        # 2.16: the number that decides everything: a
        a_big = txt("a", size=110, weight=BOLD, color=HILITE).move_to(LEFT * 3.0)
        a_name = txt(label("m7l3_step_size"), size=34).next_to(a_big, RIGHT, buff=0.6)
        sample = VGroup(tagged(tok(N["a_uncapped"]), label("tokens"), size=28, value_color=TRACE),
                        tagged(tok(N["a_capped"]), label("tokens"), size=28, value_color=TRACE)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(a_name, DOWN, buff=0.6).align_to(a_name, LEFT)
        with self.say("2.16") as (tr, t):
            self.cue(tr, t, {"uz": "bitta qadamning hajmi", "en": "the size of one step"})
            self.play(FadeIn(a_big), FadeIn(a_name), run_time=0.8)
            self.cue(tr, t, {"uz": "sessiya aynan nechta navbatga chidashini", "en": "how many turns a session survives"})
            self.play(FadeIn(sample), run_time=0.7)
        self.clear_all()


SCENES = ["S02Window"]
