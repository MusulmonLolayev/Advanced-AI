"""Module 7, Lecture 3, section 9 (Part 0) — worked example: summarising at a checkpoint (the class agent's working-week session).
Lines 9.58-9.64. Numbers: the recorded run traces/q1_week.json (N["q1_steps"] 3, N["q1_cited"] ["182"], N["q1_hours"] ["40"]; Article 182 from
the corpus, asserted in test_l03.py and agents/class_agent/test_class_agent.py); N["history"] 4,500 -> N["summary"] 600 at turn 10 (slide).
Only the first of the four sub-questions has a recording; the other three rows carry the 'recording needed' note (R2)."""
from m7_lecture03_kit import *
from m7_lecture01_kit import trace_line, article_card

TOPICS = [label("m7l3_q_week"), label("m7l3_q_overtime"), label("m7l3_q_night"), label("m7l3_q_rest")]


class S09Example(Scene7):
    def construct(self):
        self.section_card(9)
        # 9.58: the session: four sub-questions
        chips = VGroup(*[chip(k, color=RLBLUE, size=28) for k in TOPICS]).arrange(RIGHT, buff=0.4).move_to(UP * 0.8)
        order = VGroup(*[txt(str(i), size=28, weight=BOLD, color=HILITE).next_to(c, DOWN, buff=0.2) for i, c in enumerate(chips, 1)])
        retr = txt(label("m7_search"), size=26, color=GREY_B).move_to(DOWN * 1.4)
        with self.say("9.58") as (tr, t):
            self.cue(tr, t, {"uz": "Foydalanuvchi ish haftasining chegarasi haqida soʻraydi", "en": "A user asks about the working-week limit"})
            self.play(FadeIn(chips[0]), FadeIn(order[0]), run_time=0.6)
            self.cue(tr, t, {"uz": "ish vaqtidan tashqari ishlar, tungi ish, dam olish kunlari", "en": "overtime, night work, rest days"})
            self.play(LaggedStart(*[FadeIn(x) for x in (*chips[1:], *order[1:])], lag_ratio=0.3), run_time=1.2)
            self.cue(tr, t, {"uz": "alohida qidirib topishni talab qiladi", "en": "its own retrieval"})
            self.play(FadeIn(retr), run_time=0.6)
        self.clear_all()

        # 9.59: the first question, as recorded: search, fetch the provision, answer (Labor Code: three steps; UK: five, one of them a blank reply)
        t_ = turns("q1_week")
        answer = trace("q1_week")["answer"]
        ans_row = trace_line("answer", short(answer.replace("**", ""), 120), size=20, width=60)
        if UK:
            rows = VGroup(trace_line("action", t_[0][1], size=20), trace_line("action", t_[1][1], size=20),
                          trace_line("observation", short(t_[2][2], 64), size=20, width=60),
                          trace_line("action", t_[3][1], size=20), ans_row)
            assert len(rows) == N["q1_steps"]                            # one row per recorded turn
        else:
            rows = VGroup(trace_line("action", t_[0][1], size=20), trace_line("action", t_[1][1], size=20), ans_row)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3 if UK else 0.35).move_to(UP * (0.2 if UK else 0.5))
        head = VGroup(txt(label("m7_q_week"), size=26, weight=BOLD), txt(label("m7_real_run"), size=20, color=GREY_B)).arrange(DOWN, buff=0.1).to_edge(UP, buff=SAFE + 0.3)
        steps = tagged(N["q1_steps"], label("m7_steps"), size=26, value_color=HILITE).move_to(DOWN * 2.4)
        with self.say("9.59") as (tr, t):
            self.play(FadeIn(head), run_time=0.5)
            self.cue(tr, t, {"uz": "Agent qidirdi", "en": "The agent searched"})
            self.play(FadeIn(rows[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "bir yuz sakson ikkinchi moddani oldi", "en": "fetched regulation four"})
            self.play(FadeIn(rows[1]), run_time=0.7)
            if UK:
                self.cue(tr, t, {"en": "one blank reply that our code corrected"})
                self.play(FadeIn(rows[2]), run_time=0.7)
                self.cue(tr, t, {"en": "fetched regulation five A"})
                self.play(FadeIn(rows[3]), run_time=0.7)
            self.cue(tr, t, {"uz": "haftasiga qirq soat", "en": "answered: an average of forty-eight hours a week"})
            self.play(FadeIn(rows[-1]), run_time=0.8)
            self.cue(tr, t, {"uz": "Uch qadam", "en": "Five steps"})
            self.play(FadeIn(steps), run_time=0.5)
        self.clear_all()

        # 9.60: by turn ten: four answered sub-questions, 4,500 tokens of observations
        bar = seg_bar([(N["fixed_part"], FIXED), (N["history"], TRACE)], width=11.0, height=0.7).move_to(UP * 1.0)
        tag = VGroup(txt(label("m7_turn"), size=24, color=GREY_B), txt("10", size=24, color=HILITE)).arrange(RIGHT, buff=0.15).next_to(bar, UP, buff=0.3).align_to(bar, LEFT)
        hist = tagged(tok(N["history"]), label("tokens"), size=28, value_color=TRACE, value_weight=BOLD).next_to(bar[2], DOWN, buff=0.35)
        done = VGroup(*[VGroup(chip(k, color=RLBLUE, size=22), tick(0.16)).arrange(RIGHT, buff=0.2) for k in TOPICS]).arrange(RIGHT, buff=0.5).move_to(DOWN * 1.4)
        with self.say("9.60") as (tr, t):
            self.cue(tr, t, {"uz": "Oʻninchi navbatga kelib", "en": "By turn ten"})
            self.play(FadeIn(bar), FadeIn(tag), run_time=0.7)
            self.cue(tr, t, {"uz": "javob berilgan toʻrtta kichik savol", "en": "four answered sub-questions"})
            self.play(LaggedStart(*[FadeIn(d) for d in done], lag_ratio=0.25), run_time=1.2)
            self.cue(tr, t, {"uz": "toʻrt ming besh yuz tokenlik kuzatuvlar", "en": "four thousand five hundred tokens"})
            self.play(FadeIn(hist), run_time=0.6)
        self.clear_all()

        # 9.61: the checkpoint: four exchanges -> one block of 600 tokens
        old = VGroup(*[Rectangle(width=1.4, height=0.5, stroke_width=0, fill_color=TRACE, fill_opacity=0.85) for _ in range(4)]).arrange(RIGHT, buff=0.1).move_to(LEFT * 3.4 + UP * 0.4)
        new = Rectangle(width=1.4 * 4 * N["summary"] / N["history"], height=0.5, stroke_width=0, fill_color=HILITE, fill_opacity=0.9).move_to(RIGHT * 3.2 + UP * 0.4)
        arrow = Arrow(old.get_right(), new.get_left(), buff=0.3, color=WHITE)
        contents = VGroup(*[chip(k, color=GREY_B, size=20) for k in (label("m7l3_c_questions"), label("m7l3_c_article_numbers"), label("m7l3_c_holdings"))]).arrange(RIGHT, buff=0.3).move_to(DOWN * 1.3)
        n600 = tagged(tok(N["summary"]), label("tokens"), size=26, value_color=HILITE, value_weight=BOLD).next_to(new, DOWN, buff=0.3)
        with self.say("9.61") as (tr, t):
            self.cue(tr, t, {"uz": "Nazorat nuqtasiga yetdik", "en": "The checkpoint is reached"})
            self.play(FadeIn(old), run_time=0.6)
            self.cue(tr, t, {"uz": "Bu toʻrtta savol-javobni", "en": "We compress those four exchanges"})
            self.play(GrowArrow(arrow), FadeIn(new), FadeIn(n600), run_time=1.0)
            self.cue(tr, t, {"uz": "savollar, havola qilingan modda raqamlari", "en": "the questions, the provision numbers cited"})
            self.play(FadeIn(contents, lag_ratio=0.3), run_time=1.0)
        self.clear_all()

        # 9.62: kept (the entry, from the recorded run and the corpus) / dropped (the full article); the three other rows: no recording yet
        kept_text = fill(label("m7l3_scr_kept"), article=FACT["first_fetch"], hours=FACT["weeks"])
        kept = VGroup(txt(label("m7l3_kept"), size=26, weight=BOLD, color=GOOD), mono(kept_text, size=20, color=GOOD, width=34)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        rest = VGroup(*[mono("…", size=24, color=GREY_B) for _ in range(3)]).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        left = VGroup(kept, rest).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(LEFT * 3.0 + UP * 0.6)
        art = article_card(FACT["first_fetch"], phrase=FACT["phrase"], chars=170, width=5.4, size=16).move_to(RIGHT * 3.6 + UP * 0.4)
        dropped = txt(label("m7l3_dropped"), size=26, weight=BOLD, color=RLRED).next_to(art, UP, buff=0.3)
        with self.say("9.62") as (tr, t):
            self.cue(tr, t, {"uz": "Mana nima saqlanadi", "en": "Here is what is kept"})
            self.play(FadeIn(kept), run_time=0.8)
            self.play(FadeIn(rest), FadeIn(rec(2)), run_time=0.5)
            self.cue(tr, t, {"uz": "Mana nima tashlab yuboriladi", "en": "what is dropped"})
            self.play(FadeIn(art), FadeIn(dropped), run_time=0.8)
            self.play(art.animate.set_opacity(0.35), run_time=0.7)
        self.clear_all()

        # 9.63: cite what we kept the number of; cannot quote what we did not keep
        cite_row = VGroup(tick(0.24), chip(label("m7l3_can_cite"), color=GOOD, size=32), mono(mark(FACT["first_fetch"]), size=26, color=GOOD)).arrange(RIGHT, buff=0.35)
        quote = VGroup(cross(0.24), chip(label("m7l3_cannot_quote"), color=RLRED, size=32)).arrange(RIGHT, buff=0.35)
        pair = VGroup(cite_row, quote).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to(UP * 0.4)
        why = txt(cite(FACT["first_fetch"]), size=34, color=HILITE).move_to(DOWN * 1.8)
        with self.say("9.63") as (tr, t):
            self.cue(tr, t, {"uz": "havola qilgan narsasiga hali ham havola qila oladi", "en": "can still cite what it has cited"})
            self.play(FadeIn(cite_row), run_time=0.7)
            self.cue(tr, t, {"uz": "iqtibos keltira olmaydi", "en": "can no longer quote"})
            self.play(FadeIn(quote), run_time=0.7)
            self.cue(tr, t, {"uz": "modda raqamlari", "en": "provision numbers"})
            self.play(FadeIn(why), run_time=0.6)
        self.clear_all()

        # 9.64: part zero in five words, and the door to part one
        words = VGroup(*[chip(k, color=c, size=26) for k, c in ((label("context_window"), RLBLUE), (label("m7l3_step_size"), GOOD), (label("m7l3_three_ways"), HILITE), (label("m7l3_cache_tax"), RLRED), (label("m7l3_checkpoint_rule"), THINK))]
                        ).arrange_in_grid(rows=2, buff=0.4).move_to(UP * 0.5)
        door = chip(label("m7l3_outside"), color=GOOD, size=30).move_to(DOWN * 1.8)
        with self.say("9.64") as (tr, t):
            self.cue(tr, t, {"uz": "oynada nima turishini", "en": "what sits in the window"})
            self.play(LaggedStart(*[FadeIn(w) for w in words], lag_ratio=0.2), run_time=1.6)
            self.cue(tr, t, {"uz": "Endi oynadan tashqariga chiqamiz", "en": "Now we leave the window"})
            self.play(FadeIn(door, shift=RIGHT * 0.3), run_time=0.7)
        self.clear_all()


SCENES = ["S09Example"]
