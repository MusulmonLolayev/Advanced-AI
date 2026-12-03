"""9.51 worse on both."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    r = VGroup(VGroup(txt(label("m7l4_cost_under_caching"), size=30, color=GREY_B), txt(label("m7l4_worse"), size=30, weight=BOLD, color=RLRED), cross(0.2)).arrange(RIGHT, buff=0.5),
               VGroup(txt(label("m7l4_reliability"), size=30, color=GREY_B), txt(label("m7l4_worse"), size=30, weight=BOLD, color=RLRED), cross(0.2)).arrange(RIGHT, buff=0.5)).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(UP * 0.4)
    dflt = VGroup(cross(0.25), cross(0.25)).arrange(RIGHT, buff=0.4).move_to(DOWN * 1.6)
    with s.say("9.51") as (tr, t):
        s.cue(tr, t, {"uz": "kesh sharoitidagi narx", "en": "the cost under caching"})
        s.play(FadeIn(r[0]), run_time=0.8)
        s.cue(tr, t, {"uz": "va ishonchlilik boʻyicha", "en": "and the reliability"})
        s.play(FadeIn(r[1]), run_time=0.8)
        s.cue(tr, t, {"uz": "aynan shuni oldindan kutishimiz kerak", "en": "default expectation"})
        s.play(FadeIn(dflt), run_time=0.7)
    s.clear_all()
