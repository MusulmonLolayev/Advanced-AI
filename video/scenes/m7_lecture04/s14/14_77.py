"""14.77 every subagent is a new place where retrieved text meets a tool."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    d = deleg_diagram(width=2.6).move_to(UP * 0.2)
    marks = VGroup(*[VGroup(DashedLine([-1.0, 0, 0], [1.0, 0, 0], color=HILITE, stroke_width=3)).next_to(sub, DOWN, buff=0.25) for sub in d.subs])
    with s.say("14.77") as (tr, t):
        s.cue(tr, t, {"uz": "chaqiruvni soʻrash bilan uni bajarish orasiga", "en": "requesting a call and executing it"})
        s.play(FadeIn(d), run_time=0.8)
        s.cue(tr, t, {"uz": "bu chegarani koʻpaytiradi", "en": "multiplies that boundary"})
        s.play(LaggedStart(*[Create(m) for m in marks], lag_ratio=0.3), run_time=1.2)
    s.clear_all()
