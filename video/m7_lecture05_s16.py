"""Module 7, Lecture 5, section 16 (Part 1) — HyDE: searching with an answer instead of a question (slide "Why Do We Need HyDE?"; Gao et al., 2022).
Lines 16.97-16.101. UK: the statute's sentence is regulation five A's own (SP["age"] + eight hours a day or 40 hours a week), the shared word stems of the two
are D["statute_shared_stems"] (['hour']); the model's hypothetical answer and its ranking are recording R5 (not built)."""
from m7_lecture05_kit import *


class S16Hyde(Scene7):
    def construct(self):
        self.section_card(16)
        # 16.97: two registers, almost no shared words
        q = slip(label("query"), size=26, width=6.0).move_to(LEFT * 3.4 + UP * 0.8)
        para = answer_doc()[1][0].replace("\n", " ")
        s_ = doc_box([short(para, 150)], width=6.2, size=20, title=ref(ANSWER)).move_to(RIGHT * 3.4 + UP * 0.8)
        gap = txt(label("m7l5_few_shared_words"), size=24, color=RLRED).move_to(DOWN * 1.2)
        with self.say("16.97") as (tr, t):
            self.cue(tr, t, {"en": "different registers", "uz": "turli uslubda yoziladi"})
            self.play(FadeIn(q), run_time=0.6)
            self.cue(tr, t, {"en": "The regulation says", "uz": "Qonun matnida esa"})
            self.play(FadeIn(s_), run_time=0.8)
            self.cue(tr, t, {"en": "share a single word stem", "uz": "umumiy soʻzlar deyarli yoʻq"})
            self.play(FadeIn(gap), run_time=0.6)
        self.clear_all()

        # 16.98: HyDE: write a hypothetical answer, retrieve with it
        qn = node(label("query"), color=THINK, width=2.2, height=0.9, size=24)
        mdl = node(label("model"), color=SOFT, width=2.0, height=0.9, size=26)
        hy = node(label("m7l5_hypothetical_answer"), color=HILITE, width=3.6, height=0.9, size=22)
        rt = node(label("retriever"), color=GOOD, width=2.4, height=0.9, size=24)
        flow = VGroup(qn, mdl, hy, rt).arrange(RIGHT, buff=0.9).move_to(UP * 0.4)
        fit(flow, 12.4)
        arrs = VGroup(*[Arrow(flow[i].get_right(), flow[i + 1].get_left(), buff=0.05, color=GREY_B, stroke_width=4) for i in range(3)])
        with self.say("16.98") as (tr, t):
            self.cue(tr, t, {"en": "closes the gap from the query side", "uz": "bu farqni soʻrov tomonidan yopadi"})
            self.play(FadeIn(qn), run_time=0.5)
            self.cue(tr, t, {"en": "write a hypothetical answer", "uz": "faraziy javob yozishni soʻraymiz"})
            self.play(FadeIn(mdl), FadeIn(arrs[0]), FadeIn(hy), FadeIn(arrs[1]), run_time=1.0)
            self.cue(tr, t, {"en": "retrieve using that text", "uz": "oʻsha matn bilan qidirib topamiz"})
            self.play(FadeIn(rt), FadeIn(arrs[2]), run_time=0.7)
        self.clear_all()

        # 16.99: it does not need to be correct: never shown, never cited
        hy = node(label("m7l5_hypothetical_answer"), color=HILITE, width=4.0, height=1.0, size=26).move_to(UP * 1.0)
        tags = VGroup(*[VGroup(cross(0.14), txt(label(k), size=24)).arrange(RIGHT, buff=0.2) for k in ("m7l5_never_shown", "m7l5_never_cited")]).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(DOWN * 1.0)
        with self.say("16.99") as (tr, t):
            self.play(FadeIn(hy), run_time=0.5)
            self.cue(tr, t, {"en": "never shown to the user", "uz": "foydalanuvchiga hech qachon koʻrsatilmaydi"})
            self.play(FadeIn(tags, lag_ratio=0.4), run_time=0.9)
            self.cue(tr, t, {"en": "no relevance labels at all", "uz": "hech qanday belgilanganlarsiz"})
            self.play(Indicate(hy, color=HILITE), run_time=0.6)
        self.clear_all()

        # 16.100: no recording yet
        fr = DashedVMobject(Rectangle(width=9.0, height=3.0, color=GREY_B, stroke_width=2), num_dashes=60)
        inside = VGroup(txt(label("m7l5_hypothetical_answer"), size=26, color=GREY_B), txt(label("m7l5_ranking"), size=26, color=GREY_B)).arrange(DOWN, buff=0.6)
        with self.say("16.100") as (tr, t):
            self.play(Create(fr), FadeIn(inside), FadeIn(rec(5)), run_time=0.9)
            self.cue(tr, t, {"en": "That run does not exist yet", "uz": "Bunday yurish hali mavjud emas"})
            self.wait(0.4)
        self.clear_all()

        # 16.101: when it hurts: fuse with the original query's ranking
        l1 = VGroup(txt(label("m7l5_hyde"), size=22, color=HILITE), *[chip(str(i), color=HILITE, size=18) for i in (1, 2, 3)]).arrange(DOWN, buff=0.15)
        l2 = VGroup(txt(label("query"), size=22, color=THINK), *[chip(str(i), color=THINK, size=18) for i in (1, 2, 3)]).arrange(DOWN, buff=0.15)
        both = VGroup(l1, l2).arrange(RIGHT, buff=1.2).move_to(LEFT * 3.0 + UP * 0.4)
        fuse = node(label("m7l5_rrf"), color=SOFT, width=2.2, height=0.9, size=26).move_to(RIGHT * 1.0 + UP * 0.4)
        out = VGroup(txt("→", size=22, color=GOOD), *[chip(str(i), color=GOOD, size=18) for i in (1, 2, 3)]).arrange(DOWN, buff=0.15).move_to(RIGHT * 4.5 + UP * 0.4)
        a1 = Arrow(both.get_right(), fuse.get_left(), buff=0.2, color=GREY_B)
        a2 = Arrow(fuse.get_right(), out.get_left(), buff=0.2, color=GREY_B)
        with self.say("16.101") as (tr, t):
            self.cue(tr, t, {"en": "confidently off-topic", "uz": "ishonch bilan mavzudan chetga chiqsa"})
            self.play(FadeIn(l1), run_time=0.6)
            self.cue(tr, t, {"en": "the ranking of the original query", "uz": "asl soʻrovning roʻyxati bilan"})
            self.play(FadeIn(l2), run_time=0.6)
            self.cue(tr, t, {"en": "keeps the upside and caps the downside", "uz": "Bu foydani saqlab qoladi va zararni cheklaydi"})
            self.play(FadeIn(a1), FadeIn(fuse), FadeIn(a2), FadeIn(out), run_time=1.0)
        self.clear_all()


SCENES = ["S16Hyde"]
