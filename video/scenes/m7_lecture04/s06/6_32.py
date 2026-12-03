"""6.32 it destroys isolation: everything leaks to everyone; it is also memory shared."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    sp = shared_picture().move_to(UP * 0.6)
    leak = VGroup(*[Arrow(sp.ags[i].get_bottom(), sp.ags[j].get_bottom(), path_arc=0.9, buff=0.1, color=RLRED, stroke_width=3, tip_length=0.15) for i, j in ((0, 1), (1, 2), (2, 0))])
    bad = txt(label("m7l4_isolation_gone"), size=28, weight=BOLD, color=RLRED).move_to(DOWN * 2.0)
    with s.say("6.32") as (tr, t):
        s.play(FadeIn(sp), run_time=0.6)
        s.cue(tr, t, {"uz": "ajratilganlikni yoʻq qiladi", "en": "destroys the isolation"})
        s.play(LaggedStart(*[Create(l) for l in leak], lag_ratio=0.3), FadeIn(bad), run_time=1.4)
        s.cue(tr, t, {"uz": "bir nechta agent bitta xotirani birgalikda ishlatganda xotiraga nima boʻladi", "en": "what happens to memory when several agents share it"})
        s.play(Indicate(bad, color=RLRED), run_time=0.8)
    s.clear_all()
