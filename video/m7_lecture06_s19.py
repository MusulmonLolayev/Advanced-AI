"""Module 7, Lecture 6 — the closing: lines 106-108 (the narration's "Closing" block, keys 18.106-18.108, since it follows section 18) and the outro.
Numbers: N["ratio"] (about 185 times), N["passes_batch"] / N["batch"] (training), N["years"] for the reading list (test_l06.py). The closing card names Lecture 7 (searching a
million vectors)."""
from m7_lecture06_kit import *


class S19Closing(Scene7):
    def construct(self):
        # 18.106: part zero
        bm = VGroup(chip(NAME["bm25"], color=SPARSE, size=16, pad=0.1), txt("×", size=22, color=RLRED), chip(label("m7l6_two_failures"), color=LIGHT_RED, size=16, pad=0.1)).arrange(RIGHT, buff=0.15)
        passes = VGroup(tagged(N["passes_bi"], label("m7l6_pass"), size=22, value_color=GOOD), txt("vs", size=22, color=GREY_B), txt("N", size=24, color=LIGHT_RED)).arrange(RIGHT, buff=0.2)
        neg = VGroup(chip(label("m7l6_in_batch"), color=GREY_B, size=16, pad=0.1), chip(label("m7l6_hard_negative"), color=RLRED, size=16, pad=0.1)).arrange(RIGHT, buff=0.15)
        rows = recap([(NAME["bm25"], bm), (label("m7l6_bi_encoder"), passes), (label("contrastive"), neg)], size=32)
        cues = [{"uz": "BM25 kuchli tayanch natija", "en": "BM25 is a strong baseline"}, {"uz": "korpus har bir soʻrov uchun emas, faqat bir marta kodlanadigan", "en": "encoded once instead of once per query"}, {"uz": "bepul solishtirishlar uchun paket ichidagi manfiy misollardan", "en": "in-batch negatives for free comparisons"}]
        with self.say("18.106") as (tr, t):
            for r, c in zip(rows, cues):
                self.cue(tr, t, c)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
        self.clear_all()

        # 18.107: part one
        fam = VGroup(*[chip(lab(k), color=c, size=16, pad=0.1) for k, c in (("e5", RLBLUE), ("gte", GOOD), ("bge", HILITE))]).arrange(RIGHT, buff=0.15)
        lb = VGroup(chip(label("m7l6_leaderboard"), color=GREY_B, size=16, pad=0.1), txt("≠", size=26, color=LIGHT_RED), chip(label("m7l6_our_corpus"), color=HILITE, size=16, pad=0.1)).arrange(RIGHT, buff=0.15)
        li = txt(f"× {N['ratio']}", size=26, color=HILITE)
        hy = VGroup(chip(label("m7l6_sparse"), color=SPARSE, size=16, pad=0.1), txt("+", size=24), chip(label("m7l6_dense"), color=DENSE, size=16, pad=0.1)).arrange(RIGHT, buff=0.15)
        rows = recap([(label("m7l6_families"), fam), (label("m7l6_leaderboard"), lb), (label("m7l6_late_interaction"), li), (label("m7l6_hybrid"), hy)], size=32)
        cues = [{"uz": "model oilalari bitta andozani toʻldiradi", "en": "the model families fill one template"}, {"uz": "reyting jadvali model bizning korpusimizda qanday ishlashini ayta olmaydi", "en": "a leaderboard cannot say"}, {"uz": "kechiktirilgan oʻzaro taʼsir tafsilotlarni", "en": "late interaction recovers detail"}, {"uz": "gibrid qidirib topish esa odatiy tanlov", "en": "hybrid retrieval is the default"}]
        with self.say("18.107") as (tr, t):
            for r, c in zip(rows, cues):
                self.cue(tr, t, c)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
        self.clear_all()

        # 18.108: the reading, and the next lecture
        refs = VGroup(*[txt(lab(k), size=26) for k in ("m7l6_ref_robertson", "m7l6_ref_karpukhin", "m7l6_ref_khattab", "m7l6_ref_chen", "m7l6_ref_muennighoff")]).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(UP * 0.6)
        nxt = txt(label("m7l6_next"), size=40, weight=BOLD, color=RLBLUE).move_to(DOWN * 2.4)
        with self.say("18.108") as (tr, t):
            self.cue(tr, t, {"uz": "Bu maʼruza uchun adabiyotlar", "en": "The reading for this lecture"})
            self.play(FadeIn(refs, lag_ratio=0.3), run_time=1.6)
            self.cue(tr, t, {"uz": "Keyingi maʼruzada", "en": "In the next lecture"})
            self.play(FadeIn(nxt), run_time=0.7)
        self.clear_all()
        self.play(FadeIn(brand_outro()), run_time=1.0)
        self.wait(1.5)


SCENES = ["S19Closing"]
