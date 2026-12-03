"""Module 7, Lecture 5, section 7 (Part 0) — what each cut does, and costs (slide "What Each Cut Does to One Query"). Lines 7.44-7.48.
The rows are the real cuts of section 6 (D["fixed"] …); the costs are the slide's words."""
from m7_lecture05_kit import *


class S07Costs(Scene7):
    def construct(self):
        self.section_card(7)
        cuts = four_cuts(width=7.2, gap_y=1.05).move_to(LEFT * 1.8 + DOWN * 0.2)
        self.play(FadeIn(cuts), run_time=0.6)
        tags = {0: VGroup(*[chip(label(k), color=c, size=24, pad=0.12) for k, c in (("m7l5_cheap", GOOD), ("m7l5_blind", RLRED))]).arrange(DOWN, buff=0.12, aligned_edge=LEFT),
                2: chip(label("m7l5_embedding_pass"), color=RLRED, size=24, pad=0.12)}
        for k_, tg in tags.items():
            tg.next_to(cuts, RIGHT, buff=0.6).set_y(cuts.rows[k_].get_center()[1])
            squeeze(tg, left=tg.get_left()[0])
        with self.say("7.44") as (tr, t):
            self.cue(tr, t, {"en": "cheap, uniform and blind", "uz": "arzon, bir xil va koʻr"})
            self.play(Indicate(cuts.rows[0], color=HILITE, scale_factor=1.02), FadeIn(tags[0]), run_time=0.9)
            self.cue(tr, t, {"en": "An overlap reduces the damage", "uz": "Ustma-ust qism zararni kamaytiradi"})
            self.play(Indicate(cuts.rows[0], color=GOOD, scale_factor=1.02), run_time=0.6)
        with self.say("7.45") as (tr, t):
            self.cue(tr, t, {"en": "keeps the clause intact", "uz": "qoidani butunligicha saqlaydi"})
            self.play(Indicate(cuts.rows[1], color=HILITE, scale_factor=1.02), run_time=0.8)
            self.cue(tr, t, {"en": "a chunk of its own", "uz": "alohida boʻlakka aylanadi"})
            self.play(Indicate(cuts.rows[1][0][0], color=ORANGE), run_time=0.7)
            self.cue(tr, t, {"en": "two sentences still splits", "uz": "ikki gapdan iborat qoida esa baribir boʻlinib ketadi"})
            self.wait(0.3)
        with self.say("7.46") as (tr, t):
            self.cue(tr, t, {"en": "absorbs the heading", "uz": "sarlavhani u boshlab beradigan qoidaga qoʻshib yuboradi"})
            self.play(Indicate(cuts.rows[2], color=HILITE, scale_factor=1.02), run_time=0.8)
            self.cue(tr, t, {"en": "an embedding pass", "uz": "vektorlash bosqichi"})
            self.play(FadeIn(tags[2]), run_time=0.6)
        with self.say("7.47") as (tr, t):
            self.cue(tr, t, {"en": "stores both levels", "uz": "ikkala darajani ham saqlaydi"})
            self.play(Indicate(cuts.rows[3], color=HILITE, scale_factor=1.02), run_time=0.8)
            self.cue(tr, t, {"en": "prepended to every child", "uz": "Sarlavha har bir bola boʻlakning oldiga qoʻshiladi"})
            self.play(Indicate(cuts.rows[3][0][0], color=GOOD), run_time=0.6)
        with self.say("7.48") as (tr, t):
            self.cue(tr, t, {"en": "For legislation, it does", "uz": "Qonunchilik matnlari uchun imkon beradi"})
            self.play(Indicate(cuts.rows[3], color=GOOD, scale_factor=1.03), run_time=0.8)
        self.clear_all()


SCENES = ["S07Costs"]
