"""Module 7, Lecture 3, section 5 (Part 0) — why this matters: ordering is free. Lines 5.30-5.35.
Numbers: N["older_observations"] = 6 (the slide's own wording: not buried under six older observations)."""
from m7_lecture03_kit import *


def block(color, w=1.0, h=0.7):
    return Rectangle(width=w, height=h, stroke_width=0, fill_color=color, fill_opacity=0.9)


def prompt_strip(article_first=False, with_prefix=False):
    """The prompt as blocks: [prefix], six older observations, the retrieved article, the question (article first: before the six)."""
    obs = [block(GREY_D) for _ in range(N["older_observations"])]
    art, q = block(HILITE), block(RLBLUE)
    seq = ([art] + obs if article_first else obs + [art]) + [q]
    if with_prefix:
        seq = [block(FIXED, w=1.6)] + seq
    return VGroup(*seq).arrange(RIGHT, buff=0.08), art, q


class S05Order(Scene7):
    def construct(self):
        self.section_card(5)
        # 5.30: reordering costs no tokens and no model call
        strip, art, q = prompt_strip(article_first=True)
        strip.move_to(UP * 0.4)
        free = VGroup(tick(0.22), txt(label("m7l3_costs_nothing"), size=30, color=GOOD)).arrange(RIGHT, buff=0.25).move_to(DOWN * 1.6)
        with self.say("5.30") as (tr, t):
            self.play(FadeIn(strip), run_time=0.6)
            self.cue(tr, t, {"uz": "Tartibni oʻzgartirish na token, na model chaqiruvini talab qiladi", "en": "Reordering costs no tokens and no model call"})
            self.play(FadeIn(free, lag_ratio=0.4), run_time=0.9)
            self.cue(tr, t, {"uz": "eng arzon usuli", "en": "the cheapest retrieval improvement"})
            self.play(Indicate(art, color=HILITE, scale_factor=1.15), run_time=0.8)
        self.clear_all()

        # 5.31 + 5.32: the article goes next to the question, last; six older observations, not buried
        strip, art, q = prompt_strip(article_first=True)
        strip.move_to(UP * 0.4)
        names = VGroup(txt(label("m7_observation"), size=22, color=GREY_B).next_to(strip[3], UP, buff=0.3),
                       txt(label("m7l3_article"), size=22, color=HILITE).next_to(art, DOWN, buff=0.3),
                       txt(label("m7_question"), size=22, color=RLBLUE).next_to(q, DOWN, buff=0.3))
        with self.say("5.31") as (tr, t):
            self.play(FadeIn(strip), FadeIn(names), run_time=0.8)
            self.cue(tr, t, {"uz": "u javob beradigan savolning yoniga", "en": "next to the question it answers"})
            self.play(Indicate(q, color=RLBLUE, scale_factor=1.15), run_time=0.7)
            self.cue(tr, t, {"uz": "oltita eskiroq kuzatuv", "en": "six older observations"})
            self.play(Indicate(strip[1:7], color=GREY_B, scale_factor=1.05), run_time=0.8)
        final, art2, q2 = prompt_strip(article_first=False)
        final.move_to(strip)
        with self.say("5.32") as (tr, t):
            self.cue(tr, t, {"uz": "moddani oʻsha oltita kuzatuvning boshidan", "en": "we move the provision from the front"})
            self.play(art.animate.move_to(art2), *[strip[i].animate.move_to(final[i - 1]) for i in range(1, 7)], names[1].animate.next_to(art2, UP, buff=0.3), run_time=1.4)
            self.cue(tr, t, {"uz": "faqat uning oʻrni oʻzgardi", "en": "only its position changed"})
            same = VGroup(tick(0.2), txt(label("m7l3_costs_nothing"), size=26, color=GOOD)).arrange(RIGHT, buff=0.2).move_to(DOWN * 1.8)
            self.play(FadeIn(same), run_time=0.6)
        self.clear_all()

        # 5.33: but not the prefix: reordering the front invalidates the cache from that byte on
        strip, art, q = prompt_strip(article_first=False, with_prefix=True)
        strip.move_to(UP * 0.4)
        prefix = strip[0]
        lock = VGroup(Arrow(prefix.get_bottom() + DOWN * 0.2, prefix.get_bottom() + DOWN * 1.2, color=RLRED, buff=0), cross(0.22)).arrange(RIGHT, buff=0.2)
        lock.next_to(prefix, DOWN, buff=0.3)
        lost = txt(label("m7_cache_lost"), size=26, color=RLRED).next_to(lock, RIGHT, buff=0.4)
        with self.say("5.33") as (tr, t):
            self.play(FadeIn(strip), run_time=0.6)
            self.cue(tr, t, {"uz": "boshiga yaqin joydagi biror narsaning tartibini oʻzgartirsak", "en": "reordering anything near the front"})
            self.play(FadeIn(lock), run_time=0.7)
            self.cue(tr, t, {"uz": "kesh oʻsha baytdan boshlab yaroqsiz", "en": "invalidates the cache"})
            self.play(FadeIn(lost), VGroup(*strip[1:]).animate.set_color(RLRED), run_time=0.8)
            self.cue(tr, t, {"uz": "oʻz joyida qoladi", "en": "stay where they are"})
            self.play(Indicate(prefix, color=FIXED, scale_factor=1.1), run_time=0.7)
        self.clear_all()

        # 5.34: the two rules never collide
        r1 = VGroup(chip(label("m7l3_rule_order"), color=HILITE, size=26), tick(0.22)).arrange(RIGHT, buff=0.3)
        r2 = VGroup(chip(label("m7l3_rule_prefix"), color=FIXED, size=26), tick(0.22)).arrange(RIGHT, buff=0.3)
        rules = VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(UP * 0.8)
        strip, art, q = prompt_strip(article_first=False, with_prefix=True)
        strip.move_to(DOWN * 1.4)
        with self.say("5.34") as (tr, t):
            self.cue(tr, t, {"uz": "Bu ikki qoida hech qachon bir-biriga zid keladimi", "en": "Do these two rules ever collide"})
            self.play(FadeIn(rules, lag_ratio=0.3), run_time=0.9)
            self.cue(tr, t, {"uz": "allaqachon oxirida turibdi", "en": "already at the end"})
            self.play(FadeIn(strip), Indicate(art, color=HILITE, scale_factor=1.15), run_time=0.9)
        self.clear_all()

        # 5.35: the window is nearly full: we must make room
        bar = seg_bar([(N["fixed_part"], FIXED), (N["last_sent_uncapped"] - N["fixed_part"], TRACE)], width=10.0, height=0.8).move_to(UP * 0.4)
        room = chip(label("m7l3_make_room"), color=HILITE, size=32).move_to(DOWN * 1.3)
        with self.say("5.35") as (tr, t):
            self.cue(tr, t, {"uz": "tartib bepul", "en": "ordering is free"})
            self.play(FadeIn(bar), run_time=0.6)
            self.cue(tr, t, {"uz": "deyarli toʻladi", "en": "nearly full"})
            self.play(bar[2].animate.set_color(RLRED), run_time=0.7)
            self.cue(tr, t, {"uz": "joy boʻshatishga toʻgʻri keladi", "en": "we have to make room"})
            self.play(FadeIn(room, shift=UP * 0.2), run_time=0.6)
        self.clear_all()


SCENES = ["S05Order"]
