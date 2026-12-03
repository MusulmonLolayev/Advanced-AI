"""17.93 escalate with the trajectory, not the conclusion."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    bare = VGroup(txt(label("m7l4_could_not_support"), size=26, color=GREY_A), cross(0.2)).arrange(DOWN, buff=0.2)
    full = VGroup(txt(label("m7l4_could_not_support"), size=26, color=GREY_A), mono(f"{FACT['id']}, {FACT['other']}, …", size=22, color=GOOD), tick(0.2)).arrange(DOWN, buff=0.2)
    pair = VGroup(bare, full).arrange(RIGHT, buff=1.6, aligned_edge=UP).move_to(UP * 0.5)
    autogen = txt("AutoGen: " + label("m7l4_human"), size=24, color=GREY_B).move_to(DOWN * 2.2)
    with s.say("17.93") as (tr, t):
        s.cue(tr, t, {"uz": "traektoriya bilan birga insonga oshiramiz", "en": "escalate with the trajectory"})
        s.play(FadeIn(full), run_time=0.9)
        s.cue(tr, t, {"uz": "Faqat xulosaning oʻzini", "en": "The conclusion alone cannot"})
        s.play(FadeIn(bare), run_time=0.8)
        s.cue(tr, t, {"uz": "inson suhbatning yana bir ishtirokchisi", "en": "another participant in the conversation"})
        s.play(FadeIn(autogen), run_time=0.8)
    s.clear_all()
