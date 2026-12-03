"""Module 7, Lecture 7 — the closing: lines 111-113 (the narration's "Closing" block, keys 18.111-18.113, since it follows section 18) and the outro.
Numbers: N["scan_limit"] (33,000), the nprobe / geometric / filter facts recapped as words; the closing card names Lecture 8 (evaluation)."""
from m7_lecture07_kit import *


class S19Closing(Scene7):
    def construct(self):
        # 18.111: part zero
        scan = txt(f"< {num(N['scan_limit'])}", size=26, color=GOOD)
        three = VGroup(*[chip(k, color=c, size=16, pad=0.1) for k, c in (("IVF", RLBLUE), ("PQ", HILITE), ("HNSW", GOOD))]).arrange(RIGHT, buff=0.15)
        geo = txt("m_L = 1 / ln M", size=26, color=HILITE)
        rows = recap([(label("exact_scan"), scan), (label("m7l7_where_each_loses"), three), (label("m7l7_geometric_layers"), geo)], size=32)
        with self.say("18.111") as (tr, t):
            self.cue(tr, t, {"uz": "taxminan oʻttiz uch ming vektordan kam boʻlganda u haqiqatan ham yetarli", "en": "genuinely fine below about thirty-three thousand vectors"})
            self.play(FadeIn(rows[0], shift=RIGHT * 0.2), run_time=0.5)
            self.cue(tr, t, {"uz": "Har biri toʻliqlikni oʻziga xos, nomini aytib boʻladigan yoʻl bilan yoʻqotadi", "en": "Each loses recall in a different, nameable way"})
            self.play(FadeIn(rows[1], shift=RIGHT * 0.2), run_time=0.5)
            self.cue(tr, t, {"uz": "qatlamlari esa geometrik", "en": "geometric because"})
            self.play(FadeIn(rows[2], shift=RIGHT * 0.2), run_time=0.5)
        self.clear_all()

        # 18.112: part one
        caps = txt(label("m7l7_four_caps"), size=22, color=GOOD)
        strat = VGroup(*[chip(label(k), color=c, size=16, pad=0.1) for k, c in (("m7l7_pre_filter", GOOD), ("m7l7_filtered_search", HILITE), ("m7l7_post_filter", RLBLUE))]).arrange(RIGHT, buff=0.15)
        truth = chip(label("m7l7_exhaustive_truth"), color=GOOD, size=18, pad=0.1)
        rows = recap([(label("m7l7_vector_database"), caps), (label("m7l7_filter_by_selectivity"), strat), (label("m7l7_recall_vs_truth"), truth)], size=32)
        with self.say("18.112") as (tr, t):
            self.cue(tr, t, {"uz": "indeks hamda biriktirilgan berilganlar, filtrlash, oʻzgaruvchanlik va chidamlilik", "en": "the index plus payloads, filtering, mutability and durability"})
            self.play(FadeIn(rows[0], shift=RIGHT * 0.2), run_time=0.5)
            self.cue(tr, t, {"uz": "toʻgʻri strategiya esa selektivlikka bogʻliq", "en": "depends on selectivity"})
            self.play(FadeIn(rows[1], shift=RIGHT * 0.2), run_time=0.5)
            self.cue(tr, t, {"uz": "toʻliqlikni faqat toʻliq qidiruvdan olingan etalonga nisbatan oʻlchash mumkin", "en": "measurable only against exhaustive ground truth"})
            self.play(FadeIn(rows[2], shift=RIGHT * 0.2), run_time=0.5)
        self.clear_all()

        # 18.113: the reading, and the next lecture
        refs = VGroup(*[txt(k, size=26) for k in ("Malkov and Yashunin (2018) · HNSW", "Jégou et al. (2011) · Product quantization", "Guo et al. (2020) · Anisotropic quantization", "Johnson et al. (2019) · FAISS")]).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(UP * 1.0)
        nxt = txt(label("m7l7_next"), size=44, weight=BOLD, color=RLBLUE).move_to(DOWN * 1.9)
        with self.say("18.113") as (tr, t):
            self.cue(tr, t, {"uz": "Bu maʼruza uchun oʻqiladigan ishlar", "en": "The reading for this lecture"})
            self.play(FadeIn(refs, lag_ratio=0.3), run_time=1.2)
            self.cue(tr, t, {"uz": "Keyingi maʼruzada", "en": "In the next lecture"})
            self.play(FadeIn(nxt), run_time=0.7)
        self.clear_all()
        self.play(FadeIn(brand_outro()), run_time=1.0)
        self.wait(1.5)


SCENES = ["S19Closing"]
