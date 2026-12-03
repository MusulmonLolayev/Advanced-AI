"""2.11 the handoff: small and typed."""
NEEDS = ["cards"]
LEAVES = []

def scene(s, shared):
    cards = shared["cards"]
    with s.say("2.11") as (tr, t):
        s.cue(tr, t, {"uz": "Orqaga qaytib keladigan narsani", "en": "The handoff is what comes back"})
        s.play(FadeIn(cards[3]), run_time=0.9)
        s.cue(tr, t, {"uz": "suhbatning toʻliq yozuvi emas", "en": "not a transcript"})
        s.play(Indicate(cards[3][2], color=RLRED, scale_factor=1.05), run_time=0.7)
    s.clear_all()
