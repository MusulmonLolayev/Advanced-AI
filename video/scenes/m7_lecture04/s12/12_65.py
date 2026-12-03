"""12.65 AutoGen: a conversation."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    s.section_card(12)
    cards = []
    a = VGroup(*[agent(n, color=SUB, width=1.3, height=0.6, size=18, loop=False) for n in ("A", "B")]).arrange(RIGHT, buff=1.3)
    bub = VGroup(chip(label("m7l4_msg"), color=GREY_B, size=18, pad=0.1).next_to(a, UP, buff=0.2))
    mgr = chip(label("m7l4_chat_manager"), color=ORCH, size=18, pad=0.1).next_to(a, DOWN, buff=0.3)
    hum = chip(label("m7l4_human"), color=HILITE, size=18, pad=0.1).next_to(mgr, RIGHT, buff=0.3)
    auto = VGroup(txt(f"AutoGen · {N['wu_year']}", size=26, weight=BOLD, color=ORCH), a, bub, mgr, hum).arrange(DOWN, buff=0.3)
    auto_frame = VGroup(SurroundingRectangle(auto, buff=0.25, corner_radius=0.12, color=ORCH, stroke_width=3), auto).move_to(LEFT * 4.3 + UP * 0.3)
    with s.say("12.65") as (tr, t):
        s.cue(tr, t, {"uz": "AutoGen suhbatga asoslangan", "en": "is built on a conversation"})
        s.play(FadeIn(auto_frame), run_time=0.9)
        s.cue(tr, t, {"uz": "kim keyin gapirishini", "en": "a chat manager decides who speaks next"})
        s.play(Indicate(mgr, color=HILITE), run_time=0.8)
        s.cue(tr, t, {"uz": "sikl ichidagi inson tabiiy koʻrinadi", "en": "a human in the loop natural"})
        s.play(Indicate(hum, color=HILITE), run_time=0.8)
