"""11.61 the cost is an abstraction: one central idea."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    frame = RoundedRectangle(corner_radius=0.2, width=5.0, height=2.6, stroke_color=HILITE, stroke_width=4).move_to(LEFT * 3.0 + UP * 0.2)
    noun = txt("?", size=44, weight=BOLD, color=HILITE).move_to(frame.get_top() + DOWN * 0.5)
    ours = VGroup(*[agent(n, color=SUB, width=1.3, height=0.6, size=18, loop=False) for n in ("A", "B", "C")]).arrange(RIGHT, buff=0.25).move_to(frame.get_center() + DOWN * 0.3)
    must = cross(0.35).move_to(RIGHT * 3.4 + UP * 0.2)
    with s.say("11.61") as (tr, t):
        s.cue(tr, t, {"uz": "biz qabul qilishimiz kerak boʻlgan abstraksiya", "en": "an abstraction we must accept"})
        s.play(FadeIn(frame), FadeIn(noun), run_time=0.8)
        s.cue(tr, t, {"uz": "shu gʻoya orqali ifodalanishi kerak", "en": "expressible in it"})
        s.play(FadeIn(ours), FadeIn(must), run_time=0.9)
    s.clear_all()
