"""Module 7, Lecture 2 — the closing: lines 124-126 (the narration's "Closing" block, keys 16.124-16.126, since it
follows section 16) and the outro. Numbers: none. The closing card names Lecture 3, "Agent xotirasi"."""
from m7_lecture02_kit import *


class S17Closing(Scene7):
    def construct(self):
        # 124: the first half of the lecture
        routes = VGroup(*[chip(label(k), color=c, size=16, pad=0.12) for k, c in
                          (("m7l2_route_prompt", RLBLUE), ("m7l2_route_tuned", GOOD), ("m7l2_route_retriever", HILITE))]
                        ).arrange(RIGHT, buff=0.2)
        enum = fill(label("m7l2_scr_enum"), docs=", ".join(chr(34) + d + chr(34) for d in C.DOCS_SHOWN))
        rows = recap([(label("tool_schema"), mono(label("m7l2_scr_name_obj"), size=20, color=GOOD)),
                      (label("m7l2_k_enum"), mono(enum, size=20, color=GOOD)),
                      (label("m7l2_three_routes"), routes),
                      (label("m7l2_parallel"), mono(" ‖ ".join(f"{FETCH}[{a}]" for a in N["q2_fetched"]), size=20, color=GOOD))])
        cues = [{"uz": "Vosita sxemasi", "en": "A tool schema"}, {"uz": "ruxsat etilgan qiymatlar roʻyxati", "en": "a list of allowed values"},
                {"uz": "Model chaqirishni", "en": "A model learns to call"}, {"uz": "Agar chaqiruvlar", "en": "If calls do not depend"}]
        with self.say("16.124") as (tr, t):
            for r, c in zip(rows, cues):
                self.cue(tr, t, c)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
        self.clear_all()

        # 125: constrained decoding, the index, and the limit
        shape_truth = VGroup(mono('{ … }', size=20, color=GOOD), tick(0.18), mono(fill(label("m7l2_scr_q999"), missing=FACT["missing_enum"]), size=20, color=RLRED), cross(0.18)
                             ).arrange(RIGHT, buff=0.25)
        rows = recap([(label("constrained"), mono(C.LEGAL_NEXT.pattern, size=20, color=GOOD)),
                      (label("m7l2_automaton_index"), mono(label("m7l2_scr_automaton_row"), size=20, color=GOOD)),
                      (f"{label('m7l2_shape')} ≠ {label('m7l2_truth')}", shape_truth)], size=32)
        cues = [{"uz": "Cheklangan dekodlash", "en": "Constrained decoding"}, {"uz": "avtomat indeksi", "en": "an automaton index"},
                {"uz": "Lekin u haqiqatni emas", "en": "But it guarantees"}]
        with self.say("16.125") as (tr, t):
            for r, c in zip(rows, cues):
                self.cue(tr, t, c)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
        self.clear_all()

        # 126: next lecture: the trace stops fitting
        nxt = txt(label("m7l2_next"), size=44, weight=BOLD, color=RLBLUE)
        with self.say("16.126") as (tr, t):
            self.play(FadeIn(nxt), run_time=0.7)
        self.clear_all()
        self.play(FadeIn(brand_outro()), run_time=1.0)
        self.wait(1.5)


SCENES = ["S17Closing"]
