"""18.95 the verifier changes the shape of the calculation: detection."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    gain = VGroup(txt(f"{N['p_draft']:.2f}", size=48, color=GREY_B), txt("→", size=40), txt(f"{N['with_verifier']:.2f}", size=52, weight=BOLD, color=GOOD)).arrange(RIGHT, buff=0.4).move_to(LEFT * 3.4 + UP * 0.6)
    f = VGroup(txt("p^k", size=48), cross(0.25)).arrange(DOWN, buff=0.25).move_to(RIGHT * 3.4 + UP * 0.6)
    shape = txt("≠", size=44, color=HILITE).move_to(DOWN * 1.6)
    with s.say("18.95") as (tr, t):
        s.cue(tr, t, {"uz": "hisobning kirish qiymatlarini emas, balki shaklini oʻzgartiradi", "en": "changes the shape of the calculation"})
        s.play(FadeIn(shape), run_time=0.7)
        s.cue(tr, t, {"uz": "xatoni aniqlashdan keladi", "en": "comes from detection"})
        s.play(FadeIn(gain), run_time=0.8)
        s.cue(tr, t, {"uz": "aniqlashni umuman hisobga olmaydi", "en": "does not model detection at all"})
        s.play(FadeIn(f), run_time=0.8)
    s.clear_all()
