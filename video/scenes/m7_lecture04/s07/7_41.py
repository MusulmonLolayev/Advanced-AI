"""7.41 but the bill is not the token count: which tokens are cheap?."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    q = txt(label("m7l4_bill_not_count"), size=34, weight=BOLD, color=HILITE).move_to(UP * 0.8)
    hit = VGroup(chip(label("m7_cache"), color=GREY_B, size=28), txt("≪", size=36), chip(label("m7l4_new_tokens"), color=RLRED, size=28)).arrange(RIGHT, buff=0.4).move_to(DOWN * 0.8)
    with s.say("7.41") as (tr, t):
        s.cue(tr, t, {"uz": "narx token soni bilan bir xil emas", "en": "the bill is not the token count"})
        s.play(FadeIn(q), run_time=0.8)
        s.cue(tr, t, {"uz": "keshdan olingan token esa juda arzon turadi", "en": "a cache hit costs very little"})
        s.play(FadeIn(hit), run_time=0.8)
    s.clear_all()
