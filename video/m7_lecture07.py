"""Module 7, Lecture 7 — Vector databases and ANN search. One video, built like the slides: a lecture opening, Part 0
(Approximate nearest neighbour search, sections 1-10), Part 1 (Vector databases in practice, sections 11-18), the closing.

    m7_lecture07_s00.py                          lecture opening
    m7_lecture07_s01.py ... s10.py               Part 0, sections 1-10 (the part card rides on section 1's card)
    m7_lecture07_s11.py ... s18.py               Part 1, sections 11-18 (the part card rides on section 11's card)
    m7_lecture07_s19.py                          the closing (lines 111-113, in section 18's key range) and the outro

ONE video: render.sh concatenates every scene of SCENES (join_parts.sh pads each scene's audio, then joins them).

Two laws, by language (instructor, 2026-10-17): the English video runs on the two UK laws, the Uzbek one on the Labor Code
(narration/m7_lecture07_en.md and narration/m7_lecture07.md; the kit's UK flag).
Narration: stage 2 (the Uzbek lines are a 2026-11-13 draft, none approved; the English gloss under each is the English video's text). Numbers: m7/raw/l07_numbers.json (m7/capture_l07.py, tested by m7/test_l07.py).
    LANG_CODE=en JOBS=1 ./render.sh m7_lecture07 m
"""
import importlib

SCENES = []
for _n in range(20):
    _name = f"m7_lecture07_s{_n:02d}"
    _m = importlib.import_module(_name)
    for _s in _m.SCENES:
        _cls = getattr(_m, _s)
        _cls.__module__ = __name__
        globals()[_s] = _cls
        SCENES.append(_s)

# tools/CUT_HOOKS.md (H3): the scenes of a cut section are left out
from lecture_kit import cuts, without_cut_sections
if cuts("m7_lecture07")["sections"]:
    _keep = {c.__name__ for c in without_cut_sections("m7_lecture07", [globals()[_s] for _s in SCENES])}
    SCENES = [_s for _s in SCENES if _s in _keep]
