"""15.81 two questions; only the first detects a wrong citation."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    q1 = VGroup(tick(0.2), txt(label("m7l4_does_support"), size=30, weight=BOLD, color=GOOD)).arrange(DOWN, buff=0.15)
    q2 = VGroup(cross(0.2), txt(label("m7l4_true_somewhere"), size=30, weight=BOLD, color=RLRED)).arrange(DOWN, buff=0.15)
    two = VGroup(q1, q2).arrange(DOWN, buff=0.9).move_to(UP * 0.4)
    det = VGroup(txt("✓", size=30, color=GOOD), txt("→", size=30), txt(label("m7l4_not_supported"), size=26, color=GOOD)).arrange(RIGHT, buff=0.3).move_to(DOWN * 2.4)
    with s.say("15.81") as (tr, t):
        s.cue(tr, t, {"uz": "Biz istagan tekshiruv shunday edi", "en": "The check we wanted"})
        s.play(FadeIn(q1), run_time=0.8)
        s.cue(tr, t, {"uz": "Olgan tekshiruvimiz esa shunday boʻldi", "en": "The check we got"})
        s.play(FadeIn(q2), run_time=0.8)
        s.cue(tr, t, {"uz": "notoʻgʻri havolani faqat birinchisi aniqlaydi", "en": "detects a wrong citation"})
        s.play(FadeIn(det), run_time=0.7)
    s.clear_all()
