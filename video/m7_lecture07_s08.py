"""Module 7, Lecture 7, section 8 (Part 0) — why the layer assignment is geometric. Lines 8.46-8.51.
Numbers: N["hnsw"] (m_L = 1/ln 16, layer sizes N, N/M, N/M^2 ..., log_16 10^6 = 4.98, 62,500 on layer 1, the simulated counts of a million drawn levels,
Malkov and Yashunin 2018), recomputed in test_l07.py (HNSW)."""
from m7_lecture07_kit import *

H = N["hnsw"]
SUP = {"0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶"}


class S08Geometric(Scene7):
    def construct(self):
        self.section_card(8)
        # 8.46: the level of a node
        f = txt("ℓ = ⌊ −ln(U) · m_L ⌋", size=50, weight=BOLD).move_to(UP * 0.8)
        u = txt("U ~ Uniform(0, 1)", size=32, color=HILITE).next_to(f, DOWN, buff=0.5)
        with self.say("8.46") as (tr, t):
            self.cue(tr, t, {"uz": "maksimal daraja", "en": "maximum level"})
            self.play(FadeIn(f), run_time=0.9)
            self.cue(tr, t, {"uz": "noldan birgacha boʻlgan tekis taqsimotdan", "en": "drawn uniformly between zero and one"})
            self.play(FadeIn(u), run_time=0.6)
        self.clear_all()

        # 8.47: P(l >= j)
        rows = calc(["P(ℓ ≥ j) = P(U ≤ e^(−j/m_L))", "= e^(−j/m_L)"], size=44).move_to(UP * 0.6)
        rows[1].set_color(HILITE)
        with self.say("8.47") as (tr, t):
            self.cue(tr, t, {"uz": "daraja kamida jey boʻlishi", "en": "the level is at least j"})
            self.play(FadeIn(rows[0]), run_time=0.9)
            self.cue(tr, t, {"uz": "e ning minus jey ni em-el ga boʻlganimizdagi", "en": "which is e to the minus"})
            self.play(FadeIn(rows[1]), run_time=0.7)
        self.clear_all()

        # 8.48: m_L = 1/ln M: one in M per layer
        ml = txt(f"m_L = 1 / ln M   →   P(ℓ ≥ j) = M^(−j)", size=40, weight=BOLD).move_to(UP * 2.0)
        pyr = VGroup()
        for j, lab in enumerate(("N", "N / M", "N / M²", "…")):
            r = Rectangle(width=8.0 / (4.0 ** j), height=0.5, stroke_width=0, fill_color=[MEM, RLBLUE, GOOD, SKIP][j], fill_opacity=0.9)
            pyr.add(VGroup(r, txt(lab, size=22).move_to(r) if j < 3 else VGroup()))
        pyr.arrange(DOWN, buff=0.15).move_to(DOWN * 0.7 + LEFT * 1.0)
        one = fit(chip(label("m7l7_one_in_m"), color=HILITE, size=24), 4.2).move_to(RIGHT * 4.7 + DOWN * 0.7)
        with self.say("8.48") as (tr, t):
            self.cue(tr, t, {"uz": "birni em ning natural logarifmiga boʻlganimizga", "en": "one over the natural log of m"})
            self.play(FadeIn(ml), run_time=0.9)
            self.cue(tr, t, {"uz": "har bir yuqoriroq qatlamda em ta tugundan bittasi qoladi", "en": "each layer up keeps one node in m"})
            self.play(FadeIn(one), run_time=0.6)
            self.cue(tr, t, {"uz": "Qatlamlarning oʻlchamlari", "en": "layer sizes are"})
            self.play(LaggedStart(*[FadeIn(p) for p in pyr], lag_ratio=0.3), run_time=1.4)
        self.clear_all()

        # 8.49: the number of layers
        rows = calc([f"log₁₆(10⁶) = {H['layers_exact']}", f"10⁶ ÷ 16 = {num(H['layer1'])}"], size=46).move_to(UP * 0.4)
        cap = VGroup(txt(f"M = {H['M']}", size=30, color=HILITE), txt(f"N = {num(H['n'])}", size=30, color=HILITE)).arrange(RIGHT, buff=0.8).next_to(rows, UP, buff=0.7)
        five = txt("≈ 5", size=36, weight=BOLD, color=GOOD).next_to(rows, DOWN, buff=0.6)
        with self.say("8.49") as (tr, t):
            self.cue(tr, t, {"uz": "jey taxminan en ning em asosli logarifmiga", "en": "that is, j is about the logarithm of n to the base m"})
            self.play(FadeIn(cap), run_time=0.6)
            self.cue(tr, t, {"uz": "toʻrt butun yuzdan toʻqson sakkiz", "en": "four point nine eight"})
            self.play(FadeIn(rows[0]), FadeIn(five), run_time=0.8)
            self.cue(tr, t, {"uz": "oltmish ikki ming besh yuzta tugun", "en": "sixty-two thousand five hundred nodes"})
            self.play(FadeIn(rows[1]), run_time=0.7)
        self.clear_all()

        # 8.50: draw a million levels and count: the formula's sizes beside the counts
        head = VGroup(txt(label("m7l7_layer"), size=22, color=GREY_B), txt(label("m7l7_simulated"), size=22, color=GREY_B), txt("N · M⁻ʲ", size=22, color=GREY_B))
        sim = H["simulated"]
        rows = VGroup()
        for j, cnt in enumerate(sim):
            w = max(5.0 * math.log10(max(cnt, 1)) / 6.0, 0.05)
            bar = Rectangle(width=w, height=0.38, stroke_width=0, fill_color=RLBLUE, fill_opacity=0.9)
            lab = txt(str(j), size=24, color=GREY_B)
            c = txt(num(cnt), size=22).next_to(bar, RIGHT, buff=0.15)
            form = txt(num(H["sizes"][j]) if j < len(H["sizes"]) else "—", size=22, color=HILITE)
            rows.add(VGroup(lab, bar, c, form))
        for j, r in enumerate(rows):
            y = 1.9 - 0.62 * j
            r[0].move_to([-5.4, y, 0])
            r[1].align_to([-4.8, 0, 0], LEFT).set_y(y)
            r[2].next_to(r[1], RIGHT, buff=0.15)
            r[3].move_to([5.0, y, 0])
        head[0].move_to([-5.4, 2.6, 0])
        head[1].move_to([-2.3, 2.6, 0])
        head[2].move_to([5.0, 2.6, 0])
        with self.say("8.50") as (tr, t):
            self.cue(tr, t, {"uz": "bir million marta daraja olamiz", "en": "We draw a million levels"})
            self.play(FadeIn(head), run_time=0.5)
            self.cue(tr, t, {"uz": "nechta tugun yetib borishini", "en": "how many nodes reach each layer"})
            self.play(LaggedStart(*[FadeIn(r[:3]) for r in rows], lag_ratio=0.2), run_time=1.6)
            self.cue(tr, t, {"uz": "xuddi formula aytganidek", "en": "just as the formula says"})
            self.play(LaggedStart(*[FadeIn(r[3]) for r in rows], lag_ratio=0.15), run_time=1.2)
        self.clear_all()

        # 8.51: a skip list: O(log N) hops
        g = layers_graph(width=7.0, gap=1.0).scale(0.9).move_to(LEFT * 2.2 + DOWN * 0.1)
        hops = VGroup(txt("O(log N)", size=40, weight=BOLD, color=GOOD), txt("vs", size=26, color=GREY_B), txt("O(N)", size=40, weight=BOLD, color=RLRED)).arrange(DOWN, buff=0.25).move_to(RIGHT * 4.4 + UP * 0.4)
        ref = txt("Malkov and Yashunin (2018) · HNSW", size=24, color=GREY_B).to_edge(DOWN, buff=SAFE + 0.5)
        with self.say("8.51") as (tr, t):
            self.cue(tr, t, {"uz": "sakrovchi roʻyxatning oʻzi", "en": "precisely a skip list"})
            self.play(FadeIn(g), run_time=0.8)
            self.cue(tr, t, {"uz": "taxminan log en ta sakrash", "en": "log n hops"})
            self.play(FadeIn(hops, lag_ratio=0.3), run_time=0.9)
            self.cue(tr, t, {"uz": "ikki ming oʻn sakkizinchi yildagi", "en": "twenty eighteen"})
            self.play(FadeIn(ref), run_time=0.5)
        self.clear_all()


SCENES = ["S08Geometric"]
