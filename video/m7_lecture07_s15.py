"""Module 7, Lecture 7, section 15 (Part 1) — why graph indexes resist deletion. Lines 15.93-15.96. A schematic of the mechanism (a small graph); no numbers."""
from m7_lecture07_kit import *


def small_graph():
    """Seven nodes, a bridge node in the middle: returns (nodes dict, links list of (a, b, Line))."""
    pos = {0: (-4.2, 0.6), 1: (-3.0, -0.6), 2: (-2.0, 0.8), 3: (0.0, 0.0), 4: (2.0, 0.8), 5: (3.0, -0.6), 6: (4.2, 0.6)}
    edges = [(0, 1), (0, 2), (1, 2), (2, 3), (3, 4), (4, 5), (4, 6), (5, 6)]
    nodes = {i: Dot([x, y, 0], radius=0.14, color=GREY_B) for i, (x, y) in pos.items()}
    links = [(a, b, Line(nodes[a].get_center(), nodes[b].get_center(), color=GOOD, stroke_width=3)) for a, b in edges]
    return nodes, links


class S15Deletion(Scene7):
    def construct(self):
        self.section_card(15)
        nodes, links = small_graph()
        graph = VGroup(*[l for _, _, l in links], *nodes.values()).move_to(UP * 0.5)
        newn = Dot([0.0, 1.9, 0], radius=0.14, color=HILITE)
        new_links = VGroup(*[Line(newn.get_center(), nodes[i].get_center(), color=HILITE, stroke_width=3) for i in (2, 4)])
        with self.say("15.93") as (tr, t):
            self.play(FadeIn(graph), run_time=0.9)
            self.cue(tr, t, {"uz": "ketma-ket qoʻshishdan", "en": "repeated insertion"})
            self.play(FadeIn(newn), Create(new_links), run_time=1.0)
            self.cue(tr, t, {"uz": "qoʻshnilariga bogʻlanadi", "en": "links to its neighbours"})
            self.play(Indicate(new_links, color=HILITE), run_time=0.6)
        self.clear_all()

        nodes, links = small_graph()
        graph = VGroup(*[l for _, _, l in links], *nodes.values()).move_to(UP * 0.5)
        route = txt("→  ●  →", size=34, color=GREY_B).move_to(DOWN * 1.8)
        gone = cross(0.3).move_to(nodes[3].get_center())
        cut = VGroup(*[l for a, b, l in links if 3 in (a, b)])
        with self.say("15.94") as (tr, t):
            self.play(FadeIn(graph), run_time=0.6)
            self.cue(tr, t, {"uz": "yoʻl hamdir", "en": "also a route"})
            self.play(nodes[3].animate.set_color(HILITE), FadeIn(route), run_time=0.7)
            self.cue(tr, t, {"uz": "graf qismlarini ham bir-biridan uzib qoʻyishi", "en": "disconnect parts of the graph"})
            self.play(FadeOut(cut), FadeIn(gone), nodes[3].animate.set_color(RLRED), run_time=0.9)
            self.play(*[nodes[i].animate.set_color(RLRED) for i in (4, 5, 6)], run_time=0.6)
        self.clear_all()

        nodes, links = small_graph()
        graph = VGroup(*[l for _, _, l in links], *nodes.values()).move_to(UP * 0.5)
        nodes[3].set_color(GREY_D)
        stone = txt(label("m7l7_tombstone"), size=30, weight=BOLD, color=HILITE).move_to(DOWN * 1.5)
        hidden = txt("✕", size=30, color=GREY_B).next_to(stone, DOWN, buff=0.25)
        grow = txt("↑ N", size=30, color=RLRED).next_to(hidden, DOWN, buff=0.25)
        with self.say("15.95") as (tr, t):
            self.play(FadeIn(graph), run_time=0.6)
            self.cue(tr, t, {"uz": "Tugunni oʻchirilgan deb belgilaymiz", "en": "mark the node deleted"})
            self.play(FadeIn(stone), run_time=0.6)
            self.cue(tr, t, {"uz": "natijalardan filtrlab tashlaymiz", "en": "filter it from the results"})
            self.play(FadeIn(hidden), run_time=0.5)
            self.cue(tr, t, {"uz": "indeks oʻsishda davom etadi", "en": "keeps growing"})
            self.play(FadeIn(grow), run_time=0.6)
        self.clear_all()

        flow = flow_row([label("m7l7_old_version"), label("m7l7_rebuild_live"), label("m7l7_new_version")], colors=[GREY_B, HILITE, GOOD], width=3.2, height=0.9, size=24, buff=0.7).move_to(UP * 0.6)
        gap = txt(label("m7l7_design_gap"), size=30, weight=BOLD, color=RLRED).move_to(DOWN * 1.5)
        with self.say("15.96") as (tr, t):
            self.cue(tr, t, {"uz": "vaqti-vaqti bilan ixchamlash", "en": "periodic compaction"})
            self.play(FadeIn(flow[0][0]), run_time=0.5)
            self.cue(tr, t, {"uz": "indeksni amaldagi vektorlardan qayta quramiz", "en": "rebuild the index from the live vectors"})
            self.play(FadeIn(flow[0][1]), FadeIn(flow[1][0]), run_time=0.7)
            self.play(FadeIn(flow[0][2]), FadeIn(flow[1][1]), run_time=0.6)
            self.cue(tr, t, {"uz": "loyihalashdagi kamchilik", "en": "a design gap, not a bug"})
            self.play(FadeIn(gap), run_time=0.7)
        self.clear_all()


SCENES = ["S15Deletion"]
