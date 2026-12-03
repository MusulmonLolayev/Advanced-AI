"""Module 7, Lecture 2, section 13 (Part 1) — the automaton and the index (Willard and Louf). Lines 13.94-13.103.
Numbers: N["willard_year"] = 2023; N["dfa_allowed"], N["dfa_walk"], N["toy_index"] (the identifier's automaton, the
state sequence of walking "182", and the index of a six-token toy vocabulary); capture_l02.py, tested in test_l02.py
(Automaton). The time-versus-vocabulary sketch (101) has no numbers: it is labelled as a sketch of the idea."""
from m7_lecture02_kit import *

STATES = list(C.DFA)


def shown(tok):
    return tok.replace(" ", "␣")


def tchip(tok, color=GOOD, size=20, pad=0.15):
    """A token in a small rounded box, in monospace (a leading space shown as a mark)."""
    t = mono(shown(tok), size=size)
    return VGroup(SurroundingRectangle(t, buff=pad, corner_radius=0.1, color=color, stroke_width=3), t)


def automaton(scale=1.0):
    """q0 -"-> q1 -digit-> q2 -"-> q3, a loop on q2 (digit); q3 double-ringed. Returns (group, circles, edges, loop)."""
    xs = [-4.5, -1.5, 1.5, 4.5]
    circles = []
    for q, x in zip(STATES, xs):
        c = Circle(radius=0.5, stroke_color=GOOD if q == C.DFA_ACCEPT else RLBLUE, stroke_width=3, fill_color="#1e1e24", fill_opacity=1)
        c.move_to([x, 0, 0])
        tag = MathTex(f"q_{q[1]}", font_size=34).move_to(c)
        g = VGroup(c, tag)
        if q == C.DFA_ACCEPT:
            g.add(Circle(radius=0.4, stroke_color=GOOD, stroke_width=3).move_to(c))
        circles.append(g)
    labs = ['"', "digit", '"']
    edges = VGroup()
    for i in range(3):
        a = Arrow(circles[i][0].get_right(), circles[i + 1][0].get_left(), buff=0.05, color=WHITE, stroke_width=3)
        lab = (mono('"', size=26) if labs[i] == '"' else txt(label("m7l2_digit"), size=22)).next_to(a, UP, buff=0.12)
        edges.add(VGroup(a, lab))
    top = circles[2][0].get_top()
    loop = Arc(radius=0.38, start_angle=PI * 1.15, angle=-PI * 1.3, color=WHITE, stroke_width=3).move_arc_center_to(top + UP * 0.38)
    loop.add_tip(tip_length=0.15)
    loop_lab = txt(label("m7l2_digit"), size=22).next_to(loop, UP, buff=0.1)
    return VGroup(*circles, edges, loop, loop_lab).scale(scale), circles, edges, VGroup(loop, loop_lab)


class S13Automaton(Scene7):
    def construct(self):
        self.section_card(13)
        # 94: Willard and Louf: the text so far is a state; each vocabulary token is a legal edge out of it, or not
        who = VGroup(txt(label("m7l2_scr_willard_louf"), size=30, weight=BOLD, color=HILITE), MathTex(f"{N['willard_year']}", font_size=40)
                     ).arrange(RIGHT, buff=0.4).move_to(UP * 3.0)
        text_ = mono(C.PREFIX, size=24).move_to(LEFT * 4.6 + UP * 0.5)
        st = VGroup(Circle(radius=0.5, stroke_color=RLBLUE, stroke_width=3), MathTex("q", font_size=34)).move_to(LEFT * 1.0 + UP * 0.5)
        tstate = txt(label("state"), size=20, color=GREY_B).next_to(st, DOWN, buff=0.3)
        arrow0 = Arrow(text_.get_right(), st.get_left(), buff=0.1, color=WHITE)
        legal = set(N["toy_index"]["q2"])
        outs = VGroup()
        for i, tok in enumerate(C.TOY_VOCAB):
            ok = tok in legal
            tgt = tchip(tok, GOOD if ok else RLRED, size=22).move_to([4.6, 2.4 - 0.9 * i, 0])
            arr = Arrow(st.get_right(), tgt.get_left(), buff=0.08, color=GOOD if ok else RLRED, stroke_width=3)
            outs.add(VGroup(arr, tgt))
        legl = txt(label("m7l2_legal_edge"), size=20, color=GOOD).move_to([6.0, -2.9, 0])
        with self.say("13.94") as (tr, t):
            self.cue(tr, t, {"uz": "Villard va Luf", "en": "Willard and Louf"})
            self.play(FadeIn(who), run_time=0.6)
            self.cue(tr, t, {"uz": "Hozirgacha yozilgan", "en": "The text written so far"})
            self.play(FadeIn(text_), FadeIn(arrow0), FadeIn(st), FadeIn(tstate), run_time=0.9)
            self.cue(tr, t, {"uz": "lugʻatdagi har bir token", "en": "each token in the vocabulary"})
            self.play(LaggedStart(*[FadeIn(o) for o in outs], lag_ratio=0.2), run_time=1.8)
        self.clear_all()

        # 95: a finite-state machine: states and the edges that link them
        a, b, c = [Circle(radius=0.45, stroke_color=RLBLUE, stroke_width=3) for _ in range(3)]
        mini = VGroup(a, b, c).arrange(RIGHT, buff=1.6).move_to(UP * 0.6)
        e1 = Arrow(a.get_right(), b.get_left(), buff=0.05, color=WHITE)
        e2 = Arrow(b.get_right(), c.get_left(), buff=0.05, color=WHITE)
        ls = txt(label("state"), size=24, color=RLBLUE).next_to(b, UP, buff=0.5)
        le = txt(label("m7l2_edge"), size=24, color=HILITE).next_to(e2, DOWN, buff=0.4)
        here = Dot(a.get_center(), color=HILITE, radius=0.14)
        with self.say("13.95") as (tr, t):
            self.cue(tr, t, {"uz": "Chekli avtomat", "en": "A finite-state machine"})
            self.play(FadeIn(mini), FadeIn(ls), run_time=0.7)
            self.play(GrowArrow(e1), GrowArrow(e2), FadeIn(le), run_time=0.7)
            self.cue(tr, t, {"uz": "Agar qaysi holatda", "en": "If we know which state"})
            self.play(FadeIn(here), run_time=0.4)
            self.play(here.animate.move_to(b.get_center()), run_time=0.6)
            self.play(here.animate.move_to(c.get_center()), run_time=0.6)
        self.clear_all()

        # 96: the machine for an article identifier, walked on "182"
        grp, circles, edges, loop = automaton()
        grp.move_to(UP * 0.5)
        acc = txt(label("m7l2_accepting"), size=20, color=GOOD).next_to(circles[3], DOWN, buff=0.4)
        walk = N["dfa_walk"]
        word = mono(C.WALKED, size=30).move_to(DOWN * 1.3)
        dot = Dot(circles[0][0].get_center(), color=HILITE, radius=0.13)
        with self.say("13.96") as (tr, t):
            self.cue(tr, t, {"uz": "Keling, chizmaga qaraylik", "en": "Let's look at the diagram"})
            self.play(FadeIn(VGroup(*circles)), run_time=0.7)
            self.cue(tr, t, {"uz": "Qoʻshtirnoq bizni", "en": "A quote takes us"})
            self.play(FadeIn(edges[0]), FadeIn(dot), run_time=0.6)
            self.play(dot.animate.move_to(circles[1][0].get_center()), run_time=0.6)
            self.play(FadeIn(edges[1]), run_time=0.4)
            self.play(dot.animate.move_to(circles[2][0].get_center()), run_time=0.6)
            self.cue(tr, t, {"uz": "Uchinchi holatda", "en": "In the third state"})
            self.play(FadeIn(loop), run_time=0.6)
            self.play(FadeIn(edges[2]), FadeIn(acc), run_time=0.6)
            self.play(dot.animate.move_to(circles[3][0].get_center()), run_time=0.6)
            self.cue(tr, t, {"uz": "Yaʼni kamida", "en": "That is, at least"})
            self.play(Indicate(loop, color=HILITE), run_time=0.5)
        # 97: the allowed set in the third state, every time the machine returns
        self.play(FadeOut(acc), FadeOut(dot), run_time=0.3)
        allowed = VGroup(chip(label("m7l2_digit"), color=GOOD, size=22), tchip('"', GOOD, 26)).arrange(RIGHT, buff=0.4)
        assert N["dfa_allowed"]["q2"] == ['"', "digit"]
        allowed.move_to(DOWN * 1.9)
        ring = SurroundingRectangle(circles[2][0], buff=0.12, color=HILITE, stroke_width=4)
        with self.say("13.97") as (tr, t):
            self.cue(tr, t, {"uz": "Uchinchi holatda ruxsat", "en": "In the third state"})
            self.play(Create(ring), FadeIn(allowed), run_time=0.8)
            self.cue(tr, t, {"uz": "Avtomat shu holatga", "en": "Every time the machine returns"})
            self.play(Indicate(loop, color=HILITE), Indicate(allowed, color=HILITE), run_time=0.9)
        self.clear_all()

        # 98: the naive way: test every token of the huge vocabulary against the rule, every step
        grid = VGroup(*[Square(0.2, stroke_width=1, stroke_color=GREY_B, fill_color=RLBLUE, fill_opacity=0.5)
                        for _ in range(26 * 8)]).arrange_in_grid(8, 26, buff=0.08).move_to(UP * 0.8)
        nv = txt(label("m7l2_naive"), size=26, weight=BOLD, color=RLRED).next_to(grid, UP, buff=0.4)
        with self.say("13.98") as (tr, t):
            self.cue(tr, t, {"uz": "Eng sodda yoʻl", "en": "The naive way"})
            self.play(FadeIn(nv), FadeIn(grid), run_time=0.8)
            self.cue(tr, t, {"uz": "Lugʻat esa", "en": "And the vocabulary"})
            self.play(LaggedStart(*[c.animate.set_fill(HILITE, opacity=0.9) for c in grid[::3]], lag_ratio=0.01), run_time=1.5)
        self.clear_all()

        # 99: their idea: compute the allowed set once per state; the mask is a lookup
        rows = VGroup()
        for q in STATES:
            toks = N["toy_index"][q]
            right = (VGroup(*[tchip(tk) for tk in toks]).arrange(RIGHT, buff=0.2) if toks
                     else MathTex(r"\varnothing", font_size=36, color=GREY_B))
            rows.add(VGroup(MathTex(f"q_{q[1]}", font_size=34), right).arrange(RIGHT, buff=0.8, aligned_edge=ORIGIN))
        for r in rows:
            r[1].next_to(r[0], RIGHT, buff=0.8)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(LEFT * 1.0 + DOWN * 0.1)
        once = txt(label("m7l2_allowed_set"), size=24, color=HILITE).move_to(UP * 2.9)
        looku = txt(label("m7l2_lookup"), size=24, color=GOOD).move_to(DOWN * 2.8)
        sel = SurroundingRectangle(rows[2], buff=0.15, color=HILITE, stroke_width=3)
        with self.say("13.99") as (tr, t):
            self.cue(tr, t, {"uz": "ruxsat etilgan toʻplam faqat", "en": "the allowed set depends only"})
            self.play(FadeIn(once), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.25), run_time=1.6)
            self.cue(tr, t, {"uz": "Generatsiya paytida", "en": "At generation time"})
            self.play(Create(sel), FadeIn(looku), run_time=0.8)
        self.clear_all()

        # 100: the index at the back of a book, beside the state -> set table
        book = VGroup(RoundedRectangle(corner_radius=0.1, width=3.0, height=3.6, stroke_color=GREY_B, stroke_width=3, fill_color="#26262c", fill_opacity=1))
        for i in range(8):
            book.add(Line([-1.0, 1.4 - 0.4 * i, 0], [1.0 - (0.4 if i % 2 else 0.0), 1.4 - 0.4 * i, 0], color=GREY_D, stroke_width=3))
        book.move_to(LEFT * 3.8 + UP * 0.3)
        hit = Line([-1.0, 0.2, 0], [0.4, 0.2, 0], color=HILITE, stroke_width=6).move_to(book[3].get_center())
        bl = txt(label("index"), size=22, color=GREY_B).next_to(book, DOWN, buff=0.4)
        mini_rows = VGroup(*[VGroup(MathTex(f"q_{q[1]}", font_size=30), Arrow(LEFT * 0.4, RIGHT * 0.4, color=WHITE),
                                    MathTex(r"\{\ldots\}", font_size=30, color=GOOD)).arrange(RIGHT, buff=0.3) for q in STATES]
                            ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(RIGHT * 3.2 + UP * 0.3)
        tl = txt(label("m7l2_allowed_set"), size=22, color=GREY_B).next_to(mini_rows, DOWN, buff=0.45)
        both = Arrow(book.get_right(), mini_rows.get_left() + LEFT * 0.3, buff=0.15, color=HILITE)
        with self.say("13.100") as (tr, t):
            self.cue(tr, t, {"uz": "Kitobning oxiridagi", "en": "Think of the index"})
            self.play(FadeIn(book), FadeIn(bl), run_time=0.7)
            self.cue(tr, t, {"uz": "Biror soʻzni topish", "en": "To find a word"})
            self.play(Create(hit), run_time=0.7)
            self.cue(tr, t, {"uz": "Bu yerda ham xuddi shunday", "en": "This is the same"})
            self.play(FadeIn(mini_rows), FadeIn(tl), GrowArrow(both), run_time=1.0)
        self.clear_all()

        # 101: the extra time stops growing with the vocabulary (a sketch of the idea); the outlines library
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 10, 1], x_length=7.0, y_length=3.6, tips=False,
                  axis_config={"include_ticks": False, "include_numbers": False}).move_to(LEFT * 1.8 + UP * 0.3)
        naive = ax.plot(lambda x: 0.9 * x + 0.3, x_range=[0, 10], color=RLRED)
        flat = ax.plot(lambda x: 1.2, x_range=[0, 10], color=GOOD)
        xl = txt(label("m7l2_vocab_size"), size=22, color=GREY_B).next_to(ax.x_axis, DOWN, buff=0.3)
        yl = txt(label("m7l2_extra_time"), size=22, color=GREY_B).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.3)
        nl1 = txt(label("m7l2_naive"), size=22, color=RLRED).next_to(ax.c2p(10, 9.3), LEFT, buff=0.2)
        nl2 = txt(label("m7l2_with_index"), size=22, color=GOOD).next_to(ax.c2p(10, 1.2), UP, buff=0.2).shift(LEFT * 1.2)
        sk = txt(label("hypothetical"), size=18, color=GREY_B).to_edge(DOWN, buff=SAFE + 0.9)
        lib = tchip(label("m7l2_scr_outlines"), HILITE, 24, 0.2).move_to(RIGHT * 5.0 + UP * 0.3)
        with self.say("13.101") as (tr, t):
            self.cue(tr, t, {"uz": "Natijada qoʻshimcha", "en": "As a result the extra time"})
            self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(sk), run_time=0.8)
            self.play(Create(naive), FadeIn(nl1), Create(flat), FadeIn(nl2), run_time=1.2)
            self.cue(tr, t, {"uz": "Bu gʻoya autlaynz", "en": "This idea is implemented"})
            self.play(FadeIn(lib, shift=LEFT * 0.2), run_time=0.6)
        self.clear_all()

        # 102: pause: the allowed set in the second and the third state
        grp, circles, edges, loop = automaton(0.8)
        grp.move_to(UP * 1.2)
        q1 = txt("?", size=48, weight=BOLD, color=HILITE).next_to(circles[1], DOWN, buff=0.4)
        q2 = txt("?", size=48, weight=BOLD, color=HILITE).next_to(circles[2], DOWN, buff=0.4)
        card = pause([label("m7l2_pause_states")]).move_to(DOWN * 1.7)
        card = fit(card, 12.0)
        with self.say("13.102") as (tr, t):
            self.play(FadeIn(grp), FadeIn(q1), FadeIn(q2), FadeIn(card), run_time=0.7)
        self.hands_on()
        self.clear_all()

        # 103: but JSON is not always this simple: it nests
        nest = mono(C.NEST, size=34).move_to(UP * 0.4)
        with self.say("13.103") as (tr, t):
            self.play(FadeIn(nest), run_time=0.8)
            self.play(Indicate(nest, color=HILITE, scale_factor=1.05), run_time=0.8)
        self.clear_all()


SCENES = ["S13Automaton"]
