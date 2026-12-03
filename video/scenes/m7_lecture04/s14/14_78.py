"""14.78 the smallest action space that lets it finish."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    many = VGroup(*[chip(n, color=GREY_B, size=20, pad=0.12) for n in (label("m7_search"), "fetch", label("m7l4_write"), "calculate", "browse")]).arrange(RIGHT, buff=0.2)
    one = chip(label("m7l4_read_one"), color=GOOD, size=26)
    g = VGroup(many, one).arrange(DOWN, buff=1.0).move_to(UP * 0.3)
    arr = Arrow(many.get_bottom(), one.get_top(), buff=0.15, color=HILITE)
    note = tagged(len(many), label("m7_tool"), size=24, color=GREY_B, value_color=HILITE).next_to(arr, RIGHT, buff=0.3)
    with s.say("14.78") as (tr, t):
        s.cue(tr, t, {"uz": "eng kichik harakatlar fazosini", "en": "the smallest action space"})
        s.play(FadeIn(many), run_time=0.8)
        s.play(GrowArrow(arr), FadeIn(one), run_time=0.8)
        s.cue(tr, t, {"uz": "tanlash xatosi ham ortib borgan edi", "en": "the selection error grew with the number of tools"})
        s.play(FadeIn(note), run_time=0.8)
    s.clear_all()
