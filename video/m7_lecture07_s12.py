"""Module 7, Lecture 7, section 12 (Part 1) — four deployment shapes. Lines 12.72-12.76. Words only (no benchmark exists in the course)."""
from m7_lecture07_kit import *


class S12Shapes(Scene7):
    def construct(self):
        self.section_card(12)
        # 12.72: a library in our process
        proc = Rectangle(width=6.0, height=2.6, stroke_color=GREY_B, stroke_width=3).move_to(LEFT * 2.6 + UP * 0.2)
        pn = txt(label("m7l7_our_process"), size=24, color=GREY_B).next_to(proc, UP, buff=0.15)
        inside = VGroup(node("FAISS", color=MEM, width=2.2, height=0.7, size=24), node("hnswlib", color=MEM, width=2.2, height=0.7, size=24)).arrange(RIGHT, buff=0.3).move_to(proc)
        nonet = chip(label("m7l7_no_server"), color=GOOD, size=24).move_to(RIGHT * 4.2 + UP * 0.2)
        if nonet.width > 5.2:                            # the Uzbek form is longer; the English one is left as it was
            nonet.scale_to_fit_width(5.2).move_to(RIGHT * 4.2 + UP * 0.2)
        with self.say("12.72") as (tr, t):
            self.cue(tr, t, {"uz": "oʻz jarayonimiz ichidagi kutubxona", "en": "a library in our own process"})
            self.play(FadeIn(proc), FadeIn(pn), FadeIn(inside), run_time=0.9)
            self.cue(tr, t, {"uz": "server ham, tarmoq orqali murojaat ham yoʻq", "en": "no server and no network hop"})
            self.play(FadeIn(nonet), run_time=0.5)
            self.cue(tr, t, {"uz": "chidamlilik va filtrlash esa", "en": "no durability or filtering"})
            self.play(Indicate(inside, color=RLRED), run_time=0.5)
        self.clear_all()

        # 12.73: pgvector: a column type in PostgreSQL
        cols = ["id", "text", "embedding (vector)"]
        tbl = grid_table([cols, ["…", "…", "[0.12, −0.4, …]"], ["…", "…", "[0.03, 0.9, …]"]], [1.6, 3.0, 3.4], size=22, row_h=0.6).move_to(UP * 0.7)
        pg = txt("PostgreSQL · pgvector", size=32, weight=BOLD, color=GOOD).next_to(tbl, UP, buff=0.5)
        feats = chip("SQL · JOIN · BEGIN / COMMIT", color=RLBLUE, size=24).move_to(DOWN * 1.9)
        with self.say("12.73") as (tr, t):
            self.cue(tr, t, {"uz": "allaqachon ishlatayotgan berilganlar bazasiga kengaytma", "en": "extension to a database we already run"})
            self.play(FadeIn(pg), FadeIn(tbl), run_time=1.0)
            self.cue(tr, t, {"uz": "relyatsion berilganlarimiz yonida", "en": "beside our relational data"})
            self.play(Indicate(tbl[0][0][2], color=HILITE), run_time=0.7)
            self.cue(tr, t, {"uz": "es-kyu-el, jadvallarni birlashtirish, tranzaksiyalar", "en": "SQL, joins, transactions"})
            self.play(FadeIn(feats, lag_ratio=0.2), run_time=1.0)
        self.clear_all()

        # 12.74: dedicated engine
        code = node(label("m7_our_code"), color=GREY_B, width=2.6, height=0.9, size=24)
        eng = node("Qdrant · Weaviate", color=GOOD, width=4.0, height=0.9, size=26)
        pair = VGroup(code, Arrow(LEFT * 0.4, RIGHT * 0.4, buff=0, color=WHITE), eng).arrange(RIGHT, buff=0.4).move_to(UP * 0.8)
        opts = VGroup(chip(label("m7l7_self_hosted"), color=RLBLUE, size=24), chip(label("m7l7_managed_service"), color=RLBLUE, size=24)).arrange(RIGHT, buff=0.5).move_to(DOWN * 1.2)
        with self.say("12.74") as (tr, t):
            self.cue(tr, t, {"uz": "maxsus ochiq kodli tizim", "en": "dedicated open-source engine"})
            self.play(FadeIn(pair), run_time=0.9)
            self.cue(tr, t, {"uz": "oʻzimiz joylashtirishimiz yoki boshqariladigan xizmat sifatida", "en": "self-hosted or offered as a managed service"})
            self.play(FadeIn(opts, lag_ratio=0.3), run_time=0.9)
        self.clear_all()

        # 12.75: managed service
        code = node(label("m7_our_code"), color=GREY_B, width=2.6, height=0.9, size=24)
        cloud = node("Pinecone", color=HILITE, width=3.2, height=0.9, size=28)
        pair = VGroup(code, Arrow(LEFT * 0.4, RIGHT * 0.4, buff=0, color=WHITE), cloud).arrange(RIGHT, buff=0.4).move_to(UP * 0.8)
        nocl = tick(0.3).move_to(DOWN * 1.2)
        with self.say("12.75") as (tr, t):
            self.cue(tr, t, {"uz": "boshqariladigan xizmat", "en": "managed service"})
            self.play(FadeIn(pair), run_time=0.8)
            self.cue(tr, t, {"uz": "klasterni oʻzimiz boshqarmaymiz", "en": "do not operate the cluster"})
            self.play(FadeIn(nocl), run_time=0.6)
        self.clear_all()

        # 12.76: architectural shapes; check the documentation
        shapes = VGroup(*[chip(k, color=c, size=24) for k, c in (("FAISS · hnswlib", MEM), ("PostgreSQL · pgvector", GOOD), ("Qdrant · Weaviate", RLBLUE), ("Pinecone", HILITE))]).arrange(DOWN, buff=0.35).move_to(LEFT * 3.4)
        warn = VGroup(txt("⚠", size=44, color=RLRED), txt(label("m7l7_check_docs"), size=28, weight=BOLD, color=HILITE)).arrange(DOWN, buff=0.4).move_to(RIGHT * 3.2)
        with self.say("12.76") as (tr, t):
            self.cue(tr, t, {"uz": "har qanday slayddan tezroq oʻzgaradi", "en": "change faster than any slide"})
            self.play(FadeIn(warn[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "arxitektura shakllari", "en": "architectural shapes"})
            self.play(FadeIn(shapes, lag_ratio=0.2), run_time=1.2)
            self.cue(tr, t, {"uz": "joriy texnik hujjatlarni tekshiramiz", "en": "check the current documentation"})
            self.play(FadeIn(warn[1]), run_time=0.7)
        self.clear_all()


SCENES = ["S12Shapes"]
