"""Module 7, Lecture 7, section 1 (Part 0) — why exact search is too slow: O(N D) per query. Lines 1.2-1.7.
Numbers: N["sizes"], N["ms"] (the slide's measured 2 / 30 / 300 ms), N["rate_us"] and N["budget_n"] (0.3 microsecond per vector,
10 ms crossed at about 33,000 vectors: derived, not on the slide), N["d"] (all in test_l07.py)."""
from m7_lecture07_kit import *

BAR_W = 7.0                                      # width of the 300 ms bar


def wall_bars(highlight=None):
    """The three measured latencies as bars of linear length (so 2 ms is a sliver): name left, time right."""
    rows = VGroup()
    for n, ms in zip(N["sizes"], N["ms"]):
        w = max(BAR_W * ms / N["ms"][-1], 0.05)
        bar = Rectangle(width=w, height=0.5, stroke_width=0, fill_color=COST if n == 1_000_000 else HILITE, fill_opacity=0.9)
        name = tagged(num(n), label("m7l7_vectors"), size=26, color=GREY_B)
        val = txt(f"{ms} ms", size=28, weight=BOLD)
        rows.add(VGroup(name, bar, val))
    for r in rows:
        r[1].align_to([-3.4, 0, 0], LEFT)
        r[0].next_to([-3.6, r[1].get_center()[1], 0], LEFT, buff=0.0)
        r[2].next_to(r[1], RIGHT, buff=0.2)
    rows.arrange(DOWN, buff=0.7, aligned_edge=LEFT)
    for r in rows:
        r[1].align_to([-3.4, 0, 0], LEFT)
        r[0].next_to(r[1], LEFT, buff=0.3)
        r[2].next_to(r[1], RIGHT, buff=0.2)
    return rows.move_to(DOWN * 0.1 + RIGHT * 0.2)


class S01Wall(Scene7):
    def construct(self):
        self.section_card(1)
        # 1.2: a question vector and the stored vectors; the closest is the highest dot product
        q = node(label("m7l7_question_vec"), color=RLRED, width=3.2, height=0.8, size=22).move_to(LEFT * 4.2 + UP * 0.2)
        col = vec_column(7).move_to(RIGHT * 2.4 + DOWN * 0.1)
        stored = txt(label("m7l7_stored"), size=24, color=GREY_B).next_to(col, UP, buff=0.2)
        dim = tagged(num(N["d"]), label("numbers_counted"), size=26, color=HILITE).next_to(col, DOWN, buff=0.25)
        dots_ = VGroup(*[Line(q.get_right(), r.get_left(), color=GREY_D, stroke_width=2) for r in col])
        with self.say("1.2") as (tr, t):
            self.play(FadeIn(q), FadeIn(col), FadeIn(stored), run_time=0.8)
            self.cue(tr, t, {"uz": "bir ming yigirma toʻrtta sondan iborat vektor", "en": "a vector of one thousand twenty-four numbers"})
            self.play(FadeIn(dim), run_time=0.6)
            self.cue(tr, t, {"uz": "eng katta skalyar koʻpaytmani", "en": "highest dot product"})
            self.play(LaggedStart(*[Create(d) for d in dots_], lag_ratio=0.12), run_time=1.4)
            self.play(col[2].animate.set_fill(KEEP, opacity=0.8), run_time=0.4)
        self.clear_all()

        # 1.3: every stored vector: N x D multiplications, linear in N
        col = vec_column(9, width=1.6, height=0.26).move_to(LEFT * 3.5 + DOWN * 0.1)
        formula = txt("N × D", size=60, weight=BOLD, color=HILITE).move_to(RIGHT * 2.8 + UP * 0.8)
        linear = txt("O(N)", size=40, weight=BOLD, color=RLRED).next_to(formula, DOWN, buff=0.4)
        sweep = Rectangle(width=1.8, height=0.34, stroke_color=HILITE, stroke_width=4).move_to(col[0])
        with self.say("1.3") as (tr, t):
            self.play(FadeIn(col), FadeIn(sweep), run_time=0.6)
            self.cue(tr, t, {"uz": "saqlangan har bir vektor bilan", "en": "against every stored vector"})
            self.play(sweep.animate.move_to(col[-1]), run_time=2.0)
            self.cue(tr, t, {"uz": "en karra di ta koʻpaytirish", "en": "times d multiplications"})
            self.play(FadeIn(formula, shift=UP * 0.2), run_time=0.7)
            self.cue(tr, t, {"uz": "en ga chiziqli bogʻliq", "en": "linear in n"})
            self.play(FadeIn(linear), run_time=0.6)
        self.clear_all()

        # 1.4: the three measured bars
        rows = wall_bars()
        with self.say("1.4") as (tr, t):
            self.cue(tr, t, {"uz": "taxminan ikki millisekund", "en": "about two milliseconds"})
            self.play(FadeIn(rows[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "yuz ming vektor uchun oʻttiz millisekund", "en": "thirty milliseconds for a hundred thousand"})
            self.play(FadeIn(rows[1]), run_time=0.7)
            self.cue(tr, t, {"uz": "uch yuz millisekundga yaqin", "en": "close to three hundred milliseconds"})
            self.play(FadeIn(rows[2]), run_time=0.9)
        foot = txt(label("m7l7_laptop"), size=22, color=GREY_B).to_edge(DOWN, buff=SAFE + 0.5)
        self.play(FadeIn(foot), run_time=0.4)
        self.clear_all()

        # 1.5: ten times the vectors, ten times the time: the scale wall
        rows = wall_bars()
        times = txt(f"× {N['wall_ratio']}   →   × {N['time_ratio']}", size=40, weight=BOLD, color=HILITE).move_to(UP * 2.6)
        wall = txt(label("m7l7_scale_wall"), size=44, weight=BOLD, color=RLRED).to_edge(DOWN, buff=SAFE + 0.5)
        with self.say("1.5") as (tr, t):
            self.play(FadeIn(rows[1:]), run_time=0.6)
            self.cue(tr, t, {"uz": "Kodda hech qanday xato yoʻq", "en": "Nothing is wrong with the code"})
            self.play(FadeIn(times, shift=DOWN * 0.2), run_time=0.7)
            self.cue(tr, t, {"uz": "doimiy koeffitsiyent qolmagan", "en": "no constant factor left to win"})
            self.play(Indicate(rows[2][1], color=RLRED, scale_factor=1.05), run_time=0.8)
            self.cue(tr, t, {"uz": "masshtab devori", "en": "scale wall"})
            self.play(FadeIn(wall, shift=UP * 0.2), run_time=0.6)
        self.clear_all()

        # 1.6: the budget line and where it is crossed (derived)
        rows = wall_bars()
        x10 = rows[0][1].get_left()[0] + BAR_W * N["budget_ms"] / N["ms"][-1]
        line_ = DashedLine([x10, rows[0].get_top()[1] + 0.2, 0], [x10, rows[2].get_bottom()[1] - 0.2, 0], color=RLBLUE, stroke_width=4)
        bl = txt(f"{N['budget_ms']} ms", size=26, color=RLBLUE).next_to(line_, UP, buff=0.1)
        sums = calc([f"{N['budget_ms']} ms ÷ {N['rate_us']} µs  ≈  {num(int(N['budget_n']))}"], size=34, color=HILITE).to_edge(DOWN, buff=SAFE + 0.6)
        rate = tagged(N["rate_us"], label("m7l7_us_per_vector"), size=26, color=GREY_B, value_color=HILITE).next_to(sums, UP, buff=0.3)
        with self.say("1.6") as (tr, t):
            self.play(FadeIn(rows), run_time=0.6)
            self.cue(tr, t, {"uz": "oʻn millisekundda chiziq", "en": "a line at ten milliseconds"})
            self.play(Create(line_), FadeIn(bl), run_time=0.8)
            self.cue(tr, t, {"uz": "mikrosekundning oʻndan uch qismi", "en": "three tenths of a microsecond per vector"})
            self.play(FadeIn(rate), run_time=0.7)
            self.cue(tr, t, {"uz": "taxminan oʻttiz uch ming vektorda", "en": "about thirty-three thousand vectors"})
            self.play(FadeIn(sums, shift=UP * 0.2), run_time=0.8)
        self.clear_all()

        # 1.7: the question for the lecture
        col = vec_column(9, width=1.6, height=0.26).move_to(LEFT * 3.5 + DOWN * 0.2)
        for r in col[2:5]:
            r.set_fill(KEEP, opacity=0.8)
        ask = txt(label("m7l7_far_fewer"), size=38, weight=BOLD, color=HILITE).move_to(RIGHT * 2.2 + UP * 0.6)
        if ask.width > 7.4:                              # the Uzbek form is longer; the English one is left as it was
            ask.scale_to_fit_width(7.4).move_to(RIGHT * 2.2 + UP * 0.6)
        ours = tagged(num(AG["articles"]), label("m7_articles"), size=30, color=GREY_B).next_to(ask, DOWN, buff=0.5)
        with self.say("1.7") as (tr, t):
            self.play(FadeIn(col), run_time=0.5)
            self.cue(tr, t, {"uz": "en tadan ancha kam vektorni", "en": "far fewer than n vectors"})
            self.play(FadeIn(ask, shift=UP * 0.2), run_time=0.8)
            self.cue(tr, t, {"uz": "bizning korpusimizda", "en": "our own corpus"})
            self.play(FadeIn(ours), run_time=0.6)
        self.clear_all()


SCENES = ["S01Wall"]
