"""2.12 from the orchestrator's side a subagent is a tool, expensive and non-deterministic."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    eq = VGroup(agent(label("m7l4_subagent"), color=SUB, width=2.8), txt("=", size=44), node(label("m7_tool"), color=GREY_B, width=2.4)).arrange(RIGHT, buff=0.6).move_to(UP * 0.8)
    traits = chip(label("m7l4_expensive"), color=RLRED, size=26).move_to(DOWN * 1.0)
    with s.say("2.12") as (tr, t):
        s.cue(tr, t, {"uz": "yordamchi agent ham vosita", "en": "a subagent is a tool"})
        s.play(FadeIn(eq), run_time=0.8)
        s.cue(tr, t, {"uz": "qimmat va natijasi oldindan aniq boʻlmagan", "en": "expensive and non-deterministic"})
        s.play(FadeIn(traits), run_time=0.8)
    s.clear_all()
