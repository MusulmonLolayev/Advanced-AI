"""Module 7, Lecture 2 — the opening: where Lecture 1 stopped (the model writes a request, our code decides), and the
two parts of today. Lines 0.0, 0.1."""
from m7_lecture02_kit import *


class S00Opening(Scene7):
    def construct(self):
        card = title_card(label("m7l2_title"), label("m7l2_subtitle"))
        loop = loop_diagram(0.8).move_to(DOWN * 0.7)
        with self.say("0.0") as (tr, t):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=0.8)
            self.cue(tr, t, {"uz": "Oʻtgan maʼruzada", "en": "In the last lecture"})
            self.play(card.animate.scale(0.6).to_edge(UP, buff=SAFE + 0.3), FadeIn(loop), run_time=0.9)
        self.clear_all()

        model = node(label("model"), color=THINK, width=2.4).move_to(LEFT * 5.0 + UP * 0.9)
        note = slip(label("m7_request"), width=2.4, size=24).next_to(model, RIGHT, buff=0.7)
        code_box = node(label("m7_our_code"), color=GOOD, width=2.4).move_to(RIGHT * 1.6 + UP * 0.9)
        tool = node(label("m7_tool"), color=HILITE, width=2.0).move_to(RIGHT * 5.4 + UP * 0.9)
        wall = DashedLine(UP * 1.5, DOWN * 1.5, color=RLRED, stroke_width=4)
        wall_name = txt(label("m7_boundary"), size=22, color=RLRED).next_to(wall, DOWN, buff=0.15)
        a1 = Arrow(model.get_right(), note.get_left(), buff=0.08, color=WHITE)
        a2 = Arrow(note.get_right(), code_box.get_left(), buff=0.08, color=WHITE)
        a3 = Arrow(code_box.get_right(), tool.get_left(), buff=0.08, color=WHITE)
        # the wall sits between the slip and our code
        wall.move_to([((note.get_right() + code_box.get_left()) / 2)[0] - 0.0, 0.5, 0])
        wall_name.next_to(wall, DOWN, buff=0.15)
        p0 = chip(label("m7l2_part_0"), color=RLBLUE, size=22)
        p1 = chip(label("m7l2_part_1"), color=GOOD, size=22)
        VGroup(p0, p1).arrange(RIGHT, buff=0.5).move_to(DOWN * 2.2)
        q = txt("?", size=56, weight=BOLD, color=RLRED).next_to(note, UP, buff=0.15)
        with self.say("0.1") as (tr, t):
            self.cue(tr, t, {"uz": "model faqat soʻrov yozadi", "en": "the model only writes a request"})
            self.play(FadeIn(model), FadeIn(note), GrowArrow(a1), run_time=0.8)
            self.cue(tr, t, {"uz": "bizning kodimiz hal qiladi", "en": "our code decides"})
            self.play(FadeIn(wall), FadeIn(wall_name), GrowArrow(a2), FadeIn(code_box), run_time=0.8)
            self.play(GrowArrow(a3), FadeIn(tool), run_time=0.6)
            self.cue(tr, t, {"uz": "Bugun biz oʻsha soʻrovning aniq", "en": "Today we look"})
            self.play(Indicate(note, color=HILITE, scale_factor=1.08), FadeIn(q), run_time=0.8)
            self.cue(tr, t, {"uz": "nol-qismda", "en": "in part zero"})
            self.play(FadeIn(p0, shift=UP * 0.2), run_time=0.5)
            self.cue(tr, t, {"uz": "birinchi qismda esa", "en": "in part one"})
            self.play(FadeIn(p1, shift=UP * 0.2), run_time=0.5)
        self.clear_all()


SCENES = ["S00Opening"]
