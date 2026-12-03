"""Module 7, Lecture 6, section 11 (Part 0) — why hard negatives matter. Lines 11.55-11.59.
Numbers: LN["ranking"] (the sample's BM25 scores: the look-alike that scores second, TARGET / SECOND), N["dpr_points"] [9, 19], N["years"]["karpukhin"] 2020 (test_l06.py)."""
from m7_lecture06_kit import *


class S11Hard(Scene7):
    def construct(self):
        self.section_card(11)
        # 11.55: easy negatives teach nothing
        q = Dot(LEFT * 3.0 + UP * 0.2, radius=0.12, color=GOOD)
        g = Dot(LEFT * 2.2 + UP * 0.5, radius=0.12, color=GOLD)
        far = VGroup(*[Dot(p, radius=0.09, color=GREY_B) for p in ([3.2, 1.4, 0], [4.4, -0.6, 0], [2.6, -1.4, 0])])
        loss = VGroup(Rectangle(width=2.4, height=0.3, stroke_color=GREY_B, stroke_width=2), Rectangle(width=0.08, height=0.3, stroke_width=0, fill_color=RLRED, fill_opacity=1)).arrange(RIGHT, buff=0, aligned_edge=LEFT)
        loss[1].align_to(loss[0], LEFT)
        loss_t = loss.move_to(DOWN * 2.3)
        with self.say("11.55") as (tr, t):
            self.cue(tr, t, {"uz": "bitta kamchiligi bor", "en": "a flaw in free negatives"})
            self.play(FadeIn(q), FadeIn(g), FadeIn(far), run_time=0.9)
            self.cue(tr, t, {"uz": "yillik taʼtil yoki mehnat shartnomasining shakli", "en": "annual leave or contract form"})
            self.play(Indicate(far, color=GREY_A), run_time=0.7)
            self.cue(tr, t, {"uz": "deyarli hech narsa tashimaydi", "en": "carries almost nothing"})
            self.play(FadeIn(loss_t), run_time=0.7)
        self.clear_all()

        # 11.56: hard negatives from the BM25 top list
        rows = VGroup()
        for a, s in LN["ranking"][:3]:
            tag = (tick(0.13) if a == TARGET else (cross(0.13) if a == SECOND else None))
            r = VGroup(txt(sid(a), size=26, weight=BOLD, color=HILITE), txt(title(a), size=22, color=GREY_A), txt(f"{s:.2f}", size=26, color=WHITE))
            r.arrange(RIGHT, buff=0.5)
            if tag is not None:
                r.add(tag.next_to(r, RIGHT, buff=0.4))
            rows.add(r)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(LEFT * 1.0 + UP * 0.3)
        gold_t = txt(label("m7l6_gold"), size=22, color=GOLD).next_to(rows[0], RIGHT, buff=0.5)
        hard_t = txt(label("m7l6_hard_negative"), size=22, color=LIGHT_RED).next_to(rows[1], RIGHT, buff=0.5)
        head = txt(label("m7l6_bm25_top"), size=26, color=SPARSE).next_to(rows, UP, buff=0.4).align_to(rows, LEFT)
        with self.say("11.56") as (tr, t):
            self.cue(tr, t, {"uz": "toʻgʻridek koʻrinadigan, lekin aslida notoʻgʻri", "en": "articles that look right and are not"})
            self.play(FadeIn(head), run_time=0.5)
            self.cue(tr, t, {"uz": "BM25 ning eng yuqori natijalarini", "en": "the BM25 top results"})
            self.play(FadeIn(rows), run_time=1.2)
            self.cue(tr, t, {"uz": "aynan shu modda qiyin manfiy misoldir", "en": "exactly this for our query"})
            self.play(FadeIn(gold_t), FadeIn(hard_t), Indicate(rows[1], color=RLRED, scale_factor=1.04), run_time=0.9)
        self.clear_all()

        # 11.57: DPR: gold pair + one BM25 hard negative + in-batch negatives; nine to nineteen points
        parts = VGroup(chip(label("m7l6_gold"), color=GOLD, size=24), chip(label("m7l6_hard_negative"), color=RLRED, size=24), chip(label("m7l6_in_batch"), color=GREY_B, size=24)).arrange(RIGHT, buff=0.4).move_to(UP * 1.6)
        rng = VGroup(Rectangle(width=4.0, height=0.5, stroke_color=GREY_B, stroke_width=2), Rectangle(width=4.0 * (N["dpr_points"][1] - N["dpr_points"][0]) / 20, height=0.5, stroke_width=0, fill_color=GOOD, fill_opacity=0.9))
        rng[1].move_to(rng[0].get_left() + RIGHT * (4.0 * (N["dpr_points"][0] + N["dpr_points"][1]) / 2 / 20))
        pts_ = tagged(f"{N['dpr_points'][0]}–{N['dpr_points'][1]}", label("m7l6_points_top20"), size=28, value_color=GOOD, value_weight=BOLD)
        grp = VGroup(rng, pts_).arrange(DOWN, buff=0.3).move_to(DOWN * 0.7)
        ref = txt(label("m7l6_ref_karpukhin"), size=22, color=GREY_B).move_to(DOWN * 2.5)
        with self.say("11.57") as (tr, t):
            self.cue(tr, t, {"uz": "DPR modelini aynan shunday oʻqitgan", "en": "trained DPR this way"})
            self.play(FadeIn(parts[0]), FadeIn(parts[1]), FadeIn(ref), run_time=0.9)
            self.cue(tr, t, {"uz": "paket ichidagi manfiy misollar", "en": "plus the in-batch negatives"})
            self.play(FadeIn(parts[2]), run_time=0.6)
            self.cue(tr, t, {"uz": "toʻqqizdan oʻn toʻqqiz foiz punktigacha", "en": "nine to nineteen points"})
            self.play(FadeIn(grp), run_time=0.9)
        self.clear_all()

        # 11.58: the sparse index generates the training data
        b = node(NAME["bm25"], color=SPARSE, width=2.6, height=0.9, size=26)
        d = node(label("m7l6_training_set"), color=GREY_B, width=3.2, height=0.9, size=26)
        m = node(label("m7l6_dense_model"), color=DENSE, width=3.0, height=0.9, size=26)
        row = VGroup(b, d, m).arrange(RIGHT, buff=1.2).move_to(UP * 0.4)
        ar = VGroup(arrow(b.get_right(), d.get_left()), arrow(d.get_right(), m.get_left()))
        with self.say("11.58") as (tr, t):
            self.cue(tr, t, {"uz": "tashlab yuborilmaydi", "en": "not thrown away"})
            self.play(FadeIn(b), run_time=0.6)
            self.cue(tr, t, {"uz": "U oʻqitish uchun berilganlarni hosil qiladi", "en": "generates the training data"})
            self.play(FadeIn(d), GrowArrow(ar[0]), FadeIn(m), GrowArrow(ar[1]), run_time=1.2)
        self.clear_all()

        # 11.59: the template, filled by every family: part one
        tmpl = node(label("m7l6_template"), color=GREY_B, width=3.6, height=1.0, size=28).move_to(LEFT * 3.8 + UP * 0.2)
        fam = VGroup(*[chip(lab(k), color=c, size=26) for k, c in (("e5", RLBLUE), ("gte", GOOD), ("bge", HILITE), ("m7l6_hosted", GREY_B))]).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.4 + UP * 0.2)
        ars = VGroup(*[arrow(tmpl.get_right(), c.get_left(), color=GREY_B, buff=0.15) for c in fam])
        with self.say("11.59") as (tr, t):
            self.cue(tr, t, {"uz": "nolinchi qismni tugatamiz", "en": "That is the bi-encoder in part zero"})
            self.play(FadeIn(tmpl), run_time=0.6)
            self.cue(tr, t, {"uz": "har bir model oilasi uni oʻzicha toʻldiradi", "en": "fills it differently"})
            self.play(LaggedStart(*[FadeIn(c) for c in fam], lag_ratio=0.25), Create(ars), run_time=1.4)
            self.cue(tr, t, {"uz": "Bu birinchi qismning mavzusi", "en": "That is part one"})
            self.play(Indicate(fam, color=HILITE, scale_factor=1.05), run_time=0.6)
        self.clear_all()


SCENES = ["S11Hard"]
