"""Module 7, Lecture 2, section 12 (Part 1) — constrained decoding. Lines 12.84-12.93.
Numbers: N["candidate_scores"] (the slide's five candidate tokens, their scores, and the score after masking: the
survivors keep theirs, the rest are -inf), N["masks"] (the mask after `"` and after `"18`) -- capture_l02.py, tested in
test_l02.py (ConstrainedDecoding, Automaton). Bar heights are a layout choice (score + 5.2), not a shown number.
Line 89 (R5): "a short screen recording of this one step" does not exist yet: the table is the slide's illustration, with the
"recording needed · R5" note."""
from m7_lecture02_kit import *

CANDS = N["candidate_scores"]            # [token, score, score after masking or "-inf"]


def shown(tok):
    """A token as the tokenizer stores it: a leading space is shown as a visible mark."""
    return tok.replace(" ", "␣")


def tchip(tok, color, size=30, pad=0.2):
    t = mono(shown(tok), size=size)
    return VGroup(SurroundingRectangle(t, buff=pad, corner_radius=0.1, color=color, stroke_width=3), t)


def score_math(v, color=WHITE):
    return MathTex(r"-\infty" if v == "-inf" else f"{v}", font_size=30, color=color)


def token_bars(base_y=-1.3, left=-5.0, gap=2.0):
    """One bar per candidate token (height from its score), the token under it; plus a '…' column for the rest."""
    cols = VGroup()
    for i, (tok, sc, _) in enumerate(CANDS):
        r = Rectangle(width=1.1, height=(sc + 5.2) * 0.7, stroke_width=0, fill_color=RLBLUE, fill_opacity=0.85)
        r.move_to([left + gap * i, base_y, 0], aligned_edge=DOWN)
        lab = mono(shown(tok), size=22).next_to(r, DOWN, buff=0.2)
        cols.add(VGroup(r, lab))
    rest = txt("…", size=40, color=GREY_B).move_to([left + gap * len(CANDS), base_y + 0.3, 0])
    return cols, rest


class S12Constrained(Scene7):
    def construct(self):
        self.section_card(12)
        # 84: one score for every token in the vocabulary
        cols, rest = token_bars()
        head = txt(label("m7l2_vocab_scores"), size=26, color=GREY_B).move_to(UP * 2.6)
        more = txt(label("m7l2_rest_of_vocab"), size=20, color=GREY_B).next_to(rest, UP, buff=0.35).shift(LEFT * 0.3)
        with self.say("12.84") as (tr, t):
            self.cue(tr, t, {"uz": "Avval bir narsani eslab", "en": "First a reminder"})
            self.play(FadeIn(head), run_time=0.5)
            self.cue(tr, t, {"uz": "lugʻatidagi har bir token", "en": "every token in its vocabulary"})
            self.play(LaggedStart(*[GrowFromEdge(c[0], DOWN) for c in cols], lag_ratio=0.15),
                      LaggedStart(*[FadeIn(c[1]) for c in cols], lag_ratio=0.15), FadeIn(rest), FadeIn(more), run_time=1.6)
            self.cue(tr, t, {"uz": "tanlash esa shu", "en": "the choice is made"})
            self.play(Indicate(cols, color=HILITE, scale_factor=1.03), run_time=0.8)
        # 85: the scores of tokens that cannot continue a valid output go to minus infinity, and they vanish
        bad = [i for i, c in enumerate(CANDS) if c[2] == "-inf"]
        infs = VGroup(*[score_math("-inf", RLRED).move_to(cols[i][0].get_bottom() + UP * 0.4) for i in bad])
        with self.say("12.85") as (tr, t):
            self.cue(tr, t, {"uz": "Cheklangan dekodlash aynan", "en": "Constrained decoding steps in"})
            self.play(*[Indicate(cols[i], color=RLRED, scale_factor=1.05) for i in bad], run_time=0.6)
            self.cue(tr, t, {"uz": "minus cheksizlikka", "en": "set to minus infinity"})
            self.play(*[cols[i][0].animate.stretch_to_fit_height(0.05, about_edge=DOWN).set_fill(RLRED) for i in bad],
                      FadeIn(infs), run_time=1.0)
            self.cue(tr, t, {"uz": "hech qachon tanlanmaydi", "en": "can never be chosen"})
            self.play(*[FadeOut(cols[i]) for i in bad], FadeOut(infs), run_time=0.8)
        self.clear_all()

        # 86: the mask: one yes/no per token, recomputed at every step because it depends on what has been written
        toks = VGroup(*[mono(shown(c[0]), size=22) for c in CANDS]).arrange(RIGHT, buff=0.9)

        def mask_row(bits, title_key):
            cells = VGroup(*[(tick(0.2) if b else cross(0.2)) for b in bits])
            for cell, tk in zip(cells, toks):
                cell.move_to(tk.get_center() * RIGHT)
            return cells

        toks.move_to(UP * 1.0)
        cell1 = mask_row(N["masks"]["q1"], None).shift(UP * 0.0 + DOWN * 0.0)
        for c, tk in zip(cell1, toks):
            c.move_to(tk.get_center() + DOWN * 0.8)
        cell2 = mask_row(N["masks"]["q2"], None)
        for c, tk in zip(cell2, toks):
            c.move_to(tk.get_center() + DOWN * 2.1)
        w1 = mono(C.PREFIX[:-2], size=18, color=GREY_A).next_to(toks, LEFT, buff=0.5).shift(DOWN * 0.8)
        w2 = mono(C.PREFIX, size=18, color=GREY_A).next_to(toks, LEFT, buff=0.5).shift(DOWN * 2.1)
        w1.align_to(w2, RIGHT)
        mtitle = txt(label("m7l2_mask"), size=30, weight=BOLD, color=HILITE).move_to(UP * 2.6)
        with self.say("12.86") as (tr, t):
            self.cue(tr, t, {"uz": "Bu yerda uchta tushuncha", "en": "There are three things"})
            self.play(FadeIn(mtitle), FadeIn(toks), run_time=0.7)
            self.cue(tr, t, {"uz": "Niqob", "en": "The mask"})
            self.play(FadeIn(w2), FadeIn(cell2), run_time=0.8)
            self.cue(tr, t, {"uz": "Niqob har bir qadamda", "en": "It is recomputed"})
            self.play(FadeIn(w1), FadeIn(cell1), run_time=0.9)
        self.clear_all()

        # 87: the guide: JSON Schema -> guide (regular expression or grammar) -> mask
        schema = node(label("m7l2_json_schema"), color=RLBLUE, width=3.0)
        guide = node(label("m7l2_guide"), color=HILITE, width=2.4)
        maskn = node(label("m7l2_mask"), color=GOOD, width=2.4)
        row = VGroup(schema, Arrow(LEFT * 0.4, RIGHT * 0.4, color=WHITE), guide, Arrow(LEFT * 0.4, RIGHT * 0.4, color=WHITE), maskn
                     ).arrange(RIGHT, buff=0.25).move_to(UP * 0.8)
        kinds = VGroup(txt(label("m7l2_regex"), size=24, color=HILITE), txt("/", size=24, color=GREY_B),
                       txt(label("m7l2_grammar"), size=24, color=HILITE)).arrange(RIGHT, buff=0.25).next_to(guide, DOWN, buff=0.5)
        with self.say("12.87") as (tr, t):
            self.cue(tr, t, {"uz": "Ikkinchisi — yoʻnaltiruvchi", "en": "The second is the guide"})
            self.play(FadeIn(guide), FadeIn(maskn), run_time=0.7)
            self.cue(tr, t, {"uz": "U regulyar ifoda", "en": "It can be a regular expression"})
            self.play(FadeIn(kinds), run_time=0.6)
            self.cue(tr, t, {"uz": "Nolinchi qismdagi", "en": "The JSON Schema from part zero"})
            self.play(FadeIn(schema), FadeIn(row[1]), FadeIn(row[3]), run_time=0.8)
        self.clear_all()

        # 88: one token, step by step: the prefix, the guide's rule, the five candidates and their scores
        prefix = mono(C.PREFIX + "▮", size=34).move_to(UP * 2.5)
        rule = mono(C.LEGAL_NEXT.pattern, size=26, color=GOOD).next_to(prefix, DOWN, buff=0.3)      # the guide's rule: [0-9"]
        heads = VGroup(txt(label("m7l2_col_token"), size=20, color=GREY_B), txt(label("m7l2_col_score"), size=20, color=GREY_B),
                       txt(label("m7l2_col_masked"), size=20, color=GREY_B))
        xs = [-3.6, 0.2, 4.0]
        for h, x in zip(heads, xs):
            h.move_to([x, 0.8, 0])
        rows = VGroup()
        for i, (tok, sc, after) in enumerate(CANDS):
            y = 0.1 - 0.6 * i
            rows.add(VGroup(mono(shown(tok), size=24).move_to([xs[0], y, 0]), score_math(sc).move_to([xs[1], y, 0]),
                            score_math(after).move_to([xs[2], y, 0])))
        line = Line([-6.0, 0.5, 0], [6.0, 0.5, 0], color=GREY_D, stroke_width=2)
        with self.say("12.88") as (tr, t):
            self.cue(tr, t, {"uz": "Endi bitta tokenni", "en": "Now let's follow one token"})
            self.play(FadeIn(prefix), run_time=0.7)
            self.cue(tr, t, {"uz": "Qoida shunday", "en": "The rule"})
            self.play(FadeIn(rule), run_time=0.6)
            self.play(FadeIn(heads[0]), FadeIn(heads[1]), FadeIn(line),
                      LaggedStart(*[FadeIn(r[0:2]) for r in rows], lag_ratio=0.15), run_time=1.2)
        # 89: after the mask the first two remain, the others become minus infinity
        note = rec_note(5)
        with self.say("12.89") as (tr, t):
            self.cue(tr, t, {"uz": "Nomzodlar beshta", "en": "There are five candidates"})
            self.play(Indicate(rows, color=HILITE, scale_factor=1.02), FadeIn(note), run_time=0.8)
            self.cue(tr, t, {"uz": "Niqobdan keyin", "en": "After the mask"})
            self.play(FadeIn(heads[2]), *[FadeIn(r[2]) for r in rows[:2]], run_time=0.6)
            self.play(*[FadeIn(r[2]) for r in rows[2:]], *[r.animate.set_opacity(0.45) for r in rows[2:]], run_time=0.8)
            self.play(*[r[2].animate.set_color(RLRED) for r in rows[2:]], run_time=0.4)
        # 90: sampling among survivors only; unable, not unlikely
        surv = txt(label("m7l2_survivors"), size=24, color=GOOD)
        self.play(FadeOut(rows), FadeOut(heads), FadeOut(line), FadeOut(rule), FadeOut(note), run_time=0.5)
        s_toks = VGroup(tchip(CANDS[0][0], GOOD), tchip(CANDS[1][0], GOOD)
                        ).arrange(RIGHT, buff=0.6).move_to(UP * 0.3)
        surv.next_to(s_toks, UP, buff=0.4)
        prose = tchip(CANDS[4][0], RLRED, 26)
        prose.move_to(DOWN * 1.5 + LEFT * 2.2)
        xmark = cross(0.3).next_to(prose, RIGHT, buff=0.3)
        una = score_math("-inf", RLRED).next_to(xmark, RIGHT, buff=0.3)
        with self.say("12.90") as (tr, t):
            self.cue(tr, t, {"uz": "Endi tanlash faqat", "en": "Choosing now"})
            self.play(FadeIn(surv), FadeIn(s_toks), run_time=0.7)
            self.cue(tr, t, {"uz": "Eng muhim nuqta", "en": "The important point"})
            self.play(FadeIn(prose), run_time=0.7)
            self.cue(tr, t, {"uz": "balki u buni umuman", "en": "it becomes unable"})
            self.play(FadeIn(xmark), FadeIn(una), Indicate(prose, color=RLRED), run_time=0.6)
        self.clear_all()

        # 91: the model does not change: a sampling-time intervention on its distribution
        mdl = node(label("model"), color=THINK, width=2.2)
        sc = node(label("m7l2_scores"), color=RLBLUE, width=2.2)
        mk = node(label("m7l2_mask"), color=HILITE, width=2.2)
        sm = node(label("m7l2_sampling"), color=GOOD, width=2.2)
        chain = VGroup(mdl, sc, mk, sm)
        chain.arrange(RIGHT, buff=0.8).move_to(UP * 0.6)
        arrs = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.08, color=WHITE) for a, b in zip(chain, chain[1:])])
        with self.say("12.91") as (tr, t):
            self.cue(tr, t, {"uz": "Modelning oʻzi", "en": "The model itself"})
            self.play(FadeIn(mdl), FadeIn(sc), GrowArrow(arrs[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "Bu tanlash paytidagi", "en": "This is an intervention"})
            self.play(FadeIn(mk), GrowArrow(arrs[1]), FadeIn(sm), GrowArrow(arrs[2]), run_time=1.0)
            self.play(Circumscribe(VGroup(mk, sm), color=HILITE), run_time=0.8)
        self.clear_all()

        # 92: pause
        card = pause([fill(label("m7l2_pause_digits"), prefix=FACT["prefix_digits"])]).move_to(UP * 0.9)
        pfx = mono(C.PREFIX, size=26).move_to(DOWN * 1.9)
        with self.say("12.92") as (tr, t):
            self.play(FadeIn(card), FadeIn(pfx), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 93: but the vocabulary is large: every token at every step?
        grid = VGroup(*[Square(0.2, stroke_width=1, stroke_color=GREY_B, fill_color=RLBLUE, fill_opacity=0.5)
                        for _ in range(26 * 9)]).arrange_in_grid(9, 26, buff=0.08).move_to(UP * 0.5)
        with self.say("12.93") as (tr, t):
            self.cue(tr, t, {"uz": "Lekin lugʻat katta", "en": "But the vocabulary is large"})
            self.play(FadeIn(grid, lag_ratio=0.002), run_time=1.2)
            self.cue(tr, t, {"uz": "Har bir qadamda har bir tokenni", "en": "Isn't checking every token"})
            self.play(LaggedStart(*[c.animate.set_fill(HILITE, opacity=0.9) for c in grid[::3]], lag_ratio=0.01), run_time=1.0)
        self.clear_all()


SCENES = ["S12Constrained"]
