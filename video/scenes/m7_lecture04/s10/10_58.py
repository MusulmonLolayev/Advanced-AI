"""10.58 three questions before adding an agent."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    qs = VGroup(*[txt(f"{i}. {label(k)}", size=30) for i, k in enumerate(("m7l4_q_context", "m7l4_q_detect", "m7l4_q_parallel"), 1)]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(UP * 0.4)
    with s.say("10.58") as (tr, t):
        s.cue(tr, t, {"uz": "Bu kichik vazifaga boshqalar koʻrmasligi kerak boʻlgan kontekst kerakmi", "en": "Does this subtask need context"})
        s.play(FadeIn(qs[0]), run_time=0.8)
        s.cue(tr, t, {"uz": "U boshqa biror narsa aniqlay oladigan tarzda xato qilishi mumkinmi", "en": "Can it fail in a way"})
        s.play(FadeIn(qs[1]), run_time=0.8)
        s.cue(tr, t, {"uz": "umumiy bajarilish vaqtini haqiqatan ham qisqartiradimi", "en": "shorten the wall clock"})
        s.play(FadeIn(qs[2]), run_time=0.8)
    s.clear_all()
