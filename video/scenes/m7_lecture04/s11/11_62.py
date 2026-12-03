"""11.62 write the loop ourselves; we see where the tokens went."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    mine = node(label("m7l4_own_loop"), color=ORCH, width=3.0, height=1.0, size=26).move_to(LEFT * 3.6 + UP * 0.5)
    bar = seg_bar([(N["fixed_part"], FIXED), (N["single_bill"] - N["fixed_part"], TRACE)], width=5.0, height=0.4).move_to(RIGHT * 2.8 + UP * 0.5)
    cap = tagged(tok(N["single_bill"]), label("tokens"), size=26, color=GREY_B, value_color=HILITE).next_to(bar, DOWN, buff=0.3)
    with s.say("11.62") as (tr, t):
        s.cue(tr, t, {"uz": "siklni oʻzimiz yozamiz", "en": "write the loop ourselves"})
        s.play(FadeIn(mine), run_time=0.7)
        s.cue(tr, t, {"uz": "tokenlar qayerga ketganini", "en": "where the tokens went"})
        s.play(FadeIn(bar), FadeIn(cap), run_time=0.9)
    s.clear_all()
