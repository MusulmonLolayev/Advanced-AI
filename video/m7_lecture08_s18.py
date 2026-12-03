"""Module 7, Lecture 8 — the closing: lines 17.117-17.120 (the narration's "Closing" block, keys 17.117-17.120, since it follows section 17) and the outro.
It wraps up Module 7: the eight lectures as one thread. Numbers: N["lectures"] = 8, N["bench"] / N["magesh"] are not repeated; the closing shows no new figure."""
from m7_lecture08_kit import *


class S18Closing(Scene7):
    def construct(self):
        # 17.117: part zero
        one = chip(label("m7l8_demo"), color=RLRED, size=18, pad=0.08)
        two = VGroup(chip(label("m7l8_correct"), color=OKC, size=18, pad=0.08), txt("≠", size=24, color=BADC), chip(label("m7l8_grounded"), color=RLBLUE, size=18, pad=0.08)).arrange(RIGHT, buff=0.15)
        three = VGroup(*[chip(label(k), color=RLBLUE, size=18, pad=0.08) for k in ("call", "step", "m7l8_task_completion")]).arrange(RIGHT, buff=0.12)
        four = VGroup(chip(label("m7l8_abstention_deleted"), color=OKC, size=18, pad=0.08), chip(label("m7l8_false_abstention_intact"), color=BADC, size=18, pad=0.08)).arrange(RIGHT, buff=0.15)
        five = txt("±", size=30, color=HILITE)
        rows = recap([(label("m7l8_harness"), VGroup(one, txt("→", size=24), chip(label("m7l8_harness"), color=GOOD, size=18, pad=0.08)).arrange(RIGHT, buff=0.2)),
                      (label("m7l8_grounded"), two), (label("m7l8_task_completion"), three), (label("m7l8_deleted_set"), four), (label("m7l8_interval"), five)], size=30, gap=0.45)
        cues = [{"uz": "namoyish ishlagani uchun tanlangan", "en": "a demo is one sampled trajectory"}, {"uz": "Toʻgʻrilik va manbaga tayanganlik bir-biriga bogʻliq emas", "en": "Correct and grounded are independent"}, {"uz": "Biz butun traektoriyani baholaymiz", "en": "We score the whole trajectory"}, {"uz": "oʻchirilgan modda sinovi", "en": "deleted-span holdout"}, {"uz": "har bir ulushga ishonch oraligʻini", "en": "interval on every rate"}]
        with self.say("17.117") as (tr, t):
            for r, c in zip(rows, cues):
                self.cue(tr, t, c)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
        self.clear_all()

        # 17.118: part one
        bar = seg_bar([(2, GREY_B), (2, GREY_B), (2, GREY_B), (3, GREY_B)], width=3.4, height=0.3)
        four = VGroup(*[chip(label(k), color=OKC, size=18, pad=0.08) for k in ("m7l8_w_actions", "m7l8_w_evidence", "m7l8_w_citation", "a_person")]).arrange(RIGHT, buff=0.1)
        three = VGroup(*[chip(label(k), color=RLBLUE, size=18, pad=0.08) for k in ("m7l8_minimal_footprint", "m7l8_reversibility", "m7l8_human_oversight")]).arrange(RIGHT, buff=0.1)
        rows = recap([(label("m7l8_one_flat_string"), bar), (label("m7l8_validator"), four), (label("m7l8_minimal_footprint"), three)], size=30, gap=0.6)
        cues = [{"uz": "ishonchsiz kiruvchi matn boʻlib", "en": "untrusted input that shares a channel"}, {"uz": "uning nimaga erisha olishini cheklaymiz", "en": "we constrain what it can achieve"}, {"uz": "biz tekshira oladigan xossalar", "en": "properties we can check"}]
        with self.say("17.118") as (tr, t):
            for r, c in zip(rows, cues):
                self.cue(tr, t, c)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
        self.clear_all()

        # 17.119: module 7 as one thread
        chips = VGroup(*[VGroup(txt(label("m7l8_lecture"), size=20, color=GREY_B), txt(str(i), size=34, weight=BOLD, color=HILITE if i == N["lectures"] else WHITE)).arrange(DOWN, buff=0.1) for i in range(1, N["lectures"] + 1)]).arrange_in_grid(rows=2, cols=4, buff=(0.9, 0.6)).move_to(UP * 1.0)
        thread = fit(txt(label("m7l8_thread"), size=30, color=HEAD_BLUE), 11.5).move_to(DOWN * 2.2)
        with self.say("17.119") as (tr, t):
            self.cue(tr, t, {"uz": "yettinchi modulimizni ham tugatamiz", "en": "we close module seven"})
            self.play(FadeIn(chips, lag_ratio=0.1), run_time=1.6)
            self.cue(tr, t, {"uz": "baholash muhiti va chegara", "en": "now the harness and the boundary"})
            self.play(Indicate(chips[-1], color=HILITE), run_time=0.8)
            self.cue(tr, t, {"uz": "Model taklif qiladi", "en": "The model proposes"})
            self.play(FadeIn(thread, lag_ratio=0.3), run_time=1.2)
        self.clear_all()

        # 17.120: the reading, and the project
        refs = VGroup(*[txt(w, size=28) for w in ("Magesh et al. (2024) · Hallucination-Free?", "Greshake et al. (2023) · Indirect prompt injection", "AgentBench · WebArena · SWE-bench", "Es et al. (2023) · RAGAS")]).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(UP * 0.8)
        gl = txt(label("m7l8_good_luck"), size=40, weight=BOLD, color=HEAD_BLUE).move_to(DOWN * 2.2)
        with self.say("17.120") as (tr, t):
            self.cue(tr, t, {"uz": "Bu maʼruza uchun oʻqiladigan ishlar", "en": "The reading for this lecture"})
            self.play(FadeIn(refs, lag_ratio=0.3), run_time=1.2)
            self.cue(tr, t, {"uz": "Kurs loyihasida hammamizga omad", "en": "Good luck with the course project"})
            self.play(FadeIn(gl), run_time=0.8)
        self.clear_all()
        self.play(FadeIn(brand_outro()), run_time=1.0)
        self.wait(1.5)


SCENES = ["S18Closing"]
