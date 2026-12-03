"""2.8 the orchestrator, with the question it receives."""
NEEDS = []
LEAVES = ["cards"]

def scene(s, shared):
    s.section_card(2)
    cards = [defcard(label("m7l4_orchestrator"), label("m7l4_def_orchestrator"), color=ORCH),
             defcard(label("m7l4_subagent"), label("m7l4_def_subagent"), color=SUB),
             defcard(label("m7l4_delegation"), label("m7l4_def_delegation"), color=HILITE),
             defcard(label("m7l4_handoff"), label("m7l4_def_handoff"), color=RLRED)]
    grid = VGroup(*cards).arrange_in_grid(rows=2, cols=2, buff=(0.4, 0.4)).move_to(UP * 0.1)
    with s.say("2.8") as (tr, t):
        s.cue(tr, t, {"uz": "Vazifaning egasi boʻlib", "en": "The orchestrator is the agent that owns the task"})
        s.play(FadeIn(cards[0]), run_time=0.9)
        s.cue(tr, t, {"uz": "savolni qabul qiladigan", "en": "receives the question"})
        s.play(Indicate(cards[0][2], color=ORCH, scale_factor=1.05), run_time=0.7)
    shared["cards"] = cards
