"""6.34 a typed record: what each agent may know is defined up front."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    rec_ = mono(f"{{from: {label('retriever')},\n id: {FACT['id']},\n sentence: …}}", size=26, color=GOOD)
    card = VGroup(SurroundingRectangle(rec_, buff=0.35, corner_radius=0.1, color=ORCH, stroke_width=3), rec_).move_to(UP * 0.3)
    with s.say("6.34") as (tr, t):
        s.cue(tr, t, {"uz": "ajratilganlikni saqlaydi", "en": "preserves the isolation"})
        s.play(FadeIn(card), run_time=0.9)
        s.cue(tr, t, {"uz": "oldindan aniqlab qoʻyishga", "en": "define, up front"})
        s.play(Indicate(card, color=HILITE, scale_factor=1.03), run_time=0.7)
    s.clear_all()
