"""Module 7, Lecture 2, section 6 (Part 0) — Gorilla: why train around the retriever. Lines 6.40-6.47.
Numbers: N["q2_cited_no_tools"], N["q2_cited_with_tools"] (the two recorded under-18 runs; test_l02.py).
APIBench's counts (N["apibench_total"] etc.) are stored and tested but not shown: line 41 does not say them."""
from m7_lecture02_kit import *


def cited_chips(ids, bad=None, good=None):
    out = VGroup()
    for i in ids:
        col = RLRED if i == bad else GOOD if i == good else GREY_B
        out.add(chip(fill(label("m7l2_scr_art"), id=i), color=col, size=26 if len(ids) <= 2 else 18, pad=0.2 if len(ids) <= 2 else 0.12))
    return out.arrange(RIGHT, buff=0.3 if len(ids) <= 2 else 0.18)


class S06Gorilla(Scene7):
    def construct(self):
        self.section_card(6)
        # 40: an API as it stood on training day; a rename silently breaks the memorised call
        old = code([label("m7l2_scr_api_old")], size=30)
        new = code([label("m7l2_scr_api_new")], size=30, color=GOOD)
        train = VGroup(txt(label("m7l2_training_day"), size=24, color=GREY_B), old).arrange(DOWN, buff=0.3)
        today = VGroup(txt(label("today"), size=24, color=GREY_B), new).arrange(DOWN, buff=0.3)
        both = VGroup(train, today).arrange(RIGHT, buff=2.0).move_to(UP * 1.0)
        shape = hypo(both, pad=0.4)
        silent = cross(0.3).next_to(old, RIGHT, buff=0.3)
        with self.say("6.40") as (tr, t):
            self.cue(tr, t, {"uz": "modelni biror dasturiy", "en": "if we train a model on an API"})
            self.play(FadeIn(shape), run_time=0.8)
            self.cue(tr, t, {"uz": "Dasturiy interfeyslar esa", "en": "APIs change"})
            self.play(Indicate(new, color=HILITE), run_time=0.7)
            self.cue(tr, t, {"uz": "yodlangan chaqiruv jimgina", "en": "the memorised call"})
            self.play(old.animate.set_color(RLRED), FadeIn(silent), run_time=0.7)
        self.clear_all()

        # 41: the test set, shown once by name
        name = txt(label("m7l2_scr_apibench"), size=56, weight=BOLD, color=HILITE)
        sub = code([label("m7l2_scr_api_new")], size=30, color=GREY_A).next_to(name, DOWN, buff=0.6)
        with self.say("6.41") as (tr, t):
            self.cue(tr, t, {"uz": "alohida sinov", "en": "a separate test set"})
            self.play(FadeIn(name, scale=0.9), run_time=0.7)
            self.cue(tr, t, {"uz": "har biri aynan", "en": "each must be written exactly"})
            self.play(FadeIn(sub), run_time=0.6)
        self.clear_all()

        # 42: during training the retrieved doc goes into the prompt: read, not recall
        doc = node(label("m7l2_documentation"), color=GREY_B, width=3.0)
        pr = node(label("prompt"), color=RLBLUE, width=2.4)
        mdl = node(label("model"), color=THINK, width=2.4)
        row = VGroup(doc, Arrow(LEFT * 0.4, RIGHT * 0.4, color=WHITE), pr, Arrow(LEFT * 0.4, RIGHT * 0.4, color=WHITE), mdl
                     ).arrange(RIGHT, buff=0.3).move_to(UP * 1.0)
        row.move_to(UP * 0.3)
        with self.say("6.42") as (tr, t):
            self.cue(tr, t, {"uz": "oʻqitish paytida ham", "en": "during training we also"})
            self.play(FadeIn(row), run_time=0.9)
            self.cue(tr, t, {"uz": "uni oʻqishni oʻrganadi", "en": "to read the document"})
            self.play(Indicate(row[0], color=GOOD, scale_factor=1.06), Indicate(row[2], color=GOOD, scale_factor=1.06),
                      run_time=0.8)
            self.cue(tr, t, {"uz": "Agar sinov paytida", "en": "If the document changes"})
            self.play(Indicate(doc, color=HILITE), Indicate(row[1], color=HILITE), run_time=0.8)
        self.clear_all()

        # 43: Lecture 1's conclusion, from the two recorded under-18 runs
        no = cited_chips(N["q2_cited_no_tools"], bad=FACT["bad_cite"])
        yes = cited_chips(N["q2_cited_with_tools"], good=FACT["minors"])
        left = VGroup(txt(label("m7_no_tools"), size=26, color=RLRED), no).arrange(DOWN, buff=0.4)
        right = VGroup(txt(label("m7_with_tools"), size=26, color=GOOD), yes).arrange(DOWN, buff=0.4)
        both = VGroup(left, right).arrange(RIGHT, buff=1.6).move_to(UP * 0.7)
        src = txt(label("m7_real_run"), size=20, color=GREY_B).to_edge(DOWN, buff=SAFE + 0.9)
        with self.say("6.43") as (tr, t):
            self.cue(tr, t, {"uz": "Bu bizga birinchi", "en": "This recalls"})
            self.play(FadeIn(left[0]), FadeIn(right[0]), FadeIn(src), run_time=0.6)
            self.cue(tr, t, {"uz": "Vositalarsiz model", "en": "Without tools"})
            self.play(FadeIn(left[1], shift=RIGHT * 0.2), run_time=0.8)
            self.cue(tr, t, {"uz": "Hujjatni oʻqigan agent", "en": "The agent that read"})
            self.play(FadeIn(right[1], shift=LEFT * 0.2), run_time=0.8)
        self.clear_all()

        # 44: AST matching: call -> tree -> compared with the reference sub-tree; a plausible invented API is wrong
        def tree(root, leaves, color):
            r = chip(root, color=color, size=20)
            ls = VGroup(*[chip(x, color=color, size=18) for x in leaves]).arrange(RIGHT, buff=0.25)
            ls.next_to(r, DOWN, buff=0.7)
            lines = VGroup(*[Line(r.get_bottom(), l.get_top(), color=GREY_B, stroke_width=2) for l in ls])
            return VGroup(r, ls, lines)
        leaves = [label("m7l2_scr_api_arg_length"), label("m7l2_scr_api_arg_3")]
        got = tree(label("m7l2_scr_api_convert"), leaves, GOOD).move_to(LEFT * 3.3 + UP * 0.4)
        ref = tree(label("m7l2_scr_api_convert"), leaves, GREY_B).move_to(RIGHT * 3.3 + UP * 0.4)
        fake = tree(label("m7l2_scr_api_transmogrify"), leaves, RLRED).move_to(LEFT * 3.3 + UP * 0.4)
        eq = txt("=", size=44).move_to(UP * 0.2)
        titles = VGroup(txt(label("m7l2_written_call"), size=22, color=GREY_B).next_to(got, UP, buff=0.4),
                        txt(label("m7l2_reference"), size=22, color=GREY_B).next_to(ref, UP, buff=0.4))
        with self.say("6.44") as (tr, t):
            self.cue(tr, t, {"uz": "sintaksis daraxtiga", "en": "turned into a syntax tree"})
            self.play(FadeIn(got), FadeIn(titles[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "etalon daraxtning", "en": "the matching sub-tree"})
            self.play(FadeIn(ref), FadeIn(titles[1]), FadeIn(eq), run_time=0.7)
            self.cue(tr, t, {"uz": "Mavjud boʻlmagan", "en": "An API that does not exist"})
            self.play(FadeOut(got), FadeIn(fake), eq.animate.become(txt("≠", size=44, color=RLRED).move_to(eq)), run_time=0.8)
            self.play(Indicate(fake, color=RLRED, scale_factor=1.05), run_time=0.5)
        self.clear_all()

        # 45: their fine-tuned model beats a leading closed model (no number is said, none is shown)
        a = node(label("m7l2_their_model"), color=GOOD, width=3.6)
        b = node(label("m7l2_closed_model"), color=GREY_B, width=3.6)
        vs = txt(">", size=60, color=HILITE)
        row = VGroup(a, vs, b).arrange(RIGHT, buff=0.6).move_to(UP * 0.5)
        what = txt(label("m7l2_scr_apibench"), size=30, color=HILITE).next_to(row, DOWN, buff=0.7)
        with self.say("6.45") as (tr, t):
            self.play(FadeIn(row), run_time=0.8)
            self.play(FadeIn(what), run_time=0.5)
        self.clear_all()

        # 46: pause
        card = pause([label("m7l2_pause_law_changes")])
        with self.say("6.46") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 47: next: one call after another, or all at once
        seq = VGroup(*[chip(label("call"), color=GOOD, size=22) for _ in range(3)]).arrange(RIGHT, buff=0.5)
        par = VGroup(*[chip(label("call"), color=GOOD, size=22) for _ in range(3)]).arrange(DOWN, buff=0.25)
        both = VGroup(seq, txt("?", size=56, weight=BOLD, color=HILITE), par).arrange(RIGHT, buff=1.0).move_to(UP * 0.3)
        with self.say("6.47") as (tr, t):
            self.play(FadeIn(both), run_time=0.8)
        self.clear_all()


SCENES = ["S06Gorilla"]
