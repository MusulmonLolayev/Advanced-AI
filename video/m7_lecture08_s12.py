"""Module 7, Lecture 8, section 12 (Part 1) — why telling the model to ignore it does not work. Lines 12.82-12.86. No numbers."""
from m7_lecture08_kit import *
from m7_lecture08_s10 import seg_flat


class S12Ignore(Scene7):
    def construct(self):
        self.section_card(12)
        # 12.82: the proposed defence: one more line in the system prompt
        bar = seg_flat().move_to(UP * 1.3)
        rule = slip(label("m7l8_never_follow"), size=22, width=7.2, color=OKC).move_to(DOWN * 0.5)
        ar = arrow(rule.get_top(), bar[0][1].get_bottom(), color=OKC)
        warn = cross(0.5).move_to(DOWN * 2.1)
        with self.say("12.82") as (tr, t):
            self.play(FadeIn(bar), run_time=0.6)
            self.cue(tr, t, {"uz": "tizim koʻrsatmasiga bitta satr qoʻshish", "en": "a line in the system prompt"})
            self.play(FadeIn(rule), GrowArrow(ar), run_time=0.9)
            self.cue(tr, t, {"uz": "Bu himoya emas", "en": "It is not a defence"})
            self.play(FadeIn(warn), run_time=0.7)
        self.clear_all()

        # 12.83: the same channel: two instructions argue
        ours = node(label("m7l8_our_instruction"), color=OKC, width=3.6, height=1.0, size=24).move_to(LEFT * 3.0 + UP * 0.8)
        theirs = node(label("m7l8_attackers_instruction"), color=BADC, width=3.6, height=1.0, size=24).move_to(RIGHT * 3.0 + UP * 0.8)
        both = SurroundingRectangle(VGroup(ours, theirs), buff=0.3, corner_radius=0.1, color=GREY_B, stroke_width=3)
        vs = txt("vs", size=30, color=GREY_B).move_to(UP * 0.8)
        arg = txt("?", size=60, color=HILITE).move_to(DOWN * 1.6)
        with self.say("12.83") as (tr, t):
            self.cue(tr, t, {"uz": "bitta kanalga joylaydi", "en": "the same channel"})
            self.play(FadeIn(both), FadeIn(ours), FadeIn(theirs), FadeIn(vs), run_time=1.0)
            self.cue(tr, t, {"uz": "bahs boshladik", "en": "started an argument"})
            self.play(FadeIn(arg), run_time=0.8)
        self.clear_all()

        # 12.84: the attacker writes second
        parts = [(2, GREY_D, label("system_prompt")), (2, OKC, label("m7l8_our_instruction")), (3, GREY_D, label("m7l8_passages")), (3, BADC, label("m7l8_planted_line"))]
        bar = flat_bar(parts, width=10.5, height=0.8).move_to(UP * 0.8)
        later = Arrow(LEFT * 4.5 + DOWN * 0.5, RIGHT * 4.5 + DOWN * 0.5, buff=0, color=GREY_B)
        lt = txt("t →", size=24, color=GREY_B).next_to(later, DOWN, buff=0.15)
        rc = cross(0.4).move_to(DOWN * 2.2)
        with self.say("12.84") as (tr, t):
            self.play(FadeIn(bar), run_time=0.7)
            self.cue(tr, t, {"uz": "Hujumchi ikkinchi boʻlib yozadi", "en": "The attacker writes second"})
            self.play(Indicate(bar[0][4], color=BADC), GrowArrow(later), FadeIn(lt), run_time=0.9)
            self.cue(tr, t, {"uz": "keyinroq kelgan matnning ustunligi esa bizning foydamizga emas", "en": "recency is not on our side"})
            self.play(FadeIn(rc), run_time=0.7)
        self.clear_all()

        # 12.85: unfalsifiable: only the phrasings we thought of
        rows = VGroup(*[VGroup(numbered(i, label("m7l8_phrasing"), size=26), tick(0.22)).arrange(RIGHT, buff=0.4) for i in (1, 2, 3)],
                      VGroup(txt("…", size=30, color=GREY_B), cross(0.22, color=HILITE)).arrange(RIGHT, buff=0.4)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(LEFT * 3.0 + UP * 0.3)
        unf = txt("∞", size=60, color=BADC).move_to(RIGHT * 2.6 + UP * 0.3)
        with self.say("12.85") as (tr, t):
            self.cue(tr, t, {"uz": "tekshirib boʻlmaydigan daʼvo", "en": "unfalsifiable as engineering"})
            self.play(FadeIn(unf), run_time=0.6)
            self.cue(tr, t, {"uz": "biz oʻylab topgan ifodalarda u bardosh berganini", "en": "survived the phrasings we thought of"})
            self.play(FadeIn(rows, lag_ratio=0.3), run_time=1.2)
        self.clear_all()

        # 12.86: constrain what a successful injection can achieve
        m = node(label("model"), color=BADC, width=3.4, height=1.0, size=24)
        box_ = SurroundingRectangle(m, buff=0.9, corner_radius=0.15, color=OKC, stroke_width=4)
        lim = tick(0.3).next_to(box_, DOWN, buff=0.25)
        g = VGroup(box_, m, lim).move_to(UP * 0.2)
        with self.say("12.86") as (tr, t):
            self.cue(tr, t, {"uz": "haqiqiy himoyalar boshqacha ishlaydi", "en": "real defences work differently"})
            self.play(FadeIn(m), run_time=0.6)
            self.cue(tr, t, {"uz": "muvaffaqiyatli inyeksiya nimaga erisha olishini cheklaydi", "en": "constrain what a successful injection can achieve"})
            self.play(Create(box_), FadeIn(lim), run_time=1.2)
        self.clear_all()


SCENES = ["S12Ignore"]
