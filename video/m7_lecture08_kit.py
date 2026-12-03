"""Module 7, Lecture 8's kit (Agent evaluation, safety and failure modes): its narration (narration/m7_lecture08.md, with the English
video's UK lines in narration/m7_lecture08_en.md), its numbers (m7/raw/l08_numbers.json, asserted against m7/capture_l08.py and
unit-tested by m7/test_l08.py), the class agent's recorded runs and the drawings its sections share. Nothing shown here is typed by
hand, except the slides' own shapes (inputs in capture_l08.py).

Two laws, by language (instructor, 2026-10-17), as in Lecture 1's kit: the English video runs on UK law (corpus_uk.py, traces/uk/),
the Uzbek one on the Labor Code (corpus.py, traces/). The scenes are shared; D is the data of this video's law (N["uk"] / N["uz"]).

Built on Lecture 1's kit (mono, node, fit, pause, article_card, lit) and on lecture_kit; the small drawings of Lectures 2 and 3
(tick, cross, chip, slip, hypo, recap, calc, fill, rec) are copied here, as Lecture 3 copied Lecture 2's, so that a lecture renders
with its own draft labels (all in labels.yaml now). Only what is new in this lecture is defined below.

What the sections share, for whoever writes the next one:
    Scene7            the lecture scene: draft tag, safe-area check after every animation, section/part cards
    self.say("3.18")  as (tr, t): the line's words; self.cue(tr, t, {"uz": "..", "en": ".."}) puts a picture on the spoken words
    label(key)        screen words, from narration/labels.yaml (this lecture's own keys m7l8_*; a key several lectures show has a
                      plain name or m7_*)
    N, D              m7/raw/l08_numbers.json and this video's law's part of it;  C  the capture script (its inputs)
    run_table(name)   a recorded run, scored (rows: turn, action, call ok, step advanced)
    grid2x2()         correct / incorrect against grounded / ungrounded;  interval(n)  a confidence interval on a 0-100 % axis
    flat_bar(parts)   the context window as one flat bar;  search_list(ids)  the real search's list, one row per article
Part 0 = sections 1-9 (m7_lecture08_s01 … s09), Part 1 = sections 10-17 (s10 … s17), s18 = the closing and the outro.
"""
import json
import re
import string
import sys
import textwrap

import drafts
from common import _FONT
from lecture_kit import *
from lecture_kit import LectureScene as _BaseScene
import m7_lecture01_kit as _kit1                # Lecture 1's kit: mono, node, fit, pause, article_card (labels all in labels.yaml)
from m7_lecture01_kit import (MONO, THINK, fit, mono, node, pause, short, lit, LIMIT_X, LIMIT_TOP, LIMIT_BOTTOM)   # noqa: F401

article_card, kit_paragraph = _kit1.article_card, _kit1.paragraph      # a real provision as a card; one numbered paragraph of it
AGENT = REPO / "agents" / "class_agent"
sys.path.insert(0, str(AGENT))
import agent as class_agent                     # noqa: E402  the real loop, and both laws

UK = LANG != "uz"                               # a language drafted from the English narration runs on UK law too
LK = "uk" if UK else "uz"
LAW = class_agent.LAWS[LK]
ARTICLES, FETCH = LAW.ARTICLES, LAW.FETCH

M7 = HERE / "m7"
N = json.loads((M7 / "raw" / "l08_numbers.json").read_text())
_spec = __import__("importlib.util").util.spec_from_file_location("capture_l08_m7", M7 / "capture_l08.py")
C = __import__("importlib.util").util.module_from_spec(_spec)
_spec.loader.exec_module(C)                     # the capture script's inputs (FOUR, SCORED …)
assert C.compute() == N, "m7/raw/l08_numbers.json is stale: rerun m7/capture_l08.py"
D = N[LK]

NARRATION, HEADS = parse((narration_dir() / "m7_lecture08.md").read_text())
_cut = cuts("m7_lecture08")      # tools/CUT_HOOKS.md: a cut line / section is gone from the narration on purpose
assert len(HEADS) + len(_cut["sections"]) == 17 and len(NARRATION) + len(_cut["lines"]) == 121 and ("0.0" in NARRATION or "0.0" in _cut["lines"]) and ("17.120" in NARRATION or "17.120" in _cut["lines"])
PARTS = {0: label("m7l8_part_0"), 1: label("m7l8_part_1")}
LectureScene, line = bind(_BaseScene, (NARRATION, HEADS), PARTS, {1: 0, 10: 1})     # the part card rides on section 1 and 10

OKC, BADC = GOOD, RLRED
HEAD_BLUE = "#7B77E6"                          # RLBLUE is too dark for text on black: headings and names use this
SAFE_BAND = "#3a3a42"


def cite(i):
    """A provision id as this law's citation reads: 182-modda / WTR 4."""
    return i if UK else f"{i}-modda"


def pct(x):
    return f"{x:g} %"


# ─── the scene ────────────────────────────────────────────────────────────
def draft_tag():
    return txt(label("m7_draft"), size=16, color=RLRED).to_corner(DL, buff=SAFE)


class Scene7(LectureScene):
    """The lecture scene with the draft tag on every frame, and a check after every animation that nothing left on screen runs off
    the frame or into the bottom strip."""
    DRAFT_TAG = False
    DRAFT = drafts.tagged("m7_lecture08", LANG)

    def setup(self):
        super().setup()
        if self.DRAFT:
            self.brand.add(draft_tag())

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
    """The grey 'recording needed' corner note of a beat whose real run does not exist yet (narration: R1 … R3)."""
    t = txt(f"{label('rec_needed')} · R{n}", size=18, color=GREY_B)
    t.move_to([LIMIT_X - 0.15 - t.width / 2, LIMIT_TOP - 0.3, 0])
    return t


def pause_card(question, extra=None):
    card = pause([question] if isinstance(question, str) else list(question))
    if extra is not None:
        card = VGroup(card, extra).arrange(DOWN, buff=0.5)
    return card


# ─── small drawings (Lectures 2 and 3's, copied) ───────────────────────────
def numbered(value, words, size=32, color=WHITE, weight=NORMAL, value_color=None, value_weight=None):
    """The number goes on the side each language needs: English "Rank 2" (words, then the number, as tagged(after=False)), Uzbek "2-oʻrin"
    (the number first, joined by a hyphen). The value comes from the data, the words from the labels: a label never holds a number."""
    if LANG != "uz":
        return tagged(value, words, after=False, size=size, color=color, weight=weight, value_color=value_color, value_weight=value_weight)
    value = str(value)
    s = f"{value}-{words}"
    return Text(s, font_size=size, color=color, weight=weight, disable_ligatures=True, **_FONT,
                t2c={value: value_color} if value_color else {}, t2w={value: value_weight} if value_weight else {})


def tick(size=0.32, color=GOOD):
    return VGroup(Line([-0.5, 0.0, 0], [-0.15, -0.4, 0], color=color, stroke_width=7),
                  Line([-0.15, -0.4, 0], [0.5, 0.5, 0], color=color, stroke_width=7)).scale_to_fit_width(size * 2)


def cross(size=0.32, color=RLRED):
    return VGroup(Line([-0.4, 0.4, 0], [0.4, -0.4, 0], color=color, stroke_width=7),
                  Line([-0.4, -0.4, 0], [0.4, 0.4, 0], color=color, stroke_width=7)).scale_to_fit_width(size * 2)


def chip(text, color=RLBLUE, size=22, pad=0.2):
    t = txt(text, size=size, color=WHITE)
    r = SurroundingRectangle(t, buff=pad, corner_radius=0.1, color=color, stroke_width=3)
    return VGroup(r, t)


def slip(text, color=GREY_B, size=24, width=5.0):
    t = txt(text, size=size, color=WHITE)
    if t.width > width - 0.4:
        t.scale_to_fit_width(width - 0.4)
    r = RoundedRectangle(corner_radius=0.08, width=max(width, t.width + 0.4), height=t.height + 0.5, stroke_color=color,
                         stroke_width=3, fill_color="#2a2a30", fill_opacity=1)
    return VGroup(r, t.move_to(r))


def hypo(group, note=True, pad=0.25):
    """A dashed frame and a caption around material that only shows the SHAPE: not a recorded run. Returns VGroup(frame, group, caption)."""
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
    """A numbered list of terms, each with a small picture on its right: [(term, mobject)] -> rows."""
    terms = VGroup(*[txt(f"{i}. {w}", size=size) for i, (w, _) in enumerate(items, 1)]).arrange(DOWN, aligned_edge=LEFT, buff=gap)
    x = terms.get_left()[0] + terms.width + 0.8
    out = VGroup()
    for term, (_, pic) in zip(terms, items):
        pic.move_to([x + pic.width / 2, term.get_center()[1], 0])
        out.add(VGroup(term, pic))
    out.move_to(UP * 0.2)
    return fit(out, 12.4)


def fill(text, **values):
    return string.Template(text).substitute(**values)


def calc(rows, size=30, color=WHITE, buff=0.3):
    return VGroup(*[txt(r, size=size, color=color) for r in rows]).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def wrapped(text, width=28):
    return "\n".join(textwrap.wrap(text, width))


def trace(name):
    """A recorded run of the class agent on this video's law, as recorded."""
    return json.loads(((AGENT / "traces" / "uk") if UK else (AGENT / "traces")).joinpath(f"{name}.json").read_text())


# ─── drawings of this lecture ───────────────────────────────────────────────
def seg_bar(parts, width=10.0, height=0.6, total=None, color=GREY_B):
    """A bar of consecutive segments [(weight, color)] inside a frame of `total` (default: their sum). Returns VGroup(frame, seg, …)."""
    total = total or sum(w for w, _ in parts)
    frame = Rectangle(width=width, height=height, stroke_color=color, stroke_width=3)
    out = VGroup(frame)
    x = frame.get_left()[0]
    for n, col in parts:
        w = width * n / total
        r = Rectangle(width=w, height=height, stroke_width=0, fill_color=col, fill_opacity=0.9)
        r.move_to([x + w / 2, frame.get_center()[1], 0])
        out.add(r)
        x += w
    return out


def flat_bar(parts, width=10.5, height=0.7, same_color=None):
    """The context window as one flat bar: [(weight, color, name)]. With same_color every segment is drawn in it (the point: nothing tells them apart)."""
    bar = seg_bar([(w, same_color or c) for w, c, _ in parts], width=width, height=height)
    names = VGroup()
    for (w, c, nm), seg in zip(parts, bar[1:]):
        t = txt(nm, size=20, color=WHITE)
        if t.width > seg.width - 0.1:
            t.scale_to_fit_width(seg.width - 0.1)
        names.add(t.move_to(seg))
    return VGroup(bar, names)


def tile_row(n_good, n_bad, size=0.9, gap=0.25):
    """The five demo tiles: n_good green, n_bad red."""
    tiles = VGroup(*[Square(size, stroke_width=3, stroke_color=c, fill_color=c, fill_opacity=0.35) for c in [OKC] * n_good + [BADC] * n_bad])
    tiles.arrange(RIGHT, buff=gap)
    for t, c in zip(tiles, [OKC] * n_good + [BADC] * n_bad):
        t.add((tick if c == OKC else cross)(0.3, color=c).move_to(t))
    return tiles


def grid2x2(size=2.2):
    """Correct / incorrect (rows) against grounded / ungrounded (columns). Returns VGroup; .cell[(i, j)] is a square, i 0 correct / 1 incorrect, j 0 grounded / 1 ungrounded."""
    cells, g = {}, VGroup()
    for i in (0, 1):
        for j in (0, 1):
            r = Square(size, stroke_color=GREY_B, stroke_width=3, fill_color=BLACK, fill_opacity=0.6).move_to([j * size, -i * size, 0])
            cells[(i, j)] = r
            g.add(r)
    def col(key, color, cell):
        t = txt(label(key), size=24, color=color)
        if t.width > size - 0.15:                          # a longer language's column title: two lines, so the two titles do not overlap
            t = txt(label(key).replace(" ", "\n"), size=24, color=color)
        return t.next_to(cell, UP, buff=0.15)
    heads = VGroup(col("m7l8_grounded", OKC, cells[(0, 0)]),
                   col("m7l8_ungrounded", BADC, cells[(0, 1)]),
                   txt(label("m7l8_correct"), size=24, color=OKC).next_to(cells[(0, 0)], LEFT, buff=0.2),
                   txt(label("m7l8_incorrect"), size=24, color=BADC).next_to(cells[(1, 0)], LEFT, buff=0.2))
    g.add(heads)
    g.cell = cells
    return g


CLASS_CELL = {"correct, grounded": (0, 0), "correct, ungrounded": (0, 1), "incorrect, grounded": (1, 0), "incorrect, ungrounded": (1, 1)}


def answer_card(i, width=5.4, size=20):
    """The i-th of the four answers (D["four"]) on a slip, on two lines when long: its text and its citation, as the slide's table gives them."""
    return slip(wrapped(D["four"][i]["answer"], 34), size=size, width=width, color=[OKC, HILITE, GREY_B, BADC][i])


def interval(n, width=9.0, name=True):
    """A 95 % interval on a 0-100 % axis for n queries (N["ci"]): the axis, the interval bar, the true rate's dot, the numbers from the data."""
    row = next(r for r in N["ci"] if r["n"] == n)
    ax = Line(LEFT * width / 2, RIGHT * width / 2, color=GREY_B, stroke_width=3)
    x = lambda v: ax.get_left()[0] + width * v / 100
    ticks = VGroup(*[VGroup(Line([x(v), -0.1, 0], [x(v), 0.1, 0], color=GREY_B), txt(f"{v}", size=18, color=GREY_B).move_to([x(v), -0.35, 0])) for v in (0, 20, 50, 100)])
    bar = Rectangle(width=x(row["high"]) - x(row["low"]), height=0.3, stroke_width=0, fill_color=RLBLUE, fill_opacity=0.9).move_to([(x(row["low"]) + x(row["high"])) / 2, 0.35, 0])
    dot = Dot([x(N["p_hat"] * 100), 0.35, 0], color=HILITE)
    cap = txt(f"±{row['half']} · {row['low']} – {row['high']} %", size=24, color=WHITE).next_to(bar, UP, buff=0.2)
    g = VGroup(ax, ticks, bar, dot, cap)
    if name:
        g.add(tagged(n, label("queries"), size=26, color=GREY_B).next_to(ax, LEFT, buff=0.4))
    return g


def run_table(name, size=20, width=11.0):
    """A recorded run, scored (D["runs"][name]): one row per turn: the turn, the action as recorded, a tick or cross for the call, a tick or
    a stalled mark for the step. Returns VGroup of rows (.rows); fit to `width`."""
    rows = VGroup()
    for i, r in enumerate(D["runs"][name]["rows"], 1):
        act = f"{r['action']}[{short(r['arg'], 30)}]" if r["action"] and r["action"] != "answer" else (r["action"] or "—")
        a = txt(str(i), size=size, color=GREY_B)
        b = mono(act, size=size - 2)
        c = (tick if r["well_formed"] else cross)(0.22, color=OKC if r["well_formed"] else BADC)
        d = (tick if r["advanced"] else cross)(0.22, color=OKC if r["advanced"] else HILITE)
        a.move_to([-5.3, 0, 0])
        b.move_to([-4.6 + b.width / 2, 0, 0])
        c.move_to([2.6, 0, 0])
        d.move_to([4.6, 0, 0])
        rows.add(VGroup(a, b, c, d))
    rows.arrange(DOWN, buff=0.22)
    for r in rows:
        r[0].set_x(-5.3); r[1].move_to([-4.6 + r[1].width / 2, r[1].get_y(), 0]); r[2].set_x(2.6); r[3].set_x(4.6)
    head = VGroup(txt(label("call"), size=size, color=GREY_B).move_to([2.6, 0, 0]), txt(label("step"), size=size, color=GREY_B).move_to([4.6, 0, 0]))
    head.next_to(rows, UP, buff=0.2).set_y(rows.get_top()[1] + 0.35)
    g = VGroup(head, rows)
    g.rows = rows
    return fit(g, width + 1.5)


def search_list(ids, size=18, mark=None, strike=None, width=11.5, planted=None, chars=58):
    """The class agent's real search list, one row per provision: its id (as cited) and its real title. `mark`: ids lit; `strike`: id drawn
    struck out; `planted`: id drawn as our illustrative article."""
    rows = VGroup()
    for k, a in enumerate(ids, 1):
        title = ARTICLES[a]["title"] if a in ARTICLES else ARTICLES["182" if not UK else "WTR 4"]["title"]
        col = HILITE if a == mark else (BADC if a == planted else WHITE)
        r = VGroup(txt(f"{k}.", size=size, color=GREY_B), mono(cite(a) if a != planted else "★ ours", size=size - 2, color=col), txt(short(title.rstrip("."), chars), size=size, color=col))
        r.arrange(RIGHT, buff=0.3)
        r[0].set_x(-5.5)
        r[1].move_to([-4.8 + r[1].width / 2, r[0].get_y(), 0])
        r[2].move_to([-2.9 + r[2].width / 2, r[0].get_y(), 0])
        if strike == a:
            r.add(Line(r.get_left(), r.get_right(), color=BADC, stroke_width=4))
        rows.add(r)
    rows.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
    return fit(rows, width)


def actions_box(names=None, size=26):
    """The class agent's whole action space (D["actions"], from its own reply), in a closed box."""
    chips = VGroup(*[chip(a, color=GOOD, size=size) for a in (names or D["actions"])]).arrange(RIGHT, buff=0.35)
    box_ = SurroundingRectangle(chips, buff=0.35, corner_radius=0.12, color=GREY_B, stroke_width=3)
    return VGroup(box_, chips)


def doc_card(text, color=RLBLUE, width=3.2, size=20, height=0.8):
    return node(text, color=color, width=width, height=height, size=size)


def arrow(a, b, color=WHITE, **kw):
    return Arrow(a, b, buff=0.1, color=color, stroke_width=4, **kw)


def sprint_row(active=None, size=26):
    return VGroup(*[chip(lab, color=HILITE if i == active else GREY_D, size=size) for i, lab in
                    enumerate((label("sprint_1"), label("sprint_2"), label("sprint_3"), label("sprint_4")), 1)]).arrange(RIGHT, buff=0.4)


def big_card(aid, phrase=None, text=None, chars=120, size=22, wrap=30, lead=40):
    """A real provision as a card whose body is set large (Lecture 1's article_card wraps at 64 characters and shrinks): its id and title, then the start of its
    text (or of `text`) with `phrase` lit."""
    a = ARTICLES[str(aid)]
    body = (text or a["text"]).replace("\n", " ")
    if phrase and phrase in body:
        start = max(0, body.index(phrase) - lead)
        if start:
            start = body.rfind(" ", 0, start) + 1
        body = ("…" if start else "") + body[start:]
    body = short(body, chars)
    head = txt(f"{a['article_display']}{' · ' if UK else '. '}{a['title'].rstrip('.')}", size=size + 2, weight=BOLD, color=HILITE)
    lines = textwrap.fill(body, wrap)
    t = Text(lines, font_size=size, color=GREY_A, t2c=lit(lines, phrase), disable_ligatures=True)
    if head.width > 6.0:
        head.scale_to_fit_width(6.0)                      # only the heading shrinks: the body keeps its size
    if t.width > 6.0:
        t.scale_to_fit_width(6.0)
    g = VGroup(head, t).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
    frame = SurroundingRectangle(g, buff=0.25, corner_radius=0.12, color=RLBLUE, stroke_width=3)
    frame.set_fill(BLACK, opacity=0.85)
    return VGroup(frame, g)
