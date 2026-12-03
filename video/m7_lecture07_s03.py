"""Module 7, Lecture 7, section 3 (Part 0) — exact and approximate nearest neighbours, and recall@k. Lines 3.15-3.18.
Numbers: N["k"] (10), N["recall_example"] (0.9), N["found_of_k"] (9) (test_l07.py)."""
from m7_lecture07_kit import *


def ten_cards(width=0.9):
    return VGroup(*[VGroup(RoundedRectangle(corner_radius=0.06, width=width, height=0.55, stroke_color=GREY_B, stroke_width=2),
                           txt(str(i), size=22, color=GREY_B)) for i in range(1, N["k"] + 1)]).arrange(RIGHT, buff=0.15)


class S03Definitions(Scene7):
    def construct(self):
        self.section_card(3)
        q = slip(label("m7_q_week"), size=26, width=6.0).move_to(UP * 2.4)
        cards = ten_cards().move_to(DOWN * 0.2)
        for c in cards:
            c[1].move_to(c[0])
        for c in cards:
            c[0].set_stroke(KEEP)
        k = txt(f"k = {N['k']}", size=30, color=HILITE).next_to(cards, DOWN, buff=0.6)
        with self.say("3.15") as (tr, t):
            self.play(FadeIn(q), run_time=0.6)
            self.cue(tr, t, {"uz": "soʻrovga oʻxshashligi eng yuqori", "en": "highest similarity to the query"})
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in cards], lag_ratio=0.12), run_time=1.6)
            self.cue(tr, t, {"uz": "savolga eng yaqin", "en": "closest to the question"})
            self.play(FadeIn(k), run_time=0.5)
        self.clear_all()

        q = slip(label("m7_q_week"), size=26, width=6.0).move_to(UP * 2.4)
        cards = ten_cards().move_to(DOWN * 0.2)
        examined = txt("n ≫ k", size=34, weight=BOLD, color=HILITE).next_to(cards, DOWN, buff=0.7)
        probably = txt("≈", size=40, color=GREY_B).next_to(examined, DOWN, buff=0.3)
        with self.say("3.16") as (tr, t):
            self.play(FadeIn(q), FadeIn(cards), run_time=0.6)
            self.cue(tr, t, {"uz": "ehtimol aynan oʻshalar", "en": "probably those"})
            self.play(*[c[0].animate.set_stroke(KEEP, width=4) for c in cards], FadeIn(probably), run_time=0.8)
            self.cue(tr, t, {"uz": "boʻlgan key ta vektorni", "en": "far fewer than n candidates"})
            self.play(FadeIn(examined), run_time=0.6)
        self.clear_all()

        cards = ten_cards().move_to(UP * 0.8)
        marks = VGroup()
        for i, c in enumerate(cards):
            m = tick(0.16) if i < N["found_of_k"] else cross(0.16)
            marks.add(m.next_to(c, DOWN, buff=0.2))
        formula = txt(f"recall@{N['k']} = {N['recall_example']}", size=44, weight=BOLD, color=HILITE).move_to(DOWN * 1.5)
        with self.say("3.17") as (tr, t):
            self.play(FadeIn(cards), run_time=0.5)
            self.cue(tr, t, {"uz": "key ta haqiqiy qoʻshnidan indeks haqiqatan qaytarganlarining ulushi", "en": "fraction of the k true neighbours"})
            self.play(FadeIn(formula), run_time=0.7)
            self.cue(tr, t, {"uz": "toʻqqiztasi qaytganini", "en": "nine of the ten"})
            self.play(LaggedStart(*[FadeIn(m) for m in marks[:-1]], lag_ratio=0.1), run_time=1.2)
            self.cue(tr, t, {"uz": "bittasi esa tushib qolganini", "en": "one was missed"})
            self.play(FadeIn(marks[-1]), run_time=0.5)
        self.clear_all()

        tri = Polygon([0, 2.0, 0], [-3.2, -2.0, 0], [3.2, -2.0, 0], color=GREY_B, stroke_width=3).move_to(UP * 0.0)
        names = [txt(label("recall"), size=34, weight=BOLD, color=GOOD).next_to(tri.get_vertices()[0], UP, buff=0.15),
                 txt(label("m7l7_latency"), size=34, weight=BOLD, color=HILITE).next_to(tri.get_vertices()[1], LEFT, buff=0.15),
                 txt(label("memory"), size=34, weight=BOLD, color=MEM).next_to(tri.get_vertices()[2], RIGHT, buff=0.15)]
        two = txt(label("m7l7_pick_two"), size=34, weight=BOLD, color=RLRED).move_to(ORIGIN + DOWN * 0.3)
        with self.say("3.18") as (tr, t):
            self.play(Create(tri), run_time=0.7)
            self.cue(tr, t, {"uz": "toʻliqlik, javob vaqti va xotira", "en": "recall, latency and memory"})
            self.play(LaggedStart(*[FadeIn(n) for n in names], lag_ratio=0.3), run_time=1.2)
            self.cue(tr, t, {"uz": "Ulardan ikkitasini tanlay olamiz", "en": "We may pick two"})
            self.play(FadeIn(two), run_time=0.6)
        self.clear_all()


SCENES = ["S03Definitions"]
