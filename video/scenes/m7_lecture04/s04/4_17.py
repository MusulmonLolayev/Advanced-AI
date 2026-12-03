"""4.17 the question and the recorded single run."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    s.section_card(4)
    q = slip(label("m7_q_week"), size=28, width=7.0).move_to(UP * 2.4)
    t1 = turns("q1_week")
    acts = VGroup(*[mono(short(a, 44), size=20, color=GOOD) for _, a, _ in t1 if a]).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(LEFT * 3.2 + DOWN * 0.7)
    ans = mono(FACT["cite"], size=28, color=HILITE).move_to(RIGHT * 3.6 + DOWN * 0.7)
    steps = tagged(Q1["steps"], label("m7_steps"), size=26, color=GREY_B, value_color=HILITE).next_to(acts, UP, buff=0.3).align_to(acts, LEFT)
    with s.say("4.17") as (tr, t):
        s.cue(tr, t, {"uz": "Vazifa birinchi maʼruzadagi savol", "en": "The task is the question"})
        s.play(FadeIn(q), run_time=0.7)
        s.cue(tr, t, {"uz": "yolgʻiz oʻzi", "en": "answered it alone"})
        s.play(FadeIn(steps), FadeIn(acts, lag_ratio=0.3), run_time=1.4)
        s.cue(tr, t, {"uz": "Endi xuddi shu vazifani qismlarga ajratamiz", "en": "Now we split the same task"})
        s.play(FadeIn(ans), run_time=0.7)
    s.clear_all()
