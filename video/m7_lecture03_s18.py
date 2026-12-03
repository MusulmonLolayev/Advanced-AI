"""Module 7, Lecture 3 — the closing: lines 117-119 (the narration's "Closing" block, keys 17.117-17.119, since it follows section 17) and the
outro. Numbers: N["fits_uncapped"] / N["fits_capped"] (11 and 62 turns, test_l03.py). The closing card names Lecture 4 (several agents)."""
from m7_lecture03_kit import *


class S18Closing(Scene7):
    def construct(self):
        # 17.117: part zero
        mini = seg_bar([(N["fixed_part"], FIXED), (N["last_sent_uncapped"] - N["fixed_part"], TRACE)], width=3.0, height=0.3)
        three = VGroup(*[chip(k, color=c, size=16, pad=0.1) for k, c in ((label("m7l3_truncation"), RLRED), (label("m7l3_summarisation"), THINK), (label("m7l3_compression"), GOOD))]).arrange(RIGHT, buff=0.15)
        turns_ = VGroup(txt(str(N["fits_uncapped"]), size=26, color=HILITE), txt("→", size=26), txt(str(N["fits_capped"]), size=26, color=GOOD)).arrange(RIGHT, buff=0.2)
        rows = recap([(label("context_window"), mini), (label("m7l3_step_size"), turns_), (label("m7l3_three_ways"), three),
                      (label("m7l3_checkpoint_rule"), chip(label("m7l3_window_binds"), color=GOOD, size=18, pad=0.12))], size=32)
        cues = [{"uz": "uzunroq oyna xotira emas, faqat joy beradi", "en": "a longer window buys room"}, {"uz": "narx baribir kvadrat boʻyicha oʻsadi", "en": "the cost still grows with the square"}, {"uz": "kesib tashlash, xulosalash va siqish", "en": "truncate, summarise and compress"}, {"uz": "oyna tor kelganda toʻlaymiz", "en": "we pay that price when the window binds"}]
        with self.say("17.117") as (tr, t):
            for r, c in zip(rows, cues):
                self.cue(tr, t, c)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
        self.clear_all()

        # 17.118: part one
        stores = VGroup(*[chip(k, color=c, size=16, pad=0.1) for k, c in ((label("kv_store"), RLBLUE), (label("doc_store"), GOOD), (label("episodic_buffer"), HILITE))]).arrange(RIGHT, buff=0.15)
        paging = VGroup(node(label("m7l3_main_context"), color=RLBLUE, width=2.4, height=0.6, size=16), txt("⇄", size=28), node(label("m7l3_external_context"), color=GOOD, width=2.4, height=0.6, size=16)).arrange(RIGHT, buff=0.2)
        kinds = VGroup(chip(label("m7l3_happened"), color=HILITE, size=16, pad=0.1), txt("≠", size=28, color=RLRED), chip(label("m7l3_true"), color=GOOD, size=16, pad=0.1)).arrange(RIGHT, buff=0.2)
        rows = recap([(label("m7l3_three_stores"), stores), (label("m7l3_memgpt"), paging), (label("m7l3_events_claims"), kinds)], size=32)
        cues = [{"uz": "oynadan tashqaridagi uchta omborni", "en": "the three stores outside the window"}, {"uz": "MemGPT modelni", "en": "MemGPT makes the model"}, {"uz": "xotira hodisalarni qayd etadi", "en": "memory records events"}]
        with self.say("17.118") as (tr, t):
            for r, c in zip(rows, cues):
                self.cue(tr, t, c)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
        self.clear_all()

        # 17.119: the reading, and the next lecture
        refs = VGroup(txt(label("m7l3_ref_memgpt"), size=30), txt(label("m7l3_ref_liu"), size=30)).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(UP * 1.0)
        nxt = txt(label("m7l3_next"), size=44, weight=BOLD, color=RLBLUE).move_to(DOWN * 1.3)
        with self.say("17.119") as (tr, t):
            self.cue(tr, t, {"uz": "Bu maʼruza uchun oʻqiladigan ishlar", "en": "The reading for this lecture"})
            self.play(FadeIn(refs, lag_ratio=0.3), run_time=1.0)
            self.cue(tr, t, {"uz": "Keyingi maʼruzada", "en": "In the next lecture"})
            self.play(FadeIn(nxt), run_time=0.7)
        self.clear_all()
        self.play(FadeIn(brand_outro()), run_time=1.0)
        self.wait(1.5)


SCENES = ["S18Closing"]
