"""Module 7, Lecture 5, section 9 (Part 0) — augmentation: what actually reaches the model (slide "Augmentation: What Actually Reaches the
Model"). Lines 9.55-9.60. Facts: the observation the agent really got (LAW.fetch_article(ANSWER)), the no-tools run's wrong citation
(Labor Code: Art. 183 for the 36 and 24 hours; UK: [WTR 5(1)], a paragraph that is blank in the corpus), Liu et al.'s shape (Lecture 3's schematic
curve, C.L3.CURVES), k = N["k_small"] / N["k_large"] (slide), Lecture 3's 11 and 62 turns (N["turns_uncapped"], N["turns_capped"], N["gain"])."""
import math

from m7_lecture05_kit import *


class S09Augment(Scene7):
    def construct(self):
        self.section_card(9)
        # 9.55: three choices: identifier, order, budget
        strip = prompt_strip([("[id]", GOOD), (label("m7l5_chunk"), GOOD), ("[id]", GOOD), (label("m7l5_chunk"), GOOD), (label("m7_question"), HILITE)], width=10.5).move_to(UP * 0.8)
        tags = VGroup(*[chip(label(k), color=c, size=24) for k, c in (("m7l5_identifier", GOOD), ("m7l5_order", SOFT), ("m7l5_budget", ORANGE))]).arrange(RIGHT, buff=0.7).move_to(DOWN * 1.0)
        with self.say("9.55") as (tr, t):
            self.play(FadeIn(strip), run_time=0.7)
            self.cue(tr, t, {"en": "decides how they appear", "uz": "ularning promptda qanday koʻrinishini hal qiladi"})
            self.play(FadeIn(tags, lag_ratio=0.3), run_time=1.0)
        self.clear_all()

        # 9.56: carry the identifier: the observation of the real run starts with it
        head_line = LAW.fetch_article(ANSWER).split("\n")[0]
        with_id = VGroup(tick(0.16), mono(short(head_line, 70), size=20, color=WHITE)).arrange(RIGHT, buff=0.3)
        body = ARTICLES[ANSWER]["text"].split("\n")[0]
        without = VGroup(cross(0.16), mono(short(body, 70), size=20, color=GREY_A)).arrange(RIGHT, buff=0.3)
        g = VGroup(with_id, without).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to(UP * 0.3)
        with self.say("9.56") as (tr, t):
            self.cue(tr, t, {"en": "beside each chunk", "uz": "Har bir boʻlakning yoniga"})
            self.play(FadeIn(with_id), run_time=0.8)
            self.cue(tr, t, {"en": "citation the model cannot see", "uz": "Model koʻra olmaydigan havolani"})
            self.play(FadeIn(without), run_time=0.8)
            self.cue(tr, t, {"en": "Lecture eight grades exactly that", "uz": "sakkizinchi maʼruzada esa aynan shu narsa baholanadi"})
            self.play(Indicate(with_id, color=GOOD, scale_factor=1.02), run_time=0.6)
        self.clear_all()

        # 9.57: what a missing check costs: the run without tools
        if UK:
            para1 = ARTICLES["WTR 5"]["text"].split("\n")[0]
            cite_ = mono("[WTR 5(1)]", size=28, color=RLRED)
            txt_ = mono(para1, size=22, color=GREY_A)
            body_ = VGroup(cite_, txt_).arrange(DOWN, buff=0.3)
        else:
            cite_ = mono(f"[{ref('183')}]", size=28, color=RLRED)
            txt_ = mono(short(ARTICLES["183"]["text"].split("\n")[0], 60), size=20, color=GREY_A)
            body_ = VGroup(cite_, txt_).arrange(DOWN, buff=0.3)
        head = VGroup(txt(label("m7_no_tools"), size=26, color=GREY_B), txt(label("m7_real_run"), size=20, color=GREY_B)).arrange(DOWN, buff=0.1).to_edge(UP, buff=SAFE + 0.3)
        body_.move_to(UP * 0.2)
        with self.say("9.57") as (tr, t):
            self.play(FadeIn(head), run_time=0.4)
            self.cue(tr, t, {"en": "run without tools cited", "uz": "vositalarsiz yurish"})
            self.play(FadeIn(cite_), run_time=0.7)
            self.cue(tr, t, {"en": "that paragraph is blank", "uz": "bir yuz sakson uchinchi moddaga havola qildi"})
            self.play(FadeIn(txt_), run_time=0.8)
            self.cue(tr, t, {"en": "makes such a citation checkable", "uz": "uni matnga bogʻlab turadigan identifikator yoʻq edi"})
            self.play(Indicate(cite_, color=GOOD), run_time=0.6)
        self.clear_all()

        # 9.58: order deliberately: the schematic of Lecture 3 (a sketch, not their data); k = 5 and k = 50
        base, depth = C.L3.CURVES[0][1], C.L3.CURVES[0][2]
        ax = Axes(x_range=[0, 1, 0.5], y_range=[0.3, 0.86, 0.1], x_length=5.0, y_length=2.4, tips=False,
                  axis_config={"color": GREY_B, "include_ticks": False, "stroke_width": 2}).move_to(LEFT * 3.4 + UP * 0.8)
        pts = [ax.c2p(i / 20, base - depth * math.sin(math.pi * i / 20)) for i in range(21)]
        curve = VMobject(color=GOOD, stroke_width=5).set_points_smoothly(pts)
        sk = hypo(VGroup(ax, curve), note=True, pad=0.15)
        small = prompt_strip([(str(i), GOOD) for i in range(1, N["k_small"] + 1)], width=4.5, height=0.5)
        large = prompt_strip([(str(i), GOOD) for i in range(1, 13)] + [("…", GREY_B)], width=5.2, height=0.4)
        ks = VGroup(VGroup(txt(f"k = {N['k_small']}", size=24, color=HILITE), small).arrange(DOWN, buff=0.15),
                    VGroup(txt(f"k = {N['k_large']}", size=24, color=HILITE), large).arrange(DOWN, buff=0.15)).arrange(DOWN, buff=0.6).move_to(RIGHT * 3.4 + UP * 0.6)
        with self.say("9.58") as (tr, t):
            self.cue(tr, t, {"en": "accuracy drops", "uz": "aniqlik pasayadi"})
            self.play(FadeIn(sk), run_time=0.9)
            self.cue(tr, t, {"en": "With k around five", "uz": "Key beshga yaqin boʻlganda"})
            self.play(FadeIn(ks[0]), run_time=0.6)
            self.cue(tr, t, {"en": "At k equal to fifty", "uz": "Key ellikka teng boʻlganda"})
            self.play(FadeIn(ks[1]), run_time=0.6)
        self.clear_all()

        # 9.59: budget the window: Lecture 3's 11 against 62 turns
        top = N["turns_capped"]
        b11 = Rectangle(width=9.0 * N["turns_uncapped"] / top, height=0.5, stroke_width=0, fill_color=ORANGE, fill_opacity=0.7)
        b62 = Rectangle(width=9.0, height=0.5, stroke_width=0, fill_color=GOOD, fill_opacity=0.7)
        rows = VGroup(b11, b62).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(UP * 0.8)
        n11 = txt(str(N["turns_uncapped"]), size=28, weight=BOLD, color=HILITE).next_to(b11, RIGHT, buff=0.2)
        n62 = txt(str(N["turns_capped"]), size=28, weight=BOLD, color=HILITE).next_to(b62, RIGHT, buff=0.2)
        gain = txt(f"× {N['gain']}", size=44, weight=BOLD, color=HILITE).move_to(DOWN * 1.2)
        with self.say("9.59") as (tr, t):
            self.cue(tr, t, {"en": "compete with the scratchpad", "uz": "qoralama bilan raqobatlashadi"})
            self.play(FadeIn(rows[0]), FadeIn(n11), run_time=0.7)
            self.cue(tr, t, {"en": "capping the observation bought", "uz": "kuzatuvni cheklash"})
            self.play(FadeIn(rows[1]), FadeIn(n62), run_time=0.7)
            self.cue(tr, t, {"en": "five and six-tenths times", "uz": "besh butun oʻndan olti marta"})
            self.play(FadeIn(gain), run_time=0.6)
        self.clear_all()

        # 9.60: the prompt we will use
        pr = prompt_strip([(f"[{ref(ANSWER)}]", GOOD), (label("m7l5_chunk"), GOOD), (f"[{ref(GENERAL)}]", GOOD), (label("m7l5_chunk"), GOOD), (label("m7_question"), HILITE)], width=11.0).move_to(UP * 0.5)
        with self.say("9.60") as (tr, t):
            self.cue(tr, t, {"en": "identifier on each chunk", "uz": "har bir boʻlakda identifikator"})
            self.play(FadeIn(pr), run_time=0.8)
            self.cue(tr, t, {"en": "the question last", "uz": "eng oxirida esa savol"})
            self.play(Indicate(pr[-1], color=HILITE), run_time=0.5)
        self.clear_all()


SCENES = ["S09Augment"]
