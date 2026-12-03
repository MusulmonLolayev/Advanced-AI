"""Module 7, Lecture 5, section 6 (Part 0) — four ways to cut one article (slide "Four Ways to Cut One Article"), on the build law's real
answering provision (Art. 415 / WTR 5A): D["doc_chars"], D["fixed"] (every 150 characters), D["sentence"], D["semantic"] (the heading merged
by hand: illustration, recording R2), D["hier"] (children with the heading, the parent), D["overlap_chunk"], D["sizes_ok"] /
D["sizes_ok_overlap"] (which of the sizes 100-200 leave an answering chunk). A chunk is green when it holds both halves of the clause
(asserted in test_l05.py by string search). Lines 6.34-6.43."""
from m7_lecture05_kit import *


class S06Cuts(Scene7):
    def construct(self):
        self.section_card(6)
        heading, paras = answer_doc()
        # 6.34: the article as the corpus stores it: a heading and its paragraphs; the query
        row0 = cut_row([{"chars": c["chars"], "answers": False} for c in D["sentence"]], D["doc_chars"], width=10.0)
        for b in row0[0]:
            b[0].set_stroke(THINK)
            b[0].set_fill(THINK, opacity=0.2)
        q = slip(label("m7l5_scr_query"), size=28, width=7.5).move_to(UP * 2.0)
        row0.move_to(DOWN * 0.2)
        names = VGroup(*[txt(label(k) if k.startswith("m7l5_") else k, size=20, color=GREY_B).next_to(row0[0][i], UP if i == 0 else DOWN, buff=0.15) for i, k in enumerate(["m7l5_heading"] + ["¶"] * len(paras))])
        tot = tagged(D["doc_chars"], label("m7l5_characters"), size=28, value_color=HILITE, value_weight=BOLD).move_to(DOWN * 1.8)
        with self.say("6.34") as (tr, t):
            self.play(FadeIn(row0), FadeIn(names), run_time=0.9)
            self.cue(tr, t, {"en": "characters in all", "uz": "jami besh yuz yetmish toʻqqiz belgi"})
            self.play(FadeIn(tot), run_time=0.5)
            self.cue(tr, t, {"en": "The query is", "uz": "Soʻrovimiz shunday"})
            self.play(FadeIn(q), run_time=0.6)
        self.clear_all()

        cuts = four_cuts(width=8.0, gap_y=1.05).move_to(RIGHT * 1.2 + DOWN * 0.1)
        # 6.35-6.36: fixed-size
        with self.say("6.35") as (tr, t):
            self.cue(tr, t, {"en": "cut every one hundred fifty characters", "uz": "har bir yuz ellik belgidan keyin kesamiz"})
            self.play(FadeIn(cuts.rows[0]), run_time=0.9)
            self.cue(tr, t, {"en": "The first holds", "uz": "Birinchisida yosh oraligʻi"})
            self.play(Indicate(cuts.rows[0][0][0], color=THINK), run_time=0.6)
            self.cue(tr, t, {"en": "the second holds", "uz": "ikkinchisida esa oʻttiz olti soat turadi"})
            self.play(Indicate(cuts.rows[0][0][1], color=GOOD), run_time=0.6)
        with self.say("6.36") as (tr, t):
            self.cue(tr, t, {"en": "Neither of these chunks answers", "uz": "hech biri soʻrovga yakka oʻzi javob bermaydi"})
            x_ = cross(0.2).next_to(cuts.rows[0][0][1], DOWN, buff=0.2)
            self.play(FadeIn(x_), run_time=0.5)
            self.cue(tr, t, {"en": "no ranking can find", "uz": "hech qanday tartiblash javobni topa olmaydi"})
            self.play(Indicate(cuts.rows[0], color=ORANGE, scale_factor=1.02), run_time=0.6)
            self.play(FadeOut(x_), run_time=0.3)
        # 6.37: sentence
        with self.say("6.37") as (tr, t):
            self.cue(tr, t, {"en": "Second, sentence", "uz": "Ikkinchi usul — gap boʻyicha boʻlaklash"})
            self.play(FadeIn(cuts.rows[1]), run_time=0.9)
            self.cue(tr, t, {"en": "the query is answerable", "uz": "soʻrovga javob berish mumkin"})
            self.play(Indicate(cuts.rows[1][0][1], color=GOOD), run_time=0.6)
            self.cue(tr, t, {"en": "The heading alone states no rule", "uz": "Alohida turgan sarlavha esa hech qanday qoidani bayon qilmaydi"})
            self.play(Indicate(cuts.rows[1][0][0], color=ORANGE), run_time=0.6)
        # 6.38: semantic: by hand, an illustration
        with self.say("6.38") as (tr, t):
            self.cue(tr, t, {"en": "Third, semantic", "uz": "Uchinchi usul — maʼno boʻyicha boʻlaklash"})
            self.play(FadeIn(cuts.rows[2]), run_time=0.9)
            self.cue(tr, t, {"en": "no embedding pass built yet", "uz": "vektorlash bosqichi qurilmagan"})
            fr = hypo(cuts.rows[2][0], note=False, pad=0.12)
            self.play(Create(fr[0]), FadeIn(rec(2)), run_time=0.7)
        # 6.39: hierarchical
        with self.say("6.39") as (tr, t):
            self.cue(tr, t, {"en": "Fourth, hierarchical", "uz": "Toʻrtinchi usul — ierarxik boʻlaklash"})
            self.play(FadeIn(cuts.rows[3]), run_time=0.9)
            self.cue(tr, t, {"en": "keep the whole provision as its parent", "uz": "butun moddani esa uning ota boʻlagi sifatida saqlab qolamiz"})
            self.play(FadeIn(cuts.parent_row), run_time=0.7)
            self.cue(tr, t, {"en": "Retrieval matches the small unit", "uz": "soʻrov bilan kichik birlik solishtiriladi"})
            self.play(Indicate(cuts.rows[3][0][0], color=GOOD), run_time=0.6)
        self.clear_all()

        # 6.40: the overlapping window rescues the fixed cut here
        fx = cut_row(D["fixed"], D["doc_chars"], width=9.0, name=label("m7l5_fixed_size")).move_to(UP * 1.2)
        ov = cut_row(D["overlap_chunk"], sum(c["chars"] for c in D["overlap_chunk"]), width=9.0, name=label("m7l5_overlap")).move_to(DOWN * 0.4)
        tagov = tagged(D["overlap"], label("m7l5_characters"), size=24, value_color=HILITE).next_to(ov, DOWN, buff=0.4)
        with self.say("6.40") as (tr, t):
            self.play(FadeIn(fx), run_time=0.6)
            self.cue(tr, t, {"en": "share fifty characters", "uz": "ellik belgi ustma-ust tushadigan"})
            self.play(FadeIn(ov), FadeIn(tagov), run_time=0.9)
            self.cue(tr, t, {"en": "now holds both halves", "uz": "ikkinchi boʻlakda ikkala yarim ham bor"})
            self.play(Indicate(ov, color=GOOD, scale_factor=1.02), run_time=0.7)
        self.clear_all()

        # 6.41: but it depends on the boundary: the sizes 100..200, with and without an overlap
        def size_row(ok, name):
            cells = VGroup(*[VGroup(Square(side_length=0.7, stroke_color=GOOD if n in ok else GREY_D, stroke_width=3, fill_color=GOOD if n in ok else BLACK, fill_opacity=0.4 if n in ok else 0),
                                    txt(str(n), size=18)) for n in D["sizes"]])
            for c in cells:
                c[1].move_to(c[0])
            cells.arrange(RIGHT, buff=0.12)
            return VGroup(txt(name, size=24, color=GREY_A), cells).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        r_a = size_row(D["sizes_ok"], label("m7l5_no_overlap"))
        r_b = size_row(D["sizes_ok_overlap"], label("m7l5_overlap"))
        grid = VGroup(r_a, r_b).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to(UP * 0.4)
        c_a = txt(f"{len(D['sizes_ok'])} / {len(D['sizes'])}", size=28, weight=BOLD, color=HILITE).next_to(r_a, DOWN, buff=0.15).align_to(r_a, LEFT)
        c_b = txt(f"{len(D['sizes_ok_overlap'])} / {len(D['sizes'])}", size=28, weight=BOLD, color=HILITE).next_to(r_b, DOWN, buff=0.15).align_to(r_b, LEFT)
        with self.say("6.41") as (tr, t):
            self.cue(tr, t, {"en": "depends on where the boundary", "uz": "chegara tasodifan qayerga tushishiga bogʻliq"})
            self.play(FadeIn(grid[0]), run_time=0.7)
            self.cue(tr, t, {"en": "without an overlap", "uz": "ustma-ust qism boʻlmasa"})
            self.play(FadeIn(c_a), run_time=0.5)
            self.cue(tr, t, {"en": "with an overlap of fifty", "uz": "ellik belgilik ustma-ust qism bilan"})
            self.play(FadeIn(grid[1]), FadeIn(c_b), run_time=0.9)
        self.clear_all()

        # 6.42: pause
        card = pause_card(label("m7l5_pause_cuts"), slip(label("m7l5_scr_query"), size=26, width=6.5))
        with self.say("6.42") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 6.43: the answer: which cuts leave the answer in one chunk
        cuts = four_cuts(width=8.0, gap_y=1.05).move_to(LEFT * 0.6 + DOWN * 0.1)
        verdict = VGroup()
        for r, ok in zip(cuts.rows, (any(c["answers"] for c in D["fixed"]), any(c["answers"] for c in D["sentence"]),
                                     any(c["answers"] for c in D["semantic"]), any(c["answers"] for c in D["hier"]))):
            verdict.add((tick(0.2) if ok else cross(0.2)).next_to(r[0], RIGHT, buff=0.4))
        with self.say("6.43") as (tr, t):
            self.play(FadeIn(cuts), run_time=0.7)
            self.cue(tr, t, {"en": "Sentence, semantic and hierarchical do", "uz": "Gap boʻyicha, maʼno boʻyicha va ierarxik boʻlaklash qoldiradi"})
            self.play(FadeIn(verdict[1:]), run_time=0.7)
            self.cue(tr, t, {"en": "Fixed-size, at this size, does not", "uz": "Qatʼiy oʻlchamli boʻlaklash esa shu oʻlchamda qoldirmaydi"})
            self.play(FadeIn(verdict[0]), run_time=0.6)
        self.clear_all()


SCENES = ["S06Cuts"]
