"""7.38 the single agent's bill."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    rows = calc([f"{N['single_steps']} × {tok(N['fixed_part'])} = {tok(N['single_fixed_total'])}", f"{tok(N['step'])} × {N['single_steps'] * (N['single_steps'] - 1) // 2} = {tok(N['single_triangle'])}",
                 f"{tok(N['single_fixed_total'])} + {tok(N['single_triangle'])} = {tok(N['single_bill'])}"], size=34).move_to(UP * 0.4)
    head = txt(label("m7l4_single_agent"), size=30, weight=BOLD, color=GREY_A).next_to(rows, UP, buff=0.5)
    with s.say("7.38") as (tr, t):
        s.play(FadeIn(head), run_time=0.5)
        s.cue(tr, t, {"uz": "oʻn ikkini bir ming ikki yuzga koʻpaytirsak", "en": "twelve times twelve hundred"})
        s.play(FadeIn(rows[0]), run_time=0.7)
        s.cue(tr, t, {"uz": "oltmish oltiga koʻpaytirsak", "en": "times sixty-six"})
        s.play(FadeIn(rows[1]), run_time=0.7)
        s.cue(tr, t, {"uz": "qirq yetti ming toʻrt yuz kirish tokeni", "en": "forty-seven thousand four hundred input tokens"})
        s.play(FadeIn(rows[2]), Indicate(rows[2], color=HILITE, scale_factor=1.05), run_time=0.8)
    s.clear_all()
