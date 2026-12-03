"""11.64 transition."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    t_ = VGroup(*[chip(n, color=c, size=30) for n, c in (("AutoGen", ORCH), ("LangGraph", GOOD), ("CrewAI", HILITE))]).arrange(RIGHT, buff=0.5).move_to(UP * 0.3)
    with s.say("11.64") as (tr, t):
        s.cue(tr, t, {"uz": "qaysi freymvorklar bor", "en": "which frameworks"})
        s.play(FadeIn(t_), run_time=0.8)
    s.clear_all()
