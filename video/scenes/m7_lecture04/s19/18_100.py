"""18.100 part one."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    rows = recap([("AutoGen · LangGraph · CrewAI", VGroup(*[chip(label(k), color=c, size=16, pad=0.1) for k, c in (("m7l4_conversation", ORCH), ("m7l4_graph", GOOD), ("m7l4_team", HILITE))]).arrange(RIGHT, buff=0.15)),
                  (label("m7l4_trust_boundary"), chip(label("m7l4_permission_boundary"), color=VERIF, size=16, pad=0.1)),
                  (label("m7l4_detector"), chip(label("m7l4_can_say_no"), color=GOOD, size=16, pad=0.1)),
                  (label("m7l4_subagent"), agent(label("verifier"), color=VERIF, width=2.2, height=0.6, size=16, loop=False))], size=30)
    cues = [{"uz": "suhbat, graf yoki jamoani", "en": "a conversation, a graph or a team"}, {"uz": "ishonch chegarasi esa", "en": "a trust boundary is drawn"}, {"uz": "Tiklash uchun xatoni aniqlovchi kerak", "en": "Recovery needs a detector"}, {"uz": "aynan bitta yordamchi agent qoʻshadi", "en": "adds exactly one subagent"}]
    with s.say("18.100") as (tr, t):
        for r, c in zip(rows, cues):
            s.cue(tr, t, c)
            s.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
    s.clear_all()
