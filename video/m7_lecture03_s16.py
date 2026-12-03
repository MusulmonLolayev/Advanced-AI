"""Module 7, Lecture 3, section 16 (Part 1) — the hard part is the write policy: default to forgetting, no inference stored as a fact,
every entry carries a provenance. Lines 16.104-16.111. Numbers: none (the entries are the slide's examples, shown as shapes)."""
from m7_lecture03_kit import *


def later_sessions(color=GREY_B):
    return VGroup(*[window_box(1.6, 1.0, color=color) for _ in range(3)]).arrange(RIGHT, buff=0.5)


class S16WritePolicy(Scene7):
    def construct(self):
        self.section_card(16)
        # 16.104: reading has a metric, writing a judgement call
        rd = VGroup(txt(label("m7l3_reading"), size=30, weight=BOLD, color=GOOD), txt(label("m7l3_retrieval_metric"), size=24, color=GREY_B), tick(0.2)).arrange(DOWN, buff=0.3)
        wr = VGroup(txt(label("m7l3_writing"), size=30, weight=BOLD, color=RLRED), txt(label("m7l3_judgement_call"), size=24, color=GREY_B), cross(0.2)).arrange(DOWN, buff=0.3)
        VGroup(rd, wr).arrange(RIGHT, buff=2.5, aligned_edge=UP).move_to(UP * 0.4)
        with self.say("16.104") as (tr, t):
            self.cue(tr, t, {"uz": "Oʻqish — bu oʻlchovi bor qidirib topish masalasi", "en": "Reading is a retrieval problem with a metric"})
            self.play(FadeIn(rd), run_time=0.8)
            self.cue(tr, t, {"uz": "Yozish esa yaqqol oʻlchovi boʻlmagan", "en": "Writing is a judgement call"})
            self.play(FadeIn(wr), run_time=0.8)
        self.clear_all()

        # 16.105: a bad write is permanent: it is read again by every later session
        bad = chip(label("m7l3_bad_write"), color=RLRED, size=26).move_to(LEFT * 4.6 + UP * 0.3)
        ss = later_sessions().move_to(RIGHT * 2.4 + UP * 0.3)
        arrows = VGroup(*[Arrow(bad.get_right(), s.get_left(), buff=0.15, color=RLRED, stroke_width=3) for s in ss])
        one = txt(label("m7l3_bad_read"), size=24, color=GREY_B).move_to(DOWN * 1.9 + LEFT * 3.6)
        with self.say("16.105") as (tr, t):
            self.cue(tr, t, {"uz": "Yomon oʻqish bitta javobni buzadi", "en": "A bad read spoils one answer"})
            self.play(FadeIn(one), run_time=0.7)
            self.cue(tr, t, {"uz": "keyingi har bir sessiya qaytadan oʻqiydi", "en": "A bad write is read again"})
            self.play(FadeIn(bad), FadeIn(ss), LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.3), run_time=1.4)
        self.clear_all()

        # 16.106: rule one: default to forgetting; write only what is stable, expensive to recompute, stated
        head = txt(label("m7l3_default_forget"), size=32, weight=BOLD, color=HILITE).to_edge(UP, buff=SAFE + 0.4)
        filters = VGroup(*[chip(k, color=GOOD, size=30) for k in (label("m7l3_stable"), label("m7l3_expensive"), label("m7l3_stated"))]).arrange(RIGHT, buff=0.5).move_to(UP * 0.3)
        guess = VGroup(cross(0.2), txt(label("m7l3_guessed"), size=26, color=RLRED)).arrange(RIGHT, buff=0.25).move_to(DOWN * 1.6)
        with self.say("16.106") as (tr, t):
            self.play(FadeIn(head), run_time=0.5)
            self.cue(tr, t, {"uz": "Faqat barqaror", "en": "only what is stable"})
            self.play(FadeIn(filters[0]), run_time=0.5)
            self.cue(tr, t, {"uz": "qayta hisoblash qimmatga tushadigan", "en": "expensive to recompute"})
            self.play(FadeIn(filters[1]), run_time=0.5)
            self.cue(tr, t, {"uz": "aniq aytilgan narsani", "en": "stated rather than guessed"})
            self.play(FadeIn(filters[2]), FadeIn(guess), run_time=0.6)
        self.clear_all()

        # 16.107: rule two: an inference stored as a fact becomes a false premise, and nothing re-checks it
        inferred = VGroup(mono(label("m7l3_scr_inferred"), size=24, color=RLRED), txt(label("m7_question"), size=22, color=GREY_B)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(LEFT * 4.2 + UP * 0.5)
        ss = later_sessions(color=RLRED).move_to(RIGHT * 3.0 + UP * 0.5)
        arrows = VGroup(*[Arrow(inferred.get_right(), s.get_left(), buff=0.15, color=RLRED, stroke_width=3) for s in ss])
        no_check = VGroup(cross(0.2), txt(label("m7l3_nothing_rechecks"), size=26, color=RLRED)).arrange(RIGHT, buff=0.25).move_to(DOWN * 1.8)
        with self.say("16.107") as (tr, t):
            self.cue(tr, t, {"uz": "taxminiy xulosani hech qachon fakt sifatida saqlamaymiz", "en": "never store an inference as a fact"})
            self.play(FadeIn(inferred), run_time=0.8)
            self.cue(tr, t, {"uz": "keyingi har bir sessiya uchun notoʻgʻri asosga", "en": "a false premise for every future session"})
            self.play(FadeIn(ss), LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.3), run_time=1.3)
            self.cue(tr, t, {"uz": "uni hech narsa qayta tekshirmaydi", "en": "nothing re-checks it"})
            self.play(FadeIn(no_check), run_time=0.6)
        self.clear_all()

        # 16.108: rule three: provenance: session, turn, source (user / tool / model)
        fields = VGroup(*[VGroup(txt(k, size=26, color=GREY_B), txt("…", size=26, color=GREY_B)).arrange(RIGHT, buff=0.5) for k in (label("m7l3_f_session"), label("m7_turn"), label("m7l3_f_source"))]).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        frame = SurroundingRectangle(fields, buff=0.35, corner_radius=0.1, color=HILITE, stroke_width=3)
        entry = VGroup(frame, fields).move_to(LEFT * 3.2 + UP * 0.3)
        sources = VGroup(*[chip(k, color=GOOD, size=22) for k in (label("user"), label("m7_tool"), label("model"))]).arrange(RIGHT, buff=0.3).next_to(entry, RIGHT, buff=0.8)
        with self.say("16.108") as (tr, t):
            self.cue(tr, t, {"uz": "har bir yozuvning kelib chiqishini qayd etamiz", "en": "give every entry a provenance"})
            self.play(FadeIn(entry), run_time=0.8)
            self.cue(tr, t, {"uz": "foydalanuvchidan, vositadan yoki modeldan", "en": "from the user, from a tool, or from the model"})
            self.play(FadeIn(sources, lag_ratio=0.3), run_time=1.0)
        self.clear_all()

        # 16.109: without provenance the claim cannot trace to a source: it fails lecture eight's check
        e = VGroup(mono(fill(label("m7l3_scr_entry_text"), article=FACT["entry_cited"]), size=24, color=GREY_A), cross(0.2)).arrange(RIGHT, buff=0.5).move_to(UP * 0.5)
        l8 = chip(label("m7l3_groundedness_l8"), color=THINK, size=26).move_to(DOWN * 1.3)
        with self.say("16.109") as (tr, t):
            self.cue(tr, t, {"uz": "manbaga olib borish yoki olib bormasligiga qarab", "en": "whether they trace to a source"})
            self.play(FadeIn(l8), run_time=0.7)
            self.cue(tr, t, {"uz": "hech qachon oʻta olmaydi", "en": "can never pass"})
            self.play(FadeIn(e), run_time=0.7)
        self.clear_all()

        # 16.110: pause
        card = pause_card([label("m7l3_pause_write_q"), label("m7l3_pause_write_fields")])
        with self.say("16.110") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 16.111: the answer: what was asked and what was cited, with provenance; no inference
        ok = VGroup(tick(0.22), mono(fill(label("m7l3_scr_entry_text"), article=FACT["entry_cited"]), size=22, color=GOOD)).arrange(RIGHT, buff=0.4)
        bad = VGroup(cross(0.22), mono(label("m7l3_scr_inferred"), size=22, color=RLRED)).arrange(RIGHT, buff=0.4)
        VGroup(ok, bad).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(UP * 0.4)
        prov = VGroup(*[chip(k, color=GOOD, size=22) for k in (label("m7l3_f_session"), label("m7_turn"), label("m7l3_f_source"))]).arrange(RIGHT, buff=0.3).move_to(DOWN * 1.6)
        with self.say("16.111") as (tr, t):
            self.cue(tr, t, {"uz": "Taxminiy xulosa yozilmaydi", "en": "No inference"})
            self.play(FadeIn(bad), run_time=0.6)
            self.cue(tr, t, {"uz": "Nima soʻralganini va qaysi moddalarga havola qilinganini", "en": "what was asked and which provisions were cited"})
            self.play(FadeIn(ok), run_time=0.7)
            self.cue(tr, t, {"uz": "uning sessiyasi, navbati va manbasi", "en": "its session, its turn and its source"})
            self.play(FadeIn(prov, lag_ratio=0.3), run_time=0.8)
        self.clear_all()


SCENES = ["S16WritePolicy"]
