"""2.9 the subagent: prompt, action space, trajectory."""
NEEDS = ["cards"]
LEAVES = []

def scene(s, shared):
    cards = shared["cards"]
    with s.say("2.9") as (tr, t):
        s.cue(tr, t, {"uz": "oʻz prompti, oʻz harakatlar fazosi", "en": "its own prompt, its own action space"})
        s.play(FadeIn(cards[1]), run_time=0.9)
        s.cue(tr, t, {"uz": "yagona vositasi qidiruvdir", "en": "whose only tool is search"})
        s.play(Indicate(cards[1][2], color=HILITE, scale_factor=1.05), run_time=0.7)
