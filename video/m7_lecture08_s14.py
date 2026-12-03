"""Module 7, Lecture 8, section 14 (Part 1) — tool misuse and the security boundary, sandboxing. Lines 14.94-14.101.
Facts: D["unknown_reply"] (the class agent's real reply to an action it does not have), N["capped_turns"] / N["uncapped_turns"] / N["cap_tokens"]
(Lecture 3's tested 62 and 11 turns at a cap of 500 tokens): test_l08.py: test_the_defences."""
from m7_lecture08_kit import *


def sandbox(width=4.6, height=3.0):
    box_ = DashedVMobject(Rectangle(width=width, height=height, color=HILITE, stroke_width=4), num_dashes=40)
    name = txt(label("m7l8_sandbox"), size=24, color=HILITE).next_to(box_, UP, buff=0.1).align_to(box_, LEFT)
    code = node("code", color=RLBLUE, width=2.4, height=0.8, size=22).move_to(box_.get_center() + UP * 0.7)
    return VGroup(box_, name, code)


class S14Boundary(Scene7):
    def construct(self):
        self.section_card(14)
        # 14.94: the boundary
        m = node(label("model"), color=RLBLUE, width=2.4, height=1.0, size=26).move_to(LEFT * 4.2 + UP * 0.6)
        c = node(label("m7_our_code"), color=GOOD, width=2.8, height=1.0, size=26).move_to(RIGHT * 3.8 + UP * 0.6)
        bl = DashedLine(UP * 2.0, DOWN * 0.8, color=HILITE, stroke_width=4).move_to([-0.2, 0.6, 0])
        req = arrow(m.get_right(), c.get_left())
        rq = txt(label("m7_request"), size=22, color=GREY_B).next_to(req, UP, buff=0.5)
        bn = txt(label("m7_boundary"), size=24, color=HILITE).next_to(bl, DOWN, buff=0.15)
        with self.say("14.94") as (tr, t):
            self.cue(tr, t, {"uz": "model soʻrov yuboradi", "en": "the model emits a request"})
            self.play(FadeIn(m), GrowArrow(req), FadeIn(rq), run_time=0.9)
            self.cue(tr, t, {"uz": "kodimiz hal qiladi", "en": "our code decides"})
            self.play(FadeIn(c), run_time=0.7)
            self.cue(tr, t, {"uz": "shu chiziq buzilmasligiga", "en": "that line holding"})
            self.play(Create(bl), FadeIn(bn), run_time=0.9)
        self.clear_all()

        # 14.95: executed as written: the boundary is gone
        m = node(label("model"), color=RLBLUE, width=2.4, height=1.0, size=26).move_to(LEFT * 4.2 + UP * 0.6)
        sh = node("sh", color=BADC, width=2.8, height=1.0, size=26).move_to(RIGHT * 3.8 + UP * 0.6)
        req = arrow(m.get_right(), sh.get_left(), color=BADC)
        bl = DashedLine(UP * 2.0, DOWN * 0.8, color=HILITE, stroke_width=4).move_to([-0.2, 0.6, 0])
        x = cross(0.5).move_to(bl.get_center())
        with self.say("14.95") as (tr, t):
            self.play(FadeIn(m), FadeIn(bl), run_time=0.6)
            self.cue(tr, t, {"uz": "talqin qilinsa, hech qachon yozilganicha bajarilmasa", "en": "interpreted, never executed as written"})
            self.play(FadeIn(sh), GrowArrow(req), run_time=0.8)
            self.cue(tr, t, {"uz": "chegara yoʻqoladi", "en": "erases the boundary"})
            self.play(FadeIn(x), FadeOut(bl), run_time=0.8)
        self.clear_all()

        # 14.96: the real thing: an action the class agent does not have
        asked = f"{C.ASKED_UNKNOWN[0]}[{C.ASKED_UNKNOWN[1]}]"
        ask = VGroup(txt(label("model"), size=22, color=HEAD_BLUE), mono(asked, size=26)).arrange(RIGHT, buff=0.4).move_to(UP * 1.6)
        rep = mono(wrapped(D["unknown_reply"], 44), size=24, color=HILITE)
        repc = VGroup(SurroundingRectangle(rep, buff=0.3, corner_radius=0.1, color=GOOD, stroke_width=3), rep).move_to(DOWN * 0.4)
        nr = cross(0.4).move_to(DOWN * 2.3)
        with self.say("14.96") as (tr, t):
            self.cue(tr, t, {"uz": "unda yoʻq boʻlgan hisoblash harakatini", "en": "an action it does not have"})
            self.play(FadeIn(ask), run_time=0.8)
            self.cue(tr, t, {"uz": "kodimiz shunday javob beradi", "en": "our code answers"})
            self.play(FadeIn(repc), run_time=0.9)
            self.cue(tr, t, {"uz": "Hech narsa ishga tushmaydi", "en": "Nothing runs"})
            self.play(FadeIn(nr), run_time=0.7)
        self.clear_all()

        # 14.97: grade tools by what they can undo
        rows = VGroup(*[chip(label(k), color=c_, size=28) for k, c_ in (("m7l8_t_retrieval", OKC), ("m7l8_t_post", HILITE), ("m7l8_t_code", BADC))]).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(UP * 0.4)
        with self.say("14.97") as (tr, t):
            self.cue(tr, t, {"uz": "qilgan ishini qaytarib boʻlish-boʻlmasligiga qarab", "en": "what they can undo"})
            self.play(FadeIn(rows[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "Eych-ti-ti-pi post soʻrovi unday emas", "en": "An HTTP post is not"})
            self.play(FadeIn(rows[1]), run_time=0.7)
            self.cue(tr, t, {"uz": "cheksiz vakolat bilan barobar", "en": "Code execution is a blank cheque"})
            self.play(FadeIn(rows[2]), run_time=0.7)
        self.clear_all()

        # 14.98: least tool
        box_ = actions_box().move_to(UP * 0.8)
        py = chip("python", color=BADC, size=26).move_to(DOWN * 1.0)
        no = cross(0.4).move_to(py)
        with self.say("14.98") as (tr, t):
            self.cue(tr, t, {"uz": "Eng kam vosita tamoyili shunday", "en": "The principle of least tool"})
            self.play(FadeIn(box_), run_time=0.8)
            self.cue(tr, t, {"uz": "harakatlar fazosiga python ni qoʻshmaymiz", "en": "we do not put python in the action space"})
            self.play(FadeIn(py), FadeIn(no), run_time=0.8)
            self.cue(tr, t, {"uz": "biz hech qachon bermagan imkoniyatdan", "en": "never granted"})
            self.play(Indicate(box_, color=HILITE), run_time=0.7)
        self.clear_all()

        # 14.99: the code is hostile: the sandbox, no network
        sb = sandbox().move_to(LEFT * 2.0 + DOWN * 0.1)
        out = chip("http", color=GREY_B, size=22).move_to(RIGHT * 4.2 + UP * 0.6)
        ar = Arrow(sb[0].get_right() + LEFT * 0.4 + UP * 0.7, out.get_left(), buff=0.1, color=BADC)
        nonet = VGroup(cross(0.3), txt(label("m7l8_no_network"), size=24, color=OKC)).arrange(RIGHT, buff=0.3).move_to(RIGHT * 3.6 + DOWN * 1.0)
        with self.say("14.99") as (tr, t):
            self.cue(tr, t, {"uz": "bu kodni zararli deb faraz qilamiz", "en": "assume the code is hostile"})
            self.play(FadeIn(sb), run_time=0.9)
            self.cue(tr, t, {"uz": "hujumchi yetib bora olishida", "en": "reachable by an attacker"})
            self.play(Indicate(sb[2], color=BADC), run_time=0.7)
            self.cue(tr, t, {"uz": "sukut boʻyicha unda tarmoq boʻlmaydi", "en": "no network by default"})
            self.play(FadeIn(out), GrowArrow(ar), FadeIn(nonet), run_time=0.9)
        self.clear_all()

        # 14.100: the other limits
        sb = sandbox().move_to(LEFT * 3.0 + DOWN * 0.1)
        lims = VGroup(*[txt(label(k), size=24, color=OKC) for k in ("m7l8_no_network", "m7l8_no_credentials", "m7l8_read_only_fs", "m7l8_cpu_mem_time")]).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.4 + UP * 0.2)
        with self.say("14.100") as (tr, t):
            self.play(FadeIn(sb), run_time=0.5)
            self.cue(tr, t, {"uz": "hech qanday maxfiy kirish kaliti boʻlmaydi", "en": "no credentials in the environment"})
            self.play(FadeIn(lims[:2], lag_ratio=0.4), run_time=0.8)
            self.cue(tr, t, {"uz": "butun fayl tizimi faqat oʻqish uchun", "en": "a read-only filesystem"})
            self.play(FadeIn(lims[2]), run_time=0.6)
            self.cue(tr, t, {"uz": "protsessor, xotira va umumiy vaqtga", "en": "hard limits on processor"})
            self.play(FadeIn(lims[3]), run_time=0.6)
        self.clear_all()

        # 14.101: cap the output: Lecture 3's 500 tokens bought 62 turns instead of 11
        sb = sandbox(width=3.8, height=2.2).move_to(LEFT * 4.0 + UP * 1.4)
        capd = chip(label("m7l8_capped_output"), color=GOOD, size=22).move_to(LEFT * 0.4 + UP * 1.4)
        ar = arrow(sb[0].get_right(), capd.get_left())
        total = N["capped_turns"]
        b1 = seg_bar([(N["uncapped_turns"], GREY_B)], width=8.0 * N["uncapped_turns"] / total, height=0.45, total=N["uncapped_turns"])
        b2 = seg_bar([(N["capped_turns"], OKC)], width=8.0, height=0.45, total=N["capped_turns"])
        r1 = VGroup(b1, txt(str(N["uncapped_turns"]), size=28, weight=BOLD, color=HILITE).next_to(b1, RIGHT, buff=0.25))
        r2 = VGroup(b2, txt(str(N["capped_turns"]), size=28, weight=BOLD, color=HILITE).next_to(b2, RIGHT, buff=0.25))
        bars = VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(DOWN * 1.5 + LEFT * 0.8)
        cap = txt(str(N["cap_tokens"]), size=24, color=GREY_B).move_to(DOWN * 2.9)
        with self.say("14.101") as (tr, t):
            self.cue(tr, t, {"uz": "Va chiqishni cheklaymiz", "en": "we cap the output"})
            self.play(FadeIn(sb), GrowArrow(ar), FadeIn(capd), run_time=0.9)
            self.cue(tr, t, {"uz": "xizmatni ishdan chiqarish hujumiga aylanadi", "en": "denial of service on our own token budget"})
            self.play(Indicate(capd, color=BADC), run_time=0.7)
            self.cue(tr, t, {"uz": "Uchinchi maʼruzada", "en": "In the third lecture"})
            self.play(FadeIn(cap), run_time=0.5)
            self.cue(tr, t, {"uz": "oltmish ikki navbat", "en": "sixty-two turns instead of eleven"})
            self.play(FadeIn(bars, lag_ratio=0.5), run_time=1.2)
        self.clear_all()


SCENES = ["S14Boundary"]
