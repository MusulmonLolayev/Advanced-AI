"""13.74 the alternative to part zero: a shared world plus memory, not delegation."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    a = txt(label("m7l4_delegation"), size=32, weight=BOLD, color=ORCH)
    b = txt(label("m7l4_shared_world"), size=32, weight=BOLD, color=GOOD)
    both = VGroup(a, txt("≠", size=36, color=GREY_B), b).arrange(RIGHT, buff=0.9).move_to(UP * 0.3)
    with s.say("13.74") as (tr, t):
        s.cue(tr, t, {"uz": "nolinchi qismga muqobil yoʻl", "en": "the alternative to part zero"})
        s.play(FadeIn(a), run_time=0.7)
        s.cue(tr, t, {"uz": "umumiy dunyo va har bir agentning oʻz xotirasi", "en": "a shared world and per-agent memory"})
        s.play(FadeIn(both[1:]), run_time=0.9)
    s.clear_all()
