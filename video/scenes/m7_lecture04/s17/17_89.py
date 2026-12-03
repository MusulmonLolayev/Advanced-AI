"""17.89 each move fixes a different failure."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    rows = VGroup(*[VGroup(chip(label(k), color=c, size=26), txt(label(v), size=26, color=GREY_A)).arrange(RIGHT, buff=0.6) for k, v, c in
                    (("retry", "m7l4_fixes_randomness", ORCH), ("m7l4_fallback", "m7l4_fixes_component", GOOD), ("m7l4_escalation", "m7l4_fixes_neither", HILITE))]).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(UP * 0.4)
    with s.say("17.89") as (tr, t):
        s.cue(tr, t, {"uz": "Qayta urinish tasodifiylikni tuzatadi", "en": "A retry fixes randomness"})
        s.play(FadeIn(rows[0]), run_time=0.8)
        s.cue(tr, t, {"uz": "Zaxira variant yomon komponentni tuzatadi", "en": "A fallback fixes a bad component"})
        s.play(FadeIn(rows[1]), run_time=0.8)
        s.cue(tr, t, {"uz": "Insonga oshirish esa ikkalasi ham tuzata olmaydigan holat uchun", "en": "Escalation is for what neither fixes"})
        s.play(FadeIn(rows[2]), run_time=0.8)
    s.clear_all()
