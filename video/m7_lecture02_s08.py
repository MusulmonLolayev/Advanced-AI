"""Module 7, Lecture 2, section 8 (Part 0) — injecting the result back. Lines 8.56-8.62.
Numbers: none shown beyond the article numbers of the recorded run (N["q2_fetched"]) and 1182 (N["art_1182_exists"] is
False: the class agent's real observation is produced by running its act())."""
from m7_lecture02_kit import *


class S08Result(Scene7):
    def construct(self):
        self.section_card(8)
        # 56: results carry the identifier of the call they answer
        a_, b_ = N["q2_fetched"]
        calls = VGroup(mono(fill(label("m7l2_scr_call1_fetch"), fetch=FETCH, id=a_), size=22, color=GOOD), mono(fill(label("m7l2_scr_call2_fetch"), fetch=FETCH, id=b_), size=22, color=GOOD)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        replies = VGroup(mono(fill(label("m7l2_scr_call1_reply"), id=a_), size=22, color=GREY_A),
                         mono(fill(label("m7l2_scr_call2_reply"), id=b_), size=22, color=GREY_A)
                         ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        L = VGroup(txt(label("m7_action"), size=26, weight=BOLD, color=GOOD), calls).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        R = VGroup(txt(label("m7_observation"), size=26, weight=BOLD, color=GREY_B), replies).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        both = hypo(fit(VGroup(L, R).arrange(DOWN, aligned_edge=LEFT, buff=0.7), 11.0)).move_to(UP * 0.2)
        with self.say("8.56") as (tr, t):
            self.cue(tr, t, {"uz": "Natija izga yana", "en": "The result enters the trace"})
            self.play(FadeIn(both), run_time=0.9)
            self.cue(tr, t, {"uz": "Bir vaqtda bir nechta", "en": "When several calls"})
            self.play(Indicate(replies[0], color=HILITE), Indicate(calls[0], color=HILITE), run_time=0.8)
            self.play(Indicate(replies[1], color=HILITE), Indicate(calls[1], color=HILITE), run_time=0.8)
        self.clear_all()

        # 57: a value, not a sentence
        good = code([fill(label("m7l2_scr_article_value"), id=FACT["week"])], size=26, color=GOOD)
        sentence = slip(re.split(r"(?<=\.) ", trace("q1_week")["answer"])[0], width=6.0, size=24)      # a recorded sentence
        g = VGroup(txt(label("m7l2_a_value"), size=26, weight=BOLD, color=GOOD), good).arrange(DOWN, buff=0.35)
        s = VGroup(txt(label("m7l2_a_sentence"), size=26, weight=BOLD, color=RLRED), sentence).arrange(DOWN, buff=0.35)
        uses = VGroup(*[chip(w, color=GOOD, size=20) for w in (label("m7l2_checked"), label("m7l2_indexed"), label("m7l2_cited"))]
                      ).arrange(RIGHT, buff=0.3)
        reparse = VGroup(mono(ACTION_PATTERN, size=20, color=RLRED), cross(0.2)).arrange(RIGHT, buff=0.3)
        VGroup(g, uses, s, reparse).arrange(DOWN, buff=0.35).move_to(UP * 0.1)
        with self.say("8.57") as (tr, t):
            self.cue(tr, t, {"uz": "Biz jumla emas, qiymat", "en": "We return a value"})
            self.play(FadeIn(g), run_time=0.7)
            self.cue(tr, t, {"uz": "tekshirish, indekslash", "en": "checked, indexed"})
            self.play(FadeIn(uses), run_time=0.7)
            self.cue(tr, t, {"uz": "«Topdim, chegara", "en": "I found that"})
            self.play(FadeIn(s), run_time=0.6)
            self.cue(tr, t, {"uz": "faqat qaytadan", "en": "can only be parsed"})
            self.play(FadeIn(reparse), run_time=0.5)
        self.clear_all()

        # 58: the result fills the context; return the number and the sentence, not the whole article
        full = Rectangle(width=4.6, height=2.6, stroke_color=RLRED, stroke_width=3)
        full_t = txt(label("m7l2_whole_article"), size=24, color=RLRED).move_to(full)
        small = Rectangle(width=4.6, height=0.6, stroke_color=GOOD, stroke_width=3)
        small_t = txt(label("m7l2_number_sentence"), size=22, color=GOOD).move_to(small)
        a = VGroup(full, full_t)
        b = VGroup(small, small_t)
        VGroup(a, b).arrange(RIGHT, buff=1.4, aligned_edge=DOWN).move_to(UP * 0.1)
        with self.say("8.58") as (tr, t):
            self.cue(tr, t, {"uz": "natija kontekstni", "en": "the result fills the context"})
            self.play(FadeIn(a), run_time=0.7)
            self.play(Indicate(a, color=RLRED, scale_factor=1.05), run_time=0.5)
            self.cue(tr, t, {"uz": "Shuning uchun search vositasi", "en": "That is why search"})
            self.play(FadeIn(b), Indicate(b, color=GOOD), run_time=0.8)
        self.clear_all()

        # 59: an error is a result: the class agent's real reply for an article that does not exist
        reply = class_agent.act(FETCH, FACT["missing"], LAW)
        assert not N["art_1182_exists"] and FACT["missing"] in reply
        c1 = mono(fill(label("m7l2_scr_fetch_1182"), fetch=FETCH, missing=FACT["missing"]), size=28, color=GOOD)
        c2 = VGroup(txt(label("m7_observation"), size=26, weight=BOLD, color=GREY_B), mono(reply, size=26, color=GREY_A)
                    ).arrange(RIGHT, buff=0.4)
        act_row = VGroup(txt(label("m7_action"), size=26, weight=BOLD, color=GOOD), c1).arrange(RIGHT, buff=0.4)
        fit(VGroup(act_row, c2).arrange(DOWN, aligned_edge=LEFT, buff=0.5), 12.0).move_to(UP * 1.2)
        goes_on = VGroup(tick(0.25), txt(label("m7l2_run_goes_on"), size=26, color=GOOD)).arrange(RIGHT, buff=0.3).move_to(DOWN * 0.7)
        exc = VGroup(mono(label("m7l2_scr_raise_exc"), size=26, color=RLRED), cross(0.25), txt(label("run_stops"), size=24, color=RLRED)
                     ).arrange(RIGHT, buff=0.4).move_to(DOWN * 1.7)
        with self.say("8.59") as (tr, t):
            self.cue(tr, t, {"uz": "Xato ham natija", "en": "An error is a result too"})
            self.play(FadeIn(act_row), run_time=0.6)
            self.cue(tr, t, {"uz": "agentimiz «bunday modda", "en": "our agent gets"})
            self.play(FadeIn(c2), run_time=0.7)
            self.play(FadeIn(goes_on), run_time=0.5)
            self.cue(tr, t, {"uz": "Agar istisno yuzaga", "en": "If an exception is raised"})
            self.play(FadeIn(exc), run_time=0.6)
            self.cue(tr, t, {"uz": "Shuning uchun har bir vositada", "en": "every tool needs a failure"})
            self.play(Indicate(c2, color=HILITE, scale_factor=1.03), run_time=0.6)
        self.clear_all()

        # 60: a structured error
        err = code([label("m7l2_scr_error_obj")], size=32, color=HILITE)
        note = txt(label("m7_observation"), size=28, weight=BOLD, color=GREY_B).next_to(err, UP, buff=0.5)
        with self.say("8.60") as (tr, t):
            self.cue(tr, t, {"uz": "xato maydoni bilan", "en": "a reply that comes with an error field"})
            self.play(FadeIn(err), run_time=0.7)
            self.cue(tr, t, {"uz": "model xato deb taniydi", "en": "recognised by the model"})
            self.play(FadeIn(note), Indicate(err, color=RLRED, scale_factor=1.05), run_time=0.6)
        self.clear_all()

        # 61: pause
        card = pause([label("m7l2_pause_nothing_found")])
        with self.say("8.61") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 62: what the schema costs
        cost = code([label("m7l2_scr_q_search")], size=40, color=GOOD)
        price = txt("$", size=64, weight=BOLD, color=HILITE).next_to(cost, RIGHT, buff=0.5)
        with self.say("8.62") as (tr, t):
            self.play(FadeIn(cost), FadeIn(price), run_time=0.8)
        self.clear_all()


SCENES = ["S08Result"]
