"""16.86 only for failures it can see."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    seen = VGroup(tick(0.2), txt(label("m7l4_unsupported_claim"), size=28, color=GOOD)).arrange(RIGHT, buff=0.3)
    blind = VGroup(cross(0.2), txt(label("m7l4_never_found"), size=28, color=RLRED)).arrange(RIGHT, buff=0.3)
    same = txt("=", size=30, color=GREY_B)
    g = VGroup(seen, blind, same).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(UP * 0.4)
    with s.say("16.86") as (tr, t):
        s.cue(tr, t, {"uz": "Tekshiruvchi qoʻllab-quvvatlanmagan daʼvoni aniqlaydi", "en": "A verifier detects an unsupported claim"})
        s.play(FadeIn(seen), run_time=0.8)
        s.cue(tr, t, {"uz": "toʻgʻri moddani umuman topmaganini", "en": "never found the right"})
        s.play(FadeIn(blind), run_time=0.8)
        s.cue(tr, t, {"uz": "bunday qoida umuman yoʻqligidan hech farq qilmaydi", "en": "looks identical to there being no such rule"})
        s.play(FadeIn(same), run_time=0.8)
    s.clear_all()
