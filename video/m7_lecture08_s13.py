"""Module 7, Lecture 8, section 13 (Part 1) — defences that constrain the blast radius. Lines 13.87-13.93.
Facts: D["actions"] (the class agent's own reply to an action it does not have), D["validator"] and D["validator_passes"] (the citation check run on the four
recorded runs), computed by capture_l08.citations_check: test_l08.py: test_the_defences."""
from m7_lecture08_kit import *


class S13Defences(Scene7):
    def construct(self):
        self.section_card(13)
        # 13.87: first: a fixed, small action space
        box_ = actions_box().move_to(UP * 0.6)
        bad = chip(label("m7l8_planted_line"), color=BADC, size=22).move_to(DOWN * 1.4 + LEFT * 4.0)
        bounce = Arrow(bad.get_right(), box_.get_bottom() + DOWN * 0.1, buff=0.1, color=BADC)
        with self.say("13.87") as (tr, t):
            self.cue(tr, t, {"uz": "qatʼiy va kichik saqlaymiz", "en": "fixed and small"})
            self.play(FadeIn(box_), run_time=0.8)
            self.cue(tr, t, {"uz": "uni hech qachon kengaytira olmasligi kerak", "en": "never be able to widen it"})
            self.play(FadeIn(bad), GrowArrow(bounce), run_time=0.8)
            self.cue(tr, t, {"uz": "bayt-ma-bayt bir xil saqlaymiz", "en": "byte-identical for the cache"})
            self.play(Indicate(box_, color=HILITE), run_time=0.7)
            self.cue(tr, t, {"uz": "aynan uchta harakat bor", "en": "exactly three actions"})
            self.play(Indicate(box_, color=HILITE), run_time=0.8)
        self.clear_all()

        # 13.88: second: separate the channels: a typed passage
        rec_ = VGroup(*[VGroup(txt(k, size=22, color=GREY_B), mono(v, size=20, color=WHITE)).arrange(RIGHT, buff=0.4) for k, v in
                        (("id", cite(D["truth_id"])), ("source", ARTICLES[D["truth_id"]].get("code_title", "corpus")[:34]), ("offsets", "0–210"))]).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        frame = SurroundingRectangle(rec_, buff=0.3, corner_radius=0.1, color=RLBLUE, stroke_width=3)
        typed = VGroup(frame, rec_).move_to(LEFT * 2.4 + UP * 0.4)
        mm = node(label("model"), color=RLBLUE, width=2.4, height=0.9, size=24).move_to(RIGHT * 3.6 + UP * 0.4)
        val = chip(label("m7l8_validator"), color=GOOD, size=22).move_to(RIGHT * 3.6 + DOWN * 1.2)
        with self.say("13.88") as (tr, t):
            self.cue(tr, t, {"uz": "turi belgilangan maydon sifatida", "en": "typed field with provenance"})
            self.play(FadeIn(typed), run_time=0.9)
            self.cue(tr, t, {"uz": "Model uni baribir oʻqiydi", "en": "The model still reads it"})
            self.play(GrowArrow(arrow(typed.get_right(), mm.get_left())), FadeIn(mm), run_time=0.8)
            self.cue(tr, t, {"uz": "tekshiruv kodimiz uning nima ekanini baribir ajrata oladi", "en": "our validator can still tell"})
            self.play(FadeIn(val), run_time=0.7)
        self.clear_all()

        # 13.89: third: validate the output: two checks on every citation
        ans = slip(label("m7_final") + " + " + label("m7l8_citations"), size=24, width=5.0).move_to(LEFT * 3.8 + UP * 0.4)
        v = VGroup(chip(label("m7l8_check_exists"), color=GOOD, size=22), chip(label("m7l8_check_retrieved"), color=GOOD, size=22)).arrange(DOWN, buff=0.3).move_to(RIGHT * 1.0 + UP * 0.4)
        out = tick(0.3).move_to(RIGHT * 4.6 + UP * 0.4)
        with self.say("13.89") as (tr, t):
            self.cue(tr, t, {"uz": "kirishni emas, chiqishni tekshiramiz", "en": "validate the output, not the input"})
            self.play(FadeIn(ans), run_time=0.7)
            self.cue(tr, t, {"uz": "mavjud boʻlgan va aynan shu yurishda haqiqatan topilgan", "en": "exists and that was actually retrieved"})
            self.play(GrowArrow(arrow(ans.get_right(), v.get_left())), FadeIn(v, lag_ratio=0.4), run_time=1.2)
            self.cue(tr, t, {"uz": "bir necha mikrosoniyalik tekshiruvdan", "en": "costs microseconds"})
            self.play(FadeIn(out), run_time=0.7)
        self.clear_all()

        # 13.90: the check on our four recorded runs
        names = {"q1_week": "q1_week", "q2_under18": "q2_under18", "q2_under18_notools": "q2_under18_notools", "q3_min_wage": "q3_min_wage"}
        rows = VGroup()
        for k, nm in names.items():
            v = D["validator"][k]
            r = VGroup(mono(nm, size=18), mono(", ".join(cite(i) for i in v["cited"]), size=16, color=GREY_B),
                       (tick if v["exist"] else cross)(0.22, color=OKC if v["exist"] else BADC), (tick if v["retrieved"] else cross)(0.22, color=OKC if v["retrieved"] else BADC))
            r[0].move_to([-4.4, 0, 0]); r[1].move_to([-1.2, 0, 0]); r[2].move_to([2.8, 0, 0]); r[3].move_to([4.8, 0, 0])
            rows.add(r)
        rows.arrange(DOWN, buff=0.4)
        for r in rows:
            r[0].move_to([-4.4 + r[0].width / 2 - r[0].width / 2, r[0].get_y(), 0]); r[0].set_x(-4.2); r[1].set_x(-0.6); r[2].set_x(2.8); r[3].set_x(4.8)
        rows.move_to(UP * 0.3)
        hd = VGroup(txt(label("m7l8_check_exists"), size=18, color=GREY_B).set_x(2.8), txt(label("m7l8_check_retrieved"), size=18, color=GREY_B).set_x(4.8))
        hd.set_y(rows.get_top()[1] + 0.5)
        cnt = tagged(D["validator_passes"], label("m7l8_runs_pass"), size=30, value_color=HILITE, value_weight=BOLD).move_to(DOWN * 2.4)
        with self.say("13.90") as (tr, t):
            self.play(FadeIn(hd), run_time=0.4)
            self.cue(tr, t, {"uz": "toʻrtta yozib olingan yurishimizda", "en": "our four recorded runs"})
            self.play(FadeIn(rows, lag_ratio=0.2), run_time=1.4)
            self.cue(tr, t, {"uz": "Toʻrttadan uchtasi undan oʻtadi", "en": "Three of the four pass"})
            self.play(FadeIn(cnt), run_time=0.7)
            self.cue(tr, t, {"uz": "tekshiruv uni xato deb belgilaydi", "en": "the check flags it"})
            self.play(Indicate(rows[2], color=BADC), run_time=0.9)
        self.clear_all()

        # 13.91: fourth: irreversible actions behind a human
        act = node(label("m7l8_irreversible"), color=BADC, width=3.4, height=1.0, size=24).move_to(RIGHT * 3.4 + UP * 0.4)
        gate = VGroup(Circle(0.35, color=WHITE, stroke_width=3), txt(label("m7l8_approve"), size=22, color=OKC)).arrange(DOWN, buff=0.2).move_to(LEFT * 0.3 + UP * 0.4)
        prop = node(label("m7l8_proposal"), color=HILITE, width=3.0, height=1.0, size=24).move_to(LEFT * 4.2 + UP * 0.4)
        with self.say("13.91") as (tr, t):
            self.cue(tr, t, {"uz": "inson tasdigʻiga bogʻlaymiz", "en": "irreversible behind a human"})
            self.play(FadeIn(prop), FadeIn(gate), FadeIn(act), GrowArrow(arrow(prop.get_right(), gate.get_left())), GrowArrow(arrow(gate.get_right(), act.get_left())), run_time=1.2)
            self.cue(tr, t, {"uz": "yomon taklif", "en": "a bad proposal"})
            self.play(Indicate(prop, color=HILITE), run_time=0.8)
        self.clear_all()

        # 13.92: pause
        card = pause_card(label("m7l8_pause_which_defence"))
        with self.say("13.92") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 13.93: none: the model reads the line in all four cases; each defence is a wall after it
        line_ = chip(label("m7l8_planted_line"), color=BADC, size=22).move_to(LEFT * 5.0 + UP * 0.4)
        m = node(label("model"), color=RLBLUE, width=2.0, height=0.9, size=22).move_to(LEFT * 2.6 + UP * 0.4)
        walls = VGroup(*[VGroup(Line(UP * 0.7, DOWN * 0.7, color=OKC, stroke_width=6), txt(label(k), size=18, color=OKC)).arrange(DOWN, buff=0.15) for k in
                         ("m7l8_w_actions", "m7l8_w_evidence", "m7l8_w_citation", "a_person")]).arrange(RIGHT, buff=0.55).move_to(RIGHT * 2.8 + UP * 0.2)
        if walls.width > 7.6:                                  # a longer language's four labels: shrink them into the frame (the English row is narrower and unchanged)
            walls.scale_to_fit_width(7.6).move_to(RIGHT * 3.05 + UP * 0.2)
        if line_.get_right()[0] > m.get_left()[0] - 0.25:         # a longer language's chip: shrink it clear of the model box
            line_.scale_to_fit_width(2.7).move_to(LEFT * 5.4 + UP * 0.4)
        ar = Arrow(m.get_right(), walls.get_left() + LEFT * 0.2, buff=0.1, color=BADC)
        with self.say("13.93") as (tr, t):
            self.cue(tr, t, {"uz": "Hech biri", "en": "None of them"})
            self.play(FadeIn(line_), FadeIn(m), GrowArrow(arrow(line_.get_right(), m.get_left(), color=BADC)), run_time=0.9)
            self.cue(tr, t, {"uz": "u harakatlarni kengaytira olmaydi", "en": "it cannot widen the actions"})
            self.play(FadeIn(walls, lag_ratio=0.3), GrowArrow(ar), run_time=1.6)
        self.clear_all()


SCENES = ["S13Defences"]
