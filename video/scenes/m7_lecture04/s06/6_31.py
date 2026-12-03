"""6.31 shared state."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    s.section_card(6)
    sp = shared_picture().move_to(UP * 0.4)
    ease = VGroup(check_row(label("m7l4_easy_write")), check_row(label("m7l4_easy_debug"))).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(sp, DOWN, buff=0.6)
    with s.say("6.31") as (tr, t):
        s.cue(tr, t, {"uz": "Birinchisi — umumiy holat", "en": "The first is shared state"})
        s.play(FadeIn(sp), run_time=0.9)
        s.cue(tr, t, {"uz": "har bir agent aynan shu obyektni oʻqiydi va unga yozadi", "en": "every agent reads and writes"})
        s.cue(tr, t, {"uz": "Uni yozish ham, undagi xatolarni topib tuzatish ham oson", "en": "easy to write and easy to debug"})
        s.play(FadeIn(ease), run_time=0.8)
    s.clear_all()
