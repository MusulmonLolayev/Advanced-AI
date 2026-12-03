"""0.1 the promise: one agent is not enough; the two parts."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    one = agent(label("m7l4_one_agent"), color=GREY_B, width=3.0, loop=True).move_to(LEFT * 5.0 + UP * 0.2)
    many = VGroup(agent(label("m7l4_orchestrator"), color=ORCH, width=2.6, loop=False), agent(label("m7l4_subagent"), color=SUB, width=2.6),
                  agent(label("m7l4_subagent"), color=SUB, width=2.6)).arrange(DOWN, buff=0.35).move_to(LEFT * 1.3 + UP * 0.2)
    p0 = chip(label("m7l4_part_0"), color=RLBLUE, size=26)
    p1 = chip(label("m7l4_part_1"), color=GOOD, size=26)
    fit(VGroup(p0, p1).arrange(DOWN, buff=0.5), 5.4).move_to(RIGHT * 3.9 + UP * 0.2)
    with s.say("0.1") as (tr, t):
        s.cue(tr, t, {"uz": "bitta agent yetarli emas", "en": "one agent is not enough"})
        s.play(FadeIn(one), run_time=0.7)
        s.cue(tr, t, {"uz": "ikkinchi agent qachon oʻziga arzishini", "en": "when a second agent is worth having"})
        s.play(FadeIn(many, shift=RIGHT * 0.2), run_time=0.9)
        s.cue(tr, t, {"uz": "nolinchi qismda", "en": "in part zero"})
        s.play(FadeIn(p0, shift=LEFT * 0.2), run_time=0.5)
        s.cue(tr, t, {"uz": "birinchi qismda esa", "en": "in part one"})
        s.play(FadeIn(p1, shift=LEFT * 0.2), run_time=0.5)
    s.clear_all()
