"""4.21 the verifier's ignorance is the point."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    a = VGroup(agent(label("verifier"), color=VERIF, width=2.8), VGroup(tick(0.3), txt(label("m7l4_supported"), size=30, color=GOOD)).arrange(RIGHT, buff=0.3)).arrange(DOWN, buff=0.6).move_to(UP * 0.3)
    reason = VGroup(txt(label("m7l4_reasoning"), size=24, color=GREY_B), cross(0.2)).arrange(RIGHT, buff=0.25).next_to(a, LEFT, buff=0.6)
    with s.say("4.21") as (tr, t):
        s.cue(tr, t, {"uz": "Tekshiruvchining hech narsadan bexabar boʻlishi", "en": "The verifier's ignorance is the point"})
        s.play(FadeIn(a[0]), FadeIn(reason), run_time=0.8)
        s.cue(tr, t, {"uz": "rozi boʻlishga koʻndirib boʻlmaydi", "en": "talked into agreeing"})
        s.play(FadeIn(a[1]), run_time=0.8)
    s.clear_all()
