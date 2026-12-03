"""Module 7, Lecture 5 — the opening: what Lecture 4 left (the retriever subagent, the verifier) and the two parts of today. Lines 0.0, 0.1."""
from m7_lecture05_kit import *


class S00Opening(Scene7):
    def construct(self):
        card = title_card(label("m7l5_title"), label("m7l5_subtitle"))
        ideas = VGroup(chip(label("retriever"), color=SOFT, size=26), chip(label("verifier"), color=GOOD, size=26)).arrange(RIGHT, buff=0.8).move_to(DOWN * 1.4)
        # 0.0: the card, then what the last lecture gave us
        with self.say("0.0") as (tr, t):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=0.8)
            self.cue(tr, t, {"en": "a subagent is a tool", "uz": "yordamchi agent oʻz siklini ishga tushiradigan vosita"})
            self.play(card.animate.scale(0.6).to_edge(UP, buff=SAFE + 0.3), FadeIn(ideas[0], shift=UP * 0.2), run_time=0.8)
            self.cue(tr, t, {"en": "raises the bill and lowers reliability", "uz": "narxni oshirib, ishonchlilikni pasaytiradi"})
            self.play(Indicate(ideas[0], color=RLRED), run_time=0.5)
            self.cue(tr, t, {"en": "the verifier pays for itself", "uz": "Faqat tekshiruvchi oʻz xarajatini oqlaydi"})
            self.play(FadeIn(ideas[1], shift=UP * 0.2), run_time=0.5)
        self.clear_all()

        # 0.1: the promise: what the retriever subagent was doing; the two parts
        retr = node(label("retriever"), color=SOFT, width=3.2, height=1.0, size=28).move_to(LEFT * 4.2 + UP * 0.5)
        stages = VGroup(*[chip(label(k), color=SOFT, size=22) for k in ("retrieve", "m7l5_augment", "m7l5_generate")]).arrange(DOWN, buff=0.3).move_to(RIGHT * 0.5 + UP * 0.5)
        p0 = chip(label("m7l5_part_0"), color=RLBLUE, size=22)
        p1 = chip(label("m7l5_part_1"), color=GOOD, size=22)
        VGroup(p0, p1).arrange(DOWN, buff=0.4).move_to(RIGHT * 3.6 + UP * 0.5)
        with self.say("0.1") as (tr, t):
            self.cue(tr, t, {"en": "what the retriever subagent was actually doing", "uz": "qidirib topuvchi yordamchi agent aslida nima qilayotgan edi"})
            self.play(FadeIn(retr), run_time=0.6)
            self.cue(tr, t, {"en": "how the corpus becomes something searchable", "uz": "korpus qanday qilib qidirsa boʻladigan holatga keladi"})
            self.play(FadeIn(stages, lag_ratio=0.3), run_time=1.0)
            self.cue(tr, t, {"en": "in part zero we build the pipeline", "uz": "nolinchi qismda pipeline quramiz"})
            self.play(FadeIn(p0, shift=LEFT * 0.2), run_time=0.5)
            self.cue(tr, t, {"en": "in part one we improve", "uz": "birinchi qismda esa"})
            self.play(FadeIn(p1, shift=LEFT * 0.2), run_time=0.5)
        self.clear_all()


SCENES = ["S00Opening"]
