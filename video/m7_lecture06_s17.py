"""Module 7, Lecture 6, section 17 (Part 1) — hybrid retrieval: sparse and dense together. Lines 17.90-17.97.
Numbers: LN["paraphrase_scores"] (zero everywhere: section 5), N["dim"] 1,024 (the slide's "thousand-twenty-four-dimensional"). The union / fusion pictures show the idea, not
scores; recording R1/R2 would give the real ones."""
from m7_lecture06_kit import *


def lst(items, color, w=2.4):
    return VGroup(*[Rectangle(width=w, height=0.38, stroke_color=color, stroke_width=2, fill_color=(color if g else BLACK), fill_opacity=(0.5 if g else 0.0)) for g in items]).arrange(DOWN, buff=0.06)


class S17Hybrid(Scene7):
    def construct(self):
        self.section_card(17)
        # 17.90: two methods, different failures
        a = Circle(radius=1.5, color=SPARSE, stroke_width=4).move_to(LEFT * 2.4 + UP * 0.6)
        b = Circle(radius=1.5, color=DENSE, stroke_width=4).move_to(RIGHT * 2.4 + UP * 0.6)
        al = txt(label("m7l6_sparse_fails"), size=24, color=SPARSE).next_to(a, DOWN, buff=0.3)
        bl = txt(label("m7l6_dense_fails"), size=24, color=DENSE).next_to(b, DOWN, buff=0.3)
        with self.say("17.90") as (tr, t):
            self.cue(tr, t, {"uz": "turli narsalarda xato qiladi", "en": "fail at different things"})
            self.play(Create(a), FadeIn(al), Create(b), FadeIn(bl), run_time=1.2)
            self.cue(tr, t, {"uz": "hech biri kam uchramaydi", "en": "neither failure is rare"})
            self.play(Indicate(VGroup(a, b), color=WHITE, scale_factor=1.03), run_time=0.7)
        self.clear_all()

        # 17.91: sparse fails on paraphrase
        q = slip(LN["q_para"], size=26, width=5.2, color=GREY_B).move_to(UP * 1.8)
        zeros = bars([(sid(i), LN["paraphrase_scores"][i], GREY_B) for i in LN["ids"]], vmax=1.0, width=7.0, height=1.4).move_to(DOWN * 0.7)
        tag = txt(label("m7l6_sparse_fails"), size=26, color=SPARSE).move_to(DOWN * 2.5)
        with self.say("17.91") as (tr, t):
            self.cue(tr, t, {"uz": "Siyrak usul boshqacha ifodada xato qiladi", "en": "Sparse fails on paraphrase"})
            self.play(FadeIn(q), FadeIn(tag), run_time=0.7)
            self.cue(tr, t, {"uz": "har bir moddada nol ball olgan edi", "en": "scored zero on every article"})
            self.play(FadeIn(zeros), run_time=0.8)
            self.cue(tr, t, {"uz": "qonun matnini tuzuvchining soʻzlari", "en": "the drafter's words"})
            self.play(Indicate(q, color=RLRED), run_time=0.6)
        self.clear_all()

        # 17.92: dense fails on exact tokens
        tokn = VGroup(txt(sid(TARGET), size=40, weight=BOLD, color=HILITE)).move_to(UP * 1.5)
        blob = Circle(radius=0.9, stroke_width=0, fill_color=DENSE, fill_opacity=0.55).move_to(DOWN * 0.8)
        dd = tagged(tok(N["dim"]), label("m7l6_dimensional_average"), size=24, color=GREY_B, value_color=DENSE).next_to(blob, DOWN, buff=0.3)
        ars = VGroup(*[arrow(x.get_bottom(), blob.get_top() + [dx, 0, 0], color=GREY_B, buff=0.1, sw=3) for x, dx in zip(tokn, (0,))])
        with self.say("17.92") as (tr, t):
            self.cue(tr, t, {"uz": "Zich usul esa aniq tokenlarda xato qiladi", "en": "Dense fails on exact tokens"})
            self.play(FadeIn(tokn), run_time=0.8)
            self.cue(tr, t, {"uz": "aynan shularni saqlab qolishga eng noqobil", "en": "average is worst at preserving"})
            self.play(Create(ars), FadeIn(blob), FadeIn(dd), run_time=1.0)
            self.cue(tr, t, {"uz": "aynan shular eng koʻp uchraydi", "en": "most likely to contain"})
            self.play(Indicate(tokn[0], color=HILITE), run_time=0.6)
        self.clear_all()

        # 17.93: they fail independently: the union has better recall
        l1 = lst([0, 1, 0, 0, 1], SPARSE)
        l2 = lst([1, 0, 0, 1, 0], DENSE)
        un = lst([1, 1, 0, 1, 1], GOOD)
        for g, x in ((l1, -4.6), (l2, -1.6), (un, 3.0)):
            g.move_to([x, 0.2, 0])
        names = VGroup(txt(label("m7l6_sparse"), size=20, color=SPARSE).next_to(l1, UP, buff=0.2), txt(label("m7l6_dense"), size=20, color=DENSE).next_to(l2, UP, buff=0.2), txt(label("m7l6_union"), size=22, color=GOOD).next_to(un, UP, buff=0.2))
        plus = txt("+", size=36).move_to(LEFT * 3.1 + UP * 0.2)
        eqs = txt("=", size=36).move_to(RIGHT * 0.7 + UP * 0.2)
        shape = hypo(VGroup(l1, l2, un, names, plus, eqs), note=True).move_to(UP * 0.0)
        with self.say("17.93") as (tr, t):
            self.cue(tr, t, {"uz": "mustaqil ravishda xato qiladi", "en": "fail independently"})
            self.play(FadeIn(shape[0]), FadeIn(l1), FadeIn(l2), FadeIn(names[:2]), FadeIn(plus), run_time=1.0)
            self.cue(tr, t, {"uz": "eng yuqoridagi key ta natijadan iborat roʻyxatlari birlashmasining", "en": "the union of their top k lists"})
            self.play(FadeIn(un), FadeIn(names[2]), FadeIn(eqs), FadeIn(shape[2]), run_time=0.9)
            self.cue(tr, t, {"uz": "sezilarli darajada yuqori", "en": "better recall than either alone"})
            self.play(Indicate(un, color=GOOD), run_time=0.6)
        self.clear_all()

        # 17.94: the scores live on different scales
        ax1 = VGroup(Line(DOWN * 1.2, UP * 1.2, color=SPARSE, stroke_width=4), txt(NAME["bm25"], size=24, color=SPARSE), txt(label("m7l6_unbounded"), size=22, color=GREY_B)).arrange(DOWN, buff=0.2)
        ax2 = VGroup(Line(DOWN * 1.2, UP * 1.2, color=DENSE, stroke_width=4), txt(label("m7l6_cosine"), size=24, color=DENSE), txt(NAME["scr_cos_range"], size=22, color=GREY_B)).arrange(DOWN, buff=0.2)
        pl = VGroup(txt("+", size=44), cross(0.25)).arrange(RIGHT, buff=0.2)
        VGroup(ax1, pl, ax2).arrange(RIGHT, buff=1.0).move_to(UP * 0.4)
        with self.say("17.94") as (tr, t):
            self.cue(tr, t, {"uz": "Eng oddiy yoʻl ishlamaydi", "en": "does not work"})
            self.play(FadeIn(ax1), run_time=0.7)
            self.cue(tr, t, {"uz": "minus birdan birgacha", "en": "between minus one and one"})
            self.play(FadeIn(ax2), FadeIn(pl), run_time=0.8)
            self.cue(tr, t, {"uz": "har bir soʻrov uchun turlicha belgilaydi", "en": "differently for every query"})
            self.play(Indicate(pl, color=RLRED, scale_factor=1.2), run_time=0.6)
        self.clear_all()

        # 17.95: fuse ranks, not scores
        r1 = lst([1, 0, 0], SPARSE, w=1.6)
        r2 = lst([0, 1, 0], DENSE, w=1.6)
        fused = lst([1, 1, 0], GOOD, w=1.6)
        for g, x in ((r1, -4.6), (r2, -1.8), (fused, 3.6)):
            g.move_to([x, 0.3, 0])
        pos = node(NAME["rrf"], color=HILITE, width=3.2, height=0.9, size=22).move_to(RIGHT * 0.9 + UP * 0.3)
        ars = VGroup(arrow(r1.get_right(), pos.get_left()), arrow(r2.get_right(), pos.get_left()), arrow(pos.get_right(), fused.get_left()))
        with self.say("17.95") as (tr, t):
            self.cue(tr, t, {"uz": "ballarni emas, oʻrinlarni birlashtiramiz", "en": "fuse ranks, not scores"})
            self.play(FadeIn(r1), FadeIn(r2), run_time=0.7)
            self.cue(tr, t, {"uz": "hujjat har bir roʻyxatda egallagan oʻrindan", "en": "only the position"})
            self.play(FadeIn(pos), Create(ars[:2]), run_time=0.8)
            self.cue(tr, t, {"uz": "eskirib qoladigan hech narsa ham yoʻq", "en": "nothing to go stale"})
            self.play(FadeIn(fused), Create(ars[2]), run_time=0.9)
        self.clear_all()

        # 17.96: or score then rerank the union
        un = lst([1, 1, 0, 1, 1], GOOD, w=1.8).move_to(LEFT * 4.2 + UP * 0.3)
        ce = node(label("cross_encoder"), color=DENSE, width=3.0, height=0.9, size=24).move_to(LEFT * 0.2 + UP * 0.3)
        out = lst([1, 1, 1, 1, 1], GOLD, w=1.8).move_to(RIGHT * 4.0 + UP * 0.3)
        few = txt(label("m7l6_top_few_dozen"), size=22, color=GREY_B).next_to(un, DOWN, buff=0.3)
        ars = VGroup(arrow(un.get_right(), ce.get_left()), arrow(ce.get_right(), out.get_left()))
        with self.say("17.96") as (tr, t):
            self.cue(tr, t, {"uz": "avval ball qoʻyib, keyin qayta saralaymiz", "en": "score, then rerank"})
            self.play(FadeIn(un), FadeIn(ce), Create(ars[0]), run_time=0.9)
            self.cue(tr, t, {"uz": "saralashdan oʻtganlarni", "en": "order the survivors"})
            self.play(FadeIn(out), Create(ars[1]), run_time=0.8)
            self.cue(tr, t, {"uz": "bor-yoʻgʻi bir necha oʻnta", "en": "only a few dozen"})
            self.play(FadeIn(few), run_time=0.6)
        self.clear_all()

        # 17.97: BGE-M3: dense and sparse from one encoder
        enc = node(label("encoder"), color=HILITE, width=2.4, height=0.9, size=26).move_to(LEFT * 3.2 + UP * 0.2)
        d = chip(label("m7l6_dense_vec"), color=DENSE, size=24).move_to(RIGHT * 2.6 + UP * 1.0)
        s = chip(label("m7l6_sparse_weights"), color=SPARSE, size=24).move_to(RIGHT * 2.6 + DOWN * 0.6)
        ars = VGroup(arrow(enc.get_right(), d.get_left(), buff=0.1), arrow(enc.get_right(), s.get_left(), buff=0.1))
        bg = txt(NAME["bge"], size=26, weight=BOLD, color=HILITE).next_to(enc, UP, buff=0.3)
        with self.say("17.97") as (tr, t):
            self.cue(tr, t, {"uz": "bitta enkoderdan keladi", "en": "from the same encoder"})
            self.play(FadeIn(enc), FadeIn(bg), Create(ars), FadeIn(d), FadeIn(s), run_time=1.2)
            self.cue(tr, t, {"uz": "bir-biriga yopishtirib qoʻyilmagan", "en": "bolted together"})
            self.play(Indicate(VGroup(d, s), color=HILITE), run_time=0.7)
        self.clear_all()


SCENES = ["S17Hybrid"]
