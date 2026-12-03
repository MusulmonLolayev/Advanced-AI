"""4.22 pause."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    card = pause_card(label("m7l4_pause_sees"))
    with s.say("4.22") as (tr, t):
        s.play(FadeIn(card), run_time=0.6)
    s.hands_on()
    s.clear_all()
