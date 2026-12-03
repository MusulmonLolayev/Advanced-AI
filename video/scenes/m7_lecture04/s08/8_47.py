"""8.47 the cost table."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    def cell(text, **kw):
        return txt(text, size=26, **kw)
    hdr = [cell("·", color=GREY_D), cell(label("m7l4_single_agent"), color=GREY_A, weight=BOLD), cell(label("m7l4_orch_3subs_short"), color=SUB, weight=BOLD)]
    r1 = [cell(label("the_bill"), color=GREY_B), cell(f"${N['single_cost']:.5f}"), cell(f"${N['split_cost']:.5f}")]
    r2 = [cell(fill(label("m7l4_scr_eval_cost"), n=N["eval_queries"]), color=GREY_B), cell(f"${N['single_eval']:.2f}", weight=BOLD), cell(f"${N['split_eval']:.2f}", weight=BOLD)]
    tbl = VGroup(*[VGroup(*r) for r in (hdr, r1, r2)]).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
    xs = [-4.4, 0.0, 3.9]
    for row_ in tbl:
        for c, x in zip(row_, xs):
            c.set_x(x)
    tbl.move_to(UP * 0.7)
    times = tagged(f"× {N['bill_ratio']}", label("the_bill"), size=40, color=RLRED, value_color=RLRED, value_weight=BOLD).move_to(DOWN * 1.7)
    with s.say("8.47") as (tr, t):
        s.cue(tr, t, {"uz": "Bitta agent taxminan sentning yuzdan oʻn bir ulushiga", "en": "The single agent costs about"})
        s.play(FadeIn(tbl[:2]), run_time=1.0)
        s.cue(tr, t, {"uz": "bir butun oʻndan olti baravar katta narx", "en": "one and six-tenths times the bill"})
        s.play(FadeIn(times), run_time=0.7)
        s.cue(tr, t, {"uz": "Besh yuz savollik baholashda", "en": "five-hundred-query evaluation"})
        s.play(FadeIn(tbl[2]), run_time=0.8)
    s.clear_all()
