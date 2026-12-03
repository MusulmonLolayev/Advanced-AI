"""8.45 the split design, agent by agent."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    per = VGroup(*[seg_bar([(N["sub_full"], NEWTOK), (N["sub_bill"] - N["sub_full"], CACHED)], width=N["sub_bill"] / N["single_bill"] * 11.0, height=0.4, total=N["sub_bill"]) for _ in range(3)] +
                 [seg_bar([(N["orch_full"], NEWTOK), (N["orch_bill"] - N["orch_full"], CACHED)], width=N["orch_bill"] / N["single_bill"] * 11.0, height=0.4, total=N["orch_bill"])])
    per.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
    names = [label("m7l4_subagent")] * 3 + [label("m7l4_orchestrator")]
    for p, nm, f in zip(per, names, (N["sub_full"],) * 3 + (N["orch_full"],)):
        p.add(txt(nm, size=20, color=GREY_B).next_to(p, LEFT, buff=0.25), txt(tok(f), size=22, color=RLRED).next_to(p, RIGHT, buff=0.25))
    per.move_to(UP * 0.9 + RIGHT * 0.4)
    total = VGroup(tagged(tok(N["split_full"]), label("m7l4_full_rate"), size=28, color=GREY_B, value_color=RLRED, value_weight=BOLD),
                   tagged(tok(N["split_cached"]), label("m7l4_cache_hits"), size=28, color=GREY_B, value_color=GREY_A, value_weight=BOLD)).arrange(RIGHT, buff=1.0).move_to(DOWN * 2.1)
    with s.say("8.45") as (tr, t):
        s.cue(tr, t, {"uz": "Har bir yordamchi agent bir ming ikki yuzga", "en": "Each subagent pays"})
        s.play(FadeIn(per[:3], lag_ratio=0.3), run_time=1.2)
        s.cue(tr, t, {"uz": "Orkestrator bir ming ikki yuzga", "en": "The orchestrator pays"})
        s.play(FadeIn(per[3]), run_time=0.8)
        s.cue(tr, t, {"uz": "Jami toʻliq narxda", "en": "The total is"})
        s.play(FadeIn(total), run_time=0.8)
    s.clear_all()
