"""Module 7, Lecture 7, section 2 (Part 0) — worked example: our corpus does not need an index. Lines 2.8-2.14.
Numbers: N["project_bytes"] / ["project_mb"] (30.2 MB), N["agent"][law] (the class agent's corpus, per language's law: articles, megabytes,
headroom), N["ms"][0] / N["hnsw_ms"] / N["saved_ms"] (2 ms, 0.3 ms, 1.7 ms: the slide's), N["scan_limit"], N["headroom_project"] (4.5).
The class agent's articles are not embedded in any recording yet: recording R1."""
from m7_lecture07_kit import *


def lograil(lo=2, hi=9, width=12.0):
    """A log10 axis 10^lo .. 10^hi; returns (group, x(n))."""
    x0 = -width / 2
    f = lambda n: x0 + width * (math.log10(n) - lo) / (hi - lo)
    ax = Line([x0, 0, 0], [x0 + width, 0, 0], color=GREY_B, stroke_width=3)
    ticks = VGroup(*[VGroup(Line([f(10 ** e), -0.1, 0], [f(10 ** e), 0.1, 0], color=GREY_B, stroke_width=2),
                            txt(f"10^{e}".replace("^2", "²").replace("^3", "³").replace("^4", "⁴").replace("^5", "⁵").replace("^6", "⁶")
                                .replace("^7", "⁷").replace("^8", "⁸").replace("^9", "⁹"), size=18, color=GREY_B).move_to([f(10 ** e), -0.35, 0]))
                     for e in range(lo, hi + 1)])
    return VGroup(ax, ticks), f


class S02Corpus(Scene7):
    def construct(self):
        self.section_card(2)
        # 2.8: the project's corpus in bytes
        rows = calc([f"{num(7368)} × {num(N['d'])} × 4 B", f"= {num(N['project_bytes'])} B", f"≈ {N['project_mb']} MB"], size=36).move_to(LEFT * 3.2 + UP * 0.2)
        rows[2].set_color(HILITE)
        ram = Rectangle(width=4.2, height=2.8, stroke_color=GREY_B, stroke_width=3).move_to(RIGHT * 3.6 + UP * 0.2)
        ram_name = txt("RAM", size=24, color=GREY_B).next_to(ram, UP, buff=0.15)
        block = Rectangle(width=0.35, height=0.35, stroke_width=0, fill_color=HILITE, fill_opacity=0.9).move_to(ram.get_corner(DL) + np.array([0.4, 0.4, 0]))
        with self.say("2.8") as (tr, t):
            self.cue(tr, t, {"uz": "Kurs loyihasining korpusida", "en": "The course project's corpus has"})
            self.play(FadeIn(rows[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "oʻttiz butun oʻndan ikki megabayt", "en": "thirty point two megabytes"})
            self.play(FadeIn(rows[1]), FadeIn(rows[2]), run_time=0.8)
            self.cue(tr, t, {"uz": "xotirasiga sigʻadi", "en": "fits in the memory"})
            self.play(FadeIn(ram), FadeIn(ram_name), FadeIn(block), run_time=0.8)
        self.clear_all()

        # 2.9: the class agent's corpus is smaller still
        a = AG
        big = Rectangle(width=4.0, height=1.0, stroke_width=0, fill_color=HILITE, fill_opacity=0.9)
        small = Rectangle(width=max(4.0 * a["megabytes"] / N["project_mb"], 0.08), height=1.0, stroke_width=0, fill_color=GOOD, fill_opacity=0.9)
        n1 = VGroup(tagged(num(7368), label("m7_articles"), size=24, color=GREY_B), txt(f"{N['project_mb']} MB", size=30, weight=BOLD, color=HILITE)).arrange(RIGHT, buff=0.4)
        n2 = VGroup(tagged(num(a["articles"]), label("m7_articles"), size=24, color=GREY_B), txt(f"{a['megabytes']} MB", size=30, weight=BOLD, color=GOOD)).arrange(RIGHT, buff=0.4)
        g1 = VGroup(n1, big).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        g2 = VGroup(n2, small).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        VGroup(g1, g2).arrange(DOWN, aligned_edge=LEFT, buff=0.8).move_to(UP * 0.0)
        with self.say("2.9") as (tr, t):
            self.play(FadeIn(g1), run_time=0.6)
            self.cue(tr, t, {"uz": "bundan ham kichik", "en": "smaller still"})
            self.play(FadeIn(g2), FadeIn(rec(1)), run_time=0.8)
            self.cue(tr, t, {"uz": "megabayt", "en": "megabyte"})
            self.play(Indicate(small, color=WHITE, scale_factor=1.3), run_time=0.7)
        self.clear_all()

        # 2.10: a scan: 2 ms, recall exactly 1
        bar = Rectangle(width=6.0, height=0.6, stroke_width=0, fill_color=HILITE, fill_opacity=0.9).move_to(LEFT * 1.4 + UP * 0.6)
        ms = txt(f"{N['ms'][0]} ms", size=34, weight=BOLD).next_to(bar, RIGHT, buff=0.3)
        rec_ = VGroup(txt(label("recall"), size=30, color=GREY_B), txt("1.000", size=44, weight=BOLD, color=GOOD)).arrange(RIGHT, buff=0.4).move_to(DOWN * 1.2)
        why = txt("(= exact)", size=26, color=GREY_B).next_to(rec_, DOWN, buff=0.3)
        with self.say("2.10") as (tr, t):
            self.cue(tr, t, {"uz": "taxminan ikki millisekundda", "en": "roughly two milliseconds"})
            self.play(GrowFromEdge(bar, LEFT), FadeIn(ms), run_time=0.9)
            self.cue(tr, t, {"uz": "toʻliqlik esa usulning oʻzidan kelib chiqib aynan birga teng", "en": "recall exactly one by construction"})
            self.play(FadeIn(rec_), FadeIn(why), run_time=0.8)
            self.cue(tr, t, {"uz": "yoʻqotadigan narsa ham yoʻq", "en": "nothing to lose"})
            self.play(Indicate(rec_[1], color=GOOD, scale_factor=1.15), run_time=0.7)
        self.clear_all()

        # 2.11: 2 ms vs 0.3 ms: 1.7 ms bought, at a price
        b1 = Rectangle(width=6.0, height=0.5, stroke_width=0, fill_color=HILITE, fill_opacity=0.9)
        b2 = Rectangle(width=6.0 * N["hnsw_ms"] / N["ms"][0], height=0.5, stroke_width=0, fill_color=GOOD, fill_opacity=0.9)
        bars = VGroup(b1, b2).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(LEFT * 1.0 + UP * 1.4)
        t1 = txt(f"{N['ms'][0]} ms", size=28).next_to(b1, RIGHT, buff=0.2)
        t2 = txt(f"{N['hnsw_ms']} ms", size=28).next_to(b2, RIGHT, buff=0.2)
        gain = txt(f"− {N['saved_ms']} ms", size=40, weight=BOLD, color=GOOD).move_to(RIGHT * 4.6 + UP * 1.4)
        price = VGroup(chip(label("m7l7_build_step"), color=RLRED, size=24), chip(label("m7l7_dependency"), color=RLRED, size=24),
                       chip(label("m7l7_recall_below_one"), color=RLRED, size=24)).arrange(RIGHT, buff=0.35).move_to(DOWN * 1.3)
        with self.say("2.11") as (tr, t):
            self.play(FadeIn(b1), FadeIn(t1), run_time=0.5)
            self.cue(tr, t, {"uz": "millisekundning oʻndan uch qismida", "en": "three tenths of a millisecond"})
            self.play(FadeIn(b2), FadeIn(t2), run_time=0.7)
            self.cue(tr, t, {"uz": "bir butun oʻndan yetti millisekund", "en": "one point seven milliseconds"})
            self.play(FadeIn(gain, shift=UP * 0.2), run_time=0.6)
            self.cue(tr, t, {"uz": "indeks qurish qadami", "en": "a build step"})
            self.play(FadeIn(price[0]), run_time=0.4)
            self.cue(tr, t, {"uz": "qoʻshimcha bogʻliqlik", "en": "a dependency"})
            self.play(FadeIn(price[1]), run_time=0.4)
            self.cue(tr, t, {"uz": "birdan past toʻliqlik", "en": "recall below one"})
            self.play(FadeIn(price[2]), run_time=0.4)
        self.clear_all()

        # 2.12: the rule of thumb on a log axis
        rail, f = lograil(2, 9, 12.0)
        rail.move_to(DOWN * 0.3)
        f = lambda n: -6.0 + 12.0 * (math.log10(n) - 2) / 7
        y0 = rail[0].get_center()[1]
        cut = DashedLine([f(N["scan_limit"]), y0 - 1.0, 0], [f(N["scan_limit"]), y0 + 1.4, 0], color=RLBLUE, stroke_width=4)
        scan = txt(label("m7l7_scan"), size=34, weight=BOLD, color=GOOD).move_to([f(1500), y0 + 1.0, 0])
        index = txt(label("index"), size=34, weight=BOLD, color=HILITE).move_to([f(10 ** 7.5), y0 + 1.0, 0])
        here = VGroup(Dot([f(AG["articles"]), y0, 0], radius=0.1, color=GOOD), Dot([f(7368), y0, 0], radius=0.1, color=HILITE))
        with self.say("2.12") as (tr, t):
            self.play(FadeIn(rail), run_time=0.6)
            self.cue(tr, t, {"uz": "taxminan oʻttiz uch ming vektordan kam", "en": "below roughly thirty-three thousand"})
            self.play(Create(cut), FadeIn(scan), FadeIn(here), run_time=0.9)
            self.cue(tr, t, {"uz": "bir milliondan bir milliardgacha", "en": "a million to a billion"})
            self.play(FadeIn(index), run_time=0.6)
            self.cue(tr, t, {"uz": "Qachon indekslamaslik kerakligini bilish", "en": "Knowing when not to index"})
            self.play(Indicate(scan, color=GOOD, scale_factor=1.15), run_time=0.7)
        self.clear_all()

        # 2.13: pause
        card = pause_card(label("m7l7_pause_which"), VGroup(tagged(num(AG["articles"]), label("m7_articles"), size=30, value_color=GOOD, value_weight=BOLD),
                                                            tagged(num(7368), label("m7_articles"), size=30, value_color=HILITE, value_weight=BOLD)).arrange(RIGHT, buff=1.0))
        with self.say("2.13") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 2.14: the answer
        rows = calc([f"{num(N['scan_limit'])} ÷ {num(AG['articles'])}  ≈  {AG['headroom']}", f"{num(N['scan_limit'])} ÷ {num(7368)}  ≈  {N['headroom_project']}"], size=40).move_to(UP * 0.7)
        verdict = chip(label("m7l7_we_scan"), color=GOOD, size=34).move_to(DOWN * 1.5)
        with self.say("2.14") as (tr, t):
            self.cue(tr, t, {"uz": "Oʻttiz uch ming", "en": "Thirty-three thousand is about"})
            self.play(FadeIn(rows[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "toʻrt yarim marta", "en": "four and a half times"})
            self.play(FadeIn(rows[1]), run_time=0.7)
            self.cue(tr, t, {"uz": "Biz hammasini koʻrib chiqamiz", "en": "We scan"})
            self.play(FadeIn(verdict, shift=UP * 0.2), run_time=0.6)
        self.clear_all()


SCENES = ["S02Corpus"]
