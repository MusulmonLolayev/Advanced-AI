"""3.13 the orchestrator over three subagents."""
NEEDS = []
LEAVES = ["ups"]

def scene(s, shared):
    s.section_card(3)
    d = deleg_diagram()
    ups = [down_up(label(a), label(b)) for a, b in (("m7_question", "m7l4_art_sentence_up"), ("m7l4_snippets", "m7l4_draft_cites_up"), ("m7l4_draft_art_down", "m7l4_verdict_up"))]
    for u, sub in zip(ups, d.subs):
        u.next_to(sub, DOWN, buff=0.35)
    with s.say("3.13") as (tr, t):
        s.cue(tr, t, {"uz": "Eng yuqorida orkestrator turadi", "en": "At the top sits the orchestrator"})
        s.play(FadeIn(d.orch), run_time=0.6)
        s.cue(tr, t, {"uz": "qidirib topuvchi, javob tuzuvchi va tekshiruvchi", "en": "a retriever, a drafter and a verifier"})
        s.play(LaggedStart(*[FadeIn(sub) for sub in d.subs], lag_ratio=0.3), Create(d.arrows), run_time=1.6)
    shared["ups"] = ups
