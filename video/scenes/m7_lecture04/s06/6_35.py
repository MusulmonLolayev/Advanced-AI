"""6.35 our design: handoffs are messages; does the split pay?."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    down = VGroup(txt("↓", size=40, color=ORCH), txt(label("m7_question"), size=26, color=ORCH)).arrange(RIGHT, buff=0.3)
    upw = VGroup(txt("↑", size=40, color=SUB), txt(label("m7l4_art_sentence_up"), size=26, color=SUB)).arrange(RIGHT, buff=0.3)
    both = VGroup(down, upw).arrange(DOWN, buff=0.4).move_to(UP * 0.7)
    pay = txt(label("m7l4_does_split_pay"), size=36, weight=BOLD, color=HILITE).move_to(DOWN * 1.6)
    with s.say("6.35") as (tr, t):
        s.cue(tr, t, {"uz": "yordamchi agentlar qaytaradigan natijalar xabarlardan iborat", "en": "In our design the handoffs are messages"})
        s.play(FadeIn(both), run_time=0.9)
        s.cue(tr, t, {"uz": "bunday ajratish oʻzini oqlaydimi", "en": "does the split pay"})
        s.play(FadeIn(pay), run_time=0.8)
    s.clear_all()
