"""18.99 part zero."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    rows = recap([(label("m7l4_subagent"), chip(label("m7l4_context_isolation"), color=SUB, size=18, pad=0.12)),
                  (label("the_bill"), VGroup(txt("↓", size=26, color=GOOD), txt(label("tokens"), size=20, color=GREY_B), txt("↑", size=26, color=RLRED), txt(label("the_bill"), size=20, color=GREY_B)).arrange(RIGHT, buff=0.15)),
                  (label("m7l4_reliability"), VGroup(txt("↑", size=26, color=RLRED), txt(label("m7_steps"), size=20, color=GREY_B), txt("↓", size=26, color=GOOD), txt(label("m7l4_reliability"), size=20, color=GREY_B)).arrange(RIGHT, buff=0.15)),
                  (label("m7l4_shared_state"), VGroup(tick(0.15), cross(0.15)).arrange(RIGHT, buff=0.2))], size=30)
    cues = [{"uz": "oʻz siklini yuritadigan vosita", "en": "a tool that runs its own loop"}, {"uz": "narxni oshiradi", "en": "raises the bill"}, {"uz": "ishonchlilik pasayadi", "en": "reliability goes down"}, {"uz": "birinchisini yozish oson, lekin undan kontekst sizib chiqadi", "en": "the first is easy and leaks"}]
    with s.say("18.99") as (tr, t):
        for r, c in zip(rows, cues):
            s.cue(tr, t, c)
            s.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
    s.clear_all()
