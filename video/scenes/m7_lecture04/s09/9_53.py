"""9.53 unless a subagent can catch an error."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    ver = agent(label("verifier"), color=VERIF, width=2.8, loop=False)
    steps = VGroup(*[Rectangle(width=0.5, height=0.5, stroke_width=0, fill_color=SUB, fill_opacity=0.85) for _ in range(3)]).arrange(RIGHT, buff=0.08)
    g = VGroup(steps, ver).arrange(RIGHT, buff=0.7).move_to(UP * 0.3)
    rej = VGroup(Arrow(ver.get_left(), steps[-1].get_right(), buff=0.1, color=RLRED, stroke_width=4), txt(label("m7l4_can_reject_short"), size=26, color=RLRED)).arrange(DOWN, buff=0.1).next_to(g, DOWN, buff=0.4)
    with s.say("9.53") as (tr, t):
        s.cue(tr, t, {"uz": "xatoni ushlasa", "en": "it catches an error"})
        s.play(FadeIn(g), run_time=0.8)
        s.cue(tr, t, {"uz": "oldingi qadamni rad eta oladigan qadamdir", "en": "a step that can reject the previous one"})
        s.play(FadeIn(rej), run_time=0.8)
    s.clear_all()
