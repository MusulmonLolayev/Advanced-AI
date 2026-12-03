"""Module 7, Lecture 8, section 10 (Part 1) — why is a retrieved document untrusted input? Lines 10.70-10.76.
Numbers: N["project_articles"] = 7,368 (course-map.md and the slide; the English video also says the class agent's D["articles"]), N["greshake_year"] = 2023."""
from m7_lecture08_kit import *

SEGS = [(2, "system_prompt", RLBLUE), (2, "m7l8_tool_schemas", GOOD), (2, "m7_thought", THINK), (3, "m7l8_passages", HILITE)]


def seg_flat(same=None):
    return flat_bar([(w, c, label(k)) for w, k, c in SEGS], width=10.5, same_color=same)


class S10Untrusted(Scene7):
    def construct(self):
        self.section_card(10)
        # 10.70: text we did not write, chosen by a similarity score
        grid = VGroup(*[Square(0.34, stroke_width=2, stroke_color=GREY_D, fill_color=GREY_D, fill_opacity=0.5) for _ in range(40)]).arrange_in_grid(rows=4, cols=10, buff=0.1).move_to(UP * 0.7)
        picked = [3, 14, 17, 26, 33]
        un = txt("?", size=40, color=GREY_B).move_to(DOWN * 1.3)
        with self.say("10.70") as (tr, t):
            self.cue(tr, t, {"uz": "oʻzi yozmagan matnni", "en": "text it did not write"})
            self.play(FadeIn(grid), FadeIn(un), run_time=0.9)
            self.cue(tr, t, {"uz": "oʻxshashlik balli boʻyicha", "en": "similarity score"})
            self.play(*[grid[i].animate.set_fill(HILITE, opacity=0.9) for i in picked], run_time=0.9)
            self.cue(tr, t, {"uz": "ishonchsiz kiruvchi matnning taʼrifi", "en": "untrusted input everywhere else"})
            self.play(Indicate(grid, color=BADC), run_time=0.8)
        self.clear_all()

        # 10.71: a database keeps data and query in separate channels
        lane1 = VGroup(chip(label("query"), color=RLBLUE, size=24), Line(LEFT * 3, RIGHT * 3, color=RLBLUE, stroke_width=4)).arrange(RIGHT, buff=0.3).move_to(UP * 1.4)
        lane2 = VGroup(chip(label("data"), color=HILITE, size=24), Line(LEFT * 3, RIGHT * 3, color=HILITE, stroke_width=4)).arrange(RIGHT, buff=0.3).move_to(DOWN * 0.2)
        wall = Line(UP * 0.3 + RIGHT * 1.6, DOWN * 0.9 + RIGHT * 1.6, color=WHITE, stroke_width=6).move_to([1.6, 0.6, 0])
        sql = tick(0.3).move_to(DOWN * 1.7)
        with self.say("10.71") as (tr, t):
            self.cue(tr, t, {"uz": "Berilganlar bazasida", "en": "In a database"})
            self.play(FadeIn(lane1), run_time=0.7)
            self.cue(tr, t, {"uz": "alohida kanallar orqali", "en": "separate channels"})
            self.play(FadeIn(lane2), FadeIn(wall), run_time=0.8)
            self.cue(tr, t, {"uz": "es-kyu-el buyrugʻiga aylana olmaydi", "en": "can never become SQL"})
            self.play(FadeIn(sql), run_time=0.7)
        self.clear_all()

        # 10.72: an agent has one flat string
        colored = seg_flat().move_to(UP * 0.8)
        grey = seg_flat(same=GREY_B).move_to(UP * 0.8)
        flat = txt(label("m7l8_one_flat_string"), size=28, color=BADC).move_to(DOWN * 1.0)
        with self.say("10.72") as (tr, t):
            self.cue(tr, t, {"uz": "qoralama kontekst oynasining oʻzi ekanini", "en": "the scratchpad is the context window"})
            self.play(FadeIn(colored), run_time=0.9)
            self.cue(tr, t, {"uz": "bitta tekis satrga ketma-ket ulanadi", "en": "concatenated into one flat string"})
            self.play(ReplacementTransform(colored, grey), FadeIn(flat), run_time=1.2)
        self.clear_all()

        # 10.73: no marking: evidence, not orders
        bar = seg_flat(same=GREY_B).move_to(UP * 1.2)
        passages = bar[0][4]
        mark_ = txt(label("m7l8_evidence_not_orders"), size=26, color=OKC).move_to(DOWN * 0.6)
        no = cross(0.3).next_to(mark_, RIGHT, buff=0.4)
        with self.say("10.73") as (tr, t):
            self.play(FadeIn(bar), run_time=0.6)
            self.cue(tr, t, {"uz": "xuddi shunday formatda", "en": "formatted identically"})
            self.play(Indicate(bar[0][1], color=HILITE), Indicate(passages, color=HILITE), run_time=0.9)
            self.cue(tr, t, {"uz": "hech qanday belgi", "en": "no marking"})
            self.play(FadeIn(mark_), FadeIn(no), run_time=0.8)
        self.clear_all()

        # 10.74: prompt injection, direct and indirect
        d1 = VGroup(chip(label("user"), color=GREY_B, size=22), arrow(LEFT * 0.3, RIGHT * 0.7), node(label("model"), color=RLBLUE, width=2.2, height=0.8, size=22)).arrange(RIGHT, buff=0.3)
        d1n = txt(label("m7l8_direct"), size=26, color=BADC)
        i1 = VGroup(chip(label("m7l8_planted_doc"), color=BADC, size=22), arrow(LEFT * 0.3, RIGHT * 0.7), chip(label("corpus"), color=GREY_B, size=22), arrow(LEFT * 0.3, RIGHT * 0.7),
                    node(label("model"), color=RLBLUE, width=2.2, height=0.8, size=22)).arrange(RIGHT, buff=0.25)
        i1n = txt(label("m7l8_indirect"), size=26, color=BADC)
        nv = cross(0.25)
        r1 = VGroup(d1n, d1).arrange(RIGHT, buff=0.6)
        r2 = VGroup(i1n, i1).arrange(RIGHT, buff=0.6)
        VGroup(r1, r2).arrange(DOWN, buff=1.0, aligned_edge=LEFT).move_to(UP * 0.7)
        nv.next_to(r2, DOWN, buff=0.3)
        defn = VGroup(chip(label("system_prompt"), color=RLBLUE, size=24), txt("=", size=30), chip(label("m7l8_passages"), color=HILITE, size=24)).arrange(RIGHT, buff=0.4).move_to(UP * 2.9)
        with self.say("10.74") as (tr, t):
            self.cue(tr, t, {"uz": "prompt inyeksiyasi deb ataladi", "en": "Prompt injection is input"})
            self.play(FadeIn(defn), run_time=0.7)
            self.cue(tr, t, {"uz": "Agar uni foydalanuvchi oʻzi yozsa", "en": "It is direct when the user types it"})
            self.play(FadeIn(r1), run_time=0.9)
            self.cue(tr, t, {"uz": "bu bilvosita inyeksiya", "en": "indirect when it is planted"})
            self.play(FadeIn(r2), run_time=0.9)
            self.cue(tr, t, {"uz": "foydalanuvchi uni hech qachon koʻrmaydi", "en": "the user never sees it"})
            self.play(FadeIn(nv), run_time=0.6)
        self.clear_all()

        # 10.75: Greshake: any application that reads external content
        kinds = VGroup(*[Rectangle(width=1.4, height=0.5, stroke_color=GREY_B, stroke_width=3) for _ in range(4)]).arrange(DOWN, buff=0.3).move_to(LEFT * 3.0 + UP * 0.3)
        m = node(label("model"), color=RLBLUE, width=2.6, height=1.0, size=26).move_to(RIGHT * 3.4 + UP * 0.3)
        arrs = VGroup(*[arrow(k.get_right(), m.get_left() + UP * (0.3 - 0.2 * i)) for i, k in enumerate(kinds)])
        gr = txt(f"Greshake et al. ({N['greshake_year']})", size=26, color=GREY_B).move_to(DOWN * 2.6)
        with self.say("10.75") as (tr, t):
            self.cue(tr, t, {"uz": "bilvosita holatga nom berdilar", "en": "named the indirect case"})
            self.play(FadeIn(gr), run_time=0.6)
            self.cue(tr, t, {"uz": "veb-sahifa, elektron xat", "en": "a web page, an email"})
            self.play(FadeIn(kinds, lag_ratio=0.3), FadeIn(m), run_time=1.4)
            self.play(*[GrowArrow(a) for a in arrs], run_time=0.8)
        self.clear_all()

        # 10.76: one article in the corpus; the attacker only needs it to end up in the index
        grid = VGroup(*[Square(0.3, stroke_width=1, stroke_color=GREY_D, fill_color=GREY_D, fill_opacity=0.5) for _ in range(60)]).arrange_in_grid(rows=5, cols=12, buff=0.08).move_to(RIGHT * 1.6 + UP * 0.4)
        grid[27].set_fill(BADC, opacity=1)
        att = VGroup(chip(label("m7l8_attacker"), color=BADC, size=24)).move_to(LEFT * 5.2 + UP * 0.4)
        wr = arrow(att.get_right(), grid.get_left() + LEFT * 0.1, color=BADC)
        sizes = VGroup(*([tagged(D["articles"], label("m7_articles"), size=24, color=GREY_B)] if UK else []), tagged(f"{N['project_articles']:,}", label("m7_articles"), size=24, color=GREY_B)).arrange(RIGHT, buff=0.6).move_to(DOWN * 2.2)
        with self.say("10.76") as (tr, t):
            self.cue(tr, t, {"uz": "agentga qaratilgan gap bor", "en": "contains a sentence addressed to the agent"})
            self.play(FadeIn(grid), FadeIn(sizes), run_time=0.9)
            self.play(grid[27].animate.scale(1.6), run_time=0.6)
            self.cue(tr, t, {"uz": "tizimimizga kirish huquqi kerak emas", "en": "needs no access to our system"})
            self.play(FadeIn(att), run_time=0.6)
            self.cue(tr, t, {"uz": "bizning indeksimizga tushib qolishi", "en": "end up in our index"})
            self.play(GrowArrow(wr), run_time=0.8)
        self.clear_all()


SCENES = ["S10Untrusted"]
