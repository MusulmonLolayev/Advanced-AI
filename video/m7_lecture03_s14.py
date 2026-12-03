"""Module 7, Lecture 3, section 14 (Part 1) — retrieved memory or trained-in memory. Lines 14.93-14.98.
Numbers: N["q2_cited_no_tools"] ["182", "183"] and N["q2_cited_with_tools"] ["182", "415"] (recorded runs traces/q2_under18_notools.json and
q2_under18.json, asserted in test_l03.py and agents/class_agent/test_class_agent.py): the first lecture's citations."""
from m7_lecture03_kit import *


def two_cards(retrieved_rows=0, trained_rows=0):
    """The two ways to make a model know something, each a framed card with up to three rows (words only)."""
    def card(key, color, rows):
        head = txt(key, size=28, weight=BOLD, color=color)
        body = VGroup(*[txt(r, size=22) for r in rows]).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        g = VGroup(head, body).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        fr = SurroundingRectangle(g, buff=0.35, corner_radius=0.12, color=color, stroke_width=3)
        return VGroup(fr, head, body)
    a = card(label("m7l3_retrieved"), GOOD, [label("m7l3_r1"), label("m7l3_r2"), label("m7l3_r3")])
    b = card(label("m7l3_trained_in"), RLBLUE, [label("m7l3_t1"), label("m7l3_t2"), label("m7l3_t3")])
    VGroup(a, b).arrange(RIGHT, buff=0.6, aligned_edge=UP).move_to(UP * 0.2)
    return a, b


class S14Retrieved(Scene7):
    def construct(self):
        self.section_card(14)
        a, b = two_cards()
        # 14.93: a second way: the weights
        weights = chip(label("weights"), color=RLBLUE, size=30).move_to(DOWN * 2.6)
        with self.say("14.93") as (tr, t):
            self.cue(tr, t, {"uz": "uni vaznlarga joylash", "en": "put it in the weights"})
            self.play(FadeIn(VGroup(b[0], b[1])), FadeIn(weights), run_time=0.9)
            self.cue(tr, t, {"uz": "narxlar tuzilishi butunlay boshqacha", "en": "a very different cost profile"})
            self.play(FadeIn(VGroup(a[0], a[1])), run_time=0.8)
        # 14.94-14.95: the rows of each card
        with self.say("14.94") as (tr, t):
            self.cue(tr, t, {"uz": "biz omborga yozgan zahotiyoq yangilanadi", "en": "updated the instant we write"})
            self.play(FadeIn(a[2][0]), run_time=0.6)
            self.cue(tr, t, {"uz": "u olingan parchagacha kuzatib borish mumkin", "en": "traced to the passage"})
            self.play(FadeIn(a[2][1]), run_time=0.6)
            self.cue(tr, t, {"uz": "bitta qidiruv", "en": "It costs a lookup"})
            self.play(FadeIn(a[2][2]), run_time=0.6)
        with self.say("14.95") as (tr, t):
            self.cue(tr, t, {"uz": "qidirib topishni talab qilmaydi", "en": "needs no retrieval"})
            self.play(FadeIn(b[2][0]), run_time=0.6)
            self.cue(tr, t, {"uz": "yana bir marta oʻqitish kerak", "en": "another training run"})
            self.play(FadeIn(b[2][1]), run_time=0.6)
            self.cue(tr, t, {"uz": "havola qilsa boʻladigan hech narsa qolmaydi", "en": "nothing to point at"})
            self.play(FadeIn(b[2][2]), run_time=0.6)
        self.clear_all()

        # 14.96: the cost, as recorded in the first lecture: without tools the model cited 183 from its weights; with tools 415
        # Labor Code: without tools [Art. 183] from its weights, with tools [Art. 415]; UK: without tools [WTR 5] (a repealed paragraph),
        # with tools only provisions the agent had fetched (WTR 2, 4, 5A)
        def cites(nums, bad=(), good=()):
            return VGroup(*[mono(mark(n), size=26, color=RLRED if n in bad else GOOD if n in good else GREY_A) for n in nums]).arrange(RIGHT, buff=0.4)
        BAD, GOODS = (("WTR 5",), tuple(N["q2_cited_with_tools"])) if UK else (("183",), ("415",))
        assert all(b in N["q2_cited_no_tools"] and b not in N["q2_cited_with_tools"] for b in BAD) and all(g in N["q2_cited_with_tools"] for g in GOODS)
        no_t = VGroup(txt(label("m7_no_tools"), size=26, weight=BOLD, color=HILITE), cites(N["q2_cited_no_tools"], bad=BAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        with_t = VGroup(txt(label("m7_with_tools"), size=26, weight=BOLD, color=GOOD), cites(N["q2_cited_with_tools"], good=GOODS)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        both = VGroup(no_t, with_t).arrange(RIGHT, buff=1.5, aligned_edge=UP).move_to(UP * 0.5)
        fit(both, 11.6)                                    # the UK rows (four + three marks) are wider than the Labor Code's two + two
        src = VGroup(txt(label("m7l3_from_weights"), size=22, color=RLRED).next_to(no_t, DOWN, buff=0.4).align_to(no_t, LEFT),
                     txt(label("m7l3_from_corpus"), size=22, color=GOOD).next_to(with_t, DOWN, buff=0.4).align_to(with_t, LEFT))
        with self.say("14.96") as (tr, t):
            self.play(FadeIn(txt(label("m7_real_run"), size=20, color=GREY_B).to_edge(UP, buff=SAFE + 0.3)), run_time=0.4)
            self.cue(tr, t, {"uz": "vositasiz model", "en": "the model without tools"})
            self.play(FadeIn(no_t), FadeIn(src[0]), run_time=0.9)
            self.cue(tr, t, {"uz": "Korpusni oʻqigan agent", "en": "the agent that read the provisions"})
            self.play(FadeIn(with_t), FadeIn(src[1]), run_time=0.9)
        self.clear_all()

        # 14.97: the capstone must cite an article identifier: a weight cannot be cited
        slot = mono("[WTR ?]" if UK else "[Art. ?]", size=40, color=HILITE).move_to(LEFT * 3.0 + UP * 0.5)
        weight = VGroup(chip(label("weights"), color=RLBLUE, size=28), cross(0.26)).arrange(RIGHT, buff=0.3).move_to(RIGHT * 3.0 + UP * 0.5)
        brief = mono("article_id", size=28, color=GREY_B).move_to(DOWN * 1.5)
        with self.say("14.97") as (tr, t):
            self.cue(tr, t, {"uz": "kurs loyihasi modda identifikatoriga havola qilishi shart", "en": "the capstone must cite a provision identifier"})
            self.play(FadeIn(slot), FadeIn(brief), run_time=0.8)
            self.cue(tr, t, {"uz": "Vaznga esa havola qilib boʻlmaydi", "en": "we cannot cite a weight"})
            self.play(FadeIn(weight), run_time=0.7)
        self.clear_all()

        # 14.98: behave -> fine-tuning, assert -> retrieval
        r1 = VGroup(txt(label("m7l3_behave"), size=30), txt("→", size=36), chip(label("m7l3_fine_tuning"), color=RLBLUE, size=28)).arrange(RIGHT, buff=0.4)
        r2 = VGroup(txt(label("m7l3_assert"), size=30), txt("→", size=36), chip(label("retrieval"), color=GOOD, size=28)).arrange(RIGHT, buff=0.4)
        rows = VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to(UP * 0.3)
        with self.say("14.98") as (tr, t):
            self.cue(tr, t, {"uz": "agentga oʻzini qanday tutishni oʻrgatish", "en": "teach the agent to behave"})
            self.play(FadeIn(r1), run_time=0.8)
            self.cue(tr, t, {"uz": "daʼvo qilishga tayyor boʻlgan har qanday bilim", "en": "anything it is willing to assert"})
            self.play(FadeIn(r2), run_time=0.8)
        self.clear_all()


SCENES = ["S14Retrieved"]
