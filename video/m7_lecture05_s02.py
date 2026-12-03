"""Module 7, Lecture 5, section 2 (Part 0) — what retrieval-augmented generation is: RAG, chunk, context (the slide's three definitions,
Lewis et al., 2020). Lines 2.8-2.12."""
from m7_lecture05_kit import *


class S02Rag(Scene7):
    def construct(self):
        self.section_card(2)
        # 2.8: RAG: retrieve, then generate conditioned on them
        name = txt(label("m7l5_rag"), size=44, weight=BOLD, color=SOFT).move_to(UP * 2.2)
        if name.width > 12:                                  # the Uzbek form is longer than the screen is wide: shrink it, the English frame stays as it was
            name.scale_to_fit_width(12).move_to(UP * 2.2)
        steps = VGroup(chip(label("retrieve"), color=SOFT, size=30), Arrow(LEFT * 0.4, RIGHT * 0.4, color=GREY_B), chip(label("m7l5_generate"), color=GOOD, size=30)).arrange(RIGHT, buff=0.4).move_to(UP * 0.5)
        with self.say("2.8") as (tr, t):
            self.play(FadeIn(name), run_time=0.6)
            self.cue(tr, t, {"en": "first retrieving passages from a corpus", "uz": "avval korpusdan parchalarni qidirib topadi"})
            self.play(FadeIn(steps[0]), run_time=0.6)
            self.cue(tr, t, {"en": "generating an answer conditioned on them", "uz": "shu parchalarga tayangan holda javob hosil qiladi"})
            self.play(FadeIn(steps[1]), FadeIn(steps[2]), run_time=0.8)
            self.cue(tr, t, {"en": "write a cited sentence", "uz": "havolasi koʻrsatilgan gap yozamiz"})
            self.play(Indicate(steps[2], color=HILITE), run_time=0.6)
        self.clear_all()

        # 2.9: chunk: the unit the corpus is cut into, and the unit retrieval returns
        name = txt(label("m7l5_chunk"), size=44, weight=BOLD, color=SOFT).move_to(UP * 2.2)
        art = Rectangle(width=9.0, height=0.8, stroke_color=GREY_B, stroke_width=3).move_to(UP * 0.4)
        cuts = VGroup(*[Line(art.get_top() + RIGHT * x, art.get_bottom() + RIGHT * x, color=HILITE, stroke_width=3) for x in (-2.7, -0.3, 2.2)])
        lit_ = Rectangle(width=2.4, height=0.8, stroke_width=0, fill_color=GOOD, fill_opacity=0.5).move_to(art.get_center() + RIGHT * 0.9)
        with self.say("2.9") as (tr, t):
            self.play(FadeIn(name), FadeIn(art), run_time=0.7)
            self.cue(tr, t, {"en": "the unit the corpus is cut into", "uz": "korpus ajratiladigan birlik"})
            self.play(Create(cuts), run_time=0.8)
            self.cue(tr, t, {"en": "the unit that retrieval returns", "uz": "qidirib topish aynan shu birlikni qaytaradi"})
            self.play(FadeIn(lit_), run_time=0.6)
            self.cue(tr, t, {"en": "one regulation or section", "uz": "bitta modda yoki uning ichidagi bitta raqamlangan band"})
            self.play(Indicate(lit_, color=HILITE), run_time=0.6)
        self.clear_all()

        # 2.10: context: the retrieved chunks as they appear in the prompt
        name = txt(label("context"), size=44, weight=BOLD, color=SOFT).move_to(UP * 2.2)
        blocks = prompt_strip([(ref(ANSWER), GOOD), (ref(GENERAL), GOOD), (ref(DECOY), GOOD), (label("m7_question"), HILITE)]).move_to(UP * 0.4)
        win = SurroundingRectangle(blocks, buff=0.3, color=GREY_B, stroke_width=3)
        wl = txt(label("context_window"), size=22, color=GREY_B).next_to(win, DOWN, buff=0.15)
        with self.say("2.10") as (tr, t):
            self.play(FadeIn(name), run_time=0.5)
            self.cue(tr, t, {"en": "three provisions pasted above the question", "uz": "savolning ustiga qoʻyilgan uchta modda"})
            self.play(FadeIn(blocks[:3], lag_ratio=0.3), FadeIn(blocks[3]), run_time=1.0)
            self.cue(tr, t, {"en": "the context window of the third lecture", "uz": "uchinchi maʼruzadagi kontekst oynasining oʻzi"})
            self.play(Create(win), FadeIn(wl), run_time=0.7)
        self.clear_all()

        # 2.11: retriever and generator: separate and swappable
        r = node(label("retriever"), color=SOFT, width=3.0, height=1.0, size=28).move_to(LEFT * 3.2 + UP * 0.4)
        g = node(label("m7l5_generator"), color=GOOD, width=3.0, height=1.0, size=28).move_to(RIGHT * 3.2 + UP * 0.4)
        plug = Arrow(r.get_right(), g.get_left(), buff=0.1, color=GREY_B)
        with self.say("2.11") as (tr, t):
            self.cue(tr, t, {"en": "trained the retriever and the generator jointly", "uz": "qidirib topuvchi bilan generatorni birgalikda oʻqitgan"})
            self.play(FadeIn(r), FadeIn(g), FadeIn(plug), run_time=0.8)
            self.cue(tr, t, {"en": "separate and swappable", "uz": "alohida saqlaydi"})
            self.play(Indicate(r, color=HILITE, scale_factor=1.1), Indicate(g, color=HILITE, scale_factor=1.1), run_time=0.8)
        self.clear_all()

        # 2.12: the two boxes turn into the four-stage pipeline
        d = stage_diagram()
        with self.say("2.12") as (tr, t):
            self.cue(tr, t, {"en": "worth drawing", "uz": "chizib koʻrishga arziydi"})
            self.play(FadeIn(d.q), FadeIn(d.r), FadeIn(d.a), FadeIn(d.g), FadeIn(d.arrows[:3]), run_time=1.2)
        self.clear_all()


SCENES = ["S02Rag"]
