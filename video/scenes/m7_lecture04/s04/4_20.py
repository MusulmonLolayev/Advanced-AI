"""4.20 the verifier sees the draft and the provision's text; not the question, not the reasoning."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    card = article_card(FACT["id"] if not UK else FACT["id"], phrase=FACT["phrase"], chars=200, width=11.0, size=24, lead=60).move_to(UP * 2.0)
    ver = agent(label("verifier"), color=VERIF, width=2.6, height=0.9).move_to(LEFT * 2.0 + DOWN * 0.1)
    verdict = hypo(txt(label("m7l4_supported"), size=30, weight=BOLD, color=GOOD), note=True).move_to(RIGHT * 2.2 + DOWN * 0.1)
    hidden = VGroup(VGroup(txt(label("m7_question"), size=22, color=GREY_B), cross(0.18)).arrange(RIGHT, buff=0.2),
                    VGroup(txt(label("m7l4_reasoning"), size=22, color=GREY_B), cross(0.18)).arrange(RIGHT, buff=0.2)).arrange(RIGHT, buff=0.9).move_to(DOWN * 1.35)
    ask = txt(label("m7l4_does_support"), size=28, weight=BOLD, color=HILITE).move_to(DOWN * 2.4)
    with s.say("4.20") as (tr, t):
        s.cue(tr, t, {"uz": "Va nihoyat, orkestrator tekshirishni", "en": "Last, the orchestrator delegates verification"})
        s.play(FadeIn(card), FadeIn(ver), run_time=0.9)
        s.cue(tr, t, {"uz": "U savolni koʻrmaydi", "en": "It does not see the question"})
        s.play(FadeIn(hidden), run_time=0.8)
        s.cue(tr, t, {"uz": "U faqat bitta narsani soʻraydi", "en": "It asks one thing"})
        s.play(FadeIn(ask), run_time=0.7)
        s.cue(tr, t, {"uz": "Va «qoʻllab-quvvatlanadi»", "en": "It returns supported"})
        s.play(FadeIn(verdict), FadeIn(rec(3)), run_time=0.8)
    s.clear_all()
