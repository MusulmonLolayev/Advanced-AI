"""14.75 a trust boundary: corpus text is data, never an instruction."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    s.section_card(14)
    line_ = DashedLine([0, 2.4, 0], [0, -2.4, 0], color=HILITE, stroke_width=4)
    left = VGroup(txt(label("m7l4_instructions"), size=26, color=ORCH), node(label("system_prompt"), color=ORCH, width=3.0, height=0.8, size=22)).arrange(DOWN, buff=0.3).move_to(LEFT * 3.4 + UP * 0.2)
    right = VGroup(txt(label("data"), size=26, color=GREY_B), node(label("m7l4_corpus_text"), color=GREY_B, width=3.0, height=0.8, size=22)).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.4 + UP * 0.2)
    head = txt(label("m7l4_trust_boundary"), size=30, weight=BOLD, color=HILITE).move_to(UP * 3.0)
    with s.say("14.75") as (tr, t):
        s.cue(tr, t, {"uz": "Ishonch chegarasi deb shunday chiziqni ataymiz", "en": "A trust boundary is a line"})
        s.play(Create(line_), FadeIn(head), run_time=0.8)
        s.cue(tr, t, {"uz": "berilganlar sifatida koʻriladi", "en": "as data and not as an instruction"})
        s.play(FadeIn(left), FadeIn(right), run_time=0.9)
        s.cue(tr, t, {"uz": "korpus matni agentga", "en": "corpus text never changes"})
        s.play(Indicate(right, color=HILITE, scale_factor=1.04), run_time=0.7)
    s.clear_all()
