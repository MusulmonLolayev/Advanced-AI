"""8.48 caching rewards long identical prefixes; splitting destroys them."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    longp = seg_bar([(1, FIXED)], width=6.0, height=0.4, total=1)
    shortp = VGroup(*[seg_bar([(1, FIXED)], width=1.4, height=0.4, total=1) for _ in range(4)]).arrange(RIGHT, buff=0.2)
    g = VGroup(VGroup(longp, tick(0.2)).arrange(RIGHT, buff=0.4), VGroup(shortp, cross(0.2)).arrange(RIGHT, buff=0.4)).arrange(DOWN, buff=0.8).move_to(UP * 0.4)
    with s.say("8.48") as (tr, t):
        s.cue(tr, t, {"uz": "Kesh uzun va aynan bir xil prefikslarga foyda beradi", "en": "Caching rewards long identical prefixes"})
        s.play(FadeIn(g[0]), run_time=0.8)
        s.cue(tr, t, {"uz": "ishni ajratish esa aynan ularni buzadi", "en": "precisely what destroys them"})
        s.play(FadeIn(g[1]), run_time=0.8)
    s.clear_all()
