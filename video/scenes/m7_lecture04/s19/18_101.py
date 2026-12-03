"""18.101 the reading, and the next lecture."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    refs = VGroup(*[txt(label(k), size=28) for k in ("m7l4_ref_wu", "m7l4_ref_park", "m7l4_ref_langgraph", "m7l4_ref_dylan")]).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(UP * 1.0)
    nxt = txt(label("m7l4_next"), size=38, weight=BOLD, color=RLBLUE).move_to(DOWN * 1.9)
    with s.say("18.101") as (tr, t):
        s.cue(tr, t, {"uz": "oʻqiladigan ishlar", "en": "The reading for this lecture"})
        s.play(FadeIn(refs, lag_ratio=0.3), run_time=1.2)
        s.cue(tr, t, {"uz": "Keyingi maʼruzada qidirib topuvchining ichini ochamiz", "en": "In the next lecture we open the retriever"})
        s.play(FadeIn(nxt), run_time=0.7)
    s.clear_all()
    s.play(FadeIn(brand_outro()), run_time=1.0)
    s.wait(1.5)
