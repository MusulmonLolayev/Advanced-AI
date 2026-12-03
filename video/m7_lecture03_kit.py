"""Module 7, Lecture 3's kit (Memory: in-context and external): its narration (narration/m7_lecture03.md), its numbers
(m7/raw/l03_numbers.json, asserted against m7/capture_l03.py and unit-tested by m7/test_l03.py), the class agent's
recorded runs (facts tested by agents/class_agent/test_class_agent.py) and the drawings its sections share. Nothing shown
here is typed by hand, except the slides' own shapes (inputs in capture_l03.py).

Built on Lecture 2's kit (m7_lecture02_kit: chip, slip, tick, cross, code, rec_note, hypo, recap, turn_card …, which in
turn reuse Lecture 1's mono, node, fit, pause) and on lecture_kit; only what is new in this lecture is defined here.

What the sections share, for whoever writes the next one:
    Scene7            the lecture scene: draft tag, safe-area check after every animation, section/part cards
    say(key)          self.say("3.18") as (tr, t): the line's words (Uzbek draft, English gloss under it); self.cue(tr, t, {"uz": "..", "en": ".."}) puts a picture on
                      the spoken words (a literal phrase of the line in that language). A cue with no form for the build language
                      is placed from the other language's line (cues.py).
    key        screen words, from narration/labels.yaml (this lecture's own keys m7l3_*; a key several lectures show has a
                      plain name or m7_*)
    seg_bar(parts)    the context window as a bar of tokens: [(tokens, color)] drawn inside a frame of WINDOW tokens
    store_card(...)   a labelled box with a small body (the three stores), memgpt_diagram()  the slide's two-box paging picture
    entry_card(...)   one episodic entry (question, articles cited, outcome), built from the recorded run q1_week
    N                 m7/raw/l03_numbers.json;  C  the capture script (its inputs: C.CURVES, C.KV_PAIRS …)
Part 0 = sections 1-9 (m7_lecture03_s01 … s09), Part 1 = sections 10-17 (s10 … s17), s18 = the closing and the outro.
Two laws, by language, as in Lecture 1 (instructor's rule, 2026-10-17): the English video runs on the UK laws
(narration/m7_lecture03_en.md, agents/class_agent/corpus_uk.py, traces/uk/), the Uzbek one on the Labor Code
(narration/m7_lecture03.md, corpus.py, traces/). UK says which; for what differs, N holds the build law's values (the UK
ones from N["uk"], captured in capture_l03.py and tested in test_l03.py), FACT the rest. `cite(id)` writes a provision id
the way its law does ("Art. 182" / "WTR 4").
"""
import json
import math
import textwrap
import re

import drafts
from lecture_kit import *
from lecture_kit import LectureScene as _BaseScene
import m7_lecture01_kit as _kit1                # Lecture 1's kit: mono, node, fit, pause, article_card (labels all in labels.yaml)
from m7_lecture01_kit import (law_title, MONO, THINK, fit, mono, node, pause, short, LIMIT_X, LIMIT_TOP, LIMIT_BOTTOM)   # noqa: F401
import string
import sys

# Lecture 2's kit (m7_lecture02_kit) is not imported: its module-level label("m7l2_part_0") needs Lecture 2's draft
# labels, which a lecture then rendered without (each had its own draft folder). The few drawings reused from it are copied below.
AGENT = REPO / "agents" / "class_agent"
sys.path.insert(0, str(AGENT))
import agent as class_agent                     # noqa: E402  the real loop, and the Labor Code (class_agent.LAWS["uz"])
UK = _kit1.UK                                    # LANG != "uz": a language drafted from the English narration runs on its law too
LAW = _kit1.LAW                                  # class_agent.LAWS["uk" if UK else "uz"]
ARTICLES, FETCH = LAW.ARTICLES, LAW.FETCH
UNKNOWN = class_agent.act("calculate", "2+2", LAW)         # the class agent's real reply to an action it does not have: "unknown action calculate; …"
assert UNKNOWN.startswith("unknown action")

M7 = HERE / "m7"
N = json.loads((M7 / "raw" / "l03_numbers.json").read_text())
_spec = __import__("importlib.util").util.spec_from_file_location("capture_l03_m7", M7 / "capture_l03.py")
C = __import__("importlib.util").util.module_from_spec(_spec)
_spec.loader.exec_module(C)                     # the capture script's inputs (CURVES, KV_PAIRS …)
assert C.compute() == N, "m7/raw/l03_numbers.json is stale: rerun m7/capture_l03.py"
if UK:                                          # what differs by law: this build's values under the Labor Code's names
    N = {**N, **{k: v for k, v in N["uk"].items()}}
    FACT = {"phrase": "an average of 48 hours for each seven days", "first_fetch": N["q1_fetched"][0], "weeks": "48", "entry_cited": ", ".join(N["q1_cited"])}
else:
    FACT = {"phrase": "haftasiga qirq soatdan ortiq", "first_fetch": N["q1_cited"][0], "weeks": N["q1_hours"][0], "entry_cited": N["q1_cited"][0]}


def cite(aid):
    """A provision id as its law writes it: 'Art. 182' (Labor Code), 'WTR 4' (UK)."""
    return aid if UK else f"Art. {aid}"


def mark(aid):
    """A citation mark as the answers write it: [Art. 182] / [WTR 4]."""
    return f"[{cite(aid)}]"


if UK:                                          # the other languages are merged in by bind(), by line id
    NARRATION, HEADS = parse((narration_dir() / "m7_lecture03_en.md").read_text(), single="en")
    _KEYS = set(parse((narration_dir() / "m7_lecture03.md").read_text())[0])
    assert set(NARRATION) == _KEYS, "the English file and the bilingual file must have the same line ids"
else:
    NARRATION, HEADS = parse((narration_dir() / "m7_lecture03.md").read_text())
_cut = cuts("m7_lecture03")      # tools/CUT_HOOKS.md: a cut line / section is gone from the narration on purpose
assert len(HEADS) + len(_cut["sections"]) == 17 and len(NARRATION) + len(_cut["lines"]) == 120 and ("0.0" in NARRATION or "0.0" in _cut["lines"]) and ("17.119" in NARRATION or "17.119" in _cut["lines"])
PARTS = {0: label("m7l3_part_0"), 1: label("m7l3_part_1")}
LectureScene, line = bind(_BaseScene, (NARRATION, HEADS), PARTS, {1: 0, 10: 1})     # the part card rides on section 1 and 10

WINDOW = N["window"]
FIXED = RLBLUE                                  # the fixed prefix, in every window picture
TRACE = GOOD                                    # the trace
NEWTOK = RLRED                                  # tokens paid at the full (uncached) rate
CACHED = GREY_B                                 # tokens paid at the cached rate


def tok(n):
    """A token count for the screen: 31,200."""
    return f"{n:,}"


# ─── the scene ────────────────────────────────────────────────────────────
def draft_tag():
    """The corner tag every frame of the draft carries."""
    return txt(label("m7_draft"), size=16, color=RLRED).to_corner(DL, buff=SAFE)


class Scene7(LectureScene):
    """The lecture scene with the draft tag on every frame (gone once every line and label of the language is approved:
    drafts.py), and a check after every animation that nothing left on screen runs off the frame or into the bottom
    strip (the same as Lecture 1's and 2's, which are bound to their own narration)."""
    DRAFT_TAG = False                                # the base scene's registry tag would double this one
    DRAFT = drafts.tagged("m7_lecture03", LANG)      # until every line and label of this language is approved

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


# ─── drawings (the first seven are Lecture 2's, copied: see the note above) ─────────────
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


def trace(name):
    """A recorded run of the class agent on this video's law, as recorded."""
    return json.loads((AGENT / "traces" / ("uk" if UK else "") / f"{name}.json").read_text())


# ─── drawings of this lecture ───────────────────────────────────────────────
def seg_bar(parts, width=10.0, height=0.6, total=WINDOW, color=GREY_B):
    """The context window as a bar: a frame of `total` tokens and the consecutive segments [(tokens, color)] inside it.
    Returns VGroup(frame, seg, seg …); the frame is [0]; a zero-token segment is an empty placeholder (nothing drawn)."""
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


def store_card(name, body, color=RLBLUE, width=3.9, height=2.7, size=26):
    """One of the three stores: a framed card, its name on top, a mobject body under it."""
    frame = RoundedRectangle(corner_radius=0.14, width=width, height=height, stroke_color=color, stroke_width=3)
    head = txt(name, size=size, weight=BOLD, color=color)
    if head.width > width - 0.3:
        head.scale_to_fit_width(width - 0.3)
    head.move_to(frame.get_top() + DOWN * 0.45)
    body.move_to(frame.get_center() + DOWN * 0.3)
    if body.width > width - 0.3:
        body.scale_to_fit_width(width - 0.3)
    return VGroup(frame, head, body)


def kv_table(size=20):
    """The key-value pairs of the slide (data in capture_l03.py), as 'key = value' monospace rows."""
    return VGroup(*[mono(f"{k} = {v}", size=size, color=GOOD) for k, v in N["kv"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.2)


def article_stack(n_shown=5, color=GREY_B, width=1.6, height=0.4):
    """A stack of article slips (the document store): a few drawn, offset, the front one named by the caller."""
    slips = VGroup(*[RoundedRectangle(corner_radius=0.05, width=width, height=height, stroke_color=color, stroke_width=2,
                                      fill_color=BLACK, fill_opacity=1) for _ in range(n_shown)])
    for i, s in enumerate(slips):
        s.shift(UP * 0.12 * i + RIGHT * 0.06 * i)
    return slips


def entry_card(width=6.4, size=20, with_verdict=False):
    """One episodic entry as the Monday session would write it: what was asked, the articles cited, whether it was answered.
    Built from the recorded run q1_week: the question is Lecture 1's label, the articles are N["entry"]["cited"]
    (the write itself is not recorded: pair it with rec())."""
    rows = [(label("m7l3_f_asked"), txt(wrapped(label("m7_q_week"), 24), size=size)),
            (label("m7l3_f_cited"), mono(", ".join(cite(a) for a in N["entry"]["cited"]), size=size, color=GOOD)),
            (label("state"), txt(label("m7l3_answered") if N["entry"]["answered"] else "", size=size, color=GOOD))]
    if with_verdict:
        rows.append((label("m7l3_f_verdict"), txt("…", size=size, color=GREY_B)))
    keys = VGroup(*[txt(k, size=size - 2, color=GREY_B) for k, _ in rows]).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
    vals = VGroup(*[v for _, v in rows])
    for k, v in zip(keys, vals):
        v.move_to(k.get_right() + RIGHT * (0.8 + v.width / 2))
        v.set_y(k.get_center()[1])
    g = VGroup(keys, vals)
    frame = SurroundingRectangle(g, buff=0.3, corner_radius=0.1, color=RLBLUE, stroke_width=3)
    frame.set_fill(BLACK, opacity=0.85)
    out = VGroup(frame, g)
    return fit(out, width)


def memgpt_diagram(scale=1.0):
    """The slide's paging picture: main context (system instructions, working context, message queue + summary) and external
    context (recall, archival), page out / page in between. Returns the VGroup; .main, .ext, .out_arrow, .in_arrow,
    .boxes (name -> box) are attached."""
    def blk(key, color, w=3.5):
        return node(key, color=color, width=w, height=0.7, size=22)
    names = [("m7l3_sys", label("m7l3_sys"), RLBLUE), ("m7l3_working", label("m7l3_working"), RLBLUE), ("m7l3_queue", label("m7l3_queue"), RLBLUE)]
    main = VGroup(*[blk(lab, c) for _, lab, c in names]).arrange(DOWN, buff=0.25)
    ext = VGroup(blk(label("m7l3_recall"), GOOD), blk(label("m7l3_archival"), GOOD)).arrange(DOWN, buff=0.25)
    main_frame = SurroundingRectangle(main, buff=0.3, corner_radius=0.1, color=GREY_B, stroke_width=2)
    ext_frame = SurroundingRectangle(ext, buff=0.3, corner_radius=0.1, color=GREY_B, stroke_width=2)
    left = VGroup(main_frame, main)
    right = VGroup(ext_frame, ext)
    left.move_to(LEFT * 4.3 + DOWN * 0.2)
    right.move_to(RIGHT * 3.8 + UP * 0.0)
    main_name = txt(label("m7l3_main_context"), size=24, weight=BOLD, color=RLBLUE).next_to(main_frame, UP, buff=0.15)
    ext_name = txt(label("m7l3_external_context"), size=24, weight=BOLD, color=GOOD).next_to(ext_frame, UP, buff=0.15)
    y_out, y_in = right.get_center()[1] + 0.35, right.get_center()[1] - 0.35
    a_out = Arrow([left.get_right()[0] + 0.05, y_out, 0], [right.get_left()[0] - 0.05, y_out, 0], buff=0, color=RLBLUE, stroke_width=5)
    a_in = Arrow([right.get_left()[0] - 0.05, y_in, 0], [left.get_right()[0] + 0.05, y_in, 0], buff=0, color=GOOD, stroke_width=5)
    t_out = txt(label("m7l3_page_out"), size=20, color=RLBLUE).next_to(a_out, UP, buff=0.08)
    t_in = txt(label("m7l3_page_in"), size=20, color=GOOD).next_to(a_in, DOWN, buff=0.08)
    g = VGroup(left, main_name, right, ext_name, a_out, t_out, a_in, t_in)
    g.main, g.ext, g.out_arrow, g.in_arrow = left, right, VGroup(a_out, t_out), VGroup(a_in, t_in)
    g.boxes = {k: b for (k, _, _), b in zip(names, main)} | {"m7l3_recall": ext[0], "m7l3_archival": ext[1]}
    g.names = VGroup(main_name, ext_name)
    return g


def curve_axes(width=7.0, height=3.6):
    """Axes for the schematic position curves: relative position 0..1 on x (first, middle, last), accuracy on y, no numeric ticks
    (the curves are a sketch of the shape, not data)."""
    ax = Axes(x_range=[0, 1, 0.5], y_range=[0.3, 0.86, 0.1], x_length=width, y_length=height, tips=False,
              axis_config={"color": GREY_B, "include_ticks": False, "stroke_width": 2})
    return ax


def curve_graph(ax, cv, color):
    """One schematic curve (N["curves"][i]) on `ax`: a line through the captured points, with a dot per passage."""
    pts = [ax.c2p(u, a) for u, a in zip(cv["u"], cv["acc"])]
    line_ = VMobject(color=color, stroke_width=5).set_points_smoothly(pts)
    dots = VGroup(*[Dot(p, radius=0.05, color=color) for p in pts])
    return VGroup(line_, dots)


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


def turns(name):
    """[(thought, action, observation or None)] of a recorded run, split from the model's own text."""
    out = []
    for s in trace(name)["trace"]:
        th = re.search(r"Thought:\s*(.*?)\s*(?=\nAction:|$)", s["model"], re.S)
        ac = re.search(r"Action:\s*(.*)", s["model"], re.S)
        out.append((th.group(1).strip() if th else "", ac.group(1).strip() if ac else "", s["observation"]))
    return out


def pile(n=5, color=TRACE, w=1.2, h=0.22):
    """A small pile of papers (the trace, as on our desk), n slips."""
    return VGroup(*[Rectangle(width=w, height=h, stroke_width=0, fill_color=color, fill_opacity=0.85).shift(UP * (h + 0.05) * i) for i in range(n)])


def episodes():
    """The episodic buffer's body: entries in time order."""
    return VGroup(*[VGroup(Rectangle(width=0.5, height=0.3, stroke_width=0, fill_color=HILITE, fill_opacity=0.9),
                           Rectangle(width=1.3, height=0.3, stroke_width=0, fill_color=GREY_D, fill_opacity=0.9)).arrange(RIGHT, buff=0.1) for _ in range(3)]).arrange(DOWN, buff=0.15)


def wrapped(text, width=28):
    """A label broken over lines for a narrow column (a long quoted question)."""
    return "\n".join(textwrap.wrap(text, width))
