"""15.79 the verifier: a draft and the cited provision in, a verdict out."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    s.section_card(15)
    ver = agent(label("verifier"), color=VERIF, width=2.8, loop=False).move_to(UP * 0.4)
    ins = VGroup(txt(label("m7l4_draft_sentence"), size=24, color=GREY_A), txt(label("m7l4_cited_provision"), size=24, color=GREY_A)).arrange(DOWN, buff=0.3).move_to(LEFT * 4.4 + UP * 0.4)
    outs = VGroup(chip(label("m7l4_supported"), color=GOOD, size=22), chip(label("m7l4_not_supported"), color=RLRED, size=22)).arrange(DOWN, buff=0.3).move_to(RIGHT * 4.4 + UP * 0.4)
    with s.say("15.79") as (tr, t):
        s.cue(tr, t, {"uz": "qoralama gapni va u havola qilgan moddani oladi", "en": "receives a draft sentence"})
        s.play(FadeIn(ver), FadeIn(ins), GrowArrow(Arrow(ins.get_right(), ver.get_left(), buff=0.15, color=GREY_B)), run_time=1.0)
        s.cue(tr, t, {"uz": "«qoʻllab-quvvatlanadi» yoki «qoʻllab-quvvatlanmaydi»", "en": "supported or not supported"})
        s.play(FadeIn(outs), GrowArrow(Arrow(ver.get_right(), outs.get_left(), buff=0.15, color=GREY_B)), run_time=0.9)
    s.clear_all()
