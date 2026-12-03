"""17.91 a checkpoint only where the agent cannot tell it is wrong."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    ver = check_row(label("verifier"), ok=False, size=26)
    cant = VGroup(tick(0.2), txt(label("m7l4_cannot_tell"), size=26, color=GOOD)).arrange(RIGHT, buff=0.3)
    g = VGroup(ver, cant).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to(UP * 0.4)
    click = cross(0.3).move_to(DOWN * 1.8)
    with s.say("17.91") as (tr, t):
        s.cue(tr, t, {"uz": "faqat agent oʻzining xato ekanini bila olmaydigan joyda", "en": "only where the agent cannot tell"})
        s.play(FadeIn(cant), run_time=0.8)
        s.cue(tr, t, {"uz": "Tekshiruvchi allaqachon tekshirgan narsani odamdan tasdiqlashni soʻrash", "en": "confirm what the verifier already checked"})
        s.play(FadeIn(ver), run_time=0.8)
        s.cue(tr, t, {"uz": "oʻylamasdan tasdiqlab yuborishga", "en": "click through"})
        s.play(FadeIn(click), run_time=0.7)
    s.clear_all()
