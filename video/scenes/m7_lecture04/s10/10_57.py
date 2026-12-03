"""10.57 the answer, between 0.80 and 0.94."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    rows = calc([f"{N['p_draft']:.2f} + {1 - N['p_draft']:.2f} × {N['p_catch_pause']:.2f} × {N['p_retry']:.2f} = {N['with_weaker_verifier_exact']}"], size=34).move_to(UP * 1.6)
    bars = VGroup(*[hbar(n, round(v * 100), 100, color=c, width=6.0, number=f"{v:.2f}") for n, v, c in
                    ((label("m7l4_drafter_alone"), N["p_draft"], GREY_B), (label("m7l4_weaker_verifier"), N["with_weaker_verifier"], HILITE), (label("m7l4_with_verifier"), N["with_verifier"], GOOD))]).arrange(DOWN, aligned_edge=RIGHT, buff=0.45).move_to(DOWN * 0.6 + LEFT * 0.3)
    with s.say("10.57") as (tr, t):
        s.cue(tr, t, {"uz": "nol butun mingdan toʻqqiz yuz oʻn ikki chiqadi", "en": "is zero point nine one two"})
        s.play(FadeIn(rows), run_time=0.9)
        s.cue(tr, t, {"uz": "Kuchsizroq tekshiruvchi ham yordam beradi", "en": "still helps, but less"})
        s.play(FadeIn(bars), run_time=1.0)
    s.clear_all()
