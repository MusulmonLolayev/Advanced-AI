"""Module 7, Lecture 5, section 8 (Part 0) — why legal text suits hierarchical chunking (slide "Why Legal Text Suits Hierarchical Chunking").
Lines 8.49-8.54. Numbers: D["articles"], D["paragraphs"] (the corpus's paragraphs: 3,006 / 524), D["fields"] and the answering provision's own
record (ARTICLES[ANSWER]); asserted in test_l05.py."""
from m7_lecture05_kit import *


class S08Structure(Scene7):
    def construct(self):
        self.section_card(8)
        rec_ = ARTICLES[ANSWER]
        # 8.49: structure is guessed in most corpora, handed to us in legislation
        blob = VGroup(*[Rectangle(width=2.6 - 0.2 * (i % 3), height=0.14, stroke_width=0, fill_color=GREY_D, fill_opacity=0.9) for i in range(9)]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        fields = VGroup(*[mono(k, size=20, color=GOOD) for k in D["fields"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        fr = SurroundingRectangle(fields, buff=0.2, color=GOOD, corner_radius=0.08)
        VGroup(blob, VGroup(fr, fields)).arrange(RIGHT, buff=2.5).move_to(UP * 0.3)
        with self.say("8.49") as (tr, t):
            self.cue(tr, t, {"en": "make us guess at the structure", "uz": "tuzilmani taxmin qilishga majbur boʻlamiz"})
            self.play(FadeIn(blob), run_time=0.8)
            self.cue(tr, t, {"en": "as fields rather than as formatting", "uz": "alohida maydonlar sifatida beradi"})
            self.play(FadeIn(fr), FadeIn(fields), run_time=0.9)
        self.clear_all()

        # 8.50: one real record, and the three levels
        rows = VGroup()
        for k in D["fields"]:
            v = str(rec_[k]).replace("\n", " ")
            rows.add(VGroup(mono(k, size=16, color=GOOD), mono(short(v, 46), size=16, color=WHITE)).arrange(RIGHT, buff=0.3, aligned_edge=UP))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(LEFT * 2.8 + UP * 0.2)
        frame = SurroundingRectangle(rows, buff=0.25, color=SOFT, corner_radius=0.08)
        lvl = VGroup(*[chip(label(k), color=c, size=22) for k, c in (("m7l5_grandparent", GREY_B), ("m7l5_parent", SOFT), ("m7l5_child", GOOD))]).arrange(DOWN, buff=0.5).move_to(RIGHT * 4.6 + UP * 0.2)
        with self.say("8.50") as (tr, t):
            self.play(FadeIn(frame), FadeIn(rows), run_time=1.0)
            self.cue(tr, t, {"en": "needs no model and no heuristic", "uz": "na model, na evristika kerak"})
            self.play(FadeIn(lvl, lag_ratio=0.3), run_time=0.9)
        self.clear_all()

        # 8.51: the counts: the articles fan out into paragraphs
        a = tagged(D["articles"], label("m7_articles"), size=34, value_color=HILITE, value_weight=BOLD).move_to(LEFT * 3.8 + UP * 0.5)
        p = tagged(tok(D["paragraphs"]), label("m7l5_paragraphs"), size=34, value_color=HILITE, value_weight=BOLD).move_to(RIGHT * 3.0 + UP * 0.5)
        arr = Arrow(a.get_right(), p.get_left(), buff=0.3, color=GREY_B)
        small = dots(min(D["paragraphs"], 400), per_row=40).scale(0.7).move_to(DOWN * 1.5)
        with self.say("8.51") as (tr, t):
            self.cue(tr, t, {"en": "paragraphs are countable", "uz": "qismlarni sanash mumkin"})
            self.play(FadeIn(a), run_time=0.5)
            self.cue(tr, t, {"en": "hold", "uz": "uch ming oltita qism bor"})
            self.play(FadeIn(arr), FadeIn(p), FadeIn(small), run_time=1.0)
        self.clear_all()

        # 8.52: the heading carries the scope
        heading, paras = answer_doc()
        bare = mono(SP["hours"], size=26, color=GREY_B).move_to(DOWN * 0.8)
        head_t = mono(short(ARTICLES[ANSWER]["title"], 60), size=22, color=HILITE).move_to(UP * 0.5)
        q = slip(label("m7l5_scr_query"), size=24, width=6.0).move_to(UP * 2.0)
        with self.say("8.52") as (tr, t):
            self.cue(tr, t, {"en": "means nothing alone", "uz": "yakka oʻzi hech narsani anglatmaydi"})
            self.play(FadeIn(bare), run_time=0.6)
            self.cue(tr, t, {"en": "Placed after the heading", "uz": "degan sarlavhadan keyin qoʻysak"})
            self.play(FadeIn(head_t), run_time=0.7)
            self.cue(tr, t, {"en": "retrievable by a query", "uz": "soʻrov bilan ham topish mumkin boʻladi"})
            self.play(FadeIn(q), Indicate(head_t, color=GOOD), run_time=0.8)
        self.clear_all()

        # 8.53: it fails where there are no reliable headings
        blk = VGroup(*[Rectangle(width=4.0, height=0.14, stroke_width=0, fill_color=GREY_D) for _ in range(8)]).arrange(DOWN, buff=0.1).move_to(LEFT * 3.5)
        qm = VGroup(*[txt("?", size=24, color=RLRED).next_to(blk, RIGHT, buff=0.3).set_y(blk[i].get_center()[1]) for i in range(0, 8, 3)])
        mdl = node(label("model"), color=SOFT, width=2.6, height=1.0, size=26).move_to(RIGHT * 3.2)
        with self.say("8.53") as (tr, t):
            self.cue(tr, t, {"en": "no reliable headings", "uz": "Ishonchli sarlavhalari boʻlmagan matnda"})
            self.play(FadeIn(blk), FadeIn(qm), run_time=0.8)
            self.cue(tr, t, {"en": "needs a model to infer the levels", "uz": "modelga muhtoj boʻladi"})
            self.play(FadeIn(mdl), run_time=0.8)
        self.clear_all()

        # 8.54: what we store, and what reaches the model
        stored = VGroup(*[chip(label(k), color=c, size=22) for k, c in (("m7l5_parent", SOFT), ("m7l5_child", GOOD))]).arrange(DOWN, buff=0.3).move_to(LEFT * 4.0)
        pr = prompt_strip([("[id]", GOOD), (label("m7l5_chunk"), GOOD), (label("m7_question"), HILITE)], width=6.0).move_to(RIGHT * 2.8)
        arr = Arrow(stored.get_right(), pr.get_left(), buff=0.3, color=GREY_B)
        with self.say("8.54") as (tr, t):
            self.cue(tr, t, {"en": "what to store", "uz": "nimani saqlashni bilamiz"})
            self.play(FadeIn(stored), run_time=0.6)
            self.cue(tr, t, {"en": "reaches the model", "uz": "modelga nima yetib boradi"})
            self.play(FadeIn(arr), FadeIn(pr), run_time=0.8)
        self.clear_all()


SCENES = ["S08Structure"]
