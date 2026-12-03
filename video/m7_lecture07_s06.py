"""Module 7, Lecture 7, section 6 (Part 0) — the recall/work trade-off, measured. Lines 6.34-6.40.
Numbers: N["exp"] (the slide's experiment rerun in numpy: IVF and PQ curves, the setup), the same values the slide text and figure give: 0.6 % -> 25 %, 11 % -> 94 %, a quarter, 2.5 % -> 95 %); asserted in test_l07.py (SlideAgrees, Experiment).
The curves and the annotations are one experiment (numpy, fixed seed), on synthetic vectors, inside the dashed 'illustrative shape' frame: real embeddings are recording R2."""
from m7_lecture07_kit import *

EXP = N["exp"]
IVF1, IVF16 = EXP["ivf"][0], EXP["ivf"][4]                  # nprobe 1 and 16
PQ_RERANK = EXP["pq"][4]                                    # a shortlist of 500: 2.5 % of the corpus


def plot(width=7.6, height=3.6):
    """Axes: x = % of the corpus given exact distances (log), y = recall@10. Returns (ax, ivf_curve, pq_curve, ivf_dots, pq_dots, labels)."""
    ax = Axes(x_range=[0, 4, 1], y_range=[0, 1, 0.25], x_length=width, y_length=height, tips=False,
              axis_config={"color": GREY_B, "stroke_width": 2, "include_ticks": True})
    xs = VGroup(*[txt(f"{10 ** e:g}%", size=18, color=GREY_B).next_to(ax.c2p(e + 2, 0), DOWN, buff=0.12) for e in (-2, -1, 0, 1, 2)])
    ys = VGroup(*[txt(f"{v:g}", size=18, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.12) for v in (0, 0.5, 1)])
    xl = txt(label("m7l7_pct_exact"), size=20, color=GREY_B).next_to(ax, DOWN, buff=0.5)
    yl = txt("recall@10", size=20, color=GREY_B).next_to(ax.y_axis, UP, buff=0.15)
    ivf = [ax.c2p(math.log10(100 * r["scanned"]) + 2, r["recall"]) for r in EXP["ivf"]]
    pq = [ax.c2p(math.log10(100 * r["reranked"]) + 2, r["recall"]) for r in EXP["pq"]]
    c_ivf = VMobject(color="#7B77E6", stroke_width=5).set_points_as_corners(ivf)
    c_pq = VMobject(color=HILITE, stroke_width=5).set_points_as_corners(pq)
    d_ivf = VGroup(*[Dot(p, radius=0.06, color="#7B77E6") for p in ivf])
    d_pq = VGroup(*[Dot(p, radius=0.06, color=HILITE) for p in pq])
    return ax, c_ivf, c_pq, d_ivf, d_pq, VGroup(xs, ys, xl, yl)


def note(point, text, color, direction=RIGHT):
    return txt(text, size=22, weight=BOLD, color=color).next_to(point, direction, buff=0.15)


class S06Tradeoff(Scene7):
    def construct(self):
        self.section_card(6)
        s = EXP["setup"]
        # 6.34: the experiment's setup
        chips = VGroup(tagged(num(s["n"]), label("m7l7_vectors"), size=28, value_color=HILITE, value_weight=BOLD),
                       tagged(num(s["queries"]), label("queries"), size=28, value_color=HILITE, value_weight=BOLD),
                       txt(label("m7l7_exhaustive_truth"), size=28)).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        framed = hypo(VGroup(chips), note=False).move_to(UP * 0.3)
        syn = txt(label("m7l7_synthetic"), size=26, color=GREY_B).next_to(framed, DOWN, buff=0.35)
        with self.say("6.34") as (tr, t):
            self.cue(tr, t, {"uz": "yigirma ming sintetik klasterlangan vektor", "en": "twenty thousand synthetic clustered vectors"})
            self.play(FadeIn(chips[0]), FadeIn(framed[0]), FadeIn(syn), run_time=0.9)
            self.cue(tr, t, {"uz": "uch yuzta soʻrov", "en": "three hundred queries"})
            self.play(FadeIn(chips[1]), run_time=0.6)
            self.cue(tr, t, {"uz": "toʻliq qidiruv bilan topilgan", "en": "exhaustive search"})
            self.play(FadeIn(chips[2]), run_time=0.6)
            self.cue(tr, t, {"uz": "aynan shu sonlarni beradigan kod", "en": "same code that gives us these numbers"})
            self.play(Indicate(syn, color=GOOD), run_time=0.6)
        self.clear_all()

        # 6.35-6.37: the curves, one at a time
        ax, c_ivf, c_pq, d_ivf, d_pq, lbls = plot()
        g = VGroup(ax, lbls).move_to(LEFT * 0.9 + DOWN * 0.1)
        # re-place the curves after the move (they were built in the axes' own coordinates)
        shift = g.get_center() - VGroup(ax, lbls).get_center()
        c_ivf, c_pq, d_ivf, d_pq = (m for m in (c_ivf, c_pq, d_ivf, d_pq))
        full = VGroup(ax, lbls, c_ivf, c_pq, d_ivf, d_pq).move_to(LEFT * 0.9 + DOWN * 0.1)
        ax_pos = lambda x, y: ax.c2p(math.log10(100 * x) + 2, y)
        p1 = Dot(ax_pos(IVF1["scanned"], IVF1["recall"]), radius=0.1, color=HILITE)
        p16 = Dot(ax_pos(IVF16["scanned"], IVF16["recall"]), radius=0.1, color=HILITE)
        n1 = note(p1, f"{IVF1['scanned'] * 100:.1f}% → {IVF1['recall'] * 100:.0f}%", HILITE, RIGHT)
        n16 = note(p16, f"{IVF16['scanned'] * 100:.0f}% → {IVF16['recall'] * 100:.0f}%", HILITE, UP).shift(LEFT * 0.6)
        key_ivf = VGroup(Line(ORIGIN, RIGHT * 0.5, color="#7B77E6", stroke_width=5), txt("IVF", size=22)).arrange(RIGHT, buff=0.2)
        key_pq = VGroup(Line(ORIGIN, RIGHT * 0.5, color=HILITE, stroke_width=5), txt(label("m7l7_pq_rerank"), size=22)).arrange(RIGHT, buff=0.2)
        keys = VGroup(key_ivf, key_pq).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(RIGHT * 4.8 + UP * 1.6)
        with self.say("6.35") as (tr, t):
            self.play(FadeIn(ax), FadeIn(lbls), FadeIn(keys[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "En-prob birga teng boʻlganda", "en": "IVF with n-probe equal to one"})
            self.play(Create(c_ivf), FadeIn(d_ivf), run_time=1.2)
            self.play(FadeIn(p1), FadeIn(n1), run_time=0.6)
            self.cue(tr, t, {"uz": "En-prob oʻn olti boʻlganda", "en": "With n-probe sixteen"})
            self.play(FadeIn(p16), FadeIn(n16), run_time=0.7)
        pq_alone = Dot(ax_pos(EXP["pq"][0]["reranked"], EXP["pq"][0]["recall"]), radius=0.1, color=RLRED)
        alone_t = VGroup(txt(label('m7l7_pq_alone'), size=20, weight=BOLD, color=RLRED), txt(f"≈ ¼  ({EXP['compression']}×)", size=20, weight=BOLD, color=RLRED)).arrange(DOWN, buff=0.05).move_to(ax.c2p(0.7, 0.66))
        alone_n = VGroup(alone_t, Line(alone_t.get_bottom() + DOWN * 0.03, pq_alone.get_center() + UP * 0.1, color=RLRED, stroke_width=2))
        flow = flow_row([label("m7l7_shortlist"), label("m7l7_exact_rerank")], colors=[HILITE, GOOD], width=1.9, height=0.7, size=16, buff=0.4).move_to(RIGHT * 4.8 + DOWN * 1.2)
        with self.say("6.36") as (tr, t):
            self.cue(tr, t, {"uz": "oʻzi bundan ham yomon", "en": "alone is worse"})
            self.play(FadeIn(pq_alone), FadeIn(alone_n), FadeIn(keys[1]), run_time=0.8)
            self.cue(tr, t, {"uz": "qisqa roʻyxat tuzadi", "en": "produces a shortlist"})
            self.play(FadeIn(flow[0][0]), run_time=0.5)
            self.cue(tr, t, {"uz": "aniq vektorlar bilan qayta hisoblanadi", "en": "re-scored with the exact vectors"})
            self.play(FadeIn(flow[0][1]), FadeIn(flow[1]), run_time=0.7)
        p25 = Dot(ax_pos(PQ_RERANK["reranked"], PQ_RERANK["recall"]), radius=0.1, color=HILITE)
        n25 = note(p25, f"{PQ_RERANK['reranked'] * 100:.1f}% → {PQ_RERANK['recall'] * 100:.0f}%", HILITE, LEFT)
        keep = fit(txt(label("m7l7_exact_vectors_kept"), size=22, color=GREY_B), 4.2).move_to(RIGHT * 4.8 + DOWN * 2.3)
        with self.say("6.37") as (tr, t):
            self.cue(tr, t, {"uz": "ikki yarim foizini aniq qayta saralash", "en": "Re-ranking two and a half percent"})
            self.play(Create(c_pq), FadeIn(d_pq), run_time=1.2)
            self.play(FadeIn(p25), FadeIn(n25), run_time=0.6)
            self.cue(tr, t, {"uz": "xotiraning oʻttiz ikkidan bir qismini", "en": "thirty-second of the memory"})
            self.play(Indicate(n25, color=WHITE, scale_factor=1.1), run_time=0.6)
            self.cue(tr, t, {"uz": "qayerdadir saqlanishi kerak", "en": "kept somewhere"})
            self.play(FadeIn(keep), run_time=0.6)
        self.clear_all()

        # 6.38: not a fair race: PQ touches every vector, IVF skips most
        pts_ = pts(4, 36, 3.6, 2.2)
        left = VGroup(*[Dot([x - 3.4, y + 0.3, 0], radius=0.05, color=HILITE) for x, y in pts_])
        right = VGroup(*[Dot([x + 3.4, y + 0.3, 0], radius=0.05, color=(GOOD if k < 7 else SKIP)) for k, (x, y) in enumerate(pts_)])
        ln = fit(txt(label("m7l7_pq_touches_all"), size=24, color=HILITE), 5.2).next_to(left, DOWN, buff=0.4)
        rn = fit(txt(label("m7l7_ivf_skips_most"), size=24, color=GOOD), 5.2).next_to(right, DOWN, buff=0.4)
        with self.say("6.38") as (tr, t):
            self.cue(tr, t, {"uz": "teng sharoitdagi poyga emas", "en": "not a fair race"})
            self.play(FadeIn(left), FadeIn(right), run_time=0.8)
            self.cue(tr, t, {"uz": "har bir vektorga tegadi", "en": "touches every vector"})
            self.play(FadeIn(ln), run_time=0.6)
            self.cue(tr, t, {"uz": "vektorlarning koʻpchiligini umuman oʻtkazib yuboradi", "en": "skips most vectors"})
            self.play(FadeIn(rn), run_time=0.6)
        self.clear_all()

        # 6.39: different resources; they compose
        a = chip(label("m7l7_pq_saves"), color=HILITE, size=28)
        b = chip(label("m7l7_ivf_saves"), color=RLBLUE, size=28)
        VGroup(a, b).arrange(RIGHT, buff=0.6).move_to(UP * 1.5)
        both = chip("IVFPQ", color=GOOD, size=36).move_to(DOWN * 0.3)
        faiss = txt("Johnson et al. (2019) · FAISS", size=26, color=GREY_B).move_to(DOWN * 1.8)
        with self.say("6.39") as (tr, t):
            self.cue(tr, t, {"uz": "xotirani tejash uchun toʻliqlikni sarflaydi", "en": "spends recall to save memory"})
            self.play(FadeIn(a), run_time=0.5)
            self.cue(tr, t, {"uz": "hisoblashni tejash uchun toʻliqlikni sarflaydi", "en": "spends recall to save computation"})
            self.play(FadeIn(b), run_time=0.5)
            self.cue(tr, t, {"uz": "IVFPQ koʻpaytmali kvantlash kodlarini ay-vi-ef kataklariga joylaydi", "en": "IVFPQ files PQ codes"})
            self.play(FadeIn(both, shift=UP * 0.2), run_time=0.7)
            self.cue(tr, t, {"uz": "FAISS", "en": "FAISS"})
            self.play(FadeIn(faiss), run_time=0.5)
        self.clear_all()

        # 6.40: the shape transfers; real embeddings are recording R2
        ax, c_ivf, c_pq, d_ivf, d_pq, lbls = plot(width=6.4, height=3.0)
        all_ = VGroup(ax, lbls, c_ivf, c_pq, d_ivf, d_pq).move_to(UP * 0.1)
        framed = hypo(all_)
        with self.say("6.40") as (tr, t):
            self.cue(tr, t, {"uz": "egri chiziqlarning shakli boshqa berilganlarga ham koʻchadi", "en": "the shape of these curves transfers"})
            self.play(FadeIn(framed), run_time=1.0)
            self.cue(tr, t, {"uz": "haqiqiy embeddinglardagi toʻliqlikning mutlaq qiymati", "en": "absolute recall on real embeddings"})
            self.play(Indicate(framed[0], color=GREY_B), run_time=0.7)
            self.cue(tr, t, {"uz": "hali biz yozib olishimiz kerak boʻlgan yozuv", "en": "a recording we still need"})
            self.play(FadeIn(rec(2)), run_time=0.5)
        self.clear_all()


SCENES = ["S06Tradeoff"]
