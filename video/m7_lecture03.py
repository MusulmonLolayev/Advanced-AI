"""Module 7, Lecture 3 — Memory: in-context and external. One video, built like the slides: a lecture opening, Part 0
(In-context memory, sections 1-9), Part 1 (External and episodic memory, sections 10-17), the closing.

    m7_lecture03_s00.py                          lecture opening
    m7_lecture03_s01.py … m7_lecture03_s09.py    Part 0, sections 1-9 (the part card rides on section 1's card)
    m7_lecture03_s10.py … m7_lecture03_s17.py    Part 1, sections 10-17 (the part card rides on section 10's card)
    m7_lecture03_s18.py                          the closing (lines 117-119, in section 17's key range) and the outro

ONE video: render.sh concatenates every scene of SCENES (join_parts.sh pads each scene's audio, then joins them).

Narration: narration/m7_lecture03.md (stage 2: the Uzbek lines are a 2026-11-12 draft, none approved; the English gloss under each is the English video's text), read by
m7_lecture03_kit.py. Numbers: m7/raw/l03_numbers.json (m7/capture_l03.py, tested by m7/test_l03.py); agent runs:
agents/class_agent/traces/.
    LANG_CODE=en JOBS=1 ./render.sh m7_lecture03 m
"""
import importlib

SCENES = []
for _n in range(19):
    _name = f"m7_lecture03_s{_n:02d}"
    _m = importlib.import_module(_name)
    for _s in _m.SCENES:
        _cls = getattr(_m, _s)
        _cls.__module__ = __name__
        globals()[_s] = _cls
        SCENES.append(_s)

# tools/CUT_HOOKS.md (H3): the scenes of a cut section are left out
from lecture_kit import cuts, without_cut_sections
if cuts("m7_lecture03")["sections"]:
    _keep = {c.__name__ for c in without_cut_sections("m7_lecture03", [globals()[_s] for _s in SCENES])}
    SCENES = [_s for _s in SCENES if _s in _keep]
