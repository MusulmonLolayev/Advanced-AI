"""8.43 a subagent has its own prefix, so a cold cache: four cold starts instead of one."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    one = VGroup(seg_bar([(1, FIXED)], width=2.0, height=0.4, total=1), cross(0.12)).arrange(DOWN, buff=0.15)
    four = VGroup(*[VGroup(seg_bar([(1, FIXED)], width=2.0, height=0.4, total=1), cross(0.12)).arrange(DOWN, buff=0.15) for _ in range(4)]).arrange(RIGHT, buff=0.45)
    names = VGroup(txt(label("m7l4_single_agent"), size=24, color=GREY_B), txt(label("m7l4_orch_3subs_short"), size=24, color=GREY_B))
    g1 = VGroup(names[0], one).arrange(DOWN, buff=0.25).move_to(UP * 1.5)
    g2 = VGroup(names[1], four).arrange(DOWN, buff=0.25).move_to(DOWN * 0.9)
    with s.say("8.43") as (tr, t):
        s.cue(tr, t, {"uz": "oʻz prefiksi ham bor", "en": "its own prefix"})
        s.play(FadeIn(g1), run_time=0.7)
        s.cue(tr, t, {"uz": "Toʻrtta agent bitta emas, balki toʻrtta boʻsh keshdan", "en": "Four agents mean four cold starts"})
        s.play(FadeIn(g2, lag_ratio=0.1), run_time=1.2)
    s.clear_all()
