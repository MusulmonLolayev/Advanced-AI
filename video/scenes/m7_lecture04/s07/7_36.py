"""7.36 the bill formula; splitting attacks the quadratic term."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    s.section_card(7)
    f = txt(f"n·S + a·n(n − 1)/2", size=46).move_to(UP * 1.2)
    lab = txt("n²", size=28, color=RLRED).next_to(f, DOWN, buff=0.4).shift(RIGHT * 1.6)
    short_ = VGroup(*[seg_bar([(1, TRACE)], width=0.9, height=0.3, total=1) for _ in range(3)]).arrange(RIGHT, buff=0.2)
    long_ = seg_bar([(1, TRACE)], width=3.0, height=0.3, total=1)
    cmp_ = VGroup(long_, txt("→", size=30), short_).arrange(RIGHT, buff=0.5).move_to(DOWN * 1.7)
    with s.say("7.36") as (tr, t):
        s.cue(tr, t, {"uz": "Birinchi maʼruzadagi hisobni eslaylik", "en": "Recall the bill from the first lecture"})
        s.play(FadeIn(f), run_time=0.8)
        s.cue(tr, t, {"uz": "Ajratish aynan kvadratik hadga zarba beradi", "en": "attacks the quadratic term"})
        s.play(FadeIn(lab), Indicate(f, color=RLRED, scale_factor=1.03), run_time=0.9)
        s.cue(tr, t, {"uz": "uchta qisqa traektoriyaning har biri", "en": "three short trajectories each re-read far less"})
        s.play(FadeIn(cmp_), run_time=0.9)
    s.clear_all()
