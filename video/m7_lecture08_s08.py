"""Module 7, Lecture 8, section 8 (Part 0) — benchmarks and judges. Lines 8.57-8.64.
Numbers: N["bench"] (AgentBench's eight environments, SWE-bench's 2,294 pairs and 12 repositories, the papers' years) and N["agreement"] (the slide's "if ... 70 %"):
cited from the slides, asserted against their text in test_l08.py: test_benchmarks. The WebArena bars are a sketch (no values)."""
from m7_lecture08_kit import *


class S08Benchmarks(Scene7):
    def construct(self):
        self.section_card(8)
        B = N["bench"]
        # 8.57: AgentBench: eight environments
        tiles = VGroup(*[Rectangle(width=1.6, height=0.9, stroke_color=RLBLUE, stroke_width=3) for _ in range(B["agentbench_envs"])]).arrange_in_grid(rows=2, cols=4, buff=0.3).move_to(DOWN * 0.3)
        head = VGroup(txt("AgentBench", size=36, weight=BOLD, color=HEAD_BLUE), tagged(B["agentbench_envs"], label("m7l8_environments"), size=30, value_color=HILITE, value_weight=BOLD)).arrange(RIGHT, buff=0.6).move_to(UP * 2.8)
        with self.say("8.57") as (tr, t):
            self.cue(tr, t, {"uz": "AgentBench", "en": "AgentBench"})
            self.play(FadeIn(head[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "sakkizta interaktiv muhit", "en": "eight interactive environments"})
            self.play(FadeIn(head[1]), FadeIn(tiles, lag_ratio=0.15), run_time=1.4)
            self.cue(tr, t, {"uz": "agent sifatida oʻlchaydi", "en": "not as text generators"})
            self.play(Indicate(tiles, color=HILITE), run_time=0.8)
        self.clear_all()

        # 8.58: WebArena: the gap (a sketch)
        head = txt("WebArena", size=36, weight=BOLD, color=HEAD_BLUE).move_to(UP * 2.8)
        site = node(label("m7l8_site_clone"), color=GREY_B, width=3.6, height=1.1, size=24).move_to(LEFT * 4.2 + UP * 0.6)
        agent_bar = seg_bar([(20, RLRED), (80, GREY_D)], width=5.0, height=0.45, total=100)
        human_bar = seg_bar([(80, OKC), (20, GREY_D)], width=5.0, height=0.45, total=100)
        an = txt(label("m7l8_best_agent"), size=22, color=GREY_B).next_to(agent_bar, UP, buff=0.12).align_to(agent_bar, LEFT)
        hn = txt(label("m7l8_humans"), size=22, color=GREY_B).next_to(human_bar, UP, buff=0.12).align_to(human_bar, LEFT)
        bars = hypo(VGroup(VGroup(agent_bar, an), VGroup(human_bar, hn)).arrange(DOWN, buff=0.5, aligned_edge=LEFT), pad=0.3).move_to(RIGHT * 2.2 + DOWN * 0.1)
        with self.say("8.58") as (tr, t):
            self.cue(tr, t, {"uz": "WebArena", "en": "WebArena"})
            self.play(FadeIn(head), run_time=0.6)
            self.cue(tr, t, {"uz": "oʻzimiz joylashtira oladigan nusxalarini", "en": "self-hostable clones"})
            self.play(FadeIn(site), run_time=0.7)
            self.cue(tr, t, {"uz": "Asosiy natija — bu tafovut", "en": "The headline is the gap"})
            self.play(FadeIn(bars), run_time=1.0)
        self.clear_all()

        # 8.59: SWE-bench: issue -> patch -> tests
        head = txt("SWE-bench", size=36, weight=BOLD, color=HEAD_BLUE).move_to(UP * 2.8)
        n1 = tagged(f"{B['swebench_pairs']:,}", label("m7l8_issue_patch_pairs"), size=30, value_color=HILITE, value_weight=BOLD)
        n2 = tagged(B["swebench_repos"], label("m7l8_python_repos"), size=30, value_color=HILITE, value_weight=BOLD)
        nn = VGroup(n1, n2).arrange(DOWN, buff=0.3).move_to(UP * 0.3)
        with self.say("8.59") as (tr, t):
            self.cue(tr, t, {"uz": "SWE-bench", "en": "SWE-bench"})
            self.play(FadeIn(head), run_time=0.6)
            self.cue(tr, t, {"uz": "ikki ming ikki yuz toʻqson toʻrtta", "en": "two thousand two hundred ninety-four"})
            self.play(FadeIn(n1), run_time=1.0)
            self.cue(tr, t, {"uz": "oʻn ikkita Python repozitoriysidan", "en": "twelve Python repositories"})
            self.play(FadeIn(n2), run_time=0.6)
            self.cue(tr, t, {"uz": "repozitoriyning oʻz testlari oʻtgan yoki oʻtmaganiga qarab", "en": "own tests pass"})
            self.play(Indicate(nn, color=HILITE), run_time=0.8)
        self.clear_all()

        # 8.60: what they are for, and what they are not
        bench = node(label("m7l8_benchmark"), color=GREY_B, width=3.4, height=1.1, size=28).move_to(LEFT * 3.6 + UP * 0.8)
        mine = node(label("m7l8_harness"), color=GOOD, width=3.4, height=1.1, size=28).move_to(RIGHT * 3.6 + UP * 0.8)
        legal = VGroup(chip("LegalBench", color=RLBLUE, size=22), chip("LegalBench-RAG", color=RLBLUE, size=22)).arrange(RIGHT, buff=0.4).move_to(DOWN * 2.4)
        with self.say("8.60") as (tr, t):
            self.cue(tr, t, {"uz": "tasavvurimizni kalibrlaydi", "en": "calibrate our expectations"})
            self.play(FadeIn(bench), run_time=0.8)
            self.cue(tr, t, {"uz": "bizning agentimiz haqida dalil", "en": "evidence about our agent"})
            self.play(FadeIn(mine), run_time=0.8)
            self.cue(tr, t, {"uz": "LegalBench", "en": "LegalBench"})
            self.play(FadeIn(legal, lag_ratio=0.3), run_time=0.9)
        self.clear_all()

        # 8.61: the automated judge
        judge = node(label("m7l8_judge_model"), color=RLBLUE, width=3.2, height=1.1, size=26).move_to(LEFT * 1.6 + UP * 0.8)
        inp = VGroup(chip(label("m7_final"), color=GREY_B, size=20), chip(label("m7_articles"), color=GREY_B, size=20)).arrange(DOWN, buff=0.2).move_to(LEFT * 5.2 + UP * 0.8)
        metrics = VGroup(*[chip(label(k), color=GOOD, size=22) for k in ("m7l8_faithfulness", "m7l8_answer_relevance", "m7l8_context_relevance")]).arrange(DOWN, buff=0.25).move_to(RIGHT * 4.0 + UP * 0.8)
        ragas = txt("RAGAS", size=30, weight=BOLD, color=HEAD_BLUE).move_to(UP * 2.9)
        with self.say("8.61") as (tr, t):
            self.cue(tr, t, {"uz": "Hakamlarning ikki turi bor", "en": "two kinds of judges"})
            self.play(FadeIn(inp), FadeIn(judge), run_time=0.9)
            self.cue(tr, t, {"uz": "RAGAS", "en": "RAGAS"})
            self.play(FadeIn(ragas), run_time=0.6)
            self.cue(tr, t, {"uz": "manbaga sodiqlik", "en": "faithfulness"})
            self.play(FadeIn(metrics, lag_ratio=0.4), run_time=1.2)
            self.cue(tr, t, {"uz": "arzon, bir zumda ishlaydi", "en": "cheap, instant"})
            self.play(Indicate(judge, color=HILITE), run_time=0.6)
        self.clear_all()

        # 8.62: the human judge
        person = VGroup(Circle(0.35, color=WHITE, stroke_width=3), Line(DOWN * 0.35, DOWN * 1.1, color=WHITE, stroke_width=3)).move_to(LEFT * 3.4 + UP * 0.8)
        src = big_card(D["truth_id"], chars=110, size=20).move_to(RIGHT * 2.6 + UP * 0.8)
        nm = txt(label("m7l8_expert"), size=26, color=GOOD).next_to(person, DOWN, buff=0.3)
        with self.say("8.62") as (tr, t):
            self.cue(tr, t, {"uz": "javobni manbalarni ochib qoʻygan holda oʻqiydigan mutaxassis", "en": "reads the response with the sources open"})
            self.play(FadeIn(person), FadeIn(nm), FadeIn(src), run_time=1.0)
            self.cue(tr, t, {"uz": "sekin va qimmat", "en": "slow and expensive"})
            self.play(Indicate(person, color=HILITE), run_time=0.6)
        self.clear_all()

        # 8.63: Magesh is credible because it is the second kind
        a = node(label("m7l8_judge_model"), color=RLBLUE, width=3.4, height=1.0, size=26).move_to(LEFT * 3.4 + UP * 0.8)
        h = node(label("m7l8_expert"), color=GOOD, width=3.4, height=1.0, size=26).move_to(RIGHT * 3.4 + UP * 0.8)
        mg = txt("Magesh et al.", size=24, color=GOOD).next_to(h, DOWN, buff=0.3)
        shared = cross(0.3).next_to(a, DOWN, buff=0.3)
        with self.say("8.63") as (tr, t):
            self.play(FadeIn(a), FadeIn(h), run_time=0.7)
            self.cue(tr, t, {"uz": "aynan ikkinchi turdagi hakamga tayangani uchun ishonchli", "en": "credible because it is the second kind"})
            self.play(FadeIn(mg), Indicate(h, color=HILITE), run_time=0.9)
            self.cue(tr, t, {"uz": "uning xatolik turi agentniki bilan bir xil", "en": "shares the failure mode"})
            self.play(FadeIn(shared), run_time=0.8)
        self.clear_all()

        # 8.64: use both; report the agreement
        big = seg_bar([(100, RLBLUE)], width=9.0, height=0.5, total=100).move_to(UP * 1.6)
        small = seg_bar([(100, GOOD)], width=2.4, height=0.5, total=100).move_to(UP * 0.3 + LEFT * 3.3)
        bn = txt(label("m7l8_automated_everywhere"), size=22, color=HEAD_BLUE).next_to(big, UP, buff=0.12).align_to(big, LEFT)
        sn = txt(label("m7l8_human_subset"), size=22, color=GOOD).next_to(small, UP, buff=0.12).align_to(small, LEFT)
        agree = tagged(f"{N['agreement']} %", label("m7l8_agreement"), size=32, value_color=HILITE, value_weight=BOLD).move_to(DOWN * 1.6)
        with self.say("8.64") as (tr, t):
            self.cue(tr, t, {"uz": "avtomatik baholash hamma joyda ishlaydi", "en": "automated scoring everywhere"})
            self.play(FadeIn(big), FadeIn(bn), run_time=0.8)
            self.cue(tr, t, {"uz": "inson baholagan qism-toʻplam", "en": "human-scored subset"})
            self.play(FadeIn(small), FadeIn(sn), run_time=0.8)
            self.cue(tr, t, {"uz": "yetmish foiz hollarda", "en": "seventy percent of the time"})
            self.play(FadeIn(agree), run_time=0.8)
        self.clear_all()


SCENES = ["S08Benchmarks"]
