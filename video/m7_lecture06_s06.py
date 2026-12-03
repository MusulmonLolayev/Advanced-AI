"""Module 7, Lecture 6, section 6 (Part 0) — the apostrophe that breaks your index. Lines 6.27-6.32.
Two laws (the instructor's rule): the Uzbek video shows the slide's example on the Labor Code (U+02BB; N["split"], LN["articles_with_word"] of LN["articles"],
LN["articles_found_by_typed"]); the English video shows the same bug on the UK laws' curly apostrophe (U+2019; LN["split"], LN["articles_with_curly"] and
LN["articles_with_ascii"] of LN["articles"]). Code points and categories: N["codepoints"], N["categories"] (unicodedata); the fold is the class agent's
corpus.py / corpus_uk.py (LN["class_agent_folds"]). All asserted in test_l06.py."""
from m7_lecture06_kit import *

OKINA, TUTUQ, ASCII, CURLY = "ʻ", "ʼ", "'", "’"


def mark(glyph, key, good):
    """One mark: its glyph, code point and Unicode category, green when a letter / the corpus's mark, red when it is the keyboard's."""
    col = GOOD if good else RLRED
    g = VGroup(txt(glyph, size=70, weight=BOLD, color=col), txt(N["codepoints"][key], size=24, color=WHITE), txt(N["categories"][key], size=26, color=col)).arrange(DOWN, buff=0.15)
    return g


def squares(n, cols, size=0.14, gap=0.04):
    return VGroup(*[Square(size, stroke_width=0, fill_color=GREY_D, fill_opacity=0.9) for _ in range(n)]).arrange_in_grid(cols=cols, buff=gap)


class S06Apostrophe(Scene7):
    def construct(self):
        self.section_card(6)
        # 6.27: the marks, with their code points and categories
        marks = (VGroup(mark(OKINA, "okina", True), mark(TUTUQ, "tutuq", True), mark(ASCII, "ascii", False)) if not UK
                 else VGroup(mark(CURLY, "curly", True), mark(ASCII, "ascii", False))).arrange(RIGHT, buff=1.6).move_to(UP * 0.4)
        with self.say("6.27") as (tr, t):
            self.cue(tr, t, {"uz": "Nol ball olishning ikkinchi yoʻli", "en": "a second way to score zero"})
            self.play(FadeIn(marks[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "Ikkalasi ham", "en": "Both are"})
            self.play(Indicate(marks[0], color=GOOD, scale_factor=1.1) if UK else FadeIn(marks[1]), run_time=0.7)
            self.cue(tr, t, {"uz": "Aski apostrofi", "en": "The ASCII apostrophe"})
            self.play(FadeIn(marks[-1]), run_time=0.7)
            self.play(Indicate(marks[-1], color=RLRED, scale_factor=1.1), run_time=0.7)
        self.clear_all()

        # 6.28: the same word, spelled with each mark, and what the tokenizer makes of it
        if UK:
            rows = [("worker" + CURLY + "s", LN["split"]["corpus"], True), ("worker" + ASCII + "s", LN["split"]["typed"], False)]
        else:
            rows = [("o" + OKINA + "rtacha", N["split"]["corpus"], True), ("o" + ASCII + "rtacha", N["split"]["typed"], False), ("o" + CURLY + "rtacha", N["split"]["pasted"], False)]
        head = VGroup(txt(" ", size=22), txt(label("tokens"), size=22, color=GREY_B), txt(label("m7l6_matches"), size=22, color=GREY_B))
        body = VGroup(*[VGroup(mono(w_, size=26, color=WHITE), mono("  ".join(toks_), size=26, color=(GOOD if ok else RLRED)),
                               (tick(0.15) if ok else cross(0.15))) for w_, toks_, ok in rows])
        grid = VGroup(head, *body)
        for col, x in enumerate((-4.6, 0.4, 4.4)):
            head[col].move_to([x, 1.6, 0])
            for i, r in enumerate(body):
                r[col].move_to([x, 0.5 - 0.9 * i, 0])
        with self.say("6.28") as (tr, t):
            self.play(FadeIn(head), run_time=0.5)
            self.cue(tr, t, {"uz": "oʻxshab koʻrinadigan", "en": "marks that look alike"})
            self.play(FadeIn(body[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "ikkita tokenga", "en": "two tokens"})
            self.play(FadeIn(body[1]), run_time=0.8)
            if not UK:
                self.play(FadeIn(body[2]), run_time=0.8)
        self.clear_all()

        # 6.29: the real corpus: how many of the documents a query typed with the straight mark finds
        n_docs = LN["articles"]
        lit_a = LN["articles_with_curly"] if UK else LN["articles_with_word"]
        lit_b = LN["articles_with_ascii"] if UK else LN["articles_found_by_typed"]
        grid_ = squares(n_docs, 30 if not UK else 20).move_to(LEFT * 3.4 + DOWN * 0.1)
        if not UK:
            grid_.scale_to_fit_height(4.3)
        lit1 = VGroup(*[grid_[i] for i in range(lit_a)])
        lit2 = VGroup(*[grid_[lit_a + i] for i in range(lit_b)])
        c1 = tagged(lit_a, label("m7l6_corpus_spelling"), size=28, value_color=GOOD, value_weight=BOLD)
        c2 = tagged(lit_b, label("m7l6_typed_spelling"), size=28, value_color=RLRED, value_weight=BOLD)
        tot = tagged(n_docs, label("m7_articles"), size=24, color=GREY_B, value_color=WHITE)
        side = VGroup(tot, c1, c2).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(RIGHT * 3.6 + UP * 0.2)
        real = txt(label("m7_real_run"), size=20, color=GREY_B).next_to(side, DOWN, buff=0.5)
        with self.say("6.29") as (tr, t):
            self.play(FadeIn(grid_), FadeIn(tot), FadeIn(real), run_time=0.9)
            self.cue(tr, t, {"uz": "«oʻrtacha» soʻzi", "en": "of the"})
            self.play(lit1.animate.set_fill(GOOD, 1), FadeIn(c1), run_time=0.9)
            self.cue(tr, t, {"uz": "topmaydi", "en": "finds"})
            self.play(lit2.animate.set_fill(HILITE, 1), FadeIn(c2), run_time=0.8)
        self.clear_all()

        # 6.30: the four normal forms leave the mark as it was
        word = rows[0][0]
        forms = LN["normal_forms_keep"] if UK else N["normal_forms_keep"]
        chips = VGroup(*[VGroup(chip(f, color=GREY_B, size=24), txt("→", size=26), mono(word, size=24, color=(GOOD if forms[f] else RLRED))).arrange(RIGHT, buff=0.3) for f in forms]).arrange(DOWN, buff=0.35).move_to(UP * 0.2)
        with self.say("6.30") as (tr, t):
            self.cue(tr, t, {"uz": "Normallashtirish buni tuzatmaydi", "en": "Normalisation does not fix this"})
            self.play(FadeIn(chips[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "En-ef-si, en-ef-di, en-ef-key-si va en-ef-key-di", "en": "NFC, NFD, NFKC and NFKD"})
            self.play(LaggedStart(*[FadeIn(c) for c in chips[1:]], lag_ratio=0.3), run_time=1.2)
            self.cue(tr, t, {"uz": "bezatilgan shakli", "en": "decorated form"})
            self.play(Indicate(chips, color=GOOD, scale_factor=1.03), run_time=0.7)
        self.clear_all()

        # 6.31: one rule on both sides
        spell = VGroup(*[mono(r[0], size=24, color=WHITE) for r in rows]).arrange(DOWN, buff=0.2)
        fold = node(label("m7l6_fold"), color=GOOD, width=2.4, height=0.9, size=26)
        one = mono(rows[0][0], size=26, color=GOOD)
        side_c = VGroup(txt(label("m7_articles"), size=22, color=GREY_B), spell.copy()).arrange(DOWN, buff=0.2)
        side_q = VGroup(txt(label("query"), size=22, color=GREY_B), spell.copy()).arrange(DOWN, buff=0.2)
        VGroup(side_c, side_q).arrange(DOWN, buff=0.7).move_to(LEFT * 4.2 + UP * 0.2)
        fold.move_to(ORIGIN + UP * 0.2)
        one.move_to(RIGHT * 4.2 + UP * 0.2)
        arrs = VGroup(arrow(side_c.get_right(), fold.get_left()), arrow(side_q.get_right(), fold.get_left()), arrow(fold.get_right(), one.get_left()))
        with self.say("6.31") as (tr, t):
            self.cue(tr, t, {"uz": "korpus bilan soʻrovni turlicha normallashtirishdan", "en": "normalising the corpus and the query differently"})
            self.play(FadeIn(side_c), FadeIn(side_q), run_time=0.8)
            self.cue(tr, t, {"uz": "ikkala tomonni allaqachon bitta belgiga keltiradi", "en": "already folds both sides"})
            self.play(FadeIn(fold), Create(arrs), FadeIn(one), run_time=1.0)
            self.cue(tr, t, {"uz": "buni test bilan tekshiramiz", "en": "we test it"})
            self.play(FadeIn(tick(0.2).next_to(one, RIGHT, buff=0.3)), run_time=0.5)
        self.clear_all()

        # 6.32: two ways to fail
        two = VGroup(chip(label("m7l6_paraphrase"), color=RLRED, size=30), chip(label("m7l6_spelling"), color=RLRED, size=30)).arrange(RIGHT, buff=1.4).move_to(UP * 0.2)
        with self.say("6.32") as (tr, t):
            self.cue(tr, t, {"uz": "ikki holatda ishlamay qoladi", "en": "two ways to fail"})
            self.play(FadeIn(two[0]), FadeIn(two[1]), run_time=0.8)
            self.cue(tr, t, {"uz": "boshqacha ifodada va imloda", "en": "a paraphrase, and a spelling"})
            self.play(Indicate(two[1], color=RLRED), run_time=0.8)
            self.cue(tr, t, {"uz": "bi-enkoder buni qanday qilishini", "en": "how a bi-encoder does it"})
            self.play(Indicate(two[0], color=DENSE, scale_factor=1.1), run_time=0.7)
        self.clear_all()


SCENES = ["S06Apostrophe"]
