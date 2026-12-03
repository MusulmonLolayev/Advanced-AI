"""3.15 each runs its own loop, its own scratchpad, its own action space."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    d = deleg_diagram()
    pads = VGroup(*[window_box(2.2, 1.1, color=c) for c in (SUB, SUB, VERIF)])
    for p, sub in zip(pads, d.subs):
        p.next_to(sub, DOWN, buff=0.45)
    with s.say("3.15") as (tr, t):
        s.play(FadeIn(d), run_time=0.6)
        s.cue(tr, t, {"uz": "ReAct siklini yuritadi", "en": "its own ReAct loop"})
        s.play(*[Indicate(sub[2], color=HILITE, scale_factor=1.3) for sub in d.subs], run_time=0.8)
        s.cue(tr, t, {"uz": "boshqalar hech qachon koʻrmaydigan kontekst", "en": "a context the others never see"})
        s.play(FadeIn(pads), run_time=0.9)
    s.clear_all()
