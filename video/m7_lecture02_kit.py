"""Module 7, Lecture 2's kit (Calling tools): its narration (narration/m7_lecture02.md), its numbers
(m7/raw/l02_numbers.json, asserted against m7/capture_l02.py and unit-tested by m7/test_l02.py), the class agent's
recorded runs (facts tested by agents/class_agent/test_class_agent.py) and the drawings its sections share. Nothing
shown here is typed by hand, except the schema's and the slides' own shapes (data in capture_l02.py).

Built on Lecture 1's kit where it can be (m7_lecture01_kit: mono, node, fit, loop_diagram …) and on lecture_kit.

What the sections share, for whoever writes the next one:
    Scene7            the lecture scene: draft tag, safe-area check after every animation, section/part cards
    say(key)          self.say("3.17") as (tr, t): the line's words (Uzbek or English gloss); self.cue(tr, t, {"uz": "..",
                      "en": ".."}) puts a picture on the spoken words (a phrase of the line, in each language)
    label(key)        screen words, from narration/labels.yaml (this lecture's own keys m7l2_*; a key several lectures show has a
                      plain name or m7_*)
    pause([...])      the pause card; self.hands_on() the 3 s gap
    code(lines)       monospace lines, one object each (reveal and light them line by line); lit_line(g, i, color)
    search_schema()   the search tool as the model receives it (slide), lines a list; schema_lines_shown()
    slip(text), cross(), tick(), chip(text)   a prose request, a red cross, a green tick, a small tagged box
    rec_note(n)       grey corner note "yozuv kerak · R<n>"; hypo(group) dashed frame "taxminiy shakl, haqiqiy yurish emas":
                      the two marks of a beat whose real recording does not exist yet (narration: R1 … R5)
    turn_card(...)    one recorded turn (Thought / Action / Observation) of a class-agent run, as recorded
    UNREADABLE, UNKNOWN  the class agent's real failure replies (produced by running agent.run / agent.act)
    N                 m7/raw/l02_numbers.json;  C  the capture script (its inputs: C.CANDIDATES, C.SEARCH_TOOL …)
Part 0 = sections 1-9 (m7_lecture02_s01 … s09), Part 1 = sections 10-16 (s10 … s16), s17 = the closing.
Two laws, by language (the instructor, 2026-10-17), as in Lecture 1: the English video runs on UK law
(narration/m7_lecture02_en.md, agents/class_agent/corpus_uk.py, traces/uk/), the Uzbek one on the Labor Code
(narration/m7_lecture02.md, corpus.py, traces/). The scenes are shared; UK says which, FACT holds the provision ids and
words that differ, and the capture's "uk" values (m7/raw/l02_numbers.json) replace the Labor Code's in N for the English video.
"""
import json
import re
import string
import sys
import textwrap

import drafts
from lecture_kit import *
from lecture_kit import LectureScene as _BaseScene
from m7_lecture01_kit import (MONO, THINK, KIND_COLOR, fit, lit, loop_diagram, mono, node, pause,   # noqa: F401
                              short, LIMIT_X, LIMIT_TOP, LIMIT_BOTTOM)

M7 = HERE / "m7"
N = json.loads((M7 / "raw" / "l02_numbers.json").read_text())
_spec = __import__("importlib.util").util.spec_from_file_location("capture_l02_m7", M7 / "capture_l02.py")
C = __import__("importlib.util").util.module_from_spec(_spec)
_spec.loader.exec_module(C)                     # the capture script's inputs (SEARCH_TOOL, CANDIDATES …)
assert C.compute() == N, "m7/raw/l02_numbers.json is stale: rerun m7/capture_l02.py"
AGENT = REPO / "agents" / "class_agent"
sys.path.insert(0, str(AGENT))
import agent as class_agent                     # noqa: E402  the real loop: act(), ACTION, the failure replies

from m7_lecture01_kit import UK                 # noqa: E402  UK = LANG != "uz": a language drafted from the English narration runs on its law too
LAW = class_agent.LAWS["uk" if UK else "uz"]
ARTICLES = LAW.ARTICLES
FETCH = LAW.FETCH                               # the fetch action's name: fetch / fetch_article
UK_N = N.pop("uk")                              # the English video's values, same keys as the Labor Code's
if UK:
    N.update(UK_N)
    C.DOCS_SHOWN, C.CALLS = C.DOCS_SHOWN_UK, C.CALLS_UK                    # the schema's document list and example calls
    C.SPELLINGS_EN, C.KNOWN_SPELLING = C.SPELLINGS_UK, C.KNOWN_SPELLING_UK
    C.CANDIDATES, C.TOY_VOCAB = C.CANDIDATES_UK, C.TOY_VOCAB_UK
    C.PREFIX, C.WALKED = C.PREFIX_UK, C.WALKED_UK                          # the toy identifier field of Part 1
    C.SEARCH_TOOL = {**C.SEARCH_TOOL, "parameters": {**C.SEARCH_TOOL["parameters"], "properties": {
        "query": {"type": "string"}, "code": {"type": "string", "enum": C.DOCS_SHOWN_UK}}}}
    NARRATION, HEADS = parse((narration_dir() / "m7_lecture02_en.md").read_text(), single="en")   # other languages: merged by bind()
else:
    NARRATION, HEADS = parse((narration_dir() / "m7_lecture02.md").read_text())
_cut = cuts("m7_lecture02")      # tools/CUT_HOOKS.md: a cut line / section is gone from the narration on purpose
assert len(HEADS) + len(_cut["sections"]) == 16 and len(NARRATION) + len(_cut["lines"]) == 127 and ("0.0" in NARRATION or "0.0" in _cut["lines"]) and ("16.126" in NARRATION or "16.126" in _cut["lines"])

# What each law's scenes point at (all asserted in test_l02.py, UKLaw and Citations)
FACT = {
    "week": "WTR 4" if UK else "182",                 # the provision of the weekly limit
    "minors": "WTR 5A" if UK else "415",              # the one for young workers
    "bad_cite": N["notools_bad"] if UK else "183",    # what the model without tools cited (it exists; it does not support the claim)
    "bad_cite_full": N["notools_bad_cite"] if UK else "Art. 183",
    "missing": N["missing_id"] if UK else "1182",     # a provision that does not exist (UK: one id for both of the lecture's examples)
    "missing_enum": N["missing_id"] if UK else "999",
    "doc": C.DOCS_SHOWN[0] if UK else "labor",        # the document filter of the example call
    "prefix_digits": "11" if UK else "18",
    "week_hours": N["week_hours"] if UK else "40",
    "first_query": N["q1_first_query"] if UK else None,
}
PARA_BAD = "(1)"                                      # UK: the repealed paragraph the model without tools cited


def cite(i):
    """A provision id as the screen writes it in a citation chip."""
    return i if UK else f"Art. {i}"
PARTS = {0: label("m7l2_part_0"), 1: label("m7l2_part_1")}
LectureScene, line = bind(_BaseScene, (NARRATION, HEADS), PARTS, {1: 0, 10: 1})     # the part card rides on section 1 and 10


# ─── the class agent, as recorded ─────────────────────────────────────────
class _Said:
    """A model that says fixed texts (what agent.py's own tests do): to get the loop's real failure reply."""
    def __init__(self, *texts):
        self.texts = list(texts)

    def complete(self, messages, stop=None):
        return self.texts.pop(0)


UNREADABLE = class_agent.run("q", _Said("I think it is 40 hours.", "Thought: x\nAction: answer[y]"),
                             show=lambda *_: None, law=LAW)[1][0]["observation"]    # "I could not read an action. …"
UNKNOWN = class_agent.act("calculate", "2+2", LAW)                                   # "unknown action calculate; …"
ACTION_PATTERN = class_agent.ACTION.pattern                                          # ^Action:\s*(\w+)\[(.*)\]\s*$
assert UNREADABLE.startswith("I could not read an action") and UNKNOWN.startswith("unknown action")


def trace(name):
    return json.loads((AGENT / "traces" / ("uk" if UK else "") / f"{name}.json").read_text())


def turns(name):
    """[(thought, action, observation or None)] of a recorded run, split from the model's own text."""
    out = []
    for s in trace(name)["trace"]:
        th = re.search(r"Thought:\s*(.*?)\s*(?=\nAction:|$)", s["model"], re.S)
        ac = re.search(r"Action:\s*(.*)", s["model"], re.S)
        out.append((th.group(1).strip() if th else "", ac.group(1).strip() if ac else "", s["observation"]))
    return out


def fill(text, **values):
    """A label's $name placeholders filled from the data (string.Template: JSON braces rule out str.format). substitute(), not
    safe_substitute(): a placeholder the scene does not fill, or one the label dropped, stops the render."""
    return string.Template(text).substitute(**values)


# ─── the scene ────────────────────────────────────────────────────────────
def draft_tag():
    """The corner tag every frame of the draft carries."""
    return txt(label("m7_draft"), size=16, color=RLRED).to_corner(DL, buff=SAFE)


class Scene7(LectureScene):
    """The lecture scene with the draft tag on every frame (gone once every line and label of the language is approved:
    drafts.py), and a check after every animation that nothing left on screen runs off the frame or into the bottom
    strip (same as Lecture 1's)."""
    DRAFT_TAG = False                                # the base scene's registry tag would double this one
    DRAFT = drafts.tagged("m7_lecture02", LANG)      # until every line and label of this language is approved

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


# ─── drawings ─────────────────────────────────────────────────────────────
def _lead(text):
    """(number of leading spaces, the text without them)."""
    stripped = text.lstrip(" ")
    return len(text) - len(stripped), stripped


def code(lines, size=20, width=None, buff=0.1, color=WHITE):
    """Monospace lines, one object each, left-aligned (reveal them one by one, light one with lit_line).
    `lines` may hold (text, color) pairs. `width` shrinks the block to fit.
    Leading spaces become a shift of n character widths: manim's Text drops leading whitespace (even no-break
    spaces, with ligatures off), and the indentation is the point of code."""
    cw = mono("0", size=size).width
    rows = VGroup(*[mono(_lead(t if isinstance(t, str) else t[0])[1], size=size,
                         color=color if isinstance(t, str) else t[1]) for t in lines])
    rows.arrange(DOWN, aligned_edge=LEFT, buff=buff)
    for row, t in zip(rows, lines):
        row.shift(RIGHT * cw * _lead(t if isinstance(t, str) else t[0])[0])
    if width and rows.width > width:
        rows.scale_to_fit_width(width)
    return rows


def code_frame(rows, color=GREY_B, pad=0.25):
    """The rounded dark panel behind a code block; returns VGroup(panel, rows)."""
    panel = SurroundingRectangle(rows, buff=pad, corner_radius=0.12, color=color, stroke_width=2)
    panel.set_fill(BLACK, opacity=0.8)
    return VGroup(panel, rows)


def lit_line(rows, i, color=HILITE):
    """An animation lighting line i of a code block."""
    return rows[i].animate.set_color(color)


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
    """A request on a slip of paper: plain prose the code would have to read."""
    t = txt(text, size=size, color=WHITE)
    if t.width > width - 0.4:
        t.scale_to_fit_width(width - 0.4)
    r = RoundedRectangle(corner_radius=0.08, width=max(width, t.width + 0.4), height=t.height + 0.5, stroke_color=color,
                         stroke_width=3, fill_color="#2a2a30", fill_opacity=1)
    return VGroup(r, t.move_to(r))


def rec_note(n):
    """The small grey corner note on a beat that needs a recording (narration R<n>): a real run goes here."""
    t = txt(f"{label('rec_needed')} · R{n}", size=18, color=GREY_B)
    t.move_to([LIMIT_X - 0.15 - t.width / 2, LIMIT_TOP - 0.3, 0])
    return t


def hypo(group, note=True, pad=0.25):
    """A dashed frame and a caption around material that only shows the SHAPE (a schema, the code's form): not a
    recorded run. Returns VGroup(frame, caption, group)."""
    frame = DashedVMobject(SurroundingRectangle(group, buff=pad, corner_radius=0.1, color=GREY_B, stroke_width=2),
                           num_dashes=60)
    out = VGroup(frame, group)
    if note:
        cap = txt(label("hypothetical"), size=18, color=GREY_B)
        if cap.width > frame.width:
            cap.scale_to_fit_width(frame.width)
        cap.next_to(frame, DOWN, buff=0.1)
        out.add(cap)
    return out


def turn_card(thought, action, observation=None, width=11.5, size=18):
    """One recorded turn: the model's thought and action as it wrote them, the code's observation under it."""
    th = VGroup(txt(label("m7_thought"), size=size + 3, weight=BOLD, color=THINK),
                mono(short(thought, 110), size=size, width=70)).arrange(RIGHT, buff=0.25, aligned_edge=UP)
    ac = VGroup(txt(label("m7_action"), size=size + 3, weight=BOLD, color=GOOD),
                mono(action, size=size, color=GOOD)).arrange(RIGHT, buff=0.25, aligned_edge=UP)
    rows = [th, ac]
    if observation:
        rows.append(VGroup(txt(label("m7_observation"), size=size + 3, weight=BOLD, color=GREY_B),
                           mono(short(observation.splitlines()[0], 90), size=size, color=GREY_A)
                           ).arrange(RIGHT, buff=0.25, aligned_edge=UP))
    g = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
    return fit(g, width)


def search_schema(width=10.0, size=20, wrap=50):
    """The search tool as the model receives it (slide 'Worked Example: The Search Tool, Declared'), a code block, one
    object per line. rows.index[name] is the slice of rows a part occupies: name, desc, query, code, code_desc,
    required (a long description goes over several lines)."""
    shown = ", ".join(f'"{d}"' for d in C.DOCS_SHOWN)

    key_desc = label("m7l2_scr_word_description")

    def desc(indent, key, text, tail):
        parts = textwrap.wrap(text, wrap)
        out = [f'{indent}"{key}": "{parts[0]}' + ('"' + tail if len(parts) == 1 else "")]
        for i, p in enumerate(parts[1:], 1):
            out.append(f'{indent}  {p}' + ('"' + tail if i == len(parts) - 1 else ""))
        return out

    spec = [("name", label("m7l2_scr_schema_name").split("\n")),
            ("desc", desc("  ", key_desc, label("m7l2_scr_desc_search"), ",")),
            (None, label("m7l2_scr_schema_params").split("\n")),
            ("query", label("m7l2_scr_schema_query").split("\n") + desc("        ", key_desc, label("m7l2_scr_desc_query"), " },")),
            ("code", fill(label("m7l2_scr_schema_code"), docs=shown).split("\n") +
             desc("        ", key_desc, label("m7l2_scr_desc_code"), " }")),
            (None, label("m7l2_scr_schema_close_props").split("\n")),
            ("required", [fill(label("m7l2_scr_schema_required"), required=json.dumps(C.SEARCH_TOOL["parameters"]["required"]))]),
            (None, label("m7l2_scr_schema_close").split("\n"))]
    lines, index = [], {}
    for name, ls in spec:
        if name:
            index[name] = slice(len(lines), len(lines) + len(ls))
        lines += ls
    rows = code(lines, size=size, width=width)
    rows.index = index
    return rows


def spelled(s):
    """A string as a quoted JSON literal for display."""
    return json.dumps(s, ensure_ascii=False)


def recap(items, size=32, gap=0.5):
    """A numbered list of terms, each with a small picture of the thing itself on its right: [(term, mobject)] -> rows
    (one VGroup per row, first the number and term, then the picture), the terms aligned left, the pictures at one x."""
    terms = VGroup(*[txt(f"{i}. {w}", size=size) for i, (w, _) in enumerate(items, 1)]).arrange(DOWN, aligned_edge=LEFT, buff=gap)
    pics = [p for _, p in items]
    x = terms.get_left()[0] + terms.width + 0.8
    out = VGroup()
    for term, pic in zip(terms, pics):
        pic.move_to([x + pic.width / 2, term.get_center()[1], 0])
        out.add(VGroup(term, pic))
    out.move_to(UP * 0.2)
    return fit(out, 12.4)
