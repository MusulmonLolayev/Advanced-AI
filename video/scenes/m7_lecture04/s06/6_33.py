"""6.33 structured messages."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    ags = VGroup(*[agent(n, color=SUB, width=1.4, height=0.7, size=22, loop=False) for n in ("A", "B", "C")]).arrange(RIGHT, buff=1.8).move_to(UP * 0.8)
    arrs = VGroup(*[Arrow(ags[i].get_right(), ags[i + 1].get_left(), buff=0.1, color=ORCH, stroke_width=4) for i in range(2)])
    labs = VGroup(*[txt(label("m7l4_msg"), size=20, color=ORCH).next_to(a, UP, buff=0.1) for a in arrs])
    with s.say("6.33") as (tr, t):
        s.cue(tr, t, {"uz": "Ikkinchisi — tuzilgan xabarlar", "en": "The second is structured messages"})
        s.play(FadeIn(ags), run_time=0.7)
        s.cue(tr, t, {"uz": "birinchi agent ikkinchisiga xabar yuboradi", "en": "A sends a message to B"})
        s.play(GrowArrow(arrs[0]), FadeIn(labs[0]), run_time=0.7)
        s.play(GrowArrow(arrs[1]), FadeIn(labs[1]), run_time=0.6)
        s.cue(tr, t, {"uz": "faqat oʻziga yuborilgan narsani koʻradi", "en": "sees only what it was sent"})
        s.play(Indicate(ags[1], color=HILITE), run_time=0.7)
    s.clear_all()
