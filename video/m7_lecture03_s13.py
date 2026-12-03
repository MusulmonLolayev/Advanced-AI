"""Module 7, Lecture 3, section 13 (Part 1) — worked example: the session after (Monday write, Thursday recall, the trap). Lines 13.86-13.92.
Numbers: the Monday entry's question and article come from the recorded run traces/q1_week.json (N["entry"]["cited"] == ["182"], answered),
Article 182's forty hours from the corpus (N["q1_hours"], N["art_182_forty"]; test_l03.py). The memory step that WRITES the entry and the
Thursday session that RECALLS it are not built: those beats carry the 'recording needed' note (R3)."""
from m7_lecture03_kit import *
from m7_lecture01_kit import article_card

ART = N["q1_cited"][0]


class S13Session(Scene7):
    def construct(self):
        self.section_card(13)
        # 13.86: Monday: the answer, and one episodic entry written to the buffer
        mon = window_box(3.0, 2.4, name=label("m7l3_monday")).move_to(LEFT * 4.6 + UP * 0.9)
        ans = mono(mark(ART), size=24, color=GOOD).move_to(mon[0])
        buffer = store_card(label("episodic_buffer"), episodes(), color=HILITE, width=3.6, height=2.4, size=22).move_to(RIGHT * 4.4 + UP * 0.9)
        entry = entry_card(size=20).move_to(DOWN * 1.9 + LEFT * 0.4)
        with self.say("13.86") as (tr, t):
            self.play(FadeIn(mon), FadeIn(buffer), run_time=0.6)
            self.cue(tr, t, {"uz": "Birinchi maʼruzada agent bilgan hamma narsa", "en": "In the first lecture everything the agent knew"})
            self.play(Indicate(mon[0], color=GREY_B, scale_factor=1.03), run_time=0.6)
            self.cue(tr, t, {"uz": "Dushanba kuni foydalanuvchi", "en": "On Monday the user asks"})
            self.play(FadeIn(ans), run_time=0.6)
            self.cue(tr, t, {"uz": "bitta epizodik yozuv", "en": "one episodic entry"})
            self.play(FadeIn(entry, shift=UP * 0.2), FadeIn(rec(3)), run_time=0.9)
            self.play(entry.copy().animate.scale(0.25).move_to(buffer[2]).set_opacity(0.0), run_time=0.7)
        self.clear_all()

        # 13.87: Thursday: a new session, an empty window, "and what about the night shift?"
        thu = window_box(3.0, 2.4, name=label("m7l3_thursday")).move_to(LEFT * 4.2 + UP * 0.6)
        q = slip(label("m7l3_q_night_shift"), size=26, width=5.6).move_to(RIGHT * 2.2 + UP * 0.6)
        qm = txt("?", size=70, weight=BOLD, color=HILITE).next_to(q, DOWN, buff=0.4)
        with self.say("13.87") as (tr, t):
            self.cue(tr, t, {"uz": "yangi sessiya boshlanadi, oyna esa boʻsh", "en": "a new session and an empty window"})
            self.play(FadeIn(thu), run_time=0.7)
            self.cue(tr, t, {"uz": "tungi smenada-chi", "en": "and what about the night shift"})
            self.play(FadeIn(q), run_time=0.7)
            self.cue(tr, t, {"uz": "model hech narsa eslamaydigan", "en": "has no memory of"})
            self.play(FadeIn(qm), run_time=0.6)
        self.clear_all()

        # 13.88: the agent searches the episodic buffer, recovers Monday's entry, resolves what "and" points at
        thu = window_box(3.0, 2.4, name=label("m7l3_thursday")).move_to(LEFT * 4.8 + UP * 0.8)
        buffer = store_card(label("episodic_buffer"), episodes(), color=HILITE, width=3.6, height=2.4, size=22).move_to(RIGHT * 4.6 + UP * 0.8)
        a_out = Arrow(thu.get_right(), buffer.get_left(), buff=0.2, color=GOOD).shift(UP * 0.3)
        a_back = Arrow(buffer.get_left(), thu.get_right(), buff=0.2, color=HILITE).shift(DOWN * 0.3)
        entry = entry_card(size=20).move_to(DOWN * 1.8 + LEFT * 2.6)
        fade = VGroup(cross(0.2), txt(label("m7l3_compared_with_what"), size=24, color=GREY_B)).arrange(RIGHT, buff=0.2).move_to(DOWN * 1.8 + RIGHT * 4.0)
        with self.say("13.88") as (tr, t):
            self.play(FadeIn(thu), FadeIn(buffer), run_time=0.6)
            self.cue(tr, t, {"uz": "epizodik buferdan shu foydalanuvchiga tegishli yozuvlarni qidiradi", "en": "searches the episodic buffer"})
            self.play(GrowArrow(a_out), run_time=0.7)
            self.cue(tr, t, {"uz": "dushanbadagi yozuvni topadi", "en": "recovers Monday's entry"})
            self.play(GrowArrow(a_back), FadeIn(entry, shift=LEFT * 0.3), FadeIn(rec(3)), run_time=1.0)
            self.cue(tr, t, {"uz": "yagona halol javob", "en": "the only honest reply"})
            self.play(FadeIn(fade), run_time=0.7)
        self.clear_all()

        # 13.89: the trap: the entry says the article was cited, not what it says
        entry = entry_card(size=22).move_to(LEFT * 3.2 + UP * 0.6)
        says = VGroup(txt(label("m7l3_hours_week"), size=26, color=GREY_B), txt("?", size=36, weight=BOLD, color=RLRED)).arrange(RIGHT, buff=0.25).move_to(RIGHT * 3.6 + UP * 1.0)
        event = VGroup(txt(label("m7l3_event_record"), size=26, color=GOOD), tick(0.2)).arrange(RIGHT, buff=0.25).move_to(RIGHT * 3.6 + DOWN * 0.1)
        law = VGroup(txt(label("m7l3_source_of_law"), size=26, color=RLRED), cross(0.2)).arrange(RIGHT, buff=0.25).move_to(RIGHT * 3.6 + DOWN * 1.1)
        with self.say("13.89") as (tr, t):
            self.play(FadeIn(entry), run_time=0.6)
            self.cue(tr, t, {"uz": "havola qilingani", "en": "were cited"})
            self.play(Indicate(entry[1][0][1], color=GOOD, scale_factor=1.1), run_time=0.6)
            self.cue(tr, t, {"uz": "moddada nima yozilgani aytilmagan", "en": "It does not say what they say"})
            self.play(FadeIn(says), run_time=0.6)
            self.cue(tr, t, {"uz": "hodisaning qaydi", "en": "a record of an event"})
            self.play(FadeIn(event), FadeIn(law), run_time=0.8)
        self.clear_all()

        # 13.90: so retrieve the article again: the memory says where to look, never what to claim
        mem = chip(label("memory"), color=HILITE, size=24)
        look = txt(label("m7l3_where_to_look"), size=24, color=GREY_B)
        act = mono(f"{FETCH}[{ART}]", size=24, color=GOOD)
        chain = VGroup(mem, txt("→", size=32), look, txt("→", size=32), act).arrange(RIGHT, buff=0.3).move_to(UP * 1.6)
        card = article_card(ART, phrase=FACT["phrase"], chars=200, width=9.0, size=18).move_to(DOWN * 0.9)
        with self.say("13.90") as (tr, t):
            self.cue(tr, t, {"uz": "biror chegarani iqtibos qilib keltirishdan oldin", "en": "before quoting a limit"})
            self.play(FadeIn(chain, lag_ratio=0.25), run_time=1.2)
            self.cue(tr, t, {"uz": "moddani qaytadan oladi", "en": "retrieves the provision again"})
            self.play(FadeIn(card, shift=UP * 0.2), run_time=0.9)
            self.cue(tr, t, {"uz": "nimani daʼvo qilishni esa hech qachon aytmaydi", "en": "never what to claim"})
            self.play(Indicate(look, color=HILITE, scale_factor=1.1), run_time=0.7)
        self.clear_all()

        # 13.91: pause
        card = pause_card(label("m7l3_pause_hours_from"))
        with self.say("13.91") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 13.92: the number comes from the article itself
        hours = txt(N["q1_hours"][0], size=96, weight=BOLD, color=HILITE).move_to(LEFT * 4.6 + UP * 0.4)
        hlab = txt(label("m7l3_hours_week"), size=26, color=GREY_B).next_to(hours, DOWN, buff=0.2)
        card = article_card(ART, phrase=FACT["phrase"], chars=180, width=7.0, size=18).move_to(RIGHT * 2.4 + UP * 0.2)
        arrow = Arrow(hours.get_right(), card.get_left(), buff=0.3, color=HILITE)
        point = VGroup(txt(label("m7l3_entry_points"), size=26, color=GOOD), txt(label("m7l3_corpus_asserts"), size=26, color=HILITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(DOWN * 2.2)
        with self.say("13.92") as (tr, t):
            self.cue(tr, t, {"uz": "Qaytadan olingan moddaning oʻzidan", "en": "From the provision itself"})
            self.play(FadeIn(card), FadeIn(hours), FadeIn(hlab), GrowArrow(arrow), run_time=1.0)
            self.cue(tr, t, {"uz": "Yozuv yoʻl koʻrsatadi", "en": "The entry points"})
            self.play(FadeIn(point[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "daʼvoni esa korpus qiladi", "en": "the corpus asserts"})
            self.play(FadeIn(point[1]), run_time=0.6)
        self.clear_all()


SCENES = ["S13Session"]
