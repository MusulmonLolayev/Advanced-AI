"""Module 7, Lecture 8, section 15 (Part 1) — minimal footprint, reversibility, human oversight. Lines 15.102-15.108.
Facts: D["actions"] (the class agent's three actions, from its own reply), N["tools_alone"] / N["tools_gated"] (the pause's sort): test_l08.py: test_the_defences."""
from m7_lecture08_kit import *


def tool_name(t):
    return FETCH if t == "fetch_article" else t


class S15Footprint(Scene7):
    def construct(self):
        self.section_card(15)
        # 15.102: minimal footprint
        cap = VGroup(chip(label("m7l8_read_corpus"), color=OKC, size=28), cross(0.3)).arrange(RIGHT, buff=0.6).move_to(UP * 0.4)
        name = txt(label("m7l8_minimal_footprint"), size=40, weight=BOLD, color=HEAD_BLUE).move_to(UP * 2.6)
        with self.say("15.102") as (tr, t):
            self.cue(tr, t, {"uz": "eng kam imkoniyat tamoyili", "en": "Minimal footprint"})
            self.play(FadeIn(name), run_time=0.6)
            self.cue(tr, t, {"uz": "agent korpusni oʻqiydi", "en": "it reads the corpus"})
            self.play(FadeIn(cap[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "biror joyga yozishiga hech qanday sabab yoʻq", "en": "no reason to write anywhere"})
            self.play(FadeIn(cap[1]), run_time=0.8)
        self.clear_all()

        # 15.103: reversibility
        name = txt(label("m7l8_reversibility"), size=40, weight=BOLD, color=HEAD_BLUE).move_to(UP * 2.6)
        a = VGroup(chip(label("m7_search"), color=OKC, size=28), CurvedArrow(RIGHT * 0.6, LEFT * 0.6, color=OKC, angle=TAU / 4)).arrange(RIGHT, buff=0.4)
        b = VGroup(chip("send_email", color=BADC, size=28), cross(0.3)).arrange(RIGHT, buff=0.4)
        VGroup(a, b).arrange(DOWN, buff=0.7).move_to(UP * 0.0)
        with self.say("15.103") as (tr, t):
            self.cue(tr, t, {"uz": "Qaytariluvchanlik", "en": "Reversibility"})
            self.play(FadeIn(name), run_time=0.6)
            self.cue(tr, t, {"uz": "Qidirib topish oʻzidan keyin hech narsa qoldirmaydi", "en": "A retrieval leaves nothing behind"})
            self.play(FadeIn(a), run_time=0.8)
            self.cue(tr, t, {"uz": "elektron xat yuborish esa unday emas", "en": "sending an email does not"})
            self.play(FadeIn(b), run_time=0.8)
        self.clear_all()

        # 15.104: human oversight
        name = txt(label("m7l8_human_oversight"), size=40, weight=BOLD, color=HEAD_BLUE).move_to(UP * 2.6)
        row = VGroup(node(label("m7l8_proposal"), color=HILITE, width=3.0, height=1.0, size=24), node(label("m7l8_approve"), color=OKC, width=2.6, height=1.0, size=24),
                     node(label("m7l8_log"), color=GREY_B, width=2.4, height=1.0, size=24)).arrange(RIGHT, buff=0.8).move_to(UP * 0.2)
        arrs = VGroup(arrow(row[0].get_right(), row[1].get_left()), arrow(row[1].get_right(), row[2].get_left()))
        with self.say("15.104") as (tr, t):
            self.cue(tr, t, {"uz": "Inson nazorati", "en": "Human oversight"})
            self.play(FadeIn(name), run_time=0.6)
            self.cue(tr, t, {"uz": "inson tasdiqlaydigan takliflar", "en": "proposals that a person approves"})
            self.play(FadeIn(row[:2]), GrowArrow(arrs[0]), run_time=0.9)
            self.cue(tr, t, {"uz": "yetarlicha batafsil jurnalga yoziladi", "en": "logged well enough"})
            self.play(FadeIn(row[2]), GrowArrow(arrs[1]), run_time=0.8)
        self.clear_all()

        # 15.105: checkable properties
        rows = VGroup(*[VGroup(tick(0.22), txt(label(k), size=28)).arrange(RIGHT, buff=0.35) for k in ("m7l8_audit_footprint", "m7l8_sort_reversibility", "m7l8_search_approvals")]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(UP * 0.5)
        with self.say("15.105") as (tr, t):
            self.cue(tr, t, {"uz": "tekshirsa boʻladigan xossalari", "en": "checkable properties"})
            self.play(FadeIn(rows[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "vositalar roʻyxatini qaytariluvchanlik boʻyicha saralay olamiz", "en": "sort a tool list by reversibility"})
            self.play(FadeIn(rows[1]), run_time=0.6)
            self.cue(tr, t, {"uz": "jurnaldan tasdiqlarni qidira olamiz", "en": "search a log for approvals"})
            self.play(FadeIn(rows[2]), run_time=0.6)
            self.cue(tr, t, {"uz": "kod tahlilida", "en": "code review"})
            self.play(Indicate(rows, color=HILITE), run_time=0.6)
        self.clear_all()

        # 15.106: the audit of our class agent
        rows = VGroup(*[VGroup(chip(a, color=GOOD, size=26), tick(0.22)).arrange(RIGHT, buff=0.5)
                        for a in D["actions"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(UP * 0.3)
        with self.say("15.106") as (tr, t):
            self.cue(tr, t, {"uz": "sinf agentimizni audit qilaylik", "en": "audit our class agent"})
            self.play(FadeIn(rows[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "Dastlabki ikkitasi faqat korpusni oʻqiydi", "en": "The first two only read the corpus"})
            self.play(FadeIn(rows[1]), run_time=0.6)
            self.cue(tr, t, {"uz": "uchinchisi esa faqat matn qaytaradi", "en": "the third only returns text"})
            self.play(FadeIn(rows[2]), run_time=0.6)
            self.cue(tr, t, {"uz": "Undagi hech narsa yozmaydi", "en": "Nothing in it writes"})
            self.play(Indicate(rows, color=HILITE), run_time=0.6)
        self.clear_all()

        # 15.107: pause: which of five tools alone, which with a person
        five = VGroup(*[chip(tool_name(t), color=GREY_B, size=22) for t, _ in C.TOOLS_TO_SORT]).arrange(RIGHT, buff=0.25)
        card = pause_card(label("m7l8_pause_sort_tools"), five)
        with self.say("15.107") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 15.108: the answer
        alone = VGroup(txt(label("m7l8_alone"), size=26, color=OKC), *[chip(tool_name(t), color=OKC, size=24) for t in N["tools_alone"]]).arrange(DOWN, buff=0.3)
        gated = VGroup(txt(label("m7l8_behind_person"), size=26, color=BADC), *[chip(tool_name(t), color=BADC, size=24) for t in N["tools_gated"]]).arrange(DOWN, buff=0.3)
        VGroup(alone, gated).arrange(RIGHT, buff=2.0, aligned_edge=UP).move_to(UP * 0.1)
        with self.say("15.108") as (tr, t):
            self.cue(tr, t, {"uz": "mustaqil ishlatadi", "en": "alone"})
            self.play(FadeIn(alone, lag_ratio=0.3), run_time=0.9)
            self.cue(tr, t, {"uz": "Python izolyatsiyalangan muhitni talab qiladi", "en": "Python needs the sandbox"})
            self.play(FadeIn(gated, lag_ratio=0.3), run_time=1.2)
        self.clear_all()


SCENES = ["S15Footprint"]
