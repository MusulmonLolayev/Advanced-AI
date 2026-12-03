"""Module 7, Lecture 8, section 17 (Part 1) — where this module sits in the course. Lines 17.113-17.116.
Numbers: N["module_refs"] (the slide's list: module 0 lectures 2, 5, 7, 10; module 3 lectures 7, 14; module 6 lecture 4), N["sprint"] = 4 (course-map.md and the slide):
test_l08.py: test_the_course."""
from m7_lecture08_kit import *


def ref(m, l, color=THINK, size=24):
    """'Module 0 · Lecture 2' with the numbers from the data."""
    return VGroup(numbered(m, label("m7l8_module"), size=size, color=color), txt("·", size=size, color=GREY_B), numbered(l, label("m7l8_lecture"), size=size, color=color)).arrange(RIGHT, buff=0.2)


class S17Course(Scene7):
    def construct(self):
        self.section_card(17)
        R = {(m, l): None for m, l in N["module_refs"]}
        # 17.113: Module 0 lecture 2: Bayes and base rates
        r = ref(0, 2).move_to(UP * 2.4)
        f = txt("P(S | C)  ≠  P(C | S)", size=44, color=HILITE).move_to(UP * 0.5)
        with self.say("17.113") as (tr, t):
            self.cue(tr, t, {"uz": "Statistika modulida Bayes formulasi va asosiy ulushlarni", "en": "Bayes and base rates"})
            self.play(FadeIn(r), run_time=0.8)
            self.cue(tr, t, {"uz": "yana oʻsha skrining testi masalasi", "en": "screening-test problem again"})
            self.play(Indicate(r, color=HILITE), run_time=0.7)
            self.cue(tr, t, {"uz": "«Ishonchli» degan shartda «qoʻllab-quvvatlangan» boʻlish ehtimolligi", "en": "probability of supported"})
            self.play(FadeIn(f), run_time=0.9)
        self.clear_all()

        # 17.114: Module 0 lectures 5, 7, 10
        rows = VGroup(*[VGroup(ref(0, l), txt(w, size=30, color=WHITE)).arrange(RIGHT, buff=0.6) for l, w in ((5, "log p"), (7, "KL"), (10, "±"))]).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(UP * 0.3)
        with self.say("17.114") as (tr, t):
            self.cue(tr, t, {"uz": "Logarifmik haqiqatga oʻxshashlik sifatidagi kross-entropiya", "en": "Cross-entropy as a log-likelihood"})
            self.play(FadeIn(rows[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "Kulbak–Leybler divergensiyasi esa", "en": "KL divergence is the leash"})
            self.play(FadeIn(rows[1]), run_time=0.8)
            self.cue(tr, t, {"uz": "Nolinchi qismdagi har bir ulush", "en": "every rate in part zero"})
            self.play(FadeIn(rows[2]), run_time=0.8)
        self.clear_all()

        # 17.115: later: module 3 (embeddings, RAG evaluation), module 6 (KV cache)
        rows = VGroup(VGroup(ref(3, 7), txt("·", size=24), ref(3, 14), txt("RAG", size=30)).arrange(RIGHT, buff=0.35),
                      VGroup(ref(6, 4), txt("KV", size=30)).arrange(RIGHT, buff=0.6)).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to(UP * 0.3)
        with self.say("17.115") as (tr, t):
            self.cue(tr, t, {"uz": "soʻz embeddinglari", "en": "word embeddings"})
            self.play(FadeIn(rows[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "kalit–qiymat keshi", "en": "key-value cache"})
            self.play(FadeIn(rows[1]), run_time=0.8)
        self.clear_all()

        # 17.116: the course project: sprint 4
        sp = sprint_row(N["sprint"], size=26).move_to(UP * 2.4)
        dl = VGroup(*[chip(label(k), color=c, size=24) for k, c in (("m7l8_harness", GOOD), ("m7l8_abstention_numbers", GOOD), ("m7l8_red_team", BADC))]).arrange(DOWN, buff=0.3).move_to(DOWN * 0.1)
        tag = txt(label("m7l8_planted_line"), size=22, color=BADC).next_to(dl[2], RIGHT, buff=0.4)
        with self.say("17.116") as (tr, t):
            self.cue(tr, t, {"uz": "toʻrtinchi bosqichga", "en": "the fourth sprint"})
            self.play(FadeIn(sp), run_time=0.7)
            self.cue(tr, t, {"uz": "baholash muhiti", "en": "the evaluation harness"})
            self.play(FadeIn(dl[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "javob berishdan tiyilish xatti-harakati", "en": "the abstention behaviour"})
            self.play(FadeIn(dl[1]), run_time=0.6)
            self.cue(tr, t, {"uz": "qizil jamoa sinovi", "en": "the red team"})
            self.play(FadeIn(dl[2]), FadeIn(tag), run_time=0.7)
            self.cue(tr, t, {"uz": "Biz esa jadvalni baholaymiz", "en": "The table is what we grade"})
            self.play(Indicate(dl, color=HILITE), run_time=0.8)
        self.clear_all()


SCENES = ["S17Course"]
