"""Module 7, Lecture 4's kit (Multi-agent orchestration): its narration, its numbers (m7/raw/l04_numbers.json, asserted against
m7/capture_l04.py and unit-tested by m7/test_l04.py), the class agent's recorded single-agent run on the video's law, and the drawings
its sections share. Nothing shown here is typed by hand, except the slides' own shapes (inputs in capture_l04.py).

Two laws, by language (instructor, 2026-10-17), as in Lecture 1: the English video runs on UK law (narration/m7_lecture04_en.md,
traces/uk/, corpus_uk), the Uzbek one on the Labor Code (narration/m7_lecture04.md, bilingual). UK says which; FACT holds what differs
(the provision, its words, the recorded run's numbers).

Built on Lecture 3's kit (tick, cross, chip, slip, hypo, recap, rec, pause_card, seg_bar, window_box, blocks_in, calc …, copied: a lecture
was written to render on its own, when each lecture had its own draft labels; they are in labels.yaml now) and Lecture 1's (mono, node, fit, pause, article_card, trace, turns, which read the law by language).

What the sections share, for whoever writes the next one:
    Scene7            the lecture scene: draft tag, safe-area check after every animation, section/part cards
    say(key)          self.say("4.17") as (tr, t): the line's words; self.cue(tr, t, {"uz": "..", "en": ".."}) puts a picture on the spoken words
    key               screen words from narration/labels.yaml (this lecture's own keys m7l4_*; a key several lectures show has a plain name or m7_*)
    agent(name, ...)  an agent as a labelled box (a small loop drawn inside); deleg_diagram()  the slide's orchestrator over three subagents
    defcard(...)      a framed definition card;  hbar(...)  a horizontal bar with a name and a number;  check_row(...)  a tick / cross row
    FACT              what differs by law: the provision id, its words, the draft sentence;  Q1  the recorded run's numbers on this law
    N                 m7/raw/l04_numbers.json;  C  the capture script (its inputs)
Part 0 = sections 1-10 (m7_lecture04_s01 … s10), Part 1 = sections 11-18 (s11 … s18), s00 = the opening, s19 = the closing and the outro.
"""
import json
import math
import textwrap
import re

import drafts
from lecture_kit import *
from lecture_kit import LectureScene as _BaseScene
import m7_lecture01_kit as _kit1                # Lecture 1's kit: mono, node, fit, pause, article_card, trace, turns, UK, LAW (by language)
from m7_lecture01_kit import (MONO, THINK, UK, LAW, ARTICLES, FETCH, article_card, fit, mono, node, pause, short, trace, turns,   # noqa: F401
                              LIMIT_X, LIMIT_TOP, LIMIT_BOTTOM)
import string
import sys

M7 = HERE / "m7"
N = json.loads((M7 / "raw" / "l04_numbers.json").read_text())
_spec = __import__("importlib.util").util.spec_from_file_location("capture_l04_m7", M7 / "capture_l04.py")
C = __import__("importlib.util").util.module_from_spec(_spec)
_spec.loader.exec_module(C)                     # the capture script's inputs
assert C.compute() == N, "m7/raw/l04_numbers.json is stale: rerun m7/capture_l04.py"

# The recorded single-agent run of the slide's worked-example question, on this video's law (numbers asserted in test_l04.py)
Q1 = {"steps": N["uk"]["q1_steps"], "candidates": N["uk"]["q1_candidates"]} if UK else {"steps": N["q1_steps"], "candidates": N["q1_candidates"]}
# What each law's scenes point at: a provision id (as the search lists it), the words of it to light, how a citation reads
FACT = {
    "id": "WTR 4" if UK else "182",
    "cite": "[WTR 4]" if UK else "[Art. 182]",
    "phrase": "an average of 48 hours for each seven days" if UK else "haftasiga qirq soatdan ortiq",
    "other": "WTR 5A" if UK else "415",
}
if UK:
    NARRATION, HEADS = parse((narration_dir() / "m7_lecture04_en.md").read_text(), single="en")
else:
    NARRATION, HEADS = parse((narration_dir() / "m7_lecture04.md").read_text())
_cut = cuts("m7_lecture04")      # tools/CUT_HOOKS.md: a cut line / section is gone from the narration on purpose
assert len(HEADS) + len(_cut["sections"]) == 18 and len(NARRATION) + len(_cut["lines"]) == 102 and ("0.0" in NARRATION or "0.0" in _cut["lines"]) and ("18.101" in NARRATION or "18.101" in _cut["lines"])
PARTS = {0: label("m7l4_part_0"), 1: label("m7l4_part_1")}
LectureScene, line = bind(_BaseScene, (NARRATION, HEADS), PARTS, {1: 0, 11: 1})     # the part card rides on sections 1 and 11

ORCH, SUB, VERIF = "#7B77E6", GOOD, HILITE                 # orchestrator / subagent / verifier colours in every picture
FIXED = RLBLUE                                  # the fixed prefix
TRACE = GOOD                                    # the trace
NEWTOK = RLRED                                  # tokens paid at the full (uncached) rate
CACHED = GREY_B                                 # tokens paid at the cached rate


def draft_tag():
    """The corner tag every frame of the draft carries."""
    return txt(label("m7_draft"), size=16, color=RLRED).to_corner(DL, buff=SAFE)


def tok(n):
    """A token count for the screen: 31,200."""
    return f"{n:,}"


def tok(n):
    """A token count for the screen: 31,200."""
    return f"{n:,}"


# ─── the scene ────────────────────────────────────────────────────────────


class Scene7(LectureScene):
    """The lecture scene with the draft tag on every frame (gone once every line and label of the language is approved:
    drafts.py), and a check after every animation that nothing left on screen runs off the frame or into the bottom
    strip (the same as Lecture 1's and 2's, which are bound to their own narration)."""
    DRAFT_TAG = False                                # the base scene's registry tag would double this one
    DRAFT = drafts.tagged("m7_lecture04", LANG)      # until every line and label of this language is approved

    def setup(self):
        super().setup()
        if self.DRAFT:
            self.brand.add(draft_tag())        # clear_all() keeps the brand group, so the tag stays too

    def play(self, *args, **kwargs):
        super().play(*args, **kwargs)
        for m in self.mobjects:
            if m is self.brand or m.width == 0:
                continue
            l, r = m.get_left()[0], m.get_right()[0]
            b, t = m.get_bottom()[1], m.get_top()[1]
            if l < -LIMIT_X or r > LIMIT_X or t > LIMIT_TOP or b < LIMIT_BOTTOM:
                raise RuntimeError(f"{type(self).__name__} at {self.renderer.time:.1f}s: {type(m).__name__} spans "
                                   f"x {l:.2f}..{r:.2f}, y {b:.2f}..{t:.2f} -- outside the safe area")


def rec(n):
    """The grey 'recording needed' corner note of a beat whose real run does not exist yet (narration: R1 … R4)."""
    t = txt(f"{label('rec_needed')} · R{n}", size=18, color=GREY_B)
    t.move_to([LIMIT_X - 0.15 - t.width / 2, LIMIT_TOP - 0.3, 0])
    return t


def pause_card(question, extra=None):
    """The pause card: `question` is a label (or a list of labels, one per step); `extra` (a mobject, e.g. a number from the data) sits under it."""
    card = pause([question] if isinstance(question, str) else list(question))
    if extra is not None:
        card = VGroup(card, extra).arrange(DOWN, buff=0.5)
    return card


# ─── drawings (tick … fill are Lecture 2's / 3's, copied: see the note above) ─────────────
def tick(size=0.32, color=GOOD):
    return VGroup(Line([-0.5, 0.0, 0], [-0.15, -0.4, 0], color=color, stroke_width=7),
                  Line([-0.15, -0.4, 0], [0.5, 0.5, 0], color=color, stroke_width=7)).scale_to_fit_width(size * 2)


def cross(size=0.32, color=RLRED):
    return VGroup(Line([-0.4, 0.4, 0], [0.4, -0.4, 0], color=color, stroke_width=7),
                  Line([-0.4, -0.4, 0], [0.4, 0.4, 0], color=color, stroke_width=7)).scale_to_fit_width(size * 2)


def chip(text, color=RLBLUE, size=22, pad=0.2):
    """A small rounded tag around a word."""
    t = txt(text, size=size, color=WHITE)
    r = SurroundingRectangle(t, buff=pad, corner_radius=0.1, color=color, stroke_width=3)
    return VGroup(r, t)


def slip(text, color=GREY_B, size=24, width=5.0):
    """A request on a slip of paper (a user's question): plain text in a rounded box."""
    t = txt(text, size=size, color=WHITE)
    if t.width > width - 0.4:
        t.scale_to_fit_width(width - 0.4)
    r = RoundedRectangle(corner_radius=0.08, width=max(width, t.width + 0.4), height=t.height + 0.5, stroke_color=color,
                         stroke_width=3, fill_color="#2a2a30", fill_opacity=1)
    return VGroup(r, t.move_to(r))


def hypo(group, note=True, pad=0.25):
    """A dashed frame and a caption around material that only shows the SHAPE (a sketch from a formula, a slide's example): not a
    recorded run. Returns VGroup(frame, group, caption)."""
    frame = DashedVMobject(SurroundingRectangle(group, buff=pad, corner_radius=0.1, color=GREY_B, stroke_width=2), num_dashes=60)
    out = VGroup(frame, group)
    if note:
        cap = txt(label("hypothetical"), size=18, color=GREY_B)
        if cap.width > frame.width:
            cap.scale_to_fit_width(frame.width)
        cap.next_to(frame, DOWN, buff=0.1)
        out.add(cap)
    return out


def recap(items, size=32, gap=0.5):
    """A numbered list of terms, each with a small picture of the thing itself on its right: [(term, mobject)] -> rows
    (one VGroup per row, first the number and term, then the picture), the terms aligned left, the pictures at one x."""
    terms = VGroup(*[txt(f"{i}. {w}", size=size) for i, (w, _) in enumerate(items, 1)]).arrange(DOWN, aligned_edge=LEFT, buff=gap)
    x = terms.get_left()[0] + terms.width + 0.8
    out = VGroup()
    for term, (_, pic) in zip(terms, items):
        pic.move_to([x + pic.width / 2, term.get_center()[1], 0])
        out.add(VGroup(term, pic))
    out.move_to(UP * 0.2)
    return fit(out, 12.4)


def fill(text, **values):
    """A label's $name placeholders filled from the data (string.Template). substitute(): a placeholder left unfilled stops the render."""
    return string.Template(text).substitute(**values)




def seg_bar(parts, width=10.0, height=0.6, total=None, color=GREY_B):
    """The context window as a bar: a frame of `total` tokens and the consecutive segments [(tokens, color)] inside it.
    Returns VGroup(frame, seg, seg …); the frame is [0]; a zero-token segment is an empty placeholder (nothing drawn)."""
    total = total or sum(n for n, _ in parts)
    frame = Rectangle(width=width, height=height, stroke_color=color, stroke_width=3)
    out = VGroup(frame)
    x = frame.get_left()[0]
    for n, col in parts:
        w = width * n / total
        if w <= 0:
            out.add(VGroup())
            continue
        r = Rectangle(width=w, height=height, stroke_width=0, fill_color=col, fill_opacity=0.9)
        r.move_to([x + w / 2, frame.get_center()[1], 0])
        out.add(r)
        x += w
    return out


def bar_with_text(parts, left=None, right=None, **kw):
    """A seg_bar with a name on its left and a note on its right (both optional, mobjects)."""
    bar = seg_bar(parts, **kw)
    g = VGroup(bar)
    if left is not None:
        g.add(left.next_to(bar, LEFT, buff=0.25))
    if right is not None:
        g.add(right.next_to(bar, RIGHT, buff=0.25))
    return g


def window_box(width=3.6, height=2.6, color=GREY_B, name=None, size=22):
    """A window as a box (not drawn to token scale): the frame, optionally named on top."""
    box_ = Rectangle(width=width, height=height, stroke_color=color, stroke_width=3)
    g = VGroup(box_)
    if name:
        g.add(txt(name, size=size, color=color).next_to(box_, UP, buff=0.15))
    return g


def blocks_in(box_, count, color=TRACE, height=0.28, gap=0.07, start=0):
    """`count` thin blocks stacked from the bottom of a window box (each a turn's text), the first at index `start`."""
    out = VGroup()
    w = box_.width - 0.3
    for i in range(count):
        b = Rectangle(width=w, height=height, stroke_width=0, fill_color=color, fill_opacity=0.85)
        b.move_to([box_.get_center()[0], box_.get_bottom()[1] + 0.2 + (start + i) * (height + gap) + height / 2, 0])
        out.add(b)
    return out
















def calc(rows, size=30, color=WHITE, buff=0.3):
    """Arithmetic rows (strings the scene builds from N, never typed), one object each, left-aligned, for revealing in turn."""
    return VGroup(*[txt(r, size=size, color=color) for r in rows]).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def turns_bar(turns, total, label_value=None, width=9.0, height=0.5, color=TRACE, name=None):
    """A bar whose length is a number of turns (against `total`): the survivors of a window, as a row with an optional name
    on the left and the count (from the data) on the right."""
    bar = seg_bar([(turns, color)], width=width, height=height, total=total, color=GREY_D)
    g = VGroup(bar)
    if name is not None:
        g.add(name.next_to(bar, LEFT, buff=0.3))
    g.add(txt(str(turns), size=30, weight=BOLD, color=HILITE).next_to(bar, RIGHT, buff=0.25))
    return g








def wrapped(text, width=28):
    """A label broken over lines for a narrow column (a long quoted question)."""
    return "\n".join(textwrap.wrap(text, width))


# ─── drawings of this lecture ───────────────────────────────────────────────
def agent(name, color=SUB, width=2.6, height=0.9, size=24, loop=True):
    """An agent as a labelled box; `loop` draws a small circular arrow just above its top-right corner, clear of the name (it runs its own loop)."""
    b = node(name, color=color, width=width, height=height, size=size)
    if loop:
        arc = Arc(radius=0.14, start_angle=0.5, angle=4.8, color=color, stroke_width=3).move_to(b.get_corner(UR) + LEFT * 0.25 + UP * 0.21)
        b.add(arc)
    return b


def down_up(down, up, size=20, width=3.4):
    """Two lines under a subagent: what goes down, and what comes up (both screen words, from labels)."""
    d = txt(f"↓ {down}", size=size, color=ORCH)
    u = txt(f"↑ {up}", size=size, color=SUB)
    g = VGroup(d, u).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
    return fit(g, width)


def deleg_diagram(width=3.0):
    """The slide's pattern: the orchestrator on top, retriever, drafter and verifier under it, arrows both ways.
    Returns VGroup with .orch, .subs (retriever, drafter, verifier), .arrows."""
    o = agent(label("m7l4_orchestrator"), color=ORCH, width=3.2, height=0.9).move_to(UP * 2.0)
    subs = [agent(label(k), color=c, width=width, height=0.9) for k, c in (("retriever", SUB), ("m7l4_drafter", SUB), ("verifier", VERIF))]
    for s, x in zip(subs, (-4.4, 0.0, 4.4)):
        s.move_to([x, 0.3, 0])
    arrows = VGroup(*[DoubleArrow(o.get_bottom() + DOWN * 0.05, s.get_top() + UP * 0.05, buff=0.1, color=GREY_B, stroke_width=3, tip_length=0.18) for s in subs])
    g = VGroup(o, *subs, arrows)
    g.orch, g.subs, g.arrows = o, subs, arrows
    return g


def defcard(name, body, color=ORCH, width=5.8, height=2.0, size=22):
    """A framed definition: the term in bold on top, its body (a label, wrapped) under it."""
    frame = RoundedRectangle(corner_radius=0.14, width=width, height=height, stroke_color=color, stroke_width=3)
    head = txt(name, size=size + 6, weight=BOLD, color=color).move_to(frame.get_top() + DOWN * 0.42)
    b = txt(wrapped(body, 34), size=size, color=WHITE)
    if b.width > width - 0.4:
        b.scale_to_fit_width(width - 0.4)
    b.move_to(frame.get_center() + DOWN * 0.3)
    return VGroup(frame, head, b)


def hbar(name, value, total, color=TRACE, width=6.0, height=0.5, number=None, name_size=24):
    """A horizontal bar of `value` against `total`, with its name on the left and its number (from the data) on the right."""
    bar = seg_bar([(value, color)], width=width, height=height, total=total, color=GREY_D)
    g = VGroup(bar)
    g.add(txt(name, size=name_size, color=GREY_B).next_to(bar, LEFT, buff=0.3))
    g.add(txt(number if number is not None else tok(value), size=28, weight=BOLD, color=HILITE).next_to(bar, RIGHT, buff=0.25))
    return g


def check_row(text, ok=True, size=26, color=WHITE):
    """A tick (or a cross) and a line of words."""
    return VGroup((tick(0.2) if ok else cross(0.2)), txt(text, size=size, color=color)).arrange(RIGHT, buff=0.3)


def arrow_between(a, b, color=GREY_B, buff=0.12):
    return Arrow(a.get_right(), b.get_left(), buff=buff, color=color, stroke_width=4)


def rows_of(items, size=26, color=WHITE, buff=0.4):
    """Plain lines of words (labels), left-aligned under each other."""
    return VGroup(*[txt(t, size=size, color=color) for t in items]).arrange(DOWN, aligned_edge=LEFT, buff=buff)


# What the pieces of sections 4, 6 and 8 draw with (a piece has no function definitions of its own beside scene())
def candidate_rows(size=22):
    """The first observation of the recorded run: the search's candidate provisions, as listed."""
    obs = turns("q1_week")[0][2].splitlines()
    return VGroup(*[mono(short(r, 62), size=size, color=GREY_A) for r in obs]).arrange(DOWN, aligned_edge=LEFT, buff=0.12), obs


def run_step(kind, text, color):
    return VGroup(txt(label(kind), size=22, weight=BOLD, color=color), mono(short(text, 52), size=20)).arrange(RIGHT, buff=0.25)


def shared_picture(color_leak=False):
    st = node(label("m7l4_one_state"), color=ORCH, width=3.0, height=0.9, size=22).move_to(UP * 1.4)
    ags = VGroup(*[agent(n, color=SUB, width=1.4, height=0.7, size=22, loop=False) for n in ("A", "B", "C")]).arrange(RIGHT, buff=0.7).move_to(DOWN * 0.7)
    arrs = VGroup(*[DoubleArrow(st.get_bottom(), a.get_top(), buff=0.1, color=GREY_B, stroke_width=3, tip_length=0.15) for a in ags])
    g = VGroup(st, ags, arrs)
    g.st, g.ags, g.arrs = st, ags, arrs
    return g


def cache_bar(full, cached, width=8.0):
    return seg_bar([(full, NEWTOK), (cached, CACHED)], width=width, height=0.6, total=N["single_bill"])
