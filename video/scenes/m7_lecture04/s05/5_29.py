"""5.29 the test: context, not skills."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    skills = VGroup(txt(label("m7l4_skills"), size=34, color=GREY_B), tick(0.2)).arrange(DOWN, buff=0.2)
    ctx = VGroup(txt(label("context"), size=34, weight=BOLD, color=HILITE), txt("$", size=30, color=RLRED)).arrange(DOWN, buff=0.2)
    pair = VGroup(skills, ctx).arrange(RIGHT, buff=2.0).move_to(UP * 0.3)
    with s.say("5.29") as (tr, t):
        s.cue(tr, t, {"uz": "koʻnikmalar farq qilishi emas", "en": "whether the skills differ"})
        s.play(FadeIn(skills), run_time=0.7)
        s.cue(tr, t, {"uz": "pul esa kontekstga sarflanadi", "en": "context is what costs money"})
        s.play(FadeIn(ctx), run_time=0.8)
    s.clear_all()
