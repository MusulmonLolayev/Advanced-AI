"""5.26 context that must not leak."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    a = VGroup(agent(label("verifier"), color=VERIF, width=2.8, loop=False), txt(label("m7l4_reads_reasoning"), size=22, color=RLRED)).arrange(DOWN, buff=0.3)
    b = VGroup(agent(label("verifier"), color=VERIF, width=2.8, loop=False), txt(label("m7l4_sees_no_reasoning"), size=22, color=GOOD)).arrange(DOWN, buff=0.3)
    pair = VGroup(a, b).arrange(RIGHT, buff=1.6).move_to(UP * 0.4)
    a[0][0].set_fill(RLRED, opacity=0.25)
    diff = txt("≠", size=48, weight=BOLD, color=HILITE).move_to(DOWN * 1.8)
    with s.say("5.26") as (tr, t):
        s.cue(tr, t, {"uz": "Ikkinchisi — sizib chiqmasligi kerak boʻlgan kontekst", "en": "The second is context that must not leak"})
        s.play(FadeIn(pair), run_time=0.9)
        s.cue(tr, t, {"uz": "uni koʻradigan tekshiruvchidan boshqacha tekshiruv", "en": "a different check from one that does"})
        s.play(FadeIn(diff), run_time=0.7)
        s.cue(tr, t, {"uz": "Ajratilganlik — aynan foydali xususiyat", "en": "The isolation is the feature"})
        s.play(Indicate(b, color=GOOD, scale_factor=1.05), run_time=0.7)
    s.clear_all()
