"""8.44 count it token by token: the single agent."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    bar = cache_bar(N["single_full"], N["single_cached"])
    nums = VGroup(tagged(tok(N["single_full"]), label("m7l4_full_rate"), size=28, color=GREY_B, value_color=RLRED, value_weight=BOLD),
                  tagged(tok(N["single_cached"]), label("m7l4_cache_hits"), size=28, color=GREY_B, value_color=GREY_A, value_weight=BOLD)).arrange(RIGHT, buff=1.0)
    g = VGroup(txt(label("m7l4_single_agent"), size=30, weight=BOLD, color=GREY_A), bar, nums).arrange(DOWN, buff=0.5).move_to(UP * 0.4)
    with s.say("8.44") as (tr, t):
        s.cue(tr, t, {"uz": "tokenma-token sanab chiqaylik", "en": "Count it token by token"})
        s.play(FadeIn(g[0]), FadeIn(bar), run_time=0.9)
        s.cue(tr, t, {"uz": "toʻliq narxda olti ming yetti yuz token", "en": "six thousand seven hundred at the full rate"})
        s.play(FadeIn(nums[0]), run_time=0.7)
        s.cue(tr, t, {"uz": "keshdan esa qirq ming yetti yuz token", "en": "as cache hits"})
        s.play(FadeIn(nums[1]), run_time=0.7)
    s.clear_all()
