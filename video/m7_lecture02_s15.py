"""Module 7, Lecture 2, section 15 (Part 1) — what constraining does not buy you. Lines 15.111-15.118.
Numbers: N["articles"] = 581, N["art_999_exists"] = False, N["art_183_exists"] = True, N["notools_hours"] = ["24", "36"] (the
claim of the recorded no-tools run, which cites Art. 183), N["enum_ids"] (first ids, last id, count); capture_l02.py,
tested in test_l02.py (Citations). Line 115 shows the recorded run traces/q2_under18_notools.json (its cited articles and
its hours) beside the real text of Art. 183."""
from m7_lecture02_kit import *
from m7_lecture01_kit import article_card


class S15NotTruth(Scene7):
    def construct(self):
        self.section_card(15)
        # 111: constrained decoding guarantees the shape, never the truth
        shape = VGroup(code(['{ … }'], size=40, color=GOOD)[0], txt(label("m7l2_shape"), size=28, weight=BOLD),
                       VGroup(tick(0.3), txt(label("m7l2_guaranteed"), size=24, color=GOOD)).arrange(RIGHT, buff=0.3)
                       ).arrange(DOWN, buff=0.4)
        truth = VGroup(txt("?", size=56, weight=BOLD, color=RLRED), txt(label("m7l2_truth"), size=28, weight=BOLD),
                       VGroup(cross(0.3), txt(label("m7l2_not_guaranteed"), size=24, color=RLRED)).arrange(RIGHT, buff=0.3)
                       ).arrange(DOWN, buff=0.4)
        both = VGroup(shape, truth).arrange(RIGHT, buff=2.5, aligned_edge=UP).move_to(UP * 0.4)
        with self.say("15.111") as (tr, t):
            self.cue(tr, t, {"uz": "Cheklangan dekodlash shaklni", "en": "Constrained decoding guarantees"})
            self.play(FadeIn(shape), run_time=0.8)
            self.cue(tr, t, {"uz": "lekin haqiqatni hech", "en": "never the truth"})
            self.play(FadeIn(truth), run_time=0.8)
        self.clear_all()

        # 112: article 999: flawless JSON that cites nothing; the Labor Code has 581 articles
        assert not N["art_999_exists"]
        obj = code([fill(label("m7l2_scr_art_999_obj"), missing=FACT["missing_enum"])], size=30, color=WHITE)[0].move_to(UP * 1.5)
        ok = VGroup(tick(0.25), txt(label("m7l2_valid_json"), size=24, color=GOOD)).arrange(RIGHT, buff=0.3)
        bad = VGroup(cross(0.25), txt(label("m7l2_no_such_article"), size=24, color=RLRED)).arrange(RIGHT, buff=0.3)
        both = VGroup(ok, bad).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(obj, DOWN, buff=0.6)
        count = tagged(N["articles"], label("m7l2_articles_in_code"), after=False, size=28, value_color=HILITE, value_weight=BOLD)
        count.move_to(DOWN * 2.3)
        with self.say("15.112") as (tr, t):
            self.cue(tr, t, {"uz": "Bir misol: modda raqami", "en": "An example: regulation"})
            self.play(FadeIn(obj), run_time=0.7)
            self.cue(tr, t, {"uz": "Bu mutlaqo benuqson Jeyson", "en": "That is flawless JSON"})
            self.play(FadeIn(ok), run_time=0.6)
            self.cue(tr, t, {"uz": "mavjud boʻlmagan moddaga", "en": "cites a provision that does not exist"})
            self.play(FadeIn(bad), run_time=0.6)
            self.cue(tr, t, {"uz": "Mehnat kodeksida", "en": "Our two laws have only"})
            self.play(FadeIn(count), run_time=0.6)
        self.clear_all()

        # 113: what we can push into the type: the identifiers that exist; a nonexistent one cannot be chosen
        e = N["enum_ids"]
        ids = ", ".join(f'"{i}"' for i in e["first"]) + f', …, "{e["last"]}"'
        field = code(fill(label("m7l2_scr_enum_field"), ids=ids).split("\n"), size=26, color=GOOD)
        field = code_frame(field).move_to(UP * 1.2)
        no = VGroup(chip(fill(label("m7l2_scr_chip_999"), missing=FACT["missing_enum"]), color=RLRED, size=28), cross(0.25)).arrange(RIGHT, buff=0.3)
        row = no.move_to(DOWN * 1.2)
        with self.say("15.113") as (tr, t):
            self.cue(tr, t, {"uz": "Yana nimani turga", "en": "What can we still push"})
            self.play(FadeIn(field), run_time=0.9)
            self.cue(tr, t, {"uz": "Endi mavjud boʻlmagan", "en": "Now a nonexistent citation"})
            self.play(FadeIn(row), run_time=0.7)
            self.cue(tr, t, {"uz": "Nolinchi qismdagi", "en": "This is where the list rule"})
            self.play(Indicate(field, color=GOOD, scale_factor=1.03), run_time=0.5)
        self.clear_all()

        # 114: what no decoder reaches: verification
        dec = node(label("decoder"), color=GREY_B, width=2.4).move_to(LEFT * 5.0 + UP * 0.8)
        wall = DashedLine(UP * 1.8, DOWN * 0.6, color=RLRED, stroke_width=4).move_to(LEFT * 2.8 + UP * 0.6)
        qs = VGroup(txt(label("m7l2_quote_in_article"), size=24), txt(label("m7l2_supports_claim"), size=24)
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.6)
        qs = fit(qs, 8.0).move_to(RIGHT * 2.2 + UP * 0.8)
        reach = Arrow(dec.get_right(), wall.get_center() + LEFT * 0.1, buff=0.1, color=RLRED)
        ver = txt(label("m7l2_verification"), size=30, weight=BOLD, color=HILITE).move_to(DOWN * 1.9)
        with self.say("15.114") as (tr, t):
            self.cue(tr, t, {"uz": "Biroq hech qanday dekoder", "en": "But there is something no decoder"})
            self.play(FadeIn(dec), GrowArrow(reach), FadeIn(wall), run_time=0.8)
            self.cue(tr, t, {"uz": "keltirilgan jumla", "en": "does the quoted sentence"})
            self.play(FadeIn(qs[0]), run_time=0.6)
            self.play(FadeIn(qs[1]), run_time=0.6)
            self.cue(tr, t, {"uz": "Bu endi dekodlash emas", "en": "That is not decoding"})
            self.play(FadeIn(ver), run_time=0.6)
        self.clear_all()

        # 115: the recorded no-tools run: its bad citation (FACT["bad_cite"]) exists, so the list lets it through, but it states no hours
        assert N["art_183_exists"]
        cited = VGroup(*[chip(fill(label("m7l2_scr_art"), id=i), color=RLRED if i == FACT["bad_cite"] else GREY_B, size=24) for i in N["q2_cited_no_tools"]]
                       ).arrange(RIGHT, buff=0.3)
        if UK:                                  # the claim the model without tools backed with a repealed paragraph (the recorded phrase)
            hours = txt(N["notools_claim"], size=26, color=HILITE, weight=BOLD)
        else:
            hours = tagged(" / ".join(N["notools_hours"]), label("m7l2_hours_week"), size=26, value_color=HILITE, value_weight=BOLD)
        claim = VGroup(txt(label("m7l2_claim"), size=24, color=GREY_B), hours, chip(fill(label("m7l2_scr_art_183"), bad=FACT["bad_cite_full"]), color=RLRED, size=22)
                       ).arrange(RIGHT, buff=0.4)
        left = VGroup(txt(label("m7_no_tools"), size=22, color=RLRED), cited, claim).arrange(DOWN, buff=0.4)
        src = txt(label("m7_real_run"), size=18, color=GREY_B)
        left = VGroup(left, src).arrange(DOWN, buff=0.4).move_to(LEFT * 3.4 + UP * 0.6)
        left = fit(left, 6.2)
        card = article_card(FACT["bad_cite"], phrase=None if UK else "oʻn sakkiz yoshga toʻlmagan xodimlarga", chars=200, width=6.2, size=20, lead=0).move_to(RIGHT * 3.4 + UP * 0.6)
        bad_at = N["q2_cited_no_tools"].index(FACT["bad_cite"])
        passes = tick(0.25).next_to(cited[bad_at] if not UK else cited, RIGHT, buff=0.3)
        nohours = VGroup(txt(label("m7l2_states_no_hours"), size=24, color=RLRED),
                         txt(label("m7l2_does_not_support"), size=24, color=RLRED, weight=BOLD)).arrange(RIGHT, buff=0.6)
        nohours.move_to(DOWN * 2.3)
        with self.say("15.115") as (tr, t):
            self.cue(tr, t, {"uz": "Birinchi maʼruzadagi manzarani", "en": "Let's recall the picture"})
            self.play(FadeIn(left), run_time=0.8)
            self.cue(tr, t, {"uz": "Bu modda mavjud", "en": "That provision exists"})
            self.play(Indicate(cited[bad_at], color=RLRED), FadeIn(card), run_time=0.8)
            self.cue(tr, t, {"uz": "Demak, roʻyxat", "en": "So the list lets"})
            self.play(FadeIn(passes), run_time=0.6)
            self.cue(tr, t, {"uz": "U faqat daʼvoni", "en": "It just does not support"})
            self.play(FadeIn(nohours), run_time=0.9)
        self.clear_all()

        # 116: this returns twice more: the verifier subagent (Sprint 3) and groundedness (Lecture 8)
        again = txt(label("m7l2_verification"), size=34, weight=BOLD, color=HILITE).move_to(UP * 2.0)
        v = node(label("m7l2_verifier_sprint3"), color=GOOD, width=5.6, height=0.9, size=22)
        g = node(label("m7l2_groundedness_l8"), color=RLBLUE, width=5.6, height=0.9, size=22)
        both = VGroup(v, g).arrange(RIGHT, buff=0.6).move_to(DOWN * 0.3)
        ars = VGroup(Arrow(again.get_bottom(), v.get_top(), buff=0.15, color=WHITE), Arrow(again.get_bottom(), g.get_top(), buff=0.15, color=WHITE))
        with self.say("15.116") as (tr, t):
            self.cue(tr, t, {"uz": "Bu muammo kursda", "en": "This problem returns"})
            self.play(FadeIn(again), run_time=0.6)
            self.cue(tr, t, {"uz": "loyihaning uchinchi", "en": "as the verifier"})
            self.play(FadeIn(v), GrowArrow(ars[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "sakkizinchi maʼruzada", "en": "in lecture eight"})
            self.play(FadeIn(g), GrowArrow(ars[1]), run_time=0.7)
        self.clear_all()

        # 117: pause: three citations
        card = pause([label("m7l2_pause_cit_1"), label("m7l2_pause_cit_2"), label("m7l2_pause_cit_3")]).move_to(UP * 0.5)
        q = txt(label("m7l2_pause_cit_q"), size=26, color=HILITE).move_to(DOWN * 2.4)
        with self.say("15.117") as (tr, t):
            self.play(FadeIn(card), FadeIn(q), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 118: we put these together in the course project
        pt = VGroup(chip(label("m7l2_k_enum"), color=GOOD, size=28), txt("+", size=36),
                    chip(label("m7l2_verification"), color=HILITE, size=28), Arrow(LEFT * 0.4, RIGHT * 0.4, color=WHITE),
                    chip(label("m7l2_course_project"), color=RLBLUE, size=28)).arrange(RIGHT, buff=0.35)
        with self.say("15.118") as (tr, t):
            self.play(FadeIn(pt, shift=UP * 0.2), run_time=0.7)
        self.clear_all()


SCENES = ["S15NotTruth"]
