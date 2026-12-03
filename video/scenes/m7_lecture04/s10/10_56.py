"""10.56 pause: a verifier that catches 70 percent."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    card = pause_card(label("m7l4_pause_weaker"), tagged(f"{round(N['p_catch_pause'] * 100)}%", label("m7l4_caught_short"), size=34, value_color=HILITE, value_weight=BOLD))
    with s.say("10.56") as (tr, t):
        s.play(FadeIn(card), run_time=0.6)
    s.hands_on()
    s.clear_all()
