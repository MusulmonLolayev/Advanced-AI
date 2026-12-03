"""12.68 conversation, graph, team: match the noun to the problem."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    nouns = VGroup(*[txt(label(k), size=44, weight=BOLD, color=c) for k, c in (("m7l4_conversation", ORCH), ("m7l4_graph", GOOD), ("m7l4_team", HILITE))]).arrange(RIGHT, buff=1.0).move_to(UP * 1.0)
    match = VGroup(tick(0.25), txt("↔", size=30), txt("?", size=30)).arrange(RIGHT, buff=0.3).move_to(DOWN * 1.0)
    with s.say("12.68") as (tr, t):
        s.cue(tr, t, {"uz": "Suhbat, graf, jamoa", "en": "Conversation, graph, team"})
        s.play(LaggedStart(*[FadeIn(n) for n in nouns], lag_ratio=0.4), run_time=1.4)
        s.cue(tr, t, {"uz": "muammomiz aslida qanday qismlarga ajralishiga mos keladigan", "en": "matches how our problem actually decomposes"})
        s.play(FadeIn(match), run_time=0.8)
    s.clear_all()
