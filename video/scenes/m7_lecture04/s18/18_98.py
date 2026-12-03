"""18.98 the project: the third sprint adds one subagent and three moves."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    sprint = VGroup(txt({3: label("sprint_3"), 4: label("sprint_4")}[N['sprint_verifier']], size=34, weight=BOLD, color=HILITE), agent(label("verifier"), color=VERIF, width=2.8, loop=False)).arrange(RIGHT, buff=0.6).move_to(UP * 1.2)
    moves = VGroup(*[chip(label(k), color=c, size=26) for k, c in (("retry", ORCH), ("m7l4_fallback", GOOD), ("m7l4_escalation", HILITE))]).arrange(RIGHT, buff=0.5).move_to(DOWN * 0.8)
    with s.say("18.98") as (tr, t):
        s.cue(tr, t, {"uz": "uchinchi bosqich aynan bitta yordamchi agentni", "en": "adds exactly one subagent"})
        s.play(FadeIn(sprint), FadeIn(rec(3)), run_time=0.9)
        s.cue(tr, t, {"uz": "qayta urinish, zaxira variantga oʻtish va masalani traektoriya bilan birga insonga oshirish", "en": "retry, fall back, and escalate"})
        s.play(LaggedStart(*[FadeIn(m) for m in moves], lag_ratio=0.4), run_time=1.4)
    s.clear_all()
