"""Module 7, Lecture 6, section 4 (Part 0) — why BM25 damps repeated terms. Lines 4.17-4.21.
Numbers: N["sat_2dp"] (0.45, 0.63, 0.89, as the slide prints them; recomputed in test_l06.py), N["sat_pause"] 0.71,
N["sat_pause_gain"] 0.09, N["k1"], N["repeats"] 10. The curve is f / (f + k1), the slide's formula for a document of average length."""
from m7_lecture06_kit import *

K1 = N["k1"]


def sat_graph():
    ax = curve_axes().move_to(UP * 0.1)
    raw = ax.plot(lambda f: min(f / 12, 1.0), x_range=[0, 12], color=GREY_B, stroke_width=3)
    sat = ax.plot(lambda f: f / (f + K1), x_range=[0.01, 12], color=SPARSE, stroke_width=5)
    names = VGroup(txt(label("m7l6_raw_counts"), size=20, color=GREY_B).move_to(ax.c2p(8.6, 0.42)))
    return ax, raw, sat, names


class S04Damping(Scene7):
    def construct(self):
        self.section_card(4)
        # 4.17: raw counts let one long repetitive article dominate
        lng = VGroup(txt(label("m7l6_long_repetitive"), size=26, color=GREY_A), tagged(N["repeats"], label("m7l6_times"), size=34, value_color=SPARSE, value_weight=BOLD)).arrange(DOWN, buff=0.25)
        sht = VGroup(txt(label("m7l6_short_precise"), size=26, color=GREY_A), tagged(1, label("m7l6_times"), size=34, value_color=GOLD, value_weight=BOLD)).arrange(DOWN, buff=0.25)
        VGroup(lng, sht).arrange(RIGHT, buff=2.4).move_to(UP * 0.4)
        win = VGroup(txt(label("m7l6_raw_counts"), size=24, color=GREY_B), cross(0.18)).arrange(RIGHT, buff=0.2).move_to(DOWN * 1.8)
        with self.say("4.17") as (tr, t):
            self.cue(tr, t, {"uz": "«Ish vaqti» iborasini oʻn marta takrorlagan modda", "en": "An article that says working time ten times"})
            self.play(FadeIn(lng), run_time=0.7)
            self.cue(tr, t, {"uz": "Agar oddiy sanoqdan foydalansak", "en": "Raw counts would let"})
            self.play(FadeIn(sht), FadeIn(win), run_time=0.8)
            self.cue(tr, t, {"uz": "har bir soʻrovda ustun kelib qolardi", "en": "dominate every query"})
            self.play(Indicate(lng, color=RLRED, scale_factor=1.08), run_time=0.7)
        self.clear_all()

        # 4.18: the saturation curve with the slide's three points
        ax, raw, sat, names = sat_graph()
        pts = VGroup(*[VGroup(Dot(ax.c2p(f, f / (f + K1)), color=HILITE, radius=0.08),
                              txt(f"{N['sat_2dp'][str(f)]:.2f}", size=24, color=HILITE).next_to(ax.c2p(f, f / (f + K1)), DR if f == 1 else UP, buff=0.12))
                       for f in (1, 2, 10)])
        with self.say("4.18") as (tr, t):
            self.cue(tr, t, {"uz": "key bir qatnashgan had toʻyinadi", "en": "the k one term saturates"})
            self.play(FadeIn(ax), FadeIn(names), Create(raw), Create(sat), run_time=1.4)
            self.cue(tr, t, {"uz": "birinchi uchrash", "en": "the first occurrence"})
            self.play(FadeIn(pts[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "ikkinchisi uni", "en": "the second takes it"})
            self.play(FadeIn(pts[1]), run_time=0.6)
            self.cue(tr, t, {"uz": "oʻninchisi esa", "en": "the tenth only to"})
            self.play(FadeIn(pts[2]), run_time=0.6)
        self.clear_all()

        # 4.19: b does the same for length
        a_ = VGroup(txt(label("m7l6_long_repetitive"), size=24, color=GREY_A), Rectangle(width=4.4, height=0.5, stroke_width=0, fill_color=GREY_B, fill_opacity=0.8)).arrange(DOWN, buff=0.15)
        b_ = VGroup(txt(label("m7l6_short_precise"), size=24, color=GREY_A), Rectangle(width=1.6, height=0.5, stroke_width=0, fill_color=GOLD, fill_opacity=0.8)).arrange(DOWN, buff=0.15)
        VGroup(a_, b_).arrange(RIGHT, buff=1.2, aligned_edge=DOWN).move_to(UP * 0.5)
        frac = txt(NAME["scr_len"], size=36, color=SPARSE).move_to(DOWN * 1.5)
        with self.say("4.19") as (tr, t):
            self.cue(tr, t, {"uz": "Bi esa uzunlik uchun xuddi shunday vazifani bajaradi", "en": "does the matching job for length"})
            self.play(FadeIn(a_), FadeIn(b_), run_time=0.8)
            self.cue(tr, t, {"uz": "hujjat uzunligining oʻrtacha uzunlikka nisbatiga boʻlamiz", "en": "divide by the length of the document"})
            self.play(FadeIn(frac), run_time=0.7)
            self.cue(tr, t, {"uz": "faqat hajmi hisobiga", "en": "sheer size"})
            self.play(Indicate(a_, color=RLRED, scale_factor=1.05), run_time=0.7)
        self.clear_all()

        # 4.20: pause
        card = pause_card(label("m7l6_pause_sat"), tagged(K1, NAME["scr_k1"], size=34, value_color=HILITE, value_weight=BOLD, after=False))
        with self.say("4.20") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 4.21: the answer: 3 / (3 + 1.2) = 0.71; adds 0.09 over the second
        ax, raw, sat, names = sat_graph()
        p2, p3 = ax.c2p(2, 2 / (2 + K1)), ax.c2p(3, 3 / (3 + K1))
        rows = calc([f"3 / (3 + {K1}) = {N['sat_pause']:.2f}", f"+ {N['sat_pause_gain']:.2f}"], size=30).to_edge(RIGHT, buff=1.0).shift(UP * 1.2)
        d3 = VGroup(Dot(p3, color=HILITE, radius=0.09), Line(p2, [p3[0], p2[1], 0], color=GREY_B), Line([p3[0], p2[1], 0], p3, color=HILITE, stroke_width=6))
        with self.say("4.21") as (tr, t):
            self.play(FadeIn(ax), Create(sat), run_time=0.9)
            self.cue(tr, t, {"uz": "Uchni uch qoʻshuv bir butun oʻndan ikkiga boʻlsak", "en": "Three over three plus one point two"})
            self.play(FadeIn(rows[0]), FadeIn(d3[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "yuzdan toʻqqiz ulush qoʻshadi", "en": "adds only about nine hundredths"})
            self.play(FadeIn(rows[1]), FadeIn(d3[1:]), run_time=0.8)
            self.cue(tr, t, {"uz": "susaytirish aynan shuni anglatadi", "en": "that is exactly what damping means"})
            self.play(Indicate(sat, color=HILITE), run_time=0.7)
        self.clear_all()


SCENES = ["S04Damping"]
