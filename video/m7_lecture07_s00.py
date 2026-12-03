"""Module 7, Lecture 7 — the opening: what Lecture 6 left (vectors that must be searched in milliseconds) and the two parts of today. Lines 0.0, 0.1."""
from m7_lecture07_kit import *


class S00Opening(Scene7):
    def construct(self):
        card = title_card(label("m7l7_title"), label("m7l7_subtitle"))
        ideas = VGroup(chip(label("m7l7_paraphrase"), color=GOOD, size=24), chip(label("contrastive"), color=HILITE, size=24),
                       chip(label("m7l7_hybrid"), color=RLBLUE, size=24)).arrange(RIGHT, buff=0.45).move_to(DOWN * 1.5)
        with self.say("0.0") as (tr, t):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=0.8)
            self.cue(tr, t, {"uz": "har bir moddani vektorga aylantirdik", "en": "In the last lecture we turned every article"})
            self.play(card.animate.scale(0.6).to_edge(UP, buff=SAFE + 0.3), run_time=0.7)
            self.cue(tr, t, {"uz": "embedding, yaʼni vektor tasvir", "en": "an embedding finds a paraphrase"})
            self.play(FadeIn(ideas[0], shift=UP * 0.2), run_time=0.5)
            self.cue(tr, t, {"uz": "kontrastiv usulda oʻqitiladi", "en": "trained contrastively"})
            self.play(FadeIn(ideas[1], shift=UP * 0.2), run_time=0.5)
            self.cue(tr, t, {"uz": "gibrid qidirib topish esa odatiy tanlov", "en": "hybrid retrieval is the default"})
            self.play(FadeIn(ideas[2], shift=UP * 0.2), run_time=0.5)
        self.clear_all()

        field = VGroup(*[Dot([x, y + 0.4, 0], radius=0.05, color=MEM) for x, y in pts(11, 70, 9.0, 3.4)])
        query = Dot([0.6, 0.9, 0], radius=0.11, color=RLRED)
        promise = txt(label("m7l7_promise"), size=30, weight=BOLD, color=HILITE).to_edge(UP, buff=SAFE + 0.3)
        p0 = chip(label("m7l7_part0_chip"), color=RLBLUE, size=24)
        p1 = chip(label("m7l7_part1_chip"), color=GOOD, size=24)
        VGroup(p0, p1).arrange(RIGHT, buff=0.7).move_to(DOWN * 2.4)
        with self.say("0.1") as (tr, t):
            self.play(FadeIn(promise, shift=DOWN * 0.2), run_time=0.7)
            self.cue(tr, t, {"uz": "million donasi orasidan millisekundlarda", "en": "search a million of them in milliseconds"})
            self.play(FadeIn(field, lag_ratio=0.02), FadeIn(query), run_time=1.4)
            self.cue(tr, t, {"uz": "Nolinchi qismda", "en": "In part zero"})
            self.play(FadeIn(p0, shift=UP * 0.2), run_time=0.5)
            self.cue(tr, t, {"uz": "Birinchi qismda esa", "en": "In part one"})
            self.play(FadeIn(p1, shift=UP * 0.2), run_time=0.5)
        self.clear_all()


SCENES = ["S00Opening"]
