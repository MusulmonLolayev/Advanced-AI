"""8.46 pause."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    card = pause_card(label("m7l4_pause_cheaper"))
    with s.say("8.46") as (tr, t):
        s.play(FadeIn(card), run_time=0.6)
    s.hands_on()
    s.clear_all()
