"""15.83 the boundary is the specification."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    ver = agent(label("verifier"), color=VERIF, width=2.8, loop=False).move_to(LEFT * 3.4 + UP * 0.6)
    space = VGroup(check_row(label("m7l4_read_one"), ok=True, size=26), check_row(label("m7_search"), ok=False, size=26)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 0.9 + UP * 0.6)
    spec = txt(label("m7l4_does_support"), size=28, color=HILITE).move_to(DOWN * 0.7)
    with s.say("15.83") as (tr, t):
        s.cue(tr, t, {"uz": "Chegaraning oʻzi spetsifikatsiya hisoblanadi", "en": "The boundary is the specification"})
        s.play(FadeIn(ver), FadeIn(space), run_time=0.9)
        s.cue(tr, t, {"uz": "qaysi savolga javob berilayotganini", "en": "which question is being answered"})
        s.play(FadeIn(spec), run_time=0.8)
        s.cue(tr, t, {"uz": "promptdagi soʻzlarning oʻzi esa bosim ostida bardosh bermaydi", "en": "prompt wording alone will not hold"})
        s.play(Indicate(spec, color=HILITE), run_time=0.7)
    s.clear_all()
