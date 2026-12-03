"""10.55 0.80 -> 0.94; the new agent can say no."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    b1 = hbar(label("m7l4_drafter_alone"), round(N["p_draft"] * 100), 100, color=GREY_B, width=6.0, number=f"{N['p_draft']:.2f}")
    b2 = hbar(label("m7l4_with_verifier"), round(N["with_verifier"] * 100), 100, color=GOOD, width=6.0, number=f"{N['with_verifier']:.2f}")
    bars = VGroup(b1, b2).arrange(DOWN, aligned_edge=RIGHT, buff=0.6).move_to(UP * 0.8 + LEFT * 0.3)
    no = txt(label("m7l4_can_say_no"), size=34, weight=BOLD, color=HILITE).move_to(DOWN * 1.5)
    with s.say("10.55") as (tr, t):
        s.cue(tr, t, {"uz": "har qanday prompt oʻzgarishi berishi mumkin boʻlgan yutuqdan kattaroq", "en": "a bigger gain than any prompt change"})
        s.play(FadeIn(bars), run_time=0.9)
        s.cue(tr, t, {"uz": "yangi agent «yoʻq» deya oladi", "en": "the new agent can say no"})
        s.play(FadeIn(no), run_time=0.7)
    s.clear_all()
