"""1.5 checking a claim needs one provision; the answer needs the whole search history."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    need1 = VGroup(agent(label("verifier"), color=VERIF, width=2.4, loop=False), txt(label("m7l4_needs_one"), size=24, color=GREY_B)).arrange(DOWN, buff=0.2)
    need2 = VGroup(agent(label("m7l4_orchestrator"), color=ORCH, width=2.6, loop=False), txt(label("m7l4_needs_history"), size=24, color=GREY_B)).arrange(DOWN, buff=0.2)
    needs = VGroup(need1, need2).arrange(RIGHT, buff=1.4).move_to(UP * 1.2)
    one = window_box(3.6, 1.7).move_to(DOWN * 1.5)
    both = blocks_in(one[0], 4, color=TRACE, height=0.25, gap=0.07)
    with s.say("1.5") as (tr, t):
        s.cue(tr, t, {"uz": "Aniqroq aytsak", "en": "Concretely: checking whether"})
        s.play(FadeIn(need1), run_time=0.7)
        s.cue(tr, t, {"uz": "Ish haftasi eng koʻpi bilan necha soat degan savolga", "en": "Answering what the maximum"})
        s.play(FadeIn(need2), run_time=0.7)
        s.cue(tr, t, {"uz": "Ikkalasini bitta traektoriyaga majburan joylasak", "en": "Force both into one trajectory"})
        s.play(FadeIn(one), LaggedStart(*[FadeIn(b) for b in both], lag_ratio=0.2), run_time=1.2)
    s.clear_all()
