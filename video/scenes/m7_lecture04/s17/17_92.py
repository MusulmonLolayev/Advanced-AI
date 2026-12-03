"""17.92 where an action is irreversible: the gap between request and execution."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    seq = VGroup(node(label("m7_request"), color=GREY_B, width=2.4, height=0.8, size=22), node(label("a_person"), color=HILITE, width=2.4, height=0.8, size=22), node(label("m7_execution"), color=GOOD, width=2.4, height=0.8, size=22)).arrange(RIGHT, buff=0.9).move_to(UP * 0.8)
    ars = VGroup(*[Arrow(seq[i].get_right(), seq[i + 1].get_left(), buff=0.1, color=GREY_B) for i in range(2)])
    irr = txt(label("m7l4_irreversible"), size=28, color=RLRED).move_to(DOWN * 1.2)
    with s.say("17.92") as (tr, t):
        s.cue(tr, t, {"uz": "harakat qaytarib boʻlmaydigan joylarga", "en": "where an action is irreversible"})
        s.play(FadeIn(irr), run_time=0.7)
        s.cue(tr, t, {"uz": "chaqiruvni soʻrashni uni bajarishdan aynan shuning uchun ajratgan", "en": "separated requesting a call from executing it"})
        s.play(FadeIn(seq), Create(ars), run_time=1.2)
    s.clear_all()
