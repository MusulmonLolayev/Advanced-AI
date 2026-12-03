"""Module 7, Lecture 2, section 1 (Part 0) — why the model needs a schema: a request is prose, prose must be parsed.
Lines 1.2-1.10. Numbers: none shown. Runs: line 7 is a beat that needs recording R1 (a hypothetical call shape, labelled)."""
from m7_lecture02_kit import *


class S01Why(Scene7):
    def construct(self):
        self.section_card(1)
        # 2: the loop of Lecture 1: the model only writes a request
        loop = loop_diagram(0.85).move_to(DOWN * 0.5)
        th, ac, ob, an, a1, a2, a3, a4 = loop
        mine = chip(label("m7_our_code"), color=GOOD, size=20).next_to(a2, UP, buff=0.2)
        req = slip(label("m7_request"), width=2.0, size=22).next_to(ac, DOWN, buff=1.0)
        with self.say("1.2") as (tr, t):
            self.cue(tr, t, {"uz": "model fikr yozadi", "en": "the model writes a thought"})
            self.play(FadeIn(th), run_time=0.5)
            self.cue(tr, t, {"uz": "harakat tanlaydi", "en": "picks an action"})
            self.play(GrowArrow(a1), FadeIn(ac), run_time=0.5)
            self.cue(tr, t, {"uz": "bizning kodimiz uni bajaradi", "en": "our code carries it out"})
            self.play(GrowArrow(a2), FadeIn(mine), run_time=0.5)
            self.cue(tr, t, {"uz": "natijani kuzatuv", "en": "hands the result back"})
            self.play(FadeIn(ob), Create(a3), run_time=0.7)
            self.cue(tr, t, {"uz": "Model hech narsani", "en": "The model executes nothing"})
            self.play(FadeIn(req, shift=DOWN * 0.2), Indicate(ac, color=HILITE, scale_factor=1.06), run_time=0.8)
        self.clear_all()

        # 3: the request is text, and text is read by a regular expression
        act_line = mono(fill(label("m7l2_scr_act_fetch"), fetch=FETCH, id=FACT["week"]), size=34, color=GOOD).move_to(UP * 1.9)
        regex = mono(ACTION_PATTERN, size=28, color=HILITE).move_to(UP * 0.1)
        scan = txt(label("m7l2_regex"), size=26, color=GREY_B).next_to(regex, UP, buff=0.3)
        near = mono(fill(label("m7l2_scr_act_fetch_off"), fetch=FETCH, id=FACT["week"]), size=30, color=GREY_A)      # one character off
        fine = VGroup(act_line.copy().scale(0.8), tick(0.22)).arrange(RIGHT, buff=0.3).move_to(DOWN * 1.0)
        miss = VGroup(near, cross(0.22)).arrange(RIGHT, buff=0.3).move_to(DOWN * 2.2)
        with self.say("1.3") as (tr, t):
            self.cue(tr, t, {"uz": "Soʻrov esa oddiy matn", "en": "But a request is plain text"})
            self.play(FadeIn(act_line, shift=DOWN * 0.2), run_time=0.7)
            self.cue(tr, t, {"uz": "kodimiz uni regulyar", "en": "our code found it"})
            self.play(FadeIn(scan), FadeIn(regex), run_time=0.7)
            self.play(Indicate(act_line, color=HILITE, scale_factor=1.04), run_time=0.7)
            self.cue(tr, t, {"uz": "lekin faqat model", "en": "but only if the model"})
            self.play(FadeIn(fine), FadeIn(miss, shift=UP * 0.2), run_time=0.7)
        self.clear_all()

        # 4: the two ways the rule broke in Lecture 1 (the code's own replies)
        bad1 = mono(fill(label("m7l2_scr_reply_40h"), hours=FACT["week_hours"]), size=22, color=GREY_A)
        rep1 = mono(UNREADABLE, size=18, color=RLRED, width=58)
        bad2 = mono(label("m7l2_scr_act_calc"), size=22, color=GREY_A)
        rep2 = mono(UNKNOWN, size=18, color=RLRED, width=58)
        row1 = VGroup(bad1, Arrow(LEFT * 0.4, RIGHT * 0.4, color=WHITE), rep1).arrange(RIGHT, buff=0.3)
        row2 = VGroup(bad2, Arrow(LEFT * 0.4, RIGHT * 0.4, color=WHITE), rep2).arrange(RIGHT, buff=0.3)
        rows = VGroup(row1, row2).arrange(DOWN, buff=0.9).move_to(UP * 0.4)
        with self.say("1.4") as (tr, t):
            self.cue(tr, t, {"uz": "Model satrni oʻqib boʻlmaydigan", "en": "If the model writes a line we cannot read"})
            self.play(FadeIn(row1, shift=RIGHT * 0.2), run_time=0.8)
            self.cue(tr, t, {"uz": "Nomaʼlum harakat yozsa", "en": "If it writes an unknown action"})
            self.play(FadeIn(row2, shift=RIGHT * 0.2), run_time=0.8)
            self.cue(tr, t, {"uz": "Xato qayta ishlandi", "en": "The error was handled"})
            self.play(Indicate(rep1, color=RLRED, scale_factor=1.03), Indicate(rep2, color=RLRED, scale_factor=1.03),
                      run_time=0.8)
        self.clear_all()

        # 5: without a schema the code has to guess
        prose = slip(label("m7l2_scr_prose_request"), width=6.2, size=24).move_to(LEFT * 3.3 + UP * 0.4)
        box_ = node(label("m7_our_code"), color=GOOD, width=2.6).move_to(RIGHT * 4.0 + UP * 0.4)
        arr = Arrow(prose.get_right(), box_.get_left(), buff=0.1, color=WHITE)
        q1 = txt(f"? {label('m7l2_which_function')}", size=26, color=RLRED).next_to(box_, DOWN, buff=0.5).align_to(box_, RIGHT)
        q2 = txt(f"? {label('m7l2_which_argument')}", size=26, color=RLRED).next_to(q1, DOWN, buff=0.3).align_to(q1, RIGHT)
        with self.say("1.5") as (tr, t):
            self.cue(tr, t, {"uz": "Model «ish vaqti haqidagi", "en": "The model writes"})
            self.play(FadeIn(prose, shift=RIGHT * 0.2), run_time=0.7)
            self.play(GrowArrow(arr), FadeIn(box_), run_time=0.6)
            self.cue(tr, t, {"uz": "qaysi funksiya bu", "en": "which function"})
            self.play(FadeIn(q1, shift=UP * 0.1), run_time=0.5)
            self.cue(tr, t, {"uz": "Qanday argument bilan", "en": "With what argument"})
            self.play(FadeIn(q2, shift=UP * 0.1), run_time=0.5)
            self.cue(tr, t, {"uz": "Taxmin qilishga", "en": "It has to guess"})
            self.play(Indicate(box_, color=RLRED, scale_factor=1.06), run_time=0.7)
        self.clear_all()

        # 6: with a schema: a name and typed arguments, and the code dispatches on the name
        first_query = re.search(r"\[(.*)\]", turns("q1_week")[0][1])[1]          # the query the recorded run wrote
        call = mono(fill(label("m7l2_scr_call_search"), query=first_query, doc=FACT["doc"]), size=24, color=GOOD)
        call.move_to(UP * 2.3)
        tools = VGroup(*[node(n, color=GOOD if i == 0 else GREY_B, width=3.0, height=0.8, size=22)
                         for i, n in enumerate((label("m7l2_scr_search"), FETCH, label("m7l2_scr_answer")))]).arrange(RIGHT, buff=0.5).move_to(DOWN * 1.0)
        router = node(label("m7_our_code"), color=GOOD, width=2.6, height=0.9).move_to(UP * 0.6)
        into = Arrow(call.get_bottom(), router.get_top(), buff=0.1, color=WHITE)
        outs = VGroup(*[Arrow(router.get_bottom(), x.get_top(), buff=0.1, color=GOOD if i == 0 else GREY_D)
                        for i, x in enumerate(tools)])
        with self.say("1.6") as (tr, t):
            self.cue(tr, t, {"uz": "model nom va tur", "en": "the model writes a name"})
            self.play(FadeIn(call, shift=DOWN * 0.2), run_time=0.8)
            self.cue(tr, t, {"uz": "Kodimiz nomga qarab", "en": "Our code dispatches"})
            self.play(GrowArrow(into), FadeIn(router), FadeIn(tools), run_time=0.8)
            self.play(LaggedStart(*[GrowArrow(a) for a in outs], lag_ratio=0.2), run_time=0.8)
            self.play(Indicate(tools[0], color=HILITE, scale_factor=1.08), run_time=0.6)
            self.cue(tr, t, {"uz": "Hech qanday matn", "en": "No text is parsed"})
            self.play(Indicate(call, color=HILITE, scale_factor=1.03), run_time=0.5)
        self.clear_all()

        # 7: R1 — the class agent with a native tool call (no recording yet: the shape, labelled as such)
        question = txt(label("m7_q_week"), size=26, color=GREY_A).to_edge(UP, buff=SAFE + 0.5)
        shape = code(fill(label("m7l2_scr_call_shape"), query=first_query).split("\n"), size=20)
        shaped = hypo(shape).move_to(UP * 0.3)
        nothing = VGroup(mono(ACTION_PATTERN, size=22, color=GREY_B), cross(0.22)).arrange(RIGHT, buff=0.3).move_to(DOWN * 2.1)
        with self.say("1.7") as (tr, t):
            self.play(FadeIn(question), FadeIn(rec_note(1)), run_time=0.6)
            self.play(FadeIn(shaped), run_time=0.8)
            self.cue(tr, t, {"uz": "bizga esa regulyar", "en": "we need no regular"})
            self.play(FadeIn(nothing), run_time=0.5)
            self.cue(tr, t, {"uz": "Qaysi funksiya", "en": "Which function"})
            self.play(Indicate(shape[0], color=HILITE, scale_factor=1.03), run_time=0.7)
            self.play(Indicate(shape[1], color=HILITE, scale_factor=1.03), run_time=0.7)
        self.clear_all()

        # 8: the schema is the model's only documentation: read from the prompt at run time, no compiler sees it
        prompt = VGroup(txt(label("prompt"), size=26, weight=BOLD, color=THINK),
                        code([label("m7l2_scr_desc_dots")], size=22, color=GREY_A)).arrange(DOWN, buff=0.2)
        prompt_box = SurroundingRectangle(prompt, buff=0.3, corner_radius=0.12, color=THINK, stroke_width=3)
        prompt_g = VGroup(prompt_box, prompt).move_to(LEFT * 4.2 + UP * 0.8)
        mdl = node(label("model"), color=THINK, width=2.2).move_to(RIGHT * 0.8 + UP * 0.8)
        read = Arrow(prompt_g.get_right(), mdl.get_left(), buff=0.1, color=WHITE)
        prog = node(label("m7l2_program_code"), color=GREY_D, width=3.0).move_to(RIGHT * 4.6 + UP * 0.8)
        nope = cross(0.3).move_to(prog.get_center() + UP * 0.9 + LEFT * 1.0)
        compiler = txt(label("m7l2_compiler"), size=26, color=GREY_B).move_to(DOWN * 1.8 + RIGHT * 1.5)
        with self.say("1.8") as (tr, t):
            self.cue(tr, t, {"uz": "Model uni dasturimiz", "en": "The model reads it not from"})
            self.play(FadeIn(prog), FadeIn(nope), run_time=0.7)
            self.cue(tr, t, {"uz": "promptdan", "en": "from the prompt"})
            self.play(FadeIn(prompt_g), FadeIn(mdl), GrowArrow(read), run_time=1.0)
            self.cue(tr, t, {"uz": "Tavsif yomon", "en": "If the description is bad"})
            self.play(prompt[1].animate.set_color(RLRED), Indicate(prompt_box, color=RLRED, scale_factor=1.05), run_time=0.8)
            self.cue(tr, t, {"uz": "hech qanday kompilyator", "en": "no compiler"})
            self.play(FadeIn(compiler), FadeIn(cross(0.3).next_to(compiler, LEFT, buff=0.2)), run_time=0.6)
        self.clear_all()

        # 9: pause
        card = pause([label("m7l2_pause_describe"), label("m7l2_pause_describe2")])
        with self.say("1.9") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 10: a schema turns prose into a name and typed arguments; next: what it is made of
        before = slip(label("m7l2_scr_prose_request"), width=5.6, size=22)
        after = mono(label("m7l2_scr_search_typed"), size=26, color=GOOD)
        both = VGroup(before, Arrow(LEFT * 0.5, RIGHT * 0.5, color=WHITE), after).arrange(RIGHT, buff=0.4).move_to(UP * 0.6)
        made = code_frame(code(label("m7l2_scr_made_shape").split("\n"), size=26, color=HILITE))
        made.next_to(both, DOWN, buff=0.8)
        with self.say("1.10") as (tr, t):
            self.cue(tr, t, {"uz": "Demak, sxema", "en": "So a schema"})
            self.play(FadeIn(before), run_time=0.5)
            self.play(FadeIn(both[1]), FadeIn(after), run_time=0.7)
            self.cue(tr, t, {"uz": "Keling, endi", "en": "Now let's see"})
            self.play(FadeIn(made, shift=UP * 0.2), run_time=0.6)
        self.clear_all()


SCENES = ["S01Why"]
