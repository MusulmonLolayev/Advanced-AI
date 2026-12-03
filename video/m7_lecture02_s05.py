"""Module 7, Lecture 2, section 5 (Part 0) — how a model learns to call tools: three routes. Lines 5.32-5.39.
Numbers: N["routes"] (three); the table's cells are the slides' qualitative claims, not measurements."""
from m7_lecture02_kit import *


def route_cards():
    names = [label("m7l2_route_prompt"), label("m7l2_route_tuned"), label("m7l2_route_retriever")]
    cols = [RLBLUE, GOOD, HILITE]
    cards = VGroup(*[node(n, color=c, width=3.7, height=1.2, size=26) for n, c in zip(names, cols)])
    cards.arrange(RIGHT, buff=0.45)
    assert len(cards) == N["routes"]
    return cards


class S05Routes(Scene7):
    def construct(self):
        self.section_card(5)
        # 32: three routes in order of set-up cost
        cards = route_cards().move_to(UP * 0.5)
        order = VGroup(Arrow(LEFT * 5.5, RIGHT * 5.5, color=GREY_B, stroke_width=3),
                       txt(label("m7l2_col_setup"), size=24, color=GREY_B)).arrange(DOWN, buff=0.2).move_to(DOWN * 1.6)
        with self.say("5.32") as (tr, t):
            self.cue(tr, t, {"uz": "Buning uchta yoʻli bor", "en": "There are three routes"})
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cards], lag_ratio=0.4), run_time=1.4)
            self.cue(tr, t, {"uz": "sozlash qiyinligi", "en": "in increasing order"})
            self.play(FadeIn(order), run_time=0.6)
        self.clear_all()

        # 33: route 1: schemas in the system prompt, sent again every turn
        head = txt(label("m7l2_route_prompt"), size=34, weight=BOLD, color=RLBLUE).to_edge(UP, buff=SAFE + 0.3)
        rows = VGroup()
        for k in range(1, 4):
            blocks = VGroup(Rectangle(width=2.4, height=0.5, stroke_width=0, fill_color=RLBLUE, fill_opacity=0.9),
                            *[Rectangle(width=0.9, height=0.5, stroke_width=0, fill_color=GREY_D, fill_opacity=0.9)
                              for _ in range(k - 1)]).arrange(RIGHT, buff=0.06)
            rows.add(VGroup(txt(f"{label('m7_turn')} {k}", size=22, color=GREY_B), blocks).arrange(RIGHT, buff=0.5))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(DOWN * 0.1 + LEFT * 1.0)
        tag = fit(txt(label("m7_fixed_part"), size=24, color=RLBLUE), 11.0).next_to(rows, DOWN, buff=0.5).set_x(0)
        notrain = txt(label("no_training"), size=26, color=GOOD).next_to(head, DOWN, buff=0.4)
        with self.say("5.33") as (tr, t):
            self.play(FadeIn(head), run_time=0.5)
            self.cue(tr, t, {"uz": "Sxemalar tizim", "en": "The schemas go into the system prompt"})
            self.play(FadeIn(rows[0]), run_time=0.5)
            self.cue(tr, t, {"uz": "Bunda hech qanday", "en": "No training at all"})
            self.play(FadeIn(notrain), run_time=0.5)
            self.cue(tr, t, {"uz": "Bu sxemalar birinchi", "en": "These schemas are the fixed part"})
            self.play(FadeIn(tag), run_time=0.5)
            self.cue(tr, t, {"uz": "har bir navbatda qaytadan", "en": "sent again on every turn"})
            self.play(FadeIn(rows[1]), run_time=0.5)
            self.play(FadeIn(rows[2]), run_time=0.5)
        self.clear_all()

        # 34: route 2: Toolformer — keep only the self-generated calls that improved its own prediction
        head = txt(label("m7l2_route_tuned"), size=34, weight=BOLD, color=GOOD).to_edge(UP, buff=SAFE + 0.3)
        paper = txt(label("m7l2_scr_toolformer"), size=30, color=HILITE).next_to(head, DOWN, buff=0.3)
        calls = VGroup(*[mono(label("m7l2_scr_search_dots"), size=22) for _ in range(4)]).arrange(DOWN, buff=0.35).move_to(LEFT * 3.2 + DOWN * 0.1)
        verdict = [True, False, True, False]
        marks = VGroup(*[(tick() if v else cross()).next_to(c, RIGHT, buff=0.4) for v, c in zip(verdict, calls)])
        model = node(label("model"), color=THINK, width=2.4).move_to(RIGHT * 3.4 + DOWN * 0.1)
        kept = [c for v, c in zip(verdict, calls) if v]
        arrows = VGroup(*[Arrow(c.get_right() + RIGHT * 0.9, model.get_left(), buff=0.1, color=GOOD) for c in kept])
        with self.say("5.34") as (tr, t):
            self.play(FadeIn(head), FadeIn(paper), run_time=0.6)
            self.cue(tr, t, {"uz": "oʻzi hosil qilgan", "en": "calls it generated itself"})
            self.play(LaggedStart(*[FadeIn(c) for c in calls], lag_ratio=0.2), run_time=1.0)
            self.cue(tr, t, {"uz": "faqat modelning oʻz bashoratini", "en": "only the calls that improved"})
            for m in marks:
                self.play(FadeIn(m), run_time=0.3)
            self.play(*[Indicate(c, color=GOOD, scale_factor=1.1) for c in kept], run_time=0.5)
            self.cue(tr, t, {"uz": "Shu tariqa model qachon", "en": "So the model learns when"})
            self.play(FadeIn(model), *[GrowArrow(a) for a in arrows], run_time=0.8)
            self.cue(tr, t, {"uz": "Ishlash paytida esa", "en": "At run time"})
            none = VGroup(node(label("prompt"), color=GREY_D, width=2.2, height=0.7, size=22), cross(0.22)
                          ).arrange(RIGHT, buff=0.3).to_edge(DOWN, buff=SAFE + 0.6)
            self.play(FadeIn(none), run_time=0.5)
        self.clear_all()

        # 35: route 3: Gorilla — a retriever fetches the documentation; the model is trained with it in place
        head = txt(label("m7l2_route_retriever"), size=34, weight=BOLD, color=HILITE).to_edge(UP, buff=SAFE + 0.3)
        paper = txt(label("m7l2_scr_gorilla"), size=30, color=HILITE).next_to(head, DOWN, buff=0.3)
        docs = node(label("m7l2_documentation"), color=GREY_B, width=2.8).move_to(LEFT * 5.0 + DOWN * 0.4)
        retr = node(label("retriever"), color=HILITE, width=2.6).move_to(LEFT * 1.6 + DOWN * 0.4)
        pr = node(label("prompt"), color=RLBLUE, width=2.2).move_to(RIGHT * 1.6 + DOWN * 0.4)
        mdl = node(label("model"), color=THINK, width=2.2).move_to(RIGHT * 4.9 + DOWN * 0.4)
        arrs = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.08, color=WHITE) for a, b in ((docs, retr), (retr, pr), (pr, mdl))])
        with self.say("5.35") as (tr, t):
            self.play(FadeIn(head), FadeIn(paper), run_time=0.6)
            self.cue(tr, t, {"uz": "kerakli hujjat chaqiruv", "en": "fetched at call time"})
            self.play(FadeIn(docs), GrowArrow(arrs[0]), FadeIn(retr), GrowArrow(arrs[1]), FadeIn(pr), run_time=1.2)
            self.play(GrowArrow(arrs[2]), FadeIn(mdl), run_time=0.5)
            self.cue(tr, t, {"uz": "modelning oʻzi aynan shu", "en": "the model itself is trained"})
            self.play(Indicate(retr, color=HILITE, scale_factor=1.06), Indicate(mdl, color=THINK, scale_factor=1.06),
                      run_time=0.8)
        self.clear_all()

        # 36: side by side (columns at fixed x, so no cell runs into its neighbour)
        xs = [-1.3, 2.0, 5.2]
        names = [label("m7l2_route_prompt"), label("m7l2_route_tuned"), label("m7l2_route_retriever")]
        cards = VGroup(*[node(n, color=c, width=3.2, height=0.8, size=22).move_to([x, 2.5, 0])
                         for n, c, x in zip(names, (RLBLUE, GOOD, HILITE), xs)])
        rowlabels = [label("m7l2_col_setup"), label("m7l2_col_tokens"), label("m7l2_col_add")]
        cells = [[label("m7l2_c_low"), label("m7l2_c_high"), label("m7l2_c_high_ret")],
                 [label("m7l2_c_every_turn"), label("m7l2_c_none"), label("m7l2_c_doc_only")],
                 [label("m7l2_c_edit"), label("m7l2_c_retrain"), label("m7l2_c_instant")]]
        grid = VGroup()
        for r, name in enumerate(rowlabels):
            y = 1.1 - r * 1.1
            nm = fit(txt(name, size=22, color=GREY_B), 3.0)
            nm.move_to([-6.6 + nm.width / 2, y, 0])
            grid.add(nm)
            for c in range(3):
                cell = txt(cells[r][c], size=22)
                cell.scale_to_fit_width(min(cell.width, 2.9))
                cell.move_to([xs[c], y, 0])
                grid.add(cell)
        with self.say("5.36") as (tr, t):
            self.play(FadeIn(cards), run_time=0.6)
            self.cue(tr, t, {"uz": "Birinchisi eng oson", "en": "The first is easiest"})
            self.play(FadeIn(grid[0:4]), run_time=0.7)
            self.cue(tr, t, {"uz": "Ikkinchisi tokenlarni", "en": "The second saves"})
            self.play(FadeIn(grid[4:8]), run_time=0.7)
            self.cue(tr, t, {"uz": "Uchinchisi yangi hujjatni", "en": "The third picks up"})
            self.play(FadeIn(grid[8:12]), run_time=0.7)
        # 37: in our course: route 1
        with self.say("5.37") as (tr, t):
            self.play(Indicate(cards[0], color=RLBLUE, scale_factor=1.15), run_time=0.9)
            self.play(Circumscribe(cards[0], color=HILITE), run_time=0.9)
        self.clear_all()

        # 38: pause
        card = pause([label("m7l2_pause_routes")])
        with self.say("5.38") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 39: why train with the retriever
        cards = route_cards().move_to(UP * 0.5)
        q = txt("?", size=64, weight=BOLD, color=HILITE).next_to(cards[2], DOWN, buff=0.4)
        with self.say("5.39") as (tr, t):
            self.play(FadeIn(cards), run_time=0.6)
            self.play(Indicate(cards[2], color=HILITE, scale_factor=1.08), FadeIn(q), run_time=0.8)
        self.clear_all()


SCENES = ["S05Routes"]
