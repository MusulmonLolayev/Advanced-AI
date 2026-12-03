"""11.63 when we do need one: durability, or several authors."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    crash = VGroup(txt("✕", size=44, color=RLRED), txt("→", size=36), txt("▶", size=40, color=GOOD)).arrange(RIGHT, buff=0.3)
    dur = VGroup(txt(label("m7l4_durability"), size=28, weight=BOLD, color=HILITE), crash).arrange(DOWN, buff=0.3)
    many = VGroup(txt(label("m7l4_many_authors"), size=28, weight=BOLD, color=HILITE), VGroup(*[Circle(radius=0.2, color=GREY_B, stroke_width=3) for _ in range(4)]).arrange(RIGHT, buff=0.2)).arrange(DOWN, buff=0.3)
    both = VGroup(dur, many).arrange(RIGHT, buff=2.4).move_to(UP * 0.3)
    with s.say("11.63") as (tr, t):
        s.cue(tr, t, {"uz": "nosozlikdan keyin ham saqlanib qoladigan yurish", "en": "a run that survives a crash"})
        s.play(FadeIn(dur), run_time=0.9)
        s.cue(tr, t, {"uz": "bir nechta odam bitta tizimni", "en": "several people must extend"})
        s.play(FadeIn(many), run_time=0.9)
    s.clear_all()
