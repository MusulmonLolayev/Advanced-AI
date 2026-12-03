"""16.85 recovery needs a detector; p^k does not model one: 0.80 -> 0.94."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    f = txt("p^k", size=56).move_to(LEFT * 3.6 + UP * 1.0)
    nodet = cross(0.25).next_to(f, DOWN, buff=0.3)
    det = agent(label("m7l4_detector"), color=VERIF, width=2.6, loop=False).move_to(RIGHT * 3.4 + UP * 1.0)
    gain = VGroup(txt(f"{N['p_draft']:.2f}", size=44, color=GREY_B), txt("→", size=40), txt(f"{N['with_verifier']:.2f}", size=48, weight=BOLD, color=GOOD)).arrange(RIGHT, buff=0.4).move_to(DOWN * 1.4)
    with s.say("16.85") as (tr, t):
        s.cue(tr, t, {"uz": "Tiklash uchun xatoni aniqlovchi kerak", "en": "Recovery needs a detector"})
        s.play(FadeIn(det), run_time=0.7)
        s.cue(tr, t, {"uz": "Pi ning key darajasi formulasi", "en": "The formula p to the k assumes"})
        s.play(FadeIn(f), FadeIn(nodet), run_time=0.8)
        s.cue(tr, t, {"uz": "Tekshiruvchi bizga aynan shuni berdi", "en": "That is what the verifier bought us"})
        s.play(FadeIn(gain), run_time=0.8)
    s.clear_all()
