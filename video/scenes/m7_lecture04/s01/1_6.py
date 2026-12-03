"""1.6 the question is never "more agents?"."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    q = txt(label("m7l4_own_context_q"), size=36, weight=BOLD, color=HILITE).move_to(UP * 0.4)
    sub = VGroup(window_box(1.6, 1.0), window_box(1.6, 1.0)).arrange(RIGHT, buff=0.5).next_to(q, DOWN, buff=0.6)
    with s.say("1.6") as (tr, t):
        s.cue(tr, t, {"uz": "savol hech qachon", "en": "So the question is never"})
        s.play(FadeIn(q), run_time=0.8)
        s.cue(tr, t, {"uz": "bu ikkinchi traektoriyaga arziydimi", "en": "worth a second trajectory"})
        s.play(FadeIn(sub), run_time=0.7)
    s.clear_all()
