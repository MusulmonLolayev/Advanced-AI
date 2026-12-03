"""4.18 the retriever's loop; only one provision and one sentence leave; the real five candidates of the first search."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    rows, obs = candidate_rows()
    rows = fit(rows, 8.6).move_to(LEFT * 1.9 + UP * 1.0)
    head = mono(f"{label('m7_search')}[…]", size=22, color=GOOD).next_to(rows, UP, buff=0.2).align_to(rows, LEFT)
    hand = defcard(label("m7l4_handoff"), FACT["id"], color=RLRED, width=4.4, height=1.5, size=20)
    hand.move_to(RIGHT * 4.0 + DOWN * 2.0)
    loop_ = VGroup(*[mono(f"{label('m7_search')}[…]", size=20, color=GOOD) for _ in range(3)]).arrange(RIGHT, buff=0.6).move_to(LEFT * 2.5 + DOWN * 2.0)
    frame = hypo(loop_, note=True)
    with s.say("4.18") as (tr, t):
        s.cue(tr, t, {"uz": "qidirib topishni yordamchi agentga topshiradi", "en": "so it delegates retrieval"})
        s.play(FadeIn(head), FadeIn(frame), FadeIn(rec(1)), run_time=1.0)
        s.cue(tr, t, {"uz": "qidiradi, foydali hech narsa topmaydi", "en": "it searches, gets nothing useful"})
        s.play(LaggedStart(*[Indicate(c, color=HILITE, scale_factor=1.0) for c in loop_], lag_ratio=0.3), run_time=1.6)
        s.cue(tr, t, {"uz": "birinchi qidiruv beshta nomzod moddani qaytargan", "en": "the first search returned five candidate"})
        s.play(FadeIn(rows), run_time=0.9)
        s.cue(tr, t, {"uz": "ulardan faqat bittasini qaytarib bergan", "en": "hand back just one"})
        s.play(*[r.animate.set_opacity(0.25) for r in rows[1:]], FadeIn(hand), run_time=0.9)
    s.clear_all()
