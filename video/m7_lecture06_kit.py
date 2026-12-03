"""Module 7, Lecture 6's kit (Dense retrieval and embedding models): its narration (narration/m7_lecture06.md for the Uzbek video,
narration/m7_lecture06_en.md for the English one), its numbers (m7/raw/l06_numbers.json, asserted against m7/capture_l06.py and
unit-tested by m7/test_l06.py), the class agent's recorded runs and the drawings its sections share. Nothing shown here is typed by
hand, except the slides' own shapes (inputs in capture_l06.py).

TWO LAWS, as in Lecture 1 (the instructor, 2026-10-17): the Uzbek video runs on the Labor Code (corpus.py, traces/), the English video on
two UK laws (corpus_uk.py, traces/uk/). `UK = LANG != "uz"`; `LN = N["uk" if UK else "uz"]` holds what differs: the five-article
sample (the slide's stand-in text for Uzbek, five real UK provisions for English), the real run, the apostrophe example. The scenes are
shared, the English narration differs line by line only where the law does (same line ids).

Built on Lecture 3's kit (chip, slip, tick, cross, hypo, recap, fill, rec, pause_card …, copied), Lecture 1's kit (mono, node, fit, pause,
article_card, trace_line, turns, trace) and lecture_kit; only what is new in this lecture is defined here.

What the sections share, for whoever writes the next one:
    Scene7            the lecture scene: draft tag, safe-area check after every animation, section/part cards
    say(key)          self.say("3.13") as (tr, t): the line's words; self.cue(tr, t, {"en": ".."}) puts a picture on the spoken words (a
                      literal phrase of the line; the same phrase must be in the Uzbek video's English gloss for a line both laws share)
    key               screen words, from narration/labels.yaml (this lecture's own keys m7l6_*; a key several lectures show has a
                      plain name or m7_*)
    bars(...)         a column chart of scores (ranking, saturation, zero bars)
    N / LN / C        m7/raw/l06_numbers.json / its law's block / the capture script (its inputs)
Part 0 = sections 1-11 (m7_lecture06_s01 … s11), Part 1 = sections 12-18 (s12 … s18), s00 = the opening, s19 = the closing and the outro.
"""
import json
import math
import textwrap
import re

import drafts
from lecture_kit import *
from lecture_kit import LectureScene as _BaseScene
import m7_lecture01_kit as _kit1                # Lecture 1's kit: the law by language (UK, LAW, ARTICLES, FETCH), trace, turns, mono, node, fit
from m7_lecture01_kit import (MONO, THINK, UK, LAW, ARTICLES, FETCH, FACT, article_card, trace_line, turns, trace,   # noqa: F401
                              fit, mono, node, pause, short, LIMIT_X, LIMIT_TOP, LIMIT_BOTTOM)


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
import string
import sys

AGENT = REPO / "agents" / "class_agent"

M7 = HERE / "m7"
N = json.loads((M7 / "raw" / "l06_numbers.json").read_text())
_spec = __import__("importlib.util").util.spec_from_file_location("capture_l06_m7", M7 / "capture_l06.py")
C = __import__("importlib.util").util.module_from_spec(_spec)
_spec.loader.exec_module(C)                     # the capture script's inputs
assert C.compute() == N, "m7/raw/l06_numbers.json is stale: rerun m7/capture_l06.py"
LN = N["uk" if UK else "uz"]                    # what differs by law: sample, run, apostrophe

NARRATION, HEADS = parse((narration_dir() / "m7_lecture06.md").read_text())
_cut = cuts("m7_lecture06")      # tools/CUT_HOOKS.md: a cut line / section is gone from the narration on purpose
assert len(HEADS) + len(_cut["sections"]) == 18 and len(NARRATION) + len(_cut["lines"]) == 109 and ("0.0" in NARRATION or "0.0" in _cut["lines"]) and ("18.108" in NARRATION or "18.108" in _cut["lines"])
PARTS = {0: label("m7l6_part_0"), 1: label("m7l6_part_1")}
LectureScene, line = bind(_BaseScene, (NARRATION, HEADS), PARTS, {1: 0, 12: 1})     # the part card rides on section 1 and 12

SPARSE = HILITE                                 # the sparse side (BM25), in every picture
DENSE = RLBLUE                                  # the dense side
GOLD = GOOD                                     # the gold article
BADC = RLRED


def tok(n):
    """A count for the screen: 7,368."""
    return f"{n:,}"


def sid(i):
    """A sample id as the screen writes it: 182-modda / WTR 4."""
    return i if UK else CITE_UZ.format(i)


CITE_UZ = "{}-modda"


# ─── the scene ────────────────────────────────────────────────────────────
def draft_tag():
    """The corner tag every frame of the draft carries."""
    return txt(label("m7_draft"), size=16, color=RLRED).to_corner(DL, buff=SAFE)


class Scene7(LectureScene):
    """The lecture scene with the draft tag on every frame (gone once every line and label of the language is approved:
    drafts.py), and a check after every animation that nothing left on screen runs off the frame or into the bottom strip."""
    DRAFT_TAG = False                                # the base scene's registry tag would double this one
    DRAFT = drafts.tagged("m7_lecture06", LANG)      # until every line and label of this language is approved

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


# ─── drawings (copied from Lecture 3's kit, which copied Lecture 2's) ──────────────────────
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


NAME = {'rrf': 'RRF', 'scr_score': 'score(D, Q) = Σ IDF(q) · TF(q, D)', 'scr_idf_short': 'IDF(q)', 'scr_tf_short': 'TF(q, D)', 'scr_idf': 'IDF(q) = ln(1 + (N − n(q) + 0.5) / (n(q) + 0.5))', 'scr_tf': 'TF(q, D) = f(q, D)(k1 + 1) / (f(q, D) + k1 · (1 − b + b |D| / avgdl))', 'scr_lenfac': '1 − b + b · |D| / avgdl', 'scr_k1': 'k1', 'scr_b': 'b', 'scr_len': '|D| / avgdl', 'scr_cos': 'cos θ = q · a / (|q| |a|)', 'scr_cos_dot': 'cos θ = q · a    (|q| = |a| = 1)', 'scr_cos_range': '[−1, 1]', 'scr_dot': 'q · a', 'scr_concat': 'q ⊕ a', 'scr_times_n': '× N', 'scr_maxsim': 'score(Q, D) = Σ_i  max_j  q_i · d_j', 'scr_mb': 'MB', 'scr_gb': 'GB', 'scr_d': 'd', 'scr_f16': 'float16', 'scr_recall': 'recall@', 'scr_recall_k': 'recall@k', 'scr_query_prefix': 'query: …', 'scr_passage_prefix': 'passage: …', 'bm25': 'BM25', 'e5': 'E5', 'gte': 'GTE', 'bge': 'BGE-M3', 'colbertv2': 'ColBERTv2', 'k': 'k'}    # symbols, formulas and product names: shown as written, in every language (not labels)


# ─── drawings of this lecture ───────────────────────────────────────────────
def title(i):
    """A sample provision's real title from the corpus (Uzbek on the Labor Code, English on the UK laws): corpus text, not a label."""
    return ARTICLES[i]["title"].rstrip(". ")


LIGHT_RED = "#FF8A9A"                           # red text on black (RLRED itself is too dark to read)
TARGET = "WTR 4" if UK else "182"              # the gold provision of the running question
SECOND = "WTR 5A" if UK else "183"             # the look-alike that scores second (the hard negative)


def lab(key):
    """A label key, or a NAME key (a product name / formula shown as written): for the loops that run over a tuple of keys."""
    return NAME[key] if key in NAME else label(key)


def bars(items, vmax, width=9.0, height=3.0, size=22, gap=0.35):
    """A column chart. items: [(name, value, color)]. Returns VGroup of one VGroup(bar, value text, name) per item, left to right, standing
    on one baseline; a zero is drawn as a thin red tick so that it reads as a score of zero, not as a missing bar."""
    n = len(items)
    bw = min(1.2, (width - gap * (n - 1)) / n)
    cols = VGroup()
    for name, v, col in items:
        h = max(height * v / vmax, 0.05)
        r = Rectangle(width=bw, height=h, stroke_width=0, fill_color=col if v else RLRED, fill_opacity=0.9)
        val = txt(f"{v:.2f}", size=size, color=WHITE).next_to(r, UP, buff=0.08)
        nm = (txt(name, size=size - 2, color=GREY_A) if isinstance(name, str) else name)
        if nm.width > bw + gap - 0.05:
            nm.scale_to_fit_width(bw + gap - 0.05)
        cols.add(VGroup(r, val, nm))
    cols.arrange(RIGHT, buff=gap, aligned_edge=DOWN)
    for g in cols:
        g[2].next_to(g[0], DOWN, buff=0.12)
    base = Line(cols.get_left() + DOWN * 0.0, cols.get_right(), color=GREY_B, stroke_width=2)
    for g in cols:                                            # names hang under the baseline
        pass
    base.move_to([cols.get_center()[0], cols[0][0].get_bottom()[1], 0])
    return VGroup(base, cols)


def doc_slip(i, size=20, width=3.6, color=GREY_B, height=1.5):
    """A sample provision as a slip: its id and its real title, wrapped at a fixed text size; every slip has the same size."""
    head = txt(sid(i), size=size + 2, weight=BOLD, color=HILITE)
    chars = max(12, int((width - 0.4) / (size * 0.0078)))
    body = txt("\n".join(textwrap.wrap(title(i), chars)), size=size - 2, color=GREY_A)
    g = VGroup(head, body).arrange(DOWN, buff=0.08)
    r = RoundedRectangle(corner_radius=0.08, width=width, height=height, stroke_color=color, stroke_width=3, fill_color="#2a2a30", fill_opacity=1)
    return VGroup(r, g.move_to(r))


def vec(n=5, color=DENSE, w=0.38, h=0.2, vertical=True):
    """A vector as a stack of small cells (a column of numbers, not drawn as numbers)."""
    cells = VGroup(*[Rectangle(width=w, height=h, stroke_color=color, stroke_width=2, fill_color=color, fill_opacity=0.15 + 0.7 * ((i * 37) % 10) / 10) for i in range(n)])
    return cells.arrange(DOWN if vertical else RIGHT, buff=0.0)


def arrow(a, b, color=WHITE, buff=0.12, sw=4):
    return Arrow(a, b, buff=buff, color=color, stroke_width=sw, max_tip_length_to_length_ratio=0.2)


def curve_axes(width=6.4, height=3.4):
    """Axes for the saturation curve: occurrences f of the term on x, the share of the maximum on y."""
    return Axes(x_range=[0, 12, 2], y_range=[0, 1.05, 0.25], x_length=width, y_length=height, tips=False,
                axis_config={"color": GREY_B, "include_ticks": False, "stroke_width": 2})


def wrapped(text, width=28):
    return "\n".join(textwrap.wrap(text, width))


def calc(rows, size=30, color=WHITE, buff=0.3):
    """Arithmetic rows (strings the scene builds from N, never typed), one object each, left-aligned, for revealing in turn."""
    return VGroup(*[txt(r, size=size, color=color) for r in rows]).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def section_chip_row(items, size=24):
    """Chips in a row: [(label, color)]."""
    return VGroup(*[chip(k, color=c, size=size) for k, c in items]).arrange(RIGHT, buff=0.35)
