"""9.52 measured at fixed model calls: Dylan et al. (2026); cited, not recomputed."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    d = N["dylan"]
    b1 = hbar(label("m7l4_single_agent"), round(d["single"] * 1000), 1000, color=GREY_B, width=6.0, number=f"{d['single']}")
    b2 = hbar(label("m7l4_team"), round(d["team"] * 1000), 1000, color=ORCH, width=6.0, number=f"{d['team']}")
    bars = VGroup(b1, b2).arrange(DOWN, aligned_edge=RIGHT, buff=0.5).move_to(UP * 0.8 + LEFT * 0.3)
    facts = VGroup(txt(f"p = {d['p']}", size=26, color=HILITE), txt(f"{d['calls_ratio']}×", size=30, color=RLRED)).arrange(RIGHT, buff=1.2).move_to(DOWN * 1.0)
    ref = txt(f"{label('m7l4_ref_dylan')} · ALFWorld", size=22, color=GREY_B).move_to(DOWN * 2.1)
    with s.say("9.52") as (tr, t):
        s.cue(tr, t, {"uz": "model chaqiruvlari sonini bir xil qilib oldilar", "en": "held the number of model calls fixed"})
        s.play(FadeIn(ref), run_time=0.7)
        s.cue(tr, t, {"uz": "bitta agentdan yaxshiroq boʻlmadi", "en": "no better than a single agent"})
        s.play(FadeIn(bars), run_time=0.9)
        s.cue(tr, t, {"uz": "pi-qiymat nol butun oʻndan sakkiz", "en": "with p equal to zero point eight"})
        s.play(FadeIn(facts), run_time=0.8)
    s.clear_all()
