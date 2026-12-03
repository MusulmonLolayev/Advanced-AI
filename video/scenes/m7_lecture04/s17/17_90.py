"""17.90 the honest answer is what the fourth sprint measures."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    ans = txt(label("m7l4_could_not_support"), size=36, weight=BOLD, color=HILITE).move_to(UP * 0.8)
    tag = txt({3: label("sprint_3"), 4: label("sprint_4")}[N['sprint_harness']], size=28, weight=BOLD, color=GREY_A).move_to(DOWN * 1.0)
    with s.say("17.90") as (tr, t):
        s.cue(tr, t, {"uz": "Aynan shu halol javobni", "en": "That honest answer"})
        s.play(FadeIn(ans), run_time=0.8)
        s.cue(tr, t, {"uz": "toʻrtinchi bosqich oʻlchaydi", "en": "the fourth sprint measures"})
        s.play(FadeIn(tag), run_time=0.8)
    s.clear_all()
