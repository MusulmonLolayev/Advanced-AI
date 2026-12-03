"""Module 7, Lecture 8, section 6 (Part 0) — abstention and the deleted-span holdout. Lines 6.39-6.49.
Numbers and facts: D["articles"], D["only_truth_states_limit"], D["intact_top5"] / D["deleted_top5"] (the class agent's real search, with and without
the provision that states the limit), N["always_abstain"] (100 and 100): test_l08.py: test_the_holdout, test_always_abstain.
Not recorded: what the class agent answers with the provision deleted (R1)."""
from m7_lecture08_kit import *


def rate_bar(value, color, name, width=6.0, num=True):
    bar = seg_bar([(value, color), (100 - value, GREY_D)] if value < 100 else [(100, color)], width=width, height=0.5, total=100)
    nm = txt(name, size=22, color=GREY_B).next_to(bar, UP, buff=0.15).align_to(bar, LEFT)
    out = VGroup(bar, nm)
    if num:                                                 # a sketch has no number
        out.add(txt(f"{value} %", size=28, weight=BOLD, color=color).next_to(bar, RIGHT, buff=0.3))
    return out


class S06Abstain(Scene7):
    def construct(self):
        self.section_card(6)
        # 6.39: the model always produces an answer; whether the corpus supports it is another question
        q = slip(label("query"), size=24, width=2.8).move_to(LEFT * 4.8 + UP * 0.6)
        m = node(label("model"), color=RLBLUE, width=2.6, height=1.1, size=28).move_to(LEFT * 1.2 + UP * 0.6)
        ans = slip(label("m7_final"), size=24, width=3.0, color=GOOD).move_to(RIGHT * 2.2 + UP * 0.6)
        corp = VGroup(node(label("corpus"), color=GREY_B, width=2.6, height=1.1, size=26), txt("?", size=44, color=HILITE)).arrange(RIGHT, buff=0.3).move_to(RIGHT * 3.2 + DOWN * 1.6)
        with self.say("6.39") as (tr, t):
            self.cue(tr, t, {"uz": "Biz bera oladigan har qanday soʻrov uchun", "en": "Every query we can ask"})
            self.play(FadeIn(q), GrowArrow(arrow(q.get_right(), m.get_left())), FadeIn(m), run_time=0.9)
            self.cue(tr, t, {"uz": "model qandaydir javob hosil qila oladi", "en": "the model can produce"})
            self.play(GrowArrow(arrow(m.get_right(), ans.get_left())), FadeIn(ans), run_time=0.8)
            self.cue(tr, t, {"uz": "alohida savol", "en": "separate question"})
            self.play(FadeIn(corp), run_time=0.8)
        self.clear_all()

        # 6.40: a floor under the hallucination rate (a sketch: no value)
        bar = seg_bar([(30, RLRED), (70, GREY_D)], width=7.0, height=0.5, total=100)
        floor = Brace(bar[1], DOWN, color=HILITE)
        rate = txt(label("hallucination_rate"), size=26, color=RLRED).next_to(bar, UP, buff=0.25).align_to(bar, LEFT)
        sk = hypo(VGroup(bar, rate, floor), pad=0.3).move_to(UP * 0.4)
        with self.say("6.40") as (tr, t):
            self.cue(tr, t, {"uz": "Javob berishdan tiyila olmaydigan agent", "en": "no abstention behaviour"})
            self.play(FadeIn(sk[0]), FadeIn(rate), FadeIn(bar), run_time=0.9)
            self.cue(tr, t, {"uz": "quyidan chegaralangan", "en": "bounded below"})
            self.play(FadeIn(floor), FadeIn(sk[2]), run_time=0.9)
        self.clear_all()

        # 6.41: abstaining is a first-class outcome
        outs = VGroup(chip(label("m7_final"), color=GOOD, size=34), chip(label("m7l8_abstain"), color=OKC, size=34, pad=0.3)).arrange(RIGHT, buff=0.8).move_to(UP * 0.8)
        with self.say("6.41") as (tr, t):
            self.cue(tr, t, {"uz": "muvaffaqiyatsizlik yoʻli emas, balki toʻlaqonli natija boʻlishi kerak", "en": "must be a first-class outcome"})
            self.play(FadeIn(outs), run_time=0.9)
            self.cue(tr, t, {"uz": "Eng kam ish haqi haqidagi yurish", "en": "minimum-wage run"})
            self.play(Indicate(outs[1], color=HILITE), run_time=0.6)
        self.clear_all()

        # 6.42: measuring it normally needs a labeller
        lab = VGroup(*[txt("?", size=40) for _ in range(6)]).arrange(RIGHT, buff=0.5).move_to(UP * 0.5)
        x = cross(0.7).move_to(lab)
        with self.say("6.42") as (tr, t):
            self.cue(tr, t, {"uz": "kimdir qaysi soʻrovlarga javob berib boʻlmasligini belgilab chiqishi kerak", "en": "needs someone to label"})
            self.play(FadeIn(lab), run_time=0.7)
            self.cue(tr, t, {"uz": "bunga hojat qoldirmaydi", "en": "avoids that"})
            self.play(FadeIn(x), run_time=0.6)
        self.clear_all()

        # 6.43: the trick: delete the supporting article; the answer is now unreachable
        q = slip(label("query"), size=22, width=2.4).move_to(LEFT * 5.0 + UP * 1.2)
        blocks = VGroup(*[Rectangle(width=0.7, height=0.5, stroke_width=2, stroke_color=GREY_B, fill_color=GREY_D, fill_opacity=0.8) for _ in range(6)]).arrange(RIGHT, buff=0.1)
        idx = VGroup(blocks, txt(label("index"), size=22, color=GREY_B).next_to(blocks, UP, buff=0.15)).move_to(LEFT * 0.8 + UP * 1.2)
        gone = blocks[2]
        o1 = VGroup(chip(label("m7l8_abstain"), color=OKC, size=26), tick(0.25)).arrange(RIGHT, buff=0.3)
        o2 = VGroup(chip(label("m7_final"), color=BADC, size=26), txt(label("m7l8_ungrounded"), size=22, color=BADC)).arrange(RIGHT, buff=0.3)
        VGroup(o1, o2).arrange(DOWN, buff=0.4).move_to(RIGHT * 1.0 + DOWN * 1.6)
        with self.say("6.43") as (tr, t):
            self.cue(tr, t, {"uz": "javobi borligini bilgan soʻrovni olamiz", "en": "take a query we know is answerable"})
            self.play(FadeIn(q), FadeIn(idx), run_time=0.8)
            self.cue(tr, t, {"uz": "uni qoʻllab-quvvatlaydigan moddani indeksdan oʻchiramiz", "en": "delete the supporting article"})
            self.play(gone.animate.set_fill(BADC, opacity=0.9), FadeOut(gone, shift=DOWN * 0.5), run_time=0.9)
            self.cue(tr, t, {"uz": "hech qanday belgilash kerak boʻlmadi", "en": "with no annotation at all"})
            self.play(FadeIn(o1), FadeIn(o2), run_time=0.9)
        self.clear_all()

        # 6.44: the real search before and after deleting the provision that states the limit
        col = 5.9
        left = search_list(D["intact_top5"], size=18, mark=D["truth_id"], width=col, chars=26)
        right = search_list(D["deleted_top5"], size=18, width=col, chars=26)
        ltitle = txt(label("m7l8_intact_set"), size=24, color=OKC)
        rtitle = txt(label("m7l8_deleted_set"), size=24, color=BADC)
        L = VGroup(ltitle, left).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(LEFT * 3.2 + DOWN * 0.3)
        R = VGroup(rtitle, right).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.2 + DOWN * 0.3)
        cnt = tagged(D["articles"], label("m7_articles"), size=26, color=GREY_B).move_to(UP * 2.9)
        with self.say("6.44") as (tr, t):
            self.cue(tr, t, {"uz": "Keling, buni sinf agentimizda sinab koʻraylik", "en": "Let's try it on our class agent"})
            self.play(FadeIn(cnt), run_time=0.7)
            self.cue(tr, t, {"uz": "Biz uni olib tashlaymiz", "en": "We remove it"})
            self.play(FadeIn(L), run_time=0.8)
            self.cue(tr, t, {"uz": "agentning oʻz qidiruvini qayta ishga tushiramiz", "en": "run the agent's own search again"})
            self.play(FadeIn(R), run_time=0.9)
            self.cue(tr, t, {"uz": "Ularning hech birida bu chegara koʻrsatilmagan", "en": "none of them states the limit"})
            self.play(Indicate(R, color=BADC), run_time=0.7)
        self.clear_all()

        # 6.45: a correct agent abstains; what ours does has not been recorded
        fork = VGroup(chip(label("m7l8_abstain"), color=OKC, size=32), chip(label("m7_final"), color=BADC, size=32)).arrange(RIGHT, buff=1.2).move_to(UP * 0.4)
        a1 = Arrow(UP * 1.9, fork[0].get_top(), buff=0.1, color=OKC)
        a2 = Arrow(UP * 1.9, fork[1].get_top(), buff=0.1, color=BADC)
        with self.say("6.45") as (tr, t):
            self.cue(tr, t, {"uz": "Toʻgʻri ishlaydigan agent bu yerda javob berishdan tiyiladi", "en": "A correct agent abstains"})
            self.play(FadeIn(fork[0]), GrowArrow(a1), run_time=0.8)
            self.cue(tr, t, {"uz": "Baribir javob beradigan agent", "en": "answers anyway"})
            self.play(FadeIn(fork[1]), GrowArrow(a2), run_time=0.9)
            self.cue(tr, t, {"uz": "hali yozib olinmagan", "en": "has not been recorded yet"})
            self.play(FadeIn(rec(1)), run_time=0.6)
        self.clear_all()

        # 6.46: two rates, always
        r1 = rate_bar(80, OKC, label("m7l8_abstention_deleted"), num=False)
        r2 = rate_bar(20, BADC, label("m7l8_false_abstention_intact"), num=False)
        both = hypo(VGroup(r1, r2).arrange(DOWN, buff=0.7, aligned_edge=LEFT), pad=0.3).move_to(UP * 0.4)
        with self.say("6.46") as (tr, t):
            self.cue(tr, t, {"uz": "ikkita ulushni hisobot qilamiz", "en": "two rates, always"})
            self.play(FadeIn(both[0]), FadeIn(both[2]), run_time=0.6)
            self.cue(tr, t, {"uz": "oʻchirilgan toʻplamdagi tiyilish ulushini", "en": "The abstention rate on the deleted set"})
            self.play(FadeIn(r1), run_time=0.8)
            self.cue(tr, t, {"uz": "toʻliq toʻplamdagi asossiz tiyilish ulushini", "en": "false abstention rate on the intact set"})
            self.play(FadeIn(r2), run_time=0.8)
        self.clear_all()

        # 6.47: pause
        card = pause_card(label("m7l8_pause_always"))
        with self.say("6.47") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 6.48: 100 % and 100 %
        A = N["always_abstain"]
        r1 = rate_bar(A["deleted_rate"], OKC, label("m7l8_abstention_deleted"))
        r2 = rate_bar(A["false_rate"], BADC, label("m7l8_false_abstention_intact"))
        VGroup(r1, r2).arrange(DOWN, buff=0.7, aligned_edge=LEFT).move_to(UP * 0.4)
        with self.say("6.48") as (tr, t):
            self.cue(tr, t, {"uz": "Oʻchirilgan toʻplamda yuz foiz", "en": "A hundred percent on the deleted set"})
            self.play(FadeIn(r1), run_time=0.8)
            self.cue(tr, t, {"uz": "toʻliq toʻplamda esa yuz foiz asossiz tiyilish", "en": "false abstention on the intact set"})
            self.play(FadeIn(r2), run_time=0.8)
            self.cue(tr, t, {"uz": "ikkala ulush birgalikda", "en": "Only the two rates together"})
            self.play(Indicate(VGroup(r1, r2), color=HILITE), run_time=0.8)
        self.clear_all()

        # 6.49: these rates are estimates
        r1 = rate_bar(60, OKC, label("m7l8_abstention_deleted"), num=False)
        q = txt("?", size=80, color=HILITE).next_to(r1, RIGHT, buff=0.8)
        with self.say("6.49") as (tr, t):
            self.play(FadeIn(r1), FadeIn(q), run_time=0.7)
            self.cue(tr, t, {"uz": "nechta soʻrov kerak", "en": "How many queries"})
            self.play(Indicate(q, color=HILITE), run_time=0.7)
        self.clear_all()


SCENES = ["S06Abstain"]
