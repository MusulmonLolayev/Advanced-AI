"""Module 7, Lecture 3, section 6 (Part 0) — three ways to make room: truncation, summarisation, compression. Lines 6.36-6.44.
Numbers: none (the cards are the slide's definitions; every drawing is a sketch of the idea)."""
from m7_lecture03_kit import *

WAYS = [(label("m7l3_truncation"), RLRED), (label("m7l3_summarisation"), THINK), (label("m7l3_compression"), GOOD)]


def way_cards(order=(0, 1, 2), width=3.7):
    return VGroup(*[node(WAYS[i][0], color=WAYS[i][1], width=width, height=1.1, size=28) for i in order]).arrange(RIGHT, buff=0.4)


class S06Ways(Scene7):
    def construct(self):
        self.section_card(6)
        # 6.36: the three ways; each rewrites the history
        cards = way_cards().move_to(UP * 0.5)
        rewrites = Arrow(LEFT * 3.0, RIGHT * 3.0, color=GREY_B, stroke_width=3).move_to(DOWN * 1.5)
        with self.say("6.36") as (tr, t):
            self.cue(tr, t, {"uz": "joy boʻshatishning uchta yoʻli", "en": "three ways to make room"})
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cards], lag_ratio=0.4), run_time=1.6)
            self.cue(tr, t, {"uz": "har biri tarixni qayta yozadi", "en": "Each one rewrites the history"})
            self.play(FadeIn(rewrites), run_time=0.6)
        self.clear_all()

        # 6.37: truncation: the oldest turns are dropped, and with them the fact we need in two turns
        col = VGroup(*[Rectangle(width=3.4, height=0.42, stroke_width=0, fill_color=TRACE, fill_opacity=0.85) for _ in range(8)]).arrange(UP, buff=0.07).move_to(LEFT * 3.0 + DOWN * 0.1)
        old = VGroup(*col[:3])
        needed = col[1]
        tag_needed = txt(label("m7l3_needed_later"), size=24, color=RLRED).next_to(col, RIGHT, buff=0.5).align_to(needed, DOWN)
        free = txt(label("m7l3_costs_nothing"), size=26, color=GOOD).move_to(RIGHT * 4.0 + UP * 1.4)
        with self.say("6.37") as (tr, t):
            self.play(FadeIn(col), FadeIn(txt(label("m7l3_truncation"), size=28, weight=BOLD, color=RLRED).next_to(col, UP, buff=0.3)), run_time=0.8)
            self.cue(tr, t, {"uz": "eng eski navbatlarni butunlay olib tashlaydi", "en": "drops the oldest turns outright"})
            self.play(old.animate.set_color(RLRED), run_time=0.5)
            self.play(FadeOut(old, shift=DOWN * 0.6), FadeIn(free), run_time=0.9)
            self.cue(tr, t, {"uz": "ikki navbatdan keyin kerak boʻladigan faktni", "en": "the fact we will need in two turns"})
            self.play(needed.copy().set_color(RLRED).animate.scale(1.0), FadeIn(tag_needed), run_time=0.8)
        self.clear_all()

        # 6.38: summarisation: old turns -> a model call -> one small block; extra call, can be wrong
        old = pile(5).move_to(LEFT * 4.6 + DOWN * 0.2)
        model = node(label("model"), color=THINK, width=2.2).move_to(LEFT * 0.8 + DOWN * 0.2)
        small = Rectangle(width=1.2, height=0.3, stroke_width=0, fill_color=HILITE, fill_opacity=0.9).move_to(RIGHT * 3.0 + DOWN * 0.2)
        a1, a2 = Arrow(old.get_right(), model.get_left(), buff=0.15, color=WHITE), Arrow(model.get_right(), small.get_left(), buff=0.15, color=WHITE)
        extra = txt(label("m7l3_extra_call"), size=24, color=RLRED).next_to(model, DOWN, buff=0.4)
        wrong = VGroup(cross(0.18), txt(label("m7l3_can_be_wrong"), size=24, color=RLRED)).arrange(RIGHT, buff=0.2).next_to(small, DOWN, buff=0.45)
        with self.say("6.38") as (tr, t):
            self.play(FadeIn(old), FadeIn(txt(label("m7l3_summarisation"), size=28, weight=BOLD, color=THINK).to_edge(UP, buff=SAFE + 0.5)), run_time=0.7)
            self.cue(tr, t, {"uz": "model yozgan qisqa xulosa", "en": "a short précis written by the model"})
            self.play(GrowArrow(a1), FadeIn(model), GrowArrow(a2), FadeIn(small), run_time=1.2)
            self.cue(tr, t, {"uz": "qoʻshimcha model chaqiruvi", "en": "an extra model call"})
            self.play(FadeIn(extra), run_time=0.6)
            self.cue(tr, t, {"uz": "xatolar paydo boʻlishi mumkin", "en": "it can be wrong"})
            self.play(FadeIn(wrong), run_time=0.6)
        self.clear_all()

        # 6.39: compression: duplicates merge, boilerplate goes, repeated failures become one line
        dup = VGroup(*[Rectangle(width=2.2, height=0.4, stroke_width=0, fill_color=c, fill_opacity=0.85) for c in (TRACE, TRACE, GREY_D)]).arrange(DOWN, buff=0.1).move_to(LEFT * 4.2 + UP * 0.3)
        fails = VGroup(*[mono(short(UNKNOWN, 46), size=20, color=RLRED) for _ in range(3)]).arrange(DOWN, buff=0.12).move_to(RIGHT * 2.0 + UP * 0.3)
        one = mono(fill(label("m7l3_scr_tried"), action="calculate"), size=20, color=GOOD).move_to(fails[0])
        names = VGroup(txt(label("m7l3_duplicates"), size=22, color=GREY_B).next_to(dup, DOWN, buff=0.4),
                       txt(label("m7l3_failed_repeats"), size=22, color=GREY_B).next_to(fails, DOWN, buff=0.4))
        floor = Line(LEFT * 4.0, RIGHT * 4.0, color=HILITE, stroke_width=4).move_to(DOWN * 2.3)
        with self.say("6.39") as (tr, t):
            self.play(FadeIn(dup), FadeIn(fails), FadeIn(names), run_time=0.9)
            self.cue(tr, t, {"uz": "Takrorlangan kuzatuvlarni olib tashlaymiz", "en": "drop duplicate observations"})
            self.play(FadeOut(dup[1], shift=LEFT * 0.4), dup[2].animate.shift(UP * 0.5), run_time=0.8)
            self.cue(tr, t, {"uz": "qayta-qayta muvaffaqiyatsiz boʻlgan harakatlarni", "en": "collapse repeated failed actions"})
            self.play(FadeOut(fails[1:]), ReplacementTransform(fails[0], one), run_time=0.9)
            self.cue(tr, t, {"uz": "qancha joy yutib bera olishining chegarasi bor", "en": "a floor to how much it can win"})
            self.play(FadeIn(floor), run_time=0.6)
        self.clear_all()

        # 6.40: order by risk, not by saving
        cards = way_cards(order=(2, 0, 1)).move_to(UP * 0.5)
        nums = VGroup(*[txt(str(i), size=32, weight=BOLD, color=HILITE).next_to(c, UP, buff=0.2) for i, c in enumerate(cards, 1)])
        risk = VGroup(Arrow(LEFT * 5.2, RIGHT * 5.2, color=GREY_B, stroke_width=3), txt(label("m7l3_risk"), size=24, color=GREY_B)).arrange(DOWN, buff=0.15).move_to(DOWN * 1.4)
        with self.say("6.40") as (tr, t):
            self.play(FadeIn(cards), FadeIn(risk), run_time=0.9)
            self.cue(tr, t, {"uz": "avval siqish", "en": "compression first"})
            self.play(FadeIn(nums[0]), run_time=0.5)
            self.cue(tr, t, {"uz": "keyin kesib tashlash", "en": "then truncation"})
            self.play(FadeIn(nums[1]), run_time=0.5)
            self.cue(tr, t, {"uz": "xulosalash esa eng oxirida", "en": "summarisation last"})
            self.play(FadeIn(nums[2]), run_time=0.5)
        self.clear_all()

        # 6.41: on our desk
        rows = VGroup()
        specs = [(label("m7l3_truncation"), RLRED, lambda: VGroup(pile(4), cross(0.2).shift(RIGHT * 1.1))),
                 (label("m7l3_summarisation"), THINK, lambda: VGroup(pile(4), cross(0.2).shift(RIGHT * 1.1), Rectangle(width=0.9, height=0.3, stroke_width=0, fill_color=HILITE, fill_opacity=0.9).shift(RIGHT * 2.2))),
                 (label("m7l3_compression"), GOOD, lambda: VGroup(pile(3), Rectangle(width=1.2, height=0.22, stroke_width=0, fill_color=GREY_D, fill_opacity=0.5).shift(RIGHT * 1.7)))]
        for k, c, pic in specs:
            rows.add(VGroup(txt(k, size=28, color=c), pic()).arrange(RIGHT, buff=0.8))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.55).move_to(LEFT * 1.8 + DOWN * 0.1)
        with self.say("6.41") as (tr, t):
            self.cue(tr, t, {"uz": "kesib tashlash — bu qogʻozlarni uloqtirib yuborish", "en": "truncation is throwing papers away"})
            self.play(FadeIn(rows[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "Xulosalash — qoʻlda", "en": "Summarisation is writing a note"})
            self.play(FadeIn(rows[1]), run_time=0.7)
            self.cue(tr, t, {"uz": "Siqish esa faqat", "en": "Compression is only taking out"})
            self.play(FadeIn(rows[2]), run_time=0.7)
        self.clear_all()

        # 6.42: pause
        card = pause_card([label("m7l3_pause_dup"), label("m7l3_pause_failed"), label("m7l3_pause_done")])
        with self.say("6.42") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 6.43: each item goes to its card
        items = VGroup(*[txt(k, size=24) for k in (label("m7l3_pause_dup"), label("m7l3_pause_failed"), label("m7l3_pause_done"))]).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to(LEFT * 3.6 + DOWN * 0.1)
        cards = VGroup(*[node(WAYS[i][0], color=WAYS[i][1], width=3.4, height=0.9, size=26) for i in (2, 1)]).arrange(DOWN, buff=1.0).move_to(RIGHT * 3.8 + DOWN * 0.1)
        targets = [cards[0], cards[0], cards[1]]
        arrows = VGroup(*[Arrow(i.get_right() + RIGHT * 0.1, c.get_left() + LEFT * 0.05 + UP * (0.15 * (k - 1)), buff=0.05, color=WHITE, stroke_width=3)
                          for k, (i, c) in enumerate(zip(items, targets))])
        with self.say("6.43") as (tr, t):
            self.play(FadeIn(items), FadeIn(cards), run_time=0.8)
            self.cue(tr, t, {"uz": "Takrorlangan kuzatuv va muvaffaqiyatsiz harakat uchun siqish mos keladi", "en": "The duplicate and the failed action go to compression"})
            self.play(GrowArrow(arrows[0]), GrowArrow(arrows[1]), run_time=0.9)
            self.cue(tr, t, {"uz": "Tugallangan kichik savol uchun esa", "en": "The finished sub-question goes to summarisation"})
            self.play(GrowArrow(arrows[2]), run_time=0.7)
        self.clear_all()

        # 6.44: all three rewrite the history: the price
        cards = way_cards().move_to(UP * 0.8)
        price = chip(label("m7l3_the_price"), color=RLRED, size=34).move_to(DOWN * 1.2)
        q = txt("?", size=64, weight=BOLD, color=RLRED).next_to(price, RIGHT, buff=0.3)
        with self.say("6.44") as (tr, t):
            self.play(FadeIn(cards), run_time=0.6)
            self.cue(tr, t, {"uz": "biz hali hisoblamagan narxi", "en": "a price we have not counted yet"})
            self.play(FadeIn(price, shift=UP * 0.2), FadeIn(q), run_time=0.7)
        self.clear_all()


SCENES = ["S06Ways"]
