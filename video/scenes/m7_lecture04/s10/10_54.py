"""10.54 the verifier's arithmetic, term by term (the slide's assumptions)."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    s.section_card(10)
    f = VGroup(txt(f"{N['p_draft']:.2f}", size=40, color=GREY_A), txt("+", size=40), txt(f"{1 - N['p_draft']:.2f}", size=40, color=RLRED), txt("×", size=34),
               txt(f"{N['p_catch']:.2f}", size=40, color=VERIF), txt("×", size=34), txt(f"{N['p_retry']:.2f}", size=40, color=SUB), txt("=", size=40),
               txt(f"{N['with_verifier']:.2f}", size=48, weight=BOLD, color=HILITE)).arrange(RIGHT, buff=0.22)
    names = VGroup(txt("●", size=20, color=GREY_B).next_to(f[0], UP, buff=0.35), txt("✕", size=20, color=RLRED).next_to(f[2], UP, buff=0.35),
                   txt(label("m7l4_caught_short"), size=20, color=VERIF).next_to(f[4], UP, buff=0.35), txt(label("retry"), size=20, color=SUB).next_to(f[6], UP, buff=0.35))
    g = hypo(VGroup(f, names), note=True).move_to(UP * 0.4)
    with s.say("10.54") as (tr, t):
        s.cue(tr, t, {"uz": "javob tuzuvchi sakson foiz holatda toʻgʻri", "en": "the drafter is right eighty percent"})
        s.play(FadeIn(g[0]), FadeIn(f[0]), FadeIn(names[0]), FadeIn(rec(3)), run_time=0.9)
        s.cue(tr, t, {"uz": "tekshiruvchi yomon qoralama javobni toʻqson foiz holatda ushlaydi", "en": "a verifier catches a bad draft"})
        s.play(FadeIn(f[1:6]), FadeIn(names[1:3]), run_time=1.0)
        s.cue(tr, t, {"uz": "bitta qayta urinish esa sakson foiz holatda toʻgʻri", "en": "one retry is right"})
        s.play(FadeIn(f[6]), FadeIn(names[3]), run_time=0.7)
        s.cue(tr, t, {"uz": "nol butun yuzdan toʻqson toʻrtgacha", "en": "which is zero point nine four"})
        s.play(FadeIn(f[7:]), FadeIn(g[2:]), run_time=0.8)
    s.clear_all()
