"""1.4 forty snippets live and die inside the retriever; a sentence and an id leave it."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    ret = window_box(3.0, 2.4, name=label("retriever"), color=SUB, size=26).move_to(LEFT * 3.2 + UP * 0.2)
    snippets = VGroup(*[Rectangle(width=0.22, height=0.14, stroke_width=0, fill_color=GREY_B, fill_opacity=0.8) for _ in range(N["snippets"])])
    snippets.arrange_in_grid(rows=5, cols=8, buff=0.07).scale_to_fit_width(2.2).move_to(ret[0])
    out = VGroup(txt(label("m7l4_sentence"), size=24, color=HILITE), txt(label("m7l4_article_id"), size=24, color=HILITE)).arrange(DOWN, buff=0.25).move_to(RIGHT * 3.6 + UP * 0.2)
    arrow = arrow_between(ret[0], out, color=HILITE)
    n_lab = tagged(N["snippets"], label("m7l4_snippets"), size=24, color=GREY_B, value_color=HILITE).next_to(ret[0], DOWN, buff=0.25)
    with s.say("1.4") as (tr, t):
        s.cue(tr, t, {"uz": "Asosiy sabab aqllilikda emas, balki kontekstda", "en": "The real motive is context"})
        s.play(FadeIn(ret), FadeIn(snippets), FadeIn(n_lab), run_time=1.0)
        s.cue(tr, t, {"uz": "faqat gap va modda identifikatori", "en": "only the sentence and the"})
        s.play(GrowArrow(arrow), FadeIn(out), run_time=0.9)
        s.cue(tr, t, {"uz": "oʻsha yerning oʻzida yoʻqolib ketishiga", "en": "live and die inside the retriever"})
        s.play(snippets.animate.set_opacity(0.25), run_time=0.7)
    s.clear_all()
