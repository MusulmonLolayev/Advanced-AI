"""Module 7, Lecture 6, section 7 (Part 0) — why we need a bi-encoder. Lines 7.33-7.37.
Numbers: N["passes_cross"] 7,368 (the capstone corpus, course-map.md; slide "Why Do We Need a Bi-Encoder?"; test_l06.py)."""
from m7_lecture06_kit import *


def twin_towers(y=0.0, x0=-1.0):
    """The slide's bi-encoder picture: query and article each through their own encoder, a dot product at the end."""
    q = node(label("query"), color=GOOD, width=1.9, height=0.7, size=22)
    a = node(label("m7l6_article"), color=GOOD, width=1.9, height=0.7, size=22)
    e1 = node(label("encoder"), color=DENSE, width=1.9, height=0.7, size=22)
    e2 = node(label("encoder"), color=DENSE, width=1.9, height=0.7, size=22)
    dot = node(NAME["scr_dot"], color=SPARSE, width=1.5, height=0.7, size=24)
    col1 = VGroup(q, a).arrange(DOWN, buff=0.45)
    col2 = VGroup(e1, e2).arrange(DOWN, buff=0.45)
    row = VGroup(col1, col2, dot).arrange(RIGHT, buff=1.1).move_to([x0, y, 0])
    arrs = VGroup(arrow(q.get_right(), e1.get_left()), arrow(a.get_right(), e2.get_left()), arrow(e1.get_right(), dot.get_left()), arrow(e2.get_right(), dot.get_left()))
    return VGroup(row, arrs)


def cross_tower(y=0.0, x0=-1.0):
    p = node(NAME["scr_concat"], color=GOOD, width=3.0, height=0.7, size=22)
    e = node(label("encoder"), color=DENSE, width=1.9, height=0.7, size=22)
    s = node(label("m7l6_score"), color=SPARSE, width=1.5, height=0.7, size=22)
    times = txt(NAME["scr_times_n"], size=28, color=LIGHT_RED)
    row = VGroup(p, e, s, times).arrange(RIGHT, buff=0.7).move_to([x0, y, 0])
    return VGroup(row, VGroup(arrow(p.get_right(), e.get_left()), arrow(e.get_right(), s.get_left())))


class S07WhyBi(Scene7):
    def construct(self):
        self.section_card(7)
        # 7.33: a cross-encoder reads the pair together
        ct = cross_tower(y=0.4, x0=-0.6)
        names = VGroup(slip(LN["q_para"], size=22, width=4.4, color=GOOD))
        with self.say("7.33") as (tr, t):
            self.cue(tr, t, {"uz": "soʻrov va moddani modelga birga beramiz", "en": "read the query and the article together"})
            self.play(FadeIn(ct[0][0]), run_time=0.7)
            self.cue(tr, t, {"uz": "kross-enkoder", "en": "cross-encoder"})
            self.play(FadeIn(ct[0][1:3]), FadeIn(ct[1]), run_time=0.9)
        self.clear_all()

        # 7.34: the pair changes with every query: nothing can be precomputed
        qs = VGroup(*[slip(x, size=20, width=3.2, color=GOOD) for x in (LN["q_para"], LN["q_rank"], label("m7_q_week"))]).arrange(DOWN, buff=0.3).move_to(LEFT * 3.6 + UP * 0.2)
        ar = doc_slip(TARGET, width=3.0, size=20).move_to(RIGHT * 0.4 + UP * 0.2)
        boxes = VGroup(*[SurroundingRectangle(q_, buff=0.1, color=RLRED, stroke_width=3) for q_ in qs])
        with self.say("7.34") as (tr, t):
            self.cue(tr, t, {"uz": "modeldan bir marta oʻtkazish", "en": "one forward pass"})
            self.play(FadeIn(ar), FadeIn(qs[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "har bir soʻrov bilan oʻzgaradi", "en": "changes with every query"})
            self.play(FadeIn(qs[1]), FadeIn(qs[2]), Create(boxes), run_time=1.0)
            self.cue(tr, t, {"uz": "hech narsani oldindan hisoblab boʻlmaydi", "en": "nothing can be precomputed"})
            self.play(Indicate(boxes, color=RLRED), run_time=0.7)
        self.clear_all()

        # 7.35: 7,368 passes for one question
        cnt = tagged(tok(N["passes_cross"]), label("m7l6_passes"), size=56, value_color=RLRED, value_weight=BOLD).move_to(UP * 0.8)
        clock = VGroup(Circle(radius=0.6, color=GREY_B, stroke_width=4), Line(ORIGIN, UP * 0.4, color=WHITE, stroke_width=4), Line(ORIGIN, RIGHT * 0.3, color=WHITE, stroke_width=4)).move_to(DOWN * 1.3)
        with self.say("7.35") as (tr, t):
            self.cue(tr, t, {"uz": "Kurs loyihasi korpusi uchun", "en": "For the capstone corpus"})
            self.play(FadeIn(cnt), run_time=0.9)
            self.cue(tr, t, {"uz": "foydalanuvchi esa shu paytda javobni kutib turibdi", "en": "a user is waiting"})
            self.play(FadeIn(clock), run_time=0.8)
        self.clear_all()

        # 7.36: the articles are encoded once, offline; the query is one pass plus dot products
        shelf = VGroup(*[vec(4, color=DENSE, vertical=False) for _ in range(5)]).arrange(DOWN, buff=0.12)
        enc = node(label("encoder"), color=DENSE, width=1.9, height=0.7, size=22)
        arts = doc_slip(TARGET, width=2.4, size=18)
        off = VGroup(arts, enc, shelf).arrange(RIGHT, buff=0.7).move_to(UP * 1.3 + LEFT * 1.4)
        offl = txt(label("m7l6_offline"), size=22, color=GOOD).next_to(off, UP, buff=0.2)
        qq = slip(LN["q_para"], size=18, width=3.0, color=GOOD)
        enc2 = node(label("encoder"), color=DENSE, width=1.9, height=0.7, size=22)
        onl = VGroup(qq, enc2, vec(4, color=SPARSE, vertical=False), tagged("N", label("m7l6_dot_products"), size=22, color=GREY_A, value_color=SPARSE)).arrange(RIGHT, buff=0.5).move_to(DOWN * 1.7 + LEFT * 0.6)
        with self.say("7.36") as (tr, t):
            self.cue(tr, t, {"uz": "bundan ataylab voz kechadi", "en": "gives that up on purpose"})
            self.play(FadeIn(off[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "bir marta, oflayn", "en": "once, offline"})
            self.play(FadeIn(off[1]), FadeIn(off[2]), FadeIn(offl), run_time=1.0)
            self.cue(tr, t, {"uz": "bir talay skalyar koʻpaytmaga", "en": "a pile of dot products"})
            self.play(FadeIn(onl), run_time=1.0)
        self.clear_all()

        # 7.37: the slide's picture: the two designs side by side
        bi = twin_towers(y=1.1, x0=1.2)
        cr = cross_tower(y=-1.9, x0=1.2)
        tb = txt(label("m7l6_bi_encoder"), size=24, weight=BOLD, color=DENSE).next_to(bi, LEFT, buff=0.3)
        tc = txt(label("cross_encoder"), size=24, weight=BOLD, color=DENSE).next_to(cr, LEFT, buff=0.3)
        with self.say("7.37") as (tr, t):
            self.cue(tr, t, {"uz": "yonma-yon", "en": "side by side"})
            self.play(FadeIn(bi), FadeIn(tb), run_time=1.0)
            self.play(FadeIn(cr), FadeIn(tc), run_time=1.0)
            self.cue(tr, t, {"uz": "qolgan hamma narsa", "en": "Everything else in this lecture"})
            self.play(Indicate(cr[0][3], color=RLRED, scale_factor=1.3), run_time=0.7)
        self.clear_all()


SCENES = ["S07WhyBi"]
