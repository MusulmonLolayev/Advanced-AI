"""Module 7, Lecture 3, section 17 (Part 1) — in the capstone: Sprint 3. Lines 17.112-17.116.
Numbers: N["sprint"] = 3 (course-map.md and the slide); the entry is built from the recorded run traces/q1_week.json (N["entry"]); the memory step
that writes the session log is not built (recording R4); the verdict needs Lecture 4's verifier and is shown open."""
from m7_lecture03_kit import *


class S17Sprint(Scene7):
    def construct(self):
        self.section_card(17)
        # 17.112: the sprints: this lecture and the next are the third
        sp = VGroup(*[chip(lab, color=HILITE if i == N["sprint"] else GREY_D, size=28) for i, lab in enumerate((label("sprint_1"), label("sprint_2"), label("sprint_3"), label("sprint_4")), 1)]).arrange(RIGHT, buff=0.4).move_to(UP * 1.0)
        what = VGroup(txt(label("m7l3_multi_turn_memory"), size=28, color=GOOD), txt(label("m7l3_verifier_subagent"), size=28, color=THINK)).arrange(DOWN, buff=0.3).next_to(sp[N["sprint"] - 1], DOWN, buff=0.7)
        with self.say("17.112") as (tr, t):
            self.play(FadeIn(sp, lag_ratio=0.2), run_time=1.0)
            self.cue(tr, t, {"uz": "koʻp navbatli xotira", "en": "multi-turn memory"})
            self.play(FadeIn(what[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "tekshiruvchi yordamchi agent", "en": "a verifier subagent"})
            self.play(FadeIn(what[1]), run_time=0.6)
        self.clear_all()

        # 17.113: sprint 1 answered single questions; with memory the next question can be answered too
        single = VGroup(chip(label("sprint_1"), color=GREY_B, size=24), chip(label("m7_question"), color=RLBLUE, size=24)).arrange(RIGHT, buff=0.4)
        chain = VGroup(chip(label("sprint_3"), color=HILITE, size=24), *[chip(label("m7_question"), color=RLBLUE, size=24) for _ in range(3)]).arrange(RIGHT, buff=0.3)
        VGroup(single, chain).arrange(DOWN, aligned_edge=LEFT, buff=0.9).move_to(UP * 0.3)
        links = VGroup(*[Arrow(chain[i].get_right(), chain[i + 1].get_left(), buff=0.05, color=GOOD, stroke_width=3) for i in range(1, 3)])
        with self.say("17.113") as (tr, t):
            self.cue(tr, t, {"uz": "bir vaqtda bitta savolga", "en": "one question at a time"})
            self.play(FadeIn(single), run_time=0.7)
            self.cue(tr, t, {"uz": "Xotira bilan esa", "en": "With memory"})
            self.play(FadeIn(chain), FadeIn(links), run_time=1.0)
        self.clear_all()

        # 17.114: a session log, summaries at checkpoints, one episodic entry per answered question
        entry = entry_card(size=20, with_verdict=True).move_to(DOWN * 0.9)
        parts = VGroup(*[chip(k, color=c, size=24) for k, c in ((label("m7l3_session_log"), GOOD), (label("m7l3_checkpoint_summaries"), THINK), (label("m7l3_one_entry"), HILITE))]).arrange(RIGHT, buff=0.4).move_to(UP * 2.4)
        with self.say("17.114") as (tr, t):
            self.cue(tr, t, {"uz": "sessiya jurnalini yuritamiz", "en": "we keep a session log"})
            self.play(FadeIn(parts[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "nazorat nuqtalarida xulosalaymiz", "en": "we summarise at checkpoints"})
            self.play(FadeIn(parts[1]), run_time=0.6)
            self.cue(tr, t, {"uz": "bitta epizodik yozuv saqlaymiz", "en": "one episodic entry per answered question"})
            self.play(FadeIn(parts[2]), FadeIn(entry), FadeIn(rec(4)), run_time=1.0)
        self.clear_all()

        # 17.115: what it buys: follow-ups become answerable; the verifier has a record to check against
        entry = entry_card(size=18, with_verdict=True).scale_to_fit_width(6.4).move_to(LEFT * 3.2 + UP * 0.2)
        verifier = node(label("verifier"), color=THINK, width=2.8, height=1.0, size=26).move_to(RIGHT * 3.0 + UP * 1.2)
        follow = chip(label("m7l3_follow_up"), color=GOOD, size=26).move_to(RIGHT * 3.0 + DOWN * 0.9)
        a1 = Arrow(entry.get_right(), verifier.get_left(), buff=0.2, color=WHITE)
        a2 = Arrow(entry.get_right(), follow.get_left(), buff=0.2, color=WHITE)
        with self.say("17.115") as (tr, t):
            self.play(FadeIn(entry), run_time=0.6)
            self.cue(tr, t, {"uz": "Qoʻshimcha savollarga javob berish mumkin boʻladi", "en": "follow-up questions become answerable"})
            self.play(GrowArrow(a2), FadeIn(follow), run_time=0.8)
            self.cue(tr, t, {"uz": "tekshiruvchi esa nima daʼvo qilinganining qaydini oladi", "en": "the verifier gets a record"})
            self.play(GrowArrow(a1), FadeIn(verifier), run_time=0.8)
        self.clear_all()

        # 17.116: what to watch: a memory that asserts law raises the hallucination rate; the harness will find it
        rate = seg_bar([(30, GREY_D), (20, RLRED)], width=6.0, height=0.5, total=100).move_to(LEFT * 2.8 + UP * 0.6)       # a sketch of the idea: no value
        rname = txt(label("hallucination_rate"), size=24, color=RLRED).next_to(rate, UP, buff=0.25).align_to(rate, LEFT)
        sketch = hypo(VGroup(rate, rname), pad=0.3)
        harness = node(label("m7l3_harness"), color=GOOD, width=3.0, height=1.0, size=26).move_to(RIGHT * 4.2 + UP * 0.6)
        found = Arrow(harness.get_left(), rate.get_right(), buff=0.2, color=GOOD)
        lesson = tick(0.3).move_to(DOWN * 1.8)
        with self.say("17.116") as (tr, t):
            self.cue(tr, t, {"uz": "Qonunga ishora qilish oʻrniga uni oʻzi daʼvo qiladigan xotira", "en": "asserts law, rather than pointing at it"})
            self.play(FadeIn(sketch), run_time=0.7)
            self.cue(tr, t, {"uz": "gallyutsinatsiyalar ulushini jimgina oshiradi", "en": "quietly raise the hallucination rate"})
            self.play(rate[2].animate.stretch_to_fit_width(3.0, about_edge=LEFT), run_time=0.8)
            self.cue(tr, t, {"uz": "toʻrtinchi bosqichdagi baholash muhiti", "en": "the harness in the fourth sprint"})
            self.play(FadeIn(harness), GrowArrow(found), run_time=0.8)
            self.cue(tr, t, {"uz": "oldindan koʻzda tutilgan saboq", "en": "the intended lesson"})
            self.play(FadeIn(lesson), run_time=0.6)
        self.clear_all()


SCENES = ["S17Sprint"]
