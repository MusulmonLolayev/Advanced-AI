"""12.70 our pipeline is a graph: three nodes, a typed state, a retry edge."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    ns = VGroup(*[agent(label(k), color=c, width=2.5, height=0.8, loop=False) for k, c in (("retriever", SUB), ("m7l4_drafter", SUB), ("verifier", VERIF))]).arrange(RIGHT, buff=0.9).move_to(UP * 0.8)
    es = VGroup(*[Arrow(ns[i].get_right(), ns[i + 1].get_left(), buff=0.1, color=GREY_B, stroke_width=4) for i in range(2)])
    retry = CurvedArrow(ns[2].get_bottom() + DOWN * 0.05, ns[1].get_bottom() + DOWN * 0.05, angle=-TAU / 4, color=RLRED)
    rl = txt(label("retry"), size=22, color=RLRED).next_to(retry, DOWN, buff=0.1)
    verdict = VGroup(txt(label("m7l4_graph"), size=34, weight=BOLD, color=GOOD), tick(0.2)).arrange(RIGHT, buff=0.3).move_to(DOWN * 2.4)
    with s.say("12.70") as (tr, t):
        s.cue(tr, t, {"uz": "qatʼiy ketma-ketlik", "en": "a fixed sequence with one edge going back"})
        s.play(FadeIn(ns), Create(es), run_time=1.0)
        s.play(Create(retry), FadeIn(rl), run_time=0.8)
        s.cue(tr, t, {"uz": "grafning shakli", "en": "the shape of a graph"})
        s.play(FadeIn(verdict), run_time=0.7)
    s.clear_all()
