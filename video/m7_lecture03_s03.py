"""Module 7, Lecture 3, section 3 (Part 0) — where the session runs out: S + (t-1) a <= 32,000. Lines 3.17-3.24.
Numbers: N["window"], N["fixed_part"], N["a_uncapped"] / ["a_capped"] / ["a_pause"], N["room"], N["quot_*"], N["fits_*"] (11, 62, 31),
N["last_sent_uncapped"] / ["next_sent_uncapped"] (31,200 fits, 34,200 does not), N["gain"] = 5.6 (all recomputed in test_l03.py).
The window and the step sizes are the slide's model; a recorded run with a measured prompt size per turn is recording R1."""
from m7_lecture03_kit import *


def arithmetic(a, quot, fits):
    """The three rows of 'how many turns': room, the quotient, whole steps plus the first turn."""
    return calc([f"{tok(N['window'])} − {tok(N['fixed_part'])} = {tok(N['room'])}",
                 f"{tok(N['room'])} ÷ {tok(a)} = {quot:g}",
                 f"{int(quot)} + 1 = {fits}"], size=32)


class S03Runout(Scene7):
    def construct(self):
        self.section_card(3)
        # 3.17: turn t sends the prefix plus t-1 steps; the run survives while that is at most the window
        ineq = txt(f"{tok(N['fixed_part'])} + (t − 1)·a  ≤  {tok(N['window'])}", size=44, color=WHITE).move_to(UP * 0.8)
        parts = VGroup(txt(label("m7_fixed_part"), size=24, color=THINK), txt(label("m7_each_step"), size=24, color=TRACE),
                       txt(label("context_window"), size=24, color=GREY_B)).arrange(RIGHT, buff=1.2).next_to(ineq, DOWN, buff=0.6)
        with self.say("3.17") as (tr, t):
            self.cue(tr, t, {"uz": "Har bir navbatda doimiy prefiks", "en": "Turn t sends the fixed prefix"})
            self.play(FadeIn(ineq), FadeIn(parts[0]), run_time=0.9)
            self.cue(tr, t, {"uz": "navbat raqamidan bitta kam qadam", "en": "plus t minus one steps"})
            self.play(FadeIn(parts[1]), run_time=0.6)
            self.cue(tr, t, {"uz": "oʻttiz ikki ming tokendan oshmaguncha", "en": "at or below thirty-two thousand tokens"})
            self.play(FadeIn(parts[2]), Indicate(ineq, color=HILITE, scale_factor=1.03), run_time=0.8)
        self.clear_all()

        # 3.18: uncapped: five full articles, a about 3,000 -> 11 turns
        head = tagged(tok(N["a_uncapped"]), label("m7l3_tokens_per_turn"), size=34, value_color=TRACE, value_weight=BOLD).to_edge(UP, buff=SAFE + 0.4)
        sub = txt(label("m7l3_uncapped"), size=28, color=GREY_B).next_to(head, DOWN, buff=0.2)
        rows = arithmetic(N["a_uncapped"], N["quot_uncapped"], N["fits_uncapped"]).move_to(DOWN * 0.7)
        with self.say("3.18") as (tr, t):
            self.play(FadeIn(head), FadeIn(sub), run_time=0.7)
            self.cue(tr, t, {"uz": "Oʻttiz ikki mingdan bir ming ikki yuzni ayirsak", "en": "Thirty-two thousand minus twelve hundred"})
            self.play(FadeIn(rows[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "Uni uch mingga boʻlsak", "en": "Divided by three thousand"})
            self.play(FadeIn(rows[1]), run_time=0.7)
            self.cue(tr, t, {"uz": "oʻnta toʻliq qadam", "en": "ten whole steps"})
            self.play(FadeIn(rows[2]), run_time=0.7)
            self.cue(tr, t, {"uz": "Jami oʻn bir navbat", "en": "Eleven turns in all"})
            self.play(Indicate(rows[2], color=HILITE, scale_factor=1.06), run_time=0.7)
        self.clear_all()

        # 3.19: turn 11 fits, turn 12 would not
        last = seg_bar([(N["fixed_part"], FIXED), (N["last_sent_uncapped"] - N["fixed_part"], TRACE)], width=9.0, height=0.6)
        nxt = seg_bar([(N["fixed_part"], FIXED), (N["next_sent_uncapped"] - N["fixed_part"], RLRED)], width=9.0, height=0.6)
        for b in (last, nxt):
            b.align_to(last[0], LEFT)
        names = [tagged(11, label("m7_turn"), after=False, size=26, color=GREY_B), tagged(12, label("m7_turn"), after=False, size=26, color=GREY_B)]
        rows = VGroup(last, nxt).arrange(DOWN, aligned_edge=LEFT, buff=1.0).move_to(LEFT * 0.3 + UP * 0.2)
        for r, nm, v, ok in zip(rows, names, (N["last_sent_uncapped"], N["next_sent_uncapped"]), (True, False)):
            nm.next_to(r, UP, buff=0.12).align_to(r, LEFT)
            r.add(nm, txt(tok(v), size=26, color=WHITE).next_to(nm, RIGHT, buff=0.4), (tick(0.2) if ok else cross(0.2)).next_to(r[0], RIGHT, buff=0.3))
        with self.say("3.19") as (tr, t):
            self.cue(tr, t, {"uz": "Oʻn birinchi navbat", "en": "Turn eleven sends"})
            self.play(FadeIn(rows[0]), run_time=0.9)
            self.cue(tr, t, {"uz": "Oʻn ikkinchi navbat", "en": "Turn twelve would send"})
            self.play(FadeIn(rows[1]), run_time=0.9)
        self.clear_all()

        # 3.20: capped: article number and the matching sentence only, a = 500 -> 62 turns
        head = tagged(tok(N["a_capped"]), label("m7l3_tokens_per_turn"), size=34, value_color=TRACE, value_weight=BOLD).to_edge(UP, buff=SAFE + 0.4)
        sub = txt(label("m7l3_capped"), size=28, color=GREY_B).next_to(head, DOWN, buff=0.2)
        rows = arithmetic(N["a_capped"], N["quot_capped"], N["fits_capped"]).move_to(DOWN * 0.7)
        with self.say("3.20") as (tr, t):
            self.play(FadeIn(head), FadeIn(sub), run_time=0.7)
            self.cue(tr, t, {"uz": "Oʻttiz ming sakkiz yuzni besh yuzga boʻlsak", "en": "Thirty thousand eight hundred over five hundred"})
            self.play(FadeIn(rows[0]), FadeIn(rows[1]), run_time=0.9)
            self.cue(tr, t, {"uz": "oltmish bitta toʻliq qadam", "en": "sixty-one whole steps"})
            self.play(FadeIn(rows[2]), run_time=0.7)
            self.cue(tr, t, {"uz": "Jami oltmish ikki navbat", "en": "Sixty-two turns in all"})
            self.play(Indicate(rows[2], color=HILITE, scale_factor=1.06), run_time=0.7)
        self.clear_all()

        # 3.21: capping bought 5.6 times the length
        b11 = turns_bar(N["fits_uncapped"], N["fits_capped"], name=txt(label("m7l3_uncapped"), size=24, color=GREY_B))
        b62 = turns_bar(N["fits_capped"], N["fits_capped"], name=txt(label("m7l3_capped"), size=24, color=GREY_B), color=GOOD)
        rows = VGroup(b11, b62).arrange(DOWN, aligned_edge=RIGHT, buff=0.7).move_to(UP * 0.4 + LEFT * 0.3)
        gain = tagged(f"× {N['gain']}", label("m7l3_trajectory"), size=38, value_color=HILITE, value_weight=BOLD).next_to(rows, DOWN, buff=0.7)
        with self.say("3.21") as (tr, t):
            self.cue(tr, t, {"uz": "Kuzatuvni cheklash", "en": "Capping the observation bought"})
            self.play(FadeIn(b11), FadeIn(b62), run_time=1.0)
            self.cue(tr, t, {"uz": "besh butun oʻndan olti marta", "en": "five and six-tenths times"})
            self.play(FadeIn(gain), run_time=0.7)
            self.cue(tr, t, {"uz": "narxni nazorat qilish", "en": "control the bill"})
            self.play(Indicate(gain, color=HILITE, scale_factor=1.05), run_time=0.6)
        self.clear_all()

        # 3.22: the window use is a straight line; the bill is the area under it
        ax = Axes(x_range=[0, 12, 1], y_range=[0, 8, 1], x_length=6.8, y_length=3.4, tips=False,
                  axis_config={"color": GREY_B, "include_ticks": False, "stroke_width": 2}).move_to(UP * 0.2)
        pts = [ax.c2p(t_, 1 + 0.5 * t_) for t_ in range(0, 12)]
        line_ = Line(pts[0], pts[-1], color=TRACE, stroke_width=5)
        area = Polygon(ax.c2p(0, 0), *pts, ax.c2p(11, 0), stroke_width=0, fill_color=RLRED, fill_opacity=0.35)
        names = VGroup(txt(label("m7l3_turns"), size=20, color=GREY_B).next_to(ax.x_axis, DOWN, buff=0.15),
                       txt(label("tokens"), size=20, color=GREY_B).next_to(ax.y_axis, UP, buff=0.15),
                       txt(label("the_bill"), size=24, color=RLRED).move_to(area.get_center() + DOWN * 0.3))
        with self.say("3.22") as (tr, t):
            self.cue(tr, t, {"uz": "toʻgʻri chiziq boʻylab", "en": "a straight line in t"})
            self.play(FadeIn(ax), FadeIn(names[:2]), Create(line_), run_time=1.0)
            self.cue(tr, t, {"uz": "barcha yuborishlarning yigʻindisi", "en": "the sum of all the sends"})
            self.play(FadeIn(area), FadeIn(names[2]), run_time=0.9)
            self.cue(tr, t, {"uz": "Narx esa uzunlikka kvadratik", "en": "quadratic in the length"})
            self.play(Indicate(names[2], color=RLRED, scale_factor=1.1), run_time=0.7)
        self.clear_all()

        # 3.23: pause: a cap of a thousand tokens
        card = pause_card(label("m7l3_pause_cap"), tagged(tok(N["a_pause"]), label("m7l3_tokens_per_turn"), size=34, value_color=HILITE, value_weight=BOLD))
        with self.say("3.23") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 3.24: the answer: 31, between 11 and 62
        rows = calc([f"{tok(N['room'])} ÷ {tok(N['a_pause'])} = {N['quot_pause']:g}", f"{int(N['quot_pause'])} + 1 = {N['fits_pause']}"], size=30).move_to(UP * 1.6)
        bars = VGroup(*[turns_bar(n, N["fits_capped"], name=tagged(tok(a), label("tokens"), size=22, color=GREY_B), color=c)
                        for n, a, c in ((N["fits_uncapped"], N["a_uncapped"], TRACE), (N["fits_pause"], N["a_pause"], HILITE), (N["fits_capped"], N["a_capped"], GOOD))])
        bars.arrange(DOWN, aligned_edge=RIGHT, buff=0.45).move_to(DOWN * 1.2 + LEFT * 0.3)
        with self.say("3.24") as (tr, t):
            self.cue(tr, t, {"uz": "Oʻttiz ming sakkiz yuzni bir mingga boʻlsak", "en": "Thirty thousand eight hundred over a thousand"})
            self.play(FadeIn(rows), run_time=0.9)
            self.cue(tr, t, {"uz": "demak, oʻttiz bir navbat", "en": "so thirty-one turns"})
            self.play(FadeIn(bars[1]), run_time=0.6)
            self.cue(tr, t, {"uz": "ikki marta kamaytirsak", "en": "Halving the cap"})
            self.play(FadeIn(bars[0]), FadeIn(bars[2]), run_time=0.9)
        self.clear_all()


SCENES = ["S03Runout"]
