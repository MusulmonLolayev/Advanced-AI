"""4.23 the answer: three inputs."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    c1 = defcard(label("retriever"), label("m7l4_sees_question"), color=SUB, width=3.9, height=1.8, size=20)
    c2 = defcard(label("m7l4_drafter"), label("m7l4_sees_sentence"), color=SUB, width=3.9, height=1.8, size=20)
    c3 = defcard(label("verifier"), label("m7l4_sees_draft_article"), color=VERIF, width=3.9, height=1.8, size=20)
    row = VGroup(c1, c2, c3).arrange(RIGHT, buff=0.3).move_to(UP * 0.8)
    miss = VGroup(txt(label("m7l4_reasoning"), size=24, color=GREY_B), cross(0.2)).arrange(RIGHT, buff=0.25).next_to(c3, DOWN, buff=0.5)
    with s.say("4.23") as (tr, t):
        s.cue(tr, t, {"uz": "Qidirib topuvchi savolni koʻradi", "en": "The retriever sees the question"})
        s.play(FadeIn(c1), run_time=0.7)
        s.cue(tr, t, {"uz": "Javob tuzuvchi bitta gapni koʻradi", "en": "The drafter sees one sentence"})
        s.play(FadeIn(c2), run_time=0.7)
        s.cue(tr, t, {"uz": "hech qachon koʻrmaydi", "en": "never the reasoning"})
        s.play(FadeIn(c3), FadeIn(miss), run_time=0.9)
    s.clear_all()
