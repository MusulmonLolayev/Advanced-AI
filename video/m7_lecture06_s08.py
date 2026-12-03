"""Module 7, Lecture 6, section 8 (Part 0) — embedding, bi-encoder, cosine similarity. Lines 8.38-8.41. No numbers beyond the symbols d, q, a (slide)."""
from m7_lecture06_kit import *
from m7_lecture06_s07 import twin_towers


class S08Definitions(Scene7):
    def construct(self):
        self.section_card(8)
        # 8.38: an embedding: a text becomes a vector of d numbers; near in meaning = near in space
        art = doc_slip(TARGET, width=3.2).move_to(LEFT * 4.6 + UP * 0.6)
        v = vec(7, color=DENSE).move_to(LEFT * 0.6 + UP * 0.6)
        dn = txt(label("numbers"), size=24, color=GREY_B).next_to(v, DOWN, buff=0.2)
        a1 = arrow(art.get_right(), v.get_left())
        pts = VGroup(*[Dot(p, radius=0.07, color=c) for p, c in (([3.6, 1.2, 0], GOLD), ([3.9, 0.8, 0], GOLD), ([5.6, -0.2, 0], GREY_B), ([5.2, 0.5, 0], GREY_B), ([3.5, 0.3, 0], GOLD))])
        mp = VGroup(Rectangle(width=3.0, height=2.4, stroke_color=GREY_B, stroke_width=2).move_to([4.5, 0.6, 0]), pts)
        with self.say("8.38") as (tr, t):
            self.cue(tr, t, {"uz": "uzunligi qatʼiy belgilangan vektor", "en": "a fixed-length vector"})
            self.play(FadeIn(art), GrowArrow(a1), FadeIn(v), FadeIn(dn), run_time=1.2)
            self.cue(tr, t, {"uz": "yaqinlik maʼnodagi yaqinlikni", "en": "nearness in meaning"})
            self.play(FadeIn(mp), run_time=0.9)
            self.cue(tr, t, {"uz": "di ta sondan iborat bitta vektorga", "en": "becomes one vector of d numbers"})
            self.play(Indicate(v, color=HILITE, scale_factor=1.1), run_time=0.7)
        self.clear_all()

        # 8.39: two towers, a dot product
        tw = twin_towers(y=0.3, x0=0.0)
        tags = VGroup(txt(label("query"), size=22, color=GREY_B).next_to(tw[0][0][0], LEFT, buff=0.3),
                      txt(label("m7l6_article"), size=22, color=GREY_B).next_to(tw[0][0][1], LEFT, buff=0.3))
        with self.say("8.39") as (tr, t):
            self.cue(tr, t, {"uz": "ikki marta alohida oʻtkazishdan", "en": "two encoder passes"})
            self.play(FadeIn(tw[0][0]), FadeIn(tw[0][1]), FadeIn(tw[1][:2]), run_time=1.0)
            self.cue(tr, t, {"uz": "bir-birining kirishini hech qachon koʻrmaydi", "en": "never see each other's input"})
            self.play(FadeIn(tw[0][2]), FadeIn(tw[1][2:]), run_time=0.9)
            self.cue(tr, t, {"uz": "bitta enkoder savollarni", "en": "one tower encodes questions"})
            self.play(FadeIn(tags), run_time=0.7)
        self.clear_all()

        # 8.40: cosine: the angle, ignoring length
        o = LEFT * 3.4 + DOWN * 0.8
        q = Arrow(o, o + RIGHT * 2.4 + UP * 0.4, buff=0, color=GOOD, stroke_width=5)
        a = Arrow(o, o + RIGHT * 1.3 + UP * 1.6, buff=0, color=DENSE, stroke_width=5)
        ang = Angle(Line(o, o + RIGHT), Line(o, o + RIGHT * 1.3 + UP * 1.6), radius=0.8, color=HILITE)
        a_long = Arrow(RIGHT * 2.0 + DOWN * 0.8, RIGHT * 2.0 + DOWN * 0.8 + (RIGHT * 1.3 + UP * 1.6) * 1.2, buff=0, color=DENSE, stroke_width=5)
        a_short = Arrow(RIGHT * 4.6 + DOWN * 0.8, RIGHT * 4.6 + DOWN * 0.8 + (RIGHT * 1.3 + UP * 1.6) * 0.6, buff=0, color=DENSE, stroke_width=5)
        formula = txt(NAME["scr_cos"], size=34).move_to(UP * 2.2 + LEFT * 2.6)
        with self.say("8.40") as (tr, t):
            self.cue(tr, t, {"uz": "birlik vektorlarning skalyar koʻpaytmasi", "en": "dot product of unit-length vectors"})
            self.play(FadeIn(formula), GrowArrow(q), GrowArrow(a), Create(ang), run_time=1.2)
            self.cue(tr, t, {"uz": "uzunlikni hisobga olmagan holda", "en": "ignoring length"})
            self.play(GrowArrow(a_long), GrowArrow(a_short), run_time=1.0)
            self.cue(tr, t, {"uz": "faqat uzunligi tufayli", "en": "for being long"})
            self.play(Indicate(a_long, color=HILITE), run_time=0.7)
        self.clear_all()

        # 8.41: normalise once: cosine is the dot product
        circ = Circle(radius=1.6, color=GREY_B, stroke_width=3).move_to(LEFT * 3.2)
        u1 = Arrow(circ.get_center(), circ.get_center() + RIGHT * 1.6 * 0.92 + UP * 1.6 * 0.39, buff=0, color=GOOD, stroke_width=5)
        u2 = Arrow(circ.get_center(), circ.get_center() + RIGHT * 1.6 * 0.5 + UP * 1.6 * 0.87, buff=0, color=DENSE, stroke_width=5)
        eq = txt(NAME["scr_cos_dot"], size=34).move_to(RIGHT * 3.2 + UP * 0.6)
        with self.say("8.41") as (tr, t):
            self.cue(tr, t, {"uz": "vektorlarni bir marta normallashtirsak", "en": "normalise once at index time"})
            self.play(Create(circ), GrowArrow(u1), GrowArrow(u2), run_time=1.0)
            self.cue(tr, t, {"uz": "kosinus skalyar koʻpaytmaning oʻziga aylanadi", "en": "cosine is the dot product"})
            self.play(FadeIn(eq), run_time=0.7)
            self.cue(tr, t, {"uz": "birlik vektorlarni saqlashni", "en": "store unit vectors"})
            self.play(Indicate(circ, color=HILITE), run_time=0.6)
        self.clear_all()


SCENES = ["S08Definitions"]
