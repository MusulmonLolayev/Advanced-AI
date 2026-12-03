"""Module 7, Lecture 7, section 16 (Part 1) — sharding and replication. Lines 16.97-16.100. A schematic (three shards, a coordinator); no numbers."""
from m7_lecture07_kit import *


class S16Sharding(Scene7):
    def construct(self):
        self.section_card(16)
        # 16.97: replication: copies of one shard
        shard = node(label("m7l7_shard"), color=MEM, width=2.4, height=0.8, size=22)
        copies = VGroup(*[node(label("m7l7_shard"), color=MEM, width=2.4, height=0.8, size=22) for _ in range(3)]).arrange(RIGHT, buff=0.6).move_to(UP * 0.6)
        notfit = txt("N > RAM  ✕", size=30, color=RLRED).move_to(DOWN * 1.6)
        with self.say("16.97") as (tr, t):
            self.cue(tr, t, {"uz": "bitta shardni bir nechta tugunga nusxalaydi", "en": "copies a shard to several nodes"})
            self.play(FadeIn(copies, lag_ratio=0.3), run_time=1.0)
            self.cue(tr, t, {"uz": "uzluksiz ishlash va oʻqish oʻtkazuvchanligini", "en": "availability and read throughput"})
            self.play(Indicate(copies, color=GOOD), run_time=0.7)
            self.cue(tr, t, {"uz": "bitta tugunga sigʻmaydigan korpusga yordam bermaydi", "en": "does not help a corpus that does not fit"})
            self.play(FadeIn(notfit), run_time=0.6)
        self.clear_all()

        # 16.98: sharding: each shard returns its top k, the coordinator merges
        shards = VGroup(*[node(f"{label('m7l7_shard')} {i + 1}", color=MEM, width=2.6, height=0.8, size=22) for i in range(3)]).arrange(DOWN, buff=0.5).move_to(LEFT * 4.2)
        tops = VGroup(*[chip(label("top_k"), color=GOOD, size=20).next_to(s, RIGHT, buff=0.8) for s in shards])
        if tops[0].width > 1.6:                          # the Uzbek form is longer: pull the chips toward the shards (English unchanged)
            tops.shift(LEFT * 0.5)
        coord = node(label("m7l7_coordinator"), color=HILITE, width=2.8, height=0.9, size=22).move_to(RIGHT * 2.2)
        glob = chip(label("top_k"), color=GOOD, size=22).move_to(RIGHT * 5.2)
        if glob.get_left()[0] < coord.get_right()[0] + 0.25:         # the Uzbek chip is wider: keep it off the coordinator and inside the safe area (English unchanged)
            glob.next_to(coord, RIGHT, buff=0.25)
            dx = min(0.0, 6.5 - glob.get_right()[0])
            for g_ in (shards, tops, coord, glob):
                g_.shift(RIGHT * dx)
        arr_in = VGroup(*[Arrow(t.get_right(), coord.get_left(), buff=0.1, color=WHITE, stroke_width=3, max_tip_length_to_length_ratio=0.2) for t in tops])
        with self.say("16.98") as (tr, t):
            self.cue(tr, t, {"uz": "korpusni tugunlar boʻyicha taqsimlaydi", "en": "splits the corpus across nodes"})
            self.play(FadeIn(shards, lag_ratio=0.2), run_time=0.9)
            self.cue(tr, t, {"uz": "oʻz qismidan qidiradi", "en": "its own slice"})
            self.play(FadeIn(tops, lag_ratio=0.2), run_time=0.8)
            self.cue(tr, t, {"uz": "muvofiqlashtiruvchi esa", "en": "a coordinator merges"})
            self.play(FadeIn(coord), FadeIn(arr_in), run_time=0.8)
            self.play(FadeIn(glob), run_time=0.5)
        self.clear_all()

        # 16.99: top k is decomposable, recall is not preserved
        s1 = node(f"{label('m7l7_shard')} 1", color=MEM, width=2.6, height=0.8, size=22).move_to(LEFT * 3.4 + UP * 0.6)
        miss = Dot(s1.get_right() + RIGHT * 0.5, radius=0.1, color=RLRED)
        missl = cross(0.14).next_to(miss, DOWN, buff=0.2)
        coord = node(label("m7l7_coordinator"), color=HILITE, width=2.8, height=0.9, size=22).move_to(RIGHT * 3.0 + UP * 0.6)
        never = txt(label("m7l7_missed_globally"), size=24, weight=BOLD, color=RLRED).next_to(coord, DOWN, buff=0.4)
        decomp = txt(label("m7l7_top_k_union"), size=28, color=GOOD).move_to(DOWN * 1.9)
        with self.say("16.99") as (tr, t):
            self.cue(tr, t, {"uz": "eng yuqoridagi key ta natija qismlarga ajraladigan", "en": "top k is decomposable"})
            self.play(FadeIn(decomp), FadeIn(s1), FadeIn(coord), run_time=0.9)
            self.cue(tr, t, {"uz": "toʻliqlik saqlanmaydi", "en": "Recall, however, is not preserved"})
            self.play(FadeIn(miss), FadeIn(missl), run_time=0.7)
            self.cue(tr, t, {"uz": "umumiy natijada ham yoʻqoladi", "en": "missed globally"})
            self.play(FadeIn(never), run_time=0.7)
        self.clear_all()

        # 16.100: re-measure after sharding
        rem = txt(label("m7l7_remeasure"), size=40, weight=BOLD, color=HILITE).move_to(UP * 0.6)
        same = VGroup(cross(0.2), txt(f"↓ {label('recall')}", size=28, color=RLRED)).arrange(RIGHT, buff=0.2).next_to(rem, DOWN, buff=0.5)
        with self.say("16.100") as (tr, t):
            self.cue(tr, t, {"uz": "butun tizim boʻyicha toʻliqlikni pasaytiradi", "en": "lowers end-to-end recall"})
            self.play(FadeIn(same), run_time=0.7)
            self.cue(tr, t, {"uz": "Shardlarga boʻlgandan keyin toʻliqlikni qayta oʻlchaymiz", "en": "We re-measure after we shard"})
            self.play(FadeIn(rem, shift=UP * 0.2), run_time=0.8)
        self.clear_all()


SCENES = ["S16Sharding"]
