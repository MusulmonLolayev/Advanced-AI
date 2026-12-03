"""18.97 lecture 8 grades trajectories; the fourth sprint measures abstention."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    l8 = txt(label("m7l4_lecture_8"), size=30, weight=BOLD, color=ORCH)
    s4 = txt({3: label("sprint_3"), 4: label("sprint_4")}[N['sprint_harness']], size=30, weight=BOLD, color=HILITE)
    pair = VGroup(l8, s4).arrange(RIGHT, buff=1.8).move_to(UP * 0.4)
    with s.say("18.97") as (tr, t):
        s.cue(tr, t, {"uz": "sakkizinchi maʼruzada faqat javoblarni emas, traektoriyalarni ham baholaymiz", "en": "lecture eight grades trajectories"})
        s.play(FadeIn(l8), run_time=0.8)
        s.cue(tr, t, {"uz": "oʻchirilgan modda sinovi", "en": "deleted-span holdout"})
        s.play(FadeIn(s4), run_time=0.8)
    s.clear_all()
