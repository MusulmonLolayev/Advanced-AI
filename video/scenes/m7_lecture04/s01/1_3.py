"""1.3 a tool returns a value; a subagent returns a value and runs its own loop."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    tool_ = node(label("m7_tool"), color=GREY_B, width=2.4, height=0.9)
    sub = agent(label("m7l4_subagent"), color=SUB, width=2.6, height=0.9)
    q1_, q2_ = txt(label("m7_question"), size=24, color=ORCH), txt(label("m7_question"), size=24, color=ORCH)
    v1_, v2_ = txt("→  ●", size=28, color=SUB), txt("→  ●", size=28, color=SUB)
    row1 = VGroup(q1_, tool_, v1_).arrange(RIGHT, buff=0.7).move_to(UP * 1.4)
    row2 = VGroup(q2_, sub, v2_).arrange(RIGHT, buff=0.7).move_to(DOWN * 0.8)
    again = VGroup(*[Arc(radius=0.3, start_angle=0.3, angle=4.5, color=SUB, stroke_width=3) for _ in range(2)]).arrange(RIGHT, buff=0.4).next_to(sub, DOWN, buff=0.35)
    with s.say("1.3") as (tr, t):
        s.cue(tr, t, {"uz": "Vosita qiymat qaytaradi", "en": "A tool returns a value"})
        s.play(FadeIn(row1), run_time=0.8)
        s.cue(tr, t, {"uz": "oʻz siklini yuritadi", "en": "runs its own loop"})
        s.play(FadeIn(row2), run_time=0.8)
        s.cue(tr, t, {"uz": "ikki marta qidirishi", "en": "it can search twice"})
        s.play(FadeIn(again), run_time=0.8)
    s.clear_all()
