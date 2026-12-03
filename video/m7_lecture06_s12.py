"""Module 7, Lecture 6, section 12 (Part 1) — why there are so many embedding models. Lines 12.60-12.65.
Numbers: N["years"] (e5 2022, gte 2023, bge_m3 2024: the slides' references; test_l06.py checks them against the slide text)."""
from m7_lecture06_kit import *


def fam_card(name, year, body, color, width=3.0, height=2.3):
    frame = RoundedRectangle(corner_radius=0.14, width=width, height=height, stroke_color=color, stroke_width=3)
    head = VGroup(txt(name, size=26, weight=BOLD, color=color), txt(str(year), size=20, color=GREY_B)).arrange(RIGHT, buff=0.2).move_to(frame.get_top() + DOWN * 0.4)
    if body is None:
        return VGroup(frame, head)
    body.scale_to_fit_width(min(body.width, width - 0.4)).move_to(frame.get_center() + DOWN * 0.3)
    return VGroup(frame, head, body)


class S12Families(Scene7):
    def construct(self):
        self.section_card(12)
        # 12.60: one template, four ways to fill it
        tmpl = VGroup(chip(label("m7l6_bi_encoder"), color=DENSE, size=26), chip(label("contrastive"), color=GOOD, size=26)).arrange(RIGHT, buff=0.5).move_to(UP * 1.4)
        slots = VGroup(*[Rectangle(width=2.4, height=1.0, stroke_color=GREY_B, stroke_width=2) for _ in range(4)]).arrange(RIGHT, buff=0.4).move_to(DOWN * 0.8)
        with self.say("12.60") as (tr, t):
            self.cue(tr, t, {"uz": "bitta model emas", "en": "is not one model"})
            self.play(FadeIn(tmpl), run_time=0.8)
            self.cue(tr, t, {"uz": "uni oʻzicha toʻldiradi", "en": "fills it differently"})
            self.play(LaggedStart(*[Create(s) for s in slots], lag_ratio=0.25), run_time=1.2)
        self.clear_all()

        # 12.61: E5
        body = VGroup(mono(NAME["scr_query_prefix"], size=20, color=GOOD), mono(NAME["scr_passage_prefix"], size=20, color=GOLD)).arrange(DOWN, buff=0.2)
        card = fam_card(NAME["e5"], N["years"]["e5"], body, RLBLUE, width=6.0, height=3.2).move_to(UP * 0.1)
        with self.say("12.61") as (tr, t):
            self.cue(tr, t, {"uz": "zaif nazoratli juftliklarda oʻqitiladi", "en": "trains on weakly supervised pairs"})
            self.play(FadeIn(card[0]), FadeIn(card[1]), run_time=0.9)
            self.cue(tr, t, {"uz": "«query» yoki «passage» soʻzini qoʻshishni", "en": "prefix inputs with query or passage"})
            self.play(FadeIn(body[0]), FadeIn(body[1]), run_time=0.8)
            self.cue(tr, t, {"uz": "ikkala enkoder vazifasini ham bajara oladi", "en": "play both towers"})
            self.play(Indicate(body, color=HILITE, scale_factor=1.05), run_time=0.6)
        self.clear_all()

        # 12.62: GTE
        card = fam_card(NAME["gte"], N["years"]["gte"], None, GOOD, width=5.6, height=3.0).move_to(UP * 0.1)
        with self.say("12.62") as (tr, t):
            self.cue(tr, t, {"uz": "koʻp bosqichli kontrastiv oʻqitishdan", "en": "multi-stage contrastive training"})
            self.play(FadeIn(card[0]), FadeIn(card[1]), run_time=0.8)
            self.cue(tr, t, {"uz": "nazoratli qoʻshimcha oʻqitish (fine-tuning)", "en": "supervised fine-tuning"})
            self.play(Indicate(card, color=GOOD), run_time=1.0)
        self.clear_all()

        # 12.63: BGE-M3: one encoder, three outputs
        enc = node(label("encoder"), color=HILITE, width=2.2, height=0.8, size=24)
        outs = VGroup(*[chip(lab(k), color=c, size=22) for k, c in (("m7l6_dense_vec", DENSE), ("m7l6_sparse_weights", SPARSE), ("m7l6_multi_vec", GOOD))]).arrange(DOWN, buff=0.3)
        body = VGroup(enc, outs).arrange(RIGHT, buff=1.2)
        card = fam_card(NAME["bge"], N["years"]["bge_m3"], body, HILITE, width=7.0, height=3.8).move_to(UP * 0.1)
        ars = VGroup(*[arrow(enc.get_right(), o.get_left(), buff=0.1, sw=3) for o in outs])
        with self.say("12.63") as (tr, t):
            self.cue(tr, t, {"uz": "koʻp tilli va koʻp funksiyali", "en": "multilingual and multi-functional"})
            self.play(FadeIn(card[0]), FadeIn(card[1]), FadeIn(enc), run_time=0.9)
            self.cue(tr, t, {"uz": "zich vektor, siyrak soʻz vaznlari", "en": "a dense vector, sparse term weights"})
            self.play(LaggedStart(*[FadeIn(o) for o in outs], lag_ratio=0.3), Create(ars), run_time=1.4)
            self.cue(tr, t, {"uz": "uchta emas, bitta model kifoya qiladi", "en": "one model, instead of three"})
            self.play(Indicate(enc, color=HILITE), run_time=0.6)
        self.clear_all()

        # 12.64: hosted APIs
        yes, no1, no2 = tick(0.25), cross(0.25), cross(0.25)
        lst = VGroup(yes, no1, no2).arrange(RIGHT, buff=1.0).move_to(UP * 0.0)
        hd = txt(label("m7l6_hosted"), size=34, weight=BOLD, color=GREY_A).next_to(lst, UP, buff=0.5)
        with self.say("12.64") as (tr, t):
            self.play(FadeIn(hd), run_time=0.4)
            self.cue(tr, t, {"uz": "nazoratdan voz kechadi", "en": "trade control for convenience"})
            self.play(FadeIn(yes), run_time=0.6)
            self.cue(tr, t, {"uz": "oflayn rejim ham yoʻq", "en": "no offline mode"})
            self.play(FadeIn(no1), run_time=0.6)
            self.cue(tr, t, {"uz": "nima oʻzgarganini tekshirib boʻlmaydi", "en": "inspect what changed"})
            self.play(FadeIn(no2), run_time=0.6)
        self.clear_all()

        # 12.65: four families; a leaderboard
        fam = VGroup(*[chip(lab(k), color=c, size=24) for k, c in (("e5", RLBLUE), ("gte", GOOD), ("bge", HILITE), ("m7l6_hosted", GREY_B))]).arrange(RIGHT, buff=0.4).move_to(UP * 1.3)
        board = VGroup(*[Rectangle(width=2.0, height=0.32, stroke_color=GREY_B, stroke_width=2) for _ in range(4)]).arrange(DOWN, buff=0.08).move_to(DOWN * 0.8)
        bt = txt(label("m7l6_leaderboard"), size=26, color=GREY_B).next_to(board, DOWN, buff=0.3)
        with self.say("12.65") as (tr, t):
            self.cue(tr, t, {"uz": "qaysi birini qanday tanlaymiz", "en": "how do we pick"})
            self.play(FadeIn(fam), run_time=0.8)
            self.cue(tr, t, {"uz": "reyting jadvali", "en": "a leaderboard"})
            self.play(FadeIn(board), FadeIn(bt), run_time=0.9)
        self.clear_all()


SCENES = ["S12Families"]
