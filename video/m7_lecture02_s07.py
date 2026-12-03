"""Module 7, Lecture 2, section 7 (Part 0) — parallel or sequential. Lines 7.48-7.55.
Numbers: N["parallel_calls"] (three), N["q2_listed"], N["q2_fetched"], N["q2_fetch_steps"] (the recorded under-18 run),
N["q3_steps"] (seven). Line 53 is a beat that needs recording R2 (shown as a labelled hypothetical shape)."""
from m7_lecture02_kit import *


def seq_row(n=3, scale=1.0):
    items = []
    for i in range(n):
        items += [node(label("model"), color=THINK, width=1.7, height=0.7, size=20),
                  node(label("call"), color=GOOD, width=1.3, height=0.7, size=20)]
    row = VGroup(*items).arrange(RIGHT, buff=0.35)
    arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.05, stroke_width=3, tip_length=0.15, color=WHITE)
                      for a, b in zip(items, items[1:])])
    return VGroup(row, arrows).scale(scale)


def fan(n=N["parallel_calls"]):
    a = node(label("model"), color=THINK, width=1.7, height=0.7, size=20)
    calls = VGroup(*[node(label("call"), color=GOOD, width=1.3, height=0.7, size=20) for _ in range(n)]).arrange(DOWN, buff=0.2)
    b = node(label("model"), color=THINK, width=1.7, height=0.7, size=20)
    calls.next_to(a, RIGHT, buff=1.1)
    b.next_to(calls, RIGHT, buff=1.1)
    arrows = VGroup(*[Arrow(a.get_right(), c.get_left(), buff=0.05, stroke_width=3, tip_length=0.15, color=WHITE) for c in calls],
                    *[Arrow(c.get_right(), b.get_left(), buff=0.05, stroke_width=3, tip_length=0.15, color=WHITE) for c in calls])
    return VGroup(a, calls, b, arrows)


class S07Parallel(Scene7):
    def construct(self):
        self.section_card(7)
        # 48: Lecture 1's loop is sequential
        s = seq_row().move_to(UP * 0.4)
        name = txt(label("m7l2_sequential"), size=32, weight=BOLD, color=GOOD).next_to(s, UP, buff=0.6)
        with self.say("7.48") as (tr, t):
            self.cue(tr, t, {"uz": "Riekt sikli ketma-ket", "en": "ReAct loop of the first lecture"})
            self.play(FadeIn(name), FadeIn(s), run_time=1.0)
            self.cue(tr, t, {"uz": "bir navbatda bitta", "en": "one call per turn"})
            self.play(LaggedStart(*[Indicate(x, color=GOOD, scale_factor=1.1) for x in s[0] if x.width < 1.5], lag_ratio=0.3),
                      run_time=0.9)
            self.cue(tr, t, {"uz": "Baʼzan bu behuda", "en": "Sometimes that is wasteful"})
            self.play(Indicate(s, color=HILITE, scale_factor=1.03), run_time=0.8)
        self.clear_all()

        # 49: the test question, and the diagram of the slide (sequential above, parallel fan below)
        seq = seq_row(2, 0.9).move_to(UP * 1.7)
        seq_n = txt(label("m7l2_sequential"), size=24, weight=BOLD, color=GOOD).next_to(seq, UP, buff=0.2)
        fn = fan().move_to(DOWN * 0.7 + LEFT * 0.5)
        fn_n = txt(label("m7l2_parallel"), size=24, weight=BOLD, color=HILITE).next_to(fn, UP, buff=0.2).align_to(seq_n, LEFT)
        test = txt("?", size=56, weight=BOLD, color=RLRED).next_to(seq, RIGHT, buff=0.5)
        with self.say("7.49") as (tr, t):
            self.cue(tr, t, {"uz": "bitta tekshiruv savolini", "en": "The test question"})
            self.play(FadeIn(test), FadeIn(seq), FadeIn(seq_n), run_time=0.8)
            self.cue(tr, t, {"uz": "Agar ha boʻlsa", "en": "If yes"})
            self.play(FadeIn(fn), FadeIn(fn_n), run_time=1.0)
        self.clear_all()

        # 50: the recorded run: both article numbers were already in the first search result
        listed = N["q2_listed"]
        assert FACT["week"] in listed and FACT["minors"] in listed and [str(a) for a in N["q2_fetched"]] == [FACT["week"], FACT["minors"]]
        first = VGroup(txt(label("m7_search"), size=24, color=GOOD),
                       VGroup(*[chip(fill(label("m7l2_scr_art"), id=i), color=HILITE if i in (FACT["week"], FACT["minors"]) else GREY_D, size=22)
                                for i in listed]).arrange(RIGHT, buff=0.25)).arrange(DOWN, buff=0.3).move_to(UP * 2.0)
        steps = VGroup(*[VGroup(txt(f"{k}", size=22, color=GREY_B),
                                mono(fill(label("m7l2_scr_fetch_call"), fetch=FETCH, id=a), size=24, color=GOOD)).arrange(RIGHT, buff=0.3)
                         for k, a in zip(N["q2_fetch_steps"], N["q2_fetched"])]).arrange(DOWN, buff=0.35).move_to(DOWN * 0.7)
        one_turn = VGroup(mono(fill(label("m7l2_scr_fetch_call"), fetch=FETCH, id=N["q2_fetched"][0]), size=24, color=GOOD),
                          mono(fill(label("m7l2_scr_fetch_call"), fetch=FETCH, id=N["q2_fetched"][1]), size=24, color=GOOD)).arrange(DOWN, buff=0.2)
        one_turn_box = SurroundingRectangle(one_turn, buff=0.25, color=RLBLUE, corner_radius=0.1)
        real = txt(label("m7_real_run"), size=20, color=GREY_B).to_edge(DOWN, buff=SAFE + 0.9)
        with self.say("7.50") as (tr, t):
            self.play(FadeIn(real), run_time=0.4)
            self.cue(tr, t, {"uz": "Oʻn sakkiz yoshgacha", "en": "In the under-eighteen question"})
            self.play(FadeIn(steps), run_time=0.8)
            self.cue(tr, t, {"uz": "birinchi qidiruv natijasida", "en": "already visible in the first search"})
            self.play(FadeIn(first, shift=DOWN * 0.2), run_time=0.8)
            self.cue(tr, t, {"uz": "Demak, ularni bitta", "en": "They could have been asked"})
            one_turn.move_to(steps)
            one_turn_box.move_to(one_turn)
            self.play(Transform(steps, one_turn), FadeIn(one_turn_box), run_time=1.0)
        self.clear_all()

        # 51: three sequential calls re-read the prefix three times, together once
        pref = lambda: Rectangle(width=2.0, height=0.45, stroke_width=0, fill_color=RLBLUE, fill_opacity=0.9)
        rows = VGroup(*[VGroup(*[pref() for _ in range(k)]).arrange(RIGHT, buff=0.08) for k in (1, 2, 3)])
        seq_rows = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        together = VGroup(pref())
        left = VGroup(txt(label("m7l2_sequential"), size=26, color=GOOD), seq_rows).arrange(DOWN, buff=0.4)
        right = VGroup(txt(label("m7l2_parallel"), size=26, color=HILITE), together).arrange(DOWN, buff=0.4).align_to(left, UP)
        VGroup(left, right).arrange(RIGHT, buff=1.6, aligned_edge=UP).move_to(UP * 0.4)
        with self.say("7.51") as (tr, t):
            self.cue(tr, t, {"uz": "Uchta chaqiruv ketma-ket", "en": "Three calls in sequence"})
            self.play(FadeIn(left[0]), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.4), run_time=1.4)
            self.cue(tr, t, {"uz": "birgalikda yuborilsa", "en": "sent together"})
            self.play(FadeIn(right), run_time=0.6)
            self.cue(tr, t, {"uz": "har bir navbat oldingi", "en": "every turn re-reads"})
            self.play(Indicate(seq_rows, color=RLRED, scale_factor=1.04), Indicate(together, color=GOOD, scale_factor=1.1),
                      run_time=0.7)
        self.clear_all()

        # 52: parallel calls cannot react to each other: the usual shape is fan-out, then one sequential step
        fn = fan().move_to(LEFT * 1.5 + UP * 0.9)
        step_after = VGroup(node(label("call"), color=GOOD, width=1.3, height=0.7, size=20), node(label("model"), color=THINK, width=1.7, height=0.7, size=20)
                            ).arrange(RIGHT, buff=0.35)
        step_after.next_to(fn, RIGHT, buff=0.35).align_to(fn, UP).shift(DOWN * 0.8)
        link = Arrow(fn[2].get_right(), step_after[0].get_left(), buff=0.05, stroke_width=3, tip_length=0.15, color=WHITE)
        link2 = Arrow(step_after[0].get_right(), step_after[1].get_left(), buff=0.05, stroke_width=3, tip_length=0.15, color=WHITE)
        with self.say("7.52") as (tr, t):
            self.cue(tr, t, {"uz": "Lekin parallel chaqiruvlar", "en": "parallel calls cannot react"})
            self.play(FadeIn(fn), run_time=0.8)
            self.cue(tr, t, {"uz": "Agar qaysi modda", "en": "If which provision we need"})
            self.play(Indicate(fn[1], color=RLRED, scale_factor=1.06), run_time=0.7)
            self.cue(tr, t, {"uz": "Odatda shakl mana", "en": "The usual shape"})
            self.play(GrowArrow(link), FadeIn(step_after[0]), GrowArrow(link2), FadeIn(step_after[1]), run_time=1.0)
        self.clear_all()

        # 53: sequential = Lecture 1's loop; parallel = where the dependence disappears. R2: no recording yet
        shape = code(fill(label("m7l2_scr_turn_shape"), fetch=FETCH, first=N["q2_fetched"][0], second=N["q2_fetched"][1]).split("\n"), size=17)
        shaped = hypo(shape).move_to(UP * 0.4)
        s2 = chip(label("m7l2_sequential"), color=GOOD, size=26)
        p2 = chip(label("m7l2_parallel"), color=HILITE, size=26)
        VGroup(s2, p2).arrange(RIGHT, buff=0.8).to_edge(DOWN, buff=SAFE + 0.8)
        with self.say("7.53") as (tr, t):
            self.play(FadeIn(rec_note(2)), FadeIn(shaped), run_time=0.8)
            self.cue(tr, t, {"uz": "Demak, ketma-ket ishlash", "en": "sequential is the loop"})
            self.play(FadeIn(s2), run_time=0.5)
            self.cue(tr, t, {"uz": "Parallel ishlash esa", "en": "Parallel is for"})
            self.play(FadeIn(p2), run_time=0.5)
        self.clear_all()

        # 54: pause on the recorded seven-step minimum-wage run
        tiles = VGroup()
        for k, (th, ac, obs) in enumerate(turns("q3_min_wage"), 1):
            kind = ac.split("[")[0]
            col = GOOD if kind == "search" else HILITE if kind == FETCH else RLBLUE
            tiles.add(VGroup(txt(str(k), size=22, color=col), mono(short(ac, 26), size=20, color=GREY_A)).arrange(DOWN, buff=0.08))
        assert len(tiles) == N["q3_steps"]
        tiles.arrange_in_grid(rows=3, cols=3, buff=(0.6, 0.45)) if not UK else tiles.arrange(RIGHT, buff=0.6)   # four tiles: one row
        tiles = fit(tiles, 12.4).move_to(UP * 1.9)
        card = pause([label("m7l2_pause_pair")]).next_to(tiles, DOWN, buff=0.3)
        with self.say("7.54") as (tr, t):
            self.cue(tr, t, {"uz": "yetti qadamli yurishimizdan", "en": "four-step minimum-wage run"})
            self.play(FadeIn(tiles), run_time=0.8)
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 55: how the result comes back
        back = VGroup(node(label("call"), color=GOOD, width=1.6, height=0.8, size=22), Arrow(LEFT * 0.5, RIGHT * 0.5, color=WHITE),
                      node(label("model"), color=THINK, width=2.0, height=0.8, size=22)).arrange(RIGHT, buff=0.3)
        with self.say("7.55") as (tr, t):
            self.play(FadeIn(back), run_time=0.7)
            self.play(Indicate(back[1], color=HILITE), run_time=0.6)
        self.clear_all()


SCENES = ["S07Parallel"]
