"""5.25 independent subtasks run in parallel."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    s.section_card(5)
    vs = VGroup(*[agent(label("verifier"), color=VERIF, width=2.6, loop=False) for _ in range(3)]).arrange(RIGHT, buff=0.7).move_to(UP * 0.8)
    ids = VGroup(*[mono("…", size=22, color=GREY_B).next_to(v, DOWN, buff=0.2) for v in vs])
    par = txt(label("m7l4_parallel"), size=30, weight=BOLD, color=GOOD).move_to(DOWN * 1.6)
    with s.say("5.25") as (tr, t):
        s.cue(tr, t, {"uz": "Yaxshi ajraladigan birinchi narsa", "en": "The first thing that splits well"})
        s.play(FadeIn(vs), FadeIn(ids), run_time=0.9)
        s.cue(tr, t, {"uz": "bir-birini hech qachon koʻrmaydigan", "en": "never see each other"})
        s.play(*[Indicate(v, color=HILITE, scale_factor=1.05) for v in vs], run_time=0.8)
        s.cue(tr, t, {"uz": "ketma-ket bajariladigan ish parallel ishga aylanadi", "en": "sequential work becomes parallel"})
        s.play(FadeIn(par), run_time=0.7)
    s.clear_all()
