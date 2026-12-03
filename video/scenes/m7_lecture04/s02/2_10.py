"""2.10 delegation: only the context needed."""
NEEDS = ["cards"]
LEAVES = []

def scene(s, shared):
    cards = shared["cards"]
    with s.say("2.10") as (tr, t):
        s.cue(tr, t, {"uz": "pastga uzatishni vazifani topshirish deymiz", "en": "Delegation is handing a subtask down"})
        s.play(FadeIn(cards[2]), run_time=0.9)
        s.cue(tr, t, {"uz": "qoralama javob emas", "en": "not the draft"})
        s.play(Indicate(cards[2][2], color=HILITE, scale_factor=1.05), run_time=0.7)
