"""Module 7, Lecture 5's kit (Retrieval-augmented generation: architecture end to end): its narration
(narration/m7_lecture05.md, and m7_lecture05_en.md for the English video), its numbers (m7/raw/l05_numbers.json, asserted against
m7/capture_l05.py and unit-tested by m7/test_l05.py), the class agent's corpus and recorded runs (facts tested by
agents/class_agent/test_class_agent.py) and the drawings its sections share. Nothing shown here is typed by hand, except the
slides' own shapes (inputs in capture_l05.py).

Built on Lecture 1's kit (m7_lecture01_kit: mono, node, fit, pause, article_card, trace_line, which read the build law) and on
lecture_kit; the small drawings of Lecture 2/3's kits (tick, cross, chip, slip, hypo, recap, fill) are copied below, since a lecture
was written to render on its own (each lecture kept its own draft labels then; they are all in labels.yaml now).

What the sections share, for whoever writes the next one:
    Scene7            the lecture scene: draft tag, safe-area check after every animation, section/part cards
    self.say("3.13") as (tr, t)    the line's words; self.cue(tr, t, {"en": "<phrase of the line>"}) puts a picture on the spoken words
    label(key)        screen words, from narration/labels.yaml (this lecture's own keys m7l5_*; a key several lectures show has a
                      plain name or m7_*)
    N, D              m7/raw/l05_numbers.json; D = N["uk"] or N["uz"], the build law's values (same keys); C the capture script
    ref(id)           a provision id as its law writes it: "415-modda" / "WTR 5A"; ANSWER, DECOY, GENERAL the three ids of the worked example
    cut_row(...)      one way of cutting the answering article: chunks as boxes as wide as their characters, green when a chunk answers alone
    ranked(...)       a column of ranked provisions; funnel(...) the retrieve-then-rerank funnel; grid_table(...) a small table
Part 0 = sections 1-10 (m7_lecture05_s01 … s10), Part 1 = sections 11-19 (s11 … s19), s20 = the closing and the outro.
Two laws, by language, as in Lecture 1 (instructor's rule, 2026-10-17): the English video runs on the UK laws
(narration/m7_lecture05_en.md, agents/class_agent/corpus_uk.py, traces/uk/), the Uzbek one on the Labor Code
(narration/m7_lecture05.md, corpus.py, traces/).
"""
import json
import string
import sys
import textwrap

import drafts
from lecture_kit import *
from lecture_kit import LectureScene as _BaseScene
import m7_lecture01_kit as _kit1                # Lecture 1's kit: mono, node, fit, pause, article_card, trace_line (labels all in labels.yaml)
from m7_lecture01_kit import (law_title, MONO, THINK, fit, mono, node, pause, short, trace_line, turns, LIMIT_X, LIMIT_TOP, LIMIT_BOTTOM)   # noqa: F401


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

AGENT = REPO / "agents" / "class_agent"
sys.path.insert(0, str(AGENT))
import agent as class_agent                     # noqa: E402  the real loop, and the two laws
UK = _kit1.UK                                    # LANG != "uz": a language drafted from the English narration runs on its law too
LAW = _kit1.LAW                                  # class_agent.LAWS["uk" if UK else "uz"]
ARTICLES, FETCH = LAW.ARTICLES, LAW.FETCH

M7 = HERE / "m7"
N = json.loads((M7 / "raw" / "l05_numbers.json").read_text())
_spec = __import__("importlib.util").util.spec_from_file_location("capture_l05_m7", M7 / "capture_l05.py")
C = __import__("importlib.util").util.module_from_spec(_spec)
_spec.loader.exec_module(C)                     # the capture script's inputs (SPEC, LIST_A, SIZES …)
assert C.compute() == N, "m7/raw/l05_numbers.json is stale: rerun m7/capture_l05.py"
D = N["uk" if UK else "uz"]                     # what differs by law: this build's values
SP = C.SPEC["uk" if UK else "uz"]
ANSWER, DECOY, GENERAL = SP["answer"], SP["decoy"], SP["general"]

if UK:
    NARRATION, HEADS = parse((narration_dir() / "m7_lecture05_en.md").read_text(), single="en")
else:
    NARRATION, HEADS = parse((narration_dir() / "m7_lecture05.md").read_text())
_cut = cuts("m7_lecture05")      # tools/CUT_HOOKS.md: a cut line / section is gone from the narration on purpose
assert len(HEADS) + len(_cut["sections"]) == 19 and len(NARRATION) + len(_cut["lines"]) == 126 and ("0.0" in NARRATION or "0.0" in _cut["lines"]) and ("19.125" in NARRATION or "19.125" in _cut["lines"])
PARTS = {0: label("m7l5_part_0"), 1: label("m7l5_part_1")}
LectureScene, line = bind(_BaseScene, (NARRATION, HEADS), PARTS, {1: 0, 11: 1})     # the part card rides on section 1 and 11

SOFT = RLBLUE                                   # a stage, a retriever
ORANGE = RLORANGE                               # a chunk that cannot answer


def ref(i):
    """A provision id the way its law writes it: 415-modda / WTR 5A."""
    return i if UK else f"{i}-modda"


def tok(n):
    return f"{n:,}"


# ─── the scene ────────────────────────────────────────────────────────────
def draft_tag():
    return txt(label("m7_draft"), size=16, color=RLRED).to_corner(DL, buff=SAFE)


class Scene7(LectureScene):
    """The lecture scene with the draft tag on every frame, and a check after every animation that nothing left on screen runs
    off the frame or into the bottom strip."""
    DRAFT_TAG = False
    DRAFT = drafts.tagged("m7_lecture05", LANG)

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
    """The grey 'recording needed' corner note of a beat whose real run does not exist yet (narration: R1 … R6)."""
    t = txt(f"{label('rec_needed')} · R{n}", size=18, color=GREY_B)
    t.move_to([LIMIT_X - 0.15 - t.width / 2, LIMIT_TOP - 0.3, 0])
    return t


def pause_card(question, extra=None):
    card = pause([question] if isinstance(question, str) else list(question))
    if extra is not None:
        card = VGroup(card, extra).arrange(DOWN, buff=0.5)
    return card


# ─── small drawings (copied from Lecture 2/3's kits) ───────────────────────
def tick(size=0.32, color=GOOD):
    return VGroup(Line([-0.5, 0.0, 0], [-0.15, -0.4, 0], color=color, stroke_width=7),
                  Line([-0.15, -0.4, 0], [0.5, 0.5, 0], color=color, stroke_width=7)).scale_to_fit_width(size * 2)


def cross(size=0.32, color=RLRED):
    return VGroup(Line([-0.4, 0.4, 0], [0.4, -0.4, 0], color=color, stroke_width=7),
                  Line([-0.4, -0.4, 0], [0.4, 0.4, 0], color=color, stroke_width=7)).scale_to_fit_width(size * 2)


def squeeze(m, left=-LIMIT_X + 0.15, right=LIMIT_X - 0.15):
    """Shrink m, keeping the edge that stays inside, only when it sticks out of [left, right] (a longer Uzbek label; a frame
    that already fits, the English one, is left as it was)."""
    l, r = m.get_left()[0], m.get_right()[0]
    if l >= left and r <= right:
        return m
    if l >= left:
        m.scale((right - l) / m.width, about_point=m.get_left())
    elif r <= right:
        m.scale((r - left) / m.width, about_point=m.get_right())
    else:
        m.scale((right - left) / m.width).move_to([(left + right) / 2, m.get_center()[1], 0])
    return m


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
    """A dashed frame and a caption around material that only shows the SHAPE (a slide's example): not a recorded run."""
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


def trace(name):
    """A recorded run of the class agent on this build's law."""
    return _kit1.trace(name)


# ─── drawings of this lecture ───────────────────────────────────────────────
def doc_box(lines, width=7.0, size=18, title=None, color=SOFT, chars=None):
    """A framed block of real text: `lines` (strings from the corpus), wrapped, in a rounded frame; `title` is a heading above."""
    body = Text("\n".join(textwrap.fill(l, chars or int(width * 7.6)) for l in lines), font_size=size, color=GREY_A, disable_ligatures=True)
    if body.width > width - 0.4:
        body.scale_to_fit_width(width - 0.4)
    g = VGroup(body)
    if title:
        h = txt(title, size=size + 4, weight=BOLD, color=HILITE)
        g = VGroup(h, body).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
    frame = SurroundingRectangle(g, buff=0.2, corner_radius=0.1, color=color, stroke_width=3)
    frame.set_fill(BLACK, opacity=0.85)
    return VGroup(frame, g)


def cut_row(chunks, total, width=10.0, height=0.55, name=None, gap=0.04, ends=True):
    """One way of cutting the answering article (a row from D["fixed"] / D["sentence"] / …): boxes as wide as their characters,
    green where a chunk holds both halves of the clause (answers alone), orange where it cannot, with its character count inside."""
    boxes = VGroup()
    x = -width / 2
    scale = (width - gap * (len(chunks) - 1)) / sum(c["chars"] for c in chunks)
    for c in chunks:
        w = c["chars"] * scale
        col = GOOD if c["answers"] else ORANGE
        r = Rectangle(width=w, height=height, stroke_color=col, stroke_width=3, fill_color=col, fill_opacity=0.25)
        r.move_to([x + w / 2, 0, 0])
        t = txt(str(c["chars"]), size=18, color=WHITE)
        if t.width > w - 0.1:
            t.scale_to_fit_width(max(w - 0.1, 0.1))
        boxes.add(VGroup(r, t.move_to(r)))
        x += w + gap
    g = VGroup(boxes)
    if name is not None:
        g.add(txt(name, size=24, color=GREY_A).next_to(boxes, LEFT, buff=0.3))
    return g


def ranked(rows, size=24, width=4.6, hi=None, scores=None):
    """A column of ranked items: rows = [text]; `hi` = the set of texts to light; `scores` = {text: number shown at the right}."""
    out = VGroup()
    for i, r in enumerate(rows, 1):
        n = txt(str(i), size=size, color=GREY_B)
        t = mono(r, size=size - 2, color=HILITE if hi and r in hi else WHITE)
        row = VGroup(n, t).arrange(RIGHT, buff=0.3, aligned_edge=DOWN)
        if scores and r in scores:
            row.add(txt(str(scores[r]), size=size - 2, color=GREY_B).next_to(t, RIGHT, buff=0.4))
        out.add(row)
    return out.arrange(DOWN, aligned_edge=LEFT, buff=0.18)


def funnel(width=11.0):
    """The slide's funnel: all articles, top 50, top 5, generator. Returns VGroup(bands, arrows) with .bands."""
    names = [(f"{tok(N['project_articles'])} {label('articles')}"), f"{label('top_rank')} {N['first_stage']}", f"{label('top_rank')} {N['reranked']}", None]
    bands = VGroup()
    for i, v in enumerate(names):
        t = txt(v if v else label("m7l5_generator"), size=24)
        r = RoundedRectangle(corner_radius=0.1, width=max(t.width + 0.4, 1.8), height=0.8, stroke_color=GOOD if v is None else SOFT, stroke_width=3)
        bands.add(VGroup(r, t.move_to(r)))
    bands.arrange(RIGHT, buff=1.5)
    fit(bands, width)
    arrows = VGroup(*[Arrow(bands[i].get_right(), bands[i + 1].get_left(), buff=0.05, color=GREY_B, stroke_width=4) for i in range(3)])
    g = VGroup(bands, arrows)
    g.bands, g.arrows = bands, arrows
    return g


def grid_table(rows, col_widths, size=22, head=None, row_h=0.62):
    """A small table: rows = [[cell text, …]], col_widths in scene units, left aligned, a rule under the head row. Returns VGroup of rows."""
    out = VGroup()
    for ri, row in enumerate([head] + list(rows) if head else rows):
        cells = VGroup()
        x = 0.0
        for ci, (cell, w) in enumerate(zip(row, col_widths)):
            m = cell if not isinstance(cell, str) else txt(cell, size=size, weight=BOLD if (head and ri == 0) else NORMAL,
                                                           color=GREY_B if (head and ri == 0) else WHITE)
            if m.width == 0:                                   # an empty cell keeps its column (an empty Text has no width)
                m = Rectangle(width=0.02, height=0.02, stroke_width=0, fill_opacity=0)
            if m.width > w - 0.15:
                m.scale_to_fit_width(w - 0.15)
            m.move_to([x + 0.0, 0, 0], aligned_edge=LEFT)
            cells.add(m)
            x += w
        out.add(cells)
    out.arrange(DOWN, aligned_edge=LEFT, buff=0.0)
    for i, row in enumerate(out):
        row.set_y(-i * row_h)
    return out


def dots(n, per_row=40, r=0.045, color=GREY_B):
    """n small dots in rows (the chunks of a corpus)."""
    ds = VGroup(*[Dot(radius=r, color=color) for _ in range(n)])
    ds.arrange_in_grid(cols=per_row, buff=0.08)
    return ds


def prompt_strip(parts, height=0.7, gap=0.12, width=11.0):
    """The prompt as a row of blocks: parts = [(text, color)]; each as wide as its text."""
    blocks = VGroup()
    for text, col in parts:
        t = txt(text, size=26)
        r = RoundedRectangle(corner_radius=0.08, width=t.width + 0.4, height=height, stroke_color=col, stroke_width=3, fill_color=col, fill_opacity=0.2)
        blocks.add(VGroup(r, t.move_to(r)))
    blocks.arrange(RIGHT, buff=gap)
    return fit(blocks, width)


def wrapped(text, width=28):
    return "\n".join(textwrap.wrap(text, width))


def para_lines(doc_lines, mark):
    """The lines of the answering article that start with `mark` (a heading or a paragraph) — for lighting a part of the article."""
    return [l for l in doc_lines if l.startswith(mark)]


def answer_doc():
    """The answering article as the corpus stores it: (heading line, [paragraphs]) of this build's law."""
    doc = LAW.fetch_article(ANSWER)
    heading, body = doc.split("\n", 1)
    return heading, SP["split"](body)


def window_like(width=3.6, height=2.6, color=GREY_B):
    """A context window as a plain box."""
    return Rectangle(width=width, height=height, stroke_color=color, stroke_width=3)


def stage_diagram(with_store=True):
    """The slide's four stages: query -> retrieve (fed by the chunked corpus, top k) -> augment (prompt) -> generate.
    Returns VGroup with .q, .r, .a, .g (the boxes), .c (the store), .arrows."""
    names = ("query", "retrieve", "m7l5_augment", "m7l5_generate")
    boxes = [node(label(k), color=SOFT, width=2.5, height=0.9, size=26) for k in names]
    row = VGroup(*boxes).arrange(RIGHT, buff=1.35).move_to(UP * 0.8)
    fit(row, 12.4)
    store = node(label("m7l5_chunked_corpus"), color=GOOD, width=2.8, height=0.9, size=24).next_to(boxes[1], DOWN, buff=1.0)
    arrows = VGroup(Arrow(boxes[0].get_right(), boxes[1].get_left(), buff=0.05, color=GREY_B, stroke_width=4),
                    Arrow(boxes[1].get_right(), boxes[2].get_left(), buff=0.05, color=GREY_B, stroke_width=4),
                    Arrow(boxes[2].get_right(), boxes[3].get_left(), buff=0.05, color=GREY_B, stroke_width=4),
                    Arrow(store.get_top(), boxes[1].get_bottom(), buff=0.05, color=GOOD, stroke_width=4))
    topk = txt(label("top_k"), size=20, color=GREY_B).next_to(arrows[1], UP, buff=0.08)
    prompt = txt(label("prompt"), size=20, color=GREY_B).next_to(arrows[2], UP, buff=0.08)
    g = VGroup(row, arrows, topk, prompt) if not with_store else VGroup(row, store, arrows, topk, prompt)
    g.q, g.r, g.a, g.g, g.c, g.arrows, g.notes = boxes[0], boxes[1], boxes[2], boxes[3], store, arrows, VGroup(topk, prompt)
    return g


def slots(ids, k=None, gold=(), lost=(), size=0.95):
    """The ranked results as a row of slots (ids as the law writes them): gold ones framed in orange; `k` brackets the first k;
    `lost` ones (gold outside the k) are crossed. Returns VGroup(slots, bracket or None); .row is the VGroup of slots."""
    row = VGroup()
    for i in ids:
        col = HILITE if i in gold else GREY_B
        t = mono(ref(i), size=18, color=WHITE)
        r = Rectangle(width=max(size, t.width + 0.25), height=0.8, stroke_color=col, stroke_width=4 if i in gold else 2)
        row.add(VGroup(r, t.move_to(r)))
    row.arrange(RIGHT, buff=0.15)
    out = VGroup(row)
    out.row, out.bracket = row, None
    if k:
        br = Brace(row[:k], UP, color=GOOD)
        out.bracket = VGroup(br, txt(f"k = {k}", size=22, color=GOOD).next_to(br, UP, buff=0.1))
        out.add(out.bracket)
    for i, s in zip(ids, row):
        if i in lost:
            s.add(cross(0.18).move_to(s))
    return fit(out, 12.0)


def four_cuts(width=8.0, gap_y=0.95, with_parent=True):
    """The answering article cut four ways, as rows (D["fixed"], D["sentence"], D["semantic"], D["hier"] + the parent): VGroup of
    cut_row groups, each with its name at the left; .rows is the list in that order, .parent the parent bar (or None)."""
    specs = [("m7l5_fixed_size", D["fixed"]), ("sentence_chunking", D["sentence"]), ("m7l5_semantic", D["semantic"]), ("m7l5_hierarchical", D["hier"])]
    rows = [cut_row(ch, D["doc_chars"], width=width, name=label(k)) for k, ch in specs]
    out = VGroup(*rows).arrange(DOWN, aligned_edge=RIGHT, buff=gap_y - 0.55)
    out.parent_row = None
    if with_parent:
        p = cut_row([D["parent"]], D["doc_chars"], width=width, height=0.3, name=None)
        p.next_to(rows[3][0], DOWN, buff=0.12)
        out.add(p)
        out.parent_row = p
    out.rows = rows
    return out
