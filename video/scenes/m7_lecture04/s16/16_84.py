"""16.84 three levers on reliability; delegation made two of them worse."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    s.section_card(16)
    levers = VGroup(*[VGroup(txt(label(k), size=30, color=WHITE), (cross(0.2) if bad else txt("", size=10))).arrange(RIGHT, buff=0.4) for k, bad in (("m7_fewer", True), ("m7_better", True), ("m7l4_recovery", False))]).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(UP * 0.5)
    with s.say("16.84") as (tr, t):
        s.cue(tr, t, {"uz": "kamroq qadam, yaxshiroq qadam va tiklash", "en": "fewer steps, better steps, and recovery"})
        s.play(LaggedStart(*[FadeIn(l) for l in levers], lag_ratio=0.5), run_time=1.6)
        s.cue(tr, t, {"uz": "dastlabki ikkitasini yomonlashtirishini", "en": "makes the first two worse"})
        s.play(*[Indicate(levers[i], color=RLRED, scale_factor=1.05) for i in (0, 1)], run_time=0.8)
        s.cue(tr, t, {"uz": "butun tuzilma unga tayanishi kerak", "en": "has to carry the design"})
        s.play(Indicate(levers[2], color=GOOD, scale_factor=1.1), run_time=0.8)
    s.clear_all()
