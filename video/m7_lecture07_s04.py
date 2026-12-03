"""Module 7, Lecture 7, section 4 (Part 0) — IVF: only look in the nearby cells, what it buys and costs, and the pause. Lines 4.19-4.26.
Numbers: N["ivf"] (nlist 1,000, 1,000 per cell, nprobe 8, cost 9,000, about 110x; pause: nprobe 16, 17,000, about 59x), all in test_l07.py.
The cell picture is a schematic of the mechanism (seeded points), not data."""
from m7_lecture07_kit import *

IVF = N["ivf"]


class S04IVF(Scene7):
    def construct(self):
        self.section_card(4)
        g = cells().move_to(DOWN * 0.1)
        ncell = txt(label("m7l7_cells"), size=26, color=GREY_B).next_to(g, UP, buff=0.15)
        # 4.19: cluster once into nlist cells
        with self.say("4.19") as (tr, t):
            self.cue(tr, t, {"uz": "key-oʻrtachalar usuli bilan", "en": "cluster the corpus once with k-means"})
            self.play(FadeIn(VGroup(*[d for ds in g.dots for d in ds]), lag_ratio=0.02), run_time=1.0)
            self.cue(tr, t, {"uz": "en-list ta katakka", "en": "n-list cells"})
            self.play(*[Create(c) for c in g.cells], FadeIn(ncell), run_time=0.9)
            self.cue(tr, t, {"uz": "eng yaqin markaz", "en": "nearest centroid"})
            self.play(*[FadeIn(c) for c in g.centroids], run_time=0.7)
        # 4.20: the query opens the nearest cells
        probed = [g.cells[4], g.cells[1]]
        with self.say("4.20") as (tr, t):
            self.cue(tr, t, {"uz": "soʻrovga eng yaqin markazlarni", "en": "centroids nearest to the query"})
            self.play(FadeIn(g.query), run_time=0.5)
            self.cue(tr, t, {"uz": "faqat ular ostiga yozilgan vektorlarni koʻrib chiqamiz", "en": "scan only the vectors"})
            self.play(probed[0].animate.set_fill(HILITE, opacity=0.35), probed[1].animate.set_fill(HILITE, opacity=0.15), run_time=0.8)
            self.cue(tr, t, {"uz": "nechta katakni ochishimizni", "en": "n-probe says how many cells"})
            self.play(Indicate(probed[0], color=HILITE, scale_factor=1.03), run_time=0.8)
        # 4.21: the missed neighbour
        c4, c5 = g.cells[4], g.cells[5]
        miss = Dot([c4.get_right()[0] + 0.12, c4.get_center()[1] - 0.15, 0], radius=0.08, color=RLRED)
        mark = cross(0.14).next_to(miss, RIGHT, buff=0.15)
        lab = txt("?", size=30, color=RLRED).next_to(mark, RIGHT, buff=0.1)
        with self.say("4.21") as (tr, t):
            self.cue(tr, t, {"uz": "haqiqiy qoʻshni biz ochmagan katakda", "en": "a true neighbour sits in a cell we did not open"})
            self.play(FadeIn(miss), run_time=0.5)
            self.cue(tr, t, {"uz": "chegaraning narigi tomoniga yozilib", "en": "filed on the far side"})
            self.play(FadeIn(mark), FadeIn(lab), run_time=0.7)
        self.clear_all()

        # 4.22: nlist ~ sqrt(N)
        rows = calc([f"N = {num(IVF['n'])}", f"nlist ≈ √N = {num(IVF['nlist'])}", f"N ÷ nlist = {num(IVF['per_cell'])}"], size=40).move_to(LEFT * 2.0 + UP * 0.2)
        rows[1].set_color(HILITE)
        cap = tagged(num(IVF["per_cell"]), label("m7l7_vectors"), size=26, color=GREY_B).next_to(rows, DOWN, buff=0.7).align_to(rows, LEFT)
        with self.say("4.22") as (tr, t):
            self.cue(tr, t, {"uz": "en ning kvadrat ildiziga", "en": "square root of n"})
            self.play(FadeIn(rows[0]), FadeIn(rows[1]), run_time=0.9)
            self.cue(tr, t, {"uz": "bir ming katak demakdir", "en": "one thousand cells of one thousand"})
            self.play(FadeIn(rows[2]), FadeIn(cap), run_time=0.8)
        self.clear_all()

        # 4.23: the cost: 1,000 + 8 x 1,000 = 9,000 against 1,000,000
        s = calc([f"nlist + nprobe × N/nlist", f"{num(IVF['nlist'])} + {IVF['nprobe']} × {num(IVF['per_cell'])} = {num(IVF['cost'])}"], size=38).move_to(UP * 1.5)
        full = Rectangle(width=10.0, height=0.5, stroke_width=0, fill_color=COST, fill_opacity=0.9)
        part = Rectangle(width=max(10.0 * IVF["cost"] / IVF["n"], 0.06), height=0.5, stroke_width=0, fill_color=GOOD, fill_opacity=0.95)
        bars = VGroup(full, part).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(DOWN * 0.7)
        ft = tagged(num(IVF["n"]), label("exact_scan"), after=False, size=24, color=GREY_B).next_to(full, UP, buff=0.1).align_to(full, LEFT)
        pt = tagged(num(IVF["cost"]), "IVF", after=False, size=24, color=GREY_B).next_to(part, UP, buff=0.1).align_to(part, LEFT)
        ratio = txt(f"≈ {IVF['saving_rounded']:.0f}×", size=48, weight=BOLD, color=HILITE).move_to(RIGHT * 4.6 + DOWN * 1.9)
        with self.say("4.23") as (tr, t):
            self.cue(tr, t, {"uz": "dagʻal qadam bilan koʻrib chiqishning yigʻindisiga", "en": "the coarse step plus the scan"})
            self.play(FadeIn(s[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "bir ming qoʻshuv sakkiz ming", "en": "nine thousand"})
            self.play(FadeIn(s[1]), FadeIn(part), FadeIn(pt), run_time=0.9)
            self.cue(tr, t, {"uz": "bir million oʻrniga", "en": "instead of a million"})
            self.play(FadeIn(full), FadeIn(ft), run_time=0.8)
            self.cue(tr, t, {"uz": "taxminan bir yuz oʻn marta kam", "en": "About one hundred ten times fewer"})
            self.play(FadeIn(ratio, shift=UP * 0.2), run_time=0.7)
        self.clear_all()

        # 4.24: no memory cost; nprobe is the dial
        g = cells().scale(0.75).move_to(LEFT * 3.4 + DOWN * 0.1)
        dial = flow_row(["nprobe ↑", label("m7l7_recall_up"), label("m7l7_saving_down")], colors=[HILITE, GOOD, RLRED], width=2.0, height=0.8, size=17, buff=0.3)
        dial.move_to(RIGHT * 3.3 + UP * 0.6)
        nomem = chip(label("m7l7_memory_cost_none"), color=GOOD, size=24).move_to(RIGHT * 3.3 + DOWN * 1.6)
        with self.say("4.24") as (tr, t):
            self.play(FadeIn(g), run_time=0.7)
            self.cue(tr, t, {"uz": "hech qanday xarajat yoʻq", "en": "The memory cost is none"})
            self.play(FadeIn(nomem, shift=UP * 0.2), run_time=0.7)
            self.cue(tr, t, {"uz": "javob vaqtini faqat toʻliqlik hisobiga sotib oladi", "en": "buys latency with recall alone"})
            self.play(FadeIn(dial[0][0]), run_time=0.5)
            self.cue(tr, t, {"uz": "en-prob ni oshirish esa", "en": "raising n-probe recovers"})
            self.play(FadeIn(dial[0][1:]), FadeIn(dial[1]), run_time=0.9)
        self.clear_all()

        # 4.25: pause: nprobe 16
        extra = VGroup(tagged(num(IVF["n"]), label("m7l7_vectors"), size=28, value_color=HILITE, value_weight=BOLD),
                       tagged(num(IVF["nlist"]), label("m7l7_cells"), size=28, value_color=HILITE, value_weight=BOLD),
                       tagged(IVF["nprobe_pause"], "nprobe", size=28, value_color=HILITE, value_weight=BOLD)).arrange(RIGHT, buff=0.8)
        card = pause_card(label("m7l7_pause_ivf"), extra)
        with self.say("4.25") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 4.26: the answer: 17,000, about 59 times fewer
        rows = calc([f"{num(IVF['nlist'])} + {IVF['nprobe_pause']} × {num(IVF['per_cell'])} = {num(IVF['cost_pause'])}",
                     f"{num(IVF['n'])} ÷ {num(IVF['cost_pause'])} ≈ {IVF['saving_pause']}"], size=40).move_to(UP * 1.2)
        cmp_ = VGroup(txt(f"nprobe {IVF['nprobe']}", size=30, color=GREY_B), txt(f"{IVF['saving']:.0f}×", size=44, weight=BOLD, color=GOOD), txt("→", size=40),
                      txt(f"nprobe {IVF['nprobe_pause']}", size=30, color=GREY_B), txt(f"{IVF['saving_pause']}×", size=44, weight=BOLD, color=HILITE)).arrange(RIGHT, buff=0.35).move_to(DOWN * 1.2)
        with self.say("4.26") as (tr, t):
            self.cue(tr, t, {"uz": "oʻn yetti ming", "en": "seventeen thousand"})
            self.play(FadeIn(rows[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "taxminan ellik toʻqqiz marta kam", "en": "about fifty-nine times fewer"})
            self.play(FadeIn(rows[1]), run_time=0.8)
            self.cue(tr, t, {"uz": "bir yuz oʻn bir martadan ellik toʻqqiz martaga", "en": "from about one hundred eleven to fifty-nine"})
            self.play(FadeIn(cmp_, lag_ratio=0.2), run_time=1.2)
        self.clear_all()


SCENES = ["S04IVF"]
