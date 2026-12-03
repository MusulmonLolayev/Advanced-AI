"""18.96 a producer is another multiplicand; a rejecting agent is a different term."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    prod = VGroup(txt(" × ".join([f"{N['p_step']}"] * 3), size=44), cross(0.25)).arrange(DOWN, buff=0.25)
    rej = VGroup(txt(f"{N['p_draft']:.2f} + {1 - N['p_draft']:.2f} × {N['p_catch']:.2f} × {N['p_retry']:.2f}", size=44, color=GOOD), txt(label("m7l4_can_reject_short"), size=24, color=GOOD)).arrange(DOWN, buff=0.25)
    both = VGroup(prod, rej).arrange(DOWN, buff=0.9).move_to(UP * 0.3)
    with s.say("18.96") as (tr, t):
        s.cue(tr, t, {"uz": "faqat natija ishlab chiqaradigan agent", "en": "only produces is another multiplicand"})
        s.play(FadeIn(prod), run_time=0.9)
        s.cue(tr, t, {"uz": "Rad eta oladigan agent esa tenglamadagi boshqacha haddir", "en": "can reject is a different term"})
        s.play(FadeIn(rej), run_time=0.9)
    s.clear_all()
