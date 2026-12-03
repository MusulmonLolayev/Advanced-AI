"""The labels a Module 7 lecture shows, for the ScreenText tests of test_l02 … test_l08.

All of Module 7's labels are in narration/labels.yaml. A lecture's own keys start with `m7lN_`; a word several lectures
show has a plain name or `m7_`. So "the labels of Lecture N" is read off its scenes: every string constant in its
section files and kit that is a key of labels.yaml, and every key an f-string's fixed start leads to (label(f"m7l7_sprint_{i}")).
"""
import ast
import re
import sys
from pathlib import Path

import yaml

VIDEO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(VIDEO))
import labels as LB                                    # noqa: E402

BOOK = yaml.safe_load((VIDEO / "narration/labels.yaml").read_text())
EARLIER = {u[0] for u in LB.uses() + LB.uses(LB.ac_files())} - {None}      # keys the statistics lectures and the agent course show


def files(n):
    """The scene files and the kit of Lecture n."""
    import scene_pieces                      # a section split into scene pieces keeps its pictures in scenes/<lecture>/sNN/
    return (sorted(VIDEO.glob(f"m7_lecture{n:02d}_s[0-9][0-9].py")) + scene_pieces.piece_files(f"m7_lecture{n:02d}")
            + [VIDEO / f"m7_lecture{n:02d}_kit.py"])


def strings(n):
    """{string constants} of Lecture n's files, and the fixed starts of its f-strings, apart."""
    consts, starts = set(), set()
    for path in files(n):
        for node in ast.walk(ast.parse(path.read_text())):
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                consts.add(node.value)
            elif isinstance(node, ast.JoinedStr) and len(node.values) > 1 and isinstance(node.values[0], ast.Constant) \
                    and isinstance(node.values[0].value, str) and len(node.values[0].value) >= 6:
                starts.add(node.values[0].value)
    return consts, starts


def shown(n):
    """{key: forms} of every Module 7 label Lecture n shows: the keys of labels.yaml its files name, without the ones the statistics
    lectures or the agent course show too (those are approved there; a word like `data` or `step` is theirs)."""
    consts, starts = strings(n)
    return {k: v for k, v in BOOK.items() if k not in EARLIER
            and (k in consts or any(k.startswith(s) and re.fullmatch(r"[a-z0-9_]+", k[len(s):]) for s in starts))}


def own(n):
    """{key: forms} of the keys named for Lecture n (`m7ln_…`), shown or not."""
    return {k: v for k, v in BOOK.items() if k.startswith(f"m7l{n}_")}


def named_keys(n):
    """Strings of Lecture n's files that look like a Module 7 label key (`m7_…`, `m7l3_…`) but are not a lecture module name."""
    consts, _ = strings(n)
    return {s for s in consts if re.fullmatch(r"m7(l\d)?_[a-z0-9_]+", s) and not s.startswith("m7_lecture")}
