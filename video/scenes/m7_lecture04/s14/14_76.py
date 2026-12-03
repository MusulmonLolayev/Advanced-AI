"""14.76 a permission boundary: the tools the verifier may reach."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    ver = agent(label("verifier"), color=VERIF, width=2.8, loop=False).move_to(LEFT * 3.4 + UP * 0.4)
    tools = VGroup(check_row(label("m7l4_read_one"), ok=True, size=26), check_row(label("m7_search"), ok=False, size=26), check_row(label("m7l4_write"), ok=False, size=26)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(RIGHT * 2.4 + UP * 0.4)
    head = txt(label("m7l4_permission_boundary"), size=30, weight=BOLD, color=HILITE).move_to(UP * 3.0)
    with s.say("14.76") as (tr, t):
        s.cue(tr, t, {"uz": "Agent haqiqatan ham foydalana oladigan vositalar toʻplami", "en": "A permission boundary is the set of tools"})
        s.play(FadeIn(head), FadeIn(ver), run_time=0.8)
        s.cue(tr, t, {"uz": "bitta moddani oʻqiy oladi", "en": "read one provision" if UK else "read one article"})
        s.play(FadeIn(tools[0]), run_time=0.6)
        s.cue(tr, t, {"uz": "Unda qidiruv yoʻq", "en": "no search"})
        s.play(FadeIn(tools[1]), FadeIn(tools[2]), run_time=0.8)
    s.clear_all()
