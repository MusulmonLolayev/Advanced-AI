"""7.37 the two designs and their parameters (the slide's model)."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    left = VGroup(txt(label("m7l4_single_agent"), size=30, weight=BOLD, color=GREY_A), tagged(N["single_steps"], label("m7_steps"), size=26, color=GREY_B, value_color=HILITE)).arrange(DOWN, buff=0.25)
    right = VGroup(txt(label("m7l4_orch_3subs_short"), size=30, weight=BOLD, color=ORCH),
                   tagged(N["subagents"], label("m7l4_subagents"), size=26, color=GREY_B, value_color=HILITE),
                   tagged(N["sub_steps"], label("m7_steps"), size=26, color=GREY_B, value_color=HILITE)).arrange(DOWN, buff=0.25)
    cols = VGroup(left, right).arrange(RIGHT, buff=2.0, aligned_edge=UP).move_to(UP * 0.9)
    params = VGroup(tagged(tok(N["fixed_part"]), label("m7_fixed_part"), size=24, color=GREY_B, value_color=FIXED), tagged(tok(N["step"]), label("m7_each_step"), size=24, color=GREY_B, value_color=TRACE),
                    tagged(tok(N["orch_step"]), label("m7l4_summary"), size=24, color=GREY_B, value_color=THINK)).arrange(RIGHT, buff=0.8).move_to(DOWN * 1.2)
    with s.say("7.37") as (tr, t):
        s.cue(tr, t, {"uz": "oʻn ikki qadam qiladigan bitta agentni", "en": "a single agent that takes twelve steps"})
        s.play(FadeIn(left), run_time=0.7)
        s.cue(tr, t, {"uz": "uchta yordamchi agent bilan", "en": "an orchestrator and three subagents"})
        s.play(FadeIn(right), run_time=0.8)
        s.cue(tr, t, {"uz": "Doimiy qism bir ming ikki yuz token", "en": "The fixed part is twelve hundred tokens"})
        s.play(FadeIn(params), FadeIn(rec(4)), run_time=1.0)
    s.clear_all()
