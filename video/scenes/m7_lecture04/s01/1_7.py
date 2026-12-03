"""1.7 name the four pieces."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    chips = VGroup(*[chip(label(k), color=c, size=30) for k, c in (("m7l4_orchestrator", ORCH), ("m7l4_subagent", SUB), ("m7l4_delegation", HILITE), ("m7l4_handoff", RLRED))]).arrange(RIGHT, buff=0.5)
    if chips.width > 13.2:                                         # the Uzbek labels are longer: fit the row
        chips.scale_to_fit_width(13.2)
    chips.move_to(UP * 0.3)
    with s.say("1.7") as (tr, t):
        s.cue(tr, t, {"uz": "qismlarga aniq nom berib olaylik", "en": "let's name the pieces"})
        s.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in chips], lag_ratio=0.3), run_time=1.6)
    s.clear_all()
