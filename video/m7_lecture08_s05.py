"""Module 7, Lecture 8, section 5 (Part 0) — worked example: scoring a trace. Lines 5.32-5.38.
Numbers: D["runs"] (the recorded runs scored by capture_l08.score_run: the slide's two frames score the Labor Code's q2_under18 and q3_min_wage;
the English video scores the UK runs the same way): test_l08.py: test_scoring, test_the_slides_scores. All real recordings."""
from m7_lecture08_kit import *


def score(a, b, size=34, color=HILITE):
    return txt(f"{a}/{b}", size=size, weight=BOLD, color=color)


def totals(name, size=30, wide=False):
    R = D["runs"][name]
    g1 = VGroup(txt(label("m7l8_tool_call_accuracy"), size=24, color=GREY_B), score(R["well_formed"], R["turns"], size=size)).arrange(RIGHT, buff=0.3)
    g2 = VGroup(txt(label("m7l8_step_accuracy"), size=24, color=GREY_B), score(R["advanced"], R["turns"], size=size)).arrange(RIGHT, buff=0.3)
    return VGroup(g1, g2).arrange(RIGHT, buff=1.0) if wide else VGroup(g1, g2).arrange(DOWN, aligned_edge=LEFT, buff=0.25)


class S05Scoring(Scene7):
    def construct(self):
        self.section_card(5)
        R = D["runs"]["q2_under18"]
        # 5.32-5.33: the recorded run, row by row
        tab = run_table("q2_under18", size=22, width=9.5).move_to(DOWN * 0.1)
        rn = txt(label("m7_real_run"), size=24, color=GREY_B).move_to(UP * 3.0)
        rows = tab.rows
        first = max(1, 1)
        with self.say("5.32") as (tr, t):
            self.add(tab[0], rn)
            self.wait(0.3)
            self.cue(tr, t, {"uz": "Slaydda birinchi maʼruzadagi toʻrt navbatlik iz baholanadi", "en": "scores Lecture 1's"})
            self.play(FadeIn(rows[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "bu yaxshi chaqiruv", "en": "a good call"})
            self.play(Indicate(rows[0], color=OKC), run_time=0.7)
        with self.say("5.33") as (tr, t):
            self.cue(tr, t, {"uz": "Ikkinchi navbatda", "en": "Turn two"})
            self.play(FadeIn(rows[1]), run_time=0.7)
            self.cue(tr, t, {"uz": "Toʻrtinchi navbatda", "en": "Turn four"})
            self.play(FadeIn(rows[2:], lag_ratio=0.4), run_time=1.4)
            self.cue(tr, t, {"uz": "har birini yurish davomida olingan moddaga havola qiladi", "en": "each cited to"})
            self.play(Indicate(rows[-1], color=HILITE), run_time=0.8)
        self.clear_all()

        # 5.34: the rule we apply, and the scores
        rule = VGroup(chip(label("m7l8_rule_call"), color=RLBLUE, size=24), chip(label("m7l8_rule_step"), color=RLBLUE, size=24)).arrange(DOWN, buff=0.3).move_to(UP * 2.0)
        sc = totals("q2_under18", size=40).move_to(DOWN * 0.8)
        done = VGroup(txt(label("m7l8_task_completion"), size=24, color=GREY_B), tick(0.3)).arrange(RIGHT, buff=0.3).next_to(sc, DOWN, buff=0.3).align_to(sc, LEFT)
        with self.say("5.34") as (tr, t):
            self.cue(tr, t, {"uz": "Biz qoʻllaydigan qoida shunday", "en": "The rule we apply"})
            self.play(FadeIn(rule, lag_ratio=0.3), run_time=1.0)
            self.cue(tr, t, {"uz": "Natijalar:", "en": "The scores are"})
            self.play(FadeIn(sc), run_time=0.8)
            self.cue(tr, t, {"uz": "va vazifa bajarilgan", "en": "the task is complete"})
            self.play(FadeIn(done), run_time=0.6)
        self.clear_all()

        # 5.35: one run is still one sampled trajectory (UK: and not every run is clean: the week run's empty turn)
        if UK:
            W = D["runs"]["q1_week"]
            tab2 = run_table("q1_week", size=22, width=9.5).move_to(UP * 0.4)
            sc2 = totals("q1_week", size=34, wide=True).move_to(DOWN * 2.5)
        else:
            tab2 = run_table("q2_under18", size=22, width=9.5).move_to(UP * 0.4)
            sc2 = None
        with self.say("5.35") as (tr, t):
            self.cue(tr, t, {"uz": "Bitta yurish baribir tasodifan tanlangan bitta traektoriya", "en": "One run is still one sampled trajectory"})
            self.play(FadeIn(tab2), run_time=0.9)
            if UK:
                self.cue(tr, t, {"en": "replied with nothing"})
                self.play(Indicate(tab2.rows[W["malformed"][0] - 1], color=BADC), run_time=0.9)
                self.cue(tr, t, {"en": "That call is malformed"})
                self.play(FadeIn(sc2), run_time=0.8)
            else:
                self.play(LaggedStart(*[Indicate(r, color=HILITE) for r in tab2.rows], lag_ratio=0.4), run_time=2.0)
        self.clear_all()

        # 5.36: the minimum-wage run: a stalled step
        M = D["runs"]["q3_min_wage"]
        tab = run_table("q3_min_wage", size=22, width=9.5).move_to(UP * 0.6)
        tot = totals("q3_min_wage", size=34, wide=True).move_to(DOWN * 2.3)
        with self.say("5.36") as (tr, t):
            self.play(FadeIn(tab), run_time=0.8)
            self.cue(tr, t, {"uz": "yettala chaqiruv ham toʻgʻri shaklda", "en": "calls are well-formed"})
            self.play(FadeIn(tot[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "joyida qoldi", "en": "stalled"})
            self.play(FadeIn(tot[1]), Indicate(tab.rows[M["stalled"][0] - 1], color=HILITE), run_time=0.9)
        self.clear_all()

        # 5.37: the abstention: no amount in the corpus
        ab = chip(label("m7l8_abstain"), color=OKC, size=44, pad=0.3).move_to(UP * 1.0)
        cnt = tagged(D["amounts"], label("m7l8_amounts_in_corpus"), size=30, color=GREY_B).move_to(DOWN * 0.8)
        with self.say("5.37") as (tr, t):
            self.cue(tr, t, {"uz": "Yakuniy javob esa javob berishdan tiyiladi", "en": "the final answer abstains"})
            self.play(FadeIn(ab), run_time=0.7)
            self.cue(tr, t, {"uz": "birortasida ham soʻmdagi summa koʻrsatilmagan", "en": "none of its"})
            self.play(FadeIn(cnt), run_time=0.7)
            self.cue(tr, t, {"uz": "boʻshliq borligini halol aytgan", "en": "an honest gap"})
            self.play(Indicate(ab, color=HILITE), run_time=0.8)
        self.clear_all()

        # 5.38: the honest ending raises a question
        big = chip(label("m7l8_abstain"), color=OKC, size=56, pad=0.4).move_to(UP * 0.4)
        with self.say("5.38") as (tr, t):
            self.play(FadeIn(big), run_time=0.7)
            self.cue(tr, t, {"uz": "javob berishdan tiyilish nima uchun kerak", "en": "why do we need abstention"})
            self.play(Indicate(big, color=HILITE), run_time=0.8)
        self.clear_all()


SCENES = ["S05Scoring"]
