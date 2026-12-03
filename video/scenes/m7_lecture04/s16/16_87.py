"""16.87 which failures are observable, and by whom."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    q = txt(label("m7l4_observable_by_whom"), size=38, weight=BOLD, color=HILITE).move_to(UP * 0.3)
    with s.say("16.87") as (tr, t):
        s.cue(tr, t, {"uz": "qaysi xatolar koʻrinadi", "en": "which failures are observable"})
        s.play(FadeIn(q), run_time=0.9)
    s.clear_all()
