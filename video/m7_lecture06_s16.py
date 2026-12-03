"""Module 7, Lecture 6, section 16 (Part 1) — what late interaction costs. Lines 16.83-16.89.
Numbers: N["project_articles"] 7,368, N["project_words"] 971,000, N["words_per_article"] 132, N["dim"] 1,024, N["bytes"] 2, N["article_mb"] 15, N["tokens_per_word"] 1.4,
N["tokens_millions"] 1.4, N["token_gb"] 2.8, N["ratio"] 185; the pause N["dim_pause"] 2,048 -> N["article_mb_pause"] 30, N["token_gb_pause"] 5.6, N["ratio_pause"] 185.
All recomputed in test_l06.py; the 1.4 tokens per word is the input the slide's 1.4 million / 2.8 GB / 185 times imply (see the narration header)."""
from m7_lecture06_kit import *

SIDE = 0.2                                      # the 15 MB block's side on screen; the other block's area is N["ratio"] times larger


def blocks(scale=1.0):
    small = Square(SIDE * scale, stroke_width=0, fill_color=GOOD, fill_opacity=0.9)
    big = Square(SIDE * scale * math.sqrt(N["ratio"]), stroke_width=0, fill_color=RLRED, fill_opacity=0.8)
    return small, big


class S16Cost(Scene7):
    def construct(self):
        self.section_card(16)
        # 16.83: the corpus: articles, words, words per article
        rows = calc([f"{tok(N['project_articles'])}  {label('articles')}", f"{tok(N['project_words'])}  {label('words')}",
                     f"{tok(N['project_words'])} / {tok(N['project_articles'])} ≈ {N['words_per_article']}  {label('m7l6_words_per_article')}"], size=34).move_to(UP * 0.2)
        with self.say("16.83") as (tr, t):
            self.cue(tr, t, {"uz": "yetti ming uch yuz oltmish sakkizta modda", "en": "seven thousand three hundred sixty-eight articles"})
            self.play(FadeIn(rows[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "toʻqqiz yuz yetmish bir ming soʻz", "en": "nine hundred seventy-one thousand words"})
            self.play(FadeIn(rows[1]), run_time=0.7)
            self.cue(tr, t, {"uz": "bir yuz oʻttiz ikki soʻzdan", "en": "one hundred thirty-two words per article"})
            self.play(FadeIn(rows[2]), run_time=0.8)
        self.clear_all()

        # 16.84: one vector per article
        eq = txt(f"{tok(N['project_articles'])} × {tok(N['dim'])} × {N['bytes']}  ≈  {N['article_mb']}  {NAME['scr_mb']}", size=34).move_to(UP * 1.2)
        small, _ = blocks()
        small.move_to(DOWN * 0.8)
        sn = tick(0.15).next_to(small, DOWN, buff=0.4)
        f16 = txt(NAME["scr_f16"], size=22, color=GREY_B).next_to(eq, DOWN, buff=0.3)
        with self.say("16.84") as (tr, t):
            self.cue(tr, t, {"uz": "Har bir moddaga bitta vektor beramiz", "en": "One vector per article"})
            self.play(FadeIn(eq), FadeIn(f16), run_time=0.9)
            self.cue(tr, t, {"uz": "taxminan oʻn besh megabayt", "en": "about fifteen megabytes"})
            self.play(FadeIn(small), run_time=0.6)
            self.cue(tr, t, {"uz": "Bu har qanday joyga sigʻadi", "en": "fits anywhere"})
            self.play(FadeIn(sn), run_time=0.6)
        self.clear_all()

        # 16.85: one vector per token
        small, big = blocks()
        small.move_to(LEFT * 4.6 + DOWN * 0.8)
        big.move_to(RIGHT * 0.6 + DOWN * 0.3)
        sl = tagged(N["article_mb"], NAME["scr_mb"], size=24, value_color=GOOD).next_to(small, DOWN, buff=0.2)
        bl = tagged(N["token_gb"], NAME["scr_gb"], size=30, value_color=RLRED, value_weight=BOLD).next_to(big, DOWN, buff=0.2)
        vecs = tagged(N["tokens_millions"], label("m7l6_million_vectors"), size=28, value_color=HILITE).move_to(UP * 2.6 + RIGHT * 0.6)
        tpw = tagged(N["tokens_per_word"], label("m7l6_tokens_a_word"), size=22, color=GREY_B, value_color=HILITE).next_to(vecs, DOWN, buff=0.2)
        ratio = txt(f"× {N['ratio']}", size=48, weight=BOLD, color=HILITE).move_to(RIGHT * 4.6 + DOWN * 0.3)
        with self.say("16.85") as (tr, t):
            self.cue(tr, t, {"uz": "Har bir tokenga bitta vektor", "en": "One vector per token"})
            self.play(FadeIn(small), FadeIn(sl), run_time=0.6)
            self.cue(tr, t, {"uz": "har bir soʻzga taxminan bir butun oʻndan toʻrt token hisobidan", "en": "at about one point four tokens a word"})
            self.play(FadeIn(vecs), FadeIn(tpw), run_time=0.8)
            self.cue(tr, t, {"uz": "ikki butun oʻndan sakkiz gigabayt", "en": "about two point eight gigabytes"})
            self.play(FadeIn(big), FadeIn(bl), run_time=1.0)
            self.cue(tr, t, {"uz": "bir yuz sakson besh baravar koʻp", "en": "one hundred eighty-five times more"})
            self.play(FadeIn(ratio), run_time=0.7)
        self.clear_all()

        # 16.86: the trade; ColBERTv2 compresses
        t1 = VGroup(chip(label("m7l6_detail_back"), color=GOOD, size=26), txt("↔", size=34), chip(label("m7l6_index_size"), color=LIGHT_RED, size=26)).arrange(RIGHT, buff=0.4).move_to(UP * 0.9)
        v2 = txt(NAME["colbertv2"], size=32, weight=BOLD, color=HILITE).move_to(DOWN * 1.2)
        with self.say("16.86") as (tr, t):
            self.cue(tr, t, {"uz": "Butun murosa bir qatorda shunday", "en": "the trade in one line"})
            self.play(FadeIn(t1[0]), FadeIn(t1[1]), run_time=0.7)
            self.cue(tr, t, {"uz": "indeks hajmi bilan toʻlaydi", "en": "pays for it in index size"})
            self.play(FadeIn(t1[2]), run_time=0.6)
            self.cue(tr, t, {"uz": "ColBERTv2", "en": "ColBERTv2"})
            self.play(FadeIn(v2), run_time=0.9)
        self.clear_all()

        # 16.87: either is affordable here; 185 times becomes decisive when the corpus grows
        small, big = blocks()
        small.move_to(LEFT * 3.4 + DOWN * 0.2)
        big.move_to(LEFT * 0.4 + DOWN * 0.2)
        ok = VGroup(tick(0.13).next_to(small, UP, buff=0.3), tick(0.13).next_to(big, UP, buff=0.3))
        grow = VGroup(Rectangle(width=2.4, height=2.4, stroke_color=GREY_B, stroke_width=3), Square(3.4, stroke_width=0, fill_color=RLRED, fill_opacity=0.8)).move_to(RIGHT * 4.0 + DOWN * 0.2)
        with self.say("16.87") as (tr, t):
            self.cue(tr, t, {"uz": "ikkalasini ham koʻtara olamiz", "en": "either is affordable"})
            self.play(FadeIn(small), FadeIn(big), FadeIn(ok), run_time=0.9)
            self.cue(tr, t, {"uz": "oʻlchangan toʻliqlikka qarab tanlaymiz", "en": "measured recall, not on instinct"})
            self.play(Indicate(ok, color=HILITE), run_time=0.7)
            self.cue(tr, t, {"uz": "hal qiluvchi boʻlib qolishini", "en": "becomes decisive"})
            self.play(FadeIn(grow), run_time=0.9)
        self.clear_all()

        # 16.88: pause: d doubled
        card = pause_card(label("m7l6_pause_dim"), tagged(tok(N["dim_pause"]), NAME["scr_d"], size=34, value_color=HILITE, value_weight=BOLD, after=False))
        with self.say("16.88") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 16.89: both double; the ratio does not move
        small, big = blocks(math.sqrt(2))
        small.move_to(LEFT * 4.2 + DOWN * 0.4)
        big.move_to(LEFT * 0.4 + DOWN * 0.2)
        sl = tagged(N["article_mb_pause"], NAME["scr_mb"], size=26, value_color=GOOD).next_to(small, DOWN, buff=0.2)
        bl = tagged(N["token_gb_pause"], NAME["scr_gb"], size=30, value_color=RLRED, value_weight=BOLD).next_to(big, DOWN, buff=0.2)
        ratio = VGroup(txt(f"× {N['ratio_pause']}", size=48, weight=BOLD, color=HILITE), tick(0.15)).arrange(DOWN, buff=0.2).move_to(RIGHT * 4.6 + DOWN * 0.2)
        with self.say("16.89") as (tr, t):
            self.cue(tr, t, {"uz": "Ikkala hajm ham ikki baravar oshadi", "en": "Both sizes double"})
            self.play(FadeIn(small), FadeIn(big), run_time=0.8)
            self.cue(tr, t, {"uz": "oʻttiz megabaytgacha", "en": "about thirty megabytes"})
            self.play(FadeIn(sl), FadeIn(bl), run_time=0.8)
            self.cue(tr, t, {"uz": "Nisbat esa oʻzgarmaydi", "en": "does not move"})
            self.play(FadeIn(ratio), run_time=0.7)
        self.clear_all()


SCENES = ["S16Cost"]
