"""13.73 reflection writes conclusions back into the stream."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    raw = VGroup(*[Rectangle(width=0.35, height=0.5, stroke_width=0, fill_color=THINK, fill_opacity=0.8) for _ in range(5)]).arrange(RIGHT, buff=0.08)
    concl = chip(label("m7l4_conclusion"), color=HILITE, size=26)
    g = VGroup(raw, concl).arrange(RIGHT, buff=1.6).move_to(UP * 0.5)
    a1 = Arrow(raw.get_right(), concl.get_left(), buff=0.15, color=GREY_B)
    back = CurvedArrow(concl.get_bottom() + DOWN * 0.05, raw.get_bottom() + DOWN * 0.05, angle=-TAU / 5, color=HILITE)
    nm = txt(label("m7l4_reflection"), size=30, weight=BOLD, color=HILITE).next_to(a1, UP, buff=0.3)
    with s.say("13.73") as (tr, t):
        s.cue(tr, t, {"uz": "Mulohaza vaqti-vaqti bilan oxirgi xotiralarni oʻqiydi", "en": "Reflection periodically reads"})
        s.play(FadeIn(raw), FadeIn(nm), GrowArrow(a1), FadeIn(concl), run_time=1.0)
        s.cue(tr, t, {"uz": "yuqoriroq darajadagi xulosalarni oqimga qaytarib yozadi", "en": "writes higher-level conclusions back"})
        s.play(Create(back), run_time=0.9)
    s.clear_all()
