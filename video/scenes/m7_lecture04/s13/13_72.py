"""13.72 the memory stream and three scores."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    stream = VGroup(*[Rectangle(width=0.35, height=0.5, stroke_width=0, fill_color=THINK, fill_opacity=0.8) for _ in range(8)]).arrange(RIGHT, buff=0.08)
    sg = VGroup(txt(label("m7l4_memory_stream"), size=26, weight=BOLD, color=THINK), stream).arrange(DOWN, buff=0.25).move_to(UP * 1.7)
    scores = VGroup(*[txt(label(k), size=28, weight=BOLD, color=c) for k, c in (("m7l4_recency", GOOD), ("m7l4_importance", HILITE), ("m7l4_relevance", ORCH))]).arrange(RIGHT, buff=0.9).move_to(DOWN * 0.7)
    comb = txt("+  +", size=28, color=GREY_B).move_to(DOWN * 2.3)
    with s.say("13.72") as (tr, t):
        s.cue(tr, t, {"uz": "kuzatuvlardan iborat xotira oqimini", "en": "a memory stream of observations"})
        s.play(FadeIn(sg), run_time=0.8)
        s.cue(tr, t, {"uz": "vaqt boʻyicha yaqinlik", "en": "recency"})
        s.play(FadeIn(scores[0]), run_time=0.7)
        s.cue(tr, t, {"uz": "muhimlik", "en": "importance"})
        s.play(FadeIn(scores[1]), run_time=0.7)
        s.cue(tr, t, {"uz": "moslik", "en": "relevance"})
        s.play(FadeIn(scores[2]), FadeIn(comb), run_time=0.8)
    s.clear_all()
