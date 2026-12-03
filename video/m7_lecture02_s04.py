"""Module 7, Lecture 2, section 4 (Part 0) — an enum beats a sentence. Lines 4.24-4.31.
Numbers: N["spellings"] (four, one recognised; N["spellings_en"]: three in English), N["articles"] (581, the pause hint); m7/capture_l02.py."""
from m7_lecture02_kit import *

SPELLINGS = C.SPELLINGS if LANG == "uz" else C.SPELLINGS_EN       # (UK: the kit swaps in the two laws' names)       # English names three: no "Mehnat kodeksi"
N_SPELL = N["spellings"] if LANG == "uz" else N["spellings_en"]
ENUM = fill(label("m7l2_scr_enum"), docs=", ".join(chr(34) + d + chr(34) for d in C.DOCS_SHOWN))


class S04Enum(Scene7):
    def construct(self):
        self.section_card(4)
        # 24: the rule: move what we can out of prose and into the type
        prose = slip(label("m7l2_scr_please_one_of"), width=5.4, size=22)
        typ = code([ENUM], size=22, color=GOOD)
        row = fit(VGroup(prose, Arrow(LEFT * 0.6, RIGHT * 0.6, color=HILITE), typ).arrange(RIGHT, buff=0.4), 12.0).move_to(UP * 0.4)
        no_, yes_ = cross(0.25).next_to(prose, DOWN, buff=0.5), tick(0.25).next_to(typ, DOWN, buff=0.5)
        with self.say("4.24") as (tr, t):
            self.cue(tr, t, {"uz": "nimani matndan", "en": "whatever we can move"})
            self.play(FadeIn(prose), run_time=0.6)
            self.play(FadeIn(row[1]), FadeIn(typ), run_time=0.7)
            self.cue(tr, t, {"uz": "modelga taxmin", "en": "we do not make"})
            self.play(FadeIn(no_), FadeIn(yes_), Indicate(typ, color=GOOD, scale_factor=1.04), run_time=0.7)
        self.clear_all()

        # 25: a free string: four spellings of one document, the lookup knows one
        field = code([label("m7l2_scr_code_type_string")], size=26)
        field.move_to(UP * 2.6)
        names = VGroup(*[mono(f'"{s}"', size=26) for s in SPELLINGS]).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        names.move_to(LEFT * 3.0 + DOWN * 0.3)
        marks = VGroup(*[(tick() if s == C.KNOWN_SPELLING else cross()).next_to(n, RIGHT, buff=0.4)
                         for s, n in zip(SPELLINGS, names)])
        lookup = node(label("m7l2_our_lookup"), color=GOOD, width=3.0).move_to(RIGHT * 3.6 + DOWN * 0.3)
        arrows = VGroup(*[Arrow(m.get_right(), lookup.get_left(), buff=0.15, stroke_width=3,
                                color=GOOD if s == C.KNOWN_SPELLING else RLRED)
                          for s, m in zip(SPELLINGS, marks)])
        tally = tagged(f"{N_SPELL - N['spellings_known']}/{N_SPELL}", label("m7l2_missed"), size=28,
                       value_color=RLRED, value_weight=BOLD).move_to(DOWN * 2.6)
        with self.say("4.25") as (tr, t):
            self.play(FadeIn(field), run_time=0.5)
            self.cue(tr, t, {"uz": "toʻrt xil yozadi", "en": "several ways"})
            self.play(LaggedStart(*[FadeIn(n) for n in names], lag_ratio=0.25), run_time=1.2)
            self.cue(tr, t, {"uz": "faqat bittasini taniydi", "en": "recognises only one"})
            self.play(FadeIn(lookup), run_time=0.4)
            for s, n, m, a in zip(SPELLINGS, names, marks, arrows):
                self.play(FadeIn(m), GrowArrow(a), n.animate.set_color(GOOD if s == C.KNOWN_SPELLING else RLRED), run_time=0.4)
            self.cue(tr, t, {"uz": "uchtasini topa olmaydi", "en": "misses"})
            self.play(FadeIn(tally), run_time=0.5)
        self.clear_all()

        # 26: with the list: only exact identifiers are legal
        field2 = code([ENUM], size=28, color=GOOD).move_to(UP * 1.8)
        ids = VGroup(*[chip(d, color=GOOD, size=26) for d in C.DOCS_SHOWN]).arrange(RIGHT, buff=0.4).move_to(DOWN * 0.2)
        banned = VGroup(*[mono(f'"{s}"', size=22, color=GREY_D) for s in SPELLINGS]).arrange(RIGHT, buff=0.5)
        banned.move_to(DOWN * 1.8)
        strikes = VGroup(*[Line(b.get_left(), b.get_right(), color=RLRED, stroke_width=4) for b in banned])
        with self.say("4.26") as (tr, t):
            self.play(FadeIn(field2), run_time=0.5)
            self.cue(tr, t, {"uz": "faqat aniq identifikatorlar", "en": "only the exact identifiers"})
            self.play(LaggedStart(*[FadeIn(i) for i in ids], lag_ratio=0.3), run_time=0.9)
            self.play(FadeIn(banned), Create(strikes), run_time=0.8)
            self.cue(tr, t, {"uz": "Keyingi qismda", "en": "In the next part"})
            self.play(Indicate(field2, color=HILITE, scale_factor=1.03), Indicate(strikes, color=RLRED), run_time=0.7)
        self.clear_all()

        # 27: two rules, side by side
        r1 = VGroup(txt(label("lecture_1"), size=28), txt(label("m7l2_rule_arg"), size=30, weight=BOLD, color=GREY_A)
                    ).arrange(DOWN, buff=0.25)
        r2 = VGroup(txt(label("today"), size=28), txt(label("m7l2_rule_list"), size=30, weight=BOLD, color=HILITE)
                    ).arrange(DOWN, buff=0.25)
        both = VGroup(r1, r2).arrange(DOWN, buff=0.8).move_to(UP * 0.9)
        closed = code([ENUM], size=24, color=GOOD).move_to(DOWN * 2.1)
        with self.say("4.27") as (tr, t):
            self.cue(tr, t, {"uz": "Birinchi maʼruzada qoida", "en": "In the first lecture the rule"})
            self.play(FadeIn(r1, shift=UP * 0.2), run_time=0.6)
            self.cue(tr, t, {"uz": "Bugungi qoida esa", "en": "Today's rule"})
            self.play(FadeIn(r2, shift=UP * 0.2), run_time=0.6)
            self.cue(tr, t, {"uz": "Umuman", "en": "More generally"})
            self.play(FadeIn(closed), run_time=0.5)
        self.clear_all()

        # 28: the list is documentation too
        sch = code([ENUM], size=24, color=GOOD)
        mdl = node(label("model"), color=THINK, width=2.2)
        VGroup(sch, Arrow(LEFT * 0.5, RIGHT * 0.5, color=WHITE), mdl).arrange(RIGHT, buff=0.4).move_to(UP * 0.5)
        doc = chip(label("m7l2_documentation"), color=HILITE, size=24).next_to(sch, UP, buff=0.5)
        with self.say("4.28") as (tr, t):
            self.play(FadeIn(sch), FadeIn(mdl), run_time=0.7)
            self.cue(tr, t, {"uz": "Model qaysi qiymatlar", "en": "The model reads"})
            self.play(GrowArrow(Arrow(sch.get_right(), mdl.get_left(), buff=0.1, color=WHITE)), run_time=0.6)
            self.play(FadeIn(doc), Indicate(sch, color=HILITE, scale_factor=1.04), run_time=0.6)
        self.clear_all()

        # 29: a request in the prompt vs a rule in the schema
        left = VGroup(txt(label("m7l2_request"), size=30, weight=BOLD, color=RLRED),
                      slip(label("m7l2_scr_please_one_of"), width=4.4, size=20)).arrange(DOWN, buff=0.4)
        right = VGroup(txt(label("m7l2_rule"), size=30, weight=BOLD, color=GOOD), code([ENUM], size=18, color=GOOD)
                       ).arrange(DOWN, buff=0.4)
        fit(VGroup(left, right).arrange(RIGHT, buff=0.8), 12.0).move_to(UP * 0.4)
        sep = Line(UP * 1.8, DOWN * 1.2, color=GREY_D).move_to((left.get_right() + right.get_left()) / 2)
        with self.say("4.29") as (tr, t):
            self.cue(tr, t, {"uz": "Odatiy xato", "en": "A typical mistake"})
            self.play(FadeIn(left, shift=RIGHT * 0.2), run_time=0.7)
            self.cue(tr, t, {"uz": "Bu baribir iltimos", "en": "That is still a request"})
            self.play(Indicate(left[0], color=RLRED), run_time=0.6)
            self.cue(tr, t, {"uz": "Sxemadagi roʻyxat esa", "en": "A list in the schema"})
            self.play(Create(sep), FadeIn(right, shift=LEFT * 0.2), run_time=0.7)
        self.clear_all()

        # 30: pause, with the hint: 581 articles
        card = pause([label("m7l2_pause_enum_tool")])
        hint = tagged(N["articles"], label("m7_articles"), size=34, value_color=HILITE, value_weight=BOLD)
        hint = VGroup(txt(label("m7l2_hint"), size=26, color=GREY_B), hint).arrange(RIGHT, buff=0.3).next_to(card, DOWN, buff=0.7)
        with self.say("4.30") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
            self.cue(tr, t, {"uz": "Kichik bir ishora", "en": "A hint"})
            self.play(FadeIn(hint), run_time=0.5)
        self.hands_on()
        self.clear_all()

        # 31: next: how does the model understand a schema
        q = VGroup(code([label("m7l2_scr_q_search")], size=30, color=GOOD), Arrow(LEFT * 0.5, RIGHT * 0.5, color=WHITE),
                   txt("?", size=56, weight=BOLD, color=HILITE), node(label("model"), color=THINK, width=2.2)
                   ).arrange(RIGHT, buff=0.4)
        with self.say("4.31") as (tr, t):
            self.play(FadeIn(q), run_time=0.8)
        self.clear_all()


SCENES = ["S04Enum"]
