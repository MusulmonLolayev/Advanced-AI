"""Module 7, Lecture 6, section 13 (Part 1) — how to read MTEB. Lines 13.66-13.70.
Numbers: N["mteb_families"] 8, N["seq_limit"] 512, N["dim_factor"] 4, N["years"]["mteb"] 2022 (the slide's wording; test_l06.py). The bars of 13.67 and 13.70 show shapes only."""
from m7_lecture06_kit import *

FAMS = ("retrieval",)                      # the one family named on screen; the others are left as "…"


def board(lit=None, width=11.6):
    """The leaderboard: one column per task family (only the retrieval column is named)."""
    cols = VGroup()
    for i in range(N["mteb_families"]):
        name = label(FAMS[i]) if i < len(FAMS) else "…"
        c = VGroup(Rectangle(width=1.35, height=2.6, stroke_color=GREY_B, stroke_width=2), txt(name, size=17, color=GREY_A))
        c[1].scale_to_fit_width(min(c[1].width, 1.25)).move_to(c[0].get_top() + DOWN * 0.3)
        cols.add(c)
    cols.arrange(RIGHT, buff=0.1)
    return fit(cols, width)


class S13Mteb(Scene7):
    def construct(self):
        self.section_card(13)
        # 13.66: eight task families, many datasets
        b = board().move_to(UP * 0.2)
        fam = tagged(N["mteb_families"], label("m7l6_task_families"), size=28, value_color=HILITE, value_weight=BOLD).move_to(DOWN * 2.0)
        ref = txt(label("m7l6_ref_muennighoff"), size=20, color=GREY_B).move_to(UP * 2.8)
        with self.say("13.66") as (tr, t):
            self.cue(tr, t, {"uz": "katta hajmli matn embeddinglari benchmarki", "en": "Massive Text Embedding Benchmark"})
            self.play(FadeIn(ref), run_time=0.5)
            self.cue(tr, t, {"uz": "sakkizta vazifalar oilasini", "en": "eight task families"})
            self.play(FadeIn(b), FadeIn(fam), run_time=1.0)
            self.cue(tr, t, {"uz": "oʻnlab berilganlar toʻplamlari", "en": "dozens of datasets"})
            self.play(Indicate(b, color=HILITE, scale_factor=1.02), run_time=0.7)
        self.clear_all()

        # 13.67: one average hides a weak retrieval column (shape only)
        mk = lambda h1, h2, col: VGroup(Rectangle(width=0.7, height=h1, stroke_width=0, fill_color=col, fill_opacity=0.9), Rectangle(width=0.7, height=h2, stroke_width=0, fill_color=GREY_B, fill_opacity=0.9)).arrange(RIGHT, buff=0.15, aligned_edge=DOWN)
        m1, m2 = mk(2.2, 1.2, GOOD), mk(0.8, 2.6, RLRED)
        grp = VGroup(VGroup(m1, txt(label("model_a"), size=22, color=GREY_A)).arrange(DOWN, buff=0.2),
                     VGroup(m2, txt(label("model_b"), size=22, color=GREY_A)).arrange(DOWN, buff=0.2)).arrange(RIGHT, buff=2.0, aligned_edge=DOWN)
        avg = Line(grp.get_left() + DOWN * 0.6, grp.get_right() + DOWN * 0.6, color=GREY_B, stroke_width=2)
        shape = hypo(VGroup(grp, avg), note=True).move_to(UP * 0.1)
        with self.say("13.67") as (tr, t):
            self.cue(tr, t, {"uz": "Bu jadval nega kerak", "en": "Why does it exist"})
            self.play(FadeIn(shape[0]), FadeIn(grp[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "oʻrtamiyona natija koʻrsatishi", "en": "mediocre at retrieval"})
            self.play(FadeIn(grp[1]), FadeIn(shape[2]), run_time=0.8)
            self.cue(tr, t, {"uz": "yagona oʻrtacha qiymat esa buni yashirib qoʻyadi", "en": "a single average hides that"})
            self.play(FadeIn(avg), run_time=0.6)
        self.clear_all()

        # 13.68: read the retrieval column
        b = board().move_to(UP * 0.2)
        hl = SurroundingRectangle(b[0], buff=0.05, color=HILITE, stroke_width=4)
        with self.say("13.68") as (tr, t):
            self.play(FadeIn(b), run_time=0.6)
            self.cue(tr, t, {"uz": "qidirib topish ustunini oʻqiymiz", "en": "retrieval column, not the average"})
            self.play(Create(hl), run_time=0.6)
            self.cue(tr, t, {"uz": "boshqalarning muammosi", "en": "someone else's problem"})
            self.play(*[anim for c in b[1:] for anim in (c[0].animate.set_stroke(opacity=0.3), c[1].animate.set_opacity(0.3))], run_time=0.8)
        self.clear_all()

        # 13.69: the sequence limit: an article cut at 512 tokens
        art = Rectangle(width=9.0, height=0.7, stroke_color=GREY_B, stroke_width=3).move_to(UP * 0.4)
        kept = Rectangle(width=4.5, height=0.7, stroke_width=0, fill_color=GOOD, fill_opacity=0.85).align_to(art, LEFT).align_to(art, UP)
        lost = Rectangle(width=4.5, height=0.7, stroke_width=0, fill_color=RLRED, fill_opacity=0.5).align_to(art, RIGHT).align_to(art, UP)
        cut = DashedLine(art.get_top() + UP * 0.3, art.get_bottom() + DOWN * 0.3, color=WHITE).move_to(art.get_center() + ORIGIN)
        lim = tagged(N["seq_limit"], label("tokens"), size=28, value_color=HILITE, value_weight=BOLD).next_to(cut, UP, buff=0.15)
        names = VGroup(tick(0.12).next_to(kept, DOWN, buff=0.25), cross(0.12).next_to(lost, DOWN, buff=0.25))
        with self.say("13.69") as (tr, t):
            self.cue(tr, t, {"uz": "Ketma-ketlik uzunligi chegarasini", "en": "the sequence limit"})
            self.play(FadeIn(art), run_time=0.5)
            self.cue(tr, t, {"uz": "uzun moddalarni jimgina ikkiga boʻlib qoʻyadi", "en": "cuts long articles in half"})
            self.play(FadeIn(kept), FadeIn(lost), Create(cut), FadeIn(lim), run_time=1.0)
            self.cue(tr, t, {"uz": "savolga javob beradigan yarmi boʻlmasligi mumkin", "en": "may not be the half that answers"})
            self.play(FadeIn(names), run_time=0.7)
        self.clear_all()

        # 13.70: the cost of a point: four times the dimension, four times the index memory
        one = Rectangle(width=1.6, height=0.9, stroke_width=0, fill_color=GREY_B, fill_opacity=0.85)
        four = Rectangle(width=1.6, height=0.9 * N["dim_factor"], stroke_width=0, fill_color=RLRED, fill_opacity=0.85)
        grp = VGroup(VGroup(one, txt(label("model_a"), size=22, color=GREY_A)).arrange(DOWN, buff=0.2), VGroup(four, txt(label("model_b"), size=22, color=GREY_A)).arrange(DOWN, buff=0.2)).arrange(RIGHT, buff=2.0, aligned_edge=DOWN).move_to(LEFT * 2.0 + DOWN * 0.1)
        fx = txt(f"× {N['dim_factor']}", size=48, weight=BOLD, color=HILITE).move_to(RIGHT * 2.6 + UP * 0.6)
        mem = VGroup()
        with self.say("13.70") as (tr, t):
            self.cue(tr, t, {"uz": "Bir ballning narxini", "en": "the cost of a point"})
            self.play(FadeIn(grp[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "oʻlchami toʻrt baravar katta model", "en": "four times the dimension"})
            self.play(FadeIn(grp[1]), FadeIn(fx), run_time=0.9)
            self.cue(tr, t, {"uz": "buni aniq son bilan hisoblaymiz", "en": "puts a number on that"})
            self.play(Indicate(fx, color=HILITE), run_time=0.6)
        self.clear_all()


SCENES = ["S13Mteb"]
