"""Module 7, Lecture 7, section 11 (Part 1) — why a database, not just an index; what a vector database adds. Lines 11.65-11.71.
The payload and the record shown are the real record of the class agent's week provision (Article 182 in the Uzbek video, WTR 4 in the English one),
N["agent"][law]["week_position"] is its index position (181 / 3, recounted in test_l07.py)."""
from m7_lecture07_kit import *


def record_card(width=6.4, text_chars=70):
    """The real record of the week provision: id, title and the start of its text, in monospace."""
    head = txt(f"{RECORD['article_id']} · {RECORD['title']}", size=24, weight=BOLD, color=HILITE)
    body = mono(short(RECORD["text"].replace("\n", " "), text_chars), size=16, width=44, color=GREY_B)
    g = VGroup(head, body).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
    fr = SurroundingRectangle(g, buff=0.25, corner_radius=0.1, color=GOOD, stroke_width=3)
    return fit(VGroup(fr, g), width)


def payload_card(width=6.2):
    """{article_id, code, chapter / part, text}: the real fields of the record, values shortened."""
    group_key = "part" if UK else "chapter"
    rows = [("article_id", RECORD["article_id"]), ("code", RECORD["code"]), (group_key, short(RECORD[group_key], 30)), ("text", short(RECORD["text"].replace("\n", " "), 28))]
    lines = VGroup(*[mono(f"{k}: {v}", size=18, color=GOOD) for k, v in rows]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    fr = SurroundingRectangle(lines, buff=0.25, corner_radius=0.1, color=GOOD, stroke_width=3)
    return fit(VGroup(fr, lines), width)


class S11Database(Scene7):
    def construct(self):
        self.section_card(11)
        # 11.65: an index answers one question
        one = node(label("m7l7_which_closest"), color=RLBLUE, width=4.6, height=1.0, size=26).move_to(LEFT * 3.0)
        qs = VGroup(*[txt("?", size=54, weight=BOLD, color=RLRED) for _ in range(4)]).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.0)
        with self.say("11.65") as (tr, t):
            self.play(FadeIn(one), run_time=0.7)
            self.cue(tr, t, {"uz": "yana bir nechta savolga", "en": "several more"})
            self.play(LaggedStart(*[FadeIn(q) for q in qs], lag_ratio=0.25), run_time=1.2)
            self.cue(tr, t, {"uz": "hech biri geometriyaga taalluqli emas", "en": "none of them is about geometry"})
            self.play(Indicate(qs, color=RLRED, scale_factor=1.15), run_time=0.7)
        self.clear_all()

        # 11.66: position -> record
        pos = VGroup(txt(label("m7l7_index_position"), size=24, color=GREY_B), txt(str(AG["week_position"]), size=48, weight=BOLD, color=HILITE)).arrange(DOWN, buff=0.15).move_to(LEFT * 4.6)
        card = record_card().move_to(RIGHT * 2.2)
        arr = Arrow(pos.get_right(), card.get_left(), buff=0.2, color=WHITE)
        with self.say("11.66") as (tr, t):
            self.cue(tr, t, {"uz": "Vektorda matn yoʻq", "en": "A vector has no text"})
            self.play(FadeIn(pos), run_time=0.6)
            self.cue(tr, t, {"uz": "bir yuz sakson bir raqamli oʻrnida", "en": "index position"})
            self.play(GrowArrow(arr), FadeIn(card), run_time=1.0)
        self.clear_all()

        # 11.67: a filter is a predicate
        qslip = slip(label("m7_q_week"), size=24, width=6.0).move_to(UP * 1.0)
        fchip = chip(label("m7l7_filter_chip"), color=HILITE, size=26).move_to(DOWN * 0.8)
        pred = txt(label("m7l7_predicate"), size=28, color=GREY_B).next_to(fchip, DOWN, buff=0.4)
        with self.say("11.67") as (tr, t):
            self.play(FadeIn(qslip), run_time=0.5)
            self.cue(tr, t, {"uz": "faqat Mehnat kodeksidan qidirish", "en": "only search the"})
            self.play(FadeIn(fchip, shift=UP * 0.2), run_time=0.7)
            self.cue(tr, t, {"uz": "masofa emas, balki shartdir", "en": "a predicate, not a distance"})
            self.play(FadeIn(pred), run_time=0.6)
        self.clear_all()

        # 11.68: the corpus changes; a restart
        old = node(label("m7l7_old_version"), color=GREY_B, width=2.6, height=0.8, size=22)
        new = node(label("m7l7_new_version"), color=GOOD, width=2.6, height=0.8, size=22)
        sw = VGroup(old, Arrow(LEFT * 0.4, RIGHT * 0.4, buff=0, color=WHITE), new).arrange(RIGHT, buff=0.3).move_to(LEFT * 3.4 + UP * 0.6)
        mem = node(label("m7l7_memory_index"), color=MEM, width=3.2, height=0.9, size=22).move_to(RIGHT * 3.6 + UP * 0.6)
        gone = cross(0.4).move_to(mem)
        restart = txt(label("m7l7_restart"), size=26, color=RLRED).next_to(mem, DOWN, buff=0.4)
        with self.say("11.68") as (tr, t):
            self.cue(tr, t, {"uz": "qaytadan vektorga aylantirib", "en": "re-embedded and replaced"})
            self.play(FadeIn(sw), run_time=0.9)
            self.cue(tr, t, {"uz": "qayta ishga tushirish", "en": "a restart"})
            self.play(FadeIn(mem), run_time=0.5)
            self.cue(tr, t, {"uz": "bir milliard vektorni qaytadan qurish", "en": "rebuilding a billion vectors"})
            self.play(FadeIn(gone), FadeIn(restart), run_time=0.8)
        self.clear_all()

        # 11.69: the definition: index + payload + filtered search
        db = node(label("m7l7_vector_database"), color=GOOD, width=4.4, height=0.9, size=26).move_to(UP * 2.3)
        idx = chip("ANN index", color=RLBLUE, size=22)
        pay = chip(label("m7l7_payload_storage"), color=HILITE, size=22)
        fil = chip(label("m7l7_filtered_search"), color=HILITE, size=22)
        row = VGroup(idx, pay, fil).arrange(RIGHT, buff=0.35).move_to(UP * 1.0)
        pc = payload_card().move_to(DOWN * 1.3)
        with self.say("11.69") as (tr, t):
            self.play(FadeIn(db), run_time=0.5)
            self.cue(tr, t, {"uz": "taqribiy eng yaqin qoʻshni indeksi va uni tizimga aylantiradigan atrofidagi qismlar", "en": "an ANN index plus the things around it"})
            self.play(FadeIn(idx), run_time=0.6)
            self.cue(tr, t, {"uz": "biriktirilgan berilganlarni saqlash", "en": "Payload storage"})
            self.play(FadeIn(pay), FadeIn(pc), run_time=0.9)
            self.cue(tr, t, {"uz": "filtrlangan qidiruv", "en": "Filtered search"})
            self.play(FadeIn(fil), run_time=0.6)
        self.clear_all()

        # 11.70: mutability, durability and scale
        db = node(label("m7l7_vector_database"), color=GOOD, width=4.4, height=0.9, size=26).move_to(UP * 2.3)
        mu = chip(label("m7l7_mutability"), color=HILITE, size=26)
        du = chip(label("m7l7_durability_scale"), color=HILITE, size=26)
        VGroup(mu, du).arrange(RIGHT, buff=0.6).move_to(UP * 0.6)
        sub = VGroup(txt("insert · update · delete", size=22, color=GREY_B).next_to(mu, DOWN, buff=0.3), txt("persist · replicate · shard", size=22, color=GREY_B).next_to(du, DOWN, buff=0.3))
        with self.say("11.70") as (tr, t):
            self.play(FadeIn(db), run_time=0.4)
            self.cue(tr, t, {"uz": "oʻzgaruvchanlik", "en": "Mutability"})
            self.play(FadeIn(mu), FadeIn(sub[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "chidamlilik va masshtab", "en": "durability and scale"})
            self.play(FadeIn(du), FadeIn(sub[1]), run_time=0.7)
        self.clear_all()

        # 11.71: FAISS is a library: only the first capability
        faiss = node("FAISS", color=MEM, width=2.8, height=0.9, size=30).move_to(LEFT * 4.4 + UP * 0.2)
        caps = VGroup(*[txt(k, size=26) for k in (label("m7l7_payload_storage"), label("m7l7_filtered_search"), label("m7l7_mutability"), label("m7l7_durability_scale"))]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(RIGHT * 1.6 + UP * 0.2)
        marks = VGroup(*[cross(0.14).next_to(c, RIGHT, buff=0.3) for c in caps])
        with self.say("11.71") as (tr, t):
            self.play(FadeIn(faiss), run_time=0.5)
            self.cue(tr, t, {"uz": "indekslar kutubxonasi", "en": "an index library, not a database"})
            self.play(FadeIn(caps), run_time=0.8)
            self.cue(tr, t, {"uz": "hech birini bermaydi", "en": "none of these four"})
            self.play(LaggedStart(*[FadeIn(m) for m in marks], lag_ratio=0.2), run_time=1.0)
        self.clear_all()


SCENES = ["S11Database"]
