"""5.28 the full history needed: summarising loses detail."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    full = window_box(2.8, 2.4, name=label("m7l4_full_history")).move_to(LEFT * 3.8 + UP * 0.4)
    blocks = blocks_in(full[0], 6, color=TRACE)
    small = window_box(2.8, 0.9, name=label("m7l4_summary")).move_to(RIGHT * 2.2 + UP * 0.2)
    sblock = blocks_in(small[0], 1, color=THINK, height=0.3)
    arr = Arrow(full.get_right(), small.get_left(), buff=0.2, color=GREY_B)
    lost = cross(0.3).next_to(small, DOWN, buff=0.4)
    with s.say("5.28") as (tr, t):
        s.cue(tr, t, {"uz": "toʻliq tarixni talab qiladigan", "en": "anything that needs the full history"})
        s.play(FadeIn(full), FadeIn(blocks), run_time=0.9)
        s.cue(tr, t, {"uz": "bizda allaqachon bor boʻlgan kontekstni siqish uchun", "en": "compress context we already had"})
        s.play(GrowArrow(arr), FadeIn(small), FadeIn(sblock), run_time=0.9)
        s.cue(tr, t, {"uz": "tafsilotlar yoʻqoladi", "en": "it loses detail"})
        s.play(FadeIn(lost), run_time=0.7)
    s.clear_all()
