"""5.27 tightly coupled steps: a protocol inside one conversation."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    x, y = agent("A", color=SUB, width=2.4, loop=False), agent("B", color=SUB, width=2.4, loop=False)
    pair = VGroup(x, y).arrange(RIGHT, buff=3.0).move_to(UP * 0.8)
    qs = VGroup(Arrow(x.get_right() + UP * 0.2, y.get_left() + UP * 0.2, buff=0.1, color=RLRED, stroke_width=3))
    back = Arrow(y.get_left() + DOWN * 0.2, x.get_right() + DOWN * 0.2, buff=0.1, color=GREY_B, stroke_width=3)
    note = txt(label("m7l4_protocol"), size=28, color=RLRED).move_to(DOWN * 1.2)
    with s.say("5.27") as (tr, t):
        s.cue(tr, t, {"uz": "Yomon ajraladigan birinchi narsa", "en": "The first thing that splits badly"})
        s.play(FadeIn(pair), run_time=0.7)
        s.cue(tr, t, {"uz": "boshqasiga qoʻshimcha savol berishi kerak boʻlsa", "en": "must ask another a follow-up"})
        s.play(GrowArrow(qs[0]), GrowArrow(back), run_time=0.9)
        s.cue(tr, t, {"uz": "bitta suhbatning ichiga protokol qoʻshgan", "en": "a protocol to one conversation"})
        s.play(FadeIn(note), run_time=0.7)
    s.clear_all()
