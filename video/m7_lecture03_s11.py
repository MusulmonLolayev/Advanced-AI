"""Module 7, Lecture 3, section 11 (Part 1) — three stores outside the window: key-value store, document store, episodic buffer.
Lines 11.71-11.78. Numbers: none shown except the slide's key-value pairs (N["kv"]: preferred_language = uz, jurisdiction = UZ) and Article 182
(from the corpus) in the pause's answer."""
from m7_lecture03_kit import *

KINDS = [(label("kv_store"), RLBLUE), (label("doc_store"), GOOD), (label("episodic_buffer"), HILITE)]


def cards():
    bodies = [kv_table(size=18), article_stack(4, width=1.6, height=0.35), episodes()]
    return VGroup(*[store_card(k, b, color=c, width=3.9, height=2.7, size=24) for (k, c), b in zip(KINDS, bodies)]).arrange(RIGHT, buff=0.35).move_to(UP * 0.3)


class S11Stores(Scene7):
    def construct(self):
        self.section_card(11)
        cs = cards()
        # 11.71: three kinds of store
        with self.say("11.71") as (tr, t):
            self.cue(tr, t, {"uz": "uch xil ombor", "en": "three kinds of store"})
            self.play(LaggedStart(*[FadeIn(VGroup(c[0], c[1])) for c in cs], lag_ratio=0.4), run_time=1.6)
        # 11.72: key-value
        cheap = tick(0.22).next_to(cs[0], DOWN, buff=0.4)
        with self.say("11.72") as (tr, t):
            self.cue(tr, t, {"uz": "nomi bor kichik faktlar", "en": "small named facts"})
            self.play(Indicate(cs[0][0], color=RLBLUE, scale_factor=1.04), FadeIn(cs[0][2]), run_time=0.9)
            self.cue(tr, t, {"uz": "Bu ombor arzon, aniq va juda kichik", "en": "It is cheap, exact and tiny"})
            self.play(FadeIn(cheap), run_time=0.6)
        # 11.73: document store
        with self.say("11.73") as (tr, t):
            self.cue(tr, t, {"uz": "korpusning oʻzi", "en": "the corpus itself"})
            self.play(Indicate(cs[1][0], color=GOOD, scale_factor=1.04), FadeIn(cs[1][2]), run_time=0.9)
            self.cue(tr, t, {"uz": "Beshinchidan yettinchi maʼruzagacha", "en": "Lectures five to seven"})
            self.play(FadeIn(chip(label("m7_search"), color=GOOD, size=22).next_to(cs[1], DOWN, buff=0.4)), run_time=0.6)
        # 11.74: episodic buffer
        with self.say("11.74") as (tr, t):
            self.cue(tr, t, {"uz": "oʻtgan navbatlar va oʻtgan sessiyalar", "en": "past turns and past sessions"})
            self.play(Indicate(cs[2][0], color=HILITE, scale_factor=1.04), FadeIn(cs[2][2]), run_time=0.9)
            self.cue(tr, t, {"uz": "men bu foydalanuvchiga ish vaqti haqida allaqachon nima degan edim", "en": "what did I already tell this user"})
            self.play(FadeIn(txt(wrapped(label("m7l3_q_already_told"), 26), size=20, color=GREY_B).next_to(cs[2], DOWN, buff=0.4)), run_time=0.8)
        self.clear_all()

        # 11.75: a quick test: the exact name is known, or only the topic
        r1 = VGroup(txt(label("m7l3_name_known"), size=28), txt("→", size=36), chip(label("kv_store"), color=RLBLUE, size=26)).arrange(RIGHT, buff=0.4)
        r2 = VGroup(txt(label("m7l3_topic_known"), size=28), txt("→", size=36), chip(label("doc_store"), color=GOOD, size=26)).arrange(RIGHT, buff=0.4)
        rows = VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to(UP * 0.2)
        with self.say("11.75") as (tr, t):
            self.cue(tr, t, {"uz": "narsaning aniq nomini", "en": "the exact name of the thing"})
            self.play(FadeIn(r1), run_time=0.8)
            self.cue(tr, t, {"uz": "faqat nima haqida ekanini", "en": "what it is about"})
            self.play(FadeIn(r2), run_time=0.8)
        self.clear_all()

        # 11.76: true / happened; citing our own past sentence as law
        cs = cards()
        true = txt(label("m7l3_true"), size=30, weight=BOLD, color=GOOD).next_to(cs[1], DOWN, buff=0.45)
        happened = txt(label("m7l3_happened"), size=30, weight=BOLD, color=HILITE).next_to(cs[2], DOWN, buff=0.45)
        bad = VGroup(cross(0.22), txt(label("m7l3_memory_as_law"), size=28, color=RLRED)).arrange(RIGHT, buff=0.25).move_to(DOWN * 2.5)
        with self.say("11.76") as (tr, t):
            self.play(FadeIn(cs), run_time=0.6)
            self.cue(tr, t, {"uz": "haqiqat boʻlgan narsalar", "en": "things that are true"})
            self.play(FadeIn(true), run_time=0.6)
            self.cue(tr, t, {"uz": "sodir boʻlgan narsalar", "en": "things that happened"})
            self.play(FadeIn(happened), run_time=0.6)
            self.cue(tr, t, {"uz": "oʻzining oldingi gapini qonun sifatida keltira boshlaydi", "en": "citing its own past sentence as law"})
            self.play(FadeIn(bad), run_time=0.7)
        self.clear_all()

        # 11.77: pause
        card = pause_card([label("m7l3_pause_lang"), label("m7l3_pause_art"), label("m7l3_monday_answer")])
        with self.say("11.77") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 11.78: answers
        cs = cards()
        items = VGroup(mono(f"{N['kv'][0][0]} = {N['kv'][0][1]}", size=20, color=RLBLUE),
                       mono(cite(N["q1_cited"][0]), size=22, color=GOOD),
                       txt(label("m7l3_monday_answer"), size=22, color=HILITE))
        for it, c in zip(items, cs):
            it.next_to(c, DOWN, buff=0.5)
        with self.say("11.78") as (tr, t):
            self.play(FadeIn(cs), run_time=0.5)
            self.cue(tr, t, {"uz": "Afzal koʻrilgan til kalit–qiymat omboriga tushadi", "en": "The preferred language goes in the key-value store"})
            self.play(FadeIn(items[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "hujjatlar omborida turadi", "en": "is in the document store"})
            self.play(FadeIn(items[1]), run_time=0.7)
            self.cue(tr, t, {"uz": "Dushanbadagi javob esa hodisa", "en": "Monday's answer is an event"})
            self.play(FadeIn(items[2]), run_time=0.7)
        self.clear_all()


SCENES = ["S11Stores"]
