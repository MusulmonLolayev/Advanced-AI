"""Module 7, Lecture 2, section 16 (Part 1) — structured citations are Sprint 1. Lines 16.119-16.123.
Numbers: N["enum_ids"] (count 581, first ids, last id) and N["magesh_year"] = 2024 (capture_l02.py, tested in
test_l02.py: Citations, Automaton). No Magesh percentages are shown: the narration does not say them.
Line 121 (R4): the class agent's final answer as a structured citation object has NO recording yet: a dashed hypothetical
shape with the "recording needed · R4" note, never presented as a real run."""
from m7_lecture02_kit import *


def enum_text():
    e = N["enum_ids"]
    return ", ".join(f'"{i}"' for i in e["first"]) + f', …, "{e["last"]}"'


class S16Citations(Scene7):
    def construct(self):
        self.section_card(16)
        # 119: Sprint 1: every claim carries a machine-checkable citation; a schema, not an instruction in the prompt
        head = txt(label("sprint_1"), size=34, weight=BOLD, color=HILITE).move_to(UP * 2.4)
        head = fit(head, 12.0)
        old = VGroup(slip(label("m7l2_request"), color=RLRED, size=26, width=3.4), cross(0.25)).arrange(RIGHT, buff=0.3)
        new = VGroup(code([label("m7l2_scr_claim_shape")], size=20, color=GOOD)[0],
                     txt(label("m7l2_rule"), size=24, color=GOOD, weight=BOLD)).arrange(DOWN, buff=0.3)
        row = VGroup(old, new).arrange(RIGHT, buff=1.0).move_to(DOWN * 0.8)
        row = fit(row, 12.4)
        with self.say("16.119") as (tr, t):
            self.cue(tr, t, {"uz": "Kurs loyihasida birinchi", "en": "The first deliverable"})
            self.play(FadeIn(head), FadeIn(new), run_time=0.8)
            self.cue(tr, t, {"uz": "Bu promptdagi", "en": "That is a schema"})
            self.play(FadeIn(old), run_time=0.6)
            self.play(Indicate(new, color=GOOD, scale_factor=1.03), run_time=0.6)
        self.clear_all()

        # 120: the citation object: claim a string, quote a string, article_id one of all the corpus identifiers
        e = N["enum_ids"]
        rows = code(fill(label("m7l2_scr_citation_block"), ids=enum_text()).split("\n"),
                    size=26, color=WHITE, width=11.0)
        panel = code_frame(rows).move_to(UP * 0.5)
        note = tagged(e["count"], label("m7l2_articles_in_code"), after=False, size=24, value_color=HILITE, value_weight=BOLD).move_to(DOWN * 2.3)
        with self.say("16.120") as (tr, t):
            self.cue(tr, t, {"uz": "Havola obyektini cheklaymiz", "en": "We constrain the citation object"})
            self.play(FadeIn(panel[0]), FadeIn(rows[0]), FadeIn(rows[4]), run_time=0.7)
            self.cue(tr, t, {"uz": "daʼvo — matn", "en": "the claim is text"})
            self.play(FadeIn(rows[1]), lit_line(rows, 1), run_time=0.6)
            self.play(FadeIn(rows[2]), lit_line(rows, 2), run_time=0.6)
            self.cue(tr, t, {"uz": "modda raqami", "en": "the provision number"})
            self.play(FadeIn(rows[3]), lit_line(rows, 3, GOOD), FadeIn(note), run_time=0.8)
        self.clear_all()

        # 121: measurement becomes guarantee; R4 has no recording: a hypothetical final answer object
        obj = code([fill(label("m7l2_scr_claim_obj"), id=FACT["week"])], size=22, color=GOOD)
        hyp = hypo(VGroup(txt(label("m7_final"), size=22, weight=BOLD, color=HILITE), obj).arrange(DOWN, buff=0.25))
        hyp.move_to(UP * 1.8)
        note = rec_note(4)
        meas = chip(label("m7l2_measurement"), color=GREY_B, size=26)
        guar = chip(label("m7l2_guarantee"), color=GOOD, size=22)
        flow = VGroup(meas, Arrow(LEFT * 0.4, RIGHT * 0.4, color=WHITE), guar).arrange(RIGHT, buff=0.3).move_to(DOWN * 0.7)
        flow = fit(flow, 12.4)
        bud = chip(label("m7l2_verification"), color=HILITE, size=26).move_to(DOWN * 2.2)
        with self.say("16.121") as (tr, t):
            self.cue(tr, t, {"uz": "Shunda «u mavjud", "en": "Then \"did it cite"})
            self.play(FadeIn(hyp), FadeIn(note), FadeIn(meas), run_time=0.8)
            self.cue(tr, t, {"uz": "oʻlchov boʻlishdan toʻxtab", "en": "stops being a measurement"})
            self.play(FadeIn(flow[1]), FadeIn(guar), run_time=0.7)
            self.cue(tr, t, {"uz": "Baholash byudjetimiz", "en": "And our evaluation budget"})
            self.play(FadeIn(bud), run_time=0.6)
        self.clear_all()

        # 122: Magesh et al., 2024: shape is the cheap half, support the expensive half
        who = VGroup(txt(label("m7l2_scr_magesh"), size=28, weight=BOLD, color=HILITE), MathTex(f"{N['magesh_year']}", font_size=36)
                     ).arrange(RIGHT, buff=0.4).move_to(UP * 2.6)
        ev = chip(label("retriever"), color=RLRED, size=26).next_to(who, DOWN, buff=0.5)
        cheap = VGroup(Rectangle(width=5.6, height=1.6, stroke_color=GOOD, stroke_width=3, fill_color=GOOD, fill_opacity=0.25),
                       txt(label("m7l2_cheap_half"), size=22))
        cheap[1].move_to(cheap[0]).scale_to_fit_width(min(cheap[1].width, 5.0))
        exp = VGroup(Rectangle(width=5.6, height=1.6, stroke_color=RLRED, stroke_width=3, fill_color=RLRED, fill_opacity=0.25),
                     txt(label("m7l2_expensive_half"), size=22))
        exp[1].move_to(exp[0]).scale_to_fit_width(min(exp[1].width, 5.0))
        halves = VGroup(cheap, exp).arrange(RIGHT, buff=0, aligned_edge=UP).move_to(DOWN * 1.0)
        with self.say("16.122") as (tr, t):
            self.cue(tr, t, {"uz": "Ikki ming yigirma", "en": "In twenty twenty-four"})
            self.play(FadeIn(who), run_time=0.6)
            self.cue(tr, t, {"uz": "tijoriy huquqiy vositalar", "en": "commercial legal tools"})
            self.play(FadeIn(ev), run_time=0.6)
            self.cue(tr, t, {"uz": "Shakl — bu muammoning", "en": "Shape is the cheap half"})
            self.play(FadeIn(cheap), run_time=0.6)
            self.cue(tr, t, {"uz": "Qoʻllab-quvvatlash", "en": "Support is the expensive"})
            self.play(FadeIn(exp), run_time=0.6)
        self.clear_all()

        # 123: pause: which field do we constrain, which do we verify
        card = pause([label("m7l2_pause_fields")]).move_to(UP * 1.1)
        fields = VGroup(*[mono(f, size=26) for f in (label("m7l2_scr_f_claim"), label("m7l2_scr_f_quote"), label("m7l2_scr_f_article_id"))]).arrange(RIGHT, buff=1.0)
        fields = VGroup(*[VGroup(SurroundingRectangle(f, buff=0.2, corner_radius=0.1, color=RLBLUE, stroke_width=3), f) for f in fields]
                        ).arrange(RIGHT, buff=0.7).move_to(DOWN * 1.8)
        with self.say("16.123") as (tr, t):
            self.play(FadeIn(card), FadeIn(fields), run_time=0.6)
        self.hands_on()
        self.clear_all()


SCENES = ["S16Citations"]
