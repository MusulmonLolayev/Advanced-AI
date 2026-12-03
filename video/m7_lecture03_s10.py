"""Module 7, Lecture 3, section 10 (Part 1) — why we need memory outside the window: too big to hold, longer-lived than the run.
Lines 10.65-10.70. Numbers: N["project_articles"] 7,368 and N["project_words"] ~971,000 (cited from course-map.md, checked in test_l03.py),
N["articles"] 581 (the class agent's corpus, tested in test_class_agent.py)."""
from m7_lecture03_kit import *


class S10Outside(Scene7):
    def construct(self):
        self.section_card(10)
        # 10.65: two things still fall off the end of the window
        box_ = window_box(3.4, 3.0, name=label("context_window")).move_to(LEFT * 3.2 + UP * 0.1)
        blocks = blocks_in(box_[0], 8, color=TRACE)
        falls = VGroup(chip(label("m7l3_too_big"), color=RLRED, size=26), chip(label("m7l3_longer_lived"), color=RLRED, size=26)).arrange(DOWN, buff=0.5).move_to(RIGHT * 3.4 + UP * 0.1)
        arrows = VGroup(*[Arrow(box_.get_right() + RIGHT * 0.1 + UP * dy, f.get_left() + LEFT * 0.1, buff=0.05, color=RLRED) for dy, f in zip((0.5, -0.5), falls)])
        with self.say("10.65") as (tr, t):
            self.play(FadeIn(box_), FadeIn(blocks), run_time=0.7)
            self.cue(tr, t, {"uz": "omon qolishini taʼminlay olmaydi", "en": "cannot make it survive"})
            self.play(Indicate(box_[0], color=RLRED, scale_factor=1.03), run_time=0.6)
            self.cue(tr, t, {"uz": "Ikki narsa baribir oynaning chetidan tushib qoladi", "en": "Two things still fall off the end"})
            self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.4), FadeIn(falls, lag_ratio=0.4), run_time=1.2)
        self.clear_all()

        # 10.66: too big to hold: the project's corpus beside a small window
        small = window_box(2.4, 1.8, name=label("context_window")).move_to(LEFT * 4.6 + UP * 0.2)
        stack = article_stack(8, width=3.6, height=0.5).scale(1.2).move_to(RIGHT * 1.0 + UP * 0.1)
        count = tagged(tok(N["project_articles"]), label("articles"), size=34, value_color=HILITE, value_weight=BOLD).next_to(stack, DOWN, buff=0.5)
        words = tagged(f"≈ {tok(N['project_words'])}", label("words"), size=26, value_color=GREY_A).next_to(count, DOWN, buff=0.25)
        nofit = cross(0.3).next_to(small, DOWN, buff=0.5)
        search = chip(label("m7_search"), color=GOOD, size=24).next_to(stack, LEFT, buff=0.7)
        with self.say("10.66") as (tr, t):
            self.play(FadeIn(small), run_time=0.5)
            self.cue(tr, t, {"uz": "yetti ming uch yuz oltmish sakkizta moddadan", "en": "seven thousand three hundred sixty-eight articles"})
            self.play(FadeIn(stack), FadeIn(count), run_time=0.9)
            self.cue(tr, t, {"uz": "taxminan bir million soʻzdan", "en": "roughly a million words"})
            self.play(FadeIn(words), run_time=0.6)
            self.cue(tr, t, {"uz": "hech qachon promptga kirmas edi", "en": "never going into the prompt"})
            self.play(FadeIn(nofit), run_time=0.6)
            self.cue(tr, t, {"uz": "qidiruv vositasi umuman bor", "en": "why there is a search tool"})
            self.play(FadeIn(search), run_time=0.6)
        self.clear_all()

        # 10.67: our class agent's smaller corpus: the Labor Code (UK: the two UK laws, 118 provisions)
        stack = article_stack(5, width=3.6, height=0.5).scale(1.2).move_to(LEFT * 1.0 + UP * 0.1)
        # the law's own title(s): the Labor Code, or the two UK laws by their titles
        name = (law_title(size=26) if UK else txt(label("m7l3_labor_code"), size=32, weight=BOLD, color=HILITE)).next_to(stack, UP, buff=0.7)
        count = tagged(tok(N["articles"]), (label("m7_articles") if UK else label("articles")), size=34, value_color=HILITE, value_weight=BOLD).next_to(stack, DOWN, buff=0.5)
        same = VGroup(txt("≠", size=44, color=GREY_B), txt("=", size=44, color=GOOD)).arrange(DOWN, buff=0.3).move_to(RIGHT * 4.0)
        with self.say("10.67") as (tr, t):
            self.cue(tr, t, {"uz": "Mehnat kodeksi", "en": "two UK laws on work"})
            self.play(FadeIn(stack), FadeIn(name), FadeIn(count), run_time=0.9)
            self.cue(tr, t, {"uz": "Oʻlcham boshqa", "en": "The size is different"})
            self.play(FadeIn(same[0]), run_time=0.5)
            self.cue(tr, t, {"uz": "sabab esa xuddi oʻsha", "en": "the reason is the same"})
            self.play(FadeIn(same[1]), run_time=0.5)
        self.clear_all()

        # 10.68: longer-lived than the run: Monday's window is discarded, Thursday starts empty
        mon = window_box(3.0, 2.6, name=label("m7l3_monday")).move_to(LEFT * 3.6 + UP * 0.2)
        thu = window_box(3.0, 2.6, name=label("m7l3_thursday")).move_to(RIGHT * 3.6 + UP * 0.2)
        blocks = blocks_in(mon[0], 7, color=TRACE)
        gone = txt(label("m7l3_discarded"), size=26, color=RLRED).move_to(ORIGIN + UP * 0.2)
        know = txt("?", size=70, weight=BOLD, color=HILITE).move_to(thu[0])
        with self.say("10.68") as (tr, t):
            self.play(FadeIn(mon), FadeIn(blocks), run_time=0.7)
            self.cue(tr, t, {"uz": "oyna tashlab yuboriladi", "en": "the window is discarded"})
            self.play(FadeOut(blocks), FadeIn(gone), run_time=0.8)
            self.cue(tr, t, {"uz": "hech narsani bilmasdan boshlanadi", "en": "starts knowing nothing"})
            self.play(FadeIn(thu), FadeIn(know), run_time=0.7)
        self.clear_all()

        # 10.69: working memory and long-term memory
        desk = window_box(3.6, 2.2, name=label("m7l3_working_memory"), color=RLBLUE).move_to(LEFT * 3.6 + UP * 0.2)
        archive = article_stack(6, width=3.0, height=0.45).scale(1.2).move_to(RIGHT * 3.4 + UP * 0.0)
        a_name = txt(label("m7l3_long_term_memory"), size=22, color=GOOD).next_to(archive, UP, buff=0.7)
        with self.say("10.69") as (tr, t):
            self.cue(tr, t, {"uz": "oyna — bu ishchi xotira", "en": "the window is working memory"})
            self.play(FadeIn(desk), run_time=0.7)
            self.cue(tr, t, {"uz": "uzoq muddatli xotira, yaʼni arxiv", "en": "long-term memory, the archive"})
            self.play(FadeIn(archive), FadeIn(a_name), run_time=0.8)
        self.clear_all()

        # 10.70: see this turn / fetch: everything is about moving items between the two
        see = node(label("m7l3_see"), color=RLBLUE, width=3.4, height=1.2, size=30).move_to(LEFT * 3.4 + UP * 0.3)
        fetch = node(label("m7l3_fetch"), color=GOOD, width=3.4, height=1.2, size=30).move_to(RIGHT * 3.4 + UP * 0.3)
        a1 = Arrow(see.get_right(), fetch.get_left(), buff=0.2, color=WHITE).shift(UP * 0.25)
        a2 = Arrow(fetch.get_left(), see.get_right(), buff=0.2, color=WHITE).shift(DOWN * 0.25)
        with self.say("10.70") as (tr, t):
            self.cue(tr, t, {"uz": "model shu navbatda koʻra oladigan narsa", "en": "what the model can see this turn"})
            self.play(FadeIn(see), run_time=0.6)
            self.cue(tr, t, {"uz": "u olib kela oladigan narsa", "en": "what it can fetch"})
            self.play(FadeIn(fetch), run_time=0.6)
            self.cue(tr, t, {"uz": "elementlarni shu ikkisi orasida koʻchirish", "en": "moving items between those two"})
            self.play(GrowArrow(a1), GrowArrow(a2), run_time=0.8)
        self.clear_all()


SCENES = ["S10Outside"]
