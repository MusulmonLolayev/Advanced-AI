"""13.71 25 agents in a sandbox town; coordination emerges without an orchestrator."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    s.section_card(13)
    dots = VGroup(*[Dot(radius=0.12, color=SUB) for _ in range(N["park"]["agents"])]).arrange_in_grid(rows=5, cols=5, buff=0.45).move_to(LEFT * 3.4 + UP * 0.2)
    town = VGroup(SurroundingRectangle(dots, buff=0.35, corner_radius=0.1, color=GREY_B, stroke_width=3), dots)
    lab = txt(str(N["park"]["agents"]), size=32, weight=BOLD, color=HILITE).next_to(town, DOWN, buff=0.3)
    steps = VGroup(*[chip(label(k), color=c, size=24) for k, c in (("m7l4_memory_stream", THINK), ("m7l4_reflection", HILITE))]).arrange(DOWN, buff=0.35).move_to(RIGHT * 3.6 + UP * 0.2)
    none = VGroup(txt(label("m7l4_orchestrator"), size=24, color=GREY_B), cross(0.2)).arrange(RIGHT, buff=0.25).next_to(steps, DOWN, buff=0.5)
    with s.say("13.71") as (tr, t):
        s.cue(tr, t, {"uz": "Hech qanday orkestratorsiz", "en": "without any orchestrator at all"})
        s.play(FadeIn(town), FadeIn(lab), FadeIn(none), run_time=1.0)
        s.cue(tr, t, {"uz": "agentlar nimalarnidir eshitdi", "en": "agents heard things"})
        s.play(LaggedStart(*[FadeIn(step) for step in steps], lag_ratio=0.5), run_time=1.6)
    s.clear_all()
