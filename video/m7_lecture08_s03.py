"""Module 7, Lecture 8, section 3 (Part 0) — correct, grounded, or neither. Lines 3.13-3.22.
Numbers and facts: D["four"] (the slide's four answers, adapted to this video's law; the corpus facts under them), D["id_check_catches"],
D["neighbour"], the no-tools recording (traces/q2_under18_notools.json): test_l08.py: test_four_answers, test_ids, test_the_notools_citations."""
from m7_lecture08_kit import *

HOURS_ONLY = lambda s: re.sub(r"\s*\[.*\]", "", s)


def mark(n, color):
    c = Circle(0.24, color=color, stroke_width=3, fill_color=BLACK, fill_opacity=1)
    return VGroup(c, txt(str(n), size=22, color=color).move_to(c))


class S03Grounded(Scene7):
    def construct(self):
        self.section_card(3)
        # 3.13: correct = the statement is true
        stmt = slip(HOURS_ONLY(D["four"][0]["answer"]), size=34, width=7.5, color=OKC).move_to(UP * 0.6)
        okm = tick(0.35).next_to(stmt, RIGHT, buff=0.4)
        name = txt(label("m7l8_correct"), size=40, weight=BOLD, color=OKC).next_to(stmt, UP, buff=0.5)
        with self.say("3.13") as (tr, t):
            self.cue(tr, t, {"uz": "Birinchi soʻz — toʻgʻri", "en": "The first word is correct"})
            self.play(FadeIn(name), run_time=0.6)
            self.cue(tr, t, {"uz": "Bizning misolimizda", "en": "Here, the"})
            self.play(FadeIn(stmt), FadeIn(okm), run_time=0.9)
        self.clear_all()

        # 3.14: grounded = the cited source says it
        card = article_card(D["truth_id"], phrase=D["limit_phrase"], chars=300, width=10.5)
        card.move_to(DOWN * 0.3)
        name = txt(label("m7l8_grounded"), size=40, weight=BOLD, color=HEAD_BLUE).move_to(UP * 3.0)
        with self.say("3.14") as (tr, t):
            self.cue(tr, t, {"uz": "Ikkinchi soʻz — manbaga tayangan", "en": "The second word is grounded"})
            self.play(FadeIn(name), run_time=0.6)
            self.cue(tr, t, {"uz": "havola qilingan manbada aynan shu gap haqiqatan yozilgan", "en": "the cited source actually says it"})
            self.play(FadeIn(card), run_time=0.9)
        self.clear_all()

        # 3.15: independent: the grid
        grid = grid2x2(2.0).move_to(RIGHT * 0.9 + DOWN * 0.3)
        with self.say("3.15") as (tr, t):
            self.cue(tr, t, {"uz": "Bu ikkisi bir-biriga bogʻliq emas", "en": "These two are independent"})
            self.play(FadeIn(grid), run_time=0.9)
            self.cue(tr, t, {"uz": "uni qoʻllab-quvvatlamaydigan manbaga havola qilishi mumkin", "en": "true while citing something that does not support it"})
            self.play(Indicate(grid.cell[(0, 1)], color=HILITE), run_time=0.8)
            self.cue(tr, t, {"uz": "uni notoʻgʻri oʻqigan boʻlishi mumkin", "en": "while misreading it"})
            self.play(Indicate(grid.cell[(1, 0)], color=HILITE), run_time=0.8)
        self.clear_all()

        # 3.16-3.19: the four answers, one at a time, each in its cell of the grid
        grid = grid2x2(2.0).move_to(RIGHT * 3.3 + DOWN * 0.6)
        q = slip(label("m7_q_week"), size=22, width=6.2, color=GREY_B).move_to(LEFT * 3.4 + UP * 3.0)
        marks = [mark(i + 1, c) for i, c in enumerate([OKC, HILITE, GREY_B, BADC])]
        for i, m in enumerate(marks):
            cell = grid.cell[CLASS_CELL[D["four"][i]["slide_class"]]]
            m.move_to(cell.get_center() + (LEFT * 0.45 if i == 1 else RIGHT * 0.45 if i == 3 else ORIGIN))     # rows 2 and 4 share a cell

        def show(i, extra=None):
            a = answer_card(i, width=6.2, size=24).move_to(LEFT * 3.4 + UP * 1.7)
            return a

        a1 = show(0)
        with self.say("3.16") as (tr, t):
            self.play(FadeIn(grid), FadeIn(q), run_time=0.8)
            self.cue(tr, t, {"uz": "Birinchisi haftasiga", "en": "The first says"})
            self.play(FadeIn(a1), run_time=0.7)
            self.cue(tr, t, {"uz": "U toʻgʻri va manbaga tayangan", "en": "It is correct and grounded"})
            self.play(FadeIn(marks[0]), run_time=0.6)
        a2 = show(1)
        nb = big_card(D["neighbour"]["id"], chars=110, size=22).move_to(LEFT * 3.4 + DOWN * 1.0)
        with self.say("3.17") as (tr, t):
            self.play(ReplacementTransform(a1, a2), run_time=0.6)
            self.cue(tr, t, {"uz": "qoʻshni moddaga", "en": "neighbouring"})
            self.play(FadeIn(nb), run_time=0.8)
            self.cue(tr, t, {"uz": "U toʻgʻri, lekin manbaga tayanmagan", "en": "correct and ungrounded"})
            self.play(FadeIn(marks[1]), grid.cell[(0, 1)].animate.set_fill(HILITE, opacity=0.3), run_time=0.7)
            self.cue(tr, t, {"uz": "aynan shu holat xavfli", "en": "the dangerous one"})
            self.play(Indicate(grid.cell[(0, 1)], color=HILITE), run_time=0.8)
        a3 = show(2)
        real = big_card(D["truth_id"], phrase=D["limit_phrase"], chars=110, size=22).move_to(LEFT * 3.4 + DOWN * 1.0)
        with self.say("3.18") as (tr, t):
            self.play(ReplacementTransform(a2, a3), FadeOut(nb), run_time=0.6)
            self.cue(tr, t, {"uz": "toʻgʻri modda topilgan", "en": "the right"})
            self.play(FadeIn(real), run_time=0.8)
            self.cue(tr, t, {"uz": "manbaga tayanganligi esa faqat toʻgʻri moddaga havola qilingani maʼnosida", "en": "grounded only in the sense"})
            self.play(FadeIn(marks[2]), run_time=0.6)
        a4 = show(3)
        miss = mono(D["no_such_reply"], size=24, color=BADC).move_to(LEFT * 3.4 + DOWN * 0.9)
        with self.say("3.19") as (tr, t):
            self.play(ReplacementTransform(a3, a4), FadeOut(real), run_time=0.6)
            self.cue(tr, t, {"uz": "korpusda mavjud boʻlmagan", "en": "does not exist in the corpus"})
            self.play(FadeIn(miss), run_time=0.8)
            self.cue(tr, t, {"uz": "identifikator mavjudligini tekshirish aniqlaydi", "en": "an ID existence check catches it"})
            self.play(FadeIn(marks[3]), run_time=0.6)
        self.clear_all()

        # 3.20: pause: how many of the four does the ID check catch?
        card = pause_card(label("m7l8_pause_id_check"))
        with self.say("3.20") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 3.21: only the fourth
        sq = VGroup(*[VGroup(slip(HOURS_ONLY(D["four"][i]["answer"]) + f"  {cite(D['four'][i]['cited'])}", size=18, width=7.6, color=GREY_B),
                             (tick if D["four"][i]["cited_exists"] else cross)(0.22, color=OKC if D["four"][i]["cited_exists"] else BADC)).arrange(RIGHT, buff=0.4)
                      for i in range(4)]).arrange(DOWN, buff=0.25).move_to(UP * 0.5)
        caught = tagged(D["id_check_catches"], label("m7l8_caught_of_four"), size=34, value_color=HILITE, value_weight=BOLD).move_to(DOWN * 2.3)
        with self.say("3.21") as (tr, t):
            self.play(FadeIn(sq, lag_ratio=0.2), run_time=1.0)
            self.cue(tr, t, {"uz": "Faqat toʻrtinchisini", "en": "Only the fourth"})
            self.play(Indicate(sq[3], color=BADC), run_time=0.8)
            self.cue(tr, t, {"uz": "ularning biri esa aynan xavfli holat", "en": "one of them is the dangerous one"})
            self.play(Indicate(sq[1], color=HILITE), run_time=0.8)
            self.cue(tr, t, {"uz": "manbani oʻqishning oʻrnini bosmaydi", "en": "does not replace reading the source"})
            self.play(FadeIn(caught), run_time=0.6)
        self.clear_all()

        # 3.22: the second case for real: the model with no tools, in the first lecture
        tr_ = trace("q2_under18_notools")
        ans = tr_["answer"].replace("**", "").replace("\n", " ")
        marks = ["[WTR 4(2)]", "[WTR 5(1)]"] if UK else ["[Art. 183]"]
        parts = [seg.strip() for seg in re.split(r"[;.]\s", ans) if any(m in seg for m in marks)]
        sent = " … ".join(p_.rstrip(".") + ("." if i == len(parts) - 1 else "") for i, p_ in enumerate(parts))
        a = mono(wrapped("… " + sent + " …", 30), size=22, color=WHITE)
        a_slip = VGroup(SurroundingRectangle(a, buff=0.2, corner_radius=0.1, color=GREY_B, stroke_width=3), a)
        title = txt(label("m7_no_tools"), size=26, color=GREY_B)
        left = fit(VGroup(title, a_slip).arrange(DOWN, buff=0.25), 6.0).move_to(LEFT * 3.6 + UP * 0.3)
        if UK:
            c1 = big_card("WTR 4", text=kit_paragraph("WTR 4", "(2)"), chars=100, size=21)
            c2 = big_card("WTR 5", text=kit_paragraph("WTR 5", "(1)"), chars=100, size=21)
        else:
            c1 = big_card("183", phrase="415-moddasi", chars=110, size=21)
            c2 = big_card("415", phrase="haftasiga oʻttiz olti soatdan", chars=110, size=21)
        right = VGroup(c1, c2).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.4 + UP * 0.2)
        with self.say("3.22") as (tr, t):
            self.play(FadeIn(left), run_time=0.8)
            self.cue(tr, t, {"uz": "vositasiz model", "en": "the model with no tools"})
            self.play(FadeIn(c1), run_time=0.8)
            self.cue(tr, t, {"uz": "Bu modda soatlar haqida hech narsa demaydi", "en": "That article says nothing" if not UK else "which is the employer's duty"})
            self.play(Indicate(c1, color=HILITE), run_time=0.8)
            self.cue(tr, t, {"uz": "toʻrt yuz oʻn beshinchi moddaga yoʻllaydi", "en": "points to Article four hundred fifteen" if not UK else "regulation five, paragraph one"})
            self.play(FadeIn(c2), run_time=0.8)
        self.clear_all()


SCENES = ["S03Grounded"]
