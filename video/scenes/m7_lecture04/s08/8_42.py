"""8.42 the two prices."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    s.section_card(8)
    p_new = tagged(f"{N['cents_new']:g}", label("cents_per_million"), size=34, color=GREY_B, value_color=RLRED, value_weight=BOLD)
    p_hit = tagged(f"{N['cents_cached']:g}", label("cents_per_million"), size=34, color=GREY_B, value_color=GOOD, value_weight=BOLD)
    pn = VGroup(txt(label("m7l4_new_tokens"), size=26, color=RLRED), p_new).arrange(DOWN, buff=0.2)
    ph = VGroup(txt(label("m7_cache"), size=26, color=GOOD), p_hit).arrange(DOWN, buff=0.2)
    ratio = tagged(f"× {N['price_ratio']}", label("m7_cheaper"), size=36, color=HILITE, value_color=HILITE, value_weight=BOLD)
    row = VGroup(pn, ph).arrange(RIGHT, buff=1.6).move_to(UP * 0.8)
    ratio.move_to(DOWN * 1.3)
    with s.say("8.42") as (tr, t):
        s.cue(tr, t, {"uz": "millionta keshdagi token nol butun oʻndan uch sent", "en": "a cached token costs"})
        s.play(FadeIn(ph), run_time=0.8)
        s.cue(tr, t, {"uz": "millionta yangi token esa oʻn besh sent", "en": "a new one"})
        s.play(FadeIn(pn), run_time=0.8)
        s.cue(tr, t, {"uz": "ellik baravar qimmat", "en": "fifty times as much"})
        s.play(FadeIn(ratio), run_time=0.7)
    s.clear_all()
