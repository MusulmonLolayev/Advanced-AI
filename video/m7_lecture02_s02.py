"""Module 7, Lecture 2, section 2 (Part 0) — tool schema, JSON Schema, OpenAPI. Lines 2.11-2.16.
No numbers shown; the three tool schemas out of one OpenAPI document are the slide's idea (search, fetch, answer)."""
from m7_lecture02_kit import *


class S02Schema(Scene7):
    def construct(self):
        self.section_card(2)
        # 11: the tool schema: name, purpose, shape of the arguments
        schema = code(fill(label("m7l2_scr_schema_card"), desc=short(label("m7l2_scr_desc_search"), 40)).split("\n"), size=22)
        panel = code_frame(schema).move_to(UP * 0.3)
        tags = VGroup(*[chip(w, color=c, size=20) for w, c in
                        ((label("m7l2_tag_name"), RLBLUE), (label("m7l2_tag_purpose"), GOOD),
                         (label("m7l2_tag_shape"), HILITE))])
        tags.arrange(RIGHT, buff=0.4).move_to(DOWN * 1.8)
        head = txt(label("tool_schema"), size=34, weight=BOLD, color=HILITE).to_edge(UP, buff=SAFE + 0.3)
        with self.say("2.11") as (tr, t):
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(panel), run_time=0.6)
            self.cue(tr, t, {"uz": "vositaning nomi", "en": "its name"})
            self.play(FadeIn(tags[0]), Indicate(schema[0], color=RLBLUE), run_time=0.7)
            self.cue(tr, t, {"uz": "vazifasi", "en": "what it is for"})
            self.play(FadeIn(tags[1]), Indicate(schema[1], color=GOOD), run_time=0.7)
            self.cue(tr, t, {"uz": "argumentlarining tuzilishini", "en": "the shape of its arguments"})
            self.play(FadeIn(tags[2]), Indicate(schema[2], color=HILITE), run_time=0.7)
            self.cue(tr, t, {"uz": "Bizning qidiruv vositamiz", "en": "For our search tool"})
            self.play(Indicate(schema[2], color=HILITE, scale_factor=1.03), run_time=0.7)
        self.clear_all()

        # 12: JSON Schema: four keys light up one by one
        keys = VGroup(*[code([k], size=34, color=GREY_B)[0] for k in
                        (label("m7l2_scr_key_type"), label("m7l2_scr_key_required"), label("m7l2_scr_key_enum"), label("m7l2_scr_key_description"))])
        keys.arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        meaning = VGroup(*[txt(w, size=28, color=GREY_A) for w in
                           (label("m7l2_k_type"), label("m7l2_k_required"), label("m7l2_k_enum"),
                            label("m7l2_k_description"))])
        for m, k in zip(meaning, keys):
            m.next_to(k, RIGHT, buff=0.8).align_to(m, LEFT)
        meaning.arrange(DOWN, aligned_edge=LEFT, buff=0.45).next_to(keys, RIGHT, buff=0.8)
        table = fit(VGroup(keys, meaning), 11.5).move_to(DOWN * 0.1)
        sname = txt(label("m7l2_json_schema"), size=34, weight=BOLD, color=HILITE).to_edge(UP, buff=SAFE + 0.3)
        eq = VGroup(txt(label("tool_schema"), size=26), txt("=", size=30), mono(label("m7l2_scr_key_name"), size=24, color=GOOD),
                    txt("+", size=30), txt(label("m7l2_json_schema"), size=26)).arrange(RIGHT, buff=0.25).to_edge(DOWN, buff=SAFE + 0.9)
        with self.say("2.12") as (tr, t):
            self.play(FadeIn(sname), run_time=0.5)
            self.cue(tr, t, {"uz": "elementlardan iborat: turi", "en": "type, required"})
            for k, m in zip(keys, meaning):
                self.play(FadeIn(k), k.animate.set_color(HILITE), FadeIn(m, shift=RIGHT * 0.2), run_time=0.6)
            self.cue(tr, t, {"uz": "Asbob sxemasi", "en": "A tool schema is"})
            self.play(FadeIn(eq), run_time=0.7)
        self.clear_all()

        # 13: OpenAPI: one document on the left, three tool schemas fall out
        doc = code(fill(label("m7l2_scr_openapi_doc"), fetch=FETCH).split("\n"), size=22)
        docp = code_frame(doc).move_to(LEFT * 3.4 + UP * 0.2)
        oname = txt(label("m7l2_scr_openapi"), size=34, weight=BOLD, color=HILITE).next_to(docp, UP, buff=0.3)
        outs = VGroup(*[node(n, color=GOOD, width=3.0, height=0.8, size=22) for n in (label("m7l2_scr_search"), FETCH, label("m7l2_scr_answer"))])
        outs.arrange(DOWN, buff=0.4).move_to(RIGHT * 3.8 + UP * 0.2)
        arrows = VGroup(*[Arrow(docp.get_right(), o.get_left(), buff=0.1, color=WHITE) for o in outs])
        with self.say("2.13") as (tr, t):
            self.cue(tr, t, {"uz": "Uchinchisi", "en": "The third is OpenAPI"})
            self.play(FadeIn(oname), FadeIn(docp), run_time=0.7)
            self.cue(tr, t, {"uz": "butun bir xizmatni", "en": "a whole service"})
            self.play(Indicate(docp, color=HILITE, scale_factor=1.03), run_time=0.7)
            self.cue(tr, t, {"uz": "bitta OpenAPI hujjati", "en": "one OpenAPI document"})
            self.play(LaggedStart(*[AnimationGroup(GrowArrow(a), FadeIn(o)) for a, o in zip(arrows, outs)], lag_ratio=0.3),
                      run_time=1.6)
            self.play(Indicate(outs, color=HILITE, scale_factor=1.04), run_time=0.6)
        self.clear_all()

        # 14: when to use which
        own = VGroup(txt(label("m7l2_we_write"), size=28), txt(label("m7l2_json_schema"), size=34, weight=BOLD, color=GOOD)
                     ).arrange(DOWN, buff=0.3)
        other = VGroup(txt(label("m7l2_someone_wrote"), size=28), txt(label("m7l2_scr_openapi"), size=34, weight=BOLD, color=HILITE)
                       ).arrange(DOWN, buff=0.3)
        fit(VGroup(own, other).arrange(RIGHT, buff=1.0), 12.0).move_to(UP * 0.3)
        with self.say("2.14") as (tr, t):
            self.cue(tr, t, {"uz": "hammasini oʻzimiz yozsak", "en": "when we write everything"})
            self.play(FadeIn(own, shift=UP * 0.2), run_time=0.6)
            self.cue(tr, t, {"uz": "Agar xizmatni boshqa", "en": "When somebody else"})
            self.play(FadeIn(other, shift=UP * 0.2), run_time=0.6)
        self.clear_all()

        # 15: pause: which key says "a call without this argument makes no sense"?
        card = pause([label("m7l2_pause_which_key")])
        with self.say("2.15") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 16: next: the keys in one real tool
        nxt = code([label("m7l2_scr_q_search")], size=44, color=GOOD)
        with self.say("2.16") as (tr, t):
            self.play(FadeIn(nxt), run_time=0.7)
        self.clear_all()


SCENES = ["S02Schema"]
