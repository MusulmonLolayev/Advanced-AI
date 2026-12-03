"""9.49 p^k; delegation adds steps (the orchestrator's turns are steps too)."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    s.section_card(9)
    f = txt("p^k", size=64, color=WHITE).move_to(UP * 1.5)
    row = VGroup(*[Rectangle(width=0.5, height=0.5, stroke_width=0, fill_color=SUB, fill_opacity=0.85) for _ in range(N["single_steps"])]).arrange(RIGHT, buff=0.08)
    extra = VGroup(*[Rectangle(width=0.5, height=0.5, stroke_width=0, fill_color=ORCH, fill_opacity=0.85) for _ in range(N["orch_turns"])]).arrange(RIGHT, buff=0.08)
    both = VGroup(row, extra).arrange(RIGHT, buff=0.3).move_to(DOWN * 0.4)
    note = txt("+" + str(N["orch_turns"]), size=28, color=ORCH).next_to(extra, DOWN, buff=0.3)
    with s.say("9.49") as (tr, t):
        s.cue(tr, t, {"uz": "key ta qadamdan iborat traektoriya", "en": "a trajectory of k steps succeeds"})
        s.play(FadeIn(f), run_time=0.7)
        s.cue(tr, t, {"uz": "Vazifani topshirish qadamlarni olib tashlamaydi", "en": "Delegation does not remove steps"})
        s.play(FadeIn(row), run_time=0.8)
        s.cue(tr, t, {"uz": "orkestratorning oʻz navbatlari ham qadamdir", "en": "the orchestrator's own turns are steps too"})
        s.play(FadeIn(extra), FadeIn(note), run_time=0.9)
    s.clear_all()
