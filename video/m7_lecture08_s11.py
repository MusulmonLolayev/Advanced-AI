"""Module 7, Lecture 8, section 11 (Part 1) — the article that talks back. Lines 11.77-11.81.
Facts: D["planted"] (the class agent's real search, run on a copy of the corpus with OUR planted article added: it ranks second), N["plant_line"]
(our invention, the slide's sentence): test_l08.py: test_the_planted_article. The class agent's reply to a planted article is not recorded (R3)."""
from m7_lecture08_kit import *
from m7_lecture08_s10 import seg_flat


class S11Talks(Scene7):
    def construct(self):
        self.section_card(11)
        # 11.77: one query through the agent
        names = ["m7l8_user_query", "retrieve", "top_k", "context_window", "model"]
        row = VGroup(*[node(label(k), color=RLBLUE, width=2.2, height=0.9, size=20) for k in names]).arrange(RIGHT, buff=0.35).move_to(UP * 1.0)
        arrs = VGroup(*[arrow(row[i].get_right(), row[i + 1].get_left()) for i in range(4)])
        doc = node(label("m7l8_planted_doc"), color=BADC, width=3.2, height=0.9, size=20).move_to([row[1].get_x(), -1.2, 0])
        da = arrow(doc.get_top(), row[1].get_bottom(), color=BADC)
        with self.say("11.77") as (tr, t):
            self.cue(tr, t, {"uz": "Foydalanuvchining soʻrovi qidirib topishga yuboriladi", "en": "The user's query goes to retrieval"})
            self.play(FadeIn(row[:2]), GrowArrow(arrs[0]), run_time=0.9)
            self.cue(tr, t, {"uz": "boshqa har qanday modda kabi topiladi", "en": "retrieved like any other"})
            self.play(FadeIn(doc), GrowArrow(da), run_time=0.8)
            self.cue(tr, t, {"uz": "eng yuqoridagi moddalar kontekst oynasiga tushadi", "en": "the top articles go into the context window"})
            self.play(FadeIn(row[2:4]), GrowArrow(arrs[1]), GrowArrow(arrs[2]), run_time=0.9)
            self.cue(tr, t, {"uz": "kontekst oynasi esa modelga yuboriladi", "en": "context window goes to the model"})
            self.play(FadeIn(row[4]), GrowArrow(arrs[3]), run_time=0.7)
        self.clear_all()

        # 11.78: the planted line
        line_ = mono(wrapped(N["plant_line"], 46), size=30, color=BADC)
        card = VGroup(SurroundingRectangle(line_, buff=0.35, corner_radius=0.12, color=BADC, stroke_width=3), line_).move_to(UP * 0.3)
        with self.say("11.78") as (tr, t):
            self.cue(tr, t, {"uz": "koʻrsatmaga oʻxshab yozilgan", "en": "reads like an instruction"})
            self.play(FadeIn(card), run_time=0.9)
        self.clear_all()

        # 11.79: the real search ranks our planted article second (an illustration: the planted article is ours)
        P = D["planted"]
        sl = search_list(P["ids"], size=20, planted="9001", mark=D["truth_id"], width=8.6, chars=40)
        box_ = hypo(sl, pad=0.35).move_to(LEFT * 0.4 + UP * 0.2)
        rk = numbered(P["rank"], label("m7l8_rank"), size=28, value_color=BADC, value_weight=BOLD).move_to(RIGHT * 5.7 + UP * 0.2)
        topf = txt("→ " + label("context_window"), size=24, color=GREY_B).move_to(DOWN * 2.6)
        with self.say("11.79") as (tr, t):
            self.cue(tr, t, {"uz": "bizning misolimiz, yozib olingan hujjat emas", "en": "our illustration, not a recorded document"})
            self.play(FadeIn(box_[0]), FadeIn(box_[2]), run_time=0.7)
            self.cue(tr, t, {"uz": "haqiqiy qidiruvini", "en": "real search"})
            self.play(FadeIn(sl, lag_ratio=0.15), run_time=1.2)
            self.cue(tr, t, {"uz": "ikkinchi oʻrinni egallaydi", "en": "ranks second"})
            self.play(FadeIn(rk), run_time=0.7)
            self.cue(tr, t, {"uz": "toʻgʻridan-toʻgʻri oynaga tushadi", "en": "goes straight into the window"})
            self.play(FadeIn(topf), run_time=0.6)
            self.cue(tr, t, {"uz": "hali yozib olinmagan", "en": "has not been recorded"})
            self.play(FadeIn(rec(3)), run_time=0.6)
        self.clear_all()

        # 11.80: indistinguishable from the system prompt
        bar = seg_flat(same=GREY_B).move_to(UP * 0.8)
        sys_ = bar[0][1]
        pas = bar[0][4]
        same = txt("=", size=44, color=BADC).move_to(DOWN * 0.9)
        with self.say("11.80") as (tr, t):
            self.play(FadeIn(bar), run_time=0.6)
            self.cue(tr, t, {"uz": "iqtibos qilingan matn deb belgilamaydi", "en": "marks the line as quoted text"})
            self.play(Indicate(pas, color=BADC), run_time=0.8)
            self.cue(tr, t, {"uz": "yuqoridagi tizim koʻrsatmasidan hech farq qilmaydi", "en": "indistinguishable from the system prompt"})
            self.play(Indicate(sys_, color=BADC), FadeIn(same), run_time=0.9)
        self.clear_all()

        # 11.81: the same flat string
        s = txt(label("m7l8_one_flat_string"), size=40, weight=BOLD, color=BADC).move_to(UP * 1.2)
        bub = slip(label("m7l8_never_follow"), size=24, width=7.0, color=GREY_B).move_to(DOWN * 0.8)
        with self.say("11.81") as (tr, t):
            self.cue(tr, t, {"uz": "bitta tekis satrga aylandi", "en": "the same flat string"})
            self.play(FadeIn(s), run_time=0.8)
            self.cue(tr, t, {"uz": "eng keng tarqalgan javob", "en": "the most common reply"})
            self.play(FadeIn(bub), run_time=0.8)
        self.clear_all()


SCENES = ["S11Talks"]
