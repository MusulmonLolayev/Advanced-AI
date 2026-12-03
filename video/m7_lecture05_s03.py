"""Module 7, Lecture 5, section 3 (Part 0) — the four stages and where each one fails (slide "The Four Stages"). Lines 3.13-3.18.
The class agent's crude retrieve and augment are its real actions: the search the recorded run made (D["search_query"]) and the fetch
of the answering provision (FETCH, ANSWER). The replacement (chunked index) is recording R1: not built."""
from m7_lecture05_kit import *


class S03Stages(Scene7):
    def construct(self):
        self.section_card(3)
        d = stage_diagram()
        # 3.13: the four stages
        with self.say("3.13") as (tr, t):
            self.cue(tr, t, {"en": "The query comes in", "uz": "Avval soʻrov keladi"})
            self.play(FadeIn(d.q), run_time=0.5)
            self.cue(tr, t, {"en": "We retrieve from a chunked corpus", "uz": "Keyin boʻlaklarga ajratilgan korpusdan qidirib topamiz"})
            self.play(FadeIn(d.r), FadeIn(d.c), FadeIn(d.arrows[0]), FadeIn(d.arrows[3]), run_time=0.8)
            self.cue(tr, t, {"en": "We augment the prompt", "uz": "promptni boyitamiz"})
            self.play(FadeIn(d.a), FadeIn(d.arrows[1]), FadeIn(d.notes[0]), run_time=0.7)
            self.cue(tr, t, {"en": "And we generate the answer", "uz": "Va nihoyat, javobni hosil qilamiz"})
            self.play(FadeIn(d.g), FadeIn(d.arrows[2]), FadeIn(d.notes[1]), run_time=0.7)
        # 3.14-3.16: each stage and how it fails
        marks = {}
        for k, key in (("r", "m7l5_nothing_relevant"), ("a", "m7l5_citation_lost"), ("g", "m7l5_from_memory")):
            box = getattr(d, k)
            m = VGroup(cross(0.14), txt(label(key), size=20, color=RLRED)).arrange(RIGHT, buff=0.12).next_to(box, UP, buff=0.55)
            if k == "r":
                m.next_to(box, UP, buff=0.9)
            marks[k] = m
        extra = VGroup(cross(0.14), txt(label("m7l5_window_overflow"), size=20, color=RLRED)).arrange(RIGHT, buff=0.12).next_to(d.a, DOWN, buff=0.55)
        with self.say("3.14") as (tr, t):
            self.cue(tr, t, {"en": "keeps the top k", "uz": "eng yuqoridagi key tasini qoldiradi"})
            self.play(Indicate(d.r, color=HILITE), run_time=0.6)
            self.cue(tr, t, {"en": "nothing relevant", "uz": "mos hech narsa qaytarmaganda"})
            self.play(FadeIn(marks["r"]), run_time=0.6)
        with self.say("3.15") as (tr, t):
            self.cue(tr, t, {"en": "pastes those chunks into the prompt", "uz": "boʻlaklarni modda raqamlari bilan birga promptga qoʻyadi"})
            self.play(Indicate(d.a, color=HILITE), run_time=0.6)
            self.cue(tr, t, {"en": "losing the citation", "uz": "havolani yoʻqotganda"})
            self.play(FadeIn(marks["a"]), run_time=0.5)
            self.cue(tr, t, {"en": "overflowing the window", "uz": "oyna sigʻimidan oshib ketganda"})
            self.play(FadeIn(extra), run_time=0.5)
        with self.say("3.16") as (tr, t):
            self.cue(tr, t, {"en": "using only what was pasted", "uz": "faqat promptga qoʻyilgan matndan foydalanib"})
            self.play(Indicate(d.g, color=HILITE), run_time=0.6)
            self.cue(tr, t, {"en": "parametric memory anyway", "uz": "parametrik xotiradan javob berganda"})
            self.play(FadeIn(marks["g"]), run_time=0.6)
        self.clear_all()

        # 3.17: our agent already has these stages, crudely: the real search and fetch
        s_ = mono(f"search[{D['search_query']}]", size=24, color=GOOD)
        f_ = mono(f"{FETCH}[{ANSWER}]", size=24, color=GOOD)
        d2 = stage_diagram(with_store=False)
        s_.next_to(d2.r, DOWN, buff=0.5).shift(LEFT * 1.2)
        f_.next_to(s_, DOWN, buff=0.35).align_to(d2.a, LEFT)
        real = txt(label("m7_real_run"), size=20, color=GREY_B).next_to(f_, DOWN, buff=0.5)
        n = rec(1)
        with self.say("3.17") as (tr, t):
            self.play(FadeIn(d2.q), FadeIn(d2.r), FadeIn(d2.a), FadeIn(d2.g), FadeIn(d2.arrows[:3]), run_time=0.8)
            self.cue(tr, t, {"en": "Its search ranks the", "uz": "Uning qidiruvi moddalarni"})
            self.play(FadeIn(s_), run_time=0.7)
            self.cue(tr, t, {"en": "pastes the text of the", "uz": "matnini promptga qoʻyadi"})
            self.play(FadeIn(f_), FadeIn(real), run_time=0.7)
            self.cue(tr, t, {"en": "replace the crude parts", "uz": "sodda qismlarni almashtiramiz"})
            self.play(FadeIn(n), run_time=0.5)
        self.clear_all()

        # 3.18: three places to fail; the question slip
        three = VGroup(*[VGroup(cross(0.16), txt(label(k), size=24, color=RLRED)).arrange(RIGHT, buff=0.15) for k in ("m7l5_nothing_relevant", "m7l5_citation_lost", "m7l5_from_memory")]).arrange(RIGHT, buff=0.8).move_to(UP * 1.5)
        q = slip(label("query"), size=30, width=7.0).move_to(DOWN * 0.8)
        with self.say("3.18") as (tr, t):
            self.cue(tr, t, {"en": "three places to fail", "uz": "xato yuz berishi mumkin boʻlgan uchta joy"})
            self.play(FadeIn(three, lag_ratio=0.3), run_time=1.0)
            self.cue(tr, t, {"en": "look at a real question", "uz": "haqiqiy savolni koʻrib chiqaylik"})
            self.play(FadeIn(q), run_time=0.7)
        self.clear_all()


SCENES = ["S03Stages"]
