"""Module 7, Lecture 3, section 7 (Part 0) — the cache tax of every rewrite. Lines 7.45-7.50.
Numbers (slide "The Cache Tax of Every Rewrite"; recomputed in test_l03.py): N["cents_new"] 15 and N["cents_cached"] 0.3 cents per million
(Lecture 1), N["price_ratio"] 50; turn 11: N["turn_send"] 6,200 = N["turn_cached"] 5,700 + N["turn_new"] 500, N["cost_normal_6dp"]
$0.000092; the rewrite: N["history"] 4,500 -> N["summary"] 600; the fixed prefix stays cached (N["rewrite_cached"] 1,200) and the summary plus
the turn's own step are new (N["rewrite_new"] 1,100): N["cost_rewrite_6dp"] $0.000169, N["rewrite_ratio"] 1.8, N["kept_percent"] 13."""
from m7_lecture03_kit import *

SCALE = N["turn_send"]                              # a bar as long as turn 11's prompt


def dollars(x):
    return txt(f"${x:.6f}", size=34, weight=BOLD, color=HILITE)


class S07CacheTax(Scene7):
    def construct(self):
        self.section_card(7)
        # 7.45: a rewrite changes the prompt from the edit point on: what came before stays cached, what follows is paid in full
        before = N["turn_cached"] - N["history"]
        bar = bar_with_text([(N["turn_cached"] - 1500, CACHED), (1500, NEWTOK), (N["turn_new"], NEWTOK)], width=10.5, total=SCALE,
                            left=None).move_to(UP * 0.5)
        edit = DashedLine(bar[0][1].get_right() + UP * 0.6 + DOWN * 0.0, bar[0][1].get_right() + DOWN * 1.1, color=HILITE, stroke_width=3)
        edit.move_to([bar[0][1].get_right()[0], 0.5 - 0.25, 0])
        tags = VGroup(txt(label("m7l3_cached"), size=24, color=GREY_B).next_to(bar[0][1], DOWN, buff=0.55),
                      txt(label("m7_cache_lost"), size=24, color=RLRED).next_to(bar[0][2], DOWN, buff=0.55).shift(RIGHT * 0.9),
                      txt(label("m7l3_edit_point"), size=22, color=HILITE).next_to(edit, UP, buff=0.1))
        with self.say("7.45") as (tr, t):
            self.cue(tr, t, {"uz": "qaysi tokenlar keshdan olinadi", "en": "which tokens are cached"})
            self.play(FadeIn(bar[0][:2]), FadeIn(tags[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "tahrir nuqtasidan boshlab", "en": "from the edit point onward"})
            self.play(FadeIn(edit), FadeIn(tags[2]), FadeIn(bar[0][2:]), FadeIn(tags[1]), run_time=0.9)
        self.clear_all()

        # 7.46: the two prices per million tokens, fifty times apart (Lecture 1's numbers)
        new = VGroup(txt(label("m7_new"), size=28, color=RLRED), tagged(f"{N['cents_new']:g}", label("cents_per_million"), size=34, value_color=HILITE, value_weight=BOLD)).arrange(DOWN, buff=0.25)
        cached = VGroup(txt(label("m7l3_cached"), size=28, color=GREY_B), tagged(f"{N['cents_cached']:g}", label("cents_per_million"), size=34, value_color=HILITE, value_weight=BOLD)).arrange(DOWN, buff=0.25)
        pair = VGroup(new, cached).arrange(RIGHT, buff=2.0).move_to(UP * 0.6)
        ratio = tagged(f"{N['price_ratio']} ×", label("m7_cheaper"), size=38, value_color=GOOD, value_weight=BOLD).move_to(DOWN * 1.5)
        setup = VGroup(tagged(tok(N["fixed_part"]), label("m7_fixed_part"), after=False, size=22, color=GREY_B),
                       tagged(tok(N["step"]), label("m7_each_step"), after=False, size=22, color=GREY_B)).arrange(RIGHT, buff=0.8).to_edge(UP, buff=SAFE + 0.4)
        with self.say("7.46") as (tr, t):
            self.cue(tr, t, {"uz": "doimiy qism bir ming ikki yuz token", "en": "a fixed part of twelve hundred tokens"})
            self.play(FadeIn(setup), run_time=0.6)
            self.cue(tr, t, {"uz": "Millionta yangi token", "en": "A new token costs"})
            self.play(FadeIn(new), run_time=0.7)
            self.cue(tr, t, {"uz": "millionta keshdagi token", "en": "a cached one"})
            self.play(FadeIn(cached), run_time=0.7)
            self.cue(tr, t, {"uz": "ellik baravar arzon", "en": "fifty times less"})
            self.play(FadeIn(ratio), run_time=0.6)
        self.clear_all()

        # 7.47: no rewrite: turn 11 = 5,700 cached + 500 new
        bar = bar_with_text([(N["turn_cached"], CACHED), (N["turn_new"], NEWTOK)], width=10.5, total=SCALE).move_to(UP * 0.7)
        title = tagged(N["turn"], label("m7_turn"), after=False, size=30, color=WHITE).next_to(bar, UP, buff=0.4).align_to(bar, LEFT)
        tot = tagged(tok(N["turn_send"]), label("tokens"), size=26, color=GREY_B).next_to(title, RIGHT, buff=0.6)
        c_tag = tagged(tok(N["turn_cached"]), label("m7l3_cached"), size=24, color=GREY_B).next_to(bar[0][1], DOWN, buff=0.4)
        n_tag = tagged(tok(N["turn_new"]), label("m7_new"), size=24, color=RLRED).next_to(bar[0][2], DOWN, buff=0.4).shift(RIGHT * 0.5)
        price = dollars(N["cost_normal_6dp"]).move_to(DOWN * 1.8)
        with self.say("7.47") as (tr, t):
            self.cue(tr, t, {"uz": "oʻn birinchi navbat", "en": "turn eleven sends"})
            self.play(FadeIn(title), FadeIn(bar), FadeIn(tot), run_time=0.9)
            self.cue(tr, t, {"uz": "shuning uchun ular keshdan olinadi", "en": "so they are cached"})
            self.play(FadeIn(c_tag), run_time=0.6)
            self.cue(tr, t, {"uz": "besh yuztasi esa yangi", "en": "five hundred are new"})
            self.play(FadeIn(n_tag), run_time=0.6)
            self.cue(tr, t, {"uz": "Bu navbat", "en": "The turn costs"})
            self.play(FadeIn(price), run_time=0.6)
        self.clear_all()

        # 7.48: after a rewrite: 4,500 of history -> 600; the prefix stays cached (1,200), the summary and the new step are new (1,100)
        top = bar_with_text([(N["fixed_part"], FIXED), (N["history"], TRACE), (N["turn_new"], GREY_D)], width=10.5, total=SCALE)
        low = bar_with_text([(N["fixed_part"], CACHED), (N["summary"], NEWTOK), (N["turn_new"], NEWTOK)], width=10.5, total=SCALE)
        both = VGroup(top, low).arrange(DOWN, aligned_edge=LEFT, buff=1.1).move_to(UP * 0.4)
        h_tag = tagged(tok(N["history"]), label("m7l3_history"), size=22, color=TRACE).next_to(top[0][2], UP, buff=0.2)
        s_tag = tagged(tok(N["summary"]), label("m7l3_summary"), size=22, color=HILITE).next_to(low[0][3], RIGHT, buff=0.3)
        arrow = Arrow(top[0][2].get_bottom(), low[0][2].get_top(), buff=0.1, color=WHITE)
        c_tag = tagged(tok(N["rewrite_cached"]), label("m7l3_cached"), size=24, color=GREY_B).next_to(low[0][1], DOWN, buff=0.4)
        n_tag = tagged(tok(N["rewrite_new"]), label("m7_new"), size=24, color=RLRED).next_to(VGroup(low[0][2], low[0][3]), DOWN, buff=0.4).shift(RIGHT * 0.5)
        price = dollars(N["cost_rewrite_6dp"]).move_to(DOWN * 2.4)
        with self.say("7.48") as (tr, t):
            self.cue(tr, t, {"uz": "Tarixdagi toʻrt ming besh yuz token", "en": "Four thousand five hundred tokens of history"})
            self.play(FadeIn(top), FadeIn(h_tag), run_time=0.8)
            self.cue(tr, t, {"uz": "olti yuz tokenlik xulosaga", "en": "a summary of six hundred"})
            self.play(GrowArrow(arrow), FadeIn(low[0][0]), FadeIn(low[0][1]), FadeIn(low[0][2]), FadeIn(s_tag), run_time=1.0)
            self.cue(tr, t, {"uz": "bir ming ikki yuz tokeni keshda qoladi", "en": "so its twelve hundred tokens stay cached"})
            self.play(FadeIn(c_tag), run_time=0.6)
            self.cue(tr, t, {"uz": "jami bir ming bir yuz token", "en": "are new, eleven hundred in all"})
            self.play(FadeIn(n_tag), run_time=0.6)
            self.cue(tr, t, {"uz": "Bu navbat dollarning", "en": "The turn costs"})
            self.play(FadeIn(price), run_time=0.5)
        self.clear_all()

        # 7.49: 1.8 times a normal turn; 13 percent of the history kept
        p1, p2 = dollars(N["cost_normal_6dp"]), dollars(N["cost_rewrite_6dp"])
        row = VGroup(VGroup(txt(label("m7l3_normal_turn"), size=24, color=GREY_B), p1).arrange(DOWN, buff=0.2),
                     txt("→", size=44), VGroup(txt(label("m7l3_rewrite_turn"), size=24, color=RLRED), p2).arrange(DOWN, buff=0.2)).arrange(RIGHT, buff=0.7).move_to(UP * 0.8)
        ratio = tagged(f"× {N['rewrite_ratio']}", label("m7l3_normal_turn"), size=40, value_color=RLRED, value_weight=BOLD).move_to(DOWN * 0.7)
        kept = tagged(f"{N['kept_percent']} %", label("m7l3_of_history_kept"), size=32, value_color=HILITE, value_weight=BOLD).move_to(DOWN * 1.8)
        with self.say("7.49") as (tr, t):
            self.play(FadeIn(row), run_time=0.7)
            self.cue(tr, t, {"uz": "bir butun oʻndan sakkiz marta", "en": "about one and eight-tenths times"})
            self.play(FadeIn(ratio), run_time=0.7)
            self.cue(tr, t, {"uz": "oʻn uch foizini", "en": "thirteen percent"})
            self.play(FadeIn(kept), run_time=0.7)
        self.clear_all()

        # 7.50: worth paying eventually, not early
        later = VGroup(tick(0.22), txt(label("m7l3_later"), size=34, color=GOOD)).arrange(RIGHT, buff=0.3)
        early = VGroup(cross(0.22), txt(label("m7l3_early"), size=34, color=RLRED)).arrange(RIGHT, buff=0.3)
        VGroup(later, early).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(UP * 0.3)
        with self.say("7.50") as (tr, t):
            self.cue(tr, t, {"uz": "oxir-oqibat toʻlashga arziydi", "en": "worth paying eventually"})
            self.play(FadeIn(later), run_time=0.6)
            self.cue(tr, t, {"uz": "hech birini erta toʻlashga arzimaydi", "en": "Neither is worth paying early"})
            self.play(FadeIn(early), run_time=0.6)
        self.clear_all()


SCENES = ["S07CacheTax"]
