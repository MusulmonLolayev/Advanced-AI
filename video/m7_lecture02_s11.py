"""Module 7, Lecture 2, section 11 (Part 1) — three levels of enforcement. Lines 11.77-11.83.
The failure reply on screen is the class agent's real one (UNREADABLE, produced by agent.act / agent.run in the kit).
Line 80 (R3): the class agent with a constrained action has NO recording yet: drawn as a dashed hypothetical shape
with the "recording needed · R3" note. No numbers on this screen."""
import textwrap

from m7_lecture02_kit import *


def staircase(lit_upto):
    """Three steps rising to the right; steps up to index lit_upto are lit. Returns VGroup(steps) with .labels."""
    cols = [RLBLUE, GOOD, HILITE]
    names = [label("m7l2_level_ask"), label("m7l2_level_validate"), label("m7l2_level_constrain")]
    steps = VGroup()
    for i in range(3):
        r = Rectangle(width=2.2, height=0.9 + 0.9 * i, stroke_color=cols[i], stroke_width=3,
                      fill_color=cols[i], fill_opacity=0.15)
        t = txt(names[i], size=20, weight=BOLD)
        if t.width > 2.0:
            t.scale_to_fit_width(2.0)
        steps.add(VGroup(r, t.move_to(r.get_top() + DOWN * 0.3)))
    steps.arrange(RIGHT, buff=0, aligned_edge=DOWN)
    steps.move_to(LEFT * 3.3 + DOWN * 1.2)
    return steps


def light(steps, i):
    return [steps[i][0].animate.set_fill(opacity=0.7), steps[i][1].animate.set_color(WHITE)]


def wrapt(text_, size=22, color=WHITE, chars=36):
    """A text wrapped over lines of at most `chars` characters (the panel is narrow)."""
    lines = VGroup(*[txt(l, size=size, color=color) for l in textwrap.wrap(text_, chars)])
    return lines.arrange(DOWN, aligned_edge=LEFT, buff=0.1)


def stepbox(text_, color=GREY_B, width=4.8):
    return node(text_, color=color, width=width, height=0.62, size=20)


class S11Levels(Scene7):
    def construct(self):
        self.section_card(11)
        steps = staircase(0)
        panel_x = 3.9

        # 77: level 1, asking: write the schema into the prompt and hope
        prompt = code(label("m7l2_scr_prompt_code").split("\n"), size=22, color=GREY_A)
        silent = txt(label("m7l2_scr_prose_prefix"), size=22, color=RLRED)
        p1 = VGroup(prompt, silent).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        p1 = fit(p1, 5.8).move_to(RIGHT * panel_x + UP * 0.8)
        with self.say("11.77") as (tr, t):
            self.cue(tr, t, {"uz": "Birinchi daraja", "en": "The first level"})
            self.play(FadeIn(steps), *light(steps, 0), run_time=0.9)
            self.play(FadeIn(prompt), run_time=0.7)
            self.cue(tr, t, {"uz": "biroq xato jimgina", "en": "but the failure is silent"})
            self.play(FadeIn(silent), run_time=0.6)
        self.play(FadeOut(p1), run_time=0.4)

        # 78: level 2: validate and retry; the validation error comes back as an observation
        chain = VGroup(stepbox(label("m7l2_model_writes"), THINK), stepbox(label("m7l2_check_schema"), GOOD),
                       stepbox(label("m7l2_error_as_obs"), RLRED), stepbox(label("m7l2_model_corrects"), THINK)
                       ).arrange(DOWN, buff=0.4).move_to(RIGHT * panel_x + UP * 0.9)
        arrows = VGroup(*[Arrow(a.get_bottom(), b.get_top(), buff=0.05, color=WHITE, stroke_width=3, max_tip_length_to_length_ratio=0.5)
                          for a, b in zip(chain, chain[1:])])
        extra = chip(label("m7l2_extra_turn"), color=HILITE, size=22).next_to(chain, DOWN, buff=0.35)
        with self.say("11.78") as (tr, t):
            self.cue(tr, t, {"uz": "Ikkinchi daraja", "en": "The second level"})
            self.play(*light(steps, 1), FadeIn(chain[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "Chiqishni sxemaga", "en": "We check the output"})
            self.play(FadeIn(chain[1]), GrowArrow(arrows[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "Agar u tekshiruvdan", "en": "If it fails"})
            self.play(FadeIn(chain[2]), GrowArrow(arrows[1]), run_time=0.6)
            self.play(FadeIn(chain[3]), GrowArrow(arrows[2]), run_time=0.6)
            self.cue(tr, t, {"uz": "Bu usul xatodan", "en": "This recovers"})
            self.play(FadeIn(extra), run_time=0.5)
        self.play(FadeOut(chain), FadeOut(arrows), FadeOut(extra), run_time=0.4)

        # 79: the class agent is here: an unreadable line gets the real failure reply
        said = slip(label("m7l2_scr_prose_request"), size=20, width=5.2)
        obs = VGroup(txt(label("m7_observation"), size=22, weight=BOLD, color=GREY_B),
                     mono(short(UNREADABLE.splitlines()[0], 60), size=20, color=GREY_A, width=34)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        here = chip(label("m7l2_class_agent"), color=GOOD, size=20)
        src = mono(label("m7l2_scr_agent_py"), size=20, color=GREY_B)
        col = VGroup(here, src, said, Arrow(UP * 0.3, DOWN * 0.3, color=WHITE), obs).arrange(DOWN, buff=0.3)
        col = fit(col, 5.8).move_to(RIGHT * panel_x + UP * 0.6)
        with self.say("11.79") as (tr, t):
            self.cue(tr, t, {"uz": "Sinf agentimiz hozir", "en": "Our class agent is at exactly"})
            self.play(FadeIn(here), Indicate(steps[1][0], color=GOOD, scale_factor=1.04), run_time=0.8)
            self.cue(tr, t, {"uz": "oʻqib boʻlmaydigan satr", "en": "an unreadable line"})
            self.play(FadeIn(src), FadeIn(said), run_time=0.6)
            self.play(FadeIn(col[3]), FadeIn(obs), run_time=0.7)
        self.play(FadeOut(col), run_time=0.4)

        # 80: level 3: constrain; R3 has no recording: a hypothetical shape
        act_ = code([fill(label("m7l2_scr_action_obj"), fetch=FETCH, id=FACT["week"])], size=20, color=GOOD)
        hyp = hypo(VGroup(txt(label("m7_action"), size=22, weight=BOLD, color=GOOD), act_).arrange(DOWN, buff=0.25))
        no_u = VGroup(mono(short(UNREADABLE.splitlines()[0], 40), size=20, color=GREY_A), cross(0.22)).arrange(RIGHT, buff=0.3)
        no_r = VGroup(chip(label("m7l2_lever_retry"), color=GREY_B, size=22), cross(0.22)).arrange(RIGHT, buff=0.3)
        p3 = VGroup(hyp, no_u, no_r).arrange(DOWN, buff=0.4)
        p3 = fit(p3, 5.8).move_to(RIGHT * panel_x + UP * 0.6)
        note = rec_note(3)
        with self.say("11.80") as (tr, t):
            self.cue(tr, t, {"uz": "Uchinchi daraja", "en": "The third level"})
            self.play(*light(steps, 2), run_time=0.6)
            self.cue(tr, t, {"uz": "Tiklanishni talab qiladigan", "en": "There is no failure"})
            self.play(FadeIn(p3), FadeIn(note), run_time=0.9)
        self.play(FadeOut(p3), FadeOut(note), run_time=0.4)

        # 81: they work together; no decoder knows whether Art. 182 exists
        shape = VGroup(chip(label("m7l2_constrain_shape"), color=GOOD, size=22), tick(0.2)).arrange(RIGHT, buff=0.3)
        mean = VGroup(chip(label("m7l2_validate_meaning"), color=HILITE, size=22), mono(fill(label("m7l2_scr_fetch_call"), fetch=FETCH, id=FACT["week"]), size=18, color=GREY_A)
                      ).arrange(RIGHT, buff=0.3)
        dec = VGroup(chip(label("decoder"), color=GREY_B, size=22), cross(0.22)).arrange(RIGHT, buff=0.3)
        ours = VGroup(chip(label("m7_our_code"), color=GOOD, size=22), tick(0.22)).arrange(RIGHT, buff=0.3)
        p4 = VGroup(shape, mean, dec, ours).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        p4 = fit(p4, 5.8).move_to(RIGHT * panel_x + UP * 0.8)
        with self.say("11.81") as (tr, t):
            self.cue(tr, t, {"uz": "Bu darajalar bir-biri", "en": "These levels do not compete"})
            self.play(FadeIn(shape), FadeIn(mean), run_time=0.8)
            self.cue(tr, t, {"uz": "Yuz sakson ikkinchi modda", "en": "No decoder knows"})
            self.play(FadeIn(dec), run_time=0.5)
            self.play(FadeIn(ours), run_time=0.5)
        self.clear_all()

        # 82: pause
        card = pause([label("m7l2_pause_shape_or_number")]).move_to(UP * 1.0)
        two = VGroup(chip(label("m7l2_format_error"), color=RLBLUE, size=22), chip(label("m7l2_missing_article"), color=RLORANGE, size=22)
                     ).arrange(RIGHT, buff=0.8).move_to(DOWN * 1.9)
        with self.say("11.82") as (tr, t):
            self.play(FadeIn(card), FadeIn(two), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 83: next: how constraining works
        q = VGroup(txt(label("m7l2_level_constrain"), size=40, weight=BOLD, color=HILITE),
                   txt("?", size=56, weight=BOLD, color=HILITE)).arrange(RIGHT, buff=0.3)
        with self.say("11.83") as (tr, t):
            self.play(FadeIn(q), run_time=0.7)
        self.clear_all()


SCENES = ["S11Levels"]
