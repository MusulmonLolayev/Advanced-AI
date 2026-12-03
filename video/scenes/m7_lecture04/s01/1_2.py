"""1.2 one agent: one prompt, one trace, one window."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    s.section_card(1)
    box_ = window_box(3.4, 3.0, name=label("m7l4_one_agent")).move_to(UP * 0.2)
    stack = blocks_in(box_[0], 7, color=TRACE)
    with s.say("1.2") as (tr, t):
        s.cue(tr, t, {"uz": "bitta sikldan iborat", "en": "a single loop"})
        s.play(FadeIn(box_), run_time=0.7)
        s.cue(tr, t, {"uz": "U oʻqigan hamma narsa shu oynada qoladi", "en": "Everything it reads stays in that window"})
        s.play(LaggedStart(*[FadeIn(b, shift=UP * 0.1) for b in stack], lag_ratio=0.2), run_time=1.6)
    s.clear_all()
