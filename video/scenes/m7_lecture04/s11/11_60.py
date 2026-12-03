"""11.60 the loop is short; what a framework sells is what is around it."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    s.section_card(11)
    loop = node(label("m7l4_own_loop"), color=ORCH, width=3.0, height=1.0, size=26).move_to(ORIGIN + UP * 0.2)
    around = VGroup(*[txt(label(k), size=24, color=GOOD) for k in ("m7l4_persist_state", "m7l4_resume_run", "m7l4_stream_output", "m7l4_see_what_happened")])
    around[0].move_to(LEFT * 4.3 + UP * 1.6)
    around[1].move_to(RIGHT * 4.3 + UP * 1.6)
    around[2].move_to(LEFT * 4.3 + DOWN * 1.3)
    around[3].move_to(RIGHT * 4.3 + DOWN * 1.3)
    for m_ in around:                                              # a longer (Uzbek) label stays inside the safe area
        m_.shift(RIGHT * max(0, -6.7 - m_.get_left()[0]) + LEFT * max(0, m_.get_right()[0] - 6.7))
    with s.say("11.60") as (tr, t):
        s.cue(tr, t, {"uz": "taxminan yuz qatorlik kod", "en": "about a hundred lines of Python"})
        s.play(FadeIn(loop), run_time=0.8)
        s.cue(tr, t, {"uz": "sikl atrofidagi hamma narsani sotadi", "en": "everything around the loop"})
        s.play(LaggedStart(*[FadeIn(a) for a in around], lag_ratio=0.4), run_time=2.0)
    s.clear_all()
