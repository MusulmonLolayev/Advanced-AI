"""7.39 the split design's bill."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    tri = N["sub_steps"] * (N["sub_steps"] - 1) // 2
    otri = N["orch_turns"] * (N["orch_turns"] - 1) // 2
    rows = calc([f"{label('m7l4_subagent')}:  {N['sub_steps']} × {tok(N['fixed_part'])} + {N['step']} × {tri} = {tok(N['sub_bill'])}",
                 f"{N['subagents']} × {tok(N['sub_bill'])} = {tok(N['subs_bill'])}",
                 f"{label('m7l4_orchestrator')}:  {N['orch_turns']} × {tok(N['fixed_part'])} + {N['orch_step']} × {otri} = {tok(N['orch_bill'])}",
                 f"{tok(N['subs_bill'])} + {tok(N['orch_bill'])} = {tok(N['split_bill'])}"], size=30).move_to(UP * 0.5)
    with s.say("7.39") as (tr, t):
        s.cue(tr, t, {"uz": "Har bir yordamchi agent uchun", "en": "Each subagent bills"})
        s.play(FadeIn(rows[0]), run_time=0.8)
        s.cue(tr, t, {"uz": "Uchtasi birgalikda", "en": "Three of them make"})
        s.play(FadeIn(rows[1]), run_time=0.7)
        s.cue(tr, t, {"uz": "Orkestrator sakkiz yuz tokenlik qadam bilan toʻrt navbat", "en": "The orchestrator takes four turns"})
        s.play(FadeIn(rows[2]), run_time=0.8)
        s.cue(tr, t, {"uz": "Jami oʻttiz uch ming token", "en": "The total is"})
        s.play(FadeIn(rows[3]), Indicate(rows[3], color=HILITE, scale_factor=1.05), run_time=0.8)
    s.clear_all()
