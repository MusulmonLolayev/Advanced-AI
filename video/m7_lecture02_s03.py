"""Module 7, Lecture 2, section 3 (Part 0) — the search tool, declared. Lines 3.17-3.23.
Numbers: N["required"], N["call_problems"] (m7/capture_l02.py: the three calls the schema makes impossible)."""
from m7_lecture02_kit import *

def impossible():
    """(key in capture_l02.CALLS, the arguments as the model would write them, what is wrong with them)."""
    return [("no_query", fill(label("m7l2_scr_imp_no_query"), doc=FACT["doc"]), label("m7l2_no_query")),
            ("query_is_number", label("m7l2_scr_imp_query_number"), label("m7l2_query_number")),
            ("code_off_list", label("m7l2_scr_imp_code_off"), label("m7l2_code_off_list"))]


class S03Declared(Scene7):
    def construct(self):
        self.section_card(3)
        rows = search_schema(width=10.0, size=20)
        ix = rows.index
        rows.move_to(LEFT * 0.8 + DOWN * 0.1)
        panel = SurroundingRectangle(rows, buff=0.25, corner_radius=0.12, color=GREY_B, stroke_width=2)
        panel.set_fill(BLACK, opacity=0.8)
        intro = txt(label("tool_schema"), size=26, color=GREY_B).to_edge(UP, buff=SAFE + 0.3)
        rest = [i for i in range(len(rows)) if not any(ix[k].start <= i < ix[k].stop for k in ix)]
        # 17: name and description
        with self.say("3.17") as (tr, t):
            self.play(FadeIn(intro), FadeIn(panel), FadeIn(rows[ix["name"]]), run_time=0.6)
            self.cue(tr, t, {"uz": "Uning nomi", "en": "Its name is search"})
            self.play(Indicate(rows[ix["name"]], color=HILITE, scale_factor=1.03), run_time=0.6)
            self.cue(tr, t, {"uz": "Tavsifi", "en": "Its description"})
            self.play(FadeIn(rows[ix["desc"]]), run_time=0.7)
        # 18: the arguments
        with self.say("3.18") as (tr, t):
            self.play(FadeIn(rows[ix["desc"].stop:ix["query"].start]), run_time=0.5)
            self.cue(tr, t, {"uz": "Birinchisi —", "en": "The first is the query"})
            self.play(FadeIn(rows[ix["query"]]), run_time=0.6)
            self.play(Indicate(rows[ix["query"]], color=HILITE, scale_factor=1.02), run_time=0.6)
            self.cue(tr, t, {"uz": "Ikkinchisi —", "en": "The second is the document"})
            self.play(FadeIn(rows[ix["code"]]), run_time=0.6)
            self.cue(tr, t, {"uz": "Tavsifi: qidiruvni", "en": "Its description"})
            self.play(Indicate(rows[ix["code"].stop - 2:ix["code"].stop], color=HILITE, scale_factor=1.02), run_time=0.6)
        # 19: required: only the query
        req = chip(label("m7l2_required"), color=HILITE, size=20).move_to([6.0, rows[ix["query"]].get_center()[1], 0])
        opt = chip(label("m7l2_optional"), color=GREY_B, size=20).move_to([6.0, rows[ix["code"]].get_center()[1], 0])
        with self.say("3.19") as (tr, t):
            self.play(FadeIn(rows[ix["code"].stop:]), run_time=0.5)
            self.play(rows[ix["required"]].animate.set_color(HILITE), run_time=0.6)
            self.cue(tr, t, {"uz": "soʻrov majburiy", "en": "the query is required"})
            self.play(FadeIn(req), run_time=0.4)
            self.cue(tr, t, {"uz": "hujjat esa ixtiyoriy", "en": "the document is optional"})
            self.play(FadeIn(opt), run_time=0.4)
        self.clear_all()

        # 20: three calls now impossible (computed by the schema check in capture_l02.py)
        head = txt(label("m7l2_now_impossible"), size=32, weight=BOLD, color=RLRED).to_edge(UP, buff=SAFE + 0.4)
        lines = VGroup()
        for key, args, lab in impossible():
            assert N["call_problems"][key], key                           # each one is rejected by the schema
            lines.add(VGroup(cross(0.3), mono(args, size=24), txt(lab, size=24, color=GREY_A)
                             ).arrange(RIGHT, buff=0.4))
        fit(lines.arrange(DOWN, aligned_edge=LEFT, buff=0.6), 12.0).move_to(UP * 0.2)
        with self.say("3.20") as (tr, t):
            self.play(FadeIn(head), run_time=0.5)
            self.cue(tr, t, {"uz": "Soʻrovsiz murojaat", "en": "A call with no query"})
            self.play(FadeIn(lines[0], shift=RIGHT * 0.2), run_time=0.6)
            self.cue(tr, t, {"uz": "Soʻrov oʻrniga raqam", "en": "A number in place"})
            self.play(FadeIn(lines[1], shift=RIGHT * 0.2), run_time=0.6)
            self.cue(tr, t, {"uz": "Roʻyxatda mavjud", "en": "A document that is not"})
            self.play(FadeIn(lines[2], shift=RIGHT * 0.2), run_time=0.6)
            self.cue(tr, t, {"uz": "Hozircha bularni", "en": "For now only our code"})
            self.play(*[Indicate(x[0], color=RLRED, scale_factor=1.3) for x in lines], run_time=0.6)
        self.clear_all()

        # 21: the class agent had one code, so no document argument; the course project has several
        agent_ = VGroup(txt(label("m7l2_class_agent"), size=28, weight=BOLD), code([label("m7l2_scr_fn_query")], size=26, color=GOOD),
                        txt(label("m7l2_one_code"), size=24, color=GREY_B)).arrange(DOWN, buff=0.3)
        proj = VGroup(txt(label("m7l2_course_project"), size=28, weight=BOLD), code([label("m7l2_scr_fn_query_code")], size=26, color=GOOD),
                      txt(label("m7l2_several_docs"), size=24, color=GREY_B)).arrange(DOWN, buff=0.3)
        VGroup(agent_, proj).arrange(RIGHT, buff=1.8).move_to(UP * 0.3)
        with self.say("3.21") as (tr, t):
            self.cue(tr, t, {"uz": "bizning sinf agentimizda", "en": "our class agent"})
            self.play(FadeIn(agent_, shift=UP * 0.2), run_time=0.7)
            self.cue(tr, t, {"uz": "Kurs loyihasida", "en": "The course project"})
            self.play(FadeIn(proj, shift=UP * 0.2), run_time=0.7)
        self.clear_all()

        # 22: pause: add a chapter number
        card = pause([label("m7l2_pause_chapter"), label("m7l2_pause_chapter2")])
        with self.say("3.22") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 23: the document argument: a list beats a sentence
        code_line = rows[ix["code"]].copy().move_to(UP * 0.5)
        code_line.set_color(HILITE)
        with self.say("3.23") as (tr, t):
            self.play(FadeIn(code_line, shift=UP * 0.2), run_time=0.8)
            self.play(Indicate(code_line, color=HILITE, scale_factor=1.03), run_time=0.6)
        self.clear_all()


SCENES = ["S03Declared"]
