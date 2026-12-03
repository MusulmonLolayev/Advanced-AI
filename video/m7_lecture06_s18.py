"""Module 7, Lecture 6, section 18 (Part 1) — why this matters: BM25 is the number to beat; choosing a model. Lines 18.98-18.105.
Numbers: N["sprint"] 2, N["k_values"] [5, 50], N["project_articles"] 7,368, N["tokens_millions"] 1.4, N["candidates"] 50 (test_l06.py). Recordings needed: R2 (the recall table, line 18.100),
R3 (the encode time of a real corpus and the first stage running in the class agent, lines 18.102 and 18.105); the 'roughly an hour' is the slide's estimate, never measured here."""
from m7_lecture06_kit import *
from m7_lecture06_s14 import empty_table


class S18Matters(Scene7):
    def construct(self):
        self.section_card(18)
        # 18.98: sprint 2 is scored as recall@k against the sprint 1 baseline
        tl = VGroup(*[VGroup(Circle(radius=0.28, color=(HILITE if i == N["sprint"] else GREY_B), stroke_width=4, fill_color=(HILITE if i == N["sprint"] else BLACK), fill_opacity=(0.9 if i == N["sprint"] else 0.0)),
                             txt(str(i), size=22, color=(BLACK if i == N["sprint"] else GREY_B))) for i in range(1, 5)])
        for c in tl:
            c[1].move_to(c[0])
        tl.arrange(RIGHT, buff=1.2).move_to(UP * 1.8)
        base = VGroup(chip(label("m7l6_sprint_1_baseline"), color=SPARSE, size=26), txt("→", size=30), chip(NAME["scr_recall_k"], color=GOOD, size=26)).arrange(RIGHT, buff=0.4).move_to(DOWN * 0.5)
        with self.say("18.98") as (tr, t):
            self.cue(tr, t, {"uz": "Kurs loyihasining ikkinchi bosqichi", "en": "Sprint two of the capstone"})
            self.play(FadeIn(tl), run_time=0.9)
            self.cue(tr, t, {"uz": "key dagi toʻliqlik bilan", "en": "recall at k"})
            self.play(FadeIn(base[1:]), run_time=0.6)
            self.cue(tr, t, {"uz": "Bu tayanch natija siyrak indeksdan olinadi", "en": "our sprint one baseline"})
            self.play(FadeIn(base[0]), run_time=0.7)
        self.clear_all()

        # 18.99: expect dense to lose at first (shape only)
        bm = Rectangle(width=4.0, height=0.6, stroke_width=0, fill_color=SPARSE, fill_opacity=0.9)
        dn = Rectangle(width=3.0, height=0.6, stroke_width=0, fill_color=DENSE, fill_opacity=0.9)
        bars_ = VGroup(VGroup(txt(NAME["bm25"], size=24), bm).arrange(RIGHT, buff=0.3), VGroup(txt(label("m7l6_dense"), size=24), dn).arrange(RIGHT, buff=0.3)).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        shape = hypo(VGroup(bars_), note=True).move_to(UP * 0.2)
        with self.say("18.99") as (tr, t):
            self.cue(tr, t, {"uz": "Avvaliga zich qidiruv yutqazishini", "en": "lose at first"})
            self.play(FadeIn(shape[0]), FadeIn(bars_), FadeIn(shape[2]), run_time=1.0)
            self.cue(tr, t, {"uz": "deyarli oʻqitilmagan tilda", "en": "barely trained on"})
            self.play(Indicate(bars_[1], color=DENSE), run_time=0.6)
            self.cue(tr, t, {"uz": "kodimizdagi xato emas", "en": "not a bug in our code"})
            self.play(Indicate(bars_[0], color=GOOD), run_time=0.6)
        self.clear_all()

        # 18.100: the finding is the deliverable: an ablation table, one row per configuration (empty: recording R2)
        line_ = txt(label("m7l6_report_line"), size=26, color=WHITE).move_to(UP * 2.4)
        tb = empty_table().scale(0.9).move_to(DOWN * 0.4)
        hyb = chip(label("m7l6_hybrid"), color=GOOD, size=24).next_to(tb, DOWN, buff=0.35)
        with self.say("18.100") as (tr, t):
            self.cue(tr, t, {"uz": "Topilgan natijaning oʻzi topshiriladigan ish", "en": "The finding is the deliverable"})
            self.play(FadeIn(line_), run_time=0.7)
            self.cue(tr, t, {"uz": "mana toʻliqlik jadvali", "en": "recall table"})
            self.play(FadeIn(tb), FadeIn(rec(2)), run_time=0.9)
            self.cue(tr, t, {"uz": "Gibrid usul esa odatda halol javob", "en": "hybrid is usually the honest answer"})
            self.play(FadeIn(hyb), run_time=0.7)
        self.clear_all()

        # 18.101: the embedding model is its own decision
        g = VGroup(node(label("m7l6_generation_model"), color=GREY_B, width=3.8, height=1.0, size=24), txt(label("m7l6_hosted"), size=22, color=GREY_B)).arrange(DOWN, buff=0.25).move_to(LEFT * 3.4 + UP * 0.2)
        e = VGroup(node(label("m7l6_embedding_model"), color=DENSE, width=3.8, height=1.0, size=24), tick(0.12)).arrange(DOWN, buff=0.25).move_to(RIGHT * 3.4 + UP * 0.2)
        with self.say("18.101") as (tr, t):
            self.cue(tr, t, {"uz": "alohida qaror", "en": "separate decision from generation"})
            self.play(FadeIn(g), run_time=0.7)
            self.cue(tr, t, {"uz": "shunday boʻlishi shart emas", "en": "need not be"})
            self.play(FadeIn(e), run_time=0.8)
        self.clear_all()

        # 18.102: local: a one-time job (the slide's estimate, not measured: R3); then queries are free
        loc = VGroup(txt(label("m7l6_local"), size=32, weight=BOLD, color=GOOD), tagged(tok(N["project_articles"]), label("articles"), size=26, value_color=HILITE),
                     tagged(tok(N["tokens"]), label("tokens"), size=26, value_color=HILITE)).arrange(DOWN, buff=0.3).move_to(LEFT * 3.6 + UP * 0.3)
        hour = txt(label("m7l6_about_an_hour"), size=28, color=GREY_A).move_to(RIGHT * 3.0 + UP * 0.9)
        free = VGroup(tick(0.12), txt(label("m7l6_queries_free"), size=24)).arrange(RIGHT, buff=0.25).move_to(RIGHT * 3.0 + DOWN * 0.7)
        with self.say("18.102") as (tr, t):
            self.cue(tr, t, {"uz": "Mahalliy variant ham maqbul", "en": "Local is viable"})
            self.play(FadeIn(loc), run_time=0.9)
            self.cue(tr, t, {"uz": "taxminan bir soat", "en": "roughly an hour"})
            self.play(FadeIn(hour), run_time=0.8)
            self.cue(tr, t, {"uz": "Biz buni oʻlchamaganmiz", "en": "We have not measured that"})
            self.play(FadeIn(rec(3)), run_time=0.6)
            self.cue(tr, t, {"uz": "soʻrovlar bepul", "en": "queries are free"})
            self.play(FadeIn(free), run_time=0.7)
        self.clear_all()

        # 18.103: hosted: cheap, no download, but a hidden version dependency
        hs = VGroup(txt(label("m7l6_hosted"), size=32, weight=BOLD, color=GREY_A), VGroup(tick(0.12), txt(label("m7l6_cents"), size=24)).arrange(RIGHT, buff=0.25),
                    VGroup(tick(0.12), txt(label("m7l6_no_download"), size=24)).arrange(RIGHT, buff=0.25)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(UP * 0.2)
        with self.say("18.103") as (tr, t):
            self.cue(tr, t, {"uz": "bir necha sent turishi kerak", "en": "should cost cents"})
            self.play(FadeIn(hs[0]), FadeIn(hs[1]), run_time=0.8)
            self.cue(tr, t, {"uz": "modelni yuklab olish zaruratini bartaraf etadi", "en": "removes the download"})
            self.play(FadeIn(hs[2]), run_time=0.6)
            self.cue(tr, t, {"uz": "boshqa birovning model versiyasiga", "en": "someone else's model version"})
            self.play(Indicate(hs[0], color=HILITE), run_time=0.7)
        self.clear_all()

        # 18.104: pin and record the model
        idx = VGroup(*[vec(4, color=DENSE, vertical=False) for _ in range(4)]).arrange(DOWN, buff=0.1)
        frame = SurroundingRectangle(idx, buff=0.25, color=GREY_B, stroke_width=3)
        stamp = chip(label("m7l6_model_stamp"), color=HILITE, size=24).next_to(frame, UP, buff=0.3)
        g = VGroup(frame, idx, stamp).move_to(LEFT * 2.6 + DOWN * 0.1)
        changed = VGroup(*[vec(4, color=RLRED, vertical=False) for _ in range(4)]).arrange(DOWN, buff=0.1)
        cf = SurroundingRectangle(changed, buff=0.25, color=RLRED, stroke_width=3)
        cst = chip(label("m7l6_model_stamp"), color=RLRED, size=24).next_to(cf, UP, buff=0.3)
        h = VGroup(cf, changed, cst).move_to(RIGHT * 3.2 + DOWN * 0.1)
        with self.say("18.104") as (tr, t):
            self.cue(tr, t, {"uz": "versiyasini qotirib qoʻyamiz va qayd etamiz", "en": "pin it and record it"})
            self.play(FadeIn(g), run_time=0.9)
            self.cue(tr, t, {"uz": "har bir vektorni yaroqsiz qiladi", "en": "invalidates every vector"})
            self.play(FadeIn(h), run_time=0.9)
            self.cue(tr, t, {"uz": "solishtirib boʻlmaydi", "en": "not comparable"})
            self.play(Indicate(h, color=RLRED, scale_factor=1.04), run_time=0.6)
        self.clear_all()

        # 18.105: the first stage of the class agent (not built yet: an illustrative shape, recording R3)
        b = node(label("m7l6_bm25_index"), color=SPARSE, width=3.0, height=0.8, size=22)
        em = node(label("m7l6_embedding_model"), color=DENSE, width=3.0, height=0.8, size=22)
        left = VGroup(b, em).arrange(DOWN, buff=0.4)
        fu = node(label("fusion"), color=HILITE, width=2.2, height=0.8, size=24)
        top = tagged(N["candidates"], label("m7l6_candidates"), size=26, value_color=HILITE, color=GOLD)
        row = VGroup(left, fu, top).arrange(RIGHT, buff=1.0)
        ars = VGroup(arrow(b.get_right(), fu.get_left()), arrow(em.get_right(), fu.get_left()), arrow(fu.get_right(), top.get_left()))
        shape = hypo(VGroup(row, ars), note=True).move_to(UP * 0.2)
        with self.say("18.105") as (tr, t):
            self.cue(tr, t, {"uz": "birinchi pogʻona haqiqatga aylanadi", "en": "the first stage becomes real"})
            self.play(FadeIn(shape[0]), FadeIn(left), run_time=0.9)
            self.cue(tr, t, {"uz": "ikkalasining birlashtirilishi", "en": "a fusion of the two"})
            self.play(FadeIn(fu), Create(ars), FadeIn(top), FadeIn(shape[2]), run_time=1.0)
            self.cue(tr, t, {"uz": "faqat chizib koʻrsatamiz", "en": "we only draw it"})
            self.play(FadeIn(rec(3)), run_time=0.6)
        self.clear_all()


SCENES = ["S18Matters"]
