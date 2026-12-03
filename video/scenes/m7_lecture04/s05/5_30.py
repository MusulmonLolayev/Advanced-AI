"""5.30 transition: two ways to pass things."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    two = VGroup(chip(label("m7l4_shared_state"), color=ORCH, size=32), chip(label("m7l4_structured_messages"), color=SUB, size=32)).arrange(RIGHT, buff=0.7).move_to(UP * 0.3)
    with s.say("5.30") as (tr, t):
        s.cue(tr, t, {"uz": "Buning ikki yoʻli bor", "en": "There are two ways to do it"})
        s.play(FadeIn(two, lag_ratio=0.4), run_time=1.2)
    s.clear_all()
