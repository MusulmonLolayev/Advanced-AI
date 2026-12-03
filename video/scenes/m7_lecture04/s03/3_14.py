"""3.14 each has its own down and up."""
NEEDS = ["ups"]
LEAVES = []

def scene(s, shared):
    ups = shared["ups"]
    with s.say("3.14") as (tr, t):
        s.cue(tr, t, {"uz": "Qidirib topuvchiga savol yuboramiz", "en": "To the retriever we send a question"})
        s.play(FadeIn(ups[0]), run_time=0.8)
        s.cue(tr, t, {"uz": "Javob tuzuvchiga parchalarni yuboramiz", "en": "To the drafter we send snippets"})
        s.play(FadeIn(ups[1]), run_time=0.8)
        s.cue(tr, t, {"uz": "Tekshiruvchiga qoralama javob va moddani yuboramiz", "en": "To the verifier we send a draft"})
        s.play(FadeIn(ups[2]), run_time=0.8)
    s.clear_all()
