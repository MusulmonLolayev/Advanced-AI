"""4.24 transition."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    t_ = VGroup(tick(0.35), cross(0.35)).arrange(RIGHT, buff=1.2).move_to(UP * 0.3)
    with s.say("4.24") as (tr, t):
        s.cue(tr, t, {"uz": "nima yaxshi ajralishini", "en": "what splits cleanly"})
        s.play(FadeIn(t_), run_time=0.8)
    s.clear_all()
