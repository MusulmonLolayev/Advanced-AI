"""3.16 nothing new: each box is the Lecture 1 loop; one loop can start another."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    loop = VGroup(node(label("m7_thought"), color=THINK, width=2.0, height=0.7, size=22), node(label("m7_action"), color=GOOD, width=2.0, height=0.7, size=22),
                  node(label("m7_observation"), color=GREY_B, width=2.0, height=0.7, size=22)).arrange(RIGHT, buff=0.5)
    loop2 = loop.copy().scale(0.7)
    a = VGroup(loop, loop2).arrange(DOWN, buff=0.9).move_to(UP * 0.2)
    start = Arrow(loop[1].get_bottom(), loop2[1].get_top(), buff=0.1, color=HILITE, stroke_width=5)
    with s.say("3.16") as (tr, t):
        s.cue(tr, t, {"uz": "birinchi maʼruzadagi siklning xuddi oʻzi", "en": "Each box is the loop of the first lecture"})
        s.play(FadeIn(loop), run_time=0.8)
        s.cue(tr, t, {"uz": "bitta sikl boshqasini ishga tushira oladi", "en": "one loop can start another"})
        s.play(FadeIn(loop2), GrowArrow(start), run_time=1.0)
    s.clear_all()
