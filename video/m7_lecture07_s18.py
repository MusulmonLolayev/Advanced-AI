"""Module 7, Lecture 7, section 18 (Part 1) — why this matters: Sprint 2. Lines 18.107-18.110.
Numbers: N["sprint"] (2), N["sentences"] (971,000 / 20 = 48,550, about 15 ms: an estimate at the measured rate), N["scan_limit"] (33,000), N["lex_uz_rows"] / N["lex_uz_ratio"] (54,173 rows, 7.4x), N["project_articles"]; test_l07.py.
The Sprint 2 recall@k table against the Sprint 1 baseline is not recorded: recording R4."""
from m7_lecture07_kit import *


class S18Sprint(Scene7):
    def construct(self):
        self.section_card(18)
        # 18.107: the sprint line, Sprint 2 highlighted
        sprints = VGroup(*[chip(label(f"sprint_{i}"), color=(HILITE if i == N["sprint"] else GREY_D), size=26) for i in range(1, 5)]).arrange(RIGHT, buff=0.5).move_to(UP * 1.4)
        score = txt(label("m7l7_scored_recall_k"), size=30, color=WHITE).move_to(DOWN * 0.4)
        base = txt(f"← {label('sprint_1')}", size=30, color=GREY_B).next_to(score, DOWN, buff=0.35)
        with self.say("18.107") as (tr, t):
            self.play(FadeIn(sprints, lag_ratio=0.2), run_time=0.9)
            self.cue(tr, t, {"uz": "Ikkinchi bosqich qidirib topish tizimining key dagi toʻliqligi", "en": "Sprint two is scored as recall at k"})
            self.play(Indicate(sprints[N["sprint"] - 1], color=HILITE, scale_factor=1.15), FadeIn(score), run_time=0.9)
            self.cue(tr, t, {"uz": "birinchi bosqichdagi tayanch natijaga", "en": "against the Sprint one baseline"})
            self.play(FadeIn(base), run_time=0.6)
        self.clear_all()

        # 18.108: the one honest sentence
        sentence = txt(label("m7l7_honest_sentence"), size=26, color=HILITE)
        sentence = fit(sentence, 12.0).move_to(UP * 2.0)
        pipe = flow_row([label("chunking"), label("m7l7_embedding"), label("exact_scan")], colors=[RLBLUE, RLBLUE, GOOD], width=3.0, height=0.8, size=24, buff=0.7).move_to(DOWN * 0.4)
        fixed = txt(f"{label('recall')} = 1.0", size=30, weight=BOLD, color=GOOD).next_to(pipe[0][2], DOWN, buff=0.3)
        moves = Brace(VGroup(pipe[0][0], pipe[0][1]), DOWN, color=GREY_B)
        with self.say("18.108") as (tr, t):
            self.cue(tr, t, {"uz": "biz hammasini koʻrib chiqamiz", "en": "we scan exhaustively"})
            self.play(FadeIn(sentence), run_time=0.9)
            self.cue(tr, t, {"uz": "boʻlaklarga ajratishda yoki embeddingda", "en": "lost in chunking or embedding"})
            self.play(FadeIn(pipe), FadeIn(moves), run_time=0.9)
            self.cue(tr, t, {"uz": "kuchli natija", "en": "a strong result, not an admission"})
            self.play(FadeIn(fixed), run_time=0.6)
        self.clear_all()

        # 18.109: sentence-level chunking: 48,550 vectors, about 15 ms: above the 33,000 line (an estimate at the measured rate)
        full = Rectangle(width=10.0, height=0.5, stroke_width=0, fill_color=HILITE, fill_opacity=0.9)
        xl = full.get_left()[0] + 10.0 * N["scan_limit"] / N["sentences"]
        part = DashedLine([xl, full.get_top()[1] + 0.3, 0], [xl, full.get_bottom()[1] - 0.3, 0], color=RLBLUE, stroke_width=5)
        g = VGroup(full, part).move_to(DOWN * 0.3)
        xl = full.get_left()[0] + 10.0 * N["scan_limit"] / N["sentences"]
        part.move_to([xl, full.get_center()[1], 0])
        lim = VGroup(tagged(num(N["scan_limit"]), label("m7l7_vectors"), size=24, color=RLBLUE).next_to(part, DOWN, buff=0.15),
                     txt(f"≈ {N['sentences_ms']} ms", size=30, weight=BOLD, color=HILITE).next_to(full, RIGHT * 0 + UP, buff=0.2).align_to(full, RIGHT))
        eq = txt(f"{num(N['project_words'])} ÷ {N['words_per_sentence']} = {num(N['sentences'])}", size=38).move_to(UP * 1.8)
        with self.say("18.109") as (tr, t):
            self.cue(tr, t, {"uz": "Toʻqqiz yuz yetmish bir ming soʻz", "en": "Nine hundred seventy-one thousand words"})
            self.play(FadeIn(eq), run_time=0.9)
            self.cue(tr, t, {"uz": "qirq sakkiz ming besh yuz ellikta vektor", "en": "forty-eight thousand five hundred fifty vectors"})
            self.play(FadeIn(full), run_time=0.7)
            self.cue(tr, t, {"uz": "bizning oʻn millisekundlik chizigʻimizdan yuqori", "en": "above our ten-millisecond line"})
            self.play(FadeIn(part), FadeIn(lim), run_time=0.7)
        self.clear_all()

        # 18.110: the larger variant, and the filter shape; R4
        ratio = txt(f"{num(N['lex_uz_rows'])} ÷ {num(N['project_articles'])} = {N['lex_uz_ratio']}×", size=40).move_to(UP * 1.6)
        shape = slip(label("m7l7_filter_query"), size=24, width=7.0).move_to(DOWN * 0.7)
        post = txt(label("m7l7_too_few"), size=26, color=RLRED).next_to(shape, DOWN, buff=0.4)
        with self.say("18.110") as (tr, t):
            self.cue(tr, t, {"uz": "kattaroq lex.uz variantida", "en": "The larger lex.uz variant"})
            self.play(FadeIn(ratio), FadeIn(rec(4)), run_time=0.9)
            self.cue(tr, t, {"uz": "faqat Mehnat kodeksidan qidirish", "en": "search only"})
            self.play(FadeIn(shape), run_time=0.7)
            self.cue(tr, t, {"uz": "juda kam modda qaytaradi", "en": "silently returns too few"})
            self.play(FadeIn(post), run_time=0.6)
        self.clear_all()


SCENES = ["S18Sprint"]
