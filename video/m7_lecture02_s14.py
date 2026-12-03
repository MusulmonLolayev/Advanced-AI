"""Module 7, Lecture 2, section 14 (Part 1) — grammars, because JSON is not regular. Lines 14.104-14.110.
Numbers: N["nest_stacks"] (the stack of open brackets after each character of {"a": {"b": [1, 2]}}), N["nest_pairs"]
(the matching bracket indices), N["nest_depth"] = 3; capture_l02.py, tested in test_l02.py (Automaton)."""
from m7_lecture02_kit import *

PAIR_COLORS = [RLBLUE, GOOD, RLORANGE]


def chars(text, size=30):
    """The string as one monospace object per character (so a bracket can be pointed at)."""
    g = VGroup(*[mono(ch, size=size) if ch != " " else mono("0", size=size).set_opacity(0) for ch in text]).arrange(RIGHT, buff=0.04)
    return g


def pair_arcs(g, pairs, base=0.35, step=0.4):
    """An arc over each matching pair, wider pairs higher."""
    arcs = VGroup()
    for k, (i, j) in enumerate(pairs):
        h = base + step * k
        a, b = g[i].get_top() + UP * 0.05, g[j].get_top() + UP * 0.05
        mid_up = UP * h
        arc = VGroup(Line(a, a + mid_up), Line(a + mid_up, b + mid_up), Line(b + mid_up, b)).set_color(PAIR_COLORS[k % 3]).set_stroke(width=3)
        arcs.add(arc)
    return arcs


def stack_column(s, size=30):
    """The open brackets, newest on top, drawn bottom-up as boxes."""
    cells = VGroup(*[VGroup(Square(0.6, stroke_color=PAIR_COLORS[k % 3], stroke_width=3), mono(b, size=size)) for k, b in enumerate(s)])
    for cell in cells:
        cell[1].move_to(cell[0])
    cells.arrange(UP, buff=0)
    return cells


class S14Grammar(Scene7):
    def construct(self):
        self.section_card(14)
        # 104: JSON nests: matching brackets joined by arcs
        pairs = sorted(N["nest_pairs"], key=lambda p: p[1] - p[0])      # inner pairs first (lower arcs)
        g = chars(C.NEST, 36).move_to(DOWN * 0.3)
        arcs = pair_arcs(g, pairs)
        with self.say("14.104") as (tr, t):
            self.cue(tr, t, {"uz": "Jeyson ichma-ich", "en": "JSON can nest"})
            self.play(FadeIn(g), run_time=0.7)
            self.cue(tr, t, {"uz": "jingalak qavslar ichida", "en": "curly braces inside"})
            self.play(LaggedStart(*[Create(a) for a in arcs[::-1]], lag_ratio=0.5), run_time=2.0)
        self.clear_all()

        # 105: a finite-state machine cannot count: no memory for matching brackets
        deep = mono("{{{{{{ … }}}}}}", size=36).move_to(UP * 1.8)
        a = Circle(radius=0.5, stroke_color=RLBLUE, stroke_width=3)
        b = Circle(radius=0.5, stroke_color=RLBLUE, stroke_width=3)
        fsm = VGroup(a, b).arrange(RIGHT, buff=1.4).move_to(LEFT * 3.0 + DOWN * 0.6)
        e1 = Arrow(a.get_right(), b.get_left(), buff=0.05, color=WHITE)
        e2 = CurvedArrow(b.get_bottom() + DOWN * 0.02, a.get_bottom() + DOWN * 0.02, angle=-TAU / 5, color=WHITE)
        q = txt("?", size=64, weight=BOLD, color=RLRED).move_to(RIGHT * 3.0 + DOWN * 0.6)
        cc = txt(label("m7l2_fsm"), size=28, weight=BOLD, color=RLBLUE).next_to(fsm, DOWN, buff=0.5)
        with self.say("14.105") as (tr, t):
            self.cue(tr, t, {"uz": "Chekli avtomat sanay", "en": "A finite-state machine cannot count"})
            self.play(FadeIn(deep), FadeIn(fsm), GrowArrow(e1), Create(e2), FadeIn(cc), run_time=1.0)
            self.play(Indicate(fsm, color=RLRED, scale_factor=1.08), run_time=0.7)
            self.cue(tr, t, {"uz": "Holatlar soni qatʼiy", "en": "A machine with a fixed number"})
            self.play(FadeIn(q), run_time=0.6)
        self.clear_all()

        # 106: context-free grammar + pushdown automaton: the same machine plus a stack
        text_ = chars(C.NEST, 30).move_to(UP * 2.6 + LEFT * 2.0)
        cur = SurroundingRectangle(text_[0], buff=0.04, color=HILITE, stroke_width=3)
        a = Circle(radius=0.45, stroke_color=RLBLUE, stroke_width=3)
        b = Circle(radius=0.45, stroke_color=RLBLUE, stroke_width=3)
        fsm = VGroup(a, b).arrange(RIGHT, buff=1.2).move_to(LEFT * 4.2 + DOWN * 0.4)
        e1 = Arrow(a.get_right(), b.get_left(), buff=0.05, color=WHITE)
        pda = txt(label("m7l2_pda"), size=22, color=HILITE).next_to(fsm, DOWN, buff=0.6).align_to(fsm, LEFT)
        pda = fit(pda, 7.0)
        cfg = txt(label("m7l2_cfg"), size=22, color=GREY_B).next_to(fsm, UP, buff=0.6).align_to(fsm, LEFT)
        floor = Line(LEFT * 0.7, RIGHT * 0.7, color=GREY_B, stroke_width=4).move_to([4.2, -2.3, 0])
        stl = txt(label("m7l2_stack"), size=20, color=GREY_B).next_to(floor, DOWN, buff=0.15)
        col = VGroup()
        with self.say("14.106") as (tr, t):
            self.cue(tr, t, {"uz": "Shuning uchun bu yerda", "en": "So the guide"})
            self.play(FadeIn(text_), FadeIn(cur), FadeIn(fsm), GrowArrow(e1), FadeIn(cfg), run_time=0.8)
            self.cue(tr, t, {"uz": "Bu xuddi oʻsha avtomat", "en": "It is the same machine"})
            self.play(FadeIn(pda), FadeIn(floor), FadeIn(stl), run_time=0.6)
            self.cue(tr, t, {"uz": "stek qaysi qavslar", "en": "the stack remembers"})
            for i, s in enumerate(N["nest_stacks"]):
                new = stack_column(s) if s else VGroup()
                if s:
                    new.move_to([4.2, floor.get_top()[1] + new.height / 2, 0])
                self.remove(col)
                col = new
                self.add(col)
                self.play(cur.animate.move_to(text_[i]), run_time=0.2)
        self.clear_all()

        # 107: the state is a pair (machine state, stack top); the allowed set is a lookup from the pair
        pair = VGroup(MathTex("(", font_size=60), chip(label("m7l2_machine_state"), color=RLBLUE, size=22), MathTex(",", font_size=60),
                      chip(label("m7l2_stack_top"), color=RLORANGE, size=22), MathTex(")", font_size=60)).arrange(RIGHT, buff=0.2)
        pair.move_to(UP * 1.3)
        ps = txt(label("index"), size=24, color=GREY_B).next_to(pair, UP, buff=0.4)
        arrow = Arrow(pair.get_bottom(), pair.get_bottom() + DOWN * 1.2, color=HILITE)
        allowed = chip(label("m7l2_allowed_set"), color=GOOD, size=26).next_to(arrow, DOWN, buff=0.1)
        with self.say("14.107") as (tr, t):
            self.cue(tr, t, {"uz": "Indeks gʻoyasi", "en": "The index idea"})
            self.play(FadeIn(ps), run_time=0.5)
            self.cue(tr, t, {"uz": "Endi holat juftlikdan", "en": "The state is now a pair"})
            self.play(FadeIn(pair), run_time=0.8)
            self.cue(tr, t, {"uz": "Ruxsat etilgan toʻplam yana", "en": "The allowed set is again"})
            self.play(GrowArrow(arrow), FadeIn(allowed), run_time=0.8)
        self.clear_all()

        # 108: grammar-guided sampling: libraries take a grammar and give back a mask
        gram = node(label("m7l2_grammar"), color=RLBLUE, width=2.6)
        lib1 = VGroup(mono(label("m7l2_scr_llama_cpp"), size=24), mono(label("m7l2_scr_gbnf"), size=20, color=GREY_B)).arrange(DOWN, buff=0.15)
        lib2 = mono(label("m7l2_scr_outlines"), size=24)
        libs = VGroup(*[VGroup(SurroundingRectangle(x, buff=0.25, corner_radius=0.1, color=HILITE, stroke_width=3), x) for x in (lib1, lib2)]
                      ).arrange(DOWN, buff=0.4)
        maskn = node(label("m7l2_mask"), color=GOOD, width=2.4)
        row = VGroup(gram, libs, maskn).arrange(RIGHT, buff=1.4).move_to(UP * 0.4)
        a1 = Arrow(gram.get_right(), libs.get_left(), buff=0.1, color=WHITE)
        a2 = Arrow(libs.get_right(), maskn.get_left(), buff=0.1, color=WHITE)
        gs = txt(label("m7l2_grammar_sampling"), size=28, color=HILITE, weight=BOLD).move_to(UP * 2.9)
        with self.say("14.108") as (tr, t):
            self.cue(tr, t, {"uz": "Amalda buni", "en": "In practice we call this"})
            self.play(FadeIn(gs), run_time=0.6)
            self.cue(tr, t, {"uz": "Bir nechta ochiq", "en": "Several open libraries"})
            self.play(FadeIn(gram), FadeIn(libs), GrowArrow(a1), run_time=0.9)
            self.cue(tr, t, {"uz": "niqobni qaytaradi", "en": "give back a mask"})
            self.play(GrowArrow(a2), FadeIn(maskn), run_time=0.7)
        self.clear_all()

        # 109: pause
        card = pause([label("m7l2_pause_depth")]).move_to(UP * 1.0)
        deep = mono("{{{{ … }}}}", size=34).move_to(DOWN * 1.8)
        with self.say("14.109") as (tr, t):
            self.play(FadeIn(card), FadeIn(deep), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 110: next: what constraining does not fix
        q = VGroup(txt(label("m7l2_level_constrain"), size=40, weight=BOLD, color=HILITE),
                   cross(0.45)).arrange(RIGHT, buff=0.4)
        with self.say("14.110") as (tr, t):
            self.play(FadeIn(q), run_time=0.7)
        self.clear_all()


SCENES = ["S14Grammar"]
