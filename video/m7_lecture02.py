"""Module 7, Lecture 2 — Calling tools. One video, built like the slides: a lecture opening, Part 0 (Function calling,
sections 1-9), Part 1 (Structured outputs, sections 10-16), the closing.

    m7_lecture02_s00.py                          lecture opening
    m7_lecture02_s01.py … m7_lecture02_s09.py    Part 0, sections 1-9 (the part card rides on section 1's card)
    m7_lecture02_s10.py … m7_lecture02_s16.py    Part 1, sections 10-16 (the part card rides on section 10's card)
    m7_lecture02_s17.py                          the closing (lines 124-126, in section 16's key range) and the outro

ONE video: render.sh concatenates every scene of SCENES (join_parts.sh pads each scene's audio, then joins them), so
Part 0 and Part 1 are simply consecutive scenes of the same list; there is no separate Part file to join.

Narration: narration/m7_lecture02.md (DRAFT until approved), read by m7_lecture02_kit.py. Numbers:
m7/raw/l02_numbers.json (m7/capture_l02.py, tested by m7/test_l02.py); agent runs: agents/class_agent/traces/.
    LANG_CODE=uz VOICE_ENGINE=navoiy JOBS=1 ./render.sh m7_lecture02 m
"""
import importlib

SCENES = []
for _n in range(18):
    _name = f"m7_lecture02_s{_n:02d}"
    _m = importlib.import_module(_name)
    for _s in _m.SCENES:
        _cls = getattr(_m, _s)
        _cls.__module__ = __name__
        globals()[_s] = _cls
        SCENES.append(_s)

# tools/CUT_HOOKS.md (H3): the scenes of a cut section are left out
from lecture_kit import cuts, without_cut_sections
if cuts("m7_lecture02")["sections"]:
    _keep = {c.__name__ for c in without_cut_sections("m7_lecture02", [globals()[_s] for _s in SCENES])}
    SCENES = [_s for _s in SCENES if _s in _keep]
