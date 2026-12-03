"""Module 7, Lecture 5, section 1 (Part 0) — why we need retrieval at all: parametric against non-parametric memory (Lewis et al., 2020).
Lines 1.2-1.7. Numbers: N["project_articles"] 7,368 (course-map.md), D["articles"] (581 articles / 118 provisions), asserted in test_l05.py."""
from m7_lecture05_kit import *


class S01Why(Scene7):
    def construct(self):
        self.section_card(1)
        # 1.2: where a model's knowledge lives: frozen weights
        model = node(label("model"), color=SOFT, width=2.8, height=1.2, size=30).move_to(LEFT * 3.5 + UP * 0.4)
        weights = chip(label("weights"), color=GREY_B, size=24).next_to(model, DOWN, buff=0.4)
        marks = VGroup(*[cross(0.22) for _ in range(3)]).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.0 + UP * 0.4)
        with self.say("1.2") as (tr, t):
            self.cue(tr, t, {"en": "frozen into its weights", "uz": "muzlatib qoʻyilgan"})
            self.play(FadeIn(model), FadeIn(weights), run_time=0.9)
            self.cue(tr, t, {"en": "large", "uz": "Bu ombor katta"})
            self.play(FadeIn(marks[0]), run_time=0.5)
            self.cue(tr, t, {"en": "cannot say where a fact came from", "uz": "qayerdan kelganini ayta olmaydi"})
            self.play(FadeIn(marks[1]), run_time=0.5)
            self.cue(tr, t, {"en": "without training the model again", "uz": "qaytadan oʻqitmasdan"})
            self.play(FadeIn(marks[2]), run_time=0.5)
        self.clear_all()

        # 1.3: the weights cannot follow the law; the index can
        pair = VGroup(VGroup(chip(label("weights"), color=GREY_B, size=30), cross(0.25)).arrange(RIGHT, buff=0.4),
                      VGroup(chip(label("index"), color=GOOD, size=30), tick(0.25)).arrange(RIGHT, buff=0.4)).arrange(RIGHT, buff=1.5).move_to(UP * 0.4)
        with self.say("1.3") as (tr, t):
            self.cue(tr, t, {"en": "The corpus changes when the law changes", "uz": "Qonun oʻzgarganda korpus ham oʻzgaradi"})
            self.play(FadeIn(pair[0]), run_time=0.7)
            self.cue(tr, t, {"en": "name the provision", "uz": "oʻzi olingan moddani koʻrsatishi"})
            self.play(FadeIn(pair[1]), run_time=0.7)
        self.clear_all()

        # 1.4: stop asking the model to remember: parametric and non-parametric memory
        w = node(label("weights"), color=GREY_B, width=3.0, height=1.0, size=26).move_to(LEFT * 4.0 + UP * 1.0)
        wn = txt(label("m7l5_parametric"), size=24, color=GREY_B).next_to(w, DOWN, buff=0.2)
        idx = node(label("index"), color=GOOD, width=3.0, height=1.0, size=26).move_to(LEFT * 4.0 + DOWN * 1.2)
        idn = txt(label("m7l5_non_parametric"), size=24, color=GOOD).next_to(idx, DOWN, buff=0.2)
        ans = node(label("m7_final"), color=HILITE, width=2.6, height=1.0, size=28).move_to(RIGHT * 3.5 + UP * 0.0)
        arr = VGroup(Arrow(w.get_right(), ans.get_left() + UP * 0.3, buff=0.1, color=GREY_B), Arrow(idx.get_right(), ans.get_left() + DOWN * 0.3, buff=0.1, color=GOOD))
        with self.say("1.4") as (tr, t):
            self.cue(tr, t, {"en": "put the text in the prompt", "uz": "Matnni promptga qoʻyamiz"})
            self.play(FadeIn(idx), FadeIn(ans), run_time=0.7)
            self.cue(tr, t, {"en": "parametric memory", "uz": "parametrik xotira"})
            self.play(FadeIn(w), FadeIn(wn), run_time=0.6)
            self.cue(tr, t, {"en": "non-parametric memory", "uz": "noparametrik xotira"})
            self.play(FadeIn(idn), run_time=0.5)
            self.cue(tr, t, {"en": "beats either one alone", "uz": "birga ishlatish ularning har biridan alohida foydalanishdan yaxshiroq"})
            self.play(FadeIn(arr), run_time=0.7)
        self.clear_all()

        # 1.5: three things this buys
        rows = VGroup(*[VGroup(tick(0.18), txt(label(k), size=30)).arrange(RIGHT, buff=0.3) for k in ("m7l5_update_corpus", "m7l5_cite_article", "m7l5_say_not_found")])
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.55).move_to(UP * 0.2)
        with self.say("1.5") as (tr, t):
            self.cue(tr, t, {"en": "If we update the corpus", "uz": "Korpusni yangilasak"})
            self.play(FadeIn(rows[0], shift=RIGHT * 0.2), run_time=0.6)
            self.cue(tr, t, {"en": "Every sentence can carry", "uz": "Har bir gap modda raqamini"})
            self.play(FadeIn(rows[1], shift=RIGHT * 0.2), run_time=0.6)
            self.cue(tr, t, {"en": "the agent can say so", "uz": "agent shuni ayta oladi"})
            self.play(FadeIn(rows[2], shift=RIGHT * 0.2), run_time=0.6)
        self.clear_all()

        # 1.6: the document store of Lecture 3, opened; the two corpus sizes
        cards = VGroup(*[chip(label(k), color=c, size=24) for k, c in (("kv_store", GREY_B), ("doc_store", GOOD), ("episodic_buffer", GREY_B))]).arrange(RIGHT, buff=0.5).move_to(UP * 1.5)
        proj = tagged(tok(N["project_articles"]), label("articles"), size=32, value_color=HILITE, value_weight=BOLD)
        ours = tagged(D["articles"], label("m7_articles"), size=32, value_color=HILITE, value_weight=BOLD)
        cap = VGroup(VGroup(txt(label("m7l5_course_project"), size=24, color=GREY_B), proj).arrange(DOWN, buff=0.2),
                     VGroup(txt(label("m7_our_code"), size=24, color=GREY_B), ours).arrange(DOWN, buff=0.2)).arrange(RIGHT, buff=2.0).move_to(DOWN * 0.8)
        with self.say("1.6") as (tr, t):
            self.play(FadeIn(cards), run_time=0.7)
            self.cue(tr, t, {"en": "the document store was the corpus itself", "uz": "hujjatlar ombori korpusning oʻzi"})
            self.play(Indicate(cards[1], color=GOOD, scale_factor=1.1), run_time=0.7)
            self.cue(tr, t, {"en": "In the course project", "uz": "Kurs loyihasida"})
            self.play(FadeIn(cap[0]), run_time=0.7)
            self.cue(tr, t, {"en": "our class agent's", "uz": "sinf agentimizning"})
            self.play(FadeIn(cap[1]), run_time=0.7)
        self.clear_all()

        # 1.7: the right few articles in front of the model
        stack = dots(300, per_row=30).scale(0.9).move_to(LEFT * 3.5 + UP * 0.4)
        win = window_like(3.0, 2.0).move_to(RIGHT * 3.5 + UP * 0.4)
        q = txt("?", size=64, weight=BOLD, color=HILITE).move_to(ORIGIN + UP * 0.4)
        with self.say("1.7") as (tr, t):
            self.cue(tr, t, {"en": "just the right few", "uz": "aynan kerakli bir nechta moddani"})
            self.play(FadeIn(stack), FadeIn(win), run_time=0.8)
            self.play(FadeIn(q), run_time=0.5)
            self.cue(tr, t, {"en": "a precise name", "uz": "aniq nom berishimiz"})
            self.play(Indicate(q, color=HILITE), run_time=0.6)
        self.clear_all()


SCENES = ["S01Why"]
