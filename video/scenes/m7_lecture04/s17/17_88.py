"""17.88 the recovery path (the slide's diagram)."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    s.section_card(17)
    att = node(label("m7l4_attempt"), color=ORCH, width=2.2, height=0.8, size=22).move_to(LEFT * 5.0 + UP * 1.4)
    chk = node(label("verifier"), color=VERIF, width=2.2, height=0.8, size=22).move_to(LEFT * 1.4 + UP * 1.4)
    sup_w = txt(label("m7l4_supported"), size=18).width            # a longer (Uzbek) label widens the gap it sits above
    acc = node(label("m7l4_accept"), color=GOOD, width=2.2, height=0.8, size=22).move_to(RIGHT * (2.8 + max(0, sup_w + 0.3 - 2.0)) + UP * 1.4)
    rt = node(f"{label('retry')} ≤ {N['retry_limit']}", color=ORCH, width=2.6, height=0.8, size=22).move_to(LEFT * 1.4 + DOWN * 0.8)
    esc = node(label("m7l4_abstain_escalate"), color=HILITE, width=3.2, height=0.8, size=22).move_to(RIGHT * 4.0 + DOWN * 0.8)
    a1 = Arrow(att.get_right(), chk.get_left(), buff=0.1, color=GREY_B)
    a2 = Arrow(chk.get_right(), acc.get_left(), buff=0.1, color=GOOD)
    l2 = txt(label("m7l4_supported"), size=18, color=GOOD).next_to(a2, UP, buff=0.05)
    a3 = Arrow(chk.get_bottom(), rt.get_top(), buff=0.1, color=RLRED)
    l3 = txt(label("m7l4_not_supported"), size=18, color=RLRED).next_to(a3, RIGHT, buff=0.1)
    a4 = Arrow(rt.get_left(), att.get_bottom(), buff=0.1, color=GREY_B)
    a5 = Arrow(rt.get_right(), esc.get_left(), buff=0.1, color=HILITE)
    l5 = txt("2×", size=20, color=HILITE).next_to(a5, UP, buff=0.05)
    flow = VGroup(att, chk, acc, rt, esc, a1, a2, l2, a3, l3, a4, a5, l5)
    with s.say("17.88") as (tr, t):
        s.cue(tr, t, {"uz": "Urinish tekshiruvchiga yuboriladi", "en": "An attempt goes to the verifier"})
        s.play(FadeIn(att), FadeIn(chk), GrowArrow(a1), run_time=0.9)
        s.cue(tr, t, {"uz": "uni qabul qilamiz", "en": "we accept it"})
        s.play(FadeIn(acc), GrowArrow(a2), FadeIn(l2), run_time=0.8)
        s.cue(tr, t, {"uz": "koʻpi bilan ikki marta qayta urinamiz", "en": "we retry, at most twice"})
        s.play(FadeIn(rt), GrowArrow(a3), FadeIn(l3), GrowArrow(a4), run_time=1.0)
        s.cue(tr, t, {"uz": "tiyilamiz yoki masalani insonga oshiramiz", "en": "we abstain or escalate"})
        s.play(FadeIn(esc), GrowArrow(a5), FadeIn(l5), FadeIn(rec(6)), run_time=1.0)
    s.clear_all()
