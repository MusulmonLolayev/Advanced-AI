"""Module 7, Lecture 7, section 7 (Part 0) — HNSW: a skip list over a proximity graph. Lines 7.41-7.45.
A schematic of the mechanism (three layers, shared x positions), not data; the sizes it names (N, N/M, N/M^2) are the slide's formula."""
from m7_lecture07_kit import *


class S07HNSW(Scene7):
    def construct(self):
        self.section_card(7)
        g = layers_graph(width=8.6, gap=1.3).move_to(RIGHT * 0.5 + DOWN * 0.1)
        names = VGroup(*[txt(f"{label('m7l7_layer')} {i}", size=22, color=GREY_B).next_to(g.layers[i], LEFT, buff=0.3).set_x(-5.6) for i in range(3)])
        for nm in names:
            nm.align_to([-6.5, 0, 0], LEFT)
        sizes = VGroup(txt("N", size=24, color=HILITE), txt("≈ N / M", size=24, color=HILITE), txt("≈ N / M²", size=24, color=HILITE))
        for i, sz in enumerate(sizes):
            sz.move_to([g.layers[i].get_right()[0] + 0.9, g.layers[i].get_center()[1], 0])
        # 7.41: a graph on layer 0
        with self.say("7.41") as (tr, t):
            self.cue(tr, t, {"uz": "ierarxik navigatsiyali kichik dunyo grafi", "en": "hierarchical navigable small world"})
            self.play(FadeIn(names[0]), run_time=0.5)
            self.cue(tr, t, {"uz": "Qirralari yaqin qoʻshnilarni bogʻlaydigan", "en": "edges join near neighbours"})
            self.play(FadeIn(g.layers[0], lag_ratio=0.05), Create(g.links[0]), run_time=1.4)
        # 7.42: sparser copies above
        with self.say("7.42") as (tr, t):
            self.cue(tr, t, {"uz": "siyrakroq nusxalarini", "en": "sparser copies above it"})
            self.play(FadeIn(g.layers[1]), Create(g.links[1]), FadeIn(names[1]), run_time=0.9)
            self.play(FadeIn(g.layers[2]), Create(g.links[2]), FadeIn(names[2]), run_time=0.9)
            self.cue(tr, t, {"uz": "Nolinchi qatlamda barcha en ta tugun", "en": "Layer zero holds all n nodes"})
            self.play(FadeIn(sizes[0]), run_time=0.4)
            self.cue(tr, t, {"uz": "birinchi qatlamda taxminan en ning em ga nisbaticha", "en": "layer one holds about n over m"})
            self.play(FadeIn(sizes[1]), FadeIn(sizes[2]), run_time=0.6)
        # 7.43: enter at the top, walk greedily, drop a layer
        P = g.pos
        path = [(2, 0), (2, 5), (1, 5), (1, 7), (0, 7), (0, 8)]
        q = Dot(P[(0, 8)].get_center() + DOWN * 0.45, radius=0.1, color=RLRED)
        segs = VGroup(*[Line(P[a].get_center(), P[b].get_center(), color=HILITE, stroke_width=6) for a, b in zip(path[:-1], path[1:])])
        with self.say("7.43") as (tr, t):
            self.play(FadeIn(q), run_time=0.4)
            self.cue(tr, t, {"uz": "ochkoʻz usulda pastga qarab yuradi", "en": "walks greedily downhill"})
            self.play(*[P[k].animate.set_color(HILITE) for k in path[:1]], Create(segs[0]), run_time=0.8)
            self.cue(tr, t, {"uz": "bir qatlam pastga tushadi", "en": "drops one layer"})
            self.play(Create(segs[1]), run_time=0.6)
            self.play(Create(segs[2]), Create(segs[3]), run_time=0.9)
            self.play(Create(segs[4]), *[P[k].animate.set_color(HILITE) for k in path[1:]], run_time=0.8)
        # 7.44: skip list
        express = txt("⇒", size=36, color=HILITE).move_to([5.3, P[(2, 0)].get_center()[1] + 0.55, 0])
        street = txt("⇒", size=36, color=GREY_B).move_to([-4.6, P[(0, 0)].get_center()[1] - 0.6, 0])
        with self.say("7.44") as (tr, t):
            self.cue(tr, t, {"uz": "sakrovchi roʻyxatdir", "en": "skip list"})
            self.play(Indicate(g.links[2], color=HILITE), run_time=0.8)
            self.cue(tr, t, {"uz": "tezkor yoʻlaklarga", "en": "express lanes"})
            self.play(FadeIn(express), run_time=0.5)
            self.cue(tr, t, {"uz": "mahalliy koʻchalar xaritasidir", "en": "local street map"})
            self.play(FadeIn(street), run_time=0.5)
        # 7.45: which nodes go up?
        ask = txt(label("m7l7_which_nodes_up"), size=36, weight=BOLD, color=HILITE).to_edge(UP, buff=SAFE + 0.2)
        with self.say("7.45") as (tr, t):
            self.cue(tr, t, {"uz": "qaysi tugunlar yuqori qatlamlarda turadi", "en": "which nodes get to live in the upper layers"})
            self.play(FadeIn(ask, shift=DOWN * 0.2), run_time=0.7)
            self.cue(tr, t, {"uz": "qandaydir qoida boʻlishi kerak", "en": "there must be a rule"})
            self.play(Indicate(ask, color=WHITE, scale_factor=1.05), run_time=0.7)
        self.clear_all()


SCENES = ["S07HNSW"]
