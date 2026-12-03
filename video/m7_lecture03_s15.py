"""Module 7, Lecture 3, section 15 (Part 1) — why this matters: memory is retrieval wearing a hat. Lines 15.99-15.103.
Numbers: N["curves"][0] (the schematic position curve of section 4, a sketch from the slide's formula, not data)."""
from m7_lecture03_kit import *


class S15Retrieval(Scene7):
    def construct(self):
        self.section_card(15)
        # 15.99: "what do I remember?" is "what does my search return?"
        q1 = txt(label("m7l3_what_remember"), size=30, color=GREY_B)
        q2 = txt(label("m7l3_what_search_returns"), size=30, color=HILITE)
        pair = VGroup(q1, txt("=", size=44), q2).arrange(RIGHT, buff=0.5).move_to(UP * 0.8)
        chain = VGroup(chip(label("query"), color=RLBLUE, size=24), txt("→", size=30), chip(label("m7l3_store"), color=GOOD, size=24), txt("→", size=30),
                       chip(label("m7l3_results"), color=HILITE, size=24)).arrange(RIGHT, buff=0.3).move_to(DOWN * 1.2)
        with self.say("15.99") as (tr, t):
            self.cue(tr, t, {"uz": "men nimani eslayman", "en": "what do I remember"})
            self.play(FadeIn(q1), run_time=0.6)
            self.cue(tr, t, {"uz": "qidiruvim nimani qaytaradi", "en": "what does my search return"})
            self.play(FadeIn(pair[1]), FadeIn(q2), run_time=0.7)
            self.cue(tr, t, {"uz": "Bu qidirib topishga bagʻishlangan maʼruzalar javob beradigan savolning xuddi oʻzi", "en": "the same question the retrieval lectures answer"})
            self.play(FadeIn(chain, lag_ratio=0.2), run_time=0.9)
        self.clear_all()

        # 15.100: the episodic buffer is a document store of our past turns: chunked, embedded, indexed
        turns_ = VGroup(*[Rectangle(width=1.1, height=0.4, stroke_width=0, fill_color=HILITE, fill_opacity=0.85) for _ in range(4)]).arrange(DOWN, buff=0.1).move_to(LEFT * 4.8 + UP * 0.3)
        steps = VGroup(*[chip(k, color=c, size=24) for k, c in ((label("m7l3_chunk"), RLBLUE), (label("m7l3_embed"), GOOD), (label("m7l3_index"), THINK))]).arrange(RIGHT, buff=0.6).move_to(RIGHT * 1.6 + UP * 0.3)
        arrows = VGroup(Arrow(turns_.get_right(), steps[0].get_left(), buff=0.2, color=WHITE),
                        Arrow(steps[0].get_right(), steps[1].get_left(), buff=0.1, color=WHITE), Arrow(steps[1].get_right(), steps[2].get_left(), buff=0.1, color=WHITE))
        names = VGroup(txt(label("m7l3_past_turns"), size=22, color=HILITE).next_to(turns_, DOWN, buff=0.3),
                       txt("=", size=44, color=GREY_B).move_to(DOWN * 1.8))
        with self.say("15.100") as (tr, t):
            self.cue(tr, t, {"uz": "hujjatlari bizning oʻz oʻtgan navbatlarimizdan iborat", "en": "whose documents are our own past turns"})
            self.play(FadeIn(turns_), FadeIn(names[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "boʻlaklarga ajratiladi, vektorlarga aylantiriladi va indekslanadi", "en": "chunked, embedded and indexed"})
            self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.3), FadeIn(steps, lag_ratio=0.3), run_time=1.5)
            self.cue(tr, t, {"uz": "beshinchidan yettinchi maʼruzagacha", "en": "lectures five to seven"})
            self.play(FadeIn(names[1]), run_time=0.6)
        self.clear_all()

        # 15.101: a forgetting bug and a retrieval bug: did the right item come back in the top k?
        rows = VGroup(*[VGroup(txt(str(i), size=24, color=GREY_B), Rectangle(width=3.2, height=0.45, stroke_color=GREY_B, stroke_width=2)).arrange(RIGHT, buff=0.3) for i in range(1, 6)]).arrange(DOWN, buff=0.15).move_to(LEFT * 3.0 + UP * 0.2)
        right = rows[1][1]
        right.set_fill(HILITE, opacity=0.9)
        topk = Brace(rows[:3], RIGHT, color=HILITE)
        topk_name = txt(label("top_k"), size=26, color=HILITE).next_to(topk, RIGHT, buff=0.2)
        verdict = tick(0.3).move_to(RIGHT * 3.4 + DOWN * 1.2)
        with self.say("15.101") as (tr, t):
            self.play(FadeIn(rows), run_time=0.7)
            self.cue(tr, t, {"uz": "bitta xato", "en": "the same bug"})
            self.play(Indicate(right, color=HILITE, scale_factor=1.05), run_time=0.6)
            self.cue(tr, t, {"uz": "eng yuqoridagi key ta natija", "en": "in the top k"})
            self.play(FadeIn(topk), FadeIn(topk_name), run_time=0.7)
            self.play(FadeIn(verdict), run_time=0.5)
        self.clear_all()

        # 15.102: lost in the middle applies to recalled memories too
        ax = curve_axes(8.0, 3.2).move_to(UP * 0.5)
        g = curve_graph(ax, N["curves"][0], GOOD)
        mem = Dot(ax.c2p(0.5, N["curves"][0]["middle"]), radius=0.13, color=HILITE)
        mem_name = txt(label("m7l3_recalled_memory"), size=24, color=HILITE).next_to(mem, DOWN, buff=0.3)
        waste = VGroup(cross(0.2), txt(label("m7l3_wasted_fetch"), size=26, color=RLRED)).arrange(RIGHT, buff=0.2).move_to(DOWN * 2.3)
        xs = VGroup(*[txt(k, size=20, color=GREY_B).next_to(ax.c2p(u, 0.3), DOWN, buff=0.15) for k, u in ((label("m7l3_first"), 0), (label("m7l3_middle"), 0.5), (label("m7l3_last"), 1))])
        sk = hypo(VGroup(ax, g, xs), pad=0.3)
        with self.say("15.102") as (tr, t):
            self.cue(tr, t, {"uz": "«oʻrtada yoʻqolish» natijasi", "en": "the lost in the middle result"})
            self.play(FadeIn(sk), run_time=0.9)
            self.cue(tr, t, {"uz": "esga olingan xotiralarga", "en": "recalled memories"})
            self.play(FadeIn(mem), FadeIn(mem_name), run_time=0.7)
            self.cue(tr, t, {"uz": "qidiruv behuda ketadi", "en": "wastes the fetch"})
            self.play(FadeIn(waste), run_time=0.6)
        self.clear_all()

        # 15.103: the read side has a metric; the write side is harder
        rd = VGroup(chip(label("m7l3_read_side"), color=GOOD, size=30), tick(0.22)).arrange(RIGHT, buff=0.35)
        wr = VGroup(chip(label("m7l3_write_side"), color=RLRED, size=30), txt("?", size=44, weight=BOLD, color=RLRED)).arrange(RIGHT, buff=0.35)
        VGroup(rd, wr).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to(UP * 0.3)
        with self.say("15.103") as (tr, t):
            self.cue(tr, t, {"uz": "xotiraning oʻqish tomoni — bu qidirib topish", "en": "the read side of memory is retrieval"})
            self.play(FadeIn(rd), run_time=0.7)
            self.cue(tr, t, {"uz": "Yozish tomoni esa qiyinroq", "en": "The write side is harder"})
            self.play(FadeIn(wr), run_time=0.7)
        self.clear_all()


SCENES = ["S15Retrieval"]
