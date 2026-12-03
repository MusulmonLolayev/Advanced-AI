"""Module 7, Lecture 5, section 17 (Part 1) — multi-hop retrieval: following a cross-reference (slide "Multi-Hop Retrieval: Following a Cross-Reference").
Lines 17.102-17.107. Real: the recorded run's second hop (UK: search[young worker], then fetch[WTR 2]; D["fetched"]), the decoy's references by number
(D["refs_decoy"]: Art. 183 -> 415, 427, 477, 184, 397; WTR 4 -> regulations 23, 21, 13), the counts D["citing_articles"] of D["articles"] provisions and
D["references"]. A run whose second hop follows a reference is recording R6. Asserted in test_l05.py."""
from m7_lecture05_kit import *
from m7_lecture01_kit import turns as _turns


class S17Multihop(Scene7):
    def construct(self):
        self.section_card(17)
        # 17.102: no single chunk answers: one states the limit, the other says who it is for
        a = VGroup(mono(ref(ANSWER), size=26, color=GOOD), txt(label("m7l5_states_limit"), size=24, color=GREY_A)).arrange(DOWN, buff=0.2)
        g = VGroup(mono(ref(GENERAL if UK else DECOY), size=26, color=SOFT), txt("…", size=24, color=GREY_A)).arrange(DOWN, buff=0.2)
        pair = VGroup(g, a).arrange(RIGHT, buff=2.0).move_to(UP * 0.5)
        link = DoubleArrow(g.get_right(), a.get_left(), buff=0.2, color=GREY_B)
        with self.say("17.102") as (tr, t):
            self.cue(tr, t, {"en": "any single chunk", "uz": "hech bir yakka boʻlak javob bera olmaydi"})
            self.play(FadeIn(g), FadeIn(a), run_time=0.8)
            self.cue(tr, t, {"en": "states the limit", "uz": "toʻrt yuz oʻn beshinchi modda esa necha soat ekanini aytadi"})
            self.play(FadeIn(link), run_time=0.6)
        self.clear_all()

        # 17.103: the agent loop with search as the tool; the recorded second hop (UK) / the loop (Labor Code)
        if UK:
            t_ = _turns("q2_under18")
            rows = VGroup(*[trace_line("action", t_[i][1], size=20) for i in (0, 2, 3, 4)]).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
            thought = trace_line("thought", short(t_[3][0], 90), size=20, width=70)
            rows = VGroup(rows[0], rows[1], thought, rows[2], rows[3]).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
            head = txt(label("m7_real_run"), size=20, color=GREY_B).to_edge(UP, buff=SAFE + 0.3)
            rows.move_to(DOWN * 0.1)
            with self.say("17.103") as (tr, t):
                self.play(FadeIn(head), run_time=0.4)
                self.cue(tr, t, {"en": "runs retrieval again", "uz": "qidirib topishni yana bir marta bajaradi"})
                self.play(FadeIn(rows[0]), FadeIn(rows[1]), run_time=0.9)
                self.cue(tr, t, {"en": "drives hop two", "uz": "ikkinchi qadamni boshlab beradi"})
                self.play(FadeIn(rows[2]), FadeIn(rows[3]), FadeIn(rows[4]), run_time=1.2)
        else:
            loop = VGroup(chip(label("m7_search"), color=GOOD, size=26), Arrow(LEFT * 0.4, RIGHT * 0.4, color=GREY_B), mono(ref(DECOY), size=26), Arrow(LEFT * 0.4, RIGHT * 0.4, color=GREY_B), chip(label("m7_thought"), color=THINK, size=26),
                          Arrow(LEFT * 0.4, RIGHT * 0.4, color=GREY_B), chip(label("m7_search"), color=GOOD, size=26), Arrow(LEFT * 0.4, RIGHT * 0.4, color=GREY_B), mono(ref(ANSWER), size=26, color=GOOD)).arrange(RIGHT, buff=0.25).move_to(UP * 0.4)
            fit(loop, 12.4)
            with self.say("17.103") as (tr, t):
                self.cue(tr, t, {"en": "runs retrieval again", "uz": "qidirib topishni yana bir marta bajaradi"})
                self.play(FadeIn(loop[:3]), run_time=0.9)
                self.cue(tr, t, {"en": "drives hop two", "uz": "ikkinchi qadamni boshlab beradi"})
                self.play(FadeIn(loop[3:]), run_time=1.0)
        self.clear_all()

        # 17.104: the links are in the text: references by number
        refs = D["refs_decoy"]
        src_ = mono(ref(DECOY), size=28, color=THINK).move_to(LEFT * 4.5 + UP * 0.4)
        tgts = VGroup(*[mono(f"regulation {r}" if UK else ref(r), size=22) for r in refs]).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(RIGHT * 2.0 + UP * 0.4)
        arrs = VGroup(*[Arrow(src_.get_right(), tg.get_left(), buff=0.15, color=GREY_B, stroke_width=3) for tg in tgts])
        with self.say("17.104") as (tr, t):
            self.cue(tr, t, {"en": "The links are in the text too", "uz": "Bogʻlanish matnning oʻzida bor"})
            self.play(FadeIn(src_), run_time=0.5)
            self.cue(tr, t, {"en": "mentions regulations", "uz": "beshta moddaga raqami bilan havola qiladi"})
            self.play(FadeIn(arrs), FadeIn(tgts), run_time=1.0)
            self.cue(tr, t, {"en": "is yet to be recorded", "uz": "hali yozib olinmagan"})
            self.play(FadeIn(rec(6)), run_time=0.5)
        self.clear_all()

        # 17.105: an agent beats a pipeline: one pass stops, the loop goes on
        pipe = VGroup(chip(label("retrieve"), color=SOFT, size=24), Arrow(LEFT * 0.3, RIGHT * 0.3, color=GREY_B), mono(ref(DECOY), size=24), cross(0.2)).arrange(RIGHT, buff=0.3)
        loop = VGroup(chip(label("retrieve"), color=SOFT, size=24), Arrow(LEFT * 0.3, RIGHT * 0.3, color=GREY_B), mono(ref(DECOY), size=24), Arrow(LEFT * 0.3, RIGHT * 0.3, color=GREY_B), chip(label("retrieve"), color=SOFT, size=24), Arrow(LEFT * 0.3, RIGHT * 0.3, color=GREY_B), mono(ref(ANSWER), size=24, color=GOOD)).arrange(RIGHT, buff=0.25)
        both = VGroup(VGroup(txt(label("m7_pipeline"), size=24, color=GREY_B), pipe).arrange(DOWN, aligned_edge=LEFT, buff=0.2), VGroup(txt(label("agent"), size=24, color=GREY_B), loop).arrange(DOWN, aligned_edge=LEFT, buff=0.2)).arrange(DOWN, aligned_edge=LEFT, buff=0.8).move_to(UP * 0.3)
        with self.say("17.105") as (tr, t):
            self.cue(tr, t, {"en": "A fixed pipeline retrieves once", "uz": "Qatʼiy pipeline faqat bir marta qidirib topadi"})
            self.play(FadeIn(both[0]), run_time=0.8)
            self.cue(tr, t, {"en": "a second search is needed", "uz": "pipelineʼga ikkinchi qidiruv kerakligini"})
            self.play(FadeIn(both[1]), run_time=1.0)
        self.clear_all()

        # 17.106: free ground truth: A cites B -> a two-hop query; the counts
        a = tagged(D["citing_articles"], label("m7l5_citing_of"), size=34, value_color=HILITE, value_weight=BOLD)
        tot = tagged(D["articles"], label("m7_articles"), size=34, value_color=HILITE, value_weight=BOLD)
        counts = squeeze(VGroup(a, tot).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.0 + UP * 0.2), left=-1.2)
        pair = VGroup(txt("A", size=40, color=THINK), Arrow(LEFT * 0.4, RIGHT * 0.4, color=GREY_B), txt("B", size=40, color=GOOD)).arrange(RIGHT, buff=0.3).move_to(LEFT * 3.5 + UP * 0.8)
        gold = chip(label("m7l5_known_gold"), color=GOOD, size=22).next_to(pair, DOWN, buff=0.5)
        with self.say("17.106") as (tr, t):
            self.cue(tr, t, {"en": "If provision A cites provision B", "uz": "Agar ey moddasi bi moddasiga havola qilsa"})
            self.play(FadeIn(pair), FadeIn(gold), run_time=0.9)
            self.cue(tr, t, {"en": "seventy-six of the one hundred eighteen", "uz": "besh yuz sakson bitta moddadan bir yuz oʻn sakkiztasi"})
            self.play(FadeIn(counts), run_time=1.0)
        self.clear_all()

        # 17.107: two evaluation sets
        sets = VGroup(chip(label("m7l5_known_gold"), color=SOFT, size=28), chip(label("m7l5_multi_hop"), color=GOOD, size=28)).arrange(RIGHT, buff=1.0).move_to(UP * 0.4)
        with self.say("17.107") as (tr, t):
            self.cue(tr, t, {"en": "we build the multi-hop evaluation", "uz": "koʻp qadamli baholashni shu maydon asosida quramiz"})
            self.play(FadeIn(sets[1]), run_time=0.7)
            self.cue(tr, t, {"en": "keep it apart", "uz": "alohida saqlaymiz"})
            self.play(FadeIn(sets[0]), run_time=0.7)
        self.clear_all()


SCENES = ["S17Multihop"]
