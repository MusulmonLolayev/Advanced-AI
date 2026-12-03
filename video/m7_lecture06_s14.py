"""Module 7, Lecture 6, section 14 (Part 1) — why MTEB cannot answer your question. Lines 14.71-14.75.
Numbers: N["languages_bge"] 100 ("over a hundred languages", the slide), N["k_values"] [5, 50] (recall@5, recall@50: the slides' two columns). The recall table does not
exist: recording R2 (lines 14.74-14.75); it is drawn empty."""
from m7_lecture06_kit import *


def empty_table():
    """The recall table the capstone has to produce: one row per configuration, recall@5 and recall@50 columns (N["k_values"]), every cell empty."""
    rows = VGroup(VGroup(txt(" ", size=20), *[txt(f"{NAME['scr_recall']}{k}", size=22, color=GREY_A) for k in N["k_values"]]))
    for c in (NAME["bm25"], label("model_a"), label("model_b"), label("m7l6_hybrid")):
        rows.add(VGroup(txt(c, size=22, color=WHITE), *[txt("…", size=24, color=GREY_B) for _ in N["k_values"]]))
    for ri, r in enumerate(rows):
        for i, cell in enumerate(r):
            cell.move_to([(-2.6, 1.0, 3.6)[i], 1.5 - 0.6 * ri, 0])
    return VGroup(SurroundingRectangle(rows, buff=0.25, color=GREY_B, stroke_width=2), rows)


class S14Gaps(Scene7):
    def construct(self):
        self.section_card(14)
        # 14.71: our corpus is not in the benchmark
        bench = Circle(radius=1.9, color=GREY_B, stroke_width=3).move_to(LEFT * 2.2 + UP * 0.1)
        dots = VGroup(*[Dot(bench.get_center() + [dx, dy, 0], radius=0.07, color=GREY_B) for dx, dy in ((-0.8, 0.5), (0.4, 0.9), (0.7, -0.3), (-0.3, -0.8), (-0.9, -0.4), (0.1, 0.1))])
        ours = VGroup(Dot(radius=0.12, color=HILITE), txt(label("m7l6_our_corpus"), size=24, color=HILITE)).arrange(RIGHT, buff=0.2).move_to(RIGHT * 3.6 + UP * 0.1)
        with self.say("14.71") as (tr, t):
            self.cue(tr, t, {"uz": "oʻz ichiga olgan berilganlar toʻplamlarini oʻlchaydi", "en": "measures the datasets it contains"})
            self.play(Create(bench), FadeIn(dots), run_time=1.0)
            self.cue(tr, t, {"uz": "bizning korpusimiz esa ular orasida yoʻq", "en": "ours is not one of them"})
            self.play(FadeIn(ours), run_time=0.7)
        self.clear_all()

        # 14.72: the domain gap
        chips = article_card(TARGET, chars=420, width=10.0, size=22).move_to(DOWN * 0.3)          # legal drafting as it is: a real provision of the corpus
        hd = txt(label("m7l6_domain_gap"), size=34, weight=BOLD, color=SPARSE).to_edge(UP, buff=SAFE + 0.5)
        with self.say("14.72") as (tr, t):
            self.cue(tr, t, {"uz": "soha tafovuti", "en": "the domain gap"})
            self.play(FadeIn(hd), run_time=0.5)
            self.cue(tr, t, {"uz": "qolipga tushgan iboralar", "en": "fixed phrasing"})
            self.play(FadeIn(chips), run_time=1.5)
            self.cue(tr, t, {"uz": "bu yerda esa atama", "en": "technical here"})
            self.play(Indicate(chips, color=HILITE, scale_factor=1.02), run_time=0.6)
        self.clear_all()

        # 14.73: the language gap: over a hundred languages; Uzbek unevaluated
        hd = txt(label("m7l6_language_gap"), size=34, weight=BOLD, color=DENSE).to_edge(UP, buff=SAFE + 0.5)
        langs = tagged(f"{N['languages_bge']}+", label("m7l6_languages"), size=40, value_color=HILITE, value_weight=BOLD).move_to(LEFT * 3.0 + UP * 0.2)
        uz = VGroup(chip(label("m7l6_uzbek"), color=RLRED, size=30), txt("?", size=60, weight=BOLD, color=HILITE)).arrange(RIGHT, buff=0.4).move_to(RIGHT * 3.2 + UP * 0.6)
        nb = fit(txt(label("m7l6_no_benchmark"), size=24, color=GREY_B), 6.2).next_to(uz, DOWN, buff=0.4)   # Uzbek is wider than the right half; English is narrower, unchanged
        with self.say("14.73") as (tr, t):
            self.play(FadeIn(hd), run_time=0.4)
            self.cue(tr, t, {"uz": "yuzdan ortiq tilni", "en": "over a hundred languages"})
            self.play(FadeIn(langs), run_time=0.8)
            self.cue(tr, t, {"uz": "oʻzbek tili uchun yaxshimi yoki yoʻqmi", "en": "good for Uzbek"})
            self.play(FadeIn(uz), run_time=0.7)
            self.cue(tr, t, {"uz": "oʻzbek tiliga xos qidirib topish benchmarki mavjud emas", "en": "no Uzbek-specific retrieval benchmark"})
            self.play(FadeIn(nb), run_time=0.6)
        self.clear_all()

        # 14.74: so we measure it: the recall table nobody has published (empty: recording R2)
        tb = empty_table().move_to(UP * 0.1)
        with self.say("14.74") as (tr, t):
            self.cue(tr, t, {"uz": "ikki yoki uchta embedding modeli uchun key dagi toʻliqlikni", "en": "recall at k for two or three embedding models"})
            self.play(FadeIn(tb), run_time=1.0)
            self.cue(tr, t, {"uz": "hali hech kim chop etmagan sonni", "en": "a number nobody has published"})
            self.play(Indicate(tb[1], color=HILITE, scale_factor=1.02), run_time=0.8)
            self.cue(tr, t, {"uz": "bitta bosqichning ishi", "en": "a sprint's work"})
            self.play(FadeIn(rec(2)), run_time=0.5)
        self.clear_all()

        # 14.75: the table does not exist yet; we will not invent it
        tb = empty_table().move_to(UP * 0.1)
        with self.say("14.75") as (tr, t):
            self.cue(tr, t, {"uz": "hali mavjud emas", "en": "does not exist yet"})
            self.play(FadeIn(tb), FadeIn(rec(2)), run_time=0.8)
            self.cue(tr, t, {"uz": "biz uni oʻylab topmaymiz", "en": "we will not make one up"})
            self.play(Indicate(tb[1], color=HILITE, scale_factor=1.02), run_time=0.6)
        self.clear_all()


SCENES = ["S14Gaps"]
