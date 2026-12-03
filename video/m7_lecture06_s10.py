"""Module 7, Lecture 6, section 10 (Part 0) — why contrastive training works: in-batch negatives. Lines 10.48-10.54.
Numbers: N["batch"] 64, N["passes_batch"] 128, N["negatives"] 63; the pause N["batch_pause"] 128 -> N["passes_batch_pause"] 256, N["negatives_pause"] 127 (test_l06.py)."""
from m7_lecture06_kit import *
import random


def scatter(seed=3, n=14):
    rnd = random.Random(seed)
    return VGroup(*[Dot([rnd.uniform(-5.5, 5.5), rnd.uniform(-1.6, 1.6), 0], radius=0.06, color=GREY_D) for _ in range(n)])


class S10Contrastive(Scene7):
    def construct(self):
        self.section_card(10)
        # 10.48: untrained: a question and its article have no reason to be near
        pts = scatter()
        q = Dot(LEFT * 4.0 + UP * 0.9, radius=0.12, color=GOOD)
        a = Dot(RIGHT * 4.2 + DOWN * 0.8, radius=0.12, color=GOLD)
        ql = txt(label("m7_question"), size=22, color=GOOD).next_to(q, UP, buff=0.12)
        al = txt(label("m7l6_article"), size=22, color=GOLD).next_to(a, DOWN, buff=0.12)
        link = DashedLine(q.get_center(), a.get_center(), color=GREY_B)
        qm = txt("?", size=56, weight=BOLD, color=HILITE).move_to(link.get_center() + UP * 0.5)
        with self.say("10.48") as (tr, t):
            self.cue(tr, t, {"uz": "Oʻqitilmagan enkoderda", "en": "An untrained encoder"})
            self.play(FadeIn(pts), run_time=0.7)
            self.cue(tr, t, {"uz": "hech qanday sabab yoʻq", "en": "no reason to put a question near"})
            self.play(FadeIn(q), FadeIn(a), FadeIn(ql), FadeIn(al), Create(link), FadeIn(qm), run_time=1.2)
            self.cue(tr, t, {"uz": "modelga oʻrgatish kerak", "en": "has to be taught"})
            self.play(Indicate(qm, color=HILITE), run_time=0.6)
        self.clear_all()

        # 10.49: pull pairs together, push everything else apart
        pairs = VGroup(*[VGroup(Dot(color=GOOD, radius=0.1), Dot(color=GOLD, radius=0.1)) for _ in range(3)])
        for i, p in enumerate(pairs):
            p[0].move_to([-5.0 + 3.6 * i, 1.0 - 1.0 * (i % 2), 0])
            p[1].move_to([-3.4 + 3.6 * i, -0.6 - 0.5 * (i % 2), 0])
        pulls = VGroup(*[Arrow(p[0].get_center(), p[1].get_center(), buff=0.15, color=GOOD, stroke_width=4) for p in pairs])
        with self.say("10.49") as (tr, t):
            self.cue(tr, t, {"uz": "juftliklar, yaʼni savol va unga javob beradigan modda", "en": "a question and the article that answers it"})
            self.play(FadeIn(pairs), run_time=0.8)
            self.cue(tr, t, {"uz": "bir-biriga yaqinlashtiramiz", "en": "pull each pair together"})
            self.play(Create(pulls), run_time=1.0)
            self.cue(tr, t, {"uz": "moslik darajalari ham", "en": "No relevance grades"})
            self.play(Indicate(pulls, color=GOOD), run_time=0.6)
        self.clear_all()

        # 10.50: a batch: the grid of scores; the diagonal is the right answer; each question has 63 negatives
        n = 12
        grid = VGroup(*[Square(0.27, stroke_color=GREY_D, stroke_width=1, fill_color=(GOLD if i == j else GREY_D), fill_opacity=(0.95 if i == j else 0.25)) for i in range(n) for j in range(n)]).arrange_in_grid(rows=n, cols=n, buff=0.0)
        grid.move_to(LEFT * 3.2 + UP * 0.1)
        row = SurroundingRectangle(VGroup(*grid[5 * n:6 * n]), buff=0.0, color=HILITE, stroke_width=4)
        cap = tagged(N["batch"], label("m7l6_pairs"), size=28, value_color=HILITE, value_weight=BOLD)
        neg = tagged(N["negatives"], label("m7l6_negatives_each"), size=28, value_color=RLRED, value_weight=BOLD)
        txts = VGroup(cap, neg).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(RIGHT * 3.6 + UP * 0.3)
        with self.say("10.50") as (tr, t):
            self.cue(tr, t, {"uz": "Paket ichidagi manfiy misollar", "en": "In-batch negatives"})
            self.play(FadeIn(grid), FadeIn(cap), run_time=1.0)
            self.cue(tr, t, {"uz": "oltmish uchta boshqa modda", "en": "sixty-three others"})
            self.play(Create(row), FadeIn(neg), run_time=0.9)
            self.cue(tr, t, {"uz": "toʻgʻri modda yutishi kerak", "en": "the correct one must win"})
            self.play(Indicate(row, color=GOLD, scale_factor=1.03), run_time=0.7)
        self.clear_all()

        # 10.51: the cost: 128 passes, 64 problems of 64 candidates
        rows = calc([f"{N['batch']} × 2 = {N['passes_batch']}", f"{N['batch']} × {N['batch']}"], size=34).move_to(LEFT * 3.4 + UP * 0.2)
        names = VGroup(txt(label("m7l6_encoder_passes"), size=24, color=GREY_B), txt(label("m7l6_problems_candidates"), size=24, color=GREY_B))
        for nm, r in zip(names, rows):
            nm.next_to(r, RIGHT, buff=0.6)
        with self.say("10.51") as (tr, t):
            self.cue(tr, t, {"uz": "bir yuz yigirma sakkiz marta oʻtkazishni", "en": "one hundred twenty-eight encoder passes"})
            self.play(FadeIn(rows[0]), FadeIn(names[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "oltmish toʻrtta tasniflash masalasi", "en": "sixty-four classification problems"})
            self.play(FadeIn(rows[1]), FadeIn(names[1]), run_time=0.8)
        self.clear_all()

        # 10.52: bigger batches: more negatives at no extra encoding cost per pair
        small = Square(1.4, color=GREY_B, stroke_width=3)
        big = Square(2.6, color=GOOD, stroke_width=3)
        VGroup(small, big).arrange(RIGHT, buff=1.4).move_to(LEFT * 2.0 + UP * 0.2)
        arr = arrow(small.get_right(), big.get_left())
        with self.say("10.52") as (tr, t):
            self.cue(tr, t, {"uz": "kattaroq paket yaxshiroq oʻqitish demakdir", "en": "Bigger batches are better training"})
            self.play(FadeIn(small), GrowArrow(arr), FadeIn(big), run_time=1.0)
            self.cue(tr, t, {"uz": "kodlash xarajati esa oshmaydi", "en": "no extra encoding cost"})
            self.play(Indicate(big, color=GOOD), run_time=0.7)
        self.clear_all()

        # 10.53: pause
        card = pause_card(label("m7l6_pause_batch"), tagged(N["batch_pause"], label("m7l6_pairs"), size=34, value_color=HILITE, value_weight=BOLD))
        with self.say("10.53") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 10.54: the answer
        rows = calc([f"{N['batch_pause']} × 2 = {N['passes_batch_pause']}", f"{N['batch_pause']} − 1 = {N['negatives_pause']}"], size=36).move_to(LEFT * 3.2 + UP * 0.4)
        names = VGroup(txt(label("m7l6_encoder_passes"), size=24, color=GREY_B), txt(label("m7l6_negatives_each"), size=24, color=GREY_B))
        for nm, r in zip(names, rows):
            nm.next_to(r, RIGHT, buff=0.6)
        was = txt(f"{N['passes_batch']} → {N['passes_batch_pause']};  {N['negatives']} → {N['negatives_pause']}", size=28, color=GREY_B).move_to(DOWN * 1.6)
        with self.say("10.54") as (tr, t):
            self.cue(tr, t, {"uz": "Ikki yuz ellik olti marta oʻtkazish", "en": "Two hundred fifty-six passes"})
            self.play(FadeIn(rows[0]), FadeIn(names[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "bir yuz yigirma yettita manfiy misol", "en": "one hundred twenty-seven negatives"})
            self.play(FadeIn(rows[1]), FadeIn(names[1]), run_time=0.8)
            self.cue(tr, t, {"uz": "ikki baravar oshadi", "en": "doubles as well"})
            self.play(FadeIn(was), run_time=0.7)
        self.clear_all()


SCENES = ["S10Contrastive"]
