"""9.50 12 + 4 = 16 steps; 0.54 -> 0.44."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    calc_ = calc([f"{N['sub_steps'] * N['subagents']} + {N['orch_turns']} = {N['split_steps']}", f"{N['p_step']}^{N['single_steps']} = {N['rel_single']}", f"{N['p_step']}^{N['split_steps']} = {N['rel_split']}"], size=34).move_to(UP * 1.6)
    b1 = hbar(label("m7l4_single_agent"), round(N["rel_single"] * 100), 100, color=GREY_B, width=6.0, number=f"{N['rel_single']}")
    b2 = hbar(label("m7l4_orch_3subs_short"), round(N["rel_split"] * 100), 100, color=RLRED, width=6.0, number=f"{N['rel_split']}")
    bars = VGroup(b1, b2).arrange(DOWN, aligned_edge=RIGHT, buff=0.5).move_to(DOWN * 1.2 + LEFT * 0.3)
    with s.say("9.50") as (tr, t):
        s.cue(tr, t, {"uz": "yordamchi agentlarning oʻn ikki qadami va orkestratorning toʻrt navbati", "en": "twelve subagent steps plus four orchestrator turns"})
        s.play(FadeIn(calc_[0]), run_time=0.8)
        s.cue(tr, t, {"uz": "nol butun yuzdan ellik toʻrtdan", "en": "zero point five four"})
        s.play(FadeIn(calc_[1]), FadeIn(b1), run_time=0.8)
        s.cue(tr, t, {"uz": "nol butun yuzdan qirq toʻrtga", "en": "zero point four four"})
        s.play(FadeIn(calc_[2]), FadeIn(b2), run_time=0.8)
    s.clear_all()
