"""Module 7, Lecture 7's kit (Vector databases and ANN search): its narration (narration/m7_lecture07.md for the Uzbek
video, narration/m7_lecture07_en.md for the English one), its numbers (m7/raw/l07_numbers.json, asserted against
m7/capture_l07.py and unit-tested by m7/test_l07.py) and the drawings its sections share. Nothing shown here is typed by
hand, except the slides' own shapes (inputs in capture_l07.py) and the schematic pictures of the three indexes.

Two laws, by language (instructor, 2026-10-17; the pattern of Lecture 1): UK = LANG != "uz". The English video runs on the
two UK laws (118 provisions), the Uzbek one on the Labor Code (581 articles); AG holds what differs (size, where the week
provision sits, the size of its chapter / part), all from N["agent"] and recounted in test_l07.py. The project corpus
(7,368 articles) is the capstone's, the same in both.

What the sections share, for whoever writes the next one:
    Scene7            the lecture scene: draft tag, safe-area check after every animation, section/part cards
    say(key)          self.say("4.19") as (tr, t): the line's words; self.cue(tr, t, {"en": ".."}) puts a picture on the
                      spoken words (a literal phrase of the line)
    key               screen words, from narration/labels.yaml (this lecture's own keys m7l7_*; a key several lectures show has a
                      plain name or m7_*)
    cells(...)        the IVF picture: a field of vectors in cells, centroids, a query; layers(...) the HNSW picture
    grid_table(rows)  a small table of words; calc(rows) arithmetic rows built from N; flow_row(...) boxes with arrows
    rec(n)            the grey "recording needed" note (R1 ... R4); hypo(group)  the dashed "illustrative shape" frame
Part 0 = sections 1-10 (m7_lecture07_s01 ... s10), Part 1 = sections 11-18 (s11 ... s18), s19 = the closing and the outro.
"""
import json
import math
import re
import string
import sys
import textwrap

import numpy as np

import drafts
from lecture_kit import *
from lecture_kit import LectureScene as _BaseScene
import m7_lecture01_kit as _kit1                # mono, node, fit, pause (labels all in labels.yaml)
from m7_lecture01_kit import (MONO, THINK, fit, mono, node, pause, short, LIMIT_X, LIMIT_TOP, LIMIT_BOTTOM)   # noqa: F401


# RLBLUE (#3A35B7) is too dark for text on black: text drawn in it uses TEXT_BLUE (as Lectures 4 and 8 do); strokes and fills keep RLBLUE
TEXT_BLUE = "#7B77E6"
_txt, _mono, _tagged = txt, mono, tagged


def _lift(c):
    return TEXT_BLUE if isinstance(c, str) and c.upper() == RLBLUE.upper() else c


def txt(text, size=32, color=WHITE, weight=NORMAL):
    return _txt(text, size=size, color=_lift(color), weight=weight)


def mono(text, size=20, color=WHITE, width=None):
    return _mono(text, size=size, color=_lift(color), width=width)


def tagged(value, words, after=True, size=32, color=WHITE, weight=NORMAL, value_color=None, value_weight=None):
    return _tagged(value, words, after=after, size=size, color=_lift(color), weight=weight, value_color=_lift(value_color), value_weight=value_weight)

M7 = HERE / "m7"
N = json.loads((M7 / "raw" / "l07_numbers.json").read_text())
_spec = __import__("importlib.util").util.spec_from_file_location("capture_l07_m7", M7 / "capture_l07.py")
C = __import__("importlib.util").util.module_from_spec(_spec)
_spec.loader.exec_module(C)                     # the capture script's inputs and the two corpora
# the experiment (23 s) is checked by test_l07.py; everything else is checked at every import
assert {k: v for k, v in N.items() if k != "exp"} == json.loads(json.dumps(C.compute(full=False))), \
    "m7/raw/l07_numbers.json is stale: rerun m7/capture_l07.py"

UK = LANG != "uz"                               # the English video runs on UK law, the Uzbek one on the Labor Code
AG = N["agent"]["uk" if UK else "uz"]
RECORD = (C.corpus_uk.ARTICLES if UK else C.corpus.ARTICLES)[AG["week_id"]]      # the real record of the week provision

if UK:
    NARRATION, HEADS = parse((narration_dir() / "m7_lecture07_en.md").read_text(), single="en")
else:
    NARRATION, HEADS = parse((narration_dir() / "m7_lecture07.md").read_text())
_cut = cuts("m7_lecture07")      # tools/CUT_HOOKS.md: a cut line / section is gone from the narration on purpose
assert len(HEADS) + len(_cut["sections"]) == 18 and len(NARRATION) + len(_cut["lines"]) == 114 and ("0.0" in NARRATION or "0.0" in _cut["lines"]) and ("18.113" in NARRATION or "18.113" in _cut["lines"])
PARTS = {0: label("m7l7_part_0"), 1: label("m7l7_part_1")}
LectureScene, line = bind(_BaseScene, (NARRATION, HEADS), PARTS, {1: 0, 11: 1})     # the part card rides on section 1 and 11

COST = RLRED                                    # work / cost
MEM = THINK                                     # memory
KEEP = GOOD                                     # what survives / is returned
SKIP = GREY_D                                   # what is not looked at


def num(n):
    """A count for the screen: 1,000,000."""
    return f"{n:,}"


def fill(text, **values):
    """A label's $name placeholders filled from the data (string.Template)."""
    return string.Template(text).substitute(**values)


# ─── the scene ────────────────────────────────────────────────────────────
def draft_tag():
    return txt(label("m7_draft"), size=16, color=RLRED).to_corner(DL, buff=SAFE)


class Scene7(LectureScene):
    """The lecture scene with the draft tag on every frame, and a check after every animation that nothing left on screen
    runs off the frame or into the bottom strip."""
    DRAFT_TAG = False
    DRAFT = drafts.tagged("m7_lecture07", LANG)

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
                raise RuntimeError(f"{type(self).__name__} at {self.renderer.time:.1f}s: {type(m).__name__} {getattr(m, 'text', '')[:40]!r} spans "
                                   f"x {l:.2f}..{r:.2f}, y {b:.2f}..{t:.2f} -- outside the safe area")


def rec(n):
    """The grey 'recording needed' corner note of a beat whose real run does not exist yet (narration: R1 ... R4)."""
    t = txt(f"{label('rec_needed')} · R{n}", size=18, color=GREY_B)
    t.move_to([LIMIT_X - 0.15 - t.width / 2, LIMIT_TOP - 0.3, 0])
    return t


def pause_card(question, extra=None):
    card = pause([question] if isinstance(question, str) else list(question))
    if extra is not None:
        card = VGroup(card, extra).arrange(DOWN, buff=0.5)
    return card


# ─── small drawings ───────────────────────────────────────────────────────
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
    """A dashed frame and a caption around material that only shows the SHAPE (not a recorded run)."""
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
    """A numbered list of terms, each with a small picture on its right."""
    terms = VGroup(*[txt(f"{i}. {w}", size=size) for i, (w, _) in enumerate(items, 1)]).arrange(DOWN, aligned_edge=LEFT, buff=gap)
    x = terms.get_left()[0] + terms.width + 0.8
    out = VGroup()
    for term, (_, pic) in zip(terms, items):
        pic.move_to([x + pic.width / 2, term.get_center()[1], 0])
        out.add(VGroup(term, pic))
    out.move_to(UP * 0.2)
    return fit(out, 12.4)


def calc(rows, size=30, color=WHITE, buff=0.3):
    """Arithmetic rows (strings the scene builds from N, never typed), one object each, left-aligned."""
    return VGroup(*[txt(r, size=size, color=color) for r in rows]).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def flow_row(names, colors=None, width=2.6, height=0.8, size=22, buff=0.55, arrows=True):
    """Boxes in a row joined by arrows (a pipeline); returns VGroup(boxes, arrows)."""
    colors = colors or [RLBLUE] * len(names)
    boxes = VGroup(*[node(n, color=c, width=width, height=height, size=size) for n, c in zip(names, colors)]).arrange(RIGHT, buff=buff)
    arrs = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.05, color=WHITE, stroke_width=4, max_tip_length_to_length_ratio=0.3)
                    for i in range(len(boxes) - 1)]) if arrows else VGroup()
    return VGroup(boxes, arrs)


def grid_table(rows, widths, size=24, head_color=RLBLUE, row_h=0.62, colors=None):
    """rows[0] is the header; returns VGroup of row-groups (each a VGroup of cell texts at fixed columns) and a rule under the header."""
    out = VGroup()
    x0 = -sum(widths) / 2
    for r, row in enumerate(rows):
        g = VGroup()
        x = x0
        for c, (cell, w) in enumerate(zip(row, widths)):
            col = head_color if r == 0 else (colors[r - 1][c] if colors else WHITE)
            t = txt(cell, size=size, weight=BOLD if r == 0 else NORMAL, color=col)
            if t.width > w - 0.2:
                t.scale_to_fit_width(w - 0.2)
            t.move_to([x + w / 2, -r * row_h, 0])
            g.add(t)
            x += w
        out.add(g)
    rule = Line([x0, -row_h / 2, 0], [-x0, -row_h / 2, 0], color=GREY_B, stroke_width=2)
    return VGroup(out, rule)


def vec_column(n=7, width=1.5, height=0.3, color=MEM, gap=0.1):
    """A column of stored vectors (rectangles with a few ticks in them)."""
    rows = VGroup(*[Rectangle(width=width, height=height, stroke_color=color, stroke_width=2, fill_color=BLACK, fill_opacity=1) for _ in range(n)]).arrange(DOWN, buff=gap)
    return rows


def pts(seed, n, w, h, margin=0.12):
    """n seeded points inside a w x h box centred on the origin (a schematic field of vectors)."""
    rng = np.random.default_rng(seed)
    return [(float(rng.uniform(-w / 2 + margin, w / 2 - margin)), float(rng.uniform(-h / 2 + margin, h / 2 - margin))) for _ in range(n)]


# ─── the three index pictures ─────────────────────────────────────────────
def cells(width=7.2, height=3.4, per_cell=7, seed=3):
    """IVF: a 3 x 2 grid of cells, each with a centroid and a few vectors. Returns a VGroup with .cells (list of rectangles),
    .centroids, .dots (per cell, list of lists) and .query (a dot in the middle cell's lower half) attached."""
    cw, ch = width / 3, height / 2
    g = VGroup()
    g.cells, g.centroids, g.dots = [], [], []
    rng = np.random.default_rng(seed)
    for r in range(2):
        for c in range(3):
            cx, cy = -width / 2 + cw * (c + 0.5), height / 2 - ch * (r + 0.5)
            rect = Rectangle(width=cw, height=ch, stroke_color=GREY_B, stroke_width=2).move_to([cx, cy, 0])
            cen = Dot([cx, cy, 0], radius=0.09, color=RLBLUE)
            ds = [Dot([cx + float(rng.uniform(-cw / 2 + 0.15, cw / 2 - 0.15)), cy + float(rng.uniform(-ch / 2 + 0.15, ch / 2 - 0.15)), 0],
                      radius=0.045, color=KEEP) for _ in range(per_cell)]
            g.add(rect, cen, *ds)
            g.cells.append(rect)
            g.centroids.append(cen)
            g.dots.append(ds)
    g.query = Dot(g.cells[4].get_center() + np.array([0.25, -0.15, 0]), radius=0.1, color=RLRED)
    return g


def layers_graph(width=9.0, gap=1.35, seed=5):
    """HNSW: three layers of nodes (0 = all, 1 = fewer, 2 = few), links along each layer. Returns VGroup with .layers (list of
    VGroup nodes), .links (list of VGroup lines), .names (the layer names) attached. Node x positions are shared across layers
    so that a descent goes straight down."""
    xs0 = np.linspace(-width / 2, width / 2, 11)
    pick = {0: list(range(11)), 1: [0, 2, 5, 7, 10], 2: [0, 5, 10]}
    g = VGroup()
    g.layers, g.links, g.names, g.pos = [], [], [], {}
    for lv in (2, 1, 0):
        y = (lv - 1) * gap
        nodes, ls = VGroup(), VGroup()
        for i in pick[lv]:
            d = Dot([xs0[i], y, 0], radius=0.09 if lv else 0.07, color=GREY_B)
            g.pos[(lv, i)] = d
            nodes.add(d)
        ids = pick[lv]
        for a, b in zip(ids[:-1], ids[1:]):
            ls.add(Line(g.pos[(lv, a)].get_center(), g.pos[(lv, b)].get_center(), color=GOOD, stroke_width=2))
        g.add(ls, nodes)
        g.layers.append(nodes)
        g.links.append(ls)
    g.layers.reverse()
    g.links.reverse()
    return g
