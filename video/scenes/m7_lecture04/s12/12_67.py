"""12.67 CrewAI: a team."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    roles = VGroup(*[chip(label(k), color=HILITE, size=16, pad=0.1) for k in ("m7l4_role", "m7l4_task")]).arrange(DOWN, buff=0.2)
    crew = VGroup(txt("CrewAI", size=26, weight=BOLD, color=HILITE), roles).arrange(DOWN, buff=0.3)
    crew_frame = VGroup(SurroundingRectangle(crew, buff=0.25, corner_radius=0.12, color=HILITE, stroke_width=3), crew).move_to(RIGHT * 4.8 + UP * 0.3)
    with s.say("12.67") as (tr, t):
        s.cue(tr, t, {"uz": "CrewAI jamoaga asoslangan", "en": "is built on a team"})
        s.play(FadeIn(crew_frame), run_time=0.9)
        s.cue(tr, t, {"uz": "ketma-ket yoki ierarxik jarayon", "en": "sequential or hierarchical"})
        s.play(Indicate(roles[1], color=HILITE), run_time=0.8)
    s.clear_all()
