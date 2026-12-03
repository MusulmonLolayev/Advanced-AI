"""4.19 the drafter sees the sentence and nothing else."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    sent_card = slip(f'{FACT["id"]}: {label("m7l4_scr_sentence")}', size=22, width=6.2).move_to(LEFT * 3.6 + UP * 0.8)
    drafter = agent(label("m7l4_drafter"), color=SUB, width=2.6, height=1.0).move_to(RIGHT * 0.9 + UP * 0.8)
    draft = hypo(slip(fill(label("m7l4_scr_draft"), cite=FACT["cite"]), size=22, color=SUB, width=7.4), note=True).move_to(DOWN * 1.7)
    nothing = VGroup(txt(label("m7l4_reasoning"), size=22, color=GREY_B), cross(0.18)).arrange(RIGHT, buff=0.2).next_to(drafter, UP, buff=0.3)
    with s.say("4.19") as (tr, t):
        s.cue(tr, t, {"uz": "javob tuzishni yordamchi agentga topshiradi", "en": "so it delegates drafting"})
        s.play(FadeIn(sent_card), FadeIn(drafter), GrowArrow(Arrow(sent_card.get_right(), drafter.get_left(), buff=0.15, color=ORCH)), run_time=1.0)
        s.cue(tr, t, {"uz": "na qidiruv tarixini, na rad etilgan nomzodlarni", "en": "no search history and no rejected candidates"})
        s.play(FadeIn(nothing), run_time=0.7)
        s.cue(tr, t, {"uz": "U «normal ish haftasi", "en": "It returns"})
        s.play(FadeIn(draft), FadeIn(rec(2)), run_time=1.0)
    s.clear_all()
