"""Module 7, Lecture 5 — the closing: lines 123-125 (keys 19.123-19.125, since they follow section 19) and the outro. Recaps of the two parts, the reading
list (four papers) and the next lecture (the first stage: bi-encoders, contrastive training, BM25)."""
from m7_lecture05_kit import *


class S20Closing(Scene7):
    def construct(self):
        # 19.123: part zero
        stages = VGroup(*[chip(label(k), color=SOFT, size=16, pad=0.1) for k in ("retrieve", "m7l5_augment", "m7l5_generate")]).arrange(RIGHT, buff=0.15)
        cut = cut_row(D["fixed"], D["doc_chars"], width=4.6, height=0.4)
        hier = cut_row(D["hier"], D["doc_chars"], width=4.6, height=0.4)
        pr = prompt_strip([("[id]", GOOD), (label("m7l5_chunk"), GOOD), (label("m7_question"), HILITE)], width=4.6, height=0.5)
        rows = recap([(label("m7l5_four_stages"), stages), (label("ceiling"), cut), (label("m7l5_hierarchical"), hier), (label("prompt"), pr)], size=30)
        cues = [{"en": "retrieval replaces remembering with reading", "uz": "qidirib topish eslab qolishni oʻqish bilan almashtiradi"}, {"en": "Chunking sets the ceiling", "uz": "Shiftni boʻlaklarga ajratish belgilaydi"},
                {"en": "legal text hands us the parent and child structure", "uz": "ota va bola boʻlaklar tuzilmasini"}, {"en": "The prompt must carry the identifier", "uz": "Prompt identifikatorni olib borishi"}]
        with self.say("19.123") as (tr, t):
            for r, c in zip(rows, cues):
                self.cue(tr, t, c)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
        self.clear_all()

        # 19.124: part one
        fn = txt(f"{tok(N['project_articles'])} → {N['first_stage']} → {N['reranked']}", size=28, color=WHITE)
        rrf_ = chip(label("m7l5_rrf"), color=SOFT, size=18, pad=0.1)
        three = VGroup(*[chip(label(k), color=c, size=16, pad=0.1) for k, c in (("m7l5_hyde", SOFT), ("m7l5_multi_hop", GOOD), ("m7l5_self_rag", HILITE))]).arrange(RIGHT, buff=0.15)
        rows = recap([(label("reranker"), fn), (label("m7l5_rrf"), rrf_), (label("m7l5_hyde"), three)], size=30)
        cues = [{"en": "two stages with two jobs", "uz": "ikki xil vazifali ikki pogʻonani"}, {"en": "Reciprocal rank fusion merges rankings", "uz": "Oʻrinlarning teskari qiymatlari boʻyicha birlashtirish"},
                {"en": "HyDE repairs a vocabulary mismatch", "uz": "HyDE soʻzlarning mos kelmasligini tuzatadi"}]
        with self.say("19.124") as (tr, t):
            for r, c in zip(rows, cues):
                self.cue(tr, t, c)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
        self.clear_all()

        # 19.125: the reading, and the next lecture
        refs = VGroup(*[txt(label(k), size=28) for k in ("m7l5_ref_lewis", "m7l5_ref_izacard", "m7l5_ref_gao", "m7l5_ref_asai")]).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(UP * 1.0)
        nxt = fit(txt(label("m7l5_next"), size=40, weight=BOLD, color=RLBLUE), 11.0).move_to(DOWN * 1.8)
        with self.say("19.125") as (tr, t):
            self.cue(tr, t, {"en": "The reading for this lecture", "uz": "Bu maʼruza uchun oʻqiladigan ishlar"})
            self.play(FadeIn(refs, lag_ratio=0.3), run_time=1.4)
            self.cue(tr, t, {"en": "In the next lecture", "uz": "Keyingi maʼruzada"})
            self.play(FadeIn(nxt), run_time=0.7)
        self.clear_all()
        self.play(FadeIn(brand_outro()), run_time=1.0)
        self.wait(1.5)


SCENES = ["S20Closing"]
