"""18.94 part zero measured two things, and multi-agent lost both."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    s.section_card(18)
    r1 = VGroup(txt(label("m7l4_cost_under_caching"), size=30, color=GREY_B), tagged(f"× {N['bill_ratio']}", label("the_bill"), size=34, color=RLRED, value_color=RLRED, value_weight=BOLD)).arrange(RIGHT, buff=0.7)
    r2 = VGroup(txt(label("m7l4_reliability"), size=30, color=GREY_B), txt(f"{N['rel_single']} → {N['rel_split']}", size=34, weight=BOLD, color=RLRED)).arrange(RIGHT, buff=0.7)
    rows = VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to(UP * 0.4)
    with s.say("18.94") as (tr, t):
        s.cue(tr, t, {"uz": "Nolinchi qism biz hisoblay oladigan ikki narsani", "en": "the two things we can compute"})
        s.play(FadeIn(r1), run_time=0.9)
        s.cue(tr, t, {"uz": "ishonchlilik esa nol butun yuzdan ellik toʻrt", "en": "zero point four four against zero point five four"})
        s.play(FadeIn(r2), run_time=0.9)
    s.clear_all()
