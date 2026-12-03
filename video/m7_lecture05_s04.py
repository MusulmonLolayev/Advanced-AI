"""Module 7, Lecture 5, section 4 (Part 0) — worked example: where the under-18 limit lives (slide "Worked Example: Where the Under-18 Limit
Actually Lives"). Lines 4.19-4.27. Everything is the build law's real corpus and recorded runs: D["table"] (phrases checked in the corpus text),
D["where_*"], D["distance"], D["search_ranked"] / D["gold"] / D["recall"] (the recorded run's first search, gold = the provisions its answer
cites), D["notools_cited"]. Asserted in test_l05.py and agents/class_agent/test_class_agent.py."""
from m7_lecture05_kit import *
from m7_lecture01_kit import article_card


class S04Example(Scene7):
    def construct(self):
        self.section_card(4)
        # 4.19: the two recorded runs of Lecture 1: no tools, with tools: which provisions each cites
        no = VGroup(txt(label("m7_no_tools"), size=26, color=GREY_B), mono(", ".join(ref(i) for i in D["notools_cited"]), size=26, color=RLRED)).arrange(DOWN, buff=0.3)
        yes = VGroup(txt(label("m7_with_tools"), size=26, color=GREY_B), mono(", ".join(ref(i) for i in D["gold"]), size=26, color=GOOD)).arrange(DOWN, buff=0.3)
        cols = VGroup(no, yes).arrange(RIGHT, buff=2.0).move_to(UP * 0.8)
        real = txt(label("m7_real_run"), size=20, color=GREY_B).next_to(cols, DOWN, buff=0.4)
        with self.say("4.19") as (tr, t):
            self.cue(tr, t, {"en": "With no tools", "uz": "Vositalarsiz"})
            self.play(FadeIn(no), run_time=0.7)
            self.cue(tr, t, {"en": "With the search tool", "uz": "Qidiruv vositasi bilan"})
            self.play(FadeIn(yes), FadeIn(real), run_time=0.8)
        self.clear_all()

        # 4.20: the layout: each provision, the words of it that matter (checked in the corpus text)
        rows = []
        for r in D["table"]:
            ph = [m for m, ok in r["marks"].items() if ok]
            assert ph, r
            cell = mono(" · ".join(ph), size=18, color=GOOD if ref(r["id"]) == ref(ANSWER) else WHITE, width=34)
            rows.append([mono(ref(r["id"]), size=20, color=HILITE if r["id"] == ANSWER else WHITE), txt(short(r["title"], 38), size=20), cell])
        tab = grid_table(rows, [1.6, 5.4, 5.0], row_h=0.8)
        tab.move_to(UP * 0.4)
        with self.say("4.20") as (tr, t):
            for i, ph in enumerate((("Regulation four gives the general limit", "Bir yuz sakson ikkinchi modda"), ("Regulation two, the interpretation", "Bir yuz sakson uchinchi modda"),
                                    ("Regulation six A is about", "Bir yuz sakson beshinchi modda"), ("regulation five A gives the limit", "Toʻrt yuz oʻn beshinchi modda esa"))):
                self.cue(tr, t, {"en": ph[0], "uz": ph[1]})
                self.play(FadeIn(tab[i]), run_time=0.7)
        self.clear_all()

        # 4.21: where the answer lives: a line of provisions, the general rule and the answer far apart (Labor Code) / in two parts (UK)
        total = len(ARTICLES)
        line_ = Line(LEFT * 5.5, RIGHT * 5.5, color=GREY_B, stroke_width=3).move_to(UP * 0.3)
        x = lambda i: line_.get_left()[0] + 11.0 * int(ARTICLES[i]["seq"]) / total
        g_dot = Dot([x(GENERAL), line_.get_center()[1], 0], radius=0.12, color=SOFT)
        a_dot = Dot([x(ANSWER), line_.get_center()[1], 0], radius=0.12, color=GOOD)
        g_lab = VGroup(mono(ref(GENERAL), size=20), txt(D["where_general"], size=20, color=GREY_B)).arrange(DOWN, buff=0.1).next_to(g_dot, UP, buff=0.3)
        a_lab = VGroup(mono(ref(ANSWER), size=20, color=GOOD), txt(D["where_answer"], size=20, color=GREY_B)).arrange(DOWN, buff=0.1).next_to(a_dot, UP, buff=0.3)
        if UK:
            a_lab.shift(RIGHT * 0.9)
            g_lab.shift(LEFT * 0.9)
        gap_ = tagged(D["distance"], label("m7l5_apart"), size=30, value_color=HILITE, value_weight=BOLD).move_to(DOWN * 1.0)
        with self.say("4.21") as (tr, t):
            self.play(Create(line_), run_time=0.6)
            self.cue(tr, t, {"en": "The limit is in regulation five A", "uz": "Toʻrt yuz oʻn beshinchi modda bir yuz sakson ikkinchi moddadan"})
            self.play(FadeIn(a_dot), FadeIn(a_lab), run_time=0.7)
            self.cue(tr, t, {"en": "But the meaning of young worker", "uz": "Ish vaqtiga oid moddalar esa"})
            self.play(FadeIn(g_dot), FadeIn(g_lab), run_time=0.7)
            if not UK:
                self.play(FadeIn(gap_), run_time=0.5)
        self.clear_all()

        # 4.22: the decoy: matches the wording, states no limit for the group
        phrase = [m for m in D["table"][1]["marks"]][0] if not UK else "48 hours"
        card = article_card(DECOY, phrase, chars=420, width=10.5, size=20)
        card.move_to(UP * 0.5)
        note = VGroup(cross(0.16), txt(label("m7l5_no_limit_for_them"), size=26, color=RLRED)).arrange(RIGHT, buff=0.2).next_to(card, DOWN, buff=0.4)
        dec = txt(label("m7l5_decoy"), size=30, weight=BOLD, color=HILITE).next_to(card, UP, buff=0.2)
        with self.say("4.22") as (tr, t):
            self.play(FadeIn(card), run_time=0.7)
            self.cue(tr, t, {"en": "is the decoy", "uz": "chalgʻituvchi modda"})
            self.play(FadeIn(dec), run_time=0.5)
            self.cue(tr, t, {"en": "no word about young workers", "uz": "birorta ham son yoʻq"})
            self.play(FadeIn(note), run_time=0.6)
        self.clear_all()

        # 4.23: the recorded search: five results, the answer at its position
        res = ranked([ref(i) for i in D["search_ranked"]], size=26, hi={ref(ANSWER)})
        head = VGroup(mono(f"search[{D['search_query']}]", size=22, color=GOOD), txt(label("m7_real_run"), size=20, color=GREY_B)).arrange(DOWN, buff=0.15).to_edge(UP, buff=SAFE + 0.3)
        res.move_to(DOWN * 0.1)
        pos = txt(f"#{D['rank_answer']}", size=36, weight=BOLD, color=HILITE).next_to(res, RIGHT, buff=1.0)
        with self.say("4.23") as (tr, t):
            self.play(FadeIn(head), run_time=0.5)
            self.cue(tr, t, {"en": "got five", "uz": "beshta modda qaytdi"})
            self.play(FadeIn(res, lag_ratio=0.2), run_time=1.5)
            self.cue(tr, t, {"en": "came second", "uz": "Javob yozilgan modda toʻrtinchi oʻrinda chiqdi"})
            self.play(FadeIn(pos), Indicate(res[D["rank_answer"] - 1], color=GOOD), run_time=0.8)
        self.clear_all()

        # 4.24: recall at k: the five results as slots, the gold ones marked
        ids = D["search_ranked"]
        k_ = D["recall_ks"][1]
        s5 = slots(ids, k=k_, gold=D["gold"]).move_to(UP * 0.5)
        gold_lab = txt(label("m7l5_gold"), size=24, color=HILITE).next_to(s5.row, DOWN, buff=0.4)
        with self.say("4.24") as (tr, t):
            self.cue(tr, t, {"en": "That position matters", "uz": "Bu oʻrin muhim"})
            self.play(FadeIn(s5.row), run_time=0.7)
            self.cue(tr, t, {"en": "were the gold", "uz": "etalon moddalar qaytgan"})
            self.play(FadeIn(gold_lab), FadeIn(s5.bracket), run_time=0.8)
            self.cue(tr, t, {"en": "the answer cites", "uz": "javobda havola qilingan ikkita modda"})
            self.play(Indicate(gold_lab, color=HILITE), run_time=0.6)
        self.clear_all()

        # 4.25: pause
        ks = D["recall_ks"][0]
        card = pause_card(label("m7l5_pause_lost"), txt(f"k = {ks}", size=36, weight=BOLD, color=HILITE))
        with self.say("4.25") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 4.26: the answer: what k = small loses, recall at small and at five
        lost = D["lost_at_small"]
        sm = slots(ids, k=ks, gold=D["gold"], lost=lost).move_to(UP * 0.7)
        fa, fb = D["recall_fraction"][str(ks)]
        ga, gb = D["recall_fraction"][str(k_)]
        r1 = txt(f"recall@{ks} = {fa}/{fb}", size=36, color=HILITE).move_to(DOWN * 1.0 + LEFT * 2.5)
        r2 = txt(f"recall@{k_} = {ga}/{gb}", size=36, color=GOOD).move_to(DOWN * 1.0 + RIGHT * 2.5)
        with self.say("4.26") as (tr, t):
            self.play(FadeIn(sm), run_time=0.8)
            self.cue(tr, t, {"en": "We would have lost", "uz": "Toʻrt yuz oʻn beshinchi moddani"})
            self.play(Indicate(sm.row, color=RLRED, scale_factor=1.02), run_time=0.8)
            self.cue(tr, t, {"en": "Recall at one", "uz": "Eng yuqoridagi uchta boʻyicha"})
            self.play(FadeIn(r1), run_time=0.6)
            self.cue(tr, t, {"en": "At five it is", "uz": "beshta boʻyicha esa"})
            self.play(FadeIn(r2), run_time=0.6)
        self.clear_all()

        # 4.27: retrieval decides what the generator can say; the chunk is the next question
        flow = VGroup(chip(label("retrieve"), color=SOFT, size=28), Arrow(LEFT * 0.4, RIGHT * 0.4, color=GREY_B), chip(label("m7l5_chunk"), color=HILITE, size=28), Arrow(LEFT * 0.4, RIGHT * 0.4, color=GREY_B), chip(label("m7l5_generate"), color=GOOD, size=28)).arrange(RIGHT, buff=0.35).move_to(UP * 0.4)
        with self.say("4.27") as (tr, t):
            self.cue(tr, t, {"en": "before any generation happens", "uz": "generatsiya boshlanishidan oldinoq"})
            self.play(FadeIn(flow), run_time=0.8)
            self.cue(tr, t, {"en": "how the chunks are made", "uz": "boʻlaklar qanday hosil qilinadi"})
            self.play(Indicate(flow[2], color=HILITE, scale_factor=1.15), run_time=0.7)
        self.clear_all()


SCENES = ["S04Example"]
