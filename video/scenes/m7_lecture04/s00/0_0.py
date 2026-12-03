"""0.0 the card, then what the last lecture gave us: a managed window, three stores, events apart from claims."""
NEEDS = []
LEAVES = []

def scene(s, shared):
    card = title_card(label("m7l4_title"), label("m7l4_subtitle"))
    win = window_box(2.4, 1.8, color=RLBLUE)
    win.add(blocks_in(win[0], 4, color=TRACE))
    stores = VGroup(*[Rectangle(width=1.0, height=0.7, stroke_color=c, stroke_width=3) for c in (RLBLUE, GOOD, HILITE)]).arrange(RIGHT, buff=0.3)
    ideas = VGroup(win, stores).arrange(RIGHT, buff=1.2).move_to(DOWN * 1.4)
    with s.say("0.0") as (tr, t):
        s.play(FadeIn(card, shift=UP * 0.3), run_time=0.8)
        s.cue(tr, t, {"uz": "Oʻtgan maʼruzada agentimizga xotira berdik", "en": "In the last lecture we gave our agent memory"})
        s.play(card.animate.scale(0.6).to_edge(UP, buff=SAFE + 0.3), run_time=0.7)
        s.cue(tr, t, {"uz": "toʻlib boradigan", "en": "a context window that fills up"})
        s.play(FadeIn(ideas[0], shift=UP * 0.2), run_time=0.5)
        s.cue(tr, t, {"uz": "uchta omborni", "en": "three stores outside it"})
        s.play(FadeIn(ideas[1], shift=UP * 0.2), run_time=0.5)
        s.cue(tr, t, {"uz": "xotira sodir boʻlgan narsani qayd etadi", "en": "memory records what happened"})
        s.play(Indicate(ideas[1], color=HILITE), run_time=0.5)
    s.clear_all()
