"""Module 7, Lecture 7, section 13 (Part 1) — why metadata filtering is harder than it looks, with the worked example and the pause. Lines 13.77-13.87.
Numbers: N["filter"] (5 %: 0.5 left, 200 -> 10, 368, 50 million; the pause: 1 % -> 0.1, fetch 1,000), N["agent"][law] (the real group of the week provision:
a chapter of 20 of 581 in the Labor Code, Part II of 26 of 118 and the law's 64 of 118 in the UK laws; derived survivors and over-fetch), all in test_l07.py.
The filtered-search graph is a schematic of the mechanism (seeded). Filtered queries on the class agent are recording R3."""
from m7_lecture07_kit import *

F = N["filter"]


def lanes(show=3):
    """The three ways to run the filtered query, as rows of boxes; returns [row1, row2, row3] (VGroups of boxes+arrows)."""
    r1 = flow_row([label("m7l7_ann_top10"), label("m7l7_keep_matches")], colors=[RLBLUE, RLRED], width=3.0, height=0.7, size=20, buff=0.6)
    r2 = flow_row([label("m7l7_select_ids"), label("m7l7_exact_scan_these")], colors=[RLBLUE, RLRED], width=3.0, height=0.7, size=20, buff=0.6)
    r3 = flow_row([label("m7l7_walk_index"), label("m7l7_accept_matches")], colors=[GOOD, GOOD], width=3.0, height=0.7, size=20, buff=0.6)
    names = [label("m7l7_post_filter"), label("m7l7_pre_filter"), label("m7l7_filtered_search")]
    out = []
    for i, (r, nm) in enumerate(zip((r1, r2, r3), names)):
        lab = txt(nm, size=24, weight=BOLD, color=GREY_B).move_to([-5.2, 0, 0])
        lab.set_y(0)
        r.move_to([1.3, 0, 0])
        g = VGroup(lab, r)
        g.move_to([0, 1.7 - 1.5 * i, 0])
        out.append(g)
    return out


def filter_graph(seed=8):
    """A small grid graph; the non-matching nodes are greyed and their links dropped, so islands appear. Returns (full, filtered)."""
    xs, ys = np.linspace(-3.0, 3.0, 7), np.linspace(1.0, -1.0, 3)
    rng = np.random.default_rng(seed)
    match = {(i, j): bool(rng.random() < 0.4) for i in range(7) for j in range(3)}
    full, filt = VGroup(), VGroup()
    for i in range(7):
        for j in range(3):
            for di, dj in ((1, 0), (0, 1)):
                if i + di < 7 and j + dj < 3:
                    a, b = [xs[i], ys[j], 0], [xs[i + di], ys[j + dj], 0]
                    full.add(Line(a, b, color="#6a6a75", stroke_width=2))
                    if match[(i, j)] and match[(i + di, j + dj)]:
                        filt.add(Line(a, b, color=GOOD, stroke_width=4))
    nodes_g = VGroup(*[Dot([xs[i], ys[j], 0], radius=0.1, color=GREY_B) for i in range(7) for j in range(3)])
    nodes_f = VGroup(*[Dot([xs[i], ys[j], 0], radius=0.1, color=(GOOD if match[(i, j)] else "#7a7a86")) for i in range(7) for j in range(3)])
    return VGroup(full, nodes_g), VGroup(filt, nodes_f)


def pct(x):
    return f"{100 * x:.1f}%".replace(".0%", "%")


class S13Filtering(Scene7):
    def construct(self):
        self.section_card(13)
        L = lanes()
        qslip = slip(label("m7l7_filter_query"), size=26, width=8.0).move_to(UP * 2.8)
        # 13.77-13.79: the three ways
        with self.say("13.77") as (tr, t):
            self.play(FadeIn(qslip), run_time=0.6)
            self.cue(tr, t, {"uz": "uch yoʻli bor", "en": "three ways to run it"})
            self.play(FadeIn(VGroup(*[g[0] for g in L])), run_time=0.8)
            self.cue(tr, t, {"uz": "ulardan ikkitasi tuzoqdir", "en": "two of them are traps"})
            self.play(Indicate(VGroup(L[0][0], L[1][0]), color=RLRED, scale_factor=1.05), run_time=0.8)
        with self.say("13.78") as (tr, t):
            self.cue(tr, t, {"uz": "keyin filtrlash: avval qidiramiz, keyin keraksizini tashlaymiz", "en": "post-filtering: search, then discard"})
            self.play(FadeIn(L[0][1]), run_time=0.9)
            self.cue(tr, t, {"uz": "oldindan filtrlash: avval cheklaymiz, keyin qidiramiz", "en": "pre-filtering: restrict, then search"})
            self.play(FadeIn(L[1][1]), run_time=0.9)
        loop = CurvedArrow(L[2][1][0][1].get_top() + UP * 0.05, L[2][1][0][0].get_top() + UP * 0.05, angle=TAU / 5, color=GOOD, stroke_width=3)
        with self.say("13.79") as (tr, t):
            self.cue(tr, t, {"uz": "bitta oʻtish", "en": "one traversal"})
            self.play(FadeIn(L[2][1]), run_time=0.8)
            self.cue(tr, t, {"uz": "oʻntasini toʻplaguncha davom etamiz", "en": "continue until we have ten"})
            self.play(Create(loop), run_time=0.8)
        self.clear_all()

        # 13.80: the filter keeps 5 %: post-filter leaves half a result
        cards = VGroup(*[RoundedRectangle(corner_radius=0.06, width=0.9, height=0.55, stroke_color=GREY_D, stroke_width=2) for _ in range(F["k"])]).arrange(RIGHT, buff=0.15).move_to(UP * 1.3)
        half = Rectangle(width=0.45, height=0.55, stroke_width=0, fill_color=GOOD, fill_opacity=0.9).align_to(cards[0], LEFT).align_to(cards[0], UP)
        calc_ = txt(f"{F['k']} × {F['share']} = {F['survivors']}", size=46, weight=BOLD, color=HILITE).move_to(DOWN * 0.7)
        usual = txt("0 … 1", size=34, weight=BOLD, color=RLRED).next_to(calc_, DOWN, buff=0.4)
        keeps = tagged(f"{F['share'] * 100:.0f}%", label("m7l7_filter_keeps"), size=28, value_color=HILITE, value_weight=BOLD).move_to(UP * 2.6)
        with self.say("13.80") as (tr, t):
            self.play(FadeIn(keeps), FadeIn(cards), run_time=0.8)
            self.cue(tr, t, {"uz": "mos kelmaganlarini tashlaydi", "en": "drops the non-matches"})
            self.play(FadeIn(half), run_time=0.6)
            self.cue(tr, t, {"uz": "yarimta natija", "en": "half a result"})
            self.play(FadeIn(calc_), run_time=0.7)
            self.cue(tr, t, {"uz": "nolta yoki bitta natija", "en": "zero or one"})
            self.play(FadeIn(usual), run_time=0.6)
        self.clear_all()

        # 13.81: over-fetching, and a narrower filter breaks it again
        r = calc([f"{F['overfetch']} × {F['share']} = {F['overfetched_survivors']:.0f}", f"{F['overfetch']} × {F['pause_share']} = {F['narrow_overfetched']:.0f}"], size=46).move_to(UP * 0.6)
        r[0].set_color(GOOD)
        r[1].set_color(RLRED)
        narrow = txt(label("m7l7_narrower_worse"), size=28, color=RLRED).next_to(r, DOWN, buff=0.6)
        with self.say("13.81") as (tr, t):
            self.cue(tr, t, {"uz": "ikki yuzta soʻraymiz", "en": "ask for two hundred"})
            self.play(FadeIn(r[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "torroq kodeksni", "en": "a narrower code"})
            self.play(FadeIn(r[1]), FadeIn(narrow), run_time=0.8)
            self.cue(tr, t, {"uz": "jimgina buziladi", "en": "silently breaks again"})
            self.play(Indicate(r[1], color=RLRED), run_time=0.7)
        self.clear_all()

        # 13.82: pre-filter: 368 is trivial; 50 million is the old problem
        a = Rectangle(width=0.3, height=0.8, stroke_width=0, fill_color=GOOD, fill_opacity=0.9)
        b = Rectangle(width=7.0, height=0.8, stroke_width=0, fill_color=RLRED, fill_opacity=0.9)
        at = VGroup(tagged(f"{F['share'] * 100:.0f}%", "× " + num(C.N_PROJECT), size=24, color=GREY_B), txt(f"= {num(F['project_matching'])}", size=34, weight=BOLD, color=GOOD)).arrange(RIGHT, buff=0.3)
        bt = VGroup(tagged(f"{F['share'] * 100:.0f}%", "× " + num(C.N_BILLION), size=24, color=GREY_B), txt(f"= {num(F['billion_matching'])}", size=34, weight=BOLD, color=RLRED)).arrange(RIGHT, buff=0.3)
        ga = VGroup(at, a).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        gb = VGroup(bt, b).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        VGroup(ga, gb).arrange(DOWN, aligned_edge=LEFT, buff=0.9).move_to(UP * 0.2)
        with self.say("13.82") as (tr, t):
            self.cue(tr, t, {"uz": "Oldindan filtrlash toʻgʻri natija beradi", "en": "Pre-filtering is correct"})
            self.play(FadeIn(ga), run_time=0.8)
            self.cue(tr, t, {"uz": "bir milliardning besh foizi", "en": "at five percent of a billion"})
            self.play(FadeIn(gb), run_time=0.9)
            self.cue(tr, t, {"uz": "nolinchi qismda hal qilgan muammoni", "en": "the problem that part zero solved"})
            self.play(Indicate(b, color=WHITE, scale_factor=1.02), run_time=0.7)
        self.clear_all()

        # 13.83: filtered search: the surviving subgraph fragments
        full, filt = filter_graph()
        full.move_to(UP * 0.3)
        filt.move_to(UP * 0.3)
        cap = txt(label("m7l7_islands"), size=28, color="#FF8A9A").move_to(DOWN * 2.0)
        with self.say("13.83") as (tr, t):
            self.cue(tr, t, {"uz": "faqat mos keladigan tugunlarni qabul qiladi", "en": "admits only matching nodes"})
            self.play(FadeIn(full), run_time=0.8)
            self.cue(tr, t, {"uz": "barcha tugunlar mavjud degan farazga", "en": "assumed that all nodes were present"})
            self.play(Transform(full, filt), run_time=1.2)
            self.cue(tr, t, {"uz": "bir-biridan uzilgan qismlarga ajralib ketadi va toʻliqlik pasayadi", "en": "fragments, and recall falls"})
            self.play(FadeIn(cap), run_time=0.6)
        self.clear_all()

        # 13.84: our own corpus: the real group of the week provision (R3)
        a = AG
        bar_w = 10.0
        whole = Rectangle(width=bar_w, height=0.5, stroke_color=GREY_B, stroke_width=3)
        grp = Rectangle(width=bar_w * a["group_share"], height=0.5, stroke_width=0, fill_color=HILITE, fill_opacity=0.9).align_to(whole, LEFT)
        rows = [(whole, grp, tagged(num(a["group_count"]), (label("m7l7_in_group_part") if UK else label("m7l7_in_group_chapter")), size=26, value_color=HILITE, value_weight=BOLD), pct(a["group_share"]))]
        tot = tagged(num(a["articles"]), label("m7_articles"), size=24, color=GREY_B).next_to(whole, UP, buff=0.15).align_to(whole, LEFT)
        grp_t = VGroup(rows[0][2], txt(pct(a["group_share"]), size=28, weight=BOLD, color=HILITE)).arrange(RIGHT, buff=0.4).next_to(whole, DOWN, buff=0.25).align_to(whole, LEFT)
        name = txt(short(a["group_name"], 60), size=20, color=GREY_B).next_to(grp_t, DOWN, buff=0.2).align_to(whole, LEFT)
        g = VGroup(tot, whole, grp, grp_t, name)
        if UK:
            wtr = Rectangle(width=bar_w * a["law_share"], height=0.3, stroke_width=0, fill_color=GOOD, fill_opacity=0.9).next_to(name, DOWN, buff=0.35).align_to(whole, LEFT)
            wtr_t = VGroup(tagged(num(a["law_count"]), label("m7l7_in_the_law"), size=26, value_color=GOOD, value_weight=BOLD), txt(pct(a["law_share"]), size=28, weight=BOLD, color=GOOD)).arrange(RIGHT, buff=0.4).next_to(wtr, DOWN, buff=0.2).align_to(whole, LEFT)
            g.add(wtr, wtr_t)
        g.move_to(UP * 0.2)
        with self.say("13.84") as (tr, t):
            self.cue(tr, t, {"uz": "allaqachon shunday filtr bor", "en": "Our own corpus already has such"})
            self.play(FadeIn(tot), FadeIn(whole), run_time=0.7)
            self.cue(tr, t, {"uz": "ish vaqti haqidagi bobda turadi", "en": "which holds"})
            self.play(FadeIn(grp), FadeIn(grp_t), FadeIn(name), run_time=0.9)
            self.cue(tr, t, {"uz": "uch foiz", "en": "percent"})
            self.play(Indicate(grp_t[1], color=WHITE, scale_factor=1.15), FadeIn(rec(3)), *( [FadeIn(wtr), FadeIn(wtr_t)] if UK else []), run_time=0.9)
        self.clear_all()

        # 13.85: ten times that share; fetch ten divided by the share
        r = calc([f"{F['k']} × {pct(a['group_share'])} = {a['survivors_of_ten']:g}", f"{F['k']} ÷ {pct(a['group_share'])} ≈ {a['overfetch_for_ten']}"], size=44).move_to(UP * 0.5)
        r[0].set_color(HILITE)
        r[1].set_color(RLRED)
        caps = VGroup(txt(label("m7l7_post_filter"), size=24, color=GREY_B).next_to(r[0], RIGHT, buff=0.5), txt(f"→ {F['k']}", size=24, color=GREY_B).next_to(r[1], RIGHT, buff=0.5))
        VGroup(r, caps).move_to(UP * 0.4)
        with self.say("13.85") as (tr, t):
            self.cue(tr, t, {"uz": "oʻn barobari", "en": "Ten times that share"})
            self.play(FadeIn(r[0]), FadeIn(caps[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "ikki yuz toʻqsonta olishimiz kerak", "en": "we would have to fetch"})
            self.play(FadeIn(r[1]), FadeIn(caps[1]), run_time=0.8)
        self.clear_all()

        # 13.86: pause: a filter keeps one percent
        card = pause_card(label("m7l7_pause_filter"), tagged(f"{F['pause_share'] * 100:.0f}%", label("m7l7_filter_keeps"), size=32, value_color=HILITE, value_weight=BOLD))
        with self.say("13.86") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()

        # 13.87: the answer
        r = calc([f"{F['k']} × {F['pause_share']} = {F['pause_survivors']:g}", f"{F['k']} ÷ {F['pause_share']} = {num(F['pause_overfetch'])}"], size=46).move_to(UP * 0.8)
        trap = txt(label("m7l7_narrower_worse"), size=30, weight=BOLD, color=RLRED).move_to(DOWN * 1.6)
        with self.say("13.87") as (tr, t):
            self.cue(tr, t, {"uz": "oʻndan bir natija", "en": "a tenth of a result"})
            self.play(FadeIn(r[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "bir mingta olishimiz kerak", "en": "fetch a thousand"})
            self.play(FadeIn(r[1]), run_time=0.8)
            self.cue(tr, t, {"uz": "tuzoq shunchalik xavfli", "en": "the worse the trap"})
            self.play(FadeIn(trap), run_time=0.6)
        self.clear_all()


SCENES = ["S13Filtering"]
