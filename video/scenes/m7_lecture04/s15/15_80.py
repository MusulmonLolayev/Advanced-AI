"""15.80 give it search and it will use it: it finds another provision and says supported."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    ver = agent(label("verifier"), color=VERIF, width=2.8, loop=False).move_to(LEFT * 3.6 + UP * 0.8)
    corpus_ = node(label("corpus"), color=GREY_B, width=2.6, height=0.9).move_to(RIGHT * 3.6 + UP * 0.8)
    go = Arrow(ver.get_right() + UP * 0.2, corpus_.get_left() + UP * 0.2, buff=0.15, color=HILITE)
    back = Arrow(corpus_.get_left() + DOWN * 0.2, ver.get_right() + DOWN * 0.2, buff=0.15, color=HILITE)
    gl = txt(label("m7_search"), size=22, color=HILITE).next_to(go, UP, buff=0.1)
    other = mono("≠ " + FACT["id"], size=22, color=RLRED).next_to(back, DOWN, buff=0.1)
    verdict = VGroup(txt(label("m7l4_supported"), size=28, weight=BOLD, color=RLRED), cross(0.25)).arrange(RIGHT, buff=0.3).move_to(DOWN * 1.5)
    frame = hypo(VGroup(ver, corpus_, go, back, gl, other), note=True)
    with s.say("15.80") as (tr, t):
        s.cue(tr, t, {"uz": "Unga qidiruv vositasini bersak, u undan foydalanadi", "en": "Give it a search tool and it will use it"})
        s.play(FadeIn(frame), FadeIn(rec(5)), run_time=1.0)
        s.cue(tr, t, {"uz": "uni qoʻllab-quvvatlaydigan moddani izlab ketadi", "en": "goes looking for"})
        s.play(GrowArrow(go), run_time=0.6)
        s.cue(tr, t, {"uz": "lekin boshqa modda haqida", "en": "about a different"})
        s.play(GrowArrow(back), FadeIn(verdict), run_time=0.9)
    s.clear_all()
