"""12.66 LangGraph: a graph over shared state."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    nodes_ = VGroup(*[agent(n, color=SUB, width=0.9, height=0.5, size=16, loop=False) for n in ("A", "B", "C")]).arrange(RIGHT, buff=0.6)
    route = chip(label("m7l4_routing_node"), color=ORCH, size=16, pad=0.1).next_to(nodes_, UP, buff=0.3)
    state = node(label("m7l4_typed_state"), color=GREY_B, width=2.6, height=0.5, size=16).next_to(nodes_, DOWN, buff=0.3)
    lg = VGroup(txt("LangGraph", size=26, weight=BOLD, color=GOOD), route, nodes_, state).arrange(DOWN, buff=0.3)
    lg_frame = VGroup(SurroundingRectangle(lg, buff=0.25, corner_radius=0.12, color=GOOD, stroke_width=3), lg).move_to(UP * 0.3 + RIGHT * 0.2)
    with s.say("12.66") as (tr, t):
        s.cue(tr, t, {"uz": "umumiy holat ustidagi grafga asoslangan", "en": "is built on a graph over shared state"})
        s.play(FadeIn(lg_frame), run_time=0.9)
        s.cue(tr, t, {"uz": "keyingi ijrochi agentni tanlaydigan yoʻnaltiruvchi tugundir", "en": "a routing node that picks the next worker"})
        s.play(Indicate(route, color=HILITE), run_time=0.8)
