"""7.40 30 percent fewer tokens."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    b1 = hbar(label("m7l4_single_agent"), N["single_bill"], N["single_bill"], color=GREY_B, width=6.0)
    b2 = hbar(label("m7l4_orch_3subs_short"), N["split_bill"], N["single_bill"], color=SUB, width=6.0)
    bars = VGroup(b1, b2).arrange(DOWN, aligned_edge=RIGHT, buff=0.6).move_to(UP * 0.6 + LEFT * 0.3)
    gain = tagged(f"−{N['saving_percent']}%", label("tokens"), size=40, color=GOOD, value_color=GOOD, value_weight=BOLD).move_to(DOWN * 1.6)
    with s.say("7.40") as (tr, t):
        s.play(FadeIn(bars), run_time=0.9)
        s.cue(tr, t, {"uz": "oʻttiz foiz kamroq token", "en": "thirty percent fewer tokens"})
        s.play(FadeIn(gain), run_time=0.7)
        s.cue(tr, t, {"uz": "koʻp agentli tuzilma yutadi", "en": "the multi-agent design wins"})
        s.play(Indicate(b2, color=GOOD, scale_factor=1.03), run_time=0.7)
    s.clear_all()
