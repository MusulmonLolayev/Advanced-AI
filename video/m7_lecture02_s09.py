"""Module 7, Lecture 2, section 9 (Part 0) — the schema is part of the cache prefix. Lines 9.63-9.69.
Numbers (from Lecture 1, reused): N["fixed_part"] = 1200 tokens, N["cache_ratio"] = 5.5 (m7/raw/l01_numbers.json via
capture_l02.py; tested in test_l02.py)."""
from m7_lecture02_kit import *


def prompt_bar(steps, schema_color=RLBLUE, cached=False, width=10.0):
    """The prompt as Lecture 1 drew it: the fixed block (schemas inside), then one block per step."""
    fixed = Rectangle(width=2.6, height=0.8, stroke_width=0, fill_color=schema_color, fill_opacity=0.9)
    inner = Rectangle(width=1.2, height=0.5, stroke_width=2, stroke_color=WHITE, fill_opacity=0).move_to(fixed.get_left() + RIGHT * 0.8)
    blocks = [Rectangle(width=1.1, height=0.8, stroke_width=0, fill_color=GREY_D if not cached else GREY_B, fill_opacity=0.9)
              for _ in range(steps)]
    bar = VGroup(fixed, *blocks).arrange(RIGHT, buff=0.06)
    inner.move_to(fixed.get_left() + RIGHT * 0.8)
    return VGroup(bar, inner), fixed, inner, blocks


ENUM_SHOWN = fill(label("m7l2_scr_enum"), docs=", ".join(chr(34) + d + chr(34) for d in C.DOCS_SHOWN))


class S09Cache(Scene7):
    def construct(self):
        self.section_card(9)
        # 63: the schemas sit at the very front, inside the fixed part (1,200 tokens in our count)
        grp, fixed, inner, blocks = prompt_bar(5)
        grp.move_to(UP * 0.8)
        tags = VGroup(txt(label("m7_fixed_part"), size=22, color=RLBLUE).next_to(fixed, UP, buff=0.35),
                      txt(label("m7_each_step"), size=22, color=GREY_B).next_to(blocks[2], UP, buff=0.35))
        schema_tag = txt(label("tool_schema"), size=20, color=WHITE).next_to(inner, DOWN, buff=0.45).align_to(fixed, LEFT)
        tok = tagged(N["fixed_part"], label("tokens"), size=30, value_color=HILITE, value_weight=BOLD).move_to(DOWN * 1.6)
        with self.say("9.63") as (tr, t):
            self.cue(tr, t, {"uz": "eng boshida turadi", "en": "at the very front"})
            self.play(FadeIn(fixed), FadeIn(inner), FadeIn(tags[0]), FadeIn(schema_tag), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(b) for b in blocks], lag_ratio=0.15), FadeIn(tags[1]), run_time=0.8)
            self.cue(tr, t, {"uz": "bu qism bir ming", "en": "that part is twelve hundred"})
            self.play(FadeIn(tok), run_time=0.5)
            self.cue(tr, t, {"uz": "har bir navbatda qaytadan", "en": "paid again on every turn"})
            self.play(Indicate(fixed, color=HILITE, scale_factor=1.04), *[Indicate(b, color=GREY_A) for b in blocks], run_time=0.8)
        self.clear_all()

        # 64: every extra schema line is paid many times
        lines = VGroup(*[mono("…………………………", size=20, color=GREY_B) for _ in range(3)]).arrange(DOWN, buff=0.15)
        extra = mono(label("m7l2_scr_extra_line"), size=20, color=RLRED)
        block = VGroup(lines, extra).arrange(DOWN, buff=0.15)
        panel = SurroundingRectangle(block, buff=0.3, color=RLBLUE, corner_radius=0.1)
        copies = VGroup(*[VGroup(panel.copy(), block.copy()).scale(0.5) for _ in range(5)]).arrange(RIGHT, buff=0.25)
        schema = VGroup(panel, block).move_to(LEFT * 5.0 + UP * 0.3)
        copies.next_to(schema, RIGHT, buff=0.8).shift(RIGHT * 0.0)
        short_ = txt(label("m7l2_short_exact"), size=26, color=GOOD).move_to(DOWN * 2.0)
        with self.say("9.64") as (tr, t):
            self.cue(tr, t, {"uz": "har bir ortiqcha satr", "en": "every extra line"})
            self.play(FadeIn(schema), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(c) for c in copies], lag_ratio=0.2), run_time=1.2)
            self.cue(tr, t, {"uz": "Shuning uchun tavsiflarni", "en": "That is why we write"})
            self.play(FadeIn(short_), run_time=0.5)
        self.clear_all()

        # 65: change the schema and the cache is gone from that point (the cached run was 5.5 times cheaper)
        grp, fixed, inner, blocks = prompt_bar(5, cached=True)
        grp.move_to(UP * 1.0)
        kesh = txt(label("m7_cache"), size=22, color=GREY_B).next_to(grp, UP, buff=0.4)
        lost = txt(label("m7_cache_lost"), size=22, color=RLRED).next_to(grp, DOWN, buff=0.5)
        ratio = VGroup(MathTex(rf"{N['cache_ratio']}\times", font_size=48, color=HILITE),
                       txt(label("m7_cheaper"), size=26, color=GREY_A)).arrange(RIGHT, buff=0.3).move_to(DOWN * 1.9)
        with self.say("9.65") as (tr, t):
            self.cue(tr, t, {"uz": "sxemalar keshlanadigan", "en": "the schemas are the start"})
            self.play(FadeIn(grp), FadeIn(kesh), run_time=0.7)
            self.cue(tr, t, {"uz": "Agar vositalar tartibini", "en": "If we reorder the tools"})
            self.play(Indicate(inner, color=RLRED, scale_factor=1.15), run_time=0.7)
            self.play(fixed.animate.set_fill(WHITE, opacity=0.9), *[b.animate.set_fill(WHITE, opacity=0.9) for b in blocks],
                      FadeIn(lost), run_time=1.2)
            self.cue(tr, t, {"uz": "Birinchi maʼruzada keshli", "en": "In the first lecture the cached run"})
            self.play(FadeIn(ratio), run_time=0.6)
        self.clear_all()

        # 66: Sprint 1: freeze the schemas before the first evaluation run
        freeze = VGroup(txt(label("sprint_1"), size=28, weight=BOLD, color=HILITE),
                        txt(label("m7l2_freeze"), size=30)).arrange(DOWN, buff=0.4)
        halves = VGroup(chip(label("m7l2_first_half"), color=GOOD, size=22), txt("≠", size=36, color=RLRED),
                        chip(label("m7l2_second_half"), color=RLBLUE, size=22)).arrange(RIGHT, buff=0.4).move_to(DOWN * 1.8)
        with self.say("9.66") as (tr, t):
            self.cue(tr, t, {"uz": "Kurs loyihasining birinchi bosqichida", "en": "In the first sprint"})
            self.play(FadeIn(freeze, shift=UP * 0.2), run_time=0.7)
            self.cue(tr, t, {"uz": "Agar ularni yurish", "en": "If we change them"})
            self.play(FadeIn(halves), run_time=0.7)
        self.clear_all()

        # 67: pause
        card = pause([label("m7l2_pause_new_tool")])
        with self.say("9.67") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 68: summary of part 0
        routes = VGroup(*[chip(label(k), color=c, size=16, pad=0.12) for k, c in
                          (("m7l2_route_prompt", RLBLUE), ("m7l2_route_tuned", GOOD), ("m7l2_route_retriever", HILITE))]
                        ).arrange(RIGHT, buff=0.2)
        rows = recap([(label("tool_schema"), mono(label("m7l2_scr_name_obj"), size=20, color=GOOD)),
                      (label("m7l2_k_enum"), mono(ENUM_SHOWN, size=20, color=GOOD)),
                      (label("m7l2_three_routes"), routes),
                      (label("m7l2_parallel"), mono(" ‖ ".join(fill(label("m7l2_scr_fetch_call"), fetch=FETCH, id=a) for a in N["q2_fetched"]), size=20, color=GOOD)),
                      (label("m7l2_a_value"), mono(fill(label("m7l2_scr_article_obj"), id=FACT["week"]), size=20, color=GOOD))], size=32)
        cues = [{"uz": "Sxema matndagi soʻrovni", "en": "A schema turns"}, {"uz": "ruxsat etilgan qiymatlar roʻyxati esa taxminni", "en": "a list of allowed values"},
                {"uz": "Model chaqirishni uch", "en": "a model learns to call in three"}, {"uz": "parallel chaqiruvlar", "en": "parallel calls save"},
                {"uz": "natija esa qiymat", "en": "the result comes back"}]
        with self.say("9.68") as (tr, t):
            for r, c in zip(rows, cues):
                self.cue(tr, t, c)
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
        self.clear_all()

        # 69: but everything still depends on the model writing correctly; part 1 removes the dependence
        dep = VGroup(node(label("model"), color=THINK, width=2.4), Arrow(LEFT * 0.5, RIGHT * 0.5, color=WHITE),
                     code([label("m7l2_scr_query_obj")], size=26, color=GOOD)[0]).arrange(RIGHT, buff=0.4).move_to(UP * 0.8)
        q = txt("?", size=64, weight=BOLD, color=RLRED).next_to(dep, DOWN, buff=0.5)
        nxt = chip(label("m7l2_part_1"), color=GOOD, size=26).move_to(DOWN * 1.8)
        with self.say("9.69") as (tr, t):
            self.cue(tr, t, {"uz": "Lekin hamma narsa hali", "en": "But everything still depends"})
            self.play(FadeIn(dep), FadeIn(q), run_time=0.8)
            self.cue(tr, t, {"uz": "Birinchi qismda", "en": "In part one"})
            self.play(FadeIn(nxt, shift=UP * 0.2), run_time=0.6)
        self.clear_all()


SCENES = ["S09Cache"]
