"""10.59 all no -> a bigger bill and a lower success rate; sprint 3 adds exactly one subagent."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    no3 = VGroup(*[cross(0.3) for _ in range(N["questions_before_adding"])]).arrange(RIGHT, buff=0.8).move_to(UP * 1.8)
    res = txt(label("m7l4_bigger_bill_lower"), size=28, color=RLRED).next_to(no3, DOWN, buff=0.4)
    sprint = VGroup(txt({3: label("sprint_3"), 4: label("sprint_4")}[N['sprint_verifier']], size=30, weight=BOLD, color=HILITE), agent(label("verifier"), color=VERIF, width=2.8, loop=False)).arrange(RIGHT, buff=0.6).move_to(DOWN * 1.0)
    part1 = txt(label("m7l4_part_1"), size=26, color=GREY_B).move_to(DOWN * 2.4)
    with s.say("10.59") as (tr, t):
        s.cue(tr, t, {"uz": "Agar uchala savolga ham javob «yoʻq» boʻlsa", "en": "If all three answers are no"})
        s.play(FadeIn(no3), FadeIn(res), run_time=1.0)
        s.cue(tr, t, {"uz": "aynan bitta yordamchi agentni", "en": "adds exactly one subagent"})
        s.play(FadeIn(sprint), FadeIn(rec(3)), run_time=0.9)
        s.cue(tr, t, {"uz": "nolinchi qismni tugatamiz", "en": "That ends part zero"})
        s.play(FadeIn(part1), run_time=0.8)
    s.clear_all()
